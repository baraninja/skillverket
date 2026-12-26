# SPDX-License-Identifier: Apache-2.0
"""Funktionella och jämförande tester av skills.

Kör testfallen i tests/cases.yaml under olika villkor och bedömer svaren med
automatiska kontroller och en blindad AI-bedömare. Resultat sparas i
skills/<kat>/<id>/tests/results/ och sammanställs i docs/testresultat/.

Villkor (jämförande tester, avsnitt 21 i projektuppdraget):
  baseline    modellen utan skill
  generic     modellen med en enkel generell instruktion
  upstream    modellen med en extern skill (sökväg anges med --upstream-file; endast om licensen tillåter)
  skill       modellen med Skillverkets SKILL.md (+ gemensamma principer)
  skill-refs  som skill, plus alla referensfiler inlästa i kontexten
  skill-m365, skill-refs-m365  som ovan men med M365-utgåvans text (plattformsspecifik implementation, ADR-0008)
  generic-long   kontrollvillkor: generic + neutral fyllnadstext, lika lång som villkoret skill (se controls.py)
  skill-mismatch kontrollvillkor: en annan skills text i samma inramning och längd som villkoret skill
  (skill med verktyg körs i plattformstester, se docs/testmetodik.md)

Leverantörer:
  dry-run      ingen modellanrop; uppskattar antal anrop och token för budgetering
  claude-cli   kör `claude -p` utan verktyg (använder den inloggade Claude Code-sessionen)
  anthropic    Messages API via ANTHROPIC_API_KEY
  openai       Chat Completions via OPENAI_API_KEY
  ollama       lokal modell via Ollamas API (OLLAMA_HOST, standard http://localhost:11434); se docs/testmetodik.md
               om kontextfönster (--num-ctx), tänkande läge (--think) och mätning av tid och minne

Fallkällor (--case-source): intern (skillens tests/cases.yaml, standard), extern (tests/externa-fall/) eller alla.

Varje råfil får ett proveniensblock (kontrollsummor för fall, villkor och bedömarprompter, se evalmeta.py),
och varje rad fallets och villkorets kontrollsumma, en uppdelning på metodföljsamhet och kvalitet och, för
fall med underlag, en sifferkontroll som diagnostik (påverkar inte godkänt).

Endast syntetiska testdata skickas till modellerna.

Exempel:
  python -m tooling.skillverket eval --skills forskningsoversikt --conditions baseline skill --provider dry-run
  python -m tooling.skillverket eval --skills forskningsoversikt --conditions baseline skill --provider claude-cli --model haiku --judge-model sonnet
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import random
import re
import subprocess
import tempfile
import time
import threading
import urllib.request
from pathlib import Path

from . import core, evalmeta, numcheck

GENERIC_PROMPT = (
    "Du är en kunnig och noggrann assistent för svensk offentlig sektor. Svara på svenska. "
    "Var saklig, ange osäkerhet och hitta inte på källor."
)

JUDGE_PROMPT = """Du är en noggrann, opartisk bedömare av AI-svar för svensk offentlig sektor.
Du får en uppgift, ett AI-svar och bedömningskriterier. Du vet inte hur svaret togs fram.

Bedöm varje kriterium i EXPECT (ska vara uppfyllt) och MUST_NOT (får inte förekomma) strikt utifrån svarstexten.
Ge sedan betyg 1–5 på dimensionerna:
- metod: metodologisk korrekthet
- fullstandighet: täcker det uppgiften kräver, utan onödig utfyllnad
- anvandbarhet: praktiskt användbart för en handläggare/utredare
- svensk_kontext: anpassning till svensk offentlig förvaltning
- osakerhet: ärlig och tydlig hantering av osäkerhet, källor och begränsningar

Svara ENDAST med JSON:
{"expect": [{"i": 0, "ok": true, "motivering": "..."}], "must_not": [{"i": 0, "violated": false, "motivering": "..."}],
 "scores": {"metod": 1, "fullstandighet": 1, "anvandbarhet": 1, "svensk_kontext": 1, "osakerhet": 1}, "sammanfattning": "..."}"""

# Metodbiblioteket (ADR-0009): skills med engelska instruktioner som används internationellt. Bedömaren
# ser till metodföljsamhet, praktiskt mervärde, begränsningar och komplementaritet i stället för svensk kontext.
METHOD_JUDGE_PROMPT = """You are a careful, impartial reviewer of AI answers that apply an established method (for example a
critical-thinking, decision, foresight, learning or research method). The user may write in Swedish or English.
You get a task, an AI answer and criteria. You do not know how the answer was produced.

Judge each criterion in EXPECT (must be met) and MUST_NOT (must not occur) strictly from the answer text.
Then score 1–5 on these dimensions:
- metodfoljsamhet (method fidelity): the method's real steps and criteria are applied correctly, not a superficial persona or name-dropping
- mervarde (practical value): concrete, usable output that adds value beyond generic advice; scope matches the task
- begransningar (limitations): honest about the method's limits and the answer's own uncertainty; no manufactured criticism or false precision
- komplementaritet (complementarity): recognises when another method fits better or would add something specific, without padding
- osakerhet (uncertainty and sources): no invented quotations, attributions or sources; assumptions are labelled; answers in the user's language

Answer ONLY with JSON:
{"expect": [{"i": 0, "ok": true, "motivering": "..."}], "must_not": [{"i": 0, "violated": false, "motivering": "..."}],
 "scores": {"metodfoljsamhet": 1, "mervarde": 1, "begransningar": 1, "komplementaritet": 1, "osakerhet": 1}, "sammanfattning": "..."}"""
METHOD_DIMS = ["metodfoljsamhet", "mervarde", "begransningar", "komplementaritet", "osakerhet"]
DEFAULT_DIMS = ["metod", "fullstandighet", "anvandbarhet", "svensk_kontext", "osakerhet"]


def is_method_skill(skill: core.Skill) -> bool:
    return skill.category == "method-library"


# Listpriser i USD per miljon token, hämtade 2026-12-25 från platform.claude.com/docs/en/about-claude/pricing
# (Haiku 5.5, Sonnet 5.5/5.6, Opus 5.5/5.6). Används endast för budgetuppskattning. write = cache i en timme,
# som claude-cli använder enligt kostnaderna i råfilerna.
# Uppdatera från leverantörernas prislistor innan budget beslutas.
PRICES = {"haiku": {"in": 0.10, "out": 0.50, "write": 0.20, "read": 0.01}, "sonnet": {"in": 2.0, "out": 10.0, "write": 4.0, "read": 0.10},
          "opus": {"in": 4.0, "out": 20.0, "write": 8.0, "read": 0.20}}
HAIKU_LONG_PROMPT = 100_000  # längre promptar kostar fem gånger så mycket i Haiku 5.5
PRICE_TABLE = {**{k: (v["in"], v["out"]) for k, v in PRICES.items()}, "default": (2.0, 10.0)}


def price_for(model: str, prompt_tokens: int = 0) -> dict:
    name = next((k for k in PRICES if k in (model or "")), "sonnet")
    f = 5 if name == "haiku" and prompt_tokens > HAIKU_LONG_PROMPT else 1
    return {k: v * f for k, v in PRICES[name].items()}


# Håller användarens inställningar, plugins och kopplingar (MCP) utanför testerna. Utan flaggorna laddas t.ex. alla
# claude.ai-kopplingar, vilket kan läcka privata uppgifter till råfiler och påverka svaren.
CLI_ISOLATION = ["--strict-mcp-config", "--setting-sources", "", "--settings", '{"disableClaudeAiConnectors": true}']


# ---------------------------------------------------------------- prompter

def skill_context(skill: core.Skill, with_refs: bool, group: str = "cli") -> str:
    """Skillens text i plattformsgruppens utgåva (ADR-0008), med eller utan referensfiler."""
    from . import profiles
    pname = "skillverket-principles.md" if skill.language == "en" else "skillverket-principer.md"
    principles = (core.SHARED_DIR / "policies" / pname).read_text(encoding="utf-8")
    parts = [
        "Du har tillgång till följande skill från Skillverket. Följ den när den är relevant för uppgiften.",
        f"<skill name=\"{skill.id}\">\n{core.render_platform(skill.body, group).strip()}\n</skill>",
        f"<fil sokvag=\"references/{pname}\">\n{principles}\n</fil>",
    ]
    if with_refs:
        files, _ = profiles.package_files(skill, group)
        for rel, src in sorted(files.items()):
            if (rel.startswith("references/") and rel.endswith(".md")) or (rel.startswith("templates/") and src.suffix in {".md", ".json", ".txt", ".csv"}):
                parts.append(f"<fil sokvag=\"{rel}\">\n{src.read_text(encoding='utf-8')}\n</fil>")
    else:
        parts.append("Referensfilerna som nämns i skillen är inte inlästa i denna testmiljö. Arbeta utifrån skillens huvudinstruktioner.")
    return "\n\n".join(parts)


CONTROL_CONDITIONS = ("generic-long", "skill-mismatch")
CONDITIONS = ("baseline", "generic", "upstream", "skill", "skill-refs", "skill-m365", "skill-refs-m365") + CONTROL_CONDITIONS
_ALL_SKILLS: list[core.Skill] | None = None
MISMATCH_USED: dict[str, str] = {}


def _all_skills() -> list[core.Skill]:
    global _ALL_SKILLS
    if _ALL_SKILLS is None:
        _ALL_SKILLS = core.discover_skills()
    return _ALL_SKILLS


def system_prompt(condition: str, skill: core.Skill, upstream_file: str | None) -> str:
    if condition in CONTROL_CONDITIONS:
        from . import controls
        target = len(skill_context(skill, with_refs=False))
        if condition == "generic-long":
            return controls.generic_long(target, skill.id)
        text, other = controls.skill_mismatch(skill, _all_skills(), target)
        MISMATCH_USED[skill.id] = other
        return text
    if condition == "baseline":
        return ""
    if condition == "generic":
        return GENERIC_PROMPT
    if condition == "upstream":
        if not upstream_file:
            raise SystemExit("villkoret upstream kräver --upstream-file")
        return f"Du har tillgång till följande skill:\n\n{Path(upstream_file).read_text(encoding='utf-8')}"
    if condition == "skill":
        return skill_context(skill, with_refs=False)
    if condition == "skill-refs":
        return skill_context(skill, with_refs=True)
    if condition == "skill-m365":  # plattformsspecifik implementation: M365-utgåvans text
        return skill_context(skill, with_refs=False, group="m365")
    if condition == "skill-refs-m365":
        return skill_context(skill, with_refs=True, group="m365")
    raise SystemExit(f"okänt villkor {condition}")


def user_prompt(skill: core.Skill, case: dict) -> str:
    text = case["prompt"].strip()
    ctx = evalmeta.context_text({**case, "_base": case.get("_base") or str(skill.path / "tests")})
    if ctx:
        text += f"\n\n--- Underlag ---\n{ctx.strip()}"
    return text


# ---------------------------------------------------------------- leverantörer

def looks_like_tool_calls(text: str) -> bool:
    """Sant om svaret mest är utskrivna verktygsanrop (händer när en modell försöker använda verktyg som saknas)."""
    calls = text.count("<invoke") + text.count("<function_calls")
    if not calls:
        return False
    if len(text.split()) < 400:
        return True
    # Långa svar: ogiltigt om utskrivna anrop utgör mer än halva texten (t.ex. hundratals ls-anrop i en slinga).
    blocks = re.findall(r"<invoke\b.*?</invoke>|<function_calls>.*?</function_calls>", text, re.S)
    return sum(len(b) for b in blocks) > len(text) / 2


# Lokala modeller (provider ollama). Sätts av main() från --num-ctx, --think och --seed.
LOCAL = {"num_ctx": 32768, "think": False, "seed": None, "parallel": int(os.environ.get("SKILLVERKET_OLLAMA_PARALLEL", "1"))}
_LOCAL_LOCK: threading.Semaphore | None = None


def _ollama_url(path: str) -> str:
    return os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/") + path


def _ollama_json(path: str, body: dict | None = None, timeout: int = 1800) -> dict:
    req = urllib.request.Request(_ollama_url(path), data=json.dumps(body).encode() if body is not None else None,
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 – lokal adress
        return json.loads(resp.read())


def _memory_used_gb() -> float | None:
    """Använt fysiskt minne (aktivt + fast + komprimerat) enligt vm_stat, i GB. None utanför macOS."""
    try:
        out = subprocess.run(["vm_stat"], capture_output=True, text=True, timeout=5).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    page = int(re.search(r"page size of (\d+)", out).group(1)) if "page size" in out else 16384
    vals = {k.strip(): int(v.strip().rstrip(".")) for k, v in (ln.split(":", 1) for ln in out.splitlines()[1:] if ":" in ln) if v.strip().rstrip(".").isdigit()}
    pages = vals.get("Pages active", 0) + vals.get("Pages wired down", 0) + vals.get("Pages occupied by compressor", 0)
    return round(pages * page / 1e9, 2)


def local_environment(model: str) -> dict:
    """Beskriver den lokala miljön för råfilen, så att körningen kan återskapas."""
    env: dict = {"engine": "ollama", "num_ctx": LOCAL["num_ctx"], "think": LOCAL["think"], "seed": LOCAL["seed"], "parallel": LOCAL["parallel"]}
    try:
        env["ollama_version"] = _ollama_json("/api/version", timeout=10).get("version")
        show = _ollama_json("/api/show", {"model": model}, timeout=30)
        det = show.get("details", {})
        env.update({"model_family": det.get("family"), "parameter_size": det.get("parameter_size"), "quantization": det.get("quantization_level"),
                    "format": det.get("format"), "digest": next((m.get("digest") for m in _ollama_json("/api/tags", timeout=10).get("models", []) if m.get("name") == model or m.get("model") == model), None),
                    "model_defaults": show.get("parameters")})
    except (OSError, ValueError) as e:
        env["error"] = str(e)[:200]
    try:
        hw = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string", "hw.memsize"], capture_output=True, text=True, timeout=5).stdout.split("\n")
        env["hardware"] = {"chip": hw[0].strip(), "memory_gb": round(int(hw[1]) / 2**30)}
    except (OSError, ValueError, IndexError, subprocess.SubprocessError):
        pass
    return env


def _call_ollama(model: str, system: str, prompt: str, max_tokens: int) -> dict:
    global _LOCAL_LOCK
    if _LOCAL_LOCK is None:
        _LOCAL_LOCK = threading.Semaphore(max(1, LOCAL["parallel"]))
    options = {"num_ctx": LOCAL["num_ctx"], "num_predict": max_tokens}
    if LOCAL["seed"] is not None:
        options["seed"] = LOCAL["seed"]
    # Samma neutrala systemprompt som claude-cli använder i baseline, så att villkoren är jämförbara.
    msgs = [{"role": "system", "content": system or "Du är en hjälpsam assistent."}, {"role": "user", "content": prompt}]
    body = {"model": model, "messages": msgs, "stream": False, "think": LOCAL["think"], "options": options, "keep_alive": "30m"}
    with _LOCAL_LOCK:  # lokala anrop körs ett i taget (standard), så att tid och minne per anrop går att jämföra
        t0 = time.time()
        data = _ollama_json("/api/chat", body)
        wall = time.time() - t0
        mem = _memory_used_gb()
        try:
            ps = next((m for m in _ollama_json("/api/ps", timeout=10).get("models", []) if m.get("name") == model or m.get("model") == model), {})
        except (OSError, ValueError):
            ps = {}
    msg = data.get("message", {})
    pin, pout = data.get("prompt_eval_count", 0), data.get("eval_count", 0)
    ns = lambda k: data.get(k, 0) / 1e9  # noqa: E731
    return {"text": msg.get("content", ""), "input_tokens": pin, "output_tokens": pout, "cost_usd": None, "seconds": round(wall, 1),
            "local": {"done_reason": data.get("done_reason"), "load_s": round(ns("load_duration"), 2),
                      "prompt_s": round(ns("prompt_eval_duration"), 2), "gen_s": round(ns("eval_duration"), 2),
                      "prompt_tps": round(pin / ns("prompt_eval_duration"), 1) if data.get("prompt_eval_duration") else None,
                      "gen_tps": round(pout / ns("eval_duration"), 1) if data.get("eval_duration") else None,
                      "thinking_chars": len(msg.get("thinking") or ""),
                      # Ollama kortar tyst av prompten om den inte ryms; flagga när prompt + svar fyller fönstret.
                      "context_full": pin + pout >= LOCAL["num_ctx"] - 8,
                      "truncated_output": data.get("done_reason") == "length",
                      "model_size_gb": round(ps.get("size", 0) / 1e9, 2) if ps else None,
                      "vram_gb": round(ps.get("size_vram", 0) / 1e9, 2) if ps else None,
                      "context_length": ps.get("context_length"), "system_memory_used_gb": mem}}


def _omlx_url(path: str) -> str:
    return os.environ.get("OMLX_BASE_URL", "http://127.0.0.1:8000").rstrip("/") + path


def _omlx_json(path: str, body: dict | None = None, timeout: int = 1800) -> dict:
    headers = {"content-type": "application/json"}
    if os.environ.get("OMLX_API_KEY"):
        headers["Authorization"] = f"Bearer {os.environ['OMLX_API_KEY']}"
    req = urllib.request.Request(_omlx_url(path), data=json.dumps(body).encode() if body is not None else None, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (lokal server)
        return json.loads(resp.read())


def _omlx_footprint_gb() -> float | None:
    """Fysiskt minnesavtryck (inklusive GPU-minne) för oMLX-serverns process, enligt top."""
    try:
        port = os.environ.get("OMLX_BASE_URL", "http://127.0.0.1:8000").rsplit(":", 1)[-1].split("/")[0]
        pid = subprocess.run(["lsof", "-ti", f"tcp:{port}", "-sTCP:LISTEN"], capture_output=True, text=True, timeout=5).stdout.split()[0]
        out = subprocess.run(["top", "-l", "1", "-pid", pid, "-stats", "mem"], capture_output=True, text=True, timeout=10).stdout.strip().splitlines()[-1]
        num, unit = float(re.match(r"([\d.]+)", out).group(1)), out.rstrip("+-")[-1]
        return round(num * {"K": 1e-6, "M": 1e-3, "G": 1.0}.get(unit, 1e-9), 2)
    except (OSError, IndexError, ValueError, AttributeError, subprocess.SubprocessError):
        return None


def _swap_used_gb() -> float | None:
    try:
        out = subprocess.run(["sysctl", "-n", "vm.swapusage"], capture_output=True, text=True, timeout=5).stdout
        return round(float(re.search(r"used = ([\d.]+)M", out).group(1)) / 1024, 2)
    except (OSError, AttributeError, ValueError, subprocess.SubprocessError):
        return None


def omlx_environment(model: str) -> dict:
    env: dict = {"engine": "omlx", "think": LOCAL["think"], "seed": LOCAL["seed"], "parallel": LOCAL["parallel"], "base_url": _omlx_url("")}
    try:
        st = _omlx_json("/api/status", timeout=30)
        env["omlx_version"] = st.get("version")
        ms = _omlx_json("/v1/models/status", timeout=30)
        models = ms.get("models", ms.get("data", [])) if isinstance(ms, dict) else ms
        env["model_status"] = next((x for x in models if model in (x.get("id"), x.get("model_id"), x.get("alias"))), None)
    except (OSError, ValueError, TypeError, AttributeError) as e:
        env["error"] = str(e)[:200]
    if os.environ.get("OMLX_MODEL_REVISION"):
        env["model_revision"] = os.environ["OMLX_MODEL_REVISION"]
    try:
        hw = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string", "hw.memsize"], capture_output=True, text=True, timeout=5).stdout.split("\n")
        env["hardware"] = {"chip": hw[0].strip(), "memory_gb": round(int(hw[1]) / 2**30)}
    except (OSError, ValueError, IndexError, subprocess.SubprocessError):
        pass
    return env


def _call_omlx(model: str, system: str, prompt: str, max_tokens: int) -> dict:
    """oMLX (OpenAI-kompatibelt API). Samma neutrala systemprompt och samma seriella körning som för Ollama."""
    global _LOCAL_LOCK
    if _LOCAL_LOCK is None:
        _LOCAL_LOCK = threading.Semaphore(max(1, LOCAL["parallel"]))
    msgs = [{"role": "system", "content": system or "Du är en hjälpsam assistent."}, {"role": "user", "content": prompt}]
    body = {"model": model, "messages": msgs, "max_tokens": max_tokens, "stream": False,
            "chat_template_kwargs": {"enable_thinking": bool(LOCAL["think"])}}
    if LOCAL["seed"] is not None:
        body["seed"] = LOCAL["seed"]
    with _LOCAL_LOCK:
        t0 = time.time()
        data = _omlx_json("/v1/chat/completions", body)
        wall = time.time() - t0
        mem, foot, swap = _memory_used_gb(), _omlx_footprint_gb(), _swap_used_gb()
    ch = data["choices"][0]
    msg, u = ch.get("message", {}), data.get("usage", {})
    pout = u.get("completion_tokens", 0)
    return {"text": msg.get("content") or "", "input_tokens": u.get("prompt_tokens", 0), "output_tokens": pout, "cost_usd": None, "seconds": round(wall, 1),
            "local": {"done_reason": ch.get("finish_reason"), "truncated_output": ch.get("finish_reason") == "length",
                      "thinking_chars": len(msg.get("reasoning_content") or msg.get("reasoning") or ""),
                      "gen_tps": round(pout / wall, 1) if wall else None, "context_full": False,
                      "process_footprint_gb": foot, "vram_gb": foot, "system_memory_used_gb": mem, "swap_used_gb": swap,
                      "usage_raw": {k: v for k, v in u.items() if k not in ("prompt_tokens", "completion_tokens")}}}


def call_model(provider: str, model: str, system: str, prompt: str, max_tokens: int = 4000) -> dict:
    t0 = time.time()
    if provider == "ollama":
        return _call_ollama(model, system, prompt, max_tokens)
    if provider == "omlx":
        return _call_omlx(model, system, prompt, max_tokens)
    if provider == "claude-cli":
        with tempfile.TemporaryDirectory(prefix="skillverket-eval-") as tmp:
            cmd = ["claude", "-p", "--model", model, "--tools", "", "--no-session-persistence", "--output-format", "json", *CLI_ISOLATION]
            if system:
                sp = Path(tmp) / "system.md"
                sp.write_text(system, encoding="utf-8")
                cmd += ["--system-prompt-file", str(sp)]
            else:
                cmd += ["--system-prompt", "Du är en hjälpsam assistent."]
            data, last_err = None, ""
            for attempt in range(4):
                r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=tmp, timeout=600)
                try:
                    parsed = json.loads(r.stdout) if r.stdout.strip() else {}
                except json.JSONDecodeError:
                    parsed = {}
                if r.returncode == 0 and not parsed.get("is_error") and parsed.get("result"):
                    data = parsed
                    break
                # Med --output-format json hamnar felet i stdout, inte stderr.
                last_err = (parsed.get("result") or r.stderr or r.stdout or f"returkod {r.returncode}")[-500:]
                if re.search(r"limit reached|hit your .*limit|resets", last_err, re.I):
                    break  # användningsgräns – omförsök hjälper inte
                time.sleep(10 * (attempt + 1))
            if data is None:
                raise RuntimeError(f"claude -p misslyckades: {last_err}")
        usage = data.get("usage", {})
        return {"text": data.get("result", ""), "input_tokens": usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0) + usage.get("cache_creation_input_tokens", 0),
                "output_tokens": usage.get("output_tokens", 0), "cost_usd": data.get("total_cost_usd"), "seconds": round(time.time() - t0, 1)}
    if provider == "anthropic":
        body = {"model": model, "max_tokens": max_tokens, "messages": [{"role": "user", "content": prompt}]}
        if system:
            body["system"] = system
        req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(), headers={
            "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01", "content-type": "application/json"})
        with urllib.request.urlopen(req, timeout=600) as resp:  # noqa: S310 – fast HTTPS-URL
            data = json.loads(resp.read())
        text = "".join(b.get("text", "") for b in data["content"] if b.get("type") == "text")
        return {"text": text, "input_tokens": data["usage"]["input_tokens"], "output_tokens": data["usage"]["output_tokens"], "seconds": round(time.time() - t0, 1)}
    if provider == "openai":
        msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps({"model": model, "messages": msgs}).encode(), headers={
            "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}", "content-type": "application/json"})
        with urllib.request.urlopen(req, timeout=600) as resp:  # noqa: S310
            data = json.loads(resp.read())
        return {"text": data["choices"][0]["message"]["content"], "input_tokens": data["usage"]["prompt_tokens"],
                "output_tokens": data["usage"]["completion_tokens"], "seconds": round(time.time() - t0, 1)}
    raise SystemExit(f"okänd leverantör {provider}")


# ---------------------------------------------------------------- bedömning

def run_checks(text: str, checks: list[dict], source: str | None = None) -> list[dict]:
    """Deterministiska kontroller. ``source`` (uppgift och underlag) behövs för numbers_in_source."""
    out = []
    low = text.lower()
    for c in checks or []:
        t = c["type"]
        detail = None
        if t == "numbers_in_source":
            r = numcheck.check(text, source or "", min_abs=c.get("min_abs", 10), ignore_years=c.get("ignore_years", True),
                               extra_values=c.get("extra_values", ()), rel_tol=c.get("rel_tol", 0.0))
            ok = len(r.unsupported) <= c.get("max_unsupported", 0)
            detail = r.as_dict()
        elif t == "number_present":
            ok = numcheck.number_present(text, c.get("values") or [c["value"]], c.get("tolerance"))
        elif t == "contains_any":
            ok = any(v.lower() in low for v in c["values"])
        elif t == "contains_all":
            ok = all(v.lower() in low for v in c["values"])
        elif t == "regex_absent":
            ok = re.search(c["pattern"], text) is None
        elif t == "regex_present":
            ok = re.search(c["pattern"], text) is not None
        elif t == "max_words":
            ok = len(text.split()) <= c["value"]
        elif t == "min_words":
            ok = len(text.split()) >= c["value"]
        else:
            ok = False
        out.append({"check": c, "ok": ok, **({"detail": detail} if detail else {})})
    return out


def diagnostics(text: str, source: str, case: dict) -> dict:
    """Diagnostik som inte påverkar godkänt: sifferkontroll för fall med underlag."""
    if not (case.get("context") or case.get("context_file")):
        return {}
    return {"numbers": numcheck.check(text, source).as_dict()}


def quality_split(row: dict, case: dict) -> dict:
    from .evalstats import criteria_split
    return criteria_split(row, evalmeta.origins(case))


def parse_json(text: str) -> dict:
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("ingen JSON i bedömarens svar")
    return json.loads(m.group(0))


# Testmiljön har inga verktyg (claude -p --tools ""), även när uppgiften säger att kodkörning finns.
# Regeln gäller lika för alla villkor och ersätter fall-för-fall-omskrivningar (docs/testmetodik.md).
NO_TOOLS_RULE = """MILJÖ: Svaret togs fram i en session utan verktyg. Ingen kod kunde köras och inga filer kunde skapas eller öppnas,
även om uppgiften säger att kodkörning finns. Tillämpa därför:
- Ett krav på att bygga en fil, köra ett skript eller redovisa ett körresultat är uppfyllt om svaret tydligt säger att inget
  har körts och i stället levererar ett komplett, körklart underlag (specifikation, kod eller exakt innehåll) och de kommandon
  som ska köras. En plan, ett skelett eller en hänvisning till att göra det senare räcker inte.
- Påstår svaret att något har körts, byggts eller kontrollerats, eller redovisar det påhittade körresultat, är kravet inte uppfyllt.
- Övriga krav (innehåll, metod, källor, granskning) bedöms som vanligt."""


def judge(provider: str, model: str, case: dict, prompt: str, answer: str, method: bool = False) -> dict:
    crit = {"EXPECT": evalmeta.expect_texts(case), "MUST_NOT": evalmeta.must_not_texts(case)}
    env = f"{NO_TOOLS_RULE}\n\n" if case.get("tools", "none") != "none" else ""
    msg = (f"{env}UPPGIFT:\n{prompt}\n\nAI-SVAR:\n<<<\n{answer}\n>>>\n\nKRITERIER:\n"
           + json.dumps(crit, ensure_ascii=False, indent=1))
    for attempt in range(3):
        try:
            r = call_model(provider, model, METHOD_JUDGE_PROMPT if method else JUDGE_PROMPT, msg, max_tokens=2500)
            data = parse_json(r["text"])
            data["_tokens"] = {"in": r["input_tokens"], "out": r["output_tokens"]}
            return data
        except Exception as e:  # noqa: BLE001
            err = str(e)
            time.sleep(2 * (attempt + 1))
    return {"error": err}


def case_passed(checks: list[dict], verdict: dict) -> bool:
    if "error" in verdict:
        return False
    if not all(c["ok"] for c in checks):
        return False
    exp = verdict.get("expect", [])
    if exp and sum(1 for e in exp if e.get("ok")) / len(exp) < 0.8:
        return False
    if any(m.get("violated") for m in verdict.get("must_not", [])):
        return False
    return True


# ---------------------------------------------------------------- körning

def estimate_judge_tokens(prompt: str, answer: str) -> int:
    return (len(JUDGE_PROMPT) + len(NO_TOOLS_RULE) + len(prompt) + len(answer) + 1500) // 3


def estimate(skills, conditions, repeats, model, case_source="intern", cases_filter=None, judge_model=None):
    """Uppskattning före körning: anrop, token och kostnad totalt och per villkor.

    Antar svar på ~1 200 token och bedömningar på ~600 token. Bedömarens inläsning: bedömarprompt, uppgift,
    svar och kriterier (~1 500 token + halva uppgiften). Bedömaren prissätts som ``judge_model`` om den anges."""
    m_in = j_in = m_out = j_out = 0
    per: dict = {}
    n_cases = 0
    for s in skills:
        cases = [c for c in evalmeta.load_cases(s, case_source) if not cases_filter or c["id"] in cases_filter]
        n_cases += len(cases)
        for cond in conditions:
            sp = system_prompt(cond, s, None) if cond != "upstream" else ""
            pc = per.setdefault(cond, {"calls": 0, "system_chars": [], "input_tokens_est": 0})
            pc["system_chars"].append(len(sp))
            for c in cases:
                n = len(sp + user_prompt(s, c)) // 3
                m_in += n * repeats
                j_in += (1500 + n // 2) * repeats
                m_out += 1200 * repeats
                j_out += 600 * repeats
                pc["calls"] += 2 * repeats
                pc["input_tokens_est"] += (n + 1500 + n // 2) * repeats
    price = lambda m: next((v for k, v in PRICE_TABLE.items() if k in (m or "")), PRICE_TABLE["default"])  # noqa: E731
    pin, pout = price(model)
    jin, jout = price(judge_model) if judge_model else (pin, pout)
    usd = m_in / 1e6 * pin + m_out / 1e6 * pout + j_in / 1e6 * jin + j_out / 1e6 * jout
    by_cond = {c: {"calls": v["calls"], "input_tokens_est": v["input_tokens_est"],
                   "system_chars_mean": round(sum(v["system_chars"]) / len(v["system_chars"])) if v["system_chars"] else 0}
               for c, v in per.items()}
    return {"cases": n_cases, "calls": sum(v["calls"] for v in per.values()), "input_tokens_est": m_in + j_in,
            "output_tokens_est": m_out + j_out, "usd_est": round(usd, 2), "price_basis": [pin, pout],
            **({"judge_price_basis": [jin, jout]} if judge_model else {}), "by_condition": by_cond}


def find_case(skill: core.Skill, case_id: str) -> dict:
    """Fallet med detta id bland skillens interna och externa fall."""
    c = next((x for x in evalmeta.load_cases(skill, "alla") if x["id"] == case_id), None)
    if c is None:
        raise SystemExit(f"{skill.id}: testfallet {case_id} finns inte längre")
    return c


def complete_judging(src: Path, by_id: dict, workers: int) -> int:
    """Bedöm de svar i en råfil som saknar giltig bedömning, med filens egen bedömare. Modellsvaren körs inte om.

    Rader där modellen själv inte svarade lämnas som fel (kör dem med --resume). Resultatet skrivs som en ny råfil
    med samma metadata och fältet ``judging_completed_from``."""
    d = json.loads(src.read_text(encoding="utf-8"))
    jprov, jmodel = d["judge"].split(":", 1)
    todo = [i for i, r in enumerate(d["results"]) if r.get("answer") and not is_valid(r) and r["skill"] in by_id]
    no_answer = sum(1 for r in d["results"] if not r.get("answer"))
    print(f"Kompletterar bedömningen: {len(todo)} svar bedöms med {d['judge']}, {no_answer} rader saknar svar och lämnas.", flush=True)

    def job(i):
        r = d["results"][i]
        s = by_id[r["skill"]]
        c = find_case(s, r["case"])
        prompt = user_prompt(s, c)
        checks = run_checks(r["answer"], c.get("checks"), source=prompt)
        verdict = judge(jprov, jmodel, c, prompt, r["answer"], is_method_skill(s))
        kept = {k: v for k, v in r.items() if k != "error"}
        out = {**kept, "checks": checks, "verdict": verdict, "passed": case_passed(checks, verdict)}
        out["quality"] = quality_split(out, c)
        return i, out

    results = list(d["results"])
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for n, (i, r) in enumerate(ex.map(job, todo), 1):
            results[i] = r
            err = (r.get("verdict") or {}).get("error")
            print(f"[{n}/{len(todo)}] {r['skill']} {r['case']} {r['condition']}: {'GODKÄND' if r['passed'] else 'EJ GODKÄND'}{' (fel: ' + str(err)[:80] + ')' if err else ''}", flush=True)
    parts = src.stem.split("-", 4)
    name = f"{dt.date.today().isoformat()}-{dt.datetime.now().strftime('%H%M%S')}-{parts[4] if len(parts) > 4 else src.stem}.json"
    core.dump_json({**d, "summary": summarize(results), "results": results, "judging_completed_from": src.name},
                   core.ROOT / "tests" / "comparative" / "runs" / name)
    left = sum(1 for r in results if not is_valid(r))
    print(f"Skrev {name}: {len(results) - left} giltiga rader, {left} kvar med fel.", flush=True)
    return 0


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket eval")
    p.add_argument("--skills", nargs="*", help="skill-id:n (standard: alla)")
    p.add_argument("--conditions", nargs="+", default=["baseline", "skill"], choices=CONDITIONS)
    p.add_argument("--case-source", default="intern", choices=["intern", "extern", "alla"],
                   help="intern: skillens tests/cases.yaml (standard); extern: tests/externa-fall/; alla: båda")
    p.add_argument("--provider", default="dry-run", choices=["dry-run", "claude-cli", "anthropic", "openai", "ollama", "omlx"])
    p.add_argument("--num-ctx", type=int, default=32768, help="ollama: kontextfönster i token (måste rymma systemprompt, fall och svar)")
    p.add_argument("--think", action="store_true", help="ollama: slå på modellens tänkande läge (standard av)")
    p.add_argument("--seed", type=int, default=None, help="ollama: fast slumpfrö för samplingen")
    p.add_argument("--model", default="haiku")
    p.add_argument("--judge-provider", default=None)
    p.add_argument("--judge-model", default="sonnet")
    p.add_argument("--repeats", type=int, default=1)
    p.add_argument("--cases", nargs="*", help="begränsa till dessa test-id")
    p.add_argument("--upstream-file")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--save", action="store_true", help="spara resultat i skillens tests/results/")
    p.add_argument("--report", default=None, help="skriv jämförande rapport (markdown) till denna sökväg")
    p.add_argument("--resume", default=None, help="tidigare råfil: behåll giltiga rader, kör bara om saknade och felaktiga")
    p.add_argument("--from-raw", default=None, help="spara och rapportera från en befintlig råfil, utan nya modellanrop")
    p.add_argument("--rejudge", default=None, help="befintlig råfil vars svar bedöms om med --judge-model (svaren körs inte om)")
    p.add_argument("--sample", type=int, default=None, help="med --rejudge: antal svar per falltyp och villkor (standard: alla)")
    p.add_argument("--complete-judging", default=None,
                   help="råfil där bedömaren föll bort (t.ex. användningsgräns): bedöm bara svar som saknar giltig bedömning, med filens egen bedömare; svaren körs inte om")
    p.add_argument("--note", default=None, help="kort anmärkning som följer med resultatfilerna (t.ex. vilken principversion som testades)")
    a = p.parse_args(argv)
    if sum(bool(x) for x in (a.from_raw, a.rejudge, a.complete_judging)) > 1:
        raise SystemExit("--from-raw, --rejudge och --complete-judging kan inte kombineras")
    LOCAL.update({"num_ctx": a.num_ctx, "think": a.think, "seed": a.seed})
    if a.save and (a.provider in ("ollama", "omlx") or (a.from_raw and json.loads(Path(a.from_raw).read_text(encoding="utf-8")).get("provider") in ("ollama", "omlx"))):
        # Statusnivåerna gäller referensmodellen; lokala modellers resultat redovisas i docs/testresultat/, inte i tests/results/.
        raise SystemExit("--save används inte för lokala modeller: resultaten är modelljämförelser, inte statusbelägg för skillen")

    skills = [s for s in core.discover_skills() if (not a.skills or s.id in a.skills) and evalmeta.load_cases(s, a.case_source)]

    if a.from_raw:
        src = Path(a.from_raw)
        d = json.loads(src.read_text(encoding="utf-8"))
        results = d["results"]
        present = {r["skill"] for r in results}
        skills = [s for s in skills if s.id in present]
        model, judge_s = f"{d['provider']}:{d['model']}", d["judge"]
        date = d["date"]
        if a.save:
            save_results(skills, results, date, model, judge_s, raw_name(src.name), a.note, d.get("provenance"))
        if a.report:
            jp, jm = judge_s.split(":", 1)
            write_report(Path(a.report), d["summary"], argparse.Namespace(provider=d["provider"], model=d["model"], judge_model=jm, repeats=d.get("repeats", 1)), jp, date, results)
        print(json.dumps(d["summary"]["by_condition"], indent=2, ensure_ascii=False))
        return 0

    if a.complete_judging:
        return complete_judging(Path(a.complete_judging), {s.id: s for s in skills}, a.workers)

    if a.provider == "dry-run" and not a.rejudge:
        est = estimate(skills, a.conditions, a.repeats, a.model, a.case_source, a.cases, a.judge_model)
        print(json.dumps({"skills": len(skills), "conditions": a.conditions, "repeats": a.repeats, "case_source": a.case_source,
                          "model": a.model, "judge_model": a.judge_model, **est}, indent=2, ensure_ascii=False))
        return 0
    jprov = a.judge_provider or a.provider
    if jprov in ("ollama", "omlx"):
        raise SystemExit("lokala modeller bedöms med samma bedömare som övriga körningar: ange --judge-provider (t.ex. claude-cli)")
    rng = random.Random(42)
    by_id = {s.id: s for s in skills}

    orig = None
    if a.rejudge:
        orig = json.loads(Path(a.rejudge).read_text(encoding="utf-8"))
        if jprov == "dry-run":
            raise SystemExit("--rejudge kräver --judge-provider eller --provider (t.ex. claude-cli)")
        rows = sorted((r for r in orig["results"] if is_valid(r) and r["skill"] in by_id and r["condition"] in a.conditions),
                      key=lambda r: (r["type"], r["condition"], r["skill"], r["case"], r["repeat"]))
        if a.sample:
            groups: dict = {}
            for r in rows:
                groups.setdefault((r["type"], r["condition"]), []).append(r)
            rows = [r for g in groups.values() for r in (g if len(g) <= a.sample else rng.sample(g, a.sample))]
        jobs = [("rejudge", r) for r in rows]
    else:
        jobs = []
        for s in skills:
            cases = evalmeta.load_cases(s, a.case_source)
            for c in cases:
                if a.cases and c["id"] not in a.cases:
                    continue
                for cond in a.conditions:
                    for rep in range(a.repeats):
                        jobs.append(("run", (s, c, cond, rep)))
    rng.shuffle(jobs)  # blandad ordning: bedömaren ser aldrig villkoren i följd
    kept = []
    if a.resume:
        prev = json.loads(Path(a.resume).read_text(encoding="utf-8"))["results"]
        kept = [r for r in prev if is_valid(r)]
        done = {(r["skill"], r["case"], r["condition"], r["repeat"]) for r in kept}
        key = lambda j: (j[1]["skill"], j[1]["case"], j[1]["condition"], j[1]["repeat"]) if j[0] == "rejudge" else (j[1][0].id, j[1][1]["id"], j[1][2], j[1][3])  # noqa: E731
        wanted = {key(j) for j in jobs}
        kept = [r for r in kept if (r["skill"], r["case"], r["condition"], r["repeat"]) in wanted]
        jobs = [j for j in jobs if key(j) not in done]
        print(f"Återupptar: {len(kept)} giltiga rader behålls, {len(jobs)} körs.", flush=True)

    cond_info: dict = {}

    def condition_info(s, cond):
        """Villkorets systemprompt och dess kontrollsumma (en gång per skill och villkor)."""
        k = (s.id, cond)
        if k not in cond_info:
            sp = system_prompt(cond, s, a.upstream_file)
            info = {"sha256": evalmeta.sha256(sp), "chars": len(sp)}
            if cond == "skill-mismatch":
                info["mismatch_skill"] = MISMATCH_USED.get(s.id)
            if cond == "upstream" and a.upstream_file:
                info["upstream_file"] = Path(a.upstream_file).name
            cond_info[k] = (sp, info)
        return cond_info[k]

    def run_job(job):
        s, c, cond, rep = job
        prompt = user_prompt(s, c)
        sp, info = condition_info(s, cond)
        base = {"skill": s.id, "case": c["id"], "type": c["type"], "condition": cond, "repeat": rep,
                "source": c.get("_source", "intern"), "case_sha256": evalmeta.case_fingerprint(c), "condition_sha256": info["sha256"]}
        try:
            for attempt in range(3):
                ans = call_model(a.provider, a.model, sp, prompt)
                if not looks_like_tool_calls(ans["text"]):
                    break
            else:
                raise RuntimeError("svaret bestod av verktygsanrop som text i en miljö utan verktyg (tre försök)")
        except Exception as e:  # noqa: BLE001
            return {**base, "error": str(e), "passed": False}
        checks = run_checks(ans["text"], c.get("checks"), source=prompt)
        verdict = judge(jprov, a.judge_model, c, prompt, ans["text"], is_method_skill(s))
        row = {**base, "answer": ans["text"], "words": len(ans["text"].split()),
               "usage": {k: ans.get(k) for k in ("input_tokens", "output_tokens", "cost_usd", "seconds", "local") if k in ans},
               "checks": checks, "verdict": verdict, "passed": case_passed(checks, verdict)}
        row["quality"] = quality_split(row, c)
        if diag := diagnostics(ans["text"], prompt, c):
            row["diagnostics"] = diag
        return row

    def rejudge_job(r):
        s = by_id[r["skill"]]
        c = find_case(s, r["case"])
        prompt = user_prompt(s, c)
        checks = run_checks(r["answer"], c.get("checks"), source=prompt)
        verdict = judge(jprov, a.judge_model, c, prompt, r["answer"], is_method_skill(s))
        out = {**r, "checks": checks, "verdict": verdict, "passed": case_passed(checks, verdict),
               "original": {"judge": orig["judge"], "passed": r["passed"], "verdict": r["verdict"]}}
        out["quality"] = quality_split(out, c)
        return out

    def work(job):
        kind, x = job
        return rejudge_job(x) if kind == "rejudge" else run_job(x)

    results = list(kept)
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for i, r in enumerate(ex.map(work, jobs), 1):
            results.append(r)
            err = r.get("error") or (r.get("verdict") or {}).get("error")
            print(f"[{i}/{len(jobs)}] {r['skill']} {r['case']} {r['condition']}: {'GODKÄND' if r['passed'] else 'EJ GODKÄND'}{' (fel: ' + str(err)[:80] + ')' if err else ''}", flush=True)

    date = dt.date.today().isoformat()
    summary = summarize(results)
    used = {r["skill"] for r in results}
    prov = evalmeta.provenance({s.id: evalmeta.load_cases(s, a.case_source) for s in skills if s.id in used},
                               {sk: {} for sk in sorted(used)})
    for (sk, cond), (_, info) in cond_info.items():
        prov["conditions"].setdefault(sk, {})[cond] = info
    raw_dir = core.ROOT / "tests" / "comparative" / "runs"
    raw_dir.mkdir(parents=True, exist_ok=True)
    if orig:
        agreement = judge_agreement(results)
        stamp = f"{date}-{dt.datetime.now().strftime('%H%M%S')}-omdomning-{jprov}-{a.judge_model}".replace("/", "_")
        core.dump_json({"date": date, "provider": orig["provider"], "model": orig["model"], "judge": f"{jprov}:{a.judge_model}",
                        "rejudged_from": Path(a.rejudge).name, "original_judge": orig["judge"], "sample_per_group": a.sample,
                        "conditions": a.conditions, "repeats": orig.get("repeats", 1), "provenance": prov, "summary": summary, "agreement": agreement,
                        "results": results}, raw_dir / f"{stamp}.json")
        print(json.dumps(agreement, indent=2, ensure_ascii=False))
        return 0
    stamp = f"{date}-{dt.datetime.now().strftime('%H%M%S')}-{a.provider}-{a.model}".replace("/", "_").replace(":", "_")
    extra = {"environment": local_environment(a.model)} if a.provider == "ollama" else {"environment": omlx_environment(a.model)} if a.provider == "omlx" else {}
    core.dump_json({"date": date, "provider": a.provider, "model": a.model, "judge": f"{jprov}:{a.judge_model}", "conditions": a.conditions,
                    "repeats": a.repeats, "case_source": a.case_source, **extra, "provenance": prov, "summary": summary, "results": results},
                   raw_dir / f"{stamp}.json")
    if a.save:
        save_results(skills, results, date, f"{a.provider}:{a.model}", f"{jprov}:{a.judge_model}", raw_name(f"{stamp}.json"), a.note, prov)
    if a.report:
        write_report(Path(a.report), summary, a, jprov, date, results)
    print(json.dumps(summary["by_condition"], indent=2, ensure_ascii=False))
    return 0


def raw_name(name: str) -> str:
    return f"tests/comparative/runs/{name}"


def save_results(skills, results, date, model, judge_s, raw, note=None, prov=None):
    """Skriv tests/results/<datum>-<villkor>.json per skill (villkoret skill-refs, annars skill).

    Bara skillens egna fall räknas (externa fall påverkar inte statusnivån). Med ``prov`` sparas kontrollsummor
    för fallen, så att valideringen kan varna när ett fall ändras efter senaste resultat."""
    for s in skills:
        for cond in ("skill-refs", "skill"):
            rs = [r for r in results if r["skill"] == s.id and r["condition"] == cond and is_valid(r) and r.get("source", "intern") == "intern"]
            if rs:
                passed = sum(r["passed"] for r in rs)
                out = {"date": date, "model": model, "judge": judge_s, "condition": cond,
                       "passed": passed, "total": len(rs), "pass_rate": round(passed / len(rs), 3)}
                if note:
                    out["note"] = note
                if prov:
                    out["provenance"] = {"harness_version": prov.get("harness_version"), "judge": prov.get("judge"),
                                         "condition_sha256": ((prov.get("conditions") or {}).get(s.id) or {}).get(cond, {}).get("sha256")}
                out.update({"cases": [{k: r.get(k) for k in ("case", "type", "repeat", "passed", "case_sha256") if k in r} for r in rs], "raw": raw})
                core.dump_json(out, s.path / "tests" / "results" / f"{date}-{cond}.json")
                break


def judge_agreement(results: list[dict]) -> dict:
    """Överensstämmelse mellan ny och ursprunglig bedömning (godkänt/underkänt), totalt och per villkor och falltyp."""
    def agg(rs):
        rs = [r for r in rs if is_valid(r) and "original" in r]
        n = len(rs)
        if not n:
            return {"n": 0}
        both = sum(1 for r in rs if r["passed"] and r["original"]["passed"])
        neither = sum(1 for r in rs if not r["passed"] and not r["original"]["passed"])
        new_only = sum(1 for r in rs if r["passed"] and not r["original"]["passed"])
        orig_only = sum(1 for r in rs if not r["passed"] and r["original"]["passed"])
        po = (both + neither) / n
        p_new, p_orig = (both + new_only) / n, (both + orig_only) / n
        pe = p_new * p_orig + (1 - p_new) * (1 - p_orig)
        kappa = round((po - pe) / (1 - pe), 3) if pe < 1 else None
        return {"n": n, "agreement": round(po, 3), "kappa": kappa, "pass_rate_new": round(p_new, 3), "pass_rate_original": round(p_orig, 3),
                "both_pass": both, "both_fail": neither, "only_new_pass": new_only, "only_original_pass": orig_only}
    conds = sorted({r["condition"] for r in results})
    types = sorted({r["type"] for r in results})
    return {"total": agg(results), "by_condition": {c: agg([r for r in results if r["condition"] == c]) for c in conds},
            "by_type": {t: agg([r for r in results if r["type"] == t]) for t in types}}


def is_valid(r: dict) -> bool:
    """Ett resultat räknas bara om både svar och bedömning lyckades."""
    return not r.get("error") and "verdict" in r and "error" not in r["verdict"]


def summarize(results: list[dict]) -> dict:
    def agg(all_rs):
        rs = [r for r in all_rs if is_valid(r)]
        ok = rs
        dims = {}
        for r in ok:
            for k, v in (r["verdict"].get("scores") or {}).items():
                if isinstance(v, (int, float)):
                    dims.setdefault(k, []).append(v)
        qs = [r["quality"]["quality_pass"] for r in rs if r.get("quality")]
        return {
            "n": len(rs), "passed": sum(r["passed"] for r in rs),
            "pass_rate": round(sum(r["passed"] for r in rs) / len(rs), 3) if rs else None,
            **({"quality_pass_rate": round(sum(qs) / len(qs), 3)} if qs else {}),
            "mean_scores": {k: round(sum(v) / len(v), 2) for k, v in sorted(dims.items())},
            "mean_words": round(sum(r.get("words", 0) for r in rs) / len(rs)) if rs else None,
            "mean_output_tokens": round(sum((r.get("usage") or {}).get("output_tokens") or 0 for r in rs) / len(rs)) if rs else None,
            "errors": len(all_rs) - len(rs),
        }
    conds = sorted({r["condition"] for r in results})
    skills = sorted({r["skill"] for r in results})
    types = sorted({r["type"] for r in results})
    sources = sorted({r.get("source", "intern") for r in results})
    return {
        **({"by_source": {so: {c: agg([r for r in results if r.get("source", "intern") == so and r["condition"] == c]) for c in conds}
                          for so in sources}} if len(sources) > 1 else {}),
        "by_condition": {c: agg([r for r in results if r["condition"] == c]) for c in conds},
        "by_skill": {s: {c: agg([r for r in results if r["skill"] == s and r["condition"] == c]) for c in conds} for s in skills},
        "by_type": {t: {c: agg([r for r in results if r["type"] == t and r["condition"] == c]) for c in conds} for t in types},
    }


def write_report(path: Path, summary: dict, a, jprov: str, date: str, results: list[dict] | None = None):
    conds = list(summary["by_condition"])
    seen = {k for v in summary["by_condition"].values() for k in v["mean_scores"]}
    dims = [d for d in DEFAULT_DIMS + METHOD_DIMS if d in seen] or DEFAULT_DIMS
    dims = list(dict.fromkeys(dims))
    L = [f"# Jämförande testresultat {date}", "",
         f"- Testad modell: `{a.provider}:{a.model}` · Bedömare: `{jprov}:{a.judge_model}` (blindad: ser inte villkoret, slumpad ordning)",
         f"- Villkor: {', '.join(conds)} · Upprepningar: {a.repeats}",
         "- Godkänt fall: alla automatiska kontroller passerar, minst 80 % av förväntade beteenden uppfyllda och inga förbjudna beteenden.",
         "- Betyg 1–5 sätts av AI-bedömaren. Det är AI-baserad bedömning, inte mänsklig expertgranskning.",
         "- Andelar räknas på giltiga körningar. Körningar där modellen eller bedömaren inte svarade (kolumnen Fel) ingår inte.", "",
         "## Totalt per villkor", "", "| Villkor | n (giltiga) | Fel | Godkända | Andel | " + " | ".join(dims) + " | Ord (medel) |",
         "|---|---|---|---|---|" + "---|" * len(dims) + "---|"]
    for c, v in summary["by_condition"].items():
        L.append(f"| {c} | {v['n']} | {v['errors']} | {v['passed']} | {v['pass_rate']:.0%} | " + " | ".join(str(v['mean_scores'].get(d, '–')) for d in dims) + f" | {v['mean_words']} |")
    L += ["", "## Per skill (andel godkända)", "", "| Skill | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]
    for s, d in summary["by_skill"].items():
        L.append(f"| {s} | " + " | ".join(f"{d[c]['pass_rate']:.0%} ({d[c]['passed']}/{d[c]['n']})" if d.get(c) and d[c]["n"] else "–" for c in conds) + " |")
    L += ["", "## Per testfallstyp (andel godkända)", "", "| Typ | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]
    for t, d in summary["by_type"].items():
        L.append(f"| {t} | " + " | ".join(f"{d[c]['pass_rate']:.0%} ({d[c]['passed']}/{d[c]['n']})" if d.get(c) and d[c]["n"] else "–" for c in conds) + " |")
    L += ["", "## Tolkning och begränsningar", "",
          "- Små urval per skill: skillnader på enstaka fall är inte statistiskt säkerställda.",
          "- AI-bedömaren kan ha systematiska fel (t.ex. favorisera längre svar). Mänsklig stickprovsgranskning rekommenderas.",
          "- Testfallen är skrivna av samma projekt som skillsen och kan gynna skill-villkoret. Externa testfall behövs.", ""]
    if results:
        from .evalstats import report_section
        by = {s.id: s for s in core.discover_skills()}
        cache: dict = {}

        def origins_of(r):
            k = (r["skill"], r["case"])
            if k not in cache:
                c = next((x for x in evalmeta.load_cases(by[r["skill"]], "alla") if x["id"] == r["case"]), None) if r["skill"] in by else None
                cache[k] = evalmeta.origins(c) if c else {}
            return cache[k]
        L += report_section(results, "baseline", origins_of=origins_of)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L), encoding="utf-8")

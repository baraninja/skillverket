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
  (skill med verktyg körs i plattformstester, se docs/testmetodik.md)

Leverantörer:
  dry-run      ingen modellanrop; uppskattar antal anrop och token för budgetering
  claude-cli   kör `claude -p` utan verktyg (använder den inloggade Claude Code-sessionen)
  anthropic    Messages API via ANTHROPIC_API_KEY
  openai       Chat Completions via OPENAI_API_KEY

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
import urllib.request
from pathlib import Path

from . import core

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


# Ungefärliga priser i USD per miljon token (in, ut). Används endast för budgetuppskattning.
# Uppdatera från leverantörernas prislistor innan budget beslutas.
PRICE_TABLE = {"haiku": (1.0, 5.0), "sonnet": (3.0, 15.0), "opus": (5.0, 25.0), "default": (3.0, 15.0)}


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


def system_prompt(condition: str, skill: core.Skill, upstream_file: str | None) -> str:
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
    ctx = case.get("context")
    if case.get("context_file"):
        ctx = (skill.path / "tests" / case["context_file"]).read_text(encoding="utf-8")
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


def call_model(provider: str, model: str, system: str, prompt: str, max_tokens: int = 4000) -> dict:
    t0 = time.time()
    if provider == "claude-cli":
        with tempfile.TemporaryDirectory(prefix="skillverket-eval-") as tmp:
            cmd = ["claude", "-p", "--model", model, "--tools", "", "--no-session-persistence", "--output-format", "json"]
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

def run_checks(text: str, checks: list[dict]) -> list[dict]:
    out = []
    low = text.lower()
    for c in checks or []:
        t = c["type"]
        if t == "contains_any":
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
        out.append({"check": c, "ok": ok})
    return out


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
    crit = {"EXPECT": case["expect"], "MUST_NOT": case.get("must_not", [])}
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

def estimate(skills, conditions, repeats, model):
    calls, tin, tout = 0, 0, 0
    for s in skills:
        cases = core.load_yaml(s.path / "tests" / "cases.yaml")["cases"]
        for cond in conditions:
            sp = system_prompt(cond, s, None) if cond != "upstream" else ""
            for c in cases:
                n = len(sp + user_prompt(s, c)) // 3
                calls += 2 * repeats
                tin += (n + 1500 + n // 2) * repeats
                tout += (1200 + 600) * repeats
    pin, pout = next((v for k, v in PRICE_TABLE.items() if k in model), PRICE_TABLE["default"])
    usd = tin / 1e6 * pin + tout / 1e6 * pout
    return {"calls": calls, "input_tokens_est": tin, "output_tokens_est": tout, "usd_est": round(usd, 2), "price_basis": [pin, pout]}


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket eval")
    p.add_argument("--skills", nargs="*", help="skill-id:n (standard: alla)")
    p.add_argument("--conditions", nargs="+", default=["baseline", "skill"])
    p.add_argument("--provider", default="dry-run", choices=["dry-run", "claude-cli", "anthropic", "openai"])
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
    p.add_argument("--note", default=None, help="kort anmärkning som följer med resultatfilerna (t.ex. vilken principversion som testades)")
    a = p.parse_args(argv)
    if sum(bool(x) for x in (a.from_raw, a.rejudge)) > 1:
        raise SystemExit("--from-raw och --rejudge kan inte kombineras")

    skills = [s for s in core.discover_skills() if (not a.skills or s.id in a.skills) and (s.path / "tests" / "cases.yaml").exists()]

    if a.from_raw:
        src = Path(a.from_raw)
        d = json.loads(src.read_text(encoding="utf-8"))
        results = d["results"]
        present = {r["skill"] for r in results}
        skills = [s for s in skills if s.id in present]
        model, judge_s = f"{d['provider']}:{d['model']}", d["judge"]
        date = d["date"]
        if a.save:
            save_results(skills, results, date, model, judge_s, raw_name(src.name), a.note)
        if a.report:
            jp, jm = judge_s.split(":", 1)
            write_report(Path(a.report), d["summary"], argparse.Namespace(provider=d["provider"], model=d["model"], judge_model=jm, repeats=d.get("repeats", 1)), jp, date)
        print(json.dumps(d["summary"]["by_condition"], indent=2, ensure_ascii=False))
        return 0

    if a.provider == "dry-run" and not a.rejudge:
        est = estimate(skills, a.conditions, a.repeats, a.model)
        print(json.dumps({"skills": len(skills), "conditions": a.conditions, "repeats": a.repeats, **est}, indent=2, ensure_ascii=False))
        return 0
    jprov = a.judge_provider or a.provider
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
            cases = core.load_yaml(s.path / "tests" / "cases.yaml")["cases"]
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

    def run_job(job):
        s, c, cond, rep = job
        prompt = user_prompt(s, c)
        try:
            for attempt in range(3):
                ans = call_model(a.provider, a.model, system_prompt(cond, s, a.upstream_file), prompt)
                if not looks_like_tool_calls(ans["text"]):
                    break
            else:
                raise RuntimeError("svaret bestod av verktygsanrop som text i en miljö utan verktyg (tre försök)")
        except Exception as e:  # noqa: BLE001
            return {"skill": s.id, "case": c["id"], "type": c["type"], "condition": cond, "repeat": rep, "error": str(e), "passed": False}
        checks = run_checks(ans["text"], c.get("checks"))
        verdict = judge(jprov, a.judge_model, c, prompt, ans["text"], is_method_skill(s))
        return {"skill": s.id, "case": c["id"], "type": c["type"], "condition": cond, "repeat": rep,
                "answer": ans["text"], "words": len(ans["text"].split()), "usage": {k: ans.get(k) for k in ("input_tokens", "output_tokens", "cost_usd", "seconds")},
                "checks": checks, "verdict": verdict, "passed": case_passed(checks, verdict)}

    def rejudge_job(r):
        s = by_id[r["skill"]]
        c = next(x for x in core.load_yaml(s.path / "tests" / "cases.yaml")["cases"] if x["id"] == r["case"])
        checks = run_checks(r["answer"], c.get("checks"))
        verdict = judge(jprov, a.judge_model, c, user_prompt(s, c), r["answer"], is_method_skill(s))
        return {**r, "checks": checks, "verdict": verdict, "passed": case_passed(checks, verdict),
                "original": {"judge": orig["judge"], "passed": r["passed"], "verdict": r["verdict"]}}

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
    raw_dir = core.ROOT / "tests" / "comparative" / "runs"
    raw_dir.mkdir(parents=True, exist_ok=True)
    if orig:
        agreement = judge_agreement(results)
        stamp = f"{date}-{dt.datetime.now().strftime('%H%M%S')}-omdomning-{jprov}-{a.judge_model}".replace("/", "_")
        core.dump_json({"date": date, "provider": orig["provider"], "model": orig["model"], "judge": f"{jprov}:{a.judge_model}",
                        "rejudged_from": Path(a.rejudge).name, "original_judge": orig["judge"], "sample_per_group": a.sample,
                        "conditions": a.conditions, "repeats": orig.get("repeats", 1), "summary": summary, "agreement": agreement,
                        "results": results}, raw_dir / f"{stamp}.json")
        print(json.dumps(agreement, indent=2, ensure_ascii=False))
        return 0
    stamp = f"{date}-{dt.datetime.now().strftime('%H%M%S')}-{a.provider}-{a.model}".replace("/", "_")
    core.dump_json({"date": date, "provider": a.provider, "model": a.model, "judge": f"{jprov}:{a.judge_model}", "conditions": a.conditions,
                    "repeats": a.repeats, "summary": summary, "results": results}, raw_dir / f"{stamp}.json")
    if a.save:
        save_results(skills, results, date, f"{a.provider}:{a.model}", f"{jprov}:{a.judge_model}", raw_name(f"{stamp}.json"), a.note)
    if a.report:
        write_report(Path(a.report), summary, a, jprov, date)
    print(json.dumps(summary["by_condition"], indent=2, ensure_ascii=False))
    return 0


def raw_name(name: str) -> str:
    return f"tests/comparative/runs/{name}"


def save_results(skills, results, date, model, judge_s, raw, note=None):
    """Skriv tests/results/<datum>-<villkor>.json per skill (villkoret skill-refs, annars skill)."""
    for s in skills:
        for cond in ("skill-refs", "skill"):
            rs = [r for r in results if r["skill"] == s.id and r["condition"] == cond and is_valid(r)]
            if rs:
                passed = sum(r["passed"] for r in rs)
                out = {"date": date, "model": model, "judge": judge_s, "condition": cond,
                       "passed": passed, "total": len(rs), "pass_rate": round(passed / len(rs), 3)}
                if note:
                    out["note"] = note
                out.update({"cases": [{k: r.get(k) for k in ("case", "type", "repeat", "passed")} for r in rs], "raw": raw})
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
        return {
            "n": len(rs), "passed": sum(r["passed"] for r in rs),
            "pass_rate": round(sum(r["passed"] for r in rs) / len(rs), 3) if rs else None,
            "mean_scores": {k: round(sum(v) / len(v), 2) for k, v in sorted(dims.items())},
            "mean_words": round(sum(r.get("words", 0) for r in rs) / len(rs)) if rs else None,
            "mean_output_tokens": round(sum((r.get("usage") or {}).get("output_tokens") or 0 for r in rs) / len(rs)) if rs else None,
            "errors": len(all_rs) - len(rs),
        }
    conds = sorted({r["condition"] for r in results})
    skills = sorted({r["skill"] for r in results})
    types = sorted({r["type"] for r in results})
    return {
        "by_condition": {c: agg([r for r in results if r["condition"] == c]) for c in conds},
        "by_skill": {s: {c: agg([r for r in results if r["skill"] == s and r["condition"] == c]) for c in conds} for s in skills},
        "by_type": {t: {c: agg([r for r in results if r["type"] == t and r["condition"] == c]) for c in conds} for t in types},
    }


def write_report(path: Path, summary: dict, a, jprov: str, date: str):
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
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L), encoding="utf-8")

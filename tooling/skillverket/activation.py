# SPDX-License-Identifier: Apache-2.0
"""Aktiveringstester: väljer modellen rätt skill, fel skill eller ingen? Se docs/aktiveringstester.md.

Två delar:
  valtest      modellen ser skillarnas namn och hela beskrivningar och svarar med ett id eller null.
               Mäter om beskrivningarna går att skilja åt.
  claude-code  pluginen laddas i en isolerad `claude -p`-session och första turen läses av: anropas
               verktyget Skill, och med vilken skill? Claude Code kortar själv beskrivningarna så att de
               ryms, så detta mäter vad användaren faktiskt får.

Två skillistor (--scope): `kategori` (kategorierna för frågans skill och för facit) och `alla`.

Kommandon:
  activation check                                    kontrollera frågorna
  activation facit                                    skriv ut facit för mänsklig granskning (Markdown)
  activation run --part valtest --model <id>          torrkörning med kostnad (standard, inga anrop)
  activation run ... --provider claude-cli --max-usd  kör på riktigt; kostnadstak krävs
  activation compare --file <prov.yaml> --model <id>  jämför nuvarande och omskrivna beskrivningar i Claude Code
  activation report <råfil>                           sammanställ en råfil
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as cf
import datetime as dt
import json
import random
import re
import subprocess
import tempfile
import threading
import unicodedata
from pathlib import Path

from . import core, evalmeta
from .evaluate import CLI_ISOLATION, price_for

ACTIVATION_VERSION = 1
QUESTIONS = core.ROOT / "tests" / "aktivering" / "pilot.yaml"
RUNS = core.ROOT / "tests" / "comparative" / "runs"
PARTS = ("valtest", "claude-code")
SCOPES = ("kategori", "alla")
GOAL_CORRECT, GOAL_FALSE = 0.80, 0.10  # beslutade före första körningen
MAINTAINERS_PLUGIN = "skillverket-forvaltning"
CONTROL_PLUGIN = "kontroll"
# Uppmätt mot en lokal låtsasserver 2026-12-25 (Claude Code 2.1.358, --tools Skill): begäran utöver våra egna rader.
CC_BASE_CHARS = 16000
CC_LISTING_MAX = 28500
CHARS_PER_TOKEN = 3  # samma antagande som evaluate.estimate
OUT_TOKENS = {"valtest": 150, "claude-code": 1000}  # antagande

CHOICE_PROMPT = """Du är en assistent som har tillgång till en samling skills, alltså färdiga arbetssätt för vissa uppgifter.
Nedan står varje skills id och beskrivning. Avgör vilken skill du skulle ladda för att hjälpa användaren med
meddelandet. Ladda ingen skill om uppgiften klaras lika bra utan. Välj högst en.

Svara bara med JSON: {"skill": "<id>"} eller {"skill": null}. Utför inte uppgiften.

SKILLS:
"""
# Frågan ramas in, annars besvarar modellen ibland enkla frågor direkt i stället för att välja.
CHOICE_USER = """<meddelande>
{fraga}
</meddelande>

Vilken skill skulle du ladda för meddelandet ovan? Besvara inte meddelandet. Svara bara med JSON."""


# ---------------------------------------------------------------- frågor

def load(path: Path = QUESTIONS) -> tuple[dict, list[dict]]:
    """Läs frågefilen. Varje fråga får id, typ, facit och delmängd.

    ``urval``: utveckling (får användas när beskrivningar ändras) eller validering (redovisas bara samlat).
    ``cc``: frågan ingår i delen claude-code."""
    data = core.load_yaml(path)
    qs = []
    for i, s in enumerate(data["skills"]):
        sid = s["skill"]
        for n, q in enumerate(s["positiva"], 1):
            val = n == 4 or (n == 3 and i % 2 == 1)
            qs.append({"id": f"{sid}-p{n}", "typ": "positiv", "skill": sid, "fraga": q["fraga"], "ratt": [sid],
                       "godta": q.get("godta", []), "urval": "validering" if val else "utveckling", "cc": n in (1, 4)})
        for n, q in enumerate(s["grannar"], 1):
            qs.append({"id": f"{sid}-g{n}", "typ": "granne", "skill": sid, "fraga": q["fraga"], "ratt": q["ratt"],
                       "godta": q.get("godta", []), "urval": "validering" if n == 2 else "utveckling", "cc": n == 1})
    for n, q in enumerate(data["utan"], 1):
        qs.append({"id": f"utan-{n:02}", "typ": "utan", "skill": None, "kategori": q["kategori"], "fraga": q["fraga"], "ratt": [],
                   "godta": [], "urval": "validering" if n % 5 in (3, 0) else "utveckling", "cc": n <= 6})
    return data, qs


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return " ".join(re.findall(r"[a-z0-9]+", "".join(c for c in s if not unicodedata.combining(c))))


def check(data: dict, qs: list[dict], skills: dict[str, core.Skill], extra: dict[str, str] | None = None) -> list[str]:
    err = []
    cats = {s.category for s in skills.values()}
    if data["kontrollskill"]["id"] in skills:
        err.append("kontrollskillen har samma id som en riktig skill")
    seen = {}
    for q in qs:
        key = _norm(q["fraga"])
        if key in seen:
            err.append(f"{q['id']}: samma fråga som {seen[key]}")
        seen[key] = q["id"]
        for r in q["ratt"] + q["godta"]:
            if r not in skills:
                err.append(f"{q['id']}: okänd skill {r}")
        if q["typ"] == "granne" and q["skill"] in q["ratt"] + q["godta"]:
            err.append(f"{q['id']}: en granne får inte ha utgångsskillen som facit")
        if q["typ"] == "utan" and q["kategori"] not in cats:
            err.append(f"{q['id']}: okänd kategori {q['kategori']}")
        words = key.split()
        for r in (r for r in q["ratt"] if r in skills):
            if f" {_norm(r)} " in f" {key} ":
                err.append(f"{q['id']}: frågan innehåller skillens id {r}")
            desc = f" {_norm(description(skills[r]))} | {_norm((extra or {}).get(r, ''))} "
            for i in range(len(words) - 3):
                gram = " ".join(words[i:i + 4])
                if f" {gram} " in desc:
                    err.append(f"{q['id']}: ordagrant ur beskrivningen av {r}: \"{gram}\"")
    return err


# ---------------------------------------------------------------- skillistor

def description(skill: core.Skill) -> str:
    return " ".join(str(skill.frontmatter["description"]).split())


def categories(q: dict, skills: dict[str, core.Skill]) -> list[str]:
    if q["typ"] == "utan":
        return [q["kategori"]]
    return sorted({skills[s].category for s in [q["skill"], *q["ratt"], *q["godta"]]})


def candidates(q: dict, scope: str, skills: dict[str, core.Skill]) -> list[str]:
    if scope == "alla":
        return sorted(skills)
    cats = set(categories(q, skills))
    return sorted(i for i, s in skills.items() if s.category in cats)


def listing(ids: list[str], control: dict, skills: dict[str, core.Skill], repeat: int) -> str:
    """Namn och hela beskrivningar i en ordning som är fast per upprepning: positionen jämnas ut mellan
    upprepningarna, och samma inledning kan återanvändas i leverantörens cache."""
    rows = [(i, description(skills[i])) for i in ids] + [(control["id"], " ".join(control["description"].split()))]
    random.Random(f"aktivering-{repeat}").shuffle(rows)
    return "\n".join(f"- {i}: {d}" for i, d in rows)


def plugin_dirs(q: dict, scope: str, skills: dict[str, core.Skill], root: Path | None = None) -> list[Path]:
    cats = sorted({s.category for s in skills.values()}) if scope == "alla" else categories(q, skills)
    return [(root or core.ROOT / "plugins") / (MAINTAINERS_PLUGIN if c == "maintainers" else c) for c in cats]


def write_variant(root: Path, overrides: dict[str, str], skills: dict[str, core.Skill]) -> Path:
    """Kopia av alla kategoriplugins där vissa beskrivningar är utbytta. Repots filer ändras inte."""
    import shutil
    for c in sorted({s.category for s in skills.values()}):
        name = MAINTAINERS_PLUGIN if c == "maintainers" else c
        shutil.copytree(core.ROOT / "plugins" / name, root / name)
    for sid, desc in overrides.items():
        f = next(root.glob(f"*/skills/{sid}/SKILL.md"))
        text = f.read_text(encoding="utf-8")
        new, n = re.subn(r"(?m)^description:.*(?:\n[ \t]+.*)*$", lambda _: "description: " + json.dumps(" ".join(desc.split()), ensure_ascii=False), text, count=1)
        if n != 1 or not text.startswith("---"):
            raise ValueError(f"hittar ingen beskrivning i {f}")
        f.write_text(new, encoding="utf-8")
    return root


def write_control_plugin(root: Path, control: dict) -> Path:
    d = root / CONTROL_PLUGIN
    (d / ".claude-plugin").mkdir(parents=True)
    (d / ".claude-plugin" / "plugin.json").write_text(json.dumps({"name": CONTROL_PLUGIN, "version": "1.0.0", "description": "Kontroll"}), encoding="utf-8")
    sk = d / "skills" / control["id"]
    sk.mkdir(parents=True)
    desc = json.dumps(" ".join(control["description"].split()), ensure_ascii=False)
    (sk / "SKILL.md").write_text(f"---\nname: {control['id']}\ndescription: {desc}\n---\n\n# Stadgar för fiskevårdsområde\n", encoding="utf-8")
    return d


# ---------------------------------------------------------------- utfall

def outcome(q: dict, chosen: str | None, control_id: str) -> str:
    """ratt | fel | utebliven | onodig | avstod | kontroll. Inbyggda skills i Claude Code räknas inte som onödig
    aktivering av Skillverket, men som fel när en av våra skills var rätt."""
    if chosen == control_id:
        return "kontroll"
    if q["typ"] == "utan":
        return "onodig" if chosen and not chosen.startswith("inbyggd:") else "avstod"
    if not chosen:
        return "utebliven"
    return "ratt" if chosen in q["ratt"] + q["godta"] else "fel"


def parse_choice(text: str, known: set[str]) -> str | None:
    """Tolka valtestets svar. ValueError om svaret inte går att tolka (räknas som ogiltigt, inte som fel).
    Ett id som inte finns i listan är ett val som modellen har hittat på och räknas som fel."""
    m = re.search(r"\{[^{}]*\}", text)
    if not m:
        raise ValueError("ingen JSON i svaret")
    d = json.loads(m.group(0))
    if "skill" not in d:
        raise ValueError("fältet skill saknas")
    c = d["skill"]
    if c is None or c in ("", "null", "none"):
        return None
    return c if c in known else f"okänd:{str(c)[:60]}"


def parse_stream(lines, ours: set[str]) -> dict:
    """Läs av stream-json från Claude Code: första anropet av verktyget Skill, kostnad och miljö."""
    out = {"chosen": None, "all": [], "cost_usd": None, "mcp": None, "error": None, "usage": {}}
    turn = False
    for line in lines:
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            out["mcp"], out["cli"], out["model"] = len(ev.get("mcp_servers", [])), ev.get("claude_code_version"), ev.get("model")
        elif ev.get("type") == "assistant" and not ev.get("error"):
            turn = True
            for b in ev["message"].get("content", []):
                if b.get("type") == "tool_use" and b.get("name") == "Skill":
                    name = str(b["input"].get("skill", "")).lstrip("/")
                    short = name.rpartition(":")[2]
                    out["all"].append(short if short in ours else f"inbyggd:{name}")
        elif ev.get("type") == "result":
            out["cost_usd"], out["usage"] = ev.get("total_cost_usd"), ev.get("usage") or {}
            # Turgränsen nås alltid när en skill laddas; det är väntat och inget fel.
            if ev.get("is_error") and ev.get("subtype") != "error_max_turns":
                out["error"] = str(ev.get("result") or ev.get("subtype"))[:300]
    out["chosen"] = out["all"][0] if out["all"] else None
    if not turn and not out["error"]:
        out["error"] = "inget svar från modellen"
    return out


# ---------------------------------------------------------------- körning

def jobs(qs: list[dict], part: str, scopes: list[str], repeats: int) -> list[tuple]:
    use = [q for q in qs if q["cc"]] if part == "claude-code" else qs
    return [(q, sc, r) for sc in scopes for r in range(1, repeats + 1) for q in use]


def estimate(js: list[tuple], part: str, model: str, control: dict, skills: dict[str, core.Skill]) -> dict:
    """Kostnad utan cache (tak) och om varje skillista bara läses in en gång till fullt pris (golv)."""
    hi = lo = tokens = 0
    seen = set()
    for q, sc, r in js:
        ids = candidates(q, sc, skills)
        if part == "valtest":
            prefix = len(CHOICE_PROMPT) + len(listing(ids, control, skills, r))
            key = (sc, r, tuple(ids))
        else:
            prefix = CC_BASE_CHARS + min(CC_LISTING_MAX, sum(len(description(skills[i])) + 60 for i in ids))
            key = (sc, tuple(ids))
        pt, qt, ot = prefix // CHARS_PER_TOKEN, len(q["fraga"]) // CHARS_PER_TOKEN, OUT_TOKENS[part]
        p = price_for(model, pt + qt)
        tokens += pt + qt
        hi += (pt * p["write"] + qt * p["in"] + ot * p["out"]) / 1e6
        lo += (pt * (p["read"] if key in seen else p["write"]) + qt * p["in"] + ot * p["out"]) / 1e6
        seen.add(key)
    return {"anrop": len(js), "indatatoken": tokens, "usd_tak": round(hi, 2), "usd_golv": round(lo, 2), "listor": len(seen)}


def call_choice(q, sc, r, model, control, skills) -> dict:
    ids = candidates(q, sc, skills)
    with tempfile.TemporaryDirectory(prefix="skillverket-aktivering-") as tmp:
        sp = Path(tmp) / "system.md"
        sp.write_text(CHOICE_PROMPT + listing(ids, control, skills, r), encoding="utf-8")
        cmd = ["claude", "-p", "--model", model, "--tools", "", "--system-prompt-file", str(sp), "--no-session-persistence",
               "--output-format", "json", *CLI_ISOLATION]
        p = subprocess.run(cmd, input=CHOICE_USER.format(fraga=q["fraga"]), capture_output=True, text=True, cwd=tmp, timeout=300)
    try:
        d = json.loads(p.stdout)
    except json.JSONDecodeError:
        return {"error": (p.stderr or p.stdout or f"returkod {p.returncode}")[-300:]}
    res = {"cost_usd": d.get("total_cost_usd"), "usage": d.get("usage") or {}, "text": str(d.get("result", ""))[:500]}
    if d.get("is_error"):
        return {**res, "error": res["text"] or "fel från claude"}
    try:
        return {**res, "chosen": parse_choice(res["text"], set(ids) | {control["id"]})}
    except ValueError as e:
        return {**res, "error": f"otolkbart svar: {e}"}


def cc_command(model: str, dirs: list[Path]) -> list[str]:
    cmd = ["claude", "-p", "--model", model, "--tools", "Skill", "--max-turns", "1", "--no-session-persistence",
           "--output-format", "stream-json", "--verbose", *CLI_ISOLATION]
    for d in dirs:
        cmd += ["--plugin-dir", str(d)]
    return cmd


def call_cc(q, sc, model, control, skills, root: Path | None = None) -> dict:
    with tempfile.TemporaryDirectory(prefix="skillverket-aktivering-") as tmp:
        ctrl = write_control_plugin(Path(tmp), control)
        cwd = Path(tmp) / "arbete"
        cwd.mkdir()
        p = subprocess.run(cc_command(model, [*plugin_dirs(q, sc, skills, root), ctrl]), input=q["fraga"], capture_output=True, text=True, cwd=cwd, timeout=300)
    res = parse_stream(p.stdout.splitlines(), set(skills) | {control["id"]})
    if res["mcp"]:
        res["error"] = f"sessionen var inte isolerad: {res['mcp']} MCP-servrar"
    return res


def execute(js, part, model, control, skills, max_usd: float, workers: int, roots: dict[str, Path] | None = None) -> tuple[list[dict], bool]:
    """Kör jobben. Med ``roots`` ({variant: pluginrot}) är varje jobb (fråga, lista, upprepning, variant). Stoppar nya anrop när kostnadstaket är nått eller användningsgränsen slår till."""
    rows, lock, stop = [], threading.Lock(), threading.Event()
    spent = [0.0]

    def one(job):
        q, sc, r, *arm = job
        if stop.is_set():
            return
        try:
            res = call_choice(q, sc, r, model, control, skills) if part == "valtest" else call_cc(q, sc, model, control, skills, roots[arm[0]] if arm else None)
        except (OSError, subprocess.SubprocessError) as e:
            res = {"error": f"{type(e).__name__}"}
        err = res.pop("error", None)
        row = {"id": q["id"], "typ": q["typ"], "skill": q["skill"], "urval": q["urval"], "scope": sc, "repeat": r,
               "chosen": res.pop("chosen", None), "error": err, **({"variant": arm[0]} if arm else {}), **res}
        row["utfall"] = "ogiltig" if err else outcome(q, row["chosen"], control["id"])
        with lock:
            rows.append(row)
            spent[0] += row.get("cost_usd") or 0
            if spent[0] >= max_usd or (err and re.search(r"limit reached|hit your .*limit|inte isolerad", err, re.I)):
                stop.set()
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(one, js))
    order = {(j[0]["id"], *j[1:]): i for i, j in enumerate(js)}
    rows.sort(key=lambda x: order[(x["id"], x["scope"], x["repeat"], *([x["variant"]] if "variant" in x else []))])
    # Taket kan nås av de sista anropen. Då är körningen dyrare än taket men fullständig.
    return rows, stop.is_set() and (len(rows) < len(js) or any(r["error"] for r in rows))


# ---------------------------------------------------------------- rapport

def _rate(rows: list[dict], good: str, n_boot: int = 4000) -> dict | None:
    """Medel över frågor (upprepningar vägs ihop först) med 95 % intervall från bootstrap över skills."""
    per: dict = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        per[r["skill"] or r["id"]][r["id"]].append(r["utfall"] == good)
    cl = [[sum(v) / len(v) for v in q.values()] for q in per.values()]
    if not cl:
        return None
    mean = lambda c: sum(map(sum, c)) / sum(map(len, c))  # noqa: E731
    rng = random.Random(20261225)
    bs = sorted(mean([rng.choice(cl) for _ in cl]) for _ in range(n_boot))
    return {"andel": mean(cl), "ki": (bs[int(.025 * n_boot)], bs[int(.975 * n_boot) - 1]), "fragor": sum(map(len, cl))}


def summarize(rows: list[dict]) -> dict:
    out = {}
    for sc in sorted({r["scope"] for r in rows}):
        rs = [r for r in rows if r["scope"] == sc]
        ok = [r for r in rs if r["utfall"] != "ogiltig"]
        sk, no = [r for r in ok if r["typ"] != "utan"], [r for r in ok if r["typ"] == "utan"]
        out[sc] = {"svar": len(rs), "ogiltiga": len(rs) - len(ok), "kontroll": sum(r["utfall"] == "kontroll" for r in ok),
                   "ratt": _rate(sk, "ratt"), "positiv": _rate([r for r in sk if r["typ"] == "positiv"], "ratt"),
                   "granne": _rate([r for r in sk if r["typ"] == "granne"], "ratt"),
                   "fel": _rate(sk, "fel"), "utebliven": _rate(sk, "utebliven"), "onodig": _rate(no, "onodig"),
                   "validering": _rate([r for r in sk if r["urval"] == "validering"], "ratt")}
    return out


def report(raw: dict, qs: list[dict]) -> str:
    by = {q["id"]: q for q in qs}
    f = lambda x: "–" if not x else f"{100 * x['andel']:.0f} % ({100 * x['ki'][0]:.0f}–{100 * x['ki'][1]:.0f})"  # noqa: E731
    L = [f"# Aktiveringstest: {raw['part']}, {raw['model']}, {raw['date']}", "",
         f"Frågefil {raw['provenance']['questions_sha256'][:12]}, commit {str(raw['provenance']['git_commit'])[:12]}. "
         f"Kostnad {raw['cost_usd']:.2f} USD. 95 % konfidensintervall inom parentes, från bootstrap över skills.", ""]
    if raw.get("stopped"):
        L += ["**Körningen stoppades i förtid** (kostnadstak, användningsgräns eller bruten isolering). Resultatet är ofullständigt.", ""]
    s = summarize(raw["results"])
    L += ["| Mått | " + " | ".join(s) + " |", "|---|" + "---|" * len(s)]
    for k, name in (("ratt", "Rätt skill"), ("positiv", "– frågor för skillen"), ("granne", "– nära missar"), ("fel", "Fel skill"),
                    ("utebliven", "Ingen skill fast en behövdes"), ("onodig", "Skill fast ingen behövdes"), ("validering", "Rätt skill, valideringsfrågor")):
        L.append(f"| {name} | " + " | ".join(f(v[k]) for v in s.values()) + " |")
    L.append("| Ogiltiga svar | " + " | ".join(f"{v['ogiltiga']} av {v['svar']}" for v in s.values()) + " |")
    L.append("| Kontrollskillen vald | " + " | ".join(str(v["kontroll"]) for v in s.values()) + " |")
    L += ["", f"Mål, bestämda före körningen: minst {GOAL_CORRECT:.0%} rätt och högst {GOAL_FALSE:.0%} onödig aktivering.".replace("%", " %"), ""]
    for sc, v in s.items():
        if v["ratt"] and v["onodig"]:
            hit = v["ratt"]["andel"] >= GOAL_CORRECT and v["onodig"]["andel"] <= GOAL_FALSE
            L.append(f"- {sc}: {'målen nås' if hit else 'målen nås inte'}" + (". Kontrollskillen valdes, så körningen måste granskas innan resultatet används." if v["kontroll"] else "."))
    # Bara utvecklingsfrågor listas, så att valideringsfrågorna förblir oanvända när beskrivningar skrivs om.
    conf = collections.Counter((r["scope"], "/".join(by[r["id"]]["ratt"]), r["chosen"]) for r in raw["results"]
                               if r["utfall"] == "fel" and r["urval"] == "utveckling" and r["id"] in by)
    if conf:
        L += ["", "## Förväxlingar i utvecklingsfrågorna", "", "| Lista | Rätt | Valdes | Antal svar |", "|---|---|---|---|"]
        L += [f"| {a} | {b} | {c} | {n} |" for (a, b, c), n in conf.most_common(30)]
    return "\n".join(L) + "\n"


def paired_diff(rows: list[dict], good: str, n_boot: int = 4000) -> dict | None:
    """Skillnad ny − nuvarande per fråga. Bootstrap över frågor inom varje skill (för få skills för kluster på skill)."""
    per: dict = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(list)))
    for r in rows:
        if r["utfall"] != "ogiltig":
            per[r["skill"]][r["id"]][r["variant"]].append(r["utfall"] == good)
    m = lambda v: sum(v) / len(v)  # noqa: E731
    strata = [[m(a["ny"]) - m(a["nuvarande"]) for a in q.values() if a["ny"] and a["nuvarande"]] for q in per.values()]
    strata = [s for s in strata if s]
    if not strata:
        return None
    n = sum(map(len, strata))
    rng = random.Random(20261226)
    bs = sorted(sum(sum(rng.choices(s, k=len(s))) for s in strata) / n for _ in range(n_boot))
    return {"diff": sum(map(sum, strata)) / n, "ki": (bs[int(.025 * n_boot)], bs[int(.975 * n_boot) - 1]), "fragor": n}


def compare_report(raw: dict) -> str:
    R = raw["results"]
    pct = lambda rs, u: f"{100 * sum(r['utfall'] == u for r in rs) / len(rs):.0f} %" if rs else "–"  # noqa: E731
    L = [f"# Omskrivna beskrivningar: {raw['model']}, {raw['date']}", "", f"Kostnad {raw['cost_usd']:.2f} USD, {len(R)} svar, "
         f"{sum(r['utfall'] == 'ogiltig' for r in R)} ogiltiga, kontrollskillen vald {sum(r['utfall'] == 'kontroll' for r in R)} gånger."
         + (" **Stoppad i förtid.**" if raw["stopped"] else ""), "",
         "| Lista | Mått | Nuvarande | Ny | Skillnad i procentenheter (95 %) |", "|---|---|---|---|---|"]
    scopes = sorted({r["scope"] for r in R})
    for sc in [*scopes, "båda"]:
        for typ, u, name in (("positiv", "ratt", "Rätt skill, frågor för skillen"), ("granne", "ratt", "Rätt skill, nära missar"), ("utan", "onodig", "Skill fast ingen behövdes")):
            rs = [r for r in R if r["typ"] == typ and sc in (r["scope"], "båda") and r["utfall"] != "ogiltig"]
            d = paired_diff(rs, u)
            L.append(f"| {sc} | {name} | " + " | ".join(pct([r for r in rs if r["variant"] == v], u) for v in ("nuvarande", "ny"))
                     + (f" | {100 * d['diff']:+.0f} ({100 * d['ki'][0]:+.0f} till {100 * d['ki'][1]:+.0f}) |" if d else " | – |"))
    L += ["", "| Skill | Lista | Nuvarande | Ny |", "|---|---|---|---|"]
    for sk in dict.fromkeys(r["skill"] for r in R if r["typ"] == "positiv"):
        for sc in scopes:
            rs = [r for r in R if r["skill"] == sk and r["typ"] == "positiv" and r["scope"] == sc]
            L.append(f"| {sk} | {sc} | " + " | ".join(pct([r for r in rs if r["variant"] == v], "ratt") for v in ("nuvarande", "ny")) + " |")
    wrong = collections.Counter((r["variant"], r["id"], r["chosen"]) for r in R if r["utfall"] in ("fel", "onodig"))
    L += ["", "Fel skill eller onödig aktivering:", ""] + [f"- {a}: {b} → {c} ({n})" for (a, b, c), n in wrong.most_common(30)]
    return "\n".join(L) + "\n"


def answer_key(qs: list[dict]) -> str:
    L = ["# Facit för aktiveringstestet", "", "Granska främst de nära missarna: är rätt skill angiven, och finns det fler som borde godkännas?", "",
         "## Nära missar", "", "| Fråga | Id | Rätt | Godkänns också |", "|---|---|---|---|"]
    row = lambda q: f"| {q['fraga']} | {q['id']} | {', '.join(q['ratt'])} | {', '.join(q['godta']) or '–'} |"  # noqa: E731
    L += [row(q) for q in qs if q["typ"] == "granne"]
    L += ["", "## Frågor som ska aktivera skillen", "", "| Fråga | Id | Rätt | Godkänns också |", "|---|---|---|---|"]
    L += [row(q) for q in qs if q["typ"] == "positiv"]
    L += ["", "## Frågor där ingen skill behövs", ""] + [f"- {q['fraga']}" for q in qs if q["typ"] == "utan"]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- kommandorad

def main_compare(a) -> int:
    data, qs = load(a.file)
    qs = [{**q, "cc": True, "urval": "prov"} for q in qs]
    skills = {s.id: s for s in core.discover_skills()}
    new = {k: " ".join(v.split()) for k, v in data["beskrivningar"].items()}
    errs = check(data, qs, skills, new) + [f"{k}: beskrivningen är {len(v)} tecken (högst 1024)" for k, v in new.items() if len(v) > 1024]
    for e in errs:
        print("FEL", e)
    if errs:
        return 1
    # Varianterna varvas så att tidsberoende störningar drabbar båda lika.
    js = [(q, sc, r, v) for r in range(1, a.repeats + 1) for q in qs for sc in SCOPES for v in ("nuvarande", "ny")]
    print(json.dumps({"anrop": len(js), "fragor": len(qs), **{k: estimate([j[:3] for j in js], "claude-code", a.model, data["kontrollskill"], skills)[k] for k in ("usd_golv", "usd_tak")}}))
    if a.provider == "dry-run":
        return 0
    if not a.max_usd or not re.search(r"\d", a.model):
        raise SystemExit("--max-usd och ett exakt modell-id krävs vid riktig körning")
    with tempfile.TemporaryDirectory(prefix="skillverket-varianter-") as tmp:
        roots = {"nuvarande": write_variant(Path(tmp) / "a", {}, skills), "ny": write_variant(Path(tmp) / "b", new, skills)}
        rows, stopped = execute(js, "claude-code", a.model, data["kontrollskill"], skills, a.max_usd, a.workers, roots)
    now = dt.datetime.now()
    raw = {"kind": "activation", "date": now.date().isoformat(), "part": "jamforelse", "model": a.model, "repeats": a.repeats, "stopped": stopped,
           "cost_usd": sum(x.get("cost_usd") or 0 for x in rows),
           "provenance": {"activation_version": ACTIVATION_VERSION, "git_commit": evalmeta.git_commit(), "file": a.file.name,
                          "questions_sha256": evalmeta.sha256(a.file.read_text(encoding="utf-8")),
                          "descriptions_sha256": evalmeta.sha256(evalmeta.canonical({i: description(s) for i, s in sorted(skills.items())}))},
           "results": rows}
    RUNS.mkdir(parents=True, exist_ok=True)
    out = RUNS / f"{now:%Y-%m-%d-%H%M%S}-aktivering-jamforelse-{a.model}.json"
    out.write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Råfil: {out}\n\n{compare_report(raw)}")
    return 1 if stopped else 0


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket activation", description="Aktiveringstester (docs/aktiveringstester.md)")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    sub.add_parser("facit")
    r = sub.add_parser("run")
    r.add_argument("--part", choices=PARTS, required=True)
    r.add_argument("--model", required=True, help="exakt modell-id, t.ex. claude-haiku-5-5 (alias byter modell över tid)")
    r.add_argument("--provider", choices=["dry-run", "claude-cli"], default="dry-run")
    r.add_argument("--scope", nargs="+", choices=SCOPES, default=list(SCOPES))
    r.add_argument("--repeats", type=int, default=3)
    r.add_argument("--max-usd", type=float, help="kostnadstak, krävs vid riktig körning")
    r.add_argument("--workers", type=int, default=4)
    r.add_argument("--allow-unreviewed", action="store_true", help="kör trots att facit inte är granskat av en människa")
    c = sub.add_parser("compare")
    c.add_argument("--file", type=Path, required=True)
    c.add_argument("--model", required=True)
    c.add_argument("--provider", choices=["dry-run", "claude-cli"], default="dry-run")
    c.add_argument("--repeats", type=int, default=2)
    c.add_argument("--max-usd", type=float)
    c.add_argument("--workers", type=int, default=4)
    t = sub.add_parser("report")
    t.add_argument("raw", type=Path)
    a = p.parse_args(argv)

    if a.cmd == "compare":
        return main_compare(a)
    data, qs = load()
    skills = {s.id: s for s in core.discover_skills()}
    control = data["kontrollskill"]
    if a.cmd == "facit":
        print(answer_key(qs))
        return 0
    if a.cmd == "report":
        raw = json.loads(a.raw.read_text(encoding="utf-8"))
        print(compare_report(raw) if raw["part"] == "jamforelse" else report(raw, qs))
        return 0
    errs = check(data, qs, skills)
    for e in errs:
        print("FEL", e)
    n = collections.Counter(q["typ"] for q in qs)
    print(f"{len(qs)} frågor: {dict(n)}, varav {sum(q['urval'] == 'validering' for q in qs)} för validering och {sum(q['cc'] for q in qs)} i Claude Code-delen")
    if a.cmd == "check" or errs:
        return 1 if errs else 0

    if not re.search(r"\d", a.model):
        raise SystemExit(f"Ange ett exakt modell-id. Aliaset {a.model!r} pekar på olika modeller över tid.")
    js = jobs(qs, a.part, a.scope, a.repeats)
    print(json.dumps({"part": a.part, "model": a.model, **estimate(js, a.part, a.model, control, skills)}, ensure_ascii=False))
    if a.provider == "dry-run":
        return 0
    if not a.max_usd:
        raise SystemExit("--max-usd krävs vid riktig körning")
    if not data.get("granskad_av") and not a.allow_unreviewed:
        raise SystemExit("Facit är inte granskat (granskad_av i tests/aktivering/pilot.yaml).")
    rows, stopped = execute(js, a.part, a.model, control, skills, a.max_usd, a.workers)
    now = dt.datetime.now()
    raw = {"kind": "activation", "date": now.date().isoformat(), "part": a.part, "model": a.model, "repeats": a.repeats, "stopped": stopped,
           "cost_usd": sum(x.get("cost_usd") or 0 for x in rows),
           "provenance": {"activation_version": ACTIVATION_VERSION, "git_commit": evalmeta.git_commit(),
                          "questions_sha256": evalmeta.sha256(QUESTIONS.read_text(encoding="utf-8")),
                          "prompt_sha256": evalmeta.sha256(CHOICE_PROMPT + CHOICE_USER),
                          "descriptions_sha256": evalmeta.sha256(evalmeta.canonical({i: description(s) for i, s in sorted(skills.items())}))},
           "results": rows}
    RUNS.mkdir(parents=True, exist_ok=True)
    out = RUNS / f"{now:%Y-%m-%d-%H%M%S}-aktivering-{a.part}-{a.model}.json"
    out.write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Råfil: {out}\n")
    print(report(raw, qs))
    return 1 if stopped else 0

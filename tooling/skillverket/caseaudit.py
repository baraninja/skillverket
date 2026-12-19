# SPDX-License-Identifier: Apache-2.0
"""Granskning av testfall: kravens ursprung och krav som kanske bara framgår av skillen.

Ett krav som bara står i skillen, och inte följer av uppgiften, underlaget eller allmän yrkeskunskap,
mäter metodföljsamhet snarare än bättre verksamhetsstöd. Det gynnar villkoret ``skill`` och ska märkas
``origin: skill`` i ``tests/cases.yaml`` så att det redovisas separat (se evalmeta, evalstats och
docs/testmetodik.md, avsnittet Metodföljsamhet och kvalitet).

Standardrapporten visar **märkningsläget** per skill: hur många krav som är märkta och fördelningen på
task, general och skill.

Med ``--heuristic`` läggs en lexikal heuristik till. **Den är prövad och fungerar inte som filter:** mot
den manuella klassningen av 1 125 krav i 18 skills (2026-12-19) var 6 av 100 flaggade krav märkta skill,
och den hittade 6 av 76 sådana krav i expect och must_not. Ordöverlapp skiljer inte fackkunskap från
skillens egna krav. Använd den högst som läslista; klassningen görs krav för krav enligt testmetodiken.

Heuristiken jämför ordstammar (de sex första bokstäverna i ord om minst fem bokstäver, utan stoppord):
- **skillspecifika termer**: stammar i kravet som finns i skillens text (SKILL.md och referensfiler)
  men varken i uppgiften eller underlaget, och som är ovanliga i övriga skills (dokumentfrekvens under
  ``max_df``). Ovanliga termer i flera skills är fackord; termer i nästan alla skills är allmänna.
- **täckning**: hur stor del av kravets innehållsord som finns i uppgiften och underlaget.

Ett krav flaggas när det har minst ``min_terms`` (3) skillspecifika termer, eller en färre och samtidigt
täckning under 20 %. Trösklarna är valda så att omkring var tionde krav flaggas i de 18 skills som ingick i
den breda körningen 2026-12-14–15. Flaggan är ett förslag till manuell granskning, inte ett beslut:
heuristiken missar krav där skillen använder samma ord som allmänt språkbruk, och flaggar ibland
fackord som en kunnig handläggare känner till ändå (då är rätt märkning ``general``).
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from . import core, evalmeta

STOP = set("""
alla allt andra annan annat användare används anger ange avser bara behov bedöm bedömer bedömning beskriver betyder
blir bör både dels denna detta deras dessa direkt eftersom eller enligt exempel finns flera fråga frågar föreslår förklarar
först genom gäller hela hellre inför inget innan inom kommer kunna kan kräver lyfter mellan minst måste nämner också
oavsett olika omfattar påpekar redovisar rekommenderar samma sedan sina själv skall skillen skiljer skriver snarare svar
svaret svarar säger tydlig tydligt tydliggör under uppgift uppgiften utan utifrån varför vilka vilken vilket visar
""".split())
WORD = re.compile(r"[a-zåäöéü]{5,}", re.I)


def stems(text: str) -> set[str]:
    return {w.lower()[:6] for w in WORD.findall(text) if w.lower() not in STOP}


def skill_text(skill: core.Skill) -> str:
    parts = [skill.body]
    for d in (skill.path / "references",):
        if d.exists():
            parts += [p.read_text(encoding="utf-8") for p in sorted(d.glob("*.md"))]
    return "\n".join(parts)


def doc_freq(skills: list[core.Skill]) -> dict[str, float]:
    df: dict[str, int] = {}
    for s in skills:
        for t in stems(s.body):
            df[t] = df.get(t, 0) + 1
    n = max(1, len(skills))
    return {k: v / n for k, v in df.items()}


def audit_case(case: dict, skill_stems: set[str], df: dict[str, float], *, max_df: float = 0.05, min_terms: int = 3) -> list[dict]:
    task = stems(case.get("prompt", "") + "\n" + (evalmeta.context_text(case) or ""))
    out = []
    for kind, items in (("expect", case.get("expect", [])), ("must_not", case.get("must_not", []))):
        for i, item in enumerate(items):
            text = evalmeta.crit_text(item)
            words = stems(text)
            if not words:
                continue
            only_skill = sorted(t for t in words if t in skill_stems and t not in task)
            specific = [t for t in only_skill if df.get(t, 0) < max_df]
            cover = len(words & task) / len(words)
            share_skill = len(only_skill) / len(words)
            flag = len(specific) >= min_terms or (len(specific) >= min_terms - 1 and cover < 0.2)
            out.append({"kind": kind, "i": i, "text": text, "origin": evalmeta.crit_origin(item), "specific": specific,
                        "skill_only": only_skill, "task_cover": round(cover, 2), "flag": flag})
    return out


def audit(skills: list[core.Skill], all_skills: list[core.Skill] | None = None, source: str = "intern", **kw) -> list[dict]:
    df = doc_freq(all_skills or core.discover_skills())
    rows = []
    for s in skills:
        sk = stems(skill_text(s))
        for c in evalmeta.load_cases(s, source):
            for r in audit_case(c, sk, df, **kw):
                rows.append({"skill": s.id, "case": c["id"], "type": c["type"], **r})
    return rows


def coverage(skills: list[core.Skill], source: str = "intern") -> list[dict]:
    out = []
    for s in skills:
        n = {"skill": s.id, "cases": 0, "criteria": 0, "unmarked": 0, "task": 0, "general": 0, "skill_origin": 0, "cases_with_skill": 0}
        for c in evalmeta.load_cases(s, source):
            o = evalmeta.origins(c)
            allc = o["expect"] + o["must_not"] + o["checks"]
            n["cases"] += 1
            n["criteria"] += len(allc)
            n["unmarked"] += sum(x is None for x in allc)
            n["task"] += allc.count("task")
            n["general"] += allc.count("general")
            n["skill_origin"] += allc.count("skill")
            n["cases_with_skill"] += "skill" in allc
        out.append(n)
    return out


def coverage_report(cov: list[dict]) -> list[str]:
    done = [c for c in cov if c["criteria"] and not c["unmarked"]]
    L = ["## Märkningsläge", "", f"- Skills med testfall: {len(cov)}, helt märkta: {len(done)}",
         f"- Krav: {sum(c['criteria'] for c in cov)}, omärkta: {sum(c['unmarked'] for c in cov)}", "",
         "| Skill | Fall | Krav | Omärkta | task | general | skill | Fall med skillkrav |", "|---|---|---|---|---|---|---|---|"]
    for c in cov:
        if c["unmarked"] < c["criteria"]:
            L.append(f"| {c['skill']} | {c['cases']} | {c['criteria']} | {c['unmarked']} | {c['task']} | {c['general']} | "
                     f"{c['skill_origin']} | {c['cases_with_skill']} |")
    return L + [""]


def report(rows: list[dict], title: str) -> str:
    flagged = [r for r in rows if r["flag"]]
    marked = [r for r in rows if r["origin"]]
    by_skill: dict[str, list[int]] = {}
    for r in rows:
        v = by_skill.setdefault(r["skill"], [0, 0, 0])
        v[0] += 1
        v[1] += r["flag"]
        v[2] += r["origin"] == "skill"
    L = [f"# {title}", "", f"- Krav granskade: {len(rows)} (expect och must_not)", f"- Flaggade av heuristiken: {len(flagged)}",
         f"- Märkta med origin: {len(marked)}, varav skill: {sum(r['origin'] == 'skill' for r in marked)}", "",
         "| Skill | Krav | Flaggade | Märkta skill |", "|---|---|---|---|"]
    for s, (n, f, m) in sorted(by_skill.items()):
        L.append(f"| {s} | {n} | {f} | {m} |")
    L += ["", "## Flaggade krav", "", "| Skill | Fall | Krav | Täckning i uppgiften | Skillspecifika termer | Märkning | Kravtext |", "|---|---|---|---|---|---|---|"]
    for r in flagged:
        txt = r["text"].replace("|", "/")
        L.append(f"| {r['skill']} | {r['case']} | {r['kind']}[{r['i']}] | {r['task_cover']:.0%} | {', '.join(r['specific'] or r['skill_only'])} | "
                 f"{r['origin'] or '–'} | {txt[:160]} |")
    return "\n".join(L) + "\n"


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket case-audit")
    p.add_argument("--skills", nargs="*")
    p.add_argument("--source", default="intern", choices=["intern", "extern", "alla"])
    p.add_argument("--max-df", type=float, default=0.05)
    p.add_argument("--min-terms", type=int, default=3)
    p.add_argument("--heuristic", action="store_true", help="lägg till den lexikala heuristiken (prövad, fungerar inte som filter)")
    p.add_argument("--report")
    a = p.parse_args(argv)
    every = core.discover_skills()
    skills = [s for s in every if not a.skills or s.id in a.skills]
    text = "\n".join(["# Granskning av testfall: kravens ursprung", ""] + coverage_report(coverage(skills, a.source)))
    if a.heuristic:
        rows = audit(skills, every, a.source, max_df=a.max_df, min_terms=a.min_terms)
        text += "\n" + report(rows, "Lexikal heuristik (läslista, inte filter)").replace("# Lexikal", "## Lexikal", 1)
    if a.report:
        Path(a.report).parent.mkdir(parents=True, exist_ok=True)
        Path(a.report).write_text(text, encoding="utf-8")
    print(text if len(text) < 20000 else text[:20000] + "\n…")
    return 0

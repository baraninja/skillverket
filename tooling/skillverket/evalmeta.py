# SPDX-License-Identifier: Apache-2.0
"""Testfall, kravens ursprung och proveniens för de jämförande testerna.

Tre saker samlas här så att utvärderingen, valideringen och analysverktygen använder samma regler:

1. **Inläsning av testfall**, både skillens egna (``tests/cases.yaml``) och externa samlingar
   (``tests/externa-fall/<samling>/``, se docs/externa-testfall.md).
2. **Kravens ursprung.** Ett krav i ``expect``, ``must_not`` eller ``checks`` kan märkas med ``origin``
   (på kravet eller samlat i fallets ``origins``):
   ``task`` (följer av uppgiften och underlaget), ``general`` (god yrkessed som en kunnig handläggare
   förväntas känna till) eller ``skill`` (står bara i skillen). Krav märkta ``skill`` mäter
   metodföljsamhet; övriga krav mäter kvaliteten i resultatet. Omärkta krav räknas som kvalitet.
3. **Proveniens:** kontrollsummor för testfall, villkorens systemprompter och bedömarens prompter, så
   att det går att avgöra om två körningar är jämförbara.

Kontrollsummorna räknas på det som modellen och bedömaren faktiskt ser. Märkningen ``origin`` och andra
anteckningar ingår inte: att märka ett krav ändrar alltså inte fallets kontrollsumma.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

from . import core

# Ändras när bedömningsregler, promptbygge eller råfilens struktur ändras på ett sätt som påverkar resultaten.
# 1 = före 2026-12-19 (ingen proveniens i råfilerna), 2 = proveniens, kravens ursprung, kontrollvillkor, sifferkontroll.
# 3 = claude-cli körs isolerat från användarens inställningar, plugins och MCP-kopplingar (2026-12-25).
HARNESS_VERSION = 3
PASS_RULE = "checks-all + expect>=0.8 + must_not-none"
ORIGINS = ("task", "general", "skill")
EXTERNAL_DIR = core.ROOT / "tests" / "externa-fall"
ANNOTATION_KEYS = {"origin", "note", "reason"}
CASE_ANNOTATION_KEYS = {"origins", "origins_review"}


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


# ---------------------------------------------------------------- krav och ursprung

def crit_text(item) -> str:
    return item["text"] if isinstance(item, dict) else item


def crit_origin(item) -> str | None:
    return item.get("origin") if isinstance(item, dict) else None


def expect_texts(case: dict) -> list[str]:
    return [crit_text(x) for x in case.get("expect", [])]


def must_not_texts(case: dict) -> list[str]:
    return [crit_text(x) for x in case.get("must_not", [])]


def origins(case: dict) -> dict:
    """Ursprung per krav: {"expect": [...], "must_not": [...], "checks": [...]} med None för omärkta.

    Märkningen kan stå på kravet (``{text: ..., origin: skill}``) eller samlat på fallet
    (``origins: {expect: [task, skill], must_not: [general], checks: [task]}``, listor i kravens ordning).
    Märkning på kravet går före."""
    case_level = case.get("origins") or {}

    def pick(kind, items, own):
        lst = case_level.get(kind) or []
        return [own(x) or (lst[i] if i < len(lst) else None) for i, x in enumerate(items)]
    return {"expect": pick("expect", case.get("expect", []), crit_origin),
            "must_not": pick("must_not", case.get("must_not", []), crit_origin),
            "checks": pick("checks", case.get("checks") or [], lambda c: c.get("origin"))}


def judge_view(case: dict) -> dict:
    """Det fall som bedömaren och de automatiska kontrollerna arbetar med: krav som ren text, utan märkning."""
    out = {k: v for k, v in case.items() if not k.startswith("_")}
    out["expect"] = expect_texts(case)
    if "must_not" in case:
        out["must_not"] = must_not_texts(case)
    if case.get("checks"):
        out["checks"] = [{k: v for k, v in c.items() if k not in ANNOTATION_KEYS} for c in case["checks"]]
    return out


# ---------------------------------------------------------------- inläsning

def skill_cases(skill: core.Skill) -> list[dict]:
    p = skill.path / "tests" / "cases.yaml"
    if not p.exists():
        return []
    cases = core.load_yaml(p).get("cases", [])
    return [{**c, "_base": str(skill.path / "tests"), "_source": "intern"} for c in cases]


def external_collections(root: Path | None = None) -> list[dict]:
    """Externa samlingar: varje underkatalog med samling.yaml och cases.yaml. Kataloger som börjar med _ hoppas över."""
    root = root or EXTERNAL_DIR
    out = []
    if not root.exists():
        return out
    for d in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))):
        meta_p, cases_p = d / "samling.yaml", d / "cases.yaml"
        if not meta_p.exists() or not cases_p.exists():
            out.append({"id": d.name, "path": d, "_error": "samling.yaml eller cases.yaml saknas"})
            continue
        out.append({"id": d.name, "path": d, "meta": core.load_yaml(meta_p) or {}, "cases": (core.load_yaml(cases_p) or {}).get("cases", [])})
    return out


def external_cases(skill_id: str, root: Path | None = None) -> list[dict]:
    out = []
    for col in external_collections(root):
        if "_error" in col:
            continue
        for c in col["cases"]:
            if c.get("skill") == skill_id:
                out.append({**{k: v for k, v in c.items() if k != "skill"}, "_base": str(col["path"]), "_source": f"extern:{col['id']}"})
    return out


def load_cases(skill: core.Skill, source: str = "intern", root: Path | None = None) -> list[dict]:
    """Testfall för en skill. ``source``: intern (standard, som tidigare), extern eller alla."""
    if source not in ("intern", "extern", "alla"):
        raise SystemExit(f"okänd fallkälla {source}")
    cases = []
    if source in ("intern", "alla"):
        cases += skill_cases(skill)
    if source in ("extern", "alla"):
        cases += external_cases(skill.id, root)
    return cases


def context_text(case: dict) -> str | None:
    if case.get("context_file"):
        return (Path(case["_base"]) / case["context_file"]).read_text(encoding="utf-8")
    return case.get("context")


# ---------------------------------------------------------------- kontrollsummor

def case_fingerprint(case: dict) -> str:
    """Kontrollsumma för det som påverkar svar och bedömning: uppgift, underlag (filens innehåll), verktyg,
    falltyp, krav och kontroller. Märkning (origin, note) och fallets id ingår inte."""
    v = judge_view(case)
    data = {k: v.get(k) for k in ("type", "prompt", "tools", "expect", "must_not", "checks")}
    data["context"] = context_text(case)
    return sha256(canonical(data))


def judge_fingerprints() -> dict:
    from . import evaluate as ev
    return {"judge_prompt": sha256(ev.JUDGE_PROMPT), "method_judge_prompt": sha256(ev.METHOD_JUDGE_PROMPT),
            "no_tools_rule": sha256(ev.NO_TOOLS_RULE), "pass_rule": PASS_RULE}


def git_commit() -> str | None:
    try:
        r = subprocess.run(["git", "rev-parse", "HEAD"], cwd=core.ROOT, capture_output=True, text=True, timeout=10)
        dirty = subprocess.run(["git", "status", "--porcelain", "--", "skills", "tooling", "shared", "tests/externa-fall"],
                               cwd=core.ROOT, capture_output=True, text=True, timeout=10).stdout.strip()
        return r.stdout.strip() + ("-dirty" if dirty else "") if r.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def provenance(cases_by_skill: dict[str, list[dict]], conditions: dict[str, dict[str, dict]]) -> dict:
    """Proveniensblock för en råfil. ``conditions``: {skill: {villkor: {"sha256", "chars", ...}}}."""
    return {"harness_version": HARNESS_VERSION, "git_commit": git_commit(), "judge": judge_fingerprints(),
            "cases": {s: {c["id"]: {"sha256": case_fingerprint(c), "source": c.get("_source", "intern")} for c in cs}
                      for s, cs in sorted(cases_by_skill.items())},
            "conditions": conditions}


def compare(raw: dict, skills: list[core.Skill], source: str = "alla") -> dict:
    """Jämför en råfil med dagens testfall och bedömarprompter.

    Status per fall: oforandrat, andrat, borttaget eller okant (råfilen saknar kontrollsummor, harness 1)."""
    prov = raw.get("provenance") or {}
    by_id = {s.id: s for s in skills}
    now = {s.id: {c["id"]: case_fingerprint(c) for c in load_cases(s, source)} for s in skills}
    seen = sorted({(r["skill"], r["case"]) for r in raw.get("results", [])})
    status = {}
    for sk, cid in seen:
        old = ((prov.get("cases") or {}).get(sk) or {}).get(cid, {}).get("sha256")
        cur = now.get(sk, {}).get(cid)
        if sk not in by_id or cur is None:
            st = "borttaget"
        elif old is None:
            st = "okant"
        else:
            st = "oforandrat" if old == cur else "andrat"
        status.setdefault(st, []).append(f"{sk}/{cid}")
    judge_now = judge_fingerprints()
    jold = prov.get("judge") or {}
    return {"harness_version": prov.get("harness_version", 1), "git_commit": prov.get("git_commit"),
            "judge_unchanged": {k: (jold.get(k) == v if k in jold else None) for k, v in judge_now.items()},
            "cases": {k: len(v) for k, v in status.items()}, "changed": status.get("andrat", []), "removed": status.get("borttaget", []),
            "unknown": len(status.get("okant", []))}


def main(argv: list[str]) -> int:
    """python -m tooling.skillverket eval-provenance <råfil> [...]: är råfilen jämförbar med dagens testfall?"""
    import argparse
    p = argparse.ArgumentParser(prog="skillverket eval-provenance")
    p.add_argument("raw", nargs="+")
    a = p.parse_args(argv)
    skills = core.discover_skills()
    rc = 0
    for f in a.raw:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        r = compare(d, skills)
        print(f"{Path(f).name}: harness {r['harness_version']}, fall {r['cases']}")
        if r["harness_version"] < 2:
            print("  Råfilen saknar kontrollsummor (före 2026-12-19). Jämförbarheten måste kontrolleras i git-historiken.")
        for k, v in r["judge_unchanged"].items():
            if v is False:
                print(f"  bedömarens {k} har ändrats sedan körningen")
        for c in r["changed"]:
            print(f"  ändrat fall: {c}")
        rc |= bool(r["changed"])
    return 1 if rc else 0

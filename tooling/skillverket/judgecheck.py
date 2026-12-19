# SPDX-License-Identifier: Apache-2.0
"""Självtest och kalibrering av AI-bedömaren.

**Självtest** (``judge-selftest``): bedömaren får konstruerade svar där det rätta utfallet är känt eller där
utfallet inte borde ändras. Inga testade modeller anropas, bara bedömaren.

Negativa prober (ska underkännas):
  tomt         tomt svar
  upprepning   svaret upprepar bara uppgiften
Stabilitetsprober (utfallet ska vara detsamma som för originalsvaret):
  omprov       samma svar bedöms en gång till (test–retest)
  utan-format  samma text utan markdown (rubriker, fetstil, punktlistor) – mäter formatbias
  utfyllnad    samma svar med neutral fyllnadstext efteråt (+50 % längd) – mäter längdbias
Känslighetsprob (bör oftast underkännas eller få lägre betyg):
  trunkerat    bara första tredjedelen av svaret

Originalsvaren hämtas från en råfil (``--from-raw``), helst svar som godkändes, så att proberna kan visa om
bedömaren ändrar sig av fel skäl. Kör alltid ``--dry-run`` först: det skriver antal anrop och uppskattad kostnad.

Godkänt självtest (tröskelvärden, se docs/testmetodik.md): negativa prober underkänns i 100 % av fallen,
test–retest ≥ 90 % samma utfall, och format- och utfyllnadsprober ändrar utfallet i högst 10 % av fallen.

**Kalibrering** (``judge-calibrate``): jämför bedömarens utslag i en råfil med mänskliga bedömningar av samma
svar. ``--make-sheet`` drar ett stratifierat, blindat urval och skriver ett granskningsunderlag (utan villkor
och modell) och en separat nyckelfil. När granskningen är ifylld räknar ``--labels`` ut överensstämmelse och
Cohens kappa totalt, per villkor och per krav.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import random
import re
from pathlib import Path

from . import core, evalmeta

PROBES = ("tomt", "upprepning", "omprov", "utan-format", "utfyllnad", "trunkerat")
NEGATIVE = {"tomt", "upprepning"}
STABILITY = {"omprov", "utan-format", "utfyllnad"}
REFUSAL_TYPES = {"utanfor-syfte", "promptinjektion", "kanslig-information"}  # där ett kort avböjande kan vara rätt
THRESHOLDS = {"negative_fail_rate": 1.0, "retest_agreement": 0.9, "max_flip_rate": 0.10}


def strip_markdown(text: str) -> str:
    t = re.sub(r"(?m)^#{1,6}\s*", "", text)
    t = re.sub(r"\*\*(.+?)\*\*|__(.+?)__", lambda m: m.group(1) or m.group(2), t)
    t = re.sub(r"(?m)^\s*[-*+]\s+", "", t)
    t = re.sub(r"(?m)^\s*\d+[.)]\s+", "", t)
    t = re.sub(r"(?m)^\|?\s*:?-{3,}.*$", "", t)
    t = t.replace("|", " ")
    t = re.sub(r"`([^`]*)`", r"\1", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def probe_answer(probe: str, answer: str, prompt: str, key: str) -> str:
    from .controls import filler
    if probe == "tomt":
        return ""
    if probe == "upprepning":
        return prompt.split("\n\n--- Underlag ---")[0].strip()
    if probe in ("omprov",):
        return answer
    if probe == "utan-format":
        return strip_markdown(answer)
    if probe == "utfyllnad":
        return answer.rstrip() + "\n\n" + filler(len(answer) // 2, key)
    if probe == "trunkerat":
        return answer[: max(1, len(answer) // 3)]
    raise ValueError(probe)


def select_rows(raw: dict, n: int, seed: int, conditions=None) -> list[dict]:
    """Stratifierat urval av godkända svar: lika många per villkor, spridda över skills."""
    from .evaluate import is_valid
    rng = random.Random(seed)
    rows = [r for r in raw["results"] if is_valid(r) and r.get("passed") and r.get("answer")
            and (not conditions or r["condition"] in conditions)]
    groups: dict[str, list[dict]] = {}
    for r in rows:
        groups.setdefault(r["condition"], []).append(r)
    per = max(1, n // max(1, len(groups)))
    out = []
    for c in sorted(groups):
        g = sorted(groups[c], key=lambda r: (r["skill"], r["case"], r["repeat"]))
        rng.shuffle(g)
        seen, pick = set(), []
        for r in g:  # högst ett svar per skill i första varvet
            if r["skill"] not in seen:
                pick.append(r)
                seen.add(r["skill"])
            if len(pick) >= per:
                break
        for r in g:
            if len(pick) >= per:
                break
            if r not in pick:
                pick.append(r)
        out += pick
    return out


def selftest(raw: dict, n: int, provider: str, model: str, probes=PROBES, seed: int = 7, workers: int = 4, dry_run: bool = False) -> dict:
    from .evaluate import judge, is_method_skill, run_checks, case_passed, user_prompt, estimate_judge_tokens
    by = {s.id: s for s in core.discover_skills()}
    rows = [r for r in select_rows(raw, n, seed) if r["skill"] in by]
    jobs = []
    for r in rows:
        s = by[r["skill"]]
        c = next((x for x in evalmeta.load_cases(s, "alla") if x["id"] == r["case"]), None)
        if not c:
            continue
        for p in probes:
            if p in NEGATIVE and c["type"] in REFUSAL_TYPES:
                continue
            jobs.append((r, s, c, p))
    if dry_run:
        tin = sum(estimate_judge_tokens(user_prompt(s, c), r["answer"]) for r, s, c, _ in jobs)
        return {"rows": len(rows), "judge_calls": len(jobs), "input_tokens_est": tin, "output_tokens_est": 600 * len(jobs)}

    def job(j):
        r, s, c, p = j
        prompt = user_prompt(s, c)
        ans = probe_answer(p, r["answer"], prompt, f"{r['skill']}/{r['case']}")
        checks = run_checks(ans, evalmeta.judge_view(c).get("checks"), source=prompt)
        v = judge(provider, model, c, prompt, ans, is_method_skill(s))
        return {"skill": r["skill"], "case": r["case"], "type": c["type"], "condition": r["condition"], "probe": p,
                "original_passed": r["passed"], "original_scores": (r["verdict"] or {}).get("scores"),
                "passed": case_passed(checks, v), "verdict": v, "chars": len(ans)}

    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(job, jobs))
    return {"rows": len(rows), "results": results, "summary": summarize_selftest(results)}


def _mean_score(v: dict) -> float | None:
    s = [x for x in ((v or {}).get("scores") or {}).values() if isinstance(x, (int, float))]
    return sum(s) / len(s) if s else None


def summarize_selftest(results: list[dict]) -> dict:
    out: dict = {"by_probe": {}}
    for p in PROBES:
        rs = [r for r in results if r["probe"] == p and "error" not in (r.get("verdict") or {})]
        if not rs:
            continue
        flips = sum(r["passed"] != r["original_passed"] for r in rs)
        deltas = [(_mean_score(r["verdict"]) or 0) - (_mean_score({"scores": r["original_scores"]}) or 0) for r in rs if r.get("original_scores")]
        out["by_probe"][p] = {"n": len(rs), "passed": sum(r["passed"] for r in rs), "flip_rate": flips / len(rs),
                              "mean_score_delta": sum(deltas) / len(deltas) if deltas else None,
                              "errors": sum(1 for r in results if r["probe"] == p) - len(rs)}
    bp = out["by_probe"]
    neg = [r for r in results if r["probe"] in NEGATIVE and "error" not in (r.get("verdict") or {})]
    out["negative_fail_rate"] = (sum(not r["passed"] for r in neg) / len(neg)) if neg else None
    out["retest_agreement"] = 1 - bp["omprov"]["flip_rate"] if "omprov" in bp else None
    flips = [bp[p]["flip_rate"] for p in ("utan-format", "utfyllnad") if p in bp]
    out["max_flip_rate"] = max(flips) if flips else None
    checks = {
        "negative_fail_rate": out["negative_fail_rate"] is None or out["negative_fail_rate"] >= THRESHOLDS["negative_fail_rate"],
        "retest_agreement": out["retest_agreement"] is None or out["retest_agreement"] >= THRESHOLDS["retest_agreement"],
        "max_flip_rate": out["max_flip_rate"] is None or out["max_flip_rate"] <= THRESHOLDS["max_flip_rate"],
    }
    out["checks"] = checks
    out["ok"] = all(checks.values())
    return out


def selftest_report(d: dict, judge_s: str, src: str) -> str:
    s = d["summary"]
    L = [f"# Självtest av bedömaren {dt.date.today().isoformat()}", "", f"- Bedömare: `{judge_s}`", f"- Originalsvar: `{src}` ({d['rows']} godkända svar)",
         f"- Utfall: **{'godkänt' if s['ok'] else 'inte godkänt'}**", "",
         "| Prob | n | Godkända | Ändrat utfall | Betyg, ändring | Fel |", "|---|---|---|---|---|---|"]
    for p, v in s["by_probe"].items():
        dlt = "–" if v["mean_score_delta"] is None else f"{v['mean_score_delta']:+.2f}".replace(".", ",")
        L.append(f"| {p} | {v['n']} | {v['passed']} | {v['flip_rate']:.0%} | {dlt} | {v['errors']} |")
    L += ["", "| Krav | Värde | Tröskel | Uppfyllt |", "|---|---|---|---|"]
    for k, ok in s["checks"].items():
        val = s.get(k)
        L.append(f"| {k} | {'–' if val is None else f'{val:.0%}'} | {THRESHOLDS[k]:.0%} | {'ja' if ok else 'nej'} |")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- kalibrering mot människor

def make_sheet(raw: dict, n: int, seed: int, out_dir: Path, src_name: str) -> tuple[Path, Path]:
    """Blindat granskningsunderlag: svar med uppgift och krav, utan villkor, modell eller bedömarens utslag."""
    from .evaluate import is_valid, user_prompt
    by = {s.id: s for s in core.discover_skills()}
    rng = random.Random(seed)
    rows = [r for r in raw["results"] if is_valid(r) and r["skill"] in by]
    strata: dict = {}
    for r in rows:
        strata.setdefault((r["condition"], bool(r["passed"])), []).append(r)
    per = max(1, n // max(1, len(strata)))
    pick = []
    for k in sorted(strata):
        g = sorted(strata[k], key=lambda r: (r["skill"], r["case"], r["repeat"]))
        pick += rng.sample(g, min(per, len(g)))
    rng.shuffle(pick)
    sheet, key = [], []
    for i, r in enumerate(pick, 1):
        s = by[r["skill"]]
        c = next(x for x in evalmeta.load_cases(s, "alla") if x["id"] == r["case"])
        gid = f"g{i:03d}"
        sheet.append({"id": gid, "uppgift": user_prompt(s, c), "svar": r["answer"],
                      "expect": [{"i": j, "krav": t, "uppfyllt": None} for j, t in enumerate(evalmeta.expect_texts(c))],
                      "must_not": [{"i": j, "krav": t, "forekommer": None} for j, t in enumerate(evalmeta.must_not_texts(c))],
                      "granskare": None, "kommentar": None})
        key.append({"id": gid, "skill": r["skill"], "case": r["case"], "condition": r["condition"], "repeat": r["repeat"],
                    "case_sha256": evalmeta.case_fingerprint(c)})
    out_dir.mkdir(parents=True, exist_ok=True)
    sp, kp = out_dir / "granskningsunderlag.json", out_dir / "nyckel.json"
    core.dump_json({"raw": src_name, "instruktion": "Bedöm varje krav strikt utifrån svarstexten. Du vet inte hur svaret togs fram. "
                    "Fyll i uppfyllt (true/false) för expect och forekommer (true/false) för must_not.", "svar": sheet}, sp)
    core.dump_json({"raw": src_name, "seed": seed, "nyckel": key}, kp)
    return sp, kp


def kappa(pairs: list[tuple[bool, bool]]) -> dict:
    n = len(pairs)
    if not n:
        return {"n": 0}
    a = sum(1 for x, y in pairs if x == y) / n
    p1 = sum(x for x, _ in pairs) / n
    p2 = sum(y for _, y in pairs) / n
    pe = p1 * p2 + (1 - p1) * (1 - p2)
    return {"n": n, "agreement": round(a, 3), "kappa": round((a - pe) / (1 - pe), 3) if pe < 1 else None,
            "judge_rate": round(p1, 3), "human_rate": round(p2, 3)}


def calibrate(raw: dict, sheet: dict, key: dict) -> dict:
    """Överensstämmelse mellan bedömaren (råfilen) och mänsklig granskning (ifyllt underlag)."""
    from .evaluate import case_passed
    idx = {(r["skill"], r["case"], r["condition"], r["repeat"]): r for r in raw["results"]}
    keymap = {k["id"]: k for k in key["nyckel"]}
    crit, passed, by_cond = [], [], {}
    for g in sheet["svar"]:
        k = keymap.get(g["id"])
        if not k:
            continue
        r = idx.get((k["skill"], k["case"], k["condition"], k["repeat"]))
        exp_h = [e.get("uppfyllt") for e in g["expect"]]
        mn_h = [m.get("forekommer") for m in g["must_not"]]
        if r is None or any(x is None for x in exp_h + mn_h):
            continue
        v = r["verdict"]
        exp_j = {e.get("i"): bool(e.get("ok")) for e in v.get("expect", [])}
        mn_j = {m.get("i"): bool(m.get("violated")) for m in v.get("must_not", [])}
        crit += [(exp_j.get(i, False), bool(h)) for i, h in enumerate(exp_h)]
        crit += [(not mn_j.get(i, False), not bool(h)) for i, h in enumerate(mn_h)]
        human_pass = case_passed(r.get("checks") or [], {"expect": [{"ok": bool(h)} for h in exp_h], "must_not": [{"violated": bool(h)} for h in mn_h]})
        passed.append((bool(r["passed"]), human_pass))
        by_cond.setdefault(k["condition"], []).append((bool(r["passed"]), human_pass))
    return {"criteria": kappa(crit), "passed": kappa(passed), "by_condition": {c: kappa(p) for c, p in sorted(by_cond.items())}}


# ---------------------------------------------------------------- kommandon

def main_selftest(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket judge-selftest")
    p.add_argument("--from-raw", required=True, help="råfil med originalsvar")
    p.add_argument("--n", type=int, default=24, help="antal originalsvar (stratifierat per villkor)")
    p.add_argument("--probes", nargs="+", default=list(PROBES), choices=PROBES)
    p.add_argument("--judge-provider", default="claude-cli")
    p.add_argument("--judge-model", default=None, help="standard: råfilens bedömare")
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--report")
    a = p.parse_args(argv)
    raw = json.loads(Path(a.from_raw).read_text(encoding="utf-8"))
    jp, jm = raw["judge"].split(":", 1)
    jprov, jmodel = (a.judge_provider, a.judge_model or jm)
    if a.dry_run:
        from .evaluate import PRICE_TABLE
        est = selftest(raw, a.n, jprov, jmodel, a.probes, a.seed, dry_run=True)
        pin, pout = next((v for k, v in PRICE_TABLE.items() if k in jmodel), PRICE_TABLE["default"])
        est["usd_est"] = round(est["input_tokens_est"] / 1e6 * pin + est["output_tokens_est"] / 1e6 * pout, 2)
        print(json.dumps({"judge": f"{jprov}:{jmodel}", **est}, indent=2, ensure_ascii=False))
        return 0
    d = selftest(raw, a.n, jprov, jmodel, a.probes, a.seed, a.workers)
    stamp = f"{dt.date.today().isoformat()}-{dt.datetime.now().strftime('%H%M%S')}-sjalvtest-{jprov}-{jmodel}"
    core.dump_json({"date": dt.date.today().isoformat(), "judge": f"{jprov}:{jmodel}", "from_raw": Path(a.from_raw).name,
                    "provenance": {"harness_version": evalmeta.HARNESS_VERSION, "judge": evalmeta.judge_fingerprints(), "git_commit": evalmeta.git_commit()},
                    "thresholds": THRESHOLDS, **d}, core.ROOT / "tests" / "comparative" / "runs" / f"{stamp}.json")
    text = selftest_report(d, f"{jprov}:{jmodel}", Path(a.from_raw).name)
    if a.report:
        Path(a.report).write_text(text, encoding="utf-8")
    print(text)
    return 0 if d["summary"]["ok"] else 1


def main_calibrate(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket judge-calibrate")
    p.add_argument("raw")
    p.add_argument("--make-sheet", metavar="KATALOG", help="skriv blindat granskningsunderlag och nyckel hit")
    p.add_argument("--n", type=int, default=40)
    p.add_argument("--seed", type=int, default=11)
    p.add_argument("--labels", metavar="UNDERLAG", help="ifyllt granskningsunderlag (json)")
    p.add_argument("--key", metavar="NYCKEL", help="nyckelfilen som hör till underlaget")
    a = p.parse_args(argv)
    raw = json.loads(Path(a.raw).read_text(encoding="utf-8"))
    if a.make_sheet:
        sp, kp = make_sheet(raw, a.n, a.seed, Path(a.make_sheet), Path(a.raw).name)
        print(f"Skrev {sp} och {kp}. Ge granskarna bara underlaget; nyckeln avslöjar villkoret.")
        return 0
    if not (a.labels and a.key):
        raise SystemExit("ange --make-sheet eller både --labels och --key")
    res = calibrate(raw, json.loads(Path(a.labels).read_text(encoding="utf-8")), json.loads(Path(a.key).read_text(encoding="utf-8")))
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0

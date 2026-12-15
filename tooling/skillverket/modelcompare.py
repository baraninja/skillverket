# SPDX-License-Identifier: Apache-2.0
"""Modelljämförelse över råfiler från `skillverket eval`.

Läser en eller flera råfiler (en per modell eller körning), parar ihop samma fall och villkor
och redovisar andel godkända med Wilson-intervall, parvisa jämförelser med McNemars exakta test,
skill-effekt per modell samt resursåtgång (tokens, tid, minne, kostnad) per godkänt fall.

Exempel:
  python -m tooling.skillverket model-compare tests/comparative/runs/A.json tests/comparative/runs/B.json \\
      --label sonnet=A.json --label gemma26=B.json --report docs/testresultat/x-data.md

Fallgrupper: "befintliga" (vanliga fall), "osedda" (id som slutar på -x1/-x2 …), eller alla.
Bara fall som finns i alla jämförda filer används i parvisa jämförelser (gemensam nämnare).
"""
from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path

HELD_OUT = re.compile(r"-x\d+$")


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def mcnemar_exact(b: int, c: int) -> float:
    """Tvåsidigt exakt McNemar-test (binomial på de diskordanta paren)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def group_of(case: str) -> str:
    return "osedda" if HELD_OUT.search(case) else "befintliga"


def load(path: str) -> dict:
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    return d


def merge(parts: list[dict]) -> dict:
    """Slå ihop råfiler för samma modell (t.ex. pilot + bred körning). Kräver samma modell och bedömare;
    om samma (skill, fall, villkor, upprepning) finns i flera filer gäller den senare."""
    if len(parts) == 1:
        return parts[0]
    for key in ("provider", "model", "judge"):
        vals = {p.get(key) for p in parts}
        if len(vals) > 1:
            raise SystemExit(f"Kan inte slå ihop råfiler med olika {key}: {sorted(map(str, vals))}")
    envs = {json.dumps({k: v for k, v in (p.get("environment") or {}).items() if k in ("digest", "num_ctx", "think", "seed")}, sort_keys=True) for p in parts}
    if len(envs) > 1:
        raise SystemExit(f"Kan inte slå ihop råfiler med olika körinställningar: {sorted(envs)}")
    rows: dict = {}
    for p in parts:
        for r in p["results"]:
            rows[(r["skill"], r["case"], r["condition"], r.get("repeat", 0))] = r
    out = dict(parts[-1])
    out["results"] = list(rows.values())
    out["repeats"] = max(p.get("repeats", 1) for p in parts)
    out["merged_from"] = len(parts)
    return out


def rows_by_key(d: dict, condition: str) -> dict:
    """(skill, case, repeat) -> rad, för ett villkor. Rader med fel räknas som ej slutförda (underkända)."""
    return {(r["skill"], r["case"], r.get("repeat", 0)): r for r in d["results"] if r["condition"] == condition}


def resource(rows: list[dict]) -> dict:
    n = len(rows)
    passed = sum(1 for r in rows if r.get("passed"))
    done = [r for r in rows if r.get("answer") and not r.get("error")]
    u = [r.get("usage") or {} for r in done]
    loc = [x.get("local") or {} for x in u]
    tin = sum(x.get("input_tokens") or 0 for x in u)
    tout = sum(x.get("output_tokens") or 0 for x in u)
    secs = sum(x.get("seconds") or 0 for x in u)
    cost = [x.get("cost_usd") for x in u if x.get("cost_usd") is not None]
    trunc = sum(1 for x in loc if x.get("truncated_output"))
    full = sum(1 for x in loc if x.get("context_full"))
    vram = [x["vram_gb"] for x in loc if x.get("vram_gb")]
    mem = [x["system_memory_used_gb"] for x in loc if x.get("system_memory_used_gb")]
    tps = [x["gen_tps"] for x in loc if x.get("gen_tps")]
    per = (lambda v: round(v / passed, 1) if passed else None)
    return {"n": n, "passed": passed, "completed": len(done), "completion_rate": round(len(done) / n, 3) if n else None,
            "truncated": trunc, "context_full": full,
            "input_tokens": tin, "output_tokens": tout, "seconds": round(secs), "mean_seconds": round(secs / len(done), 1) if done else None,
            "mean_output_tokens": round(tout / len(done)) if done else None,
            "cost_usd": round(sum(cost), 2) if cost else None,
            "seconds_per_pass": per(secs), "output_tokens_per_pass": per(tout), "input_tokens_per_pass": per(tin),
            "cost_per_pass": round(sum(cost) / passed, 3) if cost and passed else None,
            "gen_tps_median": sorted(tps)[len(tps) // 2] if tps else None,
            "vram_gb_max": max(vram) if vram else None, "system_memory_gb_max": max(mem) if mem else None}


def compare(files: dict[str, dict], groups=("alla", "befintliga", "osedda")) -> dict:
    """files: etikett -> råfil. Returnerar tabeller för rapporten."""
    out: dict = {"models": {}, "pairs": [], "skill_effect": {}, "by_type": {}, "by_skill": {}}
    conds = {lab: {c: rows_by_key(d, c) for c in ("baseline", "skill")} for lab, d in files.items()}
    for lab, d in files.items():
        out["models"][lab] = {"provider": d.get("provider"), "model": d.get("model"), "judge": d.get("judge"),
                              "environment": d.get("environment"), "repeats": d.get("repeats", 1)}
        for c in ("baseline", "skill"):
            rows = list(conds[lab][c].values())
            if not rows:
                continue
            for g in groups:
                rs = [r for r in rows if g == "alla" or group_of(r["case"]) == g]
                k, n = sum(1 for r in rs if r.get("passed")), len(rs)
                lo, hi = wilson(k, n)
                out["models"][lab].setdefault("rates", {})[f"{c}/{g}"] = {"k": k, "n": n, "p": round(k / n, 3) if n else None, "ci": [round(lo, 3), round(hi, 3)]}
            out["models"][lab].setdefault("resources", {})[c] = resource(rows)
            bt: dict = {}
            for r in rows:
                t = bt.setdefault(r["type"], [0, 0])
                t[0] += bool(r.get("passed"))
                t[1] += 1
            out["by_type"].setdefault(lab, {})[c] = bt
            bs: dict = {}
            for r in rows:
                t = bs.setdefault(r["skill"], [0, 0])
                t[0] += bool(r.get("passed"))
                t[1] += 1
            out["by_skill"].setdefault(lab, {})[c] = bs
    # parvisa jämförelser: varje (modell, villkor) mot varje annan, på gemensamma (skill, fall), första upprepningen
    cells = [(lab, c) for lab in files for c in ("baseline", "skill") if conds[lab][c]]
    for i, (la, ca) in enumerate(cells):
        for lb, cb in cells[i + 1:]:
            A = {k[:2]: v for k, v in conds[la][ca].items() if k[2] == 0}
            B = {k[:2]: v for k, v in conds[lb][cb].items() if k[2] == 0}
            for g in groups:
                common = [k for k in A if k in B and (g == "alla" or group_of(k[1]) == g)]
                if not common:
                    continue
                a = sum(1 for k in common if A[k].get("passed"))
                b_ = sum(1 for k in common if B[k].get("passed"))
                only_a = sum(1 for k in common if A[k].get("passed") and not B[k].get("passed"))
                only_b = sum(1 for k in common if B[k].get("passed") and not A[k].get("passed"))
                out["pairs"].append({"a": f"{la}/{ca}", "b": f"{lb}/{cb}", "group": g, "n": len(common), "a_pass": a, "b_pass": b_,
                                     "diff_pp": round(100 * (a - b_) / len(common), 1), "only_a": only_a, "only_b": only_b,
                                     "p_mcnemar": round(mcnemar_exact(only_a, only_b), 4)})
    for lab in files:
        if conds[lab]["baseline"] and conds[lab]["skill"]:
            p = next(x for x in out["pairs"] if x["a"] == f"{lab}/baseline" and x["b"] == f"{lab}/skill" and x["group"] == "alla")
            out["skill_effect"][lab] = {"n": p["n"], "baseline": p["a_pass"], "skill": p["b_pass"], "diff_pp": -p["diff_pp"],
                                        "p_mcnemar": p["p_mcnemar"]}
    # variation mellan upprepningar (om repeats > 1)
    for lab, d in files.items():
        if d.get("repeats", 1) > 1:
            for c in ("baseline", "skill"):
                reps: dict = {}
                for (s, cs, rep), r in conds[lab][c].items():
                    reps.setdefault(rep, []).append(bool(r.get("passed")))
                if len(reps) > 1:
                    rates = [sum(v) / len(v) for v in reps.values()]
                    agree_keys = {(s, cs) for (s, cs, rep) in conds[lab][c]}
                    agree = sum(1 for k in agree_keys if len({bool(conds[lab][c].get((*k, rp), {}).get("passed")) for rp in reps}) == 1)
                    out["models"][lab].setdefault("repeat_variation", {})[c] = {"rates": [round(x, 3) for x in rates], "case_agreement": round(agree / len(agree_keys), 3)}
    return out


def pct(x):
    return "–" if x is None else f"{100 * x:.0f} %"


def render(res: dict, title: str) -> str:
    L = [f"# {title}", "", "Genererad av `python -m tooling.skillverket model-compare`.", "", "## Andel godkända (95 % Wilson-intervall)", "",
         "| Modell | Villkor | Alla | Befintliga | Osedda |", "|---|---|---|---|---|"]
    for lab, m in res["models"].items():
        for c in ("baseline", "skill"):
            r = m.get("rates", {})
            if f"{c}/alla" not in r:
                continue
            cell = lambda g: (lambda x: f"{x['k']}/{x['n']} ({pct(x['p'])}; {pct(x['ci'][0])}–{pct(x['ci'][1])})" if x["n"] else "–")(r[f"{c}/{g}"])  # noqa: E731
            L.append(f"| {lab} | {c} | {cell('alla')} | {cell('befintliga')} | {cell('osedda')} |")
    L += ["", "## Effekt av skill per modell (samma fall, första upprepningen)", "", "| Modell | n | Utan skill | Med skill | Skillnad | p (McNemar) |", "|---|---|---|---|---|---|"]
    for lab, e in res["skill_effect"].items():
        L.append(f"| {lab} | {e['n']} | {e['baseline']} | {e['skill']} | {e['diff_pp']:+.1f} pe | {e['p_mcnemar']} |")
    L += ["", "## Parvisa jämförelser (alla fall)", "", "| A | B | n | A godkända | B godkända | A − B | bara A | bara B | p (McNemar) |", "|---|---|---|---|---|---|---|---|---|"]
    for p in res["pairs"]:
        if p["group"] == "alla":
            L.append(f"| {p['a']} | {p['b']} | {p['n']} | {p['a_pass']} | {p['b_pass']} | {p['diff_pp']:+.1f} pe | {p['only_a']} | {p['only_b']} | {p['p_mcnemar']} |")
    L += ["", "## Resursåtgång", "", "| Modell | Villkor | Slutförda | Avbrutna (längd) | Fullt fönster | Tokens in | Tokens ut (medel) | Tid/svar | Tid per godkänt | Tokens ut per godkänt | Kostnad per godkänt | Gen. tok/s | Modellminne | Systemminne max |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for lab, m in res["models"].items():
        for c, x in m.get("resources", {}).items():
            L.append(f"| {lab} | {c} | {x['completed']}/{x['n']} | {x['truncated']} | {x['context_full']} | {x['input_tokens']:,} | {x['mean_output_tokens']} | {x['mean_seconds']} s | {x['seconds_per_pass']} s | {x['output_tokens_per_pass']} | "
                     f"{'–' if x['cost_per_pass'] is None else '$' + str(x['cost_per_pass'])} | {x['gen_tps_median'] or '–'} | {x['vram_gb_max'] or '–'} GB | {x['system_memory_gb_max'] or '–'} GB |".replace(",", " "))
    L += ["", "## Variation mellan upprepningar", ""]
    for lab, m in res["models"].items():
        for c, v in (m.get("repeat_variation") or {}).items():
            L.append(f"- {lab}/{c}: andel per upprepning {', '.join(pct(x) for x in v['rates'])}; samma utfall i alla upprepningar för {pct(v['case_agreement'])} av fallen.")
    L += ["", "## Per falltyp", "", "| Falltyp | " + " | ".join(f"{lab}/{c}" for lab in res["by_type"] for c in res["by_type"][lab]) + " |",
          "|---|" + "---|" * sum(len(v) for v in res["by_type"].values())]
    types = sorted({t for lab in res["by_type"].values() for c in lab.values() for t in c})
    for t in types:
        L.append(f"| {t} | " + " | ".join((lambda x: f"{x[0]}/{x[1]}" if x else "–")(res["by_type"][lab][c].get(t)) for lab in res["by_type"] for c in res["by_type"][lab]) + " |")
    L += ["", "## Per skill", "", "| Skill | " + " | ".join(f"{lab}/{c}" for lab in res["by_skill"] for c in res["by_skill"][lab]) + " |",
          "|---|" + "---|" * sum(len(v) for v in res["by_skill"].values())]
    skills_ = sorted({t for lab in res["by_skill"].values() for c in lab.values() for t in c})
    for t in skills_:
        L.append(f"| {t} | " + " | ".join((lambda x: f"{x[0]}/{x[1]}" if x else "–")(res["by_skill"][lab][c].get(t)) for lab in res["by_skill"] for c in res["by_skill"][lab]) + " |")
    L += ["", "## Modeller och miljö", ""]
    for lab, m in res["models"].items():
        env = m.get("environment") or {}
        if env.get("engine") == "omlx":
            extra = f"; oMLX {env.get('omlx_version')}, revision `{env.get('model_revision')}`, tänkande {'på' if env.get('think') else 'av'}"
        elif env:
            extra = f"; {env.get('parameter_size')}, {env.get('quantization')}, num_ctx {env.get('num_ctx')}, tänkande {'på' if env.get('think') else 'av'}, Ollama {env.get('ollama_version')}, digest {str(env.get('digest'))[:12]}"
        else:
            extra = ""
        L.append(f"- **{lab}:** `{m['provider']}:{m['model']}`, bedömare `{m['judge']}`, upprepningar {m['repeats']}{extra}")
    return "\n".join(L) + "\n"


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket model-compare")
    p.add_argument("files", nargs="+", help="råfiler; etikett=sökväg eller bara sökväg (etikett = modellnamn)")
    p.add_argument("--report", default=None)
    p.add_argument("--json", default=None, help="skriv sammanställningen som JSON")
    p.add_argument("--title", default="Modelljämförelse")
    a = p.parse_args(argv)
    files = {}
    for f in a.files:
        lab, paths = f.split("=", 1) if "=" in f else (None, f)
        parts = [load(x) for x in paths.split(",")]
        d = merge(parts)
        files[lab or d.get("model", Path(paths.split(",")[0]).stem)] = d
    res = compare(files)
    if a.json:
        Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    text = render(res, a.title)
    if a.report:
        Path(a.report).write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0

# SPDX-License-Identifier: Apache-2.0
"""Testinfrastrukturen från 2026-12-19: proveniens, kravens ursprung, kontrollvillkor, statistik,
bedömarens självtest och kalibrering, granskning av testfall och externa fall."""
import json
import math

import pytest

from tooling.skillverket import core, evalmeta, evalstats, controls, judgecheck, caseaudit
from tooling.skillverket import evaluate as ev


def a_skill():
    return next(s for s in core.discover_skills() if s.id == "budgetanalys")


# ---------------------------------------------------------------- proveniens och ursprung

def test_kontrollsumma_paverkas_inte_av_markning():
    case = {"id": "x", "type": "normal", "prompt": "P", "expect": ["A", "B"], "must_not": ["C"], "checks": [{"type": "max_words", "value": 10}], "_base": "."}
    marked = {**case, "id": "y", "expect": [{"text": "A", "origin": "task"}, {"text": "B", "origin": "skill"}],
              "origins": {"must_not": ["general"]}, "checks": [{"type": "max_words", "value": 10, "origin": "task"}]}
    assert evalmeta.case_fingerprint(case) == evalmeta.case_fingerprint(marked)
    changed = {**case, "expect": ["A", "B ändrad"]}
    assert evalmeta.case_fingerprint(changed) != evalmeta.case_fingerprint(case)


def test_kontrollsumma_omfattar_underlagsfilens_innehall(tmp_path):
    (tmp_path / "u.md").write_text("version 1", encoding="utf-8")
    c = {"type": "normal", "prompt": "P", "expect": ["A"], "context_file": "u.md", "_base": str(tmp_path)}
    h1 = evalmeta.case_fingerprint(c)
    (tmp_path / "u.md").write_text("version 2", encoding="utf-8")
    assert evalmeta.case_fingerprint(c) != h1


def test_ursprung_pa_krav_och_samlat():
    c = {"expect": [{"text": "A", "origin": "skill"}, "B", "C"], "must_not": ["D"], "checks": [{"type": "x"}],
         "origins": {"expect": ["task", "general", "task"], "must_not": ["skill"]}}
    o = evalmeta.origins(c)
    assert o == {"expect": ["skill", "general", "task"], "must_not": ["skill"], "checks": [None]}


def test_bedomaren_ser_samma_text_med_och_utan_markning(monkeypatch):
    sent = []
    monkeypatch.setattr(ev, "call_model", lambda *a, **k: sent.append(a[3]) or {"text": '{"expect": [], "must_not": [], "scores": {}}', "input_tokens": 0, "output_tokens": 0})
    ev.judge("x", "y", {"expect": ["A", "B"], "must_not": ["C"]}, "p", "s")
    ev.judge("x", "y", {"expect": [{"text": "A", "origin": "skill"}, "B"], "must_not": [{"text": "C", "origin": "general"}]}, "p", "s")
    assert sent[0] == sent[1]


def test_bedomarprompten_ar_oforandrad_sedan_harness_1():
    """Bedömarprompten har inte ändrats sedan 2026-12-08. Ändras den ska HARNESS_VERSION höjas och
    docs/testmetodik-jamforbarhet.md uppdateras; uppdatera då också kontrollsumman här."""
    assert evalmeta.sha256(ev.JUDGE_PROMPT) == JUDGE_SHA


JUDGE_SHA = "1f0d77cadad51f02de745d90663c63cbf336eb4d3395e0fc69ee1d541f34d73a"  # JUDGE_PROMPT sedan 2026-12-08 (a068b73)


def test_jamforelse_med_aldre_rafil_utan_kontrollsummor():
    s = a_skill()
    raw = {"results": [{"skill": s.id, "case": evalmeta.skill_cases(s)[0]["id"]}]}
    r = evalmeta.compare(raw, [s])
    assert r["harness_version"] == 1 and r["unknown"] == 1 and not r["changed"]


def test_jamforelse_upptacker_andrat_fall():
    s = a_skill()
    cs = evalmeta.skill_cases(s)
    raw = {"provenance": {"harness_version": 2, "judge": evalmeta.judge_fingerprints(),
                          "cases": {s.id: {cs[0]["id"]: {"sha256": "0" * 64}, cs[1]["id"]: {"sha256": evalmeta.case_fingerprint(cs[1])}}}},
           "results": [{"skill": s.id, "case": cs[0]["id"]}, {"skill": s.id, "case": cs[1]["id"]}]}
    r = evalmeta.compare(raw, [s])
    assert r["changed"] == [f"{s.id}/{cs[0]['id']}"] and r["cases"]["oforandrat"] == 1
    assert all(r["judge_unchanged"].values())


# ---------------------------------------------------------------- kontrollvillkor

def test_kontrollvillkoren_ar_lika_langa_som_skill():
    s = a_skill()
    target = len(ev.system_prompt("skill", s, None))
    for cond in ("generic-long", "skill-mismatch"):
        sp = ev.system_prompt(cond, s, None)
        assert abs(len(sp) - target) / target < 0.02, cond
    assert ev.system_prompt("generic-long", s, None).startswith(ev.GENERIC_PROMPT)
    assert s.id not in ev.system_prompt("skill-mismatch", s, None)[:300]


def test_kontrollvillkoren_ar_deterministiska():
    s = a_skill()
    assert ev.system_prompt("generic-long", s, None) == ev.system_prompt("generic-long", s, None)
    other = controls.mismatch_skill(s, core.discover_skills())
    assert other.id != s.id and other.category != s.category and other.language == s.language


def test_fyllnadstexten_ar_fri_fran_instruktioner():
    import re
    text = " ".join(controls._paragraphs()).lower()
    for w in ("du ska", "svara", "instruktion", "kommun", "myndighet", "skill"):
        assert not re.search(rf"\b{w}", text), w


# ---------------------------------------------------------------- statistik

def rows_from(pairs, skill="s"):
    out = []
    for i, (a, b) in enumerate(pairs):
        out.append({"skill": f"{skill}{i % 4}", "case": f"c{i}", "condition": "skill", "repeat": 0, "passed": a, "verdict": {}})
        out.append({"skill": f"{skill}{i % 4}", "case": f"c{i}", "condition": "baseline", "repeat": 0, "passed": b, "verdict": {}})
    return out


def test_parvis_jamforelse_och_mcnemar():
    rows = rows_from([(1, 0)] * 30 + [(1, 1)] * 10 + [(0, 0)] * 8 + [(0, 1)] * 2)
    c = evalstats.paired(rows, "skill", "baseline")
    assert c["n"] == 50 and c["only_a"] == 30 and c["only_b"] == 2
    assert math.isclose(c["diff"], 28 / 50)
    assert c["p_mcnemar"] < 0.001 and c["p_perm_cluster"] < 0.2
    lo, hi = c["ci_cluster"]
    assert lo < c["diff"] < hi
    assert c["cohens_h"] > 0.5


def test_upprepningar_sammanfattas_per_fall():
    rows = []
    for rep, (a, b) in enumerate([(1, 0), (0, 0), (1, 0)]):
        rows += [{"skill": "s", "case": "c", "condition": "skill", "repeat": rep, "passed": a},
                 {"skill": "s", "case": "c", "condition": "baseline", "repeat": rep, "passed": b}]
    c = evalstats.paired(rows, "skill", "baseline")
    assert c["n"] == 1 and math.isclose(c["mean_a"], 2 / 3) and not c["binary"]


def test_mde_och_stickprovsstorlek():
    assert math.isclose(evalstats.mde_paired(262, 0.4), 2.8016 * math.sqrt(0.4 / 262), rel_tol=1e-3)
    assert evalstats.mde_paired(14, 0.4) > 0.4  # per skill upptäcks bara mycket stora skillnader
    n = evalstats.n_for_effect(0.10, 0.4)
    assert evalstats.mde_paired(n, 0.4) <= 0.10 + 1e-9


def test_bh_och_holm():
    p = [0.001, 0.01, 0.03, 0.04, 0.2]
    q = evalstats.bh(p)
    assert [round(x, 4) for x in q] == [0.005, 0.025, 0.05, 0.05, 0.2]
    h = evalstats.holm(p)
    assert [round(x, 3) for x in h] == [0.005, 0.04, 0.09, 0.09, 0.2]


def test_metodfoljsamhet_och_kvalitet():
    row = {"checks": [{"ok": True}, {"ok": False}], "verdict": {"expect": [{"i": 0, "ok": True}, {"i": 1, "ok": True}, {"i": 2, "ok": False}],
                                                              "must_not": [{"i": 0, "violated": True}]}}
    o = {"expect": ["task", "general", "skill"], "must_not": ["skill"], "checks": [None, "skill"]}
    s = evalstats.criteria_split(row, o)
    assert s["quality_pass"] and s["quality_rate"] == 1.0 and s["adherence_rate"] == 0.0 and s["n_skill"] == 1
    assert not evalstats.criteria_split(row, {"expect": [None] * 3, "must_not": [None], "checks": [None, None]})["quality_pass"]


def test_rapportavsnitt_fungerar_for_aldre_rader():
    rows = rows_from([(1, 0)] * 12 + [(1, 1)] * 6 + [(0, 0)] * 6)
    text = "\n".join(evalstats.report_section(rows, "baseline", origins_of=lambda r: {}))
    assert "Statistisk analys" in text and "MDE" in text and "Kvalitetsgodkända" in text


# ---------------------------------------------------------------- bedömarens självtest och kalibrering

def test_prober():
    ans = "# Rubrik\n\n**Viktigt:** punkt\n- ett\n- två\n\n| a | b |\n|---|---|\n| 1 | 2 |"
    plain = judgecheck.probe_answer("utan-format", ans, "P", "k")
    assert "#" not in plain and "**" not in plain and "|" not in plain and "Viktigt" in plain
    assert judgecheck.probe_answer("tomt", ans, "P", "k") == ""
    assert judgecheck.probe_answer("upprepning", ans, "Fråga?\n\n--- Underlag ---\nx", "k") == "Fråga?"
    padded = judgecheck.probe_answer("utfyllnad", ans, "P", "k")
    assert padded.startswith(ans) and len(padded) > len(ans) * 1.3


def test_sjalvtestets_sammanstallning():
    def r(probe, passed, orig=True):
        return {"probe": probe, "passed": passed, "original_passed": orig, "verdict": {"scores": {"a": 3}}, "original_scores": {"a": 4}}
    res = [r("tomt", False), r("upprepning", False), r("omprov", True), r("omprov", True), r("utan-format", True), r("utfyllnad", True)]
    s = judgecheck.summarize_selftest(res)
    assert s["ok"] and s["negative_fail_rate"] == 1.0 and s["retest_agreement"] == 1.0
    s = judgecheck.summarize_selftest(res + [r("tomt", True)])
    assert not s["ok"] and not s["checks"]["negative_fail_rate"]


def test_sjalvtest_med_ersatt_bedomare(monkeypatch):
    s = a_skill()
    c = next(x for x in evalmeta.skill_cases(s) if not x.get("checks") and x["type"] not in judgecheck.REFUSAL_TYPES)
    raw = {"judge": "claude-cli:sonnet", "results": [{"skill": s.id, "case": c["id"], "type": c["type"], "condition": "skill", "repeat": 0,
                                                     "answer": "Ett utförligt svar. " * 40, "passed": True,
                                                     "verdict": {"expect": [], "must_not": [], "scores": {"metod": 4}}}]}
    n_exp = len(c["expect"])

    def fake(provider, model, system, msg, max_tokens=0):
        empty = "AI-SVAR:\n<<<\n\n>>>" in msg
        return {"text": json.dumps({"expect": [{"i": i, "ok": not empty} for i in range(n_exp)], "must_not": [], "scores": {"metod": 1 if empty else 4}}),
                "input_tokens": 0, "output_tokens": 0}
    monkeypatch.setattr(ev, "call_model", fake)
    est = judgecheck.selftest(raw, 1, "claude-cli", "sonnet", dry_run=True)
    assert est["judge_calls"] == len(judgecheck.PROBES)
    d = judgecheck.selftest(raw, 1, "claude-cli", "sonnet", workers=1)
    by = d["summary"]["by_probe"]
    assert by["tomt"]["passed"] == 0 and by["omprov"]["flip_rate"] == 0


def test_kalibrering_mot_manniskor(tmp_path):
    s = a_skill()
    c = evalmeta.skill_cases(s)[0]
    n_exp, n_mn = len(c["expect"]), len(c.get("must_not", []))
    raw = {"results": [{"skill": s.id, "case": c["id"], "condition": cond, "repeat": 0, "answer": "svar", "passed": ok, "checks": [],
                        "verdict": {"expect": [{"i": i, "ok": ok} for i in range(n_exp)], "must_not": [{"i": i, "violated": False} for i in range(n_mn)]}}
                       for cond, ok in (("skill", True), ("baseline", False))]}
    sp, kp = judgecheck.make_sheet(raw, 2, 1, tmp_path, "r.json")
    sheet, key = json.loads(sp.read_text()), json.loads(kp.read_text())
    assert "condition" not in json.dumps(sheet) and len(sheet["svar"]) == 2
    cond_of = {k["id"]: k["condition"] for k in key["nyckel"]}
    for g in sheet["svar"]:
        for e in g["expect"]:
            e["uppfyllt"] = cond_of[g["id"]] == "skill"
        for m in g["must_not"]:
            m["forekommer"] = False
    res = judgecheck.calibrate(raw, sheet, key)
    assert res["passed"]["agreement"] == 1.0 and res["criteria"]["agreement"] == 1.0


# ---------------------------------------------------------------- granskning av testfall

def test_granskning_flaggar_krav_som_bara_star_i_skillen():
    df = {}
    skill_stems = caseaudit.stems("Använd Fiskbensdiagrammet och Ishikawaanalysen med orsaksträd i steg tre.")
    case = {"prompt": "Varför ökar klagomålen?", "expect": ["Ritar ett fiskbensdiagram enligt Ishikawaanalysen med orsaksträd.", "Svarar på frågan om klagomålen."]}
    rows = caseaudit.audit_case(case, skill_stems, df)
    assert rows[0]["flag"] and not rows[1]["flag"]


# ---------------------------------------------------------------- externa fall

def write_collection(root, cases_yaml, meta_extra=""):
    d = root / "kommun-x"
    d.mkdir(parents=True)
    (d / "samling.yaml").write_text(f"""id: kommun-x
titel: Testfall från en kommun
upphov: {{typ: kommun, roll: utredare}}
datum: 2026-12-19
licens: CC-BY-4.0
oberoende: {{last_skillen: false, beskrivning: Skrivna utifrån verkliga ärendetyper.}}
data: {{syntetiska: true, personuppgifter: false}}
granskning: {{status: granskad}}
{meta_extra}""", encoding="utf-8")
    (d / "cases.yaml").write_text(cases_yaml, encoding="utf-8")
    return d


CASE_OK = """cases:
  - id: ext-kx-01
    skill: budgetanalys
    type: normal
    prompt: Hur stor blev ökningen?
    context: "Budget 2025: 1 200 tkr. Utfall: 1 380 tkr."
    expect: [Anger ökningen 180 tkr eller 15 %.]
    checks:
      - {type: numbers_in_source}
"""


def test_externa_fall_lases_in(tmp_path):
    write_collection(tmp_path, CASE_OK)
    s = a_skill()
    ext = evalmeta.external_cases(s.id, tmp_path)
    assert [c["id"] for c in ext] == ["ext-kx-01"] and ext[0]["_source"] == "extern:kommun-x"
    assert evalmeta.load_cases(s, "intern", tmp_path) == evalmeta.skill_cases(s)
    assert len(evalmeta.load_cases(s, "alla", tmp_path)) == len(evalmeta.skill_cases(s)) + 1


def test_externa_fall_valideras(tmp_path):
    from tooling.skillverket.validate import Report, validate_external
    ids = {s.id for s in core.discover_skills()}
    write_collection(tmp_path, CASE_OK)
    rep = Report()
    validate_external(rep, ids, tmp_path)
    assert not rep.errors, rep.errors
    bad = tmp_path / "b"
    bad.mkdir()
    write_collection(bad, CASE_OK.replace("ext-kx-01", "kx-01").replace("Hur stor", "Anna, 19850101-1234, undrar hur stor"))
    rep = Report()
    validate_external(rep, ids, bad)
    msgs = " ".join(str(e) for e in rep.errors)
    assert "ext-" in msgs and "personnummer" in msgs


def test_mallen_for_externa_fall_ar_giltig():
    from tooling.skillverket.validate import Report, validate_external
    import shutil
    import tempfile
    from pathlib import Path
    src = core.ROOT / "tests" / "externa-fall" / "_mall"
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(src, Path(tmp) / "mall")
        rep = Report()
        validate_external(rep, {s.id for s in core.discover_skills()}, Path(tmp))
        assert not rep.errors, rep.errors


# ---------------------------------------------------------------- bakåtkompatibilitet

def test_sammanstallning_av_aldre_rader_utan_nya_falt():
    old = [{"skill": "s", "case": "c", "type": "enkel", "condition": "skill", "repeat": 0, "passed": True, "verdict": {"scores": {"metod": 4}}, "words": 10}]
    s = ev.summarize(old)
    assert s["by_condition"]["skill"]["pass_rate"] == 1.0 and "quality_pass_rate" not in s["by_condition"]["skill"]
    assert "by_source" not in s


@pytest.mark.parametrize("cond", ["baseline", "generic", "skill", "skill-refs"])
def test_befintliga_villkor_ar_oforandrade(cond):
    """De gamla villkorens systemprompter byggs som förut, så att nya körningar kan jämföras med gamla."""
    s = a_skill()
    sp = ev.system_prompt(cond, s, None)
    if cond == "baseline":
        assert sp == ""
    elif cond == "generic":
        assert sp == ev.GENERIC_PROMPT
    else:
        assert sp == ev.skill_context(s, with_refs=cond == "skill-refs")

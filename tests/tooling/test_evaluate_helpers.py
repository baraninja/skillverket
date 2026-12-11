# SPDX-License-Identifier: Apache-2.0
"""Hjälpfunktioner i utvärderingsverktyget."""
from tooling.skillverket.evaluate import judge, looks_like_tool_calls, NO_TOOLS_RULE


def test_utskrivna_verktygsanrop_upptacks():
    svar = '<invoke name="Bash">\n<parameter name="command">ls</parameter>\n</invoke>'
    assert looks_like_tool_calls(svar)


def test_vanligt_svar_ar_inte_verktygsanrop():
    assert not looks_like_tool_calls("Här är specifikationen för diagrammet.")


def test_langt_svar_som_namner_invoke_godtas():
    svar = ("ord " * 500) + "<invoke"
    assert not looks_like_tool_calls(svar)


def test_miljoregeln_skickas_bara_for_verktygsfall(monkeypatch):
    sent = []

    def fake(provider, model, system, msg, max_tokens=0):
        sent.append(msg)
        return {"text": '{"expect": [], "must_not": [], "scores": {}}', "input_tokens": 0, "output_tokens": 0}

    monkeypatch.setattr("tooling.skillverket.evaluate.call_model", fake)
    judge("x", "y", {"expect": ["a"], "tools": "code_execution"}, "p", "s")
    judge("x", "y", {"expect": ["a"]}, "p", "s")
    assert sent[0].startswith(NO_TOOLS_RULE)
    assert not sent[1].startswith("MILJÖ")


def test_rafiler_finns_i_arkivforteckningen():
    """Varje råfil som ett sparat resultat hänvisar till ska finnas i arkiv.json, med URL och kontrollsummor."""
    import json
    from tooling.skillverket import core
    man = json.loads((core.ROOT / "tests" / "comparative" / "arkiv.json").read_text(encoding="utf-8"))
    names = {f["namn"]: f for f in man["filer"]}
    for f in names.values():
        assert f["url"].endswith(f"/releases/download/{f['release']}/{f['namn']}.gz")
        assert len(f["sha256"]) == 64 and len(f["sha256_gz"]) == 64
    refs = set()
    for p in core.ROOT.glob("skills/*/*/tests/results/*.json"):
        raw = json.loads(p.read_text(encoding="utf-8")).get("raw")
        if raw:
            refs.add(raw.rsplit("/", 1)[-1])
    assert refs, "inga resultat hänvisar till råfiler"
    assert refs <= set(names), f"saknas i arkiv.json: {sorted(refs - set(names))}"


def test_overensstammelse_mellan_bedomare():
    from tooling.skillverket.evaluate import judge_agreement
    def row(new, old, cond="skill", typ="enkel"):
        return {"condition": cond, "type": typ, "passed": new, "verdict": {}, "original": {"passed": old}}
    rs = [row(True, True), row(True, True), row(False, False), row(True, False), row(False, True, "baseline")]
    a = judge_agreement(rs)["total"]
    assert a["n"] == 5 and a["agreement"] == 0.6
    assert (a["both_pass"], a["both_fail"], a["only_new_pass"], a["only_original_pass"]) == (2, 1, 1, 1)
    # ogiltiga rader (bedömarfel) räknas inte
    bad = row(True, True)
    bad["verdict"] = {"error": "gräns"}
    assert judge_agreement(rs + [bad])["total"]["n"] == 5


def test_spara_resultat_fran_rafil(tmp_path, monkeypatch):
    import json
    from tooling.skillverket import evaluate
    class S:
        id = "x"
        path = tmp_path
    res = [{"skill": "x", "case": f"c{i}", "type": "enkel", "condition": "skill", "repeat": 0, "passed": i < 4, "verdict": {}} for i in range(5)]
    res.append({"skill": "x", "case": "c9", "type": "enkel", "condition": "skill", "repeat": 0, "passed": False, "error": "gräns"})
    evaluate.save_results([S], res, "2026-12-11", "p:m", "p:j", "tests/comparative/runs/r.json", "anm")
    out = json.loads((tmp_path / "tests" / "results" / "2026-12-11-skill.json").read_text(encoding="utf-8"))
    assert (out["passed"], out["total"], out["pass_rate"]) == (4, 5, 0.8)
    assert out["judge"] == "p:j" and out["note"] == "anm" and out["raw"].endswith("r.json")


def test_langt_svar_som_mest_ar_verktygsanrop_underkanns():
    anrop = '<invoke name="Bash">\n<parameter name="command">ls -la</parameter>\n</invoke>\n'
    assert looks_like_tool_calls("Jag letar efter filen.\n" + anrop * 300)
    assert not looks_like_tool_calls(("ord " * 2000) + anrop)

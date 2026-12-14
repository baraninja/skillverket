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


def test_ollama_anrop_matning_och_neutral_systemprompt(monkeypatch):
    """Lokala modeller: samma neutrala systemprompt i baseline, kontextfönster och tänkande läge skickas, mätvärden sparas."""
    from tooling.skillverket import evaluate
    sent = {}

    def fake(path, body=None, timeout=0):
        if path == "/api/chat":
            sent.update(body)
            return {"message": {"content": "Svar.", "thinking": ""}, "done_reason": "length", "prompt_eval_count": 32000,
                    "eval_count": 760, "prompt_eval_duration": 4e9, "eval_duration": 2e10, "load_duration": 1e9}
        return {"models": [{"name": "m:1", "size": 9e9, "size_vram": 9e9, "context_length": 32768}]}

    monkeypatch.setattr(evaluate, "_ollama_json", fake)
    monkeypatch.setattr(evaluate, "_memory_used_gb", lambda: 20.0)
    monkeypatch.setitem(evaluate.LOCAL, "num_ctx", 32768)
    monkeypatch.setitem(evaluate.LOCAL, "think", False)
    r = evaluate.call_model("ollama", "m:1", "", "Fråga?", max_tokens=4000)
    assert sent["messages"][0] == {"role": "system", "content": "Du är en hjälpsam assistent."}
    assert sent["options"]["num_ctx"] == 32768 and sent["options"]["num_predict"] == 4000 and sent["think"] is False
    loc = r["local"]
    assert r["input_tokens"] == 32000 and r["output_tokens"] == 760 and loc["gen_tps"] == 38.0
    assert loc["truncated_output"] and loc["context_full"] and loc["vram_gb"] == 9.0


def test_save_sparras_for_lokala_modeller():
    import pytest
    from tooling.skillverket import evaluate
    with pytest.raises(SystemExit, match="lokala modeller"):
        evaluate.main(["--provider", "ollama", "--model", "m:1", "--judge-provider", "claude-cli", "--skills", "klarsprak", "--save"])


def test_modelcompare_statistik():
    from tooling.skillverket.modelcompare import compare, mcnemar_exact, wilson
    lo, hi = wilson(8, 10)
    assert 0.49 < lo < 0.5 and 0.94 < hi < 0.95
    assert mcnemar_exact(0, 6) < 0.05 and mcnemar_exact(3, 3) == 1.0

    def raw(model, passes):
        return {"provider": "x", "model": model, "judge": "j", "results": [
            {"skill": "s", "case": c, "type": "normal", "condition": cond, "repeat": 0, "passed": p, "answer": "a",
             "usage": {"input_tokens": 10, "output_tokens": 5, "seconds": 2.0}}
            for (c, cond), p in passes.items()]}
    a = raw("a", {("s-01", "baseline"): False, ("s-01", "skill"): True, ("s-x1", "baseline"): False, ("s-x1", "skill"): True})
    b = raw("b", {("s-01", "baseline"): True, ("s-x1", "baseline"): False})
    res = compare({"a": a, "b": b})
    assert res["skill_effect"]["a"]["diff_pp"] == 100.0
    assert res["models"]["a"]["rates"]["skill/osedda"]["k"] == 1
    pair = next(p for p in res["pairs"] if p["a"] == "a/skill" and p["b"] == "b/baseline" and p["group"] == "alla")
    assert pair["n"] == 2 and pair["only_a"] == 1 and pair["only_b"] == 0
    assert res["models"]["a"]["resources"]["skill"]["seconds_per_pass"] == 2.0


def test_modelcompare_slar_ihop_och_vagrar_olika_modeller():
    import pytest
    from tooling.skillverket.modelcompare import merge
    row = lambda c: {"skill": "s", "case": c, "type": "normal", "condition": "skill", "repeat": 0, "passed": True}  # noqa: E731
    a = {"provider": "ollama", "model": "m", "judge": "j", "environment": {"digest": "d", "num_ctx": 1}, "results": [row("s-01")]}
    b = {"provider": "ollama", "model": "m", "judge": "j", "environment": {"digest": "d", "num_ctx": 1}, "results": [row("s-02"), row("s-01")]}
    assert len(merge([a, b])["results"]) == 2
    with pytest.raises(SystemExit):
        merge([a, {**b, "environment": {"digest": "annan", "num_ctx": 1}}])
    with pytest.raises(SystemExit):
        merge([a, {**b, "model": "annan"}])


def test_omlx_anrop_tankande_av_och_matning(monkeypatch):
    from tooling.skillverket import evaluate as ev
    sent = {}

    def fake(path, body=None, timeout=1800):
        sent["path"], sent["body"] = path, body
        return {"choices": [{"message": {"content": "svar"}, "finish_reason": "length"}], "usage": {"prompt_tokens": 100, "completion_tokens": 50}}
    monkeypatch.setattr(ev, "_omlx_json", fake)
    monkeypatch.setattr(ev, "_memory_used_gb", lambda: 20.0)
    monkeypatch.setattr(ev, "_omlx_footprint_gb", lambda: 23.0)
    monkeypatch.setattr(ev, "_swap_used_gb", lambda: 1.0)
    r = ev.call_model("omlx", "m", "", "fråga", 300)
    assert sent["path"] == "/v1/chat/completions"
    assert sent["body"]["chat_template_kwargs"] == {"enable_thinking": False}
    assert sent["body"]["messages"][0]["content"] == "Du är en hjälpsam assistent."
    assert sent["body"]["max_tokens"] == 300
    assert r["input_tokens"] == 100 and r["output_tokens"] == 50 and r["cost_usd"] is None
    assert r["local"]["truncated_output"] is True and r["local"]["process_footprint_gb"] == 23.0


def test_complete_judging_bedomer_bara_svar_utan_giltig_bedomning(tmp_path, monkeypatch):
    import json
    from tooling.skillverket import core, evaluate as ev
    s = next(x for x in core.discover_skills() if x.id == "motessammanfattning")
    case = core.load_yaml(s.path / "tests" / "cases.yaml")["cases"][0]
    ok = {"skill": s.id, "case": case["id"], "type": case["type"], "condition": "skill", "repeat": 1, "answer": "a",
          "checks": [], "verdict": {"expected": [], "forbidden": []}, "passed": True}
    judge_failed = {**ok, "condition": "baseline", "verdict": {"error": "limit"}, "passed": False}
    no_answer = {"skill": s.id, "case": case["id"], "type": case["type"], "condition": "skill", "repeat": 2, "error": "limit", "passed": False}
    src = tmp_path / "2026-12-14-100000-omlx-X.json"
    src.write_text(json.dumps({"date": "2026-12-14", "provider": "omlx", "model": "X", "judge": "claude-cli:sonnet",
                               "environment": {"server": "omlx"}, "results": [ok, judge_failed, no_answer]}), encoding="utf-8")
    calls = []
    monkeypatch.setattr(ev, "judge", lambda *a, **k: calls.append(a[:2]) or {"expected": [], "forbidden": []})
    monkeypatch.setattr(ev.core, "ROOT", tmp_path)
    assert ev.complete_judging(src, {s.id: s}, 2) == 0
    out = json.loads(next((tmp_path / "tests" / "comparative" / "runs").glob("*.json")).read_text(encoding="utf-8"))
    assert calls == [("claude-cli", "sonnet")]
    assert out["environment"] == {"server": "omlx"} and out["judging_completed_from"] == src.name
    assert [ev.is_valid(r) for r in out["results"]] == [True, True, False]


def test_complete_judging_nas_utan_provider(tmp_path, monkeypatch):
    """Läget ska inte fastna i dry-run-uppskattningen när --provider utelämnas."""
    from tooling.skillverket import evaluate as ev
    seen = []
    monkeypatch.setattr(ev, "complete_judging", lambda src, by_id, workers: seen.append(src.name) or 0)
    assert ev.main(["--complete-judging", str(tmp_path / "x.json")]) == 0
    assert seen == ["x.json"]

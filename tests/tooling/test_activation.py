# SPDX-License-Identifier: Apache-2.0
"""Aktiveringstesterna: frågefilen, skillistor, avläsning av svar, mått och spärrar. Inga modellanrop."""
import json

import pytest

from tooling.skillverket import activation as act
from tooling.skillverket import core, evaluate


@pytest.fixture(scope="module")
def env():
    data, qs = act.load()
    return data, qs, {s.id: s for s in core.discover_skills()}


def test_fragefilen_ar_giltig_och_har_ratt_omfattning(env):
    data, qs, skills = env
    assert act.check(data, qs, skills) == []
    n = {t: sum(q["typ"] == t for q in qs) for t in ("positiv", "granne", "utan")}
    assert n == {"positiv": 72, "granne": 36, "utan": 20}
    assert sum(q["cc"] for q in qs) == 60
    assert 0.35 <= sum(q["urval"] == "validering" for q in qs) / len(qs) <= 0.45


def test_kontrollen_hittar_id_och_ordagrann_text(env):
    data, qs, skills = env
    bad = [{**qs[0], "id": "x", "fraga": "Gör en budgetanalys", "ratt": ["budgetanalys"]},
           {**qs[0], "id": "y", "fraga": "Hjälp med god ekonomisk hushållning, skatteunderlagsprognoser och statsbidrag", "ratt": ["budgetanalys"]},
           {**qs[0], "id": "z", "fraga": "Något annat", "ratt": ["finns-inte"]}]
    err = " ".join(act.check(data, bad, skills))
    assert "x: frågan innehåller" in err and "y: ordagrant" in err and "z: okänd skill" in err


def test_facit_finns_alltid_i_listan_och_plugins_finns(env):
    data, qs, skills = env
    for q in qs:
        for sc in act.SCOPES:
            assert set(q["ratt"] + q["godta"]) <= set(act.candidates(q, sc, skills))
            assert all((d / "skills").is_dir() for d in act.plugin_dirs(q, sc, skills))
    names = {p.name for d in act.plugin_dirs(qs[0], "alla", skills) for p in (d / "skills").iterdir()}
    assert names == set(skills)


def test_listan_ar_fast_per_upprepning_och_innehaller_kontrollskillen(env):
    data, _, skills = env
    ids, c = sorted(skills), data["kontrollskill"]
    a = act.listing(ids, c, skills, 1)
    assert a == act.listing(ids, c, skills, 1) != act.listing(ids, c, skills, 2)
    assert len(a.splitlines()) == len(skills) + 1 and f"- {c['id']}: " in a


def test_utfall():
    q = {"typ": "positiv", "ratt": ["a"], "godta": ["b"]}
    assert [act.outcome(q, c, "k") for c in ("a", "b", "c", None, "k", "inbyggd:dataviz")] == ["ratt", "ratt", "fel", "utebliven", "kontroll", "fel"]
    u = {"typ": "utan", "ratt": [], "godta": []}
    assert [act.outcome(u, c, "k") for c in (None, "a", "inbyggd:dataviz", "k")] == ["avstod", "onodig", "avstod", "kontroll"]


def test_tolkning_av_valtestets_svar():
    assert act.parse_choice('```json\n{"skill": "a"}\n```', {"a"}) == "a"
    assert act.parse_choice('{"skill": null}', {"a"}) is None
    assert act.parse_choice('{"skill": "påhittad"}', {"a"}) == "okänd:påhittad"
    for bad in ("Jag väljer a", '{"val": "a"}'):
        with pytest.raises(ValueError):
            act.parse_choice(bad, {"a"})


def stream(*content, result=None):
    return [json.dumps(e) for e in ({"type": "system", "subtype": "init", "mcp_servers": []}, {"type": "assistant", "message": {"content": list(content)}},
                                    {"type": "result", "subtype": "success", "total_cost_usd": 0.1, **(result or {})})]


def test_avlasning_av_claude_code():
    use = {"type": "tool_use", "name": "Skill", "input": {"skill": "finance-procurement:budgetanalys"}}
    r = act.parse_stream(stream(use, result={"subtype": "error_max_turns", "is_error": True}), {"budgetanalys"})
    assert r["chosen"] == "budgetanalys" and r["error"] is None and r["cost_usd"] == 0.1
    assert act.parse_stream(stream({"type": "text", "text": "Hej"}), {"budgetanalys"})["chosen"] is None
    assert act.parse_stream(stream({**use, "input": {"skill": "dataviz"}}), {"budgetanalys"})["chosen"] == "inbyggd:dataviz"
    assert act.parse_stream(stream(result={"is_error": True, "result": "API Error"}), set())["error"] == "API Error"
    assert act.parse_stream([], set())["error"]


def test_matt_vager_ihop_upprepningar_per_fraga():
    rows = [{"id": "a-p1", "skill": "a", "utfall": u} for u in ("ratt", "ratt", "fel")] + [{"id": "b-p1", "skill": "b", "utfall": "ratt"}]
    r = act._rate(rows, "ratt")
    assert r["andel"] == pytest.approx((2 / 3 + 1) / 2) and r["fragor"] == 2 and r["ki"][0] <= r["andel"] <= r["ki"][1]
    assert act._rate([], "ratt") is None


def test_rapporten_visar_inte_forvaxlingar_i_valideringsfragor(env):
    _, qs, _ = env
    val, dev = (next(q for q in qs if q["typ"] == "positiv" and q["urval"] == u) for u in ("validering", "utveckling"))
    rows = [{"id": q["id"], "typ": q["typ"], "skill": q["skill"], "urval": q["urval"], "scope": "alla", "repeat": 1, "chosen": c, "utfall": "fel"}
            for q, c in ((val, "hemligt-val"), (dev, "synligt-val"))]
    t = act.report({"part": "valtest", "model": "m-1", "date": "2026-12-25", "cost_usd": 0, "results": rows,
                    "provenance": {"questions_sha256": "x" * 64, "git_commit": "y"}}, qs)
    assert "synligt-val" in t and "hemligt-val" not in t


@pytest.fixture
def no_calls(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("modellanrop")
    monkeypatch.setattr(act, "call_choice", boom)
    monkeypatch.setattr(act, "call_cc", boom)


def test_standard_ar_torrkorning(no_calls):
    assert act.main(["run", "--part", "valtest", "--model", "claude-haiku-5-5"]) == 0


@pytest.mark.parametrize("extra,msg", [(["--model", "haiku"], "exakt modell-id"), (["--model", "claude-haiku-5-5"], "--max-usd"),
                                       (["--model", "claude-haiku-5-5", "--max-usd", "1"], "Facit")])
def test_sparrar_mot_oavsiktlig_korning(no_calls, monkeypatch, env, extra, msg):
    data, qs, _ = env
    monkeypatch.setattr(act, "load", lambda: ({**data, "granskad_av": None}, qs))
    with pytest.raises(SystemExit, match=msg):
        act.main(["run", "--part", "valtest", "--provider", "claude-cli", *extra])


def test_kostnadstaket_stoppar(monkeypatch, env):
    data, qs, skills = env
    monkeypatch.setattr(act, "call_choice", lambda *a: {"chosen": None, "cost_usd": 1.0})
    rows, stopped = act.execute(act.jobs(qs, "valtest", ["alla"], 1), "valtest", "m-1", data["kontrollskill"], skills, 3, 1)
    assert stopped and len(rows) == 3


def test_tak_som_nas_av_sista_anropet_ar_fullstandig_korning(monkeypatch, env):
    data, qs, skills = env
    js = act.jobs(qs, "valtest", ["alla"], 1)[:3]
    monkeypatch.setattr(act, "call_choice", lambda *a: {"chosen": None, "cost_usd": 1.0})
    rows, stopped = act.execute(js, "valtest", "m-1", data["kontrollskill"], skills, 3, 1)
    assert len(rows) == 3 and not stopped
    monkeypatch.setattr(act, "call_choice", lambda *a: {"error": "inte isolerad", "cost_usd": 1.0})
    assert act.execute(js[:1], "valtest", "m-1", data["kontrollskill"], skills, 3, 1)[1]


def test_priser_och_isolering():
    assert evaluate.price_for("claude-haiku-5-5", 100_001)["in"] == pytest.approx(0.5)
    assert evaluate.price_for("claude-haiku-5-5", 100_000)["in"] == pytest.approx(0.1)
    assert evaluate.PRICE_TABLE["sonnet"] == (2.0, 10.0)
    for flag in ("--strict-mcp-config", "--setting-sources", "--settings"):
        assert flag in evaluate.CLI_ISOLATION and flag in act.cc_command("m-1", [])


def test_eval_med_claude_cli_kors_isolerat(monkeypatch):
    seen = {}

    def fake(cmd, **k):
        seen["cmd"] = cmd
        return type("R", (), {"returncode": 0, "stdout": json.dumps({"result": "ok", "usage": {}}), "stderr": ""})()
    monkeypatch.setattr(evaluate.subprocess, "run", fake)
    evaluate.call_model("claude-cli", "claude-haiku-5-5", "", "Hej")
    assert "--strict-mcp-config" in seen["cmd"]


# ---------------------------------------------------------------- jämförelse av beskrivningar

PROV = core.ROOT / "tests" / "aktivering" / "omskrivning-2026-12-26.yaml"


def test_provfilen_ar_giltig_och_torrkors(no_calls, capsys):
    assert act.main(["compare", "--file", str(PROV), "--model", "claude-haiku-5-5"]) == 0
    assert '"fragor": 58' in capsys.readouterr().out


def test_variant_byter_bara_vald_beskrivning(tmp_path, env):
    import yaml
    _, _, skills = env
    root = act.write_variant(tmp_path / "v", {"budgetanalys": 'Ny text: med "citat"'}, skills)
    for f in root.glob("*/skills/*/SKILL.md"):
        orig = core.ROOT / "plugins" / f.relative_to(root)
        if f.parent.name == "budgetanalys":
            head, body = f.read_text(encoding="utf-8").split("\n---\n", 1)
            assert yaml.safe_load(head[4:])["description"] == 'Ny text: med "citat"'
            assert body == orig.read_text(encoding="utf-8").split("\n---\n", 1)[1]
        else:
            assert f.read_bytes() == orig.read_bytes()


def test_parad_skillnad():
    rows = [{"skill": "a", "id": i, "variant": v, "utfall": u} for i, v, u in
            [("1", "nuvarande", "utebliven"), ("1", "ny", "ratt"), ("2", "nuvarande", "ratt"), ("2", "ny", "ratt"), ("3", "ny", "ratt")]]
    d = act.paired_diff(rows, "ratt")
    assert d["diff"] == 0.5 and d["fragor"] == 2

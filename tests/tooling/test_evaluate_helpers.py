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

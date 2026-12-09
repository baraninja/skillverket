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

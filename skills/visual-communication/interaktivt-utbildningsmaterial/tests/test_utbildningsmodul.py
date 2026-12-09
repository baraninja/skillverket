# SPDX-License-Identifier: Apache-2.0
"""Tester för utbildningsmodul.py. Kör: python -m pytest skills/visual-communication/interaktivt-utbildningsmaterial/tests"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "shared" / "scripts"))
sys.path.insert(0, str(HERE.parent / "scripts"))

import utbildningsmodul as um  # noqa: E402

DEMO = HERE / "demo" / "offentlighet-sekretess.json"


def spec():
    return json.loads(DEMO.read_text(encoding="utf-8"))


def scen(noder, start="a"):
    return {"typ": "scenario", "start": start, "noder": noder}


def test_demos_och_exempel_validerar():
    um.validera(copy.deepcopy(um.EXEMPEL))
    for p in (HERE / "demo").glob("*.json"):
        varn, stat = um.validera(json.loads(p.read_text(encoding="utf-8")))
        assert stat["fragor"] >= 2 and stat["scenarier"] == 1


def test_scenario_giltigt():
    s = scen({"a": {"text": "?", "val": [{"text": "x", "till": "b"}, {"text": "y", "till": "c"}]},
              "b": {"slut": True, "text": "slut"}, "c": {"text": "?", "val": [{"text": "z", "till": "b"}]}})
    assert um.scenario_kontroll(s, "s") == []


@pytest.mark.parametrize("noder, fel", [
    ({"a": {"text": "?", "val": [{"text": "x", "till": "saknas"}]}}, "okänd nod"),
    ({"a": {"text": "?", "val": [{"text": "x", "till": "b"}]}, "b": {"slut": True}, "c": {"slut": True}}, "går inte att nå"),
    ({"a": {"text": "?", "val": [{"text": "x", "till": "b"}, {"text": "y", "till": "c"}]}, "b": {"slut": True},
      "c": {"text": "?", "val": [{"text": "z", "till": "c"}]}}, "ändlös slinga"),
    ({"a": {"text": "?"}}, "saknar val"),
])
def test_scenario_fel(noder, fel):
    assert any(fel in f for f in um.scenario_kontroll(scen(noder), "s"))


def test_scenario_utan_start():
    assert "startnoden" in um.scenario_kontroll(scen({"b": {"slut": True}}, start="a"), "s")[0]


@pytest.mark.parametrize("andring, fel", [
    (lambda s: s.pop("titel"), "titel"),
    (lambda s: s.update(avsnitt=[]), "avsnitt"),
    (lambda s: s["avsnitt"][0]["innehall"].append({"typ": "video"}), "okänd blocktyp"),
    (lambda s: s["avsnitt"][0]["innehall"].append({"typ": "fraga", "fraga": "?", "alternativ": [{"text": "a"}, {"text": "b"}]}), "inget alternativ"),
    (lambda s: s["avsnitt"][0]["innehall"].append({"typ": "fraga", "fraga": "?", "alternativ": [{"text": "a", "ratt": True}, {"text": "b", "ratt": True}]}), "flerval"),
    (lambda s: s["avsnitt"][0]["innehall"].append({"typ": "text", "text": "Se [källa:okand]."}), "källan"),
    (lambda s: s["avsnitt"][0]["innehall"].append({"typ": "text", "text": "Ärende " + "19850101" + "-1234"}), "personnummer"),
])
def test_validering_stoppar(andring, fel):
    s = spec()
    andring(s)
    with pytest.raises(um.SpecFel, match=fel):
        um.validera(s)


def test_varning_for_okand_term_och_ogranskad():
    s = spec()
    s["avsnitt"][0]["innehall"].append({"typ": "text", "text": "En [[diarieföring]]."})
    varn, _ = um.validera(s)
    assert any("diarieföring" in v for v in varn)
    assert any("granskad" in v for v in varn)


def test_lix():
    r = um.lix("Katten sover. Hunden springer fort.")
    assert r["meningar"] == 2 and r["ord"] == 5
    assert r["lix"] == round(5 / 2 + 100 * 1 / 5)
    assert um.lix_niva(20) == "mycket lättläst" and um.lix_niva(55) == "mycket svår"


def test_html_ar_fristaende_och_saker():
    s = spec()
    s["avsnitt"][0]["innehall"].append({"typ": "text", "text": "<script>alert(1)</script> och <img src=https://example.org/x.gif>"})
    um.validera(s)
    h = um.bygg_html(s)
    assert "default-src 'none'" in h
    assert "<script>alert(1)</script>" not in h and "&lt;script&gt;" in h
    assert not re.search(r'<(script|img|link|iframe)[^>]+(src|href)="https?:', h)
    assert "localStorage" in h and "SPARA=false" in h
    assert 'lang="sv"' in h and 'class="hoppa"' in h
    assert h.count("<fieldset>") == sum(1 for a in s["avsnitt"] for b in a["innehall"] if b["typ"] == "fraga")
    assert 'aria-live="polite"' in h and "Utkast." in h
    assert 'class="facit"' in h


def test_granskad_tar_bort_banderoll_och_spara_framsteg():
    s = spec()
    s["granskad"] = {"av": "Sakkunnig", "datum": "2026-12-09"}
    s["spara_framsteg"] = True
    um.validera(s)
    h = um.bygg_html(s)
    assert "Utkast." not in h and "Granskad av Sakkunnig" in h and "SPARA=true" in h


def test_json_i_skript_kan_inte_bryta_ut():
    s = copy.deepcopy(um.EXEMPEL)
    s["avsnitt"][0]["innehall"][1]["alternativ"][0]["aterkoppling"] = "</script><b>x</b>"
    um.validera(s)
    h = um.bygg_html(s)
    assert "</script><b>" not in h


def test_md_har_facit():
    s = spec()
    um.validera(s)
    md = um.bygg_md(s)
    assert "## Facit" in md and "## Källor" in md and "[[" not in md and "[källa:" not in md


def test_main_skriver_filer(tmp_path):
    assert um.main([str(DEMO), "--html", str(tmp_path / "m.html"), "--md", str(tmp_path / "m.md"),
                    "--rapport", str(tmp_path / "r.md")]) == 0
    assert "LIX" in (tmp_path / "r.md").read_text(encoding="utf-8")

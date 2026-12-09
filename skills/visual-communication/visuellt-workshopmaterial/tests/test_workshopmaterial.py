# SPDX-License-Identifier: Apache-2.0
"""Tester för workshopmaterial.py. Kör: python -m pytest skills/visual-communication/visuellt-workshopmaterial/tests"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "shared" / "scripts"))
sys.path.insert(0, str(HERE.parent / "scripts"))

import skillverket_tryck as tr  # noqa: E402
import workshopmaterial as wm  # noqa: E402

DEMO = HERE / "demo" / "etjanst-workshop.json"


def spec():
    return json.loads(DEMO.read_text(encoding="utf-8"))


def test_exempel_och_demo_validerar():
    wm.validera(copy.deepcopy(wm.EXEMPEL))
    for p in (HERE / "demo").glob("*.json"):
        wm.validera(json.loads(p.read_text(encoding="utf-8")))


@pytest.mark.parametrize("andring, fel", [
    (lambda s: s["material"][0].update(typ="okand"), "okänd typ"),
    (lambda s: s["material"][0].pop("rubrik"), "rubrik"),
    (lambda s: s["material"].append(copy.deepcopy(s["material"][0])), "två gånger"),
    (lambda s: s["material"].append({"typ": "prickrostning", "rubrik": "x", "alternativ": ["a"]}), "minst två"),
    (lambda s: s["material"].append({"typ": "prickrostning", "rubrik": "x", "alternativ": list("abcdefghijklmnopq")}), "högst 16"),
    (lambda s: s["material"].append({"typ": "fyrfalt", "rubrik": "x", "falt": [{"namn": "a"}]}), "exakt fyra"),
    (lambda s: s["material"].append({"typ": "retro", "rubrik": "x", "kolumner": [{"namn": "a"}]}), "2–5"),
    (lambda s: s["material"].append({"typ": "kundresa", "rubrik": "x"}), "faser"),
    (lambda s: s["material"][0].update(instruktion="Anna " + "1985" + "0101-" + "1234"), "personnummer"),
])
def test_validering_stoppar(andring, fel):
    s = spec()
    andring(s)
    with pytest.raises(wm.SpecFel, match=fel):
        wm.validera(s)


def test_varningar_for_manga_faser_och_prickar():
    s = {"material": [{"typ": "kundresa", "rubrik": "x", "faser": list("abcdefgh")},
                      {"typ": "prickrostning", "rubrik": "y", "alternativ": ["a", "b", "c"], "prickar": 3}]}
    v = wm.validera(s)
    assert any("7 faser" in x for x in v)
    assert any("svag sållning" in x for x in v)


def test_blandad_ordning_ar_reproducerbar_och_fullstandig():
    alt = [f"Alternativ {i}" for i in range(12)]
    a = wm.blandad_ordning(alt, 7)
    assert a == wm.blandad_ordning(alt, 7)
    assert [n for n, _ in a] == list(range(1, 13))
    assert sorted(t for _, t in a) == sorted(alt)
    assert [t for _, t in a] != alt
    assert [t for _, t in a] != [t for _, t in wm.blandad_ordning(alt, 8)]


def test_alla_typer_ritas_utan_overflode(tmp_path):
    s = spec()
    wm.validera(s)
    r = wm.Ritare(s)
    for i, m in enumerate(s["material"], 1):
        sc = r.blad(m, i, len(s["material"]))
        svg = sc.to_svg()
        assert svg.startswith("<svg") or svg.startswith("<?xml")
        assert m["rubrik"].split()[0] in svg
        assert not [v for v in sc.check() if "Utanför ytan" in v or "ryms inte" in v]


def test_stod_inte_beslut_finns_pa_matriser():
    s = {"material": [{"typ": "prioriteringsmatris", "rubrik": "Vilka idéer?"}]}
    wm.validera(s)
    svg = wm.Ritare(s).blad(s["material"][0], 1, 1).to_svg()
    assert "inte ett beslut" in svg


def test_pdf_har_ratt_sidstorlek_och_inbaddade_typsnitt(tmp_path):
    s = spec()
    assert wm.main([str(DEMO), "--pdf", str(tmp_path / "b.pdf"), "--drawio", str(tmp_path / "b.drawio")]) == 0
    k = tr.pdf_kontroll(str(tmp_path / "b.pdf"))
    assert k["sidor"] == len(s["material"])
    assert k["inbaddade"] and k["giltig_slut"]
    d = (tmp_path / "b.drawio").read_text(encoding="utf-8")
    assert d.count("<diagram") == len(s["material"])


def test_a3_storlek():
    w, h = tr.paper_pt("A3", landscape=True)
    assert round(w / tr.MM) == 420 and round(h / tr.MM) == 297

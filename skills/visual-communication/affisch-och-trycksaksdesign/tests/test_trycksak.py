# SPDX-License-Identifier: Apache-2.0
"""Tester för trycksak.py och de delade modulerna skillverket_qr och skillverket_tryck.
Kör: python -m pytest skills/visual-communication/affisch-och-trycksaksdesign/tests"""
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

import skillverket_qr  # noqa: E402
import skillverket_tryck as tr  # noqa: E402
import trycksak as ts  # noqa: E402

AFFISCH = HERE / "demo" / "oppet-hus-affisch.json"
FOLDER = HERE / "demo" / "offentlighetsprincipen-folder.json"


def last(p):
    return json.loads(p.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ QR

def _format_bits(m):
    s = len(m)
    bits = 0
    for i in range(8):
        bits |= m[8][s - 1 - i] << i
    for i in range(8, 15):
        bits |= m[s - 15 + i][8] << i
    return bits


@pytest.mark.parametrize("ecl, mask, varde", [("M", 0, 0b101010000010010), ("L", 0, 0b111011111000100)])
def test_qr_formatinformation_kanda_varden(ecl, mask, varde):
    m = skillverket_qr.qr_matrix("https://www.example.org/", ecl=ecl, mask=mask)
    assert _format_bits(m) == varde


def test_qr_versionsinformation_version_7():
    m = skillverket_qr.qr_matrix("x", version=7)
    s = len(m)
    bits = 0
    for i in range(18):
        bits |= m[i // 3][s - 11 + i % 3] << i
    assert s == 45 and bits == 0b000111110010010100


def test_qr_struktur_och_storlek():
    m = skillverket_qr.qr_matrix("https://www.exempelkommun.se/bibliotek")
    s = len(m)
    assert (s - 17) % 4 == 0
    finder = [[m[y][x] for x in range(7)] for y in range(7)]
    assert all(finder[0]) and all(finder[6]) and not any(finder[1][1:6]) and all(finder[3][2:5])
    assert [m[6][x] for x in range(8, s - 8)] == [x % 2 == 0 for x in range(8, s - 8)]
    assert m[s - 8][8] is True  # mörk modul


def test_qr_reed_solomon_rest_ar_noll():
    data = [32, 91, 11, 120, 209, 114, 220, 77, 67, 64, 236, 17, 236, 17, 236, 17]
    div = skillverket_qr.rs_divisor(10)
    ec = skillverket_qr.rs_remainder(data, div)
    assert len(ec) == 10
    assert skillverket_qr.rs_remainder(data + ec, div) == [0] * 10


def test_qr_kapacitet_och_grans():
    assert skillverket_qr.byte_capacity(1, "M") == 14
    assert skillverket_qr.byte_capacity(10, "M") == 213
    assert skillverket_qr.info("a" * 14)["version"] == 1
    assert skillverket_qr.info("a" * 15)["version"] == 2
    with pytest.raises(ValueError):
        skillverket_qr.qr_matrix("a" * 300)


def test_qr_min_storlek():
    assert skillverket_qr.min_size_mm(25) == pytest.approx(16.5)
    assert ts.qr_min_mm(0.15, 25) == 20
    assert ts.qr_min_mm(0.5, 25) == 50
    assert ts.qr_min_mm(3, 25) == 300


# ------------------------------------------------------------------ tumregler

def test_lasavstand_tumregel():
    assert ts.versalhojd_mm(12) == pytest.approx(3.05, abs=0.01)
    assert ts.lasavstand_m(12) == pytest.approx(1.0, abs=0.02)
    assert ts.lasavstand_m(ts.min_storlek_for(4)) >= 4
    assert ts.lasavstand_m(ts.min_storlek_for(4) - 1) < 4


def test_papper_och_cmyk():
    w, h = tr.paper_pt("500x700mm")
    assert round(w / tr.MM) == 500 and round(h / tr.MM) == 700
    assert tr.cmyk_naiv("#000000") == (0, 0, 0, 100)
    assert tr.cmyk_naiv("#FFFFFF") == (0, 0, 0, 0)


# ------------------------------------------------------------------ validering

@pytest.mark.parametrize("andring, fel", [
    (lambda s: s.update(produkt="banderoll"), "Okänd produkt"),
    (lambda s: s["innehall"].pop("rubrik"), "rubrik"),
    (lambda s: s["innehall"].pop("avsandare"), "avsandare"),
    (lambda s: s.update(utfall_mm=40), "utfall"),
    (lambda s: s["innehall"].update(kontakt="Ring " + "19850101" + "-1234"), "personnummer"),
])
def test_validering_stoppar(andring, fel):
    s = last(AFFISCH)
    andring(s)
    with pytest.raises(ts.SpecFel, match=fel):
        ts.validera(s)


def test_validering_varnar():
    s = last(AFFISCH)
    s["innehall"]["qr"]["url"] = "http://www.example.org/" + "x" * 40
    s["innehall"]["sprakversioner"] = [{"sprak": "العربية", "text": "مرحبا"}]
    v = ts.validera(s)
    assert any("https" in x for x in v) and any("höger-till-vänster" in x for x in v) and any("lång" in x for x in v)


def test_telefonnummer_ar_inte_personnummer():
    s = last(AFFISCH)
    s["innehall"]["kontakt"] = "Ring 0701234567 eller 070-123 45 67"
    ts.validera(s)


# ------------------------------------------------------------------ produktion

def test_affisch_pdf_med_utfall_och_boxar(tmp_path):
    s = last(AFFISCH)
    pdf = tmp_path / "a.pdf"
    assert ts.main([str(AFFISCH), "--pdf", str(pdf), "--rapport", str(tmp_path / "r.md"), "--text", str(tmp_path / "t.md")]) == 0
    k = tr.pdf_kontroll(str(pdf))
    assert k["sidor"] == 1 and k["inbaddade"] and k["giltig_slut"]
    tw, th = tr.paper_pt(s.get("format", "A3"))
    b = tr.mm(s.get("utfall_mm", 3))
    assert k["trimbox"] == 1 and k["bleedbox"] == 1
    raw = pdf.read_bytes().decode("latin-1")
    x0, y0, x1, y1 = map(float, re.search(r"/TrimBox \[([^\]]+)\]", raw).group(1).split())
    assert x1 - x0 == pytest.approx(tw, abs=0.5) and y1 - y0 == pytest.approx(th, abs=0.5)
    bx0, by0, bx1, by1 = map(float, re.search(r"/BleedBox \[([^\]]+)\]", raw).group(1).split())
    assert bx1 - bx0 == pytest.approx(tw + 2 * b, abs=0.5) and x0 - bx0 == pytest.approx(b, abs=0.5)
    rapport = (tmp_path / "r.md").read_text(encoding="utf-8")
    assert "RGB utan utdataprofil" in rapport and "QR-kod" in rapport
    assert s["innehall"]["rubrik"] in (tmp_path / "t.md").read_text(encoding="utf-8")


def test_folder_har_tva_sidor_och_falsar(tmp_path):
    s = last(FOLDER)
    ts.validera(s)
    lay = ts.Layout(s)
    sidor = lay.bygg()
    assert len(sidor) == 2
    assert lay.folds == [[97, 197], [100, 200]]


@pytest.mark.parametrize("produkt, sidor", [("flygblad", 2), ("rollup", 1)])
def test_ovriga_produkter(produkt, sidor):
    s = copy.deepcopy(ts.EXEMPEL)
    s["produkt"] = produkt
    s.pop("format", None)
    ts.validera(s)
    lay = ts.Layout(s)
    sc = lay.bygg()
    assert len(sc) == sidor
    assert not [w for p in sc for w in p.warnings if "fotzon" in w]
    k = lay.kontroller()
    assert not k["kontrast"]

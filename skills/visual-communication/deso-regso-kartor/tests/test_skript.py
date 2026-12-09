# SPDX-License-Identifier: Apache-2.0
"""Tester för deso-regso-kartors skript. Kör: python -m pytest skills/visual-communication/deso-regso-kartor/tests"""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(0, str(HERE.parents[3] / "shared" / "scripts"))

import skillverket_lokalkarta as L  # noqa: E402
import deso_extrakt as de  # noqa: E402
import deso_karta as dk  # noqa: E402
import deso_koder as kod  # noqa: E402

DEMO = HERE / "demo"


# ------------------------------------------------------------ koder

def test_deso_kod_tolkas_med_kommun_lan_och_kategori():
    p = kod.parse("0380C1010_DeSO2025")
    assert (p["niva"], p["kod"], p["kommun"], p["lan"], p["typ"], p["version"]) == ("deso", "0380C1010", "0380", "03", "C", "2025")


def test_regso_kod_och_tappad_nolla():
    p = kod.parse("380r055")
    assert p["niva"] == "regso" and p["kod"] == "0380R055" and p["kommun"] == "0380"
    assert any("nolla" in n for n in p["anmarkningar"])


def test_kod_utan_suffix_varnar_for_version():
    p = kod.parse("1280C1070")
    assert p["version"] is None
    assert any("2018" in n for n in p["anmarkningar"])


def test_matchning_stoppar_fel_version_och_raknar_saknade():
    res = kod.match(["0380A0010_DeSO2025", "0380A0020_DeSO2018", "0380A0030", "xyz"], {"0380A0010", "0380A0030", "0380A0040"})
    assert res["fel_version"] == ["0380A0020_DeSO2018"]
    assert res["utan_version"] == ["0380A0030"]
    assert res["saknas_i_data"] == ["0380A0040"]
    assert "xyz" in res["omatchade"]


# ------------------------------------------------------------ GeoPackage/WKB

def _wkb_polygon(rings, little=True):
    e = "<" if little else ">"
    b = bytes([1 if little else 0]) + struct.pack(e + "I", 3) + struct.pack(e + "I", len(rings))
    for r in rings:
        pts = r + [r[0]]
        b += struct.pack(e + "I", len(pts)) + b"".join(struct.pack(e + "dd", *p) for p in pts)
    return b


def test_gpkg_huvud_och_wkb_tolkas():
    ring = [(0.0, 0.0), (10.0, 0.0), (10.0, 10.0), (0.0, 10.0)]
    hole = [(2.0, 2.0), (4.0, 2.0), (4.0, 4.0)]
    wkb = _wkb_polygon([ring, hole])
    header = b"GP" + bytes([0, 0b00000011]) + struct.pack("<i", 3006) + struct.pack("<4d", 0, 10, 0, 10)
    polys = de.parse_wkb(de.gpkg_to_wkb(header + wkb))
    assert polys == [[ring, hole]]
    # MultiPolygon i big endian
    multi = bytes([0]) + struct.pack(">I", 6) + struct.pack(">I", 2) + _wkb_polygon([ring], False) + _wkb_polygon([hole], False)
    assert len(de.parse_wkb(multi)) == 2


# ------------------------------------------------------------ förenkling

def test_douglas_peucker_behaller_andpunkter_och_tar_bort_brus():
    line = [(0, 0), (1, 0.01), (2, -0.01), (3, 0), (4, 5), (5, 0)]
    s = de.dp(line, 0.1)
    assert s[0] == (0, 0) and s[-1] == (5, 0) and (4, 5) in s and (1, 0.01) not in s


def test_topologibevarande_forenkling_delar_gransen_exakt():
    # Två grannar som delar en brusig gräns; båda ska få exakt samma förenklade gräns.
    shared = [(100, y, ) for y in range(0, 101, 5)]
    shared = [(100 + (0.3 if i % 2 else -0.3), y) for i, (_, y) in enumerate(shared)]
    shared[0], shared[-1] = (100, 0), (100, 100)
    left = [(0, 0)] + shared + [(0, 100)]
    right = [(100, 0), (200, 0), (200, 100), (100, 100)] + list(reversed(shared[1:-1]))
    rows = [{"props": {"desokod": "0001A0001"}, "polys": [[left]]}, {"props": {"desokod": "0001A0002"}, "polys": [[right]]}]
    de.simplify_topology(rows, 2.0, 1.0)
    lset = {p for p in rows[0]["polys_s"][0][0] if p[0] == 100}
    rset = {p for p in rows[1]["polys_s"][0][0] if p[0] == 100}
    assert lset == rset == {(100, 0), (100, 100)}


def test_sjalvkorsning_upptacks_och_nypa_ringar_delas():
    bowtie = [(0, 0), (10, 10), (10, 0), (0, 10)]
    assert de.self_intersects([bowtie])
    assert not de.self_intersects([[(0, 0), (10, 0), (10, 10), (0, 10)]])
    pinched = [(0, 0), (10, 0), (10, 10), (5, 5), (6, 3), (4, 3), (5, 5), (0, 10)]
    loops = de.split_pinches(pinched)
    assert len(loops) == 2


def test_demoextraktet_har_sammanhangande_topologi():
    ex = L.Extract(DEMO / "uppsala-deso-2025.json")
    b = L.shared_boundaries(ex.features, lambda f: f["props"].get("regso"))
    assert len(ex.features) == 159
    assert len(b["yttre"]) == 1  # en sluten kommungräns – inga glipor mellan grannar
    assert len(b["inre"]) > 30


# ------------------------------------------------------------ karta och röjande

def test_karta_granskas_utan_fel(tmp_path):
    spec = json.loads((DEMO / "utbildning-deso.json").read_text(encoding="utf-8"))
    sc, meta, F, *_ = dk.build(spec, DEMO)
    assert not [f for f in F if f[0] == "FEL"]
    assert sum(meta["klasser"]["antal"]) == 159


def test_rojanderegel_undertrycker_och_varnar_for_differens():
    F = []
    vals = {"0380A0010": 50.0, "0380A0020": 20.0, "0380A0030": 90.0}
    spec = {"bas": {"0380A0010": 400, "0380A0020": 30, "0380A0030": 200},
            "taljare": {"0380A0010": 200, "0380A0020": 6, "0380A0030": 197},
            "rojandeskydd": {"min_bas": 50, "min_antal": 5}}
    _, supp, _ = dk.apply_disclosure(dict(vals), spec, F)
    assert supp == {"0380A0020", "0380A0030"}  # liten bas respektive nästan alla
    F2 = []
    spec["taljare"]["0380A0030"] = 100
    _, supp2, _ = dk.apply_disclosure(dict(vals), spec, F2)
    assert supp2 == {"0380A0020"} and any("differens" in t for lvl, t in F2)


def test_fel_version_i_data_ger_fel():
    F = []
    out = dk.normalize_keys({"0380A0010_DeSO2018": 1, "0380A0020_DeSO2025": 2}, "2025", F)
    assert out == {"0380A0020": 2} and any(lvl == "FEL" for lvl, _ in F)


def test_koordinattransform_tur_och_retur():
    e, n = L.wgs84_to_sweref(59.8586, 17.6389)
    lat, lon = L.sweref_to_wgs84(e, n)
    assert abs(lat - 59.8586) < 1e-8 and abs(lon - 17.6389) < 1e-8
    assert 640000 < e < 660000 and 6630000 < n < 6650000

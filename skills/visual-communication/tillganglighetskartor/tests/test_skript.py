# SPDX-License-Identifier: Apache-2.0
"""Tester för tillganglighetskartors skript. Kör: python -m pytest skills/visual-communication/tillganglighetskartor/tests"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(0, str(HERE.parents[3] / "shared" / "scripts"))

import skillverket_lokalkarta as L  # noqa: E402
import avstand as A  # noqa: E402
import tillganglighetskarta as T  # noqa: E402

DEMO = HERE / "demo"


def test_narmaste_punkt_fagelvagen_stammer_med_brute_force():
    services = [{"x": float(x), "y": float(y)} for x, y in [(0, 0), (5000, 0), (12000, 8000), (300, 9000)]]
    samples = [(float(x), float(y), 1.0, "p") for x in range(-2000, 14000, 1700) for y in range(-1000, 10000, 1300)]
    got = A.euclidean(samples, services)
    for s, (d, i) in zip(samples, got):
        exp = min(math.hypot(s[0] - p["x"], s[1] - p["y"]) for p in services)
        assert abs(d - exp) < 1e-6
        assert abs(math.hypot(s[0] - services[i]["x"], s[1] - services[i]["y"]) - exp) < 1e-6


def test_omvagsfaktor_multiplicerar():
    d, _ = A.euclidean([(300.0, 400.0, 1.0, "p")], [{"x": 0.0, "y": 0.0}], factor=1.3)[0]
    assert abs(d - 650.0) < 1e-9


def test_dijkstra_tar_omvagen_runt_en_barriar():
    # Två parallella vägar förbundna bara i ena änden: punkten "mitt emot" måste gå runt.
    net = A.Network()
    net.add_line([(0, 0), (1000, 0)], densify=100)
    net.add_line([(0, 200), (1000, 200)], densify=100)
    net.add_line([(1000, 0), (1000, 200)], densify=100)
    costs, far = A.network_costs(net, [(0.0, 210.0, 1.0, "x")], [{"x": 0.0, "y": -5.0}], False, None, 500)
    assert far == 0
    assert abs(costs[0][0] - (5 + 1000 + 200 + 1000 + 10)) < 1e-6
    assert net.components()[1] == 1


def test_restid_i_minuter_med_hastighet():
    net = A.Network()
    net.add_line([(0, 0), (1500, 0)], speed_kmh=15, densify=50)
    costs, _ = A.network_costs(net, [(1500.0, 0.0, 1.0, "x")], [{"x": 0.0, "y": 0.0}], True, 5, 500)
    assert abs(costs[0][0] - 6.0) < 1e-9  # 1,5 km i 15 km/h = 6 min


def test_osammanhangande_nat_ger_flera_komponenter_och_onabar_punkt():
    net = A.Network()
    net.add_line([(0, 0), (100, 0)])
    net.add_line([(5000, 0), (5100, 0)])
    assert net.components()[1] == 2
    costs, _ = A.network_costs(net, [(5050.0, 0.0, 2.0, "x")], [{"x": 0.0, "y": 0.0}], False, None, 500)
    assert costs[0][0] == float("inf")
    cov = A.coverage([(5050.0, 0.0, 2.0, "x")], costs, [1000])
    assert cov["ej_nabar"] == 2.0 and cov["band"][0]["antal"] == 0


def test_tackning_ar_kumulativ_och_summerar_ratt():
    samples = [(0, 0, 10.0, "a"), (0, 0, 30.0, "b"), (0, 0, 60.0, "c")]
    costs = [(100.0, 0), (800.0, 0), (3000.0, 0)]
    cov = A.coverage(samples, costs, [500, 1000, 5000])
    assert [b["antal"] for b in cov["band"]] == [10.0, 40.0, 100.0]
    assert cov["band"][-1]["andel"] == 100.0 and cov["total"] == 100.0
    assert A.weighted_quantile(samples, costs, 0.5) == 3000.0
    assert A.weighted_quantile(samples, costs, 0.4) == 800.0


def test_omradesbefolkning_fordelas_utan_forlust():
    sq = [[(0, 0), (1000, 0), (1000, 1000), (0, 1000)]]
    feats = [{"kod": "X", "rings": sq, "bbox": (0, 0, 1000, 1000)}]
    s = A.samples_from_areas(feats, {"X": 120}, "yta", 250)
    assert len(s) == 16 and abs(sum(p[2] for p in s) - 120) < 1e-9
    p = A.samples_from_areas(feats, {"X": 120}, "punkt")
    assert len(p) == 1 and L.point_in_rings(p[0][0], p[0][1], sq)


def test_gtfs_hallplatser_las_med_wgs84(tmp_path):
    f = tmp_path / "stops.txt"
    f.write_text("stop_id,stop_name,stop_lat,stop_lon\n1,Exempel,63.1767,14.6361\n", encoding="utf-8")
    pts = A.read_points(f)
    e, n = L.wgs84_to_sweref(63.1767, 14.6361)
    assert len(pts) == 1 and abs(pts[0]["x"] - e) < 1e-6 and abs(pts[0]["y"] - n) < 1e-6


def test_demo_forskolor_ger_rimlig_tackning():
    spec = json.loads((DEMO / "forskolor-ostersund.json").read_text(encoding="utf-8"))
    sc, meta, F, desc, samples, costs, foot = T.build(spec, DEMO)
    assert not [f for f in F if f[0] == "FEL"]
    andelar = [b["andel"] for b in meta["tackning"]["band"]]
    assert andelar == sorted(andelar) and 0 < andelar[0] < andelar[-1] <= 100
    assert meta["tackning"]["total"] == 3080


def test_fiktivt_natverk_hanger_ihop_och_flodbarriaren_verkar():
    spec = json.loads((DEMO / "bibliotek-exempelkommun.json").read_text(encoding="utf-8"))
    sc, meta, F, desc, samples, costs, foot = T.build(spec, DEMO)
    assert not [f for f in F if f[0] == "FEL"]
    assert meta["enhet"] == "min"
    assert not any("sammanhängande" in t for lvl, t in F if lvl == "VARNING")

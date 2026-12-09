# SPDX-License-Identifier: Apache-2.0
"""Tester för kartvisualiseringens skript. Kör: python -m pytest skills/visual-communication/kartvisualisering/tests"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(1, str(HERE.parents[3] / "shared" / "scripts"))  # delade moduler (shared_files)

import karta  # noqa: E402
import kartgranskning  # noqa: E402
import klassindelning as ki  # noqa: E402
import kodmatchning as km  # noqa: E402


# ------------------------------------------------------------ klassindelning

def _ssd(groups):
    return sum(sum((v - sum(g) / len(g)) ** 2 for v in g) for g in groups if g)


def test_jenks_ar_optimal_mot_fullstandig_sokning():
    vals = sorted([1, 2, 2.5, 4, 7, 7.5, 8, 15, 16, 30, 31, 33])
    edges, _ = ki.jenks_breaks(vals, 3)
    got = [[v for v in vals if ki.assign(v, edges) == c] for c in range(3)]
    best = min(_ssd([vals[:i], vals[i:j], vals[j:]]) for i, j in itertools.combinations(range(1, len(vals)), 2))
    assert abs(_ssd(got) - best) < 1e-9


def test_klasserna_tacker_omfanget_och_raknar_alla():
    vals = [45.8, 50.1, 61.9, 62.0, 70.3, 72.0, 78.9, 79.0, 84.9, 85.0, 96.8, 88.8, 77.7, 66.6, 55.5]
    for m in ["kvantiler", "lika", "jenks", "stdav"]:
        r = ki.classify(vals, m, 4)
        assert r["edges"][0] <= min(vals) and r["edges"][-1] >= max(vals)
        assert sum(r["counts"]) == len(vals)
        assert all(r["edges"][i] < r["edges"][i + 1] for i in range(r["k"]))


def test_divergerande_har_referensen_som_grans():
    vals = [-12, -8, -3, -1, 0.5, 2, 4, 9, 15, 22, 29, -6, -4, -2, 1, 3, 5, 7, 11, 13, 17, 19, -9, 6]
    r = ki.classify(vals, "divergerande", 6, reference=0)
    assert 0 in r["edges"]


def test_manuella_granser_och_svenska_etiketter():
    r = ki.classify([45.8, 59.9, 60.0, 75.2, 96.8], "manuell", breaks=[60, 70, 80, 90], unit="%")
    assert r["labels"][0].startswith("45,8–59,9")
    assert " %" in r["labels"][0]


def test_negativa_tal_far_typografiskt_minus():
    assert ki.fmt(-5.25, 1) == "−5,3" or ki.fmt(-5.25, 1) == "−5,2"
    assert ki.fmt(1234567, 0) == "1 234 567"


def test_saknade_och_skyddade_varden_raknas_inte_som_noll():
    r = ki.classify([10, 20, "..", None, "", 30, 40, 50, 60], "lika", 2)
    assert r["n"] == 6


# ------------------------------------------------------------ kodmatchning

def test_kodmatchning_av_rorig_lista():
    header, rows = km.read_table(HERE / "fixtures" / "rorig-kommunlista.csv")
    res = km.match_table(header, rows)
    m = res["matched"]
    assert res["niva"] == "kommun"
    assert "0114" in res["duplicates"]          # namn + kod utan inledande nolla
    assert "0331" in m                          # Heby 1917 -> 0331
    assert "1480" in m and "1280" in m          # Goteborg, Malmo stad
    assert "0139" in m                          # UPPLANDS-BRO
    assert "0980" in m                          # Gotland som kommun när nivån är kommun
    assert res["riket"]                         # riket hittas men ritas inte
    unmatched = {u["varde"] for u in res["unmatched"]}
    assert {"Södertelje", "Exempelby", "Region Skåne"} <= unmatched   # gissas inte fram
    sod = [u for u in res["unmatched"] if u["varde"] == "Södertelje"][0]
    assert any("0181" in s for s in sod["forslag"])
    assert m["0117"][0][1]["Andel (%)"] == ".."   # skyddat värde behålls


def test_kolada_regionid_tolkas_som_lan():
    header = ["id", "varde"]
    rows = [["0001", "5"], ["0014", "6"], ["0000", "7"], ["1", "3"]]
    res = km.match_table(header, rows, niva="lan")
    assert {"01", "14"} <= set(res["matched"])
    assert res["riket"]


def test_tvetydigt_namn_utan_niva_flaggas():
    code, lvl, notes, sugg = km.match_name("Stockholm", None, km.build_index(km.load_codes()), km.load_codes())
    assert code is None and len(sugg) == 2


# ------------------------------------------------------------ karta och granskning

def _spec():
    return json.loads((HERE / "demo" / "aldreboende-kolada.json").read_text(encoding="utf-8"))


def test_karta_ritar_alla_kommuner_och_skyddade_varden():
    sc, meta = karta.build(_spec())
    assert len(meta["drawn_codes"]) == 290
    p = meta["panels"][0]
    assert p["suppressed"] == 1 and p["missing"] == 2
    assert sum(p["counts"]) + p["suppressed"] + p["missing"] == 290
    svg = karta.to_svg(sc, meta)
    assert 'id="skillverket-karta"' in svg and "url(#skyddat)" in svg
    F = kartgranskning.check(meta, _spec(), svg)
    assert not [f for f in F if f["niva"] == "FEL"]


def test_granskning_hittar_namnnycklar_och_saknad_kalla():
    spec = {"typ": "koroplet", "niva": "lan", "titel": "T", "data": {"Stockholm": 1, "03": 2, "04": 3}}
    _, meta = karta.build(spec)
    F = kartgranskning.check(meta, spec)
    texts = " ".join(f["text"] for f in F if f["niva"] == "FEL")
    assert "namn" in texts and "Källa saknas" in texts


def test_antal_pa_koroplet_ger_varning():
    spec = {"typ": "koroplet", "niva": "lan", "titel": "T", "kalla": "Källa: test", "matt": "antal",
            "data": {k: i * 10 for i, k in enumerate(["01", "03", "04", "05", "06", "07", "08", "10", "12", "13", "14", "17"], 1)}}
    _, meta = karta.build(spec)
    assert any("Absoluta tal" in w for w in meta["warnings"])


def test_smamultiplar_delar_klassgranser():
    spec = json.loads((HERE / "demo" / "behorighet-smamultiplar.json").read_text(encoding="utf-8"))
    _, meta = karta.build(spec)
    assert len(meta["panels"]) == 3
    assert all(len(p["counts"]) == len(meta["classes"]["labels"]) for p in meta["panels"])


def test_html_ar_fristaende():
    sc, meta = karta.build(_spec())
    page = karta.to_html(sc, meta, _spec())
    assert "http://" not in page.replace('xmlns="http://www.w3.org/2000/svg"', "")
    assert "https://" not in page.split("<script>")[1]
    assert "<table>" in page and 'tabindex="0"' in page

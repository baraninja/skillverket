# SPDX-License-Identifier: Apache-2.0
"""Enhetstester för demografisk-analys. Kör: python -m pytest skills/data-statistics/demografisk-analys/tests

Modellen valideras mot kända fall: ren åldring, stationär befolkning, exakt återskapande av ett år,
balansekvationen, målnivå för fruktsamhet och SCB:s publicerade försörjningskvot för Gävle 2025.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import behov  # noqa: E402
import demografi_karna as dk  # noqa: E402
import framskrivning as fs  # noqa: E402
import komponenter  # noqa: E402
import struktur  # noqa: E402

N = 101


def tomma(n=N):
    return {k: [0.0] * n for k in dk.KON}


def antaganden(n=N, steg=1, q=0.0, f=None):
    return {"steg": steg, "n": n, "q": {k: [q] * n for k in dk.KON}, "f": f or [0.0] * n, "andel_pojkar": 0.5,
            "inrikes_utflyttning": tomma(n), "utvandring": tomma(n), "inrikes_inflyttning": tomma(n), "invandring": tomma(n)}


def syntetiskt_underlag():
    """Ett internt konsistent underlag för 2024–2025 (händelser stämmer exakt med folkmängden)."""
    p0 = {"man": [100.0 + a for a in range(N)], "kvinnor": [110.0 + a for a in range(N)]}
    d = {k: [0.0] * N for k in dk.KON}
    ut = {k: [0.0] * N for k in dk.KON}
    inn = {k: [0.0] * N for k in dk.KON}
    for k in dk.KON:
        for a in range(1, N):
            d[k][a] = round(0.001 * a * a / 10, 3)
            ut[k][a] = 5.0 if 18 <= a <= 30 else 1.0
            inn[k][a] = 4.0 if 18 <= a <= 30 else 2.0
    fodda_mor = [0.0] * 35
    for i in range(35):
        fodda_mor[i] = 3.0 if 10 <= i <= 20 else 0.5
    B = sum(fodda_mor)
    pojkar, flickor = B * 0.51, B * 0.49
    d["man"][0], d["kvinnor"][0] = 0.4, 0.3
    p1 = {}
    for k, b in (("man", pojkar), ("kvinnor", flickor)):
        p = [0.0] * N
        p[0] = b - d[k][0] - ut[k][0] + inn[k][0]
        for a in range(1, N):
            bas = p0[k][a - 1] + (p0[k][a] if a == N - 1 else 0)
            p[a] = bas - d[k][a] - ut[k][a] + inn[k][a]
        p1[k] = p
    nollor = {k: [0.0] * N for k in dk.KON}
    return {"ar": [2025], "befolkning": {"2024": p0, "2025": p1}, "doda": {"2025": d},
            "fodda": {"2025": {"moderns_alder_fran": 15, "antal": fodda_mor, "pojkar": pojkar, "flickor": flickor}},
            "inrikes_inflyttning": {"2025": inn}, "invandring": {"2025": nollor},
            "inrikes_utflyttning": {"2025": ut}, "utvandring": {"2025": nollor}}


# ------------------------------------------------------------------ kända fall för modellen

def test_ren_aldring_utan_handelser_flyttar_kohorterna_ett_steg():
    start = {"man": [float(a + 1) for a in range(N)], "kvinnor": [2.0 * (a + 1) for a in range(N)]}
    r = dk.framskriv(start, antaganden(), 2025, 2026)
    p = r["befolkning"][2026]
    assert p["man"][0] == 0
    assert p["man"][1:N - 1] == start["man"][0:N - 2]
    assert p["man"][N - 1] == start["man"][N - 2] + start["man"][N - 1]  # öppna klassen samlar
    assert math.isclose(dk.total(p), dk.total(start))


def test_femarsklasser_ren_aldring():
    g = 21
    start = {"man": [10.0] * g, "kvinnor": [20.0] * g}
    r = dk.framskriv(start, antaganden(g, 5), 2025, 2030)
    p = r["befolkning"][2030]
    assert p["kvinnor"][0] == 0 and p["kvinnor"][5] == 20.0 and p["kvinnor"][-1] == 40.0
    with pytest.raises(dk.SpecFel):
        dk.framskriv(start, antaganden(g, 5), 2025, 2027)


def test_stationar_befolkning_ar_oforandrad_med_konstanta_risker():
    """Konstant dödsrisk, inga flyttningar och fruktsamhet som ger samma antal födda varje år ⇒ stationär befolkning."""
    q = 0.02
    B = 1000.0
    pop = {k: [B / 2 * (1 - q) ** (a + 1) for a in range(N)] for k in dk.KON}
    for k in dk.KON:  # öppna klassen i jämvikt: P = P(99)(1-q) / q
        pop[k][N - 1] = pop[k][N - 2] * (1 - q) / q
    kv = pop["kvinnor"]
    f = [0.0] * N
    fert = range(20, 40)
    tot = sum(kv[a] for a in fert)
    for a in fert:
        f[a] = B / tot
    r = dk.framskriv(pop, antaganden(q=q, f=f), 2025, 2045)
    for ar in (2030, 2045):
        for k in dk.KON:
            assert max(abs(x - y) for x, y in zip(r["befolkning"][ar][k], pop[k])) < 1e-6
    assert math.isclose(r["komponenter"][2045]["fodda"], B, rel_tol=1e-9)
    assert math.isclose(r["komponenter"][2045]["doda"], B, rel_tol=1e-6)


def test_ett_ar_aterskapas_exakt_med_skattade_antaganden():
    u = syntetiskt_underlag()
    ant, _ = dk.skatta(u, {"dodlighet": "egen", "fruktsamhet": "egen"})
    r = dk.framskriv(u["befolkning"]["2024"], ant, 2024, 2025)
    for k in dk.KON:
        for x, y in zip(r["befolkning"][2025][k], u["befolkning"]["2025"][k]):
            assert abs(x - y) < 1e-9
    assert abs(dk.balans_underlag(u)[2025]) < 1e-9


def test_balansekvationen_galler_i_alla_scenarier():
    u = syntetiskt_underlag()
    ant, _ = dk.skatta(u, {"dodlighet": "egen", "fruktsamhet": "egen", "utjamning": 3})
    for scen in ({}, {"inrikes_inflyttning": 1.3, "extra_inflyttning": {"2027": 50}}, {"dodlighet": {"2025": 1, "2035": 0.7}}):
        r = dk.framskriv(u["befolkning"]["2025"], ant, 2025, 2035, scen)
        assert dk.balanskontroll(r) < 1e-8
    a5 = dk.till_femar(ant, u["befolkning"]["2025"], u)
    st = {k: dk.till_femarsklasser(u["befolkning"]["2025"][k]) for k in dk.KON}
    assert dk.balanskontroll(dk.framskriv(st, a5, 2025, 2040)) < 1e-8


def test_utjamning_bevarar_summan():
    u = syntetiskt_underlag()
    a1, _ = dk.skatta(u, {"utjamning": 1})
    a5, _ = dk.skatta(u, {"utjamning": 5})
    for k in dk.KON:
        assert math.isclose(sum(a1["inrikes_inflyttning"][k]), sum(a5["inrikes_inflyttning"][k]))


def test_tfr_malniva_och_scenariofaktorer():
    u = syntetiskt_underlag()
    ant, _ = dk.skatta(u)
    r = dk.framskriv(u["befolkning"]["2025"], ant, 2025, 2030, {"tfr": 1.6})
    assert math.isclose(r["komponenter"][2030]["tfr"], 1.6, rel_tol=1e-9)
    bas = dk.framskriv(u["befolkning"]["2025"], ant, 2025, 2030)
    hog = dk.framskriv(u["befolkning"]["2025"], ant, 2025, 2030, {"inrikes_inflyttning": 1.2})
    ett = dk.framskriv(u["befolkning"]["2025"], ant, 2025, 2030, {"inrikes_inflyttning": 1.0})
    assert dk.total(hog["befolkning"][2030]) > dk.total(bas["befolkning"][2030])
    assert math.isclose(dk.total(ett["befolkning"][2030]), dk.total(bas["befolkning"][2030]))


def test_tidsbana_interpoleras_linjart():
    assert dk.varde_for_ar({"2025": 1.0, "2035": 0.8}, 2030) == pytest.approx(0.9)
    assert dk.varde_for_ar({"2025": 1.0, "2035": 0.8}, 2050) == pytest.approx(0.8)
    assert dk.varde_for_ar(None, 2030) == 1.0


def test_referens_smr_kraver_referens_och_ger_kvot():
    u = syntetiskt_underlag()
    with pytest.raises(dk.SpecFel):
        dk.skatta(u, {"dodlighet": "referens_smr"})
    ant, _ = dk.skatta(u, {"dodlighet": "referens_smr"}, referens=u)
    assert ant["skattning"]["smr"]["man"] == pytest.approx(1.0)


def test_kalibrering_till_publicerad_total():
    pop = {"man": [10.0, 20.0, 30.0], "kvinnor": [5.0, 5.0, 10.0]}
    k = dk.kalibrera(pop, {"man": 66, "kvinnor": 20})
    assert sum(k["man"]) == pytest.approx(66) and k["man"][2] / k["man"][0] == pytest.approx(3)


# ------------------------------------------------------------------ mått och tabeller

def test_forsorjningskvot_gavle_2025_stammer_med_scb():
    """SCB:s publicerade försörjningskvot för Gävle 2025 (TAB4642) är 76,8."""
    spec = json.loads((HERE / "demo" / "gavle-framskrivning.json").read_text(encoding="utf-8"))
    p = spec["underlag"]["befolkning"]["2025"]
    fk = dk.forsorjningskvot(p["man"], p["kvinnor"])
    assert round(fk["total"], 1) == pytest.approx(76.8, abs=0.1)


def test_aldersgrupper_maste_folja_klassgranser():
    lst = [1.0] * 21
    assert dk.grupp_summa(lst, 20, 64, 5) == 9
    assert dk.grupp_summa(lst, 80, None, 5) == 5
    with pytest.raises(dk.SpecFel):
        dk.grupp_summa(lst, 6, 15, 5)
    with pytest.raises(dk.SpecFel):
        dk.grupp_summa([1.0] * N, 90, 100, 1)  # skär öppna klassen 100+


def test_komponenter_rest_och_perioder():
    spec = {"data": {"ar": [2020, 2021, 2022], "folkmangd": [1000, 1010, 1000], "fodda": [10, 12, 9],
                     "doda": [15, 14, 16], "inrikes_inflyttning": [50, 60, 40], "inrikes_utflyttning": [45, 50, 40],
                     "invandring": [5, 6, 2], "utvandring": [2, 4, 3], "justering": [0, 0, 0]},
            "perioder": [{"namn": "2021–2022", "fran": 2021, "till": 2022}]}
    R = komponenter.berakna(spec)
    r21 = R["rader"][0]
    assert r21["folkokning"] == 10 and r21["fodelseoverskott"] == -2 and r21["flyttnetto"] == 12 and r21["rest"] == 0
    assert R["rader"][1]["rest"] == -10 + 7 - 0 + 1  # −10 − (−7 + 0 − 1)
    assert R["perioder"][0]["folkokning"] == 0
    assert any("Små tal" in v for v in R["varningar"])
    vf = komponenter.vattenfall(R)
    assert sum(s["varde"] for s in vf["data"]["steg"][:-1]) == vf["data"]["steg"][-1]["varde"]


def test_struktur_varnar_nar_framskrivning_och_utfall_blandas():
    p = {"man": [10.0] * N, "kvinnor": [10.0] * N}
    spec = {"befolkning": {"2025": dict(p, typ="utfall"), "2024": dict(p, typ="framskrivning", kalla="X")}}
    R = struktur.berakna(spec)
    assert any("blandas" in v for v in R["varningar"])
    with pytest.raises(dk.SpecFel):
        struktur.berakna({"befolkning": {"2025": p}})  # omärkt år


def test_behov_ar_malgrupp_ganger_tackningsgrad_och_csv_tur_och_retur(tmp_path):
    u = syntetiskt_underlag()
    spec = {"startar": 2025, "slutar": 2027, "underlag": u, "skattning": {}}
    (tmp_path / "f.json").write_text(json.dumps(spec), encoding="utf-8")
    R = fs.kor(spec)
    fs.skriv_csv(R, tmp_path / "bef.csv")
    bspec = {"befolkning": {"csv": "bef.csv"},
             "verksamheter": [{"namn": "Förskola", "aldrar": [1, 5], "tackningsgrad": 0.9, "kalla": "test"},
                              {"namn": "Äldre", "aldrar": [80, None], "tackningsgrad": {"2025": 0.2, "2027": 0.1}, "kalla": "test"}]}
    (tmp_path / "b.json").write_text(json.dumps(bspec), encoding="utf-8")
    B = behov.berakna(bspec, tmp_path / "b.json")
    p25 = R["scenarier"][0]["res"]["befolkning"][2025]
    malg = sum(p25["man"][1:6]) + sum(p25["kvinnor"][1:6])
    ar, n, beh = B["res"][0]["serier"][0]["punkter"][0]
    assert ar == 2025 and n == pytest.approx(malg, rel=1e-6) and beh == pytest.approx(0.9 * malg, rel=1e-6)
    ar, n, beh = B["res"][1]["serier"][0]["punkter"][1]
    assert beh == pytest.approx(0.15 * n)
    with pytest.raises(dk.SpecFel):
        bspec["verksamheter"][0]["tackningsgrad"] = 88.6  # procent i stället för andel
        behov.berakna(bspec, tmp_path / "b.json")


def test_svensk_formatering():
    assert dk.fmt(-1234.5, 1) == "−1\u00a0234,5"  # hårt mellanslag
    assert dk.fmt_tecken(0.2, 0) == "0"
    assert dk.fmt_tecken(12, 0) == "+12"

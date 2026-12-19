# SPDX-License-Identifier: Apache-2.0
"""Deterministisk sifferkontroll (tooling/skillverket/numcheck.py)."""
import pytest

from tooling.skillverket import numcheck as nc
from tooling.skillverket.evaluate import run_checks

SRC = "Kostnad 2023: 1 234 500 kr. Kostnad 2024: 1 456 000 kr. Invånare 80+: 1 520 av 24 500. Andel i hemtjänst 41,3 %."


def vals(text, **kw):
    return [n.value for n in nc.extract(text, **kw)]


def test_svenska_talformat():
    assert vals("1 234 567,89 och 0.25 samt −3,5 och -2") == [1234567.89, 0.25, -3.5, -2]
    assert vals("hårt mellanslag 12 345 och smalt 9 000") == [12345, 9000]


def test_intervall_ar_inte_minus():
    assert vals("10–20 personer och 10 – 20 och 10-20") == [10, 20, 10, 20, 10, 20]


def test_ignoreras():
    text = "Enligt 5 kap. 3 § och 12 § samt SFS 2009:400, möte 2026-12-19 kl. 14.30, 24 augusti, rubrik 5.1 och #595959."
    assert vals(text) == []
    assert vals("Åren 2023 och 2024 jämförs.") == []
    assert vals("Åren 2023 och 2024 jämförs.", ignore_years=False) == [2023, 2024]
    assert vals("## 5.1 Mål\n1. Första punkten\n- 12 personer") == [12]


def test_skala_och_procent():
    n = nc.extract("1,2 miljoner kr, 45 tkr, 12 % och 3 procentenheter")
    assert (n[0].value, n[0].scale) == (1.2, 1e6)
    assert n[1].scale == 1e3
    assert n[2].percent and n[3].pp


@pytest.mark.parametrize("answer,how", [
    ("Kostnaden 2024 var 1 456 000 kr.", "i underlaget"),
    ("Ökningen var 221 500 kr.", "differens"),
    ("Det är en ökning med 17,9 %.", "procentuell förändring"),
    ("Andelen 80+ är 6,2 %.", "andel i procent"),
    ("Det motsvarar 62 per 1 000 invånare.", "per 1 000"),
    ("Kostnaden blev 1,46 miljoner kronor.", "annan skala"),
])
def test_sparbara_tal(answer, how):
    r = nc.check(answer, SRC)
    assert not r.unsupported, r.as_dict()
    assert how in {h for _, h in r.supported}


def test_pahittat_tal_flaggas():
    r = nc.check("Kostnaden per brukare är 87 400 kr.", SRC)
    assert [n.text for n in r.unsupported] == ["87 400"]


def test_sma_heltal_hoppas_over_men_inte_decimaltal():
    r = nc.check("Tre steg: 3 möten och 2,7 % bortfall.", "Kostnad 1 234 500 kr.")
    assert [n.text for n in r.checked] == ["2,7"]
    assert len(r.unsupported) == 1


def test_avrundning_enligt_visad_precision():
    src = "Andel 41,349 %."
    assert not nc.check("Andelen är 41,3 %.", src).unsupported
    assert not nc.check("Andelen är 41 %.", src).unsupported
    assert nc.check("Andelen är 41,5 %.", src).unsupported


def test_extra_values_for_harledning_i_tva_steg():
    src = "A: 45 av 180. B: 26 av 65."  # 25 % och 40 %: skillnaden 15 procentenheter kräver två räknesteg
    assert nc.check("Skillnaden är 15,0 procentenheter.", src).unsupported
    assert not nc.check("Skillnaden är 15,0 procentenheter.", src, extra_values=[15.0]).unsupported


def test_number_present():
    assert nc.number_present("Ökningen blev 18,0 %.", [17.98])
    assert not nc.number_present("Ökningen blev 19 %.", [17.98])
    assert nc.number_present("Ökningen blev 19 %.", [17.98], tolerance=1.5)


def test_chance_rate_okar_med_underlagets_storlek():
    small = nc.chance_rate("Kostnad 1 234 500 kr.")
    big = nc.chance_rate(" ".join(f"Rad {i}: {1000 + 137 * i} kr och {i * 3 + 7},{i % 10} %." for i in range(40)))
    assert small < 0.05 < big


def test_kontrolltyper_i_run_checks():
    checks = [{"type": "numbers_in_source"}, {"type": "number_present", "value": 221500}]
    out = run_checks("Ökningen var 221 500 kr, och 87 400 kr per brukare.", checks, source=SRC)
    assert [c["ok"] for c in out] == [False, True]
    assert out[0]["detail"]["unsupported_values"] == ["87 400"]
    out = run_checks("Ökningen var 221 500 kr.", [{"type": "numbers_in_source", "max_unsupported": 0}], source=SRC)
    assert out[0]["ok"]


def test_rakneord_i_underlaget():
    src = "Projektledare: Femtio… femton procent av ärendena saknar fastighetsbeteckning."
    assert not nc.check("Ungefär 15 % av ärendena saknar fastighetsbeteckning.", src).unsupported
    assert nc.check("Ungefär 17 % av ärendena saknar fastighetsbeteckning.", src).unsupported

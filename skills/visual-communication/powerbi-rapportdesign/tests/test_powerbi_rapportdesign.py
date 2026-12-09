# SPDX-License-Identifier: Apache-2.0
"""Enhetstester för powerbi-rapportdesigns skript (tema, DAX, skiss, PBIR-skelett)."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import skillverket_design as ad  # noqa: E402
import dax_bibliotek as dax  # noqa: E402
import pbi_tema  # noqa: E402
import pbir_skelett  # noqa: E402
import rapportskiss as rs  # noqa: E402

DEMO = HERE / "demo"


# ---------- tema ----------

@pytest.mark.parametrize("expr", sorted(ad.EXPRESSIONS))
def test_tema_alla_uttryck_strukturellt_giltiga(expr):
    theme, _ = pbi_tema.build_theme(expr, None, {})
    assert pbi_tema.structural_errors(theme) == []
    assert set(theme) <= pbi_tema.TOP_LEVEL
    assert len(theme["dataColors"]) >= 6


def test_tema_fran_profil_och_kontrast():
    prof = ad.load_profile(DEMO / "exempelkommun-profil.json")
    theme, _ = pbi_tema.build_theme("institutionell", prof, {})
    assert theme["name"].endswith("(fiktiv)")
    assert pbi_tema.structural_errors(theme) == []
    bg = theme["background"]
    assert ad.contrast_ratio(theme["firstLevelElements"], bg) >= 4.5
    for k in ("good", "neutral", "bad"):
        assert ad.contrast_ratio(theme[k], bg) >= 3.0
    rows, warns = pbi_tema.contrast_report(theme)
    assert rows and isinstance(warns, list)


def test_tema_strukturkontroll_hittar_fel():
    theme, _ = pbi_tema.build_theme("datadriven", None, {})
    bad = dict(theme, okantFalt=1, dataColors=["#12345G"], background="blå")
    bad["textClasses"] = {"title": {"fontSize": 99}, "rubrik": {"color": "#000"}}
    errs = " ".join(pbi_tema.structural_errors(bad))
    for needle in ("okantFalt", "#12345G", "background", "rubrik", "fontSize"):
        assert needle in errs
    assert pbi_tema.structural_errors({"dataColors": []})  # name saknas


def test_tema_mot_microsofts_schema_om_tillgangligt():
    path = os.environ.get("SKILLVERKET_PBI_TEMASCHEMA")
    if not path or not Path(path).exists():
        pytest.skip("Sätt SKILLVERKET_PBI_TEMASCHEMA till reportThemeSchema-2.160.json för full validering")
    pytest.importorskip("jsonschema")
    for expr in sorted(ad.EXPRESSIONS):
        theme, _ = pbi_tema.build_theme(expr, None, {})
        assert pbi_tema.schema_errors(theme, path) == []


# ---------- DAX ----------

def _spec(*matt, **extra):
    return {"matttabell": "Mått", "datum": {"tabell": "Datum", "kolumn": "Datum"}, "matt": list(matt), **extra}


def test_dax_demo_alla_matt():
    spec = json.loads((DEMO / "hemtjanst-matt.json").read_text(encoding="utf-8"))
    text, rows, _ = dax.generate(spec)
    assert len(rows) == len(spec["matt"])
    assert text.count("MEASURE 'Mått'[") == len(rows)
    assert "DEFINE" in text and "EVALUATE" in text
    assert "DIVIDE" in text and "DATESINPERIOD" in text and "SAMEPERIODLASTYEAR" in text


def test_dax_andel_och_rullande_kvot():
    s = _spec({"namn": "T", "monster": "summa", "kolumn": "'F'[A]"}, {"namn": "N", "monster": "summa", "kolumn": "'F'[B]"},
              {"namn": "Andel", "monster": "andel", "taljare": "T", "namnare": "N"},
              {"namn": "R12", "monster": "rullande_12_kvot", "taljare": "T", "namnare": "N"})
    _, rows, _ = dax.generate(s)
    ex = {r["namn"]: r["uttryck"] for r in rows}
    assert "DIVIDE ( [T], [N] )" in ex["Andel"]
    assert "DATESINPERIOD ( 'Datum'[Datum], MAX ( 'Datum'[Datum] ), -12, MONTH )" in ex["R12"]
    assert "AVERAGE" not in ex["R12"]


def test_dax_forandring_skala_och_tomt_vid_saknat():
    s = _spec({"namn": "A", "monster": "summa", "kolumn": "'F'[A]"},
              {"namn": "D", "monster": "forandring", "matt": "A", "skala": 100})
    _, rows, _ = dax.generate(s)
    assert "( Nu - Fore ) * 100" in rows[1]["uttryck"]
    assert "NOT ISBLANK ( Nu ) && NOT ISBLANK ( Fore )" in rows[1]["uttryck"]


def test_dax_status_och_statustext():
    s = _spec({"namn": "V", "monster": "summa", "kolumn": "'F'[A]"},
              {"namn": "M", "monster": "mal", "kolumn": "'Mål'[Värde]", "aggregering": "MAX"},
              {"namn": "S", "monster": "status", "matt": "V", "mal": "M", "riktning": "lag_ar_bra", "tolerans": 1},
              {"namn": "ST", "monster": "statustext", "status": "S"})
    _, rows, warns = dax.generate(s)
    ex = {r["namn"]: r["uttryck"] for r in rows}
    assert '"good"' in ex["S"] and '"neutral"' in ex["S"] and "Varde <= Mal" in ex["S"]
    assert "▲" in ex["ST"] and "▼" in ex["ST"]
    assert any("tolerans" in w for w in warns)  # tolerans utan källa varnas


def test_dax_alttext_svensk_formatering():
    s = _spec({"namn": "A", "monster": "summa", "kolumn": "'F'[A]"},
              {"namn": "Alt", "monster": "alttext", "delar": ["Värdet är ", {"matt": "A", "format": "0.0 %"}]})
    _, rows, _ = dax.generate(s)
    assert '"sv-SE"' in rows[1]["uttryck"] and "uppgift saknas" in rows[1]["uttryck"]


@pytest.mark.parametrize("matt, fel", [
    ([{"namn": "A", "monster": "summa", "kolumn": "'F'[A]"}, {"namn": "A", "monster": "summa", "kolumn": "'F'[B]"}], "flera gånger"),
    ([{"namn": "A", "monster": "andel", "taljare": "X", "namnare": "Y"}], "inte finns"),
    ([{"namn": "A", "monster": "okant"}], "okant"),
    ([{"namn": "Mål", "monster": "mal", "varde": 0.9}], "kalla"),
    ([{"namn": "A", "monster": "egen", "uttryck": "SUM ( 'F'[A]"}], "obalanserade"),
])
def test_dax_felaktiga_specifikationer(matt, fel):
    with pytest.raises(dax.SpecError) as e:
        dax.generate(_spec(*matt))
    assert fel in str(e.value)


def test_dax_befintliga_matt_tillats_och_fast_mal_varnas():
    s = _spec({"namn": "Mål", "monster": "mal", "varde": 0.9, "kalla": "Verksamhetsplan 2027 (fiktiv)"},
              {"namn": "Diff", "monster": "skillnad", "matt": "Finns", "mot": "Mål"}, befintliga_matt=["Finns"])
    _, _, warns = dax.generate(s)
    assert any("fast målvärde" in w for w in warns)


# ---------- skiss och PBIR ----------

def test_skiss_demo_utan_fel_och_fel_upptacks():
    spec = json.loads((DEMO / "hemtjanst-rapport.json").read_text(encoding="utf-8"))
    errors, warns = rs.review(spec)
    assert errors == [] and warns == []
    bad = json.loads(json.dumps(spec))
    v = bad["sidor"][0]["visuals"]
    v[1] = dict(v[1], kol=0, rad=0)  # överlapp med rubriken
    v[2]["alttext"] = "x" * 251
    errors, _ = rs.review(bad)
    assert any("överlapp" in e.lower() for e in errors)
    assert any("250" in e for e in errors)


def test_pbir_skelett_struktur():
    spec = json.loads((DEMO / "hemtjanst-rapport.json").read_text(encoding="utf-8"))
    theme, _ = pbi_tema.build_theme("institutionell", None, {})
    files = pbir_skelett.build(spec, theme, "tema.json", "../M.SemanticModel", None)
    assert files["definition.pbir"]["datasetReference"] == {"byPath": {"path": "../M.SemanticModel"}}
    assert files["definition/report.json"]["themeCollection"]["customTheme"]["name"] == "tema.json"
    pages = files["definition/pages/pages.json"]["pageOrder"]
    assert len(pages) == len(spec["sidor"])
    visuals = [v for k, v in files.items() if k.endswith("visual.json")]
    assert len(visuals) == sum(len(p["visuals"]) for p in spec["sidor"])
    for v in visuals:
        assert len(v["name"]) <= 50 and all(c.isalnum() or c in "-_" for c in v["name"])
    with_alt = [v for v in visuals if "general" in v["visual"]["visualContainerObjects"]]
    assert with_alt and all("tabOrder" in v["position"] for v in with_alt)


def test_pbir_mot_microsofts_scheman_om_tillgangliga(tmp_path):
    root = os.environ.get("SKILLVERKET_PBIR_SCHEMAS")  # spegel av github.com/microsoft/json-schemas (mappen json-schemas)
    if not root or not Path(root).exists():
        pytest.skip("Sätt SKILLVERKET_PBIR_SCHEMAS till en lokal kopia av Microsofts json-schemas för full validering")
    jsonschema = pytest.importorskip("jsonschema")
    from referencing import Registry, Resource

    base = "https://developer.microsoft.com/json-schemas/"

    def retrieve(uri):
        return Resource.from_contents(json.loads((Path(root) / uri[len(base):]).read_text(encoding="utf-8")))

    reg = Registry(retrieve=retrieve)
    spec = json.loads((DEMO / "hemtjanst-rapport.json").read_text(encoding="utf-8"))
    files = pbir_skelett.build(spec, None, None, "../M.SemanticModel", None)
    for rel, doc in files.items():
        schema = retrieve(doc["$schema"]).contents
        errs = list(jsonschema.Draft7Validator(schema, registry=reg).iter_errors(doc))
        assert errs == [], f"{rel}: {errs[0].message}"

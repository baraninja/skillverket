# SPDX-License-Identifier: Apache-2.0
"""Enhetstester för visuell_brief.py."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import visuell_brief as vb  # noqa: E402

DEMO = HERE / "demo"


def _load(name):
    return json.loads((DEMO / name).read_text(encoding="utf-8"))


def test_demo_rekrytering_flaggar_saknat_samtycke():
    spec = _load("rekrytering-hemtjanst.json")
    doc, errors, warns = vb.build_html(spec, DEMO)
    assert errors == []
    assert any("samtycke" in w for w in warns)
    assert "Hos oss gör du skillnad" in doc and "illustrativ" in doc and "redaktionell" in doc
    assert "Fiktivt exempel" in doc


def test_demo_kris_utan_anmarkningar():
    spec = _load("kris-vattenlacka.json")
    _, errors, warns = vb.build_html(spec, DEMO)
    assert errors == [] and warns == []


def test_ai_bild_utan_markning_och_med_personer():
    spec = {"budskap": {"karnbudskap": "Kort budskap.", "uppmaning": "Gör så här"}, "malgrupper": [{"namn": "A"}],
            "kanaler": [{"namn": "Webb", "typ": "webb"}], "uttryck": "pedagogisk", "motivering": "x",
            "granskning": [{"roll": "x"}],
            "bilder": [{"beskrivning": "Realistisk bild av medarbetare", "typ": "ai-genererad", "personer": True, "alttext": "x"}]}
    errors, warns = vb.review(spec, None)
    text = " ".join(warns)
    assert errors == []
    assert "märkning" in text and "50.4" in text and "verktyg" in text


def test_fel_och_krislage():
    spec = {"lage": "kris", "budskap": {}, "malgrupper": [], "kanaler": [{"namn": "X", "typ": "brevduva"}],
            "uttryck": "cinematisk", "bilder": [{"beskrivning": "b", "typ": "foto"}]}
    errors, warns = vb.review(spec, None)
    e = " ".join(errors)
    assert "Kärnbudskap" in e and "Målgrupp" in e and "brevduva" in e
    w = " ".join(warns)
    assert "Krisläge" in w and "licens" in w and "alt-text" in w


def test_okant_uttryck_ger_fel_och_kontrastvarning():
    spec = {"budskap": {"karnbudskap": "ett " * 25}, "malgrupper": [{"namn": "a"}], "kanaler": [{"namn": "w", "typ": "webb"}],
            "uttryck": "barock"}
    errors, warns = vb.review(spec, None)
    assert any("barock" in x for x in errors)
    assert any("ord" in x for x in warns)
    import skillverket_design as ad
    t = ad.theme("institutionell", {"colors": {"text": "#BBBBBB"}})
    _, w2 = vb.review({"budskap": {"karnbudskap": "a", "uppmaning": "b"}, "malgrupper": [{}], "kanaler": [{"typ": "webb"}],
                       "uttryck": "institutionell", "motivering": "m", "granskning": [{}]}, t)
    assert any("Kontrast" in x for x in w2)


def test_cli_skriver_filer_och_felkod(tmp_path):
    out = tmp_path / "b.html"
    assert vb.main([str(DEMO / "kris-vattenlacka.json"), "--html", str(out), "--md", str(tmp_path / "b.md")]) == 0
    assert out.read_text(encoding="utf-8").startswith("<!DOCTYPE html>")
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"uttryck": "institutionell"}), encoding="utf-8")
    assert vb.main([str(bad), "--html", str(tmp_path / "x.html")]) == 1

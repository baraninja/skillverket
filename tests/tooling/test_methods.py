# SPDX-License-Identifier: Apache-2.0
"""Metodbiblioteket (ADR-0009): metodposter, validering, genererade verktygslådor, register och webbsidor."""
import copy
import json

import pytest
import yaml

from tooling.skillverket import build, core, validate

REF = "feynman-review"


@pytest.fixture
def ref_method():
    return copy.deepcopy(core.methods()[REF])


def method_errors(monkeypatch, methods: dict) -> list[str]:
    monkeypatch.setattr(core, "methods", lambda: methods)
    rep = validate.Report()
    validate.validate_methods(rep, core.discover_skills())
    return rep.errors


def test_referensmetoden_ar_giltig(monkeypatch):
    errs = [e for e in method_errors(monkeypatch, core.methods()) if "kompletterande metod" not in e]
    assert errs == []


def test_schema_kraver_tvasprakiga_falt(monkeypatch, ref_method):
    del ref_method["summary"]["en"]
    errs = method_errors(monkeypatch, {REF: ref_method})
    assert any(e.startswith(f"methods/{REF}.yaml") and "'en' is a required property" in e for e in errs)


def test_okant_omrade_skill_och_kalla_ger_fel(monkeypatch, ref_method):
    ref_method.update(area="inget-omrade", skills=["finns-inte"], sources=["okand-kalla"])
    errs = " | ".join(method_errors(monkeypatch, {REF: ref_method}))
    assert "okänt metodområde 'inget-omrade'" in errs
    assert "skillen 'finns-inte' finns inte" in errs
    assert "källan 'okand-kalla' finns inte" in errs


def test_metod_kan_inte_komplettera_sig_sjalv(monkeypatch, ref_method):
    ref_method["complementary"] = [{"method": REF, "why": {"sv": "x", "en": "x"}}]
    assert any("komplettera sig själv" in e for e in method_errors(monkeypatch, {REF: ref_method}))


def test_id_maste_matcha_filnamn(monkeypatch, ref_method):
    assert any("matchar inte filnamnet" in e for e in method_errors(monkeypatch, {"annat-id": ref_method}))


def test_metodskill_utan_metodpost_ger_fel(monkeypatch):
    errs = method_errors(monkeypatch, {})
    assert any("feynman-reviewer" in e and "utan metodpost" in e for e in errs)


def test_trasig_yaml_rapporteras(tmp_path, monkeypatch):
    (tmp_path / "trasig.yaml").write_text("id: [oavslutad", encoding="utf-8")
    monkeypatch.setattr(core, "METHODS_DIR", tmp_path)
    core.methods.cache_clear()
    try:
        assert "_error" in core.methods()["trasig"]
    finally:
        core.methods.cache_clear()


def test_verktygslador_genereras_per_omrade():
    cols = {c["id"]: c for c in core.method_area_collections()}
    areas = [a["id"] for a in core.method_areas()]
    assert set(cols) == {f"{a}-toolbox" for a in areas}
    lada = cols["perspectives-critical-thinking-toolbox"]
    assert lada["generated"] and lada["kind"] == "method-area"
    assert "feynman-reviewer" in lada["skills"]
    # Genererade lådor ingår i den gemensamma listan, så plugins och paket byggs utan särskild kod.
    assert "perspectives-critical-thinking-toolbox" in {c["id"] for c in core.collections()["collections"]}


def test_metodregistret_harleder_tillgangliga_skills():
    recs = build.method_records([{"id": "feynman-reviewer"}])
    m = next(r for r in recs if r["id"] == REF)
    assert m["available_skills"] == ["feynman-reviewer"] and m["primary_skill"] == "feynman-reviewer"
    assert next(r for r in build.method_records([]) if r["id"] == REF)["primary_skill"] is None


def test_metodskills_ar_engelska_och_far_engelska_principer():
    s = next(s for s in core.discover_skills() if s.id == "feynman-reviewer")
    assert s.language == "en"
    files = core.injected_files("en")
    assert any("skillverket-principles.md" in str(k) + str(v) for k, v in files.items())


def test_metodsidor_byggs_pa_bada_sprak(tmp_path, monkeypatch):
    from tooling.skillverket import methodsite
    pages = {}

    def write(rel, title, body, current, desc="", lang="sv", alt=None):
        pages[rel] = {"title": title, "body": body, "lang": lang, "alt": alt}

    sk = next(s for s in core.discover_skills() if s.id == "feynman-reviewer")
    pkg = build.normalized_package(sk, tmp_path / "pkg")
    z = tmp_path / "feynman-reviewer.zip"
    build.deterministic_zip(pkg, z)
    rec = build.skill_record(sk, pkg, z)
    methodsite.build(write, [rec])
    sv = pages["metodbibliotek/metoder/feynman-review/index.html"]
    en = pages["en/method-library/methods/feynman-review/index.html"]
    assert sv["lang"] == "sv" and en["lang"] == "en"
    assert sv["alt"] and en["alt"]                 # hreflang-par mellan språken
    assert "Rozenblit" in sv["body"] or "rozenblit" in sv["body"].lower()
    assert "Feynman review" in en["title"]
    assert "metodbibliotek/index.html" in pages and "en/method-library/index.html" in pages

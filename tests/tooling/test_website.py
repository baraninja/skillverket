# SPDX-License-Identifier: Apache-2.0
"""Acceptanstester för den självgenererande webbplatsen (designlyftet, punkt 17).

Varje test ändrar bara *källdata* – registerposter, taxonomi, verktygslådor, testresultat eller
språk – och kontrollerar att webbplatsen byggs korrekt utan att någon sidmall eller komponent ändras.
"""
import copy
import json
import re

import pytest

from conftest import PILOT, load
from tooling.skillverket import build, core, design, website


@pytest.fixture(scope="module")
def base_record(tmp_path_factory):
    d = tmp_path_factory.mktemp("pkg")
    s = load(PILOT)
    pkg = build.normalized_package(s, d / "pkg")
    z = d / f"{s.id}-{s.meta['version']}.zip"
    build.deterministic_zip(pkg, z)
    return build.skill_record(s, pkg, z)


def variant(base: dict, sid: str, **changes) -> dict:
    r = copy.deepcopy(base)
    r.update(id=sid, name={"sv": f"Skill {sid}", "en": f"Skill {sid}"}, related=[], path=base["path"])
    r["package"] = {**r["package"], "zip": f"skills/{sid}-0.1.0.zip"}
    for k, v in changes.items():
        r[k] = v
    return r


def build_site(tmp_path, monkeypatch, records, tax=None, collections=None):
    """Bygger webbplatsen i en tillfällig katalog med givna källdata och returnerar sidornas text."""
    tax = tax or copy.deepcopy(core.taxonomy())
    monkeypatch.setattr(core, "taxonomy", lambda: tax)
    out = tmp_path / "dist"
    (out / "registry").mkdir(parents=True)
    (out / "skills").mkdir()
    cols = collections if collections is not None else [
        {"id": "testlada", "sv": "Testlådan", "en": "Test kit", "description_sv": "En låda.", "audiences": ["utredare"], "skills": [r["id"] for r in records][:2]}]
    (out / "registry" / "collections.json").write_text(json.dumps({"collections": cols}), encoding="utf-8")
    (out / "registry" / "roadmap.json").write_text(json.dumps({"items": [
        {"id": r["id"], "sv": loc_sv(r), "category": r["category"], "wave": 1, "priority": 1, "implemented": True} for r in records]}), encoding="utf-8")
    website.build_site(records, out)
    site = out / "site"
    return site, {p.relative_to(site).as_posix(): p.read_text(encoding="utf-8") for p in site.rglob("*.html")}


def loc_sv(r):
    return r["name"]["sv"]


def links_ok(site, pages):
    """Alla interna länkar på genererade sidor pekar på filer som finns."""
    bad = []
    for rel, text in pages.items():
        if rel == "404.html":
            continue
        base = (site / rel).parent
        for href in re.findall(r'(?<![\w-])href="([^"#?]+)', text):
            if "{{" in href:
                bad.append(f"{rel} → {href} (oersatt mallvariabel)")
                continue
            if href.startswith(("http", "mailto:", "/", "data:")) or href.endswith((".zip", ".json")):
                continue
            if not (base / href).resolve().exists():
                bad.append(f"{rel} → {href}")
    return bad


def test_1_ny_skill_syns_overallt(tmp_path, monkeypatch, base_record):
    recs = [base_record, variant(base_record, "ny-skill", summary={"sv": "Helt ny förmåga.", "en": "New."})]
    site, pages = build_site(tmp_path, monkeypatch, recs)
    assert "skills/ny-skill/index.html" in pages
    idx = json.loads((site / "katalog" / "sokindex.json").read_text(encoding="utf-8"))
    assert "ny-skill" in [s["d"]["id"] for s in idx["skills"]]
    assert "ny-skill" in pages[f"katalog/{base_record['category']}/index.html"]
    assert idx["count"] == 2
    assert links_ok(site, pages) == []


def test_2_ny_kategori_far_ikon_farg_och_sida(tmp_path, monkeypatch, base_record):
    tax = copy.deepcopy(core.taxonomy())
    tax["categories"].append({"id": "klimat-miljo", "sv": "Klimat och miljö", "en": "Climate", "description_sv": "Ny kategori."})
    rec = variant(base_record, "klimatskill", category="klimat-miljo", category_name={"sv": "Klimat och miljö", "en": "Climate"})
    site, pages = build_site(tmp_path, monkeypatch, [base_record, rec], tax)
    page = pages["katalog/klimat-miljo/index.html"]
    assert "Klimat och miljö" in page and "klimatskill" in page
    acc = design.accent({"id": "klimat-miljo"})
    assert acc in design.ACCENTS and f"acc-{acc}" in page          # automatisk accentfärg
    assert "#i-blocks" in pages["skills/klimatskill/index.html"] or "blocks" in design.icon_name({"id": "klimat-miljo"})
    assert 'value="klimat-miljo"' in pages["katalog/index.html"]    # nytt filterval
    assert design.motif_name({"id": "klimat-miljo"}).startswith("icon:")   # reservmotiv utan metadata
    assert 'class="banner-ill' in page and 'class="ill"' in page    # illustration på kategorisidan
    assert links_ok(site, pages) == []


def test_3_ny_verktygslada(tmp_path, monkeypatch, base_record):
    cols = [{"id": "ny-lada", "sv": "Nya lådan", "en": "New kit", "description_sv": "Beskrivning.", "audiences": ["analytiker"], "skills": [base_record["id"], "finns-inte"]}]
    site, pages = build_site(tmp_path, monkeypatch, [base_record], collections=cols)
    assert "verktygslador/ny-lada/index.html" in pages
    assert "Nya lådan" in pages["verktygslador/index.html"]
    assert "skills/finns-inte/" not in pages["verktygslador/ny-lada/index.html"]   # saknad skill hoppas över
    assert links_ok(site, pages) == []


def test_4_andrad_status_byter_mognadsniva(tmp_path, monkeypatch, base_record):
    rec = variant(base_record, "granskad-skill", status="manskligt-metodgranskad")
    site, pages = build_site(tmp_path, monkeypatch, [base_record, rec])
    assert 'class="badge tier-granskad"' in pages["skills/granskad-skill/index.html"]
    idx = json.loads((site / "katalog" / "sokindex.json").read_text(encoding="utf-8"))
    tiers = [v["v"] for f in idx["facets"] if f["key"] == "tier" for v in f["values"]]
    assert "granskad" in tiers


def test_5_ny_ai_plattform(tmp_path, monkeypatch, base_record):
    tax = copy.deepcopy(core.taxonomy())
    tax["platforms"]["ny-assistent"] = {"sv": "Ny assistent", "vendor": "Exempel"}
    rec = variant(base_record, "plattformsskill", platforms={**base_record["platforms"], "ny-assistent": "paketerad"})
    site, pages = build_site(tmp_path, monkeypatch, [base_record, rec], tax)
    assert 'value="ny-assistent"' in pages["katalog/index.html"]
    sp = pages["skills/plattformsskill/index.html"]
    assert "Ny assistent" in sp and 'role="tab"' in sp            # generisk installationsflik
    assert "Ny assistent" in pages["kvalitet/index.html"]           # plattformsmatrisen
    assert "Ny assistent" in pages["index.html"]                    # plattformsraden på startsidan


def test_6_uppdaterade_testresultat(tmp_path, monkeypatch, base_record):
    rec = variant(base_record, "testad-skill")
    rec["tests"] = {"functional_cases": 12, "latest_result": {"date": "2026-12-09", "model": "testmodell", "pass_rate": 0.75, "passed": 9, "total": 12, "condition": "skill"}}
    site, pages = build_site(tmp_path, monkeypatch, [rec])
    q = pages["kvalitet/index.html"]
    assert "9 / 12" in q and "testmodell" in q
    sp = pages["skills/testad-skill/index.html"]
    assert "Godkända (75 %)" in sp


def test_7_borttagen_skill_ger_inga_trasiga_lankar(tmp_path, monkeypatch, base_record):
    a = variant(base_record, "kvar", related=["borttagen"])
    site, pages = build_site(tmp_path, monkeypatch, [a], collections=[
        {"id": "lada", "sv": "Låda", "description_sv": "x", "audiences": [], "skills": ["kvar", "borttagen"]}])
    assert "skills/borttagen/index.html" not in pages
    assert 'href="../borttagen/index.html"' not in pages["skills/kvar/index.html"]
    assert links_ok(site, pages) == []


def test_8_ytterligare_sprak(tmp_path, monkeypatch, base_record):
    rec = variant(base_record, "flersprakig", name={"sv": "Flerspråkig", "en": "Multilingual", "nb": "Flerspråklig"})
    site, pages = build_site(tmp_path, monkeypatch, [rec])
    assert "Flerspråkig" in pages["skills/flersprakig/index.html"]
    assert website.loc(rec["name"], "nb") == "Flerspråklig"
    assert website.loc(rec["name"], "fi") == "Flerspråkig"          # reserv: svenska
    en = website.strings("en")
    assert en["ui"]["skip"] == "Skip to content"
    assert en["ui"]["sort_relevance"] == website.strings("sv")["ui"]["sort_relevance"]   # saknad nyckel → svenska


def test_designtokens_klarar_wcag_aa():
    fails = [r for r in design.contrast_report() if r[3] < r[4]]
    assert fails == [], fails


def test_omslag_och_accent_ar_stabila():
    assert design.cover("abc") == design.cover("abc")
    assert design.accent({"id": "abc"}) == design.accent({"id": "abc"})
    assert design.accent({"id": "x", "accent": "plum"}) == "plum"
    assert design.icon_name({"id": "okand", "icon": "finns-inte"}) == "blocks"


def test_assets_har_innehallsversion(tmp_path, monkeypatch, base_record):
    """Långt cachade filer får en version ur innehållet, så att ändringar alltid når besökaren."""
    site, pages = build_site(tmp_path, monkeypatch, [base_record])
    for name in website.VERSIONED_ASSETS:
        v = core.sha256_file(site / "assets" / name)[:10]
        assert f"assets/{name}?v={v}" in pages["index.html"]
    assert re.search(r'href="\.\./\.\./assets/style\.css\?v=[0-9a-f]{10}"', pages[f"skills/{base_record['id']}/index.html"])


def test_kategoriillustrationer():
    """Alla befintliga kategorier har ett eget motiv; okända kategorier får ett fungerande reservmotiv."""
    cats = [c for c in core.taxonomy()["categories"] if not c.get("internal")]
    motifs = [design.motif_name(c) for c in cats]
    assert all(not m.startswith("icon:") for m in motifs) and len(set(motifs)) == len(motifs)
    for c in cats + [{"id": "helt-ny"}, {"id": "med-ikon", "icon": "coins"}, {"id": "med-motiv", "motif": "data"}]:
        for fmt in ("card", "banner"):
            svg = design.category_illustration(c, fmt)
            assert svg == design.category_illustration(c, fmt)          # deterministisk
            assert svg.startswith("<svg") and 'aria-hidden="true"' in svg and "#" not in svg.split("<text")[0].replace("&#", "")  # bara CSS-färger
    assert design.motif_name({"id": "med-motiv", "motif": "data"}) == "data"
    assert design.motif_name({"id": "med-ikon", "icon": "coins"}) == "icon:coins"


def test_oberoende_i_meny_och_sidfot(tmp_path, monkeypatch, base_record):
    """Ingen notis överst; Om Skillverket finns i menyn och oberoendet i sidfoten på varje sida."""
    site, pages = build_site(tmp_path, monkeypatch, [base_record])
    for rel in ("index.html", "katalog/index.html"):
        assert 'class="topnote"' not in pages[rel]
        assert 'om/index.html">Om Skillverket</a></li>' in pages[rel]
        assert "inte en myndighet" in pages[rel]


def test_verktygsladeillustrationer():
    """Varje verktygslåda får ett eget motiv och en låda med ett block per skill, utan bildfiler."""
    from collections import Counter
    # Kategorier läses ur källan (metadata.yaml), inte ur byggda filer, så testet är oberoende av dist/.
    skill_cat = {sk.id: sk.meta.get("category") for sk in core.discover_skills()}
    cats = {c["id"]: c for c in core.taxonomy()["categories"]}
    motifs = []
    cols = core.collections()["collections"]
    assert cols, "inga verktygslådor hittades"
    # Genererade lådor för metodområden utan publicerade skills ännu hoppas över (ADR-0009).
    cols = [c for c in cols if not (c.get("generated") and not any(s in skill_cat for s in c["skills"]))]
    for col in cols:
        members = [cats[skill_cat[s]] for s in col["skills"] if s in skill_cat]
        assert members, f"{col['id']}: inga kända skills"
        svg = design.collection_illustration(col, members)
        assert svg == design.collection_illustration(col, members) and 'aria-hidden="true"' in svg
        main = Counter(m["id"] for m in members).most_common(1)[0][0]
        motifs.append(col.get("motif") or design.motif_name(cats[main]))
    assert len(motifs) == len(cols) and len(motifs) == len(set(motifs)), "två verktygslådor får samma motiv – sätt 'motif' i collections.yaml"
    # Ny låda utan skills och utan metadata fungerar också.
    assert design.collection_illustration({"id": "ny-lada"}, []).startswith("<svg")
    assert design.collection_illustration({"id": "ny-lada"}, [{"id": "data-statistics"}] * 3, "banner").count("<rect") > 3


def test_katalogens_klientmall_har_inga_foljbara_lankar(tmp_path, monkeypatch, base_record):
    """Kortmallen i katalogen får inte exponera {{href}} som en länk för sökmotorer (Search Console: 404 på /katalog/{{href}})."""
    site, pages = build_site(tmp_path, monkeypatch, [base_record])
    for rel, text in pages.items():
        assert not re.search(r'(?<![\w-])(?:href|src)="[^"]*\{\{', text), rel
    tpl = re.search(r'<template id="card-tpl">(.*?)</template>', pages["katalog/index.html"], re.S).group(1)
    assert 'data-tpl-href="{{href}}"' in tpl
    js = (core.ROOT / "website" / "assets" / "site.js").read_text(encoding="utf-8")
    assert '.replace(/ data-tpl-href="/g, " href=\\"")' in js

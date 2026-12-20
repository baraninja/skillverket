# SPDX-License-Identifier: Apache-2.0
"""Insikter / Insights (ADR-0010): rendering, validering, utkast, RSS och strukturerad data.

Testerna bygger en tillfällig insights-mapp och ändrar bara innehåll, aldrig mallar.
"""
import json
import re
from pathlib import Path

import pytest

from tooling.skillverket import deploy, insights
from tooling.skillverket.validate import Report

TAX = """
types: {analys: {sv: Analys, en: Analysis, description: {sv: x, en: x}}}
topics: {styrning: {sv: Styrning, en: Governance}}
source_kinds: {sakkunniggranskad: {sv: Sakkunniggranskad, en: Peer-reviewed}, preprint: {sv: Preprint, en: Preprint}}
"""
AUTH = """
ab:
  name: Anna Berg
  role: {sv: Skribent, en: Writer}
  bio: {sv: Kort presentation., en: Short bio.}
  links: {github: https://github.com/example}
"""
SER = """
s1:
  title: {sv: Serie, en: Series}
  description: {sv: Om serien., en: About the series.}
  parts:
    - {article: a1, title: {sv: Ett, en: One}}
    - {article: a2, title: {sv: Två, en: Two}}
"""


def article(root: Path, aid: str, status="published", part=1, body_sv=None, body_en=None, extra=""):
    d = root / "articles" / aid
    d.mkdir(parents=True)
    (d / "meta.yaml").write_text(f"""status: {status}
published: 2026-12-10
updated: 2026-12-12
authors: [ab]
type: analys
topics: [styrning]
series: {{id: s1, part: {part}}}
ai_assistance: {{sv: Utkast med AI-stöd., en: Drafted with AI support.}}
sources:
  - {{id: k1, citation: "Källa Ett (2020). Titel", doi: 10.1000/x, kind: sakkunniggranskad}}
  - {{id: k2, citation: "Källa Två (2025). Titel", url: "https://example.org/k2", kind: preprint}}
changelog:
  - {{date: 2026-12-12, change: {{sv: Rättade en siffra., en: Corrected a figure.}}}}
{extra}""", encoding="utf-8")
    (d / "sv.md").write_text(f"---\ntitle: Titel {aid}\nslug: titel-{aid}\nsummary: Sammanfattning.\n---\n" + (body_sv or
        "Inledning med källa [@k2] och [@k1] och igen [@k2].\n\n## Första avsnittet\n\n> [!resultat] Belagt.\n\n{{figur:kretslopp}}\nBildtext.\n\n## Andra\n\nText."), encoding="utf-8")
    (d / "en.md").write_text(f"---\ntitle: Title {aid}\nslug: title-{aid}\nsummary: Summary.\n---\n" + (body_en or "Intro [@k1] [@k2].\n\n## First\n\nText."), encoding="utf-8")


@pytest.fixture()
def ins(tmp_path, monkeypatch):
    root = tmp_path / "insights"
    root.mkdir()
    (root / "taxonomy.yaml").write_text(TAX, encoding="utf-8")
    (root / "authors.yaml").write_text(AUTH, encoding="utf-8")
    (root / "series.yaml").write_text(SER, encoding="utf-8")
    monkeypatch.setattr(insights, "DIR", root)
    monkeypatch.delenv("SKILLVERKET_DRAFTS", raising=False)
    insights._AUTH_CACHE.clear()
    return root


def test_kallhanvisningar_numreras_efter_forsta_forekomst(ins):
    article(ins, "a1")
    a = insights.articles()[0]
    html, toc, order = insights.render_body(a, "sv", "", {"a1": a})
    assert order == ["k2", "k1"]
    assert re.findall(r'href="#kalla-(k\d)"[^>]*>\[(\d)\]', html) == [("k2", "1"), ("k1", "2"), ("k2", "1")]
    assert [t for _, t in toc] == ["Första avsnittet", "Andra"]
    assert 'class="ins-callout k-resultat"' in html and "Belagt resultat" in html
    assert '<figure class="ins-fig"><svg' in html and "<figcaption>Bildtext.</figcaption>" in html


def test_validering_fangar_fel(ins):
    article(ins, "a1", body_sv="Text [@saknas] och [länk](insikt:finns-inte) och {{figur:okand}}.", extra="related: [nope]\n")
    rep = Report()
    insights.validate(rep)
    errs = "\n".join(rep.errors)
    assert "[@saknas]" in errs and "insikt:finns-inte" in errs and "okänd figur okand" in errs and "related: okänd artikel nope" in errs


def test_validering_kraver_bada_sprak_och_ratt_seriedel(ins):
    article(ins, "a1", part=2)
    (ins / "articles" / "a1" / "en.md").unlink()
    rep = Report()
    insights.validate(rep)
    errs = "\n".join(rep.errors)
    assert "saknar språkversionen en.md" in errs and "series.part" in errs


def test_kallregistret_visas_pa_sidans_sprak(ins):
    article(ins, "a1")
    meta = ins / "articles" / "a1" / "meta.yaml"
    meta.write_text(meta.read_text(encoding="utf-8").replace(
        '{id: k1, citation: "Källa Ett (2020). Titel", doi: 10.1000/x, kind: sakkunniggranskad}',
        '{id: k1, citation: {sv: "Rapport (2026). Bred körning.", en: "Report (2026). Broad run (in Swedish)."}, doi: 10.1000/x, kind: sakkunniggranskad, note: {sv: En körning., en: One run.}}'), encoding="utf-8")
    a = insights.articles()[0]
    sv, en = insights.sources_html(a, "sv", ["k1"]), insights.sources_html(a, "en", ["k1"])
    assert "Bred körning." in sv and "En körning." in sv
    assert "Broad run (in Swedish)." in en and "One run." in en and "körning" not in en


def test_validering_kraver_kallor_pa_bada_sprak(ins):
    article(ins, "a1", extra="")
    meta = ins / "articles" / "a1" / "meta.yaml"
    meta.write_text(meta.read_text(encoding="utf-8").replace(
        '{id: k1, citation: "Källa Ett (2020). Titel", doi: 10.1000/x, kind: sakkunniggranskad}',
        '{id: k1, citation: "Microsoft (2026). Sidan x, uppdaterad 19 november 2026.", doi: 10.1000/x, kind: sakkunniggranskad, note: Bara svenska.}').replace(
        '{id: k2, citation: "Källa Två (2025). Titel", url: "https://example.org/k2", kind: preprint}',
        '{id: k2, citation: {sv: "Bara svenska (2025)."}, url: "https://example.org/k2", kind: preprint}'), encoding="utf-8")
    rep = Report()
    insights.validate(rep)
    errs = "\n".join(rep.errors)
    assert "källan k1: citation innehåller svensk text" in errs and "källan k1: note ska anges på båda språken" in errs
    assert "källan k2: citation på två språk behöver både sv och en" in errs


def test_validering_varnar_for_vi_hos_ensam_forfattare(ins):
    article(ins, "a1", body_sv='I våra tester såg vi det. Polanyi: "vi vet mer än vi kan säga". [@k1] [@k2]',
            body_en="Our tests showed it, and the US data too. [@k1] [@k2]")
    rep = Report()
    insights.validate(rep)
    warns = "\n".join(rep.warnings)
    assert "sv.md: ensam författare men texten använder vi, våra" in warns
    assert "en.md: ensam författare men texten använder our" in warns


def test_publicerad_far_inte_lanka_till_utkast(ins):
    article(ins, "a1", body_sv="Se [del två](insikt:a2) [@k1] [@k2].")
    article(ins, "a2", status="draft", part=2)
    rep = Report()
    insights.validate(rep)
    assert any("länkar till utkastet insikt:a2" in e for e in rep.errors)


def build_site(tmp_path):
    site = tmp_path / "site"
    pages = {}

    def write(rel, title, body, current="", desc="", full=False, lang="sv", alt=None, head="", robots=None, og_type="website", sitemap=True):
        from tooling.skillverket.website import page
        p = site / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(page(title, body, rel.count("/"), current, desc, rel, full, lang, alt, head, robots, og_type), encoding="utf-8")
        pages[rel] = sitemap
    insights.build(write, site)
    return site, pages


def test_utkast_byggs_bara_med_flagga_och_markeras(ins, tmp_path, monkeypatch):
    article(ins, "a1")
    article(ins, "a2", status="draft", part=2)
    site, pages = build_site(tmp_path / "utan")
    assert "insikter/titel-a1/index.html" in pages and "insikter/titel-a2/index.html" not in pages
    monkeypatch.setenv("SKILLVERKET_DRAFTS", "1")
    site, pages = build_site(tmp_path / "med")
    d = (site / "insikter/titel-a2/index.html").read_text(encoding="utf-8")
    assert 'data-draft="1"' in d and '<meta name="robots" content="noindex">' in d and pages["insikter/titel-a2/index.html"] is False
    assert "titel-a2" not in (site / "insikter/rss.xml").read_text(encoding="utf-8")


def test_artikel_har_strukturerad_data_hreflang_och_forfattarsida(ins, tmp_path):
    article(ins, "a1")
    site, pages = build_site(tmp_path)
    sv = (site / "insikter/titel-a1/index.html").read_text(encoding="utf-8")
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', sv).group(1))
    assert ld["@type"] == "Article" and ld["author"][0]["name"] == "Anna Berg" and ld["dateModified"] == "2026-12-12"
    assert 'hreflang="en"' in sv and 'property="og:type" content="article"' in sv
    assert "Om AI-medverkan" in sv and "oberoende projekt" in sv
    author = (site / "insikter/forfattare/ab/index.html").read_text(encoding="utf-8")
    assert "Titel a1" in author and '"@type": "ProfilePage"' in author
    en = (site / "en/insights/title-a1/index.html").read_text(encoding="utf-8")
    assert "Peer-reviewed" in en and "Part 1 of 2" in en
    rss = (site / "en/insights/rss.xml").read_text(encoding="utf-8")
    assert "https://skillverket.se/en/insights/title-a1/" in rss
    assert "insikter/amnen/styrning/index.html" in pages


def test_produktion_stoppar_utkast(tmp_path):
    site = tmp_path / "site"
    (site / "x").mkdir(parents=True)
    (site / "index.html").write_text("<html></html>", encoding="utf-8")
    (site / "x" / "index.html").write_text('<article data-draft="1"></article>', encoding="utf-8")
    assert deploy.prepare("production", site=site) == 1
    assert deploy.prepare("dev", site=site) == 0


def test_datadiagram_laser_vardena_ur_testrapporterna():
    from tooling.skillverket import insights_figures as f
    rows = {r[0]: r for r in f.md_table("2026-12-11-sonnet-alla-skills.md", "## Fynd 2")}
    assert f.frac(rows["utanfor-syfte"][1]) == (7, 92) and f.frac(rows["utanfor-syfte"][2]) == (84, 92)
    svg = f.figure("modeller", "sv")
    assert "Claude Haiku: 27 → 67 %" in svg and "Claude Opus: 40 → 87 %" in svg and "Qwen4 35B-A3B (lokal): 8 → 44 %" in svg and "<table>" in svg
    assert "<td>21/36 (58 %)</td>" in f.figure("osedda", "sv") and "<td>129/158 (82 %)</td>" in f.figure("omvandling", "sv")
    assert "<td>7/15</td>" in f.figure("overlapp", "en")
    res = f.figure("resurser", "sv")
    assert "Totala tokens per godkänt fall" in res and "2\xa0826 tokens" in res
    assert "Outside the scope: 8 → 91 %" in f.figure("falltyper", "en")
    assert "INTE MÄTDATA" in f.figure("budgetkurva", "sv") and "påhittade" in f.figure("budget", "sv")


def test_demo_visas_bara_nar_fallstudien_finns_i_bygget(ins, tmp_path, monkeypatch):
    """Demo i menyn och demosidan kommer med fallstudien: ett utkast syns på dev men inte i produktion."""
    from tooling.skillverket import demosite
    demos = tmp_path / "demos.yaml"
    demos.write_text("demos:\n  - id: d1\n    article: a2\n    url: https://demo.example.org/\n"
                     "    status: {sv: Experimentell, en: Experimental}\n    title: {sv: Demo ett, en: Demo one}\n"
                     "    summary: {sv: Kort., en: Short.}\n", encoding="utf-8")
    monkeypatch.setattr(demosite, "FILE", demos)
    article(ins, "a1")
    article(ins, "a2", status="draft", part=2, extra="section: demo\n")
    assert demosite.visible() == []
    monkeypatch.setenv("SKILLVERKET_DRAFTS", "1")
    [(d, a)] = demosite.visible()
    assert insights.art_path(a, "sv") == "demo/titel-a2/index.html"
    assert insights.art_path(a, "en") == "en/demos/title-a2/index.html"
    rep = Report()
    demosite.validate(rep)
    assert not rep.errors


def test_fallstudie_utan_url_har_ingen_lank_ut(ins, tmp_path, monkeypatch):
    """En post utan url är en fallstudie: kortet länkar bara till artikeln, och url är frivillig i valideringen."""
    from tooling.skillverket import demosite
    demos = tmp_path / "demos.yaml"
    demos.write_text("demos:\n  - id: d1\n    article: a2\n"
                     "    status: {sv: Fallstudie, en: Case study}\n    title: {sv: Fall ett, en: Case one}\n"
                     "    summary: {sv: Kort., en: Short.}\n", encoding="utf-8")
    monkeypatch.setattr(demosite, "FILE", demos)
    monkeypatch.setenv("SKILLVERKET_DRAFTS", "1")
    article(ins, "a2", status="draft", part=2, extra="section: demo\n")
    [(d, a)] = demosite.visible()
    for lang in ("sv", "en"):
        html = demosite.card(d, a, lang, "../")
        assert demosite.UI[lang]["read"] in html and demosite.UI[lang]["open"] not in html and "https://" not in html
    rep = Report()
    demosite.validate(rep)
    assert not rep.errors
    demos.write_text(demos.read_text(encoding="utf-8") + "    url: http://osaker.example.org/\n", encoding="utf-8")
    rep = Report()
    demosite.validate(rep)
    assert any("https://" in e for e in map(str, rep.errors))
    with_url = dict(d, url="https://demo.example.org/")
    assert demosite.UI["sv"]["open"] in demosite.card(with_url, a, "sv", "../")


def test_startsidan_lyfter_fram_senaste_artikeln(ins, monkeypatch):
    article(ins, "a1")
    article(ins, "a2", status="draft", part=2)
    feat = insights.home_feature()
    assert "Senaste insikten" in feat and 'href="insikter/titel-a1/index.html"' in feat and "Utkast" not in feat
    assert "<p class=\"ins-feature-lead\">Sammanfattning.</p>" in feat   # utan teaser: sammanfattningen
    assert insights.home_section() == ""      # bara en publicerad artikel: ingen lista under den framlyfta
    monkeypatch.setenv("SKILLVERKET_DRAFTS", "1")
    assert "titel-a2" in insights.home_section()  # med utkast: den andra artikeln hamnar i listan, inte i rutan

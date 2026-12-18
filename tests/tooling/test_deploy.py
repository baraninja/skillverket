# SPDX-License-Identifier: Apache-2.0
from tooling.skillverket import deploy


def _site(tmp_path):
    s = tmp_path / "site"
    (s / "katalog").mkdir(parents=True)
    (s / "index.html").write_text('<a href="katalog/index.html">k</a><a href="https://example.org">x</a>', encoding="utf-8")
    (s / "katalog" / "index.html").write_text('<a href="../index.html">s</a>', encoding="utf-8")
    return s


def test_dev_is_never_indexed(tmp_path):
    s = _site(tmp_path)
    assert deploy.prepare("dev", site=s) == 0
    assert "Disallow: /" in (s / "robots.txt").read_text()
    assert "X-Robots-Tag: noindex" in (s / "_headers").read_text()


def test_production_indexed_only_with_flag(tmp_path):
    s = _site(tmp_path)
    assert deploy.prepare("production", site=s) == 0
    assert "Disallow: /" in (s / "robots.txt").read_text()
    assert "X-Robots-Tag" not in (s / "_headers").read_text()
    assert deploy.prepare("production", index=True, site=s) == 0
    assert "Sitemap: https://skillverket.se/sitemap.xml" in (s / "robots.txt").read_text()
    assert deploy.prepare("dev", index=True, site=s) == 1


def test_headers_have_security_policy_and_gallery_exception():
    h = deploy.headers_file("production")
    for name in ("Strict-Transport-Security", "Content-Security-Policy", "X-Content-Type-Options", "Referrer-Policy"):
        assert name in h
    assert "! Content-Security-Policy" in h.split("/galleri/*")[1]


def test_exposure_blocks_private_files_and_secrets(tmp_path):
    s = _site(tmp_path)
    (s / ".env").write_text("X=1")
    (s / "a.json").write_text('{"t": "ghp_' + "a" * 36 + '"}')
    (s / "b.md").write_text("se /Users/someone/projekt")
    probs = " ".join(deploy.exposure_check(s))
    assert ".env" in probs and "hemlighet" in probs and "lokal sökväg" in probs
    assert deploy.prepare("dev", site=s) == 1


def test_broken_internal_links_are_found(tmp_path):
    s = _site(tmp_path)
    assert deploy.broken_links(s) == []
    (s / "katalog" / "index.html").write_text('<a href="../saknas/">x</a>', encoding="utf-8")
    assert len(deploy.broken_links(s)) == 1


def test_mallvariabel_i_lank_ar_ett_fel_men_data_tpl_href_ar_det_inte(tmp_path):
    """href="{{href}}" följs av sökmotorer och rapporteras; data-tpl-href i en klientmall gör det inte."""
    s = _site(tmp_path)
    page = s / "katalog" / "index.html"
    page.write_text('<template><a data-tpl-href="{{href}}">x</a></template>', encoding="utf-8")
    assert deploy.broken_links(s) == []
    page.write_text('<template><a href="{{href}}">x</a></template>', encoding="utf-8")
    [p] = deploy.broken_links(s)
    assert "oersatt mallvariabel" in p and "{{href}}" in p
    page.write_text('<a href="../index.html#topp">x</a><img src="../index.html?v=1">', encoding="utf-8")
    assert deploy.broken_links(s) == []

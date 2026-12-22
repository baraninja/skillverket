# SPDX-License-Identifier: Apache-2.0
"""Enskilda skills som egna plugins (ADR-0011)."""
import json

import pytest

import conftest  # noqa: F401  (lägger repo-roten på sys.path)
from tooling.skillverket import core, platforms


@pytest.fixture(scope="module")
def skills():
    return core.discover_skills()


@pytest.fixture(scope="module")
def defs(skills):
    return platforms.plugin_defs(skills)


def test_en_plugin_per_publik_skill(skills, defs):
    internal = {sid for d in defs if d["internal"] for sid in d["skills"]}
    out = platforms.skill_plugin_defs(defs, skills)
    assert [d["name"] for d in out] == sorted({s.id for s in skills} - internal)
    versions = {s.id: s.meta["version"] for s in skills}
    for d in out:
        assert d["skills"] == [d["name"]]
        assert d["version"] == versions[d["name"]]
        assert d["description"]


def test_versionen_foljer_innehallet(tmp_path):
    """Ändrade gemensamma filer i skillmappen ger ny version även när skillens version är oförändrad."""
    folder = tmp_path / "s"
    (folder / "references").mkdir(parents=True)
    (folder / "SKILL.md").write_text("a", encoding="utf-8")
    (folder / "references" / "skillverket-principer.md").write_text("principer v1", encoding="utf-8")
    first = platforms.content_hash(folder)
    assert first == platforms.content_hash(folder) and len(first) == 8
    (folder / "references" / "skillverket-principer.md").write_text("principer v2", encoding="utf-8")
    assert platforms.content_hash(folder) != first
    (folder / "references" / "skillverket-principer.md").write_text("principer v1", encoding="utf-8")
    (folder / "references" / "ny.md").write_text("", encoding="utf-8")
    assert platforms.content_hash(folder) != first


def test_namnkrock_med_kategori_eller_verktygslada_stoppar_bygget(skills, defs):
    clash = {"name": defs[0]["skills"][0], "kind": "collection", "internal": False, "skills": []}
    with pytest.raises(ValueError, match="unika"):
        platforms.skill_plugin_defs(defs + [clash], skills)


def test_marketplace_poster_pekar_pa_ratt_plugin(skills, defs):
    """Incheckade manifest: unika namn, samma poster i båda klienterna och identiskt innehåll som i kategorin."""
    claude = json.loads((core.ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["plugins"]
    codex = json.loads((core.ROOT / ".agents" / "plugins" / "marketplace.json").read_text(encoding="utf-8"))["plugins"]
    assert len({p["name"] for p in claude}) == len(claude)
    assert {p["name"]: p["source"] for p in claude} == {p["name"]: p["source"]["path"] for p in codex}
    category = {sid: d["name"] for d in defs if d["kind"] == "category" for sid in d["skills"]}

    def files(root):
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}

    versions = {s.id: s.meta["version"] for s in skills}
    claude_versions = {p["name"]: p.get("version") for p in claude}
    for d in platforms.skill_plugin_defs(defs, skills):
        sid, dest = d["name"], core.ROOT / platforms.SKILL_PLUGINS_DIR / d["name"]
        expected = f"{versions[sid]}+{platforms.content_hash(dest / 'skills' / sid)}"
        assert claude_versions[sid] == expected
        for manifest in (dest / ".claude-plugin" / "plugin.json", dest / "plugin.json"):
            assert json.loads(manifest.read_text(encoding="utf-8"))["version"] == expected
        assert [p.name for p in (dest / "skills").iterdir()] == [sid]
        assert files(dest / "skills" / sid) == files(core.ROOT / "plugins" / category[sid] / "skills" / sid)
        readme = (dest / "README.md").read_text(encoding="utf-8")
        assert f"--path skill-plugins/{sid}/skills" in readme
        assert f"/tree/main/skill-plugins/{sid}\n" in readme   # Antigravity CLI


def test_antigravity_kommandot_pekar_pa_befintlig_plugin(defs):
    for d in defs:
        readme = (core.ROOT / "plugins" / d["name"] / "README.md").read_text(encoding="utf-8")
        assert f"agy plugin install https://github.com/{platforms.project()['github_repo']}/tree/main/plugins/{d['name']}\n" in readme


def test_skillsidan_visar_enskild_installation_men_inte_for_forvaltningsskills(skills, defs):
    internal = {sid for d in defs if d["internal"] for sid in d["skills"]}

    def page(sid):
        s = next(s for s in skills if s.id == sid)
        return platforms.install_html({"id": sid, "internal": sid in internal, "category": s.meta["category"], "version": s.meta["version"],
                                       "platforms": s.meta["platforms"], "package": {"zip": f"skills/{sid}.zip"}})
    html = page("enkatanalys")
    for cmd in ("/plugin install enkatanalys@skillverket", "codex plugin add enkatanalys@skillverket", "/tree/main/skill-plugins/enkatanalys<",
                "/plugin install research-analysis@skillverket"):
        assert cmd in html
    sid = sorted(internal)[0]
    html = page(sid)
    assert "/plugin install skillverket-forvaltning@skillverket" in html
    assert f"{sid}@skillverket" not in html and "skill-plugins/" not in html and "Hela kategorin" not in html

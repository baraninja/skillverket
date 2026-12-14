# SPDX-License-Identifier: Apache-2.0
"""Tester för plattformsutgåvor (ADR-0008): plattformsblock, profilfiltrering, referenskontroll och M365-paket."""
import json
import struct
import zipfile

from conftest import load
from tooling.skillverket import build, core, platforms, profiles
from tooling.skillverket.validate import Report, validate_skill

IDS = {s.id for s in core.discover_skills()}


def errors_for(path):
    rep = Report()
    validate_skill(load(path), rep, IDS, set())
    return [e for e in rep.errors if "tests/results" not in e]  # kopian saknar sparade resultat


def _append(skill_copy, text):
    p = skill_copy / "SKILL.md"
    p.write_text(p.read_text(encoding="utf-8") + text, encoding="utf-8")


def test_render_platform_keeps_only_matching_blocks():
    t = "a\n::: plattform cli\nCLI\n:::\n::: plattform m365\nM\n:::\n::: plattform cli m365\nB\n:::\nz"
    assert core.render_platform(t, "cli") == "a\nCLI\nB\nz"
    assert core.render_platform(t, "m365") == "a\nM\nB\nz"
    assert "::: plattform" not in core.render_platform(t, None)


def test_unclosed_and_unknown_blocks_are_errors(skill_copy):
    _append(skill_copy, "\n::: plattform windows\ntext\n")
    errs = errors_for(skill_copy)
    assert any("okänd plattformsgrupp" in e for e in errs)
    assert any("stängs aldrig" in e for e in errs)


def test_m365_excludes_svg_and_flags_reference(skill_copy):
    (skill_copy / "assets").mkdir()
    (skill_copy / "assets" / "mall.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>', encoding="utf-8")
    _append(skill_copy, "\nSe `assets/mall.svg`.\n")
    kept, excluded = profiles.package_files(load(skill_copy), "m365")
    assert "assets/mall.svg" in excluded and "assets/mall.svg" not in kept
    errs = errors_for(skill_copy)
    assert any("(m365) hänvisar till assets/mall.svg" in e for e in errs)


def test_reference_inside_cli_block_is_accepted(skill_copy):
    (skill_copy / "assets").mkdir()
    (skill_copy / "assets" / "mall.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>', encoding="utf-8")
    _append(skill_copy, "\n::: plattform cli\nSe `assets/mall.svg`.\n:::\n")
    assert errors_for(skill_copy) == []


def test_platform_dir_files_only_in_their_group(skill_copy):
    d = skill_copy / "platforms" / "m365" / "references"
    d.mkdir(parents=True)
    (d / "i-powerpoint.md").write_text("# I PowerPoint\n", encoding="utf-8")
    _append(skill_copy, "\n::: plattform m365\nSe `references/i-powerpoint.md`.\n:::\n")
    s = load(skill_copy)
    assert "references/i-powerpoint.md" in profiles.package_files(s, "m365")[0]
    assert "references/i-powerpoint.md" not in profiles.package_files(s, "cli")[0]
    assert errors_for(skill_copy) == []


def test_shared_files_are_included_and_must_exist(skill_copy):
    meta = skill_copy / "metadata.yaml"
    meta.write_text(meta.read_text(encoding="utf-8") + "shared_files: [scripts/skillverket_design.py, scripts/finns-inte.py]\n", encoding="utf-8")
    s = load(skill_copy)
    assert "scripts/skillverket_design.py" in profiles.package_files(s, "cli")[0]
    assert any("shared/scripts/finns-inte.py" in e for e in errors_for(skill_copy))


def test_office_tags_added_to_m365_frontmatter(skill_copy):
    meta = skill_copy / "metadata.yaml"
    meta.write_text(meta.read_text(encoding="utf-8") + "environments:\n  m365-powerpoint: {mode: instruktion}\n", encoding="utf-8")
    s = load(skill_copy)
    assert "tags: powerpoint" in build.render_skill_md(s, "m365")
    assert "tags:" not in build.render_skill_md(s, "cli").split("---")[1]


def test_check_package_limits():
    files = {"SKILL.md": 10, **{f"references/r{i}.md": 10 for i in range(21)}, "a/b/c/d.md": 1, "x.svg": 1}
    probs = profiles.check_package("m365", files, "x" * 20001)
    assert any("tecken" in p for p in probs)
    assert any("kompletterande filer" in p for p in probs)
    assert any("djupare" in p for p in probs)
    assert any(".svg" in p for p in probs)


def test_icons_have_required_sizes():
    for data, size in ((platforms.icon_color("#1F4E79"), (192, 192)), (platforms.icon_outline(), (32, 32))):
        assert data[:8] == b"\x89PNG\r\n\x1a\n"
        assert struct.unpack(">II", data[16:24]) == size


def test_m365_org_packages(tmp_path):
    """Bygger organisationspaket för två skills och kontrollerar manifest, gränser och innehåll."""
    from tooling.skillverket import m365check
    skills = [s for s in core.discover_skills() if s.id in {"forskningsoversikt", "klarsprak"}]
    root = tmp_path / "m365"
    recs = {}
    for s in skills:
        pkg = build.normalized_package(s, root, "m365")
        recs[s.id] = {"id": s.id, "internal": False, "summary": s.meta["summary"], "name": s.meta["name"],
                      "version": s.meta["version"], "environments": {}}
        assert (pkg / "SKILL.md").exists() and (pkg / "references" / "kallor.md").exists()
    bundles = [{"id": "test", "display": "Skillverket: Test", "description": "Testpaket.", "kind": "collection",
                "skills": sorted(recs), "parts": [sorted(recs)]}]
    index = platforms.build_m365_packages(bundles, root, recs, tmp_path / "pk", tmp_path / "work", "0.1.0")
    assert index[0]["declarative_agent"].endswith("test-agent.zip")
    for rel in ("m365-app/test-agent.zip", "m365-plugin/test-plugin.zip"):
        assert m365check.check_zip(tmp_path / "pk" / rel, None) == []
    z = zipfile.ZipFile(tmp_path / "pk" / "m365-app" / "test-agent.zip")
    da = json.loads(z.read("declarativeAgent.json"))
    assert len(da["agent_skills"]) == 2 and len(da["instructions"]) < 8000
    ab = zipfile.ZipFile(tmp_path / "pk" / "m365-agent-builder" / "test-agent-builder.zip")
    assert {"forskningsoversikt.zip", "klarsprak.zip", "agent-instruktioner.txt", "LASMIG.md"} <= set(ab.namelist())


def test_m365_no_plugin_package_above_schema_limit(tmp_path, monkeypatch):
    """Samlingar med fler skills än manifestschemat tillåter (agentSkills maxItems) får inget plugin-app-paket."""
    skills = [s for s in core.discover_skills() if s.id in {"forskningsoversikt", "klarsprak"}]
    root = tmp_path / "m365"
    recs = {}
    for s in skills:
        build.normalized_package(s, root, "m365")
        recs[s.id] = {"id": s.id, "internal": False, "summary": s.meta["summary"], "name": s.meta["name"],
                      "version": s.meta["version"], "environments": {}}
    cfg = dict(platforms.project())
    cfg["m365_app"] = {**cfg["m365_app"], "max_skills_per_plugin": 1}
    monkeypatch.setattr(platforms, "project", lambda: cfg)
    bundles = [{"id": "stor", "display": "Skillverket: Stor", "description": "Testpaket.", "kind": "collection",
                "skills": sorted(recs), "parts": [sorted(recs)]}]
    index = platforms.build_m365_packages(bundles, root, recs, tmp_path / "pk", tmp_path / "work", "0.1.0")
    assert not (tmp_path / "pk" / "m365-plugin" / "stor-plugin.zip").exists()
    assert "plugin" not in index[0] and index[0]["declarative_agent"].endswith("stor-agent.zip")


def test_built_m365_plugins_within_schema_limit():
    """Byggda plugin-app-paket håller sig inom gränsen (kräver en tidigare build)."""
    import pytest
    pk = core.ROOT / "dist" / "stable" / "packages" / "m365-plugin"
    if not pk.exists():
        pytest.skip("ingen build")
    limit = platforms.project()["m365_app"]["max_skills_per_plugin"]
    for z in pk.glob("*.zip"):
        n = len(json.loads(zipfile.ZipFile(z).read("manifest.json")).get("agentSkills", []))
        assert n <= limit, z.name

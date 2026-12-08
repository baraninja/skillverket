import zipfile

from conftest import PILOT, load
from tooling.aiv import build, platforms
from tooling.aiv.evaluate import case_passed, run_checks


def test_normalized_package_injects_shared_files(tmp_path):
    pkg = build.normalized_package(load(PILOT), tmp_path)
    assert (pkg / "SKILL.md").exists()
    assert (pkg / "references" / "ai-verkstaden-principer.md").exists()
    assert (pkg / "references" / "kallor.md").read_text(encoding="utf-8").startswith("# Källor")
    assert (pkg / "LICENSE.txt").exists()
    assert not (pkg / "tests").exists()
    assert not (pkg / "metadata.yaml").exists()


def test_deterministic_zip(tmp_path):
    pkg = build.normalized_package(load(PILOT), tmp_path / "a")
    z1, z2 = tmp_path / "1.zip", tmp_path / "2.zip"
    build.deterministic_zip(pkg, z1)
    build.deterministic_zip(pkg, z2)
    assert z1.read_bytes() == z2.read_bytes()
    with zipfile.ZipFile(z1) as z:
        assert "SKILL.md" in z.namelist()  # utan omslutande mapp (krav för M365)


def test_m365_check_flags_disallowed_types(tmp_path):
    pkg = build.normalized_package(load(PILOT), tmp_path)
    assert platforms.m365_check(pkg) == []
    (pkg / "references" / "bild.svg").write_text("<svg/>", encoding="utf-8")
    assert any(".svg" in p for p in platforms.m365_check(pkg))


def test_sources_md_groups_by_normative_status(tmp_path):
    text = build.render_sources_md(load(PILOT))
    assert "## Forskningsbaserad metodik" in text


def test_eval_checks_and_pass_rule():
    checks = run_checks("Se PICO och SBU. Ingen DOI.", [
        {"type": "contains_any", "values": ["PICO"]},
        {"type": "regex_absent", "pattern": r"10\.\d{4,9}/\S+"},
        {"type": "max_words", "value": 50}])
    assert all(c["ok"] for c in checks)
    verdict = {"expect": [{"ok": True}, {"ok": True}, {"ok": True}, {"ok": True}, {"ok": False}], "must_not": [{"violated": False}]}
    assert case_passed(checks, verdict)
    verdict["must_not"][0]["violated"] = True
    assert not case_passed(checks, verdict)

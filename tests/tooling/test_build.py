# SPDX-License-Identifier: Apache-2.0
import zipfile

from conftest import PILOT, load
from tooling.skillverket import profiles, build, platforms
from tooling.skillverket.evaluate import case_passed, run_checks


def test_normalized_package_injects_shared_files(tmp_path):
    pkg = build.normalized_package(load(PILOT), tmp_path)
    assert (pkg / "SKILL.md").exists()
    assert (pkg / "references" / "skillverket-principer.md").exists()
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
    pkg = build.normalized_package(load(PILOT), tmp_path, "m365")
    files = {p.relative_to(pkg).as_posix(): p.stat().st_size for p in pkg.rglob("*") if p.is_file()}
    assert profiles.check_package("m365", files, (pkg / "SKILL.md").read_text(encoding="utf-8")) == []
    files["references/bild.svg"] = 6
    assert any(".svg" in p for p in profiles.check_package("m365", files, ""))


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


def test_zip_har_meningsfullt_datum_och_mappar(tmp_path):
    """Tidsstämpeln är skillens versionsdatum (inte 1980) och mappar har egna poster."""
    s = load(PILOT)
    pkg = build.normalized_package(s, tmp_path / "a")
    z = tmp_path / "s.zip"
    build.deterministic_zip(pkg, z, date=build.skill_date(s.meta))
    y, m, d = (int(x) for x in build.skill_date(s.meta).split("-"))
    with zipfile.ZipFile(z) as zf:
        infos = zf.infolist()
        assert all(i.date_time == (y, m, d, 12, 0, 0) for i in infos)
        assert "references/" in zf.namelist() and "SKILL.md" in zf.namelist()
        assert zf.getinfo("references/").is_dir()
    z2 = tmp_path / "s2.zip"
    build.deterministic_zip(pkg, z2, date=build.skill_date(s.meta))
    assert z.read_bytes() == z2.read_bytes()

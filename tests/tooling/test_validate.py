# SPDX-License-Identifier: Apache-2.0
import re

from conftest import PILOT, load
from tooling.skillverket import core
from tooling.skillverket.validate import Report, validate_skill

IDS = {s.id for s in core.discover_skills()}


def errors_for(path):
    rep = Report()
    validate_skill(load(path), rep, IDS, set())
    return rep.errors


def test_pilot_skill_is_valid():
    assert errors_for(PILOT) == []


def test_name_must_match_directory(skill_copy):
    p = skill_copy / "SKILL.md"
    p.write_text(p.read_text(encoding="utf-8").replace("name: forskningsoversikt", "name: Forskningsöversikt"), encoding="utf-8")
    errs = errors_for(skill_copy)
    assert any("ogiltigt name" in e for e in errs)
    assert any("matchar inte mappnamnet" in e for e in errs)


def test_description_length_and_brackets(skill_copy):
    p = skill_copy / "SKILL.md"
    text = p.read_text(encoding="utf-8")
    text = re.sub(r"description: .*", "description: " + "x" * 1100 + " <tag>", text, count=1)
    p.write_text(text, encoding="utf-8")
    errs = errors_for(skill_copy)
    assert any("max 1024" in e for e in errs)
    assert any("< eller >" in e for e in errs)


def test_unknown_frontmatter_key_rejected(skill_copy):
    p = skill_copy / "SKILL.md"
    p.write_text(p.read_text(encoding="utf-8").replace("license: CC-BY-4.0\n", "license: CC-BY-4.0\nwhen_to_use: alltid\n", 1), encoding="utf-8")
    assert any("okända frontmatter-fält" in e for e in errors_for(skill_copy))


def test_missing_reference_file(skill_copy):
    (skill_copy / "references" / "metodik.md").unlink()
    assert any("references/metodik.md" in e for e in errors_for(skill_copy))


def test_injected_files_may_be_referenced():
    errs = errors_for(PILOT)
    assert not any("skillverket-principer.md" in e or "kallor.md" in e for e in errs)


def test_version_mismatch(skill_copy):
    p = skill_copy / "metadata.yaml"
    p.write_text(p.read_text(encoding="utf-8").replace("version: 0.2.0", "version: 9.9.9", 1), encoding="utf-8")
    assert any("skiljer sig" in e for e in errors_for(skill_copy))


def test_status_requires_evidence(skill_copy):
    p = skill_copy / "metadata.yaml"
    p.write_text(re.sub(r"(?m)^status: .*$", "status: manskligt-metodgranskad", p.read_text(encoding="utf-8")), encoding="utf-8")
    errs = errors_for(skill_copy)
    assert any("testresultat" in e for e in errs)
    assert any("ai_method_review" in e for e in errs)
    assert any("mänsklig granskning" in e for e in errs)


def test_platform_status_requires_protocol(skill_copy):
    p = skill_copy / "metadata.yaml"
    p.write_text(p.read_text(encoding="utf-8").replace("claude-code: paketerad", "claude-code: funktionellt-verifierad"), encoding="utf-8")
    assert any("testprotokoll" in e for e in errors_for(skill_copy))


def test_too_few_cases(skill_copy):
    p = skill_copy / "tests" / "cases.yaml"
    data = core.load_yaml(p)
    data["cases"] = data["cases"][:5]
    import yaml
    p.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    assert any("minItems" in e or "minst 10" in e or "is too short" in e for e in errors_for(skill_copy))


def test_unknown_source_rejected(skill_copy):
    p = skill_copy / "metadata.yaml"
    p.write_text(p.read_text(encoding="utf-8").replace("sources: [", "sources: [finns-inte, ", 1), encoding="utf-8")
    assert any("finns-inte" in e for e in errors_for(skill_copy))

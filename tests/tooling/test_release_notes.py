# SPDX-License-Identifier: Apache-2.0
"""Versionsanteckningarna ska jämföra med förra versionen, inte med en testdatarelease."""
from tooling.skillverket import core, release_notes


def test_bara_versionstaggar_jamfors():
    tags = ["testdata-2026-12-19", "v0.1.0", "v0.10.0", "v0.2.0", "v0.3.0-rc1", "testdata-2026-12-11"]
    assert release_notes.version_tags(tags) == ["v0.10.0", "v0.2.0", "v0.1.0"]


def test_aktuell_version_har_en_inledning():
    version = core.load_yaml(core.ROOT / "registry" / "project.yaml")["version"]
    assert (core.ROOT / "docs" / "releaser" / f"v{version}.md").exists()

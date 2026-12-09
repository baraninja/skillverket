# SPDX-License-Identifier: Apache-2.0
import yaml

from tooling.skillverket.validate import changelog_problems


def test_unquoted_comma_is_flagged():
    meta = yaml.safe_load("changelog:\n  - {version: 0.1.0, date: 2026-12-09, change: Ny text, med komma}\n")
    assert changelog_problems(meta)


def test_quoted_text_passes():
    meta = yaml.safe_load('changelog:\n  - {version: 0.1.0, date: 2026-12-09, change: "Ny text, med komma"}\n')
    assert changelog_problems(meta) == []

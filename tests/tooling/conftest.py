# SPDX-License-Identifier: Apache-2.0
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tooling.skillverket import core  # noqa: E402

PILOT = ROOT / "skills" / "research-analysis" / "forskningsoversikt"


@pytest.fixture
def skill_copy(tmp_path):
    """Kopia av pilotskillen i en tillfällig kategori-mapp som kan manipuleras."""
    dest = tmp_path / "research-analysis" / "forskningsoversikt"
    shutil.copytree(PILOT, dest, ignore=shutil.ignore_patterns("results"))
    return dest


def load(path: Path) -> core.Skill:
    fm, body = core.parse_skill_md(path / "SKILL.md")
    return core.Skill(path, core.load_yaml(path / "metadata.yaml"), fm, body)

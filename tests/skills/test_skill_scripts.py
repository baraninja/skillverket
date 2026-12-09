# SPDX-License-Identifier: Apache-2.0
"""Kör varje skills demonstrationer (tests/demo.yaml) som produktionstester.

Varje demo körs i en kopia av skillens byggda CLI-paket (med delade filer på plats), precis som
`skillverket demos`, men utan galleri och utan rendering. Testet kontrollerar att skriptet lyckas och att
utfilerna går att öppna: pptx/docx/xlsx med respektive bibliotek, SVG som XML, HTML som HTML,
PNG som PNG och JSON som JSON. Skillsens egna enhetstester (skills/**/tests/test_*.py) körs separat.
"""
import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

from tooling.skillverket import core  # noqa: E402
from tooling.skillverket.build import normalized_package  # noqa: E402

DEMOS = []
for s in core.discover_skills():
    f = s.path / "tests" / "demo.yaml"
    if f.exists():
        for d in (core.load_yaml(f) or {}).get("demos", []):
            DEMOS.append(pytest.param(s, d, id=f"{s.id}/{d['id']}"))


def check_file(p: Path):
    assert p.exists() and p.stat().st_size > 0, f"{p.name} saknas eller är tom"
    suf = p.suffix.lower()
    if suf == ".pptx":
        import pptx
        assert len(pptx.Presentation(str(p)).slides) > 0
    elif suf == ".docx":
        import docx
        assert len(docx.Document(str(p)).paragraphs) > 0
    elif suf == ".xlsx":
        import openpyxl
        assert openpyxl.load_workbook(str(p)).worksheets
    elif suf == ".svg":
        root = ET.parse(p).getroot()
        assert root.tag.endswith("svg")
        text = p.read_text(encoding="utf-8")
        assert "<script" not in text.lower(), "SVG får inte innehålla skript"
    elif suf in {".html", ".htm"}:
        text = p.read_text(encoding="utf-8")
        assert "<html" in text.lower()
        assert "https://cdn" not in text and "fonts.googleapis" not in text, "HTML ska vara fristående"
    elif suf == ".png":
        assert p.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
    elif suf in {".json", ".geojson"}:
        json.loads(p.read_text(encoding="utf-8"))
    elif suf == ".drawio":
        assert ET.parse(p).getroot().tag == "mxfile"


@pytest.mark.parametrize("skill,demo", DEMOS)
def test_demo_produces_valid_files(skill, demo, tmp_path):
    pkg = normalized_package(skill, tmp_path / "pkg", "cli")
    shutil.copytree(skill.path / "tests", pkg / "tests", dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "results"))
    out = tmp_path / "out"
    out.mkdir()
    cmd = [str(c).replace("{python}", sys.executable).replace("{out}", str(out)) for c in demo["command"]]
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(pkg / "scripts"), str(core.SHARED_DIR / "scripts")]),
           "PYTHONDONTWRITEBYTECODE": "1", "MPLBACKEND": "Agg", "SKILLVERKET_DEMO": "1"}
    r = subprocess.run(cmd, cwd=pkg, capture_output=True, text=True, timeout=600, env=env)
    assert r.returncode == 0, f"{' '.join(cmd)}\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}"
    for name in demo.get("outputs", []):
        check_file(out / name)

# SPDX-License-Identifier: Apache-2.0
"""Arkiveringen ska bara ta med de råfiler som valts."""
import json

from tooling.skillverket import testdata


def test_match_begransar_urvalet(tmp_path, monkeypatch, capsys):
    runs = tmp_path / "runs"
    runs.mkdir()
    for name in ("a-aktivering-x.json", "b-avbruten.json"):
        (runs / name).write_text("{}", encoding="utf-8")
    monkeypatch.setattr(testdata, "RUNS", runs)
    monkeypatch.setattr(testdata, "MANIFEST", tmp_path / "arkiv.json")
    monkeypatch.setattr(testdata.core, "ROOT", tmp_path)

    assert testdata.main(["--tag", "testdata-prov", "--match", "*aktivering*"]) == 0
    assert [f["namn"] for f in json.loads((tmp_path / "arkiv.json").read_text(encoding="utf-8"))["filer"]] == ["a-aktivering-x.json"]
    assert sorted(p.name for p in (tmp_path / "dist/testdata/testdata-prov").iterdir()) == ["SHA256SUMS", "a-aktivering-x.json.gz"]
    assert "b-avbruten.json" in capsys.readouterr().out

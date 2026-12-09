# SPDX-License-Identifier: Apache-2.0
"""Validerar M365-organisationspaket mot Microsofts JSON-scheman (Teams-manifest och deklarativ agent).

Schemafilerna checkas inte in (licensen är inte fastställd). Ange en mapp med dem via --schemas
eller miljövariabeln SKILLVERKET_MS_SCHEMAS (filnamn: teams-<version>.json och da-<version>.json, t.ex. teams-1.28.json, da-1.9.json).
Utan scheman görs en grundkontroll av obligatoriska fält, ikoner och skillmappar.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import struct
import zipfile
from pathlib import Path

from . import core

REQUIRED = ["$schema", "manifestVersion", "version", "id", "developer", "name", "description", "icons", "accentColor"]


def _png_size(data: bytes):
    return struct.unpack(">II", data[16:24]) if data[:8] == b"\x89PNG\r\n\x1a\n" else None


def check_zip(path: Path, schemas: Path | None) -> list[str]:
    problems = []
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    man = json.loads(z.read("manifest.json"))
    for k in REQUIRED:
        if k not in man:
            problems.append(f"manifest.json saknar {k}")
    if _png_size(z.read(man["icons"]["color"])) != (192, 192):
        problems.append("color-ikonen är inte 192×192")
    if _png_size(z.read(man["icons"]["outline"])) != (32, 32):
        problems.append("outline-ikonen är inte 32×32")
    folders = [s["folder"] for s in man.get("agentSkills", [])]
    da = None
    for a in (man.get("copilotAgents") or {}).get("declarativeAgents", []):
        da = json.loads(z.read(a["file"]))
        folders += [s["folder"] for s in da.get("agent_skills", [])]
        if len(da.get("agent_skills", [])) > 8:
            problems.append("fler än 8 agent_skills")
        if len(da.get("instructions", "")) > 8000:
            problems.append("instruktionerna är längre än 8 000 tecken")
    for f in folders:
        rel = f.removeprefix("./")
        if ".." in rel or f"{rel}/SKILL.md" not in names:
            problems.append(f"skillmappen {f} saknar SKILL.md")
    if schemas:
        import jsonschema
        ms = schemas / f"teams-{man['manifestVersion']}.json"
        if ms.exists():
            errs = sorted(jsonschema.Draft4Validator(json.loads(ms.read_text(encoding="utf-8"))).iter_errors(man), key=str)
            problems += [f"manifest.json: {e.message}" for e in errs]
        if da:
            ds = schemas / f"da-{da['version'].lstrip('v')}.json"
            if ds.exists():
                sch = json.loads(ds.read_text(encoding="utf-8"))
                cls = jsonschema.validators.validator_for(sch)
                problems += [f"declarativeAgent.json: {e.message}" for e in sorted(cls(sch).iter_errors(da), key=str)]
    return problems


def main(argv=None):
    a = argparse.ArgumentParser(prog="skillverket m365-check")
    a.add_argument("--dist", type=Path, default=core.ROOT / "dist" / "stable" / "packages")
    a.add_argument("--schemas", type=Path, default=Path(os.environ["SKILLVERKET_MS_SCHEMAS"]) if os.environ.get("SKILLVERKET_MS_SCHEMAS") else None)
    x = a.parse_args(argv)
    zips = sorted((x.dist / "m365-app").glob("*.zip")) + sorted((x.dist / "m365-plugin").glob("*.zip"))
    bad = 0
    for z in zips:
        p = check_zip(z, x.schemas)
        if p:
            bad += 1
            print(f"FEL {z.name}:")
            for msg in p[:10]:
                print(f"    {msg}")
    print(f"{len(zips)} app-paket kontrollerade{' mot Microsofts scheman' if x.schemas else ' (grundkontroll utan scheman)'}: {bad} med fel")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())

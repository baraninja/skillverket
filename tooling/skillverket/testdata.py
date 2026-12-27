# SPDX-License-Identifier: Apache-2.0
"""Arkivera råfiler från jämförande tester som GitHub-release.

Råfilerna i tests/comparative/runs/ versionshanteras inte (de växer med varje
körning). Det här kommandot packar de råfiler som ännu inte är arkiverade till
dist/testdata/<tagg>/ (gzip, deterministiskt) med kontrollsummor och för in dem
i förteckningen tests/comparative/arkiv.json, som ligger i repot. Själva
uppladdningen görs med det gh-kommando som skrivs ut, efter godkännande.

  python -m tooling.skillverket eval-archive --tag testdata-2026-12-11
  python -m tooling.skillverket eval-archive --tag testdata-2026-12-27 --match '*aktivering*'
"""
from __future__ import annotations

import argparse
import fnmatch
import gzip
import hashlib
import json

from . import core

RUNS = core.ROOT / "tests" / "comparative" / "runs"
MANIFEST = core.ROOT / "tests" / "comparative" / "arkiv.json"
REPO = "baraninja/skillverket"


def load_manifest() -> dict:
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    return {"beskrivning": "Råfiler från jämförande tester. Filerna ligger som tillgångar i GitHub-releaser; "
                           "sha256 gäller den okomprimerade JSON-filen, sha256_gz den nedladdade .json.gz-filen.",
            "filer": []}


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket eval-archive")
    p.add_argument("--tag", required=True, help="releasens tagg, t.ex. testdata-2026-12-11")
    p.add_argument("--match", default="*.json", help="ta bara med råfiler vars namn passar mönstret, t.ex. '*aktivering*'")
    a = p.parse_args(argv)
    if not a.tag.startswith("testdata-"):
        raise SystemExit("taggen ska börja med testdata-")

    man = load_manifest()
    done = {f["namn"] for f in man["filer"]}
    waiting = sorted(f for f in RUNS.glob("*.json") if f.name not in done) if RUNS.exists() else []
    new = [f for f in waiting if fnmatch.fnmatch(f.name, a.match)]
    for f in waiting:
        if f not in new:
            print(f"Utelämnad, passar inte --match: {f.name}")
    if not new:
        print("Inga nya råfiler att arkivera.")
        return 0
    out = core.ROOT / "dist" / "testdata" / a.tag
    out.mkdir(parents=True, exist_ok=True)
    sums = []
    for f in new:
        data = f.read_bytes()
        gz = out / f"{f.name}.gz"
        with open(gz, "wb") as fh, gzip.GzipFile(filename=f.name, mode="wb", fileobj=fh, compresslevel=9, mtime=0) as z:
            z.write(data)
        gzb = gz.read_bytes()
        sums.append(f"{hashlib.sha256(gzb).hexdigest()}  {gz.name}")
        man["filer"].append({"namn": f.name, "release": a.tag,
                             "url": f"https://github.com/{REPO}/releases/download/{a.tag}/{gz.name}",
                             "byte": len(data), "byte_gz": len(gzb),
                             "sha256": hashlib.sha256(data).hexdigest(), "sha256_gz": hashlib.sha256(gzb).hexdigest()})
    (out / "SHA256SUMS").write_text("\n".join(sums) + "\n", encoding="utf-8")
    man["filer"].sort(key=lambda x: x["namn"])
    MANIFEST.write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Packade {len(new)} råfiler till {out.relative_to(core.ROOT)} och uppdaterade {MANIFEST.relative_to(core.ROOT)}.")
    print("Publicera (kräver godkännande):")
    print(f"  gh release create {a.tag} --latest=false --title \"Testdata {a.tag.removeprefix('testdata-')}\" "
          f"--notes-file <anteckningar> {out.relative_to(core.ROOT)}/*")
    return 0

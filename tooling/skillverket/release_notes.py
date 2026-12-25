# SPDX-License-Identifier: Apache-2.0
"""Ändringslogg för en release: vilka skills har lagts till, ändrats eller tagits bort sedan förra taggen.

Jämför metadata.yaml (id, version, status) mellan senaste taggen och HEAD, och tar med
changelog-raderna för nya versioner. Bara versionstaggar (vX.Y.Z) jämförs; testdatareleaser har egna taggar.
En handskriven inledning läggs först om docs/releaser/<tagg>.md finns. Används av .github/workflows/release.yml.
"""
from __future__ import annotations

import re
import subprocess
import sys

from . import core


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=core.ROOT, capture_output=True, text=True).stdout


def skills_at(ref: str | None) -> dict[str, dict]:
    out = {}
    if ref is None:
        for s in core.discover_skills():
            out[s.id] = s.meta
        return out
    for path in git("ls-tree", "-r", "--name-only", ref, "skills").splitlines():
        if path.endswith("/metadata.yaml"):
            try:
                meta = core.load_yaml_text(git("show", f"{ref}:{path}")) or {}
                out[meta.get("id", path.split("/")[-2])] = meta
            except Exception:  # noqa: BLE001
                pass
    return out


def version_tags(tags: list[str]) -> list[str]:
    """Versionstaggar (vX.Y.Z), nyast först. Andra taggar, till exempel testdata-ÅÅÅÅ-MM-DD, hoppas över."""
    hits = [t for t in tags if re.fullmatch(r"v\d+\.\d+\.\d+", t)]
    return sorted(hits, key=lambda t: tuple(int(n) for n in t[1:].split(".")), reverse=True)


def main() -> int:
    current = f"v{core.load_yaml(core.ROOT / 'registry' / 'project.yaml')['version']}"
    head_tag = next(iter(version_tags(git("tag", "--points-at", "HEAD").split())), None)
    prev = next((t for t in version_tags(git("tag").split()) if t not in (head_tag, current)), None)
    old, new = skills_at(prev), skills_at(None)
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted(i for i in set(new) & set(old) if new[i].get("version") != old[i].get("version") or new[i].get("status") != old[i].get("status"))
    L = [f"# Skillverket {head_tag or current + ' (ej taggad)'}", ""]
    intro = core.ROOT / "docs" / "releaser" / f"{head_tag or current}.md"
    if intro.exists():
        L += [intro.read_text(encoding="utf-8").strip(), "", "## Skills i detalj", ""]
    L += [f"Jämfört med {prev or 'första releasen'}.", ""]
    L += [f"**{len(new)} skills** i releasen: {len(added)} nya, {len(changed)} ändrade, {len(removed)} borttagna.", ""]
    if added:
        L += ["## Nya skills", ""] + [f"- `{i}` {new[i]['name']['sv']} {new[i]['version']} ({new[i].get('status')})" for i in added] + [""]
    if changed:
        L += ["## Ändrade skills", ""]
        for i in changed:
            L.append(f"- `{i}` {old[i].get('version')} → {new[i].get('version')}"
                     + (f", status {old[i].get('status')} → {new[i].get('status')}" if old[i].get("status") != new[i].get("status") else ""))
            for c in new[i].get("changelog", []):
                if c.get("version") != old[i].get("version"):
                    L.append(f"  - {c.get('version')}: {c.get('change')}")
                else:
                    break
        L.append("")
    if removed:
        L += ["## Borttagna", ""] + [f"- `{i}`" for i in removed] + [""]
    L += ["Verifiera paket med `SHA256SUMS`. Status per skill och plattform finns i `registry/compatibility.json`.", ""]
    sys.stdout.write("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

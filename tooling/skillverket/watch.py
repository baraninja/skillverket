# SPDX-License-Identifier: Apache-2.0
"""Bevakning av upstream-repositories, källor och länkar.

Skapar en granskningsbar rapport. Ändrar aldrig innehåll automatiskt (avsnitt 23 i uppdraget):
förändringar i externa källor ska leda till förbättringsförslag, inte ersätta kvalitetssäkrat innehåll.

Kontroller:
- upstream: ny HEAD-commit eller ändrad licens jämfört med registry/upstream.json (via GitHub API/gh)
- källor: passerat next_check-datum
- länkar: HTTP-status för käll-URL:er (valfritt, --links)
- skills: vilka skills som berörs av en ändrad källa eller upstream
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import subprocess
import urllib.request
from pathlib import Path

from . import core


def gh_json(path: str):
    if not shutil.which("gh"):
        return None
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)


def check_upstream() -> list[str]:
    data = json.loads((core.REGISTRY_DIR / "upstream.json").read_text(encoding="utf-8"))
    out = []
    users: dict[str, list[str]] = {}
    for s in core.discover_skills():
        for u in s.meta.get("upstream", []):
            users.setdefault(u["repo"].lower(), []).append(s.id)
    for r in data["repositories"]:
        full = f"{r['owner']}/{r['repo']}"
        info = gh_json(f"repos/{full}")
        if info is None:
            out.append(f"- ÅTGÄRD {full}: kunde inte hämtas (borttaget, privat eller saknad gh-autentisering)")
            continue
        if info.get("archived"):
            out.append(f"- {full}: arkiverat")
        head = gh_json(f"repos/{full}/commits/{info.get('default_branch', 'main')}")
        sha = (head or {}).get("sha")
        lic = ((info.get("license") or {}).get("spdx_id"))
        affected = ", ".join(users.get(full.lower(), [])) or "inga skills"
        if sha and r.get("commit_sha") and sha != r["commit_sha"]:
            out.append(f"- {full}: ny commit {sha[:10]} (registrerad {r['commit_sha'][:10]}). Berör: {affected}")
        if lic and r.get("license_spdx") and lic != r["license_spdx"] and r.get("license_verified_from") != "file":
            out.append(f"- ÅTGÄRD {full}: licensen har ändrats från {r['license_spdx']} till {lic}. Berör: {affected}")
    return out


def check_sources(today: dt.date) -> list[str]:
    out = []
    for sid, s in core.sources().items():
        nc = s.get("next_check")
        if nc and str(nc) <= today.isoformat():
            out.append(f"- ÅTGÄRD {sid}: kontroll förfallen ({nc}) – {s.get('title')}")
        if s.get("verification_status") == "unverified":
            out.append(f"- {sid}: ej verifierad")
    return out


def check_links() -> list[str]:
    out = []
    for sid, s in core.sources().items():
        url = s.get("url")
        if not url or not url.startswith("http"):
            continue
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "skillverket-linkcheck/0.1"})
            with urllib.request.urlopen(req, timeout=20) as resp:  # noqa: S310
                code = resp.status
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception as e:  # noqa: BLE001
            code = f"fel: {type(e).__name__}"
        if code in (404, 410) or (isinstance(code, str)):
            out.append(f"- ÅTGÄRD {sid}: länken svarar {code} – {url}")
        elif code in (403, 405, 429):
            out.append(f"- {sid}: {code} (webbplatsen blockerar automatiska kontroller) – {url}")
    return out


def affected_skills(source_ids: set[str]) -> dict[str, list[str]]:
    res: dict[str, list[str]] = {}
    for s in core.discover_skills():
        hit = source_ids & set(s.meta.get("sources", []))
        if hit:
            res[s.id] = sorted(hit)
    return res


def main(argv=None):
    p = argparse.ArgumentParser(prog="skillverket-watch")
    p.add_argument("--out", default="watch-report.md")
    p.add_argument("--links", action="store_true", help="kontrollera även HTTP-status för käll-URL:er")
    p.add_argument("--no-upstream", action="store_true")
    a = p.parse_args(argv)
    today = dt.date.today()
    L = [f"# Bevakningsrapport {today.isoformat()}", "",
         "Rapporten är ett underlag för granskning. Inget innehåll har ändrats automatiskt.", ""]
    src = check_sources(today)
    L += ["## Källor", ""] + (src or ["Inga förfallna kontroller."]) + [""]
    due = {line.split()[2].rstrip(":") for line in src if line.startswith("- ÅTGÄRD")}
    if due:
        L += ["### Skills som berörs av förfallna källor", ""]
        L += [f"- {k}: {', '.join(v)}" for k, v in sorted(affected_skills(due).items())] + [""]
    if not a.no_upstream:
        L += ["## Upstream-repositories", ""] + (check_upstream() or ["Inga ändringar."]) + [""]
    if a.links:
        L += ["## Länkar", ""] + (check_links() or ["Alla länkar svarar."]) + [""]
    Path(a.out).write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

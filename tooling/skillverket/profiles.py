# SPDX-License-Identifier: Apache-2.0
"""Exportprofiler per plattformsgrupp (ADR-0008).

Avgör vilka filer som hamnar i respektive utgåva och kontrollerar gruppens tekniska gränser.
"""
from __future__ import annotations

import fnmatch
from functools import lru_cache

from . import core


@lru_cache(maxsize=1)
def profiles() -> dict:
    return core.load_yaml(core.REGISTRY_DIR / "platform-profiles.yaml")


def group_profile(group: str) -> dict:
    return profiles()["groups"][group]


def _match(rel: str, pattern: str) -> bool:
    return fnmatch.fnmatch(rel, pattern) or (pattern.startswith("**/") and fnmatch.fnmatch(rel, pattern[3:]))


def package_files(skill: core.Skill, group: str) -> tuple[dict, list[str]]:
    """Filer i gruppens utgåva efter profilens och skillens uteslutningar: ({rel: källfil}, uteslutna)."""
    files = skill.group_files(group)
    patterns = list(group_profile(group).get("auto_exclude") or [])
    patterns += ((skill.meta.get("exports") or {}).get(group) or {}).get("exclude", [])
    allowed = set((group_profile(group).get("constraints") or {}).get("allowed_suffixes") or [])
    kept, excluded = {}, []
    for rel, src in files.items():
        suffix = "." + rel.rsplit(".", 1)[-1].lower() if "." in rel.rsplit("/", 1)[-1] else ""
        if rel != "SKILL.md" and (any(_match(rel, p) for p in patterns) or (allowed and suffix not in allowed)):
            excluded.append(rel)
        else:
            kept[rel] = src
    return kept, sorted(excluded)


def check_package(group: str, files: dict[str, int], skill_md: str) -> list[str]:
    """Kontrollerar gränser. files = {relativ sökväg: storlek i byte} inklusive injicerade filer."""
    c = group_profile(group).get("constraints") or {}
    problems = []
    if c.get("max_skill_md_chars") and len(skill_md) > c["max_skill_md_chars"]:
        problems.append(f"SKILL.md är {len(skill_md)} tecken (> {c['max_skill_md_chars']})")
    companions = [r for r in files if r != "SKILL.md"]
    if c.get("max_companion_files") and len(companions) > c["max_companion_files"]:
        problems.append(f"{len(companions)} kompletterande filer (> {c['max_companion_files']})")
    if c.get("max_total_bytes") and sum(files.values()) > c["max_total_bytes"]:
        problems.append(f"totalstorlek {sum(files.values())} byte (> {c['max_total_bytes']})")
    allowed = set(c.get("allowed_suffixes") or [])
    for rel, size in sorted(files.items()):
        parts = rel.split("/")
        if c.get("max_depth") and len(parts) > c["max_depth"]:
            problems.append(f"{rel} ligger djupare än {c['max_depth']} nivåer")
        suffix = "." + rel.rsplit(".", 1)[-1].lower() if "." in parts[-1] else ""
        if allowed and suffix not in allowed:
            problems.append(f"{rel}: filtypen {suffix or '(ingen)'} tillåts inte")
        if c.get("max_file_bytes") and size > c["max_file_bytes"]:
            problems.append(f"{rel} är {size} byte (> {c['max_file_bytes']})")
    return problems

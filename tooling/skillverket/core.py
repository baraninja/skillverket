# SPDX-License-Identifier: Apache-2.0
"""Gemensamma funktioner: läsa taxonomi, skills, källor och SKILL.md-frontmatter."""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = ROOT / "skills"
SOURCES_DIR = ROOT / "sources"
METHODS_DIR = ROOT / "methods"
REGISTRY_DIR = ROOT / "registry"
SHARED_DIR = ROOT / "shared"
SCHEMAS_DIR = ROOT / "schemas"

# Filer som byggsteget lägger in i varje exporterad skill. De får refereras från
# SKILL.md utan att finnas i källträdet. Skills med engelska instruktioner (Metodbiblioteket,
# ADR-0009) får de engelska motsvarigheterna, så att instruktionerna hålls på ett språk.
INJECTED_FILES = {
    "references/skillverket-principer.md": SHARED_DIR / "policies" / "skillverket-principer.md",
    "references/kallor.md": None,  # genereras från metadata.sources + sources/
    "LICENSE.txt": None,  # genereras från licensfilen
}
INJECTED_FILES_EN = {
    "references/skillverket-principles.md": SHARED_DIR / "policies" / "skillverket-principles.md",
    "references/sources.md": None,
    "LICENSE.txt": None,
}


def injected_files(lang: str = "sv") -> dict:
    """Injicerade filer för instruktionsspråket ``lang`` (sv eller en)."""
    return INJECTED_FILES_EN if lang == "en" else INJECTED_FILES

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)
PLATFORM_GROUPS = ("cli", "m365")
BLOCK_OPEN_RE = re.compile(r"^::: plattform ((?:[a-z0-9-]+ ?)+)\s*$")
BLOCK_CLOSE = ":::"
PLATFORM_DIR = "platforms"


class _Loader(yaml.SafeLoader):
    """SafeLoader som läser datum som strängar så att JSON-export blir förutsägbar."""


_Loader.yaml_implicit_resolvers = {
    k: [(tag, rx) for tag, rx in v if tag != "tag:yaml.org,2002:timestamp"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def load_yaml_text(text: str):
    return yaml.load(text, Loader=_Loader)  # noqa: S506 – SafeLoader-subklass


def load_yaml(path: Path):
    with open(path, encoding="utf-8") as f:
        return load_yaml_text(f.read())


def dump_json(data, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    path.write_text(text, encoding="utf-8")


@lru_cache(maxsize=1)
def project() -> dict:
    return load_yaml(REGISTRY_DIR / "project.yaml")


@lru_cache(maxsize=1)
def taxonomy() -> dict:
    return load_yaml(REGISTRY_DIR / "taxonomy.yaml")


@lru_cache(maxsize=1)
def collections() -> dict:
    """Verktygslådor: de redaktionella i registry/collections.yaml plus en per metodområde (genererade)."""
    p = REGISTRY_DIR / "collections.yaml"
    data = load_yaml(p) if p.exists() else {"collections": []}
    data = {**data, "collections": list(data.get("collections") or []) + method_area_collections()}
    return data


@lru_cache(maxsize=1)
def methods() -> dict[str, dict]:
    """Metodbibliotekets metoder (methods/<id>.yaml), en fil per metod som källregistret (ADR-0009)."""
    out = {}
    if METHODS_DIR.exists():
        for p in sorted(METHODS_DIR.glob("*.yaml")):
            try:
                data = load_yaml(p) or {}
            except Exception as e:  # noqa: BLE001 – rapporteras av valideringen
                data = {"id": p.stem, "_error": f"ogiltig YAML: {str(e).splitlines()[0]}"}
            out[data.get("id") or p.stem] = data
    return out


def method_areas() -> list[dict]:
    return taxonomy().get("method_areas", [])


def area_methods(area_id: str) -> list[dict]:
    """Metoderna i ett område (huvudområde eller also_areas), sorterade efter engelskt namn."""
    ms = [m for m in methods().values() if "_error" not in m and (m.get("area") == area_id or area_id in (m.get("also_areas") or []))]
    return sorted(ms, key=lambda m: ((m.get("name") or {}).get("en") or m["id"]).lower())


def method_area_collections() -> list[dict]:
    """Verktygslådor per metodområde, genererade ur methods/ så att områdets innehåll har en enda källa."""
    cols = []
    for a in method_areas():
        skills: list[str] = []
        for m in area_methods(a["id"]):
            for sid in m.get("skills") or []:
                if sid not in skills:
                    skills.append(sid)
        cols.append({
            "id": f"{a['id']}-toolbox", "kind": "method-area", "area": a["id"], "generated": True,
            "sv": f"Verktygslåda: {a['sv']}", "en": f"Toolbox: {a['en']}",
            "description_sv": a.get("description_sv", ""), "description_en": a.get("description_en", ""),
            "icon": a.get("icon"), "accent": a.get("accent"), "motif": f"icon:{a.get('icon') or 'blocks'}",
            "audiences": [], "skills": skills,
        })
    return cols


def platform_blocks(text: str) -> tuple[list[tuple[int, int, list[str]]], list[str]]:
    """Hittar plattformsblock (ADR-0008). Returnerar (block, fel) där block = (startrad, slutrad, grupper)."""
    blocks, errors, open_at, groups = [], [], None, []
    for i, line in enumerate(text.split("\n")):
        m = BLOCK_OPEN_RE.match(line)
        if m:
            if open_at is not None:
                errors.append(f"rad {i + 1}: plattformsblock kan inte nästlas (öppnat på rad {open_at + 1})")
                continue
            open_at, groups = i, m.group(1).split()
            unknown = [g for g in groups if g not in PLATFORM_GROUPS]
            if unknown:
                errors.append(f"rad {i + 1}: okänd plattformsgrupp {unknown} (tillåtna: {list(PLATFORM_GROUPS)})")
        elif line.strip() == BLOCK_CLOSE and open_at is not None:
            blocks.append((open_at, i, groups))
            open_at = None
    if open_at is not None:
        errors.append(f"rad {open_at + 1}: plattformsblocket stängs aldrig med ':::'")
    return blocks, errors


def render_platform(text: str, group: str | None) -> str:
    """Tar fram texten för en plattformsgrupp. group=None ger källtexten utan markörer och med alla block."""
    lines = text.split("\n")
    blocks, _ = platform_blocks(text)
    drop: set[int] = set()
    for start, end, groups in blocks:
        drop.update({start, end})
        if group is not None and group not in groups:
            drop.update(range(start, end + 1))
    out = [ln for i, ln in enumerate(lines) if i not in drop]
    rendered = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", rendered)


def parse_skill_md(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    if not m:
        raise ValueError(f"{path}: saknar YAML-frontmatter avgränsad med ---")
    fm = load_yaml_text(m.group(1)) or {}
    return fm, m.group(2)


@dataclass
class Skill:
    path: Path
    meta: dict
    frontmatter: dict
    body: str
    errors: list = field(default_factory=list)

    @property
    def id(self) -> str:
        return self.meta.get("id") or self.path.name

    @property
    def category(self) -> str:
        return self.path.parent.name

    @property
    def language(self) -> str:
        """Instruktionsspråket (SKILL.md metadata.language). Svenska om inget anges."""
        md = self.frontmatter.get("metadata") or {}
        return md.get("language") or "sv"

    @property
    def internal(self) -> bool:
        return bool(self.meta.get("internal")) or self.category == "maintainers"

    def rel(self) -> str:
        try:
            return self.path.relative_to(ROOT).as_posix()
        except ValueError:
            return self.path.as_posix()

    def files(self) -> list[Path]:
        return sorted(p for p in self.path.rglob("*") if p.is_file() and not p.name.startswith(".") and "__pycache__" not in p.parts)

    def group_files(self, group: str) -> dict[str, Path]:
        """Filer i gruppens utgåva före profilfiltrering: relativ sökväg i paketet -> källfil."""
        out: dict[str, Path] = {}
        for p in self.files():
            rel = p.relative_to(self.path)
            if rel.parts[0] in {"tests", "metadata.yaml", "README.md", PLATFORM_DIR}:
                continue
            out[rel.as_posix()] = p
        for f in self.meta.get("shared_files", []):
            src = SHARED_DIR / f
            if src.exists():
                out[f] = src
        pdir = self.path / PLATFORM_DIR / group
        if pdir.exists():
            for p in sorted(pdir.rglob("*")):
                if p.is_file() and not p.name.startswith("."):
                    out[p.relative_to(pdir).as_posix()] = p
        return out

    def supported_groups(self) -> list[str]:
        """Plattformsgrupper där minst en plattform inte är ej-stodd."""
        plats = self.meta.get("platforms") or {}
        groups = taxonomy().get("platform_groups", {})
        res = []
        for g in PLATFORM_GROUPS:
            members = groups.get(g, {}).get("platforms", [])
            if any(plats.get(m, "ej-stodd") != "ej-stodd" for m in members):
                res.append(g)
        return res


def discover_skills() -> list[Skill]:
    skills = []
    for skill_md in sorted(SKILLS_DIR.glob("*/*/SKILL.md")):
        d = skill_md.parent
        errors = []
        try:
            fm, body = parse_skill_md(skill_md)
        except Exception as e:  # noqa: BLE001
            fm, body = {}, ""
            errors.append(str(e))
        meta_path = d / "metadata.yaml"
        meta = {}
        if meta_path.exists():
            try:
                meta = load_yaml(meta_path) or {}
            except Exception as e:  # noqa: BLE001
                errors.append(f"metadata.yaml: {e}")
        else:
            errors.append("metadata.yaml saknas")
        skills.append(Skill(d, meta, fm, body, errors))
    return skills


@lru_cache(maxsize=1)
def sources() -> dict[str, dict]:
    out = {}
    if SOURCES_DIR.exists():
        for p in sorted(SOURCES_DIR.glob("*.yaml")):
            try:
                data = load_yaml(p) or {}
            except Exception as e:  # noqa: BLE001 – rapporteras av valideringen
                data = {"id": p.stem, "_error": f"ogiltig YAML: {str(e).splitlines()[0]}"}
            sid = data.get("id") or p.stem
            out[sid] = data
    return out


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def status_rank(status: str) -> int:
    ids = [s["id"] for s in taxonomy()["statuses"]]
    return ids.index(status) if status in ids else -1

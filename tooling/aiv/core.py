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
REGISTRY_DIR = ROOT / "registry"
SHARED_DIR = ROOT / "shared"
SCHEMAS_DIR = ROOT / "schemas"

# Filer som byggsteget lägger in i varje exporterad skill. De får refereras från
# SKILL.md utan att finnas i källträdet.
INJECTED_FILES = {
    "references/ai-verkstaden-principer.md": SHARED_DIR / "policies" / "ai-verkstaden-principer.md",
    "references/kallor.md": None,  # genereras från metadata.sources + sources/
    "LICENSE.txt": None,  # genereras från licensfilen
}

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)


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
def taxonomy() -> dict:
    return load_yaml(REGISTRY_DIR / "taxonomy.yaml")


@lru_cache(maxsize=1)
def collections() -> dict:
    p = REGISTRY_DIR / "collections.yaml"
    return load_yaml(p) if p.exists() else {"collections": []}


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
    def internal(self) -> bool:
        return bool(self.meta.get("internal")) or self.category == "maintainers"

    def rel(self) -> str:
        try:
            return self.path.relative_to(ROOT).as_posix()
        except ValueError:
            return self.path.as_posix()

    def files(self) -> list[Path]:
        return sorted(p for p in self.path.rglob("*") if p.is_file() and not p.name.startswith("."))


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

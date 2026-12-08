"""Plattformsadaptrar. Genererar distributionsformat från de normaliserade skillpaketen.

Formatbeslut bygger på docs/research/plattformar.md (verifierat 2026-12-08):

- Claude Code: .claude-plugin/marketplace.json i repo-roten med relativa källor till plugins/<namn>/,
  varje plugin har .claude-plugin/plugin.json och skills/<id>/.
- Codex: .agents/plugins/marketplace.json i repo-roten (policy + category). Plugin-mappen har
  plugin.json enligt Agent Plugins 1.0.0 (Codex läser bara 1.0.0) och .codex-plugin/plugin.json.
- Gemini CLI: varje plugin-mapp är också en Gemini-extension (gemini-extension.json + skills/).
  `gemini extensions install` saknar --path, därför byggs även release-arkiv per extension.
  Enskilda skills installeras med `gemini skills install <repo> --path plugins/<p>/skills`.
- Microsoft 365 Copilot: en zip per skill med SKILL.md i roten (ingen omslutande mapp), endast
  tillåtna filtyper, kontroll av storleksgränser.
- Generiskt: en zip per skill (med mapp) och en zip per verktygslåda.

Mappen plugins/ i repo-roten genereras och checkas in, eftersom Claude Code och Codex installerar
direkt från git. Den får aldrig redigeras för hand (kontrolleras i CI).
"""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

from . import core
from .build import deterministic_zip

E = html.escape
AGENT_PLUGINS_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
M365_ALLOWED = {".json", ".xml", ".yaml", ".yml", ".ini", ".config", ".utf8", ".docx", ".doc", ".docm", ".pdf", ".ppt", ".pptx",
                ".ppsm", ".xlsx", ".xls", ".xlsm", ".csv", ".tsv", ".txt", ".rtf", ".md", ".html", ".htm", ".png", ".jpg", ".jpeg",
                ".gif", ".bmp", ".log", ".py", ".js", ".mjs", ".cjs", ".ts", ".mts", ".sh", ".bash"}
M365_MAX_SKILL_CHARS = 20_000
M365_MAX_COMPANION_FILES = 20
M365_MAX_TOTAL = 10 * 1024 * 1024
M365_MAX_DEPTH = 3
CODEX_CATEGORY = "Productivity"


def project() -> dict:
    return core.load_yaml(core.REGISTRY_DIR / "project.yaml")


def plugin_defs(skills: list[core.Skill]) -> list[dict]:
    """En plugin per kategori och en per verktygslåda."""
    tax = core.taxonomy()
    ids = {s.id for s in skills}
    defs = []
    for cat in tax["categories"]:
        members = sorted(s.id for s in skills if s.meta["category"] == cat["id"])
        if not members:
            continue
        defs.append({
            "name": cat["id"] if not cat.get("internal") else "aiv-forvaltning",
            "display": f"AI-verkstaden: {cat['sv']}",
            "description": cat["description_sv"],
            "skills": members, "kind": "category", "internal": bool(cat.get("internal")),
            "keywords": ["offentlig-sektor", "kommun", "region", "myndighet", cat["id"]],
        })
    for col in core.collections()["collections"]:
        members = [s for s in col["skills"] if s in ids]
        if not members:
            continue
        defs.append({
            "name": col["id"], "display": f"AI-verkstaden: {col['sv']}", "description": col["description_sv"],
            "skills": members, "kind": "collection", "internal": False,
            "keywords": ["offentlig-sektor", "verktygslada"] + col.get("audiences", []),
        })
    return defs


def write_json(path: Path, data):
    core.dump_json(data, path)


def build_plugin_dir(d: dict, pkg_root: Path, dest: Path, version: str, proj: dict):
    if dest.exists():
        shutil.rmtree(dest)
    (dest / "skills").mkdir(parents=True)
    for sid in d["skills"]:
        shutil.copytree(pkg_root / sid, dest / "skills" / sid)
    author = {"name": proj["display_name"]}
    repo_url = f"https://github.com/{proj['github_repo']}"
    # Agent Plugins 1.0.0 (Codex, GitHub Copilot). Stängt schema – endast tillåtna fält.
    write_json(dest / "plugin.json", {
        "$schema": AGENT_PLUGINS_SCHEMA, "name": d["name"], "version": version, "description": d["description"],
        "author": author, "homepage": repo_url, "repository": repo_url, "license": "CC-BY-4.0", "keywords": d["keywords"],
    })
    # Claude Code. Versionen följer marketplace-releasen; användare uppdateras när den höjs.
    write_json(dest / ".claude-plugin" / "plugin.json", {
        "name": d["name"], "version": version, "displayName": d["display"], "description": d["description"], "author": author,
        "homepage": repo_url, "repository": repo_url, "license": "CC-BY-4.0", "keywords": d["keywords"],
    })
    # Codex-specifikt manifest (används om rot-manifestet inte kan läsas).
    write_json(dest / ".codex-plugin" / "plugin.json", {
        "name": d["name"], "version": version, "description": d["description"], "author": author, "license": "CC-BY-4.0",
        "skills": "./skills/",
        "interface": {"displayName": d["display"], "shortDescription": d["description"][:200], "developerName": proj["display_name"], "category": CODEX_CATEGORY},
    })
    # Gemini CLI-extension
    write_json(dest / "gemini-extension.json", {"name": d["name"], "version": version, "description": d["description"]})
    lines = [f"# {d['display']}", "", d["description"], "", "Genererad av AI-verkstadens byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.", "", "## Skills", ""]
    for sid in d["skills"]:
        fm, _ = core.parse_skill_md(pkg_root / sid / "SKILL.md")
        lines.append(f"- `{sid}` – {fm['description'][:160].rstrip()}…")
    lines += ["", "## Installation", "", "Claude Code:", "", "```", f"/plugin install {d['name']} --marketplace {proj['github_repo']}", "```", "",
              "Codex:", "", "```", f"codex plugin marketplace add {proj['github_repo']}", f"codex plugin add {d['name']}@{proj['name']}", "```", "",
              "Gemini CLI:", "", "```", f"gemini skills install https://github.com/{proj['github_repo']}.git --path plugins/{d['name']}/skills", "```", "",
              "Övriga plattformar och detaljer: `docs/installation.md`.", ""]
    (dest / "README.md").write_text("\n".join(lines), encoding="utf-8")


def m365_check(pkg: Path) -> list[str]:
    problems = []
    skill_md = (pkg / "SKILL.md").read_text(encoding="utf-8")
    if len(skill_md) > M365_MAX_SKILL_CHARS:
        problems.append(f"SKILL.md är {len(skill_md)} tecken (> {M365_MAX_SKILL_CHARS})")
    files = [p for p in pkg.rglob("*") if p.is_file()]
    companions = [p for p in files if p.name != "SKILL.md"]
    if len(companions) > M365_MAX_COMPANION_FILES:
        problems.append(f"{len(companions)} kompletterande filer (> {M365_MAX_COMPANION_FILES}, gräns för Copilot Cowork)")
    if sum(p.stat().st_size for p in files) > M365_MAX_TOTAL:
        problems.append("totalstorlek över 10 MB")
    for p in files:
        rel = p.relative_to(pkg)
        if len(rel.parts) > M365_MAX_DEPTH:
            problems.append(f"{rel} ligger djupare än {M365_MAX_DEPTH} nivåer")
        if p.suffix.lower() not in M365_ALLOWED:
            problems.append(f"{rel}: filtypen {p.suffix} tillåts inte")
        if p.read_bytes()[:3] == b"\xef\xbb\xbf":
            problems.append(f"{rel}: UTF-8 med BOM")
    return problems


def export_all(skills: list[core.Skill], records: list[dict], pkg_root: Path, out: Path, channel: str):
    proj = project()
    version = proj["version"]
    defs = plugin_defs(skills)
    rec_by_id = {r["id"]: r for r in records}

    # 1. Plugin-mappar. Stabil kanal skrivs till plugins/ i repo-roten (installeras från git).
    plugins_root = core.ROOT / "plugins" if channel == "stable" else out / "plugins"
    if plugins_root.exists():
        shutil.rmtree(plugins_root)
    for d in defs:
        build_plugin_dir(d, pkg_root, plugins_root / d["name"], version, proj)
    rel_root = plugins_root.relative_to(core.ROOT).as_posix() if channel == "stable" else None

    # 2. Marketplace-manifest (endast stabil kanal i repo-roten).
    if channel == "stable":
        claude_mkt = {
            "$schema": "https://json.schemastore.org/claude-code-marketplace.json",
            "name": proj["name"],
            "description": "AI-verkstaden – kvalitetssäkrade metodskills för svensk offentlig sektor.",
            "owner": {"name": proj["owner_name"]},
            "metadata": {"version": version, "description": "Kvalitetssäkrade metodskills för svensk offentlig sektor."},
            "plugins": [{
                "name": d["name"], "source": f"./{rel_root}/{d['name']}", "description": d["description"],
                "category": "internal" if d["internal"] else ("collection" if d["kind"] == "collection" else "public-sector"),
                "tags": d["keywords"],
            } for d in defs],
        }
        write_json(core.ROOT / ".claude-plugin" / "marketplace.json", claude_mkt)
        write_json(core.ROOT / ".agents" / "plugins" / "marketplace.json", {
            "name": proj["name"],
            "interface": {"displayName": proj["display_name"]},
            "plugins": [{
                "name": d["name"], "source": {"source": "local", "path": f"./{rel_root}/{d['name']}"},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": CODEX_CATEGORY,
            } for d in defs],
        })

    # 3. Release-paket
    pk = out / "packages"
    for d in defs:
        deterministic_zip(plugins_root / d["name"], pk / "gemini" / f"{d['name']}-{version}.zip")
        if d["kind"] == "collection":
            deterministic_zip(plugins_root / d["name"] / "skills", pk / "collections" / f"{d['name']}.zip")
    m365_report = {}
    for s in skills:
        pkg = pkg_root / s.id
        deterministic_zip(pkg, pk / "m365" / f"{s.id}-{s.meta['version']}.zip", prefix=None)
        m365_report[s.id] = m365_check(pkg)
    write_json(out / "registry" / "export-report.json", {
        "plugins": [{k: d[k] for k in ("name", "kind", "skills", "internal")} for d in defs],
        "m365_constraints": {k: v for k, v in sorted(m365_report.items())},
    })
    bad = {k: v for k, v in m365_report.items() if v}
    for k, v in bad.items():
        print(f"M365-VARNING {k}: {'; '.join(v)}")
    print(f"Exporterade {len(defs)} plugins, {len(skills)} M365-paket ({len(bad)} med varningar)")


# ---------------------------------------------------------------- installationsinstruktioner (webb)

def install_html(r: dict) -> str:
    proj = project()
    repo = proj["github_repo"]
    sid = r["id"]
    cat_plugin = "aiv-forvaltning" if r["internal"] else r["category"]
    ver = r["version"]
    tabs = [
        ("claude", "Claude Code", f"""<p>Lägg till marketplace en gång och installera sedan kategorin som innehåller skillen:</p>
<pre><code>/plugin marketplace add {E(repo)}
/plugin install {E(cat_plugin)}@{E(proj['name'])}</code></pre>
<p>Eller i terminalen: <code>claude plugin install {E(cat_plugin)}@{E(proj['name'])}</code>. Skillen används automatiskt när din fråga passar, eller anropas med <code>/{E(cat_plugin)}:{E(sid)}</code>.</p>"""),
        ("codex", "Codex", f"""<pre><code>codex plugin marketplace add {E(repo)}
codex plugin add {E(cat_plugin)}@{E(proj['name'])}</code></pre>
<p>Endast denna skill (i en Codex-session):</p>
<pre><code>$skill-installer install https://github.com/{E(repo)}/tree/{E(proj['default_branch'])}/plugins/{E(cat_plugin)}/skills/{E(sid)}</code></pre>"""),
        ("gemini", "Gemini CLI", f"""<pre><code>gemini skills install https://github.com/{E(repo)}.git --path plugins/{E(cat_plugin)}/skills</code></pre>
<p>Installerar alla skills i kategorin. Lägg till <code>--scope workspace</code> för att installera i aktuellt projekt. Gemini frågar om samtycke när skillen aktiveras.</p>"""),
        ("m365", "Microsoft 365 Copilot", f"""<ol><li>Ladda ner <a href="../../packages/m365/{E(sid)}-{E(ver)}.zip">{E(sid)}-{E(ver)}.zip</a> (SKILL.md ligger i roten).</li>
<li>I Copilot Chat: <strong>Agenter → Fler agenter → Lägg till → Ladda upp skill</strong> och välj zip-filen. Kräver Microsoft 365 Copilot-licens.</li>
<li>Dela med kollegor: skapa en agent i Agent Builder och ladda upp samma zip under <strong>Konfigurera → Skills</strong>.</li></ol>
<p>Se <a href="../../plattformar/m365-copilot/index.html">guiden för Microsoft 365 Copilot</a> för licenskrav och begränsningar.</p>"""),
    ]
    btns = "".join(
        f'<button role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{E(label)}</button>'
        for i, (k, label, _) in enumerate(tabs))
    panels = "".join(f'<div role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}>{body}</div>' for i, (k, _, body) in enumerate(tabs))
    note = "<p><small>Status per plattform visas i faktarutan. ”Paketerad” betyder att paketet följer plattformens dokumenterade format men inte har provats i plattformen.</small></p>"
    return f'<div class="tabs"><div role="tablist" aria-label="Plattform">{btns}</div>{panels}</div>{note}'

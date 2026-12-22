# SPDX-License-Identifier: Apache-2.0
"""Plattformsadaptrar. Genererar distributionsformat från de normaliserade skillpaketen.

Formatbeslut bygger på docs/research/plattformar.md (verifierat 2026-12-08):

- Claude Code: .claude-plugin/marketplace.json i repo-roten med relativa källor till plugins/<namn>/,
  varje plugin har .claude-plugin/plugin.json och skills/<id>/.
- Codex: .agents/plugins/marketplace.json i repo-roten (policy + category). Plugin-mappen har
  plugin.json enligt Agent Plugins 1.0.0 (Codex läser bara 1.0.0) och .codex-plugin/plugin.json.
- Antigravity CLI: läser samma plugin.json (Agent Plugins 1.0.0) och skills/<id>/. Installeras med
  `agy plugin install https://github.com/<repo>/tree/<gren>/plugins/<namn>`. Repots marketplace-filer läses inte.
  Delar plattforms-id `gemini-cli` i metadata, eftersom innehållet är detsamma (docs/plattformar.md).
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

import hashlib
import html
import json
import shutil
from pathlib import Path

from . import core
from .build import build_date, deterministic_zip, skill_date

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
        en = cat["id"] == "method-library"   # internationellt bibliotek med engelska instruktioner (ADR-0009)
        defs.append({
            "name": cat["id"] if not cat.get("internal") else "skillverket-forvaltning",
            "display": f"Skillverket: {cat['en'] if en else cat['sv']}",
            "description": cat["description_en"] if en else cat["description_sv"],
            "skills": members, "kind": "category", "internal": bool(cat.get("internal")),
            "keywords": ["method-library", "critical-thinking", "public-sector"] if en else ["offentlig-sektor", "kommun", "region", "myndighet", cat["id"]],
        })
    for col in core.collections()["collections"]:
        members = [s for s in col["skills"] if s in ids]
        if not members:
            continue
        if col.get("kind") == "method-area":
            defs.append({
                "name": col["id"], "display": f"Skillverket Method Library: {col['en'].split(': ', 1)[-1]}", "description": col["description_en"],
                "skills": members, "kind": "collection", "internal": False,
                "keywords": ["method-library", "toolbox", col["area"]],
            })
            continue
        defs.append({
            "name": col["id"], "display": f"Skillverket: {col['sv']}", "description": col["description_sv"],
            "skills": members, "kind": "collection", "internal": False,
            "keywords": ["offentlig-sektor", "verktygslada"] + col.get("audiences", []),
        })
    return defs


SKILL_PLUGINS_DIR = "skill-plugins"


def content_hash(folder: Path) -> str:
    """Kort kontrollsumma över en mapps filer (sökväg och innehåll), oberoende av filsystemets ordning."""
    h = hashlib.sha256()
    for p in sorted(folder.rglob("*"), key=lambda x: x.relative_to(folder).as_posix()):
        if p.is_file():
            h.update(p.relative_to(folder).as_posix().encode("utf-8") + b"\0")
            h.update(p.read_bytes() + b"\0")
    return h.hexdigest()[:8]


def skill_plugin_defs(defs: list[dict], skills: list[core.Skill], pkg_root: Path | None = None) -> list[dict]:
    """En plugin per publik skill, så att en enskild skill kan installeras från marketplace (ADR-0011).

    Versionen är skillens version följd av en kontrollsumma över den byggda skillmappen, till exempel
    `1.2.0+3f2a9c1b`. Skillmappen innehåller kopior av gemensamma filer (principerna, delade skript) som
    kan ändras utan att skillens version höjs; kontrollsumman gör att Claude Code och Codex ändå ser en
    ny version. Utan pkg_root blir versionen skillens egen.
    """
    by_id = {s.id: s for s in skills}
    taken = {d["name"] for d in defs}
    out = []
    for d in defs:
        if d["kind"] != "category" or d["internal"]:
            continue
        lang = "en" if d["name"] == "method-library" else "sv"
        for sid in d["skills"]:
            if sid in taken:
                raise ValueError(f"Skillen {sid} har samma namn som en kategori eller verktygslåda; plugin-namn måste vara unika")
            meta = by_id[sid].meta
            out.append({
                "name": sid, "display": f"Skillverket: {meta['name'][lang]}", "description": meta["summary"][lang],
                "skills": [sid], "kind": "skill", "internal": False,
                "version": f"{meta['version']}+{content_hash(pkg_root / sid)}" if pkg_root else meta["version"],
                "keywords": [d["name"], "enskild-skill"],
            })
    return sorted(out, key=lambda x: x["name"])


def write_json(path: Path, data):
    core.dump_json(data, path)


def build_plugin_dir(d: dict, pkg_root: Path, dest: Path, version: str, proj: dict):
    if dest.exists():
        shutil.rmtree(dest)
    (dest / "skills").mkdir(parents=True)
    repo_path = f"{SKILL_PLUGINS_DIR if d['kind'] == 'skill' else 'plugins'}/{d['name']}"
    for sid in d["skills"]:
        shutil.copytree(pkg_root / sid, dest / "skills" / sid)
    author = {"name": proj["display_name"]}
    repo_url = f"https://github.com/{proj['github_repo']}"
    # Agent Plugins 1.0.0 (Codex, GitHub Copilot). Stängt schema – endast tillåtna fält.
    write_json(dest / "plugin.json", {
        "$schema": AGENT_PLUGINS_SCHEMA, "name": d["name"], "version": version, "description": d["description"],
        "author": author, "homepage": repo_url, "repository": repo_url, "license": "CC-BY-4.0 AND Apache-2.0", "keywords": d["keywords"],
    })
    # Claude Code. Versionen följer marketplace-releasen (enskilda skills: skillens version och innehållets kontrollsumma); användare uppdateras när den ändras.
    write_json(dest / ".claude-plugin" / "plugin.json", {
        "name": d["name"], "version": version, "displayName": d["display"], "description": d["description"], "author": author,
        "homepage": repo_url, "repository": repo_url, "license": "CC-BY-4.0 AND Apache-2.0", "keywords": d["keywords"],
    })
    # Codex-specifikt manifest (används om rot-manifestet inte kan läsas).
    write_json(dest / ".codex-plugin" / "plugin.json", {
        "name": d["name"], "version": version, "description": d["description"], "author": author, "license": "CC-BY-4.0 AND Apache-2.0",
        "skills": "./skills/",
        "interface": {"displayName": d["display"], "shortDescription": d["description"][:200], "developerName": proj["display_name"], "category": CODEX_CATEGORY},
    })
    # Gemini CLI-extension
    write_json(dest / "gemini-extension.json", {"name": d["name"], "version": version, "description": d["description"]})
    lines = [f"# {d['display']}", "", d["description"], "", "Genererad av Skillverkets byggsystem. Redigera inte för hand – ändra i `skills/` i repo-roten.", "", "## Skills", ""]
    for sid in d["skills"]:
        fm, _ = core.parse_skill_md(pkg_root / sid / "SKILL.md")
        lines.append(f"- `{sid}` – {fm['description'][:160].rstrip()}…")
    lines += ["", "## Installation", "", "Claude Code:", "", "```", f"/plugin install {d['name']} --marketplace {proj['github_repo']}", "```", "",
              "Codex:", "", "```", f"codex plugin marketplace add {proj['github_repo']}", f"codex plugin add {d['name']}@{proj['name']}", "```", "",
              "Antigravity CLI:", "", "```", f"agy plugin install https://github.com/{proj['github_repo']}/tree/{proj['default_branch']}/{repo_path}", "```", "",
              "Gemini CLI (företagslicens eller betald API-nyckel):", "", "```", f"gemini skills install https://github.com/{proj['github_repo']}.git --path {repo_path}/skills", "```", "",
              "Övriga plattformar och detaljer: `docs/installation.md`.", ""]
    (dest / "README.md").write_text("\n".join(lines), encoding="utf-8")


# ---------------------------------------------------------------- Microsoft 365: ikoner, manifest och paket

def _png(width: int, height: int, pixel) -> bytes:
    """Minimal deterministisk PNG-kodare (RGBA). pixel(x, y) -> (r, g, b, a)."""
    import struct
    import zlib
    raw = b"".join(b"\x00" + bytes(c for x in range(width) for c in pixel(x, y)) for y in range(height))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def _glyph(x: float, y: float) -> bool:
    """Enkel symbol: tre staplar av olika höjd (verkstad/analys) i enhetskvadraten."""
    bars = [(0.22, 0.36, 0.55), (0.42, 0.56, 0.35), (0.62, 0.76, 0.20)]
    return any(x0 <= x <= x1 and top <= y <= 0.78 for x0, x1, top in bars)


def icon_color(accent: str) -> bytes:
    r, g, b = (int(accent.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    return _png(192, 192, lambda x, y: (255, 255, 255, 255) if _glyph(x / 192, y / 192) else (r, g, b, 255))


def icon_outline() -> bytes:
    """32×32, vit symbol på transparent bakgrund (krav för outline-ikonen)."""
    return _png(32, 32, lambda x, y: (255, 255, 255, 255) if _glyph((x + 0.5) / 32, (y + 0.5) / 32) else (255, 255, 255, 0))


def _uuid(name: str) -> str:
    import uuid
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://github.com/{project()['github_repo']}/m365/{name}"))


def m365_bundles(defs: list[dict], m365_ids: set[str], records: dict) -> list[dict]:
    """Paket för M365: en per verktygslåda och kategori (endast publika), plus Office-paketet.
    Agent Builder och deklarativa agenter tar högst 8 skills – större paket delas i delar."""
    cfg = project()["m365_app"]
    limit = cfg["max_skills_per_agent"]
    out = []
    for d in defs:
        if d["internal"]:
            continue
        members = [s for s in d["skills"] if s in m365_ids]
        if members:
            out.append({"id": d["name"], "display": d["display"], "description": d["description"], "skills": members, "kind": d["kind"]})
    office = sorted(sid for sid in m365_ids if not records[sid]["internal"] and any(
        (records[sid]["environments"].get(e) or {}).get("mode", "ej-stodd") != "ej-stodd" for e in ("m365-powerpoint", "m365-excel", "m365-word")))
    if office:
        out.append({"id": "office-paketet", "display": "Skillverket: Office-paketet", "kind": "office",
                    "description": "Skills som kan användas i Copilot i PowerPoint, Excel och Word.", "skills": office})
    for b in out:
        sk = b["skills"]
        b["parts"] = [sk[i:i + limit] for i in range(0, len(sk), limit)]
    return out


def _short(text: str, n: int) -> str:
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def agent_instructions(display: str, skills: list[str], records: dict) -> str:
    lines = [f"Du är {display}, en assistent för medarbetare i svensk offentlig sektor.",
             "Använd skillsen nedan när frågan passar och följ deras instruktioner, särskilt om källor, osäkerhet, "
             "personuppgifter och mänsklig granskning. Hitta aldrig på siffror, källor eller geografiska uppgifter. "
             "Säg tydligt när något behöver kontrolleras av en människa.", "", "Skills:"]
    for sid in skills:
        lines.append(f"- {sid}: {_short(records[sid]['summary']['sv'], 220)}")
    lines += ["", "Svara på svenska om användaren inte skriver på ett annat språk."]
    text = "\n".join(lines)
    return _short(text, 7900)  # deklarativa agenter: högst 8 000 tecken


def _manifest(name: str, short: str, full: str, desc_short: str, desc_full: str, version: str, extra: dict) -> dict:
    cfg = project()["m365_app"]
    mv = cfg["manifest_version"]
    return {
        "$schema": f"https://developer.microsoft.com/json-schemas/teams/v{mv}/MicrosoftTeams.schema.json",
        "manifestVersion": mv, "version": version, "id": _uuid(name),
        "developer": {"name": cfg["developer_name"], "websiteUrl": cfg["website_url"], "privacyUrl": cfg["privacy_url"],
                      "termsOfUseUrl": cfg["terms_url"]},
        "name": {"short": _short(short, 30), "full": _short(full, 100)},
        "description": {"short": _short(desc_short, 80), "full": _short(desc_full, 4000)},
        "icons": {"color": "color.png", "outline": "outline.png"}, "accentColor": cfg["accent_color"], **extra,
    }


def _write_icons(d: Path):
    (d / "color.png").write_bytes(icon_color(project()["m365_app"]["accent_color"]))
    (d / "outline.png").write_bytes(icon_outline())


def build_m365_packages(bundles: list[dict], m365_root: Path, records: dict, pk: Path, work: Path, version: str) -> list[dict]:
    from .build import deterministic_zip
    cfg = project()["m365_app"]
    index = []
    for b in bundles:
        multi = len(b["parts"]) > 1
        for i, part in enumerate(b["parts"], 1):
            pid = f"{b['id']}-del{i}" if multi else b["id"]
            disp = f"{b['display']} ({i}/{len(b['parts'])})" if multi else b["display"]
            disp_short = disp.replace("Skillverket: ", "")
            # 1. Agent Builder: zip med en skill-zip per skill + instruktioner
            ab = work / "agent-builder" / pid
            ab.mkdir(parents=True)
            for sid in part:
                deterministic_zip(m365_root / sid, ab / f"{sid}.zip", prefix=None, date=records.get(sid, {}).get("updated"))
            instr = agent_instructions(disp_short, part, records)
            (ab / "agent-instruktioner.txt").write_text(instr + "\n", encoding="utf-8")
            (ab / "LASMIG.md").write_text("\n".join([
                f"# {disp} – paket för Agent Builder", "",
                "1. Öppna Microsoft 365 Copilot och välj **Skapa agent** (Agent Builder).",
                f"2. Ge agenten ett namn, till exempel ”{disp_short}”, och klistra in texten i `agent-instruktioner.txt` som instruktioner.",
                f"3. Under **Konfigurera → Skills**: ladda upp zip-filerna i mappen ({len(part)} st, högst {cfg['max_skills_per_agent']} per agent).",
                "4. Prova agenten och dela den med kollegor.", "",
                "Skills:", *[f"- `{sid}` – {records[sid]['name']['sv']} ({records[sid]['version']})" for sid in part], "",
                "Paketet följer Microsofts dokumenterade format men har inte provats i en Microsoft 365-miljö av Skillverket.", ""]),
                encoding="utf-8")
            deterministic_zip(ab, pk / "m365-agent-builder" / f"{pid}-agent-builder.zip", prefix=None)
            # 2. Deklarativ agent (app-paket)
            da = work / "agent" / pid
            (da / "skills").mkdir(parents=True)
            for sid in part:
                shutil.copytree(m365_root / sid, da / "skills" / sid)
            _write_icons(da)
            agent_id = pid.replace("-", "")[:60]
            write_json(da / "declarativeAgent.json", {
                "$schema": f"https://developer.microsoft.com/json-schemas/copilot/declarative-agent/{cfg['declarative_agent_version']}/schema.json",
                "version": cfg["declarative_agent_version"], "name": _short(disp_short, 100),
                "description": _short(b["description"], 1000), "instructions": instr,
                "capabilities": [{"name": "CodeInterpreter"}],
                "agent_skills": [{"folder": f"./skills/{sid}"} for sid in part],
            })
            write_json(da / "manifest.json", _manifest(
                f"agent/{pid}", disp_short, f"Skillverket – {disp_short}", _short(b["description"], 80), b["description"], version,
                {"copilotAgents": {"declarativeAgents": [{"id": agent_id, "file": "declarativeAgent.json"}]}}))
            deterministic_zip(da, pk / "m365-app" / f"{pid}-agent.zip", prefix=None)
            index.append({"id": pid, "bundle": b["id"], "kind": b["kind"], "skills": part,
                          "agent_builder": f"packages/m365-agent-builder/{pid}-agent-builder.zip", "declarative_agent": f"packages/m365-app/{pid}-agent.zip"})
        # 3. Plugin-app-paket (Cowork, Chat-plugins och organisationsdistribution till PowerPoint/Excel) – hela paketet.
        # Manifestschemat tillåter högst max_skills_per_plugin skills; större samlingar (t.ex. hela Metodbiblioteket)
        # får inget plugin-app-paket – deras områden har egna, mindre paket.
        if len(b["skills"]) > project()["m365_app"].get("max_skills_per_plugin", 20):
            if not any(it["bundle"] == b["id"] for it in index):
                index.append({"id": b["id"], "bundle": b["id"], "kind": b["kind"], "skills": b["skills"]})
            continue
        pl = work / "plugin" / b["id"]
        (pl / "skills").mkdir(parents=True)
        for sid in b["skills"]:
            shutil.copytree(m365_root / sid, pl / "skills" / sid)
        _write_icons(pl)
        dshort = b["display"].replace("Skillverket: ", "")
        write_json(pl / "manifest.json", _manifest(
            f"plugin/{b['id']}", dshort, f"Skillverket – {dshort}", _short(b["description"], 80), b["description"], version,
            {"agentSkills": [{"folder": f"./skills/{sid}"} for sid in b["skills"]]}))
        deterministic_zip(pl, pk / "m365-plugin" / f"{b['id']}-plugin.zip", prefix=None)
        for it in index:
            if it["bundle"] == b["id"]:
                it["plugin"] = f"packages/m365-plugin/{b['id']}-plugin.zip"
        if not any(it["bundle"] == b["id"] for it in index):
            index.append({"id": b["id"], "bundle": b["id"], "kind": b["kind"], "skills": b["skills"], "plugin": f"packages/m365-plugin/{b['id']}-plugin.zip"})
    return index


def export_all(skills: list[core.Skill], records: list[dict], roots: dict, out: Path, channel: str):
    from . import profiles
    proj = project()
    version = proj["version"]
    rec_by_id = {r["id"]: r for r in records}
    cli_skills = [s for s in skills if "cli" in (s.supported_groups() or ["cli"])]
    m365_skills = [s for s in skills if "m365" in s.supported_groups()]
    defs = plugin_defs(cli_skills)

    # 1. Plugin-mappar (CLI-utgåvan). Stabil kanal skrivs till plugins/ i repo-roten (installeras från git).
    plugins_root = core.ROOT / "plugins" if channel == "stable" else out / "plugins"
    if plugins_root.exists():
        shutil.rmtree(plugins_root)
    for d in defs:
        build_plugin_dir(d, roots["cli"], plugins_root / d["name"], version, proj)
    rel_root = plugins_root.relative_to(core.ROOT).as_posix() if channel == "stable" else None
    skill_defs = skill_plugin_defs(defs, cli_skills, roots["cli"])
    skills_root = core.ROOT / SKILL_PLUGINS_DIR if channel == "stable" else out / SKILL_PLUGINS_DIR
    if skills_root.exists():
        shutil.rmtree(skills_root)
    for d in skill_defs:
        build_plugin_dir(d, roots["cli"], skills_root / d["name"], d["version"], proj)

    # 2. Marketplace-manifest (endast stabil kanal i repo-roten).
    if channel == "stable":
        claude_mkt = {
            "$schema": "https://json.schemastore.org/claude-code-marketplace.json",
            "name": proj["name"],
            "description": proj["description"]["sv"],
            "owner": {"name": proj["owner_name"]},
            "metadata": {"version": version, "description": proj["description"]["sv"]},
            "plugins": [{
                "name": d["name"], "source": f"./{rel_root}/{d['name']}", "description": d["description"],
                "category": "internal" if d["internal"] else ("collection" if d["kind"] == "collection" else "public-sector"),
                "tags": d["keywords"],
            } for d in defs] + [{
                "name": d["name"], "source": f"./{SKILL_PLUGINS_DIR}/{d['name']}", "description": d["description"],
                "version": d["version"], "category": "skill", "tags": d["keywords"],
            } for d in skill_defs],
        }
        write_json(core.ROOT / ".claude-plugin" / "marketplace.json", claude_mkt)
        write_json(core.ROOT / ".agents" / "plugins" / "marketplace.json", {
            "name": proj["name"],
            "interface": {"displayName": proj["display_name"]},
            "plugins": [{
                "name": d["name"], "source": {"source": "local", "path": f"./{rel_root}/{d['name']}"},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": CODEX_CATEGORY,
            } for d in defs] + [{
                "name": d["name"], "source": {"source": "local", "path": f"./{SKILL_PLUGINS_DIR}/{d['name']}"},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": CODEX_CATEGORY,
            } for d in skill_defs],
        })

    # 3. Release-paket: Gemini och samlingar (CLI), personliga M365-zippar och organisationspaket.
    pk = out / "packages"
    for d in defs:
        deterministic_zip(plugins_root / d["name"], pk / "gemini" / f"{d['name']}-{version}.zip")
        if d["kind"] == "collection":
            deterministic_zip(plugins_root / d["name"] / "skills", pk / "collections" / f"{d['name']}.zip")
    m365_report = {}
    for s in m365_skills:
        pkg = roots["m365"] / s.id
        deterministic_zip(pkg, pk / "m365" / f"{s.id}-{s.meta['version']}.zip", prefix=None, date=skill_date(s.meta))
        files = {p.relative_to(pkg).as_posix(): p.stat().st_size for p in pkg.rglob("*") if p.is_file()}
        problems = profiles.check_package("m365", files, (pkg / "SKILL.md").read_text(encoding="utf-8"))
        if any((pkg / r).read_bytes()[:3] == b"\xef\xbb\xbf" for r in files):
            problems.append("fil med UTF-8 BOM")
        _, excluded = profiles.package_files(s, "m365")
        m365_report[s.id] = {"problems": problems, "excluded": excluded}
    work = out / "_m365_work"
    m365_ids = {s.id for s in m365_skills if not m365_report[s.id]["problems"]}
    bundles = m365_bundles(plugin_defs(m365_skills), m365_ids, rec_by_id)
    index = build_m365_packages(bundles, roots["m365"], rec_by_id, pk, work, version)
    shutil.rmtree(work)
    write_json(out / "registry" / "m365-packages.json", {"generated": build_date(), "version": version, "packages": index})
    write_json(out / "registry" / "export-report.json", {
        "plugins": [{k: d[k] for k in ("name", "kind", "skills", "internal")} for d in defs],
        "m365": {k: v for k, v in sorted(m365_report.items())},
    })
    bad = {k: v["problems"] for k, v in m365_report.items() if v["problems"]}
    for k, v in bad.items():
        print(f"M365-VARNING {k}: {'; '.join(v)}")
    print(f"Exporterade {len(defs)} plugins, {len(m365_skills)} M365-skills ({len(bad)} med varningar), "
          f"{len(index)} M365-organisationspaket")
    return bad


# ---------------------------------------------------------------- installationsinstruktioner (webb)

def install_html(r: dict) -> str:
    proj = project()
    repo = proj["github_repo"]
    sid = r["id"]
    cat_plugin = "skillverket-forvaltning" if r["internal"] else r["category"]
    ver = r["version"]
    # Publika skills har en egen plugin (ADR-0011) och visas först; kategorin är alternativet. Förvaltningsskills har bara kategorin.
    single = not r["internal"]
    mkt = E(proj["name"])
    gh_tree = f"https://github.com/{E(repo)}/tree/{E(proj['default_branch'])}"
    target = E(sid if single else cat_plugin)
    agy_path = f"{SKILL_PLUGINS_DIR}/{E(sid)}" if single else f"plugins/{E(cat_plugin)}"

    def whole_category(cmd: str) -> str:
        return f"<p>Hela kategorin i stället: <code>{cmd}</code>. Välj det ena, annars får du skillen två gånger.</p>" if single else ""
    tabs = [
        ("claude", "Claude Code", f"""<p>Lägg till marketplace en gång och installera sedan {"skillen" if single else "kategorin som innehåller skillen"}:</p>
<pre><code>/plugin marketplace add {E(repo)}
/plugin install {target}@{mkt}</code></pre>
<p>Eller i terminalen: <code>claude plugin install {target}@{mkt}</code>. Skillen används automatiskt när din fråga passar, eller anropas med <code>/{target}:{E(sid)}</code>.</p>
{whole_category(f"/plugin install {E(cat_plugin)}@{mkt}")}"""),
        ("codex", "Codex", f"""<pre><code>codex plugin marketplace add {E(repo)}
codex plugin add {target}@{mkt}</code></pre>
{whole_category(f"codex plugin add {E(cat_plugin)}@{mkt}")}
<p>Utan plugin, i en Codex-session:</p>
<pre><code>$skill-installer install {gh_tree}/plugins/{E(cat_plugin)}/skills/{E(sid)}</code></pre>"""),
        ("gemini", "Antigravity och Gemini CLI", f"""<p><strong>Antigravity CLI</strong></p>
<pre><code>agy plugin install {gh_tree}/{agy_path}</code></pre>
{whole_category(f"agy plugin install {gh_tree}/plugins/{E(cat_plugin)}")}
<p><strong>Gemini CLI</strong> (kräver företagslicens eller betald API-nyckel)</p>
<pre><code>gemini skills install https://github.com/{E(repo)}.git --path plugins/{E(cat_plugin)}/skills</code></pre>
<p>Installerar alla skills i kategorin. Lägg till <code>--scope workspace</code> för att installera i aktuellt projekt. Gemini frågar om samtycke när skillen aktiveras.</p>"""),
        ("m365", "Microsoft 365 Copilot", f"""<ol><li>Ladda ner <a href="../../packages/m365/{E(sid)}-{E(ver)}.zip">{E(sid)}-{E(ver)}.zip</a> (SKILL.md ligger i roten).</li>
<li>I Copilot Chat: <strong>Agenter → Fler agenter → Lägg till → Ladda upp skill</strong> och välj zip-filen. Kräver Microsoft 365 Copilot-licens.</li>
<li>Dela med kollegor: skapa en agent i Agent Builder och ladda upp samma zip under <strong>Konfigurera → Skills</strong>.</li></ol>
<p>Se <a href="../../plattformar/m365-copilot/index.html">guiden för Microsoft 365 Copilot</a> för licenskrav och begränsningar.</p>"""),
    ]
    # Flikar för plattformar som skillen stöds på. Plattformar utan eget recept (nya i taxonomin)
    # får en generisk flik med paketet, så att en ny plattform aldrig kräver ändrade sidmallar.
    from .core import taxonomy
    known = {"claude": "claude-code", "codex": "codex", "gemini": "gemini-cli", "m365": "m365-copilot"}
    tax_pl = taxonomy()["platforms"]
    sup = [p for p in tax_pl if r["platforms"].get(p, "ej-stodd") != "ej-stodd"]
    order = list(known)
    tabs = sorted((t for t in tabs if known[t[0]] in sup), key=lambda t: order.index(t[0]))
    for p in sup:
        if p not in known.values():
            zipname = Path(r["package"]["zip"]).name
            tabs.append(("x-" + "".join(c for c in p if c.isalnum()), tax_pl[p].get("sv", p),
                         f'<p>Ladda ner <a href="../../{E(r["package"]["zip"])}">{E(zipname)}</a> och installera den enligt plattformens anvisningar för Agent Skills '
                         f'(SKILL.md ligger i roten). Se <a href="../../plattformar/index.html">installationsguiderna</a>.</p>'))
    if not tabs:
        return "<p>Skillen är inte paketerad för någon plattform ännu.</p>"
    btns = "".join(
        f'<button role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{E(label)}</button>'
        for i, (k, label, _) in enumerate(tabs))
    panels = "".join(f'<div role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}>{body}</div>' for i, (k, _, body) in enumerate(tabs))
    note = "<p><small>Status per plattform visas i faktarutan. ”Paketerad” betyder att paketet följer plattformens dokumenterade format men inte har provats i plattformen.</small></p>"
    return f'<div class="tabs"><div role="tablist" aria-label="Plattform">{btns}</div>{panels}</div>{note}'

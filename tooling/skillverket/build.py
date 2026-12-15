# SPDX-License-Identifier: Apache-2.0
"""Bygger normaliserade skillpaket, maskinläsbara register, plattformsexporter och webbplats.

Allt genereras från skills/, sources/ och registry/*.yaml. Bygget är deterministiskt:
samma källträd ger byte-identiska paket (fasta tidsstämplar, sorterad ordning).
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from . import core
from .validate import Report, validate_skill, planned_ids

BUILD_DIR = core.ROOT / "build"
DIST_DIR = core.ROOT / "dist"
EXCLUDE_TOP = {"tests", "metadata.yaml", "README.md"}
STATUS_STABLE_MIN = "strukturellt-verifierad"
LICENSE_FILES = {"CC-BY-4.0": "CC-BY-4.0.txt", "Apache-2.0": "Apache-2.0.txt", "MIT": "MIT.txt"}


def build_date() -> str:
    """Datum för bygget: SOURCE_DATE_EPOCH, annars senaste commit, annars fast datum."""
    if os.environ.get("SOURCE_DATE_EPOCH"):
        import datetime as dt
        return dt.datetime.fromtimestamp(int(os.environ["SOURCE_DATE_EPOCH"]), dt.UTC).date().isoformat()
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs"], cwd=core.ROOT, capture_output=True, text=True, check=True)
        if out.stdout.strip():
            return out.stdout.strip()
    except Exception:  # noqa: BLE001
        pass
    return "1970-01-01"


# ---------------------------------------------------------------- urval

def select_skills(channel: str) -> tuple[list[core.Skill], dict[str, list[str]]]:
    """Väljer skills för en kanal. Stabil kanal: strukturellt verifierade utan valideringsfel."""
    skills = core.discover_skills()
    ids = {s.id for s in skills}
    planned = planned_ids()
    selected, problems = [], {}
    for s in skills:
        rep = Report()
        validate_skill(s, rep, ids, planned)
        st = s.meta.get("status", "kandidat")
        if st in {"avvecklad", "kandidat"}:
            continue
        if channel == "stable":
            if rep.errors:
                problems[s.id] = rep.errors
                continue
            if core.status_rank(st) < core.status_rank(STATUS_STABLE_MIN) and st != "behover-uppdateras":
                continue
        selected.append(s)
    return selected, problems


# ---------------------------------------------------------------- normaliserat paket

SOURCE_LABELS = {
    "sv": {
        "rattsligt-krav": "Rättsliga krav",
        "officiell-rekommendation": "Officiella rekommendationer och vägledningar",
        "forskningsbaserad-metodik": "Forskningsbaserad metodik",
        "etablerad-praxis": "Etablerad praxis",
        "skillverkets-rekommendation": "Skillverkets rekommendationer",
    },
    "en": {
        "rattsligt-krav": "Legal requirements",
        "officiell-rekommendation": "Official recommendations and guidance",
        "forskningsbaserad-metodik": "Research-based methodology",
        "etablerad-praxis": "Established practice",
        "skillverkets-rekommendation": "Skillverket's recommendations",
    },
}
SOURCE_TEXT = {
    "sv": {"title": "Källor för {name}",
           "intro": ["Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.",
                     "Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag."],
           "supports": "Stöder", "limitation": "Begränsning", "verification": "Verifieringsstatus: {v} – kontrollera uppgiften.", "valid": "Gäller version {v}"},
    "en": {"title": "Sources for {name}",
           "intro": ["Generated from Skillverket's source register. Sources are grouped by normative status so that research-based methodology can be told apart from established practice and Skillverket's own recommendations.",
                     "Cite a source only for what it is listed as supporting, and check the original before relying on it."],
           "supports": "Supports", "limitation": "Limitation", "verification": "Verification status: {v} – check the claim.", "valid": "Applies to version {v}"},
}


def render_sources_md(skill: core.Skill) -> str:
    srcs = core.sources()
    lang = "en" if skill.language == "en" else "sv"
    labels, tx = SOURCE_LABELS[lang], SOURCE_TEXT[lang]
    groups: dict[str, list[dict]] = {k: [] for k in labels}
    for sid in skill.meta.get("sources", []):
        if sid in srcs:
            groups.setdefault(srcs[sid].get("normative_status", "etablerad-praxis"), []).append(srcs[sid])
    lines = [f"# {tx['title'].format(name=skill.meta['name'][lang])}", "", *tx["intro"], ""]
    for key, label in labels.items():
        items = groups.get(key) or []
        if not items:
            continue
        lines += [f"## {label}", ""]
        for src in items:
            year = f" ({src['published']})" if src.get("published") else ""
            ver = f", {src['version']}" if src.get("version") else ""
            url = f" – {src['url']}" if src.get("url") else ""
            lines.append(f"- **{src['title']}**{ver}. {src['author_org']}{year}{url}")
            claims = src.get("supports_claims") or []
            for c in claims[:3]:
                lines.append(f"  - {tx['supports']}: {c}")
            if src.get("limitations"):
                lines.append(f"  - {tx['limitation']}: {src['limitations']}")
            if src.get("verification_status") != "verified":
                lines.append(f"  - {tx['verification'].format(v=src.get('verification_status'))}")
        lines.append("")
    # Versionsdatum i stället för byggdatum: filen checkas in under plugins/ och måste bli identisk
    # oavsett när eller från vilken commit (t.ex. en PR:s merge-commit) bygget körs.
    d = skill_date(skill.meta)
    lines.append(tx["valid"].format(v=skill.meta.get('version', '')) + (f" ({d})." if d else "."))
    return "\n".join(lines) + "\n"


def render_skill_md(skill: core.Skill, group: str | None) -> str:
    """SKILL.md för en utgåva: plattformsblock filtrerade och, för M365, Office-taggar i metadata (ADR-0008)."""
    from . import profiles
    raw = (skill.path / "SKILL.md").read_text(encoding="utf-8")
    m = core.FRONTMATTER_RE.match(raw)
    fm_text, body = m.group(1), m.group(2)
    if group == "m365":
        tag_map = profiles.group_profile("m365").get("office_tags") or {}
        envs = skill.meta.get("environments") or {}
        tags = [tag for env, tag in tag_map.items() if (envs.get(env) or {}).get("mode", "ej-stodd") != "ej-stodd"]
        if tags and "metadata:" in fm_text and "\n  tags:" not in fm_text:
            fm_text = fm_text.replace("metadata:\n", f"metadata:\n  tags: {', '.join(tags)}\n", 1)
    return f"---\n{fm_text}\n---\n{core.render_platform(body, group)}"


def normalized_package(skill: core.Skill, dest_root: Path, group: str = "cli") -> Path:
    """Skapar en Agent Skills-mapp för en plattformsgrupp: SKILL.md + resurser + injicerade filer."""
    from . import profiles
    dest = dest_root / skill.id
    if dest.exists():
        shutil.rmtree(dest)
    files, _excluded = profiles.package_files(skill, group)
    for rel, src in sorted(files.items()):
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if rel == "SKILL.md":
            out.write_text(render_skill_md(skill, group), encoding="utf-8")
        else:
            shutil.copyfile(src, out)
    refs = dest / "references"
    refs.mkdir(parents=True, exist_ok=True)
    en = skill.language == "en"
    principles = "skillverket-principles.md" if en else "skillverket-principer.md"
    shutil.copyfile(core.SHARED_DIR / "policies" / principles, refs / principles)
    (refs / ("sources.md" if en else "kallor.md")).write_text(render_sources_md(skill), encoding="utf-8")
    lic = skill.meta.get("license", "CC-BY-4.0")
    lic_file = core.ROOT / "LICENSES" / LICENSE_FILES.get(lic, "CC-BY-4.0.txt")
    has_code = any(f.suffix in {".py", ".js", ".mjs"} for f in dest.rglob("*") if f.is_file())
    notice = license_notice_en(skill, lic, has_code) if en else (
        f"{skill.meta['name']['sv']} ({skill.id}) version {skill.meta['version']}\n"
        f"Del av Skillverket. Innehåll (instruktioner, referenser, mallar): {lic}.\n"
        + ("Programkod (filer med SPDX-huvud, t.ex. i scripts/): Apache-2.0. Licenstexten följer längst ned.\n" if has_code else "")
        + "Data följer källans villkor, se references/kallor.md.\n"
        "Namnet Skillverket omfattas inte av licensen, se projektets varumärkespolicy.\n"
        "Källkod och ändringshistorik: https://github.com/baraninja/skillverket\n"
        f"Föreslagen attribution: \"{skill.meta['name']['sv']}\" från Skillverket (https://skillverket.se), {lic}.\n"
    )
    for u in skill.meta.get("upstream", []):
        if u.get("relation") == "adapted":
            notice += (f"Contains material adapted from {u['repo']} ({u['path']} @ {u['commit'][:12]}), licence {u['license']}.\n" if en else
                       f"Innehåller material bearbetat från {u['repo']} ({u['path']} @ {u['commit'][:12]}), licens {u['license']}.\n")
    notice += "\n" + "=" * 72 + "\n\n"
    body = notice + lic_file.read_text(encoding="utf-8")
    if has_code and lic != "Apache-2.0":
        body += "\n\n" + "=" * 72 + "\n\n" + (core.ROOT / "LICENSES" / "Apache-2.0.txt").read_text(encoding="utf-8")
    for lic_id in sorted({u["license"] for u in skill.meta.get("upstream", []) if u.get("relation") == "adapted"} - {lic, "Apache-2.0"}):
        if lic_id in LICENSE_FILES:  # licenstexten för bearbetat material ska följa med varje kopia
            body += "\n\n" + "=" * 72 + f"\n\n{lic_id} (bearbetat material, se ovan och filhuvudena)\n\n" + (core.ROOT / "LICENSES" / LICENSE_FILES[lic_id]).read_text(encoding="utf-8")
    (dest / "LICENSE.txt").write_text(body, encoding="utf-8")
    return dest


def license_notice_en(skill: core.Skill, lic: str, has_code: bool) -> str:
    name = skill.meta["name"]["en"]
    return (
        f"{name} ({skill.id}) version {skill.meta['version']}\n"
        f"Part of Skillverket's Method Library. Content (instructions, references, templates): {lic}.\n"
        + ("Program code (files with an SPDX header, e.g. in scripts/): Apache-2.0. The licence text follows below.\n" if has_code else "")
        + "Quoted and cited works remain under their own terms, see references/sources.md.\n"
        "The name Skillverket is not covered by the licence, see the project's trademark policy.\n"
        "Source code and change history: https://github.com/baraninja/skillverket\n"
        f"Suggested attribution: \"{name}\" from Skillverket (https://skillverket.se), {lic}.\n"
    )


def skill_date(meta: dict) -> str | None:
    """Datum för skillens senaste version (första posten i changelog), eller None."""
    d = (meta.get("changelog") or [{}])[0].get("date")
    return str(d) if d else None


def zip_time(date: str | None = None) -> tuple:
    """Fast tidsstämpel för zip-poster: givet datum (ÅÅÅÅ-MM-DD) eller byggdatum, kl. 12:00.

    Tiden är deterministisk så att samma källa ger byte-identiska paket, men visar ett meningsfullt
    datum i stället för zip-formatets nollpunkt 1980-01-01.
    """
    d = date or build_date()
    y, m, dd = (int(x) for x in d[:10].split("-"))
    return (max(y, 1980), m, dd, 12, 0, 0)


def deterministic_zip(src_dir: Path, zip_path: Path, prefix: str | None = None, date: str | None = None):
    """ZIP med sorterade poster, mappposter, fast tidsstämpel och fasta rättigheter."""
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    when = zip_time(date)
    files = sorted(p for p in src_dir.rglob("*") if p.is_file())
    dirs = sorted({q.relative_to(src_dir).as_posix() for p in files for q in p.parents if q != src_dir and src_dir in q.parents})
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        entries = [(d + "/", None) for d in dirs] + [(p.relative_to(src_dir).as_posix(), p) for p in files]
        if prefix:
            entries = [(prefix + "/", None)] + [(f"{prefix}/{a}", p) for a, p in entries]
        for arc, p in sorted(entries):
            info = zipfile.ZipInfo(arc, date_time=when)
            if p is None:   # mapp
                info.external_attr = (0o40755 << 16) | 0x10
                z.writestr(info, b"")
            else:
                info.external_attr = 0o644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, p.read_bytes())


def tree_hash(d: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(d.rglob("*")):
        if p.is_file():
            h.update(p.relative_to(d).as_posix().encode())
            h.update(b"\0")
            h.update(p.read_bytes())
    return h.hexdigest()


# ---------------------------------------------------------------- register

def skill_record(s: core.Skill, pkg_dir: Path, zip_path: Path, pkgs: dict | None = None) -> dict:
    m = s.meta
    tax = core.taxonomy()
    cat = next((c for c in tax["categories"] if c["id"] == m["category"]), {})
    res = None
    rd = s.path / "tests" / "results"
    if rd.exists() and list(rd.glob("*.json")):
        res = json.loads(sorted(rd.glob("*.json"))[-1].read_text(encoding="utf-8"))
    cases = core.load_yaml(s.path / "tests" / "cases.yaml") if (s.path / "tests" / "cases.yaml").exists() else {"cases": []}
    return {
        "id": s.id,
        "version": m["version"],
        "name": m["name"],
        "summary": m["summary"],
        "description": s.frontmatter.get("description", ""),
        "description_sv": m.get("description_sv", ""),
        "category": m["category"],
        "category_name": {"sv": cat.get("sv"), "en": cat.get("en")},
        "tags": m.get("tags", []),
        "audiences": m.get("audiences", []),
        "sectors": m.get("sectors", []),
        "domains": m.get("domains", []),
        "example_prompts": m.get("example_prompts", []),
        "inputs": m.get("inputs", []),
        "outputs": m.get("outputs", []),
        "languages": m.get("languages", ["sv"]),
        "capability": m.get("capability", {}),
        "standalone": m.get("capability", {}).get("base", 1) <= 2,
        "external_dependencies": sorted(set(m.get("capability", {}).get("required_tools", []))),
        "risk": m.get("risk", {}),
        "status": m.get("status"),
        "platforms": m.get("platforms", {}),
        "sources": m.get("sources", []),
        "upstream": m.get("upstream", []),
        "related": m.get("related", []),
        "depends_on": m.get("depends_on", []),
        "license": m.get("license"),
        "internal": s.internal,
        "review": m.get("review") or {},
        "tests": {
            "functional_cases": len(cases.get("cases", [])),
            "latest_result": {k: res.get(k) for k in ("date", "model", "judge", "pass_rate", "passed", "total", "condition", "note")} if res else None,
        },
        "output_formats": m.get("output_formats", []),
        "environments": m.get("environments", {}),
        "integrations": m.get("integrations", []),
        "editions": {g: sorted(p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file()) for g, d in (pkgs or {}).items()},
        "changelog": m.get("changelog", []),
        "updated": (m.get("changelog") or [{}])[0].get("date"),
        "path": s.rel(),
        "package": {
            "zip": f"skills/{zip_path.name}",
            "sha256": core.sha256_file(zip_path),
            "tree_sha256": tree_hash(pkg_dir),
            "files": sorted(p.relative_to(pkg_dir).as_posix() for p in pkg_dir.rglob("*") if p.is_file()),
        },
    }


def write_registries(records: list[dict], out: Path, channel: str):
    date = build_date()
    tax = core.taxonomy()
    public = [r for r in records if not r["internal"]]
    core.dump_json({"schema": "skillverket/catalog/v1", "generated": date, "channel": channel, "count": len(records), "skills": records}, out / "catalog.json")
    core.dump_json({"generated": date, "taxonomy": tax}, out / "taxonomy.json")
    for cat in tax["categories"]:
        core.dump_json({"generated": date, "category": cat, "skills": [r["id"] for r in records if r["category"] == cat["id"]]}, out / "categories" / f"{cat['id']}.json")
    for plat in tax["platforms"]:
        core.dump_json({"generated": date, "platform": plat, "skills": [
            {"id": r["id"], "version": r["version"], "status": r["platforms"].get(plat, "ej-stodd")} for r in records]}, out / "platforms" / f"{plat}.json")
    comp = {"generated": date, "platforms": list(tax["platforms"]), "matrix": {r["id"]: r["platforms"] for r in records}}
    core.dump_json(comp, out / "compatibility.json")
    ids = {r["id"] for r in records}
    cols = []
    for c in core.collections()["collections"]:
        cols.append({**c, "skills": [s for s in c["skills"] if s in ids], "missing": [s for s in c["skills"] if s not in ids]})
    core.dump_json({"generated": date, "collections": cols}, out / "collections.json")
    srcs = core.sources()
    used: dict[str, list[str]] = {}
    for r in records:
        for sid in r["sources"]:
            used.setdefault(sid, []).append(r["id"])
    core.dump_json({"generated": date, "sources": [{**v, "used_by": sorted(used.get(k, []))} for k, v in sorted(srcs.items())]}, out / "sources.json")
    lic: dict[str, list[str]] = {}
    for r in records:
        lic.setdefault(r["license"], []).append(r["id"])
    upstream_path = core.REGISTRY_DIR / "upstream.json"
    upstream = json.loads(upstream_path.read_text(encoding="utf-8")) if upstream_path.exists() else {"repositories": []}
    core.dump_json({
        "generated": date,
        "own_content": {"license": "CC-BY-4.0", "status": "beslutad 2026-12-09", "skills_by_license": lic},
        "code": {"license": "Apache-2.0", "status": "beslutad 2026-12-09", "scope": "tooling/, scripts i skills, shared/scripts/, webbplatsens kod, tester"},
        "data": {"license": "källans villkor", "scope": "geodata och värden i galleriet"},
        "contributions": "DCO 1.1",
        "upstream": [{"id": u.get("id"), "license_spdx": u.get("license_spdx"), "classification": u.get("classification")} for u in upstream.get("repositories", [])],
    }, out / "licenses.json")
    core.dump_json({"generated": date, "versions": {r["id"]: {"version": r["version"], "sha256": r["package"]["sha256"]} for r in records}}, out / "versions.json")
    roadmap = core.load_yaml(core.REGISTRY_DIR / "roadmap.yaml")
    items = []
    for it in roadmap["items"]:
        items.append({**it, "implemented": it["id"] in ids})
    core.dump_json({"generated": date, "items": items}, out / "roadmap.json")
    core.dump_json({"generated": date, "count": len(public), "skills": [{k: r[k] for k in ("id", "version", "name", "summary", "category", "status", "platforms")} for r in public]}, out / "index.json")
    write_method_registry(records, out, date)


def method_records(records: list[dict]) -> list[dict]:
    """Metodposter med härledda fält: vilka av metodens skills som finns i kanalen och huvudskill (ADR-0009)."""
    ids = {r["id"] for r in records}
    out = []
    for mid, m in sorted(core.methods().items()):
        if "_error" in m:
            continue
        avail = [s for s in m.get("skills") or [] if s in ids]
        out.append({**m, "available_skills": avail, "primary_skill": avail[0] if avail else None})
    return out


def write_method_registry(records: list[dict], out: Path, date: str):
    ms = method_records(records)
    tax = core.taxonomy()
    core.dump_json({"schema": "skillverket/methods/v1", "generated": date, "count": len(ms),
                    "areas": tax.get("method_areas", []), "evidence_types": tax.get("method_evidence_types", {}),
                    "methods": ms}, out / "methods.json")
    for a in tax.get("method_areas", []):
        core.dump_json({"generated": date, "area": a, "methods": [m["id"] for m in core.area_methods(a["id"])],
                        "toolbox": f"{a['id']}-toolbox"}, out / "method-areas" / f"{a['id']}.json")


def write_checksums(root: Path):
    lines = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.name != "SHA256SUMS":
            lines.append(f"{core.sha256_file(p)}  {p.relative_to(root).as_posix()}")
    (root / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- huvudflöde

def build(channel: str = "stable", only: str | None = None) -> int:
    from . import platforms, website

    skills, problems = select_skills(channel)
    for sid, errs in problems.items():
        print(f"UTESLUTEN {sid}: {len(errs)} valideringsfel (första: {errs[0]})")
    out = DIST_DIR / channel
    if out.exists():
        shutil.rmtree(out)
    roots = {g: BUILD_DIR / channel / g / "skills" for g in core.PLATFORM_GROUPS}
    for r in roots.values():
        if r.exists():
            shutil.rmtree(r)
    records = []
    for s in skills:
        groups = s.supported_groups() or ["cli"]
        pkgs = {g: normalized_package(s, roots[g], g) for g in groups}
        main = pkgs.get("cli") or pkgs[groups[0]]
        z = out / "skills" / f"{s.id}-{s.meta['version']}.zip"
        deterministic_zip(main, z, prefix=s.id, date=skill_date(s.meta))
        records.append(skill_record(s, main, z, pkgs))
    write_registries(records, out / "registry", channel)
    if only in (None, "packages"):
        platforms.export_all(skills, records, roots, out, channel)
    write_checksums(out)
    if channel == "stable" and only is None:
        from . import docsgen
        docsgen.generate(skills, records)
    if only in (None, "website") and channel == "stable":
        website.build_site(records, out)
    shown = out.relative_to(core.ROOT) if out.is_relative_to(core.ROOT) else out
    print(f"Byggde {len(records)} skills till {shown} (kanal: {channel})")
    return 0


def check_reproducible() -> int:
    """Bygger två gånger i separata kataloger och jämför SHA256SUMS."""
    global DIST_DIR, BUILD_DIR
    sums = []
    orig = (DIST_DIR, BUILD_DIR)
    for i in range(2):
        tmp = Path(tempfile.mkdtemp(prefix=f"skillverket-repro-{i}-"))
        DIST_DIR, BUILD_DIR = tmp / "dist", tmp / "build"
        build("stable", only="packages")
        sums.append((DIST_DIR / "stable" / "SHA256SUMS").read_text(encoding="utf-8"))
        shutil.rmtree(tmp)
    DIST_DIR, BUILD_DIR = orig
    if sums[0] == sums[1]:
        print(f"Reproducerbart: {len(sums[0].splitlines())} filer med identiska kontrollsummor")
        return 0
    import difflib
    print("EJ reproducerbart:")
    print("".join(difflib.unified_diff(sums[0].splitlines(True), sums[1].splitlines(True))))
    return 1

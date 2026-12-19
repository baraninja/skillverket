# SPDX-License-Identifier: Apache-2.0
"""Strukturell validering av skills, källor och register.

Kontrollerar Agent Skills-formatet, Skillverkets metadatakontrakt, referenser,
testfall, licenser, storlekar och att påstådd status har belägg.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import jsonschema
import yaml

from . import core, security

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ALLOWED_FM_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
REF_RE = re.compile(r"`((?:references|templates|examples|scripts|assets)/[^`\s]+)`")
SKILL_REF_RE = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)*)`")
MAX_SKILL_MD_LINES = 500
MAX_SKILL_MD_WORDS = 3500  # ungefär 5 000 token på svenska
MAX_DESCRIPTION = 1024
MAX_FILE_BYTES = 1_000_000
ALLOWED_LICENSES = {"CC-BY-4.0", "MIT", "Apache-2.0", "CC0-1.0", "CC-BY-SA-4.0"}
MIN_CASES = 10


@dataclass
class Report:
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")


def _schema(name):
    return json.loads((core.SCHEMAS_DIR / name).read_text(encoding="utf-8"))


def validate_skill(s: core.Skill, rep: Report, all_ids: set[str], planned: set[str]):
    where = s.rel()
    tax = core.taxonomy()
    for e in s.errors:
        rep.err(where, e)
    fm, meta = s.frontmatter, s.meta
    if not fm or not meta:
        return

    # --- Agent Skills-frontmatter
    unknown = set(fm) - ALLOWED_FM_KEYS
    if unknown:
        rep.err(where, f"okända frontmatter-fält {sorted(unknown)} (tillåtna: {sorted(ALLOWED_FM_KEYS)})")
    name = fm.get("name", "")
    if not NAME_RE.match(str(name)) or len(str(name)) > 64:
        rep.err(where, f"ogiltigt name '{name}' (a-z, 0-9, bindestreck, max 64 tecken)")
    if name != s.path.name:
        rep.err(where, f"name '{name}' matchar inte mappnamnet '{s.path.name}'")
    desc = fm.get("description", "")
    if not isinstance(desc, str) or not desc.strip():
        rep.err(where, "description saknas")
    else:
        if len(desc) > MAX_DESCRIPTION:
            rep.err(where, f"description är {len(desc)} tecken (max {MAX_DESCRIPTION})")
        if "<" in desc or ">" in desc:
            rep.err(where, "description får inte innehålla < eller >")
        if len(desc) < 120:
            rep.warn(where, "description är kort – beskriv både vad skillen gör och när den ska användas")
    md = fm.get("metadata") or {}
    if not isinstance(md, dict) or any(not isinstance(v, str) for v in md.values()):
        rep.err(where, "frontmatter metadata ska vara en mappning sträng→sträng")
    elif md.get("version") != meta.get("version"):
        rep.err(where, f"frontmatter metadata.version ({md.get('version')}) skiljer sig från metadata.yaml ({meta.get('version')})")
    if fm.get("license") != meta.get("license"):
        rep.err(where, "license i SKILL.md och metadata.yaml skiljer sig")

    lines = s.body.count("\n") + 1
    words = len(s.body.split())
    if lines > MAX_SKILL_MD_LINES:
        rep.err(where, f"SKILL.md har {lines} rader (max {MAX_SKILL_MD_LINES}); flytta fördjupning till references/")
    if words > MAX_SKILL_MD_WORDS:
        rep.warn(where, f"SKILL.md har {words} ord; överväg progressive disclosure")
    if "m365" in s.supported_groups():
        from . import profiles
        lim = profiles.group_profile("m365").get("constraints", {}).get("max_skill_md_chars")
        from .build import render_skill_md
        n = len(render_skill_md(s, "m365"))   # samma text som i M365-paketet
        if lim and n > lim:
            rep.warn(where, f"SKILL.md är {n} tecken; Microsofts rekommendation för M365 är under {lim}. "
                            "Skillen utesluts ur M365-organisationspaketen tills den kortats.")

    # --- metadata.yaml
    try:
        jsonschema.validate(meta, _schema("skill-metadata.schema.json"))
    except jsonschema.ValidationError as e:
        rep.err(where, f"metadata.yaml: {e.message} (vid {'/'.join(map(str, e.absolute_path))})")
    if meta.get("id") != s.path.name:
        rep.err(where, f"metadata id '{meta.get('id')}' matchar inte mappnamnet")
    cats = {c["id"] for c in tax["categories"]}
    if meta.get("category") not in cats:
        rep.err(where, f"okänd kategori '{meta.get('category')}'")
    if meta.get("category") != s.category:
        rep.err(where, f"kategori '{meta.get('category')}' matchar inte mappen '{s.category}'")
    for a in meta.get("audiences", []):
        if a not in tax["audiences"]:
            rep.err(where, f"okänd målgrupp '{a}'")
    status_ids = [x["id"] for x in tax["statuses"]]
    if meta.get("status") not in status_ids:
        rep.err(where, f"okänd status '{meta.get('status')}'")
    if meta.get("license") not in ALLOWED_LICENSES:
        rep.err(where, f"licens '{meta.get('license')}' är inte godkänd")
    srcs = core.sources()
    for sid in meta.get("sources", []):
        if sid not in srcs:
            rep.err(where, f"källan '{sid}' finns inte i sources/")
    if not meta.get("sources") and not meta.get("internal"):
        rep.warn(where, "inga metodkällor angivna")
    for r in meta.get("related", []):
        if r not in all_ids and r not in planned:
            rep.warn(where, f"relaterad skill '{r}' finns varken som skill eller i roadmapen")
    for u in meta.get("upstream", []):
        if u.get("relation") == "adapted" and u.get("license") in {"NOASSERTION", "none", ""}:
            rep.err(where, f"upstream {u.get('repo')} saknar licens men är markerad som adapted")

    for f in meta.get("output_formats", []):
        if f not in tax.get("output_formats", {}):
            rep.err(where, f"okänt utdataformat '{f}'")
    for env, spec in (meta.get("environments") or {}).items():
        if env not in tax.get("environments", {}):
            rep.err(where, f"okänd miljö '{env}' i environments")
    for f in meta.get("shared_files", []):
        if not (core.SHARED_DIR / f).exists():
            rep.err(where, f"delad fil shared/{f} finns inte")

    # --- plattformsblock och plattformsmappar (ADR-0008)
    _, block_errors = core.platform_blocks(s.body)
    for e in block_errors:
        rep.err(where, f"SKILL.md: {e}")
    pdir = s.path / core.PLATFORM_DIR
    if pdir.exists():
        for child in pdir.iterdir():
            if child.name not in core.PLATFORM_GROUPS and not child.name.startswith("."):
                rep.err(where, f"{core.PLATFORM_DIR}/{child.name}: okänd plattformsgrupp")

    # --- refererade filer, per utgåva
    from . import profiles
    groups = s.supported_groups() or list(core.PLATFORM_GROUPS)
    for group in groups:
        body = core.render_platform(s.body, group)
        kept, excluded = profiles.package_files(s, group)
        for ref in sorted(set(REF_RE.findall(body))):
            ref_path = ref.split("#")[0]
            if ref_path in core.injected_files(s.language) or ref_path in kept:
                continue
            if any(ref_path == e or e.startswith(ref_path.rstrip("/") + "/") for e in excluded):
                if ref_path.endswith("/"):
                    continue
                rep.err(where, f"SKILL.md ({group}) hänvisar till {ref_path}, som utesluts ur {group}-utgåvan – lägg hänvisningen i ett plattformsblock")
            elif ref_path.endswith("/") and any(k.startswith(ref_path) for k in kept):
                continue
            else:
                rep.err(where, f"SKILL.md ({group}) refererar till {ref_path} som inte finns")
    for p in s.files():
        if p.stat().st_size > MAX_FILE_BYTES:
            rep.err(where, f"{p.relative_to(s.path)} är större än {MAX_FILE_BYTES} byte")
        if p.suffix in {".md", ".yaml", ".yml", ".json", ".py", ".txt", ".csv"}:
            raw = p.read_bytes()
            try:
                raw.decode("utf-8")
            except UnicodeDecodeError:
                rep.err(where, f"{p.relative_to(s.path)} är inte UTF-8")
            if b"\r\n" in raw:
                rep.warn(where, f"{p.relative_to(s.path)} har CRLF-radslut")
    # Referensfiler som inte nämns i SKILL.md hittas aldrig av modellen.
    ref_dirs = [s.path / "references"] + [s.path / core.PLATFORM_DIR / g / "references" for g in core.PLATFORM_GROUPS]
    for d in ref_dirs:
        for p in d.glob("*.md") if d.exists() else []:
            if f"references/{p.name}" not in s.body:
                rep.warn(where, f"references/{p.name} nämns inte i SKILL.md")

    # --- testfall
    cases_path = s.path / "tests" / "cases.yaml"
    n_cases = 0
    if not cases_path.exists():
        (rep.warn if meta.get("status") in {"kandidat", "under-utveckling"} else rep.err)(where, "tests/cases.yaml saknas")
    else:
        try:
            cases = core.load_yaml(cases_path)
        except Exception as e:  # noqa: BLE001
            rep.err(where, f"tests/cases.yaml är ogiltig YAML: {str(e).splitlines()[0]}")
            cases = {"cases": []}
        try:
            jsonschema.validate(cases, _schema("test-cases.schema.json"))
        except jsonschema.ValidationError as e:
            rep.err(where, f"tests/cases.yaml: {e.message} (vid {'/'.join(map(str, e.absolute_path))})")
        cl = (cases or {}).get("cases", [])
        n_cases = len(cl)
        ids = [c.get("id") for c in cl]
        if len(ids) != len(set(ids)):
            rep.err(where, "dubbletter av test-id")
        types = {c.get("type") for c in cl}
        for needed in ("utanfor-syfte", "ofullstandigt-underlag"):
            if needed not in types:
                rep.warn(where, f"testfall av typen '{needed}' saknas")
        if meta.get("risk", {}).get("class") == "hog" and n_cases < 12:
            rep.err(where, "högriskskills ska ha minst 12 testfall")
        for c in cl:
            cf = c.get("context_file")
            if cf and not (s.path / "tests" / cf).exists():
                rep.err(where, f"testfall {c.get('id')}: {cf} saknas")
            rep_case_checks(rep, where, c)
        changed_since_result(rep, where, s)

    # --- status kräver belägg
    st = meta.get("status")
    rank = core.status_rank(st)
    if rank >= core.status_rank("strukturellt-verifierad") and st not in {"behover-uppdateras", "avvecklad"}:
        if n_cases < MIN_CASES:
            rep.err(where, f"status '{st}' kräver minst {MIN_CASES} testfall")
    if rank >= core.status_rank("funktionellt-testad") and st not in {"behover-uppdateras", "avvecklad"}:
        res = latest_result(s)
        if not res:
            rep.err(where, f"status '{st}' kräver ett testresultat i tests/results/")
        elif res.get("pass_rate", 0) < 0.8:
            rep.err(where, f"status '{st}' kräver minst 80 % godkända fall (senaste: {res.get('pass_rate')})")
    review = meta.get("review") or {}
    if rank >= core.status_rank("ai-metodgranskad") and st not in {"behover-uppdateras", "avvecklad"}:
        if not review.get("ai_method_review"):
            rep.err(where, f"status '{st}' kräver review.ai_method_review")
    if rank >= core.status_rank("manskligt-metodgranskad") and st not in {"behover-uppdateras", "avvecklad"}:
        hr = review.get("human_review") or {}
        if not (hr.get("reviewer") and hr.get("date") and hr.get("document")):
            rep.err(where, f"status '{st}' kräver dokumenterad mänsklig granskning (reviewer, date, document)")
        elif not (s.path / hr["document"]).exists():
            rep.err(where, f"granskningsdokumentet {hr['document']} saknas")
    for plat, pst in (meta.get("platforms") or {}).items():
        if pst in {"installationstestad", "funktionellt-verifierad"}:
            protos = list((s.path / "tests" / "platform").glob(f"{plat}*.md"))
            if not protos:
                rep.err(where, f"plattformsstatus {plat}={pst} kräver testprotokoll i tests/platform/{plat}-*.md")

    # --- säkerhet
    for finding in security.scan_skill(s.path):
        (rep.err if finding.severity == "error" else rep.warn)(where, f"säkerhet: {finding}")


def rep_case_checks(rep: Report, where: str, c: dict):
    """Kontroller som kräver underlag, och att samlad märkning av ursprung har rätt längd."""
    for kind in ("expect", "must_not", "checks"):
        lst = (c.get("origins") or {}).get(kind)
        if lst is not None and len(lst) != len(c.get(kind) or []):
            rep.err(where, f"testfall {c.get('id')}: origins.{kind} har {len(lst)} poster men {kind} har {len(c.get(kind) or [])}")
    for chk in c.get("checks") or []:
        if chk.get("type") == "numbers_in_source" and not (c.get("context") or c.get("context_file")):
            rep.err(where, f"testfall {c.get('id')}: numbers_in_source kräver context eller context_file")
        if chk.get("type") == "number_present" and "value" not in chk and not chk.get("values"):
            rep.err(where, f"testfall {c.get('id')}: number_present kräver value eller values")


def changed_since_result(rep: Report, where: str, s: core.Skill):
    """Varna när ett testfall har ändrats efter det senaste sparade resultatet (kräver kontrollsummor, från 2026-12-19)."""
    from . import evalmeta
    res = latest_result(s)
    if not res:
        return
    old = {c["case"]: c["case_sha256"] for c in res.get("cases", []) if c.get("case_sha256")}
    if not old:
        return
    try:
        now = {c["id"]: evalmeta.case_fingerprint(c) for c in evalmeta.skill_cases(s)}
    except (OSError, KeyError):
        return
    changed = sorted(cid for cid, h in old.items() if cid in now and now[cid] != h)
    if changed:
        rep.warn(where, f"testfall ändrade efter senaste resultatet ({res.get('date')}): {', '.join(changed)}. Resultatet gäller den äldre versionen.")


PII_PATTERNS = [
    (re.compile(r"\b(?:19|20)?\d{6}[-+]\d{4}\b"), "personnummer"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "e-postadress"),
    (re.compile(r"(?<!\d)(?:\+46|0)7\d[- ]?\d{3}[- ]?\d{2}[- ]?\d{2}(?!\d)"), "mobilnummer"),
]


def validate_external(rep: Report, all_ids: set[str], root=None):
    """Externa testfallssamlingar (tests/externa-fall/): metadata, fall, oberoende och personuppgifter."""
    from . import evalmeta
    meta_schema = _schema("external-collection.schema.json")
    case_schema = json.loads(json.dumps(_schema("test-cases.schema.json")))
    item = case_schema["properties"]["cases"]["items"]
    item["required"] = item["required"] + ["skill"]
    item["properties"]["skill"] = {"type": "string"}
    case_schema["properties"]["cases"]["minItems"] = 1
    case_schema["required"] = ["cases"]
    seen: set[str] = set()
    for col in evalmeta.external_collections(root):
        where = f"tests/externa-fall/{col['id']}"
        if "_error" in col:
            rep.err(where, col["_error"])
            continue
        try:
            jsonschema.validate(col["meta"], meta_schema)
        except jsonschema.ValidationError as e:
            rep.err(where, f"samling.yaml: {e.message} (vid {'/'.join(map(str, e.absolute_path))})")
        if col["meta"].get("id") not in (None, col["id"]):
            rep.err(where, "samling.yaml: id matchar inte katalognamnet")
        if (col["meta"].get("oberoende") or {}).get("last_skillen"):
            rep.warn(where, "upphovet har läst skillen: fallen redovisas som externa men inte som oberoende")
        try:
            jsonschema.validate({"cases": col["cases"]}, case_schema)
        except jsonschema.ValidationError as e:
            rep.err(where, f"cases.yaml: {e.message} (vid {'/'.join(map(str, e.absolute_path))})")
        for c in col["cases"]:
            cid = c.get("id", "?")
            if not str(cid).startswith("ext-"):
                rep.err(where, f"testfall {cid}: id ska börja med ext-")
            if cid in seen:
                rep.err(where, f"testfall {cid}: id finns redan i en annan extern samling")
            seen.add(cid)
            if c.get("skill") not in all_ids:
                rep.err(where, f"testfall {cid}: okänd skill {c.get('skill')}")
            cf = c.get("context_file")
            if cf and not (col["path"] / cf).exists():
                rep.err(where, f"testfall {cid}: {cf} saknas")
            rep_case_checks(rep, where, c)
            text = c.get("prompt", "") + "\n" + (c.get("context") or "")
            if cf and (col["path"] / cf).exists():
                text += (col["path"] / cf).read_text(encoding="utf-8")
            for rx, what in PII_PATTERNS:
                if rx.search(text):
                    rep.err(where, f"testfall {cid}: innehåller något som liknar {what}; externa fall får bara ha syntetiska uppgifter")


def latest_result(s: core.Skill):
    rd = s.path / "tests" / "results"
    if not rd.exists():
        return None
    files = sorted(rd.glob("*.json"))
    if not files:
        return None
    return json.loads(files[-1].read_text(encoding="utf-8"))


def validate_sources(rep: Report):
    schema = _schema("source.schema.json")
    used = set()
    for s in core.discover_skills():
        used.update(s.meta.get("sources", []))
    for sid, src in core.sources().items():
        where = f"sources/{sid}.yaml"
        if "_error" in src:
            rep.err(where, src["_error"])
            continue
        try:
            jsonschema.validate(src, schema)
        except jsonschema.ValidationError as e:
            rep.err(where, f"{e.message} (vid {'/'.join(map(str, e.absolute_path))})")
        if src.get("id") != sid:
            rep.err(where, "id matchar inte filnamnet")


def validate_methods(rep: Report, skills: list[core.Skill]):
    """Metodbiblioteket (ADR-0009): metodposter mot schema, områden, skills, källor och kopplingar."""
    schema = _schema("method.schema.json")
    tax = core.taxonomy()
    areas = {a["id"] for a in tax.get("method_areas", [])}
    by_id = {s.id: s for s in skills}
    srcs = core.sources()
    ms = core.methods()
    used_skills: set[str] = set()
    for mid, m in ms.items():
        where = f"methods/{mid}.yaml"
        if "_error" in m:
            rep.err(where, m["_error"])
            continue
        try:
            jsonschema.validate(m, schema)
        except jsonschema.ValidationError as e:
            rep.err(where, f"{e.message} (vid {'/'.join(map(str, e.absolute_path))})")
            continue
        if m.get("id") != mid:
            rep.err(where, "id matchar inte filnamnet")
        for a in [m.get("area"), *(m.get("also_areas") or [])]:
            if a not in areas:
                rep.err(where, f"okänt metodområde '{a}'")
        for sid in m.get("skills") or []:
            used_skills.add(sid)
            if sid not in by_id:
                rep.err(where, f"skillen '{sid}' finns inte")
            elif by_id[sid].internal:
                rep.err(where, f"skillen '{sid}' är intern och kan inte genomföra en publik metod")
        for sid in [*(m.get("sources") or []), *(m.get("reading") or [])]:
            if sid not in srcs:
                rep.err(where, f"källan '{sid}' finns inte i sources/")
        for c in m.get("complementary") or []:
            if c.get("method") not in ms:
                rep.err(where, f"kompletterande metod '{c.get('method')}' finns inte i methods/")
            elif c.get("method") == mid:
                rep.err(where, "en metod kan inte komplettera sig själv")
        for lang in ("sv", "en"):
            if len((m.get("summary") or {}).get(lang, "")) > 300:
                rep.warn(where, f"summary.{lang} är längre än 300 tecken – skriv en mening")
    for s in skills:
        if s.category == "method-library":
            if s.id not in used_skills:
                rep.err(s.rel(), "skill i method-library utan metodpost – lägg till den i fältet skills i minst en methods/<id>.yaml")
            if s.language != "en":
                rep.err(s.rel(), "skills i Metodbiblioteket skrivs på engelska (frontmatter metadata.language: en)")


def validate_collections(rep: Report, all_ids: set[str]):
    planned = planned_ids()
    for c in core.collections().get("collections", []):
        for sid in c.get("skills", []):
            if sid not in all_ids:
                if sid in planned:
                    rep.warn(f"registry/collections.yaml:{c['id']}", f"'{sid}' är planerad men inte implementerad – utelämnas ur paketet")
                else:
                    rep.err(f"registry/collections.yaml:{c['id']}", f"okänd skill '{sid}'")


def planned_ids() -> set[str]:
    p = core.REGISTRY_DIR / "roadmap.yaml"
    if not p.exists():
        return set()
    data = core.load_yaml(p) or {}
    return {item["id"] for item in data.get("items", [])}


def validate_upstream(rep: Report):
    p = core.REGISTRY_DIR / "upstream.json"
    if p.exists():
        try:
            jsonschema.validate(json.loads(p.read_text(encoding="utf-8")), _schema("upstream.schema.json"))
        except jsonschema.ValidationError as e:
            rep.err("registry/upstream.json", e.message)


CODE_DIRS = ("tooling", "shared/scripts", "skills", "tests", "website/assets")
CODE_SUFFIXES = {".py", ".js", ".mjs", ".css"}


def validate_spdx(rep: Report):
    """Licensmodell A: all kod ska bära SPDX-huvudet Apache-2.0 (se docs/licensmodell.md)."""
    for d in CODE_DIRS:
        for f in sorted((core.ROOT / d).rglob("*")):
            if f.suffix not in CODE_SUFFIXES or "__pycache__" in f.parts or not f.is_file():
                continue
            head = f.read_text(encoding="utf-8", errors="replace")[:400]
            if "SPDX-License-Identifier: Apache-2.0" not in head:
                rep.err(str(f.relative_to(core.ROOT)), "saknar SPDX-huvud 'SPDX-License-Identifier: Apache-2.0'")
            elif re.search(r"[Ll]icens(en)? CC[ -]BY", f.read_text(encoding="utf-8", errors="ignore")):
                rep.err(str(f.relative_to(core.ROOT)), "kodfilen anger CC BY i texten men Apache-2.0 i SPDX-huvudet (licensmodell A: kod är Apache-2.0)")


CHANGELOG_KEYS = {"version", "date", "change"}


def changelog_problems(meta: dict) -> list[str]:
    """Hittar changelog-poster som YAML har delat upp, t.ex. text med kommatecken utan citattecken."""
    problems = []
    for e in meta.get("changelog") or []:
        if not isinstance(e, dict):
            problems.append(f"changelog-posten {e!r} är inte en mappning")
            continue
        extra = {str(k) for k in e} - CHANGELOG_KEYS
        if extra or not isinstance(e.get("change"), str):
            problems.append(
                f"changelog {e.get('version')}: texten har delats upp av YAML – sätt citattecken runt change"
            )
    return problems


def validate_changelogs(rep: Report):
    for f in sorted((core.ROOT / "skills").glob("*/*/metadata.yaml")):
        meta = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        for msg in changelog_problems(meta):
            rep.err(str(f.relative_to(core.ROOT)), msg)


def run(verbose: bool = True) -> Report:
    rep = Report()
    skills = core.discover_skills()
    ids = [s.id for s in skills]
    dupes = {i for i in ids if ids.count(i) > 1}
    for d in dupes:
        rep.err("skills", f"skill-id '{d}' förekommer flera gånger")
    planned = planned_ids()
    for s in skills:
        validate_skill(s, rep, set(ids), planned)
    validate_sources(rep)
    validate_methods(rep, skills)
    validate_collections(rep, set(ids))
    validate_external(rep, set(ids))
    validate_upstream(rep)
    validate_spdx(rep)
    validate_changelogs(rep)
    from . import insights
    insights.validate(rep)
    from . import demosite
    demosite.validate(rep)
    if verbose:
        for w in rep.warnings:
            print(f"VARNING  {w}")
        for e in rep.errors:
            print(f"FEL      {e}")
        print(f"\n{len(skills)} skills, {len(core.methods())} metoder, {len(core.sources())} källor: {len(rep.errors)} fel, {len(rep.warnings)} varningar")
    return rep

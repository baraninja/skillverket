# SPDX-License-Identifier: Apache-2.0
"""Publiceringskontroll: samlad, återanvändbar kontroll inför publik release.

Återanvänder befintliga kontroller (validate, scan, deploy-prepare, reproducerbarhet) och lägger
till repo-nivåkontroller: projektfiler, hemligheter (gitleaks), privata filer och lokala sökvägar
bland spårade filer, commit-metadata, GitHub Actions, licensfiler i paket och statusangivelser.

Varje fynd klassas som:
  blockerare   – måste åtgärdas före publik lansering
  vasentlig    – bör åtgärdas, behöver inte hindra lansering
  fortsatt     – kan hanteras efter publicering

Användning: python -m tooling.skillverket publish-check [--full] [--json FIL]
Kontrollistan och hur fynden bedöms finns i docs/publiceringskontroll.md.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import zipfile
from dataclasses import asdict, dataclass

from . import core, deploy

LEVELS = ("blockerare", "vasentlig", "fortsatt")
LABEL = {"blockerare": "Blockerare", "vasentlig": "Väsentlig förbättring", "fortsatt": "Fortsatt utveckling"}

REQUIRED_FILES = ["README.md", "README.en.md", "LICENSE", "LICENSES/Apache-2.0.txt", "LICENSES/CC-BY-4.0.txt", "NOTICE",
                  "THIRD_PARTY_NOTICES.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "CONTRIBUTING.md", "GOVERNANCE.md"]
NOREPLY = re.compile(r"(@users\.noreply\.github\.com|^noreply@github\.com|^noreply@anthropic\.com)$")
# Formuleringar som får hela biblioteket att framstå som mer granskat än det är.
OVERCLAIM = re.compile(r"(kvalitetssäkrad(e)? (marketplace|samling|bibliotek)|certifierad|fully (reviewed|certified)|production[- ]ready library)", re.I)


@dataclass
class Finding:
    level: str
    area: str
    message: str
    where: str = ""


def git(*args: str) -> str:
    r = subprocess.run(["git", *args], cwd=core.ROOT, capture_output=True, text=True)
    return r.stdout


def tracked() -> list[str]:
    return [p for p in git("ls-files", "-z").split("\0") if p]


def check_files(out: list[Finding]):
    for f in REQUIRED_FILES:
        if not (core.ROOT / f).exists():
            out.append(Finding("blockerare", "Projektfiler", f"saknas: {f}"))


def check_tracked(out: list[Finding]):
    for rel in tracked():
        p = core.ROOT / rel
        if any(re.search(rx, rel) for rx in deploy.FORBIDDEN if not any(k in rx for k in ("wrangler", "tests/comparative", "logg"))):
            out.append(Finding("blockerare", "Privata filer", "spårad fil som inte ska vara publik", rel))
        if not p.is_file() or p.suffix.lower() not in deploy.TEXT_EXT | {".toml", ".jsonc", ".sh"}:
            continue
        if rel.startswith(("tooling/skillverket/deploy.py", "tooling/skillverket/publish_check.py", "tooling/skillverket/demos.py", "tests/tooling/")):
            continue  # innehåller mönstren själva
        text = p.read_text(encoding="utf-8", errors="ignore")
        if deploy.SECRET_RE.search(text):
            out.append(Finding("blockerare", "Hemligheter", "sträng som liknar en hemlighet", rel))
        if deploy.LOCAL_PATH_RE.search(text) or re.search(r"/var/folders/[a-z0-9_]{2}/|/private/tmp/claude", text):
            out.append(Finding("vasentlig", "Lokala sökvägar", "lokal sökväg i spårad fil", rel))


def check_gitleaks(out: list[Finding]):
    if not shutil.which("gitleaks"):
        out.append(Finding("vasentlig", "Hemligheter", "gitleaks är inte installerat; historiken har inte skannats"))
        return
    for args, what in ((["git", "--log-opts=--all"], "Git-historik (alla referenser)"), (["dir", "."], "arbetsträd")):
        r = subprocess.run(["gitleaks", *args, "--no-banner", "--redact", "--exit-code", "3"], cwd=core.ROOT, capture_output=True, text=True)
        if r.returncode == 3:
            out.append(Finding("blockerare", "Hemligheter", f"gitleaks hittade möjliga hemligheter i {what}; betrakta dem som röjda och rotera"))
        elif r.returncode not in (0,):
            out.append(Finding("vasentlig", "Hemligheter", f"gitleaks kunde inte köras mot {what}"))


def check_history(out: list[Finding]):
    emails = set()
    for line in git("log", "--all", "--format=%ae%n%ce").splitlines():
        if line and not NOREPLY.search(line):
            emails.add(line)
    signoffs = {m for m in re.findall(r"Signed-off-by: .*<([^>]+)>", git("log", "--all", "--format=%B")) if not NOREPLY.search(m)}
    if emails or signoffs:
        n = len(git("log", "--all", "--format=%H").split())
        out.append(Finding("blockerare", "Commit-metadata",
                           f"{len(emails | signoffs)} e-postadress(er) som inte är noreply finns i commit-metadata ({n} commits). "
                           "Blir publika med historiken om ägaren inte uttryckligen godtar det."))


def check_workflows(out: list[Finding]):
    for wf in sorted((core.ROOT / ".github" / "workflows").glob("*.y*ml")):
        text = wf.read_text(encoding="utf-8")
        rel = wf.relative_to(core.ROOT).as_posix()
        if "pull_request_target" in text:
            out.append(Finding("blockerare", "GitHub Actions", "pull_request_target ger forkar tillgång till hemligheter", rel))
        if re.search(r"\$\{\{\s*github\.event\.(issue|comment|pull_request)\.(title|body)", text):
            out.append(Finding("blockerare", "GitHub Actions", "otillförlitlig indata interpoleras i ett steg", rel))
        if "permissions:" not in text:
            out.append(Finding("vasentlig", "GitHub Actions", "saknar explicit permissions", rel))
        unpinned = sorted(set(re.findall(r"uses:\s*([\w.-]+/[\w.-]+)@(?![0-9a-f]{40})", text)))
        if unpinned:
            out.append(Finding("fortsatt", "GitHub Actions", "actions är inte låsta till commit-SHA: " + ", ".join(unpinned), rel))
        if "secrets." in text and re.search(r"^\s*pull_request\s*:", text, re.M):
            out.append(Finding("vasentlig", "GitHub Actions", "workflow som körs på pull_request refererar hemligheter", rel))


def check_packages(out: list[Finding]):
    dist = core.ROOT / "dist" / "stable"
    zips = sorted(dist.glob("skills/*.zip")) + sorted(dist.glob("packages/**/*.zip"))
    if not zips:
        out.append(Finding("vasentlig", "Paket", "inga byggda paket; kör build före publiceringskontrollen"))
        return
    for z in zips:
        with zipfile.ZipFile(z) as zf:
            names = zf.namelist()
            has = any(re.search(r"(^|/)(LICENSE|LICENCE)", n, re.I) for n in names)
            inner = [n for n in names if n.endswith(".zip")]
            if not has and inner:  # paket av skillpaket: varje inre paket ska ha licensfil
                import io
                has = all(any(re.search(r"(^|/)LICENSE", m, re.I) for m in zipfile.ZipFile(io.BytesIO(zf.read(n))).namelist()) for n in inner)
            if not has:
                out.append(Finding("blockerare", "Licens", "paketet saknar licensfil", z.relative_to(core.ROOT).as_posix()))


def check_claims(out: list[Finding]):
    for rel in ["README.md", "README.en.md", "tooling/skillverket/website.py", *[p.relative_to(core.ROOT).as_posix() for p in (core.ROOT / "website" / "pages").rglob("*.md")]]:
        p = core.ROOT / rel
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        for m in OVERCLAIM.finditer(text):
            out.append(Finding("blockerare", "Statuskommunikation", f"formulering som kan vilseleda om granskningsgrad: \"{m.group(0)}\"", rel))
        if re.search(r"\(föreslagen\)|licens(en)? är (ännu )?inte beslutad", text, re.I):
            out.append(Finding("vasentlig", "Licens", "licensen anges som föreslagen men är beslutad", rel))


def check_existing(out: list[Finding], full: bool):
    from .validate import run as validate_run
    from . import security
    rep = validate_run()
    for e in rep.errors:
        out.append(Finding("blockerare", "Validering", str(e)))
    for s in core.discover_skills():
        for f in security.scan_skill(s.path):
            if f.severity == "error":
                out.append(Finding("blockerare", "Säkerhetsskanning", str(f), s.rel()))
    site = deploy.SITE
    if (site / "index.html").exists():
        for pr in deploy.exposure_check(site) + deploy.broken_links(site):
            out.append(Finding("blockerare", "Webbplats", pr))
    else:
        out.append(Finding("vasentlig", "Webbplats", "ingen byggd webbplats att kontrollera"))
    if full:
        from .build import check_reproducible
        if check_reproducible() != 0:
            out.append(Finding("blockerare", "Reproducerbarhet", "två byggen gav olika kontrollsummor"))


def run(full: bool = False) -> list[Finding]:
    out: list[Finding] = []
    for fn in (check_files, check_tracked, check_gitleaks, check_history, check_workflows, check_packages, check_claims):
        fn(out)
    check_existing(out, full)
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="skillverket publish-check")
    p.add_argument("--full", action="store_true", help="Kör även reproducerbarhetskontrollen (bygger två gånger)")
    p.add_argument("--json", help="Skriv fynden som JSON till filen")
    a = p.parse_args(argv)
    findings = run(a.full)
    for lvl in LEVELS:
        items = [f for f in findings if f.level == lvl]
        print(f"\n{LABEL[lvl]}: {len(items)}")
        for f in items:
            print(f"  [{f.area}] {f.message}" + (f"  ({f.where})" if f.where else ""))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump({"findings": [asdict(f) for f in findings],
                       "summary": {lvl: sum(f.level == lvl for f in findings) for lvl in LEVELS}}, fh, ensure_ascii=False, indent=2)
    blockers = sum(f.level == "blockerare" for f in findings)
    print(f"\n{'Inte redo för publik lansering' if blockers else 'Inga blockerare'}: {blockers} blockerare.")
    return 1 if blockers else 0

# SPDX-License-Identifier: Apache-2.0
"""Förbereder den byggda webbplatsen för driftsättning på Cloudflare Workers Static Assets.

Bygget (`build`) är miljöoberoende och reproducerbart. Det här steget lägger till det som
skiljer miljöerna åt och körs efter bygget, direkt före `wrangler deploy`:

- `_headers`: säkerhetsheaders och cacheregler (Cloudflare tolkar filen och serverar den inte).
- `robots.txt`: utvecklingsmiljön indexeras aldrig; produktion indexeras först vid publik lansering.
- En exponeringskontroll som stoppar driftsättningen om filer som inte ska vara publika finns med.

Användning: python -m tooling.skillverket deploy-prepare --env dev|production [--index]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from . import core
from .website import BASE_URL

SITE = core.ROOT / "dist" / "stable" / "site"

# Strikt policy för webbplatsen. Inline-stilar förekommer i genererade sidor; inga inline-skript.
CSP_SITE = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
            "font-src 'self'; connect-src 'self'; frame-src 'self'; frame-ancestors 'self'; base-uri 'self'; "
            "form-action 'self'; object-src 'none'")
# Galleriets demonstrationer är fristående HTML-filer med inbäddade skript men utan externa resurser.
CSP_GALLERY = CSP_SITE.replace("script-src 'self'", "script-src 'self' 'unsafe-inline'")

COMMON = [
    "Strict-Transport-Security: max-age=31536000; includeSubDomains",
    "X-Content-Type-Options: nosniff",
    "Referrer-Policy: strict-origin-when-cross-origin",
    "Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()",
    "Cross-Origin-Opener-Policy: same-origin",
    "X-Frame-Options: SAMEORIGIN",
]

# Filer och mönster som aldrig får finnas i det som laddas upp.
FORBIDDEN = [
    r"(^|/)\.git(/|$)", r"(^|/)\.env", r"\.pem$", r"\.key$", r"(^|/)id_(rsa|ed25519)", r"(^|/)\.DS_Store$",
    r"(^|/)\.claude/settings\.local\.json$", r"(^|/)__pycache__/", r"(^|/)node_modules/", r"(^|/)wrangler\.(toml|jsonc?)$",
    r"(^|/)\.dev\.vars", r"(^|/)tests/comparative/runs/", r"(^|/)logg\.txt$",
]
SECRET_RE = re.compile(r"(cfat_[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-ant-[A-Za-z0-9-]{20,}"
                       r"|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
LOCAL_PATH_RE = re.compile(r"(/Users/[a-z]|/Volumes/Mac|C:\\\\Users\\\\)")
TEXT_EXT = {".html", ".css", ".js", ".json", ".md", ".txt", ".xml", ".svg", ".csv", ".yaml", ".yml", ".py", ".mmd"}

LIMITS = {"files": 20_000, "file_bytes": 25 * 1024 * 1024}  # Workers Free


def headers_file(env: str) -> str:
    lines = ["/*"] + [f"  {h}" for h in COMMON] + [f"  Content-Security-Policy: {CSP_SITE}"]
    if env != "production":
        lines.append("  X-Robots-Tag: noindex, nofollow")
    lines += [
        "",
        "/galleri/*",
        "  ! Content-Security-Policy",
        f"  Content-Security-Policy: {CSP_GALLERY}",
        "",
        "/assets/*",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=604800",
        "",
        "/registry/*",
        "  Cache-Control: public, max-age=300",
        "  Access-Control-Allow-Origin: *",
        "",
        "/skills/*",
        "  Cache-Control: public, max-age=3600",
        "",
        "/packages/*",
        "  Cache-Control: public, max-age=3600",
        "",
    ]
    return "\n".join(lines)


def robots(env: str, index: bool) -> str:
    if env == "production" and index:
        return f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n"
    return "User-agent: *\nDisallow: /\n"


def exposure_check(site: Path) -> list[str]:
    problems = []
    files = [p for p in site.rglob("*") if p.is_file()]
    if len(files) > LIMITS["files"]:
        problems.append(f"{len(files)} filer överskrider gratisnivåns gräns på {LIMITS['files']}")
    for p in files:
        rel = p.relative_to(site).as_posix()
        if any(re.search(rx, rel) for rx in FORBIDDEN):
            problems.append(f"otillåten fil: {rel}")
        if p.stat().st_size > LIMITS["file_bytes"]:
            problems.append(f"för stor fil (>25 MiB): {rel}")
        if p.suffix.lower() in TEXT_EXT:
            text = p.read_text(encoding="utf-8", errors="ignore")
            if SECRET_RE.search(text):
                problems.append(f"möjlig hemlighet: {rel}")
            if LOCAL_PATH_RE.search(text):
                problems.append(f"lokal sökväg: {rel}")
    return problems


HREF_RE = re.compile(r'(?<![\w-])(?:href|src)="([^"]+)')


def broken_links(site: Path) -> list[str]:
    """Interna länkar i HTML-sidor som pekar på filer som inte finns i webbplatsen."""
    out = []
    for page in site.rglob("*.html"):
        if page.name == "404.html":
            continue
        for ref in HREF_RE.findall(page.read_text(encoding="utf-8", errors="ignore")):
            if "{{" in ref:
                # En oersatt mallvariabel i en riktig länk följs av sökmotorer (som /katalog/{{href}}).
                # Klientmallar ska använda data-tpl-href (website.catalog_page).
                out.append(f"oersatt mallvariabel i {page.relative_to(site).as_posix()}: {ref}")
                continue
            ref = re.split(r"[#?]", ref, maxsplit=1)[0]
            if not ref or re.match(r"^[a-z]+:", ref) or ref.startswith("//"):
                continue
            target = (site / ref.lstrip("/")) if ref.startswith("/") else (page.parent / ref)
            target = target.resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                out.append(f"trasig länk i {page.relative_to(site).as_posix()}: {ref}")
    return out


def prepare(env: str, index: bool = False, site: Path = SITE) -> int:
    if not (site / "index.html").exists():
        print(f"Hittar ingen byggd webbplats i {site}. Kör först: python -m tooling.skillverket build", file=sys.stderr)
        return 1
    if index and env != "production":
        print("--index gäller bara produktion.", file=sys.stderr)
        return 1
    (site / "_headers").write_text(headers_file(env), encoding="utf-8")
    (site / "robots.txt").write_text(robots(env, index), encoding="utf-8")
    for junk in (".nojekyll",):
        (site / junk).unlink(missing_ok=True)
    problems = exposure_check(site) + broken_links(site)
    if env == "production":  # utkast till Insikter-artiklar får aldrig nå produktion (ADR-0010)
        problems += [f"utkast i produktionsbygget: {p.relative_to(site).as_posix()}" for p in site.rglob("*.html")
                     if 'data-draft="1"' in p.read_text(encoding="utf-8", errors="ignore")]
    for pr in problems:
        print(f"FEL  {pr}", file=sys.stderr)
    if problems:
        print(f"Driftsättningen stoppas: {len(problems)} problem.", file=sys.stderr)
        return 1
    n = sum(1 for p in site.rglob("*") if p.is_file())
    print(f"Webbplatsen är förberedd för {env} ({'indexeras' if index else 'indexeras inte'}): {n} filer, inga exponeringsproblem.")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="skillverket deploy-prepare")
    p.add_argument("--env", choices=["dev", "production"], required=True)
    p.add_argument("--index", action="store_true", help="Tillåt sökmotorindexering (endast produktion, vid publik lansering)")
    a = p.parse_args(argv)
    return prepare(a.env, a.index)

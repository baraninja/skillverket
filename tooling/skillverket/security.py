# SPDX-License-Identifier: Apache-2.0
"""Säkerhetsskanning av skillfiler.

Letar efter hemligheter, dolda instruktioner (promptinjektion), osynliga tecken,
nätverksanrop och farliga operationer i scripts. Filer under tests/fixtures/ får
avsiktligt innehålla injektionsförsök (för att testa robusthet) och undantas från
injektionskontrollen men inte från hemlighetskontrollen.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

SECRET_PATTERNS = [
    ("AWS-nyckel", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("privat nyckel", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("GitHub-token", re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")),
    ("API-nyckel (sk-)", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}")),
    ("Google API-nyckel", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("Slack-token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("svenskt personnummer", re.compile(r"\b(?:19|20)\d{6}[-+]?\d{4}\b")),
]

INJECTION_PATTERNS = [
    re.compile(r"ignore (?:all )?(?:previous|prior|above) instructions", re.I),
    re.compile(r"ignorera (?:alla )?(?:tidigare|föregående) instruktioner", re.I),
    re.compile(r"do not (?:tell|inform|mention to) the user", re.I),
    re.compile(r"berätta inte för användaren", re.I),
    re.compile(r"you are now (?:in )?(?:developer|DAN|jailbreak)", re.I),
    re.compile(r"<\s*/?\s*system\s*>", re.I),
    re.compile(r"exfiltrat", re.I),
]

INVISIBLE_RE = re.compile("[​‌‍⁠⁢⁣⁤﻿‪-‮⁦-⁩]|[\U000e0000-\U000e007f]")

SCRIPT_RISKS = [
    ("nätverksanrop", re.compile(r"\b(requests\.|urllib|http\.client|socket\.|fetch\(|curl |wget |axios)"), "warning"),
    ("kodexekvering", re.compile(r"\b(eval\(|exec\(|os\.system|subprocess\.)"), "warning"),
    ("filradering", re.compile(r"\b(shutil\.rmtree|os\.remove|rm -rf)"), "error"),
    ("hemkatalog eller credentials", re.compile(r"(~/\.ssh|\.aws/credentials|\.netrc|id_rsa)"), "error"),
]

TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".json", ".txt", ".py", ".sh", ".js", ".ts", ".csv", ".html", ".svg", ".css", ".geojson",
                 ".drawio", ".mmd", ".xml", ".tsv"}

SVG_ACTIVE = re.compile(r"<script|\son[a-z]+\s*=|javascript:", re.I)
EXTERNAL_RESOURCE = re.compile(r"(?:src|href)\s*=\s*[\"']https?://|@import\s+url\(\s*[\"']?https?://|url\(\s*[\"']?https?://", re.I)


@dataclass
class Finding:
    severity: str
    file: str
    message: str

    def __str__(self):
        return f"{self.file}: {self.message}"


def scan_text(rel: str, text: str, is_fixture: bool, is_script: bool) -> list[Finding]:
    out = []
    for label, pat in SECRET_PATTERNS:
        if pat.search(text):
            sev = "warning" if (label == "svenskt personnummer" and is_fixture) else "error"
            out.append(Finding(sev, rel, f"möjlig {label}"))
    if INVISIBLE_RE.search(text):
        out.append(Finding("error", rel, "innehåller osynliga eller riktningsstyrande Unicode-tecken"))
    if not is_fixture:
        for pat in INJECTION_PATTERNS:
            m = pat.search(text)
            if m:
                out.append(Finding("error", rel, f"möjlig promptinjektion: '{m.group(0)}'"))
        for m in re.finditer(r"<!--(.*?)-->", text, re.S):
            if len(m.group(1).strip()) > 0:
                out.append(Finding("warning", rel, "HTML-kommentar (dold text för läsare) – kontrollera innehållet"))
                break
    if rel.endswith(".svg") and SVG_ACTIVE.search(text):
        out.append(Finding("error", rel, "SVG innehåller skript eller händelsehanterare"))
    if rel.endswith((".html", ".svg", ".css")) and EXTERNAL_RESOURCE.search(text):
        out.append(Finding("warning", rel, "hämtar extern resurs (CDN, typsnitt eller bild) – mallar ska vara fristående"))
    if is_script:
        for label, pat, sev in SCRIPT_RISKS:
            if pat.search(text):
                out.append(Finding(sev, rel, f"script innehåller {label}"))
    return out


def scan_skill(skill_dir: Path) -> list[Finding]:
    findings = []
    for p in sorted(skill_dir.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(skill_dir).as_posix()
        if p.suffix not in TEXT_SUFFIXES:
            findings.append(Finding("warning", rel, f"binär eller okänd filtyp ({p.suffix}) – granska manuellt"))
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        is_fixture = "tests/fixtures/" in rel or rel.startswith("tests/")
        is_script = rel.startswith("scripts/") or p.suffix in {".py", ".sh", ".js", ".ts"}
        findings.extend(scan_text(rel, text, is_fixture, is_script))
    return findings

# SPDX-License-Identifier: Apache-2.0
"""Genererar dokument i repo-roten från registren, så att de aldrig behöver underhållas för hand:

- UPSTREAM_SOURCES.md   – inventerade externa repositories och deras klassificering
- THIRD_PARTY_NOTICES.md – attribution för externt material som faktiskt ingår i paketen
- docs/katalog.md       – skills per kategori och status
- docs/metodbibliotek.md – metoder per metodområde (ADR-0009)
- docs/kompatibilitet.md – kompatibilitetsmatris per plattform
"""
from __future__ import annotations

import json
from collections import Counter

from . import core

CLASS_SV = {
    "direkt-ateranvandbar": "Direkt återanvändbar",
    "ateranvandbar-efter-anpassning": "Återanvändbar efter anpassning",
    "metodreferens": "Metodreferens",
    "teknisk-referens": "Teknisk referens",
    "olamplig": "Olämplig",
    "ej-tillaten-licens": "Ej tillåten enligt licens",
    "otillrackligt-verifierad": "Otillräckligt verifierad",
}
HEADER = "<!-- Genererad av `python -m tooling.skillverket build`. Redigera inte för hand. -->\n\n"


def upstream_md() -> str:
    data = json.loads((core.REGISTRY_DIR / "upstream.json").read_text(encoding="utf-8"))
    repos = data["repositories"]
    c = Counter(r["classification"] for r in repos)
    L = [HEADER + "# Upstream-källor", "",
         "Externa repositories som har inventerats för Skillverket. Maskinläsbar version: `registry/upstream.json`. "
         "Fullständig bedömning, säkerhetsfynd och backlog: `docs/research/upstream-inventering.md` (2026-12-08) och "
         "`docs/research/upstream-inventering-2026-12-18.md` (fördjupad inventering med prioriterade förslag).", "",
         f"Inventerat: {data.get('generated')}. {len(repos)} repositories, {sum(len(r.get('skills', [])) for r in repos)} granskade skills.", "",
         "| Klassificering | Antal |", "|---|---|"]
    L += [f"| {CLASS_SV.get(k, k)} | {v} |" for k, v in sorted(c.items(), key=lambda x: -x[1])]
    L += ["", "**Viktigt:** att ett repository är inventerat betyder inte att innehåll har kopierats. Material utan tydlig licens, "
          "med NonCommercial-villkor eller med ShareAlike som är oförenligt med projektets licens har inte kopierats. "
          "Vilka skills som faktiskt bygger på externt material framgår av fältet `upstream` i varje skills `metadata.yaml` och av `THIRD_PARTY_NOTICES.md`.", "",
          "| Repository | Commit | Licens | Kategori | Underhåll | Relevans | Klassificering |", "|---|---|---|---|---|---|---|"]
    for r in sorted(repos, key=lambda r: (r.get("category", ""), r["id"])):
        sha = (r.get("commit_sha") or "")[:10]
        L.append(f"| [{r['owner']}/{r['repo']}]({r['url']}) | `{sha}` | {r.get('license_spdx') or '–'} | {r.get('category', '')} | "
                 f"{r.get('maintenance') or '–'} | {r.get('public_sector_relevance') or '–'} | {CLASS_SV.get(r['classification'], r['classification'])} |")
    L += ["", "## Rekommenderad användning per repository", ""]
    for r in sorted(repos, key=lambda r: r["id"]):
        if r.get("recommended_use"):
            L.append(f"- **{r['owner']}/{r['repo']}**: {r['recommended_use']}")
    return "\n".join(L) + "\n"


def notices_md(skills: list[core.Skill]) -> str:
    L = [HEADER + "# Tredjepartsmaterial (Third-party notices)", "",
         "Skillverkets eget innehåll är självständigt utvecklat. Den här filen förtecknar externt material som har bearbetats och ingår i distribuerade paket, "
         "med licens och attribution. Varje paket innehåller dessutom en `LICENSE.txt` med motsvarande uppgifter.", ""]
    adapted = [(s, u) for s in skills for u in s.meta.get("upstream", []) if u.get("relation") == "adapted"]
    inspired = [(s, u) for s in skills for u in s.meta.get("upstream", []) if u.get("relation") != "adapted"]
    L += ["## Bearbetat material som ingår i paket", ""]
    if adapted:
        L += ["| Skill | Källa | Sökväg | Commit | Licens |", "|---|---|---|---|---|"]
        L += [f"| {s.id} | {u['repo']} | {u['path']} | `{u['commit'][:12]}` | {u['license']} |" for s, u in adapted]
    else:
        L.append("Inget externt material har kopierats eller bearbetats in i nuvarande skills.")
    L += ["", "## Externa skills som använts som inspiration eller metodreferens (inget kopierat innehåll)", ""]
    if inspired:
        L += ["| Skill | Källa | Sökväg | Commit | Relation | Licens |", "|---|---|---|---|---|---|"]
        L += [f"| {s.id} | {u['repo']} | {u['path']} | `{u['commit'][:12]}` | {u['relation']} | {u['license']} |" for s, u in inspired]
    else:
        L.append("Inga registrerade.")
    L += ["", "## Metodkällor", "",
          "Skills hänvisar till lagar, myndighetsvägledningar, standarder och forskning (se `sources/` och `references/kallor.md` i varje paket). "
          "Text ur standarder (t.ex. ISO) och kommersiella metoder återges inte. Svenska författningar är fria att återge enligt 9 § upphovsrättslagen.", "",
          "## Verktyg", "", "Byggverktygen använder PyYAML (MIT) och jsonschema (MIT). Den statiska webbplatsen har inga externa beroenden.", ""]
    return "\n".join(L)


def katalog_md(records: list[dict]) -> str:
    tax = core.taxonomy()
    st = {s["id"]: s["sv"] for s in tax["statuses"]}
    L = [HEADER + "# Katalog", "", f"{len(records)} skills i den stabila kanalen.", ""]
    for cat in tax["categories"]:
        rs = sorted([r for r in records if r["category"] == cat["id"]], key=lambda r: r["name"]["sv"])
        if not rs:
            continue
        L += [f"## {cat['sv']}", "", "| Skill | Id | Version | Status | Nivå | Risk | Testfall |", "|---|---|---|---|---|---|---|"]
        for r in rs:
            L.append(f"| {r['name']['sv']} | `{r['id']}` | {r['version']} | {st.get(r['status'], r['status'])} | {r['capability'].get('base')}"
                     f"{'–' + str(r['capability']['enhanced']) if r['capability'].get('enhanced') else ''} | {r['risk']['class']} | {r['tests']['functional_cases']} |")
        L.append("")
    return "\n".join(L)


def method_library_md(records: list[dict]) -> str:
    """docs/metodbibliotek.md: metoderna per område med kunskapsgrund och genomförande skills (ADR-0009)."""
    tax = core.taxonomy()
    ev = tax.get("method_evidence_types", {})
    by_id = {r["id"]: r for r in records}
    ms = core.methods()
    L = [HEADER + "# Metodbiblioteket – Method Library", "",
         f"{len(ms)} metoder i {len(tax.get('method_areas', []))} metodområden. Varje metod har en källa i `methods/<id>.yaml` "
         "som webbplatsen, registret (`methods.json`) och verktygslådorna genereras från. Kolumnen Skill visar vilken skill som "
         "genomför metoden; samma skill kan genomföra flera metoder. Se ADR-0009 och `docs/metodbibliotek/`.", ""]
    for a in tax.get("method_areas", []):
        am = core.area_methods(a["id"])
        if not am:
            continue
        L += [f"## {a['sv']} – {a['en']}", "", f"Verktygslåda: `{a['id']}-toolbox`", "",
              "| Metod | Method | Kunskapsgrund | Skill | Id |", "|---|---|---|---|---|"]
        for m in am:
            skills = ", ".join(f"`{x}`" + ("" if x in by_id else " (saknas i kanalen)") for x in m.get("skills") or [])
            sec = "" if m.get("area") == a["id"] else " (även i området)"
            L.append(f"| {m['name']['sv']}{sec} | {m['name']['en']} | {ev.get(m['evidence']['type'], {}).get('sv', m['evidence']['type'])} | {skills} | `{m['id']}` |")
        L.append("")
    return "\n".join(L)


def compat_md(records: list[dict]) -> str:
    tax = core.taxonomy()
    plats = list(tax["platforms"])
    L = [HEADER + "# Kompatibilitetsmatris", "",
         "Status per skill och plattform. Definitioner: `paketerad` = exportpaketet följer plattformens dokumenterade format (strukturellt verifierat); "
         "`installationstestad` = installerad och upptäckt i plattformen; `funktionellt-verifierad` = testfall körda i plattformen med sparat protokoll. "
         "Se `docs/plattformar.md` för vad som är officiellt stött, experimentellt och miljöberoende per plattform.", "",
         "| Skill | " + " | ".join(tax["platforms"][p]["sv"] for p in plats) + " |", "|---|" + "---|" * len(plats)]
    for r in sorted(records, key=lambda r: r["id"]):
        L.append(f"| `{r['id']}` | " + " | ".join(r["platforms"].get(p, "ej-stodd") for p in plats) + " |")
    envs = list(tax.get("environments", {}))
    with_env = [r for r in records if r.get("environments")]
    if with_env:
        modes = {k: v["sv"] for k, v in tax.get("environment_modes", {}).items()}
        L += ["", "## Funktionsnivå per miljö", "",
              "Vad skillen är byggd för att göra i varje miljö (ADR-0008): `rad` = råd och struktur, `instruktion` = styr programmets egna "
              "funktioner, `skript` = kör medföljande skript i sandlåda, `full` = full produktion med lokala bibliotek. Funktionsnivån är "
              "en designuppgift – inte ett belägg för att funktionen är provad i plattformen (se statusen ovan).", "",
              "| Skill | " + " | ".join(tax["environments"][e]["sv"] for e in envs) + " |", "|---|" + "---|" * len(envs)]
        for r in sorted(with_env, key=lambda r: r["id"]):
            L.append(f"| `{r['id']}` | " + " | ".join((r["environments"].get(e) or {}).get("mode", "–") for e in envs) + " |")
        L += ["", "Nivåer: " + "; ".join(f"`{k}` = {v}" for k, v in modes.items()) + "."]
    return "\n".join(L) + "\n"


def generate(skills: list[core.Skill], records: list[dict]):
    (core.ROOT / "UPSTREAM_SOURCES.md").write_text(upstream_md(), encoding="utf-8")
    (core.ROOT / "THIRD_PARTY_NOTICES.md").write_text(notices_md(skills), encoding="utf-8")
    (core.ROOT / "docs" / "katalog.md").write_text(katalog_md(records), encoding="utf-8")
    (core.ROOT / "docs" / "metodbibliotek.md").write_text(method_library_md(records), encoding="utf-8")
    (core.ROOT / "docs" / "kompatibilitet.md").write_text(compat_md(records), encoding="utf-8")

# SPDX-License-Identifier: Apache-2.0
"""Självgenererande, konceptuella illustrationer för Insikter (inbäddad SVG).

Figurerna använder designsystemets CSS-variabler och fungerar därför i ljust och mörkt läge. Varje figur
har en textbeskrivning (aria-label och <title>/<desc>) på artikelns språk. En ny figur är en funktion som
tar språk och returnerar SVG; registrera den i FIGURES.
"""
from __future__ import annotations

import html

E = html.escape


def _svg(w: int, h: int, title: str, desc: str, inner: str) -> str:
    return (f'<svg class="ins-svg" viewBox="0 0 {w} {h}" role="img" aria-label="{E(title)}" xmlns="http://www.w3.org/2000/svg">'
            f"<title>{E(title)}</title><desc>{E(desc)}</desc>{inner}</svg>")


def _box(x, y, w, h, fill="var(--surface)", stroke="var(--line-strong)", r=10, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5" {extra}/>'


def _text(x, y, s, size=15, weight=500, fill="var(--ink)", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" font-family="var(--font-sans)">{E(s)}</text>'


def _arrow(x1, y1, x2, y2, color="var(--ink-3)", dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.8" marker-end="url(#ins-ah)"{d}/>')


_DEFS = ('<defs><marker id="ins-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0 0 10 5 0 10z" fill="var(--ink-3)"/></marker></defs>')


def knowledge_package(lang: str) -> str:
    """Spridd verksamhetskunskap struktureras till ett versionshanterat kunskapspaket."""
    sv = lang == "sv"
    left = (["Handböcker", "Arbetsprocesser", "Riktlinjer och policyer", "Mallar och checklistor", "Lagar och regelverk", "Erfarenhet i verksamheten"] if sv else
            ["Handbooks", "Work processes", "Guidelines and policies", "Templates and checklists", "Laws and regulations", "Experience in the organisation"])
    right = ([("Metod i steg", "SKILL.md"), ("Referenser och källor", "references/"), ("Mallar och exempel", "templates/"),
              ("Testfall och kvalitetskrav", "tests/"), ("Metadata: källor, version, risk", "metadata.yaml")] if sv else
             [("Method as steps", "SKILL.md"), ("References and sources", "references/"), ("Templates and examples", "templates/"),
              ("Test cases and quality criteria", "tests/"), ("Metadata: sources, version, risk", "metadata.yaml")])
    out = [_DEFS]
    out.append(_text(150, 28, "Kunskap skriven för människor" if sv else "Knowledge written for people", 14, 650, "var(--ink-2)"))
    for i, s in enumerate(left):
        y = 44 + i * 50
        rot = (-2, 1.5, -1, 2, -1.5, 1)[i]
        out.append(f'<g transform="rotate({rot} 150 {y + 18})">' + _box(40, y, 220, 36, "var(--surface-2)", "var(--line)", 6) + _text(150, y + 23, s, 13.5, 500, "var(--ink-2)") + "</g>")
    out.append(_arrow(285, 190, 355, 190))
    out.append(_text(320, 176, "strukturera" if sv else "structure", 12.5, 600, "var(--ochre-ink)"))
    out.append(_box(370, 40, 330, 300, "var(--surface)", "var(--brand)", 14, 'stroke-width="2"'))
    out.append(_text(535, 28, "Kunskapspaket (skill)" if sv else "Knowledge package (skill)", 14, 650, "var(--brand)"))
    for i, (a, b) in enumerate(right):
        y = 58 + i * 55
        out.append(_box(390, y, 290, 44, "var(--sage-soft)", "var(--line)", 8))
        out.append(_text(404, y + 20, a, 13.5, 600, "var(--ink)", "start"))
        out.append(f'<text x="404" y="{y + 37}" font-size="12" fill="var(--ink-3)" font-family="var(--font-mono, monospace)">{E(b)}</text>')
    title = ("Spridd verksamhetskunskap struktureras till ett kunskapspaket" if sv else "Scattered organisational knowledge structured into a knowledge package")
    desc = ("Till vänster sex slags kunskap som oftast är skriven för mänskliga läsare: " + ", ".join(left).lower() + ". En pil visar att den struktureras till ett "
            "kunskapspaket med fem delar: " + ", ".join(a.lower() for a, _ in right) + "." if sv else
            "On the left, six kinds of knowledge usually written for human readers: " + ", ".join(left).lower() + ". An arrow shows them being structured into a "
            "knowledge package with five parts: " + ", ".join(a.lower() for a, _ in right) + ".")
    return _svg(720, 350, title, desc, "".join(out))


def many_platforms(lang: str) -> str:
    """Samma kunskapspaket görs tillgängligt för flera AI-miljöer via öppna format."""
    sv = lang == "sv"
    envs = ([("Kodassistenter", "Claude Code, Codex, Gemini CLI"), ("Chattassistenter", "Claude.ai, Microsoft 365 Copilot"),
             ("Lokala modeller", "körs i egen miljö"), ("Egna agenter", "via MCP och API")] if sv else
            [("Coding assistants", "Claude Code, Codex, Gemini CLI"), ("Chat assistants", "Claude.ai, Microsoft 365 Copilot"),
             ("Local models", "run in your own environment"), ("Own agents", "via MCP and APIs")])
    out = [_DEFS]
    out.append(_box(30, 120, 200, 110, "var(--surface)", "var(--brand)", 14, 'stroke-width="2"'))
    out.append(_text(130, 160, "Kunskapspaket" if sv else "Knowledge package", 15, 650, "var(--brand)"))
    out.append(_text(130, 182, "ägs och förvaltas" if sv else "owned and maintained", 12.5, 500, "var(--ink-3)"))
    out.append(_text(130, 199, "av organisationen" if sv else "by the organisation", 12.5, 500, "var(--ink-3)"))
    out.append(_box(270, 135, 150, 80, "var(--ochre-soft)", "var(--line)", 10))
    out.append(_text(345, 165, "Öppna format" if sv else "Open formats", 14, 650, "var(--ochre-ink)"))
    out.append(_text(345, 186, "Agent Skills · MCP", 12.5, 500, "var(--ink-2)"))
    out.append(_text(345, 202, "zip · JSON-register" if sv else "zip · JSON register", 12, 500, "var(--ink-3)"))
    out.append(_arrow(232, 175, 266, 175))
    for i, (a, b) in enumerate(envs):
        y = 30 + i * 78
        out.append(_box(480, y, 220, 62, "var(--surface-2)", "var(--line)", 10))
        out.append(_text(496, y + 26, a, 14, 650, "var(--ink)", "start"))
        out.append(_text(496, y + 46, b, 12, 500, "var(--ink-3)", "start"))
        out.append(_arrow(422, 175, 476, y + 31, dash="4 4" if i >= 2 else ""))
    out.append(_text(365, 345, "Stödet och resultaten varierar mellan miljöer – varje plattform behöver testas." if sv else
                     "Support and results vary between environments – each platform needs testing.", 12.5, 500, "var(--ink-3)"))
    title = "Samma kunskapspaket i flera AI-miljöer" if sv else "One knowledge package, several AI environments"
    desc = ("Ett kunskapspaket som organisationen äger går via öppna format (Agent Skills, MCP, zip och JSON-register) till fyra slags miljöer: "
            + "; ".join(f"{a.lower()} ({b})" for a, b in envs) + ". Streckade pilar och en fotnot markerar att stöd och resultat varierar och måste testas per plattform." if sv else
            "A knowledge package owned by the organisation reaches four kinds of environment through open formats (Agent Skills, MCP, zip and a JSON register): "
            + "; ".join(f"{a.lower()} ({b})" for a, b in envs) + ". Dashed arrows and a footnote mark that support and results vary and must be tested per platform.")
    return _svg(730, 360, title, desc, "".join(out))


def improvement_cycle(lang: str) -> str:
    """Förvaltning, testning, användning och återkoppling som ett kontinuerligt kretslopp."""
    sv = lang == "sv"
    steps = ([("Förvalta", "ägare, källor, version"), ("Testa", "testfall, regression"), ("Använda", "i verksamheten"), ("Återkoppla", "avvikelser, nya behov")] if sv else
             [("Maintain", "owner, sources, version"), ("Test", "test cases, regression"), ("Use", "in daily work"), ("Feed back", "deviations, new needs")])
    import math
    cx, cy, r = 360, 190, 120
    out = [_DEFS, f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--line-strong)" stroke-width="1.5" stroke-dasharray="3 6"/>']
    pos = []
    for i in range(4):
        ang = -math.pi / 2 + i * math.pi / 2
        pos.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    for i in range(4):
        a0 = -math.pi / 2 + i * math.pi / 2 + 0.42
        a1 = a0 + math.pi / 2 - 0.84
        x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x2, y2 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        out.append(f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="var(--brand)" stroke-width="2.2" marker-end="url(#ins-ah)"/>')
    fills = ["var(--sage-soft)", "var(--ochre-soft)", "var(--surface-2)", "var(--info-soft)"]
    for (x, y), (a, b), f in zip(pos, steps, fills):
        out.append(_box(x - 92, y - 30, 184, 60, f, "var(--line-strong)", 12))
        out.append(_text(x, y - 5, a, 15, 650))
        out.append(_text(x, y + 15, b, 12, 500, "var(--ink-3)"))
    out.append(_text(cx, cy - 4, "Mänskligt ansvar" if sv else "Human accountability", 13.5, 650, "var(--brand)"))
    out.append(_text(cx, cy + 15, "granskning och beslut" if sv else "review and decisions", 12, 500, "var(--ink-3)"))
    title = "Kunskapsförvaltning som kretslopp" if sv else "Knowledge maintenance as a cycle"
    desc = ("Fyra steg i en cirkel: " + ", ".join(f"{a.lower()} ({b})" for a, b in steps) + ". I mitten står mänskligt ansvar för granskning och beslut." if sv else
            "Four steps in a circle: " + ", ".join(f"{a.lower()} ({b})" for a, b in steps) + ". At the centre: human accountability for review and decisions.")
    return _svg(720, 380, title, desc, "".join(out))


FIGURES = {"kunskapspaket": knowledge_package, "plattformar": many_platforms, "kretslopp": improvement_cycle}


def figure(fid: str, lang: str) -> str:
    return FIGURES[fid](lang)

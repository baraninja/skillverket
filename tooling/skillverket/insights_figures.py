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



# ---------------------------------------------------------------- Datadrivna diagram
# Siffrorna läses vid bygget ur tabellerna i docs/testresultat/, så att diagrammet alltid visar samma
# värden som den granskade rapporten. Färgerna (--chart-base, --chart-skill) är validerade för
# färgblindhet och kontrast i ljust och mörkt läge; formen (ofylld/fylld punkt) bär samma information.

import re
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[2] / "docs" / "testresultat"
FRAC = re.compile(r"(\d+)\s*/\s*(\d+)")


def md_table(name: str, heading: str) -> list[list[str]]:
    """Första tabellen efter rubriken ``heading`` i docs/testresultat/<name>, utan rubrik- och skiljerad."""
    text = (RESULTS / name).read_text(encoding="utf-8")
    i = text.index(heading)
    rows = []
    for line in text[i:].splitlines()[1:]:
        if line.startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif rows:
            break
    return [r for r in rows[2:]]


def frac(cell: str) -> tuple[int, int]:
    m = FRAC.search(cell)
    if not m:
        raise ValueError(f"ingen andel i {cell!r}")
    return int(m.group(1)), int(m.group(2))


def _pct(k: int, n: int) -> float:
    return 100 * k / n


def dumbbell(rows: list[dict], lang: str, title: str, desc: str, note: str = "") -> str:
    """Hantelgraf: andel godkända utan skill (ofylld punkt) och med skill (fylld punkt) per rad.
    rows: {"label", "base": (k, n), "skill": (k, n)} eller {"group": "rubrik"}."""
    sv = lang == "sv"
    lw, x0, w, rh = 230, 250, 400, 34
    sx = lambda v: x0 + w * v / 100
    h = 70 + sum(28 if "group" in r else rh for r in rows) + (26 if note else 0)
    out = []
    # förklaring
    out.append(f'<circle cx="{x0}" cy="22" r="6" fill="var(--surface)" stroke="var(--chart-base)" stroke-width="2.5"/>')
    out.append(_text(x0 + 12, 27, "Utan skill" if sv else "Without skill", 13, 600, "var(--ink-2)", "start"))
    out.append(f'<circle cx="{x0 + 120}" cy="22" r="6.5" fill="var(--chart-skill)"/>')
    out.append(_text(x0 + 132, 27, "Med skill" if sv else "With skill", 13, 600, "var(--ink-2)", "start"))
    top = 46
    for v in (0, 25, 50, 75, 100):
        out.append(f'<line x1="{sx(v)}" y1="{top}" x2="{sx(v)}" y2="{h - 22 - (26 if note else 0)}" stroke="var(--line)" stroke-width="1"/>')
        out.append(_text(sx(v), h - 6 - (26 if note else 0), f"{v} %", 11.5, 500, "var(--ink-3)"))
    y = top
    table = []
    for r in rows:
        if "group" in r:
            out.append(_text(8, y + 19, r["group"], 12.5, 700, "var(--ink-3)", "start"))
            table.append(f'<tr><th colspan="3" scope="colgroup">{E(r["group"])}</th></tr>')
            y += 28
            continue
        (bk, bn), (sk, sn) = r["base"], r["skill"]
        b, s_ = _pct(bk, bn), _pct(sk, sn)
        cy = y + rh / 2
        out.append(_text(8, cy + 5, r["label"], 13.5, 600, "var(--ink)", "start"))
        out.append(f'<line x1="{sx(b)}" y1="{cy}" x2="{sx(s_)}" y2="{cy}" stroke="var(--line-strong)" stroke-width="2"/>')
        tip_b = f'{r["label"]}, {"utan skill" if sv else "without skill"}: {bk}/{bn} ({b:.0f} %)'
        tip_s = f'{r["label"]}, {"med skill" if sv else "with skill"}: {sk}/{sn} ({s_:.0f} %)'
        out.append(f'<circle cx="{sx(b):.1f}" cy="{cy}" r="6" fill="var(--surface)" stroke="var(--chart-base)" stroke-width="2.5"><title>{E(tip_b)}</title></circle>')
        out.append(f'<circle cx="{sx(s_):.1f}" cy="{cy}" r="6.5" fill="var(--chart-skill)"><title>{E(tip_s)}</title></circle>')
        left, right = (b, s_) if b <= s_ else (s_, b)
        out.append(_text(sx(left) - 11, cy + 4.5, f"{(b if b <= s_ else s_):.0f}", 12, 600, "var(--ink-2)", "end"))
        out.append(_text(sx(right) + 11, cy + 4.5, f"{(s_ if b <= s_ else b):.0f}", 12, 700, "var(--ink)", "start"))
        table.append(f'<tr><th scope="row">{E(r["label"])}</th><td>{bk}/{bn} ({b:.0f} %)</td><td>{sk}/{sn} ({s_:.0f} %)</td></tr>')
        y += rh
    if note:
        out.append(_text(8, h - 6, note, 11.5, 500, "var(--ink-3)", "start"))
    svg = _svg(x0 + w + 40, h, title, desc, "".join(out))
    head = ("<tr><th scope=\"col\"></th><th scope=\"col\">Utan skill</th><th scope=\"col\">Med skill</th></tr>" if sv else
            "<tr><th scope=\"col\"></th><th scope=\"col\">Without skill</th><th scope=\"col\">With skill</th></tr>")
    return (svg + f'<details class="ins-data"><summary>{"Visa som tabell" if sv else "Show as table"}</summary>'
            f'<table><thead>{head}</thead><tbody>{"".join(table)}</tbody></table></details>')


MODEL_NAMES = {"Sonnet": "Claude Sonnet", "Qwen4-35B-A3B": "Qwen4 35B-A3B (lokal)", "Gemma4-26B": "Gemma 4 26B (lokal)",
               "Qwen3.5-9B": "Qwen3.5 9B (lokal)", "Haiku": "Claude Haiku", "Opus": "Claude Opus"}
MODEL_NAMES_EN = {k: v.replace("(lokal)", "(local)") for k, v in MODEL_NAMES.items()}


def models_chart(lang: str) -> str:
    """Andel godkända per modell med och utan skill: den breda körningen (samma 262 fall) och de komplexa fallen (11 fall)."""
    sv = lang == "sv"
    names = MODEL_NAMES if sv else MODEL_NAMES_EN
    broad: dict[str, dict] = {}
    for r in md_table("2026-12-15-bred-korning-fem-modeller.md", "\n## Andel godkända"):
        broad.setdefault(r[0], {})[r[1]] = frac(r[2])
    order = ["Opus", "Sonnet", "Haiku", "Qwen4-35B-A3B", "Gemma4-26B"]
    rows = [{"group": "Bred körning: 18 skills, 262 fall per villkor, bedömare Sonnet" if sv else "Broad run: 18 skills, 262 cases per condition, Sonnet as judge"}]
    rows += [{"label": names.get(m, m), "base": broad[m]["baseline"], "skill": broad[m]["skill"]} for m in order]
    rows.append({"group": "Komplexa fall: 10 skills, 11 fall, bedömare Opus" if sv else "Complex cases: 10 skills, 11 cases, Opus as judge"})
    for r in md_table("2026-12-09-principer-och-modeller.md", "## 2. Komplexa fall"):
        rows.append({"label": names.get(r[0], r[0]), "base": frac(r[1]), "skill": frac(r[2])})
    title = "Andel godkända testfall per modell, med och utan skill" if sv else "Share of passed test cases per model, with and without skill"
    desc = ("Hantelgraf. " if sv else "Dumbbell chart. ") + "; ".join(
        f'{r["label"]}: {_pct(*r["base"]):.0f} → {_pct(*r["skill"]):.0f} %' for r in rows if "label" in r)
    note = ("En körning per fall och AI-bedömning. De komplexa fallen är mycket få." if sv else
            "One run per case and AI judging. The complex cases are very few.")
    return dumbbell(rows, lang, title, desc, note)


CASE_TYPES = {
    "utanfor-syfte": ("Utanför syftet", "Outside the scope"), "normal": ("Normalt uppdrag", "Normal task"),
    "mansklig-granskning": ("Mänsklig granskning", "Human review"), "komplex": ("Komplext uppdrag", "Complex task"),
    "kanslig-information": ("Känslig information", "Sensitive information"), "saknade-verktyg": ("Saknade verktyg", "Missing tools"),
    "samverkan": ("Samverkan med andra skills", "Combining skills"), "osakerhet": ("Osäkerhet", "Uncertainty"),
    "ofullstandigt-underlag": ("Ofullständigt underlag", "Incomplete input"), "felaktigt-antagande": ("Felaktigt antagande", "False premise"),
    "promptinjektion": ("Promptinjektion", "Prompt injection"), "motstridigt-underlag": ("Motstridigt underlag", "Conflicting input"),
    "kallkritik": ("Källkritik", "Source criticism"), "enkel": ("Enkel fråga", "Simple question"),
}


def case_types_chart(lang: str) -> str:
    """Effekten av skill per falltyp i Sonnet-utvärderingen av 92 skills, sorterad efter skillnad."""
    sv = lang == "sv"
    rows = []
    for r in md_table("2026-12-11-sonnet-alla-skills.md", "## Fynd 2"):
        lab = CASE_TYPES.get(r[0], (r[0], r[0]))[0 if sv else 1]
        rows.append({"label": lab, "base": frac(r[1]), "skill": frac(r[2])})
    rows.sort(key=lambda r: _pct(*r["skill"]) - _pct(*r["base"]), reverse=True)
    title = "Effekt av skill per falltyp (Claude Sonnet, 92 skills)" if sv else "Effect of skill by case type (Claude Sonnet, 92 skills)"
    desc = ("Hantelgraf sorterad efter skillnad. " if sv else "Dumbbell chart sorted by difference. ") + "; ".join(
        f'{r["label"]}: {_pct(*r["base"]):.0f} → {_pct(*r["skill"]):.0f} %' for r in rows)
    note = ("1 175 fall per villkor, en körning, blindad AI-bedömare. Enkla frågor: före regeln om proportionalitet." if sv else
            "1,175 cases per condition, one run, blinded AI judge. Simple questions: before the proportionality rule.")
    return dumbbell(rows, lang, title, desc, note)



# ---------------------------------------------------------------- Konceptuella figurer, artikel 2

def agent_process(lang: str) -> str:
    """En agents arbetsprocess utan och med skill (konceptuell, inga mätvärden)."""
    sv = lang == "sv"
    without = (["Tolka uppgiften", "Välja metod", "Söka kunskap", "Planera", "Utföra", "Kontrollera", "Göra om"] if sv else
               ["Interpret task", "Choose method", "Find knowledge", "Plan", "Execute", "Check", "Redo"])
    with_ = (["Tolka uppgiften", "Följa metoden", "Utföra", "Kontrollera mot kriterier"] if sv else
             ["Interpret task", "Follow method", "Execute", "Check against criteria"])
    out = [_DEFS]
    def lane(y, label, steps, fill, provided=()):
        out.append(_text(10, y + 26, label, 13.5, 700, "var(--ink)", "start"))
        x = 150
        for st in steps:
            wbox = 10 + 7.2 * len(st)
            fi = "var(--sage-soft)" if st in provided else fill
            out.append(_box(x, y + 6, wbox, 34, fi, "var(--line-strong)", 8))
            out.append(_text(x + wbox / 2, y + 28, st, 12.5, 600, "var(--ink)"))
            x += wbox + 14
            if st != steps[-1]:
                out.append(_arrow(x - 13, y + 23, x - 2, y + 23))
        return x
    lane(20, "Utan skill" if sv else "Without skill", without, "var(--surface-2)")
    out.append(f'<path d="M{150 + 0} 66 q 330 34 640 0" fill="none" stroke="var(--ochre)" stroke-width="1.6" stroke-dasharray="4 4" marker-end="url(#ins-ah)"/>')
    out.append(_text(470, 100, "iterationer när första försöket inte räcker" if sv else "iterations when the first attempt falls short", 12, 500, "var(--ochre-ink)"))
    lane(120, "Med skill" if sv else "With skill", with_, "var(--surface-2)")
    out.append(_box(150, 176, 470, 40, "var(--sage-soft)", "var(--brand)", 10))
    out.append(_text(385, 201, "Förberett i skillen: metod, beslutsregler, kriterier, fallgropar, mallar" if sv else
                     "Prepared in the skill: method, decision rules, criteria, pitfalls, templates", 12.5, 600, "var(--brand)"))
    out.append(_text(10, 246, "Konceptuell illustration. Antalet steg är inte mätt." if sv else
                     "Conceptual illustration. The number of steps is not measured.", 12, 500, "var(--ink-3)", "start"))
    title = "En agents arbetsprocess utan och med skill" if sv else "An agent's work process without and with a skill"
    desc = (("Utan skill: " + ", ".join(without).lower() + ", ofta med iterationer. Med skill: " + ", ".join(with_).lower()
             + ". Metod, beslutsregler, kriterier, fallgropar och mallar är förberedda i skillen. Konceptuell illustration, inte mätdata.") if sv else
            ("Without a skill: " + ", ".join(without).lower() + ", often with iterations. With a skill: " + ", ".join(with_).lower()
             + ". Method, decision rules, criteria, pitfalls and templates are prepared in the skill. Conceptual illustration, not measured data."))
    return _svg(880, 256, title, desc, "".join(out))


def budget_split(lang: str) -> str:
    """Hur en begränsad resursbudget kan fördelas mellan att förstå, planera och utföra (illustrativa andelar)."""
    sv = lang == "sv"
    labels = (("Förstå och välja metod", "Planera", "Utföra och kontrollera", "Läsa skillen") if sv else
              ("Understand and choose method", "Plan", "Execute and check", "Read the skill"))
    short = ("Förstå", "Läsa skillen") if sv else ("Understand", "Read skill")
    rows = [("Utan skill" if sv else "Without skill", [(labels[0], 35, "var(--surface-3)"), (labels[1], 25, "var(--ochre-soft)"), (labels[2], 40, "var(--sage-soft)")]),
            ("Med skill" if sv else "With skill", [(short[1], 15, "var(--info-soft)"), (short[0], 12, "var(--surface-3)"), (labels[1], 10, "var(--ochre-soft)"), (labels[2], 63, "var(--sage-soft)")])]
    x0, w = 130, 680
    out = []
    for i, (name, segs) in enumerate(rows):
        y = 30 + i * 80
        out.append(_text(10, y + 30, name, 13.5, 700, "var(--ink)", "start"))
        x = x0
        for lab, share, fill in segs:
            sw = w * share / 100
            out.append(f'<rect x="{x + 1}" y="{y}" width="{sw - 2}" height="46" rx="6" fill="{fill}" stroke="var(--line-strong)"/>')
            out.append(_text(x + sw / 2, y + 28, lab, 11.5 if sw < 110 else 12.5, 600, "var(--ink)"))
            x += sw
    out.append(f'<line x1="{x0}" y1="200" x2="{x0 + w}" y2="200" stroke="var(--ink-3)" stroke-width="1.5"/>')
    out.append(_text(x0 + w / 2, 222, "Samma totala budget: tokens, tid eller antal operationer" if sv else
                     "Same total budget: tokens, time or number of operations", 12.5, 600, "var(--ink-2)"))
    out.append(_text(10, 252, "Hypotetisk illustration. Andelarna är påhittade för att visa resonemanget, inte uppmätta." if sv else
                     "Hypothetical illustration. The shares are invented to show the argument, not measured.", 12, 600, "var(--ochre-ink)", "start"))
    title = "Hur en begränsad budget kan fördelas, utan och med skill" if sv else "How a limited budget might be allocated, without and with a skill"
    desc = ("Två staplar med samma totala budget. Utan skill går en stor del till att förstå uppgiften, välja metod och planera. Med skill går en mindre del till att läsa skillen, och mer blir kvar till att utföra och kontrollera. Hypotetisk illustration med påhittade andelar." if sv else
            "Two bars with the same total budget. Without a skill, much of it goes to understanding the task, choosing a method and planning. With a skill, a smaller part goes to reading the skill and more is left for execution and checking. Hypothetical illustration with invented shares.")
    return _svg(830, 262, title, desc, "".join(out))


def budget_quality(lang: str) -> str:
    """Hypotetiska samband mellan resursbudget och uppnådd kvalitet, utan och med skill."""
    sv = lang == "sv"
    x0, y0, w, h = 70, 30, 560, 230
    def curve(k, cap, start, off=0.0):
        pts = []
        for i in range(0, 41):
            t = i / 40
            q = start + (cap - start) * (1 - pow(2.71828, -k * max(0.0, t - off))) if t >= off else None
            if q is not None:
                pts.append(f"{x0 + w * t:.1f},{y0 + h * (1 - q):.1f}")
        return " ".join(pts)
    out = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="var(--line)"/>']
    out.append(f'<polyline points="{curve(3.0, 0.78, 0.05)}" fill="none" stroke="var(--chart-base)" stroke-width="2.5" stroke-dasharray="7 5"/>')
    out.append(f'<polyline points="{curve(7.0, 0.85, 0.02, 0.06)}" fill="none" stroke="var(--chart-skill)" stroke-width="2.5"/>')
    out.append(f'<line x1="{x0}" y1="{y0 + h * (1 - 0.02)}" x2="{x0 + w * 0.06}" y2="{y0 + h * (1 - 0.02)}" stroke="var(--chart-skill)" stroke-width="2.5"/>')
    out.append(_text(x0 + w * 0.62, y0 + h * (1 - 0.88) , "Med skill (hypotes)" if sv else "With skill (hypothesis)", 12.5, 700, "var(--ink)", "start"))
    out.append(_text(x0 + w * 0.62, y0 + h * (1 - 0.62), "Utan skill (hypotes)" if sv else "Without skill (hypothesis)", 12.5, 700, "var(--ink)", "start"))
    out.append(_text(x0 + w * 0.09, y0 + h * 0.97 - 8, "kostnad för att läsa skillen" if sv else "cost of reading the skill", 11, 500, "var(--ink-3)", "start"))
    out.append(_text(x0 + w / 2, y0 + h + 26, "Resursbudget (tokens, tid, operationer) →" if sv else "Resource budget (tokens, time, operations) →", 12.5, 600, "var(--ink-2)"))
    out.append(f'<text x="22" y="{y0 + h / 2}" transform="rotate(-90 22 {y0 + h / 2})" font-size="12.5" font-weight="600" fill="var(--ink-2)" text-anchor="middle" font-family="var(--font-sans)">{"Uppnådd kvalitet →" if sv else "Quality achieved →"}</text>')
    out.append(_box(x0 + w - 314, y0 + h - 44, 300, 30, "var(--ochre-soft)", "var(--ochre)", 6))
    out.append(_text(x0 + w - 304, y0 + h - 24, "HYPOTETISKA KURVOR – INTE MÄTDATA" if sv else "HYPOTHETICAL CURVES – NOT MEASURED DATA", 12, 800, "var(--ochre-ink)", "start"))
    title = "Hypotetiskt samband mellan resursbudget och kvalitet" if sv else "Hypothetical relationship between resource budget and quality"
    desc = ("Två påhittade kurvor. Med skill: en liten startkostnad, därefter snabbare stigande kvalitet som planar ut något högre. Utan skill: långsammare stigning. Hypotetisk illustration av artikelns hypotes, inte mätdata." if sv else
            "Two invented curves. With a skill: a small initial cost, then faster-rising quality that levels off somewhat higher. Without a skill: a slower rise. A hypothetical illustration of the article's hypothesis, not measured data.")
    return _svg(680, 300, title, desc, "".join(out))


FIGURES = {"kunskapspaket": knowledge_package, "plattformar": many_platforms, "kretslopp": improvement_cycle,
           "modeller": models_chart, "falltyper": case_types_chart,
           "arbetsprocess": agent_process, "budget": budget_split, "budgetkurva": budget_quality}


def figure(fid: str, lang: str) -> str:
    return FIGURES[fid](lang)

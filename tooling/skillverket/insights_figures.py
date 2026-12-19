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
    """Spridd verksamhetskunskap struktureras till ett versionshanterat kunskapsunderlag."""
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
    out.append(_text(535, 28, "Kunskapsunderlag (skill)" if sv else "Knowledge resource (skill)", 14, 650, "var(--brand)"))
    for i, (a, b) in enumerate(right):
        y = 58 + i * 55
        out.append(_box(390, y, 290, 44, "var(--sage-soft)", "var(--line)", 8))
        out.append(_text(404, y + 20, a, 13.5, 600, "var(--ink)", "start"))
        out.append(f'<text x="404" y="{y + 37}" font-size="12" fill="var(--ink-3)" font-family="var(--font-mono, monospace)">{E(b)}</text>')
    title = ("Spridd verksamhetskunskap struktureras till ett kunskapsunderlag" if sv else "Scattered organisational knowledge structured into a knowledge resource")
    desc = ("Till vänster sex slags kunskap som oftast är skriven för mänskliga läsare: " + ", ".join(left).lower() + ". En pil visar att den struktureras till ett "
            "kunskapsunderlag med fem delar: " + ", ".join(a.lower() for a, _ in right) + "." if sv else
            "On the left, six kinds of knowledge usually written for human readers: " + ", ".join(left).lower() + ". An arrow shows them being structured into a "
            "knowledge package with five parts: " + ", ".join(a.lower() for a, _ in right) + ".")
    return _svg(720, 350, title, desc, "".join(out))


def many_platforms(lang: str) -> str:
    """Samma kunskapsunderlag görs tillgängligt för flera AI-miljöer via öppna format."""
    sv = lang == "sv"
    envs = ([("Kodassistenter", "Claude Code, Codex, Gemini CLI"), ("Chattassistenter", "Claude.ai, Microsoft 365 Copilot"),
             ("Lokala modeller", "körs i egen miljö"), ("Egna agenter", "via MCP och API")] if sv else
            [("Coding assistants", "Claude Code, Codex, Gemini CLI"), ("Chat assistants", "Claude.ai, Microsoft 365 Copilot"),
             ("Local models", "run in your own environment"), ("Own agents", "via MCP and APIs")])
    out = [_DEFS]
    out.append(_box(30, 120, 200, 110, "var(--surface)", "var(--brand)", 14, 'stroke-width="2"'))
    out.append(_text(130, 160, "Kunskapsunderlag" if sv else "Knowledge resource", 15, 650, "var(--brand)"))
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
    title = "Samma kunskapsunderlag i flera AI-miljöer" if sv else "One knowledge resource, several AI environments"
    desc = ("Ett kunskapsunderlag som organisationen äger går via öppna format (Agent Skills, MCP, zip och JSON-register) till fyra slags miljöer: "
            + "; ".join(f"{a.lower()} ({b})" for a, b in envs) + ". Streckade pilar och en fotnot markerar att stöd och resultat varierar och måste testas per plattform." if sv else
            "A knowledge resource owned by the organisation reaches four kinds of environment through open formats (Agent Skills, MCP, zip and a JSON register): "
            + "; ".join(f"{a.lower()} ({b})" for a, b in envs) + ". Dashed arrows and a footnote mark that support and results vary and must be tested per platform.")
    return _svg(730, 360, title, desc, "".join(out))


def improvement_cycle(lang: str) -> str:
    """Förvaltning, testning, användning och återkoppling som ett kontinuerligt kretslopp."""
    sv = lang == "sv"
    steps = ([("Förvalta", "ägare, källor, version"), ("Testa", "testfall, regression"), ("Använda", "i verksamheten"), ("Återkoppla", "avvikelser, nya behov")] if sv else
             [("Maintain", "owner, sources, version"), ("Test", "test cases, regression"), ("Use", "in daily work"), ("Feed back", "deviations, new needs")])
    import math
    cx, cy, r = 360, 225, 165
    out = [_DEFS, f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--line-strong)" stroke-width="1.5" stroke-dasharray="3 6"/>']
    pos = []
    for i in range(4):
        ang = -math.pi / 2 + i * math.pi / 2
        pos.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    for i in range(4):
        # Rutorna överst och nederst är breda, rutorna på sidorna låga: pilarna börjar och slutar utanför dem.
        g0, g1 = (0.64, 0.3) if i % 2 == 0 else (0.3, 0.64)
        a0 = -math.pi / 2 + i * math.pi / 2 + g0
        a1 = -math.pi / 2 + (i + 1) * math.pi / 2 - g1
        x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x2, y2 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        out.append(f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="var(--brand)" stroke-width="2.2" marker-end="url(#ins-ah)"/>')
    fills = ["var(--sage-soft)", "var(--ochre-soft)", "var(--surface-2)", "var(--info-soft)"]
    for (x, y), (a, b), f in zip(pos, steps, fills):
        out.append(_box(x - 85, y - 30, 170, 60, f, "var(--line-strong)", 12))
        out.append(_text(x, y - 5, a, 15, 650))
        out.append(_text(x, y + 15, b, 12, 500, "var(--ink-3)"))
    out.append(_text(cx, cy - 4, "Mänskligt ansvar" if sv else "Human accountability", 13.5, 650, "var(--brand)"))
    out.append(_text(cx, cy + 15, "granskning och beslut" if sv else "review and decisions", 12, 500, "var(--ink-3)"))
    title = "Kunskapsförvaltning som kretslopp" if sv else "Knowledge maintenance as a cycle"
    desc = ("Fyra steg i en cirkel: " + ", ".join(f"{a.lower()} ({b})" for a, b in steps) + ". I mitten står mänskligt ansvar för granskning och beslut." if sv else
            "Four steps in a circle: " + ", ".join(f"{a.lower()} ({b})" for a, b in steps) + ". At the centre: human accountability for review and decisions.")
    return _svg(720, 450, title, desc, "".join(out))



def fact_anatomy(lang: str) -> str:
    """En uppgift i ett kunskapspaket: påståendet och de fyra slags uppgifter som följer med det."""
    sv = lang == "sv"
    claim = ("Sjuksköterskor med utländsk examen som håller på att bli" if sv else "Nurses with a foreign degree who are becoming licensed in")
    claim2 = ("legitimerade i Sverige: lönekravet är 75 % av medianlönen." if sv else "Sweden: the salary threshold is 75% of the median wage.")
    parts = ([("Källa", ["Migrationsverket", "plats: undantag", "ordagrant citat"]),
              ("Kontroll mot källan", ["stöds helt, delvis, inte", "kontrollerad datum", "av agent eller människa"]),
              ("Tid", ["gäller från och till", "kontrollera igen senast", "iakttagen datum"]),
              ("Mänsklig granskning", ["Stämmer, Fel eller Oklart", "gäller just denna version", "ändras den: ny granskning"])] if sv else
             [("Source", ["Migration Agency", "location: exemptions", "verbatim quote"]),
              ("Check against source", ["fully, partly, not supported", "date checked", "by AI agent or human"]),
              ("Time", ["valid from and to", "recheck by", "date observed"]),
              ("Human review", ["Correct, Wrong or Unclear", "for this version only", "changed: review again"])])
    out = [_DEFS]
    out.append(_box(120, 20, 480, 92, "var(--surface)", "var(--brand)", 14, 'stroke-width="2"'))
    out.append(_text(140, 46, "Uppgift: lonekrav-sjukskoterska" if sv else "Fact: lonekrav-sjukskoterska", 13, 650, "var(--brand)", "start"))
    out.append(_text(140, 72, claim, 13.5, 500, "var(--ink)", "start"))
    out.append(_text(140, 92, claim2, 13.5, 500, "var(--ink)", "start"))
    fills = ["var(--sage-soft)", "var(--ochre-soft)", "var(--info-soft)", "var(--surface-2)"]
    for i, ((h, lines), f) in enumerate(zip(parts, fills)):
        x = 12 + i * 176
        out.append(_arrow(360, 114, x + 84, 162, color="var(--ink-3)"))
        out.append(_box(x, 166, 168, 118, f, "var(--line)", 10))
        out.append(_text(x + 84, 192, h, 13.5, 650))
        for j, s in enumerate(lines):
            out.append(_text(x + 84, 218 + j * 21, s, 12, 500, "var(--ink-2)"))
    out.append(_text(360, 314, "Det som inte går att belägga förs som öppen fråga eller källkonflikt, inte som uppgift." if sv else
                     "What cannot be sourced is recorded as an open question or a source conflict, not as a fact.", 12.5, 500, "var(--ink-3)"))
    title = "En uppgift i ett kunskapspaket" if sv else "A fact in a knowledge package"
    desc = (f"Överst ett påstående: {claim} {claim2} Under det fyra slags uppgifter som följer med påståendet: "
            + "; ".join(f"{h.lower()} ({', '.join(l)})" for h, l in parts) + ". En fotnot säger att det som inte går att belägga förs som öppen fråga eller källkonflikt." if sv else
            f"At the top a claim: {claim} {claim2} Below it four kinds of information that travel with the claim: "
            + "; ".join(f"{h.lower()} ({', '.join(l)})" for h, l in parts) + ". A footnote says that what cannot be sourced is recorded as an open question or source conflict.")
    return _svg(720, 330, title, desc, "".join(out))


def structure_spectrum(lang: str) -> str:
    """Från dokument till regler som kod: fyra sätt att ge AI tillgång till kunskap."""
    sv = lang == "sv"
    cols = ([("Dokument", "RAG över befintliga", "texter", "snabbt att börja"),
             ("Förvaltat innehåll", "texter med ägare,", "metadata och datum", "t.ex. GOV.UK"),
             ("Kunskapspaket", "källbelagda uppgifter", "med status och datum", "jfr Wikidata"),
             ("Regler som kod", "körbara regler", "med giltighetstider", "OpenFisca, Catala")] if sv else
            [("Documents", "RAG over existing", "texts", "quick to start"),
             ("Managed content", "texts with owners,", "metadata and dates", "e.g. GOV.UK"),
             ("Knowledge packages", "sourced facts", "with status and dates", "cf. Wikidata"),
             ("Rules as code", "executable rules", "with validity periods", "OpenFisca, Catala")])
    out = [_DEFS]
    fills = ["var(--surface-2)", "var(--info-soft)", "var(--sage-soft)", "var(--ochre-soft)"]
    for i, ((h, a, b, c), f) in enumerate(zip(cols, fills)):
        x = 20 + i * 175
        out.append(_box(x, 30, 160, 130, f, "var(--brand)" if i == 2 else "var(--line)", 12, 'stroke-width="2"' if i == 2 else ""))
        out.append(_text(x + 80, 60, h, 14, 650, "var(--brand)" if i == 2 else "var(--ink)"))
        out.append(_text(x + 80, 88, a, 12.5, 500, "var(--ink-2)"))
        out.append(_text(x + 80, 106, b, 12.5, 500, "var(--ink-2)"))
        out.append(_text(x + 80, 138, c, 11.5, 500, "var(--ink-3)"))
    out.append(_arrow(30, 196, 690, 196))
    out.append(_text(30, 222, "Mer struktur: lättare att kontrollera, spåra och räkna på" if sv else "More structure: easier to check, trace and compute",
                     12.5, 600, "var(--ink-2)", "start"))
    out.append(_text(30, 242, "men det kräver mer arbete att bygga och förvalta, och mindre av sammanhanget följer med" if sv else
                     "but more work to build and maintain, and less of the context comes along", 12.5, 500, "var(--ink-3)", "start"))
    out.append(_text(360, 280, "Formerna kombineras ofta: ett kunskapspaket kan vara underlaget för RAG, och en regel i paketet kan vara körbar." if sv else
                     "The forms are often combined: a package can be the corpus for RAG, and a rule in it can be executable.", 12, 500, "var(--ink-3)"))
    title = "Fyra sätt att ge AI tillgång till verksamhetskunskap" if sv else "Four ways to give AI access to organisational knowledge"
    desc = ("Fyra rutor från vänster till höger: " + "; ".join(f"{h.lower()} ({a} {b}, {c})" for h, a, b, c in cols)
            + ". En pil under rutorna visar att mer struktur gör kunskapen lättare att kontrollera, spåra och räkna på, men kräver mer arbete att bygga och förvalta. Formerna kombineras ofta." if sv else
            "Four boxes from left to right: " + "; ".join(f"{h.lower()} ({a} {b}, {c})" for h, a, b, c in cols)
            + ". An arrow below shows that more structure makes knowledge easier to check, trace and compute, but takes more work to build and maintain. The forms are often combined.")
    return _svg(720, 300, title, desc, "".join(out))


def layered_architecture(lang: str) -> str:
    """Kunskap, förvaltning, distribution och användning som fyra lager; vad som finns i verktygen."""
    sv = lang == "sv"
    D = 'stroke-dasharray="5 4"'
    layers = ([("Användning", "tjänster, exempel", [("Rådgivarens", "AI-assistent", 0), ("Vägledning", "för den sökande", 0), ("Stöd", "för arbetsgivaren", 0)]),
               ("Distribution", "en utgåva, flera former", [("MCP-server", "bara läsning", 1), ("Skill", "för Copilot", 1), ("Plugin", "för Claude Code", 1), ("Webbsidor", "för människor", 0)]),
               ("Förvaltning", "håller kunskapen rätt", [("Kontroll", "mot källan", 1), ("Bevakning", "och omkontroll", 1), ("Sakkunnig", "granskning", 1), ("Versioner", "och utgåvor", 1), ("Schema-", "läggning", 0)]),
               ("Kunskap", "öppna textformat", [("Uppgifter", "med källor", 1), ("Källregister", "", 1), ("Öppna frågor", "och konflikter", 1)])] if sv else
              [("Use", "services, examples", [("Adviser's", "AI assistant", 0), ("Guidance", "for applicants", 0), ("Support", "for employers", 0)]),
               ("Distribution", "one release, many forms", [("MCP server", "read-only", 1), ("Skill", "for Copilot", 1), ("Plugin", "for Claude Code", 1), ("Web pages", "for people", 0)]),
               ("Maintenance", "keeps knowledge right", [("Checks", "against sources", 1), ("Watch points", "and rechecks", 1), ("Expert", "review", 1), ("Versions", "and releases", 1), ("Schedul-", "ing", 0)]),
               ("Knowledge", "open text formats", [("Facts", "with sources", 1), ("Source register", "", 1), ("Open questions", "and conflicts", 1)])])
    fills = ["var(--surface-2)", "var(--info-soft)", "var(--ochre-soft)", "var(--sage-soft)"]
    out = [_DEFS]
    for li, ((name, sub, items), f) in enumerate(zip(layers, fills)):
        y = 20 + li * 82
        out.append(_box(20, y, 680, 70, f, "var(--line)", 12))
        out.append(_text(36, y + 32, name, 14, 650, "var(--ink)", "start"))
        out.append(_text(36, y + 51, sub, 11.5, 500, "var(--ink-3)", "start"))
        n = len(items); x0, wtot, gap = 190, 500, 8
        w = (wtot - gap * (n - 1)) / n
        for i, (a, b, done) in enumerate(items):
            x = x0 + i * (w + gap)
            out.append(_box(x, y + 12, w, 46, "var(--surface)", "var(--ink-3)" if done else "var(--line-strong)", 8, "" if done else D))
            if b:
                out.append(_text(x + w / 2, y + 31, a, 12, 650))
                out.append(_text(x + w / 2, y + 48, b, 11, 500, "var(--ink-3)"))
            else:
                out.append(_text(x + w / 2, y + 40, a, 12, 650))
    out.append(_box(190, 358, 30, 16, "var(--surface)", "var(--ink-3)", 4))
    out.append(_text(228, 371, "finns i knowledge-kit och mallen" if sv else "exists in knowledge-kit and the template", 11.5, 500, "var(--ink-3)", "start"))
    out.append(_box(480, 358, 30, 16, "var(--surface)", "var(--line-strong)", 4, D))
    out.append(_text(518, 371, "princip, ingår inte i verktygen" if sv else "principle, not in the tools", 11.5, 500, "var(--ink-3)", "start"))
    title = "Fyra lager: kunskap, förvaltning, distribution och användning" if sv else "Four layers: knowledge, maintenance, distribution and use"
    def lst(items):
        return ", ".join((f"{a} {b}".replace("- ", "").strip()) + (" (finns)" if d else " (princip)") if sv else
                         (f"{a} {b}".replace("- ", "").strip()) + (" (exists)" if d else " (principle)") for a, b, d in items)
    desc = (" ".join(f"Lagret {n.lower()} ({s}): {lst(it)}." for n, s, it in layers) + " Heldragna rutor finns i verktygen, streckade beskriver principen." if sv else
            " ".join(f"The {n.lower()} layer ({s}): {lst(it)}." for n, s, it in layers) + " Solid boxes exist in the tools; dashed boxes describe the principle.")
    return _svg(720, 385, title, desc, "".join(out))


def fact_lifecycle(lang: str) -> str:
    """En uppgifts livscykel från ändring i källan till ny utgåva, med vad som stöds av verktygen."""
    sv = lang == "sv"
    D = 'stroke-dasharray="5 4"'
    steps = ([("1  Källan ändras", "Migrationsverket uppdaterar", "beloppet efter ny medianlön", 0),
              ("2  Upptäcks", "bevakningspunkt eller passerat", "datum; agent läser källan", 1),
              ("3  Förslag", "ändring i sak blir förslag", "med citat som belägg", 1),
              ("4  Granskning", "nytt fingeravtryck: en", "sakkunnig granskar igen", 1),
              ("5  Ny version", "ny uppgift med giltighet;", "ny utgåva med eget id", 1),
              ("6  Distribution", "MCP läser den nya utgåvan;", "paket byggs om och publiceras", 2)] if sv else
             [("1  Source changes", "the Migration Agency updates", "the amount for a new median", 0),
              ("2  Detected", "watch point or passed date;", "an agent reads the source", 1),
              ("3  Proposal", "a substantive change becomes", "a proposal with a quote", 1),
              ("4  Review", "new fingerprint: an expert", "reviews it again", 1),
              ("5  New version", "new fact with validity;", "new release with its own id", 1),
              ("6  Distribution", "MCP reads the new release;", "packages rebuilt and published", 2)])
    out = [_DEFS]
    pos = [(20, 30), (260, 30), (500, 30), (500, 160), (260, 160), (20, 160)]
    for i, ((h, a, b, done), (x, y)) in enumerate(zip(steps, pos)):
        f = "var(--sage-soft)" if done == 1 else ("var(--surface-2)" if done == 0 else "var(--info-soft)")
        out.append(_box(x, y, 200, 90, f, "var(--ink-3)" if done else "var(--line-strong)", 12, "" if done else D))
        out.append(_text(x + 14, y + 28, h, 13.5, 650, "var(--ink)", "start"))
        out.append(_text(x + 14, y + 52, a, 11.5, 500, "var(--ink-2)", "start"))
        out.append(_text(x + 14, y + 70, b, 11.5, 500, "var(--ink-2)", "start"))
    out.append(_arrow(222, 75, 256, 75)); out.append(_arrow(462, 75, 496, 75))
    out.append(_arrow(600, 122, 600, 156))
    out.append(_arrow(498, 205, 464, 205)); out.append(_arrow(258, 205, 224, 205))
    out.append(_text(360, 282, "Grön: stöds av knowledge-kit · blå: delvis · streckad: sker utanför verktygen" if sv else
                     "Green: supported by knowledge-kit · blue: partly · dashed: happens outside the tools", 12, 500, "var(--ink-3)"))
    out.append(_text(360, 302, "Kedjan har prövats i tester men inte körts på en verklig regeländring." if sv else
                     "The chain has been tried in tests but not run on a real rule change.", 12, 500, "var(--ink-3)"))
    title = "En uppgifts livscykel" if sv else "The life cycle of a fact"
    status = {0: "utanför verktygen", 1: "stöds", 2: "delvis"} if sv else {0: "outside the tools", 1: "supported", 2: "partly"}
    desc = (("Sex steg: " if sv else "Six steps: ") + "; ".join(f"{h.split('  ')[1]} ({a} {b}; {status[d]})" for h, a, b, d in steps)
            + (". Kedjan har prövats i tester men inte körts på en verklig regeländring." if sv else ". The chain has been tried in tests but not run on a real rule change."))
    return _svg(720, 320, title, desc, "".join(out))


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


def md_table_full(name: str, heading: str) -> tuple[list[str], list[list[str]]]:
    """Som md_table men returnerar även kolumnrubrikerna."""
    text = (RESULTS / name).read_text(encoding="utf-8")
    i = text.index(heading)
    rows = []
    for line in text[i:].splitlines()[1:]:
        if line.startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif rows:
            break
    return rows[0], rows[2:]


def _num(cell: str) -> float:
    return float(cell.replace("\u00a0", "").replace(" ", "").replace(",", "."))


def _fmt(v: float, sv: bool, dec: int = 0) -> str:
    t = f"{v:,.{dec}f}".replace(",", "\u00a0" if sv else ",")
    return t.replace(".", ",") if sv and dec else t


def _dumbbell(rows, lang, title, desc, note="", legend=None, vmax=100.0, ticks=(0, 25, 50, 75, 100),
              tick_fmt=lambda v, sv: f"{v:.0f} %", val_fmt=lambda v, sv: f"{v:.0f}", lw=250) -> str:
    """Hantelgraf: ofylld punkt (a) och fylld punkt (b) per rad, med valfri skala.
    rows: {"label", "a": värde, "b": värde, "ta": tabelltext, "tb": tabelltext} eller {"group": "rubrik"}."""
    sv = lang == "sv"
    legend = legend or (("Utan skill", "Med skill") if sv else ("Without skill", "With skill"))
    x0, w, rh = lw, 400, 34
    sx = lambda v: x0 + w * v / vmax
    h = 70 + sum(28 if "group" in r else rh for r in rows) + (26 if note else 0)
    out = []
    lx = x0
    out.append(f'<circle cx="{lx}" cy="22" r="6" fill="var(--surface)" stroke="var(--chart-base)" stroke-width="2.5"/>')
    out.append(_text(lx + 12, 27, legend[0], 13, 600, "var(--ink-2)", "start"))
    lx2 = lx + 24 + 7.2 * len(legend[0])
    out.append(f'<circle cx="{lx2:.0f}" cy="22" r="6.5" fill="var(--chart-skill)"/>')
    out.append(_text(lx2 + 12, 27, legend[1], 13, 600, "var(--ink-2)", "start"))
    top = 46
    for v in ticks:
        out.append(f'<line x1="{sx(v):.1f}" y1="{top}" x2="{sx(v):.1f}" y2="{h - 22 - (26 if note else 0)}" stroke="var(--line)" stroke-width="1"/>')
        out.append(_text(round(sx(v), 1), h - 6 - (26 if note else 0), tick_fmt(v, sv), 11.5, 500, "var(--ink-3)"))
    y = top
    table = []
    for r in rows:
        if "group" in r:
            out.append(_text(8, y + 19, r["group"], 12.5, 700, "var(--ink-3)", "start"))
            table.append(f'<tr><th colspan="3" scope="colgroup">{E(r["group"])}</th></tr>')
            y += 28
            continue
        a, b = r["a"], r["b"]
        cy = y + rh / 2
        out.append(_text(8, cy + 5, r["label"], 13.5, 600, "var(--ink)", "start"))
        out.append(f'<line x1="{sx(a):.1f}" y1="{cy}" x2="{sx(b):.1f}" y2="{cy}" stroke="var(--line-strong)" stroke-width="2"/>')
        out.append(f'<circle cx="{sx(a):.1f}" cy="{cy}" r="6" fill="var(--surface)" stroke="var(--chart-base)" stroke-width="2.5"><title>{E(r["label"] + ", " + legend[0] + ": " + r["ta"])}</title></circle>')
        out.append(f'<circle cx="{sx(b):.1f}" cy="{cy}" r="6.5" fill="var(--chart-skill)"><title>{E(r["label"] + ", " + legend[1] + ": " + r["tb"])}</title></circle>')
        lo, hi = (a, b) if a <= b else (b, a)
        lo_bold = a > b
        out.append(_text(round(sx(lo) - 11, 1), cy + 4.5, val_fmt(lo, sv), 12, 700 if lo_bold else 600, "var(--ink)" if lo_bold else "var(--ink-2)", "end"))
        out.append(_text(round(sx(hi) + 11, 1), cy + 4.5, val_fmt(hi, sv), 12, 600 if lo_bold else 700, "var(--ink-2)" if lo_bold else "var(--ink)", "start"))
        table.append(f'<tr><th scope="row">{E(r["label"])}</th><td>{E(r["ta"])}</td><td>{E(r["tb"])}</td></tr>')
        y += rh
    if note:
        out.append(_text(8, h - 6, note, 11.5, 500, "var(--ink-3)", "start"))
    svg = _svg(x0 + w + 70, h, title, desc, "".join(out))
    head = f'<tr><th scope="col"></th><th scope="col">{E(legend[0])}</th><th scope="col">{E(legend[1])}</th></tr>'
    return (svg + f'<details class="ins-data"><summary>{"Visa som tabell" if sv else "Show as table"}</summary>'
            f'<table><thead>{head}</thead><tbody>{"".join(table)}</tbody></table></details>')


def dumbbell(rows: list[dict], lang: str, title: str, desc: str, note: str = "", legend=None) -> str:
    """Andel godkända som hantelgraf. rows: {"label", "base": (k, n), "skill": (k, n)} eller {"group": "rubrik"}."""
    conv = []
    for r in rows:
        if "group" in r:
            conv.append(r)
            continue
        (bk, bn), (sk, sn) = r["base"], r["skill"]
        conv.append({"label": r["label"], "a": _pct(bk, bn), "b": _pct(sk, sn),
                     "ta": f"{bk}/{bn} ({_pct(bk, bn):.0f} %)", "tb": f"{sk}/{sn} ({_pct(sk, sn):.0f} %)"})
    return _dumbbell(conv, lang, title, desc, note, legend)


def bars(rows: list[dict], lang: str, title: str, desc: str, note: str, legend: tuple[str, str], cols: tuple[str, str]) -> str:
    """Par av tunna staplar per rad (0–100 %): primär (fylld, grön) och sekundär (ockra, streckad kant).
    rows: {"label", "p": (k, n), "s": (k, n)}."""
    sv = lang == "sv"
    x0, w, rh, bh = 250, 400, 46, 12
    sx = lambda v: x0 + w * v / 100
    h = 70 + rh * len(rows) + (26 if note else 0)
    out = [f'<rect x="{x0}" y="16" width="14" height="10" rx="2" fill="var(--chart-skill)"/>',
           _text(x0 + 20, 26, legend[0], 13, 600, "var(--ink-2)", "start")]
    lx = x0 + 34 + 7.2 * len(legend[0])
    out += [f'<rect x="{lx:.0f}" y="16" width="14" height="10" rx="2" fill="var(--chart-base)" opacity="0.85"/>',
            _text(lx + 20, 26, legend[1], 13, 600, "var(--ink-2)", "start")]
    top = 46
    for v in (0, 25, 50, 75, 100):
        out.append(f'<line x1="{sx(v)}" y1="{top}" x2="{sx(v)}" y2="{h - 22 - (26 if note else 0)}" stroke="var(--line)" stroke-width="1"/>')
        out.append(_text(sx(v), h - 6 - (26 if note else 0), f"{v} %", 11.5, 500, "var(--ink-3)"))
    y, table = top, []
    for r in rows:
        (pk, pn), (qk, qn) = r["p"], r["s"]
        pp, qp = _pct(pk, pn), _pct(qk, qn)
        out.append(_text(8, y + 27, r["label"], 13.5, 600, "var(--ink)", "start"))
        for k, (val, kk, nn, fill, op, dy, lab) in enumerate(((pp, pk, pn, "var(--chart-skill)", 1, 6, legend[0]), (qp, qk, qn, "var(--chart-base)", 0.85, 22, legend[1]))):
            wv = max(w * val / 100, 2)
            out.append(f'<rect x="{x0}" y="{y + dy}" width="{wv:.1f}" height="{bh}" rx="3" fill="{fill}" opacity="{op}">'
                       f'<title>{E(r["label"] + ", " + lab.lower() + f": {kk} av {nn} ({val:.0f} %)" if sv else r["label"] + ", " + lab.lower() + f": {kk} of {nn} ({val:.0f} %)")}</title></rect>')
            out.append(_text(round(x0 + wv + 8, 1), y + dy + 10, (f"{val:.0f} % ({kk} av {nn})" if sv else f"{val:.0f} % ({kk} of {nn})"), 11.5, 700 if k == 0 else 600, "var(--ink)" if k == 0 else "var(--ink-2)", "start"))
        table.append(f'<tr><th scope="row">{E(r["label"])}</th><td>{pk}/{pn} ({pp:.0f} %)</td><td>{qk}/{qn} ({qp:.0f} %)</td></tr>')
        y += rh
    if note:
        out.append(_text(8, h - 6, note, 11.5, 500, "var(--ink-3)", "start"))
    svg = _svg(x0 + w + 110, h, title, desc, "".join(out))
    head = f'<tr><th scope="col"></th><th scope="col">{E(cols[0])}</th><th scope="col">{E(cols[1])}</th></tr>'
    return (svg + f'<details class="ins-data"><summary>{"Visa som tabell" if sv else "Show as table"}</summary>'
            f'<table><thead>{head}</thead><tbody>{"".join(table)}</tbody></table></details>')


MODEL_NAMES = {"Sonnet": "Claude Sonnet", "Qwen4-35B-A3B": "Qwen4 35B-A3B (lokal)", "Gemma4-26B": "Gemma 4 26B (lokal)",
               "Qwen3.5-9B": "Qwen3.5 9B (lokal)", "Haiku": "Claude Haiku", "Opus": "Claude Opus"}
MODEL_NAMES_EN = {k: v.replace("(lokal)", "(local)") for k, v in MODEL_NAMES.items()}


BROAD = "2026-12-15-bred-korning-fem-modeller.md"
ORDER = ["Opus", "Sonnet", "Haiku", "Qwen4-35B-A3B", "Gemma4-26B"]


def models_chart(lang: str) -> str:
    """Andel godkända per modell med och utan skill i den breda körningen (samma 262 fall)."""
    sv = lang == "sv"
    names = MODEL_NAMES if sv else MODEL_NAMES_EN
    broad: dict[str, dict] = {}
    for r in md_table(BROAD, "\n## Andel godkända"):
        broad.setdefault(r[0], {})[r[1]] = frac(r[2])
    rows = [{"label": names.get(m, m), "base": broad[m]["baseline"], "skill": broad[m]["skill"]} for m in ORDER]
    title = "Andel godkända testfall per modell, med och utan skill" if sv else "Share of passed test cases per model, with and without skill"
    desc = ("Hantelgraf, 262 fall per modell och villkor. " if sv else "Dumbbell chart, 262 cases per model and condition. ") + "; ".join(
        f'{r["label"]}: {_pct(*r["base"]):.0f} → {_pct(*r["skill"]):.0f} %' for r in rows)
    note = ("18 skills, 262 fall per villkor, en körning per fall, bedömare Claude Sonnet." if sv else
            "18 skills, 262 cases per condition, one run per case, Claude Sonnet as judge.")
    return dumbbell(rows, lang, title, desc, note)


def heldout_chart(lang: str) -> str:
    """Effekten av skill på befintliga och tidigare osedda fall, per modell."""
    sv = lang == "sv"
    names = MODEL_NAMES if sv else MODEL_NAMES_EN
    rows = []
    for r in md_table(BROAD, "### Effekt av skill på befintliga och osedda fall"):
        m, g = r[0], r[1]
        if g == "befintliga":
            rows.append({"group": names.get(m, m)})
        lab = (f"Befintliga fall (n = {frac(r[2])[1]})" if g == "befintliga" else f"Osedda fall (n = {frac(r[2])[1]})") if sv else \
              (f"Existing cases (n = {frac(r[2])[1]})" if g == "befintliga" else f"Unseen cases (n = {frac(r[2])[1]})")
        rows.append({"label": lab, "base": frac(r[2]), "skill": frac(r[3])})
    title = "Effekt av skill på befintliga och tidigare osedda testfall" if sv else "Effect of a skill on existing and previously unseen test cases"
    desc = ("Hantelgraf per modell. " if sv else "Dumbbell chart per model. ") + "; ".join(
        f'{r["label"]}: {_pct(*r["base"]):.0f} → {_pct(*r["skill"]):.0f} %' for r in rows if "label" in r)
    note = ("De osedda fallen skrevs utan tillgång till skillen och har aldrig använts för att ändra den. 36 fall ger breda intervall." if sv else
            "The unseen cases were written without access to the skill and never used to change it. 36 cases give wide intervals.")
    return dumbbell(rows, lang, title, desc, note)


def conversion_chart(lang: str) -> str:
    """Andel av de underkända fallen som skillen gjorde godkända, och andel av de godkända som blev underkända."""
    sv = lang == "sv"
    names = MODEL_NAMES if sv else MODEL_NAMES_EN
    rows = []
    for r in md_table(BROAD, "### Omvandling och försämring per modell"):
        rows.append({"label": names.get(r[0], r[0]), "p": (int(r[2]), int(r[1])), "s": (int(r[5]), int(r[4]))})
    title = "Hur stor del av misslyckandena skillen kunde vända" if sv else "How many failures the skill could turn around"
    legend = ("Underkänd blev godkänd" if sv else "Failed became passed", "Godkänd blev underkänd" if sv else "Passed became failed")
    cols = ("Underkänd utan skill, godkänd med" if sv else "Failed without skill, passed with", "Godkänd utan skill, underkänd med" if sv else "Passed without skill, failed with")
    desc = "; ".join(f'{r["label"]}: {_pct(*r["p"]):.0f} % {"omvända" if sv else "turned around"}, {_pct(*r["s"]):.0f} % {"försämrade" if sv else "worsened"}' for r in rows)
    note = ("Andelarna räknas på olika antal fall per modell. Försämringen för de lokala modellerna bygger på 14–21 fall." if sv else
            "The shares are based on different numbers of cases per model. The worsening for the local models rests on 14–21 cases.")
    return bars(rows, lang, title, desc, note, legend, cols)


def overlap_chart(lang: str) -> str:
    """Qwen4 med skill mot Sonnet utan skill per falltyp: samma totala nivå, olika styrkor."""
    sv = lang == "sv"
    head, body = md_table_full(BROAD, "\n## Per falltyp")
    qi, si = head.index("Qwen4-35B-A3B/skill"), head.index("Sonnet/baseline")
    rows = []
    for r in body:
        lab = CASE_TYPES.get(r[0], (r[0], r[0]))[0 if sv else 1]
        (sk, n), (qk, _) = frac(r[si]), frac(r[qi])
        rows.append({"label": f"{lab} ({n})", "a": _pct(sk, n), "b": _pct(qk, n), "ta": f"{sk}/{n}", "tb": f"{qk}/{n}"})
    rows.sort(key=lambda r: r["b"] - r["a"], reverse=True)
    legend = ("Claude Sonnet utan skill", "Qwen4 lokal, med skill") if sv else ("Claude Sonnet without skill", "Qwen4 local, with skill")
    title = "Samma totala nivå, olika styrkor: Qwen4 med skill mot Sonnet utan, per falltyp" if sv else "Same overall level, different strengths: Qwen4 with a skill versus Sonnet without, by case type"
    desc = ("Hantelgraf sorterad efter skillnad. " if sv else "Dumbbell chart sorted by difference. ") + "; ".join(
        f'{r["label"]}: Sonnet {r["a"]:.0f} %, Qwen4 {r["b"]:.0f} %' for r in rows)
    note = ("Totalt 112 mot 114 av 262. Antal fall per typ inom parentes; många typer har färre än 20 fall." if sv else
            "In total 112 versus 114 of 262. Number of cases per type in brackets; many types have fewer than 20 cases.")
    return _dumbbell(rows, lang, title, desc, note, legend, lw=280)


def resources_chart(lang: str) -> str:
    """Resursåtgång per godkänt fall utan och med skill: genererade tokens, totala tokens och tid (tre skalor)."""
    sv = lang == "sv"
    names = MODEL_NAMES if sv else MODEL_NAMES_EN
    data = {}
    for r in md_table(BROAD, "### Tokenåtgång: genererat och totalt"):
        k = "baseline" if r[1] in ("utan skill", "without skill") else "skill"
        data.setdefault(r[0], {})[k] = {"gen": _num(r[5]), "tot": _num(r[6]), "sec": _num(r[7])}
    panels = [("gen", "Genererade tokens per godkänt fall" if sv else "Generated tokens per passed case", 16000, (0, 4000, 8000, 12000, 16000), "tokens"),
              ("tot", "Totala tokens per godkänt fall (inklusive instruktioner och skill)" if sv else "Total tokens per passed case (including instructions and skill)", 20000, (0, 5000, 10000, 15000, 20000), "tokens"),
              ("sec", "Sekunder per godkänt fall" if sv else "Seconds per passed case", 350, (0, 100, 200, 300), "s")]
    out = []
    for key, title, vmax, ticks, unit in panels:
        rows = []
        for m in ORDER:
            a, b = data[m]["baseline"][key], data[m]["skill"][key]
            dec = 1 if key == "sec" else 0
            rows.append({"label": names.get(m, m), "a": a, "b": b, "ta": f"{_fmt(a, sv, dec)} {unit}", "tb": f"{_fmt(b, sv, dec)} {unit}"})
        desc = "; ".join(f'{r["label"]}: {r["ta"]} → {r["tb"]}' for r in rows)
        tf = (lambda v, sv_, u=unit: _fmt(v, sv_, 0) if u == "tokens" else f"{v:.0f} s")
        vf = (lambda v, sv_, u=unit: _fmt(v, sv_, 0) if u == "tokens" else _fmt(v, sv_, 0))
        out.append(f'<p class="ins-panel-title">{E(title)}</p>' + _dumbbell(rows, lang, title, desc, legend=None, vmax=vmax, ticks=ticks, tick_fmt=tf, val_fmt=vf))
    note = ("Lägre är bättre. Inmatade tokens är inte jämförbara mellan Claude och de lokala modellerna: kommandoradsverktyget för Claude lägger till egna instruktioner. Tiden för de lokala modellerna gäller en Mac mini med 32 GB minne." if sv else
            "Lower is better. Input tokens are not comparable between Claude and the local models: the Claude command-line tool adds its own instructions. Times for the local models refer to a Mac mini with 32 GB of memory.")
    return "".join(out) + f'<p class="ins-panel-note">{E(note)}</p>'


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



# ---------------------------------------------------------------- Konceptuella figurer, artikel 5

def building_blocks(lang: str) -> str:
    """Fyra byggstenar – metod, kunskap, design och grafisk profil – som kombineras till ett resultat."""
    sv = lang == "sv"
    blocks = ([("Metodskill", "Hur ska arbetet göras?", "konsekvensanalys", "var(--sage-soft)"),
               ("Kunskapspaket", "Vad gäller, och enligt vilka källor?", "uppgifter med källor", "var(--info-soft)"),
               ("Designskill", "Hur blir resultatet begripligt?", "presentationsdesign", "var(--ochre-soft)"),
               ("Grafisk profil", "Hur ser organisationen ut?", "Brand Kit, designtokens", "var(--surface-2)")] if sv else
              [("Method skill", "How should the work be done?", "impact assessment", "var(--sage-soft)"),
               ("Knowledge package", "What applies, on what sources?", "facts with sources", "var(--info-soft)"),
               ("Design skill", "How is the result made clear?", "presentation design", "var(--ochre-soft)"),
               ("Brand profile", "Which visual identity applies?", "brand kit, design tokens", "var(--surface-2)")])
    owners = (["sakkunniga", "sakkunniga och förvaltare", "gemensamt bibliotek", "kommunikatörer"] if sv else
              ["subject experts", "experts and maintainers", "shared library", "communications"])
    out = [_DEFS]
    w, gap, x0 = 200, 14, 20
    for i, ((name, q, ex, fill), own) in enumerate(zip(blocks, owners)):
        x = x0 + i * (w + gap)
        out.append(_box(x, 20, w, 128, fill, "var(--line-strong)", 12))
        out.append(_text(x + w / 2, 48, name, 15, 700))
        out.append(_text(x + w / 2, 74, q, 11.5, 500, "var(--ink-2)"))
        out.append(_text(x + w / 2, 104, ("t.ex. " if sv else "e.g. ") + ex, 11.5, 500, "var(--ink-3)"))
        out.append(_text(x + w / 2, 132, ("ägs av: " if sv else "owner: ") + own, 11, 600, "var(--ochre-ink)"))
        out.append(_arrow(x + w / 2, 152, 440, 192))
    out.append(_box(250, 196, 380, 50, "var(--surface)", "var(--brand)", 12, 'stroke-width="2"'))
    out.append(_text(440, 226, "Resultat: en analys i organisationens form" if sv else "Result: an analysis in the organisation's own style", 14, 650, "var(--brand)"))
    out.append(_text(440, 274, "Varje byggsten kan bytas eller förbättras utan att de andra ändras." if sv else
                     "Each building block can be replaced or improved without changing the others.", 12, 500, "var(--ink-3)"))
    title = "Fyra byggstenar som kombineras till ett resultat" if sv else "Four building blocks combined into one result"
    desc = (" ".join(f"{n}: {q} Exempel: {e}. Ägs av {o}." for (n, q, e, _), o in zip(blocks, owners)) + " Alla fyra kombineras till ett resultat i organisationens form." if sv else
            " ".join(f"{n}: {q} Example: {e}. Owner: {o}." for (n, q, e, _), o in zip(blocks, owners)) + " All four are combined into one result in the organisation's own style.")
    return _svg(880, 290, title, desc, "".join(out))


def three_municipalities(lang: str) -> str:
    """Tre fiktiva kommuner delar metod, nationell kunskap och design men har egna lokala underlag och profiler."""
    sv = lang == "sv"
    out = [_DEFS]
    out.append(_box(12, 92, 240, 120, "var(--sage-soft)", "var(--line-strong)", 12))
    shared = (["Gemensamt", "metodskill: konsekvensanalys", "kunskapspaket: nationell reglering", "designskill: presentationsdesign"] if sv else
              ["Shared", "method skill: impact assessment", "knowledge package: national rules", "design skill: presentation design"])
    out.append(_text(132, 120, shared[0], 14, 700))
    for i, s in enumerate(shared[1:]):
        out.append(_text(132, 146 + i * 21, s, 11.5, 500, "var(--ink-2)"))
    profs = [("Kommun A" if sv else "Municipality A", "var(--petrol)", "var(--sage-soft)", (18, 28, 12)),
             ("Kommun B" if sv else "Municipality B", "var(--ochre)", "var(--ochre-soft)", (26, 14, 22)),
             ("Kommun C" if sv else "Municipality C", "var(--info)", "var(--info-soft)", (12, 20, 30))]
    for i, (name, col, soft, bars) in enumerate(profs):
        y = 20 + i * 96
        out.append(_arrow(254, 152, 296, y + 40))
        out.append(_box(300, y + 2, 196, 78, "var(--surface)", "var(--line-strong)", 10))
        out.append(_text(398, y + 22, name, 12.5, 700))
        out.append(_text(398, y + 42, ("lokalt: reglemente, data, ekonomi" if sv else "local: rules, data, budget"), 10.5, 500, "var(--ink-2)"))
        out.append(f'<circle cx="340" cy="{y + 60}" r="6" fill="{col}"/><circle cx="356" cy="{y + 60}" r="6" fill="{soft}" stroke="var(--line-strong)"/>')
        out.append(_text(368, y + 64, ("Aa  grafisk profil" if sv else "Aa  brand profile"), 11, 600, "var(--ink-2)", "start"))
        out.append(_arrow(500, y + 40, 546, y + 40))
        # miniatyrbild; staplarna skiljer sig eftersom underlaget och slutsatserna gör det
        out.append(_box(552, y + 4, 150, 74, "var(--surface)", "var(--line-strong)", 6))
        out.append(f'<rect x="552" y="{y + 4}" width="150" height="16" rx="6" fill="{col}"/>')
        out.append(f'<rect x="562" y="{y + 28}" width="80" height="6" rx="3" fill="var(--ink-3)"/>')
        for k, h in enumerate(bars):
            out.append(f'<rect x="{570 + k * 22}" y="{y + 70 - h}" width="14" height="{h}" fill="{col}"/>')
        out.append(f'<rect x="642" y="{y + 44}" width="50" height="22" rx="3" fill="{soft}" stroke="var(--line)"/>')
        lines = (["samma struktur,", "egna slutsatser,", "egen profil"] if sv else ["same structure,", "own conclusions,", "own profile"])
        for j, t in enumerate(lines):
            out.append(_text(714, y + 28 + j * 15, t, 11, 500, "var(--ink-3)", "start"))
    title = ("Samma metod och design, egna underlag och tre grafiska profiler" if sv else
             "Same method and design, local evidence and three brand profiles")
    desc = ("Tre fiktiva kommuner, A, B och C, använder samma metodskill för konsekvensanalys, samma kunskapspaket om den nationella regleringen och samma designskill för presentationer. "
            "Var och en lägger till sitt eget skolskjutsreglemente, sina verksamhetsdata och sina ekonomiska förutsättningar, och har sin egen grafiska profil. "
            "Resultatet blir tre presentationer med samma struktur men egna slutsatser och eget utseende." if sv else
            "Three fictional municipalities, A, B and C, use the same impact assessment method skill, the same knowledge package on national rules and the same presentation design skill. "
            "Each adds its own local school transport rules, operational data and budget, and has its own brand profile. "
            "The result is three presentations with the same structure but their own conclusions and their own look.")
    return _svg(830, 300, title, desc, "".join(out))


# ---------------------------------------------------------------- Fallstudie: Legal Pathways (Fallstudier & demo)

def lp_timeline(lang: str) -> str:
    """Legal Pathways dag för dag: sex dagar i december 2026, ur projektets commit-historik."""
    sv = lang == "sv"
    days = ([("1 dec", "Pilot och datamodell", "tre länder, schema och CLI;", "vem verifierade och hur"),
             ("2 dec", "Sverige som mall", "fler vägar och testfrågor;", "webbapp och granskning"),
             ("3 dec", "Luckor och MCP", "blindtest visar luckor;", "MCP-server och underhåll"),
             ("4 dec", "Webbvägledning", "svenska och engelska;", "chatt byggs, slås inte på"),
             ("5 dec", "Människa i kedjan", "36 uppgifter granskade;", "agentgranskning, 126 fynd"),
             ("6 dec", "Fler länder", "Norge och Danmark;", "Finland avgränsas")] if sv else
            [("1 Dec", "Pilot and data model", "three countries, schema, CLI;", "who verified, and how"),
             ("2 Dec", "Sweden as template", "more pathways, test questions;", "web app and review"),
             ("3 Dec", "Gaps and MCP", "blind test finds gaps;", "MCP server, maintenance"),
             ("4 Dec", "Web guide", "Swedish and English;", "chat built, not enabled"),
             ("5 Dec", "Person in the loop", "36 facts reviewed;", "agent review, 126 findings"),
             ("6 Dec", "More countries", "Norway and Denmark;", "Finland scoped down")])
    out = [_DEFS]
    for i, (d, h, a, b) in enumerate(days):
        col, row = i % 3, i // 3
        x, y = 20 + col * 232, 20 + row * 120
        out.append(_box(x, y, 216, 104, "var(--surface)", "var(--line)", 10))
        out.append(f'<rect x="{x}" y="{y}" width="6" height="104" rx="3" fill="var(--brand)"/>')
        out.append(_text(x + 18, y + 24, d, 12, 700, "var(--ochre-ink)", "start"))
        out.append(_text(x + 18, y + 46, h, 14, 650, "var(--ink)", "start"))
        out.append(_text(x + 18, y + 68, a, 12, 500, "var(--ink-2)", "start"))
        out.append(_text(x + 18, y + 86, b, 12, 500, "var(--ink-2)", "start"))
        if col < 2:
            out.append(_arrow(x + 218, y + 52, x + 230, y + 52))
    out.append(_text(20, 278, "Källa: projektets commit-historik, 137 commits 1–6 december 2026." if sv else
                     "Source: the project's commit history, 137 commits 1–6 December 2026.", 11.5, 500, "var(--ink-3)", "start"))
    title = "Legal Pathways dag för dag, 1–6 december 2026" if sv else "Legal Pathways day by day, 1–6 December 2026"
    desc = "; ".join(f"{d}: {h} ({a} {b})" for d, h, a, b in days) + "."
    return _svg(720, 290, title, desc, "".join(out))


def lp_one_base(lang: str) -> str:
    """Ett kunskapsunderlag, en kontroll vid bygget och fem användningar; instruktionerna ligger separat."""
    sv = lang == "sv"
    D = 'stroke-dasharray="5 4"'
    out = [_DEFS]
    # instruktioner
    out.append(_box(20, 20, 200, 74, "var(--surface-2)", "var(--line-strong)", 10))
    out.append(_text(36, 46, "Instruktioner" if sv else "Instructions", 13.5, 650, "var(--ink)", "start"))
    out.append(_text(36, 66, "SKILL.md: arbetsgång och" if sv else "SKILL.md: workflow and", 11.5, 500, "var(--ink-2)", "start"))
    out.append(_text(36, 82, "regler för AI-assistenten" if sv else "rules for the AI assistant", 11.5, 500, "var(--ink-2)", "start"))
    # kunskapsunderlag
    out.append(_box(20, 116, 200, 204, "var(--sage-soft)", "var(--ink-3)", 12))
    out.append(_text(36, 142, "Kunskapsunderlaget" if sv else "The knowledge base", 13.5, 650, "var(--ink)", "start"))
    items = (["uppgifter med källor", "källregister", "datumstyrda regler", "källkonflikter", "öppna punkter", "text på två språk"] if sv else
             ["facts with sources", "source register", "date-governed rules", "source conflicts", "open items", "text in two languages"])
    for i, t in enumerate(items):
        out.append(_text(40, 168 + i * 24, "· " + t, 11.8, 500, "var(--ink-2)", "start"))
    # kontroll
    out.append(_box(262, 150, 170, 136, "var(--ochre-soft)", "var(--line)", 12))
    out.append(_text(278, 176, "Kontroll vid bygget" if sv else "Checks at build", 13, 650, "var(--ink)", "start"))
    chk = (["schema och referenser", "konflikt stoppar status", "granskningsdatum", "samma regel överallt"] if sv else
           ["schema and references", "conflict blocks status", "review dates", "same rule everywhere"])
    for i, t in enumerate(chk):
        out.append(_text(280, 202 + i * 21, "· " + t, 11.2, 500, "var(--ink-2)", "start"))
    out.append(_arrow(222, 218, 258, 218))
    # användningar
    uses = ([("Skill i Claude Code", "läser filerna direkt", 1), ("CLI regmig", "slår upp, jämför, räknar", 1), ("Granskningsapp", "källor, status, granskning", 1),
             ("Webbvägledning", "svenska och engelska", 1), ("MCP-server", "sju skrivskyddade verktyg", 1), ("Chatt i guiden", "prototyp i testmiljö", 1)] if sv else
            [("Skill in Claude Code", "reads the files directly", 1), ("CLI regmig", "looks up, compares, computes", 1), ("Review app", "sources, status, review", 1),
             ("Web guide", "Swedish and English", 1), ("MCP server", "seven read-only tools", 1), ("Chat in the guide", "prototype, test environment", 1)])
    for i, (h, sub, on) in enumerate(uses):
        y = 20 + i * 52
        out.append(_box(500, y, 220, 44, "var(--surface)", "var(--ink-3)" if on else "var(--line-strong)", 9, "" if on else D))
        out.append(_text(514, y + 19, h, 12.5, 650, "var(--ink)" if on else "var(--ink-3)", "start"))
        out.append(_text(514, y + 35, sub, 11, 500, "var(--ink-3)", "start"))
        out.append(_arrow(434, 218, 496, y + 22, "var(--ink-3)", "" if on else "4 4"))
    out.append(f'<path d="M220 57 C 360 57, 380 42, 496 42" fill="none" stroke="var(--ink-3)" stroke-width="1.6" stroke-dasharray="2 4"/>')
    out.append(_text(20, 344, "Prickad: instruktionerna används bara av skillen." if sv else
                     "Dotted: the instructions are used only by the skill.", 11.5, 500, "var(--ink-3)", "start"))
    title = "Ett underlag, flera användningar" if sv else "One knowledge base, several uses"
    desc = ((f"Instruktionerna i SKILL.md ligger skilda från kunskapsunderlaget ({', '.join(items)}). Underlaget kontrolleras vid bygget ({', '.join(chk)}) "
             f"och används av: " + "; ".join(f"{h} ({s})" for h, s, _ in uses) + ". Chatten är en prototyp som har körts i en testmiljö men inte är publicerad.") if sv else
            (f"The instructions in SKILL.md are kept apart from the knowledge base ({', '.join(items)}). The knowledge base is checked at build ({', '.join(chk)}) "
             f"and used by: " + "; ".join(f"{h} ({s})" for h, s, _ in uses) + ". The chat is a prototype that has run in a test environment but is not published."))
    return _svg(740, 356, title, desc, "".join(out))


def lp_mcp(lang: str) -> str:
    """Hur chatten hämtar uppgifter via MCP-servern och hur svaret kontrolleras innan det visas."""
    sv = lang == "sv"
    out = [_DEFS]
    def head(x, y, n, t):
        out.append(f'<circle cx="{x + 12}" cy="{y + 14}" r="10" fill="var(--ink)"/>')
        out.append(_text(x + 12, y + 18.5, str(n), 11.5, 700, "var(--surface)"))
        out.append(_text(x + 30, y + 19, t, 13, 650, "var(--ink)", "start"))
    def lines(x, y, rows, size=11.2, step=18, fill="var(--ink-2)"):
        for i, t in enumerate(rows):
            out.append(_text(x, y + i * step, t, size, 500, fill, "start"))
    # 1 fråga
    out.append(_box(20, 20, 150, 120, "var(--surface)", "var(--ink-3)", 10))
    head(30, 28, 1, "Frågan" if sv else "The question")
    lines(32, 72, ["skrivs i guiden," , "med vald roll", "och språk"] if sv else ["typed in the guide,", "with the chosen role", "and language"])
    # 2 modell
    out.append(_box(200, 20, 160, 120, "var(--surface)", "var(--ink-3)", 10))
    head(210, 28, 2, "Språkmodellen" if sv else "Language model")
    lines(212, 72, ["väljer verktyg och", "formulerar svaret", "(Anthropic)"] if sv else ["chooses tools and", "generates the response", "(Anthropic)"])
    # 3 MCP
    out.append(_box(400, 20, 200, 196, "var(--sage-soft)", "var(--ink-3)", 12))
    head(410, 28, 3, "MCP-servern" if sv else "The MCP server")
    lines(412, 70, ["sex av sju skrivskyddade verktyg:" if sv else "six of seven read-only tools:"], 11.2)
    tools = ["list_pathways", "get_pathway", "evaluate_rule", "check_visa", "find_regulated_profession", "get_country_profile"]
    for i, t in enumerate(tools):
        out.append(f'<text x="414" y="{94 + i * 18}" font-size="10.8" font-weight="500" fill="var(--ink)" font-family="var(--font-mono, monospace)">{E(t)}</text>')
    # underlag
    out.append(_box(626, 20, 94, 196, "var(--surface-2)", "var(--line-strong)", 10))
    out.append(_text(636, 46, "Underlaget" if sv else "Knowledge", 13, 650, "var(--ink)", "start"))
    if not sv:
        out.append(_text(636, 62, "base", 13, 650, "var(--ink)", "start"))
    lines(636, 88 if not sv else 72, (["uppgifter", "med källor,", "status och", "gransknings-", "datum"] if sv else ["facts with", "sources,", "status and", "review dates"]), 11, 18)
    # pilar rad 1
    out.append(_arrow(172, 80, 196, 80))
    out.append(_arrow(362, 62, 396, 62))
    out.append(_arrow(398, 104, 364, 104))
    out.append(_text(380, 56, "anrop" if sv else "call", 10, 500, "var(--ink-3)"))
    out.append(_text(380, 120, "svar" if sv else "result", 10, 500, "var(--ink-3)"))
    out.append(_arrow(602, 118, 622, 118))
    out.append(_arrow(622, 134, 604, 134))
    # 4 kontroll
    out.append(_box(200, 250, 380, 118, "var(--ochre-soft)", "var(--line)", 12))
    head(210, 258, 4, "Kontroll på servern" if sv else "Check on the server")
    chk = (["varje siffra ska finnas i uppslagen eller i frågan", "hänvisade uppgifter måste ha slagits upp", "obekräftad uppgift: hänvisa till myndigheten", "länkarna tas ur uppgifternas källor"] if sv else
           ["every number must be in the lookups or the question", "referenced facts must have been looked up", "unconfirmed fact: refer to the authority", "the links come from the facts' sources"])
    lines(214, 300, ["· " + t for t in chk], 11, 18)
    out.append(_arrow(280, 142, 280, 246))
    out.append(_arrow(490, 218, 490, 246, "var(--ink-3)", "4 4"))
    out.append(_text(498, 236, "uppslagen jämförs" if sv else "lookups compared", 10, 500, "var(--ink-3)", "start"))
    # 5 svar
    out.append(_box(610, 250, 110, 118, "var(--surface)", "var(--ink-3)", 10))
    head(616, 258, 5, "Svaret" if sv else "Answer")
    lines(620, 300, ["med länkar", "till källan", "och till", "guiden"] if sv else ["with links", "to the source", "and to", "the guide"], 11, 18)
    out.append(_arrow(582, 309, 606, 309))
    out.append(_text(20, 398, "Kontrollen fångar påhittade belopp och datum, inte om modellen har valt rätt regel för situationen." if sv else
                     "The check catches invented amounts and dates, not whether the model chose the right rule for the situation.", 11.5, 500, "var(--ink-3)", "start"))
    title = "Så hämtar chatten sina uppgifter" if sv else "How the chat gets its facts"
    desc = (("1. Frågan skrivs i guiden. 2. Språkmodellen väljer verktyg och formulerar svaret. 3. Chatten använder sex av MCP-serverns sju skrivskyddade verktyg ("
             + ", ".join(tools) + ") och läser kunskapsunderlaget. 4. Servern kontrollerar svaret: " + "; ".join(chk)
             + ". 5. Svaret visas med länkar till myndigheten och guiden. Kontrollen fångar påhittade belopp och datum, inte om modellen har valt rätt regel.") if sv else
            ("1. The question is typed in the guide. 2. The language model chooses tools and generates the response. 3. The chat uses six of the MCP server's seven read-only tools ("
             + ", ".join(tools) + ") and reads the knowledge base. 4. The server checks the answer: " + "; ".join(chk)
             + ". 5. The answer is shown with links to the authority and the guide. The check catches invented amounts and dates, not whether the model chose the right rule."))
    return _svg(740, 410, title, desc, "".join(out))


def lp_trace(lang: str) -> str:
    """En uppgift, lönekravet, från myndighetens sida genom underlaget och granskningen till tjänsterna."""
    sv = lang == "sv"
    out = [_DEFS]
    def card(x, y, w, h, kicker, title, rows, fill="var(--surface)", stroke="var(--ink-3)", mono=()):
        out.append(_box(x, y, w, h, fill, stroke, 10))
        out.append(_text(x + 12, y + 20, kicker.upper(), 9.5, 700, "var(--ink-3)", "start"))
        out.append(_text(x + 12, y + 40, title, 13, 650, "var(--ink)", "start"))
        for i, t in enumerate(rows):
            if i in mono:
                out.append(f'<text x="{x + 12}" y="{y + 62 + i * 17}" font-size="10.6" font-weight="500" fill="var(--ink-2)" font-family="var(--font-mono, monospace)">{E(t)}</text>')
            else:
                out.append(_text(x + 12, y + 62 + i * 17, t, 11, 500, "var(--ink-2)", "start"))
    card(20, 20, 220, 132, "Källan" if sv else "The source", "Migrationsverket",
         ["Salary requirements for a", "work permit", "läst av AI-agent 3 dec 2026" if sv else "read by AI agent 3 Dec 2026", "90 % av medianlönen" if sv else "90 % of the median salary"])
    card(260, 20, 220, 132, "Underlaget" if sv else "Knowledge base", "se-c-salary",
         ["amount: 34470 SEK/month", "governed_by: application_date", "verified_by: agent_and_human", "review_by: 2027-06-15"], "var(--sage-soft)", mono=(0, 1, 2, 3))
    card(500, 20, 220, 132, "Granskningen" if sv else "Review", "Stämmer" if sv else "Stämmer (correct)",
         ["markerad av en människa" if sv else "marked by a human reviewer", "5 december 2026" if sv else "5 December 2026", "sparad med fingeravtryck" if sv else "saved with a fingerprint", "av uppgiften" if sv else "of the fact"])
    out.append(_arrow(242, 86, 256, 86)); out.append(_arrow(482, 86, 496, 86))
    # regel
    out.append(_box(20, 178, 700, 46, "var(--ochre-soft)", "var(--line)", 10))
    out.append(_text(370, 200, "Samma regel överallt: bekräftad = kontrollerad och granskningsdatumet har inte passerat" if sv else
                     "The same rule everywhere: confirmed = verified and the review date has not passed", 12.5, 650, "var(--ink)"))
    out.append(_text(370, 216, "efter 15 juni 2027 visar guiden och chatten inget belopp förrän uppgiften är kontrollerad igen" if sv else
                     "after 15 June 2027 the guide and the chat show no amount until the fact has been verified again", 10.8, 500, "var(--ink-2)"))
    out.append(_arrow(610, 154, 610, 174))
    uses = ([("Guiden", "Jämför lönen 33 000 kr", "med kravet 34 470 kr"), ("Granskningsappen", "Visar uppgiften med källor,", "status och datum"),
             ("MCP: evaluate_rule", "Ger beloppet för ett", "visst ansökningsdatum"), ("Chatten", "Beloppet ur uppslaget,", "länken ur källan")] if sv else
            [("The guide", "Compares a salary of 33,000", "with the requirement 34,470"), ("Review app", "Shows the fact with sources,", "status and dates"),
             ("MCP: evaluate_rule", "Gives the amount for a", "given application date"), ("The chat", "Amount from the lookup,", "link from the source")])
    for i, (h, a, b) in enumerate(uses):
        x = 20 + i * 178
        out.append(_box(x, 250, 166, 76, "var(--surface)", "var(--ink-3)", 9))
        out.append(_text(x + 12, 272, h, 12.5, 650, "var(--ink)", "start"))
        out.append(_text(x + 12, 292, a, 10.8, 500, "var(--ink-2)", "start"))
        out.append(_text(x + 12, 308, b, 10.8, 500, "var(--ink-2)", "start"))
        out.append(_arrow(x + 83, 226, x + 83, 246))
    out.append(_text(20, 352, "Dataversion 2a0d45580205, 18 december 2026. Beloppet ändras när lönekravet ändras." if sv else
                     "Data version 2a0d45580205, 18 December 2026. The amount changes when the salary requirement changes.", 11.5, 500, "var(--ink-3)", "start"))
    title = "En uppgift genom kedjan: lönekravet" if sv else "One fact through the chain: the salary requirement"
    desc = (("Migrationsverkets sida om lönekrav lästes av en AI-agent 3 december 2026. I underlaget är uppgiften se-c-salary 34 470 kronor i månaden, "
             "styrd av ansökningsdagen, kontrollerad av AI-agent och människa, att kontrollera igen senast 15 juni 2027. En människa markerade den som Stämmer 5 december 2026. "
             "Samma regel gäller överallt: bekräftad betyder kontrollerad och granskningsdatumet inte passerat. Uppgiften används av " + "; ".join(f"{h} ({a} {b})" for h, a, b in uses)
             + ". Dataversion 2a0d45580205, 18 december 2026.") if sv else
            ("The Migration Agency's page on salary requirements was read by an AI agent on 3 December 2026. In the knowledge base the fact se-c-salary is SEK 34,470 a month, "
             "governed by the application date, verified by an AI agent and a human reviewer, due for review by 15 June 2027. A human reviewer marked it Correct on 5 December 2026. "
             "The same rule applies everywhere: confirmed means verified and the review date not passed. The fact is used by " + "; ".join(f"{h} ({a} {b})" for h, a, b in uses)
             + ". Data version 2a0d45580205, 18 December 2026."))
    return _svg(740, 366, title, desc, "".join(out))


LP_REVIEW = [("SE", 885, 36), ("DK", 640, 0), ("NO", 480, 0), ("FI", 79, 0)]   # regmig provenance --today 2026-12-18


def lp_review_share(lang: str) -> str:
    """Kontrollerade uppgifter per land: bara AI-agent, eller AI-agent och människa (18 december 2026)."""
    sv = lang == "sv"
    names = {"SE": ("Sverige", "Sweden"), "DK": ("Danmark", "Denmark"), "NO": ("Norge", "Norway"), "FI": ("Finland", "Finland")}
    lab = ("AI-agent och människa", "Bara AI-agent") if sv else ("AI agent and human reviewer", "AI agent only")
    x0, w, rh, bh = 120, 520, 40, 16
    vmax = max(n for _, n, _ in LP_REVIEW)
    out = [f'<rect x="{x0}" y="14" width="14" height="14" rx="3" fill="var(--chart-skill)"/>', _text(x0 + 20, 26, lab[0], 12.5, 600, "var(--ink-2)", "start"),
           f'<rect x="{x0 + 200}" y="14" width="14" height="14" rx="3" fill="var(--chart-base)"/>', _text(x0 + 220, 26, lab[1], 12.5, 600, "var(--ink-2)", "start")]
    table = []
    for i, (c, n, h) in enumerate(LP_REVIEW):
        y = 48 + i * rh
        name = names[c][0 if sv else 1]
        wh, wa = w * h / vmax, w * (n - h) / vmax
        out.append(_text(8, y + 13, name, 13.5, 600, "var(--ink)", "start"))
        if h:
            out.append(f'<rect x="{x0}" y="{y}" width="{wh:.1f}" height="{bh}" rx="3" fill="var(--chart-skill)"><title>{E(name)}: {h} {E(lab[0].lower())}</title></rect>')
        out.append(f'<rect x="{x0 + wh + (2 if h else 0):.1f}" y="{y}" width="{wa:.1f}" height="{bh}" rx="3" fill="var(--chart-base)"><title>{E(name)}: {n - h} {E(lab[1].lower())}</title></rect>')
        val = (f"{_fmt(n, sv)} · {h} {'av människa' if sv else 'by a human reviewer'}") if h else _fmt(n, sv)
        out.append(_text(x0 + wh + wa + 10, y + 13, val, 12, 600, "var(--ink-2)", "start"))
        table.append(f'<tr><th scope="row">{E(name)}</th><td>{_fmt(n, sv)}</td><td>{h}</td><td>{_fmt(n - h, sv)}</td></tr>')
    note = ("Uppgifter med status kontrollerad, 18 december 2026. Källa: projektets eget kommando regmig provenance." if sv else
            "Facts with status verified, 18 December 2026. Source: the project's own command regmig provenance.")
    h_svg = 48 + len(LP_REVIEW) * rh + 18
    out.append(_text(8, h_svg, note, 11.5, 500, "var(--ink-3)", "start"))
    title = "Hur många uppgifter en människa har granskat" if sv else "How many facts a human reviewer has checked"
    desc = "; ".join(f"{names[c][0 if sv else 1]}: {n} {'kontrollerade, varav' if sv else 'verified, of which'} {h} {'också av människa' if sv else 'also by a human reviewer'}" for c, n, h in LP_REVIEW) + "."
    head = (f'<tr><th scope="col">{"Land" if sv else "Country"}</th><th scope="col">{"Kontrollerade" if sv else "Verified"}</th>'
            f'<th scope="col">{E(lab[0])}</th><th scope="col">{E(lab[1])}</th></tr>')
    return (_svg(780, h_svg + 10, title, desc, "".join(out)) + f'<details class="ins-data"><summary>{"Visa som tabell" if sv else "Show as table"}</summary>'
            f'<table><thead>{head}</thead><tbody>{"".join(table)}</tbody></table></details>')


def four_forms(lang: str) -> str:
    """Fyra former av delning i offentlig sektor: infrastruktur, lösningar, arbetsmetoder och kunskap."""
    sv = lang == "sv"
    cols = ([("Infrastruktur", ["plattformar, modeller,", "körmiljöer"], ["AI-verkstaden, Svea, Eneo,", "Gennai, Pair"], "var(--surface-2)"),
             ("Lösningar", ["färdiga tjänster", "och appar"], ["DELA, en chattbot,", "en delad app"], "var(--surface-2)"),
             ("Arbetsmetoder", ["skills, instruktioner,", "arbetsflöden, testfall"], ["Nav, Amsterdam, DINUM,", "Tønsbergs recept"], "var(--sage-soft)"),
             ("Kunskap", ["källbelagd, versionerad,", "maskinläsbar"], ["kunskapspaket,", "öppna data via MCP"], "var(--info-soft)")] if sv else
            [("Infrastructure", ["platforms, models,", "runtimes"], ["AI-verkstaden, Svea, Eneo,", "Gennai, Pair"], "var(--surface-2)"),
             ("Solutions", ["finished services", "and apps"], ["DELA, a chatbot,", "a shared app"], "var(--surface-2)"),
             ("Working methods", ["skills, instructions,", "workflows, test cases"], ["Nav, Amsterdam, DINUM,", "Tønsberg's recipes"], "var(--sage-soft)"),
             ("Knowledge", ["sourced, versioned,", "machine-readable"], ["knowledge packages,", "open data via MCP"], "var(--info-soft)")])
    q = (["Var körs AI?", "Vad används?", "Hur görs arbetet?", "Vad gäller?"] if sv else
         ["Where does AI run?", "What is used?", "How is the work done?", "What applies?"])
    out = [_DEFS]
    w, gap, x0 = 200, 14, 20
    for i, ((name, what, ex, fill), qq) in enumerate(zip(cols, q)):
        x = x0 + i * (w + gap)
        out.append(_box(x, 20, w, 170, fill, "var(--line-strong)", 12))
        out.append(_text(x + w / 2, 48, name, 15, 700))
        out.append(_text(x + w / 2, 72, qq, 12, 650, "var(--ochre-ink)"))
        for j, t in enumerate(what):
            out.append(_text(x + w / 2, 98 + j * 16, t, 11, 500, "var(--ink-2)"))
        out.append(_text(x + w / 2, 142, ("t.ex. " if sv else "e.g. ") + ex[0], 10.5, 500, "var(--ink-3)"))
        out.append(_text(x + w / 2, 158, ex[1], 10.5, 500, "var(--ink-3)"))
    xa, xb = x0, x0 + 2 * (w + gap) - gap
    out.append(f'<path d="M{xa} 204 v8 H{xb} v-8" fill="none" stroke="var(--ink-3)" stroke-width="1.5"/>')
    out.append(_text((xa + xb) / 2, 232, "ofta beroende av en viss teknisk miljö" if sv else "often depend on a particular technical environment", 12, 600, "var(--ink-3)"))
    xc, xd = x0 + 2 * (w + gap), x0 + 4 * (w + gap) - gap
    out.append(f'<path d="M{xc} 204 v8 H{xd} v-8" fill="none" stroke="var(--brand)" stroke-width="1.8"/>')
    out.append(_text((xc + xd) / 2, 232, "kan i större utsträckning användas i flera AI-miljöer" if sv else "can more readily be used across AI environments", 12, 650, "var(--brand)"))
    out.append(_text(440, 266, "Formerna kompletterar varandra. Indelningen är en analysmodell, inte initiativens egen beskrivning." if sv else
                     "The forms complement each other. The split is an analytical model, not the initiatives' own description.", 11.5, 500, "var(--ink-3)"))
    title = "Fyra former av delning" if sv else "Four forms of sharing"
    desc = (" ".join(f"{n}: {qq} {' '.join(w_)}. Exempel: {' '.join(e)}." for (n, w_, e, _), qq in zip(cols, q)) +
            " De två första är ofta beroende av en viss teknisk miljö. Arbetsmetoder och kunskap kan i större utsträckning användas i flera AI-miljöer." if sv else
            " ".join(f"{n}: {qq} {' '.join(w_)}. Examples: {' '.join(e)}." for (n, w_, e, _), qq in zip(cols, q)) +
            " The first two often depend on a particular technical environment. Working methods and knowledge can more readily be used across AI environments.")
    return _svg(880, 280, title, desc, "".join(out))


def three_layers(lang: str) -> str:
    """Generellt, nationellt och lokalt lager i en delad arbetsmetod, med klarspråk som exempel."""
    sv = lang == "sv"
    rows = ([("Generellt", "metoden: så skriver man begripligt", "principer för klarspråk, kontroller, testfall", "delas brett, även mellan länder", "var(--sage-soft)"),
             ("Nationellt", "regler och språk i landet", "språklagen, Myndigheternas skrivregler", "delas inom landet", "var(--info-soft)"),
             ("Lokalt", "organisationens egna val", "skrivhandbok, tilltal, ordlista, mallar", "ägs av organisationen", "var(--ochre-soft)")] if sv else
            [("General", "the method: how to write clearly", "plain-language principles, checks, test cases", "shared widely, even across countries", "var(--sage-soft)"),
             ("National", "rules and language of the country", "language law, national style guides", "shared within the country", "var(--info-soft)"),
             ("Local", "the organisation's own choices", "style guide, form of address, glossary, templates", "owned by the organisation", "var(--ochre-soft)")])
    out = [_DEFS]
    for i, (name, what, ex, who, fill) in enumerate(rows):
        y = 20 + i * 78
        out.append(_box(20, y, 640, 66, fill, "var(--line-strong)", 10))
        out.append(_text(40, y + 28, name, 15, 700, "var(--ink)", "start"))
        out.append(_text(170, y + 28, what, 12.5, 600, "var(--ink-2)", "start"))
        out.append(_text(170, y + 50, ("t.ex. " if sv else "e.g. ") + ex, 11.5, 500, "var(--ink-3)", "start"))
        out.append(_text(680, y + 38, who, 11.5, 600, "var(--ochre-ink)", "start"))
    out.append(_arrow(930, 236, 930, 30))
    out.append(f'<text x="954" y="133" font-size="11" font-weight="600" fill="var(--ink-3)" text-anchor="middle" font-family="var(--font-sans)" transform="rotate(-90 954 133)">{E("mer återanvändbart" if sv else "more reusable")}</text>')
    out.append(_text(460, 270, "Ett lokalt lager kan läggas ovanpå en delad metod i stället för att metoden skrivs om." if sv else
                     "A local layer can be added on top of a shared method instead of rewriting the method.", 12, 500, "var(--ink-3)"))
    title = "Tre lager i en delad arbetsmetod" if sv else "Three layers in a shared working method"
    desc = (" ".join(f"{n}: {w}, till exempel {e}. {o.capitalize()}." for n, w, e, o, _ in rows) + " Ju mer generellt lagret är, desto mer återanvändbart." if sv else
            " ".join(f"{n}: {w}, for example {e}. {o.capitalize()}." for n, w, e, o, _ in rows) + " The more general the layer, the more reusable it is.")
    return _svg(980, 284, title, desc, "".join(out))


def federated_package(lang: str) -> str:
    """Tänkt federerad modell: myndigheter förvaltar var sin del av ett gemensamt kunskapspaket som många tjänster läser."""
    sv = lang == "sv"
    orgs = ([("Migrationsverket", "arbetstillstånd, lönekrav"), ("Socialstyrelsen", "legitimation inom vården"),
             ("UHR", "bedömning av utländsk utbildning"), ("Skolverket", "lärarlegitimation"),
             ("Arbetsförmedlingen", "yrken och matchning"), ("Lärosäten", "kompletterande utbildning")] if sv else
            [("Migration Agency", "work permits, salary rules"), ("Nat. Board of Health", "licences in health care"),
             ("UHR", "recognition of foreign degrees"), ("Nat. Agency for Education", "teacher certification"),
             ("Public Employment Service", "occupations and matching"), ("Universities", "bridging programmes")])
    uses = (["vägledning för allmänheten", "AI-assistenter", "stöd för handläggare", "stöd för arbetsgivare", "Agent Skills", "API och MCP"] if sv else
            ["public guidance", "AI assistants", "caseworker support", "employer support", "Agent Skills", "API and MCP"])
    out = [_DEFS]
    for i, (o, part) in enumerate(orgs):
        y = 20 + i * 48
        out.append(_box(20, y, 250, 40, "var(--surface)", "var(--line-strong)", 8))
        out.append(_text(32, y + 17, o, 12, 700, "var(--ink)", "start"))
        out.append(_text(32, y + 33, part, 10.5, 500, "var(--ink-2)", "start"))
        out.append(_arrow(272, y + 20, 334, 160))
    out.append(_box(340, 96, 220, 128, "var(--info-soft)", "var(--brand)", 12, 'stroke-width="2"'))
    for j, t in enumerate(["Gemensamt", "kunskapspaket", "", "källor, datum, ägare", "versioner, konflikter"] if sv else
                          ["Shared", "knowledge package", "", "sources, dates, owners", "versions, conflicts"]):
        if t:
            out.append(_text(450, 128 + j * 20, t, 15 if j < 2 else 11.5, 700 if j < 2 else 500, "var(--brand)" if j < 2 else "var(--ink-2)"))
    for i, u in enumerate(uses):
        y = 30 + i * 46
        out.append(_arrow(562, 160, 624, y + 16))
        out.append(_box(630, y, 230, 32, "var(--sage-soft)", "var(--line-strong)", 8))
        out.append(_text(745, y + 21, u, 12, 600))
    out.append(_text(440, 322, "Möjlig framtida samverkansmodell, inte ett befintligt myndighetssamarbete." if sv else
                     "A possible future model of collaboration, not an existing partnership between agencies.", 12, 650, "var(--ochre-ink)"))
    title = "En tänkt federerad modell för ett gemensamt kunskapspaket" if sv else "A possible federated model for a shared knowledge package"
    desc = ("Sex aktörer förvaltar var sin del: " + "; ".join(f"{o}: {p}" for o, p in orgs) +
            ". Delarna sätts samman till ett gemensamt kunskapspaket med källor, datum, ägare, versioner och konflikter. Samma paket kan användas för "
            + ", ".join(uses) + ". Modellen är en möjlig framtida samverkansmodell, inte ett befintligt myndighetssamarbete." if sv else
            "Six organisations each maintain their own part: " + "; ".join(f"{o}: {p}" for o, p in orgs) +
            ". The parts are combined into a shared knowledge package with sources, dates, owners, versions and conflicts. The same package can serve "
            + ", ".join(uses) + ". The model is a possible future model of collaboration, not an existing partnership between agencies.")
    return _svg(880, 340, title, desc, "".join(out))


FIGURES = {"kunskapspaket": knowledge_package, "plattformar": many_platforms, "kretslopp": improvement_cycle,
           "modeller": models_chart, "falltyper": case_types_chart, "osedda": heldout_chart, "omvandling": conversion_chart,
           "overlapp": overlap_chart, "resurser": resources_chart,
           "arbetsprocess": agent_process, "budget": budget_split, "budgetkurva": budget_quality,
           "uppgift": fact_anatomy, "spektrum": structure_spectrum, "arkitektur": layered_architecture, "livscykel": fact_lifecycle,
           "byggstenar": building_blocks, "tre-kommuner": three_municipalities,
           "lp-tidslinje": lp_timeline, "lp-ett-underlag": lp_one_base, "lp-granskning": lp_review_share,
           "lp-mcp": lp_mcp, "lp-sparbarhet": lp_trace,
           "fyra-former": four_forms, "tre-lager": three_layers, "federerat-paket": federated_package}


def figure(fid: str, lang: str) -> str:
    return FIGURES[fid](lang)

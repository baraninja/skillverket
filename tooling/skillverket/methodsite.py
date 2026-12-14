# SPDX-License-Identifier: Apache-2.0
"""Metodbibliotekets sidor på webbplatsen (ADR-0009), på svenska och engelska.

Allt innehåll kommer från methods/<id>.yaml (metodens gemensamma källa), sources/, skillregistret och
taxonomins metodområden. Sidmallarna innehåller bara rubriker och gränssnittstext; en ny metod eller ett
nytt område slår igenom utan att något här ändras.

Sökvägar:
  sv  metodbibliotek/index.html · metodbibliotek/<område>/index.html · metodbibliotek/metoder/<id>/index.html
  en  en/method-library/index.html · en/method-library/<area>/index.html · en/method-library/methods/<id>/index.html
"""
from __future__ import annotations

import html

from . import core, design

E = html.escape

ROOTS = {"sv": "metodbibliotek", "en": "en/method-library"}
METHOD_DIR = {"sv": "metoder", "en": "methods"}

UI = {
    "sv": {
        "library": "Metodbiblioteket", "start": "Start", "area": "Metodområde", "areas": "Metodområden", "methods": "metoder", "method": "Metod",
        "lead": "Etablerade metoder, teorier och tankemodeller för att tänka, analysera, besluta, lära och samarbeta – förklarade med källor och begränsningar, och nedladdningsbara som AI-skills.",
        "eyebrow": "Method Library",
        "what": "Vad metoden är", "theory": "Teoretisk grund", "origin": "Ursprung", "when": "När metoden passar", "not_when": "När den inte passar",
        "how": "Så går det till", "examples": "Exempel", "public": "Offentlig sektor", "general": "Allmänt",
        "evidence": "Vetenskapligt stöd och begränsningar", "evidence_type": "Kunskapsgrund", "limitations": "Begränsningar",
        "misreadings": "Vanliga feltolkningar", "sources": "Källor och vidare läsning", "reading": "Vidare läsning",
        "related": "Relaterade och kompletterande metoder", "use_ai": "Använd metoden med AI", "aka": "Även kallad",
        "skill_intro": "Metoden finns som AI-skill. Ladda ner den eller installera hela verktygslådan för området.",
        "download": "Ladda ner skillen (zip)", "skill_page": "Om skillen: testning, risk och plattformar", "toolbox": "Verktygslådan för området",
        "prompts": "Exempel på frågor", "trademark": "Varumärke och rättigheter", "review": "Granskning",
        "not_reviewed": "Metodbeskrivningen är framtagen med AI-stöd och kontrollerad mot källorna, men inte granskad av en namngiven ämnesexpert.",
        "reviewed": "Metodbeskrivningen är granskad av {who} ({date}).",
        "checked": "Senast kontrollerad", "skill": "AI-skill", "implemented_by": "Genomförs av", "missing_skill": "Skillen är ännu inte publicerad i den stabila kanalen.",
        "all_methods": "Alla metoder", "areas_lead": "Nio områden. Varje område är också en verktygslåda som kan installeras i sin helhet.",
        "how_title": "Så är biblioteket uppbyggt",
        "how_1": "<strong>Metoden</strong> beskrivs med teori, användning, exempel, kunskapsgrund, begränsningar och källor – läsbart utan AI.",
        "how_2": "<strong>AI-skillen</strong> operationaliserar metoden i konkreta steg, granskningskriterier och resultatformat. Samma skill kan genomföra flera närliggande metoder.",
        "how_3": "<strong>Verktygslådan</strong> samlar ett områdes skills för installation i Claude Code, Codex, Gemini CLI och – via zip – Microsoft 365 Copilot.",
        "evidence_title": "Kunskapsgrund – hur säker är metoden?",
        "evidence_lead": "Metoderna har olika status. Vi skiljer empiriskt prövade metoder från formella metoder, teoretiska ramverk, beprövad praxis, praktiska heuristiker och populärmodeller.",
        "principle": "Offentlig sektor som utgångspunkt – universella metoder där det är möjligt.",
        "lang_note": "Skillinstruktionerna är på engelska och svarar på användarens språk. Metodsidorna finns på svenska och engelska.",
        "install_cc": "Claude Code", "install_other": "Codex och Gemini CLI", "install_zip": "Zip-fil (t.ex. Microsoft 365 Copilot eller Claude.ai)",
        "complements": "Kompletterar", "same_area": "Fler metoder i området", "also_by": "Metoden genomförs också av", "count_in": "{n} metoder · {k} skills",
    },
    "en": {
        "library": "Method Library", "start": "Home", "area": "Method area", "areas": "Method areas", "methods": "methods", "method": "Method",
        "lead": "Established methods, theories and thinking tools for reasoning, analysis, decisions, learning and collaboration – explained with sources and limitations, and downloadable as AI skills.",
        "eyebrow": "Skillverket",
        "what": "What the method is", "theory": "Theoretical basis", "origin": "Origin", "when": "When to use it", "not_when": "When not to use it",
        "how": "How it works", "examples": "Examples", "public": "Public sector", "general": "General",
        "evidence": "Evidence and limitations", "evidence_type": "Evidence base", "limitations": "Limitations",
        "misreadings": "Common misreadings", "sources": "Sources and further reading", "reading": "Further reading",
        "related": "Related and complementary methods", "use_ai": "Use the method with AI", "aka": "Also known as",
        "skill_intro": "The method is available as an AI skill. Download it, or install the whole toolbox for the area.",
        "download": "Download the skill (zip)", "skill_page": "About the skill: testing, risk and platforms (Swedish)", "toolbox": "The toolbox for this area",
        "prompts": "Example prompts", "trademark": "Trademarks and rights", "review": "Review",
        "not_reviewed": "This method description was prepared with AI support and checked against the sources, but has not been reviewed by a named subject expert.",
        "reviewed": "This method description was reviewed by {who} ({date}).",
        "checked": "Last checked", "skill": "AI skill", "implemented_by": "Implemented by", "missing_skill": "The skill is not yet published in the stable channel.",
        "all_methods": "All methods", "areas_lead": "Nine areas. Each area is also a toolbox that can be installed as a whole.",
        "how_title": "How the library works",
        "how_1": "<strong>The method</strong> is described with its theory, use, examples, evidence base, limitations and sources – readable without AI.",
        "how_2": "<strong>The AI skill</strong> operationalises the method as concrete steps, review criteria and output formats. One skill can implement several closely related methods.",
        "how_3": "<strong>The toolbox</strong> bundles an area's skills for installation in Claude Code, Codex, Gemini CLI and – as zip files – Microsoft 365 Copilot.",
        "evidence_title": "Evidence base – how solid is the method?",
        "evidence_lead": "Methods differ in status. We distinguish empirically tested methods from formal methods, theoretical frameworks, established practice, practical heuristics and popular models.",
        "principle": "The public sector as a starting point – universal methods wherever possible.",
        "lang_note": "Skill instructions are in English and the skills answer in the user's language. Method pages are available in Swedish and English.",
        "install_cc": "Claude Code", "install_other": "Codex and Gemini CLI", "install_zip": "Zip file (e.g. Microsoft 365 Copilot or Claude.ai)",
        "also_by": "The method is also implemented by", "complements": "Complements", "same_area": "More methods in this area", "count_in": "{n} methods · {k} skills",
    },
}


def L(obj, lang: str) -> str:
    if isinstance(obj, dict):
        return obj.get(lang) or obj.get("en") or obj.get("sv") or ""
    return "" if obj is None else str(obj)


def LL(obj, lang: str) -> list[str]:
    if isinstance(obj, dict):
        return obj.get(lang) or obj.get("en") or obj.get("sv") or []
    return []


def area_path(area_id: str, lang: str) -> str:
    return f"{ROOTS[lang]}/{area_id}/index.html"


def method_path(mid: str, lang: str) -> str:
    return f"{ROOTS[lang]}/{METHOD_DIR[lang]}/{mid}/index.html"


def paras(text: str) -> str:
    """Stycken och enkla listor ur metodfilens fritext (markdown-delmängd)."""
    from .website import md
    return md(text or "", 1)


def ev_badge(m: dict, lang: str, tax: dict) -> str:
    t = m["evidence"]["type"]
    info = tax.get("method_evidence_types", {}).get(t, {})
    return (f'<span class="badge ev ev-{E(t)}" title="{E(L({"sv": info.get("description_sv", ""), "en": info.get("description_en", "")}, lang))}">'
            f'{E(info.get(lang) or info.get("sv") or t)}</span>')


def area_obj(area_id: str, tax: dict) -> dict:
    return next((a for a in tax.get("method_areas", []) if a["id"] == area_id), {"id": area_id, "sv": area_id, "en": area_id})


def method_card(m: dict, lang: str, up: str, tax: dict, by_id: dict) -> str:
    a = area_obj(m["area"], tax)
    skill = next((by_id[s] for s in m.get("skills") or [] if s in by_id), None)
    sk = f'<span class="platforms">{E(UI[lang]["skill"])}: {E(L(skill["name"], lang))}</span>' if skill else ""
    return (f'<article class="card method-card acc-{design.accent(a)}">'
            f'<div class="kicker"><span class="tile">{design.icon(design.icon_name(a), 20)}</span><span class="cat">{E(L(a, lang))}</span></div>'
            f'<h3><a href="{up}{method_path(m["id"], lang)}">{E(L(m["name"], lang))}</a></h3><p>{E(L(m["summary"], lang))}</p>'
            f'<div class="foot">{ev_badge(m, lang, tax)}{sk}</div></article>')


def area_card(a: dict, lang: str, up: str, by_id: dict) -> str:
    ms = core.area_methods(a["id"])
    col = next((c for c in core.method_area_collections() if c["area"] == a["id"]), {"skills": []})
    k = len([s for s in col["skills"] if s in by_id])
    meta = UI[lang]["count_in"].format(n=len(ms), k=k)
    return (f'<article class="card cover-card acc-{design.accent(a)}">{design.category_illustration(a)}'
            f'<div class="body"><span class="count">{E(meta)}</span><h3><a href="{up}{area_path(a["id"], lang)}">{E(L(a, lang))}</a></h3>'
            f'<p>{E(a.get("description_" + lang) or a.get("description_sv", ""))}</p></div></article>')


def crumbs(items: list[tuple[str, str]]) -> str:
    return ('<nav class="breadcrumb" aria-label="Breadcrumbs">' + ' <span aria-hidden="true">/</span> '.join(
        f'<a href="{E(h)}">{E(t)}</a>' if h else f'<span aria-current="page">{E(t)}</span>' for h, t in items) + "</nav>")


def library_home(lang: str, tax: dict, by_id: dict) -> str:
    u = UI[lang]
    up = "../" * ROOTS[lang].count("/") + "../"
    areas = tax.get("method_areas", [])
    cards = "".join(f"<li>{area_card(a, lang, up, by_id)}</li>" for a in areas)
    evs = "".join(f'<li><span class="badge ev ev-{E(k)}">{E(v.get(lang) or v["sv"])}</span> <span>{E(v.get("description_" + lang) or v.get("description_sv", ""))}</span></li>'
                  for k, v in tax.get("method_evidence_types", {}).items())
    index = []
    for a in areas:
        ms = core.area_methods(a["id"])
        if ms:
            items = "".join(f'<li><a href="{up}{method_path(m["id"], lang)}">{E(L(m["name"], lang))}</a> {ev_badge(m, lang, tax)}</li>' for m in ms)
            index.append(f'<div><h3><a href="{up}{area_path(a["id"], lang)}">{E(L(a, lang))}</a></h3><ul class="method-index">{items}</ul></div>')
    from .website import page_head, section_head
    return (page_head(u["library"], E(u["lead"]), u["eyebrow"], extra=f'<p class="small muted" style="margin-top:var(--s-3)">{E(u["principle"])} {E(u["lang_note"])}</p>')
            + section_head(u["areas"], E(u["areas_lead"])) + f'<ul class="grid">{cards}</ul>'
            + f'<section class="section"><div class="panels"><div class="panel"><h2 style="margin-top:0">{E(u["how_title"])}</h2>'
              f'<ol><li>{u["how_1"]}</li><li>{u["how_2"]}</li><li>{u["how_3"]}</li></ol></div>'
              f'<div class="panel"><h2 style="margin-top:0">{E(u["evidence_title"])}</h2><p>{E(u["evidence_lead"])}</p><ul class="ev-legend">{evs}</ul></div></div></section>'
            + section_head(u["all_methods"], f"{len(core.methods())} {u['methods']}") + f'<div class="method-columns">{"".join(index)}</div>')


def skill_use_panel(r: dict, tax: dict, up: str, u: dict) -> str:
    """Huvudskillen som en sammanhållen ruta: namn, beskrivning, status och knapparna i samma komponent."""
    from .website import asset, card_values
    v = {k: E(str(x)) for k, x in card_values(r, tax, up).items()}
    return (f'<div class="panel skill-use acc-{v["acc"]}">'
            f'<div class="skill-use-head"><span class="tile"><svg width="20" height="20" aria-hidden="true" focusable="false"><use href="{asset(up, "icons.svg")}#i-{v["icon"]}"></use></svg></span>'
            f'<div><p class="skill-use-kicker">{E(u["skill"])} · {v["cat"]}</p><h3><a href="{v["href"]}">{v["name"]}</a></h3></div></div>'
            f'<p class="skill-use-summary">{v["summary"]}</p>'
            f'<div class="skill-use-meta"><span class="badge tier-{v["tier"]}" title="{v["tier_title"]}">{v["tier_label"]}</span>'
            f'<span class="risk risk-{v["risk"]}" title="{v["risk_title"]}"><span class="meter" aria-hidden="true"><i></i><i></i><i></i></span>{v["risk_label"]}</span>'
            f'<span class="platforms" title="{v["plat_title"]}">{v["plat"]}</span></div>'
            f'<div class="btn-row"><a class="btn" href="{up}{E(r["package"]["zip"])}" download>{design.icon("download", 18)} {E(u["download"])}</a>'
            f'<a class="btn secondary" href="{v["href"]}">{E(u["skill_page"])}</a></div></div>')


def toolbox_install(a: dict, lang: str, up: str, by_id: dict | None = None) -> str:
    """Installationsruta för områdets verktygslåda. Tom sträng om lådan saknar publicerade skills (ingen sida finns då)."""
    col = next((c for c in core.method_area_collections() if c["area"] == a["id"]), {"skills": []})
    if by_id is not None and not any(s in by_id for s in col["skills"]):
        return ""
    proj = core.project()
    tid = f"{a['id']}-toolbox"
    repo = proj["github_repo"]
    u = UI[lang]
    return (f'<div class="panel acc-{design.accent(a)}"><h3 style="margin-top:0">{E(u["toolbox"])}: <code>{E(tid)}</code></h3>'
            f'<p><strong>{E(u["install_cc"])}</strong></p><pre><code>/plugin marketplace add {E(repo)}\n/plugin install {E(tid)}@{E(proj["name"])}</code></pre>'
            f'<p><strong>{E(u["install_other"])}</strong></p><pre><code>codex plugin marketplace add {E(repo)}\ncodex plugin add {E(tid)}@{E(proj["name"])}\n\n'
            f'gemini skills install https://github.com/{E(repo)}.git --path plugins/{E(tid)}/skills</code></pre>'
            f'<p><a class="btn secondary" href="{up}packages/collections/{E(tid)}.zip" download>{design.icon("download", 18)} {E(tid)}.zip</a> '
            f'<a class="btn ghost" href="{up}verktygslador/{E(tid)}/index.html">{E(u["toolbox"])}</a></p></div>')


def area_page(a: dict, lang: str, tax: dict, by_id: dict) -> str:
    u = UI[lang]
    up = "../" * (ROOTS[lang].count("/") + 2)
    ms = core.area_methods(a["id"])
    from .website import page_head
    head = page_head(L(a, lang), E(a.get("description_" + lang) or a.get("description_sv", "")), f'{u["area"]} · {len(ms)} {u["methods"]}',
                     [(f"{up}{'en/index.html' if lang == 'en' else 'index.html'}", u["start"]), (f"{up}{ROOTS[lang]}/index.html", u["library"]), ("", L(a, lang))])
    cards = "".join(f"<li>{method_card(m, lang, up, tax, by_id)}</li>" for m in ms)
    return (f'<div class="banner-ill acc-{design.accent(a)}">{design.category_illustration(a, "banner")}</div>' + head
            + f'<ul class="grid">{cards}</ul>' + toolbox_install(a, lang, up, by_id))


def _list(items: list[str], cls: str = "") -> str:
    from .website import md
    if not items:
        return ""
    return f'<ul{f" class={cls}" if cls else ""}>' + "".join(f"<li>{md(x, 1)[3:-4] if md(x, 1).startswith('<p>') else E(x)}</li>" for x in items) + "</ul>"


def _src_item(s: dict) -> str:
    link = f' – <a href="{E(s["url"])}">{E(s["url"].split("//")[-1].split("/")[0])}</a>' if s.get("url") else ""
    year = f' ({E(str(s["published"]))})' if s.get("published") else ""
    return f'<li><strong>{E(s["title"])}</strong>. {E(s["author_org"])}{year}{link}</li>'


def method_page(m: dict, lang: str, tax: dict, by_id: dict, srcs: dict) -> str:
    u = UI[lang]
    up = "../" * (ROOTS[lang].count("/") + 3)
    a = area_obj(m["area"], tax)
    ms = core.methods()
    from .website import card
    aka = f'<p class="small muted">{E(u["aka"])}: {E(", ".join(m["aka"]))}</p>' if m.get("aka") else ""
    secs = []
    what = f'<section id="vad"><h2>{E(u["what"])}</h2>{paras(L(m["what"], lang))}'
    if m.get("theory"):
        what += f'<h3>{E(u["theory"])}</h3>{paras(L(m["theory"], lang))}'
    what += f'<h3>{E(u["origin"])}</h3>{paras(L(m["origin"], lang))}</section>'
    secs.append(what)
    when = f'<section id="nar"><h2>{E(u["when"])}</h2>{_list(LL(m["when"], lang), "checklist")}'
    if m.get("not_when"):
        when += f'<h3>{E(u["not_when"])}</h3>{_list(LL(m["not_when"], lang))}'
    secs.append(when + "</section>")
    steps = "".join(f"<li>{E(x)}</li>" for x in LL(m["steps"], lang))
    secs.append(f'<section id="hur"><h2>{E(u["how"])}</h2><ol class="method-steps">{steps}</ol></section>')
    exs = "".join(f'<li><article class="card example"><span class="badge plain">{E(u["public" if x["context"] == "public" else "general"])}</span>'
                  f'<h3>{E(L(x["title"], lang))}</h3>{paras(L(x["text"], lang))}</article></li>' for x in m["examples"])
    secs.append(f'<section id="exempel"><h2>{E(u["examples"])}</h2><ul class="grid wide">{exs}</ul></section>')
    ev = (f'<section id="belagg"><h2>{E(u["evidence"])}</h2><p><strong>{E(u["evidence_type"])}:</strong> {ev_badge(m, lang, tax)}</p>'
          f'{paras(L(m["evidence"]["note"], lang))}<h3>{E(u["limitations"])}</h3>{_list(LL(m["limitations"], lang))}')
    if m.get("misreadings"):
        ev += f'<h3>{E(u["misreadings"])}</h3>{_list(LL(m["misreadings"], lang))}'
    if m.get("trademark"):
        ev += f'<div class="callout info">{design.icon("info")}<div><p><strong>{E(u["trademark"])}.</strong> {E(L(m["trademark"], lang))}</p></div></div>'
    secs.append(ev + "</section>")
    src_items = "".join(_src_item(srcs[s]) for s in m["sources"] if s in srcs)
    read_items = "".join(_src_item(srcs[s]) for s in m.get("reading") or [] if s in srcs)
    secs.append(f'<section id="kallor"><h2>{E(u["sources"])}</h2><ul>{src_items}</ul>'
                + (f'<h3>{E(u["reading"])}</h3><ul>{read_items}</ul>' if read_items else "") + "</section>")
    comp = "".join(f'<li><a href="{up}{method_path(c["method"], lang)}"><strong>{E(L(ms[c["method"]]["name"], lang))}</strong></a> – {E(L(c["why"], lang))}</li>'
                   for c in m.get("complementary") or [] if c["method"] in ms)
    others = [x for x in core.area_methods(m["area"]) if x["id"] != m["id"] and x["id"] not in {c["method"] for c in m.get("complementary") or []}]
    rel = f'<section id="relaterat"><h2>{E(u["related"])}</h2>'
    if comp:
        rel += f'<ul class="complements">{comp}</ul>'
    if others:
        rel += f'<h3>{E(u["same_area"])}</h3><ul class="grid tight">' + "".join(f"<li>{method_card(x, lang, up, tax, by_id)}</li>" for x in others[:6]) + "</ul>"
    secs.append(rel + "</section>")
    # AI-skill: huvudskill och övriga skills som genomför metoden
    skills = [by_id[s] for s in m.get("skills") or [] if s in by_id]
    ai = f'<section id="ai"><h2>{E(u["use_ai"])}</h2>'
    if skills:
        main = skills[0]
        ai += f'<p>{E(u["skill_intro"])}</p>' + skill_use_panel(main, tax, up, u)
        if len(skills) > 1:
            ai += f'<h3>{E(u["also_by"])}</h3><ul class="grid tight">' + "".join(f"<li>{card(s, tax, up)}</li>" for s in skills[1:]) + "</ul>"
        prompts = LL(m.get("example_prompts") or {}, lang)
        if prompts:
            ai += f'<h3>{E(u["prompts"])}</h3><ul class="prompts">' + "".join(f"<li>{E(p)}</li>" for p in prompts) + "</ul>"
        ai += toolbox_install(a, lang, up, by_id)
    else:
        ai += f'<p>{E(u["missing_skill"])}</p>'
    secs.append(ai + "</section>")
    hr = (m.get("review") or {}).get("human_review")
    review = E(u["reviewed"].format(who=hr.get("reviewer", ""), date=hr.get("date", ""))) if hr else E(u["not_reviewed"])
    toc = [("vad", u["what"]), ("nar", u["when"]), ("hur", u["how"]), ("exempel", u["examples"]), ("belagg", u["evidence"]),
           ("kallor", u["sources"]), ("relaterat", u["related"]), ("ai", u["use_ai"])]
    toc_html = "".join(f'<li><a href="#{k}">{E(t)}</a></li>' for k, t in toc)
    skill_dd = ", ".join(f'<a href="{up}skills/{E(s["id"])}/index.html">{E(L(s["name"], lang))}</a>' for s in skills) or "–"
    head = (crumbs([(f"{up}{'en/index.html' if lang == 'en' else 'index.html'}", u["start"]), (f"{up}{ROOTS[lang]}/index.html", u["library"]),
                    (f"{up}{area_path(a['id'], lang)}", L(a, lang))])
            + f'<header class="skill-head acc-{design.accent(a)}"><span class="tile lg">{design.icon(design.icon_name(a))}</span><div>'
              f'<p class="eyebrow">{E(u["method"])} · {E(L(a, lang))}</p><h1>{E(L(m["name"], lang))}</h1><p class="lead">{E(L(m["summary"], lang))}</p>{aka}'
              f'<div class="badges">{ev_badge(m, lang, tax)}</div>'
              + (f'<div class="btn-row"><a class="btn" href="#ai">{design.icon("download", 18)} {E(u["use_ai"])}</a></div>' if skills else "")
            + "</div></header>")
    facts = (f'<aside class="facts" aria-label="{E(u["method"])}"><h2>{E(u["method"])}</h2><dl>'
             f'<dt>{E(u["area"])}</dt><dd><a href="{up}{area_path(a["id"], lang)}">{E(L(a, lang))}</a></dd>'
             f'<dt>{E(u["evidence_type"])}</dt><dd>{E((tax.get("method_evidence_types", {}).get(m["evidence"]["type"], {}) or {}).get(lang, m["evidence"]["type"]))}</dd>'
             f'<dt>{E(u["implemented_by"])}</dt><dd>{skill_dd}</dd>'
             f'<dt>{E(u["checked"])}</dt><dd>{E(str(m.get("last_checked", "–")))}</dd>'
             f'<dt>Id</dt><dd><code>{E(m["id"])}</code></dd></dl>'
             f'<p class="small muted">{review}</p><ul class="toc">{toc_html}</ul></aside>')
    return head + f'<div class="skill-body"><div class="main">{"".join(secs)}</div>{facts}</div>'


EN_ABOUT = """<header class="page-head"><p class="eyebrow">About</p><h1>Skillverket</h1>
<p class="lead">Skillverket is an open, vendor-independent collection of AI skills, built for the Swedish public sector and published under open licences.</p></header>
<div class="prose">
<p>A <em>skill</em> is a folder of instructions, method support, templates and examples that an AI assistant loads when a task calls for it. Skillverket's skills follow the open <a href="https://agentskills.io">Agent Skills</a> standard and are packaged for Claude Code, OpenAI Codex, Gemini CLI and Microsoft 365 Copilot.</p>
<p>Most of Skillverket is in Swedish. The <a href="method-library/index.html">Method Library</a> is international: established methods, theories and thinking tools, explained in English and Swedish, with skill instructions in English that answer in the user's language.</p>
<h2>Good to know</h2>
<ul><li>Skills support people; they do not make decisions or guarantee correct results. Test, review and adapt them.</li>
<li>Skills have different maturity levels, shown on each skill. None has yet been reviewed by a named human expert unless stated.</li>
<li>Skillverket is an independent initiative. Despite the name, it is not a government agency and is not endorsed by any agency, SKR or AI vendor.</li></ul>
<h2>Licences</h2>
<p>Content CC BY 4.0, code Apache-2.0. The name Skillverket is not covered by the licences. Source code: <a href="https://github.com/{repo}">github.com/{repo}</a>.</p>
</div>"""


def build(write, records: list[dict]):
    """Skriver Metodbibliotekets sidor med ``write(rel, title, body, current, desc, lang=, alt=)``."""
    tax = core.taxonomy()
    by_id = {r["id"]: r for r in records if not r["internal"]}
    srcs = core.sources()
    ms = {k: v for k, v in core.methods().items() if "_error" not in v}
    home_rel = {l: f"{ROOTS[l]}/index.html" for l in ROOTS}
    for lang in ROOTS:
        write(home_rel[lang], UI[lang]["library"], library_home(lang, tax, by_id), home_rel["sv"] if lang == "sv" else home_rel["en"],
              UI[lang]["lead"], lang=lang, alt=home_rel)
        for a in tax.get("method_areas", []):
            alt = {l: area_path(a["id"], l) for l in ROOTS}
            write(alt[lang], f'{L(a, lang)} – {UI[lang]["library"]}', area_page(a, lang, tax, by_id), home_rel[lang],
                  a.get("description_" + lang) or a.get("description_sv", ""), lang=lang, alt=alt)
        for mid, m in sorted(ms.items()):
            alt = {l: method_path(mid, l) for l in ROOTS}
            write(alt[lang], f'{L(m["name"], lang)} – {UI[lang]["library"]}', method_page(m, lang, tax, by_id, srcs), home_rel[lang],
                  L(m["summary"], lang), lang=lang, alt=alt)
    write("en/index.html", "About Skillverket", EN_ABOUT.replace("{repo}", E(core.project()["github_repo"])), "en/index.html",
          "Skillverket is an open, vendor-independent collection of AI skills.", lang="en", alt={"sv": "om/index.html", "en": "en/index.html"})


def hero_note() -> str:
    """Kort förklaring av Metodbiblioteket i startsidans huvudsektion."""
    if not core.methods():
        return ""
    n = len(core.methods())
    return (f'<p class="hero-note"><a href="metodbibliotek/index.html"><strong>Metodbiblioteket</strong></a> förklarar {n} etablerade metoder '
            "– som förändringsteori, pre&#8209;mortem och analys av konkurrerande hypoteser – med teori, exempel, källor och begränsningar. "
            "Varje metod finns också som AI-skill.</p>")


def home_section(records: list[dict]) -> str:
    """Ingång på den svenska startsidan."""
    tax = core.taxonomy()
    areas = tax.get("method_areas", [])
    if not core.methods():
        return ""
    by_id = {r["id"]: r for r in records if not r["internal"]}
    from .website import section_head
    cards = "".join(f"<li>{area_card(a, 'sv', '', by_id)}</li>" for a in areas)
    return ('<section class="section"><div class="wrap">'
            + section_head("Metodbiblioteket", f"{len(core.methods())} etablerade metoder för att tänka, analysera, besluta och lära – med källor, kunskapsgrund och begränsningar. Varje metod kan laddas ner som AI-skill.",
                           ("metodbibliotek/index.html", "Öppna Metodbiblioteket"))
            + f'<ul class="grid tight">{cards}</ul></div></section>')

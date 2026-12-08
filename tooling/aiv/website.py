"""Genererar den statiska marketplace-webbplatsen från katalogregistret.

Ingen ramverksberoende: ren HTML, en CSS-fil och en liten JavaScript-fil för sökning.
Allt innehåll kommer från registret, så katalogen behöver aldrig underhållas manuellt.
"""
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

from . import core

SITE_ASSETS = core.ROOT / "website" / "assets"
SITE_PAGES = core.ROOT / "website" / "pages"
E = html.escape

LOGO = (
    '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true" focusable="false">'
    '<rect x="1" y="1" width="32" height="32" rx="8" fill="#b8741a"/>'
    '<path d="M9 24 L17 9 L25 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M12.5 18.5 H21.5" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    '<circle cx="17" cy="9" r="2.2" fill="#143d30"/></svg>'
)

NAV = [("index.html", "Start"), ("katalog/index.html", "Katalog"), ("verktygslador/index.html", "Verktygslådor"),
       ("plattformar/index.html", "Installera"), ("kvalitet/index.html", "Kvalitet"), ("roadmap/index.html", "Roadmap"),
       ("bidra/index.html", "Bidra")]

STATUS_BADGE = {
    "under-utveckling": "grey", "strukturellt-verifierad": "blue", "funktionellt-testad": "blue",
    "ai-metodgranskad": "blue", "manskligt-metodgranskad": "", "plattformstestad": "", "pilot": "",
    "produktionsklar": "", "behover-uppdateras": "red", "avvecklad": "red",
}
RISK_BADGE = {"lag": "grey", "medel": "ochre", "hog": "red"}


# ---------------------------------------------------------------- minimal markdown

def md(text: str) -> str:
    """Liten markdown-renderare för referensfiler (rubriker, listor, tabeller, kod, stycken)."""
    out, para, lst, table, code = [], [], None, [], None

    def inline(s):
        s = E(s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<em>\1</em>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
        return s

    def flush():
        nonlocal para, lst, table
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []
        if lst:
            tag = lst[0]
            out.append(f"<{tag}>" + "".join(f"<li>{inline(i)}</li>" for i in lst[1]) + f"</{tag}>")
            lst = None
        if table:
            rows = [r for r in table if not re.match(r"^\|\s*:?-{2,}", r)]
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            h = "".join(f"<th>{inline(c)}</th>" for c in cells[0])
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in cells[1:])
            out.append(f'<div class="table-wrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
            table = []

    for line in text.splitlines():
        if code is not None:
            if line.startswith("```"):
                out.append("<pre><code>" + E("\n".join(code)) + "</code></pre>")
                code = None
            else:
                code.append(line)
            continue
        if line.startswith("```"):
            flush()
            code = []
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            flush()
            lvl = min(len(m.group(1)) + 1, 5)
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            continue
        if line.startswith("|"):
            if para or lst:
                flush()
            table.append(line)
            continue
        elif table:
            flush()
        m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(?:\[[ x]\]\s+)?(.*)", line)
        if m:
            if para:
                flush()
            tag = "ol" if re.match(r"^\s*\d+\.", line) else "ul"
            if lst is None:
                lst = (tag, [])
            lst[1].append(m.group(1))
            continue
        if not line.strip():
            flush()
            continue
        if lst and line.startswith("  "):
            lst[1][-1] += " " + line.strip()
            continue
        para.append(line.strip())
    flush()
    return "\n".join(out)


# ---------------------------------------------------------------- layout

def page(title: str, body: str, depth: int, current: str = "", description: str = "") -> str:
    up = "../" * depth
    nav = "".join(
        f'<li><a href="{up}{href}"{" aria-current=\"page\"" if href == current else ""}>{E(label)}</a></li>' for href, label in NAV
    )
    desc = E(description or "AI-verkstaden – en öppen, kvalitetssäkrad och leverantörsoberoende marketplace för AI-skills i offentlig sektor.")
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} – AI-verkstaden</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{up}assets/style.css">
<link rel="icon" href="{up}assets/logo.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#innehall">Hoppa till innehållet</a>
<header class="site"><div class="wrap">
<a class="brand" href="{up}index.html">{LOGO}<span>AI-verkstaden</span></a>
<nav class="main" aria-label="Huvudmeny"><ul>{nav}</ul></nav>
</div></header>
<div class="notice" role="note"><div class="wrap">Förhandsversion. AI-verkstaden är ett självständigt öppet projekt och är inte godkänt av någon myndighet, SKR eller AI-leverantör. Skills är stöd för människor – inte beslut.</div></div>
<main id="innehall"><div class="wrap">
{body}
</div></main>
<footer class="site"><div class="wrap">
<div><strong>AI-verkstaden</strong><br>Kvalitetssäkrade arbetsmetoder för AI i offentlig sektor – oberoende av AI-leverantör.</div>
<div><a href="{up}api/index.html">Maskinläsbart register (JSON)</a><br><a href="{up}kvalitet/index.html">Kvalitets- och granskningsprinciper</a></div>
<div>Innehåll: CC BY 4.0 (föreslagen). Verktyg: Apache-2.0 (föreslagen).<br>Genererad från skillregistret.</div>
</div></footer>
<script src="{up}assets/catalog.js" defer></script>
</body>
</html>
"""


def badges(r: dict, tax: dict) -> str:
    st = {s["id"]: s["sv"] for s in tax["statuses"]}
    out = [f'<span class="badge {STATUS_BADGE.get(r["status"], "")}">{E(st.get(r["status"], r["status"]))}</span>']
    out.append(f'<span class="badge grey" title="Kapacitetsnivå">Nivå {r["capability"].get("base", 1)}</span>')
    rc = r["risk"].get("class", "lag")
    out.append(f'<span class="badge {RISK_BADGE[rc]}">Risk: {E(tax["risk_classes"][rc]["sv"].lower())}</span>')
    return "".join(out)


def card(r: dict, tax: dict, up: str) -> str:
    return (
        f'<li class="card" data-id="{E(r["id"])}"><h3><a href="{up}skills/{E(r["id"])}/index.html">{E(r["name"]["sv"])}</a></h3>'
        f'<p>{E(r["summary"]["sv"])}</p><p><small>{E(r["category_name"]["sv"])}</small></p>'
        f'<div class="meta">{badges(r, tax)}</div></li>'
    )


# ---------------------------------------------------------------- sidor

def home(records, tax, cols, roadmap) -> str:
    public = [r for r in records if not r["internal"]]
    cats = [c for c in tax["categories"] if not c.get("internal")]
    by_cat = {c["id"]: [r for r in public if r["category"] == c["id"]] for c in cats}
    featured_ids = ["forskningsoversikt", "beslutsunderlag", "datakvalitetsgranskning", "tematisk-analys", "ai-agentutvardering", "konsekvensanalys"]
    featured = [r for fid in featured_ids for r in public if r["id"] == fid]
    recent = sorted(public, key=lambda r: (r.get("updated") or "", r["id"]), reverse=True)[:6]
    cat_cards = "".join(
        f'<li class="card"><h3><a href="katalog/index.html?category={c["id"]}">{E(c["sv"])}</a></h3><p>{E(c["description_sv"])}</p>'
        f'<div class="meta"><span class="badge grey">{len(by_cat[c["id"]])} skills</span></div></li>' for c in cats)
    planned = len([i for i in roadmap["items"] if i["category"] != "maintainers"])
    return f"""
<section class="hero" style="margin:-2rem calc(50% - 50vw) 0; padding:0 calc(50vw - 50%);"><div class="wrap" style="padding-left:0;padding-right:0">
<h1>Kvalitetssäkrade AI-färdigheter för offentlig sektor</h1>
<p class="lead">AI-verkstaden samlar arbetsmetoder – <em>skills</em> – som gör AI-assistenter bättre på utredning, analys, statistik, styrning och kommunikation i svensk offentlig förvaltning. Samma metod fungerar i Claude Code, Codex, Gemini CLI och Microsoft 365 Copilot.</p>
<div class="cta"><a class="btn" href="katalog/index.html">Utforska katalogen</a><a class="btn secondary" href="plattformar/index.html">Så installerar du</a></div>
</div></section>
<div class="stats" aria-label="AI-verkstaden i siffror">
<div class="stat"><b>{len(public)}</b>verksamhetsskills</div>
<div class="stat"><b>{len(cats)}</b>kategorier</div>
<div class="stat"><b>4</b>AI-plattformar</div>
<div class="stat"><b>{len(cols)}</b>verktygslådor</div>
<div class="stat"><b>{sum(r["tests"]["functional_cases"] for r in public)}</b>testfall</div>
<div class="stat"><b>{planned}</b>skills i roadmapen</div>
</div>
<h2>Vad är en AI-skill?</h2>
<p>En skill är en mapp med instruktioner, metodstöd, mallar och exempel som en AI-assistent läser in när den behövs. Den gör assistenten bättre på en viss typ av uppgift – till exempel att skriva ett beslutsunderlag enligt god förvaltningssed eller att granska datakvalitet innan statistik används. Du behöver inte skriva avancerade promptar: du ställer din fråga som vanligt, och assistenten använder skillen.</p>
<p>Skills i AI-verkstaden följer den öppna standarden <a href="https://agentskills.io">Agent Skills</a>. Varje skill har källor, testfall, en riskklassning och en tydlig status som visar hur långt kvalitetssäkringen har kommit.</p>
<h2>Utvalda skills</h2>
<ul class="grid" style="list-style:none;padding:0">{"".join(card(r, tax, "") for r in featured)}</ul>
<h2>Kategorier</h2>
<ul class="grid" style="list-style:none;padding:0">{cat_cards}</ul>
<h2>Senast uppdaterade</h2>
<ul class="grid" style="list-style:none;padding:0">{"".join(card(r, tax, "") for r in recent)}</ul>
<h2>Så kvalitetssäkras innehållet</h2>
<div class="grid">
<div class="card"><h3>Förankrat i källor</h3><p>Metoderna bygger på lagstiftning, officiella vägledningar och forskning. Varje källa finns i ett öppet register med typ, status och senaste kontroll.</p></div>
<div class="card"><h3>Testat</h3><p>Varje skill har minst tio testfall: vanliga uppgifter, ofullständigt underlag, felaktiga antaganden, promptinjektion och frågor utanför syftet.</p></div>
<div class="card"><h3>Ärlig status</h3><p>Ingen skill märks som mänskligt granskad eller verifierad för en plattform utan dokumenterat belägg. Status visas per plattform.</p></div>
<div class="card"><h3>Människan beslutar</h3><p>Skills tar fram underlag och utkast. De fattar inte myndighetsbeslut och hittar inte på källor eller siffror.</p></div>
</div>
<h2>Bidra</h2>
<p>AI-verkstaden är förberett för gemensam utveckling av kommuner, regioner, myndigheter och forskare. Föreslå nya skills, bidra med testfall eller granska metodik. <a href="bidra/index.html">Läs hur du bidrar</a>.</p>
"""


def catalog_page(records, tax) -> str:
    public = [r for r in records if not r["internal"]]
    cats = [c for c in tax["categories"] if not c.get("internal")]
    used_aud = sorted({a for r in public for a in r["audiences"]}, key=lambda a: tax["audiences"][a])
    used_status = [s for s in tax["statuses"] if any(r["status"] == s["id"] for r in public)]
    licenses = sorted({r["license"] for r in public})

    def boxes(name, items):
        return "".join(f'<label><input type="checkbox" name="{name}" value="{E(v)}"> {E(label)}</label>' for v, label in items)

    data = [{k: r[k] for k in ("id", "name", "summary", "description", "tags", "example_prompts", "category", "category_name", "audiences",
                               "platforms", "capability", "status", "risk", "license", "standalone", "external_dependencies", "updated")} for r in public]
    cards = "".join(card(r, tax, "../") for r in sorted(public, key=lambda r: r["name"]["sv"]))
    return f"""
<h1>Skillkatalog</h1>
<p class="lead">Sök bland {len(public)} skills. Filtrera på kategori, målgrupp, plattform, kapacitetsnivå och kvalitetsstatus.</p>
<div class="layout">
<form id="filters" class="filters" role="search" aria-label="Filtrera katalogen">
<p><label for="q" class="visually-hidden">Sök</label><input id="q" class="search" type="search" placeholder="Sök, t.ex. remiss, statistik, workshop" autocomplete="off"></p>
<fieldset><legend>Kategori</legend>{boxes("category", [(c["id"], c["sv"]) for c in cats])}</fieldset>
<fieldset><legend>Målgrupp</legend>{boxes("audience", [(a, tax["audiences"][a]) for a in used_aud])}</fieldset>
<fieldset><legend>Plattform</legend>{boxes("platform", [(p, v["sv"]) for p, v in tax["platforms"].items()])}</fieldset>
<fieldset><legend>Kapacitetsnivå</legend>{boxes("level", [(str(k), f"{k} – {v['sv']}") for k, v in tax["capability_levels"].items()])}</fieldset>
<fieldset><legend>Kvalitetsstatus</legend>{boxes("status", [(s["id"], s["sv"]) for s in used_status])}</fieldset>
<fieldset><legend>Riskklass</legend>{boxes("risk", [(k, v["sv"]) for k, v in tax["risk_classes"].items()])}</fieldset>
<fieldset><legend>Licens</legend>{boxes("license", [(l, l) for l in licenses])}</fieldset>
<fieldset><legend>Beroenden</legend>
<label><input type="checkbox" name="standalone" value="1"> Fungerar fristående (nivå 1–2)</label>
<label><input type="checkbox" name="nodeps" value="1"> Utan krav på externa verktyg</label></fieldset>
<button type="button" id="reset" class="btn secondary">Rensa filter</button>
</form>
<div>
<div class="toolbar"><p id="count" aria-live="polite" style="margin:0;font-weight:600">{len(public)} skills</p>
<label>Sortera <select id="sort"><option value="relevance">Relevans</option><option value="updated">Senast uppdaterad</option><option value="name">Namn</option></select></label></div>
<ul id="results" class="grid" style="list-style:none;padding:0">{cards}</ul>
<p id="empty" class="empty" hidden>Inga skills matchar. Prova färre filter eller ett annat sökord.</p>
</div></div>
<script type="application/json" id="catalog-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
"""


def skill_page(r, tax, records_by_id, install_html, srcs, skill_dir: Path) -> str:
    plats = tax["platforms"]
    pst = tax["platform_statuses"]
    st = {s["id"]: s for s in tax["statuses"]}
    rows = "".join(
        f"<tr><th scope=\"row\">{E(plats[p]['sv'])}</th><td>{E(pst.get(r['platforms'].get(p, 'ej-stodd'), {}).get('sv', ''))}</td></tr>"
        for p in plats)
    related = "".join(
        f'<li><a href="../{E(x)}/index.html">{E(records_by_id[x]["name"]["sv"])}</a></li>' if x in records_by_id else f"<li>{E(x)} <small>(planerad)</small></li>"
        for x in r["related"])
    src_items = []
    for sid in r["sources"]:
        s = srcs.get(sid)
        if not s:
            continue
        link = f' – <a href="{E(s["url"])}">länk</a>' if s.get("url") else ""
        src_items.append(f'<li><strong>{E(s["title"])}</strong>. {E(s["author_org"])}{" (" + E(str(s["published"])) + ")" if s.get("published") else ""}{link} <span class="badge grey">{E(s["normative_status"])}</span></li>')
    up_items = "".join(f'<li>{E(u["repo"])} – {E(u["path"])} @ <code>{E(u["commit"][:10])}</code> ({E(u["relation"])}, {E(u["license"])})</li>' for u in r["upstream"]) or "<li>Inga – självständigt utvecklad.</li>"
    changelog = "".join(f"<li><strong>{E(c['version'])}</strong> ({E(str(c['date']))}): {E(c['change'])}</li>" for c in r["changelog"])
    limits = ""
    lim_file = skill_dir / "references" / "begransningar.md"
    if lim_file.exists():
        limits = f"<details><summary>Begränsningar och kända felrisker</summary>{md(lim_file.read_text(encoding='utf-8'))}</details>"
    test = r["tests"]
    lr = test.get("latest_result")
    test_txt = f"{test['functional_cases']} testfall. " + (
        f"Senaste körning {E(str(lr.get('date')))}: {lr.get('passed')}/{lr.get('total')} godkända ({E(str(lr.get('model')))})." if lr else "Inga funktionella körningar sparade ännu.")
    hr = (r.get("review") or {}).get("human_review")
    review_txt = f"Mänskligt granskad av {E(hr['reviewer'])} {E(hr['date'])}." if hr else "Ej mänskligt metodgranskad."
    risk_box = ""
    if r["risk"].get("class") == "hog":
        risk_box = f'<div class="callout risk"><strong>Högriskskill.</strong> {E(r["risk"]["notes"])} Ska inte användas i skarpt läge utan dokumenterad mänsklig granskning.</div>'
    examples = "".join(f"<li>{E(x)}</li>" for x in r["example_prompts"])
    inputs = "".join(f"<li>{E(x)}</li>" for x in r["inputs"])
    outputs = "".join(f"<li>{E(x)}</li>" for x in r["outputs"])
    aud = ", ".join(tax["audiences"].get(a, a) for a in r["audiences"])
    return f"""
<p><a href="../../katalog/index.html">← Katalogen</a> · {E(r["category_name"]["sv"])}</p>
<h1>{E(r["name"]["sv"])}</h1>
<p class="lead">{E(r["summary"]["sv"])}</p>
<p lang="en"><em>{E(r["name"]["en"])}</em> – {E(r["summary"]["en"])}</p>
<div class="meta" style="display:flex;gap:.4rem;flex-wrap:wrap">{badges(r, tax)}</div>
{risk_box}
<div class="cols"><div>
<h2>När skillen används</h2>
<p>{E(r["description"])}</p>
<h3>Exempel på frågor</h3><ul>{examples}</ul>
<h3>Underlag du behöver</h3><ul>{inputs}</ul>
<h3>Förväntat resultat</h3><ul>{outputs}</ul>
<h2>Installera</h2>
{install_html}
<h2>Metodgrund och källor</h2>
<ul>{"".join(src_items) or "<li>Inga källor angivna.</li>"}</ul>
{limits}
<h2>Upstream-källor</h2><ul>{up_items}</ul>
<h2>Ändringshistorik</h2><ul>{changelog}</ul>
</div>
<aside class="side" aria-label="Fakta om skillen"><dl>
<dt>Id</dt><dd><code>{E(r["id"])}</code></dd>
<dt>Version</dt><dd>{E(r["version"])}</dd>
<dt>Status</dt><dd>{E(st.get(r["status"], {}).get("sv", r["status"]))}<br><small>{E(st.get(r["status"], {}).get("criteria_sv", ""))}</small></dd>
<dt>Målgrupp</dt><dd>{E(aud)}</dd>
<dt>Kapacitet</dt><dd>Grundnivå {r["capability"].get("base")} – {E(tax["capability_levels"][r["capability"].get("base", 1)]["sv"])}{f'; förstärkt nivå {r["capability"]["enhanced"]}' if r["capability"].get("enhanced") else ""}</dd>
<dt>Valfria verktyg</dt><dd>{E(", ".join(r["capability"].get("optional_tools", [])) or "–")}</dd>
<dt>Risk</dt><dd>{E(tax["risk_classes"][r["risk"]["class"]]["sv"])}: {E(r["risk"]["notes"])}</dd>
<dt>Tester</dt><dd>{test_txt}</dd>
<dt>Granskning</dt><dd>{review_txt}</dd>
<dt>Licens</dt><dd>{E(r["license"])}</dd>
<dt>Senast uppdaterad</dt><dd>{E(str(r.get("updated") or "–"))}</dd>
<dt>Ladda ner</dt><dd><a href="../../{E(r["package"]["zip"])}">{E(Path(r["package"]["zip"]).name)}</a><br><small>SHA-256: <code style="word-break:break-all">{E(r["package"]["sha256"])}</code></small></dd>
</dl>
<h3>Plattformsstatus</h3>
<div class="table-wrap"><table><tbody>{rows}</tbody></table></div>
<h3>Relaterade skills</h3><ul>{related or "<li>–</li>"}</ul>
</aside></div>
"""


def collections_page(cols, records_by_id, tax) -> str:
    parts = ["<h1>Verktygslådor</h1><p class='lead'>Färdiga skillpaket för olika yrkesroller. Installera en hel verktygslåda i stället för hela biblioteket.</p>"]
    for c in cols:
        items = "".join(card(records_by_id[s], tax, "../") for s in c["skills"] if s in records_by_id)
        missing = f"<p><small>Planerade men ännu inte klara: {E(', '.join(c['missing']))}</small></p>" if c.get("missing") else ""
        parts.append(f'<section id="{E(c["id"])}"><h2>{E(c["sv"])}</h2><p>{E(c["description_sv"])}</p>'
                     f'<p>Installera i Claude Code: <code>/plugin install {E(c["id"])}@ai-verkstaden</code> · '
                     f'Ladda ner: <a href="../packages/collections/{E(c["id"])}.zip">{E(c["id"])}.zip</a></p>'
                     f'<ul class="grid" style="list-style:none;padding:0">{items}</ul>{missing}</section>')
    return "\n".join(parts)


def roadmap_page(roadmap, tax) -> str:
    cats = {c["id"]: c["sv"] for c in tax["categories"]}
    waves = {1: "Våg 1 – pilot", 2: "Våg 2 – obligatoriska", 3: "Våg 3 – första expansionen", 4: "Våg 4 – nästa expansion", 5: "Våg 5 – senare"}
    rows = "".join(
        f"<tr><td>{'✓ ' if i['implemented'] else ''}{E(i['sv'])}</td><td><code>{E(i['id'])}</code></td><td>{E(cats.get(i['category'], i['category']))}</td>"
        f"<td>{E(waves[i['wave']])}</td><td>{i['priority']}</td><td>{'Implementerad' if i['implemented'] else 'Planerad'}</td></tr>"
        for i in sorted(roadmap["items"], key=lambda x: (x["wave"], x["category"], x["priority"], x["sv"])))
    done = sum(1 for i in roadmap["items"] if i["implemented"])
    return f"""<h1>Roadmap</h1>
<p class="lead">{done} av {len(roadmap["items"])} planerade skills är implementerade. Målet är minst 100 substantiella, kvalitetssäkrade verksamhetsskills – inte ett visst antal promptmallar.</p>
<div class="table-wrap"><table><thead><tr><th>Skill</th><th>Id</th><th>Kategori</th><th>Våg</th><th>Prioritet</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table></div>"""


def api_page(out_rel: list[str]) -> str:
    items = "".join(f'<li><a href="../registry/{E(p)}">{E(p)}</a></li>' for p in out_rel)
    return f"""<h1>Maskinläsbart register</h1>
<p class="lead">Hela katalogen finns som statiska JSON-filer. De kan användas av andra applikationer utan server.</p>
<p>Schema för metadata: <code>schemas/skill-metadata.schema.json</code> i repositoryt. Katalogformatet <code>ai-verkstaden/catalog/v1</code> beskrivs i <code>docs/register.md</code>.</p>
<ul>{items}</ul>"""


def build_site(records: list[dict], out: Path):
    from . import platforms

    site = out / "site"
    if site.exists():
        shutil.rmtree(site)
    (site / "assets").mkdir(parents=True)
    for p in SITE_ASSETS.iterdir():
        shutil.copyfile(p, site / "assets" / p.name)
    (site / "assets" / "logo.svg").write_text(LOGO.replace(' aria-hidden="true" focusable="false"', ' xmlns="http://www.w3.org/2000/svg"'), encoding="utf-8")
    tax = core.taxonomy()
    reg = json.loads((out / "registry" / "collections.json").read_text(encoding="utf-8"))
    cols = reg["collections"]
    roadmap = json.loads((out / "registry" / "roadmap.json").read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in records}
    srcs = core.sources()

    def write(rel, title, body, current="", desc=""):
        depth = rel.count("/")
        p = site / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(page(title, body, depth, current, desc), encoding="utf-8")

    write("index.html", "Start", home(records, tax, cols, roadmap), "index.html")
    write("katalog/index.html", "Katalog", catalog_page(records, tax), "katalog/index.html")
    write("verktygslador/index.html", "Verktygslådor", collections_page(cols, by_id, tax), "verktygslador/index.html")
    write("roadmap/index.html", "Roadmap", roadmap_page(roadmap, tax), "roadmap/index.html")
    skill_dirs = {s.id: s.path for s in core.discover_skills()}
    for r in records:
        write(f"skills/{r['id']}/index.html", r["name"]["sv"],
              skill_page(r, tax, by_id, platforms.install_html(r), srcs, skill_dirs[r["id"]]), "katalog/index.html", r["summary"]["sv"])
    # Plattformsguider och textsidor från website/pages/*.md
    for p in sorted(SITE_PAGES.rglob("*.md")):
        rel = p.relative_to(SITE_PAGES).with_suffix("")
        text = p.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        target = f"{rel.as_posix()}/index.html" if rel.name != "index" else f"{rel.parent.as_posix()}/index.html"
        target = target.lstrip("./")
        section = target.split("/")[0] + "/index.html"
        write(target, title, md(text), section)
    # Kopiera register och paket så att webbplatsen kan hostas fristående
    shutil.copytree(out / "registry", site / "registry")
    shutil.copytree(out / "skills", site / "skills", dirs_exist_ok=True)
    if (out / "packages").exists():
        shutil.copytree(out / "packages", site / "packages")
    reg_files = sorted(p.relative_to(out / "registry").as_posix() for p in (out / "registry").rglob("*.json"))
    write("api/index.html", "Register (JSON)", api_page(reg_files))
    (site / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")  # förhandsversion: indexeras inte
    (site / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Webbplats: {len(records)} skillsidor i {site.relative_to(core.ROOT)}")

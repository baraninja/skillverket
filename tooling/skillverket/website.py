# SPDX-License-Identifier: Apache-2.0
"""Genererar den statiska webbplatsen från katalogregistret.

Inga ramverk: ren HTML, två CSS-filer (tokens.css genereras från website/design/tokens.yaml) och
en liten JavaScript-fil för progressiv förbättring. Allt innehåll kommer från registret och
website/site.yaml, så webbplatsen underhålls genom källdata – aldrig genom sidmallarna.

Komponenter (kort, märken, omslag, staplar …) är funktioner som används på flera sidor. Nya skills,
kategorier, verktygslådor, plattformar, statusar och språk slår igenom utan att någon mall ändras.
"""
from __future__ import annotations

import html
import json
import re
import shutil
from functools import lru_cache
from pathlib import Path

import yaml

from . import core, design

SITE_ASSETS = core.ROOT / "website" / "assets"
SITE_PAGES = core.ROOT / "website" / "pages"
I18N_DIR = core.ROOT / "website" / "i18n"
SITE_CONFIG = core.ROOT / "website" / "site.yaml"
BASE_URL = "https://skillverket.se"  # produktionsdomän; används för kanoniska länkar, Open Graph och sitemap
LANG = "sv"
E = html.escape

NAV = [("metodbibliotek/index.html", "nav_methods", "Metodbiblioteket"), ("katalog/index.html", "nav_catalog", "Katalog"), ("verktygslador/index.html", "nav_kits", "Verktygslådor"),
       ("insikter/index.html", "nav_insights", "Insikter"), ("galleri/index.html", "nav_gallery", "Galleri"), ("plattformar/index.html", "nav_install", "Installera"),
       ("kvalitet/index.html", "nav_quality", "Kvalitet"), ("administrator/index.html", "nav_it", "För IT"),
       ("roadmap/index.html", "nav_roadmap", "Roadmap"), ("bidra/index.html", "nav_contribute", "Bidra"),
       ("om/index.html", "about_link", "Om Skillverket")]

# Engelska sidor (Metodbiblioteket, ADR-0009). Övriga sidor finns bara på svenska och märks så i menyn.
NAV_EN = [("en/method-library/index.html", "nav_methods", "Method Library"), ("en/insights/index.html", "nav_insights", "Insights"), ("katalog/index.html", "nav_catalog_sv", "Skill catalogue (Swedish)"),
          ("verktygslador/index.html", "nav_kits_sv", "Toolboxes (Swedish)"), ("plattformar/index.html", "nav_install_sv", "Install (Swedish)"),
          ("en/index.html", "about_link", "About Skillverket")]

# Demo-sektionen visas i menyn bara när en demonstration finns i bygget (demosite.py); sätts av build_site.
NAV_DEMO = {"sv": ("demo/index.html", "nav_demo", "Fallstudier & demo"), "en": ("en/demos/index.html", "nav_demo", "Case Studies & Demos")}
_SHOW_DEMO = False


def nav_items(lang: str) -> list[tuple[str, str, str]]:
    items = list(NAV_EN if lang == "en" else NAV)
    if _SHOW_DEMO:
        after = "en/insights/index.html" if lang == "en" else "insikter/index.html"
        i = next(n for n, x in enumerate(items) if x[0] == after) + 1
        items.insert(i, NAV_DEMO["en" if lang == "en" else "sv"])
    return items


OFFICE_APPS = {"m365-powerpoint": "PowerPoint", "m365-excel": "Excel", "m365-word": "Word"}
GALLERY_DIR = core.ROOT / "website" / "gallery"
SIDE_TIERS = {"behover-uppdateras", "avvecklad"}   # sidospår i mognadstrappan


# ---------------------------------------------------------------- språk och konfiguration

@lru_cache(maxsize=8)
def strings(lang: str = LANG) -> dict:
    """Gränssnittstexter för ``lang`` med svenska som reserv (website/i18n/*.yaml)."""
    base = yaml.safe_load((I18N_DIR / "sv.yaml").read_text(encoding="utf-8"))
    p = I18N_DIR / f"{lang}.yaml"
    if lang != "sv" and p.exists():
        over = yaml.safe_load(p.read_text(encoding="utf-8"))
        base = {**base, "lang": over.get("lang", lang), "locale": over.get("locale", base["locale"]),
                "ui": {**base["ui"], **over.get("ui", {})}, "search": over.get("search", base["search"])}
    return base


def S(key: str, default: str = "", lang: str = LANG) -> str:
    return strings(lang)["ui"].get(key, default or key)


def loc(obj, lang: str = LANG) -> str:
    """Lokaliserat värde ur ett objekt med språknycklar (``{"sv": …, "en": …}``). Reserv: svenska."""
    if not isinstance(obj, dict):
        return "" if obj is None else str(obj)
    return obj.get(lang) or obj.get("sv") or next((v for v in obj.values() if isinstance(v, str)), "")


def loc_field(obj: dict, field: str, lang: str = LANG) -> str:
    """``description_en`` om det finns, annars ``description_sv``."""
    return obj.get(f"{field}_{lang}") or obj.get(f"{field}_sv") or obj.get(field) or ""


@lru_cache(maxsize=1)
def site_config() -> dict:
    return yaml.safe_load(SITE_CONFIG.read_text(encoding="utf-8")) if SITE_CONFIG.exists() else {}


# ---------------------------------------------------------------- minimal markdown

def md(text: str, shift: int = 1) -> str:
    """Liten markdown-renderare för referensfiler (rubriker, listor, tabeller, kod, stycken).

    ``shift`` flyttar rubriknivåerna: 1 för referensfiler (# blir h2), 0 för textsidor (## blir h2).
    """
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
            lvl = max(2, min(len(m.group(1)) + shift, 5))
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

def _url(rel: str) -> str:
    return f"{BASE_URL}/{rel[:-len('index.html')] if rel.endswith('index.html') else rel}"


def page(title: str, body: str, depth: int, current: str = "", description: str = "", rel: str = "", full: bool = False,
         lang: str = LANG, alt: dict | None = None, head: str = "", robots: str | None = None, og_type: str = "website") -> str:
    """En sida. ``lang`` styr gränssnittets språk; ``alt`` = {språk: relativ sökväg} för språkversioner (hreflang).
    ``head`` läggs sist i <head> (t.ex. JSON-LD), ``robots`` blir en robots-metatagg och ``og_type`` Open Graph-typen."""
    up = "../" * depth
    url = _url(rel)
    st = strings(lang)
    nav = "".join(
        f'<li><a href="{up}{href}"{" aria-current=\"page\"" if href == current else ""}>{E(S(key, label, lang))}</a></li>' for href, key, label in nav_items(lang))
    alt = alt or {}
    hreflang = "".join(f'<link rel="alternate" hreflang="{E(l)}" href="{E(_url(r))}">\n' for l, r in sorted({lang: rel, **alt}.items())) if alt else ""
    switch = "".join(f'<a class="lang-switch" href="{up}{E(r)}" hreflang="{E(l)}" lang="{E(l)}">{"English" if l == "en" else "Svenska"}</a>' for l, r in alt.items() if l != lang)
    desc = E(description or loc(core.project()["description"]))
    js_strings = {k: v for k, v in st["ui"].items() if not k.startswith("footer_")}
    content = body if full else f'<div class="wrap page">{body}</div>'
    year_note = E(S("generated", "", lang))
    return f"""<!DOCTYPE html>
<html lang="{E(st['lang'])}" data-assets="{up}assets/" data-sprite="{asset(up, 'icons.svg')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} – Skillverket</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{E(url)}">
{hreflang}{f'<meta name="robots" content="{E(robots)}">' + chr(10) if robots else ""}<meta property="og:type" content="{E(og_type)}">
<meta property="og:site_name" content="Skillverket">
<meta property="og:locale" content="{E(st['locale'])}">
<meta property="og:title" content="{E(title)} – Skillverket">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{E(url)}">
<meta property="og:image" content="{BASE_URL}/assets/brand/social-card.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f3ec" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e1512" media="(prefers-color-scheme: dark)">
<link rel="preload" href="{up}assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}assets/fonts/fraunces-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset(up, 'tokens.css')}">
<link rel="stylesheet" href="{asset(up, 'style.css')}">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{up}assets/site.webmanifest">
<script src="{asset(up, 'theme.js')}"></script>
{head}
</head>
<body>
<a class="skip" href="#innehall">{E(S("skip", "", lang))}</a>
<header class="site"><div class="wrap">
<a class="brand" href="{up}{"en/index.html" if lang == "en" else "index.html"}" aria-label="{"Skillverket – home" if lang == "en" else "Skillverket – startsidan"}">{design.logo_inline(30)}<span>Skillverket</span></a>
<nav class="main" id="huvudmeny" aria-label="{E(S('nav_label', '', lang))}"><ul>{nav}</ul></nav>
<div class="hdr-actions">{switch}
<a class="icon-btn" href="{up}{"en/method-library/index.html" if lang == "en" else "katalog/index.html"}" aria-label="{E(S('search_label', '', lang))}">{design.icon("search", 20)}</a>
<button type="button" class="icon-btn theme-toggle" hidden aria-label="{E(S('theme_to_dark', '', lang))}">{design.icon("sun", 20, "ico i-sun")}{design.icon("moon", 20, "ico i-moon")}</button>
<button type="button" class="icon-btn menu-toggle" aria-expanded="false" aria-controls="huvudmeny" aria-label="{E(S('menu_open', '', lang))}">{design.icon("menu", 22)}</button>
</div>
</div></header>
<main id="innehall">
{content}
</main>
<footer class="site"><div class="wrap">
<div class="cols">
<div><a class="brand" href="{up}index.html">{design.logo_inline(28)}<span>Skillverket</span></a><p>{E(S("footer_about", "", lang))}</p></div>
{footer_cols(up, lang)}
</div>
<div class="legal"><span>{E(S("licence_line", "", lang))}</span><span>{year_note}</span></div>
</div></footer>
<script type="application/json" id="sv-i18n">{json.dumps(js_strings, ensure_ascii=False).replace("</", "<\\/")}</script>
<script src="{asset(up, 'site.js')}" defer></script>
</body>
</html>
"""


FOOTER = {
    "sv": [("footer_explore", [("metodbibliotek/index.html", "Metodbiblioteket"), ("insikter/index.html", "Insikter"), ("katalog/index.html", "Katalog"), ("verktygslador/index.html", "Verktygslådor"), ("galleri/index.html", "Galleri"), ("roadmap/index.html", "Roadmap")]),
           ("footer_use", [("plattformar/index.html", "Installera"), ("administrator/index.html", "För IT-administratörer"), ("api/index.html", "Maskinläsbart register (JSON)"), ("designsystem/index.html", "Designsystem")]),
           ("footer_project", [("om/index.html", "Om Skillverket"), ("kvalitet/index.html", "Kvalitet och transparens"), ("bidra/index.html", "Bidra"), ("@github", "Källkod på GitHub")])],
    "en": [("footer_explore", [("en/method-library/index.html", "Method Library"), ("en/insights/index.html", "Insights"), ("katalog/index.html", "Skill catalogue (Swedish)"), ("verktygslador/index.html", "Toolboxes (Swedish)")]),
           ("footer_use", [("plattformar/index.html", "Install (Swedish)"), ("api/index.html", "Machine-readable register (JSON)")]),
           ("footer_project", [("en/index.html", "About Skillverket"), ("kvalitet/index.html", "Quality and transparency (Swedish)"), ("@github", "Source code on GitHub")])],
}


def footer_cols(up: str, lang: str = LANG) -> str:
    out = []
    for key, links in FOOTER.get(lang, FOOTER["sv"]):
        if key == "footer_explore" and _SHOW_DEMO:   # Fallstudier & demo efter Insikter, som i menyn
            href, _, label = NAV_DEMO["en" if lang == "en" else "sv"]
            i = next(n for n, (h, _) in enumerate(links) if h.endswith("insights/index.html") or h.startswith("insikter/")) + 1
            links = links[:i] + [(href, label)] + links[i:]
        lis = "".join(f'<li><a href="{E("https://github.com/" + core.project()["github_repo"]) if h == "@github" else up + h}">{E(t)}</a></li>' for h, t in links)
        out.append(f'<div><h2>{E(S(key, "", lang))}</h2><ul>{lis}</ul></div>')
    return "\n".join(out)


def page_head(title: str, lead: str = "", eyebrow: str = "", crumbs: list[tuple[str, str]] | None = None, extra: str = "") -> str:
    bc = ""
    if crumbs:
        bc = '<nav class="breadcrumb" aria-label="Brödsmulor">' + ' <span aria-hidden="true">/</span> '.join(
            f'<a href="{E(h)}">{E(t)}</a>' if h else f'<span aria-current="page">{E(t)}</span>' for h, t in crumbs) + "</nav>"
    return (f'<header class="page-head">{bc}{f"<p class=eyebrow>{E(eyebrow)}</p>" if eyebrow else ""}'
            f'<h1>{E(title)}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}{extra}</header>')


def section_head(title: str, text: str = "", more: tuple[str, str] | None = None, hid: str = "") -> str:
    m = f'<a class="more" href="{E(more[0])}">{E(more[1])} {design.icon("arrow", 16)}</a>' if more else ""
    return (f'<div class="section-head"><div><h2{f" id={hid}" if hid else ""}>{E(title)}</h2>{f"<p>{text}</p>" if text else ""}</div>{m}</div>')


# ---------------------------------------------------------------- komponenter: mognad, risk, plattform

def tier(status: str, tax: dict) -> dict:
    """Mognadsnivå (registry/taxonomy.yaml: maturity_tiers) för en status."""
    tid = next((x.get("tier") for x in tax["statuses"] if x["id"] == status), None)
    return next((m for m in tax.get("maturity_tiers", []) if m["id"] == tid), {})


def tier_rank(tier_id: str, tax: dict) -> int:
    ids = [m["id"] for m in tax.get("maturity_tiers", [])]
    if tier_id not in ids or tier_id in SIDE_TIERS:
        return -1
    return ids.index(tier_id)


def supported_platforms(r: dict, tax: dict) -> list[str]:
    return [p for p in tax["platforms"] if r["platforms"].get(p, "ej-stodd") != "ej-stodd"]


def badge_tier(r: dict, tax: dict) -> str:
    t = tier(r["status"], tax)
    st = {s["id"]: s for s in tax["statuses"]}
    title = f'{loc_field(t, "description")} Status: {loc(st.get(r["status"], {})) or r["status"]}.'
    return f'<span class="badge tier-{E(t.get("id", "okand"))}" title="{E(title)}">{E(loc(t) or r["status"])}</span>'


def risk_html(rc: str, tax: dict) -> str:
    info = tax["risk_classes"].get(rc, {})
    return (f'<span class="risk risk-{E(rc)}" title="{E(loc_field(info, "description"))}"><span class="meter" aria-hidden="true"><i></i><i></i><i></i></span>'
            f'{E(S("risk"))}: {E(loc(info).lower() or rc)}</span>')


def card_values(r: dict, tax: dict, up: str) -> dict:
    """Visningsvärden för ett skillkort (oescapade). Samma värden används av server och klient."""
    cats = {c["id"]: c for c in tax["categories"]}
    cat = cats.get(r["category"], {"id": r["category"]})
    t = tier(r["status"], tax)
    st = {s["id"]: s for s in tax["statuses"]}
    plats = supported_platforms(r, tax)
    pst = tax["platform_statuses"]
    rc = r["risk"].get("class", "lag")
    rinfo = tax["risk_classes"].get(rc, {})
    return {
        "id": r["id"], "href": f"{up}skills/{r['id']}/index.html", "name": loc(r["name"]), "summary": loc(r["summary"]),
        "cat": loc(r["category_name"]) or loc(cat), "icon": design.icon_name(cat), "acc": design.accent(cat),
        "tier": t.get("id", "okand"), "tier_label": loc(t) or r["status"],
        "tier_title": f'{loc_field(t, "description")} Status: {loc(st.get(r["status"], {})) or r["status"]}.',
        "risk": rc, "risk_label": f'{S("risk")}: {(loc(rinfo) or rc).lower()}', "risk_title": loc_field(rinfo, "description"),
        "plat": (f'{S("works_in")} {len(plats)} {S("platforms_n")}' if len(plats) > 1 else (loc(tax["platforms"][plats[0]]) if plats else "")),
        "plat_title": "; ".join(f'{loc(tax["platforms"][p])}: {loc(pst.get(r["platforms"][p], {})).split(" – ")[0]}' for p in plats),
    }


def card_html(v: dict, sprite: str) -> str:
    """Skillkortet – en komponent för alla sidor. ``v`` är redan escapade värden (eller {{platshållare}})."""
    return (f'<article class="card acc-{v["acc"]}" data-id="{v["id"]}">'
            f'<div class="kicker"><span class="tile"><svg width="20" height="20" aria-hidden="true" focusable="false"><use href="{sprite}#i-{v["icon"]}"></use></svg></span>'
            f'<span class="cat">{v["cat"]}</span></div>'
            f'<h3><a href="{v["href"]}">{v["name"]}</a></h3><p>{v["summary"]}</p>'
            f'<div class="foot"><span class="badge tier-{v["tier"]}" title="{v["tier_title"]}">{v["tier_label"]}</span>'
            f'<span class="risk risk-{v["risk"]}" title="{v["risk_title"]}"><span class="meter" aria-hidden="true"><i></i><i></i><i></i></span>{v["risk_label"]}</span>'
            f'<span class="platforms" title="{v["plat_title"]}">{v["plat"]}</span></div></article>')


def card(r: dict, tax: dict, up: str) -> str:
    return card_html({k: E(str(v)) for k, v in card_values(r, tax, up).items()}, asset(up, "icons.svg"))


def cards(rs: list[dict], tax: dict, up: str, cls: str = "grid") -> str:
    return f'<ul class="{cls}">' + "".join(f"<li>{card(r, tax, up)}</li>" for r in rs) + "</ul>"


def kit_art(c: dict, records_by_id: dict, tax: dict, fmt: str = "card") -> str:
    """Illustration för en verktygslåda, räknad ur kategorierna för lådans skills."""
    cats = {x["id"]: x for x in tax["categories"]}
    members = [cats.get(records_by_id[s]["category"], {"id": records_by_id[s]["category"]}) for s in c["skills"] if s in records_by_id]
    return design.collection_illustration(c, members, fmt)


def cover_card(obj: dict, href: str, title: str, text: str, meta: str, cls: str = "", key: str = "", art: str = "") -> str:
    # Kategorier och verktygslådor får motivillustrationer; ``art`` skickas in för lådor.
    art = art or (design.collection_illustration(obj, []) if cls == "kit" else design.category_illustration(obj))
    return (f'<article class="card cover-card {cls} acc-{design.accent(obj)}"{f" id={E(obj["id"])}" if cls == "kit" else ""}>{art}'
            f'<div class="body"><span class="count">{meta}</span><h3><a href="{E(href)}">{E(title)}</a></h3><p>{E(text)}</p></div></article>')


def bars(rows: list[tuple[str, int]], total: int | None = None, unit: str = "", cls: str = "") -> str:
    """Horisontella staplar som HTML-lista. Värdet står alltid som text bredvid stapeln."""
    mx = max([v for _, v in rows] + [1]) if total is None else max(total, 1)
    items = []
    for label, v in rows:
        pct = 100 * v / mx
        fill = f'<span class="fill" style="width:{pct:.1f}%"></span>' if v else '<span class="fill zero"></span>'
        items.append(f'<li title="{E(label)}: {v}{E(unit)}"><span class="lbl">{E(label)}</span><span class="track">{fill}</span><span class="val">{v}{E(unit)}</span></li>')
    return f'<ul class="bars {cls}">' + "".join(items) + "</ul>"


def related_for(r: dict, by_id: dict, public: list[dict], n: int = 6) -> list[dict]:
    """Relaterade skills: uttryckliga först, därefter samma kategori med flest gemensamma taggar."""
    explicit = [by_id[x] for x in r["related"] if x in by_id and not by_id[x]["internal"]]
    have = {r["id"], *(x["id"] for x in explicit)}
    tags = set(r.get("tags") or [])
    auto = sorted((x for x in public if x["id"] not in have and (x["category"] == r["category"] or tags & set(x.get("tags") or []))),
                  key=lambda x: (-(len(tags & set(x.get("tags") or [])) + (2 if x["category"] == r["category"] else 0)), x["id"]))
    return (explicit + auto)[:n]


# ---------------------------------------------------------------- startsidan

def home(records, tax, cols, roadmap, demos, platform_pages: set[str]) -> str:
    public = [r for r in records if not r["internal"]]
    by_id = {r["id"]: r for r in public}
    cfg = site_config()
    cats = [c for c in tax["categories"] if not c.get("internal")]
    by_cat = {c["id"]: [r for r in public if r["category"] == c["id"]] for c in cats}
    featured = [by_id[x] for x in cfg.get("featured", []) if x in by_id] or \
        sorted(public, key=lambda r: (r.get("updated") or "", r["id"]), reverse=True)[:6]
    cases_defined = sum(r["tests"]["functional_cases"] for r in public)
    runs = [r["tests"]["latest_result"] for r in public if r["tests"].get("latest_result")]
    tasks = cfg.get("tasks", [])
    suggest = "".join(f'<a href="katalog/index.html?q={E(t["q"])}">{E(loc(t))}</a>' for t in tasks[:4])
    stats = [(len(public), "skills", "publicerade i katalogen"), (len(cats), "kategorier", "verksamhetsområden"),
             (len(tax["platforms"]), "AI-plattformar", "samma skill överallt"), (len(cols), "verktygslådor", "för roller och metodområden"),
             (cases_defined, "definierade testfall", f"{len(runs)} skills har körda tester")]
    stat_html = "".join(f'<li class="stat"><b>{n}</b><span>{E(a)}</span><small>{E(b)}</small></li>' for n, a, b in stats)
    task_html = "".join(f'<li><a class="task" href="katalog/index.html?q={E(t["q"])}"><span class="tile acc-{design.ACCENTS[i % len(design.ACCENTS)]}">{design.icon(t.get("icon", "blocks"))}</span>'
                        f'{E(loc(t))}<span class="arrow">{design.icon("arrow", 18)}</span></a></li>' for i, t in enumerate(tasks))
    cat_html = "".join(f"<li>{cover_card(c, f'katalog/{c['id']}/index.html', loc(c), loc_field(c, 'description'), f'{len(by_cat[c['id']])} skills')}</li>" for c in cats)
    kit_html = "".join(f"<li>{cover_card(c, f'verktygslador/{c['id']}/index.html', loc(c), loc_field(c, 'description'), f'{len([s for s in c['skills'] if s in by_id])} skills', 'kit', art=kit_art(c, by_id, tax))}</li>" for c in cols[:6])
    cases = []
    for uc in cfg.get("use_cases", []):
        used = [by_id[x] for x in uc.get("skills", []) if x in by_id]
        if not used:
            continue
        links = " → ".join(f'<a href="skills/{E(x["id"])}/index.html">{E(loc(x["name"]))}</a>' for x in used)
        cases.append(f'<li><article class="card usecase acc-{design.accent(uc)}"><h3>{E(loc(uc))}</h3><p>{E(loc_field(uc, "text"))}</p><p class="uses">{links}</p></article></li>')
    profiles = _profiles()
    plat_html = []
    for pid, p in tax["platforms"].items():
        eds = [e for e in profiles if e["platform"] == pid]
        how = E(eds[0]["sv"].split(" – ")[-1]) if eds else ""
        inner = f'<b>{E(loc(p))} {design.icon("arrow", 16)}</b><span>{E(p.get("vendor", ""))}{" · " + how if how else ""}</span>'
        plat_html.append(f'<li><a class="platform" href="plattformar/{E(pid)}/index.html">{inner}</a></li>' if pid in platform_pages
                         else f'<li><div class="platform">{inner}</div></li>')
    tiers_used = [(loc(m), sum(1 for r in public if tier(r["status"], tax).get("id") == m["id"])) for m in tax["maturity_tiers"] if m["id"] != "planerad"]
    passed = sum(x["passed"] for x in runs)
    total_runs = sum(x["total"] for x in runs)
    from . import methodsite
    method_html = methodsite.home_section(records)
    from . import insights
    insights_html = insights.home_section()
    feature_html = insights.home_feature()
    method_note = methodsite.hero_note()
    gal = [d for d in demos if d["status"] == "ok" and d.get("previews")][:3]
    gal_html = ('<section class="section"><div class="wrap">' + section_head("Exempel på resultat", "Riktiga filer som skillsens skript har producerat – presentationer, kartor, diagram och dokument.", ("galleri/index.html", "Hela galleriet"))
                + f'<ul class="gallery">{gallery_cards(gal, "")}</ul></div></section>') if gal else ""
    return f"""
<section class="hero"><div class="wrap">
<div class="hero-copy">
<p class="pill-note"><span class="dot">Öppen källkod</span> Oberoende projekt</p>
<h1>Bättre AI.<span>För hela offentlig sektor.</span></h1>
<p class="lead">Utforska återanvändbara AI-skills och etablerade arbetsmetoder för analys, beslutsfattande, kommunikation och verksamhetsutveckling. Öppet, källförankrat och fritt att använda, granska och förbättra.</p>
{method_note}
<form class="searchbar" action="katalog/index.html" method="get" role="search">{design.icon("search", 20)}
<label class="visually-hidden" for="hq">{E(S("search_label"))}</label>
<input id="hq" name="q" type="search" placeholder="{E(S('search_placeholder'))}" autocomplete="off">
<button class="btn sm" type="submit">{design.icon("arrow", 16)}<span class="lbl">{E(S("search"))}</span></button></form>
<div class="suggest"><span>Populärt:</span>{suggest}</div>
</div>
<div class="hero-visual">{design.hero_svg()}</div>
</div></section>
{feature_html}
<section class="section" aria-label="Skillverket i siffror"><div class="wrap"><ul class="stats">{stat_html}</ul></div></section>
<section class="section"><div class="wrap">
{section_head("Börja med din arbetsuppgift", "Beskriv vad du ska göra – katalogen hittar skills som passar.", ("katalog/index.html", "Öppna katalogen"))}
<ul class="tasks">{task_html}</ul>
</div></section>

<section class="section"><div class="wrap">
{section_head("Så fungerar en skill", "En skill är en mapp med metod, mallar, exempel och källor som AI-assistenten läser in när din fråga passar.")}
<ol class="steps">
<li><span class="tile acc-forest">{design.icon("speech")}</span><h3>Du ställer din fråga</h3><p>Som vanligt, i den AI-assistent du redan använder. Inga avancerade promptar behövs.</p></li>
<li><span class="tile acc-petrol">{design.icon("layers")}</span><h3>Assistenten hämtar rätt metod</h3><p>Skillen ger instruktioner, svensk kontext, mallar och kvalitetskriterier för just den uppgiften.</p></li>
<li><span class="tile acc-ochre">{design.icon("doc")}</span><h3>Du får ett bättre underlag</h3><p>Strukturerat, källförankrat och med tydliga reservationer. Du granskar och beslutar.</p></li>
</ol>
</div></section>
{insights_html}
<section class="section"><div class="wrap">
{section_head("Verksamhetsområden", f"{len(public)} skills i {len(cats)} kategorier.", ("katalog/index.html", "Alla skills"))}
<ul class="grid tight">{cat_html}</ul>
</div></section>
{method_html}

<section class="section"><div class="wrap">
{section_head("Utvalda skills", "Ett urval att börja med.", ("katalog/index.html", "Visa alla"))}
{cards(featured, tax, "")}
</div></section>

<section class="section"><div class="wrap">
{section_head("Verktygslådor", "Färdiga samlingar för yrkesroller, arbetsprocesser och metodområden. Installera en hel låda i stället för hela biblioteket.", ("verktygslador/index.html", "Alla verktygslådor"))}
<ul class="grid">{kit_html}</ul>
</div></section>

<section class="section"><div class="wrap">
{section_head("Så kan det se ut i praktiken", "Flera skills samverkar i ett arbetsflöde.")}
<ul class="grid wide">{"".join(cases)}</ul>
</div></section>
{gal_html}
<section class="section"><div class="wrap">
{section_head("Samma skill i flera AI-miljöer", "Skills följer den öppna standarden Agent Skills och paketeras för varje plattform. Ingen plattform är godkänd eller testad av Skillverket som helhet – status visas per skill.", ("plattformar/index.html", "Så installerar du"))}
<ul class="platform-row">{"".join(plat_html)}</ul>
</div></section>

<section class="section"><div class="wrap">
<div class="panels">
<div class="panel"><p class="eyebrow">Kvalitet och transparens</p><h2 style="margin-top:0">Vi visar vad som är testat – och vad som inte är det</h2>
<p>Varje skill har källor, testfall, riskklass och en mognadsnivå. Ingen skill märks som granskad utan dokumenterat belägg. Definierade testfall, genomförda körningar och godkända resultat redovisas var för sig.</p>
<p><a class="btn secondary" href="kvalitet/index.html">Se kvalitetsöversikten {design.icon("arrow", 16)}</a></p></div>
<div class="panel"><h3>Mognad i katalogen</h3>{bars(tiers_used)}
<p class="small muted">{cases_defined} definierade testfall · {total_runs} genomförda testkörningar i {len(runs)} skills · {passed} godkända. Källa: skillregistret.</p></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="cta-band band"><div class="txt"><p class="eyebrow">Bidra</p><h2>Byggt för att delas – och förbättras</h2>
<p>Kommuner, regioner, myndigheter och forskare kan föreslå skills, bidra med testfall, granska metoder eller dela erfarenheter. Du behöver inte kunna programmera.</p>
<div class="btn-row"><a class="btn" href="bidra/index.html">Så bidrar du</a><a class="btn secondary" href="https://github.com/{E(core.project()['github_repo'])}">{design.icon("github", 18)} GitHub</a></div></div>
<div class="art">{design.contribute_illustration()}</div></div>
</div></section>
"""


def _profiles() -> list[dict]:
    from . import profiles
    return profiles.profiles()["editions"]


# ---------------------------------------------------------------- katalogen

def editions_for(r: dict) -> list[dict]:
    """Distributionsformer (registry/platform-profiles.yaml) som gäller skillen, utifrån plattformsstatus."""
    return [e for e in _profiles() if r["platforms"].get(e["platform"], "ej-stodd") != "ej-stodd"]


def derived(r: dict) -> dict:
    eds = editions_for(r)
    forms = sorted({k for e in eds for k, v in e["install"].items() if v}, key=["individual", "team", "organisation"].index)
    office = [app for env, app in OFFICE_APPS.items() if (r["environments"].get(env) or {}).get("mode", "ej-stodd") != "ej-stodd"]
    return {"install_forms": forms, "no_admin": any(e["admin_approval"] in ("nej", "valfritt") for e in eds),
            "central": any(e["install"].get("organisation") for e in eds), "office": office,
            "output_formats": r.get("output_formats") or ["text"]}


def facet_defs(public: list[dict], tax: dict) -> list[dict]:
    """Katalogens filter, helt härledda ur taxonomin och datat. Nya värden blir nya filterval automatiskt."""
    dv = {r["id"]: derived(r) for r in public}
    used = lambda key: {v for r in public for v in facet_values(r, dv[r["id"]], tax).get(key, [])}
    tiers = [m for m in tax.get("maturity_tiers", []) if m["id"] in used("tier")]
    aud = sorted(used("audience"), key=lambda a: list(tax["audiences"]).index(a) if a in tax["audiences"] else 999)
    fmts = [f for f in tax.get("output_formats", {}) if f in used("format")]
    out = [
        {"key": "category", "label": "Kategori", "match": "any", "open": True,
         "values": [{"v": c["id"], "label": loc(c)} for c in tax["categories"] if not c.get("internal") and c["id"] in used("category")]},
        {"key": "platform", "label": "AI-plattform", "match": "all", "open": True,
         "values": [{"v": p, "label": loc(v)} for p, v in tax["platforms"].items()]},
        {"key": "tier", "label": "Mognad", "match": "any", "open": True, "values": [{"v": m["id"], "label": loc(m)} for m in tiers]},
        {"key": "risk", "label": "Riskklass", "match": "any", "open": True,
         "values": [{"v": k, "label": loc(v)} for k, v in tax["risk_classes"].items()]},
        {"key": "audience", "label": "Yrkesroll", "match": "any", "values": [{"v": a, "label": tax["audiences"].get(a, a)} for a in aud]},
        {"key": "format", "label": "Vad vill du skapa?", "match": "any", "values": [{"v": f, "label": loc(tax["output_formats"][f])} for f in fmts]},
        {"key": "office", "label": "Office-program (Copilot)", "match": "all", "values": [{"v": a, "label": a} for a in OFFICE_APPS.values() if a in used("office")]},
        {"key": "install", "label": "Installation", "match": "all", "values": [
            {"v": "individual", "label": "Personlig installation"}, {"v": "team", "label": "Delning i arbetsgrupp"},
            {"v": "organisation", "label": "Central installation"}, {"v": "noadmin", "label": "Kräver ingen administratör"}]},
        {"key": "level", "label": "Kapacitetsnivå", "match": "any",
         "values": [{"v": str(k), "label": f"{k} – {loc(v)}"} for k, v in tax["capability_levels"].items()]},
        {"key": "license", "label": "Licens", "match": "any", "values": [{"v": x, "label": x} for x in sorted(used("license"))]},
        {"key": "deps", "label": "Beroenden", "match": "all", "values": [
            {"v": "standalone", "label": "Fungerar fristående (nivå 1–2)"}, {"v": "nodeps", "label": "Utan krav på externa verktyg"}]},
    ]
    return [f for f in out if f["values"]]


def facet_values(r: dict, d: dict, tax: dict) -> dict:
    return {
        "category": [r["category"]], "platform": supported_platforms(r, tax),
        "tier": [tier(r["status"], tax).get("id", "okand")], "risk": [r["risk"].get("class", "lag")],
        "audience": r["audiences"], "format": d["output_formats"], "office": d["office"],
        "install": d["install_forms"] + (["noadmin"] if d["no_admin"] else []),
        "level": [str(r["capability"].get("base", 1))], "license": [r["license"]],
        "deps": (["standalone"] if r["standalone"] else []) + ([] if r["external_dependencies"] else ["nodeps"]),
    }


def search_index(public: list[dict], tax: dict) -> dict:
    """katalog/sokindex.json – allt klienten behöver för sökning, filter och kort. Skalar till tusentals skills."""
    cats = {c["id"]: c for c in tax["categories"]}
    items = []
    for r in sorted(public, key=lambda r: loc(r["name"])):
        d = derived(r)
        cat = cats.get(r["category"], {})
        items.append({
            "d": card_values(r, tax, "../"),
            "s": {"n": " ".join([loc(r["name"]), r["name"].get("en", ""), r["id"]]),
                  "t": " ".join((r.get("tags") or []) + [loc(cat), cat.get("en", "")]),
                  "u": " ".join([loc(r["summary"])] + r["example_prompts"] + r["outputs"]),
                  "d": " ".join([r["description"]] + r["inputs"] + [tax["audiences"].get(a, a) for a in r["audiences"]])},
            "f": facet_values(r, d, tax), "u": str(r.get("updated") or ""),
        })
    st = strings()
    return {"schema": "skillverket/sokindex/v1", "count": len(items), "facets": facet_defs(public, tax),
            "orders": {"tier": {m["id"]: tier_rank(m["id"], tax) for m in tax.get("maturity_tiers", [])},
                       "risk": {k: i for i, k in enumerate(tax["risk_classes"])}},
            "search": {"stopwords": st["search"]["stopwords"], "synonyms": st["search"]["synonyms"]}, "skills": items}


def catalog_page(records, tax) -> str:
    public = [r for r in records if not r["internal"]]
    facets = facet_defs(public, tax)
    groups = []
    for f in facets:
        boxes = "".join(f'<label><input type="checkbox" name="{E(f["key"])}" value="{E(v["v"])}"> {E(v["label"])}<span class="n"></span></label>' for v in f["values"])
        groups.append(f'<details{" open" if f.get("open") else ""}><summary>{E(f["label"])}</summary><fieldset><legend class="visually-hidden">{E(f["label"])}</legend>{boxes}</fieldset></details>')
    tasks = site_config().get("tasks", [])
    try_btns = "".join(f'<button type="button" data-q="{E(t["q"])}">{E(loc(t))}</button>' for t in tasks[:5])
    cats = [c for c in tax["categories"] if not c.get("internal")]
    cat_links = "".join(f'<li><a class="task" href="{E(c["id"])}/index.html"><span class="tile acc-{design.accent(c)}">{design.icon(design.icon_name(c))}</span>{E(loc(c))}'
                        f'<span class="arrow">{len([r for r in public if r["category"] == c["id"]])}</span></a></li>' for c in cats)
    tpl = card_html({k: "{{" + k + "}}" for k in card_values(public[0], tax, "../")}, asset("../", "icons.svg")) if public else ""
    # Mallen får inga riktiga href-attribut: sökmotorer läser länkar även inuti <template> och skulle
    # annars följa /katalog/{{href}}. site.js gör om data-tpl-href till href när kortet fylls i.
    tpl = tpl.replace(' href="', ' data-tpl-href="')
    issues = f"https://github.com/{core.project()['github_repo']}/issues/new/choose"
    skeleton = "".join('<li class="js-only"><div class="skeleton"></div></li>' for _ in range(6))
    return f"""
{page_head("Hitta rätt skill", f"Sök bland {len(public)} skills med egna ord – till exempel <em>”jag ska analysera en enkät”</em> – eller filtrera på kategori, plattform, mognad och risk.", "Katalog")}
<div id="catalog" class="catalog" data-index="sokindex.json">
<form id="filters" class="filters js-only" aria-label="{E(S('filter_catalog'))}">
<div class="fhead"><h2>{E(S("filters"))}</h2><button type="button" class="icon-btn" data-close-filters aria-label="{E(S('close'))}">{design.icon("close", 22)}</button></div>
{"".join(groups)}
<p style="margin-top:var(--s-3)"><button type="button" class="btn ghost sm" data-reset>{E(S("clear_filters"))}</button></p>
<div class="fapply"><button type="button" class="btn secondary" data-reset>{E(S("clear_filters"))}</button><button type="button" class="btn" data-close-filters>{E(S("show_results"))}</button></div>
</form>
<div class="results-col">
<div class="catalog-top js-only">
<form id="searchform" class="searchbar" role="search">{design.icon("search", 20)}<label class="visually-hidden" for="q">{E(S("search_label"))}</label>
<input id="q" type="search" placeholder="{E(S('search_placeholder'))}" autocomplete="off"><button class="btn sm" type="submit">{E(S("search"))}</button></form>
<div class="suggest"><span>Prova:</span>{try_btns}</div>
<p id="search-hint" class="small muted" hidden style="margin:0"></p>
<div class="toolbar"><p id="count" class="count" aria-live="polite">{len(public)} skills</p>
<div class="tools"><button type="button" class="btn secondary sm filter-open" aria-controls="filters" aria-expanded="false">{design.icon("filter", 18)} {E(S("filters"))} <span id="filter-count"></span></button>
<label class="small"><span class="sortlbl" aria-hidden="true">{E(S("sort"))} </span><select id="sort" aria-label="{E(S('sort'))}"><option value="relevance">{E(S("sort_relevance"))}</option><option value="name">{E(S("sort_name"))}</option><option value="updated">{E(S("sort_updated"))}</option><option value="maturity">{E(S("sort_maturity"))}</option><option value="risk">{E(S("sort_risk"))}</option></select></label>
<div class="seg" role="group" aria-label="Visning"><button type="button" data-view="grid" aria-pressed="true" aria-label="{E(S('view_grid'))}">{design.icon("grid", 18)}</button><button type="button" data-view="list" aria-pressed="false" aria-label="{E(S('view_list'))}">{design.icon("list", 18)}</button></div></div></div>
<div id="chips" class="chips" aria-label="Aktiva filter"></div>
</div>
<h2 class="visually-hidden">Sökresultat</h2>
<ul id="results" class="grid results" aria-busy="true" tabindex="-1" aria-label="Sökresultat">{skeleton}</ul>
<div id="more-row" class="more-row" hidden><button id="more" class="btn secondary" type="button">{E(S("show_more"))}</button></div>
<div id="empty" class="empty" hidden>{design.icon("search", 40)}<h3>{E(S("empty_title"))}</h3><p>{E(S("empty_text"))}</p>
<div class="suggest"><button type="button" data-reset>{E(S("clear_filters"))}</button>{try_btns}</div>
<p class="small">Saknas en skill du behöver? <a href="{E(issues)}">Föreslå den på GitHub</a>.</p></div>
<div id="load-error" class="state-error" role="alert" hidden>{E(S("load_error"))}</div>
<noscript><div class="callout info">{design.icon("info")}<div><p>Sökning och filter kräver JavaScript. Du kan bläddra per kategori nedan.</p></div></div></noscript>
<h2 style="font-size:var(--fs-xl)">Bläddra per kategori</h2>
<ul class="tasks">{cat_links}</ul>
</div></div>
<template id="card-tpl">{tpl}</template>
"""


def category_page(c: dict, public: list[dict], tax: dict) -> str:
    rs = sorted([r for r in public if r["category"] == c["id"]], key=lambda r: loc(r["name"]))
    head = page_head(loc(c), E(loc_field(c, "description")), f"{len(rs)} skills",
                     [("../../index.html", "Start"), ("../index.html", "Katalog"), ("", loc(c))],
                     f'<p style="margin-top:var(--s-4)"><a class="btn secondary sm" href="../index.html?category={E(c["id"])}">{design.icon("filter", 16)} Filtrera och sök i kategorin</a></p>')
    return f'<div class="banner-ill acc-{design.accent(c)}">{design.category_illustration(c, "banner")}</div>{head}<h2 class="visually-hidden">Skills i kategorin</h2>{cards(rs, tax, "../../")}'


# ---------------------------------------------------------------- skillsidan

def environments_html(r: dict, tax: dict) -> str:
    envs = r.get("environments") or {}
    if not envs:
        return ""
    modes = tax.get("environment_modes", {})
    rows = []
    for env, spec in envs.items():
        mode = spec.get("mode", "")
        label = loc(tax.get("environments", {}).get(env, {})) or env
        produces = ", ".join(spec.get("produces", [])) or "–"
        extra = " ".join(x for x in (spec.get("notes", ""), ("Fallback: " + spec["fallback"]) if spec.get("fallback") else "") if x)
        rows.append(f"<tr><th scope=\"row\">{E(label)}</th><td>{E(loc(modes.get(mode, {})) or mode)}</td><td>{E(produces)}</td><td>{E(extra)}</td></tr>")
    return ("<p>Funktionsnivån beskriver vad skillen är byggd för att göra i miljön. Den är inte ett belägg för att funktionen är provad där – se plattformsstatus.</p>"
            "<div class=\"table-wrap\"><table><thead><tr><th>Miljö</th><th>Funktionsnivå</th><th>Producerar</th><th>Förutsättningar och fallback</th></tr></thead>"
            f"<tbody>{''.join(rows)}</tbody></table></div>")


def distribution_html(r: dict, m365_index: list[dict]) -> str:
    eds = editions_for(r)
    if not eds:
        return ""
    yes = {True: "Ja", False: "Nej"}
    rows = "".join(
        f"<tr><th scope=\"row\">{E(e['sv'])}</th><td>{yes[e['install']['individual']]}</td><td>{yes[e['install']['team']]}</td>"
        f"<td>{yes[e['install']['organisation']]}</td><td>{E(e['admin_approval'])}</td><td>{E(e['licence_sv'])}</td></tr>" for e in eds)
    pk = [p for p in m365_index if r["id"] in p["skills"]]
    pk_items = "".join(
        f"<li>{E(p['id'])}: " + " · ".join(f'<a href="../../{E(p[k])}">{lbl}</a>' for k, lbl in (("agent_builder", "Agent Builder"), ("declarative_agent", "app-paket (agent)"), ("plugin", "plugin-app-paket")) if p.get(k)) + "</li>"
        for p in pk)
    return ("<div class=\"table-wrap\"><table><thead><tr><th>Distributionsform</th><th>Personlig</th><th>Arbetsgrupp</th>"
            f"<th>Central</th><th>Administratör</th><th>Licens</th></tr></thead><tbody>{rows}</tbody></table></div>"
            + (f"<h3>Ingår i Microsoft 365-paket</h3><ul>{pk_items}</ul>" if pk_items else "")
            + '<p><small>Krav och kostnader kommer från plattformarnas dokumentation (december 2026). Se <a href="../../administrator/index.html">sidan för IT-administratörer</a>.</small></p>')


def ladder(r: dict, tax: dict) -> str:
    cur = tier(r["status"], tax).get("id")
    main_tiers = [m for m in tax.get("maturity_tiers", []) if m["id"] not in SIDE_TIERS and m["id"] != "planerad"]
    ids = [m["id"] for m in main_tiers]
    pos = ids.index(cur) if cur in ids else -1
    items = "".join(f'<li class="{"current" if i == pos else ("done" if i < pos else "")}"{" aria-current=\"step\"" if i == pos else ""}><b>{E(loc(m))}</b>{E(loc_field(m, "description").split(".")[0])}.</li>'
                    for i, m in enumerate(main_tiers))
    side = ""
    if cur in SIDE_TIERS:
        side = f'<div class="callout warn">{design.icon("alert")}<div><p><strong>{E(loc(tier(r["status"], tax)))}.</strong> {E(loc_field(tier(r["status"], tax), "description"))}</p></div></div>'
    return f'<ol class="ladder" aria-label="Mognadstrappa">{items}</ol>{side}'


def method_en_links(skill_id: str) -> str:
    """Metodbibliotekets skills: länk till metodens engelska sida, eftersom katalogen bara finns på svenska."""
    ms = [m for m in core.methods().values() if skill_id in (m.get("skills") or [])]
    if not ms:
        return ""
    links = ", ".join(f'<a href="../../en/method-library/methods/{E(m["id"])}/index.html">{E(m["name"]["en"])}</a>' for m in ms)
    return f' <span class="small">· In English: {links}</span>'


def skill_page(r, tax, records_by_id, install_html, srcs, skill_dir: Path | None, m365_index=None, demos=None, cols=None) -> str:
    plats = tax["platforms"]
    pst = tax["platform_statuses"]
    st = {s["id"]: s for s in tax["statuses"]}
    cats = {c["id"]: c for c in tax["categories"]}
    cat = cats.get(r["category"], {"id": r["category"]})
    proj = core.project()
    public = [x for x in records_by_id.values() if not x["internal"]]
    t = tier(r["status"], tax)
    rows = "".join(
        f"<tr><th scope=\"row\">{E(loc(plats[p]))}</th><td>{E(loc(pst.get(r['platforms'].get(p, 'ej-stodd'), {})))}</td></tr>" for p in plats)
    src_items = []
    for sid in r["sources"]:
        s = srcs.get(sid)
        if not s:
            continue
        link = f' – <a href="{E(s["url"])}">länk</a>' if s.get("url") else ""
        src_items.append(f'<li><strong>{E(s["title"])}</strong>. {E(s["author_org"])}{" (" + E(str(s["published"])) + ")" if s.get("published") else ""}{link} <span class="badge plain">{E(s["normative_status"])}</span></li>')
    up_items = "".join(f'<li>{E(u["repo"])} – {E(u["path"])} @ <code>{E(u["commit"][:10])}</code> ({E(u["relation"])}, {E(u["license"])})</li>' for u in r["upstream"]) or "<li>Inga – självständigt utvecklad.</li>"
    changelog = "".join(f"<li><strong>{E(c['version'])}</strong> ({E(str(c['date']))}): {E(c['change'])}</li>" for c in r["changelog"])
    limits = ""
    lim_file = skill_dir / "references" / "begransningar.md" if skill_dir else None
    if lim_file and lim_file.exists():
        limits = f'<details class="more"><summary>{design.icon("alert", 18)} Begränsningar och kända felrisker</summary><div class="inner">{md(lim_file.read_text(encoding="utf-8"), 2)}</div></details>'
    test = r["tests"]
    lr = test.get("latest_result")
    if lr:
        pct = round(100 * (lr.get("passed") or 0) / max(lr.get("total") or 1, 1))
        runs = (f'<li><b>{lr.get("total")}</b><span class="what">Genomförda testkörningar</span><small>{E(str(lr.get("date")))}, modell {E(str(lr.get("model")))}, villkor {E(str(lr.get("condition")))}{", bedömare " + E(str(lr["judge"])) if lr.get("judge") else ""}.{" " + E(lr["note"]) if lr.get("note") else ""}</small></li>'
                f'<li><b>{lr.get("passed")}</b><span class="what">Godkända ({pct} %)</span><small>Nivån Testad kräver minst 80 % godkända. AI-bedömda, inte mänskligt verifierade.</small></li>')
    else:
        runs = '<li><b>0</b><span class="what">Genomförda testkörningar</span><small>Inga funktionella körningar är sparade ännu.</small></li>'
    hr = (r.get("review") or {}).get("human_review")
    review_txt = f"Mänskligt granskad av {E(hr['reviewer'])} {E(hr['date'])}." if hr else "Ej mänskligt metodgranskad."
    risk_box = ""
    rc = r["risk"].get("class", "lag")
    if rc == "hog":
        risk_box = f'<div class="callout danger">{design.icon("alert")}<div><p><strong>Högriskskill.</strong> {E(r["risk"]["notes"])} Ska inte användas i skarpt läge utan dokumenterad mänsklig granskning.</p></div></div>'
    examples = "".join(f"<li>{E(x)}</li>" for x in r["example_prompts"])
    inputs = "".join(f"<li>{E(x)}</li>" for x in r["inputs"])
    outputs = "".join(f"<li>{E(x)}</li>" for x in r["outputs"])
    aud = ", ".join(tax["audiences"].get(a, a) for a in r["audiences"])
    sup = supported_platforms(r, tax)
    src_url = f"https://github.com/{proj['github_repo']}/tree/{proj['default_branch']}/{r['path']}"
    m365 = ""
    if "m365-copilot" in sup:
        m365 = (f'<div class="panel acc-slate"><div style="display:flex;gap:var(--s-4);align-items:flex-start;flex-wrap:wrap">'
                f'<span class="tile lg">{design.icon("box")}</span><div style="flex:1;min-width:14rem"><h3 style="margin-top:0">Microsoft 365 Copilot – tre steg</h3>'
                f'<ol><li>Ladda ner skillen som zip-fil.</li><li>I Copilot Chat: <strong>Agenter → Fler agenter → Lägg till → Ladda upp skill</strong>.</li><li>Välj zip-filen. Klart – skillen används när din fråga passar.</li></ol>'
                f'<div class="btn-row"><a class="btn" href="../../packages/m365/{E(r["id"])}-{E(r["version"])}.zip" download>{design.icon("download", 18)} Ladda ner för Copilot</a>'
                f'<a class="btn ghost" href="../../plattformar/m365-copilot/index.html">Licenskrav och delning</a></div></div></div></div>')
    rel = related_for(r, records_by_id, public)
    in_kits = [c for c in (cols or []) if r["id"] in c["skills"]]
    kits_html = ("<p>Ingår i " + ", ".join(f'<a href="../../verktygslador/{E(c["id"])}/index.html">{E(loc(c))}</a>' for c in in_kits) + ".</p>") if in_kits else ""
    planned = [x for x in r["related"] if x not in records_by_id]
    planned_html = f'<p class="small muted">Planerade relaterade skills: {E(", ".join(planned))}.</p>' if planned else ""
    toc = [("om", "Vad skillen gör"), ("exempel", "Exempel"), ("installera", "Installera"), ("kvalitet", "Kvalitet och tester"),
           ("risker", "Risker och begränsningar"), ("kallor", "Källor, licens och historik"), ("relaterat", "Relaterat")]
    if demos:
        toc.insert(2, ("resultat", "Exempelresultat"))
    toc_html = "".join(f'<li><a href="#{a}">{E(b)}</a></li>' for a, b in toc)
    cat_internal = any(c.get("internal") for c in tax["categories"] if c["id"] == r["category"])
    cat_crumb = (f'<span>{E(loc(r["category_name"]))}</span>' if cat_internal
                 else f'<a href="../../katalog/{E(r["category"])}/index.html">{E(loc(r["category_name"]))}</a>')
    return f"""
<nav class="breadcrumb" aria-label="Brödsmulor"><a href="../../index.html">Start</a> <span aria-hidden="true">/</span> <a href="../../katalog/index.html">Katalog</a> <span aria-hidden="true">/</span> {cat_crumb}</nav>
<header class="skill-head acc-{design.accent(cat)}">
<span class="tile lg">{design.icon(design.icon_name(cat))}</span>
<div>
<h1>{E(loc(r["name"]))}</h1>
<p class="lead">{E(loc(r["summary"]))}</p>
<p class="en" lang="en"><em>{E(r["name"].get("en", ""))}</em>{" – " + E(r["summary"].get("en", "")) if r["summary"].get("en") else ""}{method_en_links(r["id"])}</p>
<div class="badges">{badge_tier(r, tax)}{risk_html(rc, tax)}<span class="platforms">{E(", ".join(loc(plats[p]) for p in sup))}</span></div>
<div class="btn-row"><a class="btn" href="#installera">{design.icon("download", 18)} Installera</a><a class="btn secondary" href="{E(src_url)}">{design.icon("github", 18)} Källkod</a></div>
</div>
</header>
{risk_box}
<div class="skill-body"><div class="main">
<section id="om"><h2>Vad skillen gör</h2>
<p>{E(r.get("description_sv") or r["description"])}</p>
<div class="twocol"><div><h3>Det här får du</h3><ul class="checklist">{outputs}</ul></div><div><h3>Underlag du behöver</h3><ul>{inputs}</ul></div></div>
</section>
<section id="exempel"><h2>Exempel på frågor</h2><p>Ställ frågan som vanligt. Assistenten använder skillen när frågan passar.</p><ul class="prompts">{examples}</ul></section>
{('<section id="resultat"><h2>Exempelresultat</h2><ul class="gallery">' + gallery_cards(demos, "../../") + '</ul></section>') if demos else ""}
<section id="installera"><h2>Installera</h2>
{m365}
{install_html}
<details class="more"><summary>Distributionsformer och krav <span class="hint">personlig, arbetsgrupp, central</span></summary><div class="inner">{distribution_html(r, m365_index or [])}</div></details>
{f'<details class="more"><summary>Vad skillen gör i olika miljöer</summary><div class="inner">{environments_html(r, tax)}</div></details>' if r.get("environments") else ""}
</section>
<section id="kvalitet"><h2>Kvalitet och tester</h2>
<p>Mognadsnivå: <strong>{E(loc(t))}</strong> – {E(loc_field(t, "description"))}</p>
{ladder(r, tax)}
<ul class="funnel"><li><b>{test["functional_cases"]}</b><span class="what">Definierade testfall</span><small>Vanliga uppgifter, ofullständigt underlag, felaktiga antaganden, promptinjektion och frågor utanför syftet.</small></li>{runs}</ul>
<p>{review_txt} Strukturell verifiering: {"godkänd" if tier_rank(t.get("id", ""), tax) >= tier_rank("exempel", tax) else "ej klar"} (format, metadata, källor, licens och säkerhetsskanning). <a href="../../kvalitet/index.html">Om kvalitetsmodellen</a></p>
<details class="more"><summary>Plattformsstatus <span class="hint">vad som är verifierat per plattform</span></summary><div class="inner"><div class="table-wrap"><table><tbody>{rows}</tbody></table></div><p class="small">”Paketerad” betyder att paketet följer plattformens dokumenterade format men inte har provats i plattformen.</p></div></details>
</section>
<section id="risker"><h2>Risker och begränsningar</h2>
<p>{risk_html(rc, tax)}</p><p>{E(r["risk"].get("notes", ""))}</p>
{limits}
<p class="small muted">Skills är stöd för människor, inte beslut. Bedöm alltid resultatet utifrån uppgiftens karaktär och risk.</p>
</section>
<section id="kallor"><h2>Källor, licens och historik</h2>
<details class="more"><summary>{design.icon("research", 18)} Metodgrund och källor <span class="hint">{len(src_items)} källor</span></summary><div class="inner"><ul>{"".join(src_items) or "<li>Inga källor angivna.</li>"}</ul></div></details>
<details class="more"><summary>{design.icon("link", 18)} Upstream-källor</summary><div class="inner"><ul>{up_items}</ul></div></details>
<details class="more"><summary>{design.icon("layers", 18)} Versionshistorik <span class="hint">version {E(r["version"])}</span></summary><div class="inner"><ul>{changelog}</ul></div></details>
<p>Licens: {E(r["license"])} för innehållet. Programkod: Apache-2.0. Data: källans villkor. <a href="{E(src_url)}">Visa källkoden på GitHub</a>.</p>
</section>
<section id="relaterat"><h2>Relaterade skills</h2>{kits_html}
{cards(rel, tax, "../../", "grid tight") if rel else "<p>–</p>"}{planned_html}
</section>
</div>
<aside class="facts" aria-label="Fakta om skillen"><h2>Snabbfakta</h2><dl>
<dt>Mognad</dt><dd>{E(loc(t))}</dd>
<dt>Status</dt><dd>{E(loc(st.get(r["status"], {})) or r["status"])}</dd>
<dt>Risk</dt><dd>{E(loc(tax["risk_classes"].get(rc, {})))}</dd>
<dt>Version</dt><dd>{E(r["version"])}</dd>
<dt>Uppdaterad</dt><dd>{E(str(r.get("updated") or "–"))}</dd>
<dt>Testfall</dt><dd>{test["functional_cases"]}</dd>
<dt>Kapacitet</dt><dd>Nivå {r["capability"].get("base")}{f'–{r["capability"]["enhanced"]}' if r["capability"].get("enhanced") else ""}</dd>
<dt>Målgrupp</dt><dd>{E(aud)}</dd>
<dt>Id</dt><dd><code>{E(r["id"])}</code></dd>
</dl>
<a class="btn" href="../../{E(r["package"]["zip"])}" download>{design.icon("download", 18)} Ladda ner zip</a>
<p class="small muted" style="margin:var(--s-2) 0 0;overflow-wrap:anywhere">SHA-256: <code>{E(r["package"]["sha256"][:16])}…</code></p>
<ul class="toc">{toc_html}</ul>
</aside></div>
"""


# ---------------------------------------------------------------- verktygslådor, galleri, roadmap, IT

def collections_page(cols, records_by_id, tax) -> str:
    items = "".join(
        f"<li>{cover_card(c, f'{c['id']}/index.html', loc(c), loc_field(c, 'description'), f'{len([s for s in c['skills'] if s in records_by_id])} skills · ' + ', '.join(tax['audiences'].get(a, a) for a in c.get('audiences', [])), 'kit', art=kit_art(c, records_by_id, tax))}</li>"
        for c in cols)
    return (page_head("Verktygslådor", "Färdiga samlingar av skills för yrkesroller, verksamheter, arbetsprocesser och metodområden. Installera en hel låda i stället för hela biblioteket.", "Samlingar")
            + f'<h2 class="visually-hidden">Alla verktygslådor</h2><ul class="grid">{items}</ul>')


def collection_page(c: dict, records_by_id: dict, tax: dict, m365_index: list[dict]) -> str:
    rs = [records_by_id[s] for s in c["skills"] if s in records_by_id]
    proj = core.project()
    roles = ", ".join(tax["audiences"].get(a, a) for a in c.get("audiences", []))
    pk = [p for p in m365_index if p["id"] == c["id"] or p["id"].startswith(c["id"] + "-")]
    m365 = "".join(" · ".join(f'<a href="../../{E(p[k])}">{lbl}</a>' for k, lbl in (("plugin", "Plugin-app-paket"), ("agent_builder", "Agent Builder"), ("declarative_agent", "Deklarativ agent")) if p.get(k)) + f" <span class='muted'>({E(p['id'])})</span><br>" for p in pk)
    missing = f'<p class="small muted">Planerade men ännu inte klara: {E(", ".join(c["missing"]))}</p>' if c.get("missing") else ""
    install = (f'<div class="tabs"><div role="tablist" aria-label="Installera verktygslådan">'
               f'<button role="tab" id="kt-cc" aria-controls="kp-cc" aria-selected="true" tabindex="0">Claude Code</button>'
               f'<button role="tab" id="kt-zip" aria-controls="kp-zip" aria-selected="false" tabindex="-1">Zip-fil</button>'
               + (f'<button role="tab" id="kt-m365" aria-controls="kp-m365" aria-selected="false" tabindex="-1">Microsoft 365 (IT)</button>' if m365 else "")
               + f'</div><div role="tabpanel" id="kp-cc" aria-labelledby="kt-cc"><pre><code>/plugin marketplace add {E(proj["github_repo"])}\n/plugin install {E(c["id"])}@{E(proj["name"])}</code></pre></div>'
               f'<div role="tabpanel" id="kp-zip" aria-labelledby="kt-zip" hidden><p><a class="btn secondary" href="../../packages/collections/{E(c["id"])}.zip" download>{design.icon("download", 18)} {E(c["id"])}.zip</a></p></div>'
               + (f'<div role="tabpanel" id="kp-m365" aria-labelledby="kt-m365" hidden><p>{m365}</p><p class="small">Se <a href="../../administrator/index.html">sidan för IT-administratörer</a>.</p></div>' if m365 else "")
               + "</div>")
    return (f'<div class="banner-ill acc-{design.accent(c)}">{kit_art(c, records_by_id, tax, "banner")}</div>'
            + page_head(loc(c), E(loc_field(c, "description")), f"Verktygslåda · {len(rs)} skills",
                        [("../../index.html", "Start"), ("../index.html", "Verktygslådor"), ("", loc(c))],
                        f'<p class="small muted" style="margin-top:var(--s-3)">För: {E(roles)}</p>' if roles else "")
            + f"<h2 style='margin-top:0;font-size:var(--fs-xl)'>Installera</h2>{install}<h2 style='font-size:var(--fs-xl)'>Innehåll</h2>{cards(rs, tax, '../../')}{missing}")


def load_gallery() -> list[dict]:
    p = GALLERY_DIR / "gallery.json"
    return json.loads(p.read_text(encoding="utf-8"))["demos"] if p.exists() else []


def gallery_cards(demos: list[dict], up: str) -> str:
    out = []
    for d in demos:
        base = f"{up}galleri/{E(d['skill'])}/{E(d['id'])}/"
        img = (f'<img src="{base}{E(d["previews"][0])}" alt="Förhandsvisning: {E(d["title"])}" loading="lazy">' if d.get("previews")
               else '<div class="noprev">Ingen bildförhandsvisning</div>')
        files = " ".join(f'<a href="{base}{E(f)}" download>{E(f.rsplit(".", 1)[-1].upper())}</a>' for f in d["files"])
        kinds = " ".join(sorted({f.rsplit(".", 1)[-1].lower() for f in d["files"]}))
        desc = " ".join(d.get("descriptions", {}).values())
        out.append(f'<li class="demo" data-kinds="{E(kinds)}"><a class="thumb" href="{base}{E(d["previews"][0] if d.get("previews") else d["files"][0])}" tabindex="-1" aria-hidden="true">{img}</a>'
                   f'<div class="gbody"><h3>{E(d["title"])}</h3><p>{E(d["description"])}</p>'
                   f'<p class="small">Skill: <a href="{up}skills/{E(d["skill"])}/index.html">{E(d["skill_name"])}</a>'
                   f'{" · uttryck: " + E(d["expression"]) if d.get("expression") else ""}</p>'
                   + (f'<p class="small muted">{E(desc)}</p>' if desc else "")
                   + (f'<p class="small muted">{E(d["renderer_note"])}</p>' if d.get("renderer_note") else "")
                   + f'<p class="files">Ladda ner: {files}</p></div></li>')
    return "".join(out)


def gallery_page(demos: list[dict]) -> str:
    ok = [d for d in demos if d["status"] == "ok"]
    kinds = sorted({f.rsplit(".", 1)[-1].lower() for d in ok for f in d["files"]})
    chips = "".join(f'<label><input type="checkbox" name="kind" value="{E(k)}"> {E(k.upper())}</label>' for k in kinds)
    return (page_head("Galleri", f"{len(ok)} verkliga resultat som skillsens skript har producerat: presentationer, kartor, infografik, diagram, dashboards och dokument. Alla filer går att ladda ner och redigera.", "Exempel")
            + f"""<div class="callout info">{design.icon("info")}<div><p>Siffror i exemplen kommer från offentliga källor, som anges i varje fil, eller är tydligt märkta som fiktiva. Förhandsbilder av
PowerPoint-, Word- och Excel-filer är renderade med LibreOffice och kan skilja sig något från Microsoft Office.</p></div></div>
<form id="gallery-filter" aria-label="Filtrera galleriet"><fieldset class="pillset"><legend>Filformat</legend>{chips}</fieldset></form>
<h2 class="visually-hidden">Exempel</h2><p id="gallery-count" class="small muted" aria-live="polite">{len(ok)} exempel</p>
<ul class="gallery" id="gallery">{gallery_cards(ok, "../")}</ul>""")


def admin_page(records: list[dict], m365_index: list[dict], tax: dict) -> str:
    eds = _profiles()
    by_id = {r["id"]: r for r in records}
    rows = "".join(
        f"<tr><th scope=\"row\">{E(e['sv'])}</th><td>{E(loc(tax['platforms'][e['platform']]))}</td>"
        f"<td>{', '.join(k for k, lbl in (('personlig', 'individual'), ('arbetsgrupp', 'team'), ('central', 'organisation')) if e['install'][lbl])}</td>"
        f"<td>{E(e['admin_approval'])}<br><small>{E(e['admin_notes_sv'])}</small></td><td>{E(e['licence_sv'])}<br><small>{E(e['costs_sv'])}</small></td>"
        f"<td><small>{E(e['permissions_sv'])}</small></td><td>{E(e['status_basis'])}</td></tr>" for e in eds)
    pk_rows = "".join(
        f"<tr><th scope=\"row\">{E(p['id'])}</th><td class=\"num\">{len(p['skills'])}</td><td><small>{E(', '.join(loc(by_id[s]['name']) for s in p['skills'] if s in by_id))}</small></td>"
        f"<td>" + "<br>".join(f'<a href="../{E(p[k])}">{lbl}</a>' for k, lbl in (("agent_builder", "Agent Builder (zip)"), ("declarative_agent", "Deklarativ agent (app-paket)"), ("plugin", "Plugin-app-paket")) if p.get(k)) + "</td></tr>"
        for p in m365_index)
    return page_head("För IT-administratörer", "Paket som kan distribueras centralt i organisationen, och vad som krävs för varje distributionsform.", "Central distribution") + f"""
<div class="callout warn">{design.icon("alert")}<div><p><strong>Inget paket har ännu provats i en Microsoft 365-miljö av Skillverket.</strong> Prova först i en testmiljö eller för en pilotgrupp.</p></div></div>
<div class="callout info">{design.icon("info")}<div><p><strong>Personlig eller central installation?</strong> En medarbetare med rätt licens kan själv ladda upp en skill i Copilot
eller installera en plugin i Claude Code eller Codex. Central installation innebär att IT laddar upp ett app-paket i Microsoft 365 administrationscenter
eller styr tillåtna plugins via hanterade inställningar. Då kan skillsen nå alla användare eller utvalda grupper och styras centralt.</p></div></div>
<h2>Distributionsformer och krav</h2>
<div class="table-wrap"><table><thead><tr><th>Form</th><th>Plattform</th><th>Installation</th><th>Administratörskrav</th><th>Licens och kostnad</th><th>Behörigheter</th><th>Underlag</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Organisationspaket för Microsoft 365 Copilot</h2>
<p>Paketen bygger på verktygslådor och kategorier. Agent Builder och deklarativa agenter tar högst 8 skills, så större paket är uppdelade.
Plugin-app-paketet innehåller hela paketet och kan laddas upp av en administratör så att skillsen blir tillgängliga i Copilot Chat, Cowork, PowerPoint och Excel.</p>
<ol>
<li>Ladda ner plugin-app-paketet (eller agentpaketet).</li>
<li>Byt webbadresserna för integritetspolicy och användarvillkor i <code>manifest.json</code> mot organisationens egna, om ni distribuerar paketet vidare. Höj <code>version</code> vid varje ändring.</li>
<li>Microsoft 365 administrationscenter → <strong>Agenter → Verktyg → Register → Ladda upp</strong>. Välj vilka användare eller grupper som ska få paketet.</li>
<li>Kontrollera under <strong>Agenter → Inställningar</strong> att agenter och plugins från den egna organisationen är tillåtna.</li>
<li>Prova med en testanvändare: PowerPoint (+ → Välj skills), Excel (@namn), Copilot Chat och Cowork.</li></ol>
<p>Manifesten valideras mot Microsofts JSON-scheman (Teams-manifest 1.28 och deklarativ agent v1.9) i Skillverkets byggsteg. Utförlig guide: <code>docs/m365-organisationsdistribution.md</code> i repositoryt.</p>
<div class="table-wrap"><table><thead><tr><th>Paket</th><th class="num">Skills</th><th>Innehåll</th><th>Ladda ner</th></tr></thead><tbody>{pk_rows}</tbody></table></div>
<h2>Claude Code, Codex och Gemini CLI</h2>
<p>Marketplace-filerna i repositoryt (<code>.claude-plugin/marketplace.json</code> och <code>.agents/plugins/marketplace.json</code>) kan läggas till centralt.
Claude Team och Enterprise kan provisionera plugins med skills till hela organisationen eller till grupper. Gemini CLI saknar central administration och installeras per användare.
Skript i skills körs lokalt med användarens behörigheter efter godkännande. Granska <code>scripts/</code> innan central distribution.</p>"""


def method_library_roadmap(records, tax) -> str:
    """Metodbiblioteket på roadmapsidan: ett eget avsnitt, eftersom det inte ingick i vågplanen."""
    ms = core.methods()
    skills = [r for r in records if r["category"] == "method-library" and not r["internal"]]
    if not ms or not skills:
        return ""
    areas = {m.get("area") for m in ms.values()}
    tested = sum(1 for r in skills if tier_rank(tier(r["status"], tax).get("id", ""), tax) >= tier_rank("testad", tax))
    ai_rev = sum(1 for r in skills if (r.get("review") or {}).get("ai_method_review"))
    human = sum(1 for r in skills if (r.get("review") or {}).get("human_review"))
    tried = sum(1 for r in skills if any(v in ("installationstestad", "funktionellt-verifierad") for v in r["platforms"].values()))
    return f"""<h2 id="metodbiblioteket">Metodbiblioteket</h2>
<p>Metodbiblioteket ingick inte i den ursprungliga vågplanen och räknas därför inte i siffrorna ovan. Det tillkom i december 2026 och består av
{len(ms)} etablerade metoder i {len(areas)} metodområden, beskrivna på svenska och engelska, och {len(skills)} skills som gör metoderna användbara med AI.
<a href="../metodbibliotek/index.html">Till Metodbiblioteket</a></p>
<ul>
<li>{tested} av {len(skills)} skills är funktionellt testade.</li>
<li>{"Ingen har ännu dokumenterad AI-metodgranskning eller mänsklig granskning." if not (ai_rev or human) else f"{ai_rev} har dokumenterad AI-metodgranskning och {human} har mänsklig granskning."}</li>
<li>{"Alla" if tried == 0 else f"{len(skills) - tried} av {len(skills)}"} är paketerade för plattformarna men {"inte provade i dem" if tried == 0 else "ännu inte provade i dem"}.</li>
</ul>"""


def roadmap_page(roadmap, tax, records=()) -> str:
    cats = {c["id"]: loc(c) for c in tax["categories"]}
    items = roadmap["items"]
    waves = sorted({i["wave"] for i in items})
    wave_name = {1: "Våg 1 – pilot", 2: "Våg 2 – obligatoriska", 3: "Våg 3 – första expansionen", 4: "Våg 4 – nästa expansion", 5: "Våg 5 – senare"}
    rows = "".join(
        f"<tr><td>{E(i['sv'])}</td><td class='col-id'><code>{E(i['id'])}</code></td><td>{E(cats.get(i['category'], i['category']))}</td>"
        f"<td>{E(wave_name.get(i['wave'], f'Våg {i['wave']}'))}</td><td class=\"num\">{i['priority']}</td>"
        f"<td>{'<span class=\"badge tier-granskad\">Implementerad</span>' if i['implemented'] else '<span class=\"badge tier-planerad\">Planerad</span>'}</td></tr>"
        for i in sorted(items, key=lambda x: (x["wave"], x["category"], x["priority"], x["sv"])))
    done = sum(1 for i in items if i["implemented"])
    per_wave = bars([(wave_name.get(w, f"Våg {w}"), sum(1 for i in items if i["wave"] == w and i["implemented"])) for w in waves])
    totals = " · ".join(f"{wave_name.get(w, f'Våg {w}').split(' – ')[0]}: {sum(1 for i in items if i['wave'] == w)}" for w in waves)
    pct = round(100 * done / max(len(items), 1))
    return page_head("Roadmap", f"{done} av {len(items)} planerade skills är implementerade ({pct} %). Målet är substantiella och genomarbetade verksamhetsskills – inte ett visst antal promptmallar.", "Utveckling",
                     extra=f'<div class="progress" role="img" aria-label="{pct} procent implementerat" style="max-width:40rem;margin-top:var(--s-4)"><span style="width:{pct}%"></span></div>') + f"""
<h2 class="visually-hidden">Översikt</h2><div class="panels"><div class="panel"><h3>Implementerade per våg</h3>{per_wave}<p class="small muted">Planerade totalt per våg – {E(totals)}.</p></div></div>
{method_library_roadmap(records, tax)}
<h2>Alla planerade skills</h2>
<div class="table-wrap"><table><thead><tr><th>Skill</th><th class="col-id">Id</th><th>Kategori</th><th>Våg</th><th class="num">Prioritet</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table></div>"""


def api_page(out_rel: list[str]) -> str:
    items = "".join(f'<li><a href="../registry/{E(p)}">{E(p)}</a></li>' for p in out_rel)
    return page_head("Maskinläsbart register", "Hela katalogen finns som statiska JSON-filer. De kan användas av andra applikationer utan server.", "API") + f"""
<p>Schema för metadata: <code>schemas/skill-metadata.schema.json</code> i repositoryt. Katalogformatet <code>skillverket/catalog/v1</code> beskrivs i <code>docs/register.md</code>.
Katalogsökningens index: <a href="../katalog/sokindex.json">katalog/sokindex.json</a>.</p>
<ul>{items}</ul>"""


# ---------------------------------------------------------------- kvalitetsöversikt (genererad, infogas i kvalitet/index.md)

def quality_dashboard(records: list[dict], tax: dict, roadmap: dict) -> str:
    public = [r for r in records if not r["internal"]]
    runs = [(r, r["tests"]["latest_result"]) for r in public if r["tests"].get("latest_result")]
    defined = sum(r["tests"]["functional_cases"] for r in public)
    executed = sum(x["total"] for _, x in runs)
    passed = sum(x["passed"] for _, x in runs)
    tested_80 = sum(1 for _, x in runs if (x.get("pass_rate") or 0) >= 0.8)
    human = sum(1 for r in public if (r.get("review") or {}).get("human_review"))
    ai_rev = sum(1 for r in public if (r.get("review") or {}).get("ai_method_review"))
    structural = sum(1 for r in public if tier_rank(tier(r["status"], tax).get("id", ""), tax) >= tier_rank("exempel", tax))
    tiers = [(loc(m), sum(1 for r in public if tier(r["status"], tax).get("id") == m["id"])) for m in tax["maturity_tiers"] if m["id"] != "planerad"]
    risks = [(loc(v), sum(1 for r in public if r["risk"].get("class") == k)) for k, v in tax["risk_classes"].items()]
    pst = tax["platform_statuses"]
    head = "".join(f'<th class="num">{E(loc(v).split(" – ")[0])}</th>' for k, v in pst.items())
    prow = "".join(f'<tr><th scope="row">{E(loc(p))}</th>' + "".join(f'<td class="num">{sum(1 for r in public if r["platforms"].get(pid, "ej-stodd") == k)}</td>' for k in pst) + "</tr>"
                   for pid, p in tax["platforms"].items())
    run_rows = "".join(
        f'<tr><th scope="row"><a href="../skills/{E(r["id"])}/index.html">{E(loc(r["name"]))}</a></th><td class="num">{x["passed"]} / {x["total"]}</td>'
        f'<td style="min-width:8rem"><div class="progress" role="img" aria-label="{round(100 * (x.get("pass_rate") or 0))} procent"><span style="width:{100 * (x.get("pass_rate") or 0):.0f}%"></span></div></td>'
        f'<td class="num">{round(100 * (x.get("pass_rate") or 0))} %</td><td class="nowrap">{E(str(x.get("date")))}</td><td><small>{E(str(x.get("model")))}, {E(str(x.get("condition")))}{", bedömare " + E(str(x["judge"])) if x.get("judge") else ""}</small></td></tr>'
        for r, x in sorted(runs, key=lambda z: -(z[1].get("pass_rate") or 0)))
    same_judge = sum(1 for _, x in runs if x.get("judge") and str(x["judge"]).split(":")[-1] == str(x.get("model")).split(":")[-1])
    done = sum(1 for i in roadmap["items"] if i["implemented"])
    return f"""
<h2>Kvalitetsöversikt</h2>
<p>Alla siffror räknas fram ur skillregistret vid varje bygge. Inget här är uppskattat eller fiktivt. Tre saker hålls isär: hur många testfall som är <em>definierade</em>, hur många som faktiskt är <em>körda</em>, och hur många som blev <em>godkända</em>.</p>
<ul class="funnel">
<li><b>{len(public)}</b><span class="what">Publicerade skills</span><small>{structural} klarar alla strukturella kontroller (format, metadata, källor, licens, säkerhet).</small></li>
<li><b>{defined}</b><span class="what">Definierade testfall</span><small>Minst tio per skill. Definierade är inte samma sak som körda.</small></li>
<li><b>{executed}</b><span class="what">Genomförda testkörningar</span><small>I {len(runs)} av {len(public)} skills. Senaste körning per skill.</small></li>
<li><b>{passed}</b><span class="what">Godkända körningar</span><small>{round(100 * passed / executed) if executed else 0} % av de körda. Bedömda av AI, inte av människa. {tested_80} skills når 80 %-gränsen.</small></li>
<li><b>{human}</b><span class="what">Mänskligt granskade</span><small>Kräver namngiven granskare och sparat protokoll. AI-metodgranskade: {ai_rev}.</small></li>
</ul>
<div class="panels">
<div class="panel"><h3>Mognadsnivå</h3>{bars(tiers)}</div>
<div class="panel"><h3>Riskklass</h3>{bars(risks)}<p class="small muted">Högrisk kräver dokumenterad mänsklig granskning före skarp användning.</p></div>
</div>
<h3>Plattformsstatus</h3>
<p>Antal skills per plattform och verifieringsnivå. ”Paketerad” betyder att exporten följer plattformens format – inte att skillen är provad där.</p>
<div class="table-wrap"><table><thead><tr><th>Plattform</th>{head}</tr></thead><tbody>{prow}</tbody></table></div>
<h3>Funktionella testkörningar</h3>
<p>Senaste sparade körning per skill. Svaren bedöms av en AI-modell utifrån testfallets kriterier, inte av människa.{f" I {same_judge} av körningarna bedömde samma modell som svarade, vilket kan gynna svar i modellens egen stil. Hur det har kontrollerats står under rubriken Kontroll av bedömningen." if same_judge else ""}</p>
{f'<div class="table-wrap"><table><thead><tr><th>Skill</th><th class="num">Godkända</th><th>Andel</th><th class="num">%</th><th>Datum</th><th>Modell, villkor och bedömare</th></tr></thead><tbody>{run_rows}</tbody></table></div>' if run_rows else "<p>Inga körningar sparade ännu.</p>"}
<h3>Utvecklingsstatus</h3>
<p>{done} av {len(roadmap["items"])} planerade skills är implementerade. <a href="../roadmap/index.html">Se roadmapen</a>.</p>
<div class="progress" role="img" aria-label="{round(100 * done / max(len(roadmap['items']), 1))} procent"><span style="width:{100 * done / max(len(roadmap['items']), 1):.0f}%"></span></div>
"""


def platforms_block(tax: dict, platform_pages: set[str]) -> str:
    profiles = _profiles()
    items = []
    for pid, p in tax["platforms"].items():
        eds = [e for e in profiles if e["platform"] == pid]
        sub = E(" · ".join(dict.fromkeys(e["sv"].split(" – ")[-1] for e in eds[:2])))
        inner = f'<b>{E(loc(p))} {design.icon("arrow", 16)}</b><span>{E(p.get("vendor", ""))}{(" · " + sub) if sub else ""}</span>'
        items.append(f'<li><a class="platform" href="{E(pid)}/index.html">{inner}</a></li>' if pid in platform_pages else f'<li><div class="platform">{inner}</div></li>')
    return f'<ul class="platform-row">{"".join(items)}</ul>'


# ---------------------------------------------------------------- designsystemet

def designsystem_page(tax: dict, sample: dict | None) -> str:
    t = design.tokens()
    sw = "".join(f'<li><div class="chipc" style="background:var(--{E(k)})"></div><div class="meta"><b>--{E(k)}</b><code>{E(v[0])}</code><code>{E(v[1])} (mörkt)</code></div></li>'
                 for k, v in t["color"].items() if not k.startswith("iso-") and not k.startswith("logo-"))
    acc = "".join(f'<li class="acc-{E(n)}"><div class="chipc" style="background:var(--acc-soft);display:grid;place-items:center;color:var(--acc)">{design.icon("blocks", 26)}</div>'
                  f'<div class="meta"><b>{E(n)}</b><code>--acc {E(a["acc"][0])}</code></div></li>' for n, a in t["accents"].items())
    icons = "".join(f'<li style="text-align:center"><div class="chipc" style="display:grid;place-items:center">{design.icon(k, 24)}</div><div class="meta"><code>{E(k)}</code></div></li>' for k in design.ICONS)
    tiers = "".join(f'<span class="badge tier-{E(m["id"])}">{E(loc(m))}</span> ' for m in tax.get("maturity_tiers", []))
    risks = " ".join(risk_html(k, tax) for k in tax["risk_classes"])
    sizes = "".join(f'<p style="font-size:var(--fs-{k});margin:0 0 .4rem;{"font-family:var(--font-display)" if k in ("2xl", "3xl", "display", "xl") else ""}">{E(k)} – Öppna arbetsmetoder</p>' for k in t["size"])
    space = "".join(f'<li style="display:flex;gap:1rem;align-items:center"><code style="width:3rem">s-{k}</code><span style="display:inline-block;height:12px;width:var(--s-{k});background:var(--petrol);border-radius:2px"></span><small>{E(v)}</small></li>' for k, v in t["space"].items())
    sample_card = card(sample, tax, "../") if sample else ""
    logos = "".join(f'<li><div class="chipc" style="height:110px;display:grid;place-items:center;background:{"#0e1512" if "dark" in v or v == "app-icon" else "#fffdf8"}"><img src="../assets/brand/{v}.svg" alt="{v}" style="max-height:72px;max-width:85%"></div><div class="meta"><code>assets/brand/{v}.svg</code></div></li>'
                    for v in ("wordmark", "wordmark-dark", "mark", "mark-dark", "app-icon", "favicon"))
    return page_head("Designsystem", "Skillverkets visuella identitet som återanvändbara komponenter. Allt på den här sidan genereras från samma tokens och komponentfunktioner som resten av webbplatsen.", "Identitet") + f"""
<h2>Logotyp</h2><p>Ett S byggt av tre byggstenar – återanvändbara delar som fogas samman. Medvetet fritt från kronor, vapen och annan myndighetssymbolik.</p>
<ul class="swatches">{logos}</ul>
<h2>Färger</h2><p>Varje färg har ett värde för ljust och ett för mörkt läge. Källa: <code>website/design/tokens.yaml</code>. Alla textpar klarar WCAG 2.2 AA (testas automatiskt).</p>
<ul class="swatches">{sw}</ul>
<h3>Accentfärger för kategorier och verktygslådor</h3><p>Nya kategorier får en accent automatiskt utifrån sitt id, om ingen anges i registret.</p><ul class="swatches">{acc}</ul>
<h2>Typografi</h2><div class="specimen"><p class="eyebrow">Rubriker: Fraunces · Brödtext: Inter · Kod: systemets monospace</p>{sizes}<p class="lead">Ingress – längre svenska formuleringar ska få plats utan att bryta layouten.</p><p>Brödtext med <a href="#">länk</a> och <code>kod</code>.</p></div>
<h2>Avstånd och hörn</h2><div class="specimen"><ul style="list-style:none;padding:0;display:grid;gap:.4rem">{space}</ul></div>
<h2>Ikoner</h2><ul class="swatches">{icons}</ul>
<h2>Knappar</h2><div class="specimen btn-row"><a class="btn" href="#">Primär</a><a class="btn secondary" href="#">Sekundär</a><a class="btn ghost" href="#">Diskret</a><a class="btn sm" href="#">Liten</a></div>
<h2>Status: mognad och risk</h2><div class="specimen"><p>{tiers}</p><p style="display:flex;gap:1rem;flex-wrap:wrap">{risks}</p></div>
<h2>Kort</h2><ul class="grid"><li>{sample_card}</li><li>{cover_card({"id": "exempel-kategori"}, "#", "Ny kategori", "Omslag, ikon och färg genereras automatiskt.", "0 skills")}</li><li>{cover_card({"id": "exempel-lada"}, "#", "Ny verktygslåda", "Motiv och block räknas fram ur lådans skills.", "Verktygslåda", "kit")}</li></ul>
<h2>Sökfält och filter</h2><div class="specimen"><form class="searchbar" role="search">{design.icon("search", 20)}<label class="visually-hidden" for="ds-q">Sök</label><input id="ds-q" type="search" placeholder="Sök …"><button class="btn sm" type="button">Sök</button></form>
<div class="chips" style="margin-top:1rem"><button class="chip" type="button">Data och statistik {design.icon("close", 14)}</button><button class="chip" type="button">Risk: låg {design.icon("close", 14)}</button></div></div>
<h2>Informationsrutor</h2>
<div class="callout info">{design.icon("info")}<div><p>Information.</p></div></div>
<div class="callout warn">{design.icon("alert")}<div><p>Varning.</p></div></div>
<div class="callout danger">{design.icon("alert")}<div><p>Risk.</p></div></div>
<h2>Flikar och kod</h2>
<div class="tabs"><div role="tablist" aria-label="Exempel"><button role="tab" id="dt-a" aria-controls="dp-a" aria-selected="true" tabindex="0">Första</button><button role="tab" id="dt-b" aria-controls="dp-b" aria-selected="false" tabindex="-1">Andra</button></div>
<div role="tabpanel" id="dp-a" aria-labelledby="dt-a"><pre><code>/plugin marketplace add {E(core.project()["github_repo"])}</code></pre></div><div role="tabpanel" id="dp-b" aria-labelledby="dt-b" hidden><p>Andra panelen.</p></div></div>
<h2>Progressiv visning</h2><details class="more"><summary>Tekniska detaljer <span class="hint">visas vid behov</span></summary><div class="inner"><p>Innehåll.</p></div></details>
<h2>Tabell</h2><div class="table-wrap"><table><thead><tr><th>Kolumn</th><th class="num">Värde</th></tr></thead><tbody><tr><th scope="row">Rad</th><td class="num">12</td></tr></tbody></table></div>
<h2>Datavisualisering</h2><div class="panel">{bars([("Exempel", 12), ("Testad", 3), ("Granskad", 0)])}<p class="small muted">Staplar har alltid värdet som text. En serie, en färg; ingen färg är ensam bärare av information.</p></div>
<h2>Tillstånd</h2><ul class="grid"><li><div class="skeleton"></div></li><li><div class="empty">{design.icon("search", 40)}<h3>Tomt läge</h3><p>Inga träffar.</p></div></li><li><div class="state-error" role="note">Felmeddelande som förklarar vad som hände och vad man kan göra.</div></li></ul>
<h2>Brytpunkter</h2><div class="table-wrap"><table><tbody>{"".join(f"<tr><th scope=row>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in t["breakpoints"].items())}</tbody></table></div>
<h2>Illustration</h2><div class="panel" style="max-width:640px">{design.hero_svg()}</div>"""


# ---------------------------------------------------------------- bygget

# Filer under /assets/ cachas länge av webbläsare och CDN. Adressen får därför en version som räknas
# fram ur innehållet, så att en ändrad fil alltid hämtas på nytt.
VERSIONED_ASSETS = ("tokens.css", "style.css", "theme.js", "site.js", "icons.svg")
_VERSIONS: dict[str, str] = {}


def asset(up: str, name: str) -> str:
    """Relativ adress till en fil i assets/, med innehållsversion om filen versioneras."""
    v = _VERSIONS.get(name)
    return f"{up}assets/{name}" + (f"?v={v}" if v else "")


def write_assets(site: Path):
    """Kopierar statiska tillgångar och skriver genererade (tokens, ikoner, logotyper, manifest)."""
    assets = site / "assets"
    shutil.copytree(SITE_ASSETS, assets, ignore=shutil.ignore_patterns("*.md", ".DS_Store"))
    (assets / "tokens.css").write_text(design.tokens_css(), encoding="utf-8")
    (assets / "icons.svg").write_text(design.sprite(), encoding="utf-8")
    brand = assets / "brand"
    brand.mkdir(exist_ok=True)
    for v in ("mark", "mark-dark", "favicon", "app-icon", "wordmark", "wordmark-dark"):
        (brand / f"{v}.svg").write_text(design.logo_file(v), encoding="utf-8")
    (brand / "social-card.svg").write_text(design.social_card("Bättre AI. För hela offentlig sektor.", "Öppna arbetsmetoder för AI-assistenter"), encoding="utf-8")
    (brand / "hero.svg").write_text(design.hero_svg(standalone=True), encoding="utf-8")
    (assets / "favicon.svg").write_text(design.logo_file("favicon"), encoding="utf-8")
    (assets / "logo.svg").write_text(design.logo_file("mark"), encoding="utf-8")   # bakåtkompatibel adress
    (assets / "site.webmanifest").write_text(json.dumps({
        "name": "Skillverket", "short_name": "Skillverket", "start_url": "/", "display": "standalone",
        "background_color": "#f6f3ec", "theme_color": "#173f31",
        "icons": [{"src": "/assets/brand/app-icon.svg", "sizes": "any", "type": "image/svg+xml"}]}, ensure_ascii=False, indent=1), encoding="utf-8")


GENERATED_MARKER = re.compile(r"^<!--\s*generated:([a-z-]+)\s*-->\s*$", re.M)


def text_page(text: str, blocks: dict) -> tuple[str, str]:
    """Markdown-sida med valfria genererade block (``<!-- generated:namn -->``). Första rubriken blir sidhuvud."""
    lines = text.splitlines()
    title = lines[0].lstrip("# ").strip()
    rest = "\n".join(lines[1:]).strip("\n")
    lead = ""
    m = re.match(r"^([^#|\-\n<][^\n]*(?:\n[^#|\-\n<][^\n]+)*)\n*", rest)
    if m:
        lead, rest = " ".join(m.group(1).split("\n")), rest[m.end():]
    parts = GENERATED_MARKER.split(rest)
    body = []
    for i, part in enumerate(parts):
        body.append(blocks.get(part, "") if i % 2 else md(part, 0))
    lead_html = md(lead)[3:-4] if lead else ""
    return title, page_head(title, lead_html) + f'<div class="doc">{"".join(body)}</div>'


def build_site(records: list[dict], out: Path):
    from . import demosite, platforms
    global _SHOW_DEMO

    _SHOW_DEMO = bool(demosite.visible())
    site = out / "site"
    if site.exists():
        shutil.rmtree(site)
    site.mkdir(parents=True)
    write_assets(site)
    _VERSIONS.clear()
    for name in VERSIONED_ASSETS:
        _VERSIONS[name] = core.sha256_file(site / "assets" / name)[:10]
    tax = core.taxonomy()
    reg = json.loads((out / "registry" / "collections.json").read_text(encoding="utf-8"))
    cols = reg["collections"]
    roadmap = json.loads((out / "registry" / "roadmap.json").read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in records}
    public = [r for r in records if not r["internal"]]
    srcs = core.sources()
    pages: list[str] = []

    def write(rel, title, body, current="", desc="", full=False, lang=LANG, alt=None, head="", robots=None, og_type="website", sitemap=True):
        depth = rel.count("/")
        p = site / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(page(title, body, depth, current, desc, rel, full, lang, alt, head, robots, og_type), encoding="utf-8")
        if sitemap:
            pages.append(rel)

    m365_path = out / "registry" / "m365-packages.json"
    m365_index = json.loads(m365_path.read_text(encoding="utf-8"))["packages"] if m365_path.exists() else []
    demos = [d for d in load_gallery() if d["skill"] in by_id]
    platform_pages = {p.stem for p in (SITE_PAGES / "plattformar").glob("*.md") if p.stem != "index"}

    write("index.html", "Bättre AI för offentlig sektor", home(records, tax, cols, roadmap, demos, platform_pages), "index.html", full=True)
    write("katalog/index.html", "Katalog", catalog_page(records, tax), "katalog/index.html",
          f"Sök bland {len(public)} öppna skills för offentlig sektor.")
    (site / "katalog" / "sokindex.json").write_text(json.dumps(search_index(public, tax), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for c in tax["categories"]:
        if not c.get("internal"):
            write(f"katalog/{c['id']}/index.html", loc(c), category_page(c, public, tax), "katalog/index.html", loc_field(c, "description"))
    write("verktygslador/index.html", "Verktygslådor", collections_page(cols, by_id, tax), "verktygslador/index.html")
    for c in cols:
        write(f"verktygslador/{c['id']}/index.html", loc(c), collection_page(c, by_id, tax, m365_index), "verktygslador/index.html", loc_field(c, "description"))
    from . import methodsite
    methodsite.build(write, records)   # Metodbiblioteket, svenska och engelska (ADR-0009)
    from . import insights
    insights.build(write, site, {r["id"] for r in records})   # Insikter / Insights, svenska och engelska (ADR-0010)
    demosite.build(write)   # Demo / Demos: fallstudier med länk till separat driftsatta demonstrationer
    write("roadmap/index.html", "Roadmap", roadmap_page(roadmap, tax, records), "roadmap/index.html")
    if GALLERY_DIR.exists():
        shutil.copytree(GALLERY_DIR, site / "galleri", ignore=shutil.ignore_patterns("logg.txt"))
    write("galleri/index.html", "Galleri", gallery_page(demos), "galleri/index.html",
          "Verkliga exempel på presentationer, kartor, infografik och diagram från Skillverkets skills.")
    write("administrator/index.html", "För IT-administratörer", admin_page(records, m365_index, tax), "administrator/index.html")
    write("designsystem/index.html", "Designsystem", designsystem_page(tax, public[0] if public else None), "", "Skillverkets visuella identitet och komponenter.")
    skill_dirs = {s.id: s.path for s in core.discover_skills()}
    for r in records:
        sd = [d for d in demos if d["skill"] == r["id"] and d["status"] == "ok"]
        write(f"skills/{r['id']}/index.html", loc(r["name"]),
              skill_page(r, tax, by_id, platforms.install_html(r), srcs, skill_dirs.get(r["id"]), m365_index, sd, cols), "katalog/index.html", loc(r["summary"]))
    # Textsidor från website/pages/*.md, med genererade block där sidan ber om dem
    blocks = {"quality": quality_dashboard(records, tax, roadmap), "platforms": platforms_block(tax, platform_pages)}
    for p in sorted(SITE_PAGES.rglob("*.md")):
        rel = p.relative_to(SITE_PAGES).with_suffix("")
        title, body = text_page(p.read_text(encoding="utf-8"), blocks)
        target = f"{rel.as_posix()}/index.html" if rel.name != "index" else f"{rel.parent.as_posix()}/index.html"
        target = target.lstrip("./")
        section = target.split("/")[0] + "/index.html"
        write(target, title, body, section)
    # Kopiera register och paket så att webbplatsen kan hostas fristående
    shutil.copytree(out / "registry", site / "registry")
    shutil.copytree(out / "skills", site / "skills", dirs_exist_ok=True)
    if (out / "packages").exists():
        shutil.copytree(out / "packages", site / "packages")
    if (out / "SHA256SUMS").exists():  # kontrollsummor för alla nedladdningsbara paket
        shutil.copyfile(out / "SHA256SUMS", site / "SHA256SUMS")
    reg_files = sorted(p.relative_to(out / "registry").as_posix() for p in (out / "registry").rglob("*.json"))
    write("api/index.html", "Register (JSON)", api_page(reg_files))
    # 404-sida för Cloudflare (not_found_handling = 404-page). Serveras på alla djup, så länkarna görs rotrelativa.
    nf = page("Sidan finns inte", page_head("Sidan finns inte", "Sidan du sökte finns inte, eller har flyttats.")
              + f'<div class="btn-row"><a class="btn" href="katalog/index.html">{design.icon("search", 18)} Sök i katalogen</a><a class="btn secondary" href="index.html">Till startsidan</a></div>',
              0, "", "", "404.html")
    nf = re.sub(r'(href|src|data-assets)="(?!https?:|/|#|mailto:)', r'\1="/', nf).replace('<link rel="canonical" href="https://skillverket.se/404.html">\n', "")
    (site / "404.html").write_text(nf.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1), encoding="utf-8")
    # Förhandsversion: indexeras inte. `deploy-prepare --env production` skriver robots.txt för publik lansering.
    (site / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    locs = "".join(f"<url><loc>{E(BASE_URL + '/' + (r[:-len('index.html')] if r.endswith('index.html') else r))}</loc></url>\n" for r in sorted(set(pages)))
    (site / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + locs + "</urlset>\n", encoding="utf-8")
    shown = site.relative_to(core.ROOT) if site.is_relative_to(core.ROOT) else site
    print(f"Webbplats: {len(records)} skillsidor i {shown}")

# SPDX-License-Identifier: Apache-2.0
"""Demo / Demos – demonstrationer av hur strukturerad verksamhetskunskap blir digitala tjänster.

Källan är website/demos.yaml. Varje demonstration har två delar:
  en fallstudie här på Skillverket – en artikel i insights/articles/ med section: demo – och
  en fungerande miljö som är ett eget projekt med egen kod, eget underlag och egen driftsättning.
Skillverket länkar till miljön men innehåller ingen kod, inget underlag och inga byggfiler från den.

En demonstration visas bara när dess fallstudie finns i bygget, så ett utkast syns på dev men inte i
produktion. Finns ingen demonstration i bygget visas inte heller Demo i menyn.

Sökvägar: sv demo/index.html · demo/<slug>/   en en/demos/index.html · en/demos/<slug>/
"""
from __future__ import annotations

import html

import yaml

from . import core, design, insights

E = html.escape
FILE = core.ROOT / "website" / "demos.yaml"
LANGS = ("sv", "en")
ROOTS = insights.SECTION_ROOTS["demo"]

UI = {
    "sv": {
        "name": "Demo",
        "lead": "Demonstrationer av hur strukturerad, förvaltningsbar verksamhetskunskap kan bli praktiska digitala tjänster – för både människor och AI-system.",
        "how": "Varje demonstration har två delar: en fallstudie här som berättar hur projektet växte fram och vilka erfarenheter det har gett, och en fungerande miljö som drivs separat.",
        "status_note": "Demonstrationerna är experimentella. De är inte officiella myndighetstjänster, och innehållet är inte rådgivning.",
        "read": "Läs fallstudien", "open": "Öppna demonstrationen", "new_tab": "(öppnas på en egen webbplats)", "draft": "Utkast",
        "none": "Inga demonstrationer är publicerade ännu.", "home": "index.html", "start": "Start",
    },
    "en": {
        "name": "Demos",
        "lead": "Demonstrations of how structured, maintainable organisational knowledge can become practical digital services – for people and AI systems alike.",
        "how": "Each demonstration has two parts: a case study here that tells how the project grew and what experience it has given, and a working environment that runs separately.",
        "status_note": "The demonstrations are experimental. They are not official government services, and the content is not advice.",
        "read": "Read the case study", "open": "Open the demonstration", "new_tab": "(opens on a separate website)", "draft": "Draft",
        "none": "No demonstrations have been published yet.", "home": "en/index.html", "start": "Home",
    },
}


def L(obj, lang: str) -> str:
    return insights.L(obj, lang)


def demos() -> list[dict]:
    if not FILE.exists():
        return []
    return (yaml.safe_load(FILE.read_text(encoding="utf-8")) or {}).get("demos") or []


def visible(arts: list[dict] | None = None) -> list[tuple[dict, dict]]:
    """(demonstration, fallstudie) för demonstrationer vars fallstudie finns i bygget."""
    by_id = {a["id"]: a for a in (insights.articles() if arts is None else arts)}
    return [(d, by_id[d["article"]]) for d in demos() if d.get("article") in by_id]


def index_path(lang: str) -> str:
    return f"{ROOTS[lang]}/index.html"


def card(d: dict, a: dict, lang: str, up: str) -> str:
    u = UI[lang]
    draft = f'<span class="badge tier-planerad">{E(u["draft"])}</span> ' if a.get("status") != "published" else ""
    img = ""
    if d.get("image") and d["image"] in (a.get("images") or {}):
        im = a["images"][d["image"]]
        img = (f'<img class="demo-shot" src="{up}{E(insights.image_url(a, d["image"]))}" alt="" width="{int(im["width"])}" height="{int(im["height"])}" '
               f'loading="lazy" decoding="async">')
    t = a["text"].get(lang) or {}
    return (f'<article class="demo-card">{img}<div class="demo-body"><p class="eyebrow">{draft}{E(L(d.get("status"), lang))}</p>'
            f'<h2><a href="{up}{insights.art_path(a, lang)}">{E(L(d.get("title"), lang) or t.get("title", ""))}</a></h2>'
            f'<p>{E(L(d.get("summary"), lang))}</p>'
            f'<p class="demo-actions"><a class="btn" href="{up}{insights.art_path(a, lang)}">{E(u["read"])}</a> '
            f'<a class="btn ghost" href="{E(d["url"])}" rel="noopener">{E(u["open"])} {design.icon("external", 16)}<span class="visually-hidden"> {E(u["new_tab"])}</span></a></p>'
            "</div></article>")


def index_page(lang: str, items: list[tuple[dict, dict]]) -> str:
    u = UI[lang]
    up = "../" * index_path(lang).count("/")
    cards = "".join(card(d, a, lang, up) for d, a in items if lang in a["text"]) or f'<p>{E(u["none"])}</p>'
    return (f'<header class="page-head"><p class="eyebrow">Skillverket</p><h1>{E(u["name"])}</h1><p class="lead">{E(u["lead"])}</p>'
            f'<p class="demo-how">{E(u["how"])}</p></header>'
            f'<div class="callout" role="note">{design.icon("info", 20)}<div><p>{E(u["status_note"])}</p></div></div>'
            f'<div class="demo-list">{cards}</div>')


def build(write) -> None:
    items = visible()
    if not items:
        return
    alt = {l: index_path(l) for l in LANGS}
    for lang in LANGS:
        write(index_path(lang), UI[lang]["name"], index_page(lang, items), index_path(lang), UI[lang]["lead"], lang=lang, alt=alt)


def validate(rep) -> None:
    w = "website/demos.yaml"
    arts = {a["id"]: a for a in insights.articles(include_drafts=True)}
    for d in demos():
        did = d.get("id") or "?"
        for f in ("id", "article", "title", "summary", "url", "status"):
            if not d.get(f):
                rep.err(w, f"demonstrationen {did}: {f} saknas")
        for f in ("title", "summary", "status"):
            v = d.get(f)
            if v and not (isinstance(v, dict) and v.get("sv") and v.get("en")):
                rep.err(w, f"demonstrationen {did}: {f} behövs på svenska och engelska")
        a = arts.get(d.get("article"))
        if not a:
            rep.err(w, f"demonstrationen {did}: artikeln {d.get('article')} finns inte")
            continue
        if a.get("section") != "demo":
            rep.err(w, f"demonstrationen {did}: artikeln {a['id']} behöver section: demo")
        if d.get("image") and d["image"] not in (a.get("images") or {}):
            rep.err(w, f"demonstrationen {did}: bilden {d['image']} finns inte under images i artikelns meta.yaml")
        if not str(d.get("url", "")).startswith("https://"):
            rep.err(w, f"demonstrationen {did}: url ska börja med https://")

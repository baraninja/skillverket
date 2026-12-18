# SPDX-License-Identifier: Apache-2.0
"""Fallstudier & demo / Case Studies & Demos – hur strukturerad verksamhetskunskap blir digitala tjänster.

Källan är website/demos.yaml. Varje post har en fallstudie här på Skillverket – en artikel i
insights/articles/ med section: demo – som visar tjänsterna med skärmbilder och figurer. En post kan
också ha en url till en fungerande miljö som drivs separat, som ett eget projekt med egen kod, eget
underlag och egen driftsättning. Utan url visas ingen länk ut. Skillverket innehåller ingen kod, inget
underlag och inga byggfiler från sådana projekt.

En post visas bara när dess fallstudie finns i bygget, så ett utkast syns på dev men inte i
produktion. Finns ingen post i bygget visas inte heller sektionen i menyn.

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
        "name": "Fallstudier & demo",
        "lead": "Fallstudier av hur strukturerad, förvaltningsbar verksamhetskunskap kan bli praktiska digitala tjänster – för både människor och AI-system.",
        "how": "Fallstudierna berättar hur projekten växte fram, visar tjänsterna med skärmbilder och figurer och redovisar vad som skulle krävas innan de kan användas i praktiken. Interaktiva demonstrationer läggs till när de kan drivas ansvarsfullt.",
        "status_note": "Projekten är experimentella. De är inte officiella myndighetstjänster, och innehållet är inte rådgivning.",
        "read": "Läs fallstudien", "open": "Öppna demonstrationen", "new_tab": "(öppnas på en egen webbplats)", "draft": "Utkast",
        "none": "Inga fallstudier är publicerade ännu.", "home": "index.html", "start": "Start",
    },
    "en": {
        "name": "Case Studies & Demos",
        "lead": "Case studies of how structured, maintainable organisational knowledge can become practical digital services – for people and AI systems alike.",
        "how": "The case studies tell how the projects grew, show the services with screenshots and figures, and set out what would be needed before they could be deployed in practice. Interactive demonstrations are added when they can be run responsibly.",
        "status_note": "The projects are experimental. They are not official government services, and the content is not advice.",
        "read": "Read the case study", "open": "Open the demonstration", "new_tab": "(opens on a separate website)", "draft": "Draft",
        "none": "No case studies have been published yet.", "home": "en/index.html", "start": "Home",
    },
}


def L(obj, lang: str) -> str:
    return insights.L(obj, lang)


def demos() -> list[dict]:
    if not FILE.exists():
        return []
    return (yaml.safe_load(FILE.read_text(encoding="utf-8")) or {}).get("demos") or []


def visible(arts: list[dict] | None = None) -> list[tuple[dict, dict]]:
    """(post, fallstudie) för poster vars fallstudie finns i bygget."""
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
    out = ""
    if d.get("url"):
        out = (f' <a class="btn ghost" href="{E(d["url"])}" rel="noopener">{E(u["open"])} {design.icon("external", 16)}'
               f'<span class="visually-hidden"> {E(u["new_tab"])}</span></a>')
    return (f'<article class="demo-card">{img}<div class="demo-body"><p class="eyebrow">{draft}{E(L(d.get("status"), lang))}</p>'
            f'<h2><a href="{up}{insights.art_path(a, lang)}">{E(L(d.get("title"), lang) or t.get("title", ""))}</a></h2>'
            f'<p>{E(L(d.get("summary"), lang))}</p>'
            f'<p class="demo-actions"><a class="btn" href="{up}{insights.art_path(a, lang)}">{E(u["read"])}</a>{out}</p>'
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
        for f in ("id", "article", "title", "summary", "status"):
            if not d.get(f):
                rep.err(w, f"posten {did}: {f} saknas")
        for f in ("title", "summary", "status"):
            v = d.get(f)
            if v and not (isinstance(v, dict) and v.get("sv") and v.get("en")):
                rep.err(w, f"posten {did}: {f} behövs på svenska och engelska")
        a = arts.get(d.get("article"))
        if not a:
            rep.err(w, f"posten {did}: artikeln {d.get('article')} finns inte")
            continue
        if a.get("section") != "demo":
            rep.err(w, f"posten {did}: artikeln {a['id']} behöver section: demo")
        if d.get("image") and d["image"] not in (a.get("images") or {}):
            rep.err(w, f"posten {did}: bilden {d['image']} finns inte under images i artikelns meta.yaml")
        if d.get("url") and not str(d["url"]).startswith("https://"):
            rep.err(w, f"posten {did}: url ska börja med https://")

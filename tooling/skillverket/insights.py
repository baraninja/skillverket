# SPDX-License-Identifier: Apache-2.0
"""Skillverket Insikter / Insights – redaktionella artiklar på svenska och engelska (ADR-0010).

Källan är insights/:
  insights/taxonomy.yaml              artikeltyper, ämnen och källtyper (etiketter på båda språken)
  insights/authors.yaml               författare (namn, presentation, länkar, porträtt)
  insights/authors/<id>.(jpg|png|webp) porträtt (valfritt)
  insights/series.yaml                serier med planerade delar
  insights/articles/<id>/meta.yaml    gemensam metadata: status, datum, författare, serie, källor, ändringslogg
  insights/articles/<id>/sv.md        svensk text (front matter: title, slug, summary, valfri teaser för startsidan) – och en.md för engelska

Markdown är Skillverkets lilla dialekt (website.md) med några tillägg:
  [@kall-id]                 källhänvisning, numreras efter första förekomst och länkar till källistan
  > [!resultat] / [!tolkning] / [!hypotes] / [!notera]   markerad ruta – skiljer belagda resultat från tolkningar
  {{figur:id}}               självgenererande illustration (insights_figures.py), bildtext på raden efter
  {{bild:id}}                skärmbild eller foto ur artikelns img/, med alt-text och mått under images i meta.yaml
  [text](insikt:id) · [text](skill:id) · [text](metod:id) · [text](testresultat:fil.md)   interna länkar

section: demo i meta.yaml lägger artikeln under sektionen Fallstudier & demo (demo/<slug>/, en/demos/<slug>/) i stället för
under Insikter; den listas ändå bland artiklarna. Demonstrationerna beskrivs i website/demos.yaml (demosite.py).

Utkast (status: draft) byggs bara när SKILLVERKET_DRAFTS=1 (dev.skillverket.se och lokal förhandsvisning).
De märks som utkast, får noindex och kommer inte med i RSS eller sitemap.

Sökvägar:
  sv  insikter/index.html · insikter/<slug>/ · insikter/amnen/<ämne>/ · insikter/forfattare/<id>/ · insikter/rss.xml
  en  en/insights/index.html · en/insights/<slug>/ · en/insights/topics/<topic>/ · en/insights/authors/<id>/ · en/insights/rss.xml
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import shutil
from pathlib import Path

from . import core, design

E = html.escape
DIR = core.ROOT / "insights"
LANGS = ("sv", "en")
ROOTS = {"sv": "insikter", "en": "en/insights"}
# Artiklar med section: demo är fallstudier och ligger under sektionen Fallstudier & demo
# (demosite.py), men listas också bland Insikter.
SECTION_ROOTS = {"demo": {"sv": "demo", "en": "en/demos"}}
SECTION_NAME = {"demo": {"sv": "Fallstudier & demo", "en": "Case Studies & Demos"}}
TOPIC_DIR = {"sv": "amnen", "en": "topics"}
AUTHOR_DIR = {"sv": "forfattare", "en": "authors"}
WPM = 200  # ord per minut för lästid

UI = {
    "sv": {
        "name": "Insikter", "lead": "Experiment, forskningsöversikter och analyser om hur AI kan användas bättre, säkrare och mer resurseffektivt – med särskild blick för offentlig sektor.",
        "three": [("Katalogen", "visar vad man kan göra.", "katalog/index.html"), ("Tester och experiment", "undersöker vad som fungerar.", "kvalitet/index.html"),
                  ("Insikter", "diskuterar varför det fungerar och vad det betyder.", "")],
        "principle": "Skillverket vill bidra till bättre AI-användning – inte till mer AI-användning för dess egen skull.",
        "all": "Alla artiklar", "series": "Serie", "part": "Del {n} av {m}", "upcoming": "Kommande", "read_min": "{n} min läsning",
        "published": "Publicerad", "updated": "Uppdaterad", "by": "Av", "topics": "Ämnen", "sources": "Källor", "history": "Versionshistorik",
        "history_git": "Hela ändringshistoriken på GitHub", "related": "Relaterade artiklar", "toc": "Innehåll", "about_author": "Om författaren",
        "ai_note": "Om AI-medverkan", "independent_author": "Skillverket är ett oberoende projekt. Artiklarna uttrycker författarens egna analyser och representerar inte någon arbetsgivares eller organisations ställningstaganden.",
        "independent": "Skillverket är ett oberoende projekt. Artikeln uttrycker författarens egna analyser och representerar inte någon arbetsgivares eller organisations ställningstaganden.",
        "draft": "Utkast – inte publicerat. Texten kan ändras och är inte faktagranskad i sin helhet.", "authors": "Författare", "articles_by": "Artiklar",
        "no_articles": "Inga publicerade artiklar ännu.", "type": "Artikeltyp", "en_version": "Read in English", "sv_version": "Läs på svenska",
        "rss": "Prenumerera (RSS)", "start": "Start", "home": "index.html", "github": "GitHub", "linkedin": "LinkedIn",
        "callout": {"resultat": "Belagt resultat", "tolkning": "Tolkning", "hypotes": "Hypotes", "notera": "Att notera"},
        "kinds_title": "Källtyp", "series_lead": "Artiklarna kan läsas var för sig men bygger tillsammans ett resonemang.",
    },
    "en": {
        "name": "Insights", "lead": "Experiments, research reviews and analysis on how AI can be used better, more safely and more efficiently – with a particular eye on the public sector.",
        "three": [("The catalogue", "shows what you can do.", "katalog/index.html"), ("Tests and experiments", "examine what works.", "kvalitet/index.html"),
                  ("Insights", "discusses why it works and what it means.", "")],
        "principle": "Skillverket aims to contribute to better use of AI – not to more use of AI for its own sake.",
        "all": "All articles", "series": "Series", "part": "Part {n} of {m}", "upcoming": "Upcoming", "read_min": "{n} min read",
        "published": "Published", "updated": "Updated", "by": "By", "topics": "Topics", "sources": "Sources", "history": "Version history",
        "history_git": "Full change history on GitHub", "related": "Related articles", "toc": "Contents", "about_author": "About the author",
        "ai_note": "About AI involvement", "independent_author": "Skillverket is an independent project. The articles express the author's own analysis and do not represent the position of any employer or organisation.",
        "independent": "Skillverket is an independent project. The article expresses the author's own analysis and does not represent the position of any employer or organisation.",
        "draft": "Draft – not published. The text may change and has not been fully fact-checked.", "authors": "Authors", "articles_by": "Articles",
        "no_articles": "No published articles yet.", "type": "Article type", "en_version": "Read in English", "sv_version": "Läs på svenska",
        "rss": "Subscribe (RSS)", "start": "Home", "home": "en/index.html", "github": "GitHub", "linkedin": "LinkedIn",
        "callout": {"resultat": "Verified result", "tolkning": "Interpretation", "hypotes": "Hypothesis", "notera": "Note"},
        "kinds_title": "Source type", "series_lead": "Each article stands on its own, but together they build one line of argument.",
    },
}
CALLOUT_ICON = {"resultat": "check", "tolkning": "lens", "hypotes": "spark", "notera": "info"}


# ---------------------------------------------------------------- inläsning

def drafts_enabled() -> bool:
    return os.environ.get("SKILLVERKET_DRAFTS") == "1"


def _yaml(p: Path) -> dict:
    return core.load_yaml(p) or {} if p.exists() else {}


def taxonomy() -> dict:
    return _yaml(DIR / "taxonomy.yaml")


def authors() -> dict:
    return _yaml(DIR / "authors.yaml")


def series() -> dict:
    return _yaml(DIR / "series.yaml")


FRONT = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.S)


def parse_text(text: str) -> tuple[dict, str]:
    m = FRONT.match(text)
    if not m:
        return {}, text
    return core.load_yaml_text(m.group(1)) or {}, m.group(2).strip("\n")


def articles(include_drafts: bool | None = None) -> list[dict]:
    """Alla artiklar, nyast först. Varje artikel: meta.yaml + per språk {title, slug, summary, body}."""
    inc = drafts_enabled() if include_drafts is None else include_drafts
    out = []
    root = DIR / "articles"
    if not root.exists():
        return out
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        meta = _yaml(d / "meta.yaml")
        meta.setdefault("id", d.name)
        meta["_dir"] = d
        meta["text"] = {}
        for lang in LANGS:
            f = d / f"{lang}.md"
            if f.exists():
                fm, body = parse_text(f.read_text(encoding="utf-8"))
                meta["text"][lang] = {**fm, "body": body}
        if meta.get("status") != "published" and not inc:
            continue
        out.append(meta)
    # Nyast först; samma dag visas en serie i ordning (del 1 före del 2).
    out.sort(key=lambda a: (str(a.get("published") or ""), -int((a.get("series") or {}).get("part") or 0), a["id"]), reverse=True)
    return out


# Förstapersonsplural som inte passar en artikel med en enda namngiven författare.
WE = {"sv": re.compile(r"\b(vi|våra|vår|vårt|oss)\b", re.I), "en": re.compile(r"\b([Ww]e|[Oo]urs?|us)\b")}  # "US" räknas inte

# Svenska ord som inte hör hemma i en språkneutral källhänvisning.
SWEDISH_IN_CITATION = re.compile(r"\bm\.fl\.|\bläst\b|\buppdaterad\b|\bsidan\b|\bsidorna\b|\bavsnitt\b|\bFörordning\b|\bDokumentation\b|\boch\b|\bKod:|\bbilaga\b"
                                 r"|\b(januari|februari|mars|maj|juni|juli|augusti|oktober)\b", re.I)


def L(obj, lang: str) -> str:
    if isinstance(obj, dict):
        return obj.get(lang) or obj.get("sv") or obj.get("en") or ""
    return obj or ""


def art_root(a: dict, lang: str) -> str:
    return SECTION_ROOTS.get(a.get("section") or "", ROOTS)[lang]


def art_path(a: dict, lang: str) -> str:
    return f'{art_root(a, lang)}/{a["text"][lang]["slug"]}/index.html'


def section_home(a: dict, lang: str) -> tuple[str, str]:
    """(sökväg, namn) för den sektion artikeln hör till: Insikter eller t.ex. Fallstudier & demo."""
    sec = a.get("section")
    if sec in SECTION_ROOTS:
        return f"{SECTION_ROOTS[sec][lang]}/index.html", SECTION_NAME[sec][lang]
    return f"{ROOTS[lang]}/index.html", UI[lang]["name"]


def image_url(a: dict, iid: str) -> str:
    """Sökväg (från webbplatsens rot) till en bild som hör till artikeln (images i meta.yaml)."""
    return f'assets/insights/{a["id"]}/{a["images"][iid]["file"]}'


def words(text: str) -> int:
    return len(re.findall(r"\w+", re.sub(r"\{\{[^}]*\}\}|\[@[^\]]+\]", " ", text)))


def reading_minutes(text: str) -> int:
    return max(1, round(words(text) / WPM))


def fmt_date(d, lang: str) -> str:
    if not d:
        return ""
    d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
    if lang == "sv":
        months = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti", "september", "oktober", "november", "december"]
        return f"{d.day} {months[d.month - 1]} {d.year}"
    return d.strftime("%-d %B %Y")


# ---------------------------------------------------------------- rendering av brödtext

INTERNAL = re.compile(r'href="(insikt|skill|metod|testresultat):([^"#]+)(#[^"]*)?"')
CITE = re.compile(r"\[@([a-z0-9][a-z0-9-]*)\]")


_BUILT_SKILLS: set[str] | None = None   # skills som får en sida i bygget; None = alla skills i repot (validering)


def resolve_link(kind: str, target: str, lang: str, up: str, arts_by_id: dict) -> str | None:
    from . import methodsite
    if kind == "insikt":
        a = arts_by_id.get(target)
        return up + art_path(a, lang) if a and lang in a["text"] else None
    if kind == "skill":
        exists = target in _BUILT_SKILLS if _BUILT_SKILLS is not None else any((core.ROOT / "skills").glob(f"*/{target}/SKILL.md"))
        return f"{up}skills/{target}/index.html" if exists else None
    if kind == "metod":
        return up + methodsite.method_path(target, lang) if target in core.methods() else None
    if kind == "testresultat":
        p = core.ROOT / "docs" / "testresultat" / target
        return f'https://github.com/{core.project()["github_repo"]}/blob/main/docs/testresultat/{target}' if p.exists() else None
    return None


def render_body(a: dict, lang: str, up: str, arts_by_id: dict) -> tuple[str, list[tuple[str, str]], list[str]]:
    """Brödtext → (html, innehållsförteckning [(id, rubrik)], citerade käll-id i ordning)."""
    from . import insights_figures
    from .website import md
    body = a["text"][lang]["body"]
    segs: list[str] = []
    buf: list[str] = []
    lines = body.splitlines()
    i = 0

    def flush():
        if buf:
            segs.append(md("\n".join(buf), 0))
            buf.clear()
    while i < len(lines):
        line = lines[i]
        fig = re.match(r"^\{\{figur:([a-z0-9-]+)\}\}\s*$", line)
        if fig:
            flush()
            cap = ""
            if i + 1 < len(lines) and lines[i + 1].strip() and not lines[i + 1].startswith(("#", ">", "{{")):
                cap = lines[i + 1].strip()
                i += 1
            svg = insights_figures.figure(fig.group(1), lang)
            segs.append(f'<figure class="ins-fig">{svg}' + (f"<figcaption>{md(cap)[3:-4]}</figcaption>" if cap else "") + "</figure>")
            i += 1
            continue
        img = re.match(r"^\{\{bild:([a-z0-9-]+)\}\}\s*$", line)
        if img:
            flush()
            cap = ""
            if i + 1 < len(lines) and lines[i + 1].strip() and not lines[i + 1].startswith(("#", ">", "{{")):
                cap = lines[i + 1].strip()
                i += 1
            im = a["images"][img.group(1)]
            src = up + image_url(a, img.group(1))
            segs.append(f'<figure class="ins-fig ins-shot"><a href="{E(src)}"><img src="{E(src)}" alt="{E(L(im.get("alt"), lang))}" width="{int(im["width"])}" '
                        f'height="{int(im["height"])}" loading="lazy" decoding="async"></a>' + (f"<figcaption>{md(cap)[3:-4]}</figcaption>" if cap else "") + "</figure>")
            i += 1
            continue
        if line.startswith(">"):
            flush()
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i][1:].lstrip())
                i += 1
            kind = None
            m = re.match(r"^\[!(resultat|tolkning|hypotes|notera)\]\s*(.*)$", block[0])
            if m:
                kind, block[0] = m.group(1), m.group(2)
            inner = md("\n".join(block), 0)
            if kind:
                segs.append(f'<aside class="ins-callout k-{kind}" role="note"><p class="ins-callout-label">{design.icon(CALLOUT_ICON[kind], 18)}'
                            f'{E(UI[lang]["callout"][kind])}</p>{inner}</aside>')
            else:
                segs.append(f"<blockquote>{inner}</blockquote>")
            continue
        buf.append(line)
        i += 1
    flush()
    out = "\n".join(segs)
    # interna länkar
    out = INTERNAL.sub(lambda m: f'href="{E(resolve_link(m.group(1), m.group(2), lang, up, arts_by_id) or "#saknas")}{m.group(3) or ""}"', out)
    # källhänvisningar
    order: list[str] = []

    def cite(m):
        sid = m.group(1)
        if sid not in order:
            order.append(sid)
        n = order.index(sid) + 1
        return f'<sup class="cite"><a href="#kalla-{E(sid)}" id="ref-{E(sid)}-{n}" aria-label="{"Källa" if lang == "sv" else "Source"} {n}">[{n}]</a></sup>'
    out = CITE.sub(cite, out)
    # rubrik-id och innehållsförteckning
    toc: list[tuple[str, str]] = []
    used: set[str] = set()

    def head(m):
        text = re.sub(r"<[^>]+>", "", m.group(2))
        base = re.sub(r"[^a-z0-9åäö]+", "-", html.unescape(text).lower()).strip("-")[:60] or "avsnitt"
        hid, k = base, 2
        while hid in used:
            hid, k = f"{base}-{k}", k + 1
        used.add(hid)
        if m.group(1) == "2":
            toc.append((hid, html.unescape(text)))
        return f'<h{m.group(1)} id="{E(hid)}">{m.group(2)}</h{m.group(1)}>'
    out = re.sub(r"<h([23])>(.*?)</h\1>", head, out)
    return out, toc, order


# ---------------------------------------------------------------- komponenter

def avatar(author: dict, up: str, size: int = 48) -> str:
    if author.get("portrait"):
        return f'<img class="ins-avatar" src="{up}{E(author["_portrait_url"])}" width="{size}" height="{size}" alt="" loading="lazy">'
    initials = "".join(w[0] for w in author.get("name", "?").split()[:2]).upper()
    return f'<span class="ins-avatar ins-initials" style="width:{size}px;height:{size}px" aria-hidden="true">{E(initials)}</span>'


def type_label(a: dict, lang: str) -> str:
    return L((taxonomy().get("types") or {}).get(a.get("type"), {}), lang) or a.get("type", "")


def topic_label(t: str, lang: str) -> str:
    return L((taxonomy().get("topics") or {}).get(t, {}), lang) or t


def bio_html(au: dict, lang: str) -> str:
    """Författarens presentation; en tom rad i bio ger ett nytt stycke."""
    return "".join(f"<p>{E(' '.join(x.split()))}</p>" for x in L(au.get("bio"), lang).split("\n\n") if x.strip())


def author_path(aid: str, lang: str) -> str:
    return f"{ROOTS[lang]}/{AUTHOR_DIR[lang]}/{aid}/index.html"


def topic_path(t: str, lang: str) -> str:
    return f"{ROOTS[lang]}/{TOPIC_DIR[lang]}/{t}/index.html"


def article_card(a: dict, lang: str, up: str) -> str:
    t = a["text"][lang]
    au = authors()
    names = ", ".join(au.get(x, {}).get("name", x) for x in a.get("authors") or [])
    draft = f'<span class="badge tier-planerad">{"Utkast" if lang == "sv" else "Draft"}</span>' if a.get("status") != "published" else ""
    ser = ""
    if a.get("series"):
        s = series().get(a["series"]["id"], {})
        ser = f' · {E(L(s.get("title"), lang))}, {E(UI[lang]["part"].format(n=a["series"]["part"], m=len(s.get("parts") or [])).lower())}'
    return (f'<article class="card ins-card"><p class="ins-kicker">{E(type_label(a, lang))}{ser}</p>'
            f'<h3><a href="{up}{art_path(a, lang)}">{E(t["title"])}</a></h3><p>{E(t.get("summary", ""))}</p>'
            f'<div class="foot">{draft}<span class="platforms">{E(names)} · {E(fmt_date(a.get("published"), lang))} · {E(UI[lang]["read_min"].format(n=reading_minutes(t["body"])))}</span></div></article>')


def series_box(a: dict, lang: str, up: str, arts_by_id: dict) -> str:
    sid = (a.get("series") or {}).get("id")
    s = series().get(sid)
    if not s:
        return ""
    items = []
    for i, part in enumerate(s.get("parts") or [], 1):
        target = arts_by_id.get(part.get("article"))
        title = E(target["text"][lang]["title"]) if target and lang in target["text"] else E(L(part.get("title"), lang))
        if target is a:
            items.append(f'<li aria-current="true"><span class="n">{i}</span><span><strong>{title}</strong></span></li>')
        elif target and lang in target["text"]:
            items.append(f'<li><span class="n">{i}</span><a href="{up}{art_path(target, lang)}">{title}</a></li>')
        else:
            items.append(f'<li class="soon"><span class="n">{i}</span><span>{title} <small>({E(UI[lang]["upcoming"].lower())})</small></span></li>')
    return (f'<nav class="ins-series" aria-label="{E(UI[lang]["series"])}"><p class="eyebrow">{E(UI[lang]["series"])}: {E(L(s.get("title"), lang))}</p>'
            f'<p class="small">{E(L(s.get("description"), lang))}</p><ol>{"".join(items)}</ol></nav>')


def sources_html(a: dict, lang: str, order: list[str]) -> str:
    srcs = {s["id"]: s for s in a.get("sources") or []}
    kinds = taxonomy().get("source_kinds") or {}
    ids = order + [s for s in srcs if s not in order]
    lis = []
    for n, sid in enumerate(ids, 1):
        s = srcs.get(sid)
        if not s:
            continue
        url = s.get("url") or (f'https://doi.org/{s["doi"]}' if s.get("doi") else "")
        link = f' <a href="{E(url)}" rel="noopener">{E(url.replace("https://", "")[:80])}</a>' if url else ""
        kind = L(kinds.get(s.get("kind"), {}), lang) or s.get("kind", "")
        note = f' <span class="ins-src-note">{E(L(s.get("note"), lang))}</span>' if s.get("note") else ""
        lis.append(f'<li id="kalla-{E(sid)}" value="{n}">{E(L(s["citation"], lang).rstrip("."))}.{link} <span class="badge plain ins-kind k-{E(s.get("kind", ""))}">{E(kind)}</span>{note}</li>')
    return f'<section class="ins-sources" id="kallor"><h2>{E(UI[lang]["sources"])}</h2><ol>{"".join(lis)}</ol></section>' if lis else ""


def history_html(a: dict, lang: str) -> str:
    rows = "".join(f'<li><time datetime="{E(str(c["date"]))}">{E(fmt_date(c["date"], lang))}</time> – {E(L(c.get("change"), lang))}</li>'
                   for c in sorted(a.get("changelog") or [], key=lambda c: str(c["date"]), reverse=True))
    git = f'https://github.com/{core.project()["github_repo"]}/commits/main/insights/articles/{a["id"]}'
    return (f'<section class="ins-history"><h2>{E(UI[lang]["history"])}</h2><ul>{rows}</ul>'
            f'<p class="small"><a href="{E(git)}" rel="noopener">{E(UI[lang]["history_git"])}</a></p></section>')


def author_box(aid: str, lang: str, up: str) -> str:
    au = authors().get(aid)
    if not au:
        return ""
    links = "".join(f'<a href="{E(u)}" rel="noopener me">{E(UI[lang].get(k, k))}</a>' for k, u in (au.get("links") or {}).items() if u)
    return (f'<aside class="ins-author">{avatar(au, up, 64)}<div><p class="eyebrow">{E(UI[lang]["about_author"])}</p>'
            f'<h2><a href="{up}{author_path(aid, lang)}">{E(au["name"])}</a></h2><p class="small">{E(L(au.get("role"), lang))}</p>'
            f'{bio_html(au, lang)}<p class="ins-links">{links}</p></div></aside>')


def person_ld(aid: str, lang: str) -> dict:
    from .website import BASE_URL
    au = authors().get(aid, {})
    d = {"@type": "Person", "name": au.get("name", aid), "url": f"{BASE_URL}/{author_path(aid, lang)[:-len('index.html')]}",
         "jobTitle": L(au.get("role"), lang), "description": " ".join(L(au.get("bio"), lang).split()),
         "sameAs": [u for u in (au.get("links") or {}).values() if u]}
    if au.get("portrait"):
        d["image"] = f'{BASE_URL}/{au["_portrait_url"]}'
    return d


def jsonld(obj: dict) -> str:
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False).replace("</", "<\\/") + "</script>"


# ---------------------------------------------------------------- sidor

def article_page(a: dict, lang: str, arts: list[dict]) -> tuple[str, str]:
    """(brödtext, head-tillägg) för en artikel."""
    from .website import BASE_URL
    up = "../" * art_path(a, lang).count("/")
    by_id = {x["id"]: x for x in arts}
    t = a["text"][lang]
    u = UI[lang]
    body, toc, order = render_body(a, lang, up, by_id)
    au = authors()
    byline = " ".join(f'<a class="ins-byline-a" href="{up}{author_path(x, lang)}">{avatar(au.get(x, {"name": x}), up, 40)}<span>{E(au.get(x, {}).get("name", x))}</span></a>' for x in a.get("authors") or [])
    dates = f'<span>{E(u["published"])} <time datetime="{E(str(a.get("published")))}">{E(fmt_date(a.get("published"), lang))}</time></span>'
    if a.get("updated") and str(a["updated"]) != str(a.get("published")):
        dates += f'<span>{E(u["updated"])} <time datetime="{E(str(a["updated"]))}">{E(fmt_date(a["updated"], lang))}</time></span>'
    other = [x for x in LANGS if x != lang and x in a["text"]]
    switch = "".join(f'<a href="{up}{art_path(a, o)}" hreflang="{o}" lang="{o}">{E(u["en_version"] if o == "en" else u["sv_version"])}</a>' for o in other)
    draft = f'<div class="callout warn" role="status">{design.icon("alert", 20)}<div><p>{E(u["draft"])}</p></div></div>' if a.get("status") != "published" else ""
    crumbs = (f'<nav class="breadcrumb" aria-label="{"Brödsmulor" if lang == "sv" else "Breadcrumbs"}"><a href="{up}{u["home"]}">{E(u["start"])}</a> <span aria-hidden="true">/</span> '
              f'<a href="{up}{section_home(a, lang)[0]}">{E(section_home(a, lang)[1])}</a></nav>')
    head = (f'<header class="ins-head">{crumbs}<p class="eyebrow">{E(type_label(a, lang))}'
            + (f' · {E(u["part"].format(n=a["series"]["part"], m=len(series().get(a["series"]["id"], {}).get("parts") or [])))}' if a.get("series") else "")
            + f'</p><h1>{E(t["title"])}</h1><p class="lead">{E(t.get("summary", ""))}</p>'
            f'<div class="ins-meta">{byline}<div class="ins-dates">{dates}<span>{E(u["read_min"].format(n=reading_minutes(t["body"])))}</span></div>'
            f'{f"<div class=ins-lang>{switch}</div>" if switch else ""}</div></header>')
    tocs = ("<nav class=\"ins-toc\" aria-label=\"" + E(u["toc"]) + f'"><p class="eyebrow">{E(u["toc"])}</p><ol>'
            + "".join(f'<li><a href="#{E(h)}">{E(x)}</a></li>' for h, x in toc) + f'<li><a href="#kallor">{E(u["sources"])}</a></li></ol></nav>') if toc else ""
    ai = L(a.get("ai_assistance"), lang)
    ai_box = f'<aside class="ins-ai" id="ai-medverkan"><h2>{E(u["ai_note"])}</h2><p>{E(ai)}</p><p class="small">{E(u["independent"])}</p></aside>' if ai else ""
    topics = "".join(f'<a class="chip" href="{up}{topic_path(x, lang)}">{E(topic_label(x, lang))}</a>' for x in a.get("topics") or [])
    rel = [by_id[r] for r in a.get("related") or [] if r in by_id and lang in by_id[r]["text"]]
    rel_html = (f'<section class="ins-related"><h2>{E(u["related"])}</h2><ul class="grid tight">' + "".join(f"<li>{article_card(r, lang, up)}</li>" for r in rel) + "</ul></section>") if rel else ""
    page_body = (f'<article class="ins-article" lang="{lang}"{" data-draft=\"1\"" if a.get("status") != "published" else ""}>{head}{draft}<div class="ins-layout"><div class="ins-main">'
                 f'<div class="ins-prose">{body}</div>{series_box(a, lang, up, by_id)}{sources_html(a, lang, order)}{ai_box}{history_html(a, lang)}'
                 f'<p class="ins-topics"><span>{E(u["topics"])}:</span> {topics}</p>'
                 + "".join(author_box(x, lang, up) for x in a.get("authors") or []) + f'</div><aside class="ins-side">{tocs}</aside></div>{rel_html}</article>')
    url = f"{BASE_URL}/{art_path(a, lang)[:-len('index.html')]}"
    ld = {"@type": "Article", "headline": t["title"], "description": t.get("summary", ""), "inLanguage": lang,
          "datePublished": str(a.get("published")), "dateModified": str(a.get("updated") or a.get("published")),
          "author": [person_ld(x, lang) for x in a.get("authors") or []],
          "publisher": {"@type": "Organization", "name": "Skillverket", "url": BASE_URL, "logo": {"@type": "ImageObject", "url": f"{BASE_URL}/assets/brand/social-card.png"}},
          "mainEntityOfPage": url, "url": url, "image": f"{BASE_URL}/assets/brand/social-card.png", "articleSection": type_label(a, lang),
          "keywords": ", ".join(topic_label(x, lang) for x in a.get("topics") or []), "wordCount": words(t["body"]),
          "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by/4.0/"}
    if a.get("series"):
        ld["isPartOf"] = {"@type": "CreativeWorkSeries", "name": L(series().get(a["series"]["id"], {}).get("title"), lang)}
    extra = jsonld(ld) + "".join(f'<meta property="article:author" content="{E(authors().get(x, {}).get("name", x))}">' for x in a.get("authors") or [])
    extra += f'<meta property="article:published_time" content="{E(str(a.get("published")))}">'
    if a.get("updated"):
        extra += f'<meta property="article:modified_time" content="{E(str(a["updated"]))}">'
    extra += "".join(f'<meta property="article:tag" content="{E(topic_label(x, lang))}">' for x in a.get("topics") or [])
    extra += f'<link rel="alternate" type="application/rss+xml" title="Skillverket {E(u["name"])}" href="{up}{ROOTS[lang]}/rss.xml">'
    return page_body, extra


def index_page(lang: str, arts: list[dict]) -> str:
    u = UI[lang]
    up = "../" * f"{ROOTS[lang]}/index.html".count("/")
    three = "".join(f'<li><strong>{E(a)}</strong> {E(b)}</li>' for a, b, _ in u["three"])
    mine = [a for a in arts if lang in a["text"]]
    ser = ""
    by_id = {x["id"]: x for x in arts}
    for sid, s in series().items():
        items = []
        for i, part in enumerate(s.get("parts") or [], 1):
            t = by_id.get(part.get("article"))
            title = E(t["text"][lang]["title"]) if t and lang in t["text"] else E(L(part.get("title"), lang))
            items.append(f'<li><span class="n">{i}</span>' + (f'<a href="{up}{art_path(t, lang)}">{title}</a>' if t and lang in t["text"] else f'<span>{title} <small>({E(u["upcoming"].lower())})</small></span>') + "</li>")
        ser += (f'<section class="ins-series wide"><p class="eyebrow">{E(u["series"])}</p><h2>{E(L(s.get("title"), lang))}</h2>'
                f'<p>{E(L(s.get("description"), lang))} {E(u["series_lead"])}</p><ol>{"".join(items)}</ol></section>')
    cards = "".join(f"<li>{article_card(a, lang, up)}</li>" for a in mine) or f'<li><p>{E(u["no_articles"])}</p></li>'
    types = taxonomy().get("types") or {}
    type_list = "".join(f'<li><strong>{E(L(v, lang))}</strong> – {E(L(v.get("description"), lang))}</li>' for v in types.values())
    return (f'<header class="page-head"><p class="eyebrow">Skillverket</p><h1>{E(u["name"])}</h1><p class="lead">{E(u["lead"])}</p>'
            f'<p class="ins-rss"><a href="{up}{ROOTS[lang]}/rss.xml">{E(u["rss"])}</a></p></header>'
            f'<div class="ins-intro"><ul class="ins-three">{three}</ul><p class="small">{E(u["principle"])}</p></div>'
            f'{ser}<h2>{E(u["all"])}</h2><ul class="grid ins-list">{cards}</ul>'
            f'<details class="more"><summary>{E(u["type"])}</summary><ul>{type_list}</ul></details>')


def topic_page(t: str, lang: str, arts: list[dict]) -> str:
    u = UI[lang]
    up = "../" * topic_path(t, lang).count("/")
    mine = [a for a in arts if t in (a.get("topics") or []) and lang in a["text"]]
    return (f'<header class="page-head"><nav class="breadcrumb"><a href="{up}{ROOTS[lang]}/index.html">{E(u["name"])}</a></nav>'
            f'<p class="eyebrow">{E(u["topics"])}</p><h1>{E(topic_label(t, lang))}</h1></header>'
            f'<ul class="grid ins-list">{"".join(f"<li>{article_card(a, lang, up)}</li>" for a in mine)}</ul>')


def author_page(aid: str, lang: str, arts: list[dict]) -> tuple[str, str]:
    u = UI[lang]
    au = authors()[aid]
    up = "../" * author_path(aid, lang).count("/")
    mine = [a for a in arts if aid in (a.get("authors") or []) and lang in a["text"]]
    links = "".join(f'<a href="{E(x)}" rel="noopener me">{E(UI[lang].get(k, k))}</a>' for k, x in (au.get("links") or {}).items() if x)
    body = (f'<header class="page-head ins-author-head"><nav class="breadcrumb"><a href="{up}{ROOTS[lang]}/index.html">{E(u["name"])}</a> <span aria-hidden="true">/</span> {E(u["authors"])}</nav>'
            f'{avatar(au, up, 112)}<div><h1>{E(au["name"])}</h1><p class="lead">{E(L(au.get("role"), lang))}</p>{bio_html(au, lang)}'
            f'<p class="ins-links">{links}</p><p class="small">{E(u["independent_author"])}</p></div></header>'
            f'<h2>{E(u["articles_by"])}</h2><ul class="grid ins-list">{"".join(f"<li>{article_card(a, lang, up)}</li>" for a in mine) or "<li>" + E(u["no_articles"]) + "</li>"}</ul>')
    return body, jsonld({"@type": "ProfilePage", "mainEntity": person_ld(aid, lang)})


def rss(lang: str, arts: list[dict]) -> str:
    from .website import BASE_URL
    u = UI[lang]
    items = []
    for a in arts:
        if a.get("status") != "published" or lang not in a["text"]:
            continue
        t = a["text"][lang]
        url = f"{BASE_URL}/{art_path(a, lang)[:-len('index.html')]}"
        d = a.get("published")
        d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
        pub = dt.datetime(d.year, d.month, d.day, 8, 0, tzinfo=dt.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
        names = ", ".join(authors().get(x, {}).get("name", x) for x in a.get("authors") or [])
        items.append(f"<item><title>{E(t['title'])}</title><link>{E(url)}</link><guid isPermaLink=\"true\">{E(url)}</guid>"
                     f"<pubDate>{pub}</pubDate><dc:creator>{E(names)}</dc:creator><description>{E(t.get('summary', ''))}</description></item>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f"<title>Skillverket {E(u['name'])}</title><link>{BASE_URL}/{ROOTS[lang]}/</link><description>{E(u['lead'])}</description><language>{lang}</language>"
            f'<atom:link href="{BASE_URL}/{ROOTS[lang]}/rss.xml" rel="self" type="application/rss+xml"/>' + "".join(items) + "</channel></rss>\n")


def build(write, site: Path, skill_ids: set[str] | None = None):
    """Skriver Insikters sidor med ``write(rel, title, body, current, desc, lang=, alt=, head=, robots=, og_type=)``.

    ``skill_ids`` är de skills som får en sida i bygget; skill:-länkar till andra blir inte länkar."""
    global _BUILT_SKILLS
    _BUILT_SKILLS = skill_ids
    try:
        _build(write, site)
    finally:
        _BUILT_SKILLS = None


def _build(write, site: Path):
    arts = articles()
    au = _authors_file()  # alltid filen: cachen töms nedan och får inte vara samma objekt
    for aid, a in au.items():
        if a.get("portrait"):
            src = DIR / a["portrait"]
            a["_portrait_url"] = f"assets/authors/{src.name}"
            (site / "assets" / "authors").mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, site / "assets" / "authors" / src.name)
    _AUTH_CACHE.clear()
    _AUTH_CACHE.update(au)
    home = {l: f"{ROOTS[l]}/index.html" for l in LANGS}
    for lang in LANGS:
        write(home[lang], UI[lang]["name"], index_page(lang, arts), home[lang], UI[lang]["lead"], lang=lang, alt=home,
              head=f'<link rel="alternate" type="application/rss+xml" title="Skillverket {E(UI[lang]["name"])}" href="rss.xml">')
        (site / ROOTS[lang]).mkdir(parents=True, exist_ok=True)
        (site / ROOTS[lang] / "rss.xml").write_text(rss(lang, arts), encoding="utf-8")
        for a in arts:
            if lang not in a["text"]:
                continue
            for iid, im in (a.get("images") or {}).items():
                dst = site / image_url(a, iid)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(a["_dir"] / "img" / im["file"], dst)
            body, extra = article_page(a, lang, arts)
            alt = {l: art_path(a, l) for l in LANGS if l in a["text"]}
            draft = a.get("status") != "published"
            write(art_path(a, lang), a["text"][lang]["title"], body, section_home(a, lang)[0], a["text"][lang].get("summary", ""), lang=lang, alt=alt,
                  head=extra, robots="noindex" if draft else None, og_type="article", sitemap=not draft)
        for t in sorted({x for a in arts for x in a.get("topics") or []}):
            alt = {l: topic_path(t, l) for l in LANGS}
            write(topic_path(t, lang), f'{topic_label(t, lang)} – {UI[lang]["name"]}', topic_page(t, lang, arts), home[lang], lang=lang, alt=alt)
        for aid in au:
            alt = {l: author_path(aid, l) for l in LANGS}
            body, extra = author_page(aid, lang, arts)
            write(author_path(aid, lang), f'{au[aid]["name"]} – {UI[lang]["name"]}', body, home[lang], " ".join(L(au[aid].get("bio"), lang).split()), lang=lang, alt=alt,
                  head=extra, og_type="profile")


_AUTH_CACHE: dict = {}
_authors_file = authors


def authors() -> dict:  # noqa: F811 – under bygget används uppgifterna med beräknade porträttsökvägar
    return _AUTH_CACHE or _authors_file()


def _home_articles() -> list[dict]:
    return [a for a in articles() if "sv" in a["text"]]


def home_feature() -> str:
    """Den senaste artikeln, framlyft direkt efter startsidans introduktion (tom om inga artiklar finns)."""
    arts = _home_articles()
    if not arts:
        return ""
    a, t = arts[0], arts[0]["text"]["sv"]
    au = authors()
    names = ", ".join(au.get(x, {}).get("name", x) for x in a.get("authors") or [])
    draft = '<span class="badge tier-planerad">Utkast</span> ' if a.get("status") != "published" else ""
    meta = " · ".join(x for x in (type_label(a, "sv"), fmt_date(a.get("published"), "sv"),
                                   UI["sv"]["read_min"].format(n=reading_minutes(t["body"]))) if x)
    href = art_path(a, "sv")
    return ('<section class="section ins-feature-sec" aria-labelledby="ins-feature-h"><div class="wrap">'
            '<article class="ins-feature">'
            '<p class="eyebrow">Senaste insikten</p>'
            f'<p class="ins-kicker">{draft}{E(meta)}</p>'
            f'<h2 id="ins-feature-h"><a href="{href}">{E(t["title"])}</a></h2>'
            f'<p class="ins-feature-lead">{E(t.get("teaser") or t.get("summary", ""))}</p>'
            + (f'<p class="ins-feature-by">{E(names)}</p>' if names else "")
            + f'<div class="btn-row"><a class="btn" href="{href}">Läs artikeln {design.icon("arrow", 16)}</a>'
            f'<a class="btn secondary" href="{ROOTS["sv"]}/index.html">Alla insikter</a></div>'
            '</article></div></section>')


def home_section() -> str:
    """Fler artiklar på den svenska startsidan: de tre närmast efter den framlyfta (tom om inga finns)."""
    arts = _home_articles()[1:4]
    if not arts:
        return ""
    from .website import section_head
    return ('<section class="section"><div class="wrap">'
            + section_head("Fler insikter", "Experiment, forskningsöversikter och analyser om hur AI kan användas bättre – inte bara mer.", (f"{ROOTS['sv']}/index.html", "Alla artiklar"))
            + '<ul class="grid ins-list">' + "".join(f"<li>{article_card(a, 'sv', '')}</li>" for a in arts) + "</ul></div></section>")


# ---------------------------------------------------------------- validering

TYPES_REQUIRED = ("status", "published", "authors", "type", "topics", "ai_assistance")


def validate(rep) -> None:
    """Metadata, språkversioner, interna länkar, källhänvisningar, serier och författare (anropas av validate.run)."""
    if not DIR.exists():
        return
    tax, au, ser = taxonomy(), _authors_file(), series()
    types, topics, kinds = tax.get("types") or {}, tax.get("topics") or {}, tax.get("source_kinds") or {}
    arts = articles(include_drafts=True)
    by_id = {a["id"]: a for a in arts}
    slugs: dict = {}
    for aid, a in au.items():
        for f in ("name", "role", "bio"):
            if not a.get(f):
                rep.err(f"insights/authors.yaml:{aid}", f"saknar {f}")
            elif f != "name":
                for lang in LANGS:
                    if not isinstance(a[f], dict) or not a[f].get(lang):
                        rep.err(f"insights/authors.yaml:{aid}", f"{f} saknar {lang}")
        if a.get("portrait") and not (DIR / a["portrait"]).exists():
            rep.err(f"insights/authors.yaml:{aid}", f"porträttet {a['portrait']} finns inte")
        for k, u in (a.get("links") or {}).items():
            if u and not str(u).startswith("https://"):
                rep.err(f"insights/authors.yaml:{aid}", f"länken {k} måste börja med https://")
    for a in arts:
        w = f"insights/articles/{a['id']}"
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a["id"]):
            rep.err(w, "id får bara innehålla a–z, 0–9 och bindestreck")
        for f in TYPES_REQUIRED:
            if not a.get(f):
                rep.err(w, f"meta.yaml saknar {f}")
        if a.get("status") not in ("draft", "published"):
            rep.err(w, "status måste vara draft eller published")
        if a.get("type") and a["type"] not in types:
            rep.err(w, f"okänd artikeltyp {a['type']} (se insights/taxonomy.yaml)")
        for t in a.get("topics") or []:
            if t not in topics:
                rep.err(w, f"okänt ämne {t} (se insights/taxonomy.yaml)")
        for x in a.get("authors") or []:
            if x not in au:
                rep.err(w, f"okänd författare {x}")
        try:
            pub = dt.date.fromisoformat(str(a.get("published")))
            if a.get("updated") and dt.date.fromisoformat(str(a["updated"])) < pub:
                rep.err(w, "updated är tidigare än published")
        except ValueError:
            rep.err(w, "published/updated måste vara datum (ÅÅÅÅ-MM-DD)")
        for lang in LANGS:
            if lang not in a["text"]:
                rep.err(w, f"saknar språkversionen {lang}.md")
                continue
            t = a["text"][lang]
            for f in ("title", "slug", "summary"):
                if not t.get(f):
                    rep.err(f"{w}/{lang}.md", f"front matter saknar {f}")
            if t.get("slug"):
                if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", t["slug"]) or t["slug"] in (TOPIC_DIR[lang], AUTHOR_DIR[lang]):
                    rep.err(f"{w}/{lang}.md", "ogiltig slug")
                if (lang, t["slug"]) in slugs:
                    rep.err(f"{w}/{lang}.md", f"slug {t['slug']} används redan av {slugs[(lang, t['slug'])]}")
                slugs[(lang, t["slug"])] = a["id"]
            body = t.get("body", "")
            srcs = {s.get("id") for s in a.get("sources") or []}
            for c in CITE.findall(body):
                if c not in srcs:
                    rep.err(f"{w}/{lang}.md", f"källhänvisningen [@{c}] finns inte bland sources i meta.yaml")
            for kind, target in re.findall(r"\]\((insikt|skill|metod|testresultat):([^)#\s]+)", body):
                if kind == "insikt":
                    if target not in by_id:
                        rep.err(f"{w}/{lang}.md", f"länken insikt:{target} pekar inte på någon artikel")
                    elif a.get("status") == "published" and by_id[target].get("status") != "published":
                        rep.err(f"{w}/{lang}.md", f"publicerad artikel länkar till utkastet insikt:{target}")
                elif resolve_link(kind, target, lang, "", by_id) is None:
                    rep.err(f"{w}/{lang}.md", f"länken {kind}:{target} pekar inte på något som finns")
            from . import insights_figures
            for fig in re.findall(r"\{\{figur:([a-z0-9-]+)\}\}", body):
                if fig not in insights_figures.FIGURES:
                    rep.err(f"{w}/{lang}.md", f"okänd figur {fig}")
            for iid in re.findall(r"\{\{bild:([a-z0-9-]+)\}\}", body):
                if iid not in (a.get("images") or {}):
                    rep.err(f"{w}/{lang}.md", f"bilden {iid} finns inte under images i meta.yaml")
        if a.get("section") is not None and a.get("section") not in SECTION_ROOTS:
            rep.err(w, f"section måste vara en av {sorted(SECTION_ROOTS)}")
        for iid, im in (a.get("images") or {}).items():
            if not (a["_dir"] / "img" / str(im.get("file"))).is_file():
                rep.err(w, f"bilden {iid}: filen img/{im.get('file')} saknas")
            alt = im.get("alt")
            if not (isinstance(alt, dict) and alt.get("sv") and alt.get("en")):
                rep.err(w, f"bilden {iid}: alt-text behövs på svenska och engelska")
            if not (isinstance(im.get("width"), int) and isinstance(im.get("height"), int)):
                rep.err(w, f"bilden {iid}: ange width och height i pixlar")
        for s in a.get("sources") or []:
            if not s.get("id") or not s.get("citation"):
                rep.err(w, "varje källa behöver id och citation")
            if s.get("kind") not in kinds:
                rep.err(w, f"källan {s.get('id')}: kind måste vara en av {sorted(kinds)}")
            if s.get("kind") != "bok" and not (s.get("url") or s.get("doi")):
                rep.warn(w, f"källan {s.get('id')} saknar url eller doi")
            for field in ("citation", "note"):
                v = s.get(field)
                if isinstance(v, dict) and not (v.get("sv") and v.get("en")):
                    rep.err(w, f"källan {s.get('id')}: {field} på två språk behöver både sv och en")
                elif field == "note" and isinstance(v, str):
                    rep.err(w, f"källan {s.get('id')}: note ska anges på båda språken, {{sv: ..., en: ...}}")
                elif field == "citation" and isinstance(v, str) and SWEDISH_IN_CITATION.search(v):
                    rep.err(w, f"källan {s.get('id')}: citation innehåller svensk text och visas då på engelska sidor; ange {{sv: ..., en: ...}}")
        if len(a.get("authors") or []) == 1:
            for lang, t in a["text"].items():
                text = re.sub(r'"[^"\n]*"|“[^”\n]*”', "", t.get("body", ""))  # citat är undantagna
                hits = sorted({m.lower() for m in WE[lang].findall(text)}) if lang in WE else []
                if hits:
                    rep.warn(f"{w}/{lang}.md", f"ensam författare men texten använder {', '.join(hits)}; skriv Skillverkets, neutralt eller sparsamt jag (docs/insikter.md, Författarröst)")
        cited = set(CITE.findall(" ".join(t.get("body", "") for t in a["text"].values())))
        for s in a.get("sources") or []:
            if s.get("id") not in cited:
                rep.warn(w, f"källan {s.get('id')} citeras inte i texten")
        for r in a.get("related") or []:
            if r not in by_id:
                rep.err(w, f"related: okänd artikel {r}")
        if a.get("series"):
            s = ser.get(a["series"].get("id"))
            if not s:
                rep.err(w, f"okänd serie {a['series'].get('id')}")
            else:
                parts = [p.get("article") for p in s.get("parts") or []]
                if a["id"] not in parts or parts.index(a["id"]) + 1 != a["series"].get("part"):
                    rep.err(w, "series.part stämmer inte med insights/series.yaml")
        for c in a.get("changelog") or []:
            if not c.get("date") or not c.get("change"):
                rep.err(w, "varje changelog-post behöver date och change")

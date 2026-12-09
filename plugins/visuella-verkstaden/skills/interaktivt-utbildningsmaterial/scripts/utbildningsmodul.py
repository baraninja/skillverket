#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger en fristående, tillgänglig HTML-utbildningsmodul från en JSON-specifikation.

Modulen är en enda HTML-fil utan externa resurser: inga typsnitt, skript eller bilder hämtas, och en
Content-Security-Policy i filen stoppar all nätverkstrafik från sidan. Ingen spårning. Framsteg sparas
bara i webbläsarens localStorage om specifikationen uttryckligen anger "spara_framsteg": true.

Innehållsblock (fältet "typ" i avsnittens "innehall"):
  text        stycken med enkel märkning: **fet**, [[term]] (länk till ordlistan), [källa:id]
  lista       punktlista
  faktaruta   ruta med rubrik och text
  exempel     före/efter (t.ex. klarspråk)
  fraga       kunskapsfråga med alternativ, återkoppling per alternativ och förklaring (en- eller flerval)
  scenario    förgrenat scenario: noder med val som leder vidare, och slutnoder med utfall

Utdata:
  --html FIL      modulen (tangentbord, skärmläsare, WCAG 2.2-inriktad, utskriftsläge med facit)
  --md FIL        textversion med facit (för Word, intranät eller granskning)
  --rapport FIL   kontrollrapport: struktur, scenariografer, läsbarhet (LIX) per avsnitt, källor
  --exempel       skriv ut en exempelspecifikation

Kräver skillverket_design.py (samma mapp). Endast standardbiblioteket. Gör inga nätverksanrop och raderar inga filer.
Licens CC BY 4.0 (Skillverket).
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skillverket_design import check_theme, contrast_ratio, mix, readable_text, theme  # noqa: E402

BLOCK = ["text", "lista", "faktaruta", "exempel", "fraga", "scenario"]

EXEMPEL = {
    "titel": "Exempelmodul", "undertitel": "Så fungerar modulen", "uttryck": "pedagogisk", "tid_min": 5,
    "malgrupp": "Nyanställda i Exempelkommun (fiktivt exempel)", "utgivare": "Exempelkommun (fiktivt exempel)",
    "version": "0.1", "granskad": None, "spara_framsteg": False,
    "larandemal": ["Du vet hur modulen är uppbyggd."],
    "ordlista": [{"term": "Modul", "forklaring": "En avgränsad del av en utbildning."}],
    "kallor": [{"id": "k1", "titel": "Exempelkälla", "url": "https://www.example.org/"}],
    "avsnitt": [
        {"id": "start", "rubrik": "Välkommen", "innehall": [
            {"typ": "text", "text": "En [[modul]] har avsnitt, frågor och scenarier. [källa:k1]"},
            {"typ": "fraga", "fraga": "Vad innehåller en modul?", "alternativ": [
                {"text": "Avsnitt och frågor", "ratt": True, "aterkoppling": "Rätt."},
                {"text": "Bara film", "ratt": False, "aterkoppling": "Nej, modulen är text och övningar."}],
             "forklaring": "Modulen består av avsnitt med text, frågor och scenarier."}]}],
}


class SpecFel(Exception):
    pass


# ---------------------------------------------------------------- analys

def slug(s: str) -> str:
    s = s.lower()
    for a, b in (("å", "a"), ("ä", "a"), ("ö", "o"), ("é", "e"), ("ü", "u")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "x"


def lix(text: str) -> dict:
    """Läsbarhetsindex LIX: ord per mening + andel långa ord (> 6 bokstäver) i procent."""
    plain = re.sub(r"\[\[([^\]|]+)(\|[^\]]+)?\]\]", r"\1", text)
    plain = re.sub(r"\[källa:[^\]]+\]|\*\*", "", plain)
    ord_ = re.findall(r"[A-Za-zÅÄÖåäöÉéÜü]+", plain)
    meningar = max(1, len(re.findall(r"[.!?:]+(\s|$)", plain)))
    if not ord_:
        return {"lix": 0, "ord": 0, "meningar": 0}
    langa = sum(1 for w in ord_ if len(w) > 6)
    v = len(ord_) / meningar + 100 * langa / len(ord_)
    return {"lix": round(v), "ord": len(ord_), "meningar": meningar}


def lix_niva(v: float) -> str:
    return ("mycket lättläst" if v < 25 else "lättläst" if v < 30 else "medelsvår" if v < 40
            else "svår" if v < 50 else "mycket svår")


def scenario_kontroll(sc: dict, sid: str) -> list[str]:
    """Kontrollerar ett scenario: start finns, alla mål finns, alla noder nås, varje nod kan nå ett slut."""
    noder = sc.get("noder") or {}
    fel = []
    start = sc.get("start")
    if start not in noder:
        return [f"Scenario '{sid}': startnoden '{start}' finns inte."]
    for nid, n in noder.items():
        if n.get("slut"):
            if n.get("val"):
                fel.append(f"Scenario '{sid}': slutnoden '{nid}' har val.")
            continue
        if not n.get("val"):
            fel.append(f"Scenario '{sid}': noden '{nid}' saknar val och är inte markerad som slut.")
        for v in n.get("val", []):
            if v.get("till") not in noder:
                fel.append(f"Scenario '{sid}': valet '{v.get('text', '')[:30]}' leder till okänd nod '{v.get('till')}'.")
    if fel:
        return fel
    sett, kö = {start}, [start]
    while kö:
        for v in noder[kö.pop()].get("val", []):
            if v["till"] not in sett:
                sett.add(v["till"])
                kö.append(v["till"])
    for nid in noder:
        if nid not in sett:
            fel.append(f"Scenario '{sid}': noden '{nid}' går inte att nå från start.")
    slut = {n for n, d in noder.items() if d.get("slut")}
    if not slut:
        fel.append(f"Scenario '{sid}': inget slut finns.")
    kan_sluta = set(slut)
    andrat = True
    while andrat:
        andrat = False
        for nid, d in noder.items():
            if nid not in kan_sluta and any(v["till"] in kan_sluta for v in d.get("val", [])):
                kan_sluta.add(nid)
                andrat = True
    for nid in noder:
        if nid not in kan_sluta:
            fel.append(f"Scenario '{sid}': från noden '{nid}' går det inte att nå något slut (ändlös slinga).")
    return fel


def validera(spec: dict) -> tuple[list[str], dict]:
    """Returnerar (varningar, statistik). Kastar SpecFel vid fel som stoppar."""
    if not spec.get("titel"):
        raise SpecFel("'titel' saknas.")
    avs = spec.get("avsnitt") or []
    if not avs:
        raise SpecFel("'avsnitt' saknas – modulen behöver minst ett avsnitt.")
    varn, fel = [], []
    termer = {slug(t["term"]): t for t in spec.get("ordlista", [])}
    kallor = {k["id"] for k in spec.get("kallor", [])}
    ids = set()
    stat = {"avsnitt": len(avs), "fragor": 0, "scenarier": 0, "lix": []}
    for i, a in enumerate(avs, 1):
        aid = a.get("id") or f"avsnitt-{i}"
        a["id"] = aid
        if aid in ids:
            fel.append(f"Avsnittet '{aid}' finns två gånger.")
        ids.add(aid)
        if not a.get("rubrik"):
            fel.append(f"Avsnitt {i} saknar rubrik.")
        text_delar = []
        for j, b in enumerate(a.get("innehall", []), 1):
            typ = b.get("typ")
            bid = f"{aid}-{j}"
            b["_id"] = bid
            if typ not in BLOCK:
                fel.append(f"{bid}: okänd blocktyp '{typ}'.")
                continue
            if typ == "fraga":
                stat["fragor"] += 1
                alt = b.get("alternativ") or []
                ratt = sum(1 for x in alt if x.get("ratt"))
                if len(alt) < 2:
                    fel.append(f"{bid}: en fråga behöver minst två alternativ.")
                if ratt == 0:
                    fel.append(f"{bid}: inget alternativ är markerat som rätt.")
                if not b.get("flerval") and ratt > 1:
                    fel.append(f"{bid}: flera rätta svar men 'flerval' är inte satt.")
                if not b.get("forklaring"):
                    varn.append(f"{bid}: frågan saknar förklaring – återkoppling som förklarar varför ger bättre lärande.")
                if any(not x.get("aterkoppling") for x in alt):
                    varn.append(f"{bid}: alla alternativ har inte egen återkoppling.")
                text_delar.append(b.get("fraga", ""))
            elif typ == "scenario":
                stat["scenarier"] += 1
                fel += scenario_kontroll(b, bid)
                text_delar += [n.get("text", "") for n in (b.get("noder") or {}).values()]
            elif typ in ("text", "faktaruta"):
                text_delar.append(b.get("text", ""))
            elif typ == "lista":
                text_delar += b.get("punkter", [])
            elif typ == "exempel":
                text_delar.append(b.get("efter", ""))
        alltext = " ".join(text_delar)
        for m in re.finditer(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", alltext):
            if slug(m.group(2) or m.group(1)) not in termer:
                varn.append(f"Avsnitt '{aid}': termen '{m.group(1)}' finns inte i ordlistan.")
        for m in re.finditer(r"\[källa:([^\]]+)\]", alltext):
            if m.group(1) not in kallor:
                fel.append(f"Avsnitt '{aid}': källan '{m.group(1)}' finns inte i 'kallor'.")
        lx = lix(alltext)
        stat["lix"].append((a.get("rubrik", aid), lx))
        if lx["ord"] > 40 and lx["lix"] >= 50:
            varn.append(f"Avsnitt '{a.get('rubrik', aid)}' har LIX {lx['lix']} ({lix_niva(lx['lix'])}) – förenkla eller dela upp.")
    if re.search(r"\b(?:(?:19|20)\d{6}[-+]?|\d{6}[-+])\d{4}\b", json.dumps(spec, ensure_ascii=False)):
        fel.append("Specifikationen ser ut att innehålla ett personnummer – använd fiktiva exempel utan personuppgifter.")
    if not spec.get("granskad"):
        varn.append("Modulen är inte markerad som granskad – den visas med en utkastbanderoll tills en sakkunnig har granskat den.")
    if not kallor and spec.get("kraver_kallor", True):
        varn.append("Modulen saknar källor – ange var sakuppgifterna kommer ifrån.")
    if fel:
        raise SpecFel("\n  ".join(fel))
    return varn, stat


# ---------------------------------------------------------------- HTML

def inline(s: str, termer: dict, kallor: dict) -> str:
    """Enkel märkning → HTML. Allt escapas först."""
    s = html.escape(str(s))
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

    def term(m):
        txt, key = m.group(1), slug(m.group(2) or m.group(1))
        if key in termer:
            return f'<a class="term" href="#term-{key}">{txt}</a>'
        return txt
    s = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", term, s)

    def kalla(m):
        k = m.group(1)
        n = kallor.get(k)
        return f'<a class="kalla" href="#kalla-{html.escape(k)}">[{n}]</a>' if n else ""
    s = re.sub(r"\[källa:([^\]]+)\]", kalla, s)
    return s


def stycken(s: str, termer, kallor) -> str:
    return "".join(f"<p>{inline(p.strip(), termer, kallor)}</p>" for p in str(s).split("\n\n") if p.strip())


def _js(data: str) -> str:
    """Gör JSON säkert att bädda in i ett script-element."""
    return data.replace("</", "<\\/")


def block_html(b: dict, termer, kallor) -> str:
    t = b["typ"]
    bid = b["_id"]
    if t == "text":
        return stycken(b["text"], termer, kallor)
    if t == "lista":
        return "<ul>" + "".join(f"<li>{inline(p, termer, kallor)}</li>" for p in b["punkter"]) + "</ul>"
    if t == "faktaruta":
        r = f'<p class="ruta-rubrik">{inline(b["rubrik"], termer, kallor)}</p>' if b.get("rubrik") else ""
        return f'<aside class="faktaruta" aria-label="{html.escape(b.get("rubrik", "Faktaruta"))}">{r}{stycken(b["text"], termer, kallor)}</aside>'
    if t == "exempel":
        rub = f'<p class="ruta-rubrik">{inline(b["rubrik"], termer, kallor)}</p>' if b.get("rubrik") else ""
        return (f'<figure class="exempel">{rub}<div class="fe"><div class="fore"><p class="fe-etikett">Före</p>'
                f'{stycken(b["fore"], termer, kallor)}</div><div class="efter"><p class="fe-etikett">Efter</p>'
                f'{stycken(b["efter"], termer, kallor)}</div></div>'
                + (f'<figcaption>{inline(b["kommentar"], termer, kallor)}</figcaption>' if b.get("kommentar") else "")
                + "</figure>")
    if t == "fraga":
        typ = "checkbox" if b.get("flerval") else "radio"
        alt = "".join(
            f'<div class="alt"><input type="{typ}" id="{bid}-a{i}" name="{bid}" value="{i}">'
            f'<label for="{bid}-a{i}">{inline(a["text"], termer, kallor)}</label></div>'
            for i, a in enumerate(b["alternativ"]))
        data = json.dumps({"ratt": [i for i, a in enumerate(b["alternativ"]) if a.get("ratt")],
                           "aterkoppling": [inline(a.get("aterkoppling", ""), termer, kallor) for a in b["alternativ"]],
                           "forklaring": inline(b.get("forklaring", ""), termer, kallor)}, ensure_ascii=False)
        hint = " (flera svar kan vara rätt)" if b.get("flerval") else ""
        return (f'<form class="fraga" data-id="{bid}" novalidate><fieldset><legend><span class="etikett">Fråga</span>'
                f'{inline(b["fraga"], termer, kallor)}<span class="hint">{hint}</span></legend>{alt}</fieldset>'
                f'<button type="submit" class="knapp">Kontrollera svaret</button>'
                f'<div class="aterkoppling" role="status" aria-live="polite"></div>'
                f'<script type="application/json" class="fdata">{_js(data)}</script></form>')
    if t == "scenario":
        noder = {k: {"text": stycken(v.get("text", ""), termer, kallor), "val": [{"text": html.escape(x["text"]), "till": x["till"]}
                                                                              for x in v.get("val", [])],
                     "slut": bool(v.get("slut")), "utfall": v.get("utfall", "")} for k, v in b["noder"].items()}
        data = json.dumps({"start": b["start"], "noder": noder}, ensure_ascii=False)
        rub = html.escape(b.get("rubrik", "Scenario"))
        intro = stycken(b.get("intro", ""), termer, kallor)
        return (f'<section class="scenario" data-id="{bid}" aria-labelledby="{bid}-h"><h3 id="{bid}-h">'
                f'<span class="etikett">Scenario</span>{rub}</h3>{intro}<ol class="steg" aria-label="Dina val hittills"></ol>'
                f'<div class="nod" tabindex="-1"></div><noscript><p>Scenariot kräver JavaScript. Textversionen finns i utskriften.</p></noscript>'
                f'<script type="application/json" class="sdata">{_js(data)}</script></section>')
    return ""


def facit_html(spec, termer, kallor) -> str:
    rader = []
    n = 0
    for a in spec["avsnitt"]:
        for b in a.get("innehall", []):
            if b["typ"] == "fraga":
                n += 1
                ratt = "; ".join(inline(x["text"], termer, kallor) for x in b["alternativ"] if x.get("ratt"))
                rader.append(f"<li><p><strong>{inline(b['fraga'], termer, kallor)}</strong></p><p>Rätt svar: {ratt}</p>"
                             f"<p>{inline(b.get('forklaring', ''), termer, kallor)}</p></li>")
            if b["typ"] == "scenario":
                vag = []
                for nid, nd in b["noder"].items():
                    if nd.get("slut"):
                        vag.append(f"<li><em>{html.escape(nd.get('utfall', 'slut'))}:</em> {inline(nd.get('text', ''), termer, kallor)}</li>")
                rader.append(f"<li><p><strong>Scenario: {html.escape(b.get('rubrik', ''))}</strong> – möjliga slut:</p><ul>{''.join(vag)}</ul></li>")
    return f'<section class="facit" aria-labelledby="facit-h"><h2 id="facit-h">Facit</h2><ol>{"".join(rader)}</ol></section>' if rader else ""


CSS = """
:root{--bg:%(bg)s;--text:%(text)s;--muted:%(muted)s;--acc:%(acc)s;--on:%(on)s;--acc2:%(acc2)s;--panel:%(panel)s;
--ok:#1B6E3A;--ok-bg:#E6F4EA;--fel:#9B1C1C;--fel-bg:#FDECEC;--line:#D6DBE1;--fokus:#1A1A1A;--fokus2:#FFD23F}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%%}
body{margin:0;background:var(--bg);color:var(--text);font:1.0625rem/1.6 %(font)s}
a{color:%(link)s;text-underline-offset:.15em}a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--fokus);outline-offset:2px;box-shadow:0 0 0 6px var(--fokus2)}
.hoppa{position:absolute;left:-999px;top:0;background:var(--text);color:#fff;padding:.6rem 1rem;z-index:9}
.hoppa:focus{left:1rem;top:1rem}
header.topp{background:var(--acc);color:var(--on);padding:2.2rem 1.25rem 1.6rem}
header.topp .inre,main,footer .inre,.utkast .inre{max-width:72rem;margin:0 auto}
header.topp p{margin:.2rem 0}header.topp .meta{opacity:.95;font-size:.95rem}
h1{font-size:clamp(1.8rem,3.4vw,2.6rem);line-height:1.15;margin:.3rem 0 .4rem;font-family:%(hfont)s}
h2{font-size:1.6rem;line-height:1.25;margin:0 0 1rem;font-family:%(hfont)s}
h3{font-size:1.2rem;margin:1.6rem 0 .6rem}
.utkast{background:#FFF4CE;color:#3D2E00;border-bottom:1px solid #E3C55B;padding:.6rem 1.25rem;font-size:.95rem}
.layout{display:grid;grid-template-columns:16rem minmax(0,1fr);gap:3rem;padding:2rem 1.25rem;max-width:72rem;margin:0 auto}
nav.inneh{position:sticky;top:1rem;align-self:start}
nav.inneh h2{font-size:1rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:0 0 .6rem}
nav.inneh ol{list-style:none;margin:0;padding:0;counter-reset:a}
nav.inneh li{margin:.15rem 0}
nav.inneh a{display:flex;gap:.6rem;align-items:baseline;padding:.45rem .6rem;border-radius:.4rem;text-decoration:none;color:var(--text)}
nav.inneh a:hover{background:var(--panel)}
nav.inneh a[aria-current=page]{background:var(--panel);font-weight:700;box-shadow:inset 3px 0 0 var(--acc)}
nav.inneh .nr{color:var(--muted);min-width:1.2rem}
nav.inneh .klar{margin-left:auto;font-size:.8rem;color:var(--ok);font-weight:700;white-space:nowrap}
.framsteg{margin:1.2rem 0 0;font-size:.9rem;color:var(--muted)}
.framsteg progress{width:100%%;height:.6rem;accent-color:var(--acc)}
section.avsnitt{max-width:44rem}
section.avsnitt>header p.nr{color:var(--acc);font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:.85rem;margin:0}
.mal{background:var(--panel);border-radius:.6rem;padding:1rem 1.25rem;margin:0 0 1.5rem}
.mal h3{margin:0 0 .4rem;font-size:1rem}.mal ul{margin:0;padding-left:1.2rem}
.faktaruta{border-left:5px solid var(--acc);background:var(--panel);padding:.8rem 1.1rem;border-radius:0 .5rem .5rem 0;margin:1.4rem 0}
.ruta-rubrik{font-weight:700;margin:0 0 .3rem}
.faktaruta p:last-child{margin-bottom:0}
.exempel{margin:1.5rem 0}.fe{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.fore,.efter{border-radius:.5rem;padding:.8rem 1rem;border:1px solid var(--line)}
.fore{background:#F6F6F6}.efter{background:var(--ok-bg);border-color:#9CCBA9}
.fe-etikett{font-size:.8rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;margin:0 0 .3rem}
.exempel figcaption{color:var(--muted);font-size:.95rem;margin-top:.5rem}
.etikett{display:block;font-size:.8rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--acc);margin-bottom:.2rem}
section.scenario h3{margin-top:0}
form.fraga,section.scenario{border:1px solid var(--line);border-radius:.75rem;padding:1.1rem 1.25rem;margin:1.6rem 0;background:#fff}
fieldset{border:0;margin:0;padding:0}legend{font-weight:700;font-size:1.08rem;margin-bottom:.6rem;padding:0}
.hint{font-weight:400;color:var(--muted);font-size:.95rem}
.alt{display:flex;gap:.7rem;align-items:flex-start;padding:.55rem .6rem;border-radius:.4rem;margin:.15rem 0}
.alt:hover{background:var(--panel)}
.alt input{width:1.25rem;height:1.25rem;margin:.2rem 0 0;flex:none;accent-color:var(--acc)}
.alt label{flex:1;cursor:pointer}
.alt.ratt{background:var(--ok-bg)}.alt.fel{background:var(--fel-bg)}
.alt .markor{font-weight:700;font-size:.85rem;white-space:nowrap}
.alt.ratt .markor{color:var(--ok)}.alt.fel .markor{color:var(--fel)}
.knapp,.val{font:inherit;font-weight:700;border-radius:.45rem;padding:.6rem 1.1rem;cursor:pointer;min-height:44px}
.knapp{background:var(--acc);color:var(--on);border:2px solid var(--acc);margin-top:.6rem}
.knapp.sekundar{background:#fff;color:var(--text);border-color:var(--line)}
.aterkoppling:not(:empty){margin-top:.9rem;padding:.8rem 1rem;border-radius:.5rem;background:var(--panel)}
.aterkoppling .resultat{font-weight:700;margin:0 0 .3rem}
.scenario .val{display:block;width:100%%;text-align:left;background:#fff;color:var(--text);border:2px solid var(--line);margin:.45rem 0}
.scenario .val:hover{border-color:var(--acc)}
.scenario .steg{margin:0 0 .6rem;padding-left:1.2rem;color:var(--muted);font-size:.95rem}
.scenario .nod:focus{outline:none}.scenario .nod:focus-visible{outline:3px solid var(--fokus)}
.utfall{font-weight:700;padding:.5rem .8rem;border-radius:.4rem;display:inline-block;margin:.4rem 0}
.utfall.bra{background:var(--ok-bg);color:var(--ok)}.utfall.mindre-bra{background:var(--fel-bg);color:var(--fel)}
.utfall.neutral{background:var(--panel)}
.navknappar{display:flex;justify-content:space-between;gap:1rem;margin:2.5rem 0 1rem;padding-top:1.2rem;border-top:1px solid var(--line)}
dl.ordlista dt{font-weight:700;margin-top:.9rem}dl.ordlista dd{margin:.2rem 0 0}
dl.ordlista dt:target,dl.ordlista dt:target+dd{background:#FFF4CE}
ol.kallor li{margin:.4rem 0}
.facit{display:none}
footer{border-top:1px solid var(--line);padding:1.5rem 1.25rem;color:var(--muted);font-size:.9rem}
.sammanfattning{background:var(--panel);border-radius:.75rem;padding:1.2rem 1.4rem}
@media (max-width:52rem){.layout{grid-template-columns:1fr}nav.inneh{position:static}.fe{grid-template-columns:1fr}}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
.js section.avsnitt[hidden]{display:none}
@media print{
 body{font-size:11pt;background:#fff;color:#000}nav.inneh,.navknappar,.knapp,.hoppa,.framsteg,.scenario .val{display:none!important}
 .layout{display:block;padding:0}header.topp{background:#fff;color:#000;border-bottom:2pt solid #000;padding:0 0 8pt}
 section.avsnitt,section.avsnitt[hidden]{display:block!important;max-width:none;break-before:page}
 section.avsnitt:first-of-type{break-before:auto}
 .facit{display:block;break-before:page}form.fraga,section.scenario{break-inside:avoid}
 a{color:#000}a.kalla::after,a.term::after{content:""}
 .scenario .nod{display:none}.scenario .utskrift{display:block!important}
}
.scenario .utskrift{display:none}
"""

JS = r"""
(function(){
document.documentElement.classList.add('js');document.body.classList.add('js');
var SPARA=%(spara)s, NYCKEL=%(nyckel)s;
var avsnitt=[].slice.call(document.querySelectorAll('section.avsnitt'));
var lankar=[].slice.call(document.querySelectorAll('nav.inneh a[data-avsnitt]'));
var tillstand={besokta:{},fragor:{},scenarier:{}};
if(SPARA){try{var s=JSON.parse(localStorage.getItem(NYCKEL)||'null');if(s)tillstand=s;}catch(e){}}
function spara(){if(SPARA){try{localStorage.setItem(NYCKEL,JSON.stringify(tillstand));}catch(e){}}uppdatera();}
function visa(id,fokus){
 var hittad=false;
 avsnitt.forEach(function(a){var v=a.id===id;a.hidden=!v;if(v)hittad=true;});
 if(!hittad&&avsnitt.length){return visa(avsnitt[0].id,fokus);}
 lankar.forEach(function(l){if(l.getAttribute('data-avsnitt')===id)l.setAttribute('aria-current','page');else l.removeAttribute('aria-current');});
 tillstand.besokta[id]=true;spara();
 if(fokus){var h=document.getElementById(id+'-h');if(h){h.focus();}window.scrollTo(0,0);}
}
function interaktiva(a){return [].slice.call(a.querySelectorAll('form.fraga,section.scenario'));}
function klart(a){var it=interaktiva(a);if(!tillstand.besokta[a.id])return false;
 return it.every(function(x){var id=x.getAttribute('data-id');return x.matches('form')?!!tillstand.fragor[id]:!!tillstand.scenarier[id];});}
function uppdatera(){
 var n=0;avsnitt.forEach(function(a){var k=klart(a);if(k)n++;var l=document.querySelector('nav.inneh a[data-avsnitt="'+a.id+'"] .klar');if(l)l.textContent=k?'Klart':'';});
 var p=document.getElementById('framsteg');if(p){p.max=avsnitt.length;p.value=n;}
 var t=document.getElementById('framsteg-text');if(t)t.textContent=n+' av '+avsnitt.length+' avsnitt klara';
 var r=document.getElementById('resultat');if(r){var fr=document.querySelectorAll('form.fraga').length;
  var ratt=Object.keys(tillstand.fragor).filter(function(k){return tillstand.fragor[k]==='ratt';}).length;
  var besv=Object.keys(tillstand.fragor).length;
  r.textContent='Du har besvarat '+besv+' av '+fr+' frågor, varav '+ratt+' rätt på första försöket. Resultatet sparas inte och skickas ingenstans'+(SPARA?' (framsteget sparas bara i den här webbläsaren).':'.');}
}
window.addEventListener('hashchange',function(){var id=location.hash.slice(1);if(document.getElementById(id)&&document.getElementById(id).classList.contains('avsnitt'))visa(id,true);
 else{var el=document.getElementById(id);if(el){var a=el.closest('section.avsnitt');if(a&&a.hidden){visa(a.id,false);el.scrollIntoView();}}}});
lankar.forEach(function(l){l.addEventListener('click',function(e){e.preventDefault();var id=l.getAttribute('data-avsnitt');history.pushState(null,'','#'+id);visa(id,true);});});
[].slice.call(document.querySelectorAll('[data-ga]')).forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-ga');history.pushState(null,'','#'+id);visa(id,true);});});
[].slice.call(document.querySelectorAll('form.fraga')).forEach(function(f){
 var d=JSON.parse(f.querySelector('.fdata').textContent),id=f.getAttribute('data-id'),fb=f.querySelector('.aterkoppling');
 f.addEventListener('submit',function(e){e.preventDefault();
  var valda=[].slice.call(f.querySelectorAll('input:checked')).map(function(i){return +i.value;});
  if(!valda.length){fb.innerHTML='<p>Välj ett svar först.</p>';return;}
  var ok=valda.length===d.ratt.length&&valda.every(function(v){return d.ratt.indexOf(v)>=0;});
  [].slice.call(f.querySelectorAll('.alt')).forEach(function(div,i){div.classList.remove('ratt','fel');var m=div.querySelector('.markor');if(m)m.remove();
   var vald=valda.indexOf(i)>=0,rattAlt=d.ratt.indexOf(i)>=0;
   if(vald||(ok&&rattAlt)){var s=document.createElement('span');s.className='markor';s.textContent=rattAlt?'Rätt':'Inte rätt';div.classList.add(rattAlt?'ratt':'fel');div.appendChild(s);}});
  var txt=valda.map(function(v){return d.aterkoppling[v];}).filter(Boolean).map(function(t){return '<p>'+t+'</p>';}).join('');
  fb.innerHTML='<p class="resultat">'+(ok?'Rätt!':'Inte riktigt – försök igen eller läs förklaringen.')+'</p>'+txt+(ok&&d.forklaring?'<p>'+d.forklaring+'</p>':'');
  if(!tillstand.fragor[id])tillstand.fragor[id]=ok?'ratt':'fel';else if(ok&&tillstand.fragor[id]==='fel')tillstand.fragor[id]='ratt-senare';
  spara();});});
[].slice.call(document.querySelectorAll('section.scenario')).forEach(function(sc){
 var d=JSON.parse(sc.querySelector('.sdata').textContent),id=sc.getAttribute('data-id'),nod=sc.querySelector('.nod'),steg=sc.querySelector('.steg');
 var utf={bra:'Bra utfall','mindre-bra':'Mindre bra utfall',neutral:'Utfall'};
 function rita(nid,fokus){var n=d.noder[nid];var h='<div>'+n.text+'</div>';
  if(n.slut){h='<p class="utfall '+(n.utfall||'neutral')+'">'+(utf[n.utfall]||'Slut')+'</p>'+h+'<button type="button" class="knapp sekundar omstart">Börja om scenariot</button>';
   tillstand.scenarier[id]=true;spara();}
  else{h+=n.val.map(function(v){return '<button type="button" class="val" data-till="'+v.till+'">'+v.text+'</button>';}).join('');}
  nod.innerHTML=h;if(fokus)nod.focus();
  [].slice.call(nod.querySelectorAll('.val')).forEach(function(b){b.addEventListener('click',function(){var li=document.createElement('li');li.textContent=b.textContent;steg.appendChild(li);rita(b.getAttribute('data-till'),true);});});
  var o=nod.querySelector('.omstart');if(o)o.addEventListener('click',function(){steg.innerHTML='';rita(d.start,true);});}
 rita(d.start,false);});
var start=location.hash.slice(1);var el=start&&document.getElementById(start);
visa(el&&el.classList.contains('avsnitt')?start:(avsnitt[0]&&avsnitt[0].id),false);
var nollst=document.getElementById('nollstall');if(nollst)nollst.addEventListener('click',function(){tillstand={besokta:{},fragor:{},scenarier:{}};if(SPARA){try{localStorage.removeItem(NYCKEL);}catch(e){}}location.hash='';location.reload();});
})();
"""


def bygg_html(spec: dict) -> str:
    t = theme(spec.get("uttryck", "pedagogisk"))
    termer = {slug(x["term"]): x for x in spec.get("ordlista", [])}
    kallor = {k["id"]: i + 1 for i, k in enumerate(spec.get("kallor", []))}
    link = t["accent"] if contrast_ratio(t["accent"], "#FFFFFF") >= 4.5 else mix(t["accent"], "#000000", 0.35)
    css = CSS % {"bg": "#FFFFFF", "text": t["text"], "muted": t["muted"], "acc": t["accent"], "on": readable_text(t["accent"]),
                 "acc2": t["accent2"], "panel": t["panel"], "font": t["font_web"], "hfont": t["font_web"], "link": link}
    E = html.escape
    avs = spec["avsnitt"]
    extra = []
    if spec.get("ordlista"):
        extra.append(("ordlista", "Ordlista"))
    extra.append(("sammanfattning", "Sammanfattning och källor"))
    alla = [(a["id"], a["rubrik"]) for a in avs] + extra
    nav = "".join(f'<li><a href="#{E(i)}" data-avsnitt="{E(i)}"><span class="nr">{n}</span><span>{E(r)}</span>'
                  f'<span class="klar" aria-live="off"></span></a></li>' for n, (i, r) in enumerate(alla, 1))
    delar = []
    for n, a in enumerate(avs, 1):
        mal = ""
        if n == 1 and spec.get("larandemal"):
            mal = ('<div class="mal"><h3>Efter modulen ska du</h3><ul>' + "".join(f"<li>{inline(m, termer, kallor)}</li>" for m in spec["larandemal"])
                   + "</ul></div>")
        body = "".join(block_html(b, termer, kallor) for b in a.get("innehall", []))
        for b in a.get("innehall", []):
            if b["typ"] == "scenario":
                body += ('<div class="utskrift"><p><em>Scenariot i textform:</em></p><ol>' + "".join(
                    f"<li>{inline(nd.get('text', ''), termer, kallor)}" + (
                        "<ul>" + "".join(f"<li>{E(v['text'])} → steg {list(b['noder']).index(v['till']) + 1}</li>" for v in nd.get('val', [])) + "</ul>"
                        if nd.get("val") else f" <strong>({E(nd.get('utfall', 'slut'))})</strong>") + "</li>"
                    for nd in b["noder"].values()) + "</ol></div>")
        delar.append((a["id"], a["rubrik"], f'<p class="nr">Avsnitt {n} av {len(alla)}</p>', mal + body))
    if spec.get("ordlista"):
        dl = "".join(f'<dt id="term-{slug(x["term"])}">{E(x["term"])}</dt><dd>{inline(x["forklaring"], termer, kallor)}</dd>'
                     for x in sorted(spec["ordlista"], key=lambda x: x["term"].lower()))
        delar.append(("ordlista", "Ordlista", f'<p class="nr">Avsnitt {len(avs) + 1} av {len(alla)}</p>', f'<dl class="ordlista">{dl}</dl>'))
    kl = "".join(f'<li id="kalla-{E(k["id"])}">{E(k["titel"])}' + (f' – {E(k["utgivare"])}' if k.get("utgivare") else "")
                 + (f'. <a href="{E(k["url"])}">{E(k["url"])}</a>' if k.get("url") else "")
                 + (f' (kontrollerad {E(k["kontrollerad"])})' if k.get("kontrollerad") else "") + "</li>"
                 for k in spec.get("kallor", []))
    samman = ('<div class="sammanfattning"><p id="resultat" role="status"></p>'
              '<button type="button" class="knapp sekundar" id="nollstall">Börja om hela modulen</button></div>'
              + (f'<h3>Källor</h3><ol class="kallor">{kl}</ol>' if kl else "")
              + (f'<p>{inline(spec["slutord"], termer, kallor)}</p>' if spec.get("slutord") else ""))
    delar.append(("sammanfattning", "Sammanfattning och källor", f'<p class="nr">Avsnitt {len(alla)} av {len(alla)}</p>', samman))
    sektioner = []
    for k, (i, r, nr, body) in enumerate(delar):
        prev = f'<button type="button" class="knapp sekundar" data-ga="{E(delar[k - 1][0])}">← {E(delar[k - 1][1])}</button>' if k else "<span></span>"
        nxt = f'<button type="button" class="knapp" data-ga="{E(delar[k + 1][0])}">{E(delar[k + 1][1])} →</button>' if k + 1 < len(delar) else ""
        sektioner.append(f'<section class="avsnitt" id="{E(i)}" aria-labelledby="{E(i)}-h"><header>{nr}<h2 id="{E(i)}-h" tabindex="-1">{E(r)}</h2></header>'
                         f'{body}<nav class="navknappar" aria-label="Bläddra">{prev}{nxt}</nav></section>')
    g = spec.get("granskad")
    utkast = "" if g else ('<div class="utkast" role="note"><div class="inre"><strong>Utkast.</strong> Innehållet är inte granskat av en '
                           'sakkunnig ännu och ska inte användas skarpt.</div></div>')
    meta = " · ".join(x for x in [spec.get("malgrupp") and f"För: {spec['malgrupp']}", spec.get("tid_min") and f"Cirka {spec['tid_min']} minuter",
                                  spec.get("version") and f"Version {spec['version']}"] if x)
    gr = f"Granskad av {E(g['av'])} {E(g.get('datum', ''))}." if g else "Ej granskad."
    nyckel = json.dumps("skillverket-modul-" + slug(spec["titel"]) + "-" + str(spec.get("version", "1")))
    js = JS % {"spara": "true" if spec.get("spara_framsteg") else "false", "nyckel": nyckel}
    sprak = E(spec.get("sprak", "sv"))
    beskr = E(spec.get("undertitel") or spec["titel"])
    return f"""<!DOCTYPE html>
<html lang="{sprak}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<meta name="description" content="{beskr}">
<meta name="generator" content="Skillverket utbildningsmodul.py">
<title>{E(spec['titel'])}</title>
<style>{css}</style>
</head>
<body>
<a class="hoppa" href="#innehall">Hoppa till innehållet</a>
{utkast}<header class="topp"><div class="inre"><p class="meta">{E(spec.get('utgivare', ''))}</p><h1>{E(spec['titel'])}</h1>
<p>{E(spec.get('undertitel', ''))}</p><p class="meta">{E(meta)}</p></div></header>
<div class="layout"><nav class="inneh" aria-label="Modulens avsnitt"><h2>Innehåll</h2><ol>{nav}</ol>
<div class="framsteg"><label for="framsteg" id="framsteg-text">0 av {len(alla)} avsnitt klara</label><progress id="framsteg" max="{len(alla)}" value="0"></progress></div></nav>
<main id="innehall" tabindex="-1">{''.join(sektioner)}{facit_html(spec, termer, kallor)}</main></div>
<footer><div class="inre"><p>{E(spec.get('utgivare', ''))} · {gr} Modulen gör inga nätverksanrop och spårar inte dig.
{'Framsteg sparas bara i den här webbläsaren.' if spec.get('spara_framsteg') else 'Inget sparas när du stänger sidan.'}</p>
<p>Byggd med Skillverkets mall (CC BY 4.0). Skriv ut sidan för en version med alla avsnitt och facit.</p></div></footer>
<script>{js}</script>
</body>
</html>
"""


def bygg_md(spec: dict) -> str:
    def ren(s):
        s = re.sub(r"\[\[([^\]|]+)(\|[^\]]+)?\]\]", r"\1", str(s))
        kmap = {k["id"]: i + 1 for i, k in enumerate(spec.get("kallor", []))}
        return re.sub(r"\[källa:([^\]]+)\]", lambda m: f"[{kmap.get(m.group(1), '?')}]", s)
    L = [f"# {spec['titel']}", "", spec.get("undertitel", ""), ""]
    if not spec.get("granskad"):
        L += ["> **Utkast** – inte granskat av sakkunnig.", ""]
    if spec.get("larandemal"):
        L += ["**Efter modulen ska du**", ""] + [f"- {ren(m)}" for m in spec["larandemal"]] + [""]
    facit = []
    for n, a in enumerate(spec["avsnitt"], 1):
        L += [f"## {n}. {a['rubrik']}", ""]
        for b in a.get("innehall", []):
            t = b["typ"]
            if t == "text":
                L += [ren(b["text"]), ""]
            elif t == "lista":
                L += [f"- {ren(p)}" for p in b["punkter"]] + [""]
            elif t == "faktaruta":
                L += [f"> **{ren(b.get('rubrik', 'Fakta'))}** {ren(b['text'])}", ""]
            elif t == "exempel":
                L += [f"**{ren(b.get('rubrik', 'Exempel'))}**", "", f"- Före: {ren(b['fore'])}", f"- Efter: {ren(b['efter'])}", ""]
            elif t == "fraga":
                L += [f"**Fråga:** {ren(b['fraga'])}", ""] + [f"- {chr(97 + i)}) {ren(x['text'])}" for i, x in enumerate(b["alternativ"])] + [""]
                facit.append(f"- {ren(b['fraga'])} – rätt: " + ", ".join(chr(97 + i) for i, x in enumerate(b["alternativ"]) if x.get("ratt"))
                             + f". {ren(b.get('forklaring', ''))}")
            elif t == "scenario":
                L += [f"**Scenario: {b.get('rubrik', '')}**", ""]
                ids = list(b["noder"])
                for i, (nid, nd) in enumerate(b["noder"].items(), 1):
                    L.append(f"{i}. {ren(nd.get('text', ''))}" + (f" *({nd.get('utfall', 'slut')})*" if nd.get("slut") else ""))
                    for v in nd.get("val", []):
                        L.append(f"   - {v['text']} → {ids.index(v['till']) + 1}")
                L.append("")
    if spec.get("ordlista"):
        L += ["## Ordlista", ""] + [f"- **{x['term']}** – {ren(x['forklaring'])}" for x in spec["ordlista"]] + [""]
    if facit:
        L += ["## Facit", ""] + facit + [""]
    if spec.get("kallor"):
        L += ["## Källor", ""] + [f"{i}. {k['titel']}" + (f" – {k['utgivare']}" if k.get("utgivare") else "") + (f". {k['url']}" if k.get("url") else "")
                                  for i, k in enumerate(spec["kallor"], 1)]
    return "\n".join(L) + "\n"


def bygg_rapport(spec, varn, stat) -> str:
    t = theme(spec.get("uttryck", "pedagogisk"))
    L = [f"# Kontrollrapport – {spec['titel']}", "",
         f"- Avsnitt: {stat['avsnitt']}, frågor: {stat['fragor']}, scenarier: {stat['scenarier']}",
         f"- Källor: {len(spec.get('kallor', []))}, ordlisteposter: {len(spec.get('ordlista', []))}",
         f"- Granskning: {'granskad av ' + spec['granskad']['av'] if spec.get('granskad') else 'inte granskad (utkastbanderoll visas)'}",
         f"- Framsteg i localStorage: {'ja' if spec.get('spara_framsteg') else 'nej'}; nätverkstrafik: ingen (CSP default-src 'none')",
         "", "## Läsbarhet per avsnitt (LIX)", "", "| Avsnitt | Ord | LIX | Nivå |", "|---|---|---|---|"]
    for rub, lx in stat["lix"]:
        L.append(f"| {rub} | {lx['ord']} | {lx['lix']} | {lix_niva(lx['lix'])} |")
    L += ["", "LIX är ett grovt mått på ordlängd och meningslängd – det säger inget om struktur, begrepp eller tilltal.",
          "", "## Tema och kontrast", ""]
    L += [f"- {x}" for x in check_theme(t)] or ["- Temats färger uppfyller WCAG 2.2 (4,5:1 för text)."]
    L += ["", "## Manuella kontroller som återstår", "",
          "- [ ] Sakgranskning av ämnesexpert (fakta, lagrum, aktualitet)",
          "- [ ] Tangentbordstest: Tab genom hela modulen, svara på en fråga och gå igenom ett scenario utan mus",
          "- [ ] Skärmläsartest (t.ex. NVDA eller VoiceOver): rubriker, frågor som grupper, återkoppling läses upp",
          "- [ ] Zoom 200 % och smal skärm (320 px) utan horisontell rullning",
          "- [ ] Utskrift: alla avsnitt, scenarier i textform och facit kommer med"]
    if varn:
        L += ["", "## Varningar", ""] + [f"- {v}" for v in varn]
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygger en fristående, tillgänglig HTML-utbildningsmodul.")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation")
    ap.add_argument("--html", help="utfil för modulen")
    ap.add_argument("--md", help="textversion med facit")
    ap.add_argument("--rapport", help="kontrollrapport i Markdown")
    ap.add_argument("--exempel", action="store_true", help="skriv ut en exempelspecifikation")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(EXEMPEL, ensure_ascii=False, indent=2))
        return 0
    if not a.spec:
        ap.error("ange en specifikation eller --exempel")
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    try:
        varn, stat = validera(spec)
    except SpecFel as e:
        print(f"FEL: {e}", file=sys.stderr)
        return 2
    skrivna = []
    if a.html:
        Path(a.html).write_text(bygg_html(spec), encoding="utf-8")
        skrivna.append(a.html)
    if a.md:
        Path(a.md).write_text(bygg_md(spec), encoding="utf-8")
        skrivna.append(a.md)
    if a.rapport:
        Path(a.rapport).write_text(bygg_rapport(spec, varn, stat), encoding="utf-8")
        skrivna.append(a.rapport)
    print(f"Modul '{spec['titel']}': {stat['avsnitt']} avsnitt, {stat['fragor']} frågor, {stat['scenarier']} scenarier.")
    for s in skrivna:
        print(f"  skrev {s}")
    for rub, lx in stat["lix"]:
        print(f"  LIX {lx['lix']:>3} ({lix_niva(lx['lix'])}): {rub}")
    for v in varn:
        print(f"VARNING: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

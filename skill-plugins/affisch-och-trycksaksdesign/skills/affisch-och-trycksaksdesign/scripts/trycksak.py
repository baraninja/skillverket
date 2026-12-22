#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger affischer, flygblad, roll-ups och foldrar som tryckfärdig PDF från en JSON-specifikation.

Produkter (fältet "produkt"):
  affisch   en sida, A-format eller egen storlek (t.ex. "500x700mm")
  flygblad  fram- och baksida (A5, A6 eller DL)
  rollup    en sida 850 × 2000 mm (eller rollup-1000), med fotzon som inte ska bära innehåll
  folder    A4 tredelad (rullfals): utsida och insida med smalare infälld panel

Utdata:
  --pdf FIL         tryck-PDF med utfall, skärmärken (och falsmärken), TrimBox/BleedBox och inbäddade typsnitt
  --pdf-skarm FIL   samma utan utfall och märken, för granskning och e-post (inte tillgänglighetsanpassad PDF)
  --svg FIL         första sidan som SVG (slutformat + utfall)
  --png FIL         förhandsvisning av första sidan (samma rendering som PDF:en)
  --pptx FIL        redigerbar PowerPoint, en bild per sida i slutformat + utfall
  --rapport FIL     tryckrapport i Markdown: format, utfall, typsnitt, kontrast, läsavstånd, färger, QR, checklista
  --text FIL        textversion i Markdown (för webben och skärmläsare)
  --exempel         skriv ut en exempelspecifikation

Kräver skillverket_design.py, skillverket_ritning.py, skillverket_tryck.py och skillverket_qr.py (samma mapp), matplotlib för PDF/PNG och
python-pptx för PPTX. Gör inga nätverksanrop och raderar inga filer. Licens Apache-2.0 (Skillverket).

Ärlig begränsning: PDF:en är RGB utan utdataprofil (inte PDF/X). Se tryckrapporten för vad tryckeriet behöver göra.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skillverket_design import check_theme, contrast_ratio, load_profile, mix, readable_text, theme  # noqa: E402
from skillverket_ritning import Scene  # noqa: E402
import skillverket_qr  # noqa: E402
import skillverket_tryck as tr  # noqa: E402

PRODUKTER = {"affisch": "A3", "flygblad": "A5", "rollup": "rollup-850", "folder": "A4"}
PT_MM = 25.4 / 72

EXEMPEL = {
    "produkt": "affisch", "format": "A3", "utfall_mm": 3, "skarmarken": True, "uttryck": "redaktionell",
    "lasavstand_m": {"rubrik": 4, "brodtext": 1},
    "innehall": {
        "etikett": "Öppet hus", "rubrik": "Välkommen till nya biblioteket i Norrby",
        "underrubrik": "Kom och se lokalerna, låna med dig en bok och träffa personalen.",
        "nar": "Lördag 17 april 2027, kl. 11–15", "var": "Norrby bibliotek, Torggatan 4",
        "punkter": ["Sagostund kl. 11.30 och 13.30", "Visning av makerspace", "Kaffe och saft"],
        "uppmaning": "Fri entré – ingen anmälan",
        "qr": {"url": "https://www.exempelkommun.se/bibliotek", "text": "Läs mer om programmet"},
        "kontakt": "Frågor? Ring 0123-45 67 89", "avsandare": "Exempelkommun (fiktivt exempel)",
        "sprakversioner": [{"sprak": "English", "text": "Open house at the new library on 17 April, 11 am – 3 pm. Free entry."}],
    },
}


class SpecFel(Exception):
    pass


# ---------------------------------------------------------------- tumregler (Skillverkets rekommendationer)

def versalhojd_mm(size_pt: float) -> float:
    """Ungefärlig versalhöjd för ett sans-serif-typsnitt (cirka 0,72 av teckengraden)."""
    return size_pt * PT_MM * 0.72


def lasavstand_m(size_pt: float) -> float:
    """Grovt största läsavstånd: cirka 3 mm versalhöjd per meter (tumregel, se references/tryckteknik.md)."""
    return versalhojd_mm(size_pt) / 3.0


def min_storlek_for(avstand_m: float) -> float:
    """Minsta teckengrad (pt) som enligt tumregeln går att läsa på avståndet."""
    return math.ceil(avstand_m * 3.0 / (PT_MM * 0.72) * 2) / 2


def qr_min_mm(avstand_m: float, moduler: int) -> float:
    """QR-kodens minsta sida inklusive tyst zon: störst av 20 mm, avstånd/10 och 0,5 mm per modul."""
    return max(20.0, avstand_m * 1000 / 10, skillverket_qr.min_size_mm(moduler))


# ---------------------------------------------------------------- validering

def validera(spec: dict) -> list[str]:
    varn = []
    prod = spec.get("produkt", "affisch")
    if prod not in PRODUKTER:
        raise SpecFel(f"Okänd produkt '{prod}'. Välj bland: {', '.join(PRODUKTER)}.")
    inn = spec.get("innehall") or {}
    if not inn.get("rubrik"):
        raise SpecFel("'innehall.rubrik' saknas – en trycksak behöver en rubrik som säger vad det gäller.")
    if not inn.get("avsandare"):
        raise SpecFel("'innehall.avsandare' saknas – läsaren ska se vem som står bakom.")
    if len(inn["rubrik"]) > 70:
        varn.append(f"Rubriken har {len(inn['rubrik'])} tecken – på avstånd fungerar sällan mer än 6–8 ord.")
    words = len(" ".join([inn.get("brodtext", "")] + inn.get("punkter", [])).split())
    if prod in ("affisch", "rollup") and words > 60:
        varn.append(f"Brödtext och punkter har {words} ord – en affisch läses i förbifarten; sikta på under 40.")
    if inn.get("qr"):
        url = inn["qr"].get("url", "")
        if not re.match(r"^https://", url):
            varn.append("QR-adressen börjar inte med https:// – kontrollera adressen.")
        if not inn["qr"].get("visa_adress", True) is False and len(url) > 45:
            varn.append("Adressen under QR-koden är lång – överväg en kort adress som också går att skriva in för hand.")
    b = float(spec.get("utfall_mm", 3))
    if not 0 <= b <= 20:
        raise SpecFel("utfall_mm ska vara mellan 0 och 20.")
    if prod == "rollup" and b < 3:
        varn.append("Roll-up: många tryckerier vill ha mer utfall än 3 mm – fråga efter deras mall.")
    txt = json.dumps(inn, ensure_ascii=False)
    if re.search(r"[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]", txt):
        varn.append("Texten innehåller höger-till-vänster-skrift (t.ex. arabiska, persiska eller hebreiska). PDF och PNG från "
                    "matplotlib formar inte sådan skrift korrekt – använd SVG eller HTML i webbläsare, eller låt en formgivare "
                    "sätta texten i ett DTP-program. Låt alltid en person som behärskar språket granska.")
    if re.search(r"\b(?:(?:19|20)\d{6}[-+]?|\d{6}[-+])\d{4}\b", txt):
        raise SpecFel("Innehållet ser ut att innehålla ett personnummer – ta bort det.")
    return varn


# ---------------------------------------------------------------- layout

class Layout:
    def __init__(self, spec: dict, profil: dict | None = None):
        self.spec = spec
        self.inn = spec["innehall"]
        self.prod = spec.get("produkt", "affisch")
        self.t = theme(spec.get("uttryck", "redaktionell"), profil)
        self.hfont = self.t["font_heading"] if spec.get("rubriktypsnitt") is None else spec["rubriktypsnitt"]
        self.font = spec.get("brodtypsnitt") or self.t["font_body"]
        if self.prod == "affisch" and spec.get("uttryck", "redaktionell") == "redaktionell" and not profil:
            self.font = "Arial"  # brödtext i sans-serif är lättare att läsa på avstånd
        self.b = tr.mm(float(spec.get("utfall_mm", 3)))
        fmt = spec.get("format") or PRODUKTER[self.prod]
        self.fmt = fmt
        self.tw, self.th = tr.paper_pt(fmt, landscape=bool(spec.get("liggande")))
        if self.prod == "folder":
            self.tw, self.th = tr.paper_pt("A4", landscape=True)
        self.u = self.tw / tr.mm(210) if self.prod != "rollup" else self.tw / tr.mm(300)
        self.logg = []          # (text, storlek, fg, bg, nivå)
        self.folds: list[list[float]] = []
        self.qr_info = None

    # -------------------------------------------------------- hjälp
    def scen(self, titel):
        return Scene(self.tw + 2 * self.b, self.th + 2 * self.b, bg="#FFFFFF", title=titel,
                     desc=self.alt_text(), font=self.font, font_web=self.t["font_web"])

    def alt_text(self):
        i = self.inn
        delar = [i.get("etikett"), i["rubrik"], i.get("underrubrik"), i.get("nar"), i.get("var"), i.get("uppmaning"),
                 f"Avsändare: {i['avsandare']}"]
        return ". ".join(d.rstrip(".") for d in delar if d) + "."

    def text(self, sc, x, y, w, s, size, fg, bg, niva, bold=False, font=None, lh=1.2, **kw):
        it = tr.put_text(sc, x, y, w, s, size, font=font or self.font, bold=bold, color=fg, lh=lh, **kw)
        self.logg.append((str(s), size, fg, bg, niva, bold))
        return it

    # -------------------------------------------------------- block
    def hero(self, sc, x, y, w, h, extend):
        """Färgfält med etikett, rubrik och underrubrik. extend = (vänster, topp, höger) ut i utfallet."""
        t, inn = self.t, self.inn
        acc = t["accent"]
        on = readable_text(acc)
        ex0, ey0, ex1 = extend
        sc.rect(x - ex0, y - ey0, w + ex0 + ex1, h + ey0, fill=acc, name="Färgfält")
        if self.spec.get("uttryck", "redaktionell") not in ("institutionell", "vetenskaplig"):
            r = w * 0.42
            sc.ellipse(x + w - r * 0.35, y + h * 0.12, r, fill=mix(acc, "#FFFFFF", 0.10), name="Dekor")
            sc.ellipse(x + w - r * 0.35, y + h * 0.12, r * 0.55, fill=mix(acc, t["accent2"], 0.35), name="Dekor")
        pad = max(tr.mm(10), w * 0.08)
        iw = w - 2 * pad
        yy = y + pad
        if inn.get("etikett"):
            es = max(9.0, 13 * self.u)
            ebg = t["accent2"]
            while contrast_ratio(readable_text(ebg), ebg) < 4.5:
                ebg = mix(ebg, "#000000", 0.12)
            ew = tr.text_width(inn["etikett"].upper(), es, self.font, True) + es * 1.6
            sc.rect(x + pad, yy, ew, es * 2, fill=ebg, rx=es * 0.2)
            self.text(sc, x + pad, yy, ew, inn["etikett"].upper(), es, readable_text(ebg), ebg, "etikett",
                      bold=True, align="center", h=es * 2, valign="middle")
            yy += es * 2 + tr.mm(6) * self.u
        avail = y + h - pad - yy
        sub = inn.get("underrubrik")
        sub_s = min(22 * self.u, max(12, 16 * self.u))
        sub_h = len(tr.wrap(sub, iw * 0.9, sub_s, self.font)) * sub_s * 1.3 + tr.mm(5) if sub else 0
        rs = tr.fit_size(inn["rubrik"], iw, (avail - sub_h) * 0.98, 96 * self.u, 20, self.hfont, bold=True, lh=1.04)
        hy = y + h - pad - sub_h - len(tr.wrap(inn["rubrik"], iw, rs, self.hfont, True)) * rs * 1.04
        ri = self.text(sc, x + pad, hy, iw, inn["rubrik"], rs, on, acc, "rubrik", bold=True, font=self.hfont, lh=1.04)
        if sub:
            self.text(sc, x + pad, ri["y"] + ri["h"] + tr.mm(4), iw * 0.9, sub, sub_s, on, acc, "underrubrik", lh=1.3)

    def fakta(self, sc, x, y, w, size):
        """När och var i stora block med etiketter. Returnerar ny y."""
        t, inn = self.t, self.inn
        rows = [(k, inn[k]) for k in ("nar", "var") if inn.get(k)]
        if not rows:
            return y
        lab = {"nar": "När", "var": "Var"}
        colw = (w - tr.mm(6)) / len(rows) if len(rows) > 1 and w > tr.mm(150) else w
        yy, maxh = y, 0
        for i, (k, v) in enumerate(rows):
            cx = x + (i * (colw + tr.mm(6)) if colw < w else 0)
            cy = y if colw < w else yy
            self.text(sc, cx, cy, colw, lab[k].upper(), size * 0.5, t["accent"], "#FFFFFF", "etikett", bold=True, tracking=1)
            it = self.text(sc, cx, cy + size * 0.75, colw, v, size, t["text"], "#FFFFFF", "fakta", bold=True,
                           font=self.hfont, lh=1.15)
            hh = it["y"] + it["h"] - cy
            if colw < w:
                maxh = max(maxh, hh)
            else:
                yy = cy + hh + size * 0.6
        return (y + maxh + size * 0.6) if colw < w else yy

    def brod(self, sc, x, y, w, size):
        t, inn = self.t, self.inn
        if inn.get("brodtext"):
            it = self.text(sc, x, y, w, inn["brodtext"], size, t["text"], "#FFFFFF", "brodtext", lh=1.35)
            y = it["y"] + it["h"] + size * 0.6
        for p in inn.get("punkter", []):
            sc.rect(x, y + size * 0.42, size * 0.42, size * 0.42, fill=t["accent"])
            it = self.text(sc, x + size * 1.0, y, w - size * 1.0, p, size, t["text"], "#FFFFFF", "brodtext", lh=1.3)
            y = it["y"] + it["h"] + size * 0.35
        return y

    def uppmaning(self, sc, x, y, w, size):
        t, inn = self.t, self.inn
        if not inn.get("uppmaning"):
            return y
        bg = t["accent2"]
        while contrast_ratio(readable_text(bg), bg) < 4.5:
            bg = mix(bg, "#000000", 0.12)
        lines = tr.wrap(inn["uppmaning"], w - size * 1.6, size, self.font, True)
        h = len(lines) * size * 1.2 + size * 1.1
        bw = min(w, max(tr.text_width(ln, size, self.font, True) for ln in lines) + size * 1.6)
        sc.rect(x, y, bw, h, fill=bg, rx=size * 0.25)
        self.text(sc, x + size * 0.8, y, bw - size * 1.6 + 2, inn["uppmaning"], size, readable_text(bg), bg, "uppmaning",
                  bold=True, h=h, valign="middle")
        return y + h + size * 0.8

    def qr(self, sc, x, y, size_pt, avstand=0.5, cap_size=10, align="left"):
        q = self.inn.get("qr")
        if not q:
            return 0
        m = skillverket_qr.qr_matrix(q["url"], q.get("niva", "M"))
        need = tr.mm(qr_min_mm(avstand, len(m)))
        if size_pt < need:
            size_pt = need
        skillverket_qr.draw_qr(sc, m, x, y, size_pt, dark="#000000", light="#FFFFFF")
        self.qr_info = {"url": q["url"], **skillverket_qr.info(q["url"], q.get("niva", "M")),
                        "storlek_mm": round(size_pt * PT_MM, 1), "min_mm": round(need * PT_MM, 1), "avstand_m": avstand}
        cy = y + size_pt + cap_size * 0.4
        if q.get("text"):
            cw = size_pt * 1.8
            cx = x if align == "left" else x + size_pt - cw
            it = self.text(sc, cx, cy, cw, q["text"], cap_size, self.t["text"], "#FFFFFF", "qr", bold=True, align=align)
            cy = it["y"] + it["h"]
        if q.get("visa_adress", True):
            short = re.sub(r"^https://(www\.)?", "", q["url"]).rstrip("/")
            cw = size_pt * 1.8
            cx = x if align == "left" else x + size_pt - cw
            self.text(sc, cx, cy + 1, cw, short, max(8.0, cap_size * 0.85), self.t["muted"], "#FFFFFF", "qr", align=align)
        return size_pt

    def sprak_hojd(self, w, size):
        sv = self.inn.get("sprakversioner") or []
        if not sv:
            return 0
        gap = tr.mm(4)
        cw = (w - gap * (len(sv) - 1)) / len(sv)
        inner = cw - size * 1.4
        return max(size * 0.6 + size * 0.75 * 1.2 + size * 0.2
                   + len(tr.wrap(s["text"], inner, size, self.font)) * size * 1.3 + size * 0.6 for s in sv)

    def sprak(self, sc, x, y, w, size):
        t = self.t
        sv = self.inn.get("sprakversioner") or []
        if not sv:
            return y
        gap = tr.mm(4)
        cw = (w - gap * (len(sv) - 1)) / len(sv)
        h = self.sprak_hojd(w, size)
        for i, s in enumerate(sv):
            cx = x + i * (cw + gap)
            sc.rect(cx, y, cw, h, fill=t["panel"], rx=tr.mm(1.5), name=f"Språkversion {s['sprak']}")
            lab = self.text(sc, cx + size * 0.7, y + size * 0.6, cw - size * 1.4, s["sprak"].upper(), max(8.0, size * 0.75),
                            t["accent"], t["panel"], "sprak", bold=True, tracking=0.8)
            self.text(sc, cx + size * 0.7, lab["y"] + lab["h"] + size * 0.2, cw - size * 1.4, s["text"], size,
                      t["text"], t["panel"], "sprak", lh=1.3)
        return y + h + size

    def fot(self, sc, x, y, w, h_bar, size, ext=(0, 0, 0), kontakt=True):
        """Avsändarlist längst ned (ut i utfallet). ext = (vänster, nedåt, höger)."""
        t, inn = self.t, self.inn
        bg = t["text"]
        sc.rect(x - ext[0], y, w + ext[0] + ext[2], h_bar + ext[1], fill=bg, name="Avsändarlist")
        pad = max(tr.mm(8), w * 0.08)
        self.text(sc, x + pad, y, w * 0.55 if kontakt else w - 2 * pad, inn["avsandare"], size * 1.15, readable_text(bg), bg, "avsandare", bold=True,
                  h=h_bar, valign="middle", font=self.hfont)
        if kontakt and inn.get("kontakt"):
            self.text(sc, x + w * 0.45, y, w * 0.55 - pad, inn["kontakt"], size, readable_text(bg), bg, "kontakt",
                      align="right", h=h_bar, valign="middle")

    # -------------------------------------------------------- produkter
    def affisch(self):
        sc = self.scen(self.inn["rubrik"])
        b, W, H, u = self.b, self.tw, self.th, self.u
        avst = self.spec.get("lasavstand_m", {})
        bar_h = max(tr.mm(14), 20 * u)
        hero_h = H * (0.5 if self.tw < self.th else 0.56)
        self.hero(sc, b, b, W, hero_h, (b, b, b))
        m = max(tr.mm(10), W * 0.08)
        x, y, w = b + m, b + hero_h + m * 0.6, W - 2 * m
        fsize = max(min_storlek_for(avst.get("fakta", 2)), 24 * u)
        y = self.fakta(sc, x, y, w, fsize)
        bsize = max(min_storlek_for(avst.get("brodtext", 1)), 13.5 * u)
        q = self.inn.get("qr")
        qsize = max(tr.mm(30) * u, tr.mm(qr_min_mm(avst.get("qr", 0.5), 33))) if q else 0
        tw_ = w - (qsize + tr.mm(10) if q else 0)
        y0 = y
        y = self.brod(sc, x, y, tw_, bsize)
        y = self.uppmaning(sc, x, y + bsize * 0.2, tw_, bsize * 1.1)
        foot_top = b + H - bar_h
        sv_h = 0
        if self.inn.get("sprakversioner"):
            sv_h = self.sprak_hojd(w, bsize * 0.85)
            self.sprak(sc, x, foot_top - m * 0.5 - sv_h, w, bsize * 0.85)
        if q:
            self.qr(sc, x + w - qsize, y0, qsize, avst.get("qr", 0.5), bsize * 0.8, align="right")
        self.fot(sc, b, foot_top, W, bar_h, 10.5 * u, (b, b, b))
        limit = foot_top - (sv_h + m * 0.5 if sv_h else 0)
        if y > limit:
            sc.warnings.append("Innehållet ryms inte ovanför språkrutorna/avsändarlisten – korta texten.")
        return [sc]

    def rollup(self):
        sc = self.scen(self.inn["rubrik"])
        b, W, H = self.b, self.tw, self.th
        self.u = W / tr.mm(300)
        u = self.u
        fotzon = tr.mm(float(self.spec.get("fotzon_mm", 200)))
        bar_h = tr.mm(70)
        m = W * 0.08
        # överdel: avsändare
        sc.rect(0, 0, W + 2 * b, b + tr.mm(110), fill="#FFFFFF")
        self.text(sc, b + m, b + tr.mm(40), W - 2 * m, self.inn["avsandare"], 15 * u, self.t["text"], "#FFFFFF",
                  "avsandare", bold=True, font=self.hfont)
        hero_y, hero_h = b + tr.mm(110), H * 0.44
        self.hero(sc, b, hero_y, W, hero_h, (b, 0, b))
        y = hero_y + hero_h + m * 0.6
        x, w = b + m, W - 2 * m
        y = self.fakta(sc, x, y, w, 20 * u)
        y = self.brod(sc, x, y, w, 13 * u)
        y = self.uppmaning(sc, x, y + tr.mm(10), w, 15 * u)
        if self.inn.get("qr"):
            qs = tr.mm(qr_min_mm(self.spec.get("lasavstand_m", {}).get("qr", 1.0), 33))
            self.qr(sc, x, y + tr.mm(10), max(qs, tr.mm(110)), 1.0, 10 * u)
        zone_y = b + H - fotzon
        sc.rect(0, zone_y, W + 2 * b, fotzon + b, fill=self.t["accent"], name="Fotzon")
        if self.spec.get("visa_fotzon", True):
            sc.line([(b, zone_y), (b + W, zone_y)], stroke="#FFFFFF", sw=1, dash="6 6")
        self.text(sc, b + m, zone_y + tr.mm(25), w, self.inn.get("kontakt", ""), 12 * u, readable_text(self.t["accent"]),
                  self.t["accent"], "kontakt")
        if y > zone_y:
            sc.warnings.append("Innehåll hamnar i fotzonen, som kan döljas av stativet – korta texten.")
        return [sc]

    def flygblad(self):
        fram = self.scen(self.inn["rubrik"] + " – framsida")
        b, W, H, u = self.b, self.tw, self.th, self.u
        bar_h = max(tr.mm(12), 18 * u)
        hero_h = H * 0.62
        self.hero(fram, b, b, W, hero_h, (b, b, b))
        m = max(tr.mm(8), W * 0.08)
        y = self.fakta(fram, b + m, b + hero_h + m * 0.6, W - 2 * m, max(15, 22 * u))
        self.uppmaning(fram, b + m, y, W - 2 * m, max(11, 14 * u))
        self.fot(fram, b, b + H - bar_h, W, bar_h, max(8.5, 10 * u), (b, b, b))
        bak = self.scen(self.inn["rubrik"] + " – baksida")
        x, w = b + m, W - 2 * m
        yy = b + m
        it = self.text(bak, x, yy, w, self.inn.get("bak_rubrik", "Det här händer"), max(16, 24 * u), self.t["text"],
                       "#FFFFFF", "rubrik", bold=True, font=self.hfont)
        bak.rect(x, it["y"] + it["h"] + tr.mm(2), tr.mm(16), tr.mm(1.2), fill=self.t["accent"])
        yy = self.brod(bak, x, it["y"] + it["h"] + tr.mm(7), w, max(10, 12 * u))
        if self.inn.get("qr"):
            qs = tr.mm(qr_min_mm(0.4, 33))
            self.qr(bak, x, yy + tr.mm(4), max(qs, tr.mm(26)), 0.4, max(8.5, 9.5 * u))
            yy += max(qs, tr.mm(26)) + tr.mm(18)
        if self.inn.get("sprakversioner"):
            self.sprak(bak, x, yy + tr.mm(2), w, max(8.5, 10 * u))
        self.fot(bak, b, b + H - bar_h, W, bar_h, max(8.5, 10 * u), (b, b, b))
        return [fram, bak]

    def folder(self):
        """A4 rullfals. Utsida: [infälld panel 97 | baksida 100 | framsida 100], insida: [100 | 100 | 97]."""
        b, W, H = self.b, self.tw, self.th
        self.u = tr.mm(100) / tr.mm(210)
        u = 1.0
        pw = [tr.mm(97), tr.mm(100), tr.mm(100)]
        pi = [tr.mm(100), tr.mm(100), tr.mm(97)]
        self.folds = [[97, 197], [100, 200]]
        m = tr.mm(8)
        inn = self.inn
        pan = inn.get("paneler", {})
        ut = self.scen(inn["rubrik"] + " – utsida")
        # framsida (höger)
        fx = b + pw[0] + pw[1]
        self.u = 1.0
        self.hero(ut, fx, b, pw[2], H * 0.66, (0, b, b))
        y = self.fakta(ut, fx + m, b + H * 0.66 + m, pw[2] - 2 * m, 14)
        self.uppmaning(ut, fx + m, y, pw[2] - 2 * m, 11)
        self.fot(ut, fx, b + H - tr.mm(16), pw[2], tr.mm(16), 10, (0, b, b), kontakt=False)
        # baksida (mitten): kontakt, QR, avsändare
        bx = b + pw[0]
        y = b + m + tr.mm(4)
        it = self.text(ut, bx + m, y, pw[1] - 2 * m, "Kontakt", 17, self.t["text"], "#FFFFFF", "rubrik", bold=True, font=self.hfont)
        y = it["y"] + it["h"] + tr.mm(3)
        for rad in pan.get("kontakt", [inn.get("kontakt", "")]):
            it = self.text(ut, bx + m, y, pw[1] - 2 * m, rad, 10.5, self.t["text"], "#FFFFFF", "brodtext", lh=1.35)
            y = it["y"] + it["h"] + tr.mm(2)
        if inn.get("qr"):
            self.qr(ut, bx + m, y + tr.mm(6), tr.mm(28), 0.4, 9)
        ut.line([(bx + m, b + H - tr.mm(24)), (bx + pw[1] - m, b + H - tr.mm(24))], stroke="#C8C8C8", sw=0.6)
        self.text(ut, bx + m, b + H - tr.mm(20), pw[1] - 2 * m, inn["avsandare"], 9.5, self.t["muted"], "#FFFFFF", "avsandare")
        # infälld panel (vänster)
        self._panel(ut, b, pw[0], pan.get("infalld"), m)
        insida = self.scen(inn["rubrik"] + " – insida")
        insida.rect(0, 0, W + 2 * b, b + tr.mm(5), fill=self.t["accent"], name="Dekorband")
        x0 = b
        for k, key in enumerate(["insida_1", "insida_2", "insida_3"]):
            self._panel(insida, x0, pi[k], pan.get(key), m, first=(k == 0))
            x0 += pi[k]
        if inn.get("sprakversioner"):
            sw_ = pi[2] - 2 * m
            self.sprak(insida, b + pi[0] + pi[1] + m, b + H - m - self.sprak_hojd(sw_, 9.5), sw_, 9.5)
        return [ut, insida]

    def _panel(self, sc, x, w, p, m, first=False):
        if not p:
            return
        t = self.t
        y = self.b + m + tr.mm(4)
        if p.get("rubrik"):
            it = self.text(sc, x + m, y, w - 2 * m, p["rubrik"], 17, t["text"], "#FFFFFF", "rubrik", bold=True, font=self.hfont)
            sc.rect(x + m, it["y"] + it["h"] + tr.mm(1.5), tr.mm(12), tr.mm(1), fill=t["accent"])
            y = it["y"] + it["h"] + tr.mm(6)
        if p.get("text"):
            it = self.text(sc, x + m, y, w - 2 * m, p["text"], 10.5, t["text"], "#FFFFFF", "brodtext", lh=1.4)
            y = it["y"] + it["h"] + tr.mm(3)
        for q in p.get("punkter", []):
            sc.rect(x + m, y + 4.4, 4.4, 4.4, fill=t["accent"])
            it = self.text(sc, x + m + 11, y, w - 2 * m - 11, q, 10.5, t["text"], "#FFFFFF", "brodtext", lh=1.35)
            y = it["y"] + it["h"] + tr.mm(1.5)
        if p.get("faktaruta"):
            y += tr.mm(3)
            lines = tr.wrap(p["faktaruta"], w - 2 * m - tr.mm(8), 10, self.font)
            h = len(lines) * 10 * 1.35 + tr.mm(8)
            sc.rect(x + m, y, w - 2 * m, h, fill=t["panel"], rx=tr.mm(1.5))
            self.text(sc, x + m + tr.mm(4), y + tr.mm(4), w - 2 * m - tr.mm(8), p["faktaruta"], 10, t["text"], t["panel"],
                      "brodtext", lh=1.35)
            y += h
        if y > self.b + self.th - m:
            sc.warnings.append(f"Panelen '{p.get('rubrik', '')}' rymmer inte all text – korta den.")

    def bygg(self) -> list[Scene]:
        return getattr(self, self.prod)()

    # -------------------------------------------------------- kontroller
    def kontroller(self) -> dict:
        avst = self.spec.get("lasavstand_m", {})
        kontrast, smatt, lasbarhet = [], [], []
        for s, size, fg, bg, niva, bold in self.logg:
            r = contrast_ratio(fg, bg)
            krav = 3.0 if (size >= 18 or (bold and size >= 14)) else 4.5
            if r < krav:
                kontrast.append(f"'{s[:40]}' har kontrast {r}:1 (krav {krav}:1).")
            if size < 9 and niva not in ("qr",):
                smatt.append(f"'{s[:40]}' är {size:.1f} pt – under 9 pt är svårläst i tryck.")
        niv = {}
        for s, size, fg, bg, niva, bold in self.logg:
            niv[niva] = min(niv.get(niva, 999), size)
        for niva, mal in (("rubrik", avst.get("rubrik")), ("fakta", avst.get("fakta")), ("brodtext", avst.get("brodtext"))):
            if niva in niv:
                d = lasavstand_m(niv[niva])
                rad = {"niva": niva, "storlek_pt": round(niv[niva], 1), "versalhojd_mm": round(versalhojd_mm(niv[niva]), 1),
                       "lasavstand_m": round(d, 1), "mal_m": mal}
                rad["ok"] = None if mal is None else d >= mal
                lasbarhet.append(rad)
        farger = {"Accent": self.t["accent"], "Accent 2": self.t["accent2"], "Text": self.t["text"], "Panel": self.t["panel"]}
        return {"kontrast": kontrast, "smatt": smatt, "lasbarhet": lasbarhet, "farger": farger,
                "fargrisker": tr.farg_risker(farger)}


# ---------------------------------------------------------------- rapporter

def rapport_md(spec, lay: Layout, k: dict, pdfk: dict | None, varn: list[str]) -> str:
    b = float(spec.get("utfall_mm", 3))
    tw, th = round(lay.tw * PT_MM), round(lay.th * PT_MM)
    L = [f"# Tryckrapport – {lay.inn['rubrik']}", "",
         f"Skapad {dt.date.today().isoformat()} med Skillverkets trycksak.py. Kontrollera alltid med tryckeriets egna krav.", "",
         "## Format", "",
         f"- Produkt: {lay.prod}, slutformat {tw} × {th} mm ({lay.fmt}{', liggande' if spec.get('liggande') else ''})",
         f"- Utfall: {b:g} mm på alla sidor (dokumentformat {tw + 2 * b:g} × {th + 2 * b:g} mm)",
         f"- Skärmärken: {'ja' if spec.get('skarmarken', True) else 'nej'}" + (f"; falsmärken vid {lay.folds} mm" if lay.folds else ""),
         ]
    if pdfk:
        L += [f"- PDF: {pdfk['sidor']} sidor, TrimBox {pdfk['trimbox']}, BleedBox {pdfk['bleedbox']}, "
              f"inbäddade typsnitt {pdfk['inbaddade']} ({', '.join(sorted({re.sub(r'^[A-Z]{6}[+]', '', f) for f in pdfk['typsnitt']}))})"]
    L += ["- Färgläge: **RGB utan utdataprofil** (inte PDF/X). Be tryckeriet konvertera med sin profil och begär korrektur.",
          "- Bilder: inga rasterbilder – all grafik och text är vektor.", "",
          "## Läsbarhet på avstånd (tumregel: cirka 3 mm versalhöjd per meter)", "",
          "| Nivå | Minsta storlek | Versalhöjd | Läsbar till cirka | Mål |", "|---|---|---|---|---|"]
    for r in k["lasbarhet"]:
        mal = "–" if r["mal_m"] is None else f"{r['mal_m']} m " + ("✓" if r["ok"] else "✗ för liten")
        L.append(f"| {r['niva']} | {r['storlek_pt']} pt | {r['versalhojd_mm']} mm | {r['lasavstand_m']} m | {mal} |")
    L += ["", "Tumregeln är en grov uppskattning. Skriv ut i full storlek och läs på det avstånd där affischen ska sitta.", "",
          "## Kontrast (WCAG 2.2 som riktmärke)", ""]
    L += [f"- {x}" for x in k["kontrast"]] or ["- All text uppfyller 4,5:1 (3:1 för stor text)."]
    L += [f"- {x}" for x in k["smatt"]]
    L += ["", "## Färger (grov profillös omräkning – inte för tryck)", "", "| Färg | RGB | C M Y K (ungefär) |", "|---|---|---|"]
    for n, h in k["farger"].items():
        L.append(f"| {n} | {h} | {' '.join(str(v) for v in tr.cmyk_naiv(h))} |")
    L += [f"- {x}" for x in k["fargrisker"]]
    if lay.qr_info:
        q = lay.qr_info
        L += ["", "## QR-kod", "", f"- Adress: {q['url']}",
              f"- Version {q['version']} ({q['moduler']} × {q['moduler']} moduler), felkorrigering {q['nivå']} ({q['återställning']})",
              f"- Tryckt storlek {q['storlek_mm']} mm inklusive tyst zon (minst {q['min_mm']} mm för läsavstånd {q['avstand_m']} m)",
              "- Kodad med Skillverkets egen kodare (skillverket_qr.py). **Testa den tryckta koden med minst två mobiler före tryck.**",
              "- Adressen står också i klartext under koden, så att den fungerar utan kamera."]
    L += ["", "## Före tryck – checklista", "",
          "- [ ] Fakta (datum, tider, adresser, telefonnummer) kontrollerade mot underlaget av ansvarig",
          "- [ ] Korrektur läst av någon annan än den som skrev texten",
          "- [ ] Tryckeriets krav på utfall, märken och färgprofil kontrollerade – och PDF:en anpassad",
          "- [ ] Provutskrift i full storlek läst på avstånd",
          "- [ ] QR-koden testad med två mobiler i utskriften",
          "- [ ] Digital version (text eller tillgänglig webbsida) finns för den som inte kan läsa trycket"]
    if varn:
        L += ["", "## Varningar från skriptet", ""] + [f"- {v}" for v in varn]
    return "\n".join(L) + "\n"


def text_md(spec, lay: Layout) -> str:
    i = lay.inn
    L = [f"# {i['rubrik']}", ""]
    for k in ("etikett", "underrubrik"):
        if i.get(k):
            L += [i[k], ""]
    if i.get("nar"):
        L.append(f"**När:** {i['nar']}  ")
    if i.get("var"):
        L.append(f"**Var:** {i['var']}")
    L.append("")
    if i.get("brodtext"):
        L += [i["brodtext"], ""]
    L += [f"- {p}" for p in i.get("punkter", [])]
    for key in ("insida_1", "insida_2", "insida_3", "infalld"):
        p = i.get("paneler", {}).get(key)
        if p:
            L += ["", f"## {p.get('rubrik', '')}", "", p.get("text", "")] + [f"- {q}" for q in p.get("punkter", [])]
            if p.get("faktaruta"):
                L += ["", f"> {p['faktaruta']}"]
    if i.get("uppmaning"):
        L += ["", f"**{i['uppmaning']}**"]
    if i.get("qr"):
        L += ["", f"Läs mer: {i['qr']['url']}"]
    for s in i.get("sprakversioner", []):
        L += ["", f"## {s['sprak']}", "", s["text"]]
    L += ["", f"{i['avsandare']}" + (f" · {i['kontakt']}" if i.get("kontakt") else "")]
    return "\n".join(L).replace("\n\n\n", "\n\n") + "\n"


# ---------------------------------------------------------------- huvudprogram

def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygger affischer, flygblad, roll-ups och foldrar som tryckfärdig PDF.")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation")
    ap.add_argument("--pdf", help="tryck-PDF med utfall och skärmärken")
    ap.add_argument("--pdf-skarm", help="PDF i slutformat utan utfall och märken")
    ap.add_argument("--svg", help="första sidan som SVG")
    ap.add_argument("--png", help="förhandsvisning av första sidan")
    ap.add_argument("--pptx", help="redigerbar PowerPoint")
    ap.add_argument("--rapport", help="tryckrapport i Markdown")
    ap.add_argument("--text", help="textversion i Markdown")
    ap.add_argument("--profil", help="grafisk profil (JSON)")
    ap.add_argument("--exempel", action="store_true", help="skriv ut en exempelspecifikation")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(EXEMPEL, ensure_ascii=False, indent=2))
        return 0
    if not a.spec:
        ap.error("ange en specifikation eller --exempel")
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    try:
        varn = validera(spec)
    except SpecFel as e:
        print(f"FEL: {e}", file=sys.stderr)
        return 2
    lay = Layout(spec, load_profile(a.profil) if a.profil else None)
    varn += [f"Tema: {v}" for v in check_theme(lay.t)]
    sidor = lay.bygg()
    for sc in sidor:
        varn += [w for w in dict.fromkeys(sc.warnings)]
    k = lay.kontroller()
    varn += k["kontrast"] + k["smatt"] + [f"Läsavstånd: {r['niva']} ({r['storlek_pt']} pt) räcker till cirka {r['lasavstand_m']} m, målet är {r['mal_m']} m."
                                          for r in k["lasbarhet"] if r["ok"] is False]
    titel = lay.inn["rubrik"]
    info = f"{titel[:50]} · {lay.prod} {lay.fmt} · utfall {spec.get('utfall_mm', 3)} mm · {dt.date.today().isoformat()}"
    skrivna, pdfk = [], None
    if a.pdf:
        tr.render(sidor, pdf_path=a.pdf, bleed_mm=float(spec.get("utfall_mm", 3)), marks=spec.get("skarmarken", True),
                  folds_mm=lay.folds, info=info, title=titel)
        pdfk = tr.pdf_kontroll(a.pdf)
        skrivna.append(a.pdf)
    if a.pdf_skarm or a.png:
        trimmade = []
        for sc in sidor:
            t2 = Scene(lay.tw, lay.th, bg=sc.bg, title=sc.title, desc=sc.desc, font=sc.font, font_web=sc.font_web)
            for it in sc.items:
                t2.items.append(_flytta(it, -lay.b))
            trimmade.append(t2)
        if a.pdf_skarm:
            tr.render(trimmade, pdf_path=a.pdf_skarm, title=titel)
            skrivna.append(a.pdf_skarm)
        if a.png:
            tr.render(trimmade, png_path=a.png, png_dpi=int(spec.get("png_dpi", 72 if lay.prod == "rollup" else 110)))
            skrivna.append(a.png)
    if a.svg:
        Path(a.svg).write_text(sidor[0].to_svg(), encoding="utf-8")
        skrivna.append(a.svg)
    if a.pptx:
        from pptx import Presentation
        from pptx.util import Emu
        prs = Presentation()
        prs.slide_width, prs.slide_height = Emu(int(sidor[0].width * 12700)), Emu(int(sidor[0].height * 12700))
        for sc in sidor:
            sc.to_pptx(a.pptx, prs=prs)
        prs.save(a.pptx)
        skrivna.append(a.pptx)
    if a.rapport:
        Path(a.rapport).write_text(rapport_md(spec, lay, k, pdfk, varn), encoding="utf-8")
        skrivna.append(a.rapport)
    if a.text:
        Path(a.text).write_text(text_md(spec, lay), encoding="utf-8")
        skrivna.append(a.text)
    print(f"{lay.prod} {lay.fmt}: {len(sidor)} sida/sidor, utfall {spec.get('utfall_mm', 3)} mm.")
    for s in skrivna:
        print(f"  skrev {s}")
    if pdfk:
        print(f"  PDF-kontroll: TrimBox {pdfk['trimbox']}/{pdfk['sidor']}, BleedBox {pdfk['bleedbox']}/{pdfk['sidor']}, "
              f"inbäddade typsnitt {pdfk['inbaddade']}")
    if lay.qr_info:
        q = lay.qr_info
        print(f"  QR: version {q['version']}, {q['storlek_mm']} mm – testa utskriften med två mobiler.")
    for v in dict.fromkeys(varn):
        print(f"VARNING: {v}")
    return 0


def _flytta(it: dict, d: float) -> dict:
    n = dict(it)
    for key in ("x", "cx"):
        if key in n:
            n[key] = n[key] + d
    for key in ("y", "cy"):
        if key in n:
            n[key] = n[key] + d
    for key in ("points",):
        if key in n:
            n[key] = [(px + d, py + d) for px, py in n[key]]
    if n.get("label_box"):
        x, y, w, h = n["label_box"]
        n["label_box"] = (x + d, y + d, w, h)
    return n


if __name__ == "__main__":
    sys.exit(main())

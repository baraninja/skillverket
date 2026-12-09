#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger en infografik från en JSON-specifikation – som SVG och/eller redigerbar PowerPoint (PPTX).

Layoutmotorn placerar moduler i ett grid med tolv kolumner. Modultyper:
  rubrik, hero, nyckeltal, piktogram, jamforelse, tidslinje, process, stapel, linje,
  citat, text, isometrisk
Alla siffror hämtas ur specifikationen; skriptet räknar bara ut axlar, skalor och avrundade
piktogram (och skriver då ut att talet är avrundat). Källan skrivs alltid ut i sidfoten.

Exempel:
  python bygg_infografik.py spec.json --out infografik.svg
  python bygg_infografik.py spec.json --out infografik.pptx
  python bygg_infografik.py spec.json --out infografik.svg --pptx infografik.pptx --beskrivning alt.md
  python bygg_infografik.py --ikoner          # lista ikonerna
  python bygg_infografik.py --exempel         # skriv ut en exempelspecifikation

Kräver: Pythons standardbibliotek, skillverket_design.py och skillverket_ritning.py (samma mapp), python-pptx för PPTX.
Gör inga nätverksanrop och raderar inga filer. Licens Apache-2.0 (Skillverket).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skillverket_design import (check_theme, contrast_ratio, fmt_number, grid_columns, mix, readable_text,  # noqa: E402
                        span, text_width_pt, theme, load_profile, wrap)
from skillverket_ritning import Scene, iso_box, iso_point  # noqa: E402
from ikoner import draw_icon, icon_names, resolve  # noqa: E402

FORMATS = {
    "bild": (960, 540), "16:9": (960, 540), "kvadrat": (720, 720),
    "a4-staende": (595.3, 841.9), "a4-liggande": (841.9, 595.3),
    "a3-staende": (841.9, 1190.6), "a3-liggande": (1190.6, 841.9),
    "lang": (800, None),
}

MODULTYPER = ["kolumn", "rubrik", "hero", "nyckeltal", "piktogram", "jamforelse", "tidslinje", "process", "stapel", "linje",
              "citat", "text", "isometrisk"]

EXEMPEL = {
    "titel": "Exempelkommun i siffror 2025",
    "underrubrik": "Fiktiva exempeldata – byt mot verkliga uppgifter",
    "overrubrik": "Exempel",
    "uttryck": "pedagogisk",
    "format": "a4-staende",
    "kalla": "Fiktiva exempeldata (Exempelkommun).",
    "avsandare": "Exempelkommun",
    "moduler": [
        {"typ": "hero", "bredd": 12, "varde": 24500, "enhet": "invånare", "etikett": "bor i Exempelkommun", "ikon": "personer"},
        {"typ": "piktogram", "bredd": 6, "antal": 3, "av": 10, "ikon": "person", "etikett": "är 65 år eller äldre"},
        {"typ": "stapel", "bredd": 6, "rubrik": "Nya bostäder per år", "enhet": "bostäder", "riktning": "lodrat",
         "data": [{"etikett": "2022", "varde": 120}, {"etikett": "2023", "varde": 95}, {"etikett": "2024", "varde": 140}]},
    ],
}


# ---------------------------------------------------------------- hjälpare

class SpecFel(Exception):
    pass


def num(v, field):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise SpecFel(f"'{field}' ska vara ett tal, fick {v!r}.")
    return v


def fmt_val(v, mod=None, decimals=None):
    """Formaterar ett värde ur specifikationen på svenska. Strängar används som de är."""
    mod = mod or {}
    if isinstance(v, str):
        return v
    d = decimals if decimals is not None else mod.get("decimaler", 0 if float(v).is_integer() else 1)
    if mod.get("kompakt") and abs(v) >= 1e4:
        for lim, word in ((1e9, "miljarder"), (1e6, "miljoner"), (1e3, "tusen")):
            if abs(v) >= lim:
                return fmt_number(v / lim, mod.get("kompakt_decimaler", 1) if lim > 1e3 else 0) + " " + word
    return fmt_number(v, d)


def nice_ticks(lo, hi, n=4):
    if hi == lo:
        hi = lo + 1
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min((s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw), default=10 * mag)
    start = math.floor(lo / step) * step
    ticks = []
    t = start
    while t <= hi + step * 0.5:
        ticks.append(round(t, 10))
        t += step
    return ticks


class Ctx:
    """Designtokens och typskala för en infografik."""

    def __init__(self, spec, W, H):
        prof = spec.get("profil")
        if isinstance(prof, str):
            prof = load_profile(prof)
        self.t = theme(spec.get("uttryck", "institutionell"), profile=prof)
        self.W, self.H = W, H
        f = (W / 960) ** 0.6
        self.f = f
        sc = self.t["scale"]
        self.s = {"display": 34 * f * (sc["display"] / 48) ** 0.35, "h2": 14.5 * f, "body": 11.5 * f, "small": 9 * f,
                  "kicker": 10 * f, "hero": 66 * f, "stat": 30 * f, "sub": 14 * f}
        g = self.t["grid"]
        self.margin = max(28, g["margin_in"] * 72 * (W / 960) ** 0.8)
        self.gutter = g["gutter_in"] * 72 * f * 1.1
        self.grid = grid_columns(W, 12, self.margin, self.gutter)
        self.pad = 14 * f
        self.radius = self.t["radius"] * 72 * f
        self.hf, self.bf = self.t["font_heading"], self.t["font_body"]
        self.ink, self.muted, self.accent, self.accent2 = self.t["text"], self.t["muted"], self.t["accent"], self.t["accent2"]
        self.panel, self.bg = self.t["panel"], self.t["bg"]
        self.dark = sum(int(self.bg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) < 3 * 128

    def color(self, key, default=None):
        if not key:
            return default or self.accent
        if key == "accent":
            return self.accent
        if key == "accent2":
            return self.accent2
        if isinstance(key, str) and key.startswith("#"):
            return key
        if isinstance(key, int):
            return self.t["palette"][key % len(self.t["palette"])]
        return default or self.accent

    def soft(self, c, t=0.82):
        """Ljus (eller mörk) ton av en färg för ytor."""
        return mix(c, self.bg, t)

    def series(self, i):
        return [self.accent, self.accent2, self.t["palette"][2], self.t["palette"][4]][i % 4]


def card(sc, ctx, x, y, w, h, mod, fill=None):
    if mod.get("kort", True):
        sc.rect(x, y, w, h, fill=fill or ctx.panel, rx=ctx.radius)
        return ctx.pad
    return 0


def heading(sc, ctx, x, y, w, mod, color=None):
    """Modulrubrik (valfri). Returnerar använd höjd."""
    if not mod.get("rubrik"):
        return 0
    it = sc.text(x, y, w, mod["rubrik"], size=ctx.s["h2"], color=color or ctx.ink, bold=True, font=ctx.hf, lh=1.2)
    h = it["h"]
    if mod.get("underrubrik"):
        it2 = sc.text(x, y + h + 2, w, mod["underrubrik"], size=ctx.s["small"], color=ctx.muted, font=ctx.bf, lh=1.3)
        h += 2 + it2["h"]
    return h + 10 * ctx.f


# ---------------------------------------------------------------- moduler
# Varje modul ritar sig i rutan (x, y, w) och returnerar använd höjd. h = None betyder "naturlig höjd";
# ett tal betyder att modulen ska fylla höjden (så att kort i samma rad blir lika höga).

def m_rubrik(sc, ctx, x, y, w, h, mod):
    s = ctx.s["h2"] * 1.25
    yy = y
    if mod.get("nummer") is not None:
        sc.text(x, yy, w, str(mod["nummer"]), size=s, color=ctx.accent, bold=True, font=ctx.hf, nowrap=True)
    t = sc.text(x + (s * 1.4 if mod.get("nummer") is not None else 0), yy, w - (s * 1.4 if mod.get("nummer") is not None else 0),
                mod.get("text", mod.get("rubrik", "")), size=s, color=ctx.ink, bold=True, font=ctx.hf)
    yy += t["h"] + 4
    if mod.get("ingress"):
        yy += sc.text(x, yy, w * 0.85, mod["ingress"], size=ctx.s["body"], color=ctx.muted, font=ctx.bf, lh=1.35)["h"]
    sc.rect(x, yy + 6, w, 1.2 * ctx.f, fill=mix(ctx.ink, ctx.bg, 0.8))
    return yy + 8 - y


def m_hero(sc, ctx, x, y, w, h, mod):
    stil = mod.get("stil", "accent")
    fill = ctx.color(mod.get("farg")) if stil == "accent" else ctx.panel
    on = readable_text(fill, ctx.ink if not ctx.dark else "#1A1A1A", "#FFFFFF") if stil == "accent" else ctx.ink
    sub = mix(on, fill, 0.18)
    p = card(sc, ctx, x, y, w, h or 10, mod, fill=fill) or 0
    if not mod.get("kort", True):
        on, sub = ctx.ink, ctx.muted
    p = max(p, ctx.pad) * 1.4
    iw = 0
    icon = mod.get("ikon")
    wide = w > ctx.W * 0.42
    isz = min(110 * ctx.f, w * 0.22) if wide else 46 * ctx.f
    if icon and wide:
        iw = isz + p
    vtxt = fmt_val(mod["varde"], mod)
    unit = mod.get("enhet", "")
    avail = w - 2 * p - iw
    size = ctx.s["hero"] * float(mod.get("storlek", 1.0))
    while size > 20 and text_width_pt(vtxt, size, ctx.hf, True) > avail:
        size -= 1
    yy = y + p
    if icon and not wide:
        draw_icon(sc, icon, x + p, yy, isz, on, fill if mod.get("kort", True) else ctx.bg)
        yy += isz + 8 * ctx.f
    tx = x + p + iw
    if mod.get("overrubrik"):
        yy += sc.text(tx, yy, avail, mod["overrubrik"], size=ctx.s["kicker"], color=sub, bold=True, caps=True,
                      tracking=0.8 * ctx.f, font=ctx.bf)["h"] + 4
    vt = sc.text(tx, yy, avail, vtxt, size=size, color=on, bold=True, font=ctx.hf, nowrap=True, lh=1.0)
    yy += vt["h"] + 6 * ctx.f
    if unit:
        yy += sc.text(tx, yy, avail, unit, size=ctx.s["sub"] * 1.15, color=on, bold=True, font=ctx.hf, lh=1.2)["h"]
    if mod.get("etikett"):
        yy += sc.text(tx, yy, avail, mod["etikett"], size=ctx.s["sub"], color=on, font=ctx.bf, lh=1.25)["h"]
    if mod.get("kontext"):
        yy += 6 * ctx.f + sc.text(tx, yy + 6 * ctx.f, avail, mod["kontext"], size=ctx.s["body"], color=sub, font=ctx.bf, lh=1.35)["h"]
    used = yy + p - y
    if icon and wide:
        hh = h or used
        draw_icon(sc, icon, x + p, y + (hh - isz) / 2, isz, on, fill if mod.get("kort", True) else ctx.bg)
        used = max(used, isz + 2 * p)
    return used


def m_nyckeltal(sc, ctx, x, y, w, h, mod):
    items = mod.get("kort_lista") or mod.get("poster") or []
    p = card(sc, ctx, x, y, w, h or 10, mod)
    yy = y + p
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    n = len(items)
    per = max(1, min(n, int(mod.get("per_rad", 0)) or int((w - 2 * p) // (150 * ctx.f)) or 1))
    rows = math.ceil(n / per)
    cw = (w - 2 * p - (per - 1) * ctx.gutter) / per
    row_y = yy
    for r in range(rows):
        rh = 0
        for c in range(per):
            i = r * per + c
            if i >= n:
                break
            it = items[i]
            cx = x + p + c * (cw + ctx.gutter)
            col = ctx.color(it.get("farg"), ctx.accent)
            cy = row_y
            if it.get("ikon"):
                d = 34 * ctx.f
                sc.ellipse(cx + d / 2, cy + d / 2, d / 2, fill=ctx.soft(col, 0.78))
                draw_icon(sc, it["ikon"], cx + d * 0.2, cy + d * 0.2, d * 0.6, col, ctx.soft(col, 0.78))
                cy += d + 8 * ctx.f
            v = fmt_val(it["varde"], it)
            size = ctx.s["stat"]
            unit = it.get("enhet", "")
            while size > 12 and text_width_pt(v, size, ctx.hf, True) > cw:
                size -= 1
            sc.text(cx, cy, cw, v, size=size, color=col if not ctx.dark else ctx.ink, bold=True, font=ctx.hf, nowrap=True, lh=1.0)
            cy += size * 1.05
            if unit:
                cy += sc.text(cx, cy, cw, unit, size=ctx.s["small"] * 1.1, color=ctx.muted, bold=True, font=ctx.bf)["h"]
            cy += 4 * ctx.f
            cy += sc.text(cx, cy, cw, it.get("etikett", ""), size=ctx.s["body"], color=ctx.ink, font=ctx.bf, lh=1.3)["h"]
            if it.get("forandring"):
                ch = it["forandring"]
                up = it.get("riktning", "upp" if not str(ch).strip().startswith(("-", "−")) else "ned")
                isz = ctx.s["small"] * 1.2
                draw_icon(sc, "pil-upp" if up == "upp" else "pil-ned", cx, cy + 4 * ctx.f, isz, ctx.muted, ctx.panel)
                cy += 4 * ctx.f + sc.text(cx + isz + 4, cy + 4 * ctx.f, cw - isz - 4, str(ch), size=ctx.s["small"],
                                          color=ctx.muted, font=ctx.bf, lh=1.3)["h"]
            rh = max(rh, cy - row_y)
        row_y += rh + (14 * ctx.f if r < rows - 1 else 0)
    return row_y + p - y


def m_piktogram(sc, ctx, x, y, w, h, mod):
    av = int(num(mod.get("av", 10), "av"))
    note = ""
    if "antal" in mod:
        antal = num(mod["antal"], "antal")
    elif "andel" in mod:
        andel = num(mod["andel"], "andel")
        antal = round(andel / 100 * av)
        note = mod.get("avrundning_text", f"Avrundat från {fmt_number(andel, 1 if not float(andel).is_integer() else 0)} procent.")
    else:
        raise SpecFel("piktogram behöver 'antal' eller 'andel'.")
    p = card(sc, ctx, x, y, w, h or 10, mod)
    col = ctx.color(mod.get("farg"))
    rest = mix(ctx.muted, ctx.panel if mod.get("kort", True) else ctx.bg, 0.55)
    bgc = ctx.panel if mod.get("kort", True) else ctx.bg
    yy = y + p
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    inner = w - 2 * p
    cols = 10 if av in (10, 20, 30, 100) else min(av, 10)
    if av == 10 and inner < 300 * ctx.f:
        cols = 5
    rows = math.ceil(av / cols)
    side = inner > 460 * ctx.f
    tw = inner * 0.36 if side else inner
    gw = inner - tw - ctx.gutter if side else inner
    isz = min(gw / (cols * 1.12), 44 * ctx.f if av <= 20 else 22 * ctx.f)
    big = mod.get("stor_text") or f"{fmt_number(antal)} av {fmt_number(av)}"
    tx, ty = x + p, yy
    th = 0
    bs = ctx.s["stat"] * 1.3
    while bs > 14 and text_width_pt(big, bs, ctx.hf, True) > tw:
        bs -= 1
    th += sc.text(tx, ty, tw, big, size=bs, color=col if not ctx.dark else ctx.ink, bold=True, font=ctx.hf, nowrap=True, lh=1.05)["h"] + 4
    th += sc.text(tx, ty + th, tw, mod.get("etikett", ""), size=ctx.s["sub"] * 0.9, color=ctx.ink, font=ctx.bf, lh=1.3)["h"]
    if note:
        th += 4 + sc.text(tx, ty + th + 4, tw, note, size=ctx.s["small"], color=ctx.muted, italic=True, font=ctx.bf, lh=1.3)["h"]
    gx = x + p + (tw + ctx.gutter if side else 0)
    gy = yy if side else yy + th + 10 * ctx.f
    step = isz * 1.12
    icon = mod.get("ikon", "person")
    for i in range(av):
        r, c = divmod(i, cols)
        draw_icon(sc, icon, gx + c * step, gy + r * step, isz, col if i < round(antal) else rest, bgc)
    gh = rows * step
    used = (max(th, gh) if side else th + 10 * ctx.f + gh) + (yy - y) + p
    return used


def m_jamforelse(sc, ctx, x, y, w, h, mod):
    cols = mod.get("kolumner", [])
    if not 2 <= len(cols) <= 3:
        raise SpecFel("jamforelse ska ha två eller tre 'kolumner'.")
    yy = y
    if mod.get("rubrik"):
        yy += heading(sc, ctx, x, yy, w, mod)
    n = len(cols)
    vs = mod.get("mitt", "")
    gap = ctx.gutter * (2.6 if vs else 1)
    cw = (w - (n - 1) * gap) / n
    hh_list = []
    for pass_ in (0, 1):
        for i, c in enumerate(cols):
            cx = x + i * (cw + gap)
            col = ctx.color(c.get("farg"), ctx.series(i))
            fill = ctx.soft(col, 0.86)
            tgt = sc if pass_ == 1 else Scene(ctx.W, 10000)
            if pass_ == 1:
                tgt.rect(cx, yy, cw, max(hh_list), fill=fill, rx=ctx.radius)
                tgt.rect(cx, yy, cw, 5 * ctx.f, fill=col, rx=0)
            p = ctx.pad * 1.1
            cy = yy + p + 4 * ctx.f
            if c.get("ikon"):
                draw_icon(tgt, c["ikon"], cx + p, cy, 34 * ctx.f, col, fill)
                cy += 34 * ctx.f + 8 * ctx.f
            cy += tgt.text(cx + p, cy, cw - 2 * p, c.get("rubrik", ""), size=ctx.s["h2"], color=ctx.ink, bold=True,
                           font=ctx.hf)["h"] + 6 * ctx.f
            if "varde" in c:
                v = fmt_val(c["varde"], c)
                size = ctx.s["stat"]
                while size > 12 and text_width_pt(v, size, ctx.hf, True) > cw - 2 * p:
                    size -= 1
                tgt.text(cx + p, cy, cw - 2 * p, v, size=size, color=mix(col, ctx.ink, 0.35), bold=True, font=ctx.hf, nowrap=True, lh=1.0)
                cy += size * 1.05
                if c.get("enhet"):
                    cy += tgt.text(cx + p, cy, cw - 2 * p, c["enhet"], size=ctx.s["small"] * 1.1, color=ctx.muted, bold=True, font=ctx.bf)["h"]
                cy += 6 * ctx.f
            if c.get("etikett"):
                cy += tgt.text(cx + p, cy, cw - 2 * p, c["etikett"], size=ctx.s["body"], color=ctx.ink, font=ctx.bf, lh=1.3)["h"] + 6 * ctx.f
            for b in c.get("punkter", []):
                tgt.ellipse(cx + p + 3 * ctx.f, cy + ctx.s["body"] * 0.62, 2.4 * ctx.f, fill=col)
                cy += tgt.text(cx + p + 11 * ctx.f, cy, cw - 2 * p - 11 * ctx.f, b, size=ctx.s["body"], color=ctx.ink,
                               font=ctx.bf, lh=1.3)["h"] + 4 * ctx.f
            if pass_ == 0:
                hh_list.append(cy + p - yy)
        if pass_ == 0 and h:
            hh_list.append(h - (yy - y))
    if vs:
        r = gap * 0.42
        for i in range(n - 1):
            cx = x + (i + 1) * cw + i * gap + gap / 2
            cy = yy + max(hh_list) / 2
            sc.ellipse(cx, cy, r, fill=ctx.ink)
            sc.text(cx - r, cy - ctx.s["small"] * 0.62, 2 * r, vs, size=ctx.s["small"] * 1.05, color=readable_text(ctx.ink),
                    bold=True, align="center", nowrap=True, font=ctx.bf, check=False)
    return yy - y + max(hh_list)


def _parse_date(s):
    s = str(s)
    try:
        if len(s) == 4:
            return date(int(s), 7, 1)
        if len(s) == 7:
            return date(int(s[:4]), int(s[5:7]), 15)
        return date.fromisoformat(s[:10])
    except ValueError:
        return None


def m_tidslinje(sc, ctx, x, y, w, h, mod):
    ev = mod.get("handelser", [])
    if not ev:
        raise SpecFel("tidslinje saknar 'handelser'.")
    p = card(sc, ctx, x, y, w, h or 10, mod)
    yy = y + p
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    inner = w - 2 * p
    n = len(ev)
    riktning = mod.get("riktning") or ("vagrat" if inner / n >= 95 * ctx.f and n <= 8 else "lodrat")
    col = ctx.color(mod.get("farg"))
    bgc = ctx.panel if mod.get("kort", True) else ctx.bg
    line_c = mix(ctx.ink, bgc, 0.55)
    if riktning == "vagrat":
        xs = None
        if mod.get("proportionell"):
            ds = [_parse_date(e.get("datum")) for e in ev]
            if all(ds):
                d0, d1 = min(ds), max(ds)
                span_d = (d1 - d0).days or 1
                xs = [x + p + 30 * ctx.f + (inner - 60 * ctx.f) * (d - d0).days / span_d for d in ds]
            else:
                sc.warnings.append("Tidslinjen kunde inte göras proportionell: alla datum måste vara ÅÅÅÅ, ÅÅÅÅ-MM eller ÅÅÅÅ-MM-DD.")
        step = inner / n
        if xs is None:
            xs = [x + p + step * (i + 0.5) for i in range(n)]
        lw = min(step * 1.72, 230 * ctx.f) if n > 1 else inner
        if mod.get("proportionell") and n > 1:
            gaps = [xs[i + 1] - xs[i] for i in range(n - 1)]
            lw = max(60 * ctx.f, min(lw, min(gaps[i] + gaps[i + 1] for i in range(n - 2)) if n > 2 else gaps[0] * 1.9) - 8 * ctx.f)

        def label(tgt, i, top_y):
            e = ev[i]
            lx = min(max(xs[i] - lw / 2, x + p), x + w - p - lw)
            cy = top_y
            cy += tgt.text(lx, cy, lw, str(e.get("datum", "")), size=ctx.s["body"], color=col if not e.get("markerad") else ctx.accent2,
                           bold=True, align="center", font=ctx.hf)["h"]
            if e.get("rubrik"):
                cy += tgt.text(lx, cy, lw, e["rubrik"], size=ctx.s["body"], color=ctx.ink, bold=True, align="center", font=ctx.bf, lh=1.25)["h"]
            if e.get("text"):
                cy += 2 + tgt.text(lx, cy + 2, lw, e["text"], size=ctx.s["small"], color=ctx.muted, align="center", font=ctx.bf, lh=1.3)["h"]
            return cy - top_y

        tmp = Scene(ctx.W, 10000)
        hs = [label(tmp, i, 0) for i in range(n)]
        alt = n > 1 and lw > step * 1.05
        above = max([hs[i] for i in range(n) if i % 2 == 0] or [0]) if alt else 0
        below = max([hs[i] for i in range(n) if (i % 2 == 1 or not alt)] or [0])
        gapl = 18 * ctx.f
        axis_y = yy + (above + gapl if alt else 8 * ctx.f)
        sc.line([(x + p, axis_y), (x + w - p, axis_y)], stroke=line_c, sw=2 * ctx.f, arrow_end=bool(mod.get("pil", True)))
        for i in range(n):
            up = alt and i % 2 == 0
            r = (7 if ev[i].get("markerad") else 5.5) * ctx.f
            c = ctx.accent2 if ev[i].get("markerad") else col
            if up:
                sc.line([(xs[i], axis_y - gapl + 3), (xs[i], axis_y - r)], stroke=line_c, sw=1 * ctx.f)
                label(sc, i, axis_y - gapl - hs[i])
            else:
                sc.line([(xs[i], axis_y + r), (xs[i], axis_y + gapl - 3)], stroke=line_c, sw=1 * ctx.f)
                label(sc, i, axis_y + gapl)
            sc.ellipse(xs[i], axis_y, r, fill=c, stroke=bgc, sw=2 * ctx.f)
        return axis_y + gapl + below - y + p
    # lodrät
    dw = min(110 * ctx.f, inner * 0.28)
    lx = x + p + dw + 14 * ctx.f
    cy = yy
    tops = []
    for e in ev:
        tops.append(cy)
        th = sc.text(x + p, cy, dw, str(e.get("datum", "")), size=ctx.s["body"], color=col if not e.get("markerad") else ctx.accent2,
                     bold=True, align="right", font=ctx.hf)["h"]
        tw = inner - dw - 30 * ctx.f
        b = 0
        if e.get("rubrik"):
            b += sc.text(lx + 16 * ctx.f, cy, tw, e["rubrik"], size=ctx.s["body"], color=ctx.ink, bold=True, font=ctx.bf, lh=1.25)["h"]
        if e.get("text"):
            b += 2 + sc.text(lx + 16 * ctx.f, cy + b + 2, tw, e["text"], size=ctx.s["small"], color=ctx.muted, font=ctx.bf, lh=1.35)["h"]
        cy += max(th, b) + 14 * ctx.f
    sc.line([(lx, yy - 2), (lx, cy - 10 * ctx.f)], stroke=line_c, sw=2 * ctx.f)
    for e, t in zip(ev, tops):
        r = (7 if e.get("markerad") else 5.5) * ctx.f
        sc.ellipse(lx, t + ctx.s["body"] * 0.6, r, fill=ctx.accent2 if e.get("markerad") else col, stroke=bgc, sw=2 * ctx.f)
    return cy - 14 * ctx.f - y + p


def m_process(sc, ctx, x, y, w, h, mod):
    steg = mod.get("steg", [])
    if not steg:
        raise SpecFel("process saknar 'steg'.")
    p = card(sc, ctx, x, y, w, h or 10, mod)
    yy = y + p
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    inner = w - 2 * p
    n = len(steg)
    col = ctx.color(mod.get("farg"))
    bgc = ctx.panel if mod.get("kort", True) else ctx.bg
    horizontal = mod.get("riktning", "vagrat" if inner / n >= 100 * ctx.f else "lodrat") == "vagrat"
    d = 44 * ctx.f
    if horizontal:
        step = inner / n
        bottom = yy
        for i, s in enumerate(steg):
            cx = x + p + step * (i + 0.5)
            sc.ellipse(cx, yy + d / 2, d / 2, fill=col)
            if s.get("ikon"):
                draw_icon(sc, s["ikon"], cx - d * 0.3, yy + d * 0.2, d * 0.6, readable_text(col), col)
            else:
                sc.text(cx - d / 2, yy + d / 2 - ctx.s["h2"] * 0.62, d, str(i + 1), size=ctx.s["h2"] * 1.05, color=readable_text(col),
                        bold=True, align="center", nowrap=True, font=ctx.hf, check=False)
            if i < n - 1:
                ax0, ax1 = cx + d / 2 + 6 * ctx.f, cx + step - d / 2 - 6 * ctx.f
                if ax1 - ax0 > 8:
                    sc.line([(ax0, yy + d / 2), (ax1, yy + d / 2)], stroke=mix(ctx.ink, bgc, 0.45), sw=1.6 * ctx.f, arrow_end=True)
            tw = step - 10 * ctx.f
            ty = yy + d + 10 * ctx.f
            lab = (f"{i + 1}. " if s.get("ikon") else "") + s.get("rubrik", "")
            ty += sc.text(cx - tw / 2, ty, tw, lab, size=ctx.s["body"], color=ctx.ink, bold=True, align="center", font=ctx.bf, lh=1.25)["h"]
            if s.get("text"):
                ty += 3 + sc.text(cx - tw / 2, ty + 3, tw, s["text"], size=ctx.s["small"], color=ctx.muted, align="center",
                                  font=ctx.bf, lh=1.35)["h"]
            bottom = max(bottom, ty)
        return bottom - y + p
    cy = yy
    centers = []
    for i, s in enumerate(steg):
        centers.append(cy + d / 2)
        sc.ellipse(x + p + d / 2, cy + d / 2, d / 2, fill=col)
        if s.get("ikon"):
            draw_icon(sc, s["ikon"], x + p + d * 0.2, cy + d * 0.2, d * 0.6, readable_text(col), col)
        else:
            sc.text(x + p, cy + d / 2 - ctx.s["h2"] * 0.62, d, str(i + 1), size=ctx.s["h2"] * 1.05, color=readable_text(col),
                    bold=True, align="center", nowrap=True, font=ctx.hf, check=False)
        tx = x + p + d + 14 * ctx.f
        tw = inner - d - 14 * ctx.f
        th = sc.text(tx, cy + 2, tw, s.get("rubrik", ""), size=ctx.s["body"], color=ctx.ink, bold=True, font=ctx.bf, lh=1.25)["h"]
        if s.get("text"):
            th += 3 + sc.text(tx, cy + 2 + th + 3, tw, s["text"], size=ctx.s["small"], color=ctx.muted, font=ctx.bf, lh=1.35)["h"]
        cy += max(d, th + 4) + 14 * ctx.f
    for a, b in zip(centers, centers[1:]):
        sc.line([(x + p + d / 2, a + d / 2 + 3), (x + p + d / 2, b - d / 2 - 3)], stroke=mix(ctx.ink, bgc, 0.45), sw=1.6 * ctx.f, arrow_end=True)
    return cy - 14 * ctx.f - y + p


def m_stapel(sc, ctx, x, y, w, h, mod):
    data = mod.get("data", [])
    if not data:
        raise SpecFel("stapel saknar 'data'.")
    for i, d in enumerate(data):
        num(d.get("varde"), f"data[{i}].varde")
    if mod.get("sortera"):
        data = sorted(data, key=lambda d: d["varde"], reverse=True)
    p = card(sc, ctx, x, y, w, h or 10, mod)
    yy = y + p
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    inner = w - 2 * p
    bgc = ctx.panel if mod.get("kort", True) else ctx.bg
    col = ctx.color(mod.get("farg"))
    mark = set(map(str, mod.get("markera", [])))
    other = mix(col, bgc, 0.5) if mark else col
    vmax = max(d["varde"] for d in data)
    vmin = min(0, min(d["varde"] for d in data))
    unit = mod.get("enhet", "")
    if mod.get("riktning", "vagrat") == "lodrat":
        n = len(data)
        ch = float(mod.get("hojd", 150)) * ctx.f
        slot = inner / n
        bw = slot * 0.62
        top = yy + ctx.s["small"] * 1.6
        base = top + ch
        rng = (vmax - vmin) or 1
        sc.line([(x + p, base), (x + w - p, base)], stroke=mix(ctx.ink, bgc, 0.4), sw=1 * ctx.f)
        for i, d in enumerate(data):
            bh = (d["varde"] - vmin) / rng * ch if vmin < 0 else d["varde"] / (vmax or 1) * ch
            bx = x + p + slot * i + (slot - bw) / 2
            c = col if (not mark or str(d.get("etikett")) in mark) else other
            sc.rect(bx, base - bh, bw, bh, fill=c, rx=min(2 * ctx.f, bw / 4))
            sc.text(bx - slot * 0.19, base - bh - ctx.s["small"] * 1.45, slot, fmt_val(d["varde"], mod), size=ctx.s["small"],
                    color=ctx.ink, bold=str(d.get("etikett")) in mark, align="center", nowrap=True, font=ctx.bf)
            sc.text(bx - slot * 0.19, base + 4 * ctx.f, slot, str(d.get("etikett", "")), size=ctx.s["small"], color=ctx.muted,
                    align="center", font=ctx.bf, lh=1.2)
        bottom = base + 4 * ctx.f + ctx.s["small"] * 1.25 * max(len(wrap(str(d.get("etikett", "")), slot * 0.97, ctx.s["small"], ctx.bf)) for d in data)
        if unit:
            bottom += 4 * ctx.f + sc.text(x + p, bottom + 4 * ctx.f, inner, f"Enhet: {unit}", size=ctx.s["small"], color=ctx.muted, font=ctx.bf)["h"]
        return bottom - y + p
    labw = min(max(text_width_pt(str(d.get("etikett", "")), ctx.s["small"] * 1.05, ctx.bf) for d in data) / 0.97 + 12, inner * 0.4)
    valw = max(text_width_pt(fmt_val(d["varde"], mod) + (" " + unit if mod.get("enhet_vid_varde") else ""), ctx.s["small"], ctx.bf, True) for d in data) + 8
    barw = inner - labw - valw
    bh = float(mod.get("stapelhojd", 15)) * ctx.f
    cy = yy
    for d in data:
        lab = str(d.get("etikett", ""))
        lines = wrap(lab, (labw - 8) * 0.97, ctx.s["small"] * 1.05, ctx.bf)
        rowh = max(bh, len(lines) * ctx.s["small"] * 1.05 * 1.2) + 6 * ctx.f
        c = col if (not mark or lab in mark) else other
        bl = max(1.5, d["varde"] / (vmax or 1) * barw)
        sc.text(x + p, cy + (rowh - 6 * ctx.f - len(lines) * ctx.s["small"] * 1.05 * 1.2) / 2, labw - 8, lab, size=ctx.s["small"] * 1.05,
                color=ctx.ink, align="right", font=ctx.bf, bold=lab in mark)
        by = cy + (rowh - 6 * ctx.f - bh) / 2
        sc.rect(x + p + labw, by, bl, bh, fill=c, rx=min(2 * ctx.f, bh / 4))
        vt = fmt_val(d["varde"], mod) + (" " + unit if mod.get("enhet_vid_varde") else "")
        sc.text(x + p + labw + bl + 5 * ctx.f, by + bh / 2 - ctx.s["small"] * 0.62, valw, vt, size=ctx.s["small"], color=ctx.ink,
                bold=True, nowrap=True, font=ctx.bf)
        cy += rowh
    if unit and not mod.get("enhet_vid_varde"):
        cy += 4 * ctx.f + sc.text(x + p + labw, cy + 4 * ctx.f, barw + valw, f"Enhet: {unit}", size=ctx.s["small"], color=ctx.muted, font=ctx.bf)["h"]
    return cy - y + p


def m_linje(sc, ctx, x, y, w, h, mod):
    serier = mod.get("serier") or [{"namn": mod.get("namn", ""), "data": mod.get("data", [])}]
    if not serier or not serier[0]["data"]:
        raise SpecFel("linje saknar 'data' eller 'serier'.")
    for s in serier:
        for i, d in enumerate(s["data"]):
            num(d.get("y"), f"serier.data[{i}].y")
    p = card(sc, ctx, x, y, w, h or 10, mod)
    yy = y + p
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    inner = w - 2 * p
    bgc = ctx.panel if mod.get("kort", True) else ctx.bg
    ys = [d["y"] for s in serier for d in s["data"]]
    from_zero = mod.get("y_fran_noll", True)
    lo = 0 if from_zero else min(ys)
    hi = max(ys)
    ticks = nice_ticks(lo, hi, 4)
    lo, hi = ticks[0], ticks[-1]
    ch = float(mod.get("hojd", 150)) * ctx.f
    tick_fmt = lambda v: fmt_val(v, {"kompakt": mod.get("kompakt"), "kompakt_decimaler": mod.get("kompakt_decimaler", 1),
                                     "decimaler": mod.get("axel_decimaler", 0)})
    axw = max(text_width_pt(tick_fmt(t), ctx.s["small"], ctx.bf) for t in ticks) + 8 * ctx.f
    last_lab_w = 0
    for i, s in enumerate(serier):
        lab = fmt_val(s["data"][-1]["y"], mod) + ((" " + s["namn"]) if s.get("namn") and len(serier) > 1 else "")
        last_lab_w = max(last_lab_w, text_width_pt(lab, ctx.s["small"], ctx.bf, True) + 10 * ctx.f)
    px0, px1 = x + p + axw, x + w - p - last_lab_w
    top = yy + 6 * ctx.f
    base = top + ch
    Y = lambda v: base - (v - lo) / ((hi - lo) or 1) * ch
    gridc = mix(ctx.ink, bgc, 0.85)
    for t in ticks:
        sc.line([(px0, Y(t)), (px1, Y(t))], stroke=gridc, sw=0.8 * ctx.f)
        sc.text(x + p, Y(t) - ctx.s["small"] * 0.62, axw - 6 * ctx.f, tick_fmt(t), size=ctx.s["small"], color=ctx.muted,
                align="right", nowrap=True, font=ctx.bf)
    xs_lab = [str(d.get("x")) for d in serier[0]["data"]]
    n = len(xs_lab)
    X = lambda i: px0 + (px1 - px0) * (i / (n - 1) if n > 1 else 0.5)
    every = max(1, math.ceil(n / max(2, int((px1 - px0) / (42 * ctx.f)))))
    for i, lab in enumerate(xs_lab):
        if i % every == 0 or i == n - 1:
            if i == n - 1 and i % every and (n - 1) % every < every * 0.6:
                continue
            sc.text(X(i) - 30 * ctx.f, base + 4 * ctx.f, 60 * ctx.f, lab, size=ctx.s["small"], color=ctx.muted, align="center",
                    nowrap=True, font=ctx.bf)
    end_labels = []
    for si, s in enumerate(serier):
        c = ctx.color(s.get("farg"), ctx.series(si))
        pts = [(X(i), Y(d["y"])) for i, d in enumerate(s["data"])]
        sc.line(pts, stroke=c, sw=2.4 * ctx.f)
        for pt in pts:
            sc.ellipse(pt[0], pt[1], 2.6 * ctx.f, fill=c, stroke=bgc, sw=1 * ctx.f)
        lab = fmt_val(s["data"][-1]["y"], mod) + ((" " + s["namn"]) if s.get("namn") and len(serier) > 1 else "")
        end_labels.append([pts[-1][1] - ctx.s["small"] * 0.62, lab, c, pts[-1][0]])
    end_labels.sort()
    for i in range(1, len(end_labels)):
        if end_labels[i][0] < end_labels[i - 1][0] + ctx.s["small"] * 1.3:
            end_labels[i][0] = end_labels[i - 1][0] + ctx.s["small"] * 1.3
    for ly, lab, c, lx in end_labels:
        sc.text(lx + 6 * ctx.f, ly, last_lab_w, lab, size=ctx.s["small"], color=mix(c, ctx.ink, 0.3), bold=True, nowrap=True, font=ctx.bf)
    bottom = base + 4 * ctx.f + ctx.s["small"] * 1.3
    notes = []
    if mod.get("enhet"):
        notes.append(f"Enhet: {mod['enhet']}")
    if not from_zero:
        notes.append("Obs! Y-axeln börjar inte på noll.")
    if notes:
        bottom += 4 * ctx.f + sc.text(x + p, bottom + 4 * ctx.f, inner, " ".join(notes), size=ctx.s["small"], color=ctx.muted, font=ctx.bf)["h"]
    return bottom - y + p


def m_citat(sc, ctx, x, y, w, h, mod):
    p = card(sc, ctx, x, y, w, h or 10, mod)
    col = ctx.color(mod.get("farg"))
    q = ctx.s["hero"] * 0.9
    sc.text(x + p, y + p - q * 0.12, q, "”", size=q, color=col, bold=True, font="Georgia", nowrap=True, lh=1.0, check=False)
    tx = x + p + q * 0.55
    tw = w - 2 * p - q * 0.55
    yy = y + p + 4 * ctx.f
    yy += sc.text(tx, yy, tw, mod.get("text", ""), size=ctx.s["sub"] * 1.08, color=ctx.ink, italic=True, font=ctx.hf, lh=1.35)["h"]
    if mod.get("avsandare"):
        yy += 8 * ctx.f + sc.text(tx, yy + 8 * ctx.f, tw, "– " + mod["avsandare"], size=ctx.s["body"], color=ctx.muted, bold=True, font=ctx.bf)["h"]
    return yy - y + p


def m_text(sc, ctx, x, y, w, h, mod):
    p = card(sc, ctx, x, y, w, h or 10, mod)
    yy = y + p
    if mod.get("ikon"):
        draw_icon(sc, mod["ikon"], x + p, yy, 30 * ctx.f, ctx.color(mod.get("farg")), ctx.panel if mod.get("kort", True) else ctx.bg)
        yy += 30 * ctx.f + 8 * ctx.f
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    for para in [t for t in str(mod.get("text", "")).split("\n\n") if t.strip()]:
        yy += sc.text(x + p, yy, w - 2 * p, para, size=ctx.s["body"], color=ctx.ink, font=ctx.bf, lh=1.4)["h"] + 6 * ctx.f
    col = ctx.color(mod.get("farg"))
    for b in mod.get("punkter", []):
        sc.ellipse(x + p + 3 * ctx.f, yy + ctx.s["body"] * 0.62, 2.4 * ctx.f, fill=col)
        yy += sc.text(x + p + 11 * ctx.f, yy, w - 2 * p - 11 * ctx.f, b, size=ctx.s["body"], color=ctx.ink, font=ctx.bf, lh=1.35)["h"] + 4 * ctx.f
    return yy - y + p - 4 * ctx.f


def m_isometrisk(sc, ctx, x, y, w, h, mod):
    data = mod.get("data", [])
    if not data:
        raise SpecFel("isometrisk saknar 'data'.")
    for i, d in enumerate(data):
        num(d.get("varde"), f"data[{i}].varde")
    p = card(sc, ctx, x, y, w, h or 10, mod)
    yy = y + p
    yy += heading(sc, ctx, x + p, yy, w - 2 * p, mod)
    inner = w - 2 * p
    bgc = ctx.panel if mod.get("kort", True) else ctx.bg
    col = ctx.color(mod.get("farg"))
    mark = set(map(str, mod.get("markera", [])))
    n = len(data)
    sp = 1.45                                       # avstånd mellan blockens mittpunkter i isometriska enheter
    cos30 = math.cos(math.radians(30))
    total_units = (2 * (n - 1) * sp + 2) * cos30    # skärmbredd i enheter
    s = min(inner / (total_units + 0.6), 60 * ctx.f)
    max_h = float(mod.get("hojd", 170)) * ctx.f
    vmax = max(d["varde"] for d in data) or 1
    unit = mod.get("enhet", "")
    stil = mod.get("stil", "staplar")
    upk = mod.get("enhet_per_kub")
    if stil == "kuber":
        if not upk:
            raise SpecFel("isometrisk med stil 'kuber' behöver 'enhet_per_kub'.")
        most = vmax / upk
        if most > 14:
            sc.warnings.append(f"Den högsta stapeln blir {most:.0f} kuber – välj ett större 'enhet_per_kub'.")
        cube_h = min(1.0, max_h / s / max(1, most))
    top_pad = ctx.s["small"] * 1.4 + 8 * ctx.f
    ox = x + p + (inner - total_units * s) / 2 + cos30 * s
    base_y = yy + top_pad + max_h + s * 0.5
    # sockel
    plate_l = ox - cos30 * s - 0.2 * s
    plate_r = ox + total_units * s - cos30 * s + 0.2 * s
    sc.polygon([(plate_l, base_y - 0.1 * s), (plate_r, base_y - 0.1 * s), (plate_r, base_y + 0.62 * s), (plate_l, base_y + 0.62 * s)],
               fill=mix(ctx.muted, bgc, 0.78))
    sc.rect(plate_l, base_y + 0.62 * s, plate_r - plate_l, 0.14 * s, fill=mix(ctx.muted, bgc, 0.55))
    for i, d in enumerate(data):
        ix, iy = i * sp, -i * sp
        c = col if (not mark or str(d.get("etikett")) in mark) else mix(col, bgc, 0.45)
        if stil == "kuber":
            full = int(d["varde"] // upk)
            frac = d["varde"] / upk - full
            z = 0.0
            for k in range(full):
                iso_box_z(sc, ox, base_y, ix, iy, z, cube_h * 0.92, c, s)
                z += cube_h
            if frac > 0.02:
                iso_box_z(sc, ox, base_y, ix, iy, z, cube_h * 0.92 * frac, mix(c, bgc, 0.25), s)
                z += cube_h * frac
            topz = z
        else:
            hh = max(0.04, d["varde"] / vmax * max_h / s)
            iso_box(sc, ox, base_y, ix, iy, 1, 1, hh, c, s)
            topz = hh
        tx, ty = iso_point(ox, base_y, ix + 0.5, iy + 0.5, topz, s)
        ty -= 0.5 * s
        lw = 2 * sp * cos30 * s * 0.98
        sc.text(tx - lw / 2, ty - ctx.s["small"] * 1.35, lw, fmt_val(d["varde"], mod), size=ctx.s["small"] * 1.05, color=ctx.ink,
                bold=True, align="center", nowrap=True, font=ctx.bf)
        fx, fy = iso_point(ox, base_y, ix + 1, iy + 1, 0, s)
        sc.text(tx - lw / 2, base_y + 0.86 * s + 4 * ctx.f, lw, str(d.get("etikett", "")), size=ctx.s["small"], color=ctx.muted,
                bold=str(d.get("etikett")) in mark, align="center", font=ctx.bf, lh=1.2)
    bottom = base_y + 0.86 * s + 4 * ctx.f + ctx.s["small"] * 1.2 * max(
        len(wrap(str(d.get("etikett", "")), 2 * sp * cos30 * s * 0.95, ctx.s["small"], ctx.bf)) for d in data)
    legend = mod.get("forklaring")
    if stil == "kuber":
        legend = legend or f"Varje kub = {fmt_number(upk)} {unit}".strip()
    elif unit and not legend:
        legend = f"Enhet: {unit}. Höjden är proportionell mot värdet."
    if legend:
        bottom += 6 * ctx.f
        lx = x + p
        if stil == "kuber":
            ls = ctx.s["small"] * 0.9
            iso_box(sc, lx + cos30 * ls, bottom + ls * 1.5, 0, 0, 1, 1, 0.92, col, ls)
            lx += 2.2 * ls
        bottom += sc.text(lx, bottom, inner - (lx - x - p), legend, size=ctx.s["small"], color=ctx.muted, font=ctx.bf, lh=1.3)["h"]
    return bottom - y + p


def iso_box_z(sc, ox, oy, ix, iy, z, h, color, s):
    """Isometriskt block som börjar på höjden z."""
    iso_box(sc, ox, oy - z * s, ix, iy, 1, 1, h, color, s)


def m_kolumn(sc, ctx, x, y, w, h, mod):
    """Staplar delmoduler lodrätt i samma kolumnbredd. Den sista delmodulen fyller ut höjden."""
    kids = mod.get("moduler", [])
    if not kids:
        raise SpecFel("kolumn saknar 'moduler'.")
    gap = ctx.gutter * 1.25
    probe = Scene(ctx.W, 10000, font=ctx.bf)
    hs = [MODULES[k["typ"]](probe, ctx, x, 0, w, None, k) for k in kids]
    total = sum(hs) + gap * (len(kids) - 1)
    if h and h > total:
        hs[-1] += h - total
    yy = y
    for k, kh in zip(kids, hs):
        MODULES[k["typ"]](sc, ctx, x, yy, w, kh, k)
        yy += kh + gap
    return yy - gap - y


MODULES = {"kolumn": m_kolumn, "rubrik": m_rubrik, "hero": m_hero, "nyckeltal": m_nyckeltal, "piktogram": m_piktogram,
           "jamforelse": m_jamforelse, "tidslinje": m_tidslinje, "process": m_process, "stapel": m_stapel,
           "linje": m_linje, "citat": m_citat, "text": m_text, "isometrisk": m_isometrisk}


# ---------------------------------------------------------------- alt-text och datatabell

def alt_text(mod) -> str:
    t = mod["typ"]
    u = lambda m: (" " + m["enhet"]) if m.get("enhet") else ""
    if t == "kolumn":
        return " ".join(alt_text(k) for k in mod.get("moduler", []))
    if t == "rubrik":
        return f"Avsnitt: {mod.get('text', mod.get('rubrik', ''))}."
    if t == "hero":
        return f"{fmt_val(mod['varde'], mod)}{u(mod)} {mod.get('etikett', '')}. {mod.get('kontext', '')}".strip()
    if t == "nyckeltal":
        return "Nyckeltal: " + "; ".join(f"{i.get('etikett', '')}: {fmt_val(i['varde'], i)}{u(i)}" + (f" ({i['forandring']})" if i.get("forandring") else "")
                                         for i in (mod.get("kort_lista") or mod.get("poster") or [])) + "."
    if t == "piktogram":
        a = mod.get("antal", mod.get("andel"))
        base = f"{mod.get('stor_text') or (fmt_number(mod['antal']) + ' av ' + fmt_number(mod.get('av', 10)) if 'antal' in mod else fmt_number(a, 1) + ' procent')}"
        return f"Piktogram: {base} {mod.get('etikett', '')}."
    if t == "jamforelse":
        return "Jämförelse: " + " – ".join(f"{c.get('rubrik', '')}: " + (f"{fmt_val(c['varde'], c)}{u(c)} " if 'varde' in c else "")
                                           + ", ".join(c.get("punkter", [])) for c in mod.get("kolumner", [])) + "."
    if t == "tidslinje":
        return "Tidslinje: " + "; ".join(f"{e.get('datum', '')} {e.get('rubrik', '')}" for e in mod.get("handelser", [])) + "."
    if t == "process":
        return "Process i steg: " + "; ".join(f"{i + 1}. {s.get('rubrik', '')}" for i, s in enumerate(mod.get("steg", []))) + "."
    if t in ("stapel", "isometrisk"):
        return f"{'Isometriskt stapeldiagram' if t == 'isometrisk' else 'Stapeldiagram'}: {mod.get('rubrik', '')}. " + "; ".join(
            f"{d.get('etikett', '')}: {fmt_val(d['varde'], mod)}" for d in mod.get("data", [])) + f"{u(mod)}."
    if t == "linje":
        serier = mod.get("serier") or [{"namn": mod.get("namn", ""), "data": mod.get("data", [])}]
        return f"Linjediagram: {mod.get('rubrik', '')}. " + " ".join(
            f"{s.get('namn', '')} " + "; ".join(f"{d['x']}: {fmt_val(d['y'], mod)}" for d in s["data"]) for s in serier) + f"{u(mod)}."
    if t == "citat":
        return f"Citat: ”{mod.get('text', '')}”" + (f" – {mod['avsandare']}" if mod.get("avsandare") else "")
    if t == "text":
        return f"{mod.get('rubrik', '')}. {mod.get('text', '')} " + " ".join(mod.get("punkter", []))
    return ""


def data_tables(spec) -> str:
    out = []
    flat = []
    for m in spec["moduler"]:
        flat += m.get("moduler", []) if m["typ"] == "kolumn" else [m]
    for m in flat:
        rows = None
        if m["typ"] in ("stapel", "isometrisk"):
            rows = [(d.get("etikett", ""), fmt_val(d["varde"], m)) for d in m["data"]]
        elif m["typ"] == "linje":
            serier = m.get("serier") or [{"namn": m.get("namn", "Värde"), "data": m.get("data", [])}]
            for s in serier:
                out.append(f"\n**{m.get('rubrik', 'Linjediagram')} – {s.get('namn') or 'värde'}**\n\n| x | y |\n|---|---|")
                out += [f"| {d['x']} | {fmt_val(d['y'], m)} |" for d in s["data"]]
            continue
        elif m["typ"] == "nyckeltal":
            rows = [(i.get("etikett", ""), fmt_val(i["varde"], i) + ((" " + i["enhet"]) if i.get("enhet") else ""))
                    for i in (m.get("kort_lista") or m.get("poster") or [])]
        if rows:
            out.append(f"\n**{m.get('rubrik', m['typ'].capitalize())}**" + (f" ({m['enhet']})" if m.get("enhet") else "")
                       + "\n\n| Etikett | Värde |\n|---|---|")
            out += [f"| {a} | {b} |" for a, b in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- layout

def validate(spec, utkast=False):
    errs, warns = [], []
    if not spec.get("titel"):
        errs.append("'titel' saknas.")
    if not spec.get("kalla"):
        (warns if utkast else errs).append("'kalla' saknas. Varje infografik ska ange källa (använd --utkast för ett utkast).")
    mods = spec.get("moduler")
    if not mods:
        errs.append("'moduler' saknas eller är tom.")
    for i, m in enumerate(mods or []):
        t = m.get("typ")
        if t not in MODULES:
            errs.append(f"moduler[{i}]: okänd typ '{t}'. Välj bland: {', '.join(MODULTYPER)}.")
        b = m.get("bredd", 12)
        if not isinstance(b, int) or not 1 <= b <= 12:
            errs.append(f"moduler[{i}]: 'bredd' ska vara ett heltal 1–12 (kolumner).")
        for key in ("ikon",):
            if m.get(key) and resolve(m[key]) is None:
                warns.append(f"moduler[{i}]: ikonen '{m[key]}' finns inte.")
    fmt = spec.get("format", "a4-staende")
    if fmt not in FORMATS:
        errs.append(f"okänt format '{fmt}'. Välj bland: {', '.join(FORMATS)}.")
    return errs, warns


def build(spec, utkast=False):
    fmt = spec.get("format", "a4-staende")
    W, H = FORMATS[fmt]
    ctx = Ctx(spec, W, H or 2000)
    issues = check_theme(ctx.t)
    probe = Scene(W, 10000, font=ctx.bf)
    # rader: packa moduler i rader om tolv kolumner
    rows, cur, used = [], [], 0
    for m in spec["moduler"]:
        b = m.get("bredd", 12)
        if used + b > 12 or m.get("ny_rad"):
            rows.append(cur)
            cur, used = [], 0
        cur.append(m)
        used += b
    if cur:
        rows.append(cur)

    def place(row):
        out, col = [], 0
        for m in row:
            b = m.get("bredd", 12)
            x, w = span(ctx.grid, col, b)
            out.append((m, x, w))
            col += b
        return out

    # mät
    heights = []
    for row in rows:
        hs = []
        for m, x, w in place(row):
            hs.append(MODULES[m["typ"]](probe, ctx, x, 0, w, None, m))
        heights.append(max(hs))
    # sidhuvud
    head = Scene(W, 10000, font=ctx.bf)
    head_h = draw_header(head, ctx, spec)
    foot_h = draw_footer(Scene(W, 10000, font=ctx.bf), ctx, spec, 0, utkast)
    vgap = ctx.gutter * 1.25
    content = sum(heights) + vgap * (len(rows) - 1)
    natural_h = head_h + vgap * 1.2 + content + vgap * 1.2 + foot_h + ctx.margin * 0.8
    warnings = []
    if H is None:
        H = natural_h
    elif natural_h > H + 0.5:
        warnings.append(f"Innehållet ryms inte i formatet '{fmt}' ({natural_h:.0f} pt behövs, {H:.0f} pt finns). "
                        "Ytan har förlängts – korta texten, ta bort moduler eller välj format 'lang'.")
        H = natural_h
    extra = H - natural_h
    gap_extra = min(extra / max(1, len(rows) + 1), vgap * 3) if rows else 0
    sc = Scene(W, H, bg=ctx.bg, title=spec["titel"], font=ctx.bf, font_web=ctx.t["font_web"])
    y = draw_header(sc, ctx, spec)
    y += vgap * 1.2 + gap_extra
    for row, rh in zip(rows, heights):
        for m, x, w in place(row):
            with sc.group(m.get("id") or f"modul-{spec['moduler'].index(m) + 1}-{m['typ']}", alt_text(m)):
                MODULES[m["typ"]](sc, ctx, x, y, w, rh, m)
        y += rh + vgap + gap_extra
    draw_footer(sc, ctx, spec, H - ctx.margin * 0.8 - foot_h, utkast)
    alts = [alt_text(m) for m in spec["moduler"]]
    sc.desc = (spec.get("alt_text") or f"{spec['titel']}. {spec.get('underrubrik', '')} " + " ".join(alts)
               + f" Källa: {spec.get('kalla', 'saknas')}.")
    sc.notes = "Datatabell och beskrivning:\n" + data_tables(spec)
    warnings += [f"Kontrast i designuttrycket: {i}" for i in issues]
    warnings += sc.check()
    return sc, warnings


def draw_header(sc, ctx, spec):
    W = ctx.W
    x, w = ctx.margin, W - 2 * ctx.margin
    band = spec.get("rubrikstil") == "band"
    tw = w * (0.86 if ctx.H and ctx.H > ctx.W else 1.0)
    y = ctx.margin
    ink, muted, acc = ctx.ink, ctx.muted, ctx.accent
    if band:
        tmp = Scene(W, 10000, font=ctx.bf)
        hh = _header_content(tmp, ctx, spec, x, y, tw, ink, muted, acc)
        sc.rect(0, 0, W, y + hh + ctx.margin * 0.7, fill=ctx.accent)
        on = readable_text(ctx.accent)
        hh = _header_content(sc, ctx, spec, x, y, tw, on, mix(on, ctx.accent, 0.15), on)
        return y + hh + ctx.margin * 0.7 - ctx.margin * 0.4
    return y + _header_content(sc, ctx, spec, x, y, tw, ink, muted, acc)


def _header_content(sc, ctx, spec, x, y, w, ink, muted, acc):
    y0 = y
    sc.rect(x, y, 36 * ctx.f, 4 * ctx.f, fill=acc)
    y += 12 * ctx.f
    if spec.get("overrubrik"):
        y += sc.text(x, y, w, spec["overrubrik"], size=ctx.s["kicker"], color=acc, bold=True, caps=True, tracking=1.0 * ctx.f,
                     font=ctx.bf)["h"] + 6 * ctx.f
    y += sc.text(x, y, w, spec["titel"], size=ctx.s["display"], color=ink, bold=True, font=ctx.hf, lh=1.08)["h"]
    if spec.get("underrubrik"):
        y += 8 * ctx.f + sc.text(x, y + 8 * ctx.f, w, spec["underrubrik"], size=ctx.s["sub"], color=muted, font=ctx.bf, lh=1.3)["h"]
    return y - y0


def draw_footer(sc, ctx, spec, y, utkast):
    x, w = ctx.margin, ctx.W - 2 * ctx.margin
    sc.rect(x, y, w, 0.8 * ctx.f, fill=mix(ctx.ink, ctx.bg, 0.7))
    yy = y + 8 * ctx.f
    right = spec.get("avsandare", "")
    rw = (text_width_pt(right, ctx.s["small"], ctx.bf, True) + 12) if right else 0
    k = spec.get("kalla") or "KÄLLA SAKNAS – utkast, får inte publiceras."
    lw = w - rw - 12 * ctx.f
    h1 = sc.text(x, yy, lw, f"Källa: {k}", size=ctx.s["small"], color=ctx.ink if spec.get("kalla") else "#B00020",
                 bold=not spec.get("kalla"), font=ctx.bf, lh=1.35)["h"]
    hh = h1
    if spec.get("fotnot"):
        hh += 3 + sc.text(x, yy + hh + 3, lw, spec["fotnot"], size=ctx.s["small"], color=ctx.muted, font=ctx.bf, lh=1.35)["h"]
    if right:
        sc.text(x + w - rw, yy, rw, right, size=ctx.s["small"], color=ctx.muted, bold=True, align="right", nowrap=True, font=ctx.bf)
    if utkast:
        hh += 3 + sc.text(x, yy + hh + 3, lw, "UTKAST – kontrollera siffror och källor före publicering.", size=ctx.s["small"],
                          color="#B00020", bold=True, font=ctx.bf)["h"]
    return 8 * ctx.f + hh


# ---------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Bygger en infografik (SVG och/eller redigerbar PPTX) från en JSON-specifikation.",
        epilog="Moduler: " + ", ".join(MODULTYPER) + ". Format: " + ", ".join(FORMATS) + ".")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation")
    ap.add_argument("--out", help="utfil (.svg eller .pptx)")
    ap.add_argument("--pptx", help="skriv även en PPTX-fil med redigerbara former")
    ap.add_argument("--svg", help="skriv även en SVG-fil")
    ap.add_argument("--beskrivning", help="skriv alt-text och datatabeller till en Markdown-fil")
    ap.add_argument("--utkast", action="store_true", help="tillåt saknad källa (märks UTKAST i bilden)")
    ap.add_argument("--ikoner", action="store_true", help="lista tillgängliga ikoner")
    ap.add_argument("--exempel", action="store_true", help="skriv ut en exempelspecifikation")
    a = ap.parse_args(argv)
    if a.ikoner:
        print("Ikoner:", ", ".join(icon_names()))
        return 0
    if a.exempel:
        print(json.dumps(EXEMPEL, ensure_ascii=False, indent=2))
        return 0
    if not a.spec or not (a.out or a.pptx or a.svg):
        ap.error("ange en specifikation och minst en utfil (--out, --svg eller --pptx)")
    try:
        spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"FEL: kunde inte läsa specifikationen: {e}", file=sys.stderr)
        return 2
    errs, warns = validate(spec, a.utkast)
    if errs:
        for e in errs:
            print(f"FEL: {e}", file=sys.stderr)
        return 2
    try:
        sc, w2 = build(spec, a.utkast)
    except SpecFel as e:
        print(f"FEL: {e}", file=sys.stderr)
        return 2
    outs = []
    svg_path = a.svg or (a.out if a.out and a.out.lower().endswith(".svg") else None)
    pptx_path = a.pptx or (a.out if a.out and a.out.lower().endswith(".pptx") else None)
    if a.out and not (a.out.lower().endswith(".svg") or a.out.lower().endswith(".pptx")):
        print("FEL: --out ska sluta på .svg eller .pptx", file=sys.stderr)
        return 2
    if svg_path:
        Path(svg_path).write_text(sc.to_svg(), encoding="utf-8")
        outs.append(svg_path)
    if pptx_path:
        try:
            sc.to_pptx(pptx_path, fit="exakt")
        except ImportError:
            print("FEL: python-pptx saknas – PPTX kan inte skrivas.", file=sys.stderr)
            return 3
        outs.append(pptx_path)
    if a.beskrivning:
        md = (f"# {spec['titel']}\n\n## Alt-text\n\n{sc.desc}\n\n## Datatabeller\n{data_tables(spec)}\n\n"
              f"Källa: {spec.get('kalla', 'saknas')}\n")
        Path(a.beskrivning).write_text(md, encoding="utf-8")
        outs.append(a.beskrivning)
    print(f"Infografik '{spec['titel']}': {len(spec['moduler'])} moduler, format {spec.get('format', 'a4-staende')} "
          f"({sc.width:.0f} × {sc.height:.0f} pt), uttryck {spec.get('uttryck', 'institutionell')}.")
    print("Skrev: " + ", ".join(outs))
    allw = list(dict.fromkeys(warns + w2))
    if allw:
        print(f"Varningar ({len(allw)}):")
        for w in allw:
            print(f"  – {w}")
    else:
        print("Inga överlapp eller textproblem hittades.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

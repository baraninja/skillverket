# SPDX-License-Identifier: Apache-2.0
"""Kärna för avancerade diagram: scen, skalor, svensk formatering, layoutalgoritmer och integritetskontroller.

Endast Pythons standardbibliotek plus skillverket_design (delad designkärna). Samma scen ritas av
SVG-, HTML- och matplotlib-baksidorna i dv_backends.py, så att alla format visar exakt samma diagram.
Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from skillverket_design import (OKABE_ITO, contrast_ratio, distinguishable, fmt_number, mix, readable_text, sequential,
                        diverging, text_width_pt, theme as skillverket_theme, wrap)


class SpecFel(ValueError):
    """Fel i diagramspecifikationen som gör att diagrammet inte kan ritas."""


# ------------------------------------------------------------------ scen

@dataclass
class Scene:
    """Formatneutral beskrivning av ett diagram i pixelkoordinater (origo uppe till vänster)."""
    w: float
    h: float
    t: dict
    items: list = field(default_factory=list)

    def _add(self, kind, meta, **kw):
        d = {"k": kind, **kw}
        if meta:
            d["meta"] = {k: v for k, v in meta.items() if v not in (None, "")}
        self.items.append(d)
        return d

    def rect(self, x, y, w, h, fill, stroke=None, sw=0, rx=0, opacity=1.0, meta=None, hatch=False):
        if w < 0:
            x, w = x + w, -w
        if h < 0:
            y, h = y + h, -h
        return self._add("rect", meta, x=x, y=y, w=w, h=h, fill=fill, stroke=stroke, sw=sw, rx=rx,
                         opacity=opacity, hatch=hatch)

    def line(self, x1, y1, x2, y2, stroke, sw=1, dash=None, opacity=1.0, meta=None, cap="butt"):
        return self._add("line", meta, x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, sw=sw, dash=dash,
                         opacity=opacity, cap=cap)

    def poly(self, pts, stroke=None, sw=1, fill=None, closed=False, dash=None, opacity=1.0, meta=None):
        return self._add("poly", meta, pts=[(round(x, 2), round(y, 2)) for x, y in pts], stroke=stroke, sw=sw,
                         fill=fill, closed=closed, dash=dash, opacity=opacity)

    def path(self, cmds, fill=None, stroke=None, sw=1, opacity=1.0, meta=None):
        """cmds: lista av ('M',x,y) ('L',x,y) ('C',x1,y1,x2,y2,x,y) ('Z',)."""
        return self._add("path", meta, cmds=cmds, fill=fill, stroke=stroke, sw=sw, opacity=opacity)

    def circle(self, cx, cy, r, fill, stroke=None, sw=0, opacity=1.0, meta=None):
        return self._add("circle", meta, cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, sw=sw, opacity=opacity)

    def text(self, x, y, s, size=13, fill=None, weight="normal", anchor="start", baseline="alphabetic",
             role="body", italic=False, rotate=0, meta=None, halo=False):
        return self._add("text", meta, x=x, y=y, s=str(s), size=size, fill=fill or self.t["text"],
                         weight=weight, anchor=anchor, baseline=baseline, role=role, italic=italic,
                         rotate=rotate, halo=halo)


# ------------------------------------------------------------------ tema

def chart_theme(expression: str = "datadriven", profile: dict | None = None) -> dict:
    """Designtokens för diagram, härledda ur skillverket_design.theme med diagramspecifika tillägg."""
    t = skillverket_theme(expression, profile)
    dark = contrast_ratio(t["bg"], "#000000") < contrast_ratio(t["bg"], "#FFFFFF")
    t["dark"] = dark
    t["grid"] = mix(t["bg"], t["text"], 0.12)
    t["axis"] = mix(t["bg"], t["text"], 0.45)
    t["context"] = mix(t["bg"], t["text"], 0.32)      # grå för kontextserier
    t["context_light"] = mix(t["bg"], t["text"], 0.16)
    # Accent för grafik måste klara 3:1 mot bakgrunden (WCAG 1.4.11).
    pal = list(t["palette"])
    if pal == list(OKABE_ITO):
        # Diagramordning: de mest särskiljbara först; svart ersätts av mörkgrått och gult hamnar sist.
        pal = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#F0E442", "#4D4D4D"]
    if dark:
        pal = [c if contrast_ratio(c, t["bg"]) >= 3 else mix(c, "#FFFFFF", 0.35) for c in pal]
        pal = [c for c in pal if c.upper() != "#000000"] + ["#FFFFFF"]
    else:
        pal = [c if contrast_ratio(c, t["bg"]) >= 3 else _darken_to(c, t["bg"], 3.0) for c in pal]
    t["palette"] = pal
    t["pos"] = pal[0]          # ökning / positivt
    t["neg"] = pal[3] if len(pal) > 3 else t["accent2"]  # minskning / negativt (vermiljon)
    t["font"] = t["font_web"]
    return t


def _darken_to(c: str, bg: str, target: float) -> str:
    for i in range(1, 20):
        cc = mix(c, "#000000", i * 0.05)
        if contrast_ratio(cc, bg) >= target:
            return cc
    return c


# ------------------------------------------------------------------ format

class Fmt:
    """Svensk sifferformatering med valfri delare och enhet: Fmt({'decimaler':1,'delare':1e6,'suffix':' mdkr'})."""

    def __init__(self, spec: dict | None = None, default_decimals: int = 0):
        spec = spec or {}
        self.dec = spec.get("decimaler", default_decimals)
        self.div = spec.get("delare", 1) or 1
        self.suffix = spec.get("suffix", "")
        self.prefix = spec.get("prefix", "")

    def __call__(self, v, dec=None, signed=False, suffix=True) -> str:
        if v is None or (isinstance(v, float) and math.isnan(v)):
            return ".."
        d = self.dec if dec is None else dec
        s = fmt_number(v / self.div, d)
        if signed and v > 0:
            s = "+" + s
        elif v < 0:
            s = "−" + s.lstrip("-")
        return f"{self.prefix}{s}{self.suffix if suffix else ''}"

    def axis(self, v, step) -> str:
        """Axeletikett utan enhet, med så få decimaler som stegen kräver."""
        val = v / self.div
        st = step / self.div
        d = next((k for k in range(4) if abs(round(st, k) - st) < 1e-9 * max(1, abs(st))), 3) if st else 0
        s = fmt_number(val, d)
        return ("−" + s.lstrip("-")) if val < 0 else s


def pct(v, dec=1) -> str:
    return ".." if v is None else fmt_number(v, dec, "%")


# ------------------------------------------------------------------ skalor

def nice_ticks(lo: float, hi: float, n: int = 5) -> list[float]:
    if hi == lo:
        hi = lo + 1
    raw = (hi - lo) / max(n, 1)
    mag = 10 ** math.floor(math.log10(raw))
    step = min((m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw), default=10 * mag)
    start = math.floor(lo / step + 1e-9) * step
    ticks, v = [], start
    while v <= hi + step * 1e-6:
        ticks.append(round(v, 10))
        v += step
    if ticks[-1] < hi - 1e-9:
        ticks.append(round(ticks[-1] + step, 10))
    return ticks


def nice_domain(lo, hi, n=5, zero=False):
    if zero:
        lo, hi = min(lo, 0), max(hi, 0)
    t = nice_ticks(lo, hi, n)
    return t[0], t[-1], t


class Lin:
    def __init__(self, d0, d1, r0, r1):
        self.d0, self.d1, self.r0, self.r1 = d0, d1, r0, r1

    def __call__(self, v):
        if self.d1 == self.d0:
            return (self.r0 + self.r1) / 2
        return self.r0 + (v - self.d0) / (self.d1 - self.d0) * (self.r1 - self.r0)


def tw(s: str, size: float, t: dict | None = None, bold=False) -> float:
    """Uppskattad textbredd i pixlar."""
    font = (t or {}).get("font_body", "Segoe UI")
    return text_width_pt(str(s), size, font, bold)


def wrap_px(s: str, width: float, size: float, t: dict, bold=False) -> list[str]:
    return [x for x in wrap(str(s), width, size, t.get("font_body", "Segoe UI"), bold) if x != ""] or [""]


def spread_labels(ys: list[float], min_gap: float, lo: float, hi: float) -> list[float]:
    """Flyttar etikettpositioner så att de inte överlappar (behåller ordning)."""
    if not ys:
        return []
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    pos = [ys[i] for i in order]
    for _ in range(60):
        moved = False
        for i in range(1, len(pos)):
            if pos[i] - pos[i - 1] < min_gap:
                mid = (pos[i] + pos[i - 1]) / 2
                pos[i - 1], pos[i] = mid - min_gap / 2, mid + min_gap / 2
                moved = True
        pos = [min(max(p, lo), hi) for p in pos]
        if not moved:
            break
    for i in range(1, len(pos)):  # sista passet: tvinga isär nedåt
        if pos[i] - pos[i - 1] < min_gap:
            pos[i] = pos[i - 1] + min_gap
    out = [0.0] * len(ys)
    for k, i in enumerate(order):
        out[i] = pos[k]
    return out


# ------------------------------------------------------------------ layout: squarified treemap

def squarify(values: list[float], x: float, y: float, w: float, h: float) -> list[tuple[float, float, float, float]]:
    """Squarified treemap (Bruls, Huizing & van Wijk 2000). values sorteras fallande av anroparen.
    Returnerar (x, y, w, h) per värde i samma ordning."""
    total = sum(values)
    if total <= 0 or w <= 0 or h <= 0:
        return [(x, y, 0, 0) for _ in values]
    scale = w * h / total
    areas = [v * scale for v in values]
    rects: list = []

    def worst(row, side):
        s = sum(row)
        if s == 0:
            return math.inf
        return max(max(side * side * r / (s * s), (s * s) / (side * side * r)) for r in row if r > 0)

    def layout_row(row, x, y, w, h):
        s = sum(row)
        out = []
        if w >= h:  # lägg raden som en kolumn till vänster
            cw = s / h if h else 0
            yy = y
            for r in row:
                rh = r / cw if cw else 0
                out.append((x, yy, cw, rh))
                yy += rh
            return out, (x + cw, y, w - cw, h)
        rh = s / w if w else 0
        xx = x
        for r in row:
            cw = r / rh if rh else 0
            out.append((xx, y, cw, rh))
            xx += cw
        return out, (x, y + rh, w, h - rh)

    i, row = 0, []
    rx, ry, rw, rh = x, y, w, h
    while i < len(areas):
        side = min(rw, rh)
        a = areas[i]
        if not row or worst(row + [a], side) <= worst(row, side):
            row.append(a)
            i += 1
        else:
            placed, (rx, ry, rw, rh) = layout_row(row, rx, ry, rw, rh)
            rects.extend(placed)
            row = []
    if row:
        placed, _ = layout_row(row, rx, ry, rw, rh)
        rects.extend(placed)
    return rects


# ------------------------------------------------------------------ layout: sankey

def sankey_layout(nodes: list[dict], links: list[dict], x0, y0, x1, y1, node_w=14, gap=14, iterations=24):
    """Egen sankeylayout: kolumner efter längsta väg, nodhöjd efter max(in, ut), avslappning mot
    flödesviktade medelpositioner och länkar som kubiska band. Returnerar (nodes, links) berikade med geometri."""
    idx = {n["id"]: n for n in nodes}
    for n in nodes:
        n["in"], n["out"] = [], []
    for l in links:
        idx[l["fran"]]["out"].append(l)
        idx[l["till"]]["in"].append(l)
    # kolumn: längsta väg från en källa (eller angiven kolumn)
    col = {}

    def depth(nid, seen=()):
        if nid in col:
            return col[nid]
        if nid in seen:
            raise SpecFel(f"Sankeyflödena innehåller en cykel vid noden '{nid}'.")
        n = idx[nid]
        if n.get("kolumn") is not None:
            col[nid] = int(n["kolumn"])
        else:
            col[nid] = 0 if not n["in"] else 1 + max(depth(l["fran"], seen + (nid,)) for l in n["in"])
        return col[nid]

    for n in nodes:
        depth(n["id"])
    ncol = max(col.values()) + 1
    for n in nodes:
        n["col"] = col[n["id"]]
        n["value"] = max(sum(l["varde"] for l in n["in"]), sum(l["varde"] for l in n["out"]))
    cols = [[n for n in nodes if n["col"] == c] for c in range(ncol)]
    H = y1 - y0
    ky = min((H - gap * (len(c) - 1)) / max(sum(n["value"] for n in c), 1e-9) for c in cols)
    xstep = (x1 - x0 - node_w) / max(ncol - 1, 1)
    for c, cn in enumerate(cols):
        y = y0
        for n in cn:
            n["x0"] = x0 + c * xstep
            n["x1"] = n["x0"] + node_w
            n["h"] = max(n["value"] * ky, 1.5)
            n["y0"] = y
            y += n["h"] + gap
        _center_column(cn, y0, y1, gap)
    # avslappning: flytta noder mot viktade medel av grannarnas position, behåll angiven ordning
    for it in range(iterations):
        alpha = 0.99 ** it * 0.5
        for cn in (cols if it % 2 == 0 else list(reversed(cols))):
            for n in cn:
                nb = [(l["varde"], idx[l["fran"]]) for l in n["in"]] + [(l["varde"], idx[l["till"]]) for l in n["out"]]
                if not nb:
                    continue
                tot = sum(v for v, _ in nb)
                target = sum(v * (m["y0"] + m["h"] / 2) for v, m in nb) / tot
                n["y0"] += (target - (n["y0"] + n["h"] / 2)) * alpha
            _resolve(cn, y0, y1, gap)
    # länkarnas positioner vid noderna (sorterade efter motpartens läge för färre korsningar)
    for n in nodes:
        n["out"].sort(key=lambda l: idx[l["till"]]["y0"])
        n["in"].sort(key=lambda l: idx[l["fran"]]["y0"])
        y = n["y0"]
        for l in n["out"]:
            l["w"] = l["varde"] * ky
            l["sy"] = y + l["w"] / 2
            y += l["w"]
        y = n["y0"]
        for l in n["in"]:
            l["ty"] = y + l["varde"] * ky / 2
            y += l["varde"] * ky
    return nodes, links, ky


def _center_column(cn, y0, y1, gap):
    if not cn:
        return
    total = sum(n["h"] for n in cn) + gap * (len(cn) - 1)
    off = y0 + (y1 - y0 - total) / 2 - cn[0]["y0"]
    for n in cn:
        n["y0"] += off


def _resolve(cn, y0, y1, gap):
    """Tar bort överlapp i en kolumn utan att ändra ordningen."""
    y = y0
    for n in cn:
        if n["y0"] < y:
            n["y0"] = y
        y = n["y0"] + n["h"] + gap
    over = y - gap - y1
    if over > 0:
        n_last = cn[-1]
        n_last["y0"] -= over
        y = n_last["y0"] - gap
        for n in reversed(cn[:-1]):
            if n["y0"] + n["h"] > y:
                n["y0"] = y - n["h"]
            y = n["y0"] - gap


# ------------------------------------------------------------------ layout: beeswarm

def beeswarm(xs: list[float], r: float, cy: float, max_dy: float) -> list[float]:
    """Placerar punkter längs x utan överlapp genom att flytta dem växelvis upp och ned från mittlinjen."""
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    placed: list[tuple[float, float]] = []
    ys = [cy] * len(xs)
    d = 2 * r + 0.6
    for i in order:
        x = xs[i]
        cands = [0.0]
        for k in range(1, 400):
            off = (k + 1) // 2 * (r * 0.5)
            cands.append(off if k % 2 else -off)
        near = [(px, py) for px, py in placed if abs(px - x) < d]
        for dy in cands:
            y = cy + dy
            if all((px - x) ** 2 + (py - y) ** 2 >= d * d for px, py in near):
                ys[i] = max(cy - max_dy, min(cy + max_dy, y))
                break
        placed.append((x, ys[i]))
    return ys


# ------------------------------------------------------------------ hjälpfunktioner

def seq_colors(n: int, base: str, bg: str = "#FFFFFF") -> list[str]:
    """Sekventiell skala från nästan bakgrund till mörkare än basfärgen, via linjär blandning
    (undviker de mättade mellantoner som ren HLS-ljusning kan ge)."""
    light, dark = mix(base, bg, 0.9), mix(base, "#000000", 0.35)
    out = []
    for i in range(n):
        x = i / max(n - 1, 1)
        out.append(mix(light, base, x / 0.72) if x <= 0.72 else mix(base, dark, (x - 0.72) / 0.28))
    return out


def num(v):
    """Tal eller None (saknat värde är inte noll)."""
    if v is None or v == "" or v == "..":
        return None
    if isinstance(v, (int, float)):
        return None if isinstance(v, float) and math.isnan(v) else float(v)
    try:
        return float(str(v).replace(" ", "").replace(" ", "").replace(",", "."))
    except ValueError:
        return None


def series_colors(t: dict, n: int) -> list[str]:
    pal = t["palette"]
    if n > len(pal):
        raise SpecFel(f"{n} serier kan inte särskiljas med färg (högst {len(pal)}). Använd småmultiplar eller markera färre serier.")
    return pal[:n]


def cvd_warnings(colors: list[str]) -> list[str]:
    bad = distinguishable(list(dict.fromkeys(colors)))
    return [f"Färgerna {a} och {b} kan vara svåra att skilja vid nedsatt färgseende – direktetiketter används."
            for a, b in bad[:3]]


__all__ = ["Scene", "SpecFel", "chart_theme", "Fmt", "pct", "nice_ticks", "nice_domain", "Lin", "tw", "wrap_px",
           "spread_labels", "seq_colors", "squarify", "sankey_layout", "beeswarm", "num", "series_colors", "cvd_warnings",
           "readable_text", "sequential", "diverging", "mix", "contrast_ratio", "OKABE_ITO"]

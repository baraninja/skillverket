#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Tematiska kartor över Sveriges kommuner och län från en JSON-specifikation.

Kartyper (fältet "typ"):
  koroplet      – områden färgade efter klass (andelar, kvoter, per invånare)
  smamultiplar  – flera koropleter (t.ex. år) med SAMMA klassgränser
  symboler      – proportionella cirklar i områdenas etikettpunkter (antal, absoluta tal)
  flode         – flödeslinjer mellan etikettpunkter (pendling, flyttningar), bredd efter värde

Utformat (efter --out): .svg (endast standardbiblioteket), .html (interaktiv, fristående,
tangentbordsnavigerbar med datatabell), .png och .pdf (kräver matplotlib, t.ex. i Copilots kodmiljö).

Gränser: SCB, Digitala gränser (CC0), förprojicerade i SWEREF 99 TM (EPSG:3006). Inga gränser,
positioner eller värden hittas på: allt ritas från paketets geodata och specifikationens data,
och värden kopplas på kod – aldrig på namn.

    python karta.py spec.json --out karta.svg
    python karta.py spec.json --out karta.png --dpi 200
    python karta.py spec.json --out karta.html
    python karta.py --exempel > spec.json        # skriv en exempelspecifikation

Specifikationens fält beskrivs i references/specifikation.md.
"""
from __future__ import annotations

import argparse
import csv
import html
import io
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kodmatchning import find_resource, load_codes  # noqa: E402
import klassindelning as ki  # noqa: E402

try:
    import skillverket_design as ad  # noqa: E402
except ImportError:  # källträdet: shared/scripts
    sys.path.insert(0, str(find_resource("scripts/skillverket_design.py").parent))
    import skillverket_design as ad  # noqa: E402

PROJ_NOTE = "Projektion: SWEREF 99 TM (EPSG:3006)."
BOUNDARY_NOTE = "Gränser: SCB, Digitala gränser (CC0), förenklade."
MISSING_FILL = "#D3D6DA"
HATCH_COLOR = "#6B6B6B"
BASE_FILL = "#E3E6EA"
SKYDDAT = {"..", "sekretess", "röjanderisk", "skyddat", "privacy", "Privacy", "x"}

INSETS = {
    "stockholm": {"namn": "Stockholmsområdet", "etikett": ["0180"],
                  "koder": ["0114", "0115", "0117", "0120", "0123", "0125", "0126", "0127", "0128", "0136", "0138",
                            "0139", "0160", "0162", "0163", "0180", "0182", "0183", "0184", "0186", "0187", "0191"]},
    "goteborg": {"namn": "Göteborgsområdet", "etikett": ["1480"], "koder": ["1480", "1481", "1482", "1401", "1402", "1407", "1440", "1441"]},
    "malmo": {"namn": "Malmöområdet", "etikett": ["1280", "1281"], "koder": ["1280", "1281", "1261", "1262", "1263", "1230", "1231", "1233"]},
}

EXEMPEL = {
    "typ": "koroplet", "niva": "lan", "uttryck": "datadriven", "format": "staende",
    "titel": "Exempel: fiktiva värden per län",
    "undertitel": "Tydligt märkt exempel med påhittade värden – ersätt med verkliga data och källa.",
    "variabel": "Exempelvärde", "enhet": "%", "matt": "andel",
    "kalla": "Källa: fiktiva exempeldata (Exempelkommun).",
    "klassning": {"metod": "kvantiler", "klasser": 4},
    "data": {"01": 12.5, "03": 10.1, "04": 9.0, "05": 9.8, "06": 8.7, "07": 8.1, "08": 7.4, "09": "..",
             "10": 7.9, "12": 11.8, "13": 10.6, "14": 11.2, "17": 7.0, "18": 8.8, "19": 9.1, "20": 7.2,
             "21": 6.9, "22": 6.5, "23": None, "24": 8.3, "25": 6.1},
}


# ================================================================ geodata

class Geo:
    def __init__(self, niva: str):
        fname = {"kommun": "kommuner.json", "lan": "lan.json"}[niva]
        gj = json.loads(find_resource(f"assets/geodata/{fname}").read_text(encoding="utf-8"))
        self.niva = niva
        self.meta = gj.get("skillverket", {})
        self.features = []
        for f in gj["features"]:
            rings = [ring for poly in f["geometry"]["coordinates"] for ring in poly]
            xs = [p[0] for r in rings for p in r]
            ys = [p[1] for r in rings for p in r]
            self.features.append({"kod": f["properties"]["kod"], "namn": f["properties"]["namn"],
                                  "lan": f["properties"].get("lan", f["properties"]["kod"][:2]),
                                  "rings": rings, "bbox": (min(xs), min(ys), max(xs), max(ys))})
        self.by = {f["kod"]: f for f in self.features}
        self.bbox = bbox_union([f["bbox"] for f in self.features])


_GEO: dict[str, Geo] = {}


def geo(niva: str) -> Geo:
    if niva not in _GEO:
        _GEO[niva] = Geo(niva)
    return _GEO[niva]


def bbox_union(bbs):
    return (min(b[0] for b in bbs), min(b[1] for b in bbs), max(b[2] for b in bbs), max(b[3] for b in bbs))


def pad_bbox(bb, frac=0.04):
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    return (bb[0] - w * frac, bb[1] - h * frac, bb[2] + w * frac, bb[3] + h * frac)


def fit_bbox_to_aspect(bb, aspect):
    """Utökar bb så att bredd/höjd = aspect (centrerat)."""
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    if w / h < aspect:
        w = h * aspect
    else:
        h = w / aspect
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


class Proj:
    """Linjär avbildning från SWEREF 99 TM (meter) till sidkoordinater (punkter, y nedåt)."""

    def __init__(self, bb, rect):
        x, y, w, h = rect
        self.s = min(w / (bb[2] - bb[0]), h / (bb[3] - bb[1]))
        mw, mh = (bb[2] - bb[0]) * self.s, (bb[3] - bb[1]) * self.s
        self.ox = x + (w - mw) / 2 - bb[0] * self.s
        self.oy = y + (h - mh) / 2 + bb[3] * self.s
        self.rect = (x + (w - mw) / 2, y + (h - mh) / 2, mw, mh)

    def __call__(self, X, Y):
        return self.ox + X * self.s, self.oy - Y * self.s


# ================================================================ data

def load_series(spec: dict, base: Path) -> dict[str, dict]:
    """Returnerar {serienamn: {kod: värde}} (en serie för vanliga kartor)."""
    if spec.get("serier"):
        return {str(k): dict(v) for k, v in spec["serier"].items()}
    if "data" in spec:
        return {"": dict(spec["data"])}
    if spec.get("data_fil"):
        p = (base / spec["data_fil"]) if not Path(spec["data_fil"]).is_absolute() else Path(spec["data_fil"])
        text = p.read_text(encoding="utf-8-sig")
        dialect = csv.Sniffer().sniff(text[:4000], delimiters=",;\t")
        rows = list(csv.DictReader(io.StringIO(text), dialect=dialect))
        kk = spec.get("kodkolumn", "kod")
        cols = spec.get("vardekolumner") or [spec.get("vardekolumn")]
        if len(cols) > 1 or spec.get("typ") == "smamultiplar":
            return {c: {r[kk].zfill(4 if len(r[kk]) > 2 else 2): r[c] for r in rows} for c in cols}
        return {"": {r[kk].zfill(4 if len(r[kk]) > 2 else 2): r[cols[0]] for r in rows}}
    if spec.get("typ") in ("symboler", "flode"):
        return {"": {}}
    raise SystemExit("Specifikationen saknar data ('data', 'serier' eller 'data_fil').")


def value_state(v):
    """('varde', tal) | ('skyddat', None) | ('saknas', None)."""
    if isinstance(v, dict):
        st = str(v.get("status", "")).lower()
        if st in {"privacy", "sekretess", "skyddat"}:
            return "skyddat", None
        v = v.get("value", v.get("varde"))
    if isinstance(v, str) and v.strip() in SKYDDAT:
        return "skyddat", None
    x = ki.to_number(v)
    return ("varde", x) if x is not None else ("saknas", None)


def normalise(series: dict, spec: dict, warnings: list) -> dict:
    nm = spec.get("normalisering")
    if not nm:
        return series
    den = nm.get("namnare") or {}
    fac = float(nm.get("faktor", 1))
    out = {}
    for s, data in series.items():
        d2 = {}
        for k, v in data.items():
            st, x = value_state(v)
            dn = ki.to_number(den.get(k))
            if st != "varde":
                d2[k] = ".." if st == "skyddat" else None
            elif not dn:
                d2[k] = None
                warnings.append(f"Nämnare saknas för {k} – värdet visas som 'uppgift saknas'.")
            else:
                d2[k] = x / dn * fac
        out[s] = d2
    return out


# ================================================================ scen (gemensam för SVG och matplotlib)

class Scene:
    def __init__(self, W, H, theme):
        self.W, self.H, self.t = W, H, theme
        self.items: list[dict] = []

    def add(self, **kw):
        self.items.append(kw)
        return kw

    def text(self, x, y, s, size, color=None, weight="normal", anchor="start", halo=False, italic=False, **kw):
        return self.add(t="text", x=x, y=y, s=s, size=size, color=color or self.t["text"], weight=weight,
                        anchor=anchor, halo=halo, italic=italic, **kw)

    def para(self, x, y, s, size, width, color=None, weight="normal", lh=1.3, **kw):
        """Radbruten text. Returnerar y efter sista raden."""
        for line in ad.wrap(s, width, size, self.t["font_body"], weight == "bold"):
            self.text(x, y, line, size, color, weight, **kw)
            y += size * lh
        return y


def fmt_val(x, dec, unit=""):
    s = ki.fmt(x, dec)
    if unit:
        s += (" " if unit in {"%", "‰"} else " ") + unit
    return s


def palette(spec, k, color_index, theme, diverging_full=None):
    f = spec.get("farg") or {}
    if f.get("farger"):
        cols = list(f["farger"])
        if len(cols) < k:
            raise SystemExit(f"'farg.farger' har {len(cols)} färger men {k} klasser behövs.")
        return cols[:k]
    if f.get("skala") == "divergerande" or (spec.get("klassning") or {}).get("metod") == "divergerande":
        full = ad.diverging(diverging_full or k, f.get("lag", "#B2182B"), f.get("hog", "#2166AC"))
        return [full[i] for i in (color_index or range(k))]
    return ad.sequential(k, f.get("bas", theme["sequential_base"]), dark=f.get("mork"), method=f.get("metod", "mix"))


# ---------------------------------------------------------------- byggstenar

def draw_areas(sc: Scene, g: Geo, proj: Proj, fills: dict, clip=None, interactive_attrs=None, stroke="#FFFFFF",
               sw=0.3, focusable=True, group="omraden"):
    for f in g.features:
        x0, y0 = proj(f["bbox"][0], f["bbox"][3])
        x1, y1 = proj(f["bbox"][2], f["bbox"][1])
        if clip and (x1 < clip[0] or x0 > clip[0] + clip[2] or y1 < clip[1] or y0 > clip[1] + clip[3]):
            continue
        fill, hatch = fills.get(f["kod"], (BASE_FILL, False))
        rings = [[proj(X, Y) for X, Y in r] for r in f["rings"]]
        attrs = dict((interactive_attrs or {}).get(f["kod"], {}))
        sc.add(t="poly", rings=rings, fill=fill, hatch=hatch, stroke=stroke, sw=sw, clip=clip, kod=f["kod"],
               attrs=attrs, focusable=focusable, group=group)


def draw_outlines(sc: Scene, niva_outline: str, proj: Proj, clip=None, color="#3C4650", sw=0.55, alpha=0.75):
    g = geo(niva_outline)
    for f in g.features:
        rings = [[proj(X, Y) for X, Y in r] for r in f["rings"]]
        sc.add(t="poly", rings=rings, fill=None, hatch=False, stroke=color, sw=sw, clip=clip, alpha=alpha,
               kod=None, attrs={}, focusable=False, group="lansgranser")


def scale_bar(sc: Scene, proj: Proj, x, y, max_w=90):
    m_per_pt = 1 / proj.s
    target = max_w * m_per_pt
    nice = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500]
    km = max([n for n in nice if n * 1000 <= target] or [1])
    w = km * 1000 * proj.s
    t = sc.t
    sc.add(t="rect", x=x, y=y, w=w / 2, h=3, fill=t["text"], stroke=t["text"], sw=0.4)
    sc.add(t="rect", x=x + w / 2, y=y, w=w / 2, h=3, fill="#FFFFFF", stroke=t["text"], sw=0.4)
    sc.text(x, y + 12, "0", 7.5, t["muted"], anchor="middle")
    sc.text(x + w, y + 12, f"{km} km", 7.5, t["muted"], anchor="middle")


def legend_classes(sc: Scene, x, y, width, title, sub, labels, colors, counts, extra_rows, ref_text=None):
    t = sc.t
    y = sc.para(x, y, title, 11, width, t["text"], "bold", lh=1.25)
    if sub:
        y = sc.para(x, y - 1, sub, 8.5, width, t["muted"], lh=1.3)
    y += 4
    sw_w, sw_h, row = 22, 13, 18
    entries = []
    for lab, col, cnt in zip(labels, colors, counts):
        sc.add(t="rect", x=x, y=y, w=sw_w, h=sw_h, fill=col, stroke="#8A949E", sw=0.4, hatch=False, legend=True)
        sc.text(x + sw_w + 8, y + sw_h - 2.6, lab, 10)
        if cnt is not None:
            sc.text(x + width, y + sw_h - 2.6, f"{cnt}", 9, t["muted"], anchor="end")
        entries.append(lab)
        y += row
    if extra_rows:
        y += 4
        for lab, fill, hatch, cnt in extra_rows:
            sc.add(t="rect", x=x, y=y, w=sw_w, h=sw_h, fill=fill, stroke="#8A949E", sw=0.4, hatch=hatch, legend=True)
            sc.text(x + sw_w + 8, y + sw_h - 2.6, lab, 10)
            if cnt is not None:
                sc.text(x + width, y + sw_h - 2.6, f"{cnt}", 9, t["muted"], anchor="end")
            entries.append(lab)
            y += row
    if counts and any(c is not None for c in counts):
        sc.text(x + width, y + 6, "antal områden", 7.5, t["muted"], anchor="end", italic=True)
        y += 12
    if ref_text:
        y += 6
        y = sc.para(x, y + 4, ref_text, 9, width, t["text"])
    return y, entries


def header(sc: Scene, spec, x, y, width):
    t = sc.t
    y = sc.para(x, y, spec.get("titel", ""), 19 if width > 300 else 17, width, t["text"], "bold", lh=1.18)
    if spec.get("undertitel"):
        y = sc.para(x, y + 2, spec["undertitel"], 11, width, t["muted"], lh=1.32)
    return y


def footer_lines(spec, extra_notes):
    lines = []
    if spec.get("kalla"):
        k = spec["kalla"]
        lines.append(k if k.lower().startswith("källa") else "Källa: " + k)
    for n in (spec.get("anmarkningar") or []) + extra_notes:
        lines.append(n)
    lines.append(f"{BOUNDARY_NOTE} {PROJ_NOTE}")
    return lines


def footer(sc: Scene, lines, x, y_bottom, width, size=8):
    t = sc.t
    wrapped = []
    for ln in lines:
        wrapped += ad.wrap(ln, width, size, t["font_body"])
    lh = size * 1.35
    y = y_bottom - lh * (len(wrapped) - 1)
    for i, ln in enumerate(wrapped):
        sc.text(x, y + i * lh, ln, size, t["muted"])
    return y - size * 1.2


def labels_layer(sc: Scene, codes_tab, kods, proj, clip=None, size=8.5):
    for k in kods:
        r = codes_tab.get(k)
        if not r:
            continue
        px, py = proj(float(r["x"]), float(r["y"]))
        if clip and not (clip[0] <= px <= clip[0] + clip[2] and clip[1] <= py <= clip[1] + clip[3]):
            continue
        sc.add(t="circle", x=px, y=py, r=1.6, fill=sc.t["text"], stroke="#FFFFFF", sw=0.6, alpha=1)
        sc.text(px + 4, py - 3, r["namn"], size, sc.t["text"], "bold", halo=True)


def bar_chart(sc: Scene, side, y0, data, g, cls, colors, unit, ref):
    """Rangordnat stapeldiagram i sidokolumnen (för län: exakta värden och rangordning som kartan inte ger)."""
    t = sc.t
    x, _, w, h = side
    avail = side[1] + side[3] - y0 - 18
    rows = []
    for f in g.features:
        st, v = value_state(data.get(f["kod"]))
        rows.append((f["namn"].replace(" län", ""), st, v))
    rows.sort(key=lambda r: (r[1] != "varde", -(r[2] or 0)))
    n = len(rows)
    rh = min(15.5, avail / max(n, 1))
    if rh < 9:
        return
    sc.text(x, y0, "Rangordning", 11, t["text"], "bold")
    y0 += 10
    label_w = max(ad.text_width_pt(r[0], 8.5, t["font_body"]) for r in rows) + 8
    val_w = 34
    bx0, bx1 = x + label_w, x + w - val_w
    vals = [r[2] for r in rows if r[1] == "varde"]
    lo, hi = min(0, min(vals)), max(0, max(vals))
    sx = (bx1 - bx0) / ((hi - lo) or 1)
    zero = bx0 + (0 - lo) * sx
    for i, (nm, st, v) in enumerate(rows):
        yy = y0 + i * rh
        sc.text(x + label_w - 6, yy + rh * 0.68, nm, 8.5, t["text"], anchor="end")
        if st == "varde":
            c = ki.assign(round(v, cls["data_decimals"]), cls["edges"])
            x0, x1 = sorted((zero, zero + v * sx))
            sc.add(t="rect", x=x0, y=yy + rh * 0.16, w=max(x1 - x0, 0.6), h=rh * 0.68, fill=colors[c] if c is not None else "#FF00FF",
                   stroke="#8A949E", sw=0.3)
            sc.text(x + w, yy + rh * 0.68, fmt_val(v, cls["decimals"], ""), 8, t["text"], anchor="end")
        else:
            sc.text(x + w, yy + rh * 0.68, ".." if st == "skyddat" else "–", 8, t["muted"], anchor="end")
    ybot = y0 + n * rh
    sc.add(t="line", pts=[(zero, y0), (zero, ybot)], stroke=t["text"], sw=0.6)
    if ref.get("varde") is not None:
        rx = zero + float(ref["varde"]) * sx
        sc.add(t="line", pts=[(rx, y0 - 3), (rx, ybot)], stroke=t["text"], sw=0.6, dash=True)
        sc.text(rx, ybot + 10, f"{ref.get('etikett', 'Referens')} {fmt_val(float(ref['varde']), cls['decimals'], unit)}", 8, t["text"], anchor="middle")


# ================================================================ kartbygge

def build(spec: dict, base: Path = Path(".")) -> tuple[Scene, dict]:
    typ = spec.get("typ", "koroplet")
    niva = spec.get("niva", "kommun")
    if niva not in ("kommun", "lan"):
        raise SystemExit("niva ska vara 'kommun' eller 'lan'.")
    theme = ad.theme(spec.get("uttryck", "datadriven"))
    fmt_layout = spec.get("format", "liggande" if typ == "smamultiplar" else "staende")
    W, H = (640, 900) if fmt_layout == "staende" else (1000, 620)
    if typ == "smamultiplar" and not spec.get("storlek"):
        n_ser = len(spec.get("serier") or {}) or 1
        cols_ = n_ser if n_ser <= 4 else math.ceil(n_ser / 2)
        rows_ = math.ceil(n_ser / cols_)
        ph_ = (H - 60 - 14 * (rows_ - 1)) / rows_ - 40
        W = int(30 * 2 + 270 + 28 + cols_ * ph_ * 0.42 + 18 * (cols_ - 1))
    if spec.get("storlek"):
        W, H = spec["storlek"]
    sc = Scene(W, H, theme)
    sc.add(t="rect", x=0, y=0, w=W, h=H, fill=theme["bg"], stroke=None, sw=0)
    g = geo(niva)
    codes_tab = load_codes()
    warnings: list[str] = []
    notes: list[str] = []
    unit = spec.get("enhet", "")
    series = normalise(load_series(spec, base), spec, warnings)
    if spec.get("normalisering", {}).get("enhet"):
        unit = spec["normalisering"]["enhet"]

    # --- kontroll av koder (värden kopplas på kod, aldrig på namn)
    unknown = sorted({k for d in series.values() for k in d if k not in g.by})
    riket = [k for k in unknown if k in ("00", "0000")]
    unknown = [k for k in unknown if k not in riket]
    if unknown:
        names_like = [k for k in unknown if not k.isdigit()]
        if names_like:
            warnings.append(f"{len(names_like)} nycklar är inte koder (t.ex. '{names_like[0]}'). Kör kodmatchning.py först – värden kopplas bara på kod.")
        warnings.append(f"{len(unknown)} koder finns inte i {'kommun' if niva == 'kommun' else 'läns'}geometrin och ritas inte: {', '.join(unknown[:10])}{' …' if len(unknown) > 10 else ''}")
    if riket:
        notes.append("Riket ingår i data men ritas inte.")
    matt = spec.get("matt", "")
    if typ in ("koroplet", "smamultiplar") and matt == "antal" and not spec.get("normalisering"):
        warnings.append("Absoluta tal (antal) på en koropletkarta: stora områden och befolkningsrika kommuner dominerar och "
                        "jämförelsen blir missvisande. Använd andel/per invånare (normalisering) eller typ 'symboler'.")
        notes.append("Obs! Kartan visar absoluta tal; färgen speglar delvis områdenas storlek och folkmängd.")

    meta = {"typ": typ, "niva": niva, "expected": len(g.features), "kalla": spec.get("kalla", ""),
            "projektion": PROJ_NOTE, "warnings": warnings, "unknown_codes": unknown, "panels": []}

    # --- klassindelning (gemensam för alla serier)
    cls = None
    if typ in ("koroplet", "smamultiplar"):
        pooled = [value_state(v)[1] for d in series.values() for v in d.values() if value_state(v)[0] == "varde"
                  and True]
        pooled = [v for v in pooled if v is not None]
        kl = dict(spec.get("klassning") or {})
        ref = (spec.get("referens") or {}).get("varde", kl.get("referens"))
        cls = ki.classify(pooled, kl.get("metod", "kvantiler"), int(kl.get("klasser", 5)), kl.get("granser"),
                          ref if kl.get("metod") == "divergerande" else None, kl.get("avrunda", True),
                          "", kl.get("decimaler"))
        warnings += cls["warnings"]
        full_k = int(kl.get("klasser", 5)) if cls["method"] == "divergerande" else None
        colors = palette(spec, cls["k"], cls["color_index"], theme, full_k)
        bad = ad.distinguishable(colors, 6)
        if bad:
            warnings.append(f"{len(bad)} färgpar kan vara svåra att skilja vid nedsatt färgseende.")
        meta["classes"] = {"edges": cls["edges"], "labels": cls["labels"], "colors": colors, "method": cls["method"],
                           "pooled_counts": cls["counts"]}

    # --- layout
    M = 30
    if fmt_layout == "staende":
        y = header(sc, spec, M, M + 18, W - 2 * M)
        top = y + 12
        flines = footer_lines(spec, notes)
        foot_top = footer(sc, flines, M, H - M + 4, W - 2 * M)
        bottom = foot_top - 6
        side_w = 232
        map_area = (M, top, W - 2 * M - side_w - 22, bottom - top)
        side = (W - M - side_w, top, side_w, bottom - top)
    else:
        side_w = 270
        y = header(sc, spec, M, M + 18, side_w)
        flines = footer_lines(spec, notes)
        foot_top = footer(sc, flines, M, H - M + 4, side_w, size=7.5)
        side = (M, y + 16, side_w, foot_top - y - 22)
        map_area = (M + side_w + 28, M, W - 2 * M - side_w - 28, H - 2 * M)

    world = g.bbox
    ut = spec.get("utsnitt")
    if ut:
        kods = [f["kod"] for f in geo("kommun").features if f["lan"] in ut.get("lan", [])] + list(ut.get("kommuner", []))
        world = pad_bbox(bbox_union([geo("kommun").by[k]["bbox"] for k in kods if k in geo("kommun").by]), 0.03)

    inset_keys = spec.get("inzoomning", [])
    if inset_keys is True:
        inset_keys = ["stockholm", "goteborg", "malmo"]
    if typ == "smamultiplar" or ut:
        inset_keys = [] if not spec.get("inzoomning") else inset_keys

    # --- fyllnader per serie
    def fills_for(data):
        fills, attrs, counts = {}, {}, [0] * (cls["k"] if cls else 0)
        n_miss = n_prot = 0
        drawn_vals = {}
        for f in g.features:
            st, x = value_state(data.get(f["kod"]))
            nm = f["namn"]
            if st == "varde":
                c = ki.assign(round(x, cls["data_decimals"]), cls["edges"])
                if c is None:
                    fills[f["kod"]] = ("#FF00FF", False)
                    warnings.append(f"{nm} ({f['kod']}) har värdet {x} utanför klasserna.")
                else:
                    fills[f["kod"]] = (meta["classes"]["colors"][c], False)
                    counts[c] += 1
                txt = fmt_val(x, cls["decimals"], unit)
                attrs[f["kod"]] = {"data-v": txt, "data-k": str(c), "aria-label": f"{nm}: {txt}"}
                drawn_vals[f["kod"]] = x
            elif st == "skyddat":
                fills[f["kod"]] = ("#FFFFFF", True)
                n_prot += 1
                attrs[f["kod"]] = {"data-v": "skyddat värde (..)", "data-k": "s", "aria-label": f"{nm}: skyddat värde"}
            else:
                fills[f["kod"]] = (MISSING_FILL, False)
                n_miss += 1
                attrs[f["kod"]] = {"data-v": "uppgift saknas", "data-k": "m", "aria-label": f"{nm}: uppgift saknas"}
            attrs[f["kod"]]["data-namn"] = nm
        return fills, attrs, counts, n_miss, n_prot, drawn_vals

    def extra_rows(n_miss, n_prot, show_counts=True):
        rows = []
        if n_prot or spec.get("visa_skyddat_i_legend"):
            rows.append(("Skyddat värde (..)", "#FFFFFF", True, n_prot if show_counts else None))
        if n_miss or spec.get("visa_saknas_i_legend"):
            rows.append(("Uppgift saknas", MISSING_FILL, False, n_miss if show_counts else None))
        return rows

    def draw_insets(fills, attrs, col_rect, y_start, overlay=None, outline_color="#3C4650", outline_sw=0.9):
        """Inzoomningar i högerkolumnen. Returnerar lista med (namn, världsbbox)."""
        out = []
        if not inset_keys:
            return out
        x, _, w, _ = col_rect
        avail = col_rect[1] + col_rect[3] - y_start
        n = len(inset_keys)
        gap = 12
        h_each = min(w * 0.78, (avail - gap * (n - 1)) / n)
        yy = y_start
        for i, key in enumerate(inset_keys):
            ins = INSETS.get(key) if isinstance(key, str) else key
            if ins is None:
                warnings.append(f"Okänd inzoomning '{key}'.")
                continue
            ks = [k for k in ins["koder"] if k in geo("kommun").by]
            bb = pad_bbox(bbox_union([geo("kommun").by[k]["bbox"] for k in ks]), 0.03)
            rect = (x, yy, w, h_each)
            bb = fit_bbox_to_aspect(bb, w / h_each)
            pj = Proj(bb, rect)
            sc.add(t="rect", x=x, y=yy, w=w, h=h_each, fill=theme["bg"], stroke=None, sw=0)
            gi = geo("kommun") if niva == "kommun" else g
            draw_areas(sc, gi, pj, fills, clip=rect, interactive_attrs=attrs, sw=0.5, focusable=False, group="inzoomning")
            if niva == "kommun":
                draw_outlines(sc, "lan", pj, clip=rect, sw=outline_sw, color=outline_color,
                              alpha=0.75 if outline_color != "#FFFFFF" else 1)
            if overlay:
                overlay(pj, rect)
            if spec.get("etiketter_inzoomning", True) and niva == "kommun":
                lab = spec.get("etiketter_i_inzoomning") or ins.get("etikett") or [ins["koder"][0]]
                labels_layer(sc, codes_tab, lab, pj, clip=rect, size=8)
            sc.add(t="rect", x=x, y=yy, w=w, h=h_each, fill=None, stroke="#7D8790", sw=0.7)
            letter = "ABCDEFG"[i]
            sc.add(t="rect", x=x, y=yy, w=ad.text_width_pt(f"{letter}  {ins['namn']}", 9, theme["font_body"], True) * 1.12 + 14,
                   h=16, fill=theme["bg"], stroke="#7D8790", sw=0.7)
            sc.text(x + 6, yy + 11.5, f"{letter}  {ins['namn']}", 9, theme["text"], "bold")
            out.append((letter, bb))
            yy += h_each + gap
        return out

    def mark_insets(proj, insets):
        for letter, bb in insets:
            x0, y0 = proj(bb[0], bb[3])
            x1, y1 = proj(bb[2], bb[1])
            sc.add(t="rect", x=x0, y=y0, w=x1 - x0, h=y1 - y0, fill=None, stroke=theme["text"], sw=0.6)
            sc.text(x0 - 3, y0 + 7, letter, 8, theme["text"], "bold", anchor="end", halo=True)

    # ------------------------------------------------------------ koroplet
    if typ == "koroplet":
        data = series[""]
        fills, attrs, counts, n_miss, n_prot, drawn_vals = fills_for(data)
        aspect = (world[2] - world[0]) / (world[3] - world[1])
        mw = min(map_area[2], map_area[3] * aspect)
        rect = (map_area[0], map_area[1], mw, map_area[3]) if fmt_layout == "staende" else map_area
        proj = Proj(world, rect)
        draw_areas(sc, g, proj, fills, interactive_attrs=attrs, sw=0.25 if niva == "kommun" else 0.6)
        if niva == "kommun":
            draw_outlines(sc, "lan", proj, sw=0.5)
        ref = spec.get("referens") or {}
        ref_text = None
        if ref.get("varde") is not None:
            ref_text = f"{ref.get('etikett', 'Referens')}: {fmt_val(float(ref['varde']), cls['decimals'], unit)}"
        sub = spec.get("legendtext") or f"{unit + ', ' if unit else ''}{cls['method_sv'].split(' – ')[0].lower()}"
        side_y, entries = legend_classes(sc, side[0], side[1] + 10, side[2], spec.get("variabel", "Värde"), sub,
                                         cls["labels"], meta["classes"]["colors"], counts, extra_rows(n_miss, n_prot), ref_text)
        insets = draw_insets(fills, attrs, side, side_y + 18)
        mark_insets(proj, insets)
        if not insets and len(g.features) <= 25 and spec.get("stapeldiagram", True):
            bar_chart(sc, side, side_y + 26, data, g, cls, meta["classes"]["colors"], unit, ref)
        if spec.get("etiketter"):
            labels_layer(sc, codes_tab, spec["etiketter"], proj)
        scale_bar(sc, proj, proj.rect[0] + proj.rect[2] * 0.62 if not ut else proj.rect[0] + 4, proj.rect[1] + proj.rect[3] - 14)
        meta["panels"].append({"namn": "", "counts": counts, "missing": n_miss, "suppressed": n_prot,
                               "values": drawn_vals})
        meta["legend_entries"] = entries
        meta["n_class_rows"] = len(cls["labels"])

    # ------------------------------------------------------------ små multiplar
    elif typ == "smamultiplar":
        keys = list(series)
        n = len(keys)
        cols = n if n <= 4 else math.ceil(n / 2)
        rows_ = math.ceil(n / cols)
        gap = 14
        pw = (map_area[2] - gap * (cols - 1)) / cols
        ph = (map_area[3] - gap * (rows_ - 1)) / rows_
        tot_m, tot_p = 0, 0
        for i, key in enumerate(keys):
            fills, attrs, counts, n_miss, n_prot, drawn_vals = fills_for(series[key])
            tot_m, tot_p = max(tot_m, n_miss), max(tot_p, n_prot)
            cx = map_area[0] + (i % cols) * (pw + gap)
            cy = map_area[1] + (i // cols) * (ph + gap)
            sc.text(cx + pw / 2, cy + 16, str(key), 15, theme["text"], "bold", anchor="middle")
            rps = (spec.get("referens_per_serie") or {}).get(str(key))
            top_off = 26
            if rps is not None:
                sc.text(cx + pw / 2, cy + 31, f"{(spec.get('referens') or {}).get('etikett_kort', 'Riket')} {fmt_val(float(rps), cls['decimals'], unit)}",
                        9.5, theme["muted"], anchor="middle")
                top_off = 40
            proj = Proj(world, (cx, cy + top_off, pw, ph - top_off))
            draw_areas(sc, g, proj, fills, interactive_attrs=attrs, sw=0.15 if niva == "kommun" else 0.5,
                       focusable=(i == n - 1), group=f"panel-{i}")
            if niva == "kommun":
                draw_outlines(sc, "lan", proj, sw=0.4)
            meta["panels"].append({"namn": key, "counts": counts, "missing": n_miss, "suppressed": n_prot,
                                   "values": drawn_vals})
            if i == 0:
                scale_bar(sc, proj, proj.rect[0] + proj.rect[2] * 0.55, proj.rect[1] + proj.rect[3] - 12, 60)
        sub = spec.get("legendtext") or f"{unit + ', ' if unit else ''}samma klassgränser för alla år"
        _, entries = legend_classes(sc, side[0], side[1] + 6, side[2], spec.get("variabel", "Värde"), sub,
                                    cls["labels"], meta["classes"]["colors"], [None] * cls["k"],
                                    extra_rows(tot_m, tot_p, False),
                                    (f"{spec['referens'].get('etikett', 'Referens')}: {fmt_val(float(spec['referens']['varde']), cls['decimals'], unit)}"
                                     if (spec.get("referens") or {}).get("varde") is not None else None))
        meta["legend_entries"] = entries
        meta["n_class_rows"] = len(cls["labels"])

    # ------------------------------------------------------------ symboler
    elif typ == "symboler":
        sym = spec.get("symboler") or {}
        sdata = sym.get("data") or series[""]
        aspect = (world[2] - world[0]) / (world[3] - world[1])
        mw = min(map_area[2], map_area[3] * aspect)
        rect = (map_area[0], map_area[1], mw, map_area[3]) if fmt_layout == "staende" else map_area
        proj = Proj(world, rect)
        draw_areas(sc, g, proj, {}, sw=0.3 if niva == "kommun" else 0.7)
        if niva == "kommun":
            draw_outlines(sc, "lan", proj, color="#FFFFFF", sw=1.1, alpha=1)
        vals = {}
        n_prot = n_miss = 0
        for k in g.by:
            st, x = value_state(sdata.get(k))
            if st == "varde" and x is not None and x > 0:
                vals[k] = x
            elif st == "skyddat":
                n_prot += 1
            else:
                n_miss += 1
        if any(ki.to_number(v) is not None and ki.to_number(v) < 0 for v in sdata.values()):
            warnings.append("Negativa värden kan inte visas som cirkelyta – visa dem som koroplet (divergerande) i stället.")
        vmax = max(vals.values()) if vals else 1
        rmax = float(sym.get("max_radie", 22 if fmt_layout == "staende" else 26))
        col = sym.get("farg", theme["accent2"])
        order = sorted(vals, key=lambda k: -vals[k])
        dec = ki.data_decimals(list(vals.values())) if vals else 0
        dec = min(dec, 1)

        def circles(pj, clip=None):
            for k in order:
                r = codes_tab[k]
                px, py = pj(float(r["x"]), float(r["y"]))
                if clip and not (clip[0] - rmax <= px <= clip[0] + clip[2] + rmax and clip[1] - rmax <= py <= clip[1] + clip[3] + rmax):
                    continue
                rad = rmax * math.sqrt(vals[k] / vmax)
                txt = fmt_val(vals[k], dec, unit)
                sc.add(t="circle", x=px, y=py, r=max(rad, 0.6), fill=col, stroke="#FFFFFF", sw=0.6, alpha=0.78, clip=clip,
                       kod=k if not clip else None, attrs={"data-namn": r["namn"], "data-v": txt, "aria-label": f"{r['namn']}: {txt}"})
        circles(proj)
        if spec.get("etiketter"):
            labels_layer(sc, codes_tab, spec["etiketter"], proj)
        # legend med nästlade cirklar
        t = theme
        yy = sc.para(side[0], side[1] + 10, spec.get("variabel", "Värde"), 11, side[2], t["text"], "bold", lh=1.25)
        yy = sc.para(side[0], yy - 1, spec.get("legendtext") or ("Cirkelns yta är proportionell mot värdet" + (f" ({unit})" if unit else "")), 8.5, side[2], t["muted"])
        mag = 10 ** math.floor(math.log10(vmax))
        top_v = max([m * mag for m in (1, 2, 5, 10) if m * mag <= vmax] or [vmax])
        refs = [top_v, top_v / 4, top_v / 20]
        cx = side[0] + rmax + 2
        base_y = yy + 8 + 2 * rmax
        last_ty = -1e9
        for v in refs:
            rr = rmax * math.sqrt(v / vmax)
            ty = max(base_y - 2 * rr, last_ty + 11)
            last_ty = ty
            sc.add(t="circle", x=cx, y=base_y - rr, r=rr, fill=None, stroke=t["text"], sw=0.6, alpha=1)
            sc.add(t="line", pts=[(cx, base_y - 2 * rr), (cx + rmax + 10, ty)], stroke=t["muted"], sw=0.4)
            sc.add(t="line", pts=[(cx + rmax + 10, ty), (cx + rmax + 16, ty)], stroke=t["muted"], sw=0.4)
            sc.text(cx + rmax + 19, ty + 3, fmt_val(v, 0, unit), 9, t["text"])
        yy = max(base_y, last_ty) + 16
        if n_prot:
            yy = sc.para(side[0], yy, f"{n_prot} områden har skyddade värden (..) och visas utan cirkel.", 8.5, side[2], t["muted"])
        if n_miss:
            yy = sc.para(side[0], yy, f"{n_miss} områden saknar uppgift eller har värdet 0 och visas utan cirkel.", 8.5, side[2], t["muted"])
        insets = draw_insets({}, {}, side, yy + 14, overlay=lambda pj, rc: circles(pj, rc),
                             outline_color="#FFFFFF", outline_sw=1.4)
        mark_insets(proj, insets)
        meta["legend_entries"] = [fmt_val(v, 0, unit) for v in refs]
        meta["symbols"] = {"n": len(vals), "suppressed": n_prot, "missing": n_miss}
        scale_bar(sc, proj, proj.rect[0] + proj.rect[2] * 0.62, proj.rect[1] + proj.rect[3] - 14)
        meta["panels"].append({"namn": "", "values": vals, "missing": n_miss, "suppressed": n_prot})

    # ------------------------------------------------------------ flöden
    elif typ == "flode":
        flows = [dict(f) for f in spec.get("floden", [])]
        bad = [f for f in flows if f["fran"] not in codes_tab or f["till"] not in codes_tab]
        if bad:
            warnings.append(f"{len(bad)} flöden har okända koder och ritas inte.")
        flows = [f for f in flows if f not in bad and ki.to_number(f.get("varde")) is not None and f["fran"] != f["till"]]
        if spec.get("min_varde") is not None:
            flows = [f for f in flows if ki.to_number(f["varde"]) >= float(spec["min_varde"])]
        if spec.get("topp"):
            flows = sorted(flows, key=lambda f: -ki.to_number(f["varde"]))[: int(spec["topp"])]
        aspect = (world[2] - world[0]) / (world[3] - world[1])
        mw = min(map_area[2], map_area[3] * aspect)
        mh = mw / aspect
        rect = (map_area[0], map_area[1], mw, mh) if fmt_layout == "staende" else map_area
        proj = Proj(world, rect)
        clip = proj.rect
        gk = geo("kommun")
        inside = {f["kod"]: ("#D9DEE4", False) for f in gk.features if f["lan"] in (ut or {}).get("lan", [])}
        inside.update({k: ("#D9DEE4", False) for k in (ut or {}).get("kommuner", [])})
        others = {f["kod"]: ("#EEF0F3", False) for f in gk.features if f["kod"] not in inside}
        draw_areas(sc, gk, proj, inside | others if inside else {}, clip=clip, sw=0.5)
        draw_outlines(sc, "lan", proj, clip=clip, color="#FFFFFF", sw=1.6, alpha=1)
        vmax = max((ki.to_number(f["varde"]) for f in flows), default=1)
        wmax = float(spec.get("max_bredd", 9))
        col = (spec.get("farg") or {}).get("bas", theme["accent"])
        nodes = set()
        for f in sorted(flows, key=lambda f: ki.to_number(f["varde"])):
            a, b = codes_tab[f["fran"]], codes_tab[f["till"]]
            x0, y0 = proj(float(a["x"]), float(a["y"]))
            x1, y1 = proj(float(b["x"]), float(b["y"]))
            v = ki.to_number(f["varde"])
            w = max(0.5, wmax * v / vmax)
            dx, dy = x1 - x0, y1 - y0
            L = math.hypot(dx, dy) or 1
            cxp, cyp = (x0 + x1) / 2 - dy / L * L * 0.16, (y0 + y1) / 2 + dx / L * L * 0.16
            # förkorta mot målet så att pilspetsen syns
            sh = min(L * 0.25, 4 + w)
            tx, ty = x1 - cxp, y1 - cyp
            tl = math.hypot(tx, ty) or 1
            ex, ey = x1 - tx / tl * sh, y1 - ty / tl * sh
            txt = fmt_val(v, 0, unit)
            sc.add(t="curve", p0=(x0, y0), c=(cxp, cyp), p1=(ex, ey), stroke=col, sw=w, alpha=0.72, clip=clip,
                   attrs={"data-namn": f"{a['namn']} → {b['namn']}", "data-v": txt,
                          "aria-label": f"{a['namn']} till {b['namn']}: {txt}"}, kod=f"{f['fran']}-{f['till']}")
            ah = 2.5 + w * 0.6
            px, py = -ty / tl, tx / tl
            sc.add(t="polyfill", pts=[(x1, y1), (ex - tx / tl * ah * 0.2 + px * ah * 0.6, ey - ty / tl * ah * 0.2 + py * ah * 0.6),
                                      (ex - tx / tl * ah * 0.2 - px * ah * 0.6, ey - ty / tl * ah * 0.2 - py * ah * 0.6)],
                   fill=col, alpha=0.9, clip=clip)
            nodes |= {f["fran"], f["till"]}
        for k in nodes:
            r = codes_tab[k]
            px, py = proj(float(r["x"]), float(r["y"]))
            sc.add(t="circle", x=px, y=py, r=2.2, fill="#FFFFFF", stroke=theme["text"], sw=0.8, alpha=1, clip=clip)
        lab = spec.get("etiketter") or []
        labels_layer(sc, codes_tab, lab, proj, clip=clip)
        t = theme
        ly = side[1] + 10 if fmt_layout != "staende" else rect[1] + rect[3] + 26
        lx = side[0] if fmt_layout != "staende" else M
        lw = side[2] if fmt_layout != "staende" else 260
        yy = sc.para(lx, ly, spec.get("variabel", "Flöde"), 11, lw, t["text"], "bold", lh=1.25)
        yy = sc.para(lx, yy - 1, spec.get("legendtext") or "Linjens bredd är proportionell mot antalet. Pilen visar riktningen.", 8.5, lw, t["muted"])
        mag = 10 ** math.floor(math.log10(vmax)) if vmax > 0 else 1
        top_v = max([m * mag for m in (1, 2, 5, 10) if m * mag <= vmax] or [vmax])
        yy += 8
        entries = []
        for v in (top_v, top_v / 2, top_v / 10):
            w = max(0.5, wmax * v / vmax)
            sc.add(t="line", pts=[(lx, yy), (lx + 46, yy)], stroke=col, sw=w, alpha=0.72)
            sc.text(lx + 56, yy + 3.5, fmt_val(v, 0, unit), 9.5, t["text"])
            entries.append(fmt_val(v, 0, unit))
            yy += max(16, w + 8)
        if spec.get("topp") or spec.get("min_varde") is not None:
            urval = f"de {len(flows)} största flödena" if spec.get("topp") else f"flöden om minst {fmt_val(float(spec['min_varde']), 0, unit)}"
            yy = sc.para(lx, yy + 4, f"Kartan visar {urval}; mindre flöden finns i tabellen.", 8.5, lw, t["muted"])
        meta["legend_entries"] = entries
        meta["flows"] = {"n": len(flows)}
        scale_bar(sc, proj, rect[0] + rect[2] - 110, rect[1] + rect[3] - 14)
        meta["panels"].append({"namn": "", "values": {}, "missing": 0, "suppressed": 0})
        meta["flow_rows"] = [(codes_tab[f["fran"]]["namn"], codes_tab[f["till"]]["namn"], ki.to_number(f["varde"])) for f in flows]
    else:
        raise SystemExit(f"Okänd kartyp '{typ}'. Välj koroplet, smamultiplar, symboler eller flode.")

    meta["drawn_codes"] = sorted({it["kod"] for it in sc.items if it["t"] == "poly" and it.get("kod")
                                  and it.get("group") in ("omraden", "panel-0")})
    meta["footer"] = flines
    meta["unit"] = unit
    meta["title"] = spec.get("titel", "")
    meta["variabel"] = spec.get("variabel", "")
    if cls:
        meta["decimals"] = cls["decimals"]
    return sc, meta


# ================================================================ SVG

def _num(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _path_d(rings):
    parts = []
    for r in rings:
        if len(r) < 2:
            continue
        parts.append("M" + " ".join(f"{_num(x)} {_num(y)}" for x, y in r) + "Z")
    return "".join(parts)


def to_svg(sc: Scene, meta: dict, interactive=False) -> str:
    t = sc.t
    W, H = sc.W, sc.H
    font = t["font_web"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="{html.escape(font)}" role="{"group" if interactive else "img"}" aria-labelledby="kt kd">',
           f'<title id="kt">{html.escape(meta.get("title", "Karta"))}</title>',
           f'<desc id="kd">{html.escape(alt_text(meta))}</desc>',
           '<metadata id="skillverket-karta">' + html.escape(json.dumps(_meta_public(meta), ensure_ascii=False)) + '</metadata>',
           '<defs><pattern id="skyddat" patternUnits="userSpaceOnUse" width="4" height="4" patternTransform="rotate(45)">'
           '<rect width="4" height="4" fill="#FFFFFF"/><line x1="0" y1="0" x2="0" y2="4" stroke="' + HATCH_COLOR + '" stroke-width="1.1"/></pattern>']
    clips = {}
    for it in sc.items:
        c = it.get("clip")
        if c and c not in clips:
            cid = f"c{len(clips)}"
            clips[c] = cid
            out.append(f'<clipPath id="{cid}"><rect x="{_num(c[0])}" y="{_num(c[1])}" width="{_num(c[2])}" height="{_num(c[3])}"/></clipPath>')
    out.append("</defs>")
    cur_group = None
    for it in sc.items:
        grp = (it.get("group"), it.get("clip"))
        if grp != cur_group:
            if cur_group is not None and cur_group != (None, None):
                out.append("</g>")
            if grp != (None, None):
                ga = f' clip-path="url(#{clips[grp[1]]})"' if grp[1] else ""
                cls = f' class="{grp[0]}"' if grp[0] else ""
                out.append(f"<g{cls}{ga}>")
            cur_group = grp
        k = it["t"]
        if k == "poly":
            fill = "url(#skyddat)" if it.get("hatch") else (it["fill"] or "none")
            a = f' stroke="{it["stroke"]}" stroke-width="{it["sw"]}" stroke-linejoin="round"' if it.get("stroke") else ""
            if it.get("alpha", 1) < 1:
                a += f' stroke-opacity="{it["alpha"]}"'
            extra = ""
            if it.get("kod"):
                extra = f' data-kod="{it["kod"]}"' + "".join(f' {kk}="{html.escape(str(vv))}"' for kk, vv in it["attrs"].items())
                if interactive and it.get("focusable"):
                    extra += ' tabindex="0"'
            out.append(f'<path d="{_path_d(it["rings"])}" fill="{fill}" fill-rule="evenodd"{a}{extra}/>')
        elif k == "rect":
            fill = "url(#skyddat)" if it.get("hatch") else (it.get("fill") or "none")
            st = f' stroke="{it["stroke"]}" stroke-width="{it["sw"]}"' if it.get("stroke") else ""
            out.append(f'<rect x="{_num(it["x"])}" y="{_num(it["y"])}" width="{_num(it["w"])}" height="{_num(it["h"])}" fill="{fill}"{st}/>')
        elif k == "circle":
            fill = it["fill"] or "none"
            op = f' fill-opacity="{it.get("alpha", 1)}"' if it.get("fill") and it.get("alpha", 1) < 1 else ""
            extra = ""
            if it.get("kod"):
                extra = f' data-kod="{it["kod"]}"' + "".join(f' {kk}="{html.escape(str(vv))}"' for kk, vv in it["attrs"].items())
                if interactive:
                    extra += ' tabindex="0"'
            out.append(f'<circle cx="{_num(it["x"])}" cy="{_num(it["y"])}" r="{it["r"]:.2f}" fill="{fill}"{op} stroke="{it["stroke"]}" stroke-width="{it["sw"]}"{extra}/>')
        elif k == "line":
            pts = " ".join(f"{_num(x)},{_num(y)}" for x, y in it["pts"])
            dash = ' stroke-dasharray="2.5 2"' if it.get("dash") else ""
            out.append(f'<polyline points="{pts}" fill="none" stroke="{it["stroke"]}" stroke-width="{it["sw"]}" stroke-opacity="{it.get("alpha", 1)}" stroke-linecap="butt"{dash}/>')
        elif k == "curve":
            (x0, y0), (cx, cy), (x1, y1) = it["p0"], it["c"], it["p1"]
            extra = ""
            if it.get("kod"):
                extra = f' data-kod="{it["kod"]}"' + "".join(f' {kk}="{html.escape(str(vv))}"' for kk, vv in it["attrs"].items())
                if interactive:
                    extra += ' tabindex="0"'
            out.append(f'<path d="M{_num(x0)} {_num(y0)}Q{_num(cx)} {_num(cy)} {_num(x1)} {_num(y1)}" fill="none" stroke="{it["stroke"]}" stroke-width="{it["sw"]:.2f}" stroke-opacity="{it.get("alpha", 1)}" stroke-linecap="round"{extra}/>')
        elif k == "polyfill":
            pts = " ".join(f"{_num(x)},{_num(y)}" for x, y in it["pts"])
            out.append(f'<polygon points="{pts}" fill="{it["fill"]}" fill-opacity="{it.get("alpha", 1)}"/>')
        elif k == "text":
            anchor = {"start": "start", "middle": "middle", "end": "end"}[it["anchor"]]
            st = ' stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round" paint-order="stroke"' if it.get("halo") else ""
            fw = ' font-weight="700"' if it["weight"] == "bold" else ""
            fs = ' font-style="italic"' if it.get("italic") else ""
            out.append(f'<text x="{_num(it["x"])}" y="{_num(it["y"])}" font-size="{it["size"]}" fill="{it["color"]}" text-anchor="{anchor}"{fw}{fs}{st}>{html.escape(it["s"])}</text>')
    if cur_group not in (None, (None, None)):
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)


def _meta_public(meta):
    m = {k: v for k, v in meta.items() if k not in ("panels", "flow_rows")}
    m["panels"] = [{kk: vv for kk, vv in p.items() if kk != "values"} | {"n_values": len(p.get("values", {}))}
                   for p in meta["panels"]]
    m["values"] = {p.get("namn", ""): p.get("values", {}) for p in meta["panels"]}
    return m


def alt_text(meta) -> str:
    typ = {"koroplet": "Koropletkarta", "smamultiplar": "Små multiplar av koropletkartor",
           "symboler": "Karta med proportionella cirklar", "flode": "Flödeskarta"}[meta["typ"]]
    niva = "kommuner" if meta["niva"] == "kommun" else "län"
    s = f"{typ} över Sveriges {niva}: {meta.get('variabel') or meta.get('title', '')}."
    vals = {}
    for p in meta["panels"]:
        vals = p.get("values") or vals
    if vals:
        codes = load_codes()
        hi = max(vals, key=vals.get)
        lo = min(vals, key=vals.get)
        dec = meta.get("decimals", 1)
        s += (f" Högst värde har {codes[hi]['namn']} ({fmt_val(vals[hi], dec, meta.get('unit', ''))}),"
              f" lägst {codes[lo]['namn']} ({fmt_val(vals[lo], dec, meta.get('unit', ''))}).")
    if meta.get("classes"):
        s += " Klasser: " + "; ".join(meta["classes"]["labels"]) + "."
    if meta.get("kalla"):
        s += " " + meta["kalla"]
    return s


# ================================================================ HTML

def to_html(sc: Scene, meta: dict, spec: dict) -> str:
    svg = to_svg(sc, meta, interactive=True)
    t = sc.t
    codes = load_codes()
    unit = meta.get("unit", "")
    dec = meta.get("decimals", 1)
    rows = []
    if meta["typ"] == "flode":
        head = "<tr><th scope='col'>Från</th><th scope='col'>Till</th><th scope='col' class='num'>Värde</th></tr>"
        for a, b, v in sorted(meta.get("flow_rows", []), key=lambda r: -r[2]):
            rows.append(f"<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td class='num'>{fmt_val(v, 0, unit)}</td></tr>")
    else:
        panels = meta["panels"]
        series_names = [p["namn"] for p in panels]
        head = "<tr><th scope='col'>Kod</th><th scope='col'>Namn</th>" + "".join(
            f"<th scope='col' class='num'>{html.escape(n or meta.get('variabel') or 'Värde')}</th>" for n in series_names) + "</tr>"
        src = load_series(spec, Path("."))
        for kod in sorted(geo(meta["niva"]).by):
            cells = []
            for n in series_names:
                st, x = value_state(src.get(n, {}).get(kod) if spec.get("typ") != "symboler" else
                                    ((spec.get("symboler") or {}).get("data") or src.get(n, {})).get(kod))
                cells.append(f"<td class='num'>{fmt_val(x, dec, unit) if st == 'varde' else ('..' if st == 'skyddat' else '–')}</td>")
            rows.append(f"<tr><td>{kod}</td><td>{html.escape(codes[kod]['namn'])}</td>{''.join(cells)}</tr>")
    names = "".join(f"<option value='{html.escape(codes[k]['namn'])}'>" for k in sorted(geo(meta["niva"]).by))
    title = html.escape(meta.get("title", "Karta"))
    return f"""<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root {{ --text:{t['text']}; --muted:{t['muted']}; --accent:{t['accent']}; --bg:{t['bg']}; --panel:{t['panel']}; }}
body {{ margin:0; background:var(--bg); color:var(--text); font-family:{t['font_web']}; }}
main {{ max-width:{sc.W + 40}px; margin:0 auto; padding:16px 20px 40px; }}
.kartram {{ position:relative; }}
.kartram svg {{ width:100%; height:auto; display:block; }}
.kartram svg path[data-kod], .kartram svg circle[data-kod] {{ cursor:pointer; }}
.kartram svg [data-kod]:hover, .kartram svg [data-kod]:focus, .kartram svg [data-kod].vald {{ stroke:#111 !important; stroke-width:1.6px !important; outline:none; }}
.kartram svg.markerar path[data-k] {{ opacity:.25; }}
.kartram svg.markerar path[data-k].klass {{ opacity:1; }}
#tips {{ position:absolute; pointer-events:none; background:#fff; border:1px solid #9aa5b1; border-radius:3px; padding:6px 9px;
  font-size:14px; line-height:1.35; box-shadow:0 2px 6px rgba(0,0,0,.15); display:none; max-width:260px; }}
#tips b {{ display:block; }}
.verktyg {{ display:flex; gap:12px; align-items:center; flex-wrap:wrap; margin:8px 0 4px; font-size:15px; }}
.verktyg input {{ font:inherit; padding:4px 8px; border:1px solid #9aa5b1; border-radius:3px; min-width:220px; }}
details {{ margin-top:18px; font-size:14px; }}
summary {{ cursor:pointer; font-weight:600; padding:6px 0; }}
table {{ border-collapse:collapse; width:100%; max-width:640px; }}
th, td {{ padding:3px 8px; border-bottom:1px solid #e3e6ea; text-align:left; }}
td.num, th.num {{ text-align:right; font-variant-numeric:tabular-nums; }}
.hjalp {{ color:var(--muted); font-size:13px; }}
:focus-visible {{ outline:2px solid var(--accent); outline-offset:2px; }}
</style></head>
<body><main>
<div class="verktyg"><label for="sok">Sök område:</label><input id="sok" list="namn" placeholder="t.ex. Kiruna" autocomplete="off">
<datalist id="namn">{names}</datalist><span class="hjalp">Tabb flyttar mellan områden, Esc stänger. Håll över en klass i teckenförklaringen för att markera den.</span></div>
<div class="kartram">{svg}<div id="tips" role="status" aria-live="polite"></div></div>
<details><summary>Visa data som tabell</summary>
<table><caption class="hjalp">{html.escape(meta.get('variabel') or '')} {('(' + html.escape(unit) + ')') if unit else ''}. ".." = skyddat värde, "–" = uppgift saknas.</caption>
<thead>{head}</thead><tbody>{''.join(rows)}</tbody></table></details>
</main>
<script>
(function(){{
  var ram=document.querySelector('.kartram'), svg=ram.querySelector('svg'), tips=document.getElementById('tips');
  function visa(el){{
    var r=ram.getBoundingClientRect(), b=el.getBoundingClientRect();
    tips.innerHTML='<b></b><span></span>';
    tips.firstChild.textContent=el.getAttribute('data-namn')||'';
    tips.lastChild.textContent=el.getAttribute('data-v')||'';
    tips.style.display='block';
    var x=b.left-r.left+b.width/2+12, y=b.top-r.top+b.height/2-10;
    if(x+tips.offsetWidth>r.width) x=b.left-r.left-tips.offsetWidth-8;
    tips.style.left=Math.max(0,x)+'px'; tips.style.top=Math.max(0,y)+'px';
  }}
  function dolj(){{ tips.style.display='none'; }}
  svg.querySelectorAll('[data-kod]').forEach(function(el){{
    el.addEventListener('mouseenter',function(){{visa(el);}});
    el.addEventListener('mouseleave',dolj);
    el.addEventListener('focus',function(){{visa(el);}});
    el.addEventListener('blur',dolj);
  }});
  document.addEventListener('keydown',function(e){{ if(e.key==='Escape') dolj(); }});
  var sok=document.getElementById('sok');
  sok.addEventListener('change',function(){{
    var v=sok.value.trim().toLowerCase(); var hit=null;
    svg.querySelectorAll('[data-kod].vald').forEach(function(e){{e.classList.remove('vald');}});
    svg.querySelectorAll('[data-kod]').forEach(function(el){{
      if(!hit && (el.getAttribute('data-namn')||'').toLowerCase()===v && el.hasAttribute('tabindex')) hit=el;
    }});
    if(hit){{ hit.classList.add('vald'); hit.focus(); }}
  }});
  var rader=svg.querySelectorAll('rect[data-legend]');
  rader.forEach(function(r){{
    var k=r.getAttribute('data-legend');
    function on(){{ svg.classList.add('markerar'); svg.querySelectorAll('path[data-k="'+k+'"]').forEach(function(p){{p.classList.add('klass');}}); }}
    function off(){{ svg.classList.remove('markerar'); svg.querySelectorAll('path.klass').forEach(function(p){{p.classList.remove('klass');}}); }}
    r.addEventListener('mouseenter',on); r.addEventListener('mouseleave',off);
    r.addEventListener('focus',on); r.addEventListener('blur',off);
  }});
}})();
</script>
</body></html>
"""


def tag_legend_for_html(svg: str, meta: dict) -> str:
    """Lägger data-legend på teckenförklaringens rutor så att klasserna kan markeras."""
    if not meta.get("classes"):
        return svg
    out, i = [], 0
    n = len(meta["classes"]["labels"])
    for line in svg.split("\n"):
        if line.startswith('<rect') and 'width="22"' in line and 'height="13"' in line:
            key = str(i) if i < n else ("s" if 'url(#skyddat)' in line else "m")
            line = line.replace("<rect ", f'<rect data-legend="{key}" tabindex="0" ', 1)
            i += 1
        out.append(line)
    return "\n".join(out)


# ================================================================ matplotlib (PNG/PDF)

def to_matplotlib(sc: Scene, out: Path, dpi=200):
    try:
        import matplotlib  # noqa: PLC0415
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt  # noqa: PLC0415
        from matplotlib.patches import PathPatch, Rectangle, Circle, Polygon  # noqa: PLC0415
        from matplotlib.path import Path as MPath  # noqa: PLC0415
        import matplotlib.patheffects as pe  # noqa: PLC0415
        from matplotlib import font_manager  # noqa: PLC0415
    except ImportError:
        raise SystemExit("PNG och PDF kräver matplotlib. Skriv SVG (--out karta.svg) eller installera matplotlib.")
    t = sc.t
    available = {f.name for f in font_manager.fontManager.ttflist}
    prefs = [t["font_body"], "Segoe UI", "Helvetica Neue", "Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"]
    family = next((f for f in prefs if f in available), "DejaVu Sans")
    plt.rcParams.update({"font.family": family, "hatch.linewidth": 0.6, "hatch.color": HATCH_COLOR,
                         "pdf.fonttype": 42, "svg.fonttype": "none"})
    fig = plt.figure(figsize=(sc.W / 72, sc.H / 72), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, sc.W)
    ax.set_ylim(sc.H, 0)
    ax.axis("off")
    clips = {}

    def clip_of(it):
        c = it.get("clip")
        if not c:
            return None
        if c not in clips:
            clips[c] = Rectangle((c[0], c[1]), c[2], c[3], transform=ax.transData, fill=False, lw=0)
        return clips[c]

    z = 0
    for it in sc.items:
        z += 1
        k = it["t"]
        cp = clip_of(it)
        art = []
        if k == "poly":
            verts, codes = [], []
            for r in it["rings"]:
                if len(r) < 3:
                    continue
                verts += list(r) + [r[0]]
                codes += [MPath.MOVETO] + [MPath.LINETO] * (len(r) - 1) + [MPath.CLOSEPOLY]
            if not verts:
                continue
            path = MPath(verts, codes)
            if it.get("hatch"):
                art.append(PathPatch(path, facecolor="#FFFFFF", edgecolor=HATCH_COLOR, lw=0, hatch="//////", zorder=z))
            if it.get("fill") or it.get("stroke"):
                art.append(PathPatch(path, facecolor=(it["fill"] if it.get("fill") and not it.get("hatch") else "none"),
                                     edgecolor=it.get("stroke") or "none", lw=it.get("sw", 0) if it.get("stroke") else 0,
                                     alpha=None, joinstyle="round", zorder=z))
                if it.get("alpha", 1) < 1 and it.get("fill") is None:
                    art[-1].set_alpha(it["alpha"])
        elif k == "rect":
            if it.get("hatch"):
                art.append(Rectangle((it["x"], it["y"]), it["w"], it["h"], facecolor="#FFFFFF", edgecolor=HATCH_COLOR,
                                     lw=0, hatch="//////", zorder=z))
            art.append(Rectangle((it["x"], it["y"]), it["w"], it["h"],
                                 facecolor=(it["fill"] if it.get("fill") and not it.get("hatch") else "none"),
                                 edgecolor=it.get("stroke") or "none", lw=it.get("sw", 0) if it.get("stroke") else 0, zorder=z))
        elif k == "circle":
            if it.get("fill"):
                art.append(Circle((it["x"], it["y"]), it["r"], facecolor=it["fill"], alpha=it.get("alpha", 1), lw=0, zorder=z))
            art.append(Circle((it["x"], it["y"]), it["r"], facecolor="none", edgecolor=it["stroke"], lw=it["sw"], zorder=z))
        elif k == "line":
            xs, ys = zip(*it["pts"])
            ln, = ax.plot(xs, ys, color=it["stroke"], lw=it["sw"], alpha=it.get("alpha", 1), solid_capstyle="butt", zorder=z,
                          linestyle=(0, (2.5, 2)) if it.get("dash") else "-")
            if cp:
                ln.set_clip_path(cp)
        elif k == "curve":
            path = MPath([it["p0"], it["c"], it["p1"]], [MPath.MOVETO, MPath.CURVE3, MPath.CURVE3])
            art.append(PathPatch(path, facecolor="none", edgecolor=it["stroke"], lw=it["sw"], alpha=it.get("alpha", 1),
                                 capstyle="round", zorder=z))
        elif k == "polyfill":
            art.append(Polygon(it["pts"], closed=True, facecolor=it["fill"], alpha=it.get("alpha", 1), lw=0, zorder=z))
        elif k == "text":
            ha = {"start": "left", "middle": "center", "end": "right"}[it["anchor"]]
            tx = ax.text(it["x"], it["y"], it["s"], fontsize=it["size"], color=it["color"], ha=ha, va="baseline",
                         fontweight="bold" if it["weight"] == "bold" else "normal",
                         fontstyle="italic" if it.get("italic") else "normal", zorder=z)
            if it.get("halo"):
                tx.set_path_effects([pe.withStroke(linewidth=2.6, foreground="#FFFFFF")])
            if cp:
                tx.set_clip_path(cp)
        for a in art:
            ax.add_patch(a)
            if cp:
                a.set_clip_path(cp)
    fig.savefig(out, dpi=dpi, facecolor=t["bg"])
    plt.close(fig)


# ================================================================ CLI

def render(spec: dict, out: Path, base: Path = Path("."), dpi: int = 200) -> dict:
    sc, meta = build(spec, base)
    suf = out.suffix.lower()
    if suf == ".svg":
        out.write_text(to_svg(sc, meta), encoding="utf-8")
    elif suf in (".html", ".htm"):
        page = to_html(sc, meta, spec)
        svg = to_svg(sc, meta, interactive=True)
        page = page.replace(svg, tag_legend_for_html(svg, meta))
        out.write_text(page, encoding="utf-8")
    elif suf in (".png", ".pdf"):
        to_matplotlib(sc, out, dpi)
    else:
        raise SystemExit("Utfilen ska sluta på .svg, .html, .png eller .pdf.")
    return meta


def main(argv=None):
    ap = argparse.ArgumentParser(description="Rita tematiska kartor över Sveriges kommuner och län (SVG, HTML, PNG, PDF) från en JSON-specifikation.")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation (se references/specifikation.md)")
    ap.add_argument("--out", help="Utfil: .svg, .html, .png eller .pdf")
    ap.add_argument("--dpi", type=int, default=200, help="Upplösning för PNG (standard 200)")
    ap.add_argument("--rapport", help="Skriv granskningsrapport (JSON) till denna fil")
    ap.add_argument("--exempel", action="store_true", help="Skriv en exempelspecifikation (fiktiva värden) till stdout")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(EXEMPEL, ensure_ascii=False, indent=2))
        return 0
    if not a.spec or not a.out:
        ap.error("Ange specifikation och --out (eller --exempel).")
    sp = Path(a.spec)
    spec = json.loads(sp.read_text(encoding="utf-8"))
    out = Path(a.out)
    meta = render(spec, out, sp.parent, a.dpi)
    from kartgranskning import check, format_findings  # noqa: PLC0415
    findings = check(meta, spec)
    print(f"Skrev {out} ({meta['typ']}, {'kommuner' if meta['niva'] == 'kommun' else 'län'}).")
    if meta.get("classes"):
        for p in meta["panels"]:
            label = f"{p['namn']}: " if p["namn"] else ""
            print(f"  {label}klasser {', '.join(f'{l} ({c})' for l, c in zip(meta['classes']['labels'], p['counts']))}"
                  f"; skyddade {p['suppressed']}, saknas {p['missing']}")
    for w in meta["warnings"]:
        print(f"VARNING: {w}")
    print(format_findings(findings))
    if a.rapport:
        Path(a.rapport).write_text(json.dumps({"granskning": findings, "meta": _meta_public(meta)}, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

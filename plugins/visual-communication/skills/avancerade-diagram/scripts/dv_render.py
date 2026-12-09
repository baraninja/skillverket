# SPDX-License-Identifier: Apache-2.0
"""Diagramtyper för avancerade diagram. Varje renderare tar en validerad specifikation och returnerar
en Result med scen, datatabell, alt-text och varningar. Baksidorna (SVG, HTML, matplotlib) ritar scenen.

Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import datetime as _dt
from dataclasses import dataclass, field

from dv_core import (Fmt, Lin, Scene, SpecFel, beeswarm, seq_colors, chart_theme, cvd_warnings, diverging, mix, nice_domain,
                     nice_ticks, num, pct, readable_text, sankey_layout, sequential, series_colors, spread_labels,
                     squarify, tw, wrap_px)

M = 32            # yttermarginal i px
TITLE = 23
SUB = 14.5
SMALL = 11.5
LABEL = 12.5


@dataclass
class Result:
    scene: Scene
    table: dict
    alt: str
    warnings: list = field(default_factory=list)
    frames: list = field(default_factory=list)   # [(etikett, Scene)] för animering
    notes: list = field(default_factory=list)


# ------------------------------------------------------------------ ram: rubrik, underrubrik, källa

def _frame(sc: Scene, spec: dict, t: dict, extra_notes=None, legend=None) -> tuple[float, float]:
    """Ritar rubrik, underrubrik, förklaring och fotrad. Returnerar (topp, botten) för diagramytan."""
    W, H = sc.w, sc.h
    y = M + 6
    for i, line in enumerate(wrap_px(spec.get("titel", ""), W - 2 * M, TITLE, t, True)):
        y += TITLE * (1.0 if i == 0 else 1.18)
        sc.text(M, y, line, TITLE, t["text"], "bold", role="heading")
    if spec.get("underrubrik"):
        y += 8
        for line in wrap_px(spec["underrubrik"], W - 2 * M, SUB, t):
            y += SUB * 1.35
            sc.text(M, y, line, SUB, t["muted"])
    if legend:
        y += 26
        x = M
        for item in legend:
            name, color, kind = item[0], item[1], (item[2] if len(item) > 2 else "rect")
            if kind == "line":
                sc.line(x, y - 4, x + 18, y - 4, color, 2.5, meta={"series": name})
                x += 24
            elif kind == "dash":
                sc.line(x, y - 4, x + 18, y - 4, color, 2.2, dash="5 3", meta={"series": name})
                x += 24
            elif kind == "outline":
                sc.rect(x, y - 10, 13, 12, "none", color, 1.8, meta={"series": name})
                x += 19
            elif kind == "band":
                sc.rect(x, y - 10, 18, 12, color, opacity=0.35, meta={"series": name})
                x += 24
            else:
                sc.rect(x, y - 10, 12, 12, color, rx=2, meta={"series": name})
                x += 18
            sc.text(x, y, name, LABEL, t["text"], meta={"series": name, "legend": "1"})
            x += tw(name, LABEL, t) + 22
    top = y + 22
    notes = [n for n in ([spec.get("fotnot")] if isinstance(spec.get("fotnot"), str) else (spec.get("fotnot") or []))]
    notes += extra_notes or []
    lines = []
    for n in notes:
        lines += wrap_px(n, W - 2 * M, SMALL, t)
    src = spec.get("kalla") or "Källa: uppgift saknas"
    src_lines = wrap_px(src, W - 2 * M, SMALL, t, True)
    yb = H - M + 8
    for line in reversed(src_lines):
        sc.text(M, yb, line, SMALL, t["muted"], "bold")
        yb -= SMALL * 1.4
    for line in reversed(lines):
        sc.text(M, yb, line, SMALL, t["muted"])
        yb -= SMALL * 1.4
    return top, yb - 14


def _x_positions(xs: list, x0: float, x1: float):
    """Numerisk skala om alla x är tal (t.ex. år), annars jämna steg."""
    nums = [num(v) for v in xs]
    if all(v is not None for v in nums) and len(xs) > 1:
        sx = Lin(min(nums), max(nums), x0, x1)
        return [sx(v) for v in nums], sx
    step = (x1 - x0) / max(len(xs) - 1, 1)
    return [x0 + i * step for i in range(len(xs))], None


def _xlabel_every(xs, xpos, t, size=LABEL):
    if len(xs) < 2:
        return 1
    widest = max(tw(str(v), size, t) for v in xs) + 14
    spacing = (xpos[-1] - xpos[0]) / (len(xs) - 1)
    k = 1
    while spacing * k < widest:
        k += 1
    for nice in (1, 2, 5, 10, 20, 25, 50):
        if nice >= k:
            return nice
    return k


def _y_grid(sc, t, x0, x1, sy, ticks, fmt: Fmt, title=None, top=None):
    step = ticks[1] - ticks[0] if len(ticks) > 1 else 1
    for v in ticks:
        y = sy(v)
        sc.line(x0, y, x1, y, t["axis"] if v == 0 else t["grid"], 1.2 if v == 0 else 1)
        sc.text(x0 - 8, y + 4, fmt.axis(v, step), LABEL - 0.5, t["muted"], anchor="end")
    if title:
        sc.text(x0 - 8, (top if top is not None else sy(ticks[-1])) - 12, title, SMALL, t["muted"], anchor="start")


def _ylabel_width(ticks, fmt, t):
    step = ticks[1] - ticks[0] if len(ticks) > 1 else 1
    return max(tw(fmt.axis(v, step), LABEL, t) for v in ticks) + 14


def _segments(xpos, vals):
    seg, cur = [], []
    for x, v in zip(xpos, vals):
        if v is None:
            if cur:
                seg.append(cur)
            cur = []
        else:
            cur.append((x, v))
    if cur:
        seg.append(cur)
    return seg


# ------------------------------------------------------------------ linje, scenarier, solfjäder

def _line_core(sc, spec, t, x_vals, series, fmt: Fmt, bands=(), periods=(), annotations=(), divider=None,
               legend=None, zero=None, extra_notes=None):
    """Gemensam ritning för linjediagram. series: dict(name, vals, color, sw, dash, label, z, hi)."""
    W = sc.w
    notes = list(extra_notes or [])
    allv = [v for s in series for v in s["vals"] if v is not None]
    for b in bands:
        allv += [v for v in b["lo"] + b["hi"] if v is not None]
    if not allv:
        raise SpecFel("Diagrammet saknar värden.")
    lo, hi = min(allv), max(allv)
    yspec = spec.get("data", {})
    if zero is None:
        zero = yspec.get("y_noll", lo >= 0 and lo < 0.35 * hi)
    if yspec.get("y_min") is not None:
        lo = min(lo, float(yspec["y_min"]))
    d0, d1, ticks = nice_domain(lo, hi, 5, zero=zero)
    if not zero and d0 > 0:
        notes.append(f"Observera: den lodräta axeln börjar vid {fmt(d0)}, inte vid noll.")
    top, bottom = _frame(sc, spec, t, notes, legend)
    label_w = max((tw(s.get("label", ""), LABEL, t, s.get("hi")) for s in series if s.get("label")), default=0)
    label_w += sum(1 for _ in [0]) * 0
    band_label_w = max((tw(b.get("label", ""), SMALL, t) for b in bands if b.get("label")), default=0)
    x0 = M + _ylabel_width(ticks, fmt, t)
    x1 = W - M - max(label_w, band_label_w) - (14 if (label_w or band_label_w) else 0)
    y0, y1 = top + 14, bottom - 26
    sy = Lin(d0, d1, y1, y0)
    xpos, sx = _x_positions(x_vals, x0, x1)
    xmap = {str(v): p for v, p in zip(x_vals, xpos)}
    # perioder (skuggade intervall)
    for p in periods:
        a, b = xmap.get(str(p.get("fran"))), xmap.get(str(p.get("till")))
        if a is None or b is None:
            continue
        sc.rect(a, y0, max(b - a, 2), y1 - y0, t["context_light"], opacity=0.55, meta={"tip": p.get("text", "")})
        sc.text(a + 4, y0 + 13, p.get("text", ""), SMALL, t["muted"], italic=True)
    _y_grid(sc, t, x0, x1, sy, ticks, fmt, yspec.get("y_titel"), y0)
    every = _xlabel_every(x_vals, xpos, t)
    for i, (v, x) in enumerate(zip(x_vals, xpos)):
        if i % every == 0 or i == len(x_vals) - 1 and every == 1:
            sc.text(x, y1 + 20, str(v), LABEL - 0.5, t["muted"], anchor="middle")
            sc.line(x, y1, x, y1 + 5, t["axis"], 1)
    if divider is not None and str(divider["x"]) in xmap:
        dx = xmap[str(divider["x"])]
        sc.line(dx, y0 - 4, dx, y1, t["axis"], 1, dash="3 3")
        sc.text(dx - 6, y0 + 2, divider.get("left", "Utfall"), SMALL, t["muted"], anchor="end", weight="bold")
        sc.text(dx + 6, y0 + 2, divider.get("right", "Framskrivning"), SMALL, t["muted"], weight="bold")
    # band
    for b in bands:
        pts_hi = [(x, sy(v)) for x, v in zip(xpos, b["hi"]) if v is not None]
        pts_lo = [(x, sy(v)) for x, v in zip(xpos, b["lo"]) if v is not None]
        if len(pts_hi) < 2:
            continue
        tip = b.get("tip") or b.get("label", "Osäkerhetsintervall")
        sc.poly(pts_hi + list(reversed(pts_lo)), fill=b["color"], closed=True, opacity=b.get("op", 0.25),
                meta={"series": b.get("series"), "tip": tip})
    # linjer
    ends = []
    for s in sorted(series, key=lambda s: s.get("z", 0)):
        for seg in _segments(xpos, s["vals"]):
            pts = [(x, sy(v)) for x, v in seg]
            if len(pts) == 1:
                sc.circle(pts[0][0], pts[0][1], 3, s["color"], meta={"series": s["name"]})
            else:
                sc.poly(pts, stroke=s["color"], sw=s.get("sw", 2), dash=s.get("dash"), meta={"series": s["name"]})
        # punkter med tooltips; synliga markörer bara för markerade serier med få punkter
        visible = s.get("hi") and len(x_vals) <= 24
        for xv, x, v in zip(x_vals, xpos, s["vals"]):
            if v is None:
                continue
            tip = f"{s['name']}, {xv}: {fmt(v)}"
            sc.circle(x, sy(v), 3.2 if visible else 4, s["color"], opacity=1 if visible else 0.0,
                      meta={"series": s["name"], "tip": tip, "key": f"{s['name']}|{xv}"})
        last = next(((x, v) for x, v in reversed(list(zip(xpos, s["vals"]))) if v is not None), None)
        if last and s.get("label"):
            ends.append(("s", s, last[0], sy(last[1])))
    for b in bands:
        if b.get("label"):
            last = next(((x, l, h) for x, l, h in reversed(list(zip(xpos, b["lo"], b["hi"]))) if l is not None), None)
            if last:
                ends.append(("b", b, last[0], sy(last[2])))
    ys = spread_labels([e[3] for e in ends], LABEL + 3, y0, y1)
    for (kind, s, x, y), ly in zip(ends, ys):
        if kind == "b":
            sc.text(x1 + 10, ly + 4, s["label"], SMALL, t["muted"], meta={"series": s.get("series")})
            continue
        sc.circle(x, y, 3.6, s["color"], stroke=t["bg"], sw=1.2, meta={"series": s["name"]})
        sc.text(x1 + 10, ly + 4, s["label"], LABEL, s["color"] if s.get("hi") else t["muted"],
                "bold" if s.get("hi") else "normal", meta={"series": s["name"]})
    # annoteringar
    for a in annotations:
        s = next((s for s in series if s["name"] == a.get("serie")), series[0])
        x = xmap.get(str(a.get("x")))
        if x is None:
            continue
        v = s["vals"][[str(v) for v in x_vals].index(str(a.get("x")))]
        if v is None:
            continue
        y = sy(v)
        above = a.get("placering", "ovan") != "under"
        ty = y - 46 if above else y + 52
        ty = max(y0 + 14, min(y1 - 8, ty))
        lines = wrap_px(a.get("text", ""), 190, SMALL + 0.5, t)
        anchor = "end" if x > (x0 + x1) / 2 else "start"
        tx = x - 4 if anchor == "end" else x + 4
        sc.line(x, y + (-6 if above else 6), x, ty + (6 if above else -14), t["text"], 1)
        sc.circle(x, y, 4.5, "none", stroke=t["text"], sw=1.5)
        for i, line in enumerate(lines):
            yy = ty - (len(lines) - 1 - i) * 15 if above else ty + i * 15
            sc.text(tx, yy, line, SMALL + 0.5, t["text"], "bold" if i == 0 else "normal", anchor=anchor, halo=True)
    return xpos, sy


def render_linje(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    xs = d["x"]
    raw = d["serier"]
    any_hi = any(s.get("markera") for s in raw)
    cols = series_colors(t, max(1, sum(1 for s in raw if s.get("markera")) if any_hi else len(raw)))
    series, bands, warnings, ci = [], [], [], 0
    for s in raw:
        vals = [num(v) for v in s["varden"]]
        if len(vals) != len(xs):
            raise SpecFel(f"Serien '{s['namn']}' har {len(vals)} värden men x har {len(xs)}.")
        hi = s.get("markera", not any_hi)
        color = cols[ci] if hi else t["context"]
        if hi:
            ci += 1
        last = next((v for v in reversed(vals) if v is not None), None)
        item = {"name": s["namn"], "vals": vals, "color": color, "sw": 2.8 if hi else 1.6, "hi": hi,
                "z": 2 if hi else 1, "label": f"{s['namn']} {fmt(last)}" if last is not None else s["namn"]}
        pf = s.get("prognos_fran")
        if pf is not None and str(pf) in [str(x) for x in xs]:
            k = [str(x) for x in xs].index(str(pf))
            item["vals"] = vals[:k + 1] + [None] * (len(vals) - k - 1)
            series.append(dict(item, label=None))
            item = dict(item, vals=[None] * k + vals[k:], dash="6 4", name=s["namn"])
            if not (s.get("lo") and s.get("hi")):
                warnings.append(f"Serien '{s['namn']}' har prognosvärden men inget osäkerhetsintervall. Ange lo/hi eller skriv i fotnoten att osäkerheten inte är kvantifierad.")
        series.append(item)
        if s.get("lo") and s.get("hi"):
            lo, hi_ = [num(v) for v in s["lo"]], [num(v) for v in s["hi"]]
            for a, v, b in zip(lo, vals, hi_):
                if None not in (a, v, b) and not (a <= v <= b):
                    warnings.append(f"Serien '{s['namn']}': värdet {fmt(v)} ligger utanför sitt intervall [{fmt(a)}, {fmt(b)}].")
                    break
            bands.append({"lo": lo, "hi": hi_, "color": color, "op": 0.22, "series": s["namn"],
                          "tip": s.get("intervall_namn", "Osäkerhetsintervall") + f" – {s['namn']}"})
    _line_core(sc := Scene(spec["_w"], spec["_h"], t), spec, t, xs, series, fmt, bands, d.get("perioder", []),
               d.get("annoteringar", []))
    table = {"kolumner": [d.get("x_titel", "Period")] + [s["namn"] for s in raw],
             "rader": [[x] + [num(s["varden"][i]) for s in raw] for i, x in enumerate(xs)]}
    alt = _alt_lines(spec, xs, raw, fmt)
    return Result(sc, table, alt, warnings)


def _alt_lines(spec, xs, raw, fmt):
    parts = [f"Linjediagram: {spec.get('titel', '')}."]
    for s in raw[:4]:
        vals = [(x, num(v)) for x, v in zip(xs, s["varden"]) if num(v) is not None]
        if len(vals) >= 2:
            (xa, a), (xb, b) = vals[0], vals[-1]
            mx = max(vals, key=lambda p: p[1])
            trend = "ökade" if b > a else ("minskade" if b < a else "var oförändrad")
            parts.append(f"{s['namn']} {trend} från {fmt(a)} ({xa}) till {fmt(b)} ({xb}); högst {fmt(mx[1])} ({mx[0]}).")
    if len(raw) > 4:
        parts.append(f"Ytterligare {len(raw) - 4} serier finns i datatabellen.")
    return " ".join(parts) + " " + (spec.get("kalla") or "")


def render_scenarier(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    xs = d["x"]
    hist = d.get("historik")
    sc_list = d["scenarier"]
    base = next((s for s in sc_list if s.get("bas")), sc_list[0])
    cols = series_colors(t, len(sc_list))
    series, legend = [], []
    if hist:
        hv = [num(v) for v in hist["varden"]]
        series.append({"name": hist.get("namn", "Utfall"), "vals": hv, "color": t["text"], "sw": 2.6, "hi": True, "z": 3,
                       "label": None})
        last_h = max(i for i, v in enumerate(hv) if v is not None)
    else:
        last_h = None
    bvals = [num(v) for v in base["varden"]]
    blast = next(v for v in reversed(bvals) if v is not None)
    for s, c in zip(sc_list, cols):
        vals = [num(v) for v in s["varden"]]
        if last_h is not None and vals[last_h] is None:
            vals[last_h] = series[0]["vals"][last_h]  # knyt ihop med utfallet
        last = next(v for v in reversed(vals) if v is not None)
        diff = "" if s is base else f" ({fmt(last - blast, signed=True)})"
        series.append({"name": s["namn"], "vals": vals, "color": c, "sw": 2.6 if s is base else 2.0,
                       "dash": None if s is base else "6 3", "hi": True, "z": 2,
                       "label": f"{s['namn']} {fmt(last)}{diff}"})
    divider = {"x": xs[last_h], "left": d.get("utfall_etikett", "Utfall"), "right": d.get("prognos_etikett", "Scenarier")} if last_h is not None else None
    notes = [f"Skillnad mot {base['namn'].lower()} inom parentes."] if len(sc_list) > 1 else []
    sc = Scene(spec["_w"], spec["_h"], t)
    _line_core(sc, spec, t, xs, series, fmt, divider=divider, annotations=d.get("annoteringar", []), extra_notes=notes)
    table = {"kolumner": ["Period"] + ([hist.get("namn", "Utfall")] if hist else []) + [s["namn"] for s in sc_list],
             "rader": [[x] + ([num(hist["varden"][i])] if hist else []) + [num(s["varden"][i]) for s in sc_list]
                       for i, x in enumerate(xs)]}
    ends = "; ".join(f"{s['namn']} {fmt(next(num(v) for v in reversed(s['varden']) if num(v) is not None))}" for s in sc_list)
    alt = f"Scenariodiagram: {spec.get('titel', '')}. Vid {xs[-1]}: {ends}. {spec.get('kalla', '')}"
    w = [] if d.get("antaganden") else ["Scenarierna saknar beskrivna antaganden (data.antaganden). Redovisa vad som skiljer dem åt."]
    return Result(sc, table, alt, w)


def render_solfjader(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    xs = d["x"]
    hist = [num(v) for v in d.get("historik", [None] * len(xs))]
    cent = [num(v) for v in d.get("prognos", [None] * len(xs))]
    raw_bands = d.get("band", [])
    warnings = []
    if not raw_bands:
        warnings.append("Solfjäderdiagrammet saknar osäkerhetsband. Ange band eller använd ett linjediagram med fotnot om att osäkerheten inte är kvantifierad.")
    btype = d.get("bandtyp", "sannolikhet")
    n = len(raw_bands)
    bands = []
    for i, b in enumerate(raw_bands):  # yttersta först
        lo, hi = [num(v) for v in b["lo"]], [num(v) for v in b["hi"]]
        for a, c, z in zip(lo, cent, hi):
            if None not in (a, c, z) and not (a <= c + 1e-9 and c <= z + 1e-9):
                warnings.append(f"Bandet '{b['namn']}' omsluter inte den centrala banan överallt – kontrollera data.")
                break
        bands.append({"lo": lo, "hi": hi, "color": t["accent"], "op": 0.16 + 0.16 * i, "series": b["namn"],
                      "label": b.get("etikett_hoger", b["namn"]) if d.get("bandetiketter", True) else None,
                      "tip": b.get("beskrivning", b["namn"])})
    last_h = max((i for i, v in enumerate(hist) if v is not None), default=None)
    if last_h is not None and cent[last_h] is None:
        cent[last_h] = hist[last_h]
        for b in bands:
            b["lo"][last_h] = b["lo"][last_h] if b["lo"][last_h] is not None else hist[last_h]
            b["hi"][last_h] = b["hi"][last_h] if b["hi"][last_h] is not None else hist[last_h]
    series = [{"name": d.get("historik_namn", "Utfall"), "vals": hist, "color": t["text"], "sw": 2.6, "hi": True, "z": 3,
               "label": None}]
    lastc = next((v for v in reversed(cent) if v is not None), None)
    if d.get("visa_central", True):
        series.append({"name": d.get("prognos_namn", "Huvudalternativ"), "vals": cent, "color": t["accent"], "sw": 2.4,
                       "dash": "6 4", "hi": True, "z": 2,
                       "label": f"{d.get('prognos_namn', 'Huvudalternativ')} {fmt(lastc)}"})
    for j, c in enumerate(d.get("jamforelse", [])):
        vals = [num(v) for v in c["varden"]]
        lastv = next((v for v in reversed(vals) if v is not None), None)
        series.append({"name": c["namn"], "vals": vals, "color": t["palette"][3 % len(t["palette"])], "sw": 2.0,
                       "dash": "2 3", "hi": True, "z": 2, "label": f"{c['namn']} {fmt(lastv)}"})
    legend = [(d.get("historik_namn", "Utfall"), t["text"], "line"), (d.get("prognos_namn", "Huvudalternativ"), t["accent"], "dash")]
    legend += [(b["series"], t["accent"], "band") for b in bands[:1]]
    notes = []
    fot = str(spec.get("fotnot", ""))
    if btype == "scenario" and "scenari" not in fot:
        notes.append("Bandet visar spannet mellan alternativa antaganden (scenarier), inte ett sannolikhetsintervall.")
    elif btype == "illustrativ":
        notes.append("Bandet är illustrativt och bygger inte på en beräknad sannolikhet.")
        warnings.append("Bandtypen är 'illustrativ' – säg det i rubrik eller text så att ingen läser det som ett beräknat intervall.")
    sc = Scene(spec["_w"], spec["_h"], t)
    _line_core(sc, spec, t, xs, series, fmt, bands=bands,
               divider={"x": xs[last_h], "left": "Utfall", "right": d.get("prognos_etikett", "Framskrivning")} if last_h is not None else None,
               annotations=d.get("annoteringar", []), legend=None, extra_notes=notes)
    cols = ["Period", d.get("historik_namn", "Utfall"), d.get("prognos_namn", "Huvudalternativ")]
    for b in raw_bands:
        cols += [f"{b['namn']} – lägre", f"{b['namn']} – högre"]
    rows = []
    for i, x in enumerate(xs):
        r = [x, hist[i], cent[i] if (last_h is None or i > last_h) else None]
        for b in raw_bands:
            r += [num(b["lo"][i]), num(b["hi"][i])]
        rows.append(r)
    for c in d.get("jamforelse", []):
        cols.append(c["namn"])
        for i, r in enumerate(rows):
            r.append(num(c["varden"][i]))
    ob = raw_bands[0] if raw_bands else None
    span = ""
    if ob:
        lo_end = next((num(v) for v in reversed(ob["lo"]) if num(v) is not None), None)
        hi_end = next((num(v) for v in reversed(ob["hi"]) if num(v) is not None), None)
        span = f" Spannet ({ob['namn'].lower()}) är {fmt(lo_end)}–{fmt(hi_end)} år {xs[-1]}."
    alt = (f"Solfjäderdiagram: {spec.get('titel', '')}. Utfall till {xs[last_h] if last_h is not None else '–'} "
           f"({fmt(hist[last_h]) if last_h is not None else '..'}), därefter framskrivning till {fmt(lastc)} år {xs[-1]}.{span} "
           f"{spec.get('kalla', '')}")
    return Result(sc, {"kolumner": cols, "rader": rows}, alt, warnings)


# ------------------------------------------------------------------ intervall (prickdiagram med felstaplar)

def render_intervall(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    cats = list(d["kategorier"])
    sers = d["serier"]
    warnings = []
    if not any(s.get("lo") for s in sers):
        warnings.append("Inga intervall (lo/hi) angivna – diagrammet visar punktskattningar utan osäkerhet. Ange intervall om de finns.")
    order = list(range(len(cats)))
    if d.get("sortera", True):
        key = [num(v) for v in sers[0]["varden"]]
        order.sort(key=lambda i: (key[i] is None, -(key[i] or 0)))
    markera = set(d.get("markera", []))
    allv = []
    for s in sers:
        for k in ("varden", "lo", "hi"):
            allv += [num(v) for v in s.get(k, []) if num(v) is not None]
    ref = d.get("referens")
    if ref:
        allv.append(num(ref["varde"]))
    zero = d.get("x_noll", False)
    d0, d1, ticks = nice_domain(min(allv), max(allv), 6, zero=zero)
    legend = [(s["namn"], c, "rect") for s, c in zip(sers, series_colors(t, len(sers)))] if len(sers) > 1 else None
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t, legend=legend)
    lab_w = max(tw(c, LABEL, t, True) for c in cats) + 16
    x0, x1 = M + lab_w, sc.w - M - 70
    y0, y1 = top + 26, bottom - 26
    sx = Lin(d0, d1, x0, x1)
    rowh = (y1 - y0) / len(cats)
    step = ticks[1] - ticks[0]
    for v in ticks:
        sc.line(sx(v), y0 - 6, sx(v), y1, t["grid"], 1)
        sc.text(sx(v), y1 + 18, fmt.axis(v, step), LABEL - 0.5, t["muted"], anchor="middle")
    if d.get("x_titel"):
        sc.text(x1, y1 + 36, d["x_titel"], SMALL, t["muted"], anchor="end")
    if ref:
        rx = sx(num(ref["varde"]))
        sc.line(rx, y0 - 10, rx, y1, t["text"], 1.2, dash="4 3", meta={"tip": f"{ref['namn']}: {fmt(num(ref['varde']))}"})
        sc.text(rx, y0 - 14, f"{ref['namn']} {fmt(num(ref['varde']))}", SMALL, t["text"], "bold", anchor="middle")
    cols = series_colors(t, len(sers))
    for r, i in enumerate(order):
        cy = y0 + rowh * (r + 0.5)
        hi_row = cats[i] in markera
        if r % 2 == 0:
            sc.rect(M, cy - rowh / 2, sc.w - 2 * M, rowh, t["panel"], opacity=0.55)
        sc.text(x0 - 12, cy + 4.5, cats[i], LABEL, t["text"], "bold" if hi_row else "normal", anchor="end")
        nser = len(sers)
        for j, (s, c) in enumerate(zip(sers, cols)):
            off = (j - (nser - 1) / 2) * min(10, rowh / (nser + 1))
            v = num(s["varden"][i])
            if v is None:
                sc.text(x0 + 4, cy + off + 4, "uppgift saknas", SMALL, t["muted"], italic=True)
                continue
            color = c if (not markera or hi_row or nser > 1) else t["context"]
            lo = num(s["lo"][i]) if s.get("lo") else None
            hi = num(s["hi"][i]) if s.get("hi") else None
            tip = f"{cats[i]} – {s['namn']}: {fmt(v)}" + (f" ({s.get('intervall_namn', '95 % KI')} {fmt(lo)}–{fmt(hi)})" if lo is not None else "")
            if lo is not None and hi is not None:
                if not (lo <= v <= hi):
                    warnings.append(f"{cats[i]}: värdet ligger utanför intervallet.")
                sc.line(sx(lo), cy + off, sx(hi), cy + off, color, 2.4, opacity=0.9, meta={"series": s["namn"]})
                for e in (lo, hi):
                    sc.line(sx(e), cy + off - 4.5, sx(e), cy + off + 4.5, color, 2, meta={"series": s["namn"]})
            sc.circle(sx(v), cy + off, 5.6, color, stroke=t["bg"], sw=1.4, meta={"series": s["namn"], "tip": tip, "key": f"{cats[i]}|{s['namn']}"})
            if nser == 1:
                xe = sx(hi) if hi is not None else sx(v)
                sc.text(xe + 9, cy + 4.5, fmt(v), LABEL, t["text"] if hi_row or not markera else t["muted"], "bold" if hi_row else "normal", halo=True)
    table = {"kolumner": ["Kategori"] + sum(([s["namn"]] + (["lägre", "högre"] if s.get("lo") else []) for s in sers), []),
             "rader": [[cats[i]] + sum(([num(s["varden"][i])] + ([num(s["lo"][i]), num(s["hi"][i])] if s.get("lo") else []) for s in sers), []) for i in order]}
    s0 = sers[0]
    vals = [(cats[i], num(s0["varden"][i])) for i in order if num(s0["varden"][i]) is not None]
    alt = (f"Prickdiagram med {'osäkerhetsintervall' if s0.get('lo') else 'värden'}: {spec.get('titel', '')}. "
           f"Högst {vals[0][0]} ({fmt(vals[0][1])}), lägst {vals[-1][0]} ({fmt(vals[-1][1])})"
           + (f"; {ref['namn']} {fmt(num(ref['varde']))}." if ref else ".") + f" {spec.get('kalla', '')}")
    return Result(sc, table, alt, warnings)


# ------------------------------------------------------------------ slope

def render_slope(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    p0, p1 = d["perioder"]
    rows = d["rader"]
    markera = {r["namn"] for r in rows if r.get("markera")}
    vals = [num(r["fran"]) for r in rows] + [num(r["till"]) for r in rows]
    vals = [v for v in vals if v is not None]
    d0, d1, _ = nice_domain(min(vals), max(vals), 5, zero=d.get("y_noll", False))
    sc = Scene(spec["_w"], spec["_h"], t)
    dirs = {(num(r["till"]) > num(r["fran"])) for r in rows if None not in (num(r["fran"]), num(r["till"])) and num(r["till"]) != num(r["fran"])}
    legend = None if markera else [x for x, keep in ((("Ökning", t["pos"], "line"), True in dirs), (("Minskning", t["neg"], "line"), False in dirs)) if keep]
    top, bottom = _frame(sc, spec, t, legend=legend or None)
    lw = max(tw(f"{r['namn']}  {fmt(num(r['fran']))}", LABEL, t, True) for r in rows) + 14
    rw = max(tw(f"{fmt(num(r['till']))}  {r['namn']}", LABEL, t, True) for r in rows) + 14
    x0, x1 = M + lw, sc.w - M - rw
    if x1 - x0 > 520:
        pad = (x1 - x0 - 520) / 2
        x0, x1 = x0 + pad, x1 - pad
    y0, y1 = top + 30, bottom - 8
    sy = Lin(d0, d1, y1, y0)
    sc.text(x0, y0 - 16, str(p0), LABEL + 1, t["text"], "bold", anchor="middle")
    sc.text(x1, y0 - 16, str(p1), LABEL + 1, t["text"], "bold", anchor="middle")
    sc.line(x0, y0 - 4, x0, y1, t["axis"], 1)
    sc.line(x1, y0 - 4, x1, y1, t["axis"], 1)
    valid = [r for r in rows if num(r["fran"]) is not None and num(r["till"]) is not None]
    ly0 = spread_labels([sy(num(r["fran"])) for r in valid], LABEL + 3, y0, y1 + 40)
    ly1 = spread_labels([sy(num(r["till"])) for r in valid], LABEL + 3, y0, y1 + 40)
    order = sorted(range(len(valid)), key=lambda i: valid[i]["namn"] in markera)
    for i in order:
        r = valid[i]
        a, b = num(r["fran"]), num(r["till"])
        hi = (r["namn"] in markera) or not markera
        col = (t["pos"] if b > a else t["neg"] if b < a else t["muted"]) if hi else t["context"]
        txt = t["text"] if hi else t["muted"]
        tip = f"{r['namn']}: {fmt(a)} ({p0}) → {fmt(b)} ({p1}), {fmt(b - a, signed=True)}"
        sc.line(x0, sy(a), x1, sy(b), col, 2.6 if hi else 1.4, meta={"series": r["namn"], "tip": tip, "key": r["namn"]}, cap="round")
        sc.circle(x0, sy(a), 4.2 if hi else 3, col, meta={"series": r["namn"]})
        sc.circle(x1, sy(b), 4.2 if hi else 3, col, meta={"series": r["namn"]})
        w = "bold" if r["namn"] in markera else "normal"
        sc.text(x0 - 10, ly0[i] + 4, f"{r['namn']}  {fmt(a)}", LABEL, txt, w, anchor="end", meta={"series": r["namn"]})
        sc.text(x1 + 10, ly1[i] + 4, f"{fmt(b)}  {r['namn']}", LABEL, txt, w, meta={"series": r["namn"]})
    table = {"kolumner": ["Namn", str(p0), str(p1), "Förändring"],
             "rader": [[r["namn"], num(r["fran"]), num(r["till"]),
                        (num(r["till"]) - num(r["fran"])) if None not in (num(r["fran"]), num(r["till"])) else None] for r in rows]}
    up = sum(1 for r in valid if num(r["till"]) > num(r["fran"]))
    big = max(valid, key=lambda r: abs(num(r["till"]) - num(r["fran"])))
    alt = (f"Lutningsdiagram: {spec.get('titel', '')}. {up} av {len(valid)} ökade mellan {p0} och {p1}. "
           f"Störst förändring: {big['namn']} ({fmt(num(big['till']) - num(big['fran']), signed=True)}). {spec.get('kalla', '')}")
    w = [f"{len(rows) - len(valid)} rader saknar värde för någon period och visas inte."] if len(valid) < len(rows) else []
    if len(valid) > 15 and not markera:
        w.append("Många linjer utan markering blir svårlästa – markera de rader budskapet gäller.")
    return Result(sc, table, alt, w)


# ------------------------------------------------------------------ småmultiplar

def render_smamultiplar(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    xs = d["x"]
    panels = d["paneler"]
    ref = d.get("referens")
    ncol = d.get("kolumner", min(4, len(panels)))
    nrow = (len(panels) + ncol - 1) // ncol
    allv = [num(v) for p in panels for v in p["varden"]] + ([num(v) for v in ref["varden"]] if ref else [])
    allv = [v for v in allv if v is not None]
    zero = d.get("y_noll", min(allv) >= 0 and min(allv) < 0.35 * max(allv))
    d0, d1, ticks = nice_domain(min(allv), max(allv), 3, zero=zero)
    legend = [("Värde", t["accent"], "line")] + ([(ref["namn"], t["context"], "dash")] if ref else [])
    notes = [] if zero or d0 <= 0 else [f"Alla paneler har samma skala. Axeln börjar vid {fmt(d0)}."]
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t, notes, legend)
    gap_x, gap_y = 26, 34
    lab = _ylabel_width(ticks, fmt, t)
    pw = (sc.w - 2 * M - lab - gap_x * (ncol - 1)) / ncol
    ph = (bottom - top - gap_y * (nrow - 1) - 20) / nrow
    step = ticks[1] - ticks[0]
    for k, p in enumerate(panels):
        r, c = divmod(k, ncol)
        px0 = M + lab + c * (pw + gap_x)
        py0 = top + r * (ph + gap_y) + 22
        px1, py1 = px0 + pw, py0 + ph - 22
        sy = Lin(d0, d1, py1, py0)
        xpos, _ = _x_positions(xs, px0, px1)
        vals = [num(v) for v in p["varden"]]
        last = next((v for v in reversed(vals) if v is not None), None)
        sc.text(px0, py0 - 10, p["namn"], LABEL + 0.5, t["text"], "bold")
        sc.text(px1, py0 - 10, fmt(last), LABEL + 0.5, t["accent"], "bold", anchor="end")
        for v in ticks:
            sc.line(px0, sy(v), px1, sy(v), t["axis"] if v == 0 else t["grid"], 1)
            if c == 0:
                sc.text(px0 - 6, sy(v) + 4, fmt.axis(v, step), SMALL, t["muted"], anchor="end")
        if ref:
            rv = [num(v) for v in ref["varden"]]
            for seg in _segments(xpos, rv):
                if len(seg) > 1:
                    sc.poly([(x, sy(v)) for x, v in seg], stroke=t["context"], sw=1.4, dash="4 3", meta={"series": ref["namn"]})
        for seg in _segments(xpos, vals):
            pts = [(x, sy(v)) for x, v in seg]
            if len(pts) > 1:
                base = sy(max(d0, 0)) if zero else py1
                sc.poly(pts + [(pts[-1][0], base), (pts[0][0], base)], fill=t["accent"], closed=True, opacity=0.12)
                sc.poly(pts, stroke=t["accent"], sw=2.2)
        for xv, x, v in zip(xs, xpos, vals):
            if v is not None:
                sc.circle(x, sy(v), 2.4, t["accent"], opacity=0.0 if x != xpos[-1] else 1,
                          meta={"tip": f"{p['namn']}, {xv}: {fmt(v)}", "key": f"{p['namn']}|{xv}"})
        if r == nrow - 1 or k + ncol >= len(panels):
            sc.text(px0, py1 + 16, str(xs[0]), SMALL, t["muted"], anchor="start")
            sc.text(px1, py1 + 16, str(xs[-1]), SMALL, t["muted"], anchor="end")
    table = {"kolumner": ["Panel"] + [str(x) for x in xs],
             "rader": [[p["namn"]] + [num(v) for v in p["varden"]] for p in panels] + ([[ref["namn"]] + [num(v) for v in ref["varden"]]] if ref else [])}
    lasts = sorted(((p["namn"], next((num(v) for v in reversed(p["varden"]) if num(v) is not None), None)) for p in panels),
                   key=lambda x: -(x[1] or 0))
    alt = (f"Småmultiplar med {len(panels)} paneler och samma skala: {spec.get('titel', '')}. Senaste värde högst i "
           f"{lasts[0][0]} ({fmt(lasts[0][1])}) och lägst i {lasts[-1][0]} ({fmt(lasts[-1][1])}). {spec.get('kalla', '')}")
    return Result(sc, table, alt, [])


# ------------------------------------------------------------------ beeswarm / strip

def render_beeswarm(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    pts = d["punkter"]
    groups = d.get("grupper") or list(dict.fromkeys(p.get("grupp", "") for p in pts))
    markera = set(d.get("markera", []))
    vals = [num(p["varde"]) for p in pts if num(p["varde"]) is not None]
    missing = [p["namn"] for p in pts if num(p["varde"]) is None]
    ref = d.get("referens")
    d0, d1, ticks = nice_domain(min(vals + ([num(ref["varde"])] if ref else [])), max(vals + ([num(ref["varde"])] if ref else [])), 6,
                                zero=d.get("x_noll", False))
    sc = Scene(spec["_w"], spec["_h"], t)
    notes = [f"{len(missing)} enheter saknar värde och visas inte."] if missing else []
    top, bottom = _frame(sc, spec, t, notes)
    lab = max((tw(g, LABEL, t, True) for g in groups if g), default=0) + (18 if any(groups) else 0)
    x0, x1 = M + lab, sc.w - M - 16
    y0, y1 = top + 26, bottom - 28
    sx = Lin(d0, d1, x0, x1)
    step = ticks[1] - ticks[0]
    for v in ticks:
        sc.line(sx(v), y0 - 8, sx(v), y1, t["grid"], 1)
        sc.text(sx(v), y1 + 18, fmt.axis(v, step), LABEL - 0.5, t["muted"], anchor="middle")
    if d.get("x_titel"):
        sc.text(x1, y1 + 36, d["x_titel"], SMALL, t["muted"], anchor="end")
    if ref:
        rx = sx(num(ref["varde"]))
        sc.line(rx, y0 - 12, rx, y1, t["text"], 1.3, dash="4 3")
        sc.text(rx, y0 - 16, f"{ref['namn']} {fmt(num(ref['varde']))}", SMALL, t["text"], "bold", anchor="middle")
    gh = (y1 - y0) / len(groups)
    n_all = len(pts)
    r = max(2.6, min(6.0, 1400 / max(n_all, 1) ** 0.85))
    gcols = series_colors(t, len(groups)) if d.get("farg_per_grupp") and len(groups) <= len(t["palette"]) else None
    for gi, g in enumerate(groups):
        cy = y0 + gh * (gi + 0.5)
        gp = [p for p in pts if p.get("grupp", "") == g and num(p["varde"]) is not None]
        if g:
            sc.text(x0 - 14, cy + 4.5, g, LABEL, t["text"], "bold", anchor="end")
        xs = [sx(num(p["varde"])) for p in gp]
        ys = beeswarm(xs, r, cy, gh / 2 - r)
        gv = sorted(num(p["varde"]) for p in gp)
        if gv:
            med = gv[len(gv) // 2] if len(gv) % 2 else (gv[len(gv) // 2 - 1] + gv[len(gv) // 2]) / 2
            sc.line(sx(med), cy - gh / 2 + 6, sx(med), cy + gh / 2 - 6, t["text"], 2.2, meta={"tip": f"Median {g}: {fmt(med)}"})
            sc.text(sx(med), y1 + 34, f"Median {fmt(med)}" + (f" ({g})" if len(groups) > 1 and g else ""), SMALL, t["text"], "bold", anchor="middle")
        labels = []
        for p, x, y in sorted(zip(gp, xs, ys), key=lambda q: q[0]["namn"] in markera):
            hi = p["namn"] in markera
            col = t["accent"] if hi else (gcols[gi] if gcols else t["context"])
            sc.circle(x, y, r + (1.2 if hi else 0), col, stroke=t["bg"], sw=0.8, opacity=1 if hi else 0.85,
                      meta={"tip": f"{p['namn']}: {fmt(num(p['varde']))}", "key": p["namn"], "series": g or None})
            if hi:
                labels.append((p, x, y))
        for p, x, y in labels:
            ty = y - r - 18 if y <= cy else y + r + 24
            sc.line(x, y - r - 2 if y <= cy else y + r + 2, x, ty + (4 if y <= cy else -12), t["text"], 1)
            sc.text(x, ty, f"{p['namn']} {fmt(num(p['varde']))}", LABEL, t["text"], "bold", anchor="middle", halo=True)
    table = {"kolumner": ["Namn", "Grupp", "Värde"], "rader": [[p["namn"], p.get("grupp", ""), num(p["varde"])] for p in pts]}
    srt = sorted((num(p["varde"]), p["namn"]) for p in pts if num(p["varde"]) is not None)
    alt = (f"Svärmdiagram (beeswarm) med {len(srt)} enheter: {spec.get('titel', '')}. Värdena sträcker sig från {fmt(srt[0][0])} "
           f"({srt[0][1]}) till {fmt(srt[-1][0])} ({srt[-1][1]}). "
           + ("Markerade: " + ", ".join(f"{p['namn']} {fmt(num(p['varde']))}" for p in pts if p['namn'] in markera) + ". " if markera else "")
           + spec.get("kalla", ""))
    return Result(sc, table, alt, [])


# ------------------------------------------------------------------ bump

def render_bump(spec, t):
    d = spec["data"]
    periods = d["perioder"]
    sers = d["serier"]
    n = len(sers)
    if all("rang" in s for s in sers):
        ranks = [[s["rang"][i] for s in sers] for i in range(len(periods))]
    else:
        desc = d.get("rangordning", "fallande") == "fallande"
        ranks = []
        for i in range(len(periods)):
            vals = [(num(s["varden"][i]), k) for k, s in enumerate(sers)]
            ok = sorted([v for v in vals if v[0] is not None], key=lambda v: -v[0] if desc else v[0])
            rk = [None] * n
            for r, (_, k) in enumerate(ok):
                rk[k] = r + 1
            ranks.append(rk)
    markera = {s["namn"] for s in sers if s.get("markera")}
    if not markera:
        markera = {sers[k]["namn"] for k in range(n) if ranks[-1][k] is not None and ranks[-1][k] <= 3}
    hl = [s["namn"] for s in sers if s["namn"] in markera]
    cols = dict(zip(hl, series_colors(t, len(hl))))
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t, ["Rang 1 = " + d.get("rang1_betyder", "högst värde") + "."])
    lw = max(tw(s["namn"], LABEL, t, True) for s in sers) + 34
    x0, x1 = M + lw, sc.w - M - lw
    y0, y1 = top + 30, bottom - 10
    xpos = [x0 + i * (x1 - x0) / max(len(periods) - 1, 1) for i in range(len(periods))]
    sy = Lin(1, n, y0, y1)
    for i, p in enumerate(periods):
        sc.text(xpos[i], y0 - 18, str(p), LABEL, t["muted"], "bold", anchor="middle")
    order = sorted(range(n), key=lambda k: sers[k]["namn"] in markera)
    for k in order:
        s = sers[k]
        hi = s["namn"] in markera
        col = cols.get(s["namn"], t["context_light"])
        pts = [(xpos[i], sy(ranks[i][k])) for i in range(len(periods)) if ranks[i][k] is not None]
        if len(pts) > 1:
            sc.poly(pts, stroke=col, sw=3.2 if hi else 1.6, meta={"series": s["namn"]})
        for i in range(len(periods)):
            rk = ranks[i][k]
            if rk is None:
                continue
            tip = f"{s['namn']}, {periods[i]}: rang {rk}" + (f" ({Fmt(spec.get('format'))(num(s['varden'][i]))})" if "varden" in s else "")
            sc.circle(xpos[i], sy(rk), 10 if hi else 4, col, stroke=t["bg"], sw=1.5,
                      meta={"series": s["namn"], "tip": tip, "key": f"{s['namn']}|{periods[i]}"})
            if hi:
                sc.text(xpos[i], sy(rk) + 4, str(rk), 10.5, readable_text(col), "bold", anchor="middle")
        first = next((i for i in range(len(periods)) if ranks[i][k] is not None), None)
        last = next((i for i in reversed(range(len(periods))) if ranks[i][k] is not None), None)
        txt = t["text"] if hi else t["muted"]
        w = "bold" if hi else "normal"
        if first is not None:
            sc.text(xpos[first] - 16, sy(ranks[first][k]) + 4, s["namn"], LABEL, txt, w, anchor="end", meta={"series": s["namn"]})
        if last is not None:
            sc.text(xpos[last] + 16, sy(ranks[last][k]) + 4, s["namn"], LABEL, txt, w, meta={"series": s["namn"]})
    table = {"kolumner": ["Namn"] + [f"Rang {p}" for p in periods],
             "rader": [[s["namn"]] + [ranks[i][k] for i in range(len(periods))] for k, s in enumerate(sers)]}
    moves = []
    for k, s in enumerate(sers):
        if ranks[0][k] and ranks[-1][k]:
            moves.append((ranks[0][k] - ranks[-1][k], s["namn"], ranks[0][k], ranks[-1][k]))
    moves.sort()
    alt = (f"Rangdiagram (bump chart): {spec.get('titel', '')}. Störst klättring: {moves[-1][1]} från plats {moves[-1][2]} till {moves[-1][3]}; "
           f"störst fall: {moves[0][1]} från plats {moves[0][2]} till {moves[0][3]}. {spec.get('kalla', '')}")
    w = ["Rangordning döljer hur stora skillnaderna är. Visa värdena i tabell eller tooltip."]
    return Result(sc, table, alt, w)


# ------------------------------------------------------------------ vattenfall

def render_vattenfall(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    steps = d["steg"]
    warnings = []
    if d.get("y_min") not in (None, 0):
        warnings.append("Vattenfallsdiagram måste börja på noll – y_min ignoreras.")
    run = 0.0
    bars = []
    for s in steps:
        typ = s.get("typ", "andring")
        v = num(s.get("varde"))
        if typ == "start":
            run = v
            bars.append((s, 0, v, typ, v))
        elif typ == "summa":
            if v is not None and abs(v - run) > max(abs(run) * 0.001, 0.5):
                warnings.append(f"Summan '{s['namn']}' ({fmt(v)}) stämmer inte med stegen ({fmt(run)}). Diagrammet visar den beräknade summan.")
            bars.append((s, 0, run, typ, run))
        else:
            if v is None:
                raise SpecFel(f"Steget '{s['namn']}' saknar värde.")
            bars.append((s, run, run + v, typ, v))
            run += v
    allv = [b for x in bars for b in (x[1], x[2])]
    d0, d1, ticks = nice_domain(min(allv), max(allv), 5, zero=True)
    sc = Scene(spec["_w"], spec["_h"], t)
    legend = [(d.get("okning_namn", "Ökning"), t["pos"]), (d.get("minskning_namn", "Minskning"), t["neg"]),
              (d.get("summa_namn", "Utgångsläge och summa"), t["text"])]
    top, bottom = _frame(sc, spec, t, legend=legend)
    x0 = M + _ylabel_width(ticks, fmt, t)
    x1 = sc.w - M
    slot = (x1 - x0) / len(bars)
    bw = slot * 0.62
    namelines = [wrap_px(b[0]["namn"], slot - 6, LABEL - 1, t) for b in bars]
    nl = max(len(x) for x in namelines)
    y0, y1 = top + 18, bottom - 10 - nl * 14
    sy = Lin(d0, d1, y1, y0)
    _y_grid(sc, t, x0, x1, sy, ticks, fmt, d.get("y_titel"), y0)
    prev_end = None
    for i, (s, a, b, typ, v) in enumerate(bars):
        cx = x0 + slot * (i + 0.5)
        col = t["text"] if typ in ("start", "summa") else (t["pos"] if v >= 0 else t["neg"])
        lab = fmt(v) if typ in ("start", "summa") else fmt(v, signed=True)
        tip = f"{s['namn']}: {lab}" + ("" if typ in ("start", "summa") else f" (efter steget {fmt(b)})")
        sc.rect(cx - bw / 2, sy(max(a, b)), bw, abs(sy(a) - sy(b)), col, rx=1.5,
                meta={"tip": tip, "key": s["namn"], "series": None})
        if prev_end is not None:
            sc.line(prev_end[0], sy(prev_end[1]), cx - bw / 2, sy(prev_end[1]), t["axis"], 1, dash="2 2")
        prev_end = (cx + bw / 2, b)
        ly = sy(max(a, b)) - 7 if (v >= 0 or typ in ("start", "summa")) else sy(min(a, b)) + 16
        sc.text(cx, ly, lab, LABEL, t["text"], "bold" if typ in ("start", "summa") else "normal", anchor="middle")
        for k, line in enumerate(namelines[i]):
            sc.text(cx, y1 + 18 + k * 14, line, LABEL - 1, t["text"], anchor="middle")
    table = {"kolumner": ["Steg", "Typ", "Värde", "Löpande summa"], "rader": [[b[0]["namn"], b[3], b[4], b[2]] for b in bars]}
    ch = [b for b in bars if b[3] == "andring"]
    big = max(ch, key=lambda b: abs(b[4])) if ch else None
    alt = (f"Vattenfallsdiagram: {spec.get('titel', '')}. Från {fmt(bars[0][2])} till {fmt(bars[-1][2])}"
           + (f"; största posten är {big[0]['namn']} ({fmt(big[4], signed=True)})." if big else ".") + f" {spec.get('kalla', '')}")
    return Result(sc, table, alt, warnings)


# ------------------------------------------------------------------ heatmap och kalender

def _classes(vals, n, d):
    lo, hi = min(vals), max(vals)
    if d.get("brytpunkter"):
        return [float(b) for b in d["brytpunkter"]]
    ticks = nice_ticks(lo, hi, n)
    return ticks


def _color_for(v, breaks, colors):
    for i in range(len(colors)):
        if v <= breaks[i + 1] or i == len(colors) - 1:
            return colors[i], i
    return colors[-1], len(colors) - 1


def _scale_legend(sc, t, x, y, breaks, colors, fmt, missing=False, title=None):
    sw = 46
    if title:
        sc.text(x, y - 8, title, SMALL, t["muted"], "bold")
    for i, c in enumerate(colors):
        sc.rect(x + i * sw, y, sw - 2, 11, c)
    step = breaks[1] - breaks[0] if len(breaks) > 1 else 1
    for i, b in enumerate(breaks):
        sc.text(x + i * sw - 1, y + 25, fmt.axis(b, step), SMALL - 0.5, t["muted"], anchor="middle")
    if missing:
        mx = x + len(colors) * sw + 18
        sc.rect(mx, y, 16, 11, t["context_light"], hatch=True)
        sc.text(mx + 22, y + 10, "Uppgift saknas", SMALL, t["muted"])


def render_heatmap(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    rows, cols, grid = d["rader"], d["kolumner"], [[num(v) for v in r] for r in d["varden"]]
    if len(grid) != len(rows) or any(len(r) != len(cols) for r in grid):
        raise SpecFel("Heatmapens värdematris måste ha en rad per rad-etikett och en kolumn per kolumnetikett.")
    vals = [v for r in grid for v in r if v is not None]
    missing = any(v is None for r in grid for v in r)
    if d.get("skala") == "divergerande":
        mid = num(d.get("mitt", 0))
        span = max(abs(min(vals) - mid), abs(max(vals) - mid))
        k = d.get("klasser", 7)
        breaks = [mid - span + 2 * span * i / k for i in range(k + 1)]
        colors = diverging(k, t["neg"], t["pos"], t["panel"])
    else:
        breaks = _classes(vals, d.get("klasser", 6), d)
        colors = seq_colors(len(breaks) - 1, t["sequential_base"], t["bg"])
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t)
    lab = max(tw(r, LABEL, t) for r in rows) + 14
    x0, x1 = M + lab, sc.w - M
    y0, y1 = top + 26, bottom - 52
    cw = (x1 - x0) / len(cols)
    ch = min((y1 - y0) / len(rows), cw * 1.2)
    y1 = y0 + ch * len(rows)
    every = _xlabel_every(cols, [x0 + cw * i for i in range(len(cols))], t, SMALL)
    for j, c in enumerate(cols):
        if j % every == 0:
            sc.text(x0 + cw * (j + 0.5), y0 - 9, str(c), SMALL, t["muted"], anchor="middle")
    show = d.get("visa_varden", "auto")
    for i, r in enumerate(rows):
        sc.text(x0 - 10, y0 + ch * (i + 0.5) + 4, r, LABEL - 0.5, t["text"], anchor="end")
        for j, c in enumerate(cols):
            v = grid[i][j]
            x, y = x0 + cw * j, y0 + ch * i
            if v is None:
                sc.rect(x + 0.5, y + 0.5, cw - 1, ch - 1, t["context_light"], hatch=True, meta={"tip": f"{r}, {c}: uppgift saknas"})
                continue
            col, k = _color_for(v, breaks, colors)
            sc.rect(x + 0.5, y + 0.5, cw - 1, ch - 1, col, meta={"tip": f"{r}, {c}: {fmt(v)}", "key": f"{r}|{c}"})
            txt = fmt(v, suffix=False)
            if (show is True or (show == "auto" and tw(txt, SMALL, t) < cw - 6 and ch >= 15)):
                sc.text(x + cw / 2, y + ch / 2 + 4, txt, SMALL - 0.5, readable_text(col), anchor="middle")
    for a in d.get("annoteringar", []):
        if a.get("rad") in rows and str(a.get("kolumn")) in [str(c) for c in cols]:
            i, j = rows.index(a["rad"]), [str(c) for c in cols].index(str(a["kolumn"]))
            x, y = x0 + cw * j, y0 + ch * i
            sc.rect(x - 1, y - 1, cw + 2, ch + 2, "none", t["text"], 2.2)
            tx = x + cw + 8 if j < len(cols) * 0.6 else x - 8
            sc.text(tx, y + ch / 2 + 4, a["text"], SMALL + 0.5, t["text"], "bold", anchor="start" if j < len(cols) * 0.6 else "end", halo=True)
    _scale_legend(sc, t, x0, y1 + 30, breaks, colors, fmt, missing, d.get("skala_titel"))
    table = {"kolumner": [d.get("rad_titel", "Rad")] + [str(c) for c in cols], "rader": [[r] + grid[i] for i, r in enumerate(rows)]}
    mx = max(((grid[i][j], rows[i], cols[j]) for i in range(len(rows)) for j in range(len(cols)) if grid[i][j] is not None))
    mn = min(((grid[i][j], rows[i], cols[j]) for i in range(len(rows)) for j in range(len(cols)) if grid[i][j] is not None))
    alt = (f"Värmekarta (heatmap): {spec.get('titel', '')}. {len(rows)} rader × {len(cols)} kolumner. Högst {fmt(mx[0])} "
           f"({mx[1]}, {mx[2]}), lägst {fmt(mn[0])} ({mn[1]}, {mn[2]})."
           + (" Vissa celler saknar uppgift." if missing else "") + f" {spec.get('kalla', '')}")
    return Result(sc, table, alt, [])


VECKODAGAR = ["mån", "tis", "ons", "tor", "fre", "lör", "sön"]
MANADER = ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]


def render_kalender(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    year = int(d["ar"])
    days = {k: num(v) for k, v in d["dagar"].items()}
    start, end = _dt.date(year, 1, 1), _dt.date(year, 12, 31)
    vals = [v for v in days.values() if v is not None]
    breaks = _classes(vals, d.get("klasser", 5), d)
    colors = seq_colors(len(breaks) - 1, t["sequential_base"], t["bg"])
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t)
    x0 = M + 34
    cell = min((sc.w - M - x0) / 54, (bottom - top - 80) / 7)
    y0 = top + 26
    for i, wd in enumerate(VECKODAGAR):
        if i % 2 == 0:
            sc.text(x0 - 8, y0 + cell * (i + 0.5) + 4, wd, SMALL, t["muted"], anchor="end")
    day = start
    off = start.weekday()
    missing = False
    while day <= end:
        idx = (day - start).days + off
        wk, wd = divmod(idx, 7)
        x, y = x0 + wk * cell, y0 + wd * cell
        key = day.isoformat()
        v = days.get(key)
        if day.day == 1:
            sc.text(x + 1, y0 - 8, MANADER[day.month - 1], SMALL, t["muted"])
            if day.month > 1:
                sc.line(x, y0 - 2, x, y0 + 7 * cell + 2, t["axis"], 0.8, opacity=0.5)
        if v is None:
            missing = True
            sc.rect(x + 1, y + 1, cell - 2, cell - 2, t["context_light"], hatch=True, rx=1.5, meta={"tip": f"{key}: uppgift saknas"})
        else:
            col, _ = _color_for(v, breaks, colors)
            sc.rect(x + 1, y + 1, cell - 2, cell - 2, col, rx=1.5, meta={"tip": f"{VECKODAGAR[day.weekday()]} {day.day} {MANADER[day.month - 1]}: {fmt(v)}", "key": key})
        day += _dt.timedelta(days=1)
    _scale_legend(sc, t, x0, y0 + 7 * cell + 34, breaks, colors, fmt, missing, d.get("skala_titel"))
    table = {"kolumner": ["Datum", "Värde"], "rader": [[k, v] for k, v in sorted(days.items())]}
    mx = max(((v, k) for k, v in days.items() if v is not None))
    wd_means = []
    for i in range(7):
        vs = [v for k, v in days.items() if v is not None and _dt.date.fromisoformat(k).weekday() == i]
        wd_means.append(sum(vs) / len(vs) if vs else 0)
    alt = (f"Kalenderheatmap för {year}: {spec.get('titel', '')}. Högst värde {fmt(mx[0])} den {mx[1]}. "
           f"Högst genomsnitt på {VECKODAGAR[wd_means.index(max(wd_means))]}dagar, lägst på {VECKODAGAR[wd_means.index(min(wd_means))]}dagar. {spec.get('kalla', '')}")
    return Result(sc, table, alt, [])


# ------------------------------------------------------------------ treemap

def render_treemap(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    warnings = []
    groups = []
    for g in d["noder"]:
        kids = g.get("barn")
        if kids:
            ok = []
            for k in kids:
                v = num(k["varde"])
                if v is None:
                    warnings.append(f"'{k['namn']}' saknar värde och visas inte.")
                elif v < 0:
                    warnings.append(f"'{k['namn']}' har ett negativt värde ({fmt(v)}) och kan inte visas som yta – utelämnad.")
                elif v > 0:
                    ok.append({"namn": k["namn"], "v": v})
            s = sum(k["v"] for k in ok)
            decl = num(g.get("summa"))
            if decl is not None and abs(decl - s) > max(abs(decl) * 0.005, 1e-9):
                warnings.append(f"Gruppen '{g['namn']}': delarna summerar till {fmt(s)} men angiven summa är {fmt(decl)} "
                                f"(skillnad {fmt(decl - s, signed=True)}).")
            if d.get("restpost", True) and decl is not None and decl - s > max(abs(decl) * 0.005, 1e-9):
                ok.append({"namn": d.get("restpost_namn", "Övrigt"), "v": decl - s, "rest": True})
            groups.append({"namn": g["namn"], "kids": sorted(ok, key=lambda k: -k["v"])})
        else:
            v = num(g["varde"])
            if v is None or v <= 0:
                warnings.append(f"'{g['namn']}' har värdet {fmt(v)} och visas inte.")
                continue
            groups.append({"namn": g["namn"], "kids": [{"namn": g["namn"], "v": v}], "leaf": True})
    for g in groups:
        g["v"] = sum(k["v"] for k in g["kids"])
    groups.sort(key=lambda g: -g["v"])
    total = sum(g["v"] for g in groups)
    decl_tot = num(d.get("summa"))
    if decl_tot is not None and abs(decl_tot - total) > abs(decl_tot) * 0.005:
        warnings.append(f"Totalen {fmt(total)} avviker från angiven summa {fmt(decl_tot)}.")
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t)
    x0, y0, x1, y1 = M, top + 4, sc.w - M, bottom
    cols = t["palette"]
    grects = squarify([g["v"] for g in groups], x0, y0, x1 - x0, y1 - y0)
    for gi, (g, (gx, gy, gw, gh)) in enumerate(zip(groups, grects)):
        base = cols[gi % len(cols)]
        head = 22 if (not g.get("leaf") and gh > 60 and gw > 70) else 0
        if head:
            hc = mix(base, "#000000", 0.18)
            sc.rect(gx + 1, gy + 1, gw - 2, head, hc)
            share_g = pct(100 * g["v"] / total, 0)
            for cand in (f"{g['namn']} · {fmt(g['v'])} · {share_g}", f"{g['namn']} · {share_g}", g["namn"]):
                if tw(cand, LABEL, t, True) <= gw - 14:
                    break
            else:
                cand = g["namn"]
                while len(cand) > 3 and tw(cand + "…", LABEL, t, True) > gw - 14:
                    cand = cand[:-1]
                cand = cand.rstrip() + "…" if len(cand) > 3 else ""
            if cand:
                sc.text(gx + 7, gy + 16, cand, LABEL, readable_text(hc), "bold", meta={"series": g["namn"]})
        krects = squarify([k["v"] for k in g["kids"]], gx + 1, gy + 1 + head, gw - 2, gh - 2 - head)
        for ki, (k, (kx, ky, kw, kh)) in enumerate(zip(g["kids"], krects)):
            col = mix(base, t["bg"], 0.28 if k.get("rest") else min(0.09 * ki, 0.36)) if not g.get("leaf") else base
            share = 100 * k["v"] / total
            tip = f"{g['namn']} – {k['namn']}: {fmt(k['v'])} ({pct(share)} av totalen)" if not g.get("leaf") else f"{k['namn']}: {fmt(k['v'])} ({pct(share)})"
            sc.rect(kx + 1, ky + 1, max(kw - 2, 0), max(kh - 2, 0), col, meta={"tip": tip, "key": f"{g['namn']}|{k['namn']}", "series": g["namn"]})
            fg = readable_text(col)
            vfull = f"{fmt(k['v'])} · {pct(share, 1 if share < 10 else 0)}"
            done = False
            for size in ((14, 12.5, 11, 10) if kw > 140 and kh > 70 else (12.5, 11, 10)):
                lines = wrap_px(k["namn"], kw - 12, size, t, True)
                if not all(tw(x, size, t, True) <= kw - 12 for x in lines) or len(lines) > 3:
                    continue
                vline = next((v for v in (vfull, fmt(k["v"])) if tw(v, size - 1, t) <= kw - 12), None)
                need = (len(lines) + (1 if vline else 0)) * (size + 3) + 10
                if kh > need:
                    for li, line in enumerate(lines):
                        sc.text(kx + 6, ky + 5 + (li + 1) * (size + 3), line, size, fg, "bold")
                    if vline:
                        sc.text(kx + 6, ky + 5 + (len(lines) + 1) * (size + 3), vline, size - 1, fg)
                    done = True
                    break
    table = {"kolumner": ["Grupp", "Del", "Värde", "Andel av totalen (%)"],
             "rader": [[g["namn"], k["namn"], k["v"], round(100 * k["v"] / total, 1)] for g in groups for k in g["kids"]]}
    big = max(((k["v"], k["namn"], g["namn"]) for g in groups for k in g["kids"]))
    alt = (f"Treemap (ytdiagram): {spec.get('titel', '')}. Totalt {fmt(total)} fördelat på {len(groups)} grupper. Störst grupp: "
           f"{groups[0]['namn']} ({pct(100 * groups[0]['v'] / total, 0)}). Största enskilda del: {big[1]} ({fmt(big[0])}). {spec.get('kalla', '')}")
    return Result(sc, table, alt, warnings)


# ------------------------------------------------------------------ sankey

def render_sankey(spec, t):
    d = spec["data"]
    fmt = Fmt(spec.get("format"))
    nodes = [dict(n) for n in d["noder"]]
    ids = {n["id"] for n in nodes}
    links = []
    warnings = []
    for l in d["floden"]:
        v = num(l["varde"])
        if l["fran"] not in ids or l["till"] not in ids:
            raise SpecFel(f"Flödet {l['fran']} → {l['till']} pekar på en nod som inte finns.")
        if v is None or v <= 0:
            warnings.append(f"Flödet {l['fran']} → {l['till']} har värdet {fmt(v)} och utelämnas (sankey kräver positiva flöden).")
            continue
        links.append({"fran": l["fran"], "till": l["till"], "varde": v, "namn": l.get("namn")})
    tol = d.get("tolerans", 0.005)
    for n in nodes:
        i = sum(l["varde"] for l in links if l["till"] == n["id"])
        o = sum(l["varde"] for l in links if l["fran"] == n["id"])
        if i and o and abs(i - o) > tol * max(i, o):
            warnings.append(f"Noden '{n.get('namn', n['id'])}' balanserar inte: in {fmt(i)}, ut {fmt(o)} (skillnad {fmt(i - o, signed=True)}). "
                            "Lägg till en restpost eller kontrollera underlaget.")
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t)
    # etikettbredd för första och sista kolumnen
    lab = {n["id"]: max(tw(n.get("namn", n["id"]), LABEL, t, True), 90) for n in nodes}
    tmp_nodes, _, _ = sankey_layout([dict(n) for n in nodes], [dict(l) for l in links], 0, 0, 100, 100)
    ncol = max(n["col"] for n in tmp_nodes) + 1
    lastw = max((lab[n["id"]] for n in tmp_nodes if n["col"] == ncol - 1), default=0)
    x0, x1 = M, sc.w - M - min(lastw + 12, sc.w * 0.28)
    nodes, links, ky = sankey_layout(nodes, links, x0, top + 8, x1, bottom - 4, node_w=d.get("nodbredd", 14),
                                     gap=d.get("mellanrum", 16))
    # Färg per grupp: störst grupp får första färgen i paletten (grupper med egen färg hoppas över).
    gval = {}
    for n in nodes:
        if not n.get("farg"):
            g = n.get("grupp", n["id"])
            gval[g] = max(gval.get(g, 0), n["value"])
    groups = sorted(gval, key=lambda g: -gval[g])
    colors = {}
    for n in nodes:
        g = n.get("grupp", n["id"])
        colors[n["id"]] = n.get("farg") or t["palette"][groups.index(g) % len(t["palette"])]
    idx = {n["id"]: n for n in nodes}
    total = sum(n["value"] for n in nodes if n["col"] == 0)
    mode = d.get("lankfarg", "auto")
    for l in sorted(links, key=lambda l: -l["varde"]):
        s, e = idx[l["fran"]], idx[l["till"]]
        xa, xb = s["x1"], e["x0"]
        xm = (xa + xb) / 2
        w = l["w"]
        cmds = [("M", xa, l["sy"] - w / 2), ("C", xm, l["sy"] - w / 2, xm, l["ty"] - w / 2, xb, l["ty"] - w / 2),
                ("L", xb, l["ty"] + w / 2), ("C", xm, l["ty"] + w / 2, xm, l["sy"] + w / 2, xa, l["sy"] + w / 2), ("Z",)]
        if mode == "auto":
            use_src = s["col"] == 0
        else:
            use_src = mode == "fran"
        col = colors[l["fran"] if use_src else l["till"]]
        tip = f"{s.get('namn', s['id'])} → {e.get('namn', e['id'])}: {fmt(l['varde'])} ({pct(100 * l['varde'] / total)} av totalen)"
        sc.path(cmds, fill=col, opacity=0.34, meta={"tip": tip, "key": f"{l['fran']}>{l['till']}", "series": s.get("grupp")})
    gapv = d.get("mellanrum", 16)
    xstep = sorted({n["x0"] for n in nodes})
    colw = (xstep[1] - xstep[0] - (nodes[0]["x1"] - nodes[0]["x0"]) - 20) if len(xstep) > 1 else sc.w / 3
    for n in nodes:
        col = colors[n["id"]]
        tip = f"{n.get('namn', n['id'])}: {fmt(n['value'])} ({pct(100 * n['value'] / total)})"
        sc.rect(n["x0"], n["y0"], n["x1"] - n["x0"], n["h"], col, meta={"tip": tip, "key": n["id"], "series": n.get("grupp")})
        last = n["col"] == ncol - 1 and ncol > 1
        lx = n["x1"] + 8
        maxw = (sc.w - M - lx) if last else colw
        cy = n["y0"] + n["h"] / 2
        name = n.get("namn", n["id"])
        val = f"{fmt(n['value'])} · {pct(100 * n['value'] / total, 0)}"
        lines = wrap_px(name, maxw, LABEL, t, True)
        need = len(lines) * (LABEL + 2) + SMALL + 4
        if n["h"] + gapv * 0.9 >= need and len(lines) <= 3:
            y = cy - (len(lines) * (LABEL + 2) + SMALL) / 2 + LABEL
            for line in lines:
                sc.text(lx, y, line, LABEL, t["text"], "bold", halo=True)
                y += LABEL + 2
            sc.text(lx, y + 1, val, SMALL, t["muted"], halo=True)
        else:
            one = f"{name} {fmt(n['value'])}"
            small = wrap_px(one, maxw, SMALL, t)
            if n["h"] + gapv * 0.9 >= SMALL + 2 and len(small) == 1:
                sc.text(lx, cy + 4, one, SMALL, t["text"], halo=True)
            elif n["h"] + gapv * 0.9 >= 2 * SMALL + 4 and len(small) == 2:
                sc.text(lx, cy - 2, small[0], SMALL, t["text"], halo=True)
                sc.text(lx, cy + SMALL + 1, small[1], SMALL, t["text"], halo=True)
    table = {"kolumner": ["Från", "Till", "Värde", "Andel av totalen (%)"],
             "rader": [[idx[l["fran"]].get("namn", l["fran"]), idx[l["till"]].get("namn", l["till"]), l["varde"],
                        round(100 * l["varde"] / total, 1)] for l in links]}
    srcs = sorted((n for n in nodes if n["col"] == 0), key=lambda n: -n["value"])
    sinks = sorted((n for n in nodes if n["col"] == ncol - 1), key=lambda n: -n["value"])
    alt = (f"Sankeydiagram: {spec.get('titel', '')}. Totalt {fmt(total)} flödar från {len(srcs)} källor till {len(sinks)} slutposter. "
           f"Största källa: {srcs[0].get('namn')} ({pct(100 * srcs[0]['value'] / total, 0)}). Största slutpost: "
           f"{sinks[0].get('namn')} ({pct(100 * sinks[0]['value'] / total, 0)}). {spec.get('kalla', '')}")
    return Result(sc, table, alt, warnings)


# ------------------------------------------------------------------ befolkningspyramid

def _pyr_values(serie, matt):
    m = [num(v) for v in serie["man"]]
    k = [num(v) for v in serie["kvinnor"]]
    if matt == "andel":
        tot = sum(v for v in m + k if v is not None)
        return [None if v is None else 100 * v / tot for v in m], [None if v is None else 100 * v / tot for v in k], tot
    return m, k, sum(v for v in m + k if v is not None)


def _pyr_check(serie, name, fmt, warnings):
    """Kontrollerar att angivna andelar stämmer med antalen."""
    if serie.get("andel_man") and serie.get("andel_kvinnor"):
        m, k = [num(v) for v in serie["man"]], [num(v) for v in serie["kvinnor"]]
        tot = sum(v for v in m + k if v is not None)
        for lab, cnt, given in (("män", m, serie["andel_man"]), ("kvinnor", k, serie["andel_kvinnor"])):
            for c, g in zip(cnt, given):
                g = num(g)
                if None not in (c, g) and abs(100 * c / tot - g) > 0.15:
                    warnings.append(f"{name}: angiven andel {lab} ({pct(g)}) stämmer inte med antalet ({pct(100 * c / tot)}).")
                    break
        s = sum(num(v) or 0 for v in serie["andel_man"] + serie["andel_kvinnor"])
        if abs(s - 100) > 0.6:
            warnings.append(f"{name}: andelarna summerar till {pct(s)}, inte 100 %.")


def render_befolkningspyramid(spec, t, frame=None, shared_max=None):
    d = spec["data"]
    matt = d.get("matt", "andel")
    fmt = Fmt(spec.get("format"), 1 if matt == "andel" else 0)
    ages = d["aldersgrupper"]
    sers = list(d["serier"])
    if frame is not None:
        sers = [frame] + [s for s in sers if s.get("typ") == "overlay"]
    warnings = []
    for s in sers:
        if len(s["man"]) != len(ages) or len(s["kvinnor"]) != len(ages):
            raise SpecFel(f"Serien '{s['namn']}' har inte ett värde per åldersgrupp ({len(ages)}).")
        _pyr_check(s, s["namn"], fmt, warnings)
    main = sers[0]
    over = sers[1] if len(sers) > 1 else None
    mm, mk, mtot = _pyr_values(main, matt)
    om, ok, otot = _pyr_values(over, matt) if over else (None, None, None)
    vmax = shared_max or max(v for v in mm + mk + (om or []) + (ok or []) if v is not None)
    d1 = nice_ticks(0, vmax, 4)
    dmax = d1[-1]
    c_m, c_k = t["palette"][0], t["palette"][1] if len(t["palette"]) > 1 else t["accent2"]
    if frame is None:
        sm, sk = f"{main['namn']} män", f"{main['namn']} kvinnor"
    else:
        sm, sk = d.get("vanster_namn", "Män"), d.get("hoger_namn", "Kvinnor")
    legend = [(sm, c_m), (sk, c_k)]
    if over:
        legend.append((over["namn"] + (" (kontur)" if frame is not None else ""), t["text"], "outline"))
    sc = Scene(spec["_w"], spec["_h"], t)
    top, bottom = _frame(sc, spec, t, legend=legend)
    gut = max(tw(a, LABEL, t) for a in ages) + 18
    cx = sc.w / 2
    y0, y1 = top + 26, bottom - 30
    half = (sc.w - 2 * M - gut) / 2 - 6
    sl = Lin(0, dmax, cx - gut / 2, cx - gut / 2 - half)
    sr = Lin(0, dmax, cx + gut / 2, cx + gut / 2 + half)
    bh = (y1 - y0) / len(ages)
    unit = "%" if matt == "andel" else ""
    step = d1[1] - d1[0]
    for v in d1:
        for sxf in (sl, sr):
            sc.line(sxf(v), y0, sxf(v), y1, t["grid"] if v else t["axis"], 1)
            sc.text(sxf(v), y1 + 18, fmt.axis(v, step) + (" %" if unit and v else ""), SMALL, t["muted"], anchor="middle")
    sc.text(cx - gut / 2 - 4, y0 - 10, d.get("vanster_namn", "Män"), LABEL + 1.5, t["text"], "bold", anchor="end")
    sc.text(cx + gut / 2 + 4, y0 - 10, d.get("hoger_namn", "Kvinnor"), LABEL + 1.5, t["text"], "bold")
    if frame is not None:
        sc.text(sc.w - M, y0 + 8, str(main["namn"]), 40, t["context"], "bold", anchor="end", meta={"frame_label": "1"})
    for i, a in enumerate(ages):
        yb = y1 - (i + 1) * bh
        sc.text(cx, yb + bh / 2 + 4, a, SMALL, t["muted"], anchor="middle")
        for side, vals, sxf, col in (("Män", mm, sl, c_m), ("Kvinnor", mk, sr, c_k)):
            v = vals[i]
            if v is None:
                continue
            raw = num(main["man" if side == "Män" else "kvinnor"][i])
            tip = f"{main['namn']}, {side.lower()} {a}: " + (f"{pct(v, 2)} ({Fmt()(raw)} personer)" if matt == "andel" else Fmt()(raw))
            sc.rect(sxf(v), yb + bh * 0.08, sxf(0) - sxf(v), bh * 0.84, col, meta={"tip": tip, "key": f"{side}|{a}", "series": sm if side == "Män" else sk})
    if over:
        for vals, sxf, side in ((om, sl, "män"), (ok, sr, "kvinnor")):
            pts = []
            for i in range(len(ages)):
                v = vals[i]
                if v is None:
                    continue
                yb = y1 - (i + 1) * bh
                pts += [(sxf(v), yb + bh), (sxf(v), yb)]
            sc.poly(pts, stroke=t["text"], sw=1.9, meta={"series": over["namn"] + (" (kontur)" if frame is not None else "")})
            for i in range(len(ages)):
                if vals[i] is not None:
                    yb = y1 - (i + 1) * bh
                    raw = num(over["man" if side == "män" else "kvinnor"][i])
                    sc.rect(min(sxf(vals[i]), sxf(0)), yb, abs(sxf(0) - sxf(vals[i])), bh, "none", opacity=0,
                            meta={"tip": f"{over['namn']}, {side} {ages[i]}: " + (f"{pct(vals[i], 2)} ({Fmt()(raw)} personer)" if matt == "andel" else Fmt()(raw))})
    # tabell och alt-text
    cols = ["Ålder", f"{main['namn']} män", f"{main['namn']} kvinnor"] + ([f"{over['namn']} män", f"{over['namn']} kvinnor"] if over else [])
    rows = [[a, num(main["man"][i]), num(main["kvinnor"][i])] + ([num(over["man"][i]), num(over["kvinnor"][i])] if over else [])
            for i, a in enumerate(ages)]

    def share_from(serie, start_idx):
        m, k = [num(v) or 0 for v in serie["man"]], [num(v) or 0 for v in serie["kvinnor"]]
        return 100 * sum(m[start_idx:] + k[start_idx:]) / (sum(m) + sum(k))

    old = next((i for i, a in enumerate(ages) if a.strip().startswith(("80", "80–", "80-"))), None)
    s_old = ""
    if old is not None:
        s_old = f" Andelen 80 år och äldre är {pct(share_from(main, old))} {main['namn']}" + (f" och {pct(share_from(over, old))} {over['namn']}." if over else ".")
    alt = (f"Befolkningspyramid: {spec.get('titel', '')}. Män till vänster, kvinnor till höger, {len(ages)} åldersgrupper. "
           f"{main['namn']}: totalt {Fmt()(mtot)} personer" + (f"; {over['namn']}: {Fmt()(otot)}." if over else ".") + s_old + f" {spec.get('kalla', '')}")
    return Result(sc, {"kolumner": cols, "rader": rows}, alt, warnings)


# ------------------------------------------------------------------ register

RENDERERS = {
    "linje": render_linje, "scenarier": render_scenarier, "solfjader": render_solfjader,
    "intervall": render_intervall, "slope": render_slope, "smamultiplar": render_smamultiplar,
    "beeswarm": render_beeswarm, "bump": render_bump, "vattenfall": render_vattenfall,
    "heatmap": render_heatmap, "kalender": render_kalender, "treemap": render_treemap,
    "sankey": render_sankey, "befolkningspyramid": render_befolkningspyramid,
}

TYPNAMN = {
    "linje": "Annoterat linjediagram", "scenarier": "Scenariojämförelse", "solfjader": "Solfjäderdiagram (prognosband)",
    "intervall": "Prickdiagram med osäkerhetsintervall", "slope": "Lutningsdiagram (slope chart)",
    "smamultiplar": "Småmultiplar", "beeswarm": "Svärmdiagram (beeswarm/strip)", "bump": "Rangdiagram (bump chart)",
    "vattenfall": "Vattenfallsdiagram", "heatmap": "Värmekarta (heatmap)", "kalender": "Kalenderheatmap",
    "treemap": "Treemap (squarified)", "sankey": "Sankeydiagram", "befolkningspyramid": "Befolkningspyramid",
}

DEFAULT_SIZE = {"befolkningspyramid": (960, 760), "sankey": (1100, 680), "treemap": (1100, 700), "heatmap": (1100, 640),
                "kalender": (1100, 380), "smamultiplar": (1100, 680), "bump": (1000, 620), "slope": (900, 640),
                "intervall": (960, 640), "beeswarm": (1000, 520), "vattenfall": (1000, 600)}


def render(spec: dict) -> Result:
    typ = spec.get("typ")
    if typ not in RENDERERS:
        raise SpecFel(f"Okänd diagramtyp '{typ}'. Välj bland: {', '.join(RENDERERS)}")
    if "data" not in spec:
        raise SpecFel("Specifikationen saknar 'data'.")
    t = chart_theme(spec.get("designuttryck", "datadriven"), spec.get("profil"))
    w, h = DEFAULT_SIZE.get(typ, (1000, 600))
    spec = dict(spec, _w=spec.get("bredd", w), _h=spec.get("hojd", h))
    frames_src = spec["data"].get("bildrutor")
    if frames_src:
        if typ != "befolkningspyramid":
            raise SpecFel("Animering med bildrutor stöds för befolkningspyramid. Använd småmultiplar för andra typer.")
        matt = spec["data"].get("matt", "andel")
        vmax = 0
        for f in frames_src + [s for s in spec["data"].get("serier", []) if s.get("typ") == "overlay"]:
            m, k, _ = _pyr_values(f, matt)
            vmax = max(vmax, max(v for v in m + k if v is not None))
        spec["data"] = dict(spec["data"], serier=spec["data"].get("serier") or [frames_src[0]])
        frames = []
        first = None
        for f in frames_src:
            r = render_befolkningspyramid(spec, t, frame=f, shared_max=vmax)
            frames.append((f["namn"], r.scene))
            first = first or r
        first.frames = frames
        first.alt += f" Animering över {len(frames)} tidpunkter ({frames[0][0]}–{frames[-1][0]})."
        res = first
    else:
        res = RENDERERS[typ](spec, t)
    used = list(dict.fromkeys(i.get("fill") for i in res.scene.items if i["k"] in ("rect", "circle") and i.get("fill") not in (None, "none")))
    used = [c for c in used if c in t["palette"]]
    res.warnings += cvd_warnings(used) if typ not in ("heatmap", "kalender") else []
    if not spec.get("kalla"):
        res.warnings.append("Källa saknas – ange 'kalla' (t.ex. 'Källa: SCB, egen bearbetning').")
    if spec.get("alt_text"):
        res.alt = spec["alt_text"]
    res.theme = t
    return res

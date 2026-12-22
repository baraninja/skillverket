#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Rapporttema för Power BI (.json) från ett designuttryck eller en grafisk profil.

Temat följer Microsofts dokumenterade temaformat (Microsoft Learn, "Create custom report themes in
Power BI Desktop", kontrollerad 2026-12-08) och fältnamnen i Microsofts JSON-schema för rapportteman
(github.com/microsoft/powerbi-desktop-samples, mappen "Report Theme JSON Schema", version 2.160).
Skriptet kontrollerar strukturen med en inbyggd kontroll och kontrasten enligt WCAG 2.2. Om
biblioteket jsonschema finns och du anger --schema valideras temat också mot Microsofts fullständiga schema.

Exempel:
    python pbi_tema.py skapa --uttryck datadriven --ut tema.json --forhandsvisning tema.html
    python pbi_tema.py skapa --profil exempelkommun-profil.json --ut tema.json
    python pbi_tema.py skapa --profil profil.json --spec tillagg.json --ut tema.json
    python pbi_tema.py kontrollera tema.json [--schema reportThemeSchema-2.160.json]

Endast Pythons standardbibliotek och skillverket_design. Inga nätverksanrop. Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    import skillverket_design as ad  # noqa: E402
except ImportError:  # källträdet: shared/scripts
    for _p in Path(__file__).resolve().parents:
        if (_p / "shared" / "scripts" / "skillverket_design.py").exists():
            sys.path.insert(0, str(_p / "shared" / "scripts"))
            break
    import skillverket_design as ad  # noqa: E402

SCHEMA_VERSION = "2.160"

# Toppnivåfält i Microsofts temaschema 2.160 (additionalProperties: false). Endast 'name' är obligatoriskt.
TOP_LEVEL = {
    "$schema", "name", "baseTheme", "visualStyles", "dataColors", "icons", "textClasses", "foreground",
    "firstLevelElements", "secondLevelElements", "thirdLevelElements", "fourthLevelElements", "background",
    "secondaryBackground", "good", "neutral", "bad", "maximum", "center", "minimum", "null", "accent",
    "tableAccent", "foregroundLight", "foregroundDark", "foregroundNeutralLight", "foregroundNeutralDark",
    "foregroundNeutralSecondary", "foregroundNeutralSecondaryAlt", "foregroundNeutralSecondaryAlt2",
    "foregroundNeutralTertiary", "foregroundNeutralTertiaryAlt", "foregroundSelected", "foregroundButton",
    "backgroundLight", "backgroundNeutral", "backgroundDark", "hyperlink", "visitedHyperlink", "shapeStroke",
    "disabledText", "mapPushpin",
}
COLOR_FIELDS = TOP_LEVEL - {"$schema", "name", "baseTheme", "visualStyles", "dataColors", "icons", "textClasses"}
TEXT_CLASSES = {"title", "label", "callout", "header", "largeTitle", "dataTitle", "boldLabel", "largeLabel",
                "largeLightLabel", "lightLabel", "semiboldLabel", "smallLabel", "smallLightLabel", "smallDataLabel"}
TEXT_PROPS = {"fontFace", "fontSize", "fontWeight", "color"}
COLOR_RE = re.compile(r"^#[0-9a-fA-F]{8}$|^#(?:[0-9a-fA-F]{3}){1,2}$")

# Vanliga Windows-/Office-typsnitt. Andra typsnitt visas bara om de finns hos läsaren – varna.
COMMON_FONTS = {"Segoe UI", "Segoe UI Semibold", "Segoe UI Light", "Segoe UI Bold", "Arial", "Arial Black",
                "Calibri", "Cambria", "Candara", "Consolas", "Constantia", "Corbel", "Courier New", "Georgia",
                "Tahoma", "Times New Roman", "Trebuchet MS", "Verdana", "DIN"}

SENTIMENT = {"good": "#1A7F4B", "neutral": "#8A6D00", "bad": "#B3261E"}


# ------------------------------------------------------------------ hjälpfunktioner

def _ensure_contrast(color: str, bg: str, minimum: float) -> str:
    """Justerar en färg mot svart eller vitt tills den når minimikontrasten mot bakgrunden."""
    if ad.contrast_ratio(color, bg) >= minimum:
        return color
    target = "#FFFFFF" if ad.relative_luminance(bg) < 0.4 else "#000000"
    for i in range(1, 21):
        c = ad.mix(color, target, i * 0.05)
        if ad.contrast_ratio(c, bg) >= minimum:
            return c
    return ad.readable_text(bg)


def _data_colors(t: dict, from_profile: bool) -> tuple[list[str], list[str]]:
    """Datafärger: profilens palett i given ordning, annars accent, accent2 och Okabe–Ito-färger
    som klarar 3:1 mot bakgrunden och inte liknar redan valda färger."""
    notes = []
    if from_profile and t.get("palette"):
        return list(t["palette"]), notes
    chosen = [t["accent"], t["accent2"]]
    for c in ad.OKABE_ITO:
        if len(chosen) >= 8:
            break
        if ad.contrast_ratio(c, t["bg"]) < 3.0:
            continue
        if any(ad.cvd_delta_e(c, x, None) < 20 for x in chosen):
            continue
        chosen.append(c)
    # Andra varvet: mörka/ljusa de Okabe–Ito-färger som saknar kontrast, och tillåt något mindre färgavstånd,
    # så att temat får minst sex datafärger.
    for min_de in (20, 12):
        for c in ad.OKABE_ITO:
            if len(chosen) >= 6:
                break
            c2 = _ensure_contrast(c, t["bg"], 3.0)
            if c2.upper() in (x.upper() for x in chosen) or any(ad.cvd_delta_e(c2, x, None) < min_de for x in chosen):
                continue
            chosen.append(c2)
            if c2.upper() != c.upper():
                notes.append(f"Okabe–Ito-färgen {c} justerades till {c2} för att klara 3:1 mot bakgrunden.")
    notes.append("Datafärgerna är designuttryckets accentfärger följda av Okabe–Ito-färger som klarar 3:1 mot bakgrunden.")
    return chosen, notes


def build_theme(expression: str = "institutionell", profile: dict | None = None, spec: dict | None = None) -> tuple[dict, list[str]]:
    """Bygger temat. Returnerar (tema, noteringar)."""
    spec = spec or {}
    t = ad.theme(expression, profile)
    notes: list[str] = []
    bg, text, muted = t["bg"], t["text"], t["muted"]
    dark = ad.relative_luminance(bg) < 0.4
    charts = (profile or {}).get("charts", {})

    data_colors, n = _data_colors(t, bool(profile))
    notes += n
    seq = ad.sequential(5, t.get("sequential_base", t["accent"]), method="mix") if not dark else \
        list(reversed(ad.sequential(5, t["accent"], method="mix")))
    div = (profile or {}).get("diverging") or {}

    sentiment = {k: _ensure_contrast(spec.get(k, v), bg, 3.0) for k, v in SENTIMENT.items()}
    for k in SENTIMENT:
        if k in spec and sentiment[k] != spec[k]:
            notes.append(f"{k}: {spec[k]} justerad till {sentiment[k]} för att nå 3:1 mot bakgrunden.")

    name = spec.get("name") or (f"{(profile or {}).get('name')} – Power BI" if profile else f"Skillverket {expression}")
    if profile and profile.get("fictional"):
        name += " (fiktiv)"

    grid = charts.get("gridlines") or ad.mix(bg, text, 0.13)
    sizes = {"datadriven": (32, 10), "vetenskaplig": (28, 10), "minimalistisk": (40, 11), "pedagogisk": (32, 11),
             "redaktionell": (36, 11), "illustrativ": (34, 11), "kreativ": (40, 11), "cinematisk": (40, 11),
             "institutionell": (32, 10)}
    callout, label = sizes.get(expression, (32, 10))
    callout = spec.get("callout_size", callout)
    label = spec.get("label_size", label)
    fh, fb = t["font_heading"], t["font_body"]

    theme = {
        "name": name,
        "dataColors": data_colors,
        "foreground": text,
        "firstLevelElements": text,
        "secondLevelElements": muted,
        "thirdLevelElements": grid,
        "fourthLevelElements": ad.mix(muted, bg, 0.35),
        "background": bg,
        "secondaryBackground": ad.mix(bg, text, 0.25),
        "tableAccent": t["accent"],
        "hyperlink": (profile or {}).get("colors", {}).get("link") or _ensure_contrast(t["accent"], bg, 4.5),
        "visitedHyperlink": _ensure_contrast(ad.mix(t["accent"], "#6A1B9A", 0.5), bg, 4.5),
        "good": sentiment["good"], "neutral": sentiment["neutral"], "bad": sentiment["bad"],
        "minimum": div.get("low") or seq[0],
        "center": div.get("mid") or seq[2],
        "maximum": div.get("high") or seq[-1],
        "null": ad.NEUTRAL["missing"],
        "textClasses": {
            "callout": {"fontSize": callout, "fontFace": fh, "color": text},
            "title": {"fontSize": 12, "fontFace": fh, "color": text},
            "largeTitle": {"fontSize": 14, "fontFace": fh, "color": text},
            "header": {"fontSize": 12, "fontFace": fh, "color": text},
            "label": {"fontSize": label, "fontFace": fb, "color": text},
            "smallLightLabel": {"fontSize": max(9, label - 1), "fontFace": fb, "color": muted},
            "lightLabel": {"fontSize": label, "fontFace": fb, "color": muted},
        },
        "visualStyles": {
            "*": {"*": {
                "*": [{"wordWrap": True}],
                "title": [{"show": True, "fontColor": {"solid": {"color": text}}, "fontSize": 12,
                           "fontFamily": fh, "alignment": "left", "titleWrap": True}],
                "background": [{"show": True, "color": {"solid": {"color": bg}}, "transparency": 0}],
                "border": [{"show": False}],
                "dropShadow": [{"show": False}],
            }},
            "page": {"*": {
                "background": [{"color": {"solid": {"color": bg}}, "transparency": 0}],
                "outspace": [{"color": {"solid": {"color": t["panel"]}}, "transparency": 0}],
            }},
            "lineChart": {"*": {
                "lineStyles": [{"showMarker": True, "strokeWidth": 2}],
                "valueAxis": [{"gridlineShow": True, "gridlineStyle": "dotted"}],
            }},
            "clusteredColumnChart": {"*": {"valueAxis": [{"gridlineStyle": "dotted"}]}},
            "clusteredBarChart": {"*": {"valueAxis": [{"gridlineStyle": "dotted"}]}},
        },
    }
    if spec.get("dataColors"):
        theme["dataColors"] = spec["dataColors"]
    for k, v in spec.get("extra", {}).items():  # avancerat: egna fält enligt schemat
        theme[k] = v
    for font in {fh, fb}:
        if font not in COMMON_FONTS:
            notes.append(f"Typsnittet '{font}' är inte ett av de vanliga Windows-typsnitten. Det visas bara för läsare "
                         "som har det installerat eller om Power BI erbjuder det – annars ersätts det. Kontrollera i Power BI.")
    if dark:
        notes.append("Mörk bakgrund: kontrollera etiketter, rutnät och utskrift/export till PDF och PowerPoint i Power BI.")
    return theme, notes


# ------------------------------------------------------------------ kontroll

def structural_errors(theme: dict) -> list[str]:
    """Strukturkontroll mot de fält som finns i Microsofts temaschema 2.160 (utan externa bibliotek)."""
    err = []
    if not isinstance(theme, dict):
        return ["Temat måste vara ett JSON-objekt."]
    if not isinstance(theme.get("name"), str) or not theme.get("name"):
        err.append("Fältet 'name' saknas (det enda obligatoriska fältet).")
    for k in theme:
        if k not in TOP_LEVEL:
            err.append(f"Okänt toppnivåfält '{k}' – Power BI avvisar teman med fält som schemat inte känner till.")
    for k in COLOR_FIELDS & set(theme):
        if not (isinstance(theme[k], str) and COLOR_RE.match(theme[k])):
            err.append(f"'{k}' ska vara en färg som #RGB, #RRGGBB eller #RRGGBBAA (är {theme[k]!r}).")
    dc = theme.get("dataColors")
    if dc is not None:
        if not isinstance(dc, list):
            err.append("'dataColors' ska vara en lista.")
        else:
            err += [f"dataColors[{i}] är ingen giltig färg: {c!r}" for i, c in enumerate(dc)
                    if not (isinstance(c, str) and COLOR_RE.match(c))]
    tc = theme.get("textClasses", {})
    if not isinstance(tc, dict):
        err.append("'textClasses' ska vara ett objekt.")
        tc = {}
    for cls, props in tc.items():
        if cls not in TEXT_CLASSES:
            err.append(f"Okänd textklass '{cls}'. Tillåtna: {', '.join(sorted(TEXT_CLASSES))}.")
            continue
        for p, v in props.items():
            if p not in TEXT_PROPS:
                err.append(f"textClasses.{cls}: okänd egenskap '{p}'.")
            elif p == "fontSize" and not (isinstance(v, (int, float)) and 8 <= v <= 60):
                err.append(f"textClasses.{cls}.fontSize ska vara ett tal 8–60 (är {v!r}).")
            elif p == "color" and not (isinstance(v, str) and COLOR_RE.match(v)):
                err.append(f"textClasses.{cls}.color är ingen giltig färg: {v!r}")
    vs = theme.get("visualStyles", {})
    if not isinstance(vs, dict):
        err.append("'visualStyles' ska vara ett objekt: visual → stilförval → kort → lista av objekt.")
    else:
        for vis, presets in vs.items():
            if not isinstance(presets, dict):
                err.append(f"visualStyles.{vis} ska vara ett objekt med stilförval (t.ex. \"*\").")
                continue
            for pre, cards in presets.items():
                if not isinstance(cards, dict):
                    err.append(f"visualStyles.{vis}.{pre} ska vara ett objekt med kort.")
                    continue
                for card, lst in cards.items():
                    if not (isinstance(lst, list) and all(isinstance(x, dict) for x in lst)):
                        err.append(f"visualStyles.{vis}.{pre}.{card} ska vara en lista av objekt.")
    return err


def contrast_report(theme: dict) -> tuple[list[dict], list[str]]:
    """Kontrasttabell (WCAG 2.2) och varningar."""
    bg = theme.get("background", "#FFFFFF")
    rows, warn = [], []

    def check(label, fg, minimum, kind):
        if not fg or not COLOR_RE.match(fg) or len(fg) == 9:
            return
        r = ad.contrast_ratio(fg, bg)
        ok = r >= minimum
        rows.append({"element": label, "farg": fg, "kontrast": r, "krav": minimum, "typ": kind, "ok": ok})
        if not ok:
            warn.append(f"{label} {fg}: kontrast {ad.fmt_number(r, 2)}:1 mot bakgrunden, krav {ad.fmt_number(minimum, 1)}:1 ({kind}).")

    check("Primär text (firstLevelElements)", theme.get("firstLevelElements") or theme.get("foreground"), 4.5, "text")
    check("Sekundär text, axlar, förklaringar (secondLevelElements)", theme.get("secondLevelElements"), 4.5, "text")
    for cls, p in theme.get("textClasses", {}).items():
        if "color" in p:
            check(f"Textklass {cls}", p["color"], 3.0 if p.get("fontSize", 10) >= 18 else 4.5, "text")
    check("Länk (hyperlink)", theme.get("hyperlink"), 4.5, "text")
    check("Tabellaccent (tableAccent)", theme.get("tableAccent"), 3.0, "grafik")
    for k in ("good", "neutral", "bad"):
        check(f"Status {k}", theme.get(k), 3.0, "grafik")
    for i, c in enumerate(theme.get("dataColors", [])[:8]):
        check(f"Datafärg {i + 1}", c, 3.0, "grafik")
    dc = [c for c in theme.get("dataColors", [])[:6] if COLOR_RE.match(c) and len(c) == 7]
    for a, b, kind, de in ad.confusable_pairs(dc):
        warn.append(f"Datafärgerna {a} och {b} kan förväxlas vid nedsatt färgseende ({kind}, ΔE {ad.fmt_number(de, 1)}). "
                    "Använd direktetiketter, markörer eller olika linjestilar.")
    if theme.get("good") and theme.get("bad") and ad.confusable_pairs([theme["good"], theme["bad"]]):
        warn.append("Statusfärgerna good och bad kan förväxlas vid nedsatt färgseende – visa alltid status med ikon eller text också.")
    return rows, warn


def schema_errors(theme: dict, schema_path: str) -> list[str] | None:
    """Validering mot Microsofts fullständiga schema om jsonschema finns. None = kunde inte köras."""
    try:
        import jsonschema  # valfritt beroende, finns inte i Copilots sandlåda
    except ImportError:
        return None
    schema = json.loads(Path(schema_path).read_text(encoding="utf-8"))
    v = jsonschema.Draft7Validator(schema)
    return [f"{'/'.join(map(str, e.absolute_path)) or '(rot)'}: {e.message[:200]}" for e in v.iter_errors(theme)]


# ------------------------------------------------------------------ förhandsvisning

def preview_html(theme: dict, rows: list[dict], warns: list[str], notes: list[str], source_label: str) -> str:
    bg, fg = theme["background"], theme["firstLevelElements"]
    muted, grid = theme["secondLevelElements"], theme["thirdLevelElements"]
    dc = theme["dataColors"]
    tc = theme["textClasses"]
    out = theme["visualStyles"]["page"]["*"]["outspace"][0]["color"]["solid"]["color"]
    fh = tc["title"]["fontFace"]
    fb = tc["label"]["fontFace"]
    e = html.escape

    def kpi(label, value, delta, status):
        col = theme[status]
        icon = {"good": "▲", "bad": "▼", "neutral": "●"}[status]
        word = {"good": "bättre än målet", "bad": "sämre än målet", "neutral": "nära målet"}[status]
        return (f'<div class="card"><div class="lbl">{e(label)}</div><div class="val">{e(value)}</div>'
                f'<div class="delta" style="color:{col}">{icon} {e(delta)} <span class="sr">{word}</span></div></div>')

    # Stapeldiagram och linjediagram med fiktiva formvärden (inga verkliga data)
    bars = [62, 48, 75, 55, 68]
    w, h = 460, 210
    bw = 56
    bar_svg = "".join(
        f'<rect x="{40 + i * 82}" y="{h - 30 - v * 2.2:.0f}" width="{bw}" height="{v * 2.2:.0f}" fill="{dc[0]}"/>'
        f'<text x="{40 + i * 82 + bw / 2}" y="{h - 12}" text-anchor="middle" class="ax">Enhet {chr(65 + i)}</text>'
        for i, v in enumerate(bars))
    gl = "".join(f'<line x1="30" x2="{w - 10}" y1="{h - 30 - k * 44}" y2="{h - 30 - k * 44}" stroke="{grid}" stroke-dasharray="2 3"/>' for k in range(1, 4))
    series = [[30, 34, 33, 38, 41, 40, 44], [26, 27, 30, 29, 31, 33, 32]]
    lines = ""
    for si, s in enumerate(series):
        pts = " ".join(f"{40 + i * 66},{h - 30 - (v - 20) * 6:.0f}" for i, v in enumerate(s))
        lines += f'<polyline points="{pts}" fill="none" stroke="{dc[si]}" stroke-width="2.5"/>'
        mk = ("circle", "rect")[si]
        for i, v in enumerate(s):
            x, y = 40 + i * 66, h - 30 - (v - 20) * 6
            lines += (f'<circle cx="{x}" cy="{y:.0f}" r="4" fill="{dc[si]}"/>' if mk == "circle"
                      else f'<rect x="{x - 4}" y="{y - 4:.0f}" width="8" height="8" fill="{dc[si]}"/>')
        lines += f'<text x="{40 + 6 * 66 + 8}" y="{h - 30 - (s[-1] - 20) * 6 + 4:.0f}" class="ax" fill="{dc[si]}">{("Kommunen", "Riket")[si]}</text>'

    swatches = "".join(f'<div class="sw"><span style="background:{c}"></span><code>{c}</code></div>' for c in dc)
    struct = [("background", "Bakgrund"), ("firstLevelElements", "Primär text"), ("secondLevelElements", "Sekundär text"),
              ("thirdLevelElements", "Rutnät"), ("fourthLevelElements", "Dämpade element"), ("secondaryBackground", "Sekundär bakgrund"),
              ("tableAccent", "Tabellaccent"), ("good", "Status bra"), ("neutral", "Status neutral"), ("bad", "Status dåligt"),
              ("minimum", "Gradient min"), ("center", "Gradient mitt"), ("maximum", "Gradient max"), ("null", "Saknat värde")]
    struct_html = "".join(f'<div class="sw"><span style="background:{theme[k]}"></span><code>{k}</code><small>{v}</small></div>'
                          for k, v in struct if k in theme)
    rows_html = "".join(
        f'<tr><td>{e(r["element"])}</td><td><span class="dot" style="background:{r["farg"]}"></span>{r["farg"]}</td>'
        f'<td class="num">{ad.fmt_number(r["kontrast"], 2)}:1</td><td class="num">{ad.fmt_number(r["krav"], 1)}:1</td>'
        f'<td>{"✓ klarar" if r["ok"] else "✗ under kravet"}</td></tr>' for r in rows)
    warn_html = "".join(f"<li>{e(x)}</li>" for x in warns) or "<li>Inga kontrastvarningar.</li>"
    note_html = "".join(f"<li>{e(x)}</li>" for x in notes)
    return f"""<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><title>Temaförhandsvisning – {e(theme['name'])}</title>
<style>
body{{margin:0;background:{out};font-family:'{fb}',system-ui,sans-serif;color:{fg}}}
.wrap{{max-width:1240px;margin:0 auto;padding:28px 32px 48px}}
h1{{font-family:'{fh}',serif;font-size:28px;margin:0 0 4px}} .meta{{color:{muted};font-size:14px;margin:0 0 22px}}
.page{{background:{bg};border:1px solid {grid};padding:22px 24px;display:grid;grid-template-columns:repeat(12,1fr);gap:14px}}
.ptitle{{grid-column:1/-1;display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid {theme['tableAccent']};padding-bottom:8px}}
.ptitle h2{{font-family:'{fh}',serif;font-size:22px;margin:0}} .ptitle span{{color:{muted};font-size:12px}}
.slicer{{grid-column:1/-1;display:flex;gap:10px}} .slicer div{{border:1px solid {theme['secondaryBackground']};padding:5px 12px;font-size:12px;color:{muted}}}
.card{{grid-column:span 3;border:1px solid {grid};padding:12px 14px}} .lbl{{font-size:12px;color:{muted}}}
.val{{font-family:'{fh}',serif;font-size:{tc['callout']['fontSize']}px;line-height:1.15;margin:4px 0}} .delta{{font-size:12px;font-weight:600}}
.sr{{font-weight:400;color:{muted}}}
.vis{{grid-column:span 6;border:1px solid {grid};padding:10px 12px}} .vis h3{{font-family:'{fh}',serif;font-size:{tc['title']['fontSize'] + 2}px;margin:0 0 6px;font-weight:600}}
.ax{{font-size:11px;fill:{muted}}}
table.t{{grid-column:1/-1;border-collapse:collapse;font-size:12px}} .t th{{text-align:left;border-bottom:2px solid {theme['tableAccent']};padding:6px}}
.t td{{border-bottom:1px solid {grid};padding:6px}} .t th.num,.num{{text-align:right;font-variant-numeric:tabular-nums}}
.src{{grid-column:1/-1;font-size:11px;color:{muted}}}
section{{margin-top:28px;background:#fff;color:#1A1A1A;padding:18px 22px;border:1px solid #ddd}} section h2{{font-size:18px;margin:0 0 10px}}
.sws{{display:flex;flex-wrap:wrap;gap:12px}} .sw{{display:flex;flex-direction:column;width:132px;font-size:10.5px;overflow-wrap:anywhere}}
.sw span{{height:42px;border:1px solid #ccc}} .sw code{{margin-top:4px}} .sw small{{color:#555}}
.dot{{display:inline-block;width:12px;height:12px;border:1px solid #999;margin-right:6px;vertical-align:-2px}}
section table{{border-collapse:collapse;font-size:13px;width:100%}} section td,section th{{border-bottom:1px solid #e3e3e3;padding:5px 8px;text-align:left}}
ul{{margin:6px 0 0 18px;padding:0;font-size:13px}}
</style></head><body><div class="wrap">
<h1>{e(theme['name'])}</h1>
<p class="meta">Förhandsvisning av ett Power BI-rapporttema – {e(source_label)}. Skiss i webbläsaren, inte Power BI:s egen rendering. Siffrorna är formvärden utan verklig källa.</p>
<div class="page" role="img" aria-label="Exempelsida som visar temat med nyckeltal, stapeldiagram, linjediagram och tabell">
 <div class="ptitle"><h2>Hemtjänst – översikt (exempelsida)</h2><span>Senast uppdaterad: exempel</span></div>
 <div class="slicer"><div>År ▾</div><div>Enhet ▾</div><div>Insats ▾</div></div>
 {kpi('Nöjdhet, andel', '87 %', '+2 procentenheter', 'good')}
 {kpi('Personalkontinuitet, antal', '14', '+1 mot mål 12', 'bad')}
 {kpi('Utförd tid, andel', '96 %', '±0', 'neutral')}
 {kpi('Väntetid, dagar', '9', '−3 dagar', 'good')}
 <div class="vis"><h3>Andel per enhet</h3><svg viewBox="0 0 {w} {h}" width="100%">{gl}<line x1="30" x2="{w - 10}" y1="{h - 30}" y2="{h - 30}" stroke="{muted}"/>{bar_svg}</svg></div>
 <div class="vis"><h3>Utveckling jämfört med riket</h3><svg viewBox="0 0 {w + 60} {h}" width="100%">{gl}<line x1="30" x2="{w - 10}" y1="{h - 30}" y2="{h - 30}" stroke="{muted}"/>{lines}</svg></div>
 <table class="t"><thead><tr><th>Enhet</th><th class="num">Andel</th><th class="num">Förändring</th><th>Status</th></tr></thead>
 <tbody><tr><td>Enhet A</td><td class="num">62 %</td><td class="num">+3</td><td style="color:{theme['good']}">▲ Bättre</td></tr>
 <tr><td>Enhet B</td><td class="num">48 %</td><td class="num">−4</td><td style="color:{theme['bad']}">▼ Sämre</td></tr></tbody></table>
 <div class="src">Källa: formvärden för förhandsvisning (fiktiva). Status visas med symbol och ord, inte bara färg.</div>
</div>
<section><h2>Datafärger (dataColors)</h2><div class="sws">{swatches}</div></section>
<section><h2>Strukturfärger och status</h2><div class="sws">{struct_html}</div></section>
<section><h2>Kontrast enligt WCAG 2.2 mot bakgrunden {bg}</h2><table><thead><tr><th>Element</th><th>Färg</th><th>Kontrast</th><th>Krav</th><th>Resultat</th></tr></thead><tbody>{rows_html}</tbody></table>
<h2 style="margin-top:16px">Varningar</h2><ul>{warn_html}</ul><h2 style="margin-top:16px">Noteringar</h2><ul>{note_html}</ul></section>
<section><h2>Använd temat</h2><ul><li>Power BI Desktop: Design (Visa) &gt; Teman &gt; Bläddra efter teman / Importera tema, välj JSON-filen.</li>
<li>Power BI-tjänsten: Visa &gt; Tema &gt; Importera tema i redigeringsläget.</li>
<li>Visuella element som formaterats manuellt behåller sin formatering tills de återställs till standard.</li></ul></section>
</div></body></html>"""


# ------------------------------------------------------------------ CLI

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Skapar och kontrollerar rapportteman (.json) för Power BI.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("skapa", help="skapa ett tema från ett designuttryck och/eller en grafisk profil")
    s.add_argument("--uttryck", default="institutionell", choices=list(ad.EXPRESSIONS), help="designuttryck (standard institutionell)")
    s.add_argument("--profil", help="grafisk profil i JSON (formatet i skillen grafisk-profil)")
    s.add_argument("--spec", help="JSON med tillägg: name, dataColors, good/neutral/bad, callout_size, label_size, extra")
    s.add_argument("--ut", required=True, help="utfil (.json)")
    s.add_argument("--forhandsvisning", help="skriv också en HTML-förhandsvisning")
    s.add_argument("--schema", help="Microsofts reportThemeSchema-*.json för full validering (kräver jsonschema)")
    k = sub.add_parser("kontrollera", help="kontrollera struktur och kontrast i ett befintligt tema")
    k.add_argument("tema")
    k.add_argument("--schema")
    k.add_argument("--forhandsvisning")
    a = ap.parse_args(argv)

    notes: list[str] = []
    if a.cmd == "skapa":
        profile = ad.load_profile(a.profil) if a.profil else None
        spec = json.loads(Path(a.spec).read_text(encoding="utf-8")) if a.spec else None
        theme, notes = build_theme(a.uttryck, profile, spec)
        label = f"grafisk profil {profile.get('name')}" if profile else f"designuttrycket {a.uttryck}"
    else:
        theme = json.loads(Path(a.tema).read_text(encoding="utf-8"))
        label = f"kontroll av {Path(a.tema).name}"

    errors = structural_errors(theme)
    rows, warns = contrast_report(theme) if not errors else ([], [])
    if a.schema:
        se = schema_errors(theme, a.schema)
        if se is None:
            print("OBS: biblioteket jsonschema saknas – endast den inbyggda strukturkontrollen kördes.")
        else:
            errors += [f"Schema: {x}" for x in se]
            print(f"Validerad mot {Path(a.schema).name}: {len(se)} fel.")

    for x in errors:
        print(f"FEL: {x}")
    for x in warns:
        print(f"VARNING: {x}")
    for x in notes:
        print(f"OBS: {x}")
    if errors:
        print("Temat har fel och skrevs inte." if a.cmd == "skapa" else "Temat har fel.")
        return 1
    if a.cmd == "skapa":
        Path(a.ut).parent.mkdir(parents=True, exist_ok=True)
        Path(a.ut).write_text(json.dumps(theme, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Skrev {a.ut}: tema '{theme['name']}', {len(theme['dataColors'])} datafärger, "
              f"{len(theme['textClasses'])} textklasser, strukturkontroll mot schema {SCHEMA_VERSION} utan fel.")
    else:
        print(f"{a.tema}: strukturkontroll utan fel, {len(warns)} kontrastvarningar.")
    if a.forhandsvisning:
        if "visualStyles" not in theme or "page" not in theme.get("visualStyles", {}):
            print("OBS: förhandsvisningen kräver ett tema skapat av detta skript – hoppar över.")
        else:
            Path(a.forhandsvisning).write_text(preview_html(theme, rows, warns, notes, label), encoding="utf-8")
            print(f"Skrev förhandsvisning {a.forhandsvisning}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

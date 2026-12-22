#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Rapportskiss (wireframe) för en Power BI-rapport från en rapportspecifikation i JSON.

Ritar varje sida som SVG i 16:9 (1280 × 720, Power BI:s standardstorlek) på ett 12-kolumnsrutnät och
gör en HTML-översikt med alla sidor, visuella element, mått, alt-texter, tabbordning och en granskning:
överlapp, element utanför sidan, saknad alt-text, alt-text över 250 tecken, saknade rubriker,
dubbel tabbordning, utsnitt som flyttar mellan sidor och för många visuella element per sida.

Skissen är till för granskning innan rapporten byggs – den innehåller inga data.

Exempel:
    python rapportskiss.py spec.json --html skiss.html --svg-mapp sidor/
    python rapportskiss.py --exempel > spec.json

Specifikationens fält beskrivs i references/rapportspecifikation.md och templates/rapportspecifikation.json.
Endast Pythons standardbibliotek och skillverket_design. Inga nätverksanrop. Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    import skillverket_design as ad  # noqa: E402
except ImportError:
    for _p in Path(__file__).resolve().parents:
        if (_p / "shared" / "scripts" / "skillverket_design.py").exists():
            sys.path.insert(0, str(_p / "shared" / "scripts"))
            break
    import skillverket_design as ad  # noqa: E402

PAGE_W, PAGE_H = 1280, 720
MARGIN, GUTTER, ROWS = 24, 12, 12
DATA_TYPES = {"kort", "kpi", "stapel", "liggande_stapel", "linje", "kombination", "tabell", "matris", "karta",
              "punkt", "ring", "vattenfall", "berattelse"}
ALL_TYPES = DATA_TYPES | {"textruta", "utsnitt", "knapp", "sidnavigering", "bild", "form"}
TYPE_SV = {"kort": "Kort", "kpi": "KPI", "stapel": "Stående stapeldiagram", "liggande_stapel": "Liggande stapeldiagram",
           "linje": "Linjediagram", "kombination": "Kombinerat diagram", "tabell": "Tabell", "matris": "Matris",
           "karta": "Karta", "punkt": "Punktdiagram", "ring": "Ringdiagram", "vattenfall": "Vattenfallsdiagram",
           "berattelse": "Sammanfattning (text)", "textruta": "Textruta", "utsnitt": "Utsnitt", "knapp": "Knapp",
           "sidnavigering": "Sidnavigering", "bild": "Bild", "form": "Form"}
MAX_VISUALS = 10  # Skillverkets tumregel; Microsoft rekommenderar att begränsa antalet utan att ange en siffra

EXAMPLE = {
    "titel": "Exempelrapport", "fiktiv": True, "uttryck": "datadriven",
    "sidor": [{"namn": "Översikt", "fraga": "Hur går det just nu?", "visuals": [
        {"id": "rubrik", "typ": "textruta", "titel": "Översikt", "kol": 0, "rad": 0, "bredd": 9, "hojd": 1,
         "alttext": "Sidrubrik: Översikt"},
        {"id": "ar", "typ": "utsnitt", "titel": "År", "kol": 9, "rad": 0, "bredd": 3, "hojd": 1, "alttext": "Utsnitt för år"},
        {"id": "kpi1", "typ": "kort", "titel": "Andel utförd tid", "matt": ["Andel utförd tid"], "kol": 0, "rad": 1,
         "bredd": 3, "hojd": 2, "alttext": "Andel utförd tid jämfört med målet."}]}]}


def theme_from_spec(spec: dict, base: Path | None) -> dict:
    prof = None
    if spec.get("profil"):
        p = Path(spec["profil"])
        if not p.is_absolute() and base:
            p = base / p
        prof = ad.load_profile(p)
    return ad.theme(spec.get("uttryck", "datadriven"), prof)


def layout(v: dict, page_w: int = PAGE_W, page_h: int = PAGE_H) -> tuple[float, float, float, float]:
    """Pixelposition (x, y, bredd, höjd) för ett element i rutnätsenheter (12 kolumner × 12 rader)."""
    cw = (page_w - 2 * MARGIN - GUTTER * 11) / 12
    rh = (page_h - 2 * MARGIN - GUTTER * (ROWS - 1)) / ROWS
    x = MARGIN + v["kol"] * (cw + GUTTER)
    y = MARGIN + v["rad"] * (rh + GUTTER)
    w = v["bredd"] * cw + (v["bredd"] - 1) * GUTTER
    h = v["hojd"] * rh + (v["hojd"] - 1) * GUTTER
    return round(x, 1), round(y, 1), round(w, 1), round(h, 1)


def tab_order(page: dict) -> list[dict]:
    """Element i tabbordning: angiven ordning först, sedan läsordning (rad, kolumn). Dekor ingår inte."""
    vis = [v for v in page.get("visuals", []) if not v.get("dekor")]
    given = sorted([v for v in vis if v.get("tabbordning")], key=lambda v: v["tabbordning"])
    rest = sorted([v for v in vis if not v.get("tabbordning")], key=lambda v: (v["rad"], v["kol"]))
    return given + rest


def review(spec: dict) -> tuple[list[str], list[str]]:
    """Returnerar (fel, varningar)."""
    errors, warns = [], []
    slicer_pos: dict[str, set] = {}
    pages = spec.get("sidor", [])
    if not pages:
        errors.append("Specifikationen saknar sidor ('sidor').")
    for p in pages:
        pn = p.get("namn", "?")
        vis = p.get("visuals", [])
        ids = [v.get("id") for v in vis]
        if len(set(ids)) != len(ids) or None in ids:
            errors.append(f"{pn}: varje element behöver ett unikt id.")
        occ: dict[tuple[int, int], str] = {}
        for v in vis:
            vid = v.get("id", "?")
            if v.get("typ") not in ALL_TYPES:
                errors.append(f"{pn}/{vid}: okänd typ '{v.get('typ')}'. Tillåtna: {', '.join(sorted(ALL_TYPES))}.")
                continue
            for k in ("kol", "rad", "bredd", "hojd"):
                if not isinstance(v.get(k), int):
                    errors.append(f"{pn}/{vid}: '{k}' saknas eller är inte ett heltal.")
                    break
            else:
                if v["kol"] < 0 or v["rad"] < 0 or v["kol"] + v["bredd"] > 12 or v["rad"] + v["hojd"] > ROWS:
                    errors.append(f"{pn}/{vid}: hamnar utanför sidan (rutnätet är 12 × {ROWS}).")
                for c in range(v["kol"], v["kol"] + v["bredd"]):
                    for r in range(v["rad"], v["rad"] + v["hojd"]):
                        if (c, r) in occ and not v.get("dekor"):
                            errors.append(f"{pn}: {vid} överlappar {occ[(c, r)]}.")
                            break
                        occ[(c, r)] = vid
                    else:
                        continue
                    break
            if not v.get("dekor"):
                alt = v.get("alttext", "")
                if not alt:
                    warns.append(f"{pn}/{vid}: alt-text saknas (krävs för alla element som bär information).")
                elif len(alt) > 250:
                    errors.append(f"{pn}/{vid}: alt-texten är {len(alt)} tecken – Power BI tillåter högst 250.")
            if v["typ"] in DATA_TYPES and not v.get("titel"):
                warns.append(f"{pn}/{vid}: rubrik saknas på ett diagram – skärmläsare läser rubriken först.")
            if v["typ"] in DATA_TYPES and not v.get("matt") and v["typ"] != "berattelse":
                warns.append(f"{pn}/{vid}: inga mått angivna.")
            if v["typ"] == "utsnitt":
                slicer_pos.setdefault(v.get("titel", vid), set()).add((v.get("kol"), v.get("rad"), v.get("bredd")))
            if v.get("status_med_farg") and not v.get("status_med_symbol"):
                warns.append(f"{pn}/{vid}: status visas med färg – lägg till symbol eller text (inte bara färg).")
        n_data = sum(1 for v in vis if v.get("typ") in DATA_TYPES)
        if n_data > MAX_VISUALS:
            warns.append(f"{pn}: {n_data} diagram på sidan – överväg att dela upp (färre element ger bättre läsbarhet och prestanda).")
        orders = [v["tabbordning"] for v in vis if v.get("tabbordning")]
        if len(orders) != len(set(orders)):
            errors.append(f"{pn}: samma tabbordning används flera gånger.")
        if not p.get("fraga"):
            warns.append(f"{pn}: sidan saknar en fråga som den besvarar ('fraga').")
    for name, pos in slicer_pos.items():
        if len(pos) > 1:
            warns.append(f"Utsnittet '{name}' ligger på olika platser på olika sidor – håll utsnitt på samma plats.")
    if pages and not any("om data" in p.get("namn", "").lower() or p.get("typ") == "om_data" for p in pages):
        warns.append("Rapporten saknar en sida 'Om data' med källor, definitioner, uppdatering och kontakt.")
    return errors, warns


# ------------------------------------------------------------------ SVG

def _glyph(v: dict, x: float, y: float, w: float, h: float, t: dict) -> str:
    acc, acc2, mut = t["accent"], t["accent2"], t["muted"]
    light = ad.mix(acc, "#FFFFFF", 0.55)
    typ = v["typ"]
    top = y + 34
    ih = max(10, h - 44)
    iw = w - 24
    gx = x + 12
    s = []
    if typ in ("kort", "kpi"):
        fs = min(40, ih * 0.55)
        s.append(f'<text x="{gx}" y="{top + fs}" font-size="{fs:.0f}" fill="{acc}" font-weight="600">123</text>')
        if typ == "kpi" or v.get("jamforelse"):
            s.append(f'<text x="{gx}" y="{top + fs + 18}" font-size="12" fill="{mut}">▲ jämförelse</text>')
    elif typ in ("stapel", "vattenfall"):
        ih -= 14
        n = 6
        bw = iw / n * 0.6
        for i in range(n):
            bh = ih * (0.35 + 0.1 * ((i * 7) % 6))
            s.append(f'<rect x="{gx + i * iw / n + 4:.1f}" y="{top + ih - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{acc if i != 3 else light}"/>')
    elif typ == "liggande_stapel":
        n = max(3, min(8, int(ih // 22)))
        for i in range(n):
            bl = iw * (0.9 - 0.1 * i)
            s.append(f'<rect x="{gx + 60}" y="{top + i * ih / n:.1f}" width="{max(10, bl - 60):.1f}" height="{ih / n * 0.6:.1f}" fill="{acc}"/>')
            s.append(f'<rect x="{gx}" y="{top + i * ih / n + ih / n * 0.2:.1f}" width="46" height="5" fill="{ad.mix(mut, "#FFFFFF", 0.6)}"/>')
    elif typ in ("linje", "kombination"):
        if typ == "kombination":
            for i in range(7):
                bh = ih * (0.3 + 0.08 * (i % 4))
                s.append(f'<rect x="{gx + i * iw / 7 + 4:.1f}" y="{top + ih - bh:.1f}" width="{iw / 7 * 0.55:.1f}" height="{bh:.1f}" fill="{light}"/>')
        for k, col in enumerate((acc, acc2)):
            xy = [(gx + i * iw / 7, top + ih * (0.55 - 0.05 * i + 0.12 * k + 0.06 * ((i + k) % 2))) for i in range(8)]
            pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in xy)
            s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>')
            for a, b in xy:  # markörer: olika form per serie, inte bara färg
                s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="{col}"/>' if k == 0 else
                         f'<rect x="{a - 4:.1f}" y="{b - 4:.1f}" width="8" height="8" fill="{col}"/>')
    elif typ in ("tabell", "matris"):
        ih = ih - 14
        rows = max(3, min(10, int(ih // 20)))
        for i in range(rows):
            yy = top + i * ih / rows
            s.append(f'<line x1="{gx}" x2="{gx + iw}" y1="{yy + ih / rows:.1f}" y2="{yy + ih / rows:.1f}" stroke="{ad.mix(mut, "#FFFFFF", 0.7)}"/>')
            for c in range(4):
                fill = acc if i == 0 else ad.mix(mut, "#FFFFFF", 0.55)
                s.append(f'<rect x="{gx + c * iw / 4 + 2:.1f}" y="{yy + ih / rows * 0.35:.1f}" width="{iw / 4 * (0.5 if c else 0.7):.1f}" height="5" fill="{fill}"/>')
    elif typ == "utsnitt":
        bx, bw2 = (gx + iw * 0.38, iw * 0.62 - 22) if h < 70 else (gx, iw)
        by = y + h / 2 - 12 if h < 70 else y + 34
        s.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw2:.1f}" height="24" fill="#FFFFFF" stroke="{mut}"/>')
        s.append(f'<text x="{bx + bw2 - 14:.1f}" y="{by + 16:.1f}" font-size="11" fill="{mut}">▾</text>')
        s.append(f'<text x="{bx + 8:.1f}" y="{by + 16:.1f}" font-size="11" fill="{mut}">Alla</text>')
    elif typ == "karta":
        cx, cy = gx + iw / 2, top + ih / 2
        r = min(iw, ih) / 2.4
        s.append(f'<path d="M{cx - r * .4:.0f},{cy - r:.0f} L{cx + r * .3:.0f},{cy - r * .8:.0f} L{cx + r * .5:.0f},{cy - r * .1:.0f} '
                 f'L{cx + r * .2:.0f},{cy + r * .9:.0f} L{cx - r * .3:.0f},{cy + r:.0f} L{cx - r * .55:.0f},{cy + r * .2:.0f} Z" '
                 f'fill="{light}" stroke="{acc}"/>')
    elif typ == "punkt":
        for i in range(14):
            s.append(f'<circle cx="{gx + 10 + (i * 37) % max(20, iw - 20):.1f}" cy="{top + ih - 8 - (i * 53) % max(20, ih - 16):.1f}" r="4" fill="{acc}"/>')
    elif typ == "ring":
        cx, cy, r = gx + iw / 2, top + ih / 2, min(iw, ih) / 2.6
        s.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="none" stroke="{acc}" stroke-width="{r / 2.5:.0f}" stroke-dasharray="{r * 4:.0f} {r * 6:.0f}"/>')
        s.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="none" stroke="{light}" stroke-width="{r / 2.5:.0f}" stroke-dasharray="0 {r * 4:.0f} {r * 3:.0f} 99"/>')
    elif typ in ("textruta", "berattelse"):
        if typ == "berattelse" or h > 80:
            for i in range(min(6, int(ih // 16))):
                s.append(f'<rect x="{gx}" y="{top + i * 16:.1f}" width="{iw * (0.95 - 0.12 * (i % 3)):.1f}" height="6" fill="{ad.mix(mut, "#FFFFFF", 0.55)}"/>')
    elif typ in ("knapp", "sidnavigering"):
        n = 1 if typ == "knapp" else 4
        bw = (iw - 8 * (n - 1)) / n
        for i in range(n):
            s.append(f'<rect x="{gx + i * (bw + 8):.1f}" y="{y + h / 2 - 12:.1f}" width="{bw:.1f}" height="24" rx="3" fill="{light if i else acc}"/>')
    elif typ in ("bild", "form"):
        s.append(f'<line x1="{x}" y1="{y}" x2="{x + w}" y2="{y + h}" stroke="{ad.mix(mut, "#FFFFFF", 0.6)}"/>'
                 f'<line x1="{x + w}" y1="{y}" x2="{x}" y2="{y + h}" stroke="{ad.mix(mut, "#FFFFFF", 0.6)}"/>')
    return "".join(s)


def page_svg(page: dict, spec: dict, t: dict, index: int) -> str:
    e = html.escape
    order = {v["id"]: i + 1 for i, v in enumerate(tab_order(page))}
    bg = "#FFFFFF"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PAGE_W} {PAGE_H}" width="{PAGE_W}" height="{PAGE_H}" '
           f'font-family="{e(t["font_web"])}" role="img" aria-labelledby="t{index} d{index}">',
           f'<title id="t{index}">Skiss av sidan {e(page.get("namn", ""))}</title>',
           f'<desc id="d{index}">{e(page.get("fraga", ""))} {len(page.get("visuals", []))} element.</desc>',
           f'<rect width="{PAGE_W}" height="{PAGE_H}" fill="{bg}"/>']
    # rutnät
    for c in range(12):
        x, _, w, _ = layout({"kol": c, "rad": 0, "bredd": 1, "hojd": 1})
        out.append(f'<rect x="{x}" y="{MARGIN}" width="{w}" height="{PAGE_H - 2 * MARGIN}" fill="{ad.mix(t["accent"], "#FFFFFF", 0.965)}"/>')
    for v in page.get("visuals", []):
        if v.get("typ") not in ALL_TYPES or not all(isinstance(v.get(k), int) for k in ("kol", "rad", "bredd", "hojd")):
            continue
        x, y, w, h = layout(v)
        dekor = v.get("dekor")
        stroke = ad.mix(t["muted"], "#FFFFFF", 0.45)
        dash = ' stroke-dasharray="5 4"' if dekor or v["typ"] in ("bild", "form") else ""
        fill = "#FFFFFF" if v["typ"] != "textruta" else bg
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}"{dash}/>')
        title = v.get("titel", "")
        if v["typ"] == "textruta" and h <= 80:
            fs = min(30, h * 0.5, (w - 50) / max(1, len(title) * 0.56))
            small = v.get("stil") == "liten" or title.lower().startswith(("källa", "kalla"))
            fs = min(fs, 14) if small else fs
            weight, col = ("700", t["text"]) if fs >= 18 else ("400", t["muted"])
            out.append(f'<text x="{x + 12}" y="{y + h / 2 + fs * 0.35:.1f}" font-size="{fs:.0f}" font-weight="{weight}" fill="{col}">{e(title)}</text>')
        elif v["typ"] == "utsnitt" and h < 70:
            out.append(f'<text x="{x + 12}" y="{y + h / 2 + 5:.1f}" font-size="13" font-weight="600" fill="{t["text"]}">{e(title)}</text>')
        else:
            fs = 13
            maxch = int((w - 60) / (fs * 0.55))
            ttl = title if len(title) <= maxch else title[: max(4, maxch - 1)] + "…"
            out.append(f'<text x="{x + 12}" y="{y + 22}" font-size="{fs}" font-weight="600" fill="{t["text"]}">{e(ttl)}</text>')
            if v["typ"] not in ("utsnitt", "knapp", "sidnavigering"):
                out.append(f'<text x="{x + w - 10}" y="{y + h - 8}" font-size="10" fill="{t["muted"]}" text-anchor="end">{e(TYPE_SV[v["typ"]])}</text>')
        out.append(_glyph(v, x, y, w, h, t))
        if v["id"] in order:
            out.append(f'<circle cx="{x + w - 14}" cy="{y + 14}" r="10" stroke="#FFFFFF" stroke-width="2" fill="{t["text"]}"/>'
                       f'<text x="{x + w - 14}" y="{y + 18}" font-size="11" fill="#FFFFFF" text-anchor="middle" font-weight="700">{order[v["id"]]}</text>')
        elif dekor:
            out.append(f'<text x="{x + w - 8}" y="{y + 16}" font-size="10" fill="{t["muted"]}" text-anchor="end">dekor – ej i tabbordning</text>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ HTML

def overview_html(spec: dict, t: dict, svgs: list[str], errors: list[str], warns: list[str]) -> str:
    e = html.escape
    pages_html = []
    for i, (p, svg) in enumerate(zip(spec.get("sidor", []), svgs)):
        order = tab_order(p)
        rows = []
        for n, v in enumerate(order, 1):
            rows.append(f'<tr><td class="n">{n}</td><td>{e(v.get("titel", v["id"]))}</td><td>{e(TYPE_SV.get(v.get("typ"), v.get("typ", "")))}</td>'
                        f'<td>{e(", ".join(v.get("matt", [])))}</td><td>{e(v.get("dimension", ""))}</td><td>{e(v.get("alttext", "–"))}'
                        f'<span class="len">{len(v.get("alttext", ""))}/250</span></td></tr>')
        for v in p.get("visuals", []):
            if v.get("dekor"):
                rows.append(f'<tr class="dek"><td class="n">–</td><td>{e(v.get("titel", v["id"]))}</td><td>{e(TYPE_SV.get(v.get("typ"), ""))}</td>'
                            '<td></td><td></td><td>Dekor – dold i tabbordningen, ingen alt-text</td></tr>')
        notes = "".join(f"<li>{e(x)}</li>" for x in p.get("anteckningar", []))
        pages_html.append(f"""<section class="page"><header><span class="no">Sida {i + 1}</span><h2>{e(p.get('namn', ''))}</h2>
<p class="q">Fråga: {e(p.get('fraga', '–'))}</p></header><div class="canvas">{svg}</div>
<div class="meta"><table><thead><tr><th>#</th><th>Element</th><th>Typ</th><th>Mått</th><th>Dimension</th><th>Alt-text</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
{f'<h3>Anteckningar</h3><ul>{notes}</ul>' if notes else ''}</div></section>""")
    err = "".join(f'<li class="err">{e(x)}</li>' for x in errors)
    wrn = "".join(f"<li>{e(x)}</li>" for x in warns)
    status = "Inga fel" if not errors else f"{len(errors)} fel"
    fict = '<p class="fict">Fiktivt exempel – inga verkliga data, mål eller organisationer.</p>' if spec.get("fiktiv") else ""
    meta = " · ".join(e(f"{k}: {spec[k2]}") for k, k2 in (("Målgrupp", "malgrupp"), ("Uppdatering", "uppdatering"),
                                                         ("Datakälla", "datakalla")) if spec.get(k2))
    return f"""<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><title>Rapportskiss – {e(spec.get('titel', ''))}</title>
<style>
body{{margin:0;background:#EEF1F3;color:{t['text']};font-family:{t['font_web']}}}
main{{max-width:1360px;margin:0 auto;padding:30px 36px 64px}}
h1{{font-size:30px;margin:0 0 4px}} .sub{{color:{t['muted']};margin:0 0 6px;max-width:90ch}}
.fict{{display:inline-block;background:#FFF4D6;border-left:4px solid #E3A72F;padding:6px 10px;font-size:13px;margin:6px 0}}
.summary{{display:grid;grid-template-columns:1fr 2fr;gap:18px;margin:18px 0 26px}}
.box{{background:#fff;border:1px solid #D5DADE;padding:14px 18px}} .box h3{{margin:0 0 6px;font-size:15px}}
.box ul{{margin:0;padding-left:18px;font-size:13.5px}} li.err{{color:#B3261E;font-weight:600}}
.page{{background:#fff;border:1px solid #D5DADE;margin:0 0 30px;padding:18px 22px}}
.page header{{display:flex;gap:16px;align-items:baseline;flex-wrap:wrap}} .no{{background:{t['accent']};color:{t['on_accent']};padding:2px 8px;font-size:12px;font-weight:700}}
.page h2{{margin:0;font-size:22px}} .q{{margin:0;color:{t['muted']};font-size:14px}}
.canvas{{margin:14px 0;border:1px solid #C9CFD4;box-shadow:0 1px 3px rgba(0,0,0,.08)}} .canvas svg{{display:block;width:100%;height:auto}}
table{{border-collapse:collapse;width:100%;font-size:13px}} th,td{{text-align:left;border-bottom:1px solid #E3E7EA;padding:5px 8px;vertical-align:top}}
th{{border-bottom:2px solid {t['accent']}}} td.n{{font-weight:700;width:28px}} .len{{display:block;color:{t['muted']};font-size:11px}}
tr.dek td{{color:{t['muted']}}} h3{{font-size:15px}}
</style></head><body><main>
<h1>Rapportskiss: {e(spec.get('titel', ''))}</h1>
<p class="sub">{e(spec.get('syfte', ''))}</p><p class="sub">{meta}</p>{fict}
<div class="summary"><div class="box"><h3>Granskning: {status}, {len(warns)} varningar</h3><p style="font-size:13px;margin:0">
Skissen visar layout, mått och tillgänglighet före bygget. Siffran i varje ruta är tabbordningen.</p></div>
<div class="box"><ul>{err}{wrn or '<li>Inga varningar.</li>'}</ul></div></div>
{''.join(pages_html)}
</main></body></html>"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Ritar en granskningsbar skiss (wireframe) av en Power BI-rapport.")
    ap.add_argument("spec", nargs="?", help="rapportspecifikation (JSON)")
    ap.add_argument("--html", help="utfil för översikten (.html)")
    ap.add_argument("--svg-mapp", help="mapp för en SVG per sida")
    ap.add_argument("--exempel", action="store_true", help="skriv en exempelspecifikation")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
        return 0
    if not a.spec or not (a.html or a.svg_mapp):
        ap.error("ange specifikation och --html och/eller --svg-mapp")
    sp = Path(a.spec)
    spec = json.loads(sp.read_text(encoding="utf-8"))
    t = theme_from_spec(spec, sp.parent)
    errors, warns = review(spec)
    svgs = [page_svg(p, spec, t, i) for i, p in enumerate(spec.get("sidor", []))]
    if a.svg_mapp:
        d = Path(a.svg_mapp)
        d.mkdir(parents=True, exist_ok=True)
        for i, s in enumerate(svgs, 1):
            (d / f"sida-{i:02d}.svg").write_text(s, encoding="utf-8")
    if a.html:
        Path(a.html).parent.mkdir(parents=True, exist_ok=True)
        Path(a.html).write_text(overview_html(spec, t, svgs, errors, warns), encoding="utf-8")
    for x in errors:
        print(f"FEL: {x}")
    for x in warns:
        print(f"VARNING: {x}")
    n = sum(len(p.get("visuals", [])) for p in spec.get("sidor", []))
    print(f"Skiss: {len(svgs)} sidor, {n} element, {len(errors)} fel, {len(warns)} varningar.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

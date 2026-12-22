#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger en fristående webbpresentation eller scrollytelling-sida (EN .html-fil) från en JSON-specifikation.

Två lägen:
- "bildspel": helskärmsbilder 16:9 med tangentbords- och pekstyrning, förloppsindikator, stegvis visning
  (fragment), avsnittsöversikt (O), talarvy med anteckningar och timer (S), helskärm (F), utskrift till PDF
  (en bild per sida), räknande nyckeltal och SVG-diagram byggda från data.
- "scrollytelling": en lång artikel där en klistrad (sticky) grafik byter tillstånd när textstegen
  rullar förbi (IntersectionObserver) – för datadrivna berättelser.

Allt ligger i filen: CSS, JavaScript, diagram (inline-SVG) och bilder (data-URI). Inga CDN, inga externa
typsnitt, inga nätverksanrop. Rörelse följer 'motion' i specifikationen och prefers-reduced-motion.
Tillgänglighet: semantiska rubriker, fokusmarkering, aria-live-meddelanden vid bildbyte, datatabeller
till alla diagram och kontroll av kontrast (WCAG 2.2) via skillverket_design.

Användning:
    python bygg_webbpresentation.py spec.json --out presentation.html
    python bygg_webbpresentation.py spec.json --out artikel.html --uttryck redaktionell

Endast Pythons standardbibliotek (+ skillverket_design.py i samma mapp). Skillverket, licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import math
import mimetypes
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for _p in HERE.parents:
    if (_p / "shared" / "scripts" / "skillverket_design.py").exists():
        sys.path.append(str(_p / "shared" / "scripts"))
        break
try:
    from skillverket_design import check_theme, contrast_ratio, fmt_number, load_profile, mix, readable_text, theme
except ImportError:  # pragma: no cover
    sys.exit("Fel: skillverket_design.py saknas. Den ska ligga i samma mapp som skriptet (scripts/).")

E = html.escape
WARN: list[str] = []
LAYOUTS = ["titel", "avsnitt", "punkter", "stort-tal", "nyckeltal", "diagram", "citat", "jamforelse", "tidslinje",
           "process", "bild", "sammanfattning", "avslutning"]


# ---------------------------------------------------------------- hjälp
def num(v, dec=0, unit=""):
    return fmt_number(v, dec, unit)


def nice_ticks(lo: float, hi: float, n: int = 5) -> list[float]:
    if hi == lo:
        hi = lo + 1
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min((s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw), default=raw)
    start = math.floor(lo / step) * step
    ticks = []
    v = start
    while v <= hi + step * 0.001:
        ticks.append(round(v, 10))
        v += step
    if ticks[-1] < hi:
        ticks.append(ticks[-1] + step)
    return ticks


def data_uri(path: Path) -> str | None:
    if not path.exists():
        return None
    mime = mimetypes.guess_type(path.name)[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def md_inline(text: str) -> str:
    """Escapar text och tillåter **fet** och *kursiv*."""
    s = E(str(text))
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s


# ---------------------------------------------------------------- SVG-diagram
class Chart:
    """Bygger tillgängliga SVG-diagram (stapel, liggande, linje) från data, med fasta axlar över tillstånd."""

    def __init__(self, d: dict, t: dict, w: int, h: int, font_px: int = 26):
        self.d, self.t, self.w, self.h, self.fs = d, t, w, h, font_px
        self.typ = d.get("typ", "stapel")
        if self.typ == "liggande":
            self.h = max(h, int(len(d.get("kategorier", [])) * font_px * 1.75 + font_px * 3))
        if self.typ not in {"stapel", "liggande", "linje"}:
            WARN.append(f"Diagramtypen '{self.typ}' stöds inte i webbläget – använder 'stapel'.")
            self.typ = "stapel"
        self.cats = [str(c) for c in d.get("kategorier", [])]
        self.series = d.get("serier", [])
        self.dec = int(d.get("decimaler", 0))
        self.unit = d.get("enhet_kort", "")
        self.adec = int(d.get("axel_decimaler", min(self.dec, 1)))
        vals = [v for s in self.series for v in s.get("varden", []) if v is not None]
        if not vals:
            raise ValueError("diagrammet saknar värden")
        lo = min(0, min(vals)) if self.typ != "linje" else min(vals)
        hi = max(vals)
        if d.get("min") is not None:
            lo = float(d["min"])
        if d.get("max") is not None:
            hi = float(d["max"])
        self.ticks = nice_ticks(lo, hi)
        self.lo, self.hi = self.ticks[0], self.ticks[-1]
        self.context = mix(t["bg"], t["muted"], 0.55)

    def colors(self):
        base = [self.t["accent"], self.t["accent2"]] + [c for c in self.t["palette"]]
        out = []
        for c in base:
            if all(sum((int(c[i:i + 2], 16) - int(o[i:i + 2], 16)) ** 2 for i in (1, 3, 5)) ** .5 > 90 for o in out):
                if contrast_ratio(c, self.t["bg"]) >= 3:
                    out.append(c)
        return out or [self.t["accent"]]

    def label(self, v, axis=False):
        return num(v, self.adec if axis else self.dec) + (f"\u00a0{self.unit}" if self.unit else "")

    def svg(self, markera=None, visa=None, notering=None, cid="c") -> str:
        """markera: kategorier som lyfts fram; visa: antal kategorier som syns (för stegvis berättelse)."""
        t, fs = self.t, self.fs
        marks = [str(m) for m in (markera if isinstance(markera, list) else [markera] if markera else [])]
        n_show = len(self.cats) if visa is None else max(1, min(int(visa), len(self.cats)))
        title = self.d.get("titel") or self.d.get("alt") or "Diagram"
        parts = [f'<svg class="chart chart-{self.typ}" viewBox="0 0 {self.w} {self.h}" role="img" '
                 f'aria-labelledby="{cid}-t {cid}-d" xmlns="http://www.w3.org/2000/svg">',
                 f'<title id="{cid}-t">{E(title)}</title><desc id="{cid}-d">{E(self.desc(n_show))}</desc>']
        grid = mix(t["bg"], t["text"], 0.16)
        cols = self.colors()
        if self.typ == "liggande":
            parts += self._hbar(marks, n_show, grid, cols, fs)
        else:
            parts += self._vertical(marks, n_show, grid, cols, fs, notering)
        if len(self.series) > 1:
            x = self.pl if self.typ != "liggande" else self.pl
            for i, s in enumerate(self.series):
                parts.append(f'<rect x="{x}" y="6" width="{fs * .8:.0f}" height="{fs * .8:.0f}" rx="3" fill="{cols[i % len(cols)]}"/>'
                             f'<text x="{x + fs * 1.1:.0f}" y="{fs * .8:.0f}" class="lg">{E(s.get("namn", ""))}</text>')
                x += fs * 1.4 + len(s.get("namn", "")) * fs * 0.55 + 30
        parts.append("</svg>")
        return "".join(parts)

    def desc(self, n_show):
        segs = []
        for s in self.series[:3]:
            pairs = [f"{c}: {self.label(v)}" for c, v in list(zip(self.cats, s.get("varden", [])))[:n_show] if v is not None]
            segs.append(f"{s.get('namn', '')} – " + ", ".join(pairs))
        return "; ".join(segs)

    def _vertical(self, marks, n_show, grid, cols, fs, notering):
        t = self.t
        top = fs * 2.2 if len(self.series) > 1 else fs * 1.4
        self.pl = pl = max(len(self.label(v, True)) for v in self.ticks) * fs * 0.55 + 18
        pr, pb = 30 + (fs * 4 if self.typ == "linje" else 0), fs * 2.0
        W, H = self.w - pl - pr, self.h - top - pb
        y = lambda v: top + H - (v - self.lo) / (self.hi - self.lo) * H  # noqa: E731
        out = []
        for tv in self.ticks:
            out.append(f'<line x1="{pl}" x2="{pl + W}" y1="{y(tv):.1f}" y2="{y(tv):.1f}" stroke="{grid}" stroke-width="1.5"/>'
                       f'<text x="{pl - 14}" y="{y(tv) + fs * .35:.1f}" text-anchor="end" class="ax">{E(self.label(tv, True))}</text>')
        n = len(self.cats)
        step = W / n
        every = max(1, math.ceil(n * fs * 2.6 / W)) if self.typ == "linje" else max(1, math.ceil(n * fs * 1.9 / W))
        for i, c in enumerate(self.cats):
            if (i % every == 0 and (n - 1 - i) >= every * 0.6) or i == n - 1:
                op = "" if i < n_show else ' opacity="0.35"'
                out.append(f'<text x="{pl + step * (i + .5):.1f}" y="{top + H + fs * 1.3:.1f}" text-anchor="middle" '
                           f'class="ax"{op}>{E(c)}</text>')
        if self.typ == "stapel":
            ns = len(self.series)
            bw = step * 0.66 / ns
            for si, s in enumerate(self.series):
                for i, v in enumerate(s.get("varden", [])):
                    if v is None or i >= n_show:
                        continue
                    hl = (str(self.cats[i]) in marks) if marks else True
                    col = cols[si % len(cols)] if (ns > 1 or hl) else self.context
                    x = pl + step * i + step * 0.17 + bw * si
                    y0, y1 = y(max(0, self.lo)), y(v)
                    yy, hh = min(y0, y1), abs(y1 - y0)
                    out.append(f'<rect class="bar" style="--i:{i}" x="{x:.1f}" y="{yy:.1f}" width="{bw:.1f}" height="{hh:.1f}" '
                               f'fill="{col}" rx="2"/>')
                    fits = bw >= len(self.label(v)) * fs * 0.56
                    if (self.d.get("dataetiketter", n * ns <= 14) and fits) or (marks and hl and fits):
                        out.append(f'<text x="{x + bw / 2:.1f}" y="{yy - 10:.1f}" text-anchor="middle" class="vl'
                                   f'{" hl" if marks and hl else ""}">{E(self.label(v))}</text>')
        else:
            for si, s in enumerate(self.series):
                col = cols[si % len(cols)]
                pts = [(pl + step * (i + .5), y(v)) for i, v in enumerate(s.get("varden", [])) if v is not None and i < n_show]
                if not pts:
                    continue
                d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
                if si == 0 and len(self.series) == 1:
                    area = d + f" L{pts[-1][0]:.1f},{top + H:.1f} L{pts[0][0]:.1f},{top + H:.1f} Z"
                    out.append(f'<path d="{area}" fill="{col}" opacity="0.12"/>')
                out.append(f'<path class="line" d="{d}" fill="none" stroke="{col}" stroke-width="{6 if si == 0 else 4}" '
                           f'stroke-linejoin="round" stroke-linecap="round" pathLength="1"/>')
                for i, (px, py) in enumerate(pts):
                    big = i == len(pts) - 1 or (self.cats[i] in marks)
                    if not big and len(self.cats) > 20:
                        continue
                    out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{9 if big else 5}" fill="{col}" stroke="{t["bg"]}" stroke-width="3"/>')
                lx, ly = pts[-1]
                v_last = [v for v in s.get("varden", [])[:n_show] if v is not None][-1]
                out.append(f'<text x="{lx + 18:.1f}" y="{ly + fs * .35:.1f}" class="vl hl">{E(self.label(v_last))}</text>')
        if notering and notering.get("kategori") in self.cats:
            i = self.cats.index(notering["kategori"])
            if i < n_show:
                nx = pl + step * (i + .5)
                out.append(f'<line x1="{nx:.1f}" x2="{nx:.1f}" y1="{top}" y2="{top + H}" stroke="{t["text"]}" '
                           f'stroke-dasharray="6 8" stroke-width="2" opacity="0.7"/>'
                           f'<text x="{nx - 14:.1f}" y="{top + fs:.1f}" text-anchor="end" class="note">{E(notering.get("text", ""))}</text>')
        return out

    def _hbar(self, marks, n_show, grid, cols, fs):
        t = self.t
        top = fs * 2.2 if len(self.series) > 1 else fs * 0.6
        lab_w = max(len(c) for c in self.cats) * fs * 0.56 + 24
        self.pl = pl = lab_w
        pr, pb = fs * 4.5, fs * 1.8
        W, H = self.w - pl - pr, self.h - top - pb
        x = lambda v: pl + (v - self.lo) / (self.hi - self.lo) * W  # noqa: E731
        out = []
        for tv in self.ticks:
            out.append(f'<line x1="{x(tv):.1f}" x2="{x(tv):.1f}" y1="{top}" y2="{top + H}" stroke="{grid}" stroke-width="1.5"/>'
                       f'<text x="{x(tv):.1f}" y="{top + H + fs * 1.2:.1f}" text-anchor="middle" class="ax">{E(self.label(tv, True))}</text>')
        n = len(self.cats)
        step = H / n
        bh = step * 0.64
        zero = x(max(0, self.lo)) if self.lo < 0 < self.hi or self.lo >= 0 else x(self.lo)
        if self.lo < 0:
            zero = x(0)
            out.append(f'<line x1="{zero:.1f}" x2="{zero:.1f}" y1="{top}" y2="{top + H}" stroke="{t["text"]}" stroke-width="2"/>')
        s = self.series[0]
        for i, (c, v) in enumerate(zip(self.cats, s.get("varden", []))):
            yy = top + step * i + (step - bh) / 2
            vis = i < n_show
            hl = (c in marks) if marks else True
            out.append(f'<text x="{pl - 16}" y="{yy + bh / 2 + fs * .35:.1f}" text-anchor="end" class="ax cat'
                       f'{" hl" if marks and hl else ""}">{E(c)}</text>')
            if v is None or not vis:
                continue
            col = cols[0] if hl else self.context
            x0, x1 = zero, x(v)
            out.append(f'<rect class="hbar" style="--i:{i}" x="{min(x0, x1):.1f}" y="{yy:.1f}" width="{abs(x1 - x0):.1f}" '
                       f'height="{bh:.1f}" fill="{col}" rx="2"/>')
            tx = max(x0, x1) + 12
            out.append(f'<text x="{tx:.1f}" y="{yy + bh / 2 + fs * .35:.1f}" class="vl{" hl" if marks and hl else ""}">'
                       f'{E(self.label(v))}</text>')
        return out

    def table(self) -> str:
        """Datatabell (visuellt dold) så att diagrammets värden når skärmläsare och kan kopieras."""
        head = "".join(f"<th scope='col'>{E(s.get('namn', ''))}</th>" for s in self.series)
        rows = "".join("<tr><th scope='row'>" + E(c) + "</th>" + "".join(
            f"<td>{E(self.label(s['varden'][i])) if i < len(s.get('varden', [])) and s['varden'][i] is not None else '..'}</td>"
            for s in self.series) + "</tr>" for i, c in enumerate(self.cats))
        cap = self.d.get("titel") or self.d.get("alt") or "Data till diagrammet"
        return f'<table class="sr-only"><caption>{E(cap)}</caption><tr><th scope="col">Kategori</th>{head}</tr>{rows}</table>'


# ---------------------------------------------------------------- tema och CSS
def build_theme(spec, profil):
    expr = spec.get("uttryck", "cinematisk")
    t = theme(expr, profil)
    if profil and (profil.get("colors") or {}).get("muted"):
        t["muted"] = profil["colors"]["muted"]
    if contrast_ratio(t["muted"], t["bg"]) < 4.5:
        t["muted"] = mix(t["muted"], t["text"], 0.45)
    for issue in check_theme(t):
        WARN.append(f"Tema: {issue}")
    t["font_web_h"] = (profil or {}).get("fonts", {}).get("web_heading") or t["font_web"]
    t["dark"] = contrast_ratio(t["bg"], "#000000") < contrast_ratio(t["bg"], "#FFFFFF")
    t["accent_text"] = t["accent"] if contrast_ratio(t["accent"], t["bg"]) >= 4.5 else t["text"]
    return t


def css(t: dict, motion: str) -> str:
    dark = t["dark"]
    grain = ("radial-gradient(1200px 700px at 78% 18%, " + mix(t["bg"], t["accent2"], 0.10) + ", transparent 60%),"
             "radial-gradient(900px 600px at 10% 90%, " + mix(t["bg"], t["accent"], 0.07) + ", transparent 60%)") if dark else "none"
    dur = {"ingen": "0s", "subtil": ".45s", "uttrycksfull": ".8s"}[motion]
    return f"""
:root{{--bg:{t['bg']};--text:{t['text']};--muted:{t['muted']};--accent:{t['accent']};--accent2:{t['accent2']};
--accent-text:{t['accent_text']};--panel:{t['panel']};--on-accent:{t['on_accent']};--font:{t['font_web']};
--font-h:{t['font_web_h']};--dur:{dur};--grid:{mix(t['bg'], t['text'], 0.16)};}}
*{{box-sizing:border-box}}html,body{{margin:0;height:100%;background:var(--bg);color:var(--text);font-family:var(--font)}}
body{{-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}}
.sr-only{{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
a{{color:var(--accent-text)}} :focus-visible{{outline:4px solid var(--accent);outline-offset:4px}}
.skip{{position:absolute;left:-999px;top:8px;background:var(--panel);color:var(--text);padding:10px 16px;z-index:50}}
.skip:focus{{left:8px}}
/* ---- bildspel ---- */
.deck{{position:fixed;inset:0;overflow:hidden}}
.stage{{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:0 0}}
.slide{{position:absolute;inset:0;padding:110px 140px 120px;visibility:hidden;opacity:0;background:var(--bg);
background-image:{grain};transition:opacity var(--dur) ease, visibility 0s linear var(--dur);overflow:hidden}}
.slide.active{{visibility:visible;opacity:1;transition:opacity var(--dur) ease}}
.still .slide,.still .slide.active,.still .frag{{transition:none}}
.slide h1,.slide h2{{font-family:var(--font-h);font-weight:700;letter-spacing:-.015em;margin:0;line-height:1.08}}
.slide h2{{font-size:68px;max-width:1500px}}
.kicker{{font-size:24px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--accent-text);margin:0 0 22px}}
.lead{{font-size:38px;line-height:1.35;color:var(--muted);max-width:1250px;margin:28px 0 0}}
.src{{position:absolute;left:140px;bottom:46px;font-size:22px;color:var(--muted);max-width:1300px}}
.num{{position:absolute;right:140px;bottom:46px;font-size:22px;color:var(--muted);font-variant-numeric:tabular-nums}}
.anim{{opacity:1;transform:none}}
.motion .slide .anim{{opacity:0;transform:translateY(28px)}}
.motion .slide.active .anim{{opacity:1;transform:none;transition:opacity var(--dur) ease calc(var(--i,0)*120ms + 150ms),
transform var(--dur) cubic-bezier(.2,.7,.2,1) calc(var(--i,0)*120ms + 150ms)}}
.frag{{transition:opacity .35s ease, transform .35s ease}}
.js .frag{{opacity:.0;transform:translateY(16px)}} .js .frag.on{{opacity:1;transform:none}}
/* titel */
.s-titel{{display:flex;flex-direction:column;justify-content:center}}
.s-titel h1{{font-size:150px;max-width:1350px;letter-spacing:-.03em;line-height:.98}}
.s-titel .meta{{position:absolute;left:140px;bottom:110px;font-size:26px;color:var(--muted);letter-spacing:.04em}}
.s-titel .rule{{width:120px;height:8px;background:var(--accent);margin:0 0 44px}}
.halo{{position:absolute;right:120px;top:50%;width:560px;height:560px;margin-top:-280px;border-radius:50%;
border:3px solid {mix(t['bg'], t['accent'], 0.35)};}}
.halo::after{{content:"";position:absolute;inset:200px;border-radius:50%;background:var(--accent)}}
.motion .slide.active .halo{{animation:spin 40s linear infinite}} @keyframes spin{{to{{transform:rotate(360deg)}}}}
.bgimg{{position:absolute;inset:0;background-size:cover;background-position:center}}
.bgimg::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,{t['bg']} 18%,{t['bg']}cc 45%,{t['bg']}33)}}
.s-titel>h1,.s-titel>.lead,.s-titel>.rule{{position:relative}}
/* avsnitt */
.s-avsnitt{{display:flex;flex-direction:column;justify-content:center}}
.s-avsnitt .ghost{{position:absolute;right:80px;bottom:-120px;font-family:var(--font-h);font-weight:800;font-size:640px;
line-height:1;color:{mix(t['bg'], t['text'], 0.07)};letter-spacing:-.05em}}
.s-avsnitt h2{{font-size:120px;position:relative}} .s-avsnitt .lead{{position:relative}}
.s-avsnitt .nr{{font-size:30px;font-weight:700;color:var(--accent-text);letter-spacing:.2em;margin-bottom:28px;position:relative}}
/* punkter */
.s-punkter ul{{list-style:none;margin:70px 0 0;padding:0;max-width:1450px}}
.s-punkter li{{font-size:44px;line-height:1.3;margin:0 0 34px;padding-left:64px;position:relative}}
.s-punkter li::before{{content:"";position:absolute;left:0;top:.5em;width:30px;height:6px;background:var(--accent)}}
/* stort tal */
.s-tal{{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:90px;align-content:center}}
.s-tal .big{{font-family:var(--font-h);font-weight:800;font-size:230px;line-height:.9;color:var(--accent-text);
letter-spacing:-.04em;font-variant-numeric:tabular-nums;white-space:nowrap}}
.s-tal .lab{{font-size:44px;line-height:1.25;margin-top:34px;font-weight:600;max-width:900px}}
.s-tal .ctx{{font-size:34px;line-height:1.45;color:var(--muted);border-left:6px solid var(--accent);padding-left:44px;align-self:center}}
.s-tal h2{{grid-column:1/-1;font-size:52px}}
/* nyckeltal */
.kpis{{display:grid;gap:36px;margin-top:80px}}
.kpi{{background:var(--panel);padding:48px 44px;border-top:8px solid var(--accent);min-height:330px}}
.kpi .v{{font-family:var(--font-h);font-size:104px;font-weight:800;color:var(--accent-text);line-height:1;
letter-spacing:-.03em;font-variant-numeric:tabular-nums;white-space:nowrap}}
.kpi .l{{font-size:32px;font-weight:600;margin-top:24px;line-height:1.25}} .kpi .c{{font-size:24px;color:var(--muted);margin-top:16px}}
/* diagram */
.s-diagram .body{{display:grid;grid-template-columns:1fr 470px;gap:70px;margin-top:46px;align-items:start}}
.s-diagram .body.full{{grid-template-columns:1fr}}
.chart{{width:100%;height:auto;display:block;overflow:visible}}
.chart text{{font-family:var(--font);fill:var(--text)}} .chart .ax{{font-size:24px;fill:var(--muted)}}
.chart .cat{{fill:var(--text);font-size:26px}} .chart .vl{{font-size:24px;font-weight:600}} .chart .hl{{fill:var(--accent-text);font-weight:800}}
.chart .lg{{font-size:24px;fill:var(--muted)}} .chart .note{{font-size:24px;font-style:italic}}
.take{{border-left:6px solid var(--accent);padding:6px 0 6px 40px}}
.take .kicker{{margin-bottom:16px}} .take p{{font-family:var(--font-h);font-size:40px;line-height:1.25;font-weight:700;margin:0}}
.motion .slide .bar{{transform:scaleY(0);transform-origin:bottom;transform-box:fill-box}}
.motion .slide.active .bar{{transform:none;transition:transform 1s cubic-bezier(.2,.7,.2,1) calc(var(--i)*60ms + 250ms)}}
.motion .slide .hbar{{transform:scaleX(0);transform-origin:left;transform-box:fill-box}}
.motion .slide.active .hbar{{transform:none;transition:transform 1s cubic-bezier(.2,.7,.2,1) calc(var(--i)*60ms + 250ms)}}
.motion .slide .line{{stroke-dasharray:1;stroke-dashoffset:1}}
.motion .slide.active .line{{stroke-dashoffset:0;transition:stroke-dashoffset 1.8s ease .3s}}
/* citat */
.s-citat{{display:flex;flex-direction:column;justify-content:center;padding-left:260px}}
.s-citat .q{{position:absolute;left:120px;top:150px;font-family:Georgia,serif;font-size:300px;line-height:1;color:var(--accent)}}
.s-citat blockquote{{margin:0;font-family:var(--font-h);font-size:70px;line-height:1.2;max-width:1400px;font-weight:600}}
.s-citat cite{{display:block;margin-top:44px;font-style:normal;font-size:30px;color:var(--muted)}}
/* jämförelse */
.cmp{{display:grid;grid-template-columns:1fr 1fr;gap:44px;margin-top:70px}}
.cmp section{{background:var(--panel);padding:44px 48px}} .cmp h3{{font-size:40px;margin:0 0 26px;font-family:var(--font-h)}}
.cmp section:first-child h3{{color:var(--accent-text)}}
.cmp ul{{margin:0;padding-left:34px}} .cmp li{{font-size:34px;line-height:1.35;margin-bottom:14px}}
.verdict{{font-family:var(--font-h);font-size:40px;font-weight:700;margin-top:46px}}
/* tidslinje */
.tl{{position:relative;margin-top:150px;display:grid;gap:20px}}
.tl::before{{content:"";position:absolute;left:0;right:0;top:118px;height:4px;background:var(--grid)}}
.tl .st{{position:relative;padding-top:160px}} .tl .st::before{{content:"";position:absolute;top:104px;left:0;width:32px;height:32px;
border-radius:50%;background:var(--accent);box-shadow:0 0 0 10px var(--bg)}}
.tl .when{{position:absolute;top:20px;font-family:var(--font-h);font-size:44px;font-weight:800;color:var(--accent-text)}}
.tl .what{{font-size:30px;line-height:1.35;max-width:360px}}
/* process */
.proc{{display:grid;gap:30px;margin-top:110px;counter-reset:p}}
.proc .ps{{background:var(--panel);padding:52px 46px;position:relative;min-height:540px}}
.proc .ps::before{{counter-increment:p;content:counter(p);display:block;font-family:var(--font-h);font-size:110px;font-weight:800;
color:var(--accent-text);line-height:1;margin-bottom:26px}}
.proc .ps::after{{content:"";position:absolute;right:-26px;top:70px;border:13px solid transparent;border-left-color:var(--accent)}}
.proc .ps:last-child::after{{display:none}}
.proc h3{{font-size:46px;margin:0 0 22px;font-family:var(--font-h)}} .proc p{{font-size:33px;line-height:1.4;margin:0;color:var(--muted)}}
/* helbild */
.s-bild{{padding:0}} .s-bild img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.s-bild .cap{{position:absolute;left:0;right:0;bottom:0;padding:200px 140px 110px;background:linear-gradient(transparent,{t['bg']}ee)}}
.s-bild .cap h2{{font-size:80px}} .s-bild .cap p{{font-size:34px;color:var(--muted);margin:20px 0 0;max-width:1200px}}
.ph{{position:absolute;inset:0;display:grid;place-items:center;background:var(--panel);color:var(--muted);font-size:34px}}
/* sammanfattning */
.sum{{list-style:none;padding:0;margin:80px 0 0;counter-reset:s}}
.sum li{{display:grid;grid-template-columns:120px 1fr;align-items:baseline;font-size:52px;line-height:1.2;font-family:var(--font-h);
font-weight:600;padding:34px 0;border-bottom:2px solid var(--grid)}}
.sum li::before{{counter-increment:s;content:counter(s);font-size:64px;font-weight:800;color:var(--accent-text)}}
/* avslutning */
.s-avslutning{{display:flex;flex-direction:column;justify-content:center}} .s-avslutning h2{{font-size:170px}}
.s-avslutning>h2,.s-avslutning>.lead{{position:relative;max-width:1100px}}
/* kontroller */
.progress{{position:fixed;left:0;top:0;height:6px;background:var(--accent);width:0;z-index:20;transition:width .3s ease}}
.hud{{position:fixed;right:18px;bottom:14px;display:flex;gap:8px;z-index:20;opacity:.0;transition:opacity .3s}}
body:hover .hud,.hud:focus-within{{opacity:1}}
.hud button{{font:600 15px var(--font);background:var(--panel);color:var(--text);border:1px solid var(--grid);padding:9px 14px;cursor:pointer}}
.panel{{position:fixed;inset:0;background:{t['bg']}f2;z-index:30;display:none;overflow:auto;padding:60px 70px}}
.panel.open{{display:block}} .panel h2{{font-family:var(--font-h);font-size:38px;margin:0 0 28px}}
.ov{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}}
.ov button{{text-align:left;background:var(--panel);color:var(--text);border:2px solid transparent;padding:18px 20px;font:16px/1.35 var(--font);cursor:pointer;min-height:110px}}
.ov button[aria-current="true"]{{border-color:var(--accent)}} .ov .n{{display:block;color:var(--accent-text);font-weight:800;font-size:14px;letter-spacing:.1em;margin-bottom:6px}}
.ov .sec{{grid-column:1/-1;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-top:14px}}
.keys td{{padding:6px 18px 6px 0;font-size:18px}} .keys kbd{{background:var(--panel);padding:3px 9px;border:1px solid var(--grid);font:600 16px var(--font)}}
.presenter .deck{{right:36%}} .notes{{position:fixed;top:0;right:0;bottom:0;width:36%;background:var(--panel);z-index:25;display:none;
padding:40px 44px;overflow:auto;border-left:1px solid var(--grid)}}
.presenter .notes{{display:block}} .notes .timer{{font:800 54px var(--font);font-variant-numeric:tabular-nums}}
.notes .cur{{font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-top:18px}}
.notes .txt{{font-size:24px;line-height:1.5;margin-top:14px;white-space:pre-wrap}} .notes .nxt{{margin-top:30px;color:var(--muted);font-size:18px}}
/* ---- scrollytelling ---- */
.article{{max-width:none}}
.hero{{min-height:100vh;display:flex;flex-direction:column;justify-content:flex-end;padding:9vh 7vw 12vh;position:relative;
background-image:{grain};overflow:hidden}}
.hero h1{{font-family:var(--font-h);font-size:clamp(48px,8.4vw,150px);line-height:.98;letter-spacing:-.03em;margin:0;max-width:16ch;position:relative}}
.hero .ingress{{font-size:clamp(20px,1.9vw,30px);line-height:1.45;color:var(--muted);max-width:44ch;margin:3vh 0 0;position:relative}}
.hero .by{{margin-top:4vh;font-size:16px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);position:relative}}
.hero .scrollhint{{position:absolute;right:7vw;bottom:12vh;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.prose{{max-width:720px;margin:0 auto;padding:12vh 24px;font-size:22px;line-height:1.65}}
.prose h2{{font-family:var(--font-h);font-size:clamp(32px,3.4vw,52px);line-height:1.1;margin:0 0 28px;letter-spacing:-.01em}}
.prose p{{margin:0 0 1.1em}}
.scrolly{{position:relative;display:grid;grid-template-columns:minmax(320px,38%) 1fr;gap:4vw;padding:0 6vw}}
.graphic{{position:sticky;top:0;height:100vh;display:flex;align-items:center;order:2}}
.graphic .frame{{position:relative;width:100%}} .graphic figure{{margin:0}} .graphic .chart{{max-height:76vh}}
.js .graphic .state{{position:absolute;inset:0;opacity:0;transition:opacity .6s ease}} .js .graphic .state.on{{opacity:1;position:relative}}
.graphic figcaption{{font-size:15px;color:var(--muted);margin-top:14px}}
.graphic .gt{{font-family:var(--font-h);font-size:clamp(20px,1.7vw,28px);font-weight:700;margin:0 0 18px}}
.steps{{order:1;padding:40vh 0 50vh}}
.step{{min-height:80vh;display:flex;align-items:center}}
.step .card{{background:var(--panel);padding:30px 34px;font-size:21px;line-height:1.6;border-left:5px solid var(--grid);transition:border-color .4s, opacity .4s}}
.js .step .card{{opacity:.45}} .js .step.on .card{{opacity:1;border-left-color:var(--accent)}}
.step .card strong{{color:var(--accent-text)}}
.bignum{{min-height:90vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:10vh 6vw}}
.bignum .v{{font-family:var(--font-h);font-weight:800;font-size:clamp(80px,15vw,260px);line-height:.9;color:var(--accent-text);letter-spacing:-.04em;font-variant-numeric:tabular-nums}}
.bignum .l{{font-size:clamp(20px,2vw,32px);max-width:30ch;margin-top:3vh}}
.fullbleed{{position:relative;min-height:90vh;display:flex;align-items:flex-end}} .fullbleed img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.fullbleed .cap{{position:relative;padding:20vh 7vw 8vh;width:100%;background:linear-gradient(transparent,{t['bg']}f0);font-size:22px;color:var(--muted)}}
.sources{{max-width:720px;margin:0 auto;padding:8vh 24px 14vh;font-size:16px;color:var(--muted);border-top:1px solid var(--grid)}}
.sprogress{{position:fixed;left:0;top:0;height:5px;background:var(--accent);width:0;z-index:20}}
@media (max-width:900px){{.scrolly{{grid-template-columns:1fr;padding:0 5vw}}.graphic{{height:56vh;top:0;z-index:2;background:var(--bg)}}
.steps{{padding-top:10vh}}.step .card{{background:{t['panel']}f2}}}}
@media (prefers-reduced-motion: reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}
.motion .slide .anim,.motion .slide .bar,.motion .slide .hbar{{opacity:1!important;transform:none!important}}.motion .slide .line{{stroke-dashoffset:0!important}}}}
@media print{{@page{{size:20in 11.25in;margin:0}} html,body{{height:auto;background:var(--bg)}}
.deck{{position:static}} .stage{{position:static;transform:none!important;width:1920px;height:auto}}
.slide{{position:relative;visibility:visible!important;opacity:1!important;width:1920px;height:1080px;page-break-after:always;break-after:page}}
.frag,.anim,.bar,.hbar{{opacity:1!important;transform:none!important}} .line{{stroke-dashoffset:0!important}}
.progress,.hud,.panel,.notes,.skip{{display:none!important}} *{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.js .graphic .state{{position:relative;opacity:1}} .graphic{{position:static;height:auto}} .steps{{padding:0}} .step{{min-height:0;break-inside:avoid}}}}
"""


# ---------------------------------------------------------------- bildspel
def slide_html(b: dict, i: int, n: int, t: dict, spec_dir: Path) -> tuple[str, str, str]:
    lay = b.get("layout", "punkter")
    if lay not in LAYOUTS:
        WARN.append(f"Bild {i}: okänd layout '{lay}' – använder 'punkter'.")
        lay = "punkter"
    cls = {"stort-tal": "s-tal"}.get(lay, "s-" + lay)
    title = b.get("rubrik", "")
    frag = " frag" if b.get("fragment") else ""
    kick = f'<p class="kicker anim">{E(b["overrubrik"])}</p>' if b.get("overrubrik") else ""
    h2 = f'{kick}<h2 class="anim" style="--i:0">{md_inline(title)}</h2>' if title else ""
    body = ""
    if lay == "titel":
        bg = ""
        if b.get("bild"):
            uri = data_uri(spec_dir / b["bild"])
            if uri:
                bg = f'<div class="bgimg" style="background-image:url({uri})" role="img" aria-label="{E(b.get("alt", ""))}"></div>'
            else:
                WARN.append(f"Bild {i}: hittar inte bilden '{b['bild']}'.")
        halo = '<div class="halo" aria-hidden="true"></div>' if t["dark"] and not bg else ""
        meta = " · ".join(x for x in [b.get("organisation"), b.get("datum")] if x)
        body = (f'{bg}{halo}<div class="rule anim"></div><h1 class="anim" style="--i:1">{md_inline(title)}</h1>'
                + (f'<p class="lead anim" style="--i:2">{md_inline(b["underrubrik"])}</p>' if b.get("underrubrik") else "")
                + (f'<p class="meta anim" style="--i:3">{E(meta)}</p>' if meta else ""))
    elif lay == "avsnitt":
        nr = b.get("nummer", "")
        body = (f'<div class="ghost" aria-hidden="true">{E(nr)}</div>' + (f'<p class="nr anim">AVSNITT {E(nr)}</p>' if nr else "")
                + f'<h2 class="anim" style="--i:1">{md_inline(title)}</h2>'
                + (f'<p class="lead anim" style="--i:2">{md_inline(b["ingress"])}</p>' if b.get("ingress") else ""))
    elif lay == "punkter":
        items = "".join(f'<li class="anim{frag}" style="--i:{k + 1}">{md_inline(p)}</li>' for k, p in enumerate(b.get("punkter", [])))
        body = f"{h2}<ul>{items}</ul>"
    elif lay == "stort-tal":
        v = b.get("varde")
        shown = b.get("tal") or (num(v, int(b.get("decimaler", 0))) if v is not None else "")
        count = (f' data-count="{v}" data-dec="{int(b.get("decimaler", 0))}" data-prefix="{E(b.get("prefix", ""))}" '
                 f'data-suffix="{E(b.get("suffix", ""))}"') if isinstance(v, (int, float)) else ""
        big_px = int(min(230, 1000 / max(1, len(str(shown)) * 0.6)))
        body = (f'{h2}<div><div class="big anim" style="--i:1;font-size:{big_px}px"{count}>{E(shown)}</div>'
                f'<div class="lab anim" style="--i:2">{md_inline(b.get("etikett", ""))}</div></div>'
                + (f'<div class="ctx anim{frag}" style="--i:3">{md_inline(b["kontext"])}</div>' if b.get("kontext") else ""))
    elif lay == "nyckeltal":
        tal = b.get("tal", [])[:4]
        cards = ""
        col_w = (1640 - 36 * (len(tal) - 1)) / max(1, len(tal)) - 88
        v_px = int(min(104, col_w / max(1, max(len(str(k.get("varde", ""))) for k in tal) * 0.62)))
        for k, kp in enumerate(tal):
            v = kp.get("varde_tal")
            count = (f' data-count="{v}" data-dec="{int(kp.get("decimaler", 0))}" data-prefix="{E(kp.get("prefix", ""))}" '
                     f'data-suffix="{E(kp.get("suffix", ""))}"') if isinstance(v, (int, float)) else ""
            cards += (f'<div class="kpi anim{frag}" style="--i:{k + 1}"><div class="v" style="font-size:{v_px}px"{count}>{E(kp.get("varde", ""))}</div>'
                      f'<div class="l">{md_inline(kp.get("etikett", ""))}</div>'
                      + (f'<div class="c">{md_inline(kp["forandring"])}</div>' if kp.get("forandring") else "") + "</div>")
        body = f'{h2}<div class="kpis" style="grid-template-columns:repeat({max(1, len(tal))},minmax(0,1fr))">{cards}</div>'
    elif lay == "diagram":
        d = b.get("diagram", {})
        take = b.get("slutsats")
        try:
            ch = Chart(d, t, 1120 if take else 1640, 600 if take else 560, 26)
            svg = ch.svg(markera=d.get("markera"), notering=d.get("notering"), cid=f"c{i}") + ch.table()
        except (ValueError, TypeError) as e:
            WARN.append(f"Bild {i}: diagrammet kunde inte ritas ({e}).")
            svg = '<p class="lead">Diagram saknas</p>'
        side = (f'<div class="take anim{frag}" style="--i:2"><p class="kicker">{E(b.get("slutsats_etikett", "Poängen"))}</p>'
                f'<p>{md_inline(take)}</p></div>') if take else ""
        body = f'{h2}<div class="body{"" if take else " full"}"><div class="anim" style="--i:1">{svg}</div>{side}</div>'
    elif lay == "citat":
        body = (f'<div class="q" aria-hidden="true">”</div><h2 class="sr-only">{E(title or "Citat")}</h2>'
                f'<blockquote class="anim" style="--i:1">{md_inline(b.get("citat", ""))}</blockquote>'
                f'<cite class="anim" style="--i:2">— {E(b.get("avsandare", ""))}</cite>')
    elif lay == "jamforelse":
        secs = ""
        for k, side in enumerate(("vanster", "hoger")):
            d = b.get(side, {})
            lis = "".join(f"<li>{md_inline(p)}</li>" for p in d.get("punkter", []))
            secs += f'<section class="anim{frag}" style="--i:{k + 1}"><h3>{md_inline(d.get("rubrik", ""))}</h3><ul>{lis}</ul></section>'
        body = f'{h2}<div class="cmp">{secs}</div>' + (f'<p class="verdict anim{frag}" style="--i:3">{md_inline(b["slutsats"])}</p>'
                                                      if b.get("slutsats") else "")
    elif lay == "tidslinje":
        st = b.get("steg", [])[:6]
        items = "".join(f'<div class="st anim{frag}" style="--i:{k + 1}"><div class="when">{E(s.get("tid", ""))}</div>'
                        f'<div class="what">{md_inline(s.get("text", ""))}</div></div>' for k, s in enumerate(st))
        body = f'{h2}<div class="tl" style="grid-template-columns:repeat({max(1, len(st))},1fr)">{items}</div>'
    elif lay == "process":
        st = b.get("steg", [])[:5]
        items = "".join(f'<div class="ps anim{frag}" style="--i:{k + 1}"><h3>{md_inline(s.get("rubrik", ""))}</h3>'
                        f'<p>{md_inline(s.get("text", ""))}</p></div>' for k, s in enumerate(st))
        body = f'{h2}<div class="proc" style="grid-template-columns:repeat({max(1, len(st))},1fr)">{items}</div>'
    elif lay == "bild":
        uri = data_uri(spec_dir / b["bild"]) if b.get("bild") else None
        if b.get("bild") and not uri:
            WARN.append(f"Bild {i}: hittar inte bilden '{b['bild']}'.")
        if uri and not b.get("alt"):
            WARN.append(f"Bild {i}: bilden saknar alt-text ('alt').")
        img = f'<img src="{uri}" alt="{E(b.get("alt", ""))}">' if uri else f'<div class="ph">{E(b.get("alt") or "Bild saknas")}</div>'
        body = (f'{img}<div class="cap"><h2 class="anim">{md_inline(title)}</h2>'
                + (f'<p class="anim" style="--i:1">{md_inline(b["text"])}</p>' if b.get("text") else "") + "</div>")
    elif lay == "sammanfattning":
        lis = "".join(f'<li class="anim{frag}" style="--i:{k + 1}">{md_inline(m)}</li>' for k, m in enumerate(b.get("budskap", [])))
        body = f'{h2}<ol class="sum">{lis}</ol>'
    elif lay == "avslutning":
        body = (('<div class="halo" aria-hidden="true"></div>' if t["dark"] else "") + f'<h2 class="anim">{md_inline(title or "Tack")}</h2>'
                + (f'<p class="lead anim" style="--i:1">{md_inline(b["text"])}</p>' if b.get("text") else "")
                + (f'<p class="lead anim" style="--i:2">{md_inline(b["kontakt"])}</p>' if b.get("kontakt") else ""))
    src = f'<p class="src">Källa: {md_inline(b["kalla"])}</p>' if b.get("kalla") else ""
    nr = f'<p class="num" aria-hidden="true">{i} / {n}</p>' if lay not in {"titel", "bild"} else ""
    label = re.sub(r"\*", "", title) or lay
    html_ = (f'<section class="slide {cls}" id="bild-{i}" data-title="{E(label)}" data-section="{E(b.get("_section", ""))}" '
             f'role="group" aria-roledescription="bild" aria-label="Bild {i} av {n}: {E(label)}">{body}{src}{nr}</section>')
    notes = b.get("anteckningar", "")
    return html_, label, notes if isinstance(notes, str) else "\n".join(notes)


JS_DECK = r"""
(function(){
var d=document,root=d.documentElement;root.classList.add('js');
var ALL=/[?&]alla/.test(location.search);
var reduce=ALL||window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if(MOTION!=='ingen'&&!reduce)root.classList.add('motion');else root.classList.add('still');
var slides=[].slice.call(d.querySelectorAll('.slide')),stage=d.querySelector('.stage'),live=d.getElementById('live');
var prog=d.querySelector('.progress'),notes=d.getElementById('notes'),ov=d.getElementById('overview'),help=d.getElementById('help');
var cur=0,t0=null;
function fit(){var w=innerWidth,h=innerHeight;if(d.body.classList.contains('presenter'))w=w*0.64;
var s=Math.min(w/1920,h/1080);stage.style.transform='translate('+(-960*s)+'px,'+(-540*s)+'px) scale('+s+')';
stage.style.left=(w/2)+'px';}
function fmt(v,dec){return v.toLocaleString('sv-SE',{minimumFractionDigits:dec,maximumFractionDigits:dec});}
function count(el){var to=parseFloat(el.dataset.count),dec=+el.dataset.dec||0,pre=el.dataset.prefix||'',suf=el.dataset.suffix||'';
var fin=el.dataset.fin||(el.dataset.fin=el.textContent);if(reduce||MOTION==='ingen'){el.textContent=fin;return;}
var st=null,dur=1600;function step(ts){if(!st)st=ts;var p=Math.min(1,(ts-st)/dur),e=1-Math.pow(1-p,3);
el.textContent=pre+fmt(to*e,dec)+suf;if(p<1)requestAnimationFrame(step);else el.textContent=fin;}requestAnimationFrame(step);}
function frags(s){return [].slice.call(s.querySelectorAll('.frag'));}
function show(i,fromBack){i=Math.max(0,Math.min(slides.length-1,i));
slides.forEach(function(s,k){var on=k===i;s.classList.toggle('active',on);s.setAttribute('aria-hidden',on?'false':'true');
if(on)s.removeAttribute('inert');else s.setAttribute('inert','');});
var s=slides[i];frags(s).forEach(function(f){f.classList.toggle('on',!!fromBack||ALL);});
if(i!==cur||!s.dataset.seen){s.dataset.seen=1;[].forEach.call(s.querySelectorAll('[data-count]'),count);}
cur=i;prog.style.width=((i+1)/slides.length*100)+'%';
live.textContent='Bild '+(i+1)+' av '+slides.length+': '+s.dataset.title;
if(history.replaceState)history.replaceState(null,'','#'+(i+1));renderNotes();}
function next(){var f=frags(slides[cur]).filter(function(x){return !x.classList.contains('on');});
if(f.length){f[0].classList.add('on');return;}show(cur+1);}
function prev(){var f=frags(slides[cur]).filter(function(x){return x.classList.contains('on');});
if(f.length){f[f.length-1].classList.remove('on');return;}show(cur-1,true);}
function renderNotes(){if(!d.body.classList.contains('presenter'))return;var n=NOTES[cur]||'(inga anteckningar)';
d.getElementById('ncur').textContent='Bild '+(cur+1)+' av '+slides.length+' – '+slides[cur].dataset.title;
d.getElementById('ntxt').textContent=n;var nx=slides[cur+1];
d.getElementById('nnext').textContent=nx?('Nästa: '+nx.dataset.title):'Sista bilden';}
function tick(){if(t0){var s=Math.floor((Date.now()-t0)/1000);d.getElementById('ntime').textContent=
String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');}}
setInterval(tick,1000);
function toggle(p){var open=!p.classList.contains('open');[ov,help].forEach(function(x){x.classList.remove('open');});
if(open){p.classList.add('open');var b=p.querySelector('[aria-current="true"]')||p.querySelector('button');if(b)b.focus();}
else{stage.focus();}}
function buildOverview(){var g=ov.querySelector('.ov'),last=null;slides.forEach(function(s,k){var sec=s.dataset.section;
if(sec&&sec!==last){var h=d.createElement('div');h.className='sec';h.textContent=sec;g.appendChild(h);last=sec;}
var b=d.createElement('button');b.innerHTML='<span class="n">BILD '+(k+1)+'</span>';b.appendChild(d.createTextNode(s.dataset.title));
b.addEventListener('click',function(){toggle(ov);show(k);});g.appendChild(b);});}
function markOverview(){[].forEach.call(ov.querySelectorAll('button'),function(b,k){b.setAttribute('aria-current',k===cur?'true':'false');});}
d.addEventListener('keydown',function(e){if(e.altKey||e.ctrlKey||e.metaKey)return;var k=e.key;
if(ov.classList.contains('open')||help.classList.contains('open')){if(k==='Escape'||k==='o'||k==='O'||k==='?'){
toggle(ov.classList.contains('open')?ov:help);e.preventDefault();}return;}
if(k==='ArrowRight'||k==='PageDown'||k===' '||k==='Enter'&&e.target===stage){next();e.preventDefault();}
else if(k==='ArrowLeft'||k==='PageUp'||k==='Backspace'){prev();e.preventDefault();}
else if(k==='Home'){show(0);}else if(k==='End'){show(slides.length-1);}
else if(k==='o'||k==='O'||k==='Escape'){markOverview();toggle(ov);}
else if(k==='s'||k==='S'){d.body.classList.toggle('presenter');if(!t0)t0=Date.now();fit();renderNotes();}
else if(k==='f'||k==='F'){if(!d.fullscreenElement&&root.requestFullscreen)root.requestFullscreen();else if(d.exitFullscreen)d.exitFullscreen();}
else if(k==='?'||k==='h'||k==='H'){toggle(help);}});
var tx=null;d.addEventListener('touchstart',function(e){tx=e.changedTouches[0].clientX;},{passive:true});
d.addEventListener('touchend',function(e){if(tx===null)return;var dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>50){dx<0?next():prev();}tx=null;});
d.querySelector('.deck').addEventListener('click',function(e){if(e.target.closest('a,button'))return;
if(e.clientX>innerWidth*0.35)next();else prev();});
[].forEach.call(d.querySelectorAll('[data-act]'),function(b){b.addEventListener('click',function(e){e.stopPropagation();var a=b.dataset.act;
if(a==='prev')prev();if(a==='next')next();if(a==='ov'){markOverview();toggle(ov);}if(a==='help')toggle(help);
if(a==='notes'){d.body.classList.toggle('presenter');if(!t0)t0=Date.now();fit();renderNotes();}});});
addEventListener('resize',fit);buildOverview();fit();
var h=parseInt((location.hash||'').slice(1),10);show(isNaN(h)?0:h-1);
})();
"""


def build_deck(spec: dict, t: dict, spec_dir: Path, motion: str) -> str:
    bilder = spec.get("bilder") or []
    if not bilder:
        sys.exit("Fel: specifikationen saknar 'bilder'.")
    section = ""
    for b in bilder:
        if b.get("layout") == "avsnitt":
            section = b.get("rubrik", "")
        b["_section"] = section
    parts, notes = [], []
    for i, b in enumerate(bilder, start=1):
        h, _, n = slide_html(b, i, len(bilder), t, spec_dir)
        parts.append(h)
        notes.append(n)
    title = spec.get("titel", "Presentation")
    return f"""<!DOCTYPE html>
<html lang="{E(spec.get('sprak', 'sv'))}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="generator" content="Skillverket bygg_webbpresentation.py">
<style>{css(t, motion)}</style></head>
<body>
<a class="skip" href="#overview" onclick="return false">Tryck O för översikt och ? för hjälp</a>
<div class="progress" aria-hidden="true"></div>
<main class="deck" aria-label="{E(title)}"><div class="stage" tabindex="-1">{''.join(parts)}</div></main>
<div id="live" class="sr-only" aria-live="polite" aria-atomic="true"></div>
<nav class="hud" aria-label="Styrning"><button data-act="prev" aria-label="Föregående bild">←</button>
<button data-act="next" aria-label="Nästa bild">→</button><button data-act="ov">Översikt</button>
<button data-act="notes">Talarvy</button><button data-act="help" aria-label="Hjälp">?</button></nav>
<section id="overview" class="panel" role="dialog" aria-label="Översikt över bilderna"><h2>Översikt</h2><div class="ov"></div></section>
<section id="help" class="panel" role="dialog" aria-label="Tangenter"><h2>Tangenter</h2><table class="keys">
<tr><td><kbd>→</kbd> <kbd>Mellanslag</kbd></td><td>Nästa steg eller bild</td></tr><tr><td><kbd>←</kbd></td><td>Föregående</td></tr>
<tr><td><kbd>O</kbd> <kbd>Esc</kbd></td><td>Översikt över avsnitt och bilder</td></tr><tr><td><kbd>S</kbd></td><td>Talarvy med anteckningar och timer</td></tr>
<tr><td><kbd>F</kbd></td><td>Helskärm</td></tr><tr><td><kbd>Home</kbd> <kbd>End</kbd></td><td>Första eller sista bilden</td></tr>
<tr><td>Svep</td><td>Bläddra på pekskärm</td></tr><tr><td>Skriv ut</td><td>En bild per sida (spara som PDF)</td></tr></table></section>
<aside id="notes" class="notes" aria-label="Talarvy"><div class="timer" id="ntime">00:00</div><div class="cur" id="ncur"></div>
<div class="txt" id="ntxt"></div><div class="nxt" id="nnext"></div></aside>
<script>var MOTION={json.dumps(motion)};var NOTES={json.dumps(notes, ensure_ascii=False)};{JS_DECK}</script>
</body></html>"""


# ---------------------------------------------------------------- scrollytelling
JS_SCROLLY = r"""
(function(){
var d=document,root=d.documentElement;root.classList.add('js');
var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var bar=d.querySelector('.sprogress');var rq=location.search.match(/[?&]rulla=(\d+)/);if(rq)scrollTo(0,+rq[1]);
function onScroll(){var h=root.scrollHeight-innerHeight;bar.style.width=(h>0?scrollY/h*100:0)+'%';}
addEventListener('scroll',onScroll,{passive:true});onScroll();
function fmt(v,dec){return v.toLocaleString('sv-SE',{minimumFractionDigits:dec,maximumFractionDigits:dec});}
function count(el){if(el.dataset.done)return;el.dataset.done=1;var to=parseFloat(el.dataset.count),dec=+el.dataset.dec||0,
fin=el.textContent;if(reduce||MOTION==='ingen')return;var st=null;function step(ts){if(!st)st=ts;var p=Math.min(1,(ts-st)/1600);
el.textContent=fmt(to*(1-Math.pow(1-p,3)),dec);if(p<1)requestAnimationFrame(step);else el.textContent=fin;}requestAnimationFrame(step);}
[].forEach.call(d.querySelectorAll('.scrolly'),function(sc){
var steps=[].slice.call(sc.querySelectorAll('.step')),states=[].slice.call(sc.querySelectorAll('.state')),live=sc.querySelector('.glive');
function activate(i){steps.forEach(function(s,k){s.classList.toggle('on',k===i);});
var key=steps[i].dataset.state;states.forEach(function(g){var on=g.dataset.state===key;g.classList.toggle('on',on);
g.setAttribute('aria-hidden',on?'false':'true');});var g=sc.querySelector('.state.on');if(g&&live)live.textContent=g.dataset.label||'';}
if(!('IntersectionObserver' in window)){activate(0);return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)activate(steps.indexOf(e.target));});},
{rootMargin:'-45% 0px -45% 0px',threshold:0});steps.forEach(function(s){io.observe(s);});activate(0);});
if('IntersectionObserver' in window){var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)count(e.target);});},
{threshold:0.6});[].forEach.call(d.querySelectorAll('[data-count]'),function(el){io2.observe(el);});}
})();
"""


def build_scrolly(spec: dict, t: dict, spec_dir: Path, motion: str) -> str:
    title = spec.get("titel", "Artikel")
    blocks = []
    bg = ""
    if spec.get("bild"):
        uri = data_uri(spec_dir / spec["bild"])
        bg = f'<div class="bgimg" style="background-image:url({uri})" role="img" aria-label="{E(spec.get("alt", ""))}"></div>' if uri else ""
    halo = '<div class="halo" aria-hidden="true" style="right:7vw;width:38vw;height:38vw;max-width:620px;max-height:620px;margin-top:-22vw"></div>' \
        if t["dark"] and not bg else ""
    blocks.append(f'<header class="hero">{bg}{halo}<h1>{md_inline(title)}</h1>'
                  + (f'<p class="ingress">{md_inline(spec["ingress"])}</p>' if spec.get("ingress") else "")
                  + (f'<p class="by">{E(spec["byline"])}</p>' if spec.get("byline") else "")
                  + '<p class="scrollhint" aria-hidden="true">Rulla ↓</p></header>')
    for ai, a in enumerate(spec.get("avsnitt", []), start=1):
        typ = a.get("typ", "text")
        if typ == "text":
            paras = a.get("text", [])
            paras = paras if isinstance(paras, list) else [paras]
            blocks.append('<section class="prose">' + (f'<h2>{md_inline(a["rubrik"])}</h2>' if a.get("rubrik") else "")
                          + "".join(f"<p>{md_inline(p)}</p>" for p in paras) + "</section>")
        elif typ == "stort-tal":
            v = a.get("varde")
            count = f' data-count="{v}" data-dec="{int(a.get("decimaler", 0))}"' if isinstance(v, (int, float)) else ""
            blocks.append(f'<section class="bignum"><h2 class="sr-only">{E(a.get("etikett", "Nyckeltal"))}</h2>'
                          f'<div class="v"{count}>{E(a.get("tal") or num(v, int(a.get("decimaler", 0))))}</div>'
                          f'<p class="l">{md_inline(a.get("etikett", ""))}</p>'
                          + (f'<p class="l" style="color:var(--muted);font-size:16px">Källa: {E(a["kalla"])}</p>' if a.get("kalla") else "")
                          + "</section>")
        elif typ == "helbild":
            uri = data_uri(spec_dir / a["bild"]) if a.get("bild") else None
            img = f'<img src="{uri}" alt="{E(a.get("alt", ""))}">' if uri else ""
            if not uri:
                WARN.append(f"Avsnitt {ai}: hittar inte bilden '{a.get('bild')}'.")
            blocks.append(f'<figure class="fullbleed">{img}<figcaption class="cap">{md_inline(a.get("text", ""))}</figcaption></figure>')
        elif typ == "scrolly":
            blocks.append(scrolly_section(a, ai, t))
        else:
            WARN.append(f"Avsnitt {ai}: okänd typ '{typ}'.")
    srcs = spec.get("kallor") or ([spec["kalla"]] if spec.get("kalla") else [])
    if srcs:
        blocks.append('<footer class="sources"><h2 style="font-size:18px;letter-spacing:.12em;text-transform:uppercase">Källor och metod</h2>'
                      + "".join(f"<p>{md_inline(s)}</p>" for s in srcs) + "</footer>")
    return f"""<!DOCTYPE html>
<html lang="{E(spec.get('sprak', 'sv'))}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title>
<meta name="generator" content="Skillverket bygg_webbpresentation.py"><style>{css(t, motion)}</style></head>
<body><div class="sprogress" aria-hidden="true"></div><main class="article">{''.join(blocks)}</main>
<script>var MOTION={json.dumps(motion)};{JS_SCROLLY}</script></body></html>"""


def scrolly_section(a: dict, ai: int, t: dict) -> str:
    steps = a.get("steg", [])
    if not steps:
        WARN.append(f"Avsnitt {ai}: scrolly-avsnittet saknar steg.")
        return ""
    base = a.get("diagram", {})
    states, order = {}, []
    step_html = []
    chart = None
    if base:
        try:
            chart = Chart(base, t, 1100, 700, 24)
        except (ValueError, TypeError) as e:
            WARN.append(f"Avsnitt {ai}: diagrammet kunde inte ritas ({e}).")
    for si, s in enumerate(steps):
        g = s.get("grafik", {})
        key = json.dumps(g, sort_keys=True, ensure_ascii=False)
        if key not in states:
            sid = f"g{ai}-{len(states)}"
            states[key] = sid
            order.append((sid, g))
        step_html.append(f'<div class="step" data-state="{states[key]}"><div class="card">{md_inline(s.get("text", ""))}</div></div>')
    figs = []
    for k, (sid, g) in enumerate(order):
        gtitle = g.get("rubrik") or a.get("grafikrubrik") or base.get("titel", "")
        if chart is not None:
            body = chart.svg(markera=g.get("markera"), visa=g.get("visa"), notering=g.get("notering"), cid=sid)
        else:
            body = f'<p class="gt">{E(g.get("text", ""))}</p>'
        label = f"{gtitle}. {g.get('beskrivning', '')}".strip(". ")
        figs.append(f'<figure class="state{" on" if k == 0 else ""}" data-state="{sid}" data-label="{E(label)}" '
                    f'aria-hidden="{"false" if k == 0 else "true"}"><p class="gt">{md_inline(gtitle)}</p>{body}'
                    + (f'<figcaption>Källa: {md_inline(a["kalla"])}</figcaption>' if a.get("kalla") else "") + "</figure>")
    table = chart.table() if chart is not None else ""
    head = f'<section class="prose" style="padding-bottom:0"><h2>{md_inline(a["rubrik"])}</h2></section>' if a.get("rubrik") else ""
    return (f'{head}<section class="scrolly" aria-label="{E(a.get("rubrik", "Berättelse i steg"))}"><div class="graphic"><div class="frame">'
            f'{"".join(figs)}{table}<div class="glive sr-only" aria-live="polite"></div></div></div>'
            f'<div class="steps">{"".join(step_html)}</div></section>')


# ---------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygger en fristående webbpresentation eller scrollytelling-sida (en .html-fil).",
                                 epilog="Exempel: python bygg_webbpresentation.py spec.json --out presentation.html")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation (se references/specifikation.md)")
    ap.add_argument("--out", help="utfil (.html)")
    ap.add_argument("--uttryck", help="designuttryck (ersätter 'uttryck' i specifikationen), t.ex. cinematisk, redaktionell, minimalistisk")
    ap.add_argument("--profil", help="grafisk profil i JSON")
    ap.add_argument("--motion", choices=["ingen", "subtil", "uttrycksfull"], help="rörelse (annars uttryckets standard)")
    ap.add_argument("--layouter", action="store_true", help="lista layouter och avsluta")
    a = ap.parse_args(argv)
    if a.layouter:
        print("Bildspel: " + ", ".join(LAYOUTS))
        print("Scrollytelling-avsnitt: text, scrolly, stort-tal, helbild")
        print("Diagram: stapel, liggande, linje")
        return 0
    if not a.spec or not a.out:
        ap.error("ange specifikation och --out")
    sp = Path(a.spec)
    try:
        spec = json.loads(sp.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"Fel: kan inte läsa specifikationen: {e}")
    if a.uttryck:
        spec["uttryck"] = a.uttryck
    profil = None
    pref = a.profil or spec.get("profil")
    if isinstance(pref, dict):
        profil = pref
    elif pref:
        try:
            profil = load_profile(Path(pref) if a.profil else sp.parent / pref)
        except (OSError, json.JSONDecodeError) as e:
            sys.exit(f"Fel: kan inte läsa profilen: {e}")
    try:
        t = build_theme(spec, profil)
    except ValueError as e:
        sys.exit(f"Fel: {e}")
    motion = a.motion or spec.get("motion") or t.get("motion", "subtil")
    if motion not in {"ingen", "subtil", "uttrycksfull"}:
        WARN.append(f"Okänd motion '{motion}' – använder 'subtil'.")
        motion = "subtil"
    mode = spec.get("lage", "bildspel")
    doc = build_scrolly(spec, t, sp.parent, motion) if mode == "scrollytelling" else build_deck(spec, t, sp.parent, motion)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    ext = re.findall(r"(?:src|href)\s*=\s*[\"']https?://", doc)
    kb = len(doc.encode("utf-8")) / 1024
    n = len(spec.get("bilder", [])) if mode != "scrollytelling" else len(spec.get("avsnitt", []))
    print(f"Klart: {out} – {mode}, {n} {'bilder' if mode != 'scrollytelling' else 'avsnitt'}, uttryck '{t['id']}', "
          f"rörelse '{motion}', {kb:.0f} kB.")
    print("Fristående fil: " + ("inga externa resurser." if not ext else f"VARNING – {len(ext)} externa länkar."))
    print(f"Kontrast text/bakgrund {contrast_ratio(t['text'], t['bg'])}:1, dämpad text {contrast_ratio(t['muted'], t['bg'])}:1.")
    for w in dict.fromkeys(WARN):
        print(f"Varning: {w}")
    print("Öppna filen i en webbläsare och granska den (t.ex. headless Chrome till PNG) innan den används.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

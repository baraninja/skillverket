#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger en fristående, interaktiv HTML-dashboard för verksamhetsuppföljning från CSV/JSON + specifikation.

Innehåll: filter för enhet och period, nyckeltalsrutor med jämförelse (mål, föregående period, jämförelseenhet
som riket), sparklines, statusmarkering med symbol och text (inte bara färg), linjediagram över tid, stapeldiagram
mellan enheter, tabell, avsnitt om data och kvalitet, CSV-export och utskriftsvy. Ingen CDN – allt ligger i filen.

Exempel:
  python bygg_dashboard.py spec.json --out dashboard.html
  python bygg_dashboard.py spec.json --kontroll        # validera data och specifikation utan att skriva

Data i långt format: en rad per enhet, period och mått (enhet;period;matt;varde). CSV med semikolon eller komma
och decimalkomma eller decimalpunkt läses. Tomt värde eller '..' betyder att uppgift saknas (aldrig noll).

Endast Pythons standardbibliotek + skillverket_design. Inga nätverksanrop. Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import argparse
import csv
import html
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skillverket_design import contrast_ratio, mix, readable_text, theme  # noqa: E402

RIKTNINGAR = {"hogre_battre", "lagre_battre", "ingen"}
STATUS = {"bra": "#00704F", "nara": "#8A5300", "samre": "#B3261E", "neutral": "#5B6B7A"}


class Fel(ValueError):
    pass


def _num(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(" ", "").replace(" ", "")
    if s in ("", "..", "-", "NA", "null"):
        return None
    try:
        return float(s.replace(",", "."))
    except ValueError:
        raise Fel(f"Värdet '{v}' är inte ett tal.")


def read_data(spec: dict, base: Path) -> list[dict]:
    if spec.get("data") is not None:
        raw = spec["data"]
    elif spec.get("data_fil"):
        p = (base / spec["data_fil"]).resolve()
        if not p.exists():
            raise Fel(f"Datafilen {p} finns inte.")
        text = p.read_text(encoding="utf-8-sig")
        if p.suffix.lower() == ".json":
            raw = json.loads(text)
            raw = raw.get("data", raw) if isinstance(raw, dict) else raw
        else:
            dialect = ";" if text.splitlines()[0].count(";") >= text.splitlines()[0].count(",") else ","
            raw = list(csv.DictReader(io.StringIO(text), delimiter=dialect))
    else:
        raise Fel("Specifikationen saknar 'data' eller 'data_fil'.")
    rows = []
    for i, r in enumerate(raw):
        r = {k.strip().lower(): v for k, v in r.items()}
        try:
            rows.append({"enhet": str(r["enhet"]).strip(), "period": str(r["period"]).strip(),
                         "matt": str(r["matt"]).strip(), "varde": _num(r.get("varde"))})
        except KeyError as e:
            raise Fel(f"Rad {i + 1} saknar kolumnen {e}. Kolumnerna ska vara enhet, period, matt, varde.")
    return rows


def validate(spec: dict, rows: list[dict]) -> tuple[list[str], dict]:
    w = []
    kpis = spec.get("matt") or []
    if not kpis:
        raise Fel("Specifikationen saknar 'matt' (nyckeltalen som ska visas).")
    ids = [k["id"] for k in kpis]
    data_ids = {r["matt"] for r in rows}
    for k in kpis:
        if k["id"] not in data_ids:
            w.append(f"Måttet '{k['namn']}' ({k['id']}) finns inte i data.")
        if k.get("riktning", "ingen") not in RIKTNINGAR:
            raise Fel(f"Okänd riktning '{k.get('riktning')}' för {k['id']} (använd hogre_battre, lagre_battre eller ingen).")
        if k.get("mal") is not None and k.get("riktning", "ingen") == "ingen":
            w.append(f"'{k['namn']}' har ett mål men ingen riktning – status kan inte beräknas.")
        if not k.get("kvalitet"):
            w.append(f"'{k['namn']}' saknar kvalitetsnot (kvalitet) – beskriv brister, brott och fördröjning.")
        if not k.get("beskrivning"):
            w.append(f"'{k['namn']}' saknar beskrivning av vad som mäts.")
    extra = data_ids - set(ids)
    if extra:
        w.append(f"Data innehåller mått som inte visas: {', '.join(sorted(extra))}.")
    if len(kpis) > 8:
        w.append(f"{len(kpis)} nyckeltal är många för en översikt – överväg högst 6–8 och en detaljsida.")
    units = sorted({r["enhet"] for r in rows})
    periods = sorted({r["period"] for r in rows})
    comp = spec.get("jamforelse")
    if comp and comp not in units:
        w.append(f"Jämförelseenheten '{comp}' finns inte i data.")
    if spec.get("standardenhet") and spec["standardenhet"] not in units:
        w.append(f"Standardenheten '{spec['standardenhet']}' finns inte i data.")
    missing = sum(1 for r in rows if r["varde"] is None)
    # celler som helt saknas i data (enhet × period × mått)
    have = {(r["enhet"], r["period"], r["matt"]) for r in rows if r["varde"] is not None}
    gaps = {}
    for k in ids:
        n = sum(1 for u in units for p in periods if (u, p, k) not in have)
        if n:
            gaps[k] = n
    if not spec.get("kalla"):
        w.append("Källa saknas – ange 'kalla'.")
    if not spec.get("uppdatering"):
        w.append("Uppdateringsrytm saknas – ange 'uppdatering' (t.ex. 'Månadsvis, den 10:e arbetsdagen').")
    stats = {"rader": len(rows), "enheter": units, "perioder": periods, "saknade_varden": missing, "luckor": gaps}
    return w, stats


def build_html(spec: dict, rows: list[dict], stats: dict) -> str:
    t = theme(spec.get("designuttryck", "datadriven"), spec.get("profil"))
    status = dict(STATUS)
    for k, c in status.items():
        if contrast_ratio(c, t["bg"]) < 4.5:
            status[k] = mix(c, t["text"], 0.4)
    accent = t["accent"]
    if contrast_ratio(accent, t["bg"]) < 3:
        accent = mix(accent, t["text"], 0.4)
    units = stats["enheter"]
    comp = spec.get("jamforelse")
    cfg = {
        "titel": spec.get("titel", "Dashboard"), "kalla": spec.get("kalla", ""), "uppdatering": spec.get("uppdatering", ""),
        "hamtad": spec.get("hamtad", ""), "enhetsnamn": spec.get("enhetsnamn", "Enhet"), "periodnamn": spec.get("periodnamn", "Period"),
        "jamforelse": comp if comp in units else None, "standardenhet": spec.get("standardenhet") or next((u for u in units if u != comp), units[0]),
        "matt": spec["matt"], "data": rows, "enheter": [u for u in units if u != comp] + ([comp] if comp in units else []),
        "perioder": stats["perioder"], "marginal": spec.get("status_marginal", 0.05), "noter": spec.get("noter", []),
        "status": status, "filnamn": spec.get("filnamn", "dashboarddata"),
    }
    data_json = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")
    e = html.escape
    org = e(spec.get("organisation", ""))
    css = CSS.replace("%BG%", t["bg"]).replace("%TEXT%", t["text"]).replace("%MUTED%", t["muted"]).replace("%ACCENT%", accent) \
        .replace("%ONACCENT%", readable_text(accent)).replace("%PANEL%", t["panel"]).replace("%FONT%", t["font_web"]) \
        .replace("%LINE%", mix(t["bg"], t["text"], 0.14)).replace("%GRID%", mix(t["bg"], t["text"], 0.09)) \
        .replace("%CONTEXT%", mix(t["bg"], t["text"], 0.3)).replace("%HEADFONT%", t["font_web"]) \
        .replace("%RADIUS%", f"{max(2, int(t.get('radius', 0) * 40))}px")
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(spec.get('titel', 'Dashboard'))}</title>
<style>{css}</style>
</head>
<body>
<a class="skip" href="#innehall">Hoppa till innehållet</a>
<header class="top">
  <div class="wrap">
    <p class="org">{org}</p>
    <h1>{e(spec.get('titel', 'Dashboard'))}</h1>
    <p class="sub">{e(spec.get('underrubrik', ''))}</p>
    <p class="meta"><span>{e(spec.get('kalla', ''))}</span>{' · <span>Data hämtad ' + e(spec['hamtad']) + '</span>' if spec.get('hamtad') else ''}{' · <span>Uppdateras: ' + e(spec['uppdatering']) + '</span>' if spec.get('uppdatering') else ''}</p>
  </div>
</header>
<nav class="filters" aria-label="Filter">
  <div class="wrap row">
    <label>{e(cfg['enhetsnamn'])} <select id="f-enhet"></select></label>
    <label>{e(cfg['periodnamn'])} <select id="f-period"></select></label>
    <span class="spacer"></span>
    <button type="button" id="b-csv">Exportera data (CSV)</button>
    <button type="button" id="b-print">Skriv ut</button>
  </div>
</nav>
<main id="innehall" class="wrap">
  <p id="summary" class="summary" aria-live="polite"></p>
  <section aria-labelledby="h-kpi"><h2 id="h-kpi" class="sr">Nyckeltal</h2><div id="tiles" class="tiles"></div></section>
  <section class="detail" aria-labelledby="h-detail">
    <h2 id="h-detail">Fördjupning: <span id="d-kpi"></span></h2>
    <div class="charts">
      <figure class="card"><figcaption id="c-line-cap"></figcaption><div id="c-line" class="chart"></div></figure>
      <figure class="card"><figcaption id="c-bar-cap"></figcaption><div id="c-bar" class="chart"></div></figure>
    </div>
    <p class="hint">Tabba till ett diagram och bläddra med piltangenterna. Samma uppgifter finns i tabellen nedan.</p>
  </section>
  <section aria-labelledby="h-table" class="card">
    <h2 id="h-table">Alla nyckeltal för <span id="t-unit"></span></h2>
    <div class="tablewrap"><table id="table"></table></div>
  </section>
  <section aria-labelledby="h-about" class="about">
    <h2 id="h-about">Om data och kvalitet</h2>
    <div id="about"></div>
  </section>
</main>
<footer class="wrap foot"><p>{e(spec.get('kalla', ''))}</p><p>Dashboarden är byggd med Skillverkets skill dashboarddesign. Statusmarkeringar och mål är egen bearbetning.</p></footer>
<div class="tip" id="tip" role="status" hidden></div>
<script type="application/json" id="cfg">{data_json}</script>
<script>{JS}</script>
</body>
</html>"""


CSS = r"""
:root { --bg:%BG%; --text:%TEXT%; --muted:%MUTED%; --accent:%ACCENT%; --on-accent:%ONACCENT%; --panel:%PANEL%; --line:%LINE%; --grid:%GRID%; --context:%CONTEXT%; --r:%RADIUS%; }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--panel); color: var(--text); font-family: %FONT%; font-size: 16px; line-height: 1.45; font-variant-numeric: tabular-nums; }
.wrap { max-width: 1320px; margin: 0 auto; padding: 0 28px; }
.skip { position: absolute; left: -999px; } .skip:focus { left: 12px; top: 12px; background: var(--bg); padding: 8px; z-index: 9; }
.top { background: var(--bg); border-bottom: 1px solid var(--line); padding: 26px 0 18px; }
.org { margin: 0; font-size: 13px; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
h1 { margin: 4px 0 2px; font-size: clamp(26px, 3vw, 36px); line-height: 1.15; font-family: %HEADFONT%; }
.sub { margin: 0; color: var(--muted); font-size: 17px; }
.meta { margin: 10px 0 0; font-size: 13px; color: var(--muted); }
.filters { position: sticky; top: 0; z-index: 4; background: var(--bg); border-bottom: 1px solid var(--line); box-shadow: 0 2px 8px rgba(0,0,0,.04); }
.row { display: flex; flex-wrap: wrap; gap: 12px 18px; align-items: center; padding-top: 10px; padding-bottom: 10px; }
.spacer { flex: 1; }
label { font-size: 14px; font-weight: 600; display: inline-flex; gap: 8px; align-items: center; }
select, button { font: inherit; font-size: 15px; min-height: 40px; padding: 6px 12px; border-radius: var(--r); border: 1px solid var(--muted); background: var(--bg); color: var(--text); }
button { cursor: pointer; font-weight: 600; }
button:hover { border-color: var(--accent); }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
.summary { font-size: 18px; margin: 22px 0 14px; max-width: 70ch; }
.summary strong { font-weight: 700; }
.tiles { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 16px; }
.tile { background: var(--bg); border: 1px solid var(--line); border-radius: var(--r); padding: 16px 16px 12px; display: flex; flex-direction: column; gap: 6px; position: relative; border-top: 4px solid var(--st, var(--context)); }
.tile[aria-current="true"] { box-shadow: 0 0 0 2px var(--accent); }
.tile h3 { margin: 0; font-size: 15px; line-height: 1.25; font-weight: 600; min-height: 2.5em; }
.tile .val { font-size: 36px; font-weight: 700; line-height: 1.05; letter-spacing: -.01em; }
.tile .val.na { color: var(--muted); }
.tile .val small { font-size: 16px; font-weight: 600; color: var(--muted); margin-left: 4px; }
.badge { display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 700; color: var(--st, var(--muted)); }
.badge .ic { display: inline-grid; place-items: center; width: 20px; height: 20px; border-radius: 50%; background: var(--st, var(--muted)); color: #fff; font-size: 12px; }
.cmp { margin: 2px 0 0; padding: 0; list-style: none; font-size: 13.5px; color: var(--muted); }
.cmp li { display: flex; flex-wrap: wrap; justify-content: space-between; column-gap: 8px; border-top: 1px dashed var(--line); padding: 3px 0; }
.cmp b { color: var(--text); font-weight: 600; white-space: nowrap; margin-left: auto; }
.spark { width: 100%; height: 40px; display: block; margin-top: 4px; }
.tile .more { align-self: flex-start; font-size: 13px; min-height: 32px; padding: 3px 10px; }
.tile .more[aria-pressed="true"] { background: var(--accent); color: var(--on-accent); border-color: var(--accent); }
.detail h2, .card h2, .about h2 { font-size: 21px; margin: 30px 0 12px; }
.card h2 { margin-top: 4px; }
.charts { display: grid; grid-template-columns: 1.25fr 1fr; gap: 16px; }
@media (max-width: 960px) { .charts { grid-template-columns: 1fr; } }
.card { background: var(--bg); border: 1px solid var(--line); border-radius: var(--r); padding: 16px 18px; margin: 0; }
section.card { margin-top: 24px; }
figcaption { font-weight: 700; font-size: 15px; margin-bottom: 6px; }
figcaption span { display: block; font-weight: 400; color: var(--muted); font-size: 13px; }
.chart svg { width: 100%; height: auto; display: block; overflow: visible; }
.chart svg:focus { outline: none; } .chart svg:focus-visible { outline: 3px solid var(--accent); outline-offset: 4px; }
.pt.is-focus { stroke: var(--text); stroke-width: 3px; }
.hint { color: var(--muted); font-size: 13px; }
.tablewrap { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
th, td { padding: 6px 10px; border-bottom: 1px solid var(--line); text-align: right; white-space: nowrap; }
th[scope="row"], thead th:first-child { text-align: left; white-space: normal; }
thead th { border-bottom: 2px solid var(--text); font-weight: 700; }
tr.cmp-row th, tr.cmp-row td { color: var(--muted); font-size: 13px; }
.about { columns: 2 380px; column-gap: 32px; }
.about h2 { column-span: all; }
.about article { break-inside: avoid; margin-bottom: 14px; }
.about h3 { margin: 0 0 4px; font-size: 15px; }
.about p { margin: 0 0 4px; font-size: 14px; }
.about .q { color: var(--muted); }
.foot { color: var(--muted); font-size: 13px; padding-top: 18px; padding-bottom: 40px; }
.tip { position: fixed; pointer-events: none; background: var(--text); color: var(--bg); padding: 6px 9px; border-radius: 4px; font-size: 13.5px; z-index: 10; max-width: 300px; transform: translate(-50%, calc(-100% - 10px)); }
.tip[hidden] { display: none; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
@media (prefers-reduced-motion: no-preference) { .tile { transition: box-shadow .15s; } }
@media print {
  body { background: #fff; font-size: 11pt; }
  .filters, .more, .hint, .skip, #b-csv, #b-print { display: none !important; }
  .tiles { grid-template-columns: repeat(3, 1fr); }
  .tile, .card, .about article { break-inside: avoid; }
  .charts { grid-template-columns: 1fr 1fr; }
  .wrap { max-width: none; padding: 0 8mm; }
  .top { border: 0; }
  @page { size: A4 landscape; margin: 10mm; }
}
"""

JS = r"""
(function () {
"use strict";
var C = JSON.parse(document.getElementById("cfg").textContent);
var NF = {}; function nf(d) { return NF[d] || (NF[d] = new Intl.NumberFormat("sv-SE", { minimumFractionDigits: d, maximumFractionDigits: d })); }
function fmt(v, d) { return v === null || v === undefined || isNaN(v) ? ".." : nf(d || 0).format(v).replace("-", "−"); }
function unitStr(u) { return !u ? "" : (u === "%" ? " %" : " " + u); }
function deltaUnit(u) { return u === "%" ? " p.e." : unitStr(u); }
function cmpOK(k) { return C.jamforelse && S.unit !== C.jamforelse && k.jamforbar !== false; }
function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
var IDX = {};
C.data.forEach(function (r) { IDX[r.enhet + "\u0001" + r.period + "\u0001" + r.matt] = r.varde; });
function get(k, u, p) { var v = IDX[u + "\u0001" + p + "\u0001" + k]; return v === undefined ? null : v; }
var KP = {}; C.matt.forEach(function (k) { KP[k.id] = k; });
var S = { unit: C.standardenhet, period: null, kpi: C.matt[0].id };
var periodsWithData = C.perioder.filter(function (p) { return C.data.some(function (r) { return r.period === p && r.varde !== null; }); });
S.period = periodsWithData[periodsWithData.length - 1];
var monthly = /^\d{4}-\d{2}$/.test(C.perioder[0] || "");
var MON = ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep", "okt", "nov", "dec"];
function plabel(p) { return monthly ? MON[+p.slice(5) - 1] + " " + p.slice(0, 4) : p; }
function prev(p) { var i = C.perioder.indexOf(p); return i > 0 ? C.perioder[i - 1] : null; }
function yearAgo(p) { if (!monthly) return null; var q = (+p.slice(0, 4) - 1) + p.slice(4); return C.perioder.indexOf(q) >= 0 ? q : null; }
function status(k, v) {
  if (v === null) return { key: "neutral", ic: "?", txt: "Uppgift saknas" };
  if (k.mal === undefined || k.mal === null || k.riktning === "ingen" || !k.riktning) return { key: "neutral", ic: "–", txt: k.mal === undefined || k.mal === null ? "Inget mål" : "Ingen riktning" };
  var m = +k.mal, marg = Math.max(Math.abs(m) * C.marginal, k.enhet === "tkr" || k.enhet === "kr" ? 0 : 0.0001);
  var good = k.riktning === "hogre_battre" ? v >= m : v <= m;
  var near = k.riktning === "hogre_battre" ? v >= m - marg : v <= m + marg;
  if (good) return { key: "bra", ic: "✓", txt: "Når målet" };
  if (near) return { key: "nara", ic: "!", txt: "Nära målet" };
  return { key: "samre", ic: "✕", txt: "Når inte målet" };
}
function change(k, a, b) {
  if (a === null || b === null) return { txt: "..", word: "" };
  var f = Math.pow(10, k.decimaler || 0), d = Math.round(a * f) / f - Math.round(b * f) / f, word = "oförändrat";  // som läsaren ser talen
  if (Math.abs(d) > 1e-9) {
    if (k.riktning === "hogre_battre") word = d > 0 ? "bättre" : "sämre";
    else if (k.riktning === "lagre_battre") word = d < 0 ? "bättre" : "sämre";
    else word = d > 0 ? "högre" : "lägre";
  }
  var dd = k.decimaler || 0;
  return { txt: (d > 0 ? "+" : d < 0 ? "−" : "±") + fmt(Math.abs(d), dd) + deltaUnit(k.enhet), word: word, arrow: Math.abs(d) < 1e-9 ? "→" : (d > 0 ? "↑" : "↓") };
}
// ---------------------------------------------------------------- filter
var fe = document.getElementById("f-enhet"), fp = document.getElementById("f-period");
C.enheter.forEach(function (u) { var o = document.createElement("option"); o.value = u; o.textContent = u + (u === C.jamforelse ? " (jämförelse)" : ""); fe.appendChild(o); });
C.perioder.slice().reverse().forEach(function (p) { var o = document.createElement("option"); o.value = p; o.textContent = plabel(p); fp.appendChild(o); });
fe.value = S.unit; fp.value = S.period;
fe.addEventListener("change", function () { S.unit = fe.value; render(); });
fp.addEventListener("change", function () { S.period = fp.value; render(); });
document.getElementById("b-print").addEventListener("click", function () { window.print(); });
document.getElementById("b-csv").addEventListener("click", function () {
  var lines = ["enhet;period;matt_id;matt;enhet_matt;varde"];
  C.data.forEach(function (r) { var k = KP[r.matt]; lines.push([r.enhet, r.period, r.matt, k ? k.namn : "", k ? (k.enhet || "") : "", r.varde === null ? "" : String(r.varde).replace(".", ",")].map(function (v) { v = String(v); return /[;"\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }).join(";")); });
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["\ufeff" + lines.join("\r\n")], { type: "text/csv;charset=utf-8" }));
  a.download = C.filnamn + ".csv"; document.body.appendChild(a); a.click(); a.remove();
});
// ---------------------------------------------------------------- SVG-hjälp
var NS = "http://www.w3.org/2000/svg";
function el(n, a, parent) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (parent) parent.appendChild(e); return e; }
function txt(parent, x, y, s, a) { var t = el("text", Object.assign({ x: x, y: y, "font-size": 12, fill: "var(--muted)" }, a || {}), parent); t.textContent = s; return t; }
function ticks(lo, hi, n) {
  if (hi === lo) { hi = lo + 1; }
  var raw = (hi - lo) / n, mag = Math.pow(10, Math.floor(Math.log10(raw))), step = [1, 2, 2.5, 5, 10].map(function (m) { return m * mag; }).find(function (s) { return s >= raw; });
  var out = [], v = Math.floor(lo / step) * step; while (v <= hi + step * 1e-6) { out.push(+v.toFixed(10)); v += step; }
  if (out[out.length - 1] < hi) out.push(out[out.length - 1] + step); return out;
}
var tip = document.getElementById("tip");
function navigable(svg, label) {
  svg.setAttribute("tabindex", "0"); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", label);
  var i = -1;
  svg.addEventListener("pointerover", function (e) { var p = e.target.closest("[data-tip]"); if (p) showTip(p); });
  svg.addEventListener("pointerout", function () { tip.hidden = true; });
  svg.addEventListener("blur", function () { tip.hidden = true; });
  svg.addEventListener("keydown", function (e) {
    var pts = svg.querySelectorAll("[data-tip]"); if (!pts.length) return;
    if (e.key === "Escape") { tip.hidden = true; return; }
    if (["ArrowRight", "ArrowLeft", "ArrowUp", "ArrowDown", "Home", "End"].indexOf(e.key) < 0) return;
    e.preventDefault(); if (pts[i]) pts[i].classList.remove("is-focus");
    i = e.key === "Home" ? 0 : e.key === "End" ? pts.length - 1 : (i + ((e.key === "ArrowRight" || e.key === "ArrowDown") ? 1 : -1) + pts.length) % pts.length;
    pts[i].classList.add("is-focus"); showTip(pts[i]); document.getElementById("summary").setAttribute("data-last", pts[i].getAttribute("data-tip"));
    live(pts[i].getAttribute("data-tip"));
  });
}
var liveEl = document.createElement("p"); liveEl.className = "sr"; liveEl.setAttribute("aria-live", "polite"); document.body.appendChild(liveEl);
function live(s) { liveEl.textContent = s; }
function showTip(p) { var r = p.getBoundingClientRect(); tip.textContent = p.getAttribute("data-tip"); tip.hidden = false; tip.style.left = (r.left + r.width / 2) + "px"; tip.style.top = r.top + "px"; }
function spark(k, u) {
  var W = 220, H = 40, svg = el("svg", { viewBox: "0 0 " + W + " " + H, class: "spark", "aria-hidden": "true", focusable: "false" });
  var P = C.perioder.slice(-12), vals = P.map(function (p) { return get(k.id, u, p); }), cv = C.jamforelse && u !== C.jamforelse && k.jamforbar !== false ? P.map(function (p) { return get(k.id, C.jamforelse, p); }) : [];
  var all = vals.concat(cv).filter(function (v) { return v !== null; }); if (all.length < 2) return svg;
  var lo = Math.min.apply(null, all), hi = Math.max.apply(null, all); if (k.mal !== undefined && k.mal !== null) { lo = Math.min(lo, k.mal); hi = Math.max(hi, k.mal); }
  var pad = (hi - lo) * 0.12 || 1; lo -= pad; hi += pad;
  function X(i) { return 4 + i * (W - 10) / Math.max(P.length - 1, 1); } function Y(v) { return H - 4 - (v - lo) / (hi - lo) * (H - 8); }
  if (k.mal !== undefined && k.mal !== null) el("line", { x1: 0, x2: W, y1: Y(k.mal), y2: Y(k.mal), stroke: "var(--context)", "stroke-dasharray": "2 3", "stroke-width": 1 }, svg);
  function path(vs, a) { var d = "", pen = false; vs.forEach(function (v, i) { if (v === null) { pen = false; return; } d += (pen ? "L" : "M") + X(i).toFixed(1) + " " + Y(v).toFixed(1); pen = true; }); if (d) el("path", Object.assign({ d: d, fill: "none" }, a), svg); }
  path(cv, { stroke: "var(--context)", "stroke-width": 1.5, "stroke-dasharray": "3 2" });
  path(vals, { stroke: "var(--accent)", "stroke-width": 2.2, "stroke-linejoin": "round" });
  var li = vals.map(function (v, i) { return v === null ? -1 : i; }).filter(function (i) { return i >= 0; }).pop();
  if (li !== undefined) el("circle", { cx: X(li), cy: Y(vals[li]), r: 3.2, fill: "var(--accent)" }, svg);
  return svg;
}
// ---------------------------------------------------------------- rutor
function tiles() {
  var box = document.getElementById("tiles"); box.innerHTML = "";
  var counts = { bra: 0, nara: 0, samre: 0, mal: 0 };
  C.matt.forEach(function (k) {
    var v = get(k.id, S.unit, S.period), st = status(k, v);
    if (k.mal !== undefined && k.mal !== null && v !== null && k.riktning !== "ingen") { counts.mal++; counts[st.key]++; }
    var p = prev(S.period), ch = change(k, v, p ? get(k.id, S.unit, p) : null);
    var ya = yearAgo(S.period), chy = ya ? change(k, v, get(k.id, S.unit, ya)) : null;
    var cvv = cmpOK(k) ? get(k.id, C.jamforelse, S.period) : null, chc = change(k, v, cvv);
    var art = document.createElement("article"); art.className = "tile"; art.style.setProperty("--st", C.status[st.key]);
    art.setAttribute("aria-current", S.kpi === k.id ? "true" : "false");
    var h = '<h3>' + esc(k.namn) + '</h3>' +
      (v === null ? '<div class="val na">..<small>uppgift saknas</small></div>' : '<div class="val">' + fmt(v, k.decimaler) + '<small>' + esc(k.enhet || "") + '</small></div>') +
      '<span class="badge"><span class="ic" aria-hidden="true">' + st.ic + '</span>' + st.txt + (k.mal !== undefined && k.mal !== null ? ' (mål ' + fmt(k.mal, k.decimaler) + unitStr(k.enhet) + ')' : '') + '</span><ul class="cmp">';
    if (p) h += '<li><span>Mot ' + esc(plabel(p)) + '</span><b>' + (ch.arrow || "") + ' ' + ch.txt + (ch.word ? ' · ' + ch.word : '') + '</b></li>';
    if (chy) h += '<li><span>Mot ' + esc(plabel(ya)) + '</span><b>' + (chy.arrow || "") + ' ' + chy.txt + (chy.word ? ' · ' + chy.word : '') + '</b></li>';
    if (cmpOK(k)) h += '<li><span>' + esc(C.jamforelse) + ' ' + fmt(cvv, k.decimaler) + unitStr(k.enhet) + '</span><b>' + (cvv === null || v === null ? 'uppgift saknas' : chc.txt + ' · ' + chc.word) + '</b></li>';
    h += '</ul>';
    art.innerHTML = h;
    art.appendChild(spark(k, S.unit));
    var b = document.createElement("button"); b.type = "button"; b.className = "more"; b.textContent = "Visa i diagrammen"; b.setAttribute("aria-pressed", S.kpi === k.id ? "true" : "false");
    b.addEventListener("click", function () { S.kpi = k.id; render(); document.getElementById("h-detail").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }); });
    art.appendChild(b); box.appendChild(art);
  });
  var s = '<strong>' + esc(S.unit) + ', ' + esc(plabel(S.period)) + ':</strong> ';
  s += counts.mal ? counts.bra + ' av ' + counts.mal + ' mått med mål når målet' + (counts.nara ? ', ' + counts.nara + ' är nära' : '') + (counts.samre ? ', ' + counts.samre + ' når inte målet' : '') + '.' : 'inga mål angivna för perioden.';
  var miss = C.matt.filter(function (k) { return get(k.id, S.unit, S.period) === null; }).length;
  if (miss) s += ' ' + miss + ' mått saknar uppgift för perioden.';
  document.getElementById("summary").innerHTML = s;
}
// ---------------------------------------------------------------- linjediagram
function lineChart() {
  var k = KP[S.kpi], box = document.getElementById("c-line"); box.innerHTML = "";
  var W = Math.max(box.clientWidth || 640, 420), H = 300, m = { l: 56, r: 130, t: 14, b: 30 };
  var svg = el("svg", { viewBox: "0 0 " + W + " " + H }, box);
  var P = C.perioder, units = C.enheter;
  var all = []; units.forEach(function (u) { P.forEach(function (p) { var v = get(k.id, u, p); if (v !== null) all.push(v); }); });
  if (k.mal !== undefined && k.mal !== null) all.push(+k.mal);
  if (!all.length) { txt(svg, 20, 40, "Uppgift saknas"); return; }
  var lo = Math.min.apply(null, all), hi = Math.max.apply(null, all);
  if (lo >= 0 && lo < hi * 0.35) lo = 0;
  var T = ticks(lo, hi, 4); lo = T[0]; hi = T[T.length - 1];
  function X(i) { return m.l + i * (W - m.l - m.r) / Math.max(P.length - 1, 1); } function Y(v) { return H - m.b - (v - lo) / (hi - lo) * (H - m.t - m.b); }
  T.forEach(function (v) { el("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v), stroke: "var(--grid)" }, svg); txt(svg, m.l - 8, Y(v) + 4, fmt(v, Math.abs(T[1] - T[0]) < 1 ? 1 : 0), { "text-anchor": "end" }); });
  var every = Math.ceil(P.length / Math.max(2, Math.floor((W - m.l - m.r) / 70)));
  P.forEach(function (p, i) { if (i % every === 0 || (i === P.length - 1 && (P.length - 1) % every >= every / 2)) txt(svg, X(i), H - 8, plabel(p), { "text-anchor": "middle" }); });
  if (k.mal !== undefined && k.mal !== null) { el("line", { x1: m.l, x2: W - m.r, y1: Y(k.mal), y2: Y(k.mal), stroke: "var(--text)", "stroke-dasharray": "5 4", "stroke-width": 1.2 }, svg); }
  var pi = P.indexOf(S.period); el("line", { x1: X(pi), x2: X(pi), y1: m.t, y2: H - m.b, stroke: "var(--context)", "stroke-width": 1 }, svg);
  var order = units.filter(function (u) { return u !== S.unit && u !== C.jamforelse; }).concat(C.jamforelse && C.jamforelse !== S.unit ? [C.jamforelse] : []).concat([S.unit]);
  var labels = [];
  if (k.mal !== undefined && k.mal !== null) labels.push({ u: "Mål " + fmt(k.mal, k.decimaler), y: Y(k.mal), col: "var(--muted)", main: false });
  order.forEach(function (u) {
    var main = u === S.unit, cmp = u === C.jamforelse && k.jamforbar !== false;
    if (u === C.jamforelse && !cmp && !main) return;
    var col = main ? "var(--accent)" : cmp ? "var(--text)" : "var(--context)";
    var d = "", pen = false;
    P.forEach(function (p, i) { var v = get(k.id, u, p); if (v === null) { pen = false; return; } d += (pen ? "L" : "M") + X(i).toFixed(1) + " " + Y(v).toFixed(1); pen = true; });
    if (d) el("path", { d: d, fill: "none", stroke: col, "stroke-width": main ? 3 : cmp ? 2 : 1.2, "stroke-dasharray": cmp && !main ? "5 3" : "none", "stroke-linejoin": "round", opacity: main || cmp ? 1 : 0.7 }, svg);
    if (main || (cmp && k.jamforbar !== false)) {
      P.forEach(function (p, i) { var v = get(k.id, u, p); if (v === null) return; var c = el("circle", { cx: X(i), cy: Y(v), r: main ? 4 : 3, fill: col, class: "pt", "data-tip": u + ", " + plabel(p) + ": " + fmt(v, k.decimaler) + unitStr(k.enhet) }, svg); });
      var li = -1; P.forEach(function (p, i) { if (get(k.id, u, p) !== null) li = i; });
      if (li >= 0) labels.push({ u: u, y: Y(get(k.id, u, P[li])), col: col, main: main });
    }
  });
  labels.sort(function (a, b) { return a.y - b.y; }); for (var i = 1; i < labels.length; i++) if (labels[i].y - labels[i - 1].y < 15) labels[i].y = labels[i - 1].y + 15;
  var over = labels.length ? labels[labels.length - 1].y - (H - m.b) : 0; if (over > 0) labels.forEach(function (l) { l.y -= over; });
  labels.forEach(function (l) { txt(svg, W - m.r + 6, l.y + 4, l.u, { fill: l.col, "font-weight": l.main ? 700 : 400, "font-size": 12.5 }); });
  var first = null, last = null; P.forEach(function (p) { var v = get(k.id, S.unit, p); if (v !== null) { if (first === null) first = [p, v]; last = [p, v]; } });
  var lbl = "Linjediagram: " + k.namn + " för " + S.unit + (first ? ", från " + fmt(first[1], k.decimaler) + " (" + plabel(first[0]) + ") till " + fmt(last[1], k.decimaler) + unitStr(k.enhet) + " (" + plabel(last[0]) + ")" : ", uppgift saknas") + ". Grå linjer visar övriga enheter" + (C.jamforelse ? ", streckad linje " + C.jamforelse : "") + ".";
  navigable(svg, lbl);
  document.getElementById("c-line-cap").innerHTML = "Utveckling över tid<span>" + esc(k.namn) + unitStr(k.enhet) + " · " + esc(S.unit) + " markerad" + (C.jamforelse ? ", " + esc(C.jamforelse) + " streckad" : "") + ", övriga enheter grå</span>";
}
// ---------------------------------------------------------------- stapeldiagram
function barChart() {
  var k = KP[S.kpi], box = document.getElementById("c-bar"); box.innerHTML = "";
  var rows = C.enheter.filter(function (u) { return u !== C.jamforelse || k.jamforbar !== false; }).map(function (u) { return { u: u, v: get(k.id, u, S.period) }; });
  var have = rows.filter(function (r) { return r.v !== null; }), miss = rows.filter(function (r) { return r.v === null; });
  have.sort(function (a, b) { return k.riktning === "lagre_battre" ? a.v - b.v : b.v - a.v; });
  var W = Math.max(box.clientWidth || 480, 360), rh = 30, m = { l: 150, r: 70, t: 8, b: 26 }, H = m.t + m.b + rh * have.length + (miss.length ? 26 : 0);
  var svg = el("svg", { viewBox: "0 0 " + W + " " + H }, box);
  if (!have.length) { txt(svg, 10, 30, "Uppgift saknas för perioden"); return; }
  var vals = have.map(function (r) { return r.v; }); if (k.mal !== undefined && k.mal !== null) vals.push(+k.mal);
  var lo = Math.min(0, Math.min.apply(null, vals)), hi = Math.max(0, Math.max.apply(null, vals)), T = ticks(lo, hi, 4); lo = T[0]; hi = T[T.length - 1];
  function X(v) { return m.l + (v - lo) / (hi - lo) * (W - m.l - m.r); }
  var mix0 = "var(--context)";
  T.forEach(function (v) { el("line", { x1: X(v), x2: X(v), y1: m.t, y2: H - m.b - (miss.length ? 26 : 0), stroke: v === 0 ? "var(--muted)" : "var(--grid)" }, svg); txt(svg, X(v), H - 8 - (miss.length ? 26 : 0), fmt(v, Math.abs(T[1] - T[0]) < 1 ? 1 : 0), { "text-anchor": "middle" }); });
  if (k.mal !== undefined && k.mal !== null) { var mx = X(k.mal); el("line", { x1: mx, x2: mx, y1: m.t - 4, y2: m.t + rh * have.length, stroke: "var(--text)", "stroke-width": 1.6, "stroke-dasharray": "4 3" }, svg); }
  have.forEach(function (r, i) {
    var y = m.t + i * rh, main = r.u === S.unit, cmp = r.u === C.jamforelse;
    var col = main ? "var(--accent)" : cmp ? "var(--text)" : mix0;
    txt(svg, m.l - 10, y + rh / 2 + 4, r.u, { "text-anchor": "end", fill: "var(--text)", "font-weight": main ? 700 : 400, "font-size": 13 });
    var x0 = X(Math.max(lo, Math.min(0, r.v))), x1 = X(Math.max(0, r.v));
    if (r.v < 0) { x0 = X(r.v); x1 = X(0); }
    el("rect", { x: x0, y: y + 5, width: Math.max(1, x1 - x0), height: rh - 10, fill: col, rx: 2, class: "pt", "data-tip": r.u + ", " + plabel(S.period) + ": " + fmt(r.v, k.decimaler) + unitStr(k.enhet) }, svg);
    var inside = x1 - x0 > 46, onDark = main || cmp;
    txt(svg, inside ? (r.v < 0 ? x0 + 6 : x1 - 6) : (r.v < 0 ? X(0) : x1) + 6, y + rh / 2 + 4, fmt(r.v, k.decimaler), { fill: inside && onDark ? (main ? "var(--on-accent)" : "var(--bg)") : "var(--text)", "font-weight": main ? 700 : 400, "font-size": 12.5, "text-anchor": inside && r.v >= 0 ? "end" : "start" });
  });
  if (miss.length) txt(svg, m.l, H - 6, "Uppgift saknas: " + miss.map(function (r) { return r.u; }).join(", "), { "font-style": "italic" });
  navigable(svg, "Stapeldiagram: " + k.namn + ", " + plabel(S.period) + ". Högst " + have[0].u + " (" + fmt(have[0].v, k.decimaler) + "), lägst " + have[have.length - 1].u + " (" + fmt(have[have.length - 1].v, k.decimaler) + ")." + (miss.length ? " Uppgift saknas för " + miss.length + " enheter." : ""));
  document.getElementById("c-bar-cap").innerHTML = "Jämförelse mellan enheter<span>" + esc(k.namn) + unitStr(k.enhet) + ", " + esc(plabel(S.period)) + (k.riktning === "ingen" ? ", sorterat efter värde" : ", bäst överst") + (k.mal !== undefined && k.mal !== null ? ", streckad linje = mål" : "") + "</span>";
}
// ---------------------------------------------------------------- tabell och om data
function table() {
  var P = C.perioder.slice(-8), tb = document.getElementById("table");
  document.getElementById("t-unit").textContent = S.unit;
  var h = '<caption class="sr">Alla nyckeltal för ' + esc(S.unit) + ' de senaste perioderna' + (C.jamforelse ? ', med ' + esc(C.jamforelse) + ' som jämförelse' : '') + '</caption><thead><tr><th scope="col">Nyckeltal</th>' + P.map(function (p) { return '<th scope="col">' + esc(plabel(p)) + '</th>'; }).join("") + '<th scope="col">Mål</th></tr></thead><tbody>';
  C.matt.forEach(function (k) {
    h += '<tr><th scope="row">' + esc(k.namn) + (k.enhet ? ' (' + esc(k.enhet) + ')' : '') + '</th>' + P.map(function (p) { return '<td>' + fmt(get(k.id, S.unit, p), k.decimaler) + '</td>'; }).join("") + '<td>' + (k.mal !== undefined && k.mal !== null ? fmt(k.mal, k.decimaler) : '–') + '</td></tr>';
    if (cmpOK(k)) h += '<tr class="cmp-row"><th scope="row">' + esc(C.jamforelse) + '</th>' + P.map(function (p) { return '<td>' + fmt(get(k.id, C.jamforelse, p), k.decimaler) + '</td>'; }).join("") + '<td></td></tr>';
  });
  tb.innerHTML = h + '</tbody>';
}
function about() {
  var h = "";
  C.matt.forEach(function (k) {
    var dir = { hogre_battre: "Högre värde är bättre.", lagre_battre: "Lägre värde är bättre.", ingen: "Varken högt eller lågt är i sig bättre – läs i sammanhang." }[k.riktning || "ingen"];
    h += '<article><h3>' + esc(k.namn) + (k.id ? ' <span class="q">(' + esc(k.id) + ')</span>' : '') + '</h3><p>' + esc(k.beskrivning || "") + ' ' + dir + (k.mal !== undefined && k.mal !== null ? ' Mål: ' + fmt(k.mal, k.decimaler) + unitStr(k.enhet) + '.' : '') + '</p>' + (k.kvalitet ? '<p class="q">Kvalitet: ' + esc(k.kvalitet) + '</p>' : '') + '</article>';
  });
  h += '<article><h3>Allmänt</h3>' + C.noter.map(function (n) { return '<p>' + esc(n) + '</p>'; }).join("") + '<p>Förändringar för andelar anges i procentenheter (p.e.).</p><p>Status: ✓ når målet, ! nära målet (inom ' + nf(0).format(C.marginal * 100) + ' % av målvärdet), ✕ når inte målet, – inget mål, ? uppgift saknas. Färgen förstärker men bär aldrig ensam informationen.</p>' + (C.uppdatering ? '<p>Uppdatering: ' + esc(C.uppdatering) + '</p>' : '') + '<p>' + esc(C.kalla) + (C.hamtad ? ' Hämtad ' + esc(C.hamtad) + '.' : '') + '</p></article>';
  document.getElementById("about").innerHTML = h;
}
function render() {
  document.getElementById("d-kpi").textContent = KP[S.kpi].namn;
  tiles(); lineChart(); barChart(); table();
}
about(); render();
var rt; window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { lineChart(); barChart(); }, 150); });
window.addEventListener("beforeprint", function () { lineChart(); barChart(); });
})();
"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Bygger en fristående, interaktiv HTML-dashboard från CSV/JSON och en specifikation.",
                                 epilog="Se references/specifikation.md för fälten.")
    ap.add_argument("spec", help="JSON-specifikation")
    ap.add_argument("--out", "-o", help="utfil (.html)")
    ap.add_argument("--kontroll", action="store_true", help="validera utan att skriva fil")
    a = ap.parse_args(argv)
    sp = Path(a.spec)
    try:
        spec = json.loads(sp.read_text(encoding="utf-8"))
        rows = read_data(spec, sp.parent)
        warnings, stats = validate(spec, rows)
    except json.JSONDecodeError as e:
        tips = " Ange en JSON-specifikation och peka ut CSV-filen med 'data_fil'." if sp.suffix.lower() != ".json" else ""
        print(f"FEL: {sp} är inte giltig JSON (rad {e.lineno}, kolumn {e.colno}).{tips}", file=sys.stderr)
        return 2
    except (OSError, Fel) as e:
        print(f"FEL: {e}", file=sys.stderr)
        return 2
    print(f"Dashboard: {spec.get('titel', '(utan rubrik)')}")
    print(f"  {stats['rader']} rader, {len(spec['matt'])} nyckeltal, {len(stats['enheter'])} enheter, "
          f"{len(stats['perioder'])} perioder ({stats['perioder'][0]}–{stats['perioder'][-1]})")
    if stats["saknade_varden"] or stats["luckor"]:
        lu = ", ".join(f"{k}: {n}" for k, n in stats["luckor"].items())
        print(f"  Saknade uppgifter (visas som '..', aldrig som noll): {stats['saknade_varden']} tomma värden; luckor per mått – {lu or 'inga'}")
    if warnings:
        print("  Varningar:")
        for w in warnings:
            print(f"   - {w}")
    if a.kontroll:
        return 0
    if not a.out:
        print("Ingen utfil angiven (--out). Inget skrevs.", file=sys.stderr)
        return 1
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_html(spec, rows, stats), encoding="utf-8")
    print(f"  Skrev {out} ({out.stat().st_size // 1024} kB, fristående – inga externa resurser)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

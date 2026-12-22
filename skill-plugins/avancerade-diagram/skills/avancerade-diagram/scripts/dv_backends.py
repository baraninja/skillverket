# SPDX-License-Identifier: Apache-2.0
"""Baksidor som ritar en Scene: SVG (CLI), fristående interaktiv HTML (inline SVG + JS, utan CDN) och
PNG/PDF via matplotlib (fungerar i Copilots kodmiljö). Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import html
import json

from dv_core import Fmt, Scene

# ------------------------------------------------------------------ SVG

_ANCHOR = {"start": "start", "middle": "middle", "end": "end"}


def _esc(s) -> str:
    return html.escape(str(s), quote=True)


def _f(v) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def _meta_attrs(it, interactive=False) -> str:
    m = it.get("meta") or {}
    a = ""
    if m.get("series"):
        a += f' data-series="{_esc(m["series"])}"'
    if m.get("key"):
        a += f' data-key="{_esc(m["key"])}"'
    if m.get("tip"):
        a += f' data-tip="{_esc(m["tip"])}" class="mark"'
    if m.get("legend"):
        a += ' data-legend="1"'
    if m.get("frame_label"):
        a += ' data-frame-label="1"'
    return a


def _title_child(it) -> str:
    tip = (it.get("meta") or {}).get("tip")
    return f"<title>{_esc(tip)}</title>" if tip else ""


def svg_body(sc: Scene) -> str:
    t = sc.t
    out = []
    for it in sc.items:
        k = it["k"]
        op = f' opacity="{_f(it["opacity"])}"' if it.get("opacity", 1) != 1 else ""
        ma = _meta_attrs(it)
        tc = _title_child(it)
        if k == "rect":
            fill = "url(#skillverket-hatch)" if it.get("hatch") else it["fill"]
            st = f' stroke="{it["stroke"]}" stroke-width="{_f(it["sw"])}"' if it.get("stroke") else ""
            rx = f' rx="{_f(it["rx"])}"' if it.get("rx") else ""
            el = (f'<rect x="{_f(it["x"])}" y="{_f(it["y"])}" width="{_f(max(it["w"], 0))}" height="{_f(max(it["h"], 0))}"'
                  f' fill="{fill}"{st}{rx}{op}{ma}')
        elif k == "line":
            da = f' stroke-dasharray="{it["dash"]}"' if it.get("dash") else ""
            cap = f' stroke-linecap="{it["cap"]}"' if it.get("cap", "butt") != "butt" else ""
            el = (f'<line x1="{_f(it["x1"])}" y1="{_f(it["y1"])}" x2="{_f(it["x2"])}" y2="{_f(it["y2"])}" stroke="{it["stroke"]}"'
                  f' stroke-width="{_f(it["sw"])}"{da}{cap}{op}{ma}')
        elif k == "poly":
            pts = " ".join(f"{_f(x)},{_f(y)}" for x, y in it["pts"])
            tag = "polygon" if it.get("closed") else "polyline"
            fill = it.get("fill") or "none"
            st = f' stroke="{it["stroke"]}" stroke-width="{_f(it["sw"])}" stroke-linejoin="round" stroke-linecap="round"' if it.get("stroke") else ""
            da = f' stroke-dasharray="{it["dash"]}"' if it.get("dash") else ""
            el = f'<{tag} points="{pts}" fill="{fill}"{st}{da}{op}{ma}'
        elif k == "path":
            d = []
            for c in it["cmds"]:
                d.append(c[0] + " ".join(_f(v) for v in c[1:]))
            st = f' stroke="{it["stroke"]}" stroke-width="{_f(it["sw"])}"' if it.get("stroke") else ""
            el = f'<path d="{" ".join(d)}" fill="{it.get("fill") or "none"}"{st}{op}{ma}'
        elif k == "circle":
            st = f' stroke="{it["stroke"]}" stroke-width="{_f(it["sw"])}"' if it.get("stroke") else ""
            el = f'<circle cx="{_f(it["cx"])}" cy="{_f(it["cy"])}" r="{_f(it["r"])}" fill="{it["fill"]}"{st}{op}{ma}'
        elif k == "text":
            fam = ' font-family="var(--skillverket-heading, inherit)"' if it.get("role") == "heading" else ""
            w = ' font-weight="700"' if it["weight"] == "bold" else ""
            itl = ' font-style="italic"' if it.get("italic") else ""
            rot = f' transform="rotate({it["rotate"]} {_f(it["x"])} {_f(it["y"])})"' if it.get("rotate") else ""
            halo = ' class="halo"' if it.get("halo") and "class=" not in ma else ""
            el = (f'<text x="{_f(it["x"])}" y="{_f(it["y"])}" font-size="{_f(it["size"])}" fill="{it["fill"]}"'
                  f' text-anchor="{_ANCHOR[it["anchor"]]}"{w}{itl}{fam}{rot}{halo}{op}{ma}>{_esc(it["s"])}{tc}</text>')
            out.append(el)
            continue
        else:
            continue
        out.append(el + (f">{tc}</{el.split()[0][1:]}>" if tc else "/>"))
    return "\n".join(out)


def svg_document(sc: Scene, title: str, desc: str, animate: bool = False, standalone: bool = True, uid: str = "skillverket") -> str:
    t = sc.t
    anim = ""
    if animate:
        anim = """@media (prefers-reduced-motion: no-preference) {
  .mark { animation: skillverket-in .7s cubic-bezier(.2,.7,.2,1) both; transform-box: fill-box; transform-origin: center bottom; }
  @keyframes skillverket-in { from { opacity: 0; transform: scaleY(.6); } to { opacity: 1; transform: none; } }
}"""
    xmlns = ' xmlns="http://www.w3.org/2000/svg"' if standalone else ""
    head_font = t.get("font_web")
    return f"""<svg{xmlns} viewBox="0 0 {_f(sc.w)} {_f(sc.h)}" width="{_f(sc.w)}" height="{_f(sc.h)}" role="img" aria-labelledby="{uid}-t {uid}-d" font-family="{_esc(t['font'])}" style="--skillverket-heading:{_esc(head_font)}">
<title id="{uid}-t">{_esc(title)}</title>
<desc id="{uid}-d">{_esc(desc)}</desc>
<defs><pattern id="skillverket-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="{t['context_light']}"/><line x1="0" y1="0" x2="0" y2="6" stroke="{t['context']}" stroke-width="1.6"/></pattern></defs>
<style>text {{ font-variant-numeric: tabular-nums; }} .halo, text.mark {{ paint-order: stroke; stroke: {t['bg']}; stroke-width: 3px; stroke-linejoin: round; }} {anim}</style>
<rect width="100%" height="100%" fill="{t['bg']}"/>
{svg_body(sc)}
</svg>"""


# ------------------------------------------------------------------ HTML

def _fmt_cell(v, fmt: Fmt):
    if v is None:
        return ".."
    if isinstance(v, (int, float)):
        dec = fmt.dec if isinstance(v, float) and not float(v).is_integer() else 0
        return fmt(v, dec=dec, suffix=False) if fmt.div == 1 else fmt(v, suffix=False)
    return str(v)


def _label_cell(v):
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return ".." if v is None else str(v)


def html_document(res, spec: dict) -> str:
    t = res.theme
    sc = res.scene
    fmt = Fmt(spec.get("format"))
    title = spec.get("titel", "Diagram")
    svg = svg_document(sc, title, res.alt, animate=bool(spec.get("animera")), standalone=False, uid="svdiag")
    frames = [svg_document(s, title, res.alt, standalone=False, uid="svdiag") for _, s in res.frames] if res.frames else []
    labels = [str(l) for l, _ in res.frames]
    series = list(dict.fromkeys((it.get("meta") or {}).get("series") for it in sc.items if (it.get("meta") or {}).get("series")))
    tbl = res.table
    head = "".join(f"<th scope=\"col\">{_esc(c)}</th>" for c in tbl["kolumner"])
    body = "".join("<tr>" + "".join((f"<th scope=\"row\">{_esc(_label_cell(v))}</th>" if i == 0 else f"<td>{_esc(_fmt_cell(v, fmt))}</td>")
                                    for i, v in enumerate(r)) + "</tr>" for r in tbl["rader"])
    csv_rows = [tbl["kolumner"]] + [[("" if v is None else (str(v).replace(".", ",") if isinstance(v, float) else v)) for v in r] for r in tbl["rader"]]
    toggles = ""
    if len(series) >= 2 and len(series) <= 12:
        toggles = '<div class="toggles" role="group" aria-label="Visa eller dölj serier">' + "".join(
            f'<button type="button" aria-pressed="true" data-toggle="{_esc(s)}">{_esc(s)}</button>' for s in series) + "</div>"
    player = ""
    if frames:
        player = (f'<div class="player"><button type="button" id="play" aria-label="Spela upp">▶ Spela</button>'
                  f'<label for="frame">Tidpunkt <output id="flabel">{_esc(labels[0])}</output></label>'
                  f'<input type="range" id="frame" min="0" max="{len(frames) - 1}" value="0" step="1" aria-valuetext="{_esc(labels[0])}"></div>')
    data_json = json.dumps({"frames": frames, "labels": labels, "csv": csv_rows,
                            "file": (spec.get("filnamn") or "diagramdata") + ".csv"}, ensure_ascii=False).replace("</", "<\\/")
    src = spec.get("kalla", "")
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_esc(title)}</title>
<style>
:root {{ --bg:{t['bg']}; --text:{t['text']}; --muted:{t['muted']}; --accent:{t['accent']}; --panel:{t['panel']}; --grid:{t['grid']}; --on-accent:{t['on_accent']}; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--text); font-family: {t['font_web']}; line-height: 1.45; }}
main {{ max-width: {int(sc.w) + 48}px; margin: 0 auto; padding: 24px; }}
.chart {{ position: relative; }}
.chart svg {{ width: 100%; height: auto; display: block; }}
.chart svg:focus {{ outline: none; }}
.chart svg:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 4px; }}
.mark.is-focus {{ stroke: var(--text) !important; stroke-width: 2.5px !important; }}
.dim:not([opacity="0"]) {{ opacity: .08 !important; transition: opacity .2s; }}
.tip {{ position: absolute; pointer-events: none; background: var(--text); color: var(--bg); padding: 6px 9px; border-radius: 4px; font-size: 14px; max-width: 320px; box-shadow: 0 4px 14px rgba(0,0,0,.18); transform: translate(-50%, calc(-100% - 12px)); white-space: normal; z-index: 5; }}
.tip[hidden] {{ display: none; }}
.toggles, .player, .actions {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 12px 0; }}
button {{ font: inherit; font-size: 14px; padding: 6px 12px; border-radius: 4px; border: 1px solid var(--muted); background: var(--bg); color: var(--text); cursor: pointer; min-height: 36px; }}
button[aria-pressed="true"] {{ background: var(--accent); color: var(--on-accent); border-color: var(--accent); }}
button:focus-visible, input:focus-visible, summary:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 2px; }}
input[type=range] {{ width: min(420px, 60vw); accent-color: var(--accent); }}
details {{ margin-top: 10px; border-top: 1px solid var(--grid); padding-top: 8px; }}
summary {{ cursor: pointer; font-weight: 600; padding: 6px 0; }}
table {{ border-collapse: collapse; font-size: 14px; font-variant-numeric: tabular-nums; margin: 8px 0 16px; }}
th, td {{ border-bottom: 1px solid var(--grid); padding: 5px 10px; text-align: right; }}
th:first-child, thead th:first-child {{ text-align: left; }}
thead th {{ border-bottom: 2px solid var(--text); }}
.hint {{ color: var(--muted); font-size: 13px; }}
.sr {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }}
@media print {{ .toggles, .player, .actions, .hint {{ display: none; }} details {{ display: block; }} details > * {{ display: block; }} }}
@media (prefers-reduced-motion: reduce) {{ * {{ transition: none !important; animation: none !important; }} }}
</style>
</head>
<body>
<main>
<div class="chart" id="chart">{svg}<div class="tip" id="tip" role="status" hidden></div></div>
{toggles}
<p class="sr" aria-live="polite" id="live"></p>
{player}
<div class="actions"><button type="button" id="csv">Ladda ned data (CSV)</button><span class="hint">Tangentbord: Tabba till diagrammet och bläddra med piltangenterna. Esc döljer etiketten.</span></div>
<details><summary>Beskrivning av diagrammet</summary><p>{_esc(res.alt)}</p></details>
<details><summary>Datatabell</summary><div style="overflow-x:auto"><table><caption class="sr">{_esc(title)}</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div><p class="hint">{_esc(src)}</p></details>
</main>
<script type="application/json" id="skillverket-data">{data_json}</script>
<script>
(function () {{
  "use strict";
  var D = JSON.parse(document.getElementById("skillverket-data").textContent);
  var chart = document.getElementById("chart"), tip = document.getElementById("tip"), live = document.getElementById("live");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var hidden = {{}};
  var idx = -1;
  function svg() {{ return chart.querySelector("svg"); }}
  function marks() {{ return Array.prototype.filter.call(svg().querySelectorAll("[data-tip]"), function (e) {{ return !e.classList.contains("dim"); }}); }}
  function place(el) {{
    var r = el.getBoundingClientRect(), c = chart.getBoundingClientRect();
    tip.style.left = (r.left + r.width / 2 - c.left) + "px";
    tip.style.top = (r.top - c.top) + "px";
  }}
  function show(el) {{ tip.textContent = el.getAttribute("data-tip"); tip.hidden = false; place(el); }}
  function hide() {{ tip.hidden = true; }}
  function bind() {{
    var s = svg();
    s.setAttribute("tabindex", "0");
    s.addEventListener("pointerover", function (e) {{ var m = e.target.closest("[data-tip]"); if (m) show(m); }});
    s.addEventListener("pointerout", function (e) {{ if (e.target.closest("[data-tip]")) hide(); }});
    s.addEventListener("keydown", function (e) {{
      var ms = marks(); if (!ms.length) return;
      var k = e.key;
      if (k === "Escape") {{ hide(); return; }}
      if (["ArrowRight", "ArrowDown", "ArrowLeft", "ArrowUp", "Home", "End"].indexOf(k) < 0) return;
      e.preventDefault();
      if (idx >= 0 && ms[idx]) ms[idx].classList.remove("is-focus");
      if (k === "Home") idx = 0; else if (k === "End") idx = ms.length - 1;
      else idx = (idx + ((k === "ArrowRight" || k === "ArrowDown") ? 1 : -1) + ms.length) % ms.length;
      ms[idx].classList.add("is-focus"); show(ms[idx]); live.textContent = ms[idx].getAttribute("data-tip");
    }});
    s.addEventListener("blur", function () {{ hide(); }});
    applyHidden();
  }}
  function applyHidden() {{
    Array.prototype.forEach.call(svg().querySelectorAll("[data-series]"), function (el) {{
      var off = hidden[el.getAttribute("data-series")] && !el.hasAttribute("data-legend");
      el.classList.toggle("dim", !!off);
    }});
  }}
  Array.prototype.forEach.call(document.querySelectorAll("[data-toggle]"), function (b) {{
    b.addEventListener("click", function () {{
      var s = b.getAttribute("data-toggle"); hidden[s] = !hidden[s];
      b.setAttribute("aria-pressed", hidden[s] ? "false" : "true"); applyHidden();
      live.textContent = s + (hidden[s] ? " dold" : " visas");
    }});
  }});
  document.getElementById("csv").addEventListener("click", function () {{
    var txt = D.csv.map(function (r) {{ return r.map(function (v) {{ v = String(v); return /[";\\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }}).join(";"); }}).join("\\r\\n");
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob(["\\ufeff" + txt], {{ type: "text/csv;charset=utf-8" }}));
    a.download = D.file; document.body.appendChild(a); a.click(); a.remove();
  }});
  // Animering mellan bildrutor: interpolerar element med samma data-key.
  var NUM = ["x", "y", "width", "height", "cx", "cy", "r", "x1", "x2", "y1", "y2"];
  function go(i) {{
    var tmp = document.createElement("div"); tmp.innerHTML = D.frames[i];
    var next = tmp.querySelector("svg"), cur = svg();
    document.getElementById("flabel").textContent = D.labels[i];
    document.getElementById("frame").setAttribute("aria-valuetext", D.labels[i]);
    live.textContent = "Visar " + D.labels[i];
    var done = false;
    function swap() {{ if (done) return; done = true; cur.replaceWith(next); idx = -1; bind(); }}
    if (reduce) {{ swap(); return; }}
    var pairs = [];
    Array.prototype.forEach.call(next.querySelectorAll("[data-key]"), function (n) {{
      var o = cur.querySelector('[data-key="' + CSS.escape(n.getAttribute("data-key")) + '"]');
      if (!o) return;
      var a = {{}};
      NUM.forEach(function (p) {{ if (n.hasAttribute(p) && o.hasAttribute(p)) a[p] = [parseFloat(o.getAttribute(p)), parseFloat(n.getAttribute(p))]; }});
      pairs.push([o, a]);
    }});
    var t0 = null, dur = 650;
    var fl = cur.querySelector("[data-frame-label]"); if (fl) fl.textContent = D.labels[i];
    function step(ts) {{
      if (t0 === null) t0 = ts;
      var k = Math.min(1, (ts - t0) / dur), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      pairs.forEach(function (p) {{ for (var q in p[1]) p[0].setAttribute(q, p[1][q][0] + (p[1][q][1] - p[1][q][0]) * e); }});
      if (k < 1 && !done) requestAnimationFrame(step); else swap();
    }}
    requestAnimationFrame(step);
    setTimeout(swap, dur + 200);  // reserv om webbläsaren stryper animationsramar
  }}
  if (D.frames.length) {{
    var range = document.getElementById("frame"), play = document.getElementById("play"), timer = null;
    range.addEventListener("input", function () {{ go(+range.value); }});
    play.addEventListener("click", function () {{
      if (timer) {{ clearInterval(timer); timer = null; play.textContent = "▶ Spela"; return; }}
      play.textContent = "❚❚ Pausa";
      timer = setInterval(function () {{
        var v = (+range.value + 1) % D.frames.length; range.value = v; go(v);
        if (v === D.frames.length - 1) {{ clearInterval(timer); timer = null; play.textContent = "▶ Spela"; }}
      }}, reduce ? 1600 : 1100);
    }});
  }}
  bind();
}})();
</script>
</body>
</html>"""


# ------------------------------------------------------------------ matplotlib

def mpl_save(sc: Scene, path: str, dpi_scale: float = 2.0):
    """Ritar scenen med matplotlib och sparar som PNG eller PDF (efter filändelse)."""
    import logging
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import patches, patheffects
    from matplotlib.path import Path as MPath

    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    t = sc.t
    serif = "Georgia" in t.get("font_web", "")
    fams = [t.get("font_body", "Arial"), "Segoe UI", "Helvetica Neue", "Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"]
    matplotlib.rcParams.update({
        "font.family": "serif" if serif else "sans-serif",
        ("font.serif" if serif else "font.sans-serif"): ([t.get("font_body"), "Georgia", "DejaVu Serif"] if serif else fams),
        "lines.scale_dashes": False, "pdf.fonttype": 42, "svg.fonttype": "none", "hatch.linewidth": 1.0,
    })
    PT = 0.72  # 1 px = 0.72 pt när figuren är W/100 tum vid 100 dpi
    fig = plt.figure(figsize=(sc.w / 100, sc.h / 100), dpi=100)
    fig.patch.set_facecolor(t["bg"])
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, sc.w)
    ax.set_ylim(sc.h, 0)
    ax.axis("off")
    z = 1

    def dash(d):
        if not d:
            return "-"
        parts = [float(x) * PT for x in str(d).split()]
        return (0, tuple(parts))

    for it in sc.items:
        z += 0.001
        k = it["k"]
        op = it.get("opacity", 1)
        if k == "rect":
            fill = it["fill"]
            p = patches.Rectangle((it["x"], it["y"]), it["w"], it["h"], linewidth=(it.get("sw") or 0) * PT,
                                  edgecolor=it.get("stroke") or "none", facecolor="none" if fill == "none" else fill,
                                  alpha=op, zorder=z, hatch="////" if it.get("hatch") else None)
            if it.get("hatch"):
                p.set_edgecolor(t["context"])
                p.set_linewidth(0)
            ax.add_patch(p)
        elif k == "line":
            ax.plot([it["x1"], it["x2"]], [it["y1"], it["y2"]], color=it["stroke"], linewidth=it["sw"] * PT,
                    linestyle=dash(it.get("dash")), alpha=op, zorder=z, solid_capstyle=it.get("cap", "butt"))
        elif k == "poly":
            pts = it["pts"]
            if it.get("closed") or it.get("fill"):
                ax.add_patch(patches.Polygon(pts, closed=True, facecolor=it.get("fill") or "none",
                                             edgecolor=it.get("stroke") or "none", linewidth=(it.get("sw") or 0) * PT if it.get("stroke") else 0,
                                             alpha=op, zorder=z))
            else:
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=it["stroke"], linewidth=it["sw"] * PT,
                        linestyle=dash(it.get("dash")), alpha=op, zorder=z, solid_joinstyle="round", solid_capstyle="round")
        elif k == "path":
            verts, codes = [], []
            for c in it["cmds"]:
                if c[0] == "M":
                    verts.append(c[1:3]); codes.append(MPath.MOVETO)
                elif c[0] == "L":
                    verts.append(c[1:3]); codes.append(MPath.LINETO)
                elif c[0] == "C":
                    verts += [c[1:3], c[3:5], c[5:7]]; codes += [MPath.CURVE4] * 3
                elif c[0] == "Z":
                    verts.append(verts[0]); codes.append(MPath.CLOSEPOLY)
            ax.add_patch(patches.PathPatch(MPath(verts, codes), facecolor=it.get("fill") or "none",
                                           edgecolor=it.get("stroke") or "none", linewidth=(it.get("sw") or 0) * PT if it.get("stroke") else 0,
                                           alpha=op, zorder=z))
        elif k == "circle":
            if op == 0:
                continue
            ax.add_patch(patches.Circle((it["cx"], it["cy"]), it["r"], facecolor=it["fill"] if it["fill"] != "none" else "none",
                                        edgecolor=it.get("stroke") or "none", linewidth=(it.get("sw") or 0) * PT, alpha=op, zorder=z))
        elif k == "text":
            txt = ax.text(it["x"], it["y"], it["s"], fontsize=it["size"] * PT, color=it["fill"],
                          ha={"start": "left", "middle": "center", "end": "right"}[it["anchor"]], va="baseline",
                          fontweight="bold" if it["weight"] == "bold" else "normal", fontstyle="italic" if it.get("italic") else "normal",
                          rotation=-it.get("rotate", 0), alpha=op, zorder=z + 50)
            if it.get("halo"):
                txt.set_path_effects([patheffects.withStroke(linewidth=3 * PT, foreground=t["bg"])])
    kw = {"dpi": 100 * dpi_scale} if not str(path).lower().endswith(".pdf") else {}
    fig.savefig(path, facecolor=t["bg"], **kw)
    plt.close(fig)

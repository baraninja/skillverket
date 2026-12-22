# SPDX-License-Identifier: Apache-2.0
"""Byggare per diagramtyp för diagram.py. Varje byggare ritar i d.c (lokala koordinater) och sätter d.mermaid.

Licens Apache-2.0 (Skillverket).
"""
from __future__ import annotations

import math
from collections import defaultdict
from datetime import date, timedelta

from skillverket_design import fmt_number, mix, readable_text, text_width_pt, wrap
from skillverket_ritning import Scene, bezier, box_overlap, segment_hits_box


def _seg_hits(u, v, box):
    return segment_hits_box(u, v, box, pad=1.5)
from dia_layout import layered, route_layered, route_orth, tree

MANADER = ["jan", "feb", "mars", "apr", "maj", "juni", "juli", "aug", "sep", "okt", "nov", "dec"]
MANADER_LANG = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti", "september", "oktober",
                "november", "december"]


def _fel(msg):
    from diagram import SpecFel
    raise SpecFel(msg)


def _mm(s):
    """Text i Mermaid-etiketter."""
    return str(s).replace('"', "#quot;").replace("\n", " ")


def _mid(i):
    return "n" + "".join(ch if (ch.isascii() and ch.isalnum()) else "_" for ch in str(i))


MERMAID_SHAPES = {"start": ('(["', '"])'), "slut": ('(["', '"])'), "beslut": ('{"', '"}'), "data": ('[/"', '"/]'),
                  "dokument": ('["', '"]'), "system": ('[("', '")]'), "delprocess": ('[["', '"]]'),
                  "handelse": ('(("', '"))'), "vantan": ('(("', '"))'), "milstolpe": ('{{"', '"}}')}


def _mermaid_flow(direction, nodes, edges, groups=None):
    out = [f"flowchart {direction}"]
    def nd(n):
        a, b = MERMAID_SHAPES.get((n.get("typ") or "").lower(), ('["', '"]'))
        return f"    {_mid(n['id'])}{a}{_mm(n.get('text', n['id']))}{b}"
    if groups:
        grouped = set()
        for gid, gname, members in groups:
            out.append(f'  subgraph {_mid(gid)}["{_mm(gname)}"]')
            for n in members:
                out.append("  " + nd(n))
                grouped.add(n["id"])
            out.append("  end")
        for n in nodes:
            if n["id"] not in grouped:
                out.append(nd(n))
    else:
        out += [nd(n) for n in nodes]
    for e in edges:
        arrow = "-.->" if e.get("stil") == "streckad" else "-->"
        lab = f'|"{_mm(e["text"])}"|' if e.get("text") else ""
        out.append(f"    {_mid(e['fran'])} {arrow}{lab} {_mid(e['till'])}")
    return "\n".join(out) + "\n"


def _check_ids(nodes, edges, key_from="fran", key_to="till"):
    ids = {n["id"] for n in nodes}
    if len(ids) != len(nodes):
        _fel("två noder har samma 'id'.")
    for e in edges:
        for k in (key_from, key_to):
            if e.get(k) not in ids:
                _fel(f"kanten {e.get(key_from)} → {e.get(key_to)} hänvisar till '{e.get(k)}' som inte finns bland noderna.")


# ---------------------------------------------------------------- flöde och beroenden

def build_flode(d, spec, default_dir="TB"):
    nodes = spec.get("noder", [])
    edges = spec.get("kanter", [])
    if not nodes:
        _fel("'noder' saknas.")
    _check_ids(nodes, edges)
    direction = spec.get("riktning", default_dir).upper()
    size = {n["id"]: d.node_size(n.get("text", n["id"]), n.get("typ"), sub=n.get("beskrivning", "")) for n in nodes}
    pairs = [(e["fran"], e["till"]) for e in edges]
    L = layered([n["id"] for n in nodes], pairs, size, direction, rank_sep=float(spec.get("radavstand", 58)),
                node_sep=float(spec.get("nodavstand", 30)))
    routes = route_layered(L, size, pairs, direction)
    byid = {n["id"]: n for n in nodes}
    for n in nodes:
        cx, cy = L["pos"][n["id"]]
        w, h = size[n["id"]]
        d.node(n["id"], cx - w / 2, cy - h / 2, w, h, n.get("text", n["id"]), n.get("typ"),
               color=d.t["palette"][n["grupp"] % 8] if isinstance(n.get("grupp"), int) else None, sub=n.get("beskrivning", ""))
    for e, (pts, ss, ds) in zip(edges, routes):
        lab_at = None
        if e.get("text") and len(pts) >= 2:
            a, b = pts[0], pts[1]
            L0 = math.dist(a, b)
            t = min(0.5, 22 / L0) if L0 else 0.5
            lab_at = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            if L0 < 30 and len(pts) > 2:
                a, b = pts[1], pts[2]
                lab_at = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        d.edge(e["fran"], e["till"], pts, e.get("text", ""), dashed=e.get("stil") == "streckad", src_side=ss, dst_side=ds,
               label_at=lab_at)
    d.mermaid = _mermaid_flow(direction, nodes, edges)
    for n in nodes:
        outs = [f"{byid[e['till']].get('text', e['till'])}" + (f" ({e['text']})" if e.get("text") else "")
                for e in edges if e["fran"] == n["id"]]
        d.table.append(f"{n.get('text', n['id'])}" + (f" → {', '.join(outs)}" if outs else "") + ".")


def build_beroenden(d, spec):
    build_flode(d, spec, default_dir="LR")


# ---------------------------------------------------------------- simbanor

def build_simbana(d, spec):
    lanes = spec.get("banor", [])
    nodes = spec.get("noder", [])
    edges = spec.get("kanter", [])
    if not lanes or not nodes:
        _fel("simbana behöver 'banor' och 'noder'.")
    _check_ids(nodes, edges)
    lane_ids = [b["id"] for b in lanes]
    for n in nodes:
        if n.get("bana") not in lane_ids:
            _fel(f"noden '{n['id']}' har bana '{n.get('bana')}' som inte finns bland 'banor'.")
    size = {n["id"]: d.node_size(n.get("text", n["id"]), n.get("typ"), sub=n.get("beskrivning", "")) for n in nodes}
    pairs = [(e["fran"], e["till"]) for e in edges]
    fixed = {n["id"]: n["kolumn"] for n in nodes if isinstance(n.get("kolumn"), int)}
    L = layered([n["id"] for n in nodes], pairs, size, "LR", fixed_rank=fixed or None)
    rank = dict(L["rank"])
    # En nod som bara leder tillbaka (t.ex. "Kompletterar" hos sökanden) placeras i samma kolumn som
    # sin föregångare i en annan bana, så att återkopplingen blir kort.
    for n in nodes:
        nid = n["id"]
        outs = [i for i, (u, v) in enumerate(pairs) if u == nid]
        ins = [u for (u, v) in pairs if v == nid]
        if outs and all(i in L["reversed"] for i in outs) and len(ins) == 1 and nid not in fixed:
            pred = ins[0]
            lane_of = {m["id"]: m["bana"] for m in nodes}
            if lane_of[pred] != n["bana"] and not any(rank[m["id"]] == rank[pred] and m["bana"] == n["bana"] for m in nodes):
                rank[nid] = rank[pred]
    used = sorted(set(rank.values()))
    rank = {k: used.index(v) for k, v in rank.items()}
    ncol = max(rank.values()) + 1
    col_w = [max([size[n["id"]][0] for n in nodes if rank[n["id"]] == c] or [d.nw]) for c in range(ncol)]
    col_gap = float(spec.get("kolumnavstand", 42))
    longest = max(text_width_pt(w_, d.fs, d.font, True) for b in lanes for w_ in str(b.get("namn", b["id"])).split())
    head_w = float(spec.get("banbredd", max(118, longest / 0.97 + 26)))
    pad = 22.0
    cells = defaultdict(list)
    order = {nid: i for i, nid in enumerate(n for Lr in L["layers"] for n in Lr)}
    for n in sorted(nodes, key=lambda n: order.get(n["id"], 0)):
        cells[(n["bana"], rank[n["id"]])].append(n)
    lane_h = {}
    for b in lane_ids:
        mh = 0.0
        for c in range(ncol):
            stack = cells.get((b, c), [])
            if stack:
                mh = max(mh, sum(size[n["id"]][1] for n in stack) + 16 * (len(stack) - 1))
        lane_h[b] = max(mh, 44) + 2 * pad
    col_x = []
    x = head_w + 24
    for c in range(ncol):
        col_x.append(x)
        x += col_w[c] + col_gap
    total_w = x - col_gap + 20
    y = 0.0
    lane_y = {}
    for i, b in enumerate(lanes):
        lane_y[b["id"]] = y
        fill = d.panel if i % 2 == 0 else mix(d.panel, d.bg, 0.5)
        d.c.rect(0, y, total_w, lane_h[b["id"]], fill=fill, stroke=mix(d.ink, d.bg, 0.75), sw=0.8, name=f"container:{b['id']}")
        d.c.rect(0, y, head_w, lane_h[b["id"]], fill=mix(d.accent, d.bg, 0.8), stroke=mix(d.ink, d.bg, 0.75), sw=0.8)
        d.c.text(10, y, head_w - 20, b.get("namn", b["id"]), size=d.fs, color=d.ink, bold=True, font=d.font, lh=1.2,
                 valign="middle", h=lane_h[b["id"]])
        y += lane_h[b["id"]]
    boxes = {}
    for (b, c), stack in cells.items():
        tot = sum(size[n["id"]][1] for n in stack) + 16 * (len(stack) - 1)
        yy = lane_y[b] + (lane_h[b] - tot) / 2
        for n in stack:
            w, h = size[n["id"]]
            x0 = col_x[c] + (col_w[c] - w) / 2
            boxes[n["id"]] = (x0, yy, w, h)
            yy += h + 16
    for n in nodes:
        x0, y0, w, h = boxes[n["id"]]
        d.node(n["id"], x0, y0, w, h, n.get("text", n["id"]), n.get("typ"), sub=n.get("beskrivning", ""), parent=n["bana"])
    xs = [col_x[c] + col_w[c] + col_gap / 2 for c in range(ncol - 1)] + [col_x[0] - 12]
    ys = []
    for b in lane_ids:
        ys += [lane_y[b] + 9, lane_y[b] + lane_h[b] - 9]
    used_ys = defaultdict(int)
    used_sides = defaultdict(list)
    for e in edges:
        a, bb = boxes[e["fran"]], boxes[e["till"]]
        obst = [v for k, v in boxes.items() if k not in (e["fran"], e["till"])]
        pts, ss, ds = route_orth(a, bb, obst, xs=xs, ys=ys, avoid=(used_sides[e["fran"]], used_sides[e["till"]]))
        used_sides[e["fran"]].append(ss)
        used_sides[e["till"]].append(ds)
        # sprid parallella vågräta kanalsegment något
        if len(pts) > 4:
            yk = round(pts[2][1])
            off = used_ys[yk] * 5
            used_ys[yk] += 1
            if off:
                pts = [pts[0], pts[1], (pts[2][0], pts[2][1] - off), (pts[3][0], pts[3][1] - off)] + pts[4:]
        lab_at = None
        if e.get("text"):
            seg = max(range(len(pts) - 1), key=lambda i: math.dist(pts[i], pts[i + 1]))
            if math.dist(pts[0], pts[1]) > 40:
                seg = 0
            a1, b1 = pts[seg], pts[seg + 1]
            t = 0.5 if seg else min(0.5, 26 / max(1, math.dist(a1, b1)))
            lab_at = (a1[0] + (b1[0] - a1[0]) * t, a1[1] + (b1[1] - a1[1]) * t)
        d.edge(e["fran"], e["till"], pts, e.get("text", ""), dashed=e.get("stil") == "streckad", src_side=ss, dst_side=ds,
               label_at=lab_at)
    groups = [(b["id"], b.get("namn", b["id"]), [n for n in nodes if n["bana"] == b["id"]]) for b in lanes]
    d.mermaid = _mermaid_flow("LR", nodes, edges, groups)
    d.mermaid_note = "Mermaid saknar riktiga simbanor; banorna blir grupper (subgraph)."
    byid = {n["id"]: n for n in nodes}
    for b in lanes:
        d.table.append(f"Bana {b.get('namn', b['id'])}: " + "; ".join(n.get("text", n["id"]) for n in nodes if n["bana"] == b["id"]) + ".")
    for e in edges:
        d.table.append(f"{byid[e['fran']].get('text')} → {byid[e['till']].get('text')}" + (f" ({e['text']})" if e.get("text") else "") + ".")


# ---------------------------------------------------------------- hierarki och beslutsträd

def _tree_input(nodes, parent_key):
    ids = [n["id"] for n in nodes]
    if len(set(ids)) != len(ids):
        _fel("två noder har samma 'id'.")
    children = defaultdict(list)
    roots = []
    for n in nodes:
        p = n.get(parent_key)
        if p is None:
            roots.append(n["id"])
        elif p not in ids:
            _fel(f"noden '{n['id']}' hänvisar till '{p}' som inte finns.")
        else:
            children[p].append(n["id"])
    if len(roots) != 1:
        _fel(f"hierarkin ska ha exakt en rot (nod utan '{parent_key}'), hittade {len(roots)}.")
    return roots[0], children


def build_hierarki(d, spec):
    nodes = spec.get("noder", [])
    if not nodes:
        _fel("'noder' saknas.")
    root, children = _tree_input(nodes, "over")
    byid = {n["id"]: n for n in nodes}
    w = d.nw
    size = {}
    for n in nodes:
        hh = Scene.node_height_for(n.get("text", ""), w, d.fs, "rounded", d.font, True, min_h=40, sub=n.get("beskrivning", ""))
        size[n["id"]] = (w, hh)
    # gemensam höjd per nivå
    T = tree(root, children, size, "TB", stack_leaves=int(spec.get("stapla_lov", 4)) or 0)
    depth = T["depth"]
    lvl_h = defaultdict(float)
    for n, dd in depth.items():
        lvl_h[dd] = max(lvl_h[dd], size[n][1])
    for n in size:
        if n not in T["stacked"]:
            size[n] = (w, lvl_h[depth[n]])
    T = tree(root, children, size, "TB", stack_leaves=int(spec.get("stapla_lov", 4)) or 0)
    pos = T["pos"]
    groups = list(dict.fromkeys(n.get("grupp") for n in nodes if n.get("grupp")))
    gcol = {g: d.t["palette"][i % 8] for i, g in enumerate(groups)}
    for g in groups:
        d.use_legend("swatch", g, fill=mix(gcol[g], d.bg, 0.8), stroke=gcol[g])
    for n in nodes:
        cx, cy = pos[n["id"]]
        ww, hh = size[n["id"]]
        dd = depth[n["id"]]
        if n.get("grupp"):
            col = gcol[n["grupp"]]
            fill, stroke, color = mix(col, d.bg, 0.8), col, d.ink
        elif dd == 0:
            fill, stroke, color = d.accent, d.accent, readable_text(d.accent)
        elif dd == 1:
            fill, stroke, color = mix(d.accent, d.bg, 0.82), d.accent, d.ink
        else:
            fill, stroke, color = d.panel, mix(d.ink, d.bg, 0.6), d.ink
        if n.get("typ") == "stab":
            stroke = d.muted
        d.c.node(n["id"], cx - ww / 2, cy - hh / 2, ww, hh, text=n.get("text", ""), shape="rounded", fill=fill, stroke=stroke,
                 color=color, size=d.fs, bold=True, sub=n.get("beskrivning", ""),
                 sub_color=mix(color, fill, 0.2), dash="4,3" if n.get("typ") == "stab" else None)
    for p, chs in children.items():
        px, py = pos[p]
        pw, ph = size[p]
        for c in chs:
            cx, cy = pos[c]
            cw, chh = size[c]
            if c in T["stacked"]:
                xx = px - pw / 2 + 12
                pts = [(xx, py + ph / 2), (xx, cy), (cx - cw / 2, cy)]
                d.edge(p, c, pts, src_side="bottom", dst_side="left")
            else:
                bus = py + ph / 2 + (cy - chh / 2 - (py + ph / 2)) / 2
                pts = [(px, py + ph / 2), (px, bus), (cx, bus), (cx, cy - chh / 2)]
                d.edge(p, c, pts, src_side="bottom", dst_side="top")
    if any(n.get("typ") == "stab" for n in nodes):
        d.use_legend("node", "Stabsfunktion", shape="rounded", fill=d.panel, stroke=d.muted, dash="4,3")
    d.mermaid = "flowchart TD\n" + "\n".join(f'    {_mid(n["id"])}["{_mm(n.get("text", ""))}"]' for n in nodes) + "\n" + "\n".join(
        f"    {_mid(p)} --> {_mid(c)}" for p, chs in children.items() for c in chs) + "\n"

    def walk(n, lvl):
        d.table.append("  " * lvl + f"{byid[n].get('text', n)}" + (f" ({byid[n]['beskrivning']})" if byid[n].get("beskrivning") else ""))
        for c in children.get(n, []):
            walk(c, lvl + 1)
    walk(root, 0)


def build_beslutstrad(d, spec):
    nodes = spec.get("noder", [])
    if not nodes:
        _fel("'noder' saknas.")
    root, children = _tree_input(nodes, "fran")
    byid = {n["id"]: n for n in nodes}
    size = {}
    for n in nodes:
        typ = n.get("typ") or ("beslut" if children.get(n["id"]) else "slut")
        n["_typ"] = typ
        size[n["id"]] = d.node_size(n.get("text", ""), typ if typ != "slut" else "aktivitet", sub=n.get("beskrivning", ""))
    T = tree(root, children, size, "LR", sib_sep=18, level_sep=float(spec.get("nivaavstand", 70)), stack_leaves=0)
    pos = T["pos"]
    for n in nodes:
        cx, cy = pos[n["id"]]
        w, h = size[n["id"]]
        if n["_typ"] == "slut":
            d.c.node(n["id"], cx - w / 2, cy - h / 2, w, h, text=n.get("text", ""), shape="rounded",
                     fill=mix(d.accent, d.bg, 0.86), stroke=d.accent, color=d.ink, size=d.fs, bold=True, sub=n.get("beskrivning", ""))
            d.use_legend("node", "Utfall eller åtgärd", shape="rounded", fill=mix(d.accent, d.bg, 0.86), stroke=d.accent)
        else:
            d.node(n["id"], cx - w / 2, cy - h / 2, w, h, n.get("text", ""), n["_typ"], sub=n.get("beskrivning", ""))
    for n in nodes:
        p = n.get("fran")
        if p is None:
            continue
        (px, py), (cx, cy) = pos[p], pos[n["id"]]
        pw, _ = size[p]
        cw, _ = size[n["id"]]
        mx = px + pw / 2 + (cx - cw / 2 - px - pw / 2) * 0.45
        pts = [(px + pw / 2, py), (mx, py), (mx, cy), (cx - cw / 2, cy)]
        lab_at = ((mx + cx - cw / 2) / 2, cy) if n.get("svar") else None
        d.edge(p, n["id"], pts, n.get("svar", ""), src_side="right", dst_side="left", label_at=lab_at)
    edges = [{"fran": n["fran"], "till": n["id"], "text": n.get("svar", "")} for n in nodes if n.get("fran")]
    d.mermaid = _mermaid_flow("LR", [dict(n, typ=("beslut" if n["_typ"] == "beslut" else "")) for n in nodes], edges)

    def walk(n, lvl):
        nd = byid[n]
        d.table.append("  " * lvl + (f"[{nd['svar']}] " if nd.get("svar") else "") + nd.get("text", n))
        for c in children.get(n, []):
            walk(c, lvl + 1)
    walk(root, 0)


# ---------------------------------------------------------------- matris

def build_matris(d, spec):
    items = spec.get("poster", [])
    ax = spec.get("axlar", {"x": "Intresse", "y": "Inflytande"})
    quad = spec.get("kvadranter", ["Håll nöjda", "Hantera nära", "Övervaka", "Håll informerade"])
    lo, hi = spec.get("skala", [0, 10])
    S = float(spec.get("storlek", 470))
    x0, y0 = 60.0, 0.0
    for i, it in enumerate(items):
        for k in ("x", "y"):
            v = it.get(k)
            if not isinstance(v, (int, float)) or not lo <= v <= hi:
                _fel(f"poster[{i}] ('{it.get('text')}'): '{k}' ska vara ett tal mellan {lo} och {hi} – ta värdet från underlaget.")
    tints = [mix(d.accent2, d.bg, 0.9), mix(d.accent, d.bg, 0.84), d.panel, mix(d.accent, d.bg, 0.93)]
    half = S / 2
    for qi, (qx, qy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
        d.c.rect(x0 + qx * half, y0 + qy * half, half, half, fill=tints[qi], stroke=d.bg, sw=2)
        d.c.text(x0 + qx * half + 10, y0 + qy * half + 8, half - 20, quad[qi], size=d.fs * 1.05, color=d.muted, bold=True,
                 font=d.font, align="left" if qx == 0 else "right")
    d.c.line([(x0, y0 + S), (x0 + S + 14, y0 + S)], stroke=d.ink, sw=1.4, arrow_end=True)
    d.c.line([(x0, y0 + S), (x0, y0 - 14)], stroke=d.ink, sw=1.4, arrow_end=True)
    d.c.text(x0, y0 + S + 8, S, f"{ax['x']} →", size=d.fs, color=d.ink, bold=True, align="center", font=d.font)
    d.c.text(x0 - 58, y0 - 4, 50, ax["y"], size=d.fs, color=d.ink, bold=True, align="right", font=d.font)
    d.c.text(x0 - 58, y0 + S - d.fs * 1.4, 50, "lågt", size=d.fs * 0.85, color=d.muted, align="right", font=d.font)
    d.c.text(x0 - 58, y0 + 16, 50, "högt", size=d.fs * 0.85, color=d.muted, align="right", font=d.font)
    groups = list(dict.fromkeys(it.get("grupp") for it in items if it.get("grupp")))
    gcol = {g: d.t["palette"][i % 8] for i, g in enumerate(groups)}
    for g in groups:
        d.use_legend("badge", g, fill=gcol[g], stroke=d.bg)
    P = lambda it: (x0 + (it["x"] - lo) / (hi - lo) * S, y0 + S - (it["y"] - lo) / (hi - lo) * S)
    pts = [P(it) for it in items]
    placed = []
    r = 6.0
    point_boxes = [(p[0] - r, p[1] - r, 2 * r, 2 * r) for p in pts]
    quad_label_boxes = [(x0 + 6, y0 + 4, half * 0.8, d.fs * 1.5), (x0 + half * 1.2, y0 + 4, half * 0.8 - 6, d.fs * 1.5),
                        (x0 + 6, y0 + half + 4, half * 0.8, d.fs * 1.5), (x0 + half * 1.2, y0 + half + 4, half * 0.8 - 6, d.fs * 1.5)]
    fs = d.fs * 0.92
    for it, p in zip(items, pts):
        col = gcol.get(it.get("grupp"), d.accent)
        d.c.ellipse(p[0], p[1], r, fill=col, stroke=d.bg, sw=1.5)
        lab = it.get("text", "")
        tw = min(text_width_pt(lab, fs, d.font) + 4, 130)
        lines = wrap(lab, tw * 0.97, fs, d.font)
        th = len(lines) * fs * 1.2
        cands = [(p[0] + r + 4, p[1] - th / 2), (p[0] - r - 4 - tw, p[1] - th / 2), (p[0] - tw / 2, p[1] - r - 3 - th),
                 (p[0] - tw / 2, p[1] + r + 3), (p[0] + r + 2, p[1] - r - th), (p[0] + r + 2, p[1] + r),
                 (p[0] - r - 2 - tw, p[1] - r - th), (p[0] - r - 2 - tw, p[1] + r)]
        best = None
        for cx, cy in cands + [(c[0] + dx, c[1] + dy) for c in cands for dx, dy in ((0, 14), (0, -14), (14, 0), (-14, 0))]:
            bx = (cx, cy, tw, th)
            inside = x0 <= cx and cx + tw <= x0 + S + 40 and y0 - 10 <= cy and cy + th <= y0 + S
            if inside and not any(box_overlap(bx, o, 0.5) for o in placed + point_boxes + quad_label_boxes):
                best = bx
                break
        if best is None:
            best = (cands[0][0], cands[0][1], tw, th)
        placed.append(best)
        if math.dist((best[0] + tw / 2, best[1] + th / 2), p) > r + tw / 2 + th:
            d.c.line([p, (best[0] + tw / 2, best[1] + th / 2)], stroke=d.muted, sw=0.6)
        d.c.text(best[0], best[1], tw, lab, size=fs, color=d.ink, font=d.font, lh=1.2)
    note = spec.get("anmarkning", "Placeringen är en bedömning som stöd för planering av kontakter – inte en rangordning av vems behov som räknas.")
    if note:
        d.notes.append(note)
    d.mermaid = (f"quadrantChart\n    title {_mm(spec.get('titel', ''))}\n    x-axis Lågt {_mm(ax['x'])} --> Högt {_mm(ax['x'])}\n"
                 f"    y-axis Lågt {_mm(ax['y'])} --> Högt {_mm(ax['y'])}\n"
                 f"    quadrant-1 {_mm(quad[1])}\n    quadrant-2 {_mm(quad[0])}\n    quadrant-3 {_mm(quad[2])}\n    quadrant-4 {_mm(quad[3])}\n"
                 + "".join(f"    {_mm(it['text']).replace(':', ' ')}: [{(it['x'] - lo) / (hi - lo):.2f}, {(it['y'] - lo) / (hi - lo):.2f}]\n" for it in items))
    for it in items:
        d.table.append(f"{it['text']}: {ax['x'].lower()} {fmt_number(it['x'], 1 if not float(it['x']).is_integer() else 0)}, "
                       f"{ax['y'].lower()} {fmt_number(it['y'], 1 if not float(it['y']).is_integer() else 0)}" + (f" ({it['grupp']})" if it.get("grupp") else "") + ".")


# ---------------------------------------------------------------- ekosystem

def build_ekosystem(d, spec):
    center = spec.get("centrum", {})
    rings = spec.get("ringar", [])
    actors = spec.get("aktorer", [])
    if not center or not rings:
        _fel("ekosystem behöver 'centrum' och 'ringar'.")
    cats = list(dict.fromkeys(a.get("kategori") for a in actors if a.get("kategori")))
    ccol = {c: d.t["palette"][i % 8] for i, c in enumerate(cats)}
    nw, fs = float(spec.get("nodbredd", 122)), d.fs * 0.95
    sizes = []
    for a in actors:
        h = Scene.node_height_for(a["text"], nw, fs, "pill", d.font, False, min_h=30)
        sizes.append((nw, h))
    r0 = float(spec.get("innerradie", 95))
    gap = float(spec.get("ringavstand", 105))
    radii = [r0 + gap * (i + 1) for i in range(len(rings))]
    by_ring = defaultdict(list)
    for i, a in enumerate(actors):
        ri = int(a.get("ring", 0))
        if not 0 <= ri < len(rings):
            _fel(f"aktören '{a['text']}' har ring {ri} men det finns {len(rings)} ringar (0–{len(rings) - 1}).")
        by_ring[ri].append(i)
    pos = {}
    for ri in range(len(rings)):
        idx = sorted(by_ring[ri], key=lambda i: (cats.index(actors[i]["kategori"]) if actors[i].get("kategori") in cats else 99))
        for attempt in range(30):
            R = radii[ri] - gap / 2
            n = len(idx)
            ok = True
            tmp = {}
            for k, i in enumerate(idx):
                ang = -math.pi / 2 + 2 * math.pi * (k + 0.5 * (ri % 2)) / max(n, 1)
                tmp[i] = (R * math.cos(ang), R * math.sin(ang))
            boxes = [(tmp[i][0] - sizes[i][0] / 2, tmp[i][1] - sizes[i][1] / 2, sizes[i][0], sizes[i][1]) for i in idx]
            for a_ in range(len(boxes)):
                for b_ in range(a_ + 1, len(boxes)):
                    if box_overlap(boxes[a_], boxes[b_], -6):
                        ok = False
            if ok:
                break
            radii = [r + (12 if j >= ri else 0) for j, r in enumerate(radii)]
        pos.update(tmp)
    for ri in range(len(rings) - 1, -1, -1):
        R = radii[ri]
        d.c.ellipse(0, 0, R, fill=mix(d.accent, d.bg, 0.94 - 0.05 * (len(rings) - 1 - ri)), stroke=mix(d.accent, d.bg, 0.55), sw=1)
    for ri, name in enumerate(rings):
        R = radii[ri]
        tw = text_width_pt(name, d.fs * 0.85, d.font, True) + 12
        d.c.text(-tw / 2, -R + 4, tw, name.upper(), size=d.fs * 0.8, color=d.muted, bold=True, align="center", nowrap=True,
                 font=d.font, tracking=0.6)
    cw = float(spec.get("centrumbredd", 140))
    chh = Scene.node_height_for(center.get("text", ""), cw, d.fs * 1.1, "ellipse", d.font, True, min_h=60)
    d.c.node("centrum", -cw / 2, -chh / 2, cw, chh, text=center.get("text", ""), shape="ellipse", fill=d.accent, stroke=d.accent,
             color=readable_text(d.accent), size=d.fs * 1.1, bold=True)
    ids = {}
    for i, a in enumerate(actors):
        x, y = pos[i]
        w, h = sizes[i]
        col = ccol.get(a.get("kategori"), d.accent)
        nid = a.get("id", f"a{i}")
        ids[nid] = (x, y, w, h)
        d.c.node(nid, x - w / 2, y - h / 2, w, h, text=a["text"], shape="pill", fill=mix(col, d.bg, 0.78), stroke=col,
                 color=d.ink, size=fs)
    for c in cats:
        d.use_legend("swatch", c, fill=mix(ccol[c], d.bg, 0.78), stroke=ccol[c])
    ids["centrum"] = (0, 0, cw, chh)
    for r in spec.get("relationer", []):
        if r["fran"] not in ids or r["till"] not in ids:
            _fel(f"relationen {r['fran']} → {r['till']} hänvisar till ett id som saknas (ange 'id' på aktörerna).")
        (x1, y1, w1, h1), (x2, y2, w2, h2) = ids[r["fran"]], ids[r["till"]]
        p = _clip((x1, y1), (x2, y2), w1, h1)
        q = _clip((x2, y2), (x1, y1), w2, h2)
        d.edge(r["fran"], r["till"], [p, q], r.get("text", ""), dashed=r.get("stil") == "streckad")
    d.mermaid = "flowchart TB\n" + f'    centrum(("{_mm(center.get("text", ""))}"))\n' + "".join(
        f'  subgraph ring{ri}["{_mm(rings[ri])}"]\n' + "".join(
            f'    {_mid(actors[i].get("id", f"a{i}"))}(["{_mm(actors[i]["text"])}"])\n' for i in by_ring[ri]) + "  end\n"
        for ri in range(len(rings))) + "".join(
        f'    {_mid(r["fran"])} --- {_mid(r["till"])}\n' for r in spec.get("relationer", []))
    d.mermaid_note = "Mermaid ritar ringarna som grupper, inte som cirklar."
    for ri, name in enumerate(rings):
        d.table.append(f"{name}: " + "; ".join(actors[i]["text"] + (f" ({actors[i]['kategori']})" if actors[i].get("kategori") else "")
                                               for i in by_ring[ri]) + ".")


def _clip(c, toward, w, h):
    """Punkt där linjen från rutans mitt c mot toward lämnar rutan (b × h)."""
    dx, dy = toward[0] - c[0], toward[1] - c[1]
    if dx == 0 and dy == 0:
        return c
    t = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
    return (c[0] + dx * t, c[1] + dy * t)


# ---------------------------------------------------------------- kundresa

def build_kundresa(d, spec):
    faser = spec.get("faser", [])
    if not faser:
        _fel("kundresa behöver 'faser'.")
    rows = [("handlingar", "Vad personen gör"), ("kontaktpunkter", "Kontaktpunkter"), ("tankar", "Tankar och citat"),
            ("kansla", "Upplevelse"), ("smartpunkter", "Smärtpunkter"), ("mojligheter", "Möjligheter")]
    rows = [r for r in rows if any(f.get(r[0]) not in (None, [], "") for f in faser)]
    head_w = 128.0
    colw = float(spec.get("kolumnbredd", 158))
    gap = 6.0
    fs = d.fs * 0.92
    x0 = head_w + gap
    xs = [x0 + i * (colw + gap) for i in range(len(faser))]
    y = 0.0
    # fasrubriker som pilar
    ph = 34.0
    for i, f in enumerate(faser):
        x = xs[i]
        tip = 12
        pts = [(x, y), (x + colw - tip, y), (x + colw, y + ph / 2), (x + colw - tip, y + ph), (x, y + ph)]
        if i > 0:
            pts.append((x + tip, y + ph / 2))
        d.c.polygon(pts, fill=d.accent, stroke=None)
        d.c.text(x + (tip if i else 6), y, colw - tip - (tip if i else 6), f.get("namn", f"Fas {i + 1}"), size=d.fs, color=readable_text(d.accent),
                 bold=True, align="center", font=d.font, valign="middle", h=ph)
    if spec.get("persona"):
        p = spec["persona"]
        d.c.text(0, y, head_w - 8, p.get("namn", ""), size=d.fs, color=d.ink, bold=True, font=d.font, lh=1.2)
    y += ph + gap
    for key, label in rows:
        if key == "kansla":
            rh = 96.0
        else:
            rh = 0.0
            for f in faser:
                v = f.get(key) or []
                v = [v] if isinstance(v, str) else v
                hh = sum(len(wrap(("”" + t + "”") if key == "tankar" else t, colw - 26, fs, d.font)) * fs * 1.25 + 5 for t in v)
                rh = max(rh, hh + 16)
            rh = max(rh, 38)
        tint = {"smartpunkter": mix("#B2182B", d.bg, 0.9), "mojligheter": mix("#1B7837", d.bg, 0.9)}.get(key, d.panel)
        d.c.rect(0, y, head_w, rh, fill=mix(d.accent, d.bg, 0.86))
        d.c.text(8, y, head_w - 16, label, size=d.fs * 0.95, color=d.ink, bold=True, font=d.font, valign="middle", h=rh)
        for i, f in enumerate(faser):
            d.c.rect(xs[i], y, colw, rh, fill=tint)
        if key == "kansla":
            scores = []
            for i, f in enumerate(faser):
                s = f.get("kansla")
                if s is not None and not (isinstance(s, (int, float)) and -2 <= s <= 2):
                    _fel(f"fasen '{f.get('namn')}': 'kansla' ska vara ett tal mellan -2 och 2.")
                scores.append(s)
            mid = y + rh / 2
            k = (rh / 2 - 14) / 2
            d.c.line([(xs[0], mid), (xs[-1] + colw, mid)], stroke=mix(d.ink, d.bg, 0.7), sw=0.8, dash="3,3")
            pts = [(xs[i] + colw / 2, mid - s * k) for i, s in enumerate(scores) if s is not None]
            if len(pts) > 1:
                d.c.line(pts, stroke=d.accent, sw=2.2)
            for (px, py), s in zip(pts, [s for s in scores if s is not None]):
                col = "#1B7837" if s > 0 else "#B2182B" if s < 0 else d.muted
                d.c.ellipse(px, py, 6.5, fill=col, stroke=d.bg, sw=1.5)
                lab = ("+" if s > 0 else "−" if s < 0 else "±") + fmt_number(abs(s))
                d.c.text(px - 15, py - 8 - fs * 1.25, 30, lab, align="center", size=fs * 0.9, color=d.ink, bold=True, nowrap=True, font=d.font)
            d.c.text(xs[0] + 4, y + 3, 60, "positiv", size=fs * 0.75, color=d.muted, font=d.font, nowrap=True, check=False)
            d.c.text(xs[0] + 4, y + rh - fs * 0.75 * 1.3 - 3, 60, "negativ", size=fs * 0.75, color=d.muted, font=d.font, nowrap=True, check=False)
        else:
            for i, f in enumerate(faser):
                v = f.get(key) or []
                v = [v] if isinstance(v, str) else v
                cy = y + 8
                for t in v:
                    txt = ("”" + t + "”") if key == "tankar" else t
                    mark = {"smartpunkter": "!", "mojligheter": "+"}.get(key)
                    if mark:
                        mc = "#B2182B" if mark == "!" else "#1B7837"
                        d.c.ellipse(xs[i] + 12, cy + fs * 0.62, 6, fill=mc)
                        d.c.text(xs[i] + 6, cy + fs * 0.62 - fs * 0.62, 12, mark, size=fs * 0.95, color="#FFFFFF", bold=True,
                                 align="center", nowrap=True, font=d.font, check=False)
                    else:
                        d.c.ellipse(xs[i] + 12, cy + fs * 0.62, 2.2, fill=d.muted)
                    cy += d.c.text(xs[i] + 22, cy, colw - 28, txt, size=fs, color=d.ink, italic=key == "tankar", font=d.font, lh=1.25)["h"] + 5
        y += rh + gap
    d.use_legend("badge", "Smärtpunkt", fill="#B2182B", stroke="#B2182B", letter="!", color="#FFFFFF")
    d.use_legend("badge", "Möjlighet", fill="#1B7837", stroke="#1B7837", letter="+", color="#FFFFFF")
    d.notes.append("Upplevelsen anges från −2 (mycket negativ) till +2 (mycket positiv) och bygger på underlaget, inte på antaganden.")
    persona = (spec.get("persona") or {}).get("namn", "Användaren")
    out = [f"journey\n    title {_mm(spec.get('titel', ''))}"]
    for f in faser:
        out.append(f"    section {_mm(f.get('namn', ''))}")
        for t in (f.get("handlingar") or [])[:4]:
            s = f.get("kansla")
            out.append(f"      {_mm(t).replace(':', ' ')}: {int(round((s if s is not None else 0) + 3))}: {_mm(persona)}")
    d.mermaid = "\n".join(out) + "\n"
    d.mermaid_note = "Mermaid journey använder skalan 1–5; upplevelsen −2…+2 har räknats om genom att lägga till 3."
    for f in faser:
        d.table.append(f"Fas {f.get('namn')}: " + "; ".join(f"{lab}: {', '.join([f[k]] if isinstance(f.get(k), str) else (f.get(k) or []))}"
                                                            for k, lab in rows if k != "kansla" and f.get(k))
                       + (f"; upplevelse {f['kansla']}" if f.get("kansla") is not None else "") + ".")


# ---------------------------------------------------------------- tjänstekarta

def build_tjanstekarta(d, spec):
    steg = spec.get("steg", [])
    if not steg:
        _fel("tjanstekarta behöver 'steg'.")
    rows = [("bevis", "Fysiska och digitala bevis"), ("kund", "Kundens handlingar"), ("frontstage", "Frontstage – synligt för kunden"),
            ("backstage", "Backstage – osynligt för kunden"), ("stod", "Stödprocesser och system")]
    lines_after = {"kund": "Interaktionslinje", "frontstage": "Synlighetslinje", "backstage": "Intern interaktionslinje"}
    head_w, colw, gap = 132.0, float(spec.get("kolumnbredd", 150)), 24.0
    fs = d.fs * 0.9
    xs = [head_w + 16 + i * (colw + gap) for i in range(len(steg))]
    total_w = xs[-1] + colw + 12
    y = 0.0
    # stegrubriker
    for i, s in enumerate(steg):
        d.c.text(xs[i], y, colw, s.get("namn", f"Steg {i + 1}"), size=d.fs, color=d.accent, bold=True, align="center", font=d.font)
    y += d.fs * 2.6
    boxes = {}
    line_ys = []
    row_fill = {"bevis": d.panel, "kund": mix(d.accent, d.bg, 0.86), "frontstage": mix(d.accent2, d.bg, 0.86),
                "backstage": d.panel, "stod": mix(d.ink, d.bg, 0.92)}
    shapes = {"bevis": "document", "kund": "rounded", "frontstage": "rounded", "backstage": "rounded", "stod": "cylinder"}
    for key, label in rows:
        hs = []
        for s in steg:
            t = s.get(key)
            hs.append(Scene.node_height_for(t, colw, fs, shapes[key], d.font, False, min_h=40) if t else 0)
        rh = max(hs + [40]) + 24
        d.c.rect(0, y, total_w, rh, fill=mix(d.panel, d.bg, 0.4) if key in ("bevis", "stod") else d.bg)
        d.c.text(6, y, head_w - 12, label, size=d.fs * 0.9, color=d.ink, bold=True, font=d.font, valign="middle", h=rh)
        for i, s in enumerate(steg):
            t = s.get(key)
            if not t:
                continue
            h = hs[i]
            nid = f"{key}-{i + 1}"
            boxes[nid] = (xs[i], y + (rh - h) / 2, colw, h)
            stroke = mix(row_fill[key], d.ink, 0.45)
            d.c.node(nid, xs[i], y + (rh - h) / 2, colw, h, text=t, shape=shapes[key], fill=row_fill[key], stroke=stroke,
                     color=d.ink, size=fs)
        y += rh
        if key in lines_after:
            line_ys.append((key, y))
    for key, ly in line_ys:
        d.c.line([(0, ly), (total_w, ly)], stroke=d.accent if key == "frontstage" else d.muted, sw=1.4 if key == "frontstage" else 1,
                 dash="6,4")
        lw = text_width_pt(lines_after[key], fs * 0.85, d.font, True) + 10
        d.c.rect(4, ly - fs * 0.7, lw, fs * 1.4, fill=d.bg, rx=3)
        d.c.text(4, ly - fs * 0.62, lw, lines_after[key], size=fs * 0.85, color=d.accent if key == "frontstage" else d.muted,
                 bold=True, align="center", nowrap=True, font=d.font)
    # kundens handlingar i följd
    for i in range(len(steg) - 1):
        a, b = f"kund-{i + 1}", f"kund-{i + 2}"
        if a in boxes and b in boxes:
            ba, bb = boxes[a], boxes[b]
            p = (ba[0] + ba[2], ba[1] + ba[3] / 2)
            q = (bb[0], bb[1] + bb[3] / 2)
            pts = [p, q] if abs(p[1] - q[1]) < 0.5 else [p, ((p[0] + q[0]) / 2, p[1]), ((p[0] + q[0]) / 2, q[1]), q]
            d.edge(a, b, pts, src_side="right", dst_side="left")
    for f in spec.get("floden", []):
        if f["fran"] not in boxes or f["till"] not in boxes:
            _fel(f"flödet {f['fran']} → {f['till']}: id ska vara rad-stegnummer, t.ex. 'kund-2' eller 'backstage-3'.")
        obst = [v for k, v in boxes.items() if k not in (f["fran"], f["till"])]
        pts, ss, ds = route_orth(boxes[f["fran"]], boxes[f["till"]], obst, xs=[x - gap / 2 for x in xs[1:]], ys=[])
        d.edge(f["fran"], f["till"], pts, f.get("text", ""), dashed=f.get("stil") == "streckad", src_side=ss, dst_side=ds)
    d.use_legend("node", "Bevis (dokument, brev, skärm)", shape="document", fill=d.panel, stroke=mix(d.panel, d.ink, 0.45))
    d.use_legend("node", "System eller register", shape="cylinder", fill=row_fill["stod"], stroke=mix(row_fill["stod"], d.ink, 0.45))
    d.mermaid = None
    for i, s in enumerate(steg):
        d.table.append(f"Steg {i + 1} {s.get('namn', '')}: " + "; ".join(f"{lab}: {s[k]}" for k, lab in rows if s.get(k)) + ".")


# ---------------------------------------------------------------- orsaksloopar

def build_orsakslopp(d, spec):
    vars_ = spec.get("variabler", [])
    links = spec.get("samband", [])
    if not vars_:
        _fel("orsakslopp behöver 'variabler'.")
    _check_ids(vars_, links)
    n = len(vars_)
    fs = d.fs
    w = float(spec.get("nodbredd", 118))
    sizes = {v["id"]: (w, Scene.node_height_for(v["text"], w, fs, "rounded", d.font, False, min_h=30)) for v in vars_}
    R = max(150.0, n * 36.0) * float(spec.get("radieskala", 1.0))
    pos = {}
    for i, v in enumerate(vars_):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        pos[v["id"]] = (R * math.cos(ang) * 1.25, R * math.sin(ang))
    for v in vars_:
        x, y = pos[v["id"]]
        ww, hh = sizes[v["id"]]
        d.c.node(v["id"], x - ww / 2, y - hh / 2, ww, hh, text=v["text"], shape="rounded", fill=d.bg, stroke=mix(d.ink, d.bg, 0.6),
                 color=d.ink, size=fs, bold=True)
    for e in links:
        a, b = pos[e["fran"]], pos[e["till"]]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        # böj mot mitten (inåt) så att pilarna följer slingan
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        dot = nx * (0 - mx) + ny * (0 - my)
        if dot < -1e-6:
            nx, ny = -nx, -ny
        bend = float(e.get("bojning", 0.22)) * L
        ctrl = (mx + nx * bend, my + ny * bend)
        pts = bezier(a, ctrl, b, 28)
        wa, ha = sizes[e["fran"]]
        wb, hb = sizes[e["till"]]
        inside = lambda p, c, ww, hh: abs(p[0] - c[0]) <= ww / 2 + 3 and abs(p[1] - c[1]) <= hh / 2 + 3
        pts = [p for p in pts if not inside(p, a, wa, ha) and not inside(p, b, wb, hb)]
        if len(pts) < 2:
            continue
        pol = e.get("polaritet", "+")
        if pol not in ("+", "-", "−"):
            _fel(f"sambandet {e['fran']} → {e['till']}: 'polaritet' ska vara + eller −.")
        col = d.accent if pol == "+" else d.accent2
        d.c.edge(e["fran"], e["till"], pts, stroke=col, sw=1.6)
        k = max(1, int(len(pts) * 0.8))
        px, py = pts[k]
        tx, ty = pts[min(len(pts) - 1, k + 1)][0] - pts[k - 1][0], pts[min(len(pts) - 1, k + 1)][1] - pts[k - 1][1]
        tl = math.hypot(tx, ty) or 1
        ox, oy = -ty / tl * 10, tx / tl * 10
        if ox * (0 - px) + oy * (0 - py) > 0:
            ox, oy = -ox, -oy
        sym = "+" if pol == "+" else "−"
        d.c.ellipse(px + ox, py + oy, 7, fill=d.bg, stroke=col, sw=1)
        d.c.text(px + ox - 7, py + oy - fs * 0.66, 14, sym, size=fs * 1.05, color=col, bold=True, align="center", nowrap=True,
                 font=d.font, check=False)
        if e.get("fordrojning"):
            q = pts[len(pts) // 2]
            q2 = pts[len(pts) // 2 + 1]
            tx, ty = q2[0] - q[0], q2[1] - q[1]
            tl = math.hypot(tx, ty) or 1
            ux, uy = tx / tl, ty / tl
            for off in (-2.5, 2.5):
                cx, cy = q[0] + ux * off, q[1] + uy * off
                d.c.line([(cx - uy * 7, cy + ux * 7), (cx + uy * 7, cy - ux * 7)], stroke=d.ink, sw=1.4)
            d.use_legend("edge", "|| = fördröjning")
    for lp in spec.get("loopar", []):
        members = [pos[i] for i in lp.get("noder", []) if i in pos]
        cx = sum(p[0] for p in members) / len(members) if members else 0
        cy = sum(p[1] for p in members) / len(members) if members else 0
        cx, cy = lp.get("x", cx * 0.55), lp.get("y", cy * 0.55)
        typ = lp.get("typ", "R").upper()[0]
        col = d.accent if typ == "R" else d.accent2
        arc = [(cx + 18 * math.cos(math.radians(a)), cy + 18 * math.sin(math.radians(a))) for a in range(-60, 230, 10)]
        d.c.line(arc, stroke=col, sw=1.8, arrow_end=True)
        d.c.text(cx - 16, cy - fs * 0.7, 32, lp.get("id", typ), size=fs * 1.1, color=col, bold=True, align="center", nowrap=True, font=d.font)
        if lp.get("text"):
            d.c.text(cx - 60, cy + 22, 120, lp["text"], size=fs * 0.85, color=d.muted, italic=True, align="center", font=d.font, lh=1.2)
    d.use_legend("edge", "+ = samma riktning (ökar A, ökar B)")
    d.use_legend("edge", "− = motsatt riktning (ökar A, minskar B)")
    d.notes.append("R = förstärkande slinga, B = balanserande slinga. Sambanden är hypoteser från underlaget och behöver prövas mot data.")
    d.mermaid = "flowchart LR\n" + "".join(f'    {_mid(v["id"])}["{_mm(v["text"])}"]\n' for v in vars_) + "".join(
        f'    {_mid(e["fran"])} -->|"{"+" if e.get("polaritet", "+") == "+" else "−"}"| {_mid(e["till"])}\n' for e in links)
    d.mermaid_note = "Mermaid kan inte rita slingmarkörer; polariteten står som etikett på pilarna."
    byid = {v["id"]: v["text"] for v in vars_}
    for e in links:
        d.table.append(f"{byid[e['fran']]} → {byid[e['till']]} ({'+' if e.get('polaritet', '+') == '+' else '−'})"
                       + (" med fördröjning" if e.get("fordrojning") else "") + ".")
    for lp in spec.get("loopar", []):
        d.table.append(f"Slinga {lp.get('id')}: {lp.get('text', '')}")


# ---------------------------------------------------------------- tid: gantt och färdplan

def _date(s, field, end=False):
    s = str(s).strip()
    try:
        if len(s) == 7 and s[4] == "-" and s[5:].upper().startswith("K"):
            y, q = int(s[:4]), int(s[6])
            m = (q - 1) * 3 + 1
            if end:
                return (date(y + (m + 3 > 12), (m + 2) % 12 + 1, 1) - timedelta(days=1))
            return date(y, m, 1)
        if len(s) == 7:
            y, m = int(s[:4]), int(s[5:7])
            if end:
                return date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)
            return date(y, m, 1)
        return date.fromisoformat(s)
    except (ValueError, IndexError):
        _fel(f"'{field}': kan inte tolka datumet '{s}'. Använd ÅÅÅÅ-MM-DD, ÅÅÅÅ-MM eller ÅÅÅÅ-K1.")


def sv_datum(dt: date) -> str:
    return f"{dt.day} {MANADER[dt.month - 1]} {dt.year}"


def _time_axis(d, x0, y, width, d0, d1, scale):
    """Ritar tidsaxeln och returnerar (X-funktion, axelhöjd, rutnätslinjer)."""
    days = (d1 - d0).days + 1
    X = lambda dt: x0 + (dt - d0).days / days * width
    fs = d.fs * 0.82
    grid = []
    rows_h = 0
    # övre rad: år eller kvartal; nedre rad: månader eller veckor
    def band(yy, h, segs, fill_a, fill_b, bold=False):
        for i, (a, b, lab) in enumerate(segs):
            xa, xb = X(max(a, d0)), X(min(b, d1) + timedelta(days=1))
            d.c.rect(xa, yy, xb - xa, h, fill=fill_a if i % 2 == 0 else fill_b, stroke=d.bg, sw=1)
            if xb - xa > text_width_pt(lab, fs, d.font, bold) + 4:
                d.c.text(xa, yy, xb - xa, lab, size=fs, color=d.ink, bold=bold, align="center", nowrap=True, font=d.font,
                         valign="middle", h=h)
    months = []
    m = date(d0.year, d0.month, 1)
    while m <= d1:
        nxt = date(m.year + (m.month == 12), m.month % 12 + 1, 1)
        months.append((m, nxt - timedelta(days=1)))
        m = nxt
    if scale == "kvartal":
        years = [(date(yv, 1, 1), date(yv, 12, 31), str(yv)) for yv in range(d0.year, d1.year + 1)]
        band(y, 18, years, mix(d.accent, d.bg, 0.75), mix(d.accent, d.bg, 0.85), True)
        qs = []
        for yv in range(d0.year, d1.year + 1):
            for q in range(4):
                a = date(yv, q * 3 + 1, 1)
                b = date(yv + (q == 3), (q * 3 + 3) % 12 + 1, 1) - timedelta(days=1)
                if b >= d0 and a <= d1:
                    qs.append((a, b, f"K{q + 1}"))
        band(y + 18, 18, qs, d.panel, mix(d.panel, d.bg, 0.5))
        grid = [X(a) for a, _, _ in qs]
        rows_h = 36
    else:
        yrs = []
        for a, b in months:
            if not yrs or yrs[-1][2] != str(a.year):
                yrs.append([a, b, str(a.year)])
            else:
                yrs[-1][1] = b
        band(y, 16, [tuple(v) for v in yrs], mix(d.accent, d.bg, 0.75), mix(d.accent, d.bg, 0.85), True)
        band(y + 16, 18, [(a, b, MANADER[a.month - 1]) for a, b in months], d.panel, mix(d.panel, d.bg, 0.5))
        grid = [X(a) for a, _ in months]
        rows_h = 34
        if scale == "vecka":
            wk = []
            cur = d0 - timedelta(days=d0.weekday())
            while cur <= d1:
                e = cur + timedelta(days=6)
                wk.append((cur, e, f"v.{cur.isocalendar()[1]}"))
                cur = e + timedelta(days=1)
            band(y + 34, 16, wk, d.bg, d.panel)
            grid = [X(max(a, d0)) for a, _, _ in wk]
            rows_h = 50
    return X, rows_h, grid


def build_gantt(d, spec, roadmap=False):
    acts = spec.get("aktiviteter", []) if not roadmap else spec.get("poster", [])
    if not acts:
        _fel("'aktiviteter' saknas." if not roadmap else "'poster' saknas.")
    for i, a in enumerate(acts):
        a["_s"] = _date(a.get("start"), f"{'poster' if roadmap else 'aktiviteter'}[{i}].start")
        a["_e"] = _date(a.get("slut", a.get("start")), f"[{i}].slut", end=True) if (a.get("slut") or not a.get("milstolpe")) else a["_s"]
        if a["_e"] < a["_s"]:
            _fel(f"'{a.get('text')}' slutar före start.")
        a.setdefault("id", f"t{i}")
    ms = spec.get("milstolpar", [])
    for i, m_ in enumerate(ms):
        m_["_s"] = _date(m_["datum"], f"milstolpar[{i}].datum")
    d0 = min([a["_s"] for a in acts] + [m_["_s"] for m_ in ms])
    d1 = max([a["_e"] for a in acts] + [m_["_s"] for m_ in ms])
    days = (d1 - d0).days + 1
    scale = spec.get("skala") or ("vecka" if days <= 190 else "manad" if days <= 550 else "kvartal")
    if scale == "kvartal":
        d0 = date(d0.year, (d0.month - 1) // 3 * 3 + 1, 1)
        q_end = (d1.month - 1) // 3 * 3 + 3
        d1 = date(d1.year + (q_end == 12), q_end % 12 + 1, 1) - timedelta(days=1)
    else:
        d0 = date(d0.year, d0.month, 1)
        d1 = date(d1.year + (d1.month == 12), d1.month % 12 + 1, 1) - timedelta(days=1)
    label_w = float(spec.get("etikettbredd", 210 if not roadmap else 140))
    width = float(spec.get("tidsbredd", max(560, min(1100, (d1 - d0).days * (5 if scale == "vecka" else 1.6 if scale == "manad" else 0.75)))))
    x0 = label_w + 12
    X, axis_h, grid = _time_axis(d, x0, 0, width, d0, d1, scale)
    y = axis_h + 8
    fs = d.fs * 0.9
    groups = list(dict.fromkeys(a.get("grupp" if not roadmap else "spar") for a in acts if a.get("grupp" if not roadmap else "spar")))
    if roadmap:
        groups = [s.get("namn") if isinstance(s, dict) else s for s in spec.get("spar", [])] or groups
    gcol = {g: d.t["palette"][i % 8] for i, g in enumerate(groups)}
    boxes = {}
    top_rows = y
    if not roadmap:
        row_h = 24.0
        cur_g = object()
        for a in acts:
            g = a.get("grupp")
            if g != cur_g and g:
                d.c.rect(0, y, x0 + width, row_h, fill=mix(gcol[g], d.bg, 0.88))
                d.c.text(6, y, label_w, g, size=fs, color=d.ink, bold=True, font=d.font, valign="middle", h=row_h)
                y += row_h
            cur_g = g
            lines = wrap(a.get("text", ""), label_w - 16, fs, d.font)
            rh = max(row_h, len(lines) * fs * 1.2 + 8)
            d.c.text(14 if g else 6, y, label_w - (14 if g else 6), a.get("text", ""), size=fs, color=d.ink, font=d.font, valign="middle", h=rh, lh=1.2)
            col = gcol.get(g, d.accent)
            if a.get("milstolpe"):
                cx = X(a["_s"]) + (X(a["_s"] + timedelta(days=1)) - X(a["_s"])) / 2
                s = 13
                d.c.node(a["id"], cx - s / 2, y + rh / 2 - s / 2, s, s, shape="diamond", fill=d.accent2, stroke=mix(d.accent2, d.ink, 0.3))
                d.c.text(cx + 10, y, 140, sv_datum(a["_s"]), size=fs * 0.85, color=d.muted, nowrap=True, font=d.font, valign="middle", h=rh)
                boxes[a["id"]] = (cx - s / 2, y + rh / 2 - s / 2, s, s)
                d.use_legend("node", "Milstolpe", shape="diamond", fill=d.accent2, stroke=d.accent2)
            else:
                xa, xb = X(a["_s"]), X(a["_e"] + timedelta(days=1))
                bh = rh - 9
                d.c.node(a["id"], xa, y + 4.5, max(3, xb - xa), bh, text="", shape="rounded", fill=col, stroke=mix(col, d.ink, 0.3))
                boxes[a["id"]] = (xa, y + 4.5, max(3, xb - xa), bh)
                if a.get("ansvar"):
                    d.c.text(xb + 5, y, 150, a["ansvar"], size=fs * 0.82, color=d.muted, nowrap=True, font=d.font, valign="middle", h=rh)
            y += rh
        for g in groups:
            d.use_legend("swatch", g, fill=gcol[g], stroke=mix(gcol[g], d.ink, 0.3))
    else:
        lanes = groups or ["Färdplan"]
        for li, lane in enumerate(lanes):
            items = [a for a in acts if (a.get("spar") or "Färdplan") == lane]
            rows = []
            for a in sorted(items, key=lambda a: a["_s"]):
                for r in rows:
                    if r[-1]["_e"] < a["_s"] - timedelta(days=3):
                        r.append(a)
                        break
                else:
                    rows.append([a])
            col = gcol.get(lane, d.accent)
            heights = []
            for r in rows:
                hh = 30.0
                for a in r:
                    bw = X(a["_e"] + timedelta(days=1)) - X(a["_s"]) - 2
                    nlines = len(wrap(a.get("text", ""), bw - 10, fs, d.font))
                    hh = max(hh, nlines * fs * 1.18 + 12)
                heights.append(hh)
            lane_h = sum(heights) + 6 * (len(rows) + 1)
            d.c.rect(0, y, x0 + width, lane_h, fill=mix(col, d.bg, 0.92) if li % 2 == 0 else d.bg)
            d.c.rect(0, y, 5, lane_h, fill=col)
            d.c.text(12, y, label_w - 16, lane, size=d.fs * 0.95, color=d.ink, bold=True, font=d.font, valign="middle", h=lane_h)
            yy = y + 6
            for r, hh in zip(rows, heights):
                for a in r:
                    xa, xb = X(a["_s"]) + 1, X(a["_e"] + timedelta(days=1)) - 1
                    st = a.get("status")
                    fill = col if st != "planerad" else mix(col, d.bg, 0.55)
                    d.c.node(a["id"], xa, yy, xb - xa, hh, text=a.get("text", ""), shape="rounded", fill=fill,
                             stroke=mix(col, d.ink, 0.3), color=readable_text(fill), size=fs, dash="4,3" if st == "planerad" else None)
                    boxes[a["id"]] = (xa, yy, xb - xa, hh)
                yy += hh + 6
            y += lane_h
        if any(a.get("status") == "planerad" for a in acts):
            d.use_legend("node", "Planerad (ej beslutad)", shape="rounded", fill=mix(d.accent, d.bg, 0.55), stroke=d.accent, dash="4,3")
    bottom = y
    for gx in grid:
        d.c.line([(gx, top_rows - 2), (gx, bottom)], stroke=mix(d.ink, d.bg, 0.86), sw=0.6)
    # flytta rutnätet bakom staplarna
    gl = [it for it in d.c.items if it["kind"] == "line" and it["points"][0][1] == top_rows - 2]
    for it in gl:
        d.c.items.remove(it)
    first_bar = next(i for i, it in enumerate(d.c.items) if it["kind"] == "node")
    d.c.items[first_bar:first_bar] = gl
    for m_ in ms:
        mx = X(m_["_s"])
        d.c.line([(mx, top_rows - 2), (mx, bottom + 4)], stroke=d.accent2, sw=1.4, dash="4,3")
        lab = f"{m_['text']} ({sv_datum(m_['_s'])})"
        tw = text_width_pt(lab, fs * 0.85, d.font, True) + 6
        d.c.text(min(mx - tw / 2, x0 + width - tw), bottom + 6, tw, lab, size=fs * 0.85, color=mix(d.accent2, d.ink, 0.35), bold=True,
                 align="center", nowrap=True, font=d.font)
        bottom += 0
    if ms:
        d.use_legend("edge", "Beslutspunkt (lodrät linje)", dash=True)
    if spec.get("idag"):
        t = _date(spec["idag"], "idag")
        if d0 <= t <= d1:
            d.c.line([(X(t), top_rows - 6), (X(t), bottom)], stroke="#B00020", sw=1.4)
            lab = f"Lägesdatum {sv_datum(t)}"
            tw = text_width_pt(lab, fs * 0.8, d.font, True) + 6
            d.c.text(min(X(t) - tw / 2, x0 + width - tw), bottom + 6 + (fs * 1.4 if ms else 0), tw,
                     lab, size=fs * 0.8, color="#B00020", bold=True, align="center", nowrap=True, font=d.font)
    label_boxes = [(it["x"], it["y"], text_width_pt(it["text"], it["size"], it["font"]), it["h"]) for it in d.c.items
                   if it["kind"] == "text" and it["x"] > x0 and it["y"] < bottom]
    byid_a = {a["id"]: a for a in acts}
    for a in acts:
        for dep in a.get("beroende", []):
            if dep not in boxes:
                _fel(f"'{a.get('text')}' beror på '{dep}' som inte finns.")
            pa, pb = boxes[dep], boxes[a["id"]]
            obst = [v for k, v in boxes.items() if k not in (dep, a["id"])] + label_boxes
            q = (pb[0], pb[1] + pb[3] / 2)
            down = pb[1] > pa[1]
            y_gap = pb[1] - 3.5 if down else pb[1] + pb[3] + 3.5
            if byid_a[dep].get("milstolpe"):
                p = (pa[0] + pa[2] / 2, pa[1] + pa[3] if down else pa[1])
                cands = [[p, (p[0], q[1]), q]] if q[0] > p[0] + 6 else []
                cands.append([p, (p[0], y_gap), (q[0] - 7, y_gap), (q[0] - 7, q[1]), q])
                ss = "bottom" if down else "top"
            else:
                p = (pa[0] + pa[2], pa[1] + pa[3] / 2)
                cands = []
                extra = sorted(o[0] + o[2] + 6 for o in obst if min(pa[1], pb[1]) < o[1] < max(pa[1], pb[1]) and o[0] + o[2] + 6 > p[0])
                if q[0] > p[0] + 3:
                    cands.append([p, ((p[0] + q[0]) / 2, p[1]), ((p[0] + q[0]) / 2, q[1]), q])
                for vx in [p[0] + 7 + 5 * k for k in range(8)] + [q[0] - 7] + extra:
                    if vx < q[0] - 6:
                        cands.append([p, (vx, p[1]), (vx, q[1]), q])
                    cands.append([p, (vx, p[1]), (vx, y_gap), (q[0] - 7, y_gap), (q[0] - 7, q[1]), q])
                ss = "right"
            nb = len(boxes) - 2

            def hits(pts):
                return sum((10 if i < nb else 1) for i, o in enumerate(obst) for u, v in zip(pts, pts[1:]) if _seg_hits(u, v, o))
            best = min(cands, key=lambda c: (hits(c), len(c), sum(abs(u[0] - v[0]) + abs(u[1] - v[1]) for u, v in zip(c, c[1:]))))
            best = [pt for i, pt in enumerate(best) if i == 0 or pt != best[i - 1]]
            d.c.edge(dep, a["id"], best, stroke=d.muted, sw=1.0, src_side=ss, dst_side="left")
    if any(a.get("beroende") for a in acts):
        d.use_legend("edge", "Beroende (måste vara klart före)")
    d.notes.append(f"Tidsskala: {'veckor (ISO-veckonummer)' if scale == 'vecka' else 'månader' if scale == 'manad' else 'kvartal'}. "
                   f"Period {sv_datum(d0)} – {sv_datum(d1)}.")
    out = ["gantt", f"    title {_mm(spec.get('titel', ''))}", "    dateFormat YYYY-MM-DD", "    axisFormat %Y-%m"]
    key = "spar" if roadmap else "grupp"
    cur = None
    for a in sorted(acts, key=lambda a: (groups.index(a.get(key)) if a.get(key) in groups else -1)):
        if a.get(key) != cur:
            out.append(f"    section {_mm(a.get(key) or 'Aktiviteter')}")
            cur = a.get(key)
        txt = _mm(a.get("text", "")).replace(":", " ")
        if a.get("milstolpe"):
            out.append(f"    {txt} :milestone, {_mid(a['id'])}, {a['_s'].isoformat()}, 0d")
        else:
            out.append(f"    {txt} :{_mid(a['id'])}, {a['_s'].isoformat()}, {(a['_e'] + timedelta(days=1)).isoformat()}")
    for m_ in ms:
        out.append(f"    {_mm(m_['text']).replace(':', ' ')} :milestone, {m_['_s'].isoformat()}, 0d")
    d.mermaid = "\n".join(out) + "\n"
    d.mermaid_note = "Slutdatum i Mermaid anges som dagen efter sista dagen så att hela sista dagen täcks – kontrollera i den renderare som används."
    for a in acts:
        d.table.append(f"{a.get(key) + ': ' if a.get(key) else ''}{a.get('text')} – " +
                       (f"milstolpe {sv_datum(a['_s'])}" if a.get("milstolpe") else f"{sv_datum(a['_s'])} till {sv_datum(a['_e'])}")
                       + (f", beror på {', '.join(a['beroende'])}" if a.get("beroende") else "") + ".")
    for m_ in ms:
        d.table.append(f"Milstolpe: {m_['text']} {sv_datum(m_['_s'])}.")


def build_fardplan(d, spec):
    build_gantt(d, spec, roadmap=True)


# ---------------------------------------------------------------- RACI

RACI_TEXT = {"R": "Utför (Responsible)", "A": "Ansvarar och beslutar (Accountable)", "C": "Konsulteras (Consulted)",
             "I": "Informeras (Informed)"}


def build_raci(d, spec):
    roles = spec.get("roller", [])
    acts = spec.get("aktiviteter", [])
    if not roles or not acts:
        _fel("raci behöver 'roller' och 'aktiviteter'.")
    fs = d.fs * 0.92
    aw = float(spec.get("aktivitetsbredd", 250))
    cw = float(spec.get("rollbredd", 84))
    head_h = max(len(wrap(r, cw - 8, fs, d.font, True)) for r in roles) * fs * 1.2 + 16
    x0 = aw
    d.c.rect(0, 0, aw, head_h, fill=d.accent)
    d.c.text(10, 0, aw - 20, spec.get("aktivitetsrubrik", "Aktivitet"), size=fs, color=readable_text(d.accent), bold=True,
             font=d.font, valign="middle", h=head_h)
    for j, r in enumerate(roles):
        d.c.rect(x0 + j * cw, 0, cw, head_h, fill=d.accent, stroke=d.bg, sw=1)
        d.c.text(x0 + j * cw + 4, 0, cw - 8, r, size=fs, color=readable_text(d.accent), bold=True, align="center", font=d.font,
                 valign="middle", h=head_h)
    y = head_h
    styles = {"R": (d.accent, readable_text(d.accent), d.accent), "A": (d.ink, readable_text(d.ink), d.ink),
              "C": (mix(d.accent, d.bg, 0.8), d.ink, d.accent), "I": (d.bg, d.ink, d.muted)}
    warnings = []
    for i, a in enumerate(acts):
        lines = wrap(a.get("text", ""), aw - 20, fs, d.font)
        rh = max(30, len(lines) * fs * 1.2 + 12)
        fill = d.panel if i % 2 == 0 else d.bg
        d.c.rect(0, y, x0 + cw * len(roles), rh, fill=fill)
        d.c.text(10, y, aw - 20, a.get("text", ""), size=fs, color=d.ink, font=d.font, valign="middle", h=rh, lh=1.2)
        tl = a.get("tilldelning", {})
        for r in tl:
            if r not in roles:
                _fel(f"aktiviteten '{a.get('text')}' tilldelar rollen '{r}' som inte finns i 'roller'.")
        n_a = sum(1 for v in tl.values() if "A" in str(v).upper())
        n_r = sum(1 for v in tl.values() if "R" in str(v).upper())
        if n_a != 1:
            warnings.append(f"'{a.get('text')}': {n_a} roller har A – det ska vara exakt en.")
        if n_r < 1:
            warnings.append(f"'{a.get('text')}': ingen roll har R (utför).")
        for j, r in enumerate(roles):
            v = str(tl.get(r, "")).upper().replace(" ", "")
            if not v:
                continue
            letters = [c for c in v if c in "RACI"]
            if len(letters) != len([c for c in v if c.isalpha()]):
                _fel(f"'{a.get('text')}' / '{r}': okänd bokstav i '{v}'. Använd R, A, C eller I.")
            cx = x0 + j * cw + cw / 2
            n = len(letters)
            for k, L_ in enumerate(letters):
                f_, t_, s_ = styles[L_]
                px = cx + (k - (n - 1) / 2) * 22
                d.c.ellipse(px, y + rh / 2, 10, fill=f_, stroke=s_, sw=1.2)
                d.c.text(px - 10, y + rh / 2 - fs * 0.62, 20, L_, size=fs, color=t_, bold=True, align="center", nowrap=True,
                         font=d.font, check=False)
        y += rh
    for j in range(len(roles) + 1):
        d.c.line([(x0 + j * cw, head_h), (x0 + j * cw, y)], stroke=mix(d.ink, d.bg, 0.8), sw=0.6)
    for L_ in "RACI":
        f_, t_, s_ = styles[L_]
        d.use_legend("badge", RACI_TEXT[L_], fill=f_, stroke=s_, letter=L_, color=t_)
    d.c.warnings += [f"RACI: {w}" for w in warnings]
    d.mermaid = None
    for a in acts:
        d.table.append(f"{a.get('text')}: " + ", ".join(f"{r} {v}" for r, v in a.get("tilldelning", {}).items()) + ".")


BUILDERS = {"flode": build_flode, "simbana": build_simbana, "hierarki": build_hierarki, "beslutstrad": build_beslutstrad,
            "matris": build_matris, "ekosystem": build_ekosystem, "kundresa": build_kundresa, "tjanstekarta": build_tjanstekarta,
            "orsakslopp": build_orsakslopp, "gantt": build_gantt, "fardplan": build_fardplan, "beroenden": build_beroenden,
            "raci": build_raci}

_K = "Fiktivt exempel (Exempelkommun)"
EXEMPEL = {
    "flode": {"typ": "flode", "titel": "Hantering av synpunkt", "kalla": _K, "noder": [
        {"id": "s", "text": "Synpunkt kommer in", "typ": "start"}, {"id": "r", "text": "Registrera"},
        {"id": "b", "text": "Behöver utredas?", "typ": "beslut"}, {"id": "u", "text": "Utred"},
        {"id": "sv", "text": "Svara", "typ": "slut"}],
        "kanter": [{"fran": "s", "till": "r"}, {"fran": "r", "till": "b"}, {"fran": "b", "till": "u", "text": "Ja"},
                   {"fran": "b", "till": "sv", "text": "Nej"}, {"fran": "u", "till": "sv"}]},
    "simbana": {"typ": "simbana", "titel": "Ansökan om bygglov", "kalla": _K,
                "banor": [{"id": "s", "namn": "Sökande"}, {"id": "h", "namn": "Bygglovshandläggare"}],
                "noder": [{"id": "a", "text": "Skickar ansökan", "bana": "s", "typ": "start"},
                          {"id": "k", "text": "Kontrollerar handlingar", "bana": "h"},
                          {"id": "b", "text": "Beslut", "bana": "h", "typ": "slut"}],
                "kanter": [{"fran": "a", "till": "k"}, {"fran": "k", "till": "b"}]},
    "hierarki": {"typ": "hierarki", "titel": "Förvaltningens organisation", "kalla": _K, "noder": [
        {"id": "c", "text": "Förvaltningschef"}, {"id": "a", "text": "Avdelning A", "over": "c"},
        {"id": "b", "text": "Avdelning B", "over": "c"}]},
    "beslutstrad": {"typ": "beslutstrad", "titel": "Krävs bygglov?", "kalla": _K, "noder": [
        {"id": "q", "text": "Ändras byggnadens yttre?"}, {"id": "j", "text": "Kontakta bygglov", "fran": "q", "svar": "Ja"},
        {"id": "n", "text": "Normalt inget lov", "fran": "q", "svar": "Nej"}]},
    "matris": {"typ": "matris", "titel": "Intressenter", "kalla": _K, "poster": [
        {"text": "Kommunstyrelsen", "x": 6, "y": 9}, {"text": "Boende", "x": 9, "y": 3}]},
    "ekosystem": {"typ": "ekosystem", "titel": "Ekosystem kring tjänsten", "kalla": _K, "centrum": {"text": "E-tjänsten"},
                  "ringar": ["Kärna", "Samverkan"], "aktorer": [{"text": "Handläggare", "ring": 0}, {"text": "Region", "ring": 1}]},
    "kundresa": {"typ": "kundresa", "titel": "Kundresa", "kalla": _K, "faser": [
        {"namn": "Söka info", "handlingar": ["Läser på webben"], "kansla": 0},
        {"namn": "Ansöka", "handlingar": ["Fyller i e-tjänst"], "kansla": -1}]},
    "tjanstekarta": {"typ": "tjanstekarta", "titel": "Tjänstekarta", "kalla": _K, "steg": [
        {"namn": "Ansökan", "kund": "Skickar ansökan", "frontstage": "E-tjänst", "backstage": "Registrering", "stod": "Ärendesystem"}]},
    "orsakslopp": {"typ": "orsakslopp", "titel": "Orsaksslinga", "kalla": _K, "variabler": [
        {"id": "a", "text": "Arbetsbelastning"}, {"id": "s", "text": "Sjukfrånvaro"}],
        "samband": [{"fran": "a", "till": "s", "polaritet": "+"}, {"fran": "s", "till": "a", "polaritet": "+"}]},
    "gantt": {"typ": "gantt", "titel": "Tidplan", "kalla": _K, "aktiviteter": [
        {"id": "f", "text": "Förstudie", "start": "2027-01-11", "slut": "2027-02-19", "grupp": "Fas 1"},
        {"id": "g", "text": "Genomförande", "start": "2027-02-22", "slut": "2027-05-28", "grupp": "Fas 2", "beroende": ["f"]}]},
    "fardplan": {"typ": "fardplan", "titel": "Färdplan", "kalla": _K, "spar": ["Digitalisering"], "poster": [
        {"text": "Ny e-tjänst", "spar": "Digitalisering", "start": "2027-K1", "slut": "2027-K2"}]},
    "beroenden": {"typ": "beroenden", "titel": "Beroenden", "kalla": _K, "noder": [{"id": "a", "text": "Avtal"}, {"id": "b", "text": "Införande"}],
                  "kanter": [{"fran": "a", "till": "b"}]},
    "raci": {"typ": "raci", "titel": "RACI", "kalla": _K, "roller": ["Chef", "Handläggare"], "aktiviteter": [
        {"text": "Fatta beslut", "tilldelning": {"Chef": "A", "Handläggare": "R"}}]},
}

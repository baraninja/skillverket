# SPDX-License-Identifier: Apache-2.0
"""Layoutalgoritmer för visuella diagram (endast standardbiblioteket).

* layered()   – skiktad layout ("Sugiyama-lite") för flöden och beroenden: cykelbrytning,
                längsta-väg-rangordning, hjälpnoder för långa kanter, barycentrisk ordning
                för färre korsningar och koordinater som dras mot grannarnas medelläge.
* tree()      – trädlayout för organisationsscheman och beslutsträd, med valfri stapling av
                många löv under samma förälder.
* route_orth()– ortogonal ruttning som väljer den kandidat som inte korsar andra figurer.

Licens Apache-2.0 (Skillverket).
"""
from __future__ import annotations

from collections import defaultdict

from skillverket_ritning import segment_hits_box


# ---------------------------------------------------------------- skiktad layout

def _break_cycles(nodes, edges):
    """Returnerar mängden kanter (index) som vänds för att grafen ska bli acyklisk (DFS-bakåtkanter)."""
    adj = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
    state = {n: 0 for n in nodes}
    rev = set()

    def dfs(start):
        stack = [(start, iter(adj[start]))]
        state[start] = 1
        while stack:
            n, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                state[n] = 2
                stack.pop()
                continue
            v, i = nxt
            if state[v] == 1:
                rev.add(i)
            elif state[v] == 0:
                state[v] = 1
                stack.append((v, iter(adj[v])))

    indeg = defaultdict(int)
    for u, v in edges:
        indeg[v] += 1
    for n in [n for n in nodes if indeg[n] == 0] + list(nodes):
        if state[n] == 0:
            dfs(n)
    return rev


def _crossings(layers, pos, edges_by_layer):
    c = 0
    for r, es in edges_by_layer.items():
        es = [(pos[u], pos[v]) for u, v in es]
        for i in range(len(es)):
            for j in range(i + 1, len(es)):
                if (es[i][0] - es[j][0]) * (es[i][1] - es[j][1]) < 0:
                    c += 1
    return c


def layered(nodes, edges, size, direction="TB", rank_sep=56, node_sep=28, fixed_rank=None, sweeps=12):
    """Skiktad layout.

    nodes: lista av id (ordningen används som utgångsläge), edges: lista av (u, v),
    size: {id: (b, h)}. direction "TB" (uppifrån och ned) eller "LR" (vänster till höger).
    fixed_rank: valfri {id: rang}. Returnerar dict med
      pos {id: (cx, cy)}, rank {id: r}, chains [lista av punkter per kant], reversed {kantindex},
      bbox (b, h), rank_pos [(start, slut) per rang längs rangaxeln].
    """
    nodes = list(dict.fromkeys(nodes))
    rev = _break_cycles(nodes, edges)
    dag = [(v, u) if i in rev else (u, v) for i, (u, v) in enumerate(edges)]
    rank = {n: 0 for n in nodes}
    if fixed_rank:
        rank.update({n: r for n, r in fixed_rank.items() if n in rank})
    for _ in range(len(nodes) + 1):
        changed = False
        for u, v in dag:
            if u == v:
                continue
            if rank[v] < rank[u] + 1 and not (fixed_rank and v in fixed_rank):
                rank[v] = rank[u] + 1
                changed = True
        if not changed:
            break
    # dra källor nedåt mot sina efterföljare (kortare kanter)
    succ = defaultdict(list)
    for u, v in dag:
        succ[u].append(v)
    for n in sorted(nodes, key=lambda n: -rank[n]):
        if succ[n] and not (fixed_rank and n in fixed_rank):
            rank[n] = max(rank[n], min(rank[v] for v in succ[n]) - 1)
    # hjälpnoder
    chain_nodes = []
    allnodes = list(nodes)
    sz = dict(size)
    lay_edges = []
    for i, (u, v) in enumerate(dag):
        if u == v:
            chain_nodes.append([u, v])
            continue
        ch = [u]
        if rank[v] < rank[u]:
            u, v = v, u
        for r in range(rank[u] + 1, rank[v]):
            d = f"__d{i}_{r}"
            rank[d] = r
            allnodes.append(d)
            sz[d] = (8, 8)
            ch.append(d)
        ch.append(v if ch[0] == u else u)
        if ch[0] != (dag[i][0]):
            ch = list(reversed(ch))
        chain_nodes.append(ch)
        for a, b in zip(ch, ch[1:]):
            lay_edges.append((a, b) if rank[a] < rank[b] else (b, a))
    nr = max(rank.values()) + 1 if rank else 0
    layers = [[] for _ in range(nr)]
    for n in allnodes:
        layers[rank[n]].append(n)
    up, down = defaultdict(list), defaultdict(list)
    for a, b in lay_edges:
        down[a].append(b)
        up[b].append(a)
    pos = {}

    def set_pos():
        for L in layers:
            for i, n in enumerate(L):
                pos[n] = i

    set_pos()
    by_layer = defaultdict(list)
    for a, b in lay_edges:
        by_layer[rank[a]].append((a, b))
    best = [list(L) for L in layers]
    best_c = _crossings(layers, pos, by_layer)
    for it in range(sweeps):
        rng = range(1, nr) if it % 2 == 0 else range(nr - 2, -1, -1)
        for r in rng:
            nb = up if it % 2 == 0 else down
            def key(n):
                ns = nb[n]
                return (sum(pos[m] for m in ns) / len(ns)) if ns else pos[n]
            layers[r].sort(key=key)
            for i, n in enumerate(layers[r]):
                pos[n] = i
        c = _crossings(layers, pos, by_layer)
        if c < best_c:
            best_c, best = c, [list(L) for L in layers]
    layers = best
    set_pos()
    # koordinater: along = tvärs rangaxeln
    horiz = direction == "TB"
    ext_along = lambda n: sz[n][0] if horiz else sz[n][1]
    ext_rank = lambda n: sz[n][1] if horiz else sz[n][0]
    along = {}
    for L in layers:
        x = 0.0
        for n in L:
            w = ext_along(n)
            along[n] = x + w / 2
            x += w + (node_sep if not n.startswith("__d") else node_sep * 0.5)
    for it in range(24):
        order = range(nr) if it % 2 == 0 else range(nr - 1, -1, -1)
        for r in order:
            L = layers[r]
            desired = []
            for n in L:
                ns = up[n] + down[n]
                desired.append(sum(along[m] for m in ns) / len(ns) if ns else along[n])
            # placera i ordning med minsta avstånd: ett pass från vänster och ett från höger, medelvärdet
            def sep(i):
                a_, b_ = L[i - 1], L[i]
                return (ext_along(a_) + ext_along(b_)) / 2 + (node_sep * 0.5 if (a_.startswith("__d") or b_.startswith("__d")) else node_sep)
            a_ = list(desired)
            for i in range(1, len(L)):
                a_[i] = max(desired[i], a_[i - 1] + sep(i))
            b_ = list(desired)
            for i in range(len(L) - 2, -1, -1):
                b_[i] = min(desired[i], b_[i + 1] - sep(i + 1))
            xs = [(p + q) / 2 for p, q in zip(a_, b_)]
            for n, x in zip(L, xs):
                along[n] = x
    lo = min(along[n] - ext_along(n) / 2 for n in allnodes) if allnodes else 0
    for n in along:
        along[n] -= lo
    rank_pos = []
    acc = 0.0
    for L in layers:
        t = max([ext_rank(n) for n in L if not n.startswith("__d")] or [10])
        rank_pos.append((acc, acc + t))
        acc += t + rank_sep
    rcenter = {n: (rank_pos[rank[n]][0] + rank_pos[rank[n]][1]) / 2 for n in allnodes}
    P = {n: ((along[n], rcenter[n]) if horiz else (rcenter[n], along[n])) for n in allnodes}
    width = max((along[n] + ext_along(n) / 2) for n in allnodes) if allnodes else 0
    depth = acc - rank_sep
    bbox = (width, depth) if horiz else (depth, width)
    chains = [[P[n] for n in ch] for ch in chain_nodes]
    return {"pos": {n: P[n] for n in nodes}, "rank": {n: rank[n] for n in nodes}, "chains": chains,
            "chain_ids": chain_nodes, "reversed": rev, "bbox": bbox, "rank_pos": rank_pos, "layers": layers,
            "all_pos": P}


def route_layered(L, size, edges, direction="TB", rank_sep=56):
    """Ortogonala rutter för en skiktad layout. Returnerar [(punkter, käll-sida, mål-sida)] per kant."""
    horiz = direction == "TB"
    out = []
    gap_slots = defaultdict(int)
    pos = L["all_pos"]
    rank_pos = L["rank_pos"]
    # högsta utsträckning tvärs rangaxeln per rang (för bakåtkanter)
    for i, (u, v) in enumerate(edges):
        ch = L["chain_ids"][i]
        if u == v:
            out.append(([pos[u], pos[u]], None, None))
            continue
        back = i in L["reversed"]
        if back:
            ru, rv = L["rank"][u], L["rank"][v]
            lo, hi = min(ru, rv), max(ru, rv)
            members = [n for r in range(lo, hi + 1) for n in L["layers"][r] if not n.startswith("__d")]
            k = gap_slots[("back",)]
            gap_slots[("back",)] += 1
            if horiz:
                X = max(pos[n][0] + size[n][0] / 2 for n in members) + 20 + 12 * k
                (ux, uy), (vx, vy) = pos[u], pos[v]
                pts = [(ux + size[u][0] / 2, uy), (X, uy), (X, vy), (vx + size[v][0] / 2, vy)]
                out.append((pts, "right", "right"))
            else:
                Y = max(pos[n][1] + size[n][1] / 2 for n in members) + 20 + 12 * k
                (ux, uy), (vx, vy) = pos[u], pos[v]
                pts = [(ux, uy + size[u][1] / 2), (ux, Y), (vx, Y), (vx, vy + size[v][1] / 2)]
                out.append((pts, "bottom", "bottom"))
            continue
        pts = []
        for j, n in enumerate(ch):
            cx, cy = pos[n]
            if j == 0:
                pts.append((cx, cy + size[n][1] / 2) if horiz else (cx + size[n][0] / 2, cy))
            if j > 0:
                r = L["rank"].get(n, None)
                if r is None:
                    r = int(n.split("_")[-1]) if n.startswith("__d") else 0
                prev_r = r - 1
                g0, g1 = rank_pos[prev_r][1], rank_pos[r][0]
                slot = gap_slots[prev_r]
                gap_slots[prev_r] += 1
                mid = (g0 + g1) / 2 + ((slot % 5) - 2) * min(6, (g1 - g0) / 8)
                px, py = pts[-1]
                if horiz:
                    pts += [(px, mid), (cx, mid)]
                else:
                    pts += [(mid, py), (mid, cy)]
                if j == len(ch) - 1:
                    pts.append((cx, cy - size[n][1] / 2) if horiz else (cx - size[n][0] / 2, cy))
                else:
                    pts.append((cx, cy) if True else None)
        out.append((_clean(pts), "bottom" if horiz else "right", "top" if horiz else "left"))
    return out


def _clean(pts):
    out = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - out[-1][0]) < 0.01 and abs(p[1] - out[-1][1]) < 0.01:
            continue
        if len(out) >= 2:
            a, b = out[-2], out[-1]
            if (abs(a[0] - b[0]) < 0.01 and abs(b[0] - p[0]) < 0.01) or (abs(a[1] - b[1]) < 0.01 and abs(b[1] - p[1]) < 0.01):
                out[-1] = p
                continue
        out.append(p)
    return out


# ---------------------------------------------------------------- träd

def tree(root, children, size, direction="TB", sib_sep=22, level_sep=54, stack_leaves=4, stack_indent=22):
    """Trädlayout. children: {id: [barn]}. Returnerar {pos: {id: (cx, cy)}, stacked: set, bbox}.

    Om en nod har minst stack_leaves barn som alla är löv staplas de lodrätt (vanligt i organisationsscheman, TB).
    """
    horiz = direction == "TB"
    pos, stacked = {}, set()
    W = lambda n: size[n][0] if horiz else size[n][1]
    D = lambda n: size[n][1] if horiz else size[n][0]

    def is_stack(n):
        ch = children.get(n, [])
        return horiz and stack_leaves and len(ch) >= stack_leaves and all(not children.get(c) for c in ch)

    def width(n):
        ch = children.get(n, [])
        if not ch:
            return W(n)
        if is_stack(n):
            return max(W(n), stack_indent + max(W(c) for c in ch))
        return max(W(n), sum(width(c) for c in ch) + sib_sep * (len(ch) - 1))

    depth_of = {}

    def assign_depth(n, d):
        depth_of[n] = d
        for c in children.get(n, []):
            assign_depth(c, d + 1)

    assign_depth(root, 0)
    maxd = max(depth_of.values())
    level_ext = [0.0] * (maxd + 1)
    for n, d in depth_of.items():
        level_ext[d] = max(level_ext[d], D(n))
    level_start = [0.0]
    for d in range(1, maxd + 1):
        level_start.append(level_start[-1] + level_ext[d - 1] + level_sep)

    def place(n, left):
        ch = children.get(n, [])
        wn = width(n)
        d = depth_of[n]
        rc = level_start[d] + level_ext[d] / 2
        if not ch:
            pos[n] = (left + wn / 2, rc)
            return
        if is_stack(n):
            pos[n] = (left + wn / 2, rc)
            x0 = left + wn / 2 - W(n) / 2 + stack_indent
            y = level_start[d] + level_ext[d] + level_sep * 0.55
            for c in ch:
                pos[c] = (x0 + W(c) / 2, y + D(c) / 2)
                stacked.add(c)
                y += D(c) + 12
            return
        total = sum(width(c) for c in ch) + sib_sep * (len(ch) - 1)
        x = left + (wn - total) / 2
        for c in ch:
            place(c, x)
            x += width(c) + sib_sep
        pos[n] = ((pos[ch[0]][0] + pos[ch[-1]][0]) / 2, rc)

    place(root, 0)
    if not horiz:
        pos = {n: (p[1], p[0]) for n, p in pos.items()}
    xs = [pos[n][0] + size[n][0] / 2 for n in pos]
    ys = [pos[n][1] + size[n][1] / 2 for n in pos]
    return {"pos": pos, "stacked": stacked, "bbox": (max(xs), max(ys)), "depth": depth_of, "level_start": level_start,
            "level_ext": level_ext}


# ---------------------------------------------------------------- ortogonal ruttning

def _side_pt(box, side):
    x, y, w, h = box
    return {"top": (x + w / 2, y), "bottom": (x + w / 2, y + h), "left": (x, y + h / 2), "right": (x + w, y + h / 2)}[side]


def _score(pts, obstacles, sides=None, avoid=None):
    hits = 0
    for o in obstacles:
        for a, b in zip(pts, pts[1:]):
            if segment_hits_box(a, b, o, pad=-3):
                hits += 1
                break
    length = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:]))
    pen = 0
    if avoid and sides:
        if sides[0] in avoid[0]:
            pen += 45 * avoid[0].count(sides[0]) if isinstance(avoid[0], list) else 45
        if sides[1] in avoid[1]:
            pen += 70 * avoid[1].count(sides[1]) if isinstance(avoid[1], list) else 70
    return hits * 10000 + length + (len(pts) - 2) * 25 + pen


def route_orth(a, b, obstacles, xs=(), ys=(), stub=14, avoid=None):
    """Bästa ortogonala rutt mellan rutorna a och b (x, y, b, h) som undviker obstacles.

    xs/ys: tänkbara kanaler (lodräta/vågräta) för omvägar. avoid = (källsidor, målsidor) som redan används
    och därför straffas. Returnerar (punkter, käll-sida, mål-sida).
    """
    cands = []
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    acx, acy, bcx, bcy = ax + aw / 2, ay + ah / 2, bx + bw / 2, by + bh / 2
    # 1. höger → vänster
    if bx >= ax + aw - 1:
        p, q = _side_pt(a, "right"), _side_pt(b, "left")
        if abs(p[1] - q[1]) < 0.5:
            cands.append(([p, q], "right", "left"))
        mids = [x for x in xs if p[0] + 4 < x < q[0] - 4] or [(p[0] + q[0]) / 2]
        for mx in mids:
            cands.append(([p, (mx, p[1]), (mx, q[1]), q], "right", "left"))
        for cy in ys:
            cands.append(([p, (p[0] + stub, p[1]), (p[0] + stub, cy), (q[0] - stub, cy), (q[0] - stub, q[1]), q], "right", "left"))
    # 2. vänster → höger (bakåt) eller samma kolumn: via kanal under/över
    if bx + bw <= ax + 1:
        p, q = _side_pt(a, "left"), _side_pt(b, "right")
        mids = [x for x in xs if q[0] + 4 < x < p[0] - 4] or [(p[0] + q[0]) / 2]
        for mx in mids:
            cands.append(([p, (mx, p[1]), (mx, q[1]), q], "left", "right"))
    # 3. lodrätt: botten → topp eller topp → botten
    if by >= ay + ah - 1:
        p, q = _side_pt(a, "bottom"), _side_pt(b, "top")
        if abs(p[0] - q[0]) < 0.5:
            cands.append(([p, q], "bottom", "top"))
        mids = [y for y in ys if p[1] + 4 < y < q[1] - 4] or [(p[1] + q[1]) / 2]
        for my in mids:
            cands.append(([p, (p[0], my), (q[0], my), q], "bottom", "top"))
        q2 = _side_pt(b, "left") if bx > acx else _side_pt(b, "right")
        cands.append(([p, (p[0], q2[1]), q2], "bottom", "left" if bx > acx else "right"))
    if ay >= by + bh - 1:
        p, q = _side_pt(a, "top"), _side_pt(b, "bottom")
        if abs(p[0] - q[0]) < 0.5:
            cands.append(([p, q], "top", "bottom"))
        mids = [y for y in ys if q[1] + 4 < y < p[1] - 4] or [(p[1] + q[1]) / 2]
        for my in mids:
            cands.append(([p, (p[0], my), (q[0], my), q], "top", "bottom"))
        q2 = _side_pt(b, "left") if bx > acx else _side_pt(b, "right")
        cands.append(([p, (p[0], q2[1]), q2], "top", "left" if bx > acx else "right"))
    # 4. L-form: ut från sidan, in uppifrån eller nedifrån
    for sa in ("left", "right"):
        p = _side_pt(a, sa)
        if (sa == "right" and bcx > p[0] + 8) or (sa == "left" and bcx < p[0] - 8):
            sb = "top" if by > p[1] else "bottom"
            q = _side_pt(b, sb)
            if (sb == "top" and q[1] > p[1] + 8) or (sb == "bottom" and q[1] < p[1] - 8):
                cands.append(([p, (q[0], p[1]), q], sa, sb))
    # 5. omväg via kanal: botten/topp ut, in från botten/topp
    for cy in ys:
        for sa in ("bottom", "top"):
            for sb in ("bottom", "top"):
                p, q = _side_pt(a, sa), _side_pt(b, sb)
                if (sa == "bottom" and cy < p[1]) or (sa == "top" and cy > p[1]):
                    continue
                if (sb == "bottom" and cy < q[1]) or (sb == "top" and cy > q[1]):
                    continue
                cands.append(([p, (p[0], cy), (q[0], cy), q], sa, sb))
    for cx in xs:
        p, q = _side_pt(a, "right"), _side_pt(b, "right")
        if cx > p[0] and cx > q[0]:
            cands.append(([p, (cx, p[1]), (cx, q[1]), q], "right", "right"))
    if not cands:
        p, q = (acx, acy), (bcx, bcy)
        cands.append(([p, (bcx, acy), q], None, None))
    best = min(cands, key=lambda c: _score(c[0], obstacles, (c[1], c[2]), avoid))
    return _clean(best[0]), best[1], best[2]

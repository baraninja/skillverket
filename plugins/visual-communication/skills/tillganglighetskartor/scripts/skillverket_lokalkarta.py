# SPDX-License-Identifier: Apache-2.0
"""Skillverkets kartmotor för kartor på lokal nivå (DeSO, RegSO, tillgänglighet) i SWEREF 99 TM.

Innehåll
* Geometri: ytor, punkt-i-polygon, etikettpunkt (polylabel-liknande), gemensamma gränser
  mellan områden (för RegSO- och kommungränser ur DeSO), avstånd punkt–linje.
* Koordinater: WGS 84 (lat/lon) ⇄ SWEREF 99 TM (EPSG:3006) med Lantmäteriets formler för
  Gauss–Krügerprojektion – ingen pyproj behövs.
* Områdesextrakt: läser JSON från deso_extrakt.py (GeoJSON-struktur i SWEREF 99 TM).
* Scen: en enkel scengraf i punkter som ritas till SVG (endast standardbiblioteket),
  fristående HTML (SVG + datatabell) och PNG/PDF (matplotlib).
* Kartelement: rubrik, teckenförklaring, skalstock, norrpil och källrader.

Används av skillsen deso-regso-kartor och tillganglighetskartor. Källa: shared/scripts/skillverket_lokalkarta.py
i Skillverket. Licens Apache-2.0.
"""
from __future__ import annotations

import html
import json
import math
from pathlib import Path

try:
    import skillverket_design as ad
except ImportError:  # pragma: no cover - källträdet
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import skillverket_design as ad

HATCH_COLOR = "#5E6670"
MISSING_FILL = "#D5D9DE"
CONTEXT_FILL = "#F4F4F2"
PROJ_NOTE = "Projektion: SWEREF 99 TM (EPSG:3006)."

# ================================================================ geometri


def ring_area(r) -> float:
    """Signerad yta (moturs positiv i ett koordinatsystem med y uppåt)."""
    s = 0.0
    n = len(r)
    for i in range(n):
        x0, y0 = r[i]
        x1, y1 = r[(i + 1) % n]
        s += x0 * y1 - x1 * y0
    return s / 2


def rings_area(rings) -> float:
    """Yta för en uppsättning ringar med jämn-udda-regel: ytterringar minus hål (absolutvärden)."""
    if not rings:
        return 0.0
    # Ringar som ligger inuti ett jämnt antal andra ringar är ytterringar.
    tot = 0.0
    for i, r in enumerate(rings):
        a = abs(ring_area(r))
        px, py = r[0]
        depth = sum(1 for j, o in enumerate(rings) if j != i and point_in_ring(px, py, o))
        tot += a if depth % 2 == 0 else -a
    return tot


def point_in_ring(x, y, r) -> bool:
    inside = False
    n = len(r)
    j = n - 1
    for i in range(n):
        xi, yi = r[i]
        xj, yj = r[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-300) + xi:
            inside = not inside
        j = i
    return inside


def point_in_rings(x, y, rings) -> bool:
    """Jämn-udda-regel över alla ringar (fungerar för multipolygoner med hål)."""
    c = False
    for r in rings:
        if point_in_ring(x, y, r):
            c = not c
    return c


def bbox_of(rings):
    xs = [p[0] for r in rings for p in r]
    ys = [p[1] for r in rings for p in r]
    return (min(xs), min(ys), max(xs), max(ys))


def bbox_union(bbs):
    bbs = list(bbs)
    return (min(b[0] for b in bbs), min(b[1] for b in bbs), max(b[2] for b in bbs), max(b[3] for b in bbs))


def pad_bbox(bb, frac=0.04):
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    return (bb[0] - w * frac, bb[1] - h * frac, bb[2] + w * frac, bb[3] + h * frac)


def seg_dist2(px, py, ax, ay, bx, by) -> float:
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = 0.0 if L == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L))
    qx, qy = ax + t * dx - px, ay + t * dy - py
    return qx * qx + qy * qy


def dist_to_rings(x, y, rings) -> float:
    best = float("inf")
    for r in rings:
        n = len(r)
        for i in range(n):
            a, b = r[i], r[(i + 1) % n]
            d = seg_dist2(x, y, a[0], a[1], b[0], b[1])
            if d < best:
                best = d
    return math.sqrt(best)


def label_point(rings, iterations: int = 3, n: int = 14):
    """Punkt långt in i polygonen (approximativ 'pole of inaccessibility'). Returnerar (x, y, avstånd)."""
    x0, y0, x1, y1 = bbox_of(rings)
    best = None
    cx0, cy0, cx1, cy1 = x0, y0, x1, y1
    for _ in range(iterations):
        dx, dy = (cx1 - cx0) / n, (cy1 - cy0) / n
        for i in range(n + 1):
            for j in range(n + 1):
                x, y = cx0 + i * dx, cy0 + j * dy
                if not point_in_rings(x, y, rings):
                    continue
                d = dist_to_rings(x, y, rings)
                if best is None or d > best[2]:
                    best = (x, y, d)
        if best is None:
            break
        cx0, cx1 = best[0] - 2 * dx, best[0] + 2 * dx
        cy0, cy1 = best[1] - 2 * dy, best[1] + 2 * dy
    if best is None:  # mycket smal yta: använd en hörnpunkt
        r = max(rings, key=lambda r: abs(ring_area(r)))
        return (r[0][0], r[0][1], 0.0)
    return best


def clip_ring_to_rect(ring, rect):
    """Sutherland–Hodgman: klipper en ring (sidkoordinater) mot rektangeln (x, y, b, h)."""
    x0, y0, w, h = rect
    x1, y1 = x0 + w, y0 + h
    edges = [(lambda p: p[0] >= x0, lambda a, b: (x0, a[1] + (b[1] - a[1]) * (x0 - a[0]) / (b[0] - a[0]))),
             (lambda p: p[0] <= x1, lambda a, b: (x1, a[1] + (b[1] - a[1]) * (x1 - a[0]) / (b[0] - a[0]))),
             (lambda p: p[1] >= y0, lambda a, b: (a[0] + (b[0] - a[0]) * (y0 - a[1]) / (b[1] - a[1]), y0)),
             (lambda p: p[1] <= y1, lambda a, b: (a[0] + (b[0] - a[0]) * (y1 - a[1]) / (b[1] - a[1]), y1))]
    out = list(ring)
    for inside, cut in edges:
        if not out:
            break
        src, out = out, []
        prev = src[-1]
        for cur in src:
            if inside(cur):
                if not inside(prev):
                    out.append(cut(prev, cur))
                out.append(cur)
            elif inside(prev):
                out.append(cut(prev, cur))
            prev = cur
    return out


def clip_rings_to_rect(rings, rect):
    return [r for r in (clip_ring_to_rect(r, rect) for r in rings) if len(r) >= 3]


def _key(p):
    return (round(p[0], 3), round(p[1], 3))


def shared_boundaries(features, group=None):
    """Delar upp alla områdesgränser i yttre gräns och inre gränser mellan olika grupper.

    features: lista med {"rings": [...], ...}. group: funktion feature → gruppnyckel (t.ex. RegSO-kod).
    Gränser mellan två områden i samma grupp tas bort. Kräver att grannar delar hörnpunkter exakt,
    vilket gäller för extrakt från deso_extrakt.py (topologibevarande förenkling).
    Returnerar {"yttre": [polylinjer], "inre": [polylinjer]}."""
    segs: dict = {}
    for idx, f in enumerate(features):
        g = group(f) if group else idx
        for r in f["rings"]:
            n = len(r)
            for i in range(n):
                a, b = _key(r[i]), _key(r[(i + 1) % n])
                if a == b:
                    continue
                k = (a, b) if a <= b else (b, a)
                segs.setdefault(k, []).append(g)
    outer, inner = [], []
    for k, gs in segs.items():
        if len(gs) == 1:
            outer.append(k)
        elif len(set(gs)) > 1:
            inner.append(k)
    return {"yttre": chain_segments(outer), "inre": chain_segments(inner)}


def chain_segments(segs):
    """Sätter ihop segment (a, b) till sammanhängande polylinjer."""
    adj: dict = {}
    for a, b in segs:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    used = set()
    lines = []

    def walk(start, nxt):
        line = [start, nxt]
        used.add(frozenset((start, nxt)))
        prev, cur = start, nxt
        while len(adj[cur]) == 2:
            cand = adj[cur][0] if adj[cur][0] != prev else adj[cur][1]
            e = frozenset((cur, cand))
            if e in used:
                break
            used.add(e)
            line.append(cand)
            prev, cur = cur, cand
        return line

    for v, ns in adj.items():  # börja i ändpunkter och knutpunkter
        if len(ns) != 2:
            for w in ns:
                if frozenset((v, w)) not in used:
                    lines.append(walk(v, w))
    for v, ns in adj.items():  # kvarvarande slutna slingor
        for w in ns:
            if frozenset((v, w)) not in used:
                lines.append(walk(v, w))
    return lines


# ================================================================ koordinater (SWEREF 99 TM)

_A = 6378137.0
_F = 1 / 298.257222101
_K0 = 0.9996
_L0 = math.radians(15.0)
_FE = 500000.0


def _tm_constants():
    f = _F
    e2 = f * (2 - f)
    n = f / (2 - f)
    ah = _A / (1 + n) * (1 + n * n / 4 + n ** 4 / 64)
    return e2, n, ah


def wgs84_to_sweref(lat: float, lon: float) -> tuple[float, float]:
    """WGS 84 (grader) → SWEREF 99 TM (E, N) i meter. Gauss–Krüger enligt Lantmäteriets formler."""
    e2, n, ah = _tm_constants()
    A = e2
    B = (5 * e2 ** 2 - e2 ** 3) / 6
    C = (104 * e2 ** 3 - 45 * e2 ** 4) / 120
    D = 1237 * e2 ** 4 / 1260
    b1 = n / 2 - 2 * n ** 2 / 3 + 5 * n ** 3 / 16 + 41 * n ** 4 / 180
    b2 = 13 * n ** 2 / 48 - 3 * n ** 3 / 5 + 557 * n ** 4 / 1440
    b3 = 61 * n ** 3 / 240 - 103 * n ** 4 / 140
    b4 = 49561 * n ** 4 / 161280
    phi, lam = math.radians(lat), math.radians(lon)
    s = math.sin(phi)
    phis = phi - s * math.cos(phi) * (A + B * s ** 2 + C * s ** 4 + D * s ** 6)
    dl = lam - _L0
    xip = math.atan(math.tan(phis) / math.cos(dl))
    etap = math.atanh(math.cos(phis) * math.sin(dl))
    x = _K0 * ah * (xip + b1 * math.sin(2 * xip) * math.cosh(2 * etap) + b2 * math.sin(4 * xip) * math.cosh(4 * etap)
                    + b3 * math.sin(6 * xip) * math.cosh(6 * etap) + b4 * math.sin(8 * xip) * math.cosh(8 * etap))
    y = _K0 * ah * (etap + b1 * math.cos(2 * xip) * math.sinh(2 * etap) + b2 * math.cos(4 * xip) * math.sinh(4 * etap)
                    + b3 * math.cos(6 * xip) * math.sinh(6 * etap) + b4 * math.cos(8 * xip) * math.sinh(8 * etap)) + _FE
    return y, x  # (E, N)


def sweref_to_wgs84(e: float, nn: float) -> tuple[float, float]:
    """SWEREF 99 TM (E, N) → WGS 84 (lat, lon) i grader."""
    e2, n, ah = _tm_constants()
    d1 = n / 2 - 2 * n ** 2 / 3 + 37 * n ** 3 / 96 - n ** 4 / 360
    d2 = n ** 2 / 48 + n ** 3 / 15 - 437 * n ** 4 / 1440
    d3 = 17 * n ** 3 / 480 - 37 * n ** 4 / 840
    d4 = 4397 * n ** 4 / 161280
    As = e2 + e2 ** 2 + e2 ** 3 + e2 ** 4
    Bs = -(7 * e2 ** 2 + 17 * e2 ** 3 + 30 * e2 ** 4) / 6
    Cs = (224 * e2 ** 3 + 889 * e2 ** 4) / 120
    Ds = -(4279 * e2 ** 4) / 1260
    xi = nn / (_K0 * ah)
    eta = (e - _FE) / (_K0 * ah)
    xip = xi - d1 * math.sin(2 * xi) * math.cosh(2 * eta) - d2 * math.sin(4 * xi) * math.cosh(4 * eta) \
        - d3 * math.sin(6 * xi) * math.cosh(6 * eta) - d4 * math.sin(8 * xi) * math.cosh(8 * eta)
    etap = eta - d1 * math.cos(2 * xi) * math.sinh(2 * eta) - d2 * math.cos(4 * xi) * math.sinh(4 * eta) \
        - d3 * math.cos(6 * xi) * math.sinh(6 * eta) - d4 * math.cos(8 * xi) * math.sinh(8 * eta)
    phis = math.asin(math.sin(xip) / math.cosh(etap))
    dl = math.atan(math.sinh(etap) / math.cos(xip))
    s = math.sin(phis)
    phi = phis + s * math.cos(phis) * (As + Bs * s ** 2 + Cs * s ** 4 + Ds * s ** 6)
    return math.degrees(phi), math.degrees(_L0 + dl)


def to_sweref(pt) -> tuple[float, float]:
    """Tolkar en punkt: [E, N] i SWEREF 99 TM, eller {"lat":..,"lon":..} / [lon, lat] i WGS 84."""
    if isinstance(pt, dict):
        if "lat" in pt and "lon" in pt:
            return wgs84_to_sweref(float(pt["lat"]), float(pt["lon"]))
        if "e" in pt and "n" in pt:
            return float(pt["e"]), float(pt["n"])
        if "x" in pt and "y" in pt:
            return float(pt["x"]), float(pt["y"])
        raise ValueError(f"Okänd punkt: {pt}")
    a, b = float(pt[0]), float(pt[1])
    if abs(a) <= 180 and abs(b) <= 90:  # GeoJSON-ordning lon, lat
        return wgs84_to_sweref(b, a)
    return a, b


# ================================================================ områdesextrakt


class Extract:
    """Områdesextrakt (JSON) från deso_extrakt.py eller annan GeoJSON i SWEREF 99 TM."""

    def __init__(self, path: str | Path):
        gj = json.loads(Path(path).read_text(encoding="utf-8"))
        self.path = Path(path)
        self.meta = gj.get("skillverket", {})
        self.features = []
        for f in gj["features"]:
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            rings = [[tuple(p[:2]) for p in (ring[:-1] if list(ring[0]) == list(ring[-1]) else ring)]
                     for poly in polys for ring in poly]
            rings = [r for r in rings if len(r) >= 3]
            if rings and abs(rings[0][0][0]) <= 180 and abs(rings[0][0][1]) <= 90:
                rings = [[wgs84_to_sweref(y, x) for x, y in r] for r in rings]
            props = dict(f.get("properties") or {})
            kod = str(props.get("kod") or props.get("desokod") or props.get("regsokod") or props.get("id") or "")
            self.features.append({"kod": kod, "props": props, "rings": rings, "bbox": bbox_of(rings)})
        self.by = {f["kod"]: f for f in self.features}
        self.bbox = bbox_union(f["bbox"] for f in self.features)

    def area_km2(self, kod) -> float:
        return rings_area(self.by[kod]["rings"]) / 1e6


# ================================================================ projektion till sidan


class Proj:
    """Linjär avbildning från SWEREF 99 TM (meter) till sidkoordinater (punkter, y nedåt)."""

    def __init__(self, bb, rect, align="center"):
        x, y, w, h = rect
        self.s = min(w / (bb[2] - bb[0]), h / (bb[3] - bb[1]))
        mw, mh = (bb[2] - bb[0]) * self.s, (bb[3] - bb[1]) * self.s
        ox = x + (w - mw) / 2 if align == "center" else x
        oy = y + (h - mh) / 2
        self.ox = ox - bb[0] * self.s
        self.oy = oy + bb[3] * self.s
        self.rect = (ox, oy, mw, mh)

    def __call__(self, X, Y):
        return self.ox + X * self.s, self.oy - Y * self.s

    def inv(self, x, y):
        return (x - self.ox) / self.s, (self.oy - y) / self.s

    def rings(self, rings):
        return [[self(X, Y) for X, Y in r] for r in rings]


# ================================================================ scen


class Scene:
    """Scengraf i punkter. Element: path, line, circle, rect, text. Klippning med clip-id."""

    def __init__(self, W, H, theme):
        self.W, self.H, self.t = W, H, theme
        self.items: list[dict] = []
        self.clips: dict[str, dict] = {}
        self.placed: list[tuple] = []  # textrutor för krockkontroll

    def add(self, **kw):
        self.items.append(kw)
        return kw

    def clip(self, cid, rect=None, rings=None):
        self.clips[cid] = {"rect": rect, "rings": rings}
        return cid

    def path(self, rings, fill=None, stroke=None, sw=0.5, hatch=False, alpha=1.0, clip=None, kod=None,
             attrs=None, dash=None, group=None):
        return self.add(t="path", rings=rings, fill=fill, stroke=stroke, sw=sw, hatch=hatch, alpha=alpha, clip=clip,
                        kod=kod, attrs=attrs or {}, dash=dash, group=group)

    def line(self, pts, stroke="#333333", sw=1.0, alpha=1.0, clip=None, dash=None, cap="round", group=None):
        return self.add(t="line", pts=pts, stroke=stroke, sw=sw, alpha=alpha, clip=clip, dash=dash, cap=cap, group=group)

    def circle(self, x, y, r, fill=None, stroke=None, sw=0.6, alpha=1.0, clip=None, kod=None, attrs=None, group=None):
        return self.add(t="circle", x=x, y=y, r=r, fill=fill, stroke=stroke, sw=sw, alpha=alpha, clip=clip, kod=kod,
                        attrs=attrs or {}, group=group)

    def rect(self, x, y, w, h, fill=None, stroke=None, sw=0.5, hatch=False, rx=0, alpha=1.0, clip=None, group=None):
        return self.add(t="rect", x=x, y=y, w=w, h=h, fill=fill, stroke=stroke, sw=sw, hatch=hatch, rx=rx, alpha=alpha,
                        clip=clip, group=group)

    def text(self, x, y, s, size, color=None, weight="normal", anchor="start", halo=False, italic=False, clip=None,
             group=None, spacing=0.0):
        return self.add(t="text", x=x, y=y, s=str(s), size=size, color=color or self.t["text"], weight=weight,
                        anchor=anchor, halo=halo, italic=italic, clip=clip, group=group, spacing=spacing)

    def para(self, x, y, s, size, width, color=None, weight="normal", lh=1.3, **kw):
        """Radbruten text där y är första radens baslinje. Returnerar baslinjen för nästa rad."""
        for line in ad.wrap(s, width, size, self.t["font_body"], weight == "bold"):
            self.text(x, y, line, size, color, weight, **kw)
            y += size * lh
        return y

    def try_label(self, x, y, s, size, color=None, weight="normal", halo=True, pad=2.0, clip=None, bounds=None,
                  italic=False):
        """Placerar en centrerad etikett om den inte krockar med tidigare etiketter. Returnerar True/False."""
        w = ad.text_width_pt(s, size, self.t["font_body"], weight == "bold")
        box = (x - w / 2 - pad, y - size * 0.8 - pad, x + w / 2 + pad, y + size * 0.25 + pad)
        if bounds and (box[0] < bounds[0] or box[1] < bounds[1] or box[2] > bounds[2] or box[3] > bounds[3]):
            return False
        for b in self.placed:
            if not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]):
                return False
        self.placed.append(box)
        self.text(x, y, s, size, color, weight, anchor="middle", halo=halo, clip=clip, italic=italic)
        return True


def _n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def _d(rings, close=True):
    out = []
    for r in rings:
        if len(r) < 2:
            continue
        out.append("M" + " ".join(f"{_n(x)} {_n(y)}" for x, y in r) + ("Z" if close else ""))
    return "".join(out)


def to_svg(sc: Scene, title: str, desc: str, meta: dict | None = None, interactive=False) -> str:
    t = sc.t
    W, H = sc.W, sc.H
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{_n(W)}" height="{_n(H)}" viewBox="0 0 {_n(W)} {_n(H)}" '
         f'font-family="{html.escape(t["font_web"])}" role="{"group" if interactive else "img"}" aria-labelledby="kt kd">',
         f'<title id="kt">{html.escape(title)}</title>', f'<desc id="kd">{html.escape(desc)}</desc>']
    if meta is not None:
        o.append('<metadata id="skillverket-karta">' + html.escape(json.dumps(meta, ensure_ascii=False)) + "</metadata>")
    o.append('<defs><pattern id="skraffering" patternUnits="userSpaceOnUse" width="4.5" height="4.5" '
             'patternTransform="rotate(45)"><rect width="4.5" height="4.5" fill="#FFFFFF"/>'
             f'<line x1="0" y1="0" x2="0" y2="4.5" stroke="{HATCH_COLOR}" stroke-width="1.2"/></pattern>')
    for cid, c in sc.clips.items():
        if c["rect"]:
            x, y, w, h = c["rect"]
            o.append(f'<clipPath id="{cid}"><rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}"/></clipPath>')
        else:
            o.append(f'<clipPath id="{cid}"><path d="{_d(c["rings"])}" clip-rule="evenodd"/></clipPath>')
    o.append(f'</defs><rect width="{_n(W)}" height="{_n(H)}" fill="{t["bg"]}"/>')
    cur = ("__start__",)
    for it in sc.items:
        key = (it.get("group"), it.get("clip"))
        if key != cur:
            if cur != ("__start__",) and cur != (None, None):
                o.append("</g>")
            if key != (None, None):
                a = f' class="{html.escape(key[0])}"' if key[0] else ""
                a += f' clip-path="url(#{key[1]})"' if key[1] else ""
                o.append(f"<g{a}>")
            cur = key
        k = it["t"]
        if k == "path":
            fill = "url(#skraffering)" if it["hatch"] else (it["fill"] or "none")
            a = ""
            if it["stroke"]:
                a += f' stroke="{it["stroke"]}" stroke-width="{_n(it["sw"])}" stroke-linejoin="round"'
                if it.get("dash"):
                    a += f' stroke-dasharray="{it["dash"]}"'
            if it["alpha"] < 1:
                a += f' opacity="{it["alpha"]}"'
            if it.get("kod"):
                a += f' data-kod="{html.escape(it["kod"])}"'
                a += "".join(f' {kk}="{html.escape(str(vv))}"' for kk, vv in it["attrs"].items())
                if interactive:
                    a += ' tabindex="0"'
            o.append(f'<path d="{_d(it["rings"])}" fill="{fill}" fill-rule="evenodd"{a}/>')
        elif k == "line":
            d = _d([it["pts"]], close=False)
            a = f' stroke-dasharray="{it["dash"]}"' if it.get("dash") else ""
            if it["alpha"] < 1:
                a += f' stroke-opacity="{it["alpha"]}"'
            o.append(f'<path d="{d}" fill="none" stroke="{it["stroke"]}" stroke-width="{_n(it["sw"])}" '
                     f'stroke-linecap="{it["cap"]}" stroke-linejoin="round"{a}/>')
        elif k == "circle":
            a = f' stroke="{it["stroke"]}" stroke-width="{_n(it["sw"])}"' if it["stroke"] else ""
            if it["alpha"] < 1:
                a += f' fill-opacity="{it["alpha"]}"'
            if it.get("kod"):
                a += f' data-kod="{html.escape(it["kod"])}"'
                a += "".join(f' {kk}="{html.escape(str(vv))}"' for kk, vv in it["attrs"].items())
                if interactive:
                    a += ' tabindex="0"'
            o.append(f'<circle cx="{_n(it["x"])}" cy="{_n(it["y"])}" r="{_n(it["r"])}" fill="{it["fill"] or "none"}"{a}/>')
        elif k == "rect":
            fill = "url(#skraffering)" if it["hatch"] else (it["fill"] or "none")
            a = f' stroke="{it["stroke"]}" stroke-width="{_n(it["sw"])}"' if it["stroke"] else ""
            if it["rx"]:
                a += f' rx="{_n(it["rx"])}"'
            if it["alpha"] < 1:
                a += f' fill-opacity="{it["alpha"]}"'
            o.append(f'<rect x="{_n(it["x"])}" y="{_n(it["y"])}" width="{_n(it["w"])}" height="{_n(it["h"])}" fill="{fill}"{a}/>')
        elif k == "text":
            a = ' font-weight="700"' if it["weight"] == "bold" else (' font-weight="600"' if it["weight"] == "semibold" else "")
            if it["italic"]:
                a += ' font-style="italic"'
            if it["halo"]:
                a += ' stroke="#FFFFFF" stroke-width="2.6" stroke-linejoin="round" paint-order="stroke"'
            if it.get("spacing"):
                a += f' letter-spacing="{it["spacing"]}"'
            o.append(f'<text x="{_n(it["x"])}" y="{_n(it["y"])}" font-size="{_n(it["size"])}" fill="{it["color"]}" '
                     f'text-anchor="{it["anchor"]}"{a}>{html.escape(it["s"])}</text>')
    if cur not in (("__start__",), (None, None)):
        o.append("</g>")
    o.append("</svg>")
    return "\n".join(o)


def to_matplotlib(sc: Scene, out: Path, dpi: int = 200):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.patheffects as pe
        from matplotlib import font_manager
        from matplotlib.patches import Circle, PathPatch, Rectangle
        from matplotlib.path import Path as MPath
    except ImportError:
        raise SystemExit("PNG och PDF kräver matplotlib. Skriv SVG eller HTML i stället, eller installera matplotlib.")
    t = sc.t
    available = {f.name for f in font_manager.fontManager.ttflist}
    prefs = [t["font_body"], "Segoe UI", "Helvetica Neue", "Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"]
    family = next((f for f in prefs if f in available), "DejaVu Sans")
    plt.rcParams.update({"font.family": family, "hatch.linewidth": 0.7, "hatch.color": HATCH_COLOR,
                         "pdf.fonttype": 42})
    fig = plt.figure(figsize=(sc.W / 72, sc.H / 72), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, sc.W)
    ax.set_ylim(sc.H, 0)
    ax.axis("off")
    fig.patch.set_facecolor(t["bg"])

    def mpath(rings, close=True):
        verts, codes = [], []
        for r in rings:
            if len(r) < 2:
                continue
            verts += list(r) + ([r[0]] if close else [])
            codes += [MPath.MOVETO] + [MPath.LINETO] * (len(r) - 1) + ([MPath.CLOSEPOLY] if close else [])
        return MPath(verts, codes) if verts else None

    clipcache = {}

    def clip_of(cid):
        if not cid:
            return None
        if cid not in clipcache:
            c = sc.clips[cid]
            if c["rect"]:
                x, y, w, h = c["rect"]
                clipcache[cid] = Rectangle((x, y), w, h, transform=ax.transData, fill=False, lw=0)
            else:
                clipcache[cid] = PathPatch(mpath(c["rings"]), transform=ax.transData, fill=False, lw=0)
        return clipcache[cid]

    def dash_of(d):
        if not d:
            return "-"
        parts = [float(v) for v in str(d).replace(",", " ").split()]
        return (0, tuple(parts))

    z = 0
    for it in sc.items:
        z += 1
        k = it["t"]
        cp = clip_of(it.get("clip"))
        arts = []
        if k == "path":
            p = mpath(it["rings"])
            if p is None:
                continue
            if it["hatch"]:
                arts.append(PathPatch(p, facecolor="#FFFFFF", edgecolor=HATCH_COLOR, lw=0, hatch="//////", zorder=z))
            arts.append(PathPatch(p, facecolor=(it["fill"] if it["fill"] and not it["hatch"] else "none"),
                                  edgecolor=it["stroke"] or "none", lw=it["sw"] if it["stroke"] else 0,
                                  alpha=it["alpha"] if it["alpha"] < 1 else None, joinstyle="round", zorder=z,
                                  linestyle=dash_of(it.get("dash"))))
        elif k == "line":
            p = mpath([it["pts"]], close=False)
            arts.append(PathPatch(p, facecolor="none", edgecolor=it["stroke"], lw=it["sw"], alpha=it["alpha"],
                                  capstyle="round" if it["cap"] == "round" else "butt", joinstyle="round", zorder=z,
                                  linestyle=dash_of(it.get("dash"))))
        elif k == "circle":
            arts.append(Circle((it["x"], it["y"]), it["r"], facecolor=it["fill"] or "none",
                               edgecolor=it["stroke"] or "none", lw=it["sw"] if it["stroke"] else 0,
                               alpha=it["alpha"] if it["alpha"] < 1 else None, zorder=z))
        elif k == "rect":
            if it["hatch"]:
                arts.append(Rectangle((it["x"], it["y"]), it["w"], it["h"], facecolor="#FFFFFF", edgecolor=HATCH_COLOR,
                                      lw=0, hatch="//////", zorder=z))
            arts.append(Rectangle((it["x"], it["y"]), it["w"], it["h"],
                                  facecolor=(it["fill"] if it["fill"] and not it["hatch"] else "none"),
                                  edgecolor=it["stroke"] or "none", lw=it["sw"] if it["stroke"] else 0,
                                  alpha=it["alpha"] if it["alpha"] < 1 else None, zorder=z))
        elif k == "text":
            ha = {"start": "left", "middle": "center", "end": "right"}[it["anchor"]]
            tx = ax.text(it["x"], it["y"], it["s"], fontsize=it["size"], color=it["color"], ha=ha, va="baseline",
                         fontweight="bold" if it["weight"] in ("bold", "semibold") else "normal",
                         fontstyle="italic" if it["italic"] else "normal", zorder=z)
            if it["halo"]:
                tx.set_path_effects([pe.withStroke(linewidth=2.4, foreground="#FFFFFF")])
            if cp is not None:
                tx.set_clip_path(cp)
        for a in arts:
            ax.add_patch(a)
            if cp is not None:
                a.set_clip_path(cp)
    fig.savefig(out, dpi=dpi, facecolor=t["bg"])
    plt.close(fig)


def to_html(svg: str, title: str, desc: str, table_head: list[str], table_rows: list[list], notes: list[str],
            theme: dict, caption: str = "Datatabell") -> str:
    """Fristående HTML: kartan som SVG med verktygstips (data-namn/data-varde), alt-text och datatabell."""
    rows = "\n".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>" for r in table_rows)
    head = "".join(f'<th scope="col">{html.escape(h)}</th>' for h in table_head)
    notes_html = "".join(f"<p class=\"not\">{html.escape(n)}</p>" for n in notes)
    return f"""<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
body{{margin:0;background:{theme['bg']};color:{theme['text']};font-family:{theme['font_web']};}}
main{{max-width:1240px;margin:0 auto;padding:16px 20px 40px;}}
.karta svg{{width:100%;height:auto;display:block}}
.karta path[data-kod]:hover,.karta path[data-kod]:focus{{stroke:#111;stroke-width:1.6;outline:none}}
#tips{{position:fixed;pointer-events:none;background:#fff;border:1px solid #8A949E;padding:6px 9px;font-size:13px;
 border-radius:4px;box-shadow:0 2px 6px rgba(0,0,0,.15);display:none;max-width:280px}}
details{{margin-top:18px}} summary{{cursor:pointer;font-weight:600}}
table{{border-collapse:collapse;margin-top:10px;font-size:14px}} th,td{{padding:4px 10px;border-bottom:1px solid #DDE2E7;text-align:left}}
td:nth-child(n+3){{text-align:right;font-variant-numeric:tabular-nums}}
.not{{color:{theme['muted']};font-size:13px;margin:4px 0}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
@media (prefers-reduced-motion: reduce){{*{{transition:none!important}}}}
</style></head><body><main>
<p class="sr" id="alt">{html.escape(desc)}</p>
<div class="karta">{svg}</div>
<div id="tips" role="status" aria-live="polite"></div>
<details><summary>{html.escape(caption)}</summary>
<table><caption class="not">{html.escape(title)}</caption><thead><tr>{head}</tr></thead><tbody>
{rows}
</tbody></table>
{notes_html}</details>
</main>
<script>
(function(){{
var tip=document.getElementById('tips');
function show(e,el){{var n=el.getAttribute('data-namn')||el.getAttribute('data-kod');var v=el.getAttribute('data-varde')||'';
tip.textContent=n+(v?': '+v:'');tip.style.display='block';
var r=el.getBoundingClientRect();var x=(e&&e.clientX)||r.left+r.width/2, y=(e&&e.clientY)||r.top;
tip.style.left=(x+14)+'px';tip.style.top=(y+14)+'px';}}
document.querySelectorAll('.karta [data-kod]').forEach(function(el){{
el.addEventListener('mousemove',function(e){{show(e,el)}});el.addEventListener('focus',function(){{show(null,el)}});
el.addEventListener('mouseleave',function(){{tip.style.display='none'}});el.addEventListener('blur',function(){{tip.style.display='none'}});}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')tip.style.display='none'}});
}})();
</script></body></html>"""


def save(sc: Scene, out: Path, title: str, desc: str, meta: dict, table_head=None, table_rows=None, notes=None,
         dpi: int = 200):
    """Skriver scenen till .svg, .html, .png eller .pdf efter filändelsen."""
    suf = out.suffix.lower()
    if suf == ".svg":
        out.write_text(to_svg(sc, title, desc, meta), encoding="utf-8")
    elif suf in (".html", ".htm"):
        svg = to_svg(sc, title, desc, meta, interactive=True)
        out.write_text(to_html(svg, title, desc, table_head or [], table_rows or [], notes or [], sc.t), encoding="utf-8")
    elif suf in (".png", ".pdf"):
        to_matplotlib(sc, out, dpi)
    else:
        raise SystemExit(f"Okänt utformat '{suf}'. Använd .svg, .html, .png eller .pdf.")


# ================================================================ kartelement


def nice_km(target_m: float) -> float:
    nice = [0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500]
    return max([n for n in nice if n * 1000 <= target_m] or [0.1])


def scale_bar(sc: Scene, proj: Proj, x, y, max_w=110, color=None):
    """Skalstock med fyra fält. (x, y) = vänster överkant."""
    t = sc.t
    color = color or t["text"]
    km = nice_km(max_w / proj.s)
    w = km * 1000 * proj.s
    for i in range(4):
        sc.rect(x + i * w / 4, y, w / 4, 3.2, fill=color if i % 2 == 0 else "#FFFFFF", stroke=color, sw=0.5)
    lab = lambda v: (f"{v:g}".replace(".", ",")) if v != int(v) else f"{int(v)}"  # noqa: E731
    sc.text(x, y + 13, "0", 7.5, t["muted"], anchor="middle", halo=True)
    sc.text(x + w / 2, y + 13, lab(km / 2), 7.5, t["muted"], anchor="middle", halo=True)
    sc.text(x + w, y + 13, f"{lab(km)} km", 7.5, t["muted"], anchor="start", halo=True)
    return w


def north_arrow(sc: Scene, x, y, size=16, color=None):
    """Norrpil centrerad i x med spetsen i y. Gäller kartor i SWEREF 99 TM (norr uppåt nära 15° Ö)."""
    color = color or sc.t["text"]
    h = size
    sc.path([[(x, y), (x + h * 0.32, y + h), (x, y + h * 0.74)]], fill=color)
    sc.path([[(x, y), (x - h * 0.32, y + h), (x, y + h * 0.74)]], fill="#FFFFFF", stroke=color, sw=0.6)
    sc.text(x, y + h + 10, "N", 8, color, "bold", anchor="middle")


def header(sc: Scene, title, subtitle, x, y, width, kicker=None):
    t = sc.t
    if kicker:
        sc.text(x, y, kicker.upper(), 9, t["accent"], "bold", spacing=0.8)
        y += 22
    else:
        y += 14
    y = sc.para(x, y + 8, title, 23, width, t["text"], "bold", lh=1.16)
    if subtitle:
        y = sc.para(x, y + 2, subtitle, 12, width, t["muted"], lh=1.35)
    return y


def legend(sc: Scene, x, y, width, title, rows, sub=None, count_label="antal områden"):
    """Vertikal teckenförklaring. rows: lista med dict(label, fill, hatch, count, kind=rect|circle|line, stroke)."""
    t = sc.t
    y = sc.para(x, y, title, 11, width, t["text"], "bold", lh=1.25)
    if sub:
        y = sc.para(x, y - 1, sub, 8.5, width, t["muted"], lh=1.3)
    y += 2
    sw_w, sw_h, step = 24, 13, 19
    has_counts = any(r.get("count") is not None for r in rows)
    for r in rows:
        if r.get("gap"):
            y += 6
        kind = r.get("kind", "rect")
        if kind == "rect":
            sc.rect(x, y, sw_w, sw_h, fill=r.get("fill"), stroke=r.get("stroke", "#8A949E"), sw=0.5,
                    hatch=r.get("hatch", False))
        elif kind == "circle":
            sc.circle(x + sw_w / 2, y + sw_h / 2, r.get("r", 5), fill=r.get("fill"), stroke=r.get("stroke", "#FFFFFF"),
                      sw=r.get("sw", 1.2))
        elif kind == "line":
            sc.line([(x, y + sw_h / 2), (x + sw_w, y + sw_h / 2)], stroke=r.get("stroke", t["text"]),
                    sw=r.get("sw", 1.2), dash=r.get("dash"), cap="butt")
        sc.text(x + sw_w + 8, y + sw_h - 2.8, r["label"], 9.5)
        if r.get("count") is not None:
            sc.text(x + width, y + sw_h - 2.8, ad.fmt_number(r["count"]), 9, t["muted"], anchor="end")
        y += step
    if has_counts and count_label:
        sc.text(x + width, y + 4, count_label, 7.5, t["muted"], anchor="end", italic=True)
        y += 12
    return y


def footer(sc: Scene, lines, x, y_bottom, width, size=8):
    t = sc.t
    wrapped = []
    for ln in lines:
        wrapped += ad.wrap(ln, width, size, t["font_body"])
    lh = size * 1.4
    y = y_bottom - lh * (len(wrapped) - 1)
    for i, ln in enumerate(wrapped):
        sc.text(x, y + i * lh, ln, size, t["muted"])
    return y - size * 1.3

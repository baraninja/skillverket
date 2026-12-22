#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Extraherar och förenklar DeSO- eller RegSO-områden för en eller flera kommuner (eller ett län)
ur SCB:s öppna GeoPackage till ett litet områdesextrakt (JSON i GeoJSON-struktur, SWEREF 99 TM).

SCB publicerar DeSO 2025 och RegSO 2025 som GeoPackage (CC0, ca 42 respektive 34 MB). Filerna
laddas ned av användaren – skriptet gör inga nätverksanrop:

  DeSO:  https://geodata.scb.se/geoserver/stat/wfs?service=WFS&REQUEST=GetFeature&version=1.1.0&TYPENAMES=stat:DeSO_2025&outputFormat=geopackage
  RegSO: samma adress med TYPENAMES=stat:RegSO_2025

    python deso_extrakt.py DeSO_2025.gpkg --kommun 0380 --out uppsala-deso.json
    python deso_extrakt.py DeSO_2025.gpkg --kommun 0380 --regso RegSO_2025.gpkg --out uppsala-deso.json
    python deso_extrakt.py RegSO_2025.gpkg --kommun 0380 --out uppsala-regso.json
    python deso_extrakt.py DeSO_2025.gpkg --lan 03 --tolerans 40 --out uppsala-lan.json
    python deso_extrakt.py egen.geojson --kommun 0380 --out extrakt.json   # GeoJSON (t.ex. exporterad ur QGIS)

Förenklingen är topologibevarande: gränser som delas av två områden förenklas en gång och används
av båda, så att det inte uppstår glipor eller överlapp mellan grannar. Toleransen anges i meter
(standard 12 m för en kommun, 40 m för ett län). Koordinaterna avrundas till hela meter.

Läser GeoPackage med sqlite3 och tolkar GeoPackage-binär/WKB själv – endast standardbiblioteket.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import sqlite3
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deso_koder  # noqa: E402

# ---------------------------------------------------------------- GeoPackage / WKB

_ENV_BYTES = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}


def gpkg_to_wkb(blob: bytes) -> bytes:
    """Tar bort GeoPackage-huvudet ('GP', version, flaggor, srs_id, envelope) och returnerar WKB."""
    if blob[:2] != b"GP":
        return bytes(blob)  # redan WKB
    flags = blob[3]
    env = (flags >> 1) & 0x07
    if env not in _ENV_BYTES:
        raise ValueError(f"Ogiltig envelope-kod {env} i GeoPackage-geometri.")
    if flags & 0x10:
        return b""  # tom geometri
    return bytes(blob[8 + _ENV_BYTES[env]:])


def parse_wkb(wkb: bytes):
    """Tolkar WKB (Polygon/MultiPolygon, även Z/M/ZM i ISO- eller EWKB-form).
    Returnerar lista med polygoner, varje polygon = lista med ringar [(x, y), ...] (utan upprepad slutpunkt)."""
    pos = 0

    def read_geom():
        nonlocal pos
        bo = wkb[pos]
        pos += 1
        e = "<" if bo == 1 else ">"
        (gtype,) = struct.unpack_from(e + "I", wkb, pos)
        pos += 4
        dims = 2
        if gtype & 0x80000000:  # EWKB Z
            dims += 1
        if gtype & 0x40000000:  # EWKB M
            dims += 1
        if gtype & 0x20000000:  # EWKB SRID
            pos += 4
        gtype &= 0x0FFFFFFF
        if gtype >= 1000:
            dims = {1: 3, 2: 3, 3: 4}[gtype // 1000]
            gtype %= 1000
        if gtype == 3:
            return [read_polygon(e, dims)]
        if gtype == 6:
            (n,) = struct.unpack_from(e + "I", wkb, pos)
            pos += 4
            polys = []
            for _ in range(n):
                polys += read_geom()
            return polys
        raise ValueError(f"Geometritypen {gtype} stöds inte (bara Polygon och MultiPolygon).")

    def read_polygon(e, dims):
        nonlocal pos
        (nr,) = struct.unpack_from(e + "I", wkb, pos)
        pos += 4
        rings = []
        fmt = e + "d" * dims
        size = 8 * dims
        for _ in range(nr):
            (npt,) = struct.unpack_from(e + "I", wkb, pos)
            pos += 4
            pts = [struct.unpack_from(fmt, wkb, pos + i * size)[:2] for i in range(npt)]
            pos += npt * size
            if len(pts) > 1 and pts[0] == pts[-1]:
                pts = pts[:-1]
            if len(pts) >= 3:
                rings.append(pts)
        return rings

    if not wkb:
        return []
    return read_geom()


def read_gpkg(path: Path, kommuner=None, lan=None):
    """Läser områden ur SCB:s GeoPackage (skrivskyddat). Returnerar (poster, metadata)."""
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        tables = con.execute("select table_name, srs_id from gpkg_contents where data_type='features'").fetchall()
        if not tables:
            raise SystemExit("Filen innehåller inget geometrilager (gpkg_contents).")
        tname, srs = tables[0]
        gcol = con.execute("select column_name from gpkg_geometry_columns where table_name=?", (tname,)).fetchone()[0]
        cols = [r[1] for r in con.execute(f'pragma table_info("{tname}")')]
        if srs != 3006:
            raise SystemExit(f"Lagret har srs_id {srs}; SCB:s DeSO/RegSO ska vara SWEREF 99 TM (3006).")
        where, args = [], []
        if kommuner:
            where.append("kommunkod in (" + ",".join("?" * len(kommuner)) + ")")
            args += list(kommuner)
        if lan:
            where.append("lanskod in (" + ",".join("?" * len(lan)) + ")")
            args += list(lan)
        attrs = [c for c in cols if c != gcol]
        sql = f'select {",".join(chr(34) + c + chr(34) for c in attrs)}, "{gcol}" from "{tname}"'
        if where:
            sql += " where " + " or ".join(where)
        rows = []
        for r in con.execute(sql, args):
            props = dict(zip(attrs, r[:-1]))
            rows.append({"props": props, "polys": parse_wkb(gpkg_to_wkb(r[-1]))})
        meta = {"lager": tname}
        for c in ("version", "referensdatum", "ansvarig_organisation"):
            if c in cols:
                v = con.execute(f'select distinct "{c}" from "{tname}" limit 3').fetchall()
                meta[c] = ", ".join(str(x[0]) for x in v)
        return rows, meta
    finally:
        con.close()


def read_geojson(path: Path, kommuner=None, lan=None):
    from skillverket_lokalkarta import wgs84_to_sweref  # noqa: PLC0415
    gj = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for f in gj["features"]:
        p = f.get("properties") or {}
        kn = str(p.get("kommunkod") or p.get("kommun") or "")
        code = str(p.get("desokod") or p.get("regsokod") or p.get("kod") or "")
        if not kn and code:
            kn = deso_koder.kommun_of(code) or ""
        if kommuner and kn not in kommuner and not (lan and kn[:2] in lan):
            continue
        if lan and not kommuner and kn[:2] not in lan:
            continue
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        out = []
        for poly in polys:
            rings = []
            for ring in poly:
                pts = [tuple(c[:2]) for c in ring]
                if abs(pts[0][0]) <= 180 and abs(pts[0][1]) <= 90:
                    pts = [wgs84_to_sweref(y, x) for x, y in pts]
                if pts[0] == pts[-1]:
                    pts = pts[:-1]
                if len(pts) >= 3:
                    rings.append(pts)
            out.append(rings)
        rows.append({"props": p, "polys": out})
    return rows, {"lager": path.name}


# ---------------------------------------------------------------- topologibevarande förenkling

def _q(p, grid=0.01):
    return (round(p[0] / grid) * grid, round(p[1] / grid) * grid)


def dp(points, tol):
    """Douglas–Peucker på en öppen linje; ändpunkterna behålls."""
    if len(points) < 3:
        return list(points)
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    tol2 = tol * tol
    while stack:
        i, j = stack.pop()
        ax, ay = points[i]
        bx, by = points[j]
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy
        best, bi = -1.0, -1
        for k in range(i + 1, j):
            px, py = points[k]
            if L == 0:
                d = (px - ax) ** 2 + (py - ay) ** 2
            else:
                t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L))
                d = (ax + t * dx - px) ** 2 + (ay + t * dy - py) ** 2
            if d > best:
                best, bi = d, k
        if best > tol2:
            keep[bi] = True
            stack += [(i, bi), (bi, j)]
    return [p for p, k in zip(points, keep) if k]


def simplify_topology(rows, tol: float, round_to: float = 1.0):
    """Förenklar alla ringar så att delade gränser förenklas identiskt.

    1. Kvantisera koordinater (1 cm) och räkna grannar per hörnpunkt.
    2. Knutpunkter = hörn med annat antal grannar än 2 (där tre eller fler gränser möts eller där en
       gräns tar slut). Ringar utan knutpunkt får sitt minsta hörn som ankare (samma för ö och hål).
    3. Dela varje ring i kedjor mellan knutpunkter, förenkla varje unik kedja en gång (Douglas–Peucker)
       och sätt ihop ringarna igen. Ringar som kollapsar till färre än tre punkter tas bort."""
    rings_all = []
    for r in rows:
        r["qpolys"] = [[[_q(p) for p in ring] for ring in poly] for poly in r["polys"]]
        for poly in r["qpolys"]:
            rings_all += poly
    nb: dict = {}
    for ring in rings_all:
        n = len(ring)
        for i in range(n):
            a, b = ring[i], ring[(i + 1) % n]
            if a == b:
                continue
            nb.setdefault(a, set()).add(b)
            nb.setdefault(b, set()).add(a)
    junction = {p for p, s in nb.items() if len(s) != 2}
    cache: dict = {}
    chain_tol: dict = {}  # kedjor som fått lägre tolerans efter en självkorsning

    def simp_chain(chain, used=None):
        fwd = tuple(chain)
        rev = fwd[::-1]
        key = min(fwd, rev)
        if used is not None:
            used.add(key)
        t = chain_tol.get(key, tol)
        if (key, t) not in cache:
            pts = list(key)
            if t <= 0:
                s = pts
            elif pts[0] == pts[-1] and len(pts) > 3:  # sluten kedja: dela vid punkten längst bort
                far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
                s = dp(pts[:far + 1], t)[:-1] + dp(pts[far:], t)
            else:
                s = dp(pts, t)
            cache[(key, t)] = s
        s = cache[(key, t)]
        return s if key == fwd else s[::-1]

    def simp_ring(ring, used=None):
        # Ta bort på varandra följande dubbletter.
        ring = [p for i, p in enumerate(ring) if p != ring[i - 1]] if len(ring) > 1 else ring
        n = len(ring)
        if n < 3:
            return None
        idx = [i for i, p in enumerate(ring) if p in junction]
        if not idx:
            idx = [min(range(n), key=lambda i: ring[i])]
        out = []
        for a, b in zip(idx, idx[1:] + [idx[0] + n]):
            chain = [ring[k % n] for k in range(a, b + 1)]
            s = simp_chain(chain, used)
            out += s[:-1]
        if len(idx) == 1 and len(out) < 3:
            return None
        if round_to:
            out = [(round(round(x / round_to) * round_to, 2), round(round(y / round_to) * round_to, 2)) for x, y in out]
            out = [p for i, p in enumerate(out) if p != out[i - 1]]
        if len(out) < 3:
            return None
        return out

    def build(r):
        used: set = set()
        polys = []
        for poly in r["qpolys"]:
            rings = [s for s in (simp_ring(ring, used) for ring in poly) if s]
            if rings and len(rings[0]) >= 3:
                polys.append(rings)
        return polys, used

    n_in = sum(len(x) for r in rows for poly in r["qpolys"] for x in poly)
    pending = list(range(len(rows)))
    for _round in range(10):
        again = []
        for i in pending:
            polys, used = build(rows[i])
            rows[i]["polys_s"] = polys
            if self_intersects([ring for p in polys for ring in p]):
                for k in used:  # halvera toleransen för områdets kedjor (och därmed grannarnas)
                    t = chain_tol.get(k, tol)
                    chain_tol[k] = 0 if t < 1 else t / 2
                again.append(i)
        if not again:
            break
        # Grannar som delar de ändrade kedjorna måste byggas om.
        pending = list(range(len(rows)))
    for r in rows:
        r["polys_s"], _ = build(r)
        del r["qpolys"]
    n_out = sum(len(x) for r in rows for p in r["polys_s"] for x in p)
    return n_in, n_out


def _ccw(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _seg_cross(p1, p2, p3, p4):
    d1, d2 = _ccw(p3, p4, p1), _ccw(p3, p4, p2)
    d3, d4 = _ccw(p1, p2, p3), _ccw(p1, p2, p4)
    if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)) and d1 and d2 and d3 and d4:
        return True
    # Kolinjära överlapp räknas också som fel.
    if d1 == 0 and d2 == 0 and d3 == 0 and d4 == 0:
        ax = sorted([p1, p2])
        bx = sorted([p3, p4])
        return ax[0] < bx[1] and bx[0] < ax[1] and len({p1, p2, p3, p4}) > 2
    return False


def self_intersects(rings) -> bool:
    """Sant om några segment i ringarna korsar varandra (utom grannsegment som delar hörn)."""
    segs = []
    for ring in rings:
        n = len(ring)
        for i in range(n):
            segs.append((ring[i], ring[(i + 1) % n]))
    if len(segs) < 4:
        return False
    xs = [p[0] for s in segs for p in s]
    ys = [p[1] for s in segs for p in s]
    cell = max((max(xs) - min(xs)), (max(ys) - min(ys))) / max(8, int(math.sqrt(len(segs)))) or 1.0
    grid: dict = {}
    for idx, (a, b) in enumerate(segs):
        for gx in range(int(min(a[0], b[0]) // cell), int(max(a[0], b[0]) // cell) + 1):
            for gy in range(int(min(a[1], b[1]) // cell), int(max(a[1], b[1]) // cell) + 1):
                grid.setdefault((gx, gy), []).append(idx)
    seen = set()
    for ids in grid.values():
        for ii in range(len(ids)):
            for jj in range(ii + 1, len(ids)):
                i, j = ids[ii], ids[jj]
                if (i, j) in seen:
                    continue
                seen.add((i, j))
                a, b = segs[i]
                c, d = segs[j]
                if len({a, b} & {c, d}):
                    continue
                if _seg_cross(a, b, c, d):
                    return True
    return False


def _ring_area(r):
    s = 0.0
    for i in range(len(r)):
        x0, y0 = r[i]
        x1, y1 = r[(i + 1) % len(r)]
        s += x0 * y1 - x1 * y0
    return s / 2


def split_pinches(ring):
    """Delar en ring som går genom samma hörn flera gånger ('inverterat hål') i enkla slingor."""
    loops, stack, pos = [], [], {}
    for p in ring:
        if p in pos:
            i = pos[p]
            loop = stack[i:]
            for q in loop:
                pos.pop(q, None)
            stack = stack[:i]
            if len(loop) >= 3:
                loops.append(loop)
        pos[p] = len(stack)
        stack.append(p)
    if len(stack) >= 3:
        loops.append(stack)
    return loops


def _pip(x, y, r):
    c = False
    j = len(r) - 1
    for i in range(len(r)):
        if (r[i][1] > y) != (r[j][1] > y) and x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]:
            c = not c
        j = i
    return c


def clean_polys(polys):
    """Delar självberörande ringar och fördelar slingorna som ytterringar och hål."""
    out = []
    for poly in polys:
        shell_loops = split_pinches(poly[0])
        holes = [lp for ring in poly[1:] for lp in split_pinches(ring)]
        shell_loops.sort(key=lambda r: -abs(_ring_area(r)))
        shell = shell_loops[0]
        extra_polys = []
        for lp in shell_loops[1:]:
            mx = sum(p[0] for p in lp[:3]) / 3
            my = sum(p[1] for p in lp[:3]) / 3
            if _pip(mx, my, shell) or any(_pip(p[0], p[1], shell) for p in lp if p not in set(shell)):
                holes.append(lp)
            else:
                extra_polys.append([lp])
        out.append([shell] + holes)
        out += extra_polys
    return out


def _num(v):
    return int(v) if float(v).is_integer() else round(v, 2)


def to_feature(r, niva: str, names: dict):
    p = r["props"]
    kod = str(p.get("desokod") or p.get("regsokod") or p.get("kod") or "")
    info = deso_koder.parse(kod)
    props = {"kod": kod, "niva": niva, "kommun": str(p.get("kommunkod") or info["kommun"] or ""),
             "lan": str(p.get("lanskod") or info["lan"] or "")}
    if niva == "deso":
        props["typ"] = info["typ"]
        if p.get("regsokod"):
            props["regso"] = str(p["regsokod"])
            if names.get(props["regso"]):
                props["regsonamn"] = names[props["regso"]]
    if p.get("regsonamn"):
        props["namn"] = p["regsonamn"]
    coords = []
    area = 0.0
    for poly in clean_polys(r["polys_s"]):
        rings = []
        for i, ring in enumerate(poly):
            a = _ring_area(ring)
            # GeoJSON (RFC 7946): ytterring moturs, hål medurs.
            if (i == 0 and a < 0) or (i > 0 and a > 0):
                ring = ring[::-1]
            area += abs(a) if i == 0 else -abs(a)
            rings.append([[_num(x), _num(y)] for x, y in ring] + [[_num(ring[0][0]), _num(ring[0][1])]])
        coords.append(rings)
    props["yta_km2"] = round(area / 1e6, 3)
    return {"type": "Feature", "properties": props, "geometry": {"type": "MultiPolygon", "coordinates": coords}}


def check_validity(features):
    """Valfri kontroll med shapely om det finns installerat. Returnerar lista med ogiltiga koder eller None."""
    try:
        from shapely.geometry import shape  # noqa: PLC0415
    except ImportError:
        return None
    return [f["properties"]["kod"] for f in features if not shape(f["geometry"]).is_valid]


def main(argv=None):
    a = argparse.ArgumentParser(description="Extrahera och förenkla DeSO/RegSO för en kommun eller ett län ur SCB:s GeoPackage.")
    a.add_argument("indata", help="DeSO_2025.gpkg, RegSO_2025.gpkg eller GeoJSON")
    a.add_argument("--kommun", action="append", default=[], help="Kommunkod (fyra siffror). Kan upprepas eller kommaseparera.")
    a.add_argument("--lan", action="append", default=[], help="Länskod (två siffror). Kan upprepas.")
    a.add_argument("--regso", help="RegSO_2025.gpkg för att lägga till RegSO-namn på DeSO-områdena")
    a.add_argument("--tolerans", type=float, help="Förenklingstolerans i meter (standard 12 för kommun, 40 för län, 0 = ingen)")
    a.add_argument("--kalla", default="SCB, DeSO/RegSO 2025, öppna geodata (CC0)", help="Källtext i extraktet")
    a.add_argument("--out", required=True, help="Utfil (.json)")
    x = a.parse_args(argv)
    kommuner = [k.strip().zfill(4) for v in x.kommun for k in v.split(",") if k.strip()]
    lan = [k.strip().zfill(2) for v in x.lan for k in v.split(",") if k.strip()]
    if not kommuner and not lan:
        raise SystemExit("Ange --kommun eller --lan. Hela landet blir för stort för ett extrakt (använd QGIS).")
    src = Path(x.indata)
    if not src.exists():
        raise SystemExit(f"Hittar inte {src}. Ladda ned GeoPackagen från SCB (se --help).")
    rows, meta = (read_gpkg(src, kommuner, lan) if src.suffix.lower() == ".gpkg" else read_geojson(src, kommuner, lan))
    if not rows:
        raise SystemExit("Inga områden matchade urvalet. Kontrollera kommun- och länskoderna.")
    first = rows[0]["props"]
    niva = "deso" if first.get("desokod") else ("regso" if first.get("regsokod") else
                                                 (deso_koder.parse(first.get("kod", ""))["niva"]))
    names = {}
    if x.regso:
        rrows, _ = read_gpkg(Path(x.regso), kommuner, lan)
        names = {str(r["props"].get("regsokod")): r["props"].get("regsonamn") for r in rrows}
    tol = x.tolerans if x.tolerans is not None else (40.0 if lan and not kommuner else 12.0)
    rows.sort(key=lambda r: str(r["props"].get("desokod") or r["props"].get("regsokod") or r["props"].get("kod")))
    for round_to in (1.0, 0.1):
        # Avrundning till hela meter kan i undantagsfall få smala uddar att korsa sig själva;
        # då görs extraktet om med decimeterprecision (gemensamt för alla områden så att grannar delar hörn).
        n_in, n_out = simplify_topology(rows, max(tol, 0.0), round_to)
        crossing = [r for r in rows if self_intersects([ring for p in r["polys_s"] for ring in p])]
        if not crossing:
            break
        if round_to == 1.0:
            print(f"Avrundning till 1 m gav {len(crossing)} självkorsande områden – gör om med 0,1 m.")
    feats = [to_feature(r, niva, names) for r in rows if r["polys_s"]]
    dropped = len(rows) - len(feats)
    bad = check_validity(feats)
    out = {
        "type": "FeatureCollection",
        "name": f"{niva.upper()} – urval",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::3006"}},
        "skillverket": {
            "format": "skillverket-omradesextrakt-1",
            "niva": niva,
            "indelning": {"deso": "DeSO", "regso": "RegSO"}.get(niva, niva) + " " + str(meta.get("version", "")).split("_")[0],
            "version": meta.get("version"),
            "referensdatum": meta.get("referensdatum"),
            "kalla": x.kalla,
            "licens": "CC0-1.0 (SCB:s öppna data); källangivelse 'Källa: SCB'",
            "urval": {"kommuner": kommuner, "lan": lan},
            "antal": len(feats),
            "forenkling_m": tol,
            "avrundning_m": round_to,
            "hornpunkter": {"fore": n_in, "efter": n_out},
            "skapad": dt.date.today().isoformat(),
            "kallfil": src.name,
            "not": "Förenklade gränser för tematiska kartor, inte för mätning. DeSO 2025 omfattar även vatten ut till territorialgränsen.",
        },
        "features": feats,
    }
    Path(x.out).write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    size = Path(x.out).stat().st_size
    print(f"Extraherade {len(feats)} {niva.upper()}-områden ({', '.join(kommuner + lan)}) ur {src.name}.")
    print(f"Förenkling {tol:g} m: {n_in} → {n_out} hörnpunkter ({100 * n_out / max(n_in, 1):.1f} %). Fil: {x.out} ({size / 1024:.0f} kB).")
    if dropped:
        print(f"VARNING: {dropped} områden försvann vid förenklingen – minska --tolerans.")
    if bad is None:
        print("Geometrikontroll: shapely saknas – giltigheten kontrollerades inte.")
    elif bad:
        print(f"VARNING: {len(bad)} geometrier är ogiltiga efter förenklingen ({', '.join(bad[:6])}) – minska --tolerans.")
    else:
        print("Geometrikontroll (shapely): alla geometrier giltiga.")
    if meta.get("version"):
        print(f"Version {meta['version']}, referensdatum {meta.get('referensdatum')}. Källa: SCB (CC0).")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Kärnberäkningar för tillgänglighetsanalys: avstånd och restid till närmaste servicepunkt,
nätverksavstånd i ett vägnät som användaren tillhandahåller och befolkningsviktad täckning.

Metoder
  euklidisk  – fågelvägen (rak linje) till närmaste punkt, valfritt multiplicerad med en omvägsfaktor
               som användaren anger och motiverar. Snabb, men underskattar verkliga avstånd.
  natverk    – kortaste väg (Dijkstra från alla servicepunkter samtidigt) i ett linjenät (GeoJSON
               LineString/MultiLineString). Avstånd i meter eller restid i minuter med hastighet per
               länk (egenskap) eller en standardhastighet. Anslutning från befolkningspunkt och
               servicepunkt till närmaste nod räknas fågelvägen med anslutningshastigheten.

Befolkningsenheter
  rutor      – punkter med befolkning (t.ex. SCB:s befolkning per km-ruta, mittpunkt + antal)
  omraden    – områden (t.ex. DeSO) med befolkning; 'yta' fördelar befolkningen jämnt på ett
               punktnät inuti området, 'punkt' lägger hela befolkningen i en inre punkt

Endast Pythons standardbibliotek. Inga nätverksanrop. Kan användas som modul eller fristående:

    python avstand.py --service punkter.csv --befolkning rutor.csv --band 1000,2000,5000
    python avstand.py --service hallplatser/stops.txt --befolkning rutor.csv --natverk vagar.geojson \
        --hastighet 5 --band-min 5,10,20
"""
from __future__ import annotations

import argparse
import csv
import heapq
import io
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for _p in [HERE, *HERE.parents]:
    if (_p / "shared" / "scripts" / "skillverket_lokalkarta.py").exists():
        sys.path.insert(0, str(_p / "shared" / "scripts"))
        break
import skillverket_lokalkarta as L  # noqa: E402

# ---------------------------------------------------------------- punkter


def _f(v):
    return float(str(v).replace(",", ".").replace(" ", "").replace(" ", ""))


def read_points(path: Path) -> list[dict]:
    """Läser punkter ur CSV/TXT (kolumner e,n / x,y / lat,lon / stop_lat,stop_lon – GTFS stops.txt)
    eller GeoJSON (Point). Returnerar [{'x', 'y', 'namn', 'varde'}] i SWEREF 99 TM."""
    suf = path.suffix.lower()
    out = []
    if suf in (".json", ".geojson"):
        gj = json.loads(path.read_text(encoding="utf-8"))
        for i, f in enumerate(gj.get("features", [])):
            g = f.get("geometry") or {}
            if g.get("type") != "Point":
                continue
            x, y = L.to_sweref(g["coordinates"])
            p = f.get("properties") or {}
            out.append({"x": x, "y": y, "namn": str(p.get("namn") or p.get("name") or f"Punkt {i + 1}"),
                        "varde": p.get("befolkning") or p.get("varde")})
        return out
    text = path.read_text(encoding="utf-8-sig")
    dialect = csv.Sniffer().sniff(text[:4000], delimiters=",;\t")
    rows = list(csv.DictReader(io.StringIO(text), dialect=dialect))
    if not rows:
        return out
    cols = {c.lower().strip(): c for c in rows[0].keys()}

    def pick(*names):
        return next((cols[n] for n in names if n in cols), None)

    ce, cn = pick("e", "east", "x", "easting", "sweref_e"), pick("n", "north", "y", "northing", "sweref_n")
    clat, clon = pick("lat", "latitud", "stop_lat", "latitude"), pick("lon", "lng", "longitud", "stop_lon", "longitude")
    cname = pick("namn", "name", "stop_name", "id")
    cval = pick("befolkning", "beftotalt", "varde", "antal", "pop")
    for i, r in enumerate(rows):
        try:
            if ce and cn:
                x, y = _f(r[ce]), _f(r[cn])
            elif clat and clon:
                x, y = L.wgs84_to_sweref(_f(r[clat]), _f(r[clon]))
            else:
                raise SystemExit(f"{path.name}: hittar inga koordinatkolumner (e/n, x/y eller lat/lon).")
        except ValueError:
            continue
        out.append({"x": x, "y": y, "namn": (r.get(cname) if cname else None) or f"Punkt {i + 1}",
                    "varde": _f(r[cval]) if cval and str(r.get(cval, "")).strip() not in ("", "..") else None})
    return out


def spec_points(lst) -> list[dict]:
    out = []
    for i, p in enumerate(lst or []):
        if isinstance(p, dict):
            loc = p.get("lage") or p.get("koordinat") or p
            x, y = L.to_sweref(loc)
            out.append({"x": x, "y": y, "namn": p.get("namn") or f"Punkt {i + 1}", "varde": p.get("befolkning")})
        else:
            x, y = L.to_sweref(p[:2])
            out.append({"x": x, "y": y, "namn": f"Punkt {i + 1}", "varde": p[2] if len(p) > 2 else None})
    return out


# ---------------------------------------------------------------- fågelvägen


class PointIndex:
    """Enkelt rutnätsindex för närmaste-punkt-sökning."""

    def __init__(self, pts, cell=2000.0):
        self.pts = pts
        self.cell = cell
        self.grid: dict = {}
        for i, p in enumerate(pts):
            self.grid.setdefault((int(p[0] // cell), int(p[1] // cell)), []).append(i)

    def nearest(self, x, y):
        if not self.pts:
            return float("inf"), None
        cx, cy = int(x // self.cell), int(y // self.cell)
        best, bi = float("inf"), None
        r = 0
        while True:
            for gx in range(cx - r, cx + r + 1):
                for gy in range(cy - r, cy + r + 1):
                    if max(abs(gx - cx), abs(gy - cy)) != r:
                        continue
                    for i in self.grid.get((gx, gy), ()):
                        px, py = self.pts[i][0], self.pts[i][1]
                        d = (px - x) ** 2 + (py - y) ** 2
                        if d < best:
                            best, bi = d, i
            # Alla celler inom radien r*cell är genomsökta; avbryt när bästa avståndet är säkert.
            if bi is not None and math.sqrt(best) <= r * self.cell:
                return math.sqrt(best), bi
            r += 1
            if r > 10000:
                return math.sqrt(best), bi


def euclidean(samples, services, factor: float = 1.0):
    """Avstånd i meter (fågelvägen × omvägsfaktor) från varje provpunkt till närmaste servicepunkt."""
    idx = PointIndex([(s["x"], s["y"]) for s in services])
    out = []
    for s in samples:
        d, i = idx.nearest(s[0], s[1])
        out.append((d * factor, i))
    return out


# ---------------------------------------------------------------- nätverk


class Network:
    """Oriktat linjenät. Noder = linjernas hörn (avrundade till 1 m), kanter = segment."""

    def __init__(self):
        self.nodes: dict = {}
        self.xy: list = []
        self.adj: list = []

    def node(self, x, y):
        k = (round(x), round(y))
        if k not in self.nodes:
            self.nodes[k] = len(self.xy)
            self.xy.append((float(k[0]), float(k[1])))
            self.adj.append([])
        return self.nodes[k]

    def add_line(self, pts, speed_kmh=None, densify=50.0):
        """Lägger till en linje. Långa segment delas så att anslutningen till närmaste nod blir rimlig."""
        prev = None
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L_ = math.hypot(x1 - x0, y1 - y0)
            n = max(1, int(L_ // densify)) if densify else 1
            for k in range(n + 1):
                x, y = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n
                cur = self.node(x, y)
                if prev is not None and cur != prev:
                    a, b = self.xy[prev], self.xy[cur]
                    length = math.hypot(b[0] - a[0], b[1] - a[1])
                    tmin = length / (speed_kmh * 1000 / 60) if speed_kmh else None
                    self.adj[prev].append((cur, length, tmin))
                    self.adj[cur].append((prev, length, tmin))
                prev = cur

    @classmethod
    def from_geojson(cls, path: Path, speed_prop: str | None = None, default_speed: float | None = None,
                     densify: float = 50.0):
        gj = json.loads(Path(path).read_text(encoding="utf-8"))
        net = cls()
        n_lines, no_speed = 0, 0
        for f in gj.get("features", []):
            g = f.get("geometry") or {}
            parts = [g.get("coordinates")] if g.get("type") == "LineString" else (
                g.get("coordinates") if g.get("type") == "MultiLineString" else [])
            props = f.get("properties") or {}
            sp = None
            if speed_prop and props.get(speed_prop) not in (None, ""):
                try:
                    sp = float(props[speed_prop])
                except (TypeError, ValueError):
                    sp = None
            if sp is None:
                sp = default_speed
                no_speed += 1
            for part in parts:
                pts = [L.to_sweref(c[:2]) for c in part]
                if len(pts) >= 2:
                    net.add_line(pts, sp, densify)
                    n_lines += 1
        net.n_lines = n_lines
        net.no_speed = no_speed
        return net

    def components(self):
        comp = [-1] * len(self.xy)
        c = 0
        for s in range(len(self.xy)):
            if comp[s] != -1:
                continue
            stack = [s]
            comp[s] = c
            while stack:
                u = stack.pop()
                for v, _, _ in self.adj[u]:
                    if comp[v] == -1:
                        comp[v] = c
                        stack.append(v)
            c += 1
        return comp, c

    def dijkstra(self, sources: dict, use_time: bool):
        """sources: {nod: startkostnad}. Returnerar lista med kostnad per nod (inf om ej nåbar)."""
        dist = [float("inf")] * len(self.xy)
        h = []
        for n, c in sources.items():
            if c < dist[n]:
                dist[n] = c
                heapq.heappush(h, (c, n))
        while h:
            d, u = heapq.heappop(h)
            if d > dist[u]:
                continue
            for v, length, tmin in self.adj[u]:
                w = tmin if use_time else length
                if w is None:
                    raise SystemExit("Restid kräver hastighet för alla länkar: ange 'hastighet' eller 'hastighet_egenskap'.")
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(h, (nd, v))
        return dist


def network_costs(net: Network, samples, services, use_time: bool, access_kmh: float | None, max_access: float):
    """Kostnad (meter eller minuter) från varje provpunkt till närmaste servicepunkt via nätet.

    Anslutningar (punkt → närmaste nod) räknas fågelvägen; i restidsläget med access_kmh.
    Punkter längre än max_access meter från nätet får kostnaden inf och redovisas separat."""
    idx = PointIndex(net.xy, cell=500.0)

    def access(d):
        if use_time:
            return d / (access_kmh * 1000 / 60)
        return d

    src = {}
    far_services = 0
    for s in services:
        d, n = idx.nearest(s["x"], s["y"])
        if n is None or d > max_access:
            far_services += 1
            continue
        c = access(d)
        if c < src.get(n, float("inf")):
            src[n] = c
    dist = net.dijkstra(src, use_time)
    out = []
    for p in samples:
        d, n = idx.nearest(p[0], p[1])
        if n is None or d > max_access:
            out.append((float("inf"), None))
        else:
            out.append((access(d) + dist[n], n))
    return out, far_services


# ---------------------------------------------------------------- befolkning


def samples_from_points(points):
    """Befolkningspunkter (t.ex. km-rutornas mittpunkter) → provpunkter (x, y, vikt, enhet)."""
    return [(p["x"], p["y"], float(p["varde"] or 0), p["namn"]) for p in points if (p["varde"] or 0) > 0]


def samples_from_areas(features, pop: dict, method: str = "yta", res: float = 250.0):
    """Områden med befolkning → provpunkter. 'yta': jämnt punktnät inuti området (minst en punkt),
    befolkningen delas lika; 'punkt': hela befolkningen i en inre punkt."""
    out = []
    for f in features:
        n_pop = pop.get(f["kod"])
        if n_pop is None:
            continue
        if method == "punkt":
            x, y, _ = L.label_point(f["rings"])
            out.append((x, y, float(n_pop), f["kod"]))
            continue
        x0, y0, x1, y1 = f["bbox"]
        pts = []
        gx = math.floor(x0 / res) * res + res / 2
        while gx < x1:
            gy = math.floor(y0 / res) * res + res / 2
            while gy < y1:
                if L.point_in_rings(gx, gy, f["rings"]):
                    pts.append((gx, gy))
                gy += res
            gx += res
        if not pts:
            x, y, _ = L.label_point(f["rings"])
            pts = [(x, y)]
        w = float(n_pop) / len(pts)
        out += [(x, y, w, f["kod"]) for x, y in pts]
    return out


def coverage(samples, costs, bands):
    """Andel och antal av befolkningen inom varje gräns (kumulativt) samt utanför nätet."""
    tot = sum(s[2] for s in samples)
    res = []
    for b in bands:
        n = sum(s[2] for s, (c, _) in zip(samples, costs) if c <= b)
        res.append({"grans": b, "antal": n, "andel": (n / tot * 100) if tot else 0.0})
    unreachable = sum(s[2] for s, (c, _) in zip(samples, costs) if c == float("inf"))
    return {"total": tot, "band": res, "ej_nabar": unreachable}


def weighted_quantile(samples, costs, q):
    pairs = sorted(((c, s[2]) for s, (c, _) in zip(samples, costs) if c != float("inf")), key=lambda t: t[0])
    tot = sum(w for _, w in pairs)
    acc = 0.0
    for c, w in pairs:
        acc += w
        if acc >= q * tot:
            return c
    return float("nan")


def per_unit(samples, costs):
    """Sammanställning per befolkningsenhet: befolkning, befolkningsviktat medel och max."""
    agg: dict = {}
    for s, (c, _) in zip(samples, costs):
        a = agg.setdefault(s[3], {"befolkning": 0.0, "summa": 0.0, "max": 0.0, "ej_nabar": 0.0})
        a["befolkning"] += s[2]
        if c == float("inf"):
            a["ej_nabar"] += s[2]
        else:
            a["summa"] += c * s[2]
            a["max"] = max(a["max"], c)
    for a in agg.values():
        nb = a["befolkning"] - a["ej_nabar"]
        a["medel"] = a["summa"] / nb if nb else float("nan")
    return agg


def main(argv=None):
    a = argparse.ArgumentParser(description="Avstånd/restid till närmaste servicepunkt och befolkningsviktad täckning.")
    a.add_argument("--service", required=True, help="Servicepunkter: CSV (e,n eller lat,lon), GTFS stops.txt eller GeoJSON")
    a.add_argument("--befolkning", required=True, help="Befolkningspunkter: CSV med e,n,befolkning (t.ex. km-rutornas mittpunkter)")
    a.add_argument("--band", help="Avståndsgränser i meter, t.ex. 1000,2000,5000")
    a.add_argument("--band-min", help="Restidsgränser i minuter (kräver --natverk och hastighet)")
    a.add_argument("--natverk", help="Vägnät som GeoJSON (LineString). Utan nät används fågelvägen.")
    a.add_argument("--hastighet", type=float, help="Standardhastighet km/h i nätet (t.ex. 5 för gång)")
    a.add_argument("--hastighet-egenskap", help="Egenskap i nätet med hastighet km/h per länk")
    a.add_argument("--omvagsfaktor", type=float, default=1.0, help="Faktor på fågelvägen (användarens antagande)")
    a.add_argument("--out", help="CSV med kostnad per befolkningspunkt")
    x = a.parse_args(argv)
    services = read_points(Path(x.service))
    pop = samples_from_points(read_points(Path(x.befolkning)))
    use_time = bool(x.band_min)
    bands = [float(v) for v in (x.band_min or x.band or "1000,2000,5000").split(",")]
    if x.natverk:
        net = Network.from_geojson(Path(x.natverk), x.hastighet_egenskap, x.hastighet)
        costs, far = network_costs(net, pop, services, use_time, x.hastighet, 1000.0)
        print(f"Nätverk: {net.n_lines} linjer, {len(net.xy)} noder, {net.components()[1]} sammanhängande delar.")
    else:
        if use_time:
            raise SystemExit("Restid kräver ett vägnät (--natverk). Utan nät redovisas avstånd fågelvägen.")
        costs = euclidean(pop, services, x.omvagsfaktor)
    cov = coverage(pop, costs, bands)
    unit = "min" if use_time else "m"
    print(f"{len(services)} servicepunkter, {len(pop)} befolkningspunkter, {cov['total']:.0f} personer.")
    for b in cov["band"]:
        print(f"  inom {b['grans']:g} {unit}: {b['antal']:.0f} personer ({b['andel']:.1f} %)")
    if cov["ej_nabar"]:
        print(f"  utanför nätet: {cov['ej_nabar']:.0f} personer")
    if x.out:
        with open(x.out, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["e", "n", "befolkning", f"kostnad_{unit}", "narmaste"])
            for s, (c, i) in zip(pop, costs):
                w.writerow([round(s[0]), round(s[1]), s[2], "" if c == float("inf") else round(c, 1),
                            "" if i is None or x.natverk else services[i]["namn"]])
        print(f"Skrev {x.out}")


if __name__ == "__main__":
    main()

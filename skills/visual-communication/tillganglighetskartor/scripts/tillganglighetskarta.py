#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Tillgänglighetskarta: avstånd eller restid till närmaste servicepunkt med befolkningsviktad täckning.

Läser en JSON-specifikation (områdesextrakt för kommunen, servicepunkter, befolkning, metod och
gränser), räknar avstånd med avstand.py och ritar en karta med avståndszoner, servicepunkter,
befolkning, täckningsdiagram och metodnot.

    python tillganglighetskarta.py spec.json --out karta.svg
    python tillganglighetskarta.py spec.json --out karta.png --dpi 200 --tabell per-omrade.csv
    python tillganglighetskarta.py spec.json --out karta.html --rapport tackning.json

Metoder: 'euklidisk' (fågelvägen, cirkelzoner) och 'natverk' (kortaste väg i ett vägnät som
användaren tillhandahåller, zoner som rutnät). Inga nätverksanrop och inga påhittade lägen:
alla punkter, nät och befolkningstal kommer från specifikationen. Fälten beskrivs i
references/specifikation.md.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import avstand as av  # noqa: E402  (lägger till shared/scripts i sökvägen)
import skillverket_design as ad  # noqa: E402
import skillverket_lokalkarta as L  # noqa: E402


def find_resource(rel: str) -> Path | None:
    for p in [HERE.parent / rel, HERE / rel] + [q / "shared" / rel for q in [HERE, *HERE.parents]]:
        if p.exists():
            return p
    return None


def fmt_cost(v, time: bool) -> str:
    if time:
        return f"{v:g} min".replace(".", ",")
    if v >= 1000:
        return f"{v / 1000:g} km".replace(".", ",")
    return f"{v:g} m"


def load_json_or_none(base: Path, rel):
    return json.loads((base / rel).read_text(encoding="utf-8")) if rel else None


def get_services(spec, base):
    s = spec.get("service") or {}
    pts = []
    if s.get("fil"):
        p = base / s["fil"]
        if p.suffix.lower() == ".json":
            d = json.loads(p.read_text(encoding="utf-8"))
            if "punkter" in d:
                pts = av.spec_points(d["punkter"])
            else:
                pts = av.read_points(p)
        else:
            pts = av.read_points(p)
    pts += av.spec_points(s.get("punkter"))
    return pts


def get_population(spec, base, ex):
    b = spec.get("befolkning") or {}
    if b.get("rutor_fil"):
        d = json.loads((base / b["rutor_fil"]).read_text(encoding="utf-8"))
        cols = d.get("kolumner", ["e", "n", "befolkning"])
        ci = cols.index(b.get("kolumn", "befolkning"))
        pts = [{"x": r[0], "y": r[1], "varde": r[ci] or 0, "namn": f"ruta {int(r[0])}-{int(r[1])}"} for r in d["rutor"]]
        return av.samples_from_points(pts), "rutor", d.get("kalla")
    if b.get("rutor"):
        pts = av.spec_points(b["rutor"])
        return av.samples_from_points(pts), "rutor", b.get("kalla")
    if b.get("omraden"):
        pop = {k.split("_")[0]: v for k, v in b["omraden"].items()}
        return (av.samples_from_areas(ex.features, pop, b.get("metod", "yta"), b.get("upplosning_m", 250)),
                "omraden-" + b.get("metod", "yta"), b.get("kalla"))
    raise SystemExit("Ange befolkning: 'rutor_fil', 'rutor' eller 'omraden'.")


def inset_bbox(spec, ex):
    z = spec.get("inzoomning")
    if not z:
        return None, None
    if z.get("bbox"):
        return tuple(z["bbox"]), z.get("namn", "Inzoomning")
    fs = [f for f in ex.features if f["props"].get("typ") == "C"]
    if len(fs) > 6:
        areas = sorted(L.rings_area(f["rings"]) for f in fs)
        med = areas[len(areas) // 2]
        fs = [f for f in fs if L.rings_area(f["rings"]) <= z.get("max_yta_faktor", 4) * med] or fs
    if not fs:
        return None, None
    return L.pad_bbox(L.bbox_union(f["bbox"] for f in fs), 0.05), z.get("namn", "Centralorten")


def context_kommuner(view_bb, own):
    p = find_resource("assets/geodata/kommuner.json")
    if not p:
        return []
    out = []
    for f in json.loads(p.read_text(encoding="utf-8"))["features"]:
        if f["properties"]["kod"] in own:
            continue
        rings = [r for poly in f["geometry"]["coordinates"] for r in poly]
        bb = L.bbox_of(rings)
        if bb[2] < view_bb[0] or bb[0] > view_bb[2] or bb[3] < view_bb[1] or bb[1] > view_bb[3]:
            continue
        out.append({"kod": f["properties"]["kod"], "namn": f["properties"]["namn"], "rings": rings})
    return out


def build(spec, base):
    F = []
    t = ad.theme(spec.get("uttryck", "datadriven"))
    ex = L.Extract(base / spec["omrade"]["extrakt"])
    own = sorted({f["props"].get("kommun") for f in ex.features if f["props"].get("kommun")})
    outer = L.shared_boundaries(ex.features)["yttre"]
    services = get_services(spec, base)
    if not services:
        raise SystemExit("Inga servicepunkter. Ange 'service.fil' eller 'service.punkter'.")
    samples, poptyp, popkalla = get_population(spec, base, ex)
    metod = spec.get("metod", "euklidisk")
    use_time = bool(spec.get("band_min"))
    bands = sorted(float(v) for v in (spec.get("band_min") or spec.get("band") or [500, 1000, 2000, 5000]))
    unit_word = (spec.get("befolkning") or {}).get("enhet_text", "personer")
    factor = float(spec.get("omvagsfaktor") or 1.0)
    notes = []
    net = None
    if metod == "euklidisk":
        if use_time:
            raise SystemExit("Restid kräver metod 'natverk' med vägnät och hastighet – fågelvägen ger bara avstånd.")
        costs = av.euclidean(samples, services, factor)
        notes.append("Metod: avstånd fågelvägen till närmaste punkt" + (f" × omvägsfaktor {factor:g} (antagande)" if factor != 1 else "")
                     + ". Verkliga avstånd längs väg och gångvägar är längre, och vattendrag, järnväg och stora vägar kan vara barriärer.")
        if factor != 1 and not spec.get("omvagsfaktor_kalla"):
            F.append(("VARNING", "Omvägsfaktorn saknar källa eller motivering ('omvagsfaktor_kalla')."))
    elif metod == "natverk":
        n = spec.get("natverk") or {}
        if not n.get("fil"):
            raise SystemExit("Metod 'natverk' kräver 'natverk.fil' (GeoJSON med linjer).")
        net = av.Network.from_geojson(base / n["fil"], n.get("hastighet_egenskap"), n.get("hastighet_kmh"),
                                      n.get("forfining_m", 50))
        comp, ncomp = net.components()
        if ncomp > 1:
            F.append(("VARNING", f"Vägnätet består av {ncomp} delar som inte hänger ihop – kontrollera att linjerna möts i noder."))
        costs, far = av.network_costs(net, samples, services, use_time, n.get("anslutning_kmh", n.get("hastighet_kmh")),
                                      n.get("max_anslutning_m", 1000))
        if far:
            F.append(("VARNING", f"{far} servicepunkter ligger mer än {n.get('max_anslutning_m', 1000)} m från nätet och används inte."))
        notes.append("Metod: kortaste väg i vägnätet" + (f" med {n.get('hastighet_kmh'):g} km/h" if use_time and n.get("hastighet_kmh") else "")
                     + "; anslutning till närmaste nod fågelvägen. Enkelriktning, svängförbud, väntetider och lutning ingår inte.")
        if n.get("kalla"):
            notes.append("Vägnät: " + n["kalla"])
        else:
            F.append(("FEL", "Vägnätet saknar källa och licens ('natverk.kalla'). OpenStreetMap kräver t.ex. erkännande enligt ODbL."))
    else:
        raise SystemExit("Okänd metod. Använd 'euklidisk' eller 'natverk'.")
    cov = av.coverage(samples, costs, bands)
    median = av.weighted_quantile(samples, costs, 0.5)
    p90 = av.weighted_quantile(samples, costs, 0.9)

    # Servicepunkter utanför kommunen (kanteffekt)
    inside = [s for s in services if any(L.point_in_rings(s["x"], s["y"], f["rings"]) for f in ex.features)]
    if len(inside) == len(services):
        F.append(("VARNING", "Alla servicepunkter ligger inom kommunen. Invånare nära kommungränsen kan ha närmare till "
                             "service i grannkommunen – ta med sådana punkter eller redovisa kanteffekten."))
        notes.append("Endast servicepunkter inom kommunen ingår; närmare service i grannkommuner räknas inte.")
    if poptyp.startswith("omraden-yta"):
        notes.append("Befolkningen är fördelad jämnt inom varje område (även över skog och vatten) – en förenkling.")
    if poptyp == "rutor":
        notes.append("Befolkningen ligger i rutornas mittpunkter; avstånden gäller mittpunkten, inte varje bostad.")

    # ---- layout
    W, H = spec.get("storlek", [1200, 840])
    M = 44
    sc = L.Scene(W, H, t)
    top = L.header(sc, spec.get("titel", ""), spec.get("undertitel"), M, 28, W * 0.74, spec.get("kicker")) + 14
    foot = []
    if spec.get("kalla"):
        foot.append(spec["kalla"] if spec["kalla"].lower().startswith("källa") else "Källa: " + spec["kalla"])
    sk = (spec.get("service") or {}).get("kalla")
    if sk:
        foot.append("Servicepunkter: " + sk)
    if popkalla:
        foot.append("Befolkning: " + popkalla)
    foot += list(spec.get("anmarkningar") or [])
    if ex.meta.get("niva") in ("deso", "regso"):
        foot.append(f"Gränser: SCB, {ex.meta.get('indelning', 'DeSO')} (CC0), förenklade; omgivande kommuner: SCB, Digitala gränser. {L.PROJ_NOTE}")
    else:
        foot.append(f"Områden: {ex.meta.get('kalla') or ex.meta.get('indelning') or 'användarens underlag'}. {L.PROJ_NOTE}")
    foot_h = sum(len(ad.wrap(x, W - 2 * M, 8, t["font_body"])) * 8 * 1.4 for x in foot)
    bottom = H - M + 10 - foot_h - 12
    side_w = 300
    ibb, iname = inset_bbox(spec, ex)
    avail = W - 2 * M - side_w - 30
    if ibb:
        colA = (M, top, avail * 0.40, bottom - top)
        colB = (M + colA[2] + 24, top, avail - colA[2] - 24, bottom - top)
    else:
        colA = (M, top, avail, bottom - top)
        colB = None
    sx = W - M - side_w

    ncol = len(bands)
    fc = spec.get("farg") or {}
    if fc.get("farger"):
        ramp = list(fc["farger"])[:ncol]
    else:  # från mörkt (närmast) till ljust, dämpade toner
        dark, light = fc.get("mork", "#0B4F5C"), fc.get("ljus", "#D7ECE6")
        ramp = [ad.mix(dark, light, i / max(ncol - 1, 1)) for i in range(ncol)]
    far_fill = "#E4E6E9"
    clip_outline = [ [tuple(p) for p in ln] for ln in outer]

    def panel(rect, view, name, interactive, svc_r, show_pop, sw_out):
        crect = (rect[0], rect[1] + 18, rect[2], rect[3] - 18)
        pj = L.Proj(view, crect)
        cid = f"k{len(sc.clips)}"
        sc.clip(cid, rect=crect)
        kid = f"o{len(sc.clips)}"
        sc.clip(kid, rings=L.clip_rings_to_rect([[pj(*p) for p in ln] for ln in clip_outline], crect))
        sc.text(rect[0], rect[1] + 6, name.upper(), 8.5, t["muted"], "bold", spacing=0.6)
        vb = (pj.inv(rect[0], rect[1] + rect[3])[0], pj.inv(rect[0], rect[1] + rect[3])[1],
              pj.inv(rect[0] + rect[2], rect[1])[0], pj.inv(rect[0] + rect[2], rect[1])[1])
        for c in (context_kommuner(vb, set(own)) if spec.get("kontext", True) else []):
            sc.path(pj.rings(c["rings"]), fill=L.CONTEXT_FILL, stroke="#D2D4D7", sw=0.6, clip=cid)
        # Område utanför största zonen
        for f in ex.features:
            sc.path(pj.rings(f["rings"]), fill=far_fill, stroke=None, clip=cid)
        # Zoner
        if metod == "euklidisk":
            for b, col in sorted(zip(bands, ramp), key=lambda z: -z[0]):
                r = b / factor * pj.s
                for s in services:
                    x, y = pj(s["x"], s["y"])
                    sc.circle(x, y, r, fill=col, clip=kid)
        else:
            res = spec.get("upplosning_m", 100)
            x0, y0, x1, y1 = vb
            gx0, gy0 = math.floor(max(x0, ex.bbox[0]) / res) * res, math.floor(max(y0, ex.bbox[1]) / res) * res
            gx1, gy1 = min(x1, ex.bbox[2]), min(y1, ex.bbox[3])
            ys = []
            yy = gy0
            while yy < gy1:
                ys.append(yy)
                yy += res
            xs = []
            xx = gx0
            while xx < gx1:
                xs.append(xx)
                xx += res
            grid_pts = [(x + res / 2, y + res / 2) for y in ys for x in xs]
            gc, _ = av.network_costs(net, grid_pts, services, use_time,
                                     (spec.get("natverk") or {}).get("anslutning_kmh", (spec.get("natverk") or {}).get("hastighet_kmh")),
                                     (spec.get("natverk") or {}).get("max_anslutning_m", 1000))
            k = 0
            for y in ys:
                run_start, run_col = None, None
                for i, x in enumerate(xs + [None]):
                    if x is not None:
                        c = gc[k][0]
                        k += 1
                        col = next((cc for b, cc in zip(bands, ramp) if c <= b), None)
                    else:
                        col = "__end__"
                    if col != run_col:
                        if run_col not in (None, "__end__"):
                            X0, Y0 = pj(xs[run_start], y + res)
                            X1, _ = pj(xs[i - 1] + res, y)
                            sc.rect(X0, Y0, X1 - X0 + 0.5, res * pj.s + 0.5, fill=run_col, clip=kid)
                        run_start, run_col = i, col
            for ln in (json.loads((base / spec["natverk"]["fil"]).read_text(encoding="utf-8"))["features"]):
                g = ln["geometry"]
                parts = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
                for part in parts:
                    sc.line([pj(*L.to_sweref(c[:2])) for c in part], stroke="#FFFFFF", sw=1.4 if interactive else 0.8,
                            alpha=0.9, clip=cid)
                    sc.line([pj(*L.to_sweref(c[:2])) for c in part], stroke="#5B6B7A", sw=0.5, alpha=0.8, clip=cid)
        for lager in spec.get("extra_lager") or []:
            gj = json.loads((base / lager["fil"]).read_text(encoding="utf-8"))
            for ft in gj["features"]:
                g = ft["geometry"]
                if g["type"] in ("LineString", "MultiLineString"):
                    parts = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
                    for part in parts:
                        sc.line([pj(*L.to_sweref(c[:2])) for c in part], stroke=lager.get("farg", "#5B9BD5"),
                                sw=lager.get("bredd_m", 0) * pj.s or lager.get("bredd", 3), clip=cid, cap="butt")
                elif g["type"] in ("Polygon", "MultiPolygon"):
                    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
                    sc.path([[pj(*L.to_sweref(c[:2])) for c in r] for poly in polys for r in poly],
                            fill=lager.get("farg", "#BFD9EE"), clip=cid)
        for f in ex.features:  # DeSO-gränser svagt
            sc.path(pj.rings(f["rings"]), fill=None, stroke="#FFFFFF", sw=0.35, alpha=0.7, clip=cid)
        for ln in outer:
            sc.line([pj(*p) for p in ln], stroke="#1B2530", sw=sw_out, clip=cid)
        if show_pop and poptyp == "rutor":
            mx = max(s[2] for s in samples)
            for s, (c, _) in zip(samples, costs):
                x, y = pj(s[0], s[1])
                r = max(0.7, math.sqrt(s[2] / mx) * spec.get("max_radie", 8.5) * (1.0 if interactive else 0.6))
                sc.circle(x, y, r, fill="#1B2530", stroke="#FFFFFF", sw=0.4, alpha=0.7, clip=cid,
                          kod=s[3] if interactive else None,
                          attrs={"data-namn": s[3], "data-varde": f"{ad.fmt_number(s[2])} {unit_word}, "
                                 + ("utanför nätet" if c == float("inf") else fmt_cost(round(c, 0 if not use_time else 1), use_time))}
                          if interactive else None)
        for s in services:
            x, y = pj(s["x"], s["y"])
            sc.rect(x - svc_r, y - svc_r, 2 * svc_r, 2 * svc_r, fill="#FFFFFF", stroke="#C2410C", sw=1.4 if svc_r > 2.5 else 1.0,
                    clip=cid)
        return pj

    view = L.pad_bbox(ex.bbox, 0.03)
    pjA = panel(colA, view, spec.get("rubrik_huvudkarta", "Hela kommunen"), not ibb, 2.0 if ibb else 3.0, True, 1.2)
    if ibb:
        x0, y0 = pjA(ibb[0], ibb[3])
        x1, y1 = pjA(ibb[2], ibb[1])
        sc.rect(x0, y0, x1 - x0, y1 - y0, fill=None, stroke="#1B2530", sw=1.0)
        sc.text(x1 + 3, y0 + 9, "A", 9, "#1B2530", "bold", halo=True)
        pjB = panel(colB, ibb, "A  " + iname, True, 3.4, True, 1.6)
        L.scale_bar(sc, pjB, colB[0] + 10, colB[1] + colB[3] - 24, max_w=110)
        sc.rect(colB[0], colB[1] + 18, colB[2], colB[3] - 18, fill=None, stroke="#B5BEC8", sw=0.6)
    L.scale_bar(sc, pjA, colA[0] + 4, colA[1] + colA[3] - 24, max_w=min(100, colA[2] * 0.4))
    L.north_arrow(sc, colA[0] + colA[2] - 12, colA[1] + 24, 14)

    # ---- sidokolumn: teckenförklaring och täckning
    y = top + 6
    svc_lab = (spec.get("service") or {}).get("etikett", "Servicepunkt")
    rows = []
    prev = 0
    for b, col in zip(bands, ramp):
        rows.append({"label": f"{fmt_cost(prev, use_time) if prev else 'Under'} – {fmt_cost(b, use_time)}"
                     if prev else f"Inom {fmt_cost(b, use_time)}", "fill": col})
        prev = b
    rows.append({"label": f"Längre än {fmt_cost(bands[-1], use_time)}", "fill": far_fill})
    title = ("Restid till närmaste " if use_time else "Avstånd till närmaste ") + svc_lab.lower()
    sub = "fågelvägen" + (f" × {factor:g}" if factor != 1 else "") if metod == "euklidisk" else ("restid i vägnätet" if use_time else "längs vägnätet")
    y = L.legend(sc, sx, y, side_w, title, rows, sub=sub, count_label=None)
    # symboler
    sc.rect(sx + 12 - 3.5, y + 2, 7, 7, fill="#FFFFFF", stroke="#C2410C", sw=1.4)
    sc.text(sx + 32, y + 9.5, f"{svc_lab} ({len(services)})", 9.5)
    y += 19
    if poptyp == "rutor":
        sc.circle(sx + 12, y + 5, 4, fill="#1B2530", stroke="#FFFFFF", sw=0.3, alpha=0.55)
        sc.text(sx + 32, y + 9.5, f"{unit_word.capitalize()} per {(spec.get('befolkning') or {}).get('ruta_text', 'km-ruta')} (yta ∝ antal)", 9.5)
        y += 19
    for lager in spec.get("extra_lager") or []:
        sc.line([(sx, y + 5), (sx + 24, y + 5)], stroke=lager.get("farg", "#5B9BD5"), sw=4, cap="butt")
        sc.text(sx + 32, y + 9.5, lager.get("etikett", "Lager"), 9.5)
        y += 19
    if net is not None:
        sc.line([(sx, y + 5), (sx + 24, y + 5)], stroke="#5B6B7A", sw=0.8, cap="butt")
        sc.text(sx + 32, y + 9.5, "Vägnät (från användaren)", 9.5)
        y += 19
    # täckningsdiagram
    y += 14
    sc.text(sx, y, f"Andel av {unit_word} ({ad.fmt_number(round(cov['total']))})", 11, t["text"], "bold")
    y += 8
    bw = side_w - 92
    for b, col in zip(cov["band"], ramp):
        y += 22
        sc.text(sx, y, f"inom {fmt_cost(b['grans'], use_time)}", 9, t["muted"])
        sc.rect(sx + 70, y - 9, bw, 11, fill="#EEF0F2")
        sc.rect(sx + 70, y - 9, bw * b["andel"] / 100, 11, fill=col)
        sc.text(sx + 70 + bw + 20, y, f"{ad.fmt_number(b['andel'], 0)} %", 10, t["text"], "bold", anchor="end")
    if cov["ej_nabar"]:
        y += 18
        sc.text(sx, y, f"Utanför vägnätet: {ad.fmt_number(round(cov['ej_nabar']))} {unit_word}", 9, t["muted"])
    y += 22
    sc.text(sx, y, f"Median: {fmt_cost(round(median, 0 if use_time else -1), use_time)} · 90 % har högst "
                   f"{fmt_cost(round(p90, 0 if use_time else -1), use_time)}", 9.5, t["text"])
    y += 22
    sc.text(sx, y, "METOD OCH BEGRÄNSNINGAR", 8.5, t["muted"], "bold", spacing=0.6)
    y += 14
    for n in notes:
        y = sc.para(sx, y, n, 8.6, side_w, t["muted"], lh=1.32) + 3
    L.footer(sc, foot, M, H - M + 10, W - 2 * M)

    if not spec.get("kalla") and not sk:
        F.append(("FEL", "Källa för servicepunkterna saknas."))
    else:
        F.append(("OK", "Källor anges i kartan."))
    if "fiktiv" in json.dumps(spec, ensure_ascii=False).lower() and "fiktiv" not in (spec.get("titel", "") + spec.get("undertitel", "")).lower():
        F.append(("VARNING", "Specifikationen innehåller fiktiva data men rubrik/underrubrik säger det inte."))
    F.append(("OK", f"{len(services)} servicepunkter, {len(samples)} befolkningspunkter, {cov['total']:.0f} {unit_word}."))
    meta = {"metod": metod, "band": bands, "enhet": "min" if use_time else "m", "tackning": cov, "median": median,
            "p90": p90, "servicepunkter": len(services), "granskning": [{"niva": a, "text": b} for a, b in F]}
    desc = (f"Karta över {spec.get('titel', '')}. " + "; ".join(
        f"{b['andel']:.0f} procent av {unit_word} inom {fmt_cost(b['grans'], use_time)}" for b in cov["band"]) + ". " + notes[0])
    return sc, meta, F, desc, samples, costs, foot


def main(argv=None):
    a = argparse.ArgumentParser(description="Rita en tillgänglighetskarta med befolkningsviktad täckning.")
    a.add_argument("spec", help="Specifikation (JSON)")
    a.add_argument("--out", required=True, help=".svg, .html, .png eller .pdf")
    a.add_argument("--dpi", type=int, default=200)
    a.add_argument("--tabell", help="CSV med avstånd per befolkningsenhet")
    a.add_argument("--rapport", help="JSON med täckning och granskning")
    x = a.parse_args(argv)
    sp = Path(x.spec)
    spec = json.loads(sp.read_text(encoding="utf-8"))
    sc, meta, F, desc, samples, costs, foot = build(spec, sp.parent)
    use_time = meta["enhet"] == "min"
    agg = av.per_unit(samples, costs)
    th = ["Enhet", "Befolkning", "Medel (" + meta["enhet"] + ")", "Max (" + meta["enhet"] + ")"]
    tr = [[k, round(v["befolkning"]), "–" if math.isnan(v["medel"]) else round(v["medel"]), round(v["max"])]
          for k, v in sorted(agg.items())]
    L.save(sc, Path(x.out), spec.get("titel", "Tillgänglighetskarta"), desc, meta, th, tr, foot, x.dpi)
    print(f"Skrev {x.out} ({meta['metod']}, {meta['servicepunkter']} servicepunkter).")
    for b in meta["tackning"]["band"]:
        print(f"  inom {fmt_cost(b['grans'], use_time)}: {b['antal']:.0f} ({b['andel']:.1f} %)")
    order = {"FEL": 0, "VARNING": 1, "OK": 2}
    print("Granskning:")
    for lvl, txt in sorted(F, key=lambda f: order[f[0]]):
        print(f"  [{lvl}] {txt}")
    if x.tabell:
        with open(x.tabell, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(th)
            w.writerows(tr)
        print(f"Skrev {x.tabell}")
    if x.rapport:
        Path(x.rapport).write_text(json.dumps(meta, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    return 1 if any(f[0] == "FEL" for f in F) else 0


if __name__ == "__main__":
    sys.exit(main())

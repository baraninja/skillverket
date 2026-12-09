# SPDX-License-Identifier: Apache-2.0
"""Genererar Skillverkets svenska geodata (shared/assets/geodata/) från SCB:s öppna filer.

Indata (laddas ned manuellt, se docs/research/svenska-geodata.md):
  --shape   mapp med uppackade SCB "Digitala gränser" (Kommun_Sweref99TM, LanSweref99TM, LAomraden_2024_Sweref99tm)
  --koppl   SCB knkopplingar_<år>.xlsx
  --kolada  valfri Kolada v3 municipality.json (för regionernas namn som organisationer)

Utdata (SWEREF 99 TM, EPSG:3006, heltal i meter avrundade till 50 m – färdigprojicerat så att
kartor kan ritas utan pyproj/geopandas, även i Microsoft 365 Copilots kodmiljö):
  kommuner.json, lan.json, la-omraden-2024.json  (GeoJSON-struktur, filändelse .json)
  omradeskoder.csv                               (koder, namn, kopplingar, Kolada-id, etikettpunkter)
  kodandringar.csv                               (indelningsändringar sedan 1992, för tidsjämförelser)

Kräver pyshp, shapely och pandas (endast för generering – inte för användning).
Licens för indata: SCB, CC0. Källangivelse: "Källa: SCB".
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from . import core

OUT = core.SHARED_DIR / "assets" / "geodata"
ROUND = 50

CHANGES = [
    ("1992-01-01", "0461;0488", "0480", "Gnesta (0461) och Trosa (0488) bildas ur Nyköping (0480)"),
    ("1995-01-01", "1535", "1583", "Bollebygd (1535) bildas ur Borås (1583)"),
    ("1995-01-01", "1814", "1880", "Lekeberg (1814) bildas ur Örebro (1880)"),
    ("1997-01-01", "", "", "Skåne län (12) bildas av Kristianstads och Malmöhus län; kommunkoder i Skåne ändras"),
    ("1998-01-01", "", "", "Västra Götalands län (14) bildas av Göteborgs och Bohus, Älvsborgs och Skaraborgs län; kommunkoder ändras"),
    ("1999-01-01", "0140", "0181", "Nykvarn (0140) bildas ur Södertälje (0181)"),
    ("2002-09-19", "0114", "0114", "Upplands-Väsby byter namn till Upplands Väsby"),
    ("2003-01-01", "0330", "0380", "Knivsta (0330) bildas ur Uppsala (0380)"),
    ("2007-01-01", "0331", "1917", "Heby flyttas från Västmanlands län till Uppsala län; kod 1917 blir 0331"),
    ("2008-01-01", "2039", "2039", "Malung byter namn till Malung-Sälen"),
    ("2011-01-01", "0186", "0187", "Lidingö (0186) utvidgas med Storholmen från Vaxholm (0187); ingen kodändring"),
]


def _ring(points):
    out, last = [], None
    for x, y in points:
        p = (int(round(x / ROUND) * ROUND), int(round(y / ROUND) * ROUND))
        if p != last:
            out.append(list(p))
            last = p
    if out and out[0] != out[-1]:
        out.append(list(out[0]))
    return out if len(out) >= 4 else None


def _shape_geometry(shape):
    """pyshp-polygon -> GeoJSON MultiPolygon (yttre ringar medurs i shapefil; hål tilldelas närmaste yttre ring)."""
    from shapely.geometry import Polygon, shape as shp
    geo = shp(shape.__geo_interface__)
    polys = list(geo.geoms) if geo.geom_type == "MultiPolygon" else [geo]
    coords = []
    for poly in polys:
        if not isinstance(poly, Polygon):
            continue
        ext = _ring(poly.exterior.coords)
        if not ext:
            continue
        rings = [ext] + [r for r in (_ring(i.coords) for i in poly.interiors) if r]
        coords.append(rings)
    return {"type": "MultiPolygon", "coordinates": coords}, geo


def _read(shp_path: Path, code_field: str, name_field: str, extra=None):
    import shapefile
    r = shapefile.Reader(str(shp_path), encoding="cp1252")
    feats, geoms = [], {}
    for sr in r.shapeRecords():
        rec = sr.record.as_dict()
        kod = str(rec[code_field]).strip()
        namn = str(rec[name_field]).strip()
        geom, g = _shape_geometry(sr.shape)
        props = {"kod": kod, "namn": namn}
        if extra:
            props.update(extra(kod, rec))
        feats.append({"type": "Feature", "properties": props, "geometry": geom})
        geoms[kod] = g
    feats.sort(key=lambda f: f["properties"]["kod"])
    return feats, geoms


def _write_fc(path: Path, feats, title: str, source: str):
    fc = {"type": "FeatureCollection", "name": title, "crs": "EPSG:3006",
          "skillverket": {"source": source, "licence": "CC0-1.0", "attribution": "Källa: SCB", "rounding_m": ROUND,
                  "note": "Förenklade gränser för tematiska kartor. Inte för mätning eller fastighetsgränser."},
          "features": feats}
    path.write_text(json.dumps(fc, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def generate(shape_dir: Path, koppl: Path, kolada: Path | None):
    import pandas as pd
    OUT.mkdir(parents=True, exist_ok=True)
    src = "SCB, Digitala gränser (shape_svenska_260225.zip), https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/digitala-granser/"
    kn, kn_geo = _read(shape_dir / "Kommun_Sweref99TM" / "Kommun_Sweref99TM.shp", "KnKod", "KnNamn",
                       extra=lambda kod, rec: {"lan": kod[:2]})
    ln, ln_geo = _read(shape_dir / "LanSweref99TM" / "Lan_Sweref99TM_region.shp", "LnKod", "LnNamn")
    for f in ln:  # SCB:s länsfil saknar "län" i namnet
        n = f["properties"]["namn"]
        f["properties"]["namn"] = n if n.endswith("län") else f"{n} län"
    _write_fc(OUT / "kommuner.json", kn, "Sveriges kommuner", src)
    _write_fc(OUT / "lan.json", ln, "Sveriges län", src)
    la_dir = shape_dir / "LAomraden_2024_Sweref99tm"
    if la_dir.exists():
        shp = next(la_dir.glob("*.shp"))
        import shapefile
        fields = [f[0] for f in shapefile.Reader(str(shp), encoding="cp1252").fields[1:]]
        code_f = next(f for f in fields if "kod" in f.lower() or "code" in f.lower())
        name_f = next((f for f in fields if "namn" in f.lower() or "name" in f.lower()), code_f)
        la, _ = _read(shp, code_f, name_f)
        _write_fc(OUT / "la-omraden-2024.json", la, "Lokala arbetsmarknader 2024", src)

    raw = pd.read_excel(koppl, header=None, dtype=str)
    start = next(i for i in range(len(raw)) if str(raw.iat[i, 2]).strip().isdigit())
    rows = raw.iloc[start:, :8].dropna(subset=[2])
    kolada_names = {}
    if kolada and kolada.exists():
        for v in json.loads(kolada.read_text(encoding="utf-8")).get("values", []):
            kolada_names[v["id"]] = v["title"]
    out_rows = []
    lan_names = {f["properties"]["kod"]: f["properties"]["namn"] for f in ln}
    for kod, g in sorted(ln_geo.items()):
        p = g.representative_point()
        out_rows.append({"kod": kod, "namn": lan_names[kod], "niva": "lan", "lanskod": kod, "lan": lan_names[kod],
                         "kolada_id": f"00{kod}", "kolada_namn": kolada_names.get(f"00{kod}", ""), "la_kod": "", "kommungrupp_skr": "",
                         "degurba": "", "x": int(round(p.x, -2)), "y": int(round(p.y, -2))})
    for _, r in rows.iterrows():
        kod = str(r[2]).strip().zfill(4)
        g = kn_geo.get(kod)
        p = g.representative_point() if g is not None else None
        out_rows.append({"kod": kod, "namn": str(r[3]).strip(), "niva": "kommun", "lanskod": str(r[0]).strip().zfill(2),
                         "lan": lan_names.get(str(r[0]).strip().zfill(2), str(r[1]).strip()), "kolada_id": kod, "kolada_namn": kolada_names.get(kod, ""),
                         "la_kod": str(r[4]).strip() if str(r[4]) != "nan" else "", "kommungrupp_skr": str(r[6]).strip() if str(r[6]) != "nan" else "",
                         "degurba": str(r[7]).strip() if str(r[7]) != "nan" else "",
                         "x": int(round(p.x, -2)) if p else "", "y": int(round(p.y, -2)) if p else ""})
    with open(OUT / "omradeskoder.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)
    with open(OUT / "kodandringar.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["datum", "ny_kod", "tidigare_kod", "beskrivning"])
        w.writerows(CHANGES)
    n_k = sum(1 for r in out_rows if r["niva"] == "kommun")
    missing = sorted({r["kod"] for r in out_rows if r["niva"] == "kommun"} ^ set(kn_geo))
    print(f"Kommuner: {len(kn)} polygoner, {n_k} i kodlistan, avvikelser: {missing or 'inga'}; län: {len(ln)}")
    for p in sorted(OUT.iterdir()):
        print(f"  {p.name}: {p.stat().st_size} byte")
    return 0 if not missing and len(kn) == 290 and len(ln) == 21 else 1


def main(argv=None):
    a = argparse.ArgumentParser(prog="skillverket geodata")
    a.add_argument("--shape", required=True, type=Path)
    a.add_argument("--koppl", required=True, type=Path)
    a.add_argument("--kolada", type=Path)
    x = a.parse_args(argv)
    return generate(x.shape, x.koppl, x.kolada)


if __name__ == "__main__":
    raise SystemExit(main())

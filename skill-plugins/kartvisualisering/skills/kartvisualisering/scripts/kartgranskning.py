#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Integritetsgranskning av tematiska kartor från karta.py.

Kontrollerar att
- alla områden (290 kommuner eller 21 län) är ritade,
- värden är kopplade på kod (inte namn) och att inga koder tappats,
- klassgränserna täcker dataomfånget och inga värden hamnar utanför klasserna,
- teckenförklaringen har lika många klassrader som klasser och poster för skyddade och saknade värden,
- skyddade värden (..) inte har fått en färgklass,
- källa och projektionsuppgift finns, och att absoluta tal inte visas som koroplet utan varning.

    python kartgranskning.py karta.svg
    python kartgranskning.py karta.html
    python kartgranskning.py spec.json            # bygger kartan i minnet och granskar
    python kartgranskning.py karta.svg --spec spec.json --json

Nivåer i resultatet: FEL (måste rättas), VARNING (bedöm), OK.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def _state(v):
    if isinstance(v, dict):
        if str(v.get("status", "")).lower() in {"privacy", "sekretess", "skyddat"}:
            return "skyddat"
        v = v.get("value", v.get("varde"))
    if isinstance(v, str) and v.strip() in {"..", "sekretess", "röjanderisk", "skyddat", "privacy", "Privacy", "x"}:
        return "skyddat"
    if v is None or (isinstance(v, str) and not v.strip()):
        return "saknas"
    try:
        float(str(v).replace(",", ".").replace("−", "-").replace(" ", "").replace(" ", ""))
        return "varde"
    except ValueError:
        return "saknas"


def check(meta: dict, spec: dict | None = None, svg_text: str | None = None) -> list[dict]:
    F = []

    def add(level, text):
        F.append({"niva": level, "text": text})

    exp = meta.get("expected", 0)
    drawn = meta.get("drawn_codes", [])
    niva_sv = "kommuner" if meta.get("niva") == "kommun" else "län"
    if meta.get("typ") == "flode":
        add("OK", f"Flödeskarta med {meta.get('flows', {}).get('n', 0)} flöden; bakgrundskartan ritas inom utsnittet.")
    elif len(drawn) == exp:
        add("OK", f"Alla {exp} {niva_sv} är ritade.")
    else:
        add("FEL", f"{len(drawn)} av {exp} {niva_sv} är ritade.")
    if svg_text is not None and meta.get("typ") != "flode":
        n_paths = len(set(re.findall(r'<path[^>]*data-kod="(\d{2,4})"', svg_text)))
        if n_paths < exp:
            add("FEL", f"SVG-filen innehåller {n_paths} områden med kod, väntat {exp}.")
    if meta.get("unknown_codes"):
        add("FEL", f"{len(meta['unknown_codes'])} koder i data finns inte i geometrin och syns inte: "
                   f"{', '.join(meta['unknown_codes'][:8])}. Kör kodmatchning.py.")
    if spec:
        keys = set()
        for d in ([spec.get("data")] if spec.get("data") else []) + list((spec.get("serier") or {}).values()):
            keys |= set(d or {})
        nonnum = [k for k in keys if not str(k).isdigit()]
        if nonnum:
            add("FEL", f"Data är nycklade på namn ({', '.join(nonnum[:3])} …) – värden ska kopplas på kod.")
        elif keys:
            add("OK", "Värdena är kopplade på kod.")
    cls = meta.get("classes")
    if cls:
        edges = cls["edges"]
        allv = [v for vals in (meta.get("values") or {}).values() for v in vals.values()]
        if not allv and meta.get("panels"):
            allv = [v for p in meta["panels"] for v in (p.get("values") or {}).values()]
        if allv:
            lo, hi = min(allv), max(allv)
            dec = meta.get("decimals", 6)
            if round(lo, dec) < edges[0] - 1e-9 or round(hi, dec) > edges[-1] + 1e-9:
                add("FEL", f"Klassgränserna ({edges[0]}–{edges[-1]}) täcker inte dataomfånget ({lo}–{hi}).")
            else:
                add("OK", "Klassgränserna täcker hela dataomfånget.")
        if any(edges[i] >= edges[i + 1] for i in range(len(edges) - 1)):
            add("FEL", "Klassgränserna är inte strikt stigande.")
        nrows = meta.get("n_class_rows")
        if nrows is not None and nrows != len(edges) - 1:
            add("FEL", f"Teckenförklaringen har {nrows} klassrader men det finns {len(edges) - 1} klasser.")
        elif nrows is not None:
            add("OK", f"Teckenförklaringen har {nrows} klasser som stämmer med klassindelningen.")
        if len(cls["colors"]) != len(edges) - 1:
            add("FEL", "Antalet färger stämmer inte med antalet klasser.")
        if len(set(cls["colors"])) != len(cls["colors"]):
            add("FEL", "Två klasser har samma färg.")
        outside = [w for w in meta.get("warnings", []) if "utanför klasserna" in w]
        if outside:
            add("FEL", f"{len(outside)} områden har värden utanför klasserna.")
        if len(edges) - 1 > 7:
            add("VARNING", "Fler än 7 klasser är svåra att skilja åt.")
        empty = [i + 1 for i, c in enumerate(cls.get("pooled_counts", [])) if c == 0]
        if empty:
            add("VARNING", f"Tomma klasser: {', '.join(map(str, empty))}.")
        n_panels = len(meta.get("panels", []))
        if meta.get("typ") == "smamultiplar" and n_panels > 1:
            add("OK", f"{n_panels} delkartor delar samma klassgränser och färger.")
    entries = meta.get("legend_entries", [])
    prot = sum(p.get("suppressed", 0) for p in meta.get("panels", []))
    miss = sum(p.get("missing", 0) for p in meta.get("panels", []))
    if meta.get("typ") in ("koroplet", "smamultiplar"):
        if prot and not any("Skyddat" in e for e in entries):
            add("FEL", f"{prot} skyddade värden ritas men teckenförklaringen saknar posten 'Skyddat värde (..)'.")
        elif prot:
            add("OK", f"{prot} skyddade värden (..) har egen markering (skraffering) och post i teckenförklaringen.")
        if miss and not any("saknas" in e for e in entries):
            add("FEL", f"{miss} områden saknar uppgift men teckenförklaringen saknar posten 'Uppgift saknas'.")
        elif miss:
            add("OK", f"{miss} områden utan uppgift har egen markering och post i teckenförklaringen.")
    if spec:
        for d in ([spec.get("data")] if spec.get("data") else []) + list((spec.get("serier") or {}).values()):
            for k, v in (d or {}).items():
                if _state(v) == "skyddat":
                    vals = meta.get("values") or {}
                    if any(k in vv for vv in vals.values()):
                        add("FEL", f"Skyddat värde för {k} har fått en färgklass.")
                        break
    footer = " ".join(meta.get("footer", []))
    if not meta.get("kalla") or "Källa" not in footer:
        add("FEL", "Källa saknas i kartan. Ange 'kalla' i specifikationen.")
    else:
        add("OK", "Källa anges i kartan.")
    if "SWEREF 99 TM" in footer or "EPSG:3006" in footer:
        add("OK", "Projektion och gränskälla anges.")
    else:
        add("FEL", "Projektionsuppgift saknas.")
    if any("Absoluta tal" in w for w in meta.get("warnings", [])):
        add("VARNING", "Absoluta tal visas som koroplet – överväg andelar/per invånare eller proportionella symboler.")
    for w in meta.get("warnings", []):
        if "färgpar" in w or "Endast" in w or "nycklar är inte koder" in w:
            add("VARNING", w)
    if meta.get("typ") in ("symboler",) and spec and spec.get("klassning"):
        add("VARNING", "Klassning anges men symbolkartor använder kontinuerlig skalning.")
    return F


def format_findings(F: list[dict]) -> str:
    order = {"FEL": 0, "VARNING": 1, "OK": 2}
    lines = ["Kartgranskning:"]
    for f in sorted(F, key=lambda f: order[f["niva"]]):
        lines.append(f"  [{f['niva']}] {f['text']}")
    n_err = sum(f["niva"] == "FEL" for f in F)
    lines.append(f"Resultat: {'godkänd' if not n_err else f'{n_err} fel att rätta'}"
                 " (granska även kartan visuellt: läsbarhet, inzoomningar, etiketter).")
    return "\n".join(lines)


def meta_from_svg(text: str) -> dict:
    m = re.search(r'<metadata id="skillverket-karta">(.*?)</metadata>', text, re.S)
    if not m:
        raise SystemExit("Filen saknar kartmetadata – granskningen fungerar för kartor från karta.py.")
    return json.loads(html.unescape(m.group(1)))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Granska en karta från karta.py (SVG, HTML eller specifikation).")
    ap.add_argument("fil", help="karta.svg, karta.html eller spec.json")
    ap.add_argument("--spec", help="Specifikationen som kartan byggdes från (för kontroll av koder och skyddade värden)")
    ap.add_argument("--json", action="store_true", help="Skriv resultatet som JSON")
    a = ap.parse_args(argv)
    p = Path(a.fil)
    text = p.read_text(encoding="utf-8")
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8")) if a.spec else None
    svg_text = None
    if p.suffix.lower() == ".json":
        from karta import build, _meta_public  # noqa: PLC0415
        spec = json.loads(text)
        _, meta = build(spec, p.parent)
        meta = _meta_public(meta)
    else:
        meta = meta_from_svg(text)
        svg_text = text
    F = check(meta, spec, svg_text)
    if a.json:
        print(json.dumps(F, ensure_ascii=False, indent=2))
    else:
        print(format_findings(F))
    return 1 if any(f["niva"] == "FEL" for f in F) else 0


if __name__ == "__main__":
    sys.exit(main())

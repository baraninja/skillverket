#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""EXPERIMENTELLT: rapportskelett i PBIR-format (Power BI Project) från en rapportspecifikation.

Skriver mappen <Namn>.Report med definition.pbir, definition/version.json, definition/report.json,
sidor (page.json) och ett visuellt element per ruta i specifikationen, samt rapporttemat registrerat som
anpassat tema (StaticResources/RegisteredResources). Varje ruta blir en textruta med en platshållartext
(typ, mått, dimension) och med alt-text och tabbordning ifyllda. Rapportförfattaren ersätter
platshållarna med riktiga visuella element i Power BI Desktop. Inga data, inga fältbindningar.

Varför experimentellt: PBIR är allmänt tillgängligt och dokumenterat med publika JSON-scheman
(Microsoft Learn, "Power BI Desktop project report folder", kontrollerad 2026-12-08), och filerna som skrivs
här validerar mot schemana report 3.3.0, page 2.1.0, visualContainer 2.13.0, pagesMetadata 1.1.0,
versionMetadata 1.0.0 och definitionProperties 2.0.0. Men:
  * innehållet i en textrutas 'objects' (paragraphs) beskrivs inte av schemat och är inte verifierat;
  * att Power BI Desktop öppnar skelettet utan basetema (baseTheme) har inte kunnat provas (kräver Windows);
  * definition.pbir måste peka på en befintlig semantisk modell (byPath eller byConnection).
Öppna därför alltid resultatet i Power BI Desktop och kontrollera det innan någon bygger vidare.

Exempel:
    python pbir_skelett.py rapport.json --tema tema.json --modell ../Hemtjanst.SemanticModel --ut projekt/

Endast Pythons standardbibliotek. Inga nätverksanrop. Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rapportskiss as rs  # noqa: E402

BASE = "https://developer.microsoft.com/json-schemas/fabric/item/report/"
SCHEMAS = {
    "pbir": BASE + "definitionProperties/2.0.0/schema.json",
    "version": BASE + "definition/versionMetadata/1.0.0/schema.json",
    "report": BASE + "definition/report/3.3.0/schema.json",
    "pages": BASE + "definition/pagesMetadata/1.1.0/schema.json",
    "page": BASE + "definition/page/2.1.0/schema.json",
    "visual": BASE + "definition/visualContainer/2.13.0/schema.json",
}
PBIR_VERSION = "2.0.0"  # definition/version.json – mönstret i schemat är major.minor.0


def safe_name(text: str, maxlen: int = 50) -> str:
    """Objektnamn i PBIR: ord-tecken eller bindestreck, högst 50 tecken."""
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    t = re.sub(r"[^A-Za-z0-9_-]+", "-", t).strip("-").lower()
    return (t or "objekt")[:maxlen]


def lit(value: str) -> dict:
    """Strängliteral som uttryck, i samma form som Power BI skriver i PBIR ("'text'")."""
    return {"expr": {"Literal": {"Value": "'" + value.replace("'", "''") + "'"}}}


def write_json(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # UTF-8 utan BOM, som Microsoft anger för externt redigerade projektfiler
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def placeholder_text(v: dict) -> list[dict]:
    typ = rs.TYPE_SV.get(v["typ"], v["typ"])
    paras = [{"textRuns": [{"value": v.get("titel") or typ, "textStyle": {"fontWeight": "bold", "fontSize": "12pt"}}]}]
    if v["typ"] in rs.DATA_TYPES or v["typ"] in ("utsnitt", "sidnavigering", "knapp"):
        detail = f"Platshållare: {typ}"
        if v.get("matt"):
            detail += " · Mått: " + ", ".join(v["matt"])
        if v.get("dimension"):
            detail += " · Dimension: " + v["dimension"]
        paras.append({"textRuns": [{"value": detail, "textStyle": {"fontSize": "9pt"}}]})
    return paras


def build(spec: dict, theme: dict | None, theme_file: str | None, model_path: str | None, connection: str | None) -> dict[str, dict]:
    """Returnerar {relativ sökväg: JSON-objekt} för rapportmappen."""
    files: dict[str, dict] = {}
    ref = {"byConnection": {"connectionString": connection}} if connection else {"byPath": {"path": model_path}}
    files["definition.pbir"] = {"$schema": SCHEMAS["pbir"], "version": "4.0", "datasetReference": ref}
    files["definition/version.json"] = {"$schema": SCHEMAS["version"], "version": PBIR_VERSION}
    report = {"$schema": SCHEMAS["report"], "themeCollection": {},
              "annotations": [{"name": "skillverket-ursprung", "value": "Experimentellt skelett från Skillverkets pbir_skelett.py – granska i Power BI Desktop"}]}
    if theme and theme_file:
        report["themeCollection"]["customTheme"] = {
            "name": theme_file, "type": "RegisteredResources",
            "reportVersionAtImport": {"visual": "2.13.0", "page": "2.1.0", "report": "3.3.0"}}
        report["resourcePackages"] = [{"name": "RegisteredResources", "type": "RegisteredResources",
                                       "items": [{"name": theme_file, "path": theme_file, "type": "CustomTheme"}]}]
        files[f"StaticResources/RegisteredResources/{theme_file}"] = theme
    files["definition/report.json"] = report
    order = []
    used = set()
    for p in spec.get("sidor", []):
        pname = safe_name(p.get("namn", "sida"))
        while pname in used:
            pname = (pname + "-2")[:50]
        used.add(pname)
        order.append(pname)
        files[f"definition/pages/{pname}/page.json"] = {
            "$schema": SCHEMAS["page"], "name": pname, "displayName": p.get("namn", pname)[:100],
            "displayOption": "FitToPage", "height": rs.PAGE_H, "width": rs.PAGE_W}
        tab = {v["id"]: i for i, v in enumerate(rs.tab_order(p))}
        for z, v in enumerate(p.get("visuals", [])):
            x, y, w, h = rs.layout(v)
            vname = safe_name(f"{pname[:20]}-{v['id']}")
            pos = {"x": x, "y": y, "z": z * 1000, "height": h, "width": w}
            if v["id"] in tab:
                pos["tabOrder"] = tab[v["id"]] * 1000
            container_objs = {"title": [{"properties": {"show": {"expr": {"Literal": {"Value": "false"}}}}}]}
            if v.get("alttext") and not v.get("dekor"):
                container_objs["general"] = [{"properties": {"altText": lit(v["alttext"][:250])}}]
            visual = {
                "$schema": SCHEMAS["visual"], "name": vname, "position": pos,
                "visual": {"visualType": "textbox",
                           "objects": {"general": [{"properties": {"paragraphs": placeholder_text(v)}}]},
                           "visualContainerObjects": container_objs},
                "annotations": [{"name": "skillverket-avsedd-typ", "value": v["typ"]}],
            }
            files[f"definition/pages/{pname}/visuals/{vname}/visual.json"] = visual
    files["definition/pages/pages.json"] = {"$schema": SCHEMAS["pages"], "pageOrder": order, "activePageName": order[0] if order else None}
    if not order:
        files["definition/pages/pages.json"].pop("activePageName")
    return files


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="EXPERIMENTELLT: skriver ett PBIR-rapportskelett (Power BI Project) från en rapportspecifikation.")
    ap.add_argument("spec", help="rapportspecifikation (JSON, samma som rapportskiss.py)")
    ap.add_argument("--ut", required=True, help="mapp där <Namn>.Report skapas")
    ap.add_argument("--namn", help="rapportens mappnamn (standard: från titeln)")
    ap.add_argument("--tema", help="rapporttema (.json) från pbi_tema.py; utan --tema görs temat av specifikationens profil eller uttryck")
    ap.add_argument("--utan-tema", action="store_true", help="registrera inget anpassat tema")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--modell", help="relativ sökväg från rapportmappen till <Modell>.SemanticModel (byPath)")
    g.add_argument("--anslutning", help="anslutningssträng till en publicerad semantisk modell (byConnection)")
    ap.add_argument("--zip", action="store_true", help="packa också mappen som <Namn>.Report.zip (för nedladdning från en sandlåda)")
    a = ap.parse_args(argv)

    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    errors, warns = rs.review(spec)
    if errors:
        for x in errors:
            print(f"FEL: {x}")
        print("Rätta specifikationen (kör rapportskiss.py) innan skelettet skrivs.")
        return 1
    name = a.namn or safe_name(spec.get("titel", "Rapport")).replace("-", "_")[:40]
    model = a.modell or f"../{name}.SemanticModel"
    if not a.modell and not a.anslutning:
        print(f"OBS: ingen modell angiven – definition.pbir pekar på '{model}'. Spara din semantiska modell som PBIP med det namnet "
              "eller kör om med --modell/--anslutning.")
    if "/" in model and model.startswith("/"):
        print("FEL: byPath måste vara en relativ sökväg (absoluta sökvägar stöds inte).")
        return 1
    theme, theme_file = None, None
    if a.tema:
        theme = json.loads(Path(a.tema).read_text(encoding="utf-8"))
        theme_file = safe_name(Path(a.tema).stem) + ".json"
    elif not a.utan_tema and (spec.get("profil") or spec.get("uttryck")):
        import pbi_tema  # noqa: E402
        profile = None
        if spec.get("profil"):
            pp = Path(spec["profil"])
            profile = rs.ad.load_profile(pp if pp.is_absolute() else Path(a.spec).resolve().parent / pp)
        theme, notes = pbi_tema.build_theme(spec.get("uttryck", "institutionell"), profile, {})
        theme_file = safe_name(theme["name"])[:40] + ".json"
        errs = pbi_tema.structural_errors(theme)
        if errs:
            for x in errs:
                print(f"FEL i temat: {x}")
            return 1
        print(f"Tema '{theme['name']}' gjort av specifikationens {'profil' if profile else 'uttryck'}.")
    files = build(spec, theme, theme_file, model, a.anslutning)
    root = Path(a.ut) / f"{name}.Report"
    if root.exists() and any(root.iterdir()):
        print(f"FEL: {root} finns redan och är inte tom – välj en annan utmapp (skriptet skriver inte över).")
        return 1
    for rel, obj in files.items():
        write_json(root / rel, obj)
    if a.zip:
        zpath = Path(a.ut) / f"{name}.Report.zip"
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for rel in files:
                z.write(root / rel, f"{name}.Report/{rel}")
        print(f"Skrev {zpath}")
    n_vis = sum(1 for k in files if k.endswith("visual.json"))
    print("EXPERIMENTELLT PBIR-skelett – öppna definition.pbir i Power BI Desktop och kontrollera innan användning.")
    print(f"Skrev {root}: {len(spec.get('sidor', []))} sidor, {n_vis} platshållare med alt-text och tabbordning"
          + (f", tema {theme_file}" if theme_file else "") + ".")
    for x in warns:
        print(f"VARNING: {x}")
    print("Kvar att göra i Power BI Desktop: ersätt platshållarna med visuella element bundna till måtten, dölj dekor i tabbordningen, "
          "kontrollera alt-texter och kör tillgänglighetskontroll.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

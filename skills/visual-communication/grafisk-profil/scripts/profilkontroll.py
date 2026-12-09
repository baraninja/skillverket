#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Kontrollera en PowerPoint-, Word- eller SVG-fil mot en grafisk profil.

Del av Skillverkets skill grafisk-profil. Licens Apache-2.0.

Kontrollerar:
  - färger som används men inte finns i profilen (med tolerans för nästan lika färger)
  - typsnitt som inte finns i profilen (rubrik, brödtext eller reserv)
  - temat i pptx/docx (temafärger och temateckensnitt)
  - punkter som inte kan kontrolleras automatiskt (logotyp, frizon, bildspråk, ton) listas för manuell kontroll

Exempel:
  python profilkontroll.py presentation.pptx --profil examples/exempelkommun-profil.json
  python profilkontroll.py rapport.docx --profil profil.json --tolerans 8 --json

Endast Pythons standardbibliotek (zipfile, xml). Inga nätverksanrop. Filen ändras inte.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from skillverket_design import diverging, hex_to_rgb, sequential  # noqa: E402

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
NEUTRAL_OK = {"#FFFFFF", "#000000"}
CSS_NAMED = {"white": "#FFFFFF", "black": "#000000", "red": "#FF0000", "green": "#008000", "blue": "#0000FF",
             "yellow": "#FFFF00", "gray": "#808080", "grey": "#808080", "orange": "#FFA500", "purple": "#800080"}
GENERIC_FONTS = {"serif", "sans-serif", "monospace", "system-ui", "cursive", "inherit", "initial"}


def load_profile(path):
    try:
        p = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"FEL: kan inte läsa profilen ({e})")
    return p


def allowed_colors(p: dict) -> dict[str, str]:
    """Alla färger profilen tillåter, med namn: {HEX: namn}."""
    out = {}
    for k, v in (p.get("colors") or {}).items():
        if isinstance(v, str) and v.startswith("#"):
            out[v.upper()] = f"colors.{k}"
    for i, v in enumerate(p.get("palette") or []):
        out.setdefault(v.upper(), f"palette[{i}]")
    base = p.get("sequential_base") or (p.get("colors") or {}).get("primary")
    if base:
        for n in (5, 7):
            for i, v in enumerate(sequential(n, base)):
                out.setdefault(v.upper(), f"sekventiell skala {i + 1}/{n}")
    d = p.get("diverging")
    if d:
        for i, v in enumerate(diverging(7, d["low"], d["high"], d["mid"])):
            out.setdefault(v.upper(), f"divergerande skala {i + 1}/7")
        for k, v in d.items():
            out.setdefault(v.upper(), f"diverging.{k}")
    for k, v in (p.get("charts") or {}).items():
        if isinstance(v, str) and v.startswith("#"):
            out.setdefault(v.upper(), f"charts.{k}")
    for v in NEUTRAL_OK:
        out.setdefault(v, "neutral (vit/svart)")
    return out


def allowed_fonts(p: dict) -> set[str]:
    f = p.get("fonts") or {}
    out = {f.get("heading"), f.get("body")}
    for lst in (f.get("fallbacks") or {}).values():
        out.update(lst)
    for key in ("web", "web_heading"):
        for part in (f.get(key) or "").split(","):
            out.add(part.strip().strip("'\""))
    return {x.lower() for x in out if x}


def nearest(hexv: str, allowed: dict[str, str]) -> tuple[str, float]:
    r = hex_to_rgb(hexv)
    best, dist = None, 1e9
    for a in allowed:
        d = math.dist(r, hex_to_rgb(a)) / math.sqrt(3)
        if d < dist:
            best, dist = a, d
    return best, dist


# ------------------------------------------------------------------ insamling per filtyp

def collect_ooxml(path: Path, kind: str):
    """Returnerar (färger {hex: set(platser)}, typsnitt {namn: set(platser)}, tema {...})."""
    colors, fonts = defaultdict(set), defaultdict(set)
    theme = {"colors": {}, "major": None, "minor": None}
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        for n in names:
            if "theme/theme" in n and n.endswith(".xml"):
                root = ET.fromstring(z.read(n))
                cs = root.find(f".//{A}clrScheme")
                if cs is not None:
                    for el in cs:
                        tag = el.tag.replace(A, "")
                        c = el.find(f"{A}srgbClr")
                        s = el.find(f"{A}sysClr")
                        val = c.get("val") if c is not None else (s.get("lastClr") if s is not None else None)
                        if val:
                            theme["colors"][tag] = "#" + val.upper()
                maj = root.find(f".//{A}majorFont/{A}latin")
                mnr = root.find(f".//{A}minorFont/{A}latin")
                theme["major"] = maj.get("typeface") if maj is not None else None
                theme["minor"] = mnr.get("typeface") if mnr is not None else None
                break
        used_styles = _used_docx_styles(z, names) if kind == "docx" else None
        for n in names:
            if not n.endswith(".xml") or "theme/" in n:
                continue
            if kind == "pptx" and not re.match(r"ppt/(slides|slideLayouts|slideMasters|charts|notesSlides)/", n):
                continue
            if kind == "docx" and not re.match(r"word/(document|styles|header\d*|footer\d*|footnotes|endnotes|charts/.*)\.xml", n):
                continue
            label = _label(n)
            root = ET.fromstring(z.read(n))
            if n == "word/styles.xml":
                # Bara formatmallar som faktiskt används (och deras basmallar) samt dokumentets standardvärden.
                elems = [root.find(f"{W}docDefaults")] + [
                    st for st in root.findall(f"{W}style") if st.get(f"{W}styleId") in used_styles]
                iterator = (el for e in elems if e is not None for el in e.iter())
            else:
                iterator = root.iter()
            for el in iterator:
                tag = el.tag
                if tag == f"{A}srgbClr" and el.get("val"):
                    colors["#" + el.get("val").upper()].add(label)
                elif tag == f"{A}latin" and el.get("typeface"):
                    fonts[el.get("typeface")].add(label)
                elif tag in (f"{W}color",) and el.get(f"{W}val") not in (None, "auto"):
                    colors["#" + el.get(f"{W}val").upper()].add(label)
                elif tag == f"{W}shd" and el.get(f"{W}fill") not in (None, "auto"):
                    colors["#" + el.get(f"{W}fill").upper()].add(label)
                elif tag == f"{W}rFonts":
                    for attr in ("ascii", "hAnsi"):
                        v = el.get(f"{W}{attr}")
                        if v:
                            fonts[v].add(label)
    resolved = {}
    for f, where in fonts.items():
        if f.startswith("+mj"):
            f = theme["major"] or f
        elif f.startswith("+mn"):
            f = theme["minor"] or f
        resolved.setdefault(f, set()).update(where)
    return colors, resolved, theme


def _used_docx_styles(z, names) -> set[str]:
    """Formatmallar som används i dokumentet, sidhuvuden och sidfötter, inklusive basedOn-kedjan."""
    used = {"Normal"}
    for n in names:
        if re.match(r"word/(document|header\d*|footer\d*|footnotes|endnotes)\.xml", n):
            root = ET.fromstring(z.read(n))
            for el in root.iter():
                if el.tag in (f"{W}pStyle", f"{W}rStyle", f"{W}tblStyle") and el.get(f"{W}val"):
                    used.add(el.get(f"{W}val"))
    if "word/styles.xml" in names:
        root = ET.fromstring(z.read("word/styles.xml"))
        based = {}
        for st in root.findall(f"{W}style"):
            b = st.find(f"{W}basedOn")
            lk = st.find(f"{W}link")
            based[st.get(f"{W}styleId")] = [x.get(f"{W}val") for x in (b, lk) if x is not None]
        stack = list(used)
        while stack:
            for parent in based.get(stack.pop(), []):
                if parent not in used:
                    used.add(parent)
                    stack.append(parent)
    return used


def _label(n: str) -> str:
    m = re.match(r"ppt/slides/slide(\d+)\.xml", n)
    if m:
        return f"bild {m.group(1)}"
    m = re.match(r"ppt/(slideLayouts|slideMasters)/\w+?(\d+)\.xml", n)
    if m:
        return ("layout " if m.group(1) == "slideLayouts" else "bakgrund ") + m.group(2)
    return n.split("/")[-1].replace(".xml", "")


def collect_svg(path: Path):
    colors, fonts = defaultdict(set), defaultdict(set)
    text = path.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b", text):
        h = m.group(1)
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        colors["#" + h.upper()].add("svg")
    for m in re.finditer(r"rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)", text):
        colors["#{:02X}{:02X}{:02X}".format(*map(int, m.groups()))].add("svg")
    for m in re.finditer(r"(?:fill|stroke|color|stop-color)\s*[:=]\s*\"?([a-z]+)", text):
        if m.group(1) in CSS_NAMED:
            colors[CSS_NAMED[m.group(1)]].add("svg (namngiven färg)")
    for m in re.finditer(r"font-family\s*[:=]\s*[\"']?([^;\"'>]+)", text):
        for part in m.group(1).split(","):
            name = part.strip().strip("'\"")
            if name and name.lower() not in GENERIC_FONTS and not name.startswith("var("):
                fonts[name].add("svg")
    return colors, fonts, None


# ------------------------------------------------------------------ rapport

def check(path: Path, profile: dict, tol: float):
    kind = path.suffix.lower().lstrip(".")
    if kind in {"pptx", "potx", "docx", "dotx"}:
        colors, fonts, theme = collect_ooxml(path, "pptx" if kind.startswith("p") else "docx")
    elif kind == "svg":
        colors, fonts, theme = collect_svg(path)
    else:
        sys.exit("FEL: filtypen stöds inte. Använd .pptx, .potx, .docx, .dotx eller .svg.")
    allowed = allowed_colors(profile)
    afonts = allowed_fonts(profile)
    res = {"fil": str(path), "profil": profile.get("name"), "farger_ok": [], "farger_nara": [], "farger_utanfor": [],
           "typsnitt_ok": [], "typsnitt_utanfor": [], "tema": [], "manuellt": []}
    for hexv, where in sorted(colors.items()):
        if hexv in allowed:
            res["farger_ok"].append({"farg": hexv, "profil": allowed[hexv], "var": sorted(where)})
            continue
        near, d = nearest(hexv, allowed)
        entry = {"farg": hexv, "narmast": near, "profil": allowed.get(near), "avstand": round(d, 1), "var": sorted(where)[:8]}
        (res["farger_nara"] if d <= tol else res["farger_utanfor"]).append(entry)
    for f, where in sorted(fonts.items()):
        (res["typsnitt_ok"] if f.lower() in afonts else res["typsnitt_utanfor"]).append({"typsnitt": f, "var": sorted(where)[:8]})
    if theme and theme["colors"]:
        for k, v in theme["colors"].items():
            if v not in allowed and nearest(v, allowed)[1] > tol:
                res["tema"].append(f"Temafärg {k} = {v} finns inte i profilen.")
        for role, f in (("rubriker", theme["major"]), ("brödtext", theme["minor"])):
            if f and f.lower() not in afonts:
                res["tema"].append(f"Temateckensnitt för {role} = {f} finns inte i profilen.")
    logo = profile.get("logo") or {}
    res["manuellt"] = [
        f"Logotyp: placering ({logo.get('placement', 'enligt manual')}) – kan inte kontrolleras automatiskt.",
        f"Frizon runt logotypen ({logo.get('clear_space', 'enligt manual')}) – kontrollera visuellt.",
        "Att logotypfilen är organisationens egen, aktuella och inte förvrängd.",
        "Bildspråk och fotografier enligt manualen.",
        "Tonalitet och klarspråk i texten (se profilens tone).",
        "Att färg aldrig är enda bäraren av information (mönster, etiketter, text).",
    ]
    return res


def print_report(res: dict):
    print(f"Profilkontroll: {res['fil']} mot profilen {res['profil']}")
    print(f"\nFärger i profilen: {len(res['farger_ok'])}")
    for e in res["farger_ok"]:
        print(f"  OK       {e['farg']}  {e['profil']}")
    for e in res["farger_nara"]:
        print(f"  NÄRA     {e['farg']}  liknar {e['narmast']} ({e['profil']}, avstånd {e['avstand']}) – byt till exakt värde. "
              f"[{', '.join(e['var'])}]")
    for e in res["farger_utanfor"]:
        print(f"  UTANFÖR  {e['farg']}  närmast {e['narmast']} ({e['profil']}, avstånd {e['avstand']}) [{', '.join(e['var'])}]")
    print(f"\nTypsnitt i profilen: {', '.join(e['typsnitt'] for e in res['typsnitt_ok']) or '–'}")
    for e in res["typsnitt_utanfor"]:
        print(f"  UTANFÖR  {e['typsnitt']} [{', '.join(e['var'])}]")
    if res["tema"]:
        print("\nTema:")
        for t in res["tema"]:
            print(f"  VARNING  {t}")
    print("\nKontrollera manuellt:")
    for m in res["manuellt"]:
        print(f"  [ ] {m}")
    n = len(res["farger_utanfor"]) + len(res["typsnitt_utanfor"]) + len(res["tema"])
    print(f"\n{n} avvikelser, {len(res['farger_nara'])} nästan rätta färger.")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Kontrollera färger och typsnitt i en pptx-, docx- eller svg-fil mot en grafisk profil.")
    ap.add_argument("fil", help="Filen som ska kontrolleras (.pptx, .potx, .docx, .dotx eller .svg).")
    ap.add_argument("--profil", required=True, help="Grafisk profil i JSON.")
    ap.add_argument("--tolerans", type=float, default=6.0,
                    help="Största färgavstånd (0–255, RGB) som räknas som nästan samma färg. Standard 6.")
    ap.add_argument("--json", action="store_true", help="Skriv resultatet som JSON.")
    args = ap.parse_args(argv)
    path = Path(args.fil)
    if not path.exists():
        sys.exit(f"FEL: hittar inte {path}")
    res = check(path, load_profile(args.profil), args.tolerans)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print_report(res)
    return 1 if (res["farger_utanfor"] or res["typsnitt_utanfor"] or res["tema"]) else 0


if __name__ == "__main__":
    sys.exit(main())

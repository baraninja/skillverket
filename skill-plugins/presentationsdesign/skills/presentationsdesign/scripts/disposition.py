#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Gör om en disposition eller rapport i Markdown till ett utkast till presentationsspecifikation (JSON).

Utkastet är en startpunkt för bygg_presentation.py – inte en färdig presentation. Skriptet
- gör # till titelbild, ## till avsnittsbilder (med länkad dagordning) och ### till innehållsbilder,
- tar punktlistor som punkter, tabeller som tabellbilder och löptext som talarmanus,
- markerar rubriker som ser ut som ämnesrubriker ("Bakgrund", "Ekonomi") så att de skrivs om
  till budskapsrubriker, och bilder med för mycket text så att de delas.

Användning:
    python disposition.py rapport.md --out spec.json [--uttryck institutionell] [--sidfot "..."]

Endast Pythons standardbibliotek. Skillverket, licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

TOPIC_WORDS = {"bakgrund", "inledning", "syfte", "ekonomi", "resultat", "analys", "sammanfattning", "metod",
               "slutsatser", "förslag", "nuläge", "övrigt", "diskussion", "uppdraget", "konsekvenser", "risker"}
VERB_HINT = re.compile(r"\b(är|blir|har|ökar|minskar|behöver|kräver|ger|leder|visar|måste|kan|ska|bör|växer|"
                       r"sjunker|står|når|saknas|räcker|kostar|sparar|innebär|påverkar)\b", re.I)


def slug(text: str) -> str:
    s = unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40] or "avsnitt"


def is_topic_heading(h: str) -> bool:
    words = h.split()
    return len(words) <= 3 or h.lower().strip(" .:") in TOPIC_WORDS or not VERB_HINT.search(h)


def parse_table(lines: list[str]) -> tuple[list[str], list[list[str]]]:
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    return rows[0], rows[1:]


def convert(md: str, uttryck: str, sidfot: str | None) -> tuple[dict, list[str]]:
    notes: list[str] = []
    spec: dict = {"titel": "", "uttryck": uttryck, "motion": "ingen", "bilder": []}
    if sidfot:
        spec["sidfot"] = sidfot
    slides = spec["bilder"]
    cur: dict | None = None
    sections: list[tuple[str, str]] = []
    table_buf: list[str] = []
    n_section = 0

    def flush_table():
        nonlocal table_buf
        if table_buf and cur is not None:
            cols, rows = parse_table(table_buf)
            slides.append({"layout": "tabell", "rubrik": cur.get("rubrik", "Tabell"), "kolumner": cols, "rader": rows,
                           "kalla": "ANGE KÄLLA", "_att_gora": "Kontrollera rubrik och källa för tabellen."})
        table_buf = []

    for raw in md.splitlines():
        line = raw.rstrip()
        if line.strip().startswith("|"):
            table_buf.append(line)
            continue
        flush_table()
        m = re.match(r"^(#{1,3})\s+(.*)", line)
        if m:
            level, text = len(m.group(1)), m.group(2).strip()
            if level == 1:
                spec["titel"] = text
                cur = {"layout": "titel", "rubrik": text, "underrubrik": "", "datum": ""}
                slides.append(cur)
            elif level == 2:
                n_section += 1
                sid = slug(text)
                sections.append((text, sid))
                cur = {"layout": "avsnitt", "id": sid, "nummer": f"{n_section:02d}", "rubrik": text}
                slides.append(cur)
            else:
                cur = {"layout": "punkter", "rubrik": text, "punkter": []}
                if is_topic_heading(text):
                    cur["_att_gora"] = "Ämnesrubrik – skriv om till en budskapsrubrik (en hel mening med slutsatsen)."
                slides.append(cur)
            continue
        if cur is None or not line.strip():
            continue
        b = re.match(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)", line)
        if b and cur.get("layout") == "punkter":
            cur["punkter"].append(b.group(1).strip())
        elif cur.get("layout") == "titel" and not cur["underrubrik"]:
            cur["underrubrik"] = line.strip()
        elif cur.get("layout") == "avsnitt" and "ingress" not in cur:
            cur["ingress"] = line.strip()
        else:
            cur.setdefault("anteckningar", "")
            cur["anteckningar"] = (cur["anteckningar"] + " " + line.strip()).strip()
    flush_table()

    for s in slides:
        if s.get("layout") == "punkter":
            if not s["punkter"]:
                s["punkter"] = ["SKRIV 2–5 KORTA PUNKTER (eller välj en visuell layout)"]
                s["_att_gora"] = (s.get("_att_gora", "") + " Bilden saknar punkter – välj layout (diagram, process, "
                                  "kort, stort-tal) utifrån talarmanuset.").strip()
            if len(s["punkter"]) > 6 or sum(len(p.split()) for p in s["punkter"]) > 60:
                s["_att_gora"] = (s.get("_att_gora", "") + " För mycket text – dela bilden eller flytta detaljer till "
                                  "talarmanus.").strip()
    if sections:
        idx = 1 if slides and slides[0].get("layout") == "titel" else 0
        slides.insert(idx, {"layout": "agenda", "rubrik": "Dagordning",
                            "punkter": [{"text": t, "mal": sid} for t, sid in sections[:7]]})
    slides.append({"layout": "sammanfattning", "rubrik": "Sammanfattning",
                   "budskap": ["SKRIV HUVUDBUDSKAP 1", "SKRIV HUVUDBUDSKAP 2", "SKRIV HUVUDBUDSKAP 3"],
                   "_att_gora": "Fyll i de 2–4 viktigaste budskapen – samma som rubrikerna berättar i följd."})
    todo = sum(1 for s in slides if "_att_gora" in s)
    notes.append(f"{len(slides)} bilder skapade, {len(sections)} avsnitt, {todo} bilder markerade med '_att_gora'.")
    return spec, notes


def main(argv=None):
    ap = argparse.ArgumentParser(description="Gör om en Markdown-disposition till ett utkast till presentationsspecifikation.")
    ap.add_argument("markdown", help="Markdown-fil (# titel, ## avsnitt, ### bild)")
    ap.add_argument("--out", required=True, help="utfil (.json)")
    ap.add_argument("--uttryck", default="institutionell", help="designuttryck (standard: institutionell)")
    ap.add_argument("--sidfot", help="sidfotstext på alla bilder")
    a = ap.parse_args(argv)
    try:
        md = Path(a.markdown).read_text(encoding="utf-8")
    except OSError as e:
        sys.exit(f"Fel: kan inte läsa {a.markdown}: {e}")
    spec, notes = convert(md, a.uttryck, a.sidfot)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Klart: {out}")
    for n in notes:
        print(n)
    print("Nästa steg: skriv om markerade rubriker till budskapsrubriker, välj layouter och kör bygg_presentation.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

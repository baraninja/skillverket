#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Analyserar en befintlig PowerPoint-presentation (.pptx) och föreslår förbättringar i prioritetsordning.

Per bild: antal ord och textmängd, minsta teckenstorlek (ärvd storlek och autopassning räknas in),
antal typsnitt och textfärger, former utanför bilden, överlappande textrutor, bilder och diagram
utan alt-text, saknade eller dubblerade rubriker, låg kontrast (WCAG 2.2, explicita färger och
temafärger löses upp), punktdjup, läsordning, kvarlämnad malltext, dolda bilder och talaranteckningar.

Användning:
    python analysera_pptx.py deck.pptx --json analys.json --md analys.md
    python analysera_pptx.py deck.pptx --md analys.md --spec-utkast forbattring.json

--spec-utkast skriver ett utkast i presentationsdesigns specifikationsformat (rubriker, punkter,
tabeller, diagramdata och talarmanus) som kan skrivas om och byggas om med bygg_presentation.py.

Kräver python-pptx (finns i Microsoft 365 Copilots kodmiljö). Inga nätverksanrop.
Skillverket, licens Apache-2.0.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for _p in HERE.parents:
    if (_p / "shared" / "scripts" / "skillverket_design.py").exists():
        sys.path.append(str(_p / "shared" / "scripts"))
        break
try:
    from skillverket_design import contrast_ratio, mix
except ImportError:  # pragma: no cover
    sys.exit("Fel: skillverket_design.py saknas. Den ska ligga i samma mapp som skriptet (scripts/).")
try:
    from lxml import etree
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE, PP_PLACEHOLDER
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    from pptx.oxml.ns import qn
    from pptx.util import Emu
except ImportError:  # pragma: no cover
    sys.exit("Fel: python-pptx saknas. Installera med 'pip install python-pptx'.")

EMU_IN = 914400
TEMPLATE_TEXT = re.compile(r"(klicka (här )?för att lägga till|click to add|lorem ipsum|\[infoga|\binsert\b|xxx|TODO)", re.I)
TITLE_TYPES = {PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE, PP_PLACEHOLDER.VERTICAL_TITLE}
FOOTER_TYPES = {PP_PLACEHOLDER.FOOTER, PP_PLACEHOLDER.SLIDE_NUMBER, PP_PLACEHOLDER.DATE}
FOOTER_NAMES = re.compile(r"(källa|sidfot|footer|bildnummer|slide number|datum|date)", re.I)
TOPIC_WORDS = {"bakgrund", "inledning", "syfte", "ekonomi", "resultat", "analys", "sammanfattning", "metod",
               "slutsatser", "förslag", "nuläge", "övrigt", "diskussion", "agenda", "frågor", "tack", "status",
               "lägesrapport", "uppföljning", "konsekvenser", "risker", "tidplan"}
FILENAME_ALT = re.compile(r"(^(image|bild|picture|grafik)\s*\d*$|\.(png|jpe?g|gif|bmp|emf|wmf|svg|tiff?)$)", re.I)
SCHEME_MAP = {"bg1": "lt1", "tx1": "dk1", "bg2": "lt2", "tx2": "dk2"}

PRIO_TEXT = {1: "Prioritet 1 – åtgärda före användning (tillgänglighet och fel)",
             2: "Prioritet 2 – läsbarhet och struktur",
             3: "Prioritet 3 – enhetlighet och form"}


class Theme:
    """Temafärger och temats typsnitt från mallens tema."""

    def __init__(self, prs):
        self.colors: dict[str, str] = {}
        self.major = self.minor = None
        try:
            part = prs.slide_master.part.part_related_by(RT.THEME)
            root = etree.fromstring(part.blob)
            a = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
            cs = root.find(f".//{a}clrScheme")
            for el in cs:
                tag = etree.QName(el).localname
                c = el.find(f"{a}srgbClr")
                s = el.find(f"{a}sysClr")
                if c is not None:
                    self.colors[tag] = "#" + c.get("val")
                elif s is not None:
                    self.colors[tag] = "#" + (s.get("lastClr") or ("000000" if tag.startswith("dk") else "FFFFFF"))
            fs = root.find(f".//{a}fontScheme")
            self.major = fs.find(f"{a}majorFont/{a}latin").get("typeface")
            self.minor = fs.find(f"{a}minorFont/{a}latin").get("typeface")
        except Exception:  # noqa: BLE001 – tema saknas eller avviker
            pass

    def scheme(self, name: str) -> str | None:
        return self.colors.get(SCHEME_MAP.get(name, name))

    def font(self, face: str | None) -> str | None:
        if face in ("+mj-lt", "+mj-ea"):
            return self.major
        if face in ("+mn-lt", "+mn-ea"):
            return self.minor
        return face


def color_of(el, theme: Theme) -> str | None:
    """Färg ur ett element med a:solidFill (srgbClr, schemeClr eller sysClr). lumMod/lumOff tillämpas grovt."""
    if el is None:
        return None
    fill = el if etree.QName(el).localname == "solidFill" else el.find(qn("a:solidFill"))
    if fill is None:
        return None
    for child in fill:
        tag = etree.QName(child).localname
        base = None
        if tag == "srgbClr":
            base = "#" + child.get("val")
        elif tag == "schemeClr":
            base = theme.scheme(child.get("val"))
        elif tag == "sysClr":
            base = "#" + (child.get("lastClr") or "000000")
        elif tag == "prstClr":
            base = {"black": "#000000", "white": "#FFFFFF", "red": "#FF0000"}.get(child.get("val"))
        if base:
            mod = child.find(qn("a:lumMod"))
            off = child.find(qn("a:lumOff"))
            if mod is not None or off is not None:
                m = int(mod.get("val")) / 100000 if mod is not None else 1
                o = int(off.get("val")) / 100000 if off is not None else 0
                base = mix("#000000", base, m) if o == 0 else mix(mix("#000000", base, m), "#FFFFFF", o)
            return base.upper()
    return None


def background(obj, theme: Theme) -> str | None:
    bg = obj._element.find(qn("p:cSld") + "/" + qn("p:bg"))
    if bg is None:
        return None
    pr = bg.find(qn("p:bgPr"))
    if pr is not None:
        return color_of(pr, theme)
    ref = bg.find(qn("p:bgRef"))
    if ref is not None:
        for child in ref:
            if etree.QName(child).localname == "schemeClr":
                return theme.scheme(child.get("val"))
            if etree.QName(child).localname == "srgbClr":
                return "#" + child.get("val")
    return None


def slide_bg(slide, theme: Theme) -> str:
    return (background(slide, theme) or background(slide.slide_layout, theme)
            or background(slide.slide_layout.slide_master, theme) or theme.scheme("bg1") or "#FFFFFF")


def shape_fill(shape, theme: Theme) -> str | None:
    spPr = shape._element.find(qn("p:spPr"))
    if spPr is None:
        return None
    c = color_of(spPr, theme)
    if c:
        return c
    if spPr.find(qn("a:noFill")) is not None:
        return None
    style = shape._element.find(qn("p:style"))
    if style is not None and shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
        ref = style.find(qn("a:fillRef"))
        if ref is not None and ref.get("idx") not in (None, "0"):
            for child in ref:
                if etree.QName(child).localname == "schemeClr":
                    return theme.scheme(child.get("val"))
    return None


def inherited_size(shape, level: int, slide) -> float | None:
    """Teckenstorlek för en platshållare via layout, mall och mallens textformat (punkter)."""
    def lst_size(el, lvl):
        if el is None:
            return None
        lst = el.find(".//" + qn("a:lstStyle"))
        if lst is not None:
            p = lst.find(qn(f"a:lvl{lvl + 1}pPr"))
            if p is not None:
                d = p.find(qn("a:defRPr"))
                if d is not None and d.get("sz"):
                    return int(d.get("sz")) / 100
        return None

    v = lst_size(shape._element, level)
    if v:
        return v
    if not shape.is_placeholder:
        master = slide.slide_layout.slide_master._element
        other = master.find(".//" + qn("p:otherStyle"))
        p = other.find(qn(f"a:lvl{level + 1}pPr")) if other is not None else None
        d = p.find(qn("a:defRPr")) if p is not None else None
        return int(d.get("sz")) / 100 if d is not None and d.get("sz") else 18.0
    idx = shape.placeholder_format.idx
    ptype = shape.placeholder_format.type
    for holder in (slide.slide_layout, slide.slide_layout.slide_master):
        for ph in holder.placeholders:
            if ph.placeholder_format.idx == idx or ph.placeholder_format.type == ptype:
                v = lst_size(ph._element, level)
                if v:
                    return v
                for r in ph._element.iter(qn("a:rPr")):
                    if r.get("sz"):
                        return int(r.get("sz")) / 100
                break
    master = slide.slide_layout.slide_master._element
    style = master.find(".//" + qn("p:titleStyle" if ptype in TITLE_TYPES else "p:bodyStyle"))
    if style is not None:
        p = style.find(qn(f"a:lvl{level + 1}pPr"))
        d = p.find(qn("a:defRPr")) if p is not None else None
        if d is not None and d.get("sz"):
            return int(d.get("sz")) / 100
    return None


def box(shape):
    return (shape.left or 0, shape.top or 0, (shape.left or 0) + (shape.width or 0), (shape.top or 0) + (shape.height or 0))


def overlap_ratio(a, b) -> float:
    ax0, ay0, ax1, ay1 = box(a)
    bx0, by0, bx1, by1 = box(b)
    ox, oy = min(ax1, bx1) - max(ax0, bx0), min(ay1, by1) - max(ay0, by0)
    if ox <= 0 or oy <= 0:
        return 0.0
    smaller = min((ax1 - ax0) * (ay1 - ay0), (bx1 - bx0) * (by1 - by0)) or 1
    return ox * oy / smaller


def iter_shapes(shapes):
    for s in shapes:
        if s.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from iter_shapes(s.shapes)
        else:
            yield s


def is_decorative(shape) -> bool:
    return b"decorative" in etree.tostring(shape._element.find(".//" + qn("p:cNvPr")))


def analyse(path: Path) -> dict:
    prs = Presentation(str(path))
    theme = Theme(prs)
    sw, sh = prs.slide_width, prs.slide_height
    ratio = round(sw / sh, 2)
    slides_out = []
    all_fonts: Counter = Counter()
    all_colors: Counter = Counter()
    titles: Counter = Counter()
    for nr, slide in enumerate(prs.slides, start=1):
        issues: list[dict] = []

        def add(prio, kod, text, atgard):
            issues.append({"prioritet": prio, "kod": kod, "problem": text, "atgard": atgard})

        bg = slide_bg(slide, theme)
        words = 0
        min_pt = None
        min_where = ""
        fonts: Counter = Counter()
        colors: Counter = Counter()
        max_level = 0
        low_contrast = []
        text_shapes = []
        title_shape = None
        bullets = 0
        autofit = False
        for shape in iter_shapes(slide.shapes):
            is_ph = shape.is_placeholder
            ptype = shape.placeholder_format.type if is_ph else None
            if ptype in TITLE_TYPES:
                title_shape = shape
            # utanför bilden
            if shape.width is not None and shape.left is not None:
                x0, y0, x1, y1 = box(shape)
                if x0 < -EMU_IN * 0.02 or y0 < -EMU_IN * 0.02 or x1 > sw + EMU_IN * 0.02 or y1 > sh + EMU_IN * 0.02:
                    add(1, "utanfor", f"'{shape.name}' ligger helt eller delvis utanför bilden.",
                        "Flytta in formen eller ta bort den (forbattra_pptx.py flyttar in den automatiskt).")
            # alt-text
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE or shape._element.tag == qn("p:pic"):
                descr = shape._element.find(".//" + qn("p:cNvPr")).get("descr", "").strip()
                if (not descr or FILENAME_ALT.search(descr)) and not is_decorative(shape):
                    what = "saknar alt-text" if not descr else f"har bara ett filnamn som alt-text ('{descr}')"
                    add(1, "alt-text", f"Bilden '{shape.name}' {what}.",
                        "Skriv en alt-text som säger vad bilden visar och varför den finns, eller markera den som dekorativ.")
            if getattr(shape, "has_chart", False):
                descr = shape._element.find(".//" + qn("p:cNvPr")).get("descr", "").strip()
                if not descr:
                    add(1, "alt-text", f"Diagrammet '{shape.name}' saknar alt-text.",
                        "Skriv en alt-text med diagrammets budskap och de viktigaste värdena, eller lägg datatabell i bilaga.")
            if not shape.has_text_frame or not shape.text_frame.text.strip():
                continue
            if ptype in FOOTER_TYPES:
                continue
            footerish = bool(FOOTER_NAMES.search(shape.name or "")) or (shape.top or 0) > sh * 0.9
            text_shapes.append(shape)
            tf = shape.text_frame
            body_pr = tf._txBody.find(qn("a:bodyPr"))
            scale = 1.0
            na = body_pr.find(qn("a:normAutofit")) if body_pr is not None else None
            if na is not None and na.get("fontScale"):
                scale = int(na.get("fontScale")) / 100000
                if scale < 0.95:
                    autofit = True
            fill = shape_fill(shape, theme) or bg
            for p in tf.paragraphs:
                ptxt = "".join(r.text for r in p.runs).strip()
                if not ptxt:
                    continue
                words += len(ptxt.split())
                if TEMPLATE_TEXT.search(ptxt):
                    add(1, "malltext", f"Kvarlämnad malltext: '{ptxt[:50]}'.", "Ta bort eller ersätt texten.")
                lvl = p.level
                if ptype not in TITLE_TYPES:
                    max_level = max(max_level, lvl)
                    if lvl > 0 or p._p.find(".//" + qn("a:buChar")) is not None or is_ph and ptype in {
                            PP_PLACEHOLDER.BODY, PP_PLACEHOLDER.OBJECT}:
                        bullets += 1
                for r in p.runs:
                    if not r.text.strip():
                        continue
                    size = r.font.size.pt if r.font.size is not None else None
                    if size is None:
                        epr = p._p.find(qn("a:pPr"))
                        d = epr.find(qn("a:defRPr")) if epr is not None else None
                        size = int(d.get("sz")) / 100 if d is not None and d.get("sz") else inherited_size(shape, lvl, slide)
                    if size:
                        eff = round(size * scale, 1)
                        if not footerish and (min_pt is None or eff < min_pt):
                            min_pt, min_where = eff, shape.name
                        if footerish and eff < 10:
                            add(2, "liten-text", f"Sidfotstext i '{shape.name}' är {eff} pt.", "Använd minst 12 pt även i sidfot och källrad.")
                    face = theme.font(r.font.name) or (theme.major if ptype in TITLE_TYPES else theme.minor)
                    if face:
                        fonts[face] += 1
                    rpr = r._r.find(qn("a:rPr"))
                    col = color_of(rpr, theme) if rpr is not None else None
                    if col is None:
                        col = theme.scheme("tx1") or "#000000"
                    colors[col] += 1
                    ratio_c = contrast_ratio(col, fill)
                    big = (size or 18) * scale >= 18 or ((size or 18) * scale >= 14 and r.font.bold)
                    need = 3.0 if big else 4.5
                    if ratio_c < need:
                        low_contrast.append((r.text.strip()[:30], col, fill, ratio_c, need, shape.name))
        all_fonts.update(fonts)
        all_colors.update(colors)
        # rubrik
        ttext = title_shape.text_frame.text.strip() if title_shape is not None and title_shape.has_text_frame else ""
        if not ttext:
            add(1, "rubrik-saknas", "Bilden saknar rubrik i rubrikplatshållaren.",
                "Lägg till en rubrik (gärna en budskapsrubrik). Skärmläsare och dispositionsvyn använder den.")
        else:
            titles[ttext.lower()] += 1
            tw = len(ttext.split())
            if ttext.lower().strip(" .:") in TOPIC_WORDS or (tw <= 2 and nr > 1):
                add(2, "amnesrubrik", f"Rubriken '{ttext}' säger vad bilden handlar om men inte vad den visar.",
                    "Skriv om till en budskapsrubrik: en hel mening med slutsatsen (t.ex. 'Kostnaden ökade med 4 procent').")
            elif tw > 16:
                add(3, "lang-rubrik", f"Rubriken har {tw} ord.", "Korta rubriken till högst två rader (cirka 12 ord).")
        # textmängd
        if words > 100:
            add(1, "textmangd", f"{words} ord på bilden – för mycket för en presentationsbild.",
                "Dela bilden, flytta detaljer till talarmanus eller bilaga, eller gör om texten till en visuell form.")
        elif words > 60:
            add(2, "textmangd", f"{words} ord på bilden.", "Sikta på högst 40–60 ord. Flytta detaljer till talarmanus.")
        if bullets >= 7:
            add(2, "punktvagg", f"{bullets} punkter – en 'punktvägg'.",
                "Gör om till ett diagram, en process, en jämförelse eller kort med ikoner – eller dela bilden.")
        if max_level >= 2:
            add(2, "punktdjup", f"Punktlistan har {max_level + 1} nivåer.", "Använd högst två nivåer; gör undernivåer till egna bilder eller talarmanus.")
        if min_pt is not None and min_pt < 12:
            add(1, "liten-text", f"Minsta text är {min_pt} pt ('{min_where}').", "Höj till minst 18 pt för brödtext och 12 pt för källor; dela bilden om texten inte ryms.")
        elif min_pt is not None and min_pt < 18:
            add(2, "liten-text", f"Minsta text är {min_pt} pt ('{min_where}').", "Brödtext bör vara minst 18 pt när bilden visas på skärm i ett rum.")
        if autofit:
            add(2, "autopassning", "PowerPoint krymper texten automatiskt (Anpassa text) för att den ska få plats.",
                "Minska textmängden i stället för att krympa texten.")
        for txt, col, fill, rc, need, name in low_contrast[:3]:
            add(1, "kontrast", f"Låg kontrast {rc}:1 (krav {need}:1) för '{txt}' ({col} mot {fill}) i '{name}'.",
                "Byt textfärg eller bakgrund så att kontrasten når kravet (WCAG 2.2, 1.4.3).")
        if len(low_contrast) > 3:
            add(1, "kontrast", f"Ytterligare {len(low_contrast) - 3} textavsnitt med låg kontrast.", "Se över färgerna på hela bilden.")
        # överlapp
        for i in range(len(text_shapes)):
            for j in range(i + 1, len(text_shapes)):
                r_ = overlap_ratio(text_shapes[i], text_shapes[j])
                if r_ > 0.05:
                    add(2, "overlapp", f"Textrutorna '{text_shapes[i].name}' och '{text_shapes[j].name}' överlappar ({round(r_ * 100)} %).",
                        "Flytta isär rutorna eller slå ihop texten.")
        # läsordning
        if text_shapes:
            xml_order = [s.shape_id for s in text_shapes]
            if title_shape is not None and ttext and xml_order and xml_order[0] != title_shape.shape_id:
                add(2, "lasordning", "Rubriken läses inte först av skärmläsare (den ligger inte först i läsordningen).",
                    "Flytta rubriken först i Markeringsfönstret / Läsordning (Granska > Tillgänglighet).")
            visual = sorted(text_shapes, key=lambda s: (round((s.top or 0) / (EMU_IN * 0.5)), s.left or 0))
            inversions = sum(1 for a_ in range(len(visual)) for b_ in range(a_ + 1, len(visual))
                             if xml_order.index(visual[a_].shape_id) > xml_order.index(visual[b_].shape_id))
            if len(text_shapes) >= 3 and inversions > len(text_shapes) // 2:
                add(2, "lasordning", "Läsordningen följer inte bildens visuella ordning (uppifrån och ned, vänster till höger).",
                    "Kontrollera läsordningen i PowerPoint (Granska > Kontrollera tillgänglighet > Läsordning).")
        if len(fonts) > 2:
            add(3, "typsnitt", f"{len(fonts)} typsnitt på bilden: {', '.join(fonts)}.", "Använd högst två typsnitt (rubrik och brödtext) från mallen.")
        if len(colors) > 4:
            add(3, "farger", f"{len(colors)} textfärger på bilden.", "Begränsa till textfärg, dämpad färg och en accentfärg.")
        if slide._element.get("show") == "0":
            add(2, "dold", "Bilden är dold men följer med filen.", "Ta bort dolda bilder innan filen delas – de kan läsas av mottagaren.")
        notes = ""
        if slide.has_notes_slide:
            notes = slide.notes_slide.notes_text_frame.text.strip() if slide.notes_slide.notes_text_frame else ""
        slides_out.append({
            "bild": nr, "rubrik": ttext, "ord": words, "minsta_pt": min_pt, "typsnitt": dict(fonts),
            "textfarger": dict(colors), "punktnivaer": max_level + 1 if bullets else 0, "punkter": bullets,
            "anteckningar_ord": len(notes.split()), "bakgrund": bg, "problem": issues,
        })
    for t_, n_ in titles.items():
        if n_ > 1:
            nrs = [s["bild"] for s in slides_out if s["rubrik"].lower() == t_]
            for s in slides_out:
                if s["bild"] in nrs:
                    s["problem"].append({"prioritet": 3, "kod": "dubblerad-rubrik",
                                         "problem": f"Samma rubrik på bilderna {', '.join(map(str, nrs))}.",
                                         "atgard": "Ge varje bild en egen rubrik så att navigering och disposition fungerar."})
    deck_issues = []
    if len(all_fonts) > 3:
        deck_issues.append({"prioritet": 3, "kod": "typsnitt", "problem": f"{len(all_fonts)} typsnitt i presentationen: {', '.join(all_fonts)}.",
                            "atgard": "Använd mallens rubrik- och brödtypsnitt (forbattra_pptx.py --typsnitt kan ensa dem)."})
    if ratio < 1.7:
        deck_issues.append({"prioritet": 3, "kod": "format", "problem": f"Bildformatet är {ratio}:1 (inte 16:9).",
                            "atgard": "Överväg 16:9 om presentationen visas på moderna skärmar."})
    noted = sum(1 for s in slides_out if s["anteckningar_ord"])
    if noted:
        deck_issues.append({"prioritet": 2, "kod": "anteckningar", "problem": f"{noted} bilder har talaranteckningar.",
                            "atgard": "Talaranteckningar följer med filen och kan lämnas ut som allmän handling. Kontrollera innehållet innan filen delas."})
    total = Counter(i["prioritet"] for s in slides_out for i in s["problem"]) + Counter(i["prioritet"] for i in deck_issues)
    return {"fil": path.name, "bilder": len(slides_out), "format": f"{round(sw / EMU_IN, 2)} × {round(sh / EMU_IN, 2)} tum",
            "tema_typsnitt": {"rubrik": theme.major, "brodtext": theme.minor}, "typsnitt_totalt": dict(all_fonts),
            "antal_problem": {f"prioritet_{k}": total.get(k, 0) for k in (1, 2, 3)},
            "presentation": deck_issues, "per_bild": slides_out}


def report_md(res: dict) -> str:
    out = [f"# Analys av presentationen {res['fil']}", "",
           f"{res['bilder']} bilder · format {res['format']} · temats typsnitt: {res['tema_typsnitt']['rubrik']} / "
           f"{res['tema_typsnitt']['brodtext']}", "",
           "Analysen är automatisk och ersätter inte en visuell granskning eller PowerPoints tillgänglighetskontroll. "
           "Kontrasten beräknas bara för text på enfärgad bakgrund; text på bilder och övertoningar måste bedömas visuellt.", "",
           "## Sammanfattning", ""]
    n = res["antal_problem"]
    out.append(f"| Prioritet | Antal |\n|---|---|\n| 1 – åtgärda före användning | {n['prioritet_1']} |\n"
               f"| 2 – läsbarhet och struktur | {n['prioritet_2']} |\n| 3 – enhetlighet och form | {n['prioritet_3']} |")
    out += ["", "## Översikt per bild", "", "| Bild | Rubrik | Ord | Minsta pt | Typsnitt | Problem (P1/P2/P3) |",
            "|---|---|---|---|---|---|"]
    for s in res["per_bild"]:
        c = Counter(i["prioritet"] for i in s["problem"])
        rub = (s["rubrik"] or "*(saknas)*").replace("|", "/")[:50]
        out.append(f"| {s['bild']} | {rub} | {s['ord']} | {s['minsta_pt'] if s['minsta_pt'] is not None else '–'} | "
                   f"{len(s['typsnitt'])} | {c.get(1, 0)}/{c.get(2, 0)}/{c.get(3, 0)} |")
    out += ["", "## Åtgärder i prioritetsordning", ""]
    for prio in (1, 2, 3):
        rows = [(None, i) for i in res["presentation"] if i["prioritet"] == prio]
        rows += [(s["bild"], i) for s in res["per_bild"] for i in s["problem"] if i["prioritet"] == prio]
        if not rows:
            continue
        out += [f"### {PRIO_TEXT[prio]}", ""]
        for bild, i in rows:
            where = f"Bild {bild}" if bild else "Hela presentationen"
            out.append(f"- **{where}:** {i['problem']} *Åtgärd:* {i['atgard']}")
        out.append("")
    out += ["## Nästa steg", "",
            "1. Kör `forbattra_pptx.py` för säkra automatiska rättningar (teckenstorlek, typsnitt, former utanför bilden, kontrast, tomma platshållare).",
            "2. Skriv om ämnesrubriker till budskapsrubriker och dela täta bilder (se `references/omarbetning.md`).",
            "3. Granska resultatet visuellt och med PowerPoints tillgänglighetskontroll innan presentationen används eller delas.", ""]
    return "\n".join(out)


def spec_draft(path: Path, uttryck: str) -> dict:
    """Utkast i presentationsdesigns format: rubriker, punkter, tabeller, diagramdata och talarmanus."""
    prs = Presentation(str(path))
    bilder = []
    chart_map = {"COLUMN_CLUSTERED": "stapel", "BAR_CLUSTERED": "liggande", "COLUMN_STACKED": "staplad",
                 "LINE": "linje", "LINE_MARKERS": "linje", "PIE": "cirkel", "DOUGHNUT": "ring"}
    for nr, slide in enumerate(prs.slides, start=1):
        if slide._element.get("show") == "0":
            continue  # dolda bilder tas inte med i utkastet
        title = slide.shapes.title.text_frame.text.strip() if slide.shapes.title is not None else ""
        notes = slide.notes_slide.notes_text_frame.text.strip() if slide.has_notes_slide else ""
        paras, chart, table = [], None, None
        for shape in iter_shapes(slide.shapes):
            if getattr(shape, "has_chart", False) and shape.has_chart:
                ch = shape.chart
                try:
                    plot = ch.plots[0]
                    cats = [str(c) for c in plot.categories]
                    series = [{"namn": s.name, "varden": [v for v in s.values]} for s in plot.series]
                    typ = chart_map.get(str(ch.chart_type).split(".")[-1].split(" ")[0], "stapel")
                    chart = {"typ": typ, "kategorier": cats, "serier": series}
                except Exception:  # noqa: BLE001
                    chart = None
            elif getattr(shape, "has_table", False) and shape.has_table:
                rows = [[c.text_frame.text.strip() for c in r.cells] for r in shape.table.rows]
                table = rows
            elif shape.has_text_frame and shape != slide.shapes.title:
                if FOOTER_NAMES.search(shape.name or "") or (shape.is_placeholder and shape.placeholder_format.type in FOOTER_TYPES):
                    continue
                for p in shape.text_frame.paragraphs:
                    t = "".join(r.text for r in p.runs).strip()
                    if t:
                        paras.append((p.level, t))
        b: dict = {"rubrik": title or f"RUBRIK SAKNAS (bild {nr})"}
        todo = []
        topic = title.lower().strip(" .:") in TOPIC_WORDS or len(title.split()) <= 2
        if topic and nr > 1:
            todo.append("Skriv om rubriken till en budskapsrubrik.")
        if chart:
            b.update({"layout": "diagram", "diagram": chart, "slutsats": "SKRIV VAD DIAGRAMMET VISAR", "kalla": "ANGE KÄLLA"})
            todo.append("Kontrollera diagramtyp, markera det viktigaste värdet och ange källa.")
        elif table:
            b.update({"layout": "tabell", "kolumner": table[0], "rader": table[1:], "kalla": "ANGE KÄLLA"})
            if len(table) > 8:
                todo.append("Tabellen är lång – visa ett urval eller gör om till diagram.")
        elif nr == 1:
            b.update({"layout": "titel", "underrubrik": " ".join(t for _, t in paras[:1])})
        else:
            top = [t for lvl, t in paras if lvl == 0]
            sub = [t for lvl, t in paras if lvl > 0]
            b.update({"layout": "punkter", "punkter": top[:6] or [t for _, t in paras[:6]]})
            extra = top[6:] + sub
            if extra:
                notes = (notes + "\n\nFlyttat från bilden: " + " • ".join(extra)).strip()
                todo.append(f"{len(extra)} punkter flyttades till talarmanus – dela bilden eller välj en visuell layout (process, kort, jämförelse).")
            if sum(len(t.split()) for t in b["punkter"]) > 50:
                todo.append("Korta punkterna till högst 8–10 ord var.")
        if notes:
            b["anteckningar"] = notes
        if todo:
            b["_att_gora"] = " ".join(todo)
        bilder.append(b)
    return {"titel": prs.core_properties.title or path.stem, "uttryck": uttryck, "motion": "ingen",
            "_kalla": f"Utkast från {path.name} – skrivet av analysera_pptx.py. Granska varje bild ('_att_gora').",
            "bilder": bilder}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Analyserar en .pptx och ger förbättringsförslag i prioritetsordning.")
    ap.add_argument("pptx", help="presentation att analysera")
    ap.add_argument("--json", help="skriv resultat som JSON")
    ap.add_argument("--md", help="skriv rapport i Markdown (svenska)")
    ap.add_argument("--spec-utkast", help="skriv ett utkast till förbättrad presentation i presentationsdesigns JSON-format")
    ap.add_argument("--uttryck", default="institutionell", help="designuttryck i specifikationsutkastet")
    a = ap.parse_args(argv)
    path = Path(a.pptx)
    try:
        res = analyse(path)
    except Exception as e:  # noqa: BLE001
        sys.exit(f"Fel: kan inte läsa {path}: {e}")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    if a.md:
        Path(a.md).parent.mkdir(parents=True, exist_ok=True)
        Path(a.md).write_text(report_md(res), encoding="utf-8")
    if a.spec_utkast:
        Path(a.spec_utkast).parent.mkdir(parents=True, exist_ok=True)
        Path(a.spec_utkast).write_text(json.dumps(spec_draft(path, a.uttryck), ensure_ascii=False, indent=2), encoding="utf-8")
    n = res["antal_problem"]
    print(f"Analyserat: {path.name} – {res['bilder']} bilder. Problem: {n['prioritet_1']} med prioritet 1, "
          f"{n['prioritet_2']} med prioritet 2, {n['prioritet_3']} med prioritet 3.")
    for f in (a.json, a.md, a.spec_utkast):
        if f:
            print(f"Skrev {f}")
    if not (a.json or a.md or a.spec_utkast):
        print(report_md(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())

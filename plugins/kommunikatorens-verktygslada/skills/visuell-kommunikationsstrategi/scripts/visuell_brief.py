#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Visuell brief som HTML från en JSON-specifikation: budskap, målgrupper, kanaler, designuttryck,
moodboard med färg och typografi, bildetik, tillgänglighet och granskning.

Briefen är ett beslutsunderlag och en beställning till formgivare, kommunikatörer eller AI-verktyg.
Skriptet granskar specifikationen (kärnbudskap, målgrupper, kanaler, kontrast, bildrättigheter,
samtycke, märkning av AI-genererade bilder, alt-texter) och skriver granskningen överst i briefen.

Exempel:
    python visuell_brief.py brief.json --html brief.html [--md brief.md]
    python visuell_brief.py --exempel > brief.json

Endast Pythons standardbibliotek och skillverket_design. Inga nätverksanrop. Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    import skillverket_design as ad  # noqa: E402
except ImportError:  # källträdet: shared/scripts
    for _p in Path(__file__).resolve().parents:
        if (_p / "shared" / "scripts" / "skillverket_design.py").exists():
            sys.path.insert(0, str(_p / "shared" / "scripts"))
            break
    import skillverket_design as ad  # noqa: E402

e = html.escape

# Skillverkets tumregler per kanaltyp (inte normer – anpassa till profilen).
KANALTYPER = {
    "tryck": ("Tryck (affisch, folder, brev)", "Brödtext minst 9–11 pt, affischrubrik läsbar på 2–3 meters avstånd. Matt papper, kontrast även i svartvitt."),
    "webb": ("Webbsida", "Brödtext minst 16 px, alt-text på informativa bilder, ingen text i bild. Omfattas av DOS-lagen."),
    "sociala": ("Sociala medier", "Lite text i bilden, budskapet i inläggstexten, alt-text, textning av video, kvadratiskt eller stående format."),
    "skarm": ("Digital skylt eller infoskärm", "Högst cirka 7–10 ord, stor text, ett budskap per bild, ingen information som kräver att man hinner läsa mycket."),
    "presentation": ("Presentation", "Text minst 18 pt, ett budskap per bild, mörk text på ljus bakgrund i ljusa lokaler."),
    "video": ("Video", "Textning, syntolkning eller beskrivande ljud när bilden bär information, ingen snabb blinkning."),
    "rapport": ("Rapport eller PDF", "Tillgänglig PDF eller hellre webbsida, rubrikstruktur, diagram med alt-text och tabell."),
    "sms": ("SMS eller push", "Ingen bild – texten ska fungera ensam. Avsändare och länk tydligt."),
    "annan": ("Annan kanal", "Beskriv format och läsmiljö."),
}
BILDTYPER = {"foto", "illustration", "ai-genererad", "ikon", "diagram", "karta", "video"}
KRIS_OLAMPLIGA = {"cinematisk", "kreativ"}

EXEMPEL = {
    "titel": "Exempel – visuell brief",
    "fiktiv": True,
    "avsandare": "Exempelkommun (fiktiv)",
    "syfte": "Vad ska kommunikationen åstadkomma?",
    "lage": "normal",
    "budskap": {"karnbudskap": "Ett budskap i en mening.", "stodbudskap": ["Stödbudskap 1"], "uppmaning": "Vad ska mottagaren göra?"},
    "malgrupper": [{"namn": "Primär målgrupp", "behov": "Vad behöver de veta?", "sprak": ["svenska"]}],
    "kanaler": [{"namn": "Webbsida", "typ": "webb", "format": "Artikel med bild", "roll": "Fördjupning"}],
    "uttryck": "pedagogisk",
    "uttryck_alternativ": ["institutionell"],
    "motivering": "Varför passar uttrycket målgruppen och budskapet?",
    "ton": ["saklig", "vänlig"],
    "bilder": [{"beskrivning": "Illustration av …", "typ": "illustration", "kalla_licens": "Egen", "alttext": "…"}],
    "granskning": [{"roll": "Kommunikationsansvarig", "vad": "Budskap och profil"}],
}


def load_theme(spec: dict, base: Path) -> tuple[dict, str | None]:
    prof = None
    if spec.get("profil"):
        p = Path(spec["profil"])
        prof = ad.load_profile(p if p.is_absolute() else base / p)
    return ad.theme(spec.get("uttryck", "institutionell"), prof), (prof or {}).get("name")


def words(s: str) -> int:
    return len([w for w in (s or "").split() if w.strip("–-")])


def review(spec: dict, theme: dict | None) -> tuple[list[str], list[str]]:
    """Returnerar (fel, varningar)."""
    errors, warns = [], []
    b = spec.get("budskap", {})
    if not b.get("karnbudskap"):
        errors.append("Kärnbudskap saknas (budskap.karnbudskap). Skriv budskapet i en mening innan något formges.")
    elif words(b["karnbudskap"]) > 20:
        warns.append(f"Kärnbudskapet har {words(b['karnbudskap'])} ord – sikta på högst cirka 15–20.")
    if len(b.get("stodbudskap", [])) > 3:
        warns.append("Fler än tre stödbudskap – prioritera, annars konkurrerar de med kärnbudskapet.")
    if not b.get("uppmaning"):
        warns.append("Ingen uppmaning (budskap.uppmaning) – vad ska mottagaren göra?")
    if not spec.get("malgrupper"):
        errors.append("Målgrupp saknas (malgrupper).")
    if not spec.get("kanaler"):
        errors.append("Kanaler saknas (kanaler).")
    for k in spec.get("kanaler", []):
        if k.get("typ", "annan") not in KANALTYPER:
            errors.append(f"Kanal '{k.get('namn', '?')}': okänd typ '{k.get('typ')}'. Välj bland {', '.join(KANALTYPER)}.")
    for ux in [spec.get("uttryck", "institutionell")] + spec.get("uttryck_alternativ", []):
        if ux not in ad.EXPRESSIONS:
            errors.append(f"Okänt designuttryck '{ux}'. Välj bland {', '.join(ad.EXPRESSIONS)}.")
    if not spec.get("motivering"):
        warns.append("Motivering för valt uttryck saknas – skriv varför uttrycket passar målgruppen och budskapet.")
    if spec.get("lage") == "kris":
        if spec.get("uttryck") in KRIS_OLAMPLIGA:
            warns.append(f"Krisläge med uttrycket '{spec['uttryck']}' – välj ett lugnt och igenkännbart uttryck (institutionell eller pedagogisk).")
        if not any(set(m.get("sprak", [])) - {"svenska"} for m in spec.get("malgrupper", [])):
            warns.append("Krisläge utan lättläst svenska eller andra språk – överväg vilka som annars inte nås.")
        if not any(k.get("typ") in ("sms", "webb") for k in spec.get("kanaler", [])):
            warns.append("Krisläge utan webb eller SMS – samordna med kanaler där invånare söker information.")
    for i, im in enumerate(spec.get("bilder", []), 1):
        nm = im.get("beskrivning", f"bild {i}")[:50]
        typ = im.get("typ")
        if typ not in BILDTYPER:
            errors.append(f"Bild '{nm}': okänd typ '{typ}'. Välj bland {', '.join(sorted(BILDTYPER))}.")
        if not im.get("dekor") and not im.get("alttext"):
            warns.append(f"Bild '{nm}': alt-text saknas (eller markera dekor).")
        if typ in ("foto", "illustration", "ikon", "video") and not im.get("kalla_licens"):
            warns.append(f"Bild '{nm}': källa och licens saknas – kontrollera rätten att använda bilden.")
        if im.get("personer") and im.get("samtycke") is not True:
            warns.append(f"Bild '{nm}': föreställer personer men samtycke är inte bekräftat. Fotografier av identifierbara personer är personuppgifter.")
        if typ == "ai-genererad":
            if not im.get("markning"):
                warns.append(f"Bild '{nm}': AI-genererad bild utan märkning – ange hur den märks (t.ex. 'Bilden är AI-genererad').")
            if im.get("personer") or im.get("verklig_plats"):
                warns.append(f"Bild '{nm}': AI-genererad bild som visar personer eller verklig plats kan uppfattas som verklig – "
                             "märk tydligt och pröva om foto eller illustration är bättre (AI-förordningen art. 50.4 om deepfakes).")
            if not im.get("verktyg"):
                warns.append(f"Bild '{nm}': ange vilket AI-verktyg som används och att det är godkänt i organisationen.")
    if theme:
        for x in ad.check_theme(theme):
            warns.append(f"Kontrast i valt uttryck: {x}")
    if not spec.get("granskning"):
        warns.append("Ingen granskning angiven – vem godkänner budskap, bilder och tillgänglighet?")
    return errors, warns


def swatch_card(ux: str, spec: dict, base: Path, chosen: bool) -> str:
    t = ad.theme(ux, ad.load_profile(base / spec["profil"]) if spec.get("profil") and chosen else None)
    msg = spec.get("budskap", {}).get("karnbudskap", "")
    cta = spec.get("budskap", {}).get("uppmaning", "")
    issues = ad.check_theme(t)
    sw = "".join(f'<span class="sw" style="background:{c}" title="{c}"></span>' for c in (t["bg"], t["text"], t["muted"], t["accent"], t["accent2"], t["panel"]))
    r = ad.contrast_ratio(t["text"], t["bg"])
    ra = ad.contrast_ratio(t["accent"], t["bg"])
    return f"""<div class="ux{' valt' if chosen else ''}">
<div class="uxhead"><b>{e(ux)}</b>{' <span class="tag">valt</span>' if chosen else ''}<br><small>{e(ad.EXPRESSIONS[ux]['sv'])}</small></div>
<div class="mock" style="background:{t['bg']};color:{t['text']};font-family:{t['font_web']};border-radius:{t['radius'] * 24:.0f}px">
<div class="bar" style="background:{t['accent']}"></div>
<div class="mh" style="font-family:{t['font_web']}">{e(msg)}</div>
<div class="mb" style="color:{t['muted']}">{e((spec.get('budskap', {}).get('stodbudskap') or [''])[0])}</div>
<span class="cta" style="background:{t['accent']};color:{t['on_accent']}">{e(cta)}</span>
</div>
<div class="sws">{sw}</div>
<small>Typsnitt: {e(t['font_heading'])} / {e(t['font_body'])} · text {r}:1 · accent {ra}:1 · täthet {e(t['density'])} · rörelse {e(t['motion'])}</small>
{''.join(f'<div class="warn">⚠ {e(x)}</div>' for x in issues)}
</div>"""


def build_html(spec: dict, base: Path) -> tuple[str, list[str], list[str]]:
    theme, prof_name = load_theme(spec, base)
    errors, warns = review(spec, theme)
    b = spec.get("budskap", {})
    out = []
    out.append(f"<h1>{e(spec.get('titel', 'Visuell brief'))}</h1>")
    meta = " · ".join(x for x in [spec.get("avsandare"), spec.get("datum"), "Krisläge" if spec.get("lage") == "kris" else None,
                                  f"Grafisk profil: {prof_name}" if prof_name else None] if x)
    if meta:
        out.append(f'<p class="meta">{e(meta)}</p>')
    if spec.get("fiktiv"):
        out.append('<p class="fiktiv">Fiktivt exempel – organisation, personer och detaljer är påhittade.</p>')
    status = "Inga fel" if not errors else f"{len(errors)} fel"
    out.append(f'<section class="granskning"><h2>Granskning av briefen: {status}, {len(warns)} varningar</h2><ul>'
               + "".join(f'<li class="fel">FEL: {e(x)}</li>' for x in errors)
               + "".join(f"<li>{e(x)}</li>" for x in warns) + ("" if errors or warns else "<li>Inga anmärkningar.</li>") + "</ul></section>")
    # 1 Budskap
    out.append('<section><h2>1. Syfte och budskap</h2>')
    if spec.get("syfte"):
        out.append(f"<p><b>Syfte:</b> {e(spec['syfte'])}</p>")
    out.append(f'<p class="karn">{e(b.get("karnbudskap", "– saknas –"))}</p>')
    if b.get("stodbudskap"):
        out.append("<ol class='stod'>" + "".join(f"<li>{e(x)}</li>" for x in b["stodbudskap"]) + "</ol>")
    if b.get("uppmaning"):
        out.append(f"<p><b>Uppmaning:</b> {e(b['uppmaning'])}</p>")
    if spec.get("ton"):
        out.append(f"<p><b>Ton:</b> {e(', '.join(spec['ton']))}</p>")
    out.append("</section>")
    # 2 Målgrupper
    out.append('<section><h2>2. Målgrupper</h2><div class="cards">')
    for m in spec.get("malgrupper", []):
        rows = "".join(f"<dt>{lbl}</dt><dd>{e(str(m[k]) if not isinstance(m[k], list) else ', '.join(m[k]))}</dd>"
                       for k, lbl in (("behov", "Behöver"), ("forkunskap", "Förkunskap"), ("sprak", "Språk och form"),
                                      ("tillganglighet", "Tillgänglighet"), ("nas_via", "Nås via")) if m.get(k))
        out.append(f'<div class="card"><h3>{e(m.get("namn", "?"))}</h3><dl>{rows}</dl></div>')
    out.append("</div></section>")
    # 3 Kanaler
    out.append('<section><h2>3. Kanaler och anpassning</h2><table><tr><th>Kanal</th><th>Format</th><th>Roll i helheten</th>'
               '<th>Anpassning</th><th>Tumregel för kanaltypen</th></tr>')
    for k in spec.get("kanaler", []):
        lbl, tip = KANALTYPER.get(k.get("typ", "annan"), KANALTYPER["annan"])
        out.append(f"<tr><td><b>{e(k.get('namn', ''))}</b><br><small>{e(lbl)}</small></td><td>{e(k.get('format', ''))}</td>"
                   f"<td>{e(k.get('roll', ''))}</td><td>{e(k.get('anpassning', ''))}</td><td><small>{e(tip)}</small></td></tr>")
    out.append("</table><p class='note'>Det som ska vara lika i alla kanaler: kärnbudskap, avsändare, färg, typografi och bildspråk. "
               "Det som får variera: format, textmängd och detaljnivå.</p></section>")
    # 4 Uttryck
    out.append('<section><h2>4. Visuellt uttryck</h2>')
    if spec.get("motivering"):
        out.append(f"<p><b>Motivering:</b> {e(spec['motivering'])}</p>")
    out.append('<div class="uxs">' + swatch_card(spec.get("uttryck", "institutionell"), spec, base, True)
               + "".join(swatch_card(u, spec, base, False) for u in spec.get("uttryck_alternativ", []) if u in ad.EXPRESSIONS) + "</div>")
    if prof_name:
        out.append(f"<p class='note'>Det valda uttrycket visas med färger och typsnitt från profilen {e(prof_name)}; alternativen visas utan profil.</p>")
    out.append("</section>")
    # 5 Moodboard
    if spec.get("moodboard"):
        out.append('<section><h2>5. Stämning och referenser (moodboard)</h2><div class="mood">')
        for i, tile in enumerate(spec["moodboard"]):
            col = tile.get("farg") or theme["palette"][i % len(theme["palette"])]
            fg = ad.readable_text(col)
            out.append(f'<div class="tile" style="background:{col};color:{fg}"><b>{e(tile.get("rubrik", ""))}</b>'
                       f'<p>{e(tile.get("beskrivning", ""))}</p></div>')
        out.append("</div><p class='note'>Rutorna beskriver stämning och bildspråk i ord och färg. Inga bilder har hämtats eller skapats.</p></section>")
    # 6 Bilder
    if spec.get("bilder"):
        out.append('<section><h2>6. Bilder och bildetik</h2><table><tr><th>Bild</th><th>Typ</th><th>Källa och licens</th>'
                   '<th>Personer och samtycke</th><th>Märkning</th><th>Alt-text</th></tr>')
        for im in spec["bilder"]:
            pers = "Nej" if not im.get("personer") else ("Ja – samtycke finns" if im.get("samtycke") is True else "Ja – <b>samtycke ej bekräftat</b>")
            mark = e(im.get("markning", "")) or ("<b>saknas</b>" if im.get("typ") == "ai-genererad" else "–")
            out.append(f"<tr><td>{e(im.get('beskrivning', ''))}</td><td>{e(im.get('typ', ''))}"
                       f"{'<br><small>' + e(im['verktyg']) + '</small>' if im.get('verktyg') else ''}</td>"
                       f"<td>{e(im.get('kalla_licens', '–'))}</td><td>{pers}</td><td>{mark}</td>"
                       f"<td>{'<i>dekor</i>' if im.get('dekor') else e(im.get('alttext', '– saknas –'))}</td></tr>")
        out.append("</table></section>")
    # 7 Tillgänglighet
    acc = spec.get("tillganglighet") or []
    std = ["Kontrast minst 4,5:1 för text och 3:1 för grafik", "Information bärs inte bara av färg",
           "Alt-text på informativa bilder; ingen viktig text bara i bild", "Klarspråk; lättläst eller andra språk vid behov",
           "Video textad; ingen blinkning", "Tryck fungerar i svartvitt"]
    out.append('<section><h2>7. Tillgänglighet och klarspråk</h2><ul class="check">'
               + "".join(f"<li>☐ {e(x)}</li>" for x in std + acc) + "</ul></section>")
    # 8 Granskning, 9 Uppföljning
    if spec.get("granskning"):
        out.append('<section><h2>8. Granskning och ansvar</h2><table><tr><th>Roll</th><th>Granskar</th></tr>'
                   + "".join(f"<tr><td>{e(g.get('roll', ''))}</td><td>{e(g.get('vad', ''))}</td></tr>" for g in spec["granskning"]) + "</table></section>")
    if spec.get("uppfoljning") or spec.get("tidplan"):
        out.append('<section><h2>9. Tidplan och uppföljning</h2>'
                   + (f"<p><b>Tidplan:</b> {e(spec['tidplan'])}</p>" if spec.get("tidplan") else "")
                   + (f"<p><b>Uppföljning:</b> {e(spec['uppfoljning'])}</p>" if spec.get("uppfoljning") else "") + "</section>")
    t = theme
    css = f"""
body{{font-family:{t['font_web']};color:#1A1A1A;background:#F4F5F7;margin:0;padding:32px 40px;line-height:1.45}}
main{{max-width:1180px;margin:0 auto}}
h1{{font-size:30px;margin:0 0 4px;color:{t['text'] if t['bg'].upper() in ('#FFFFFF', '#FAFAF8', '#FFFDF8', '#FFF8F0') else '#1A1A1A'}}}
h2{{font-size:19px;margin:0 0 12px;border-bottom:2px solid {ad.mix(t['accent'], '#1A1A1A', 0.0) if ad.contrast_ratio(t['accent'], '#FFFFFF') >= 3 else '#1A1A1A'};padding-bottom:4px}}
h3{{margin:0 0 6px;font-size:16px}}
section{{background:#fff;border:1px solid #DDE1E6;padding:18px 22px;margin:16px 0}}
.meta{{color:#555;margin:0 0 8px}} .fiktiv{{background:#FFF4D6;border-left:4px solid #E0A800;padding:6px 10px;display:inline-block;font-size:14px}}
.granskning li{{margin:2px 0}} .fel{{color:#B3261E;font-weight:600}}
.karn{{font-size:24px;font-weight:700;margin:8px 0}} .stod li{{margin:2px 0}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}}
.card{{border:1px solid #DDE1E6;padding:12px}} dl{{margin:0}} dt{{font-weight:600;font-size:13px;color:#444}} dd{{margin:0 0 6px}}
table{{border-collapse:collapse;width:100%;font-size:14px}} th,td{{text-align:left;vertical-align:top;border-bottom:1px solid #E3E6EA;padding:6px 8px}}
th{{background:#F2F4F7}} .note{{font-size:13px;color:#555}}
.uxs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:14px}}
.ux{{border:1px solid #DDE1E6;padding:10px}} .ux.valt{{border:3px solid #1A1A1A}} .tag{{background:#1A1A1A;color:#fff;font-size:11px;padding:1px 6px}}
.mock{{margin:8px 0;padding:18px;min-height:170px;border:1px solid #ccc;position:relative}}
.bar{{height:6px;width:60px;margin-bottom:12px}} .mh{{font-size:22px;font-weight:700;line-height:1.2}} .mb{{font-size:14px;margin:8px 0 14px}}
.cta{{display:inline-block;padding:6px 12px;font-weight:600;font-size:14px}}
.sws{{display:flex;gap:4px;margin:4px 0}} .sw{{width:34px;height:22px;border:1px solid #ccc;display:inline-block}}
.warn{{color:#8A4B00;font-size:13px}}
.mood{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}} .tile{{padding:14px;min-height:110px}} .tile p{{font-size:14px;margin:6px 0 0}}
.check{{list-style:none;padding-left:0;columns:2}}
footer{{font-size:12px;color:#666;margin-top:16px}}
"""
    doc = (f'<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><title>{e(spec.get("titel", "Visuell brief"))}</title>'
           f'<meta name="viewport" content="width=device-width,initial-scale=1"><style>{css}</style></head><body><main>'
           + "".join(out) + '<footer>Visuell brief från Skillverkets skill visuell-kommunikationsstrategi. Granskas av människa före beställning.</footer>'
           + "</main></body></html>")
    return doc, errors, warns


def build_md(spec: dict, errors: list[str], warns: list[str]) -> str:
    b = spec.get("budskap", {})
    L = [f"# {spec.get('titel', 'Visuell brief')}", ""]
    if spec.get("fiktiv"):
        L += ["*Fiktivt exempel.*", ""]
    L += ["## Granskning", *[f"- FEL: {x}" for x in errors], *[f"- {x}" for x in warns], "",
          "## Budskap", f"**Kärnbudskap:** {b.get('karnbudskap', '')}", ""]
    L += [f"- {x}" for x in b.get("stodbudskap", [])]
    L += ["", f"**Uppmaning:** {b.get('uppmaning', '')}", "", "## Målgrupper"]
    L += [f"- **{m.get('namn')}** – {m.get('behov', '')}" for m in spec.get("malgrupper", [])]
    L += ["", "## Kanaler", "| Kanal | Format | Roll | Anpassning |", "|---|---|---|---|"]
    L += [f"| {k.get('namn', '')} | {k.get('format', '')} | {k.get('roll', '')} | {k.get('anpassning', '')} |" for k in spec.get("kanaler", [])]
    L += ["", "## Uttryck", f"{spec.get('uttryck')} – {spec.get('motivering', '')}", ""]
    if spec.get("bilder"):
        L += ["## Bilder", "| Bild | Typ | Källa/licens | Märkning | Alt-text |", "|---|---|---|---|---|"]
        L += [f"| {i.get('beskrivning', '')} | {i.get('typ', '')} | {i.get('kalla_licens', '')} | {i.get('markning', '')} | {i.get('alttext', '')} |"
              for i in spec["bilder"]]
    return "\n".join(L) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Gör en visuell brief (HTML) av en JSON-specifikation och granskar den.")
    ap.add_argument("spec", nargs="?", help="briefens specifikation (JSON)")
    ap.add_argument("--html", help="utfil för HTML")
    ap.add_argument("--md", help="utfil för Markdown")
    ap.add_argument("--exempel", action="store_true", help="skriv en exempelspecifikation till standard ut")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(EXEMPEL, ensure_ascii=False, indent=2))
        return 0
    if not a.spec or not (a.html or a.md):
        ap.error("ange specifikation och --html och/eller --md")
    path = Path(a.spec)
    try:
        spec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as ex:
        print(f"FEL: kunde inte läsa {path}: {ex}")
        return 1
    try:
        doc, errors, warns = build_html(spec, path.resolve().parent)
    except ValueError as ex:
        print(f"FEL: {ex}")
        return 1
    except OSError as ex:
        print(f"FEL: kunde inte läsa profilen ({ex.filename}). Ange 'profil' relativt specifikationen eller ta bort fältet.")
        return 1
    if a.html:
        Path(a.html).write_text(doc, encoding="utf-8")
        print(f"Skrev {a.html}")
    if a.md:
        Path(a.md).write_text(build_md(spec, errors, warns), encoding="utf-8")
        print(f"Skrev {a.md}")
    for x in errors:
        print(f"FEL: {x}")
    for x in warns:
        print(f"VARNING: {x}")
    print(f"Brief: {len(spec.get('kanaler', []))} kanaler, {len(spec.get('bilder', []))} bilder, {len(errors)} fel, {len(warns)} varningar.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

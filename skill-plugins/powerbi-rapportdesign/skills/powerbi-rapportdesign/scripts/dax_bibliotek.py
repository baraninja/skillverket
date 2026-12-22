#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Måttbibliotek i DAX för uppföljning i Power BI, från en måttspecifikation i JSON.

Skriptet skriver
  * en .dax-fil i formatet för DAX-frågevyn: DEFINE med beskrivningar (///) och MEASURE-block samt en
    EVALUATE-fråga som provkör måtten. I Power BI Desktop: klistra in i DAX-frågevyn, kör och välj
    "Update model with changes" (eller CodeLens per mått) för att lägga in måtten i modellen;
  * en .md-fil med måttförteckning (namn, mönster, beskrivning, format, riktning, källa för mål);
  * valfritt en .html-sida med samma dokumentation för granskning.

Mönster: summa, antal_rader, antal_unika, medel, andel, foregaende_ar, foregaende_manad, forandring,
forandring_procent, rullande_12, rullande_12_kvot, ackumulerat_ar, jamforelse, skillnad, mal, status,
statustext, alttext, egen. Se references/dax-monster.md.

Exempel:
    python dax_bibliotek.py spec.json --ut matt.dax --dok matt.md --html matt.html
    python dax_bibliotek.py --exempel > spec.json

Hittar aldrig på målvärden eller tröskelvärden: mål och skyddsgränser måste anges med källa i specifikationen.
Endast Pythons standardbibliotek. Inga nätverksanrop. Licens Apache-2.0, Skillverket.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

PATTERNS = ["summa", "antal_rader", "antal_unika", "medel", "andel", "foregaende_ar", "foregaende_manad", "forandring",
            "forandring_procent", "rullande_12", "rullande_12_kvot", "ackumulerat_ar", "jamforelse", "skillnad", "mal",
            "status", "statustext", "alttext", "egen"]
DESCR = {
    "summa": "Summa av en kolumn", "antal_rader": "Antal rader i en tabell", "antal_unika": "Antal unika värden",
    "medel": "Medelvärde av en kolumn", "andel": "Kvot mellan två mått (DIVIDE, tomt vid nämnare 0)",
    "foregaende_ar": "Samma period föregående år", "foregaende_manad": "Föregående månad",
    "forandring": "Skillnad mot jämförelseperiod", "forandring_procent": "Relativ förändring mot jämförelseperiod",
    "rullande_12": "Rullande 12 månader (summa)", "rullande_12_kvot": "Rullande 12 månader för en kvot",
    "ackumulerat_ar": "Ackumulerat hittills i år", "jamforelse": "Mått för en jämförelsegrupp (t.ex. riket)",
    "skillnad": "Skillnad mellan två mått", "mal": "Målvärde", "status": "Status som temafärgsnamn (good/neutral/bad)",
    "statustext": "Status som symbol och text", "alttext": "Dynamisk alt-text", "egen": "Eget uttryck",
}

EXAMPLE = {
    "titel": "Exempel – måttbibliotek",
    "fiktiv": True,
    "matttabell": "Mått",
    "datum": {"tabell": "Datum", "kolumn": "Datum", "ar": "År"},
    "matt": [
        {"namn": "Beviljad tid (h)", "monster": "summa", "kolumn": "'Hemtjänst'[Beviljade timmar]", "format": "#,0"},
        {"namn": "Utförd tid (h)", "monster": "summa", "kolumn": "'Hemtjänst'[Utförda timmar]", "format": "#,0"},
        {"namn": "Andel utförd tid", "monster": "andel", "taljare": "Utförd tid (h)", "namnare": "Beviljad tid (h)",
         "format": "0.0 %", "riktning": "hog_ar_bra"},
    ],
}


class SpecError(Exception):
    pass


def q_table(name: str) -> str:
    return "'" + name.replace("'", "''") + "'"


def ref(name: str) -> str:
    if "]" in name:
        raise SpecError(f"Måttnamnet '{name}' får inte innehålla ]")
    return f"[{name}]"


def dax_str(s: str) -> str:
    return '"' + s.replace('"', '""') + '"'


def _need(m: dict, *keys):
    miss = [k for k in keys if m.get(k) in (None, "")]
    if miss:
        raise SpecError(f"Måttet '{m.get('namn', '?')}' ({m.get('monster')}) saknar: {', '.join(miss)}")


def build_measure(m: dict, spec: dict) -> str:
    """Returnerar DAX-uttrycket (utan 'MEASURE x =') för ett mått."""
    p = m.get("monster")
    d = spec.get("datum", {})
    dcol = f"{q_table(d.get('tabell', 'Datum'))}[{d.get('kolumn', 'Datum')}]"
    if p not in PATTERNS:
        raise SpecError(f"Okänt mönster '{p}' för '{m.get('namn')}'. Välj bland: {', '.join(PATTERNS)}")
    if p == "summa":
        _need(m, "kolumn")
        return f"SUM ( {m['kolumn']} )"
    if p == "antal_rader":
        _need(m, "tabell")
        return f"COUNTROWS ( {q_table(m['tabell'])} )"
    if p == "antal_unika":
        _need(m, "kolumn")
        return f"DISTINCTCOUNT ( {m['kolumn']} )"
    if p == "medel":
        _need(m, "kolumn")
        return f"AVERAGE ( {m['kolumn']} )"
    if p == "andel":
        _need(m, "taljare", "namnare")
        return f"DIVIDE ( {ref(m['taljare'])}, {ref(m['namnare'])} )"
    if p == "foregaende_ar":
        _need(m, "matt")
        return f"CALCULATE ( {ref(m['matt'])}, SAMEPERIODLASTYEAR ( {dcol} ) )"
    if p == "foregaende_manad":
        _need(m, "matt")
        return f"CALCULATE ( {ref(m['matt'])}, DATEADD ( {dcol}, -1, MONTH ) )"
    if p in ("forandring", "forandring_procent"):
        _need(m, "matt")
        shift = (f"DATEADD ( {dcol}, -1, MONTH )" if m.get("jamfor") == "foregaende_manad"
                 else f"SAMEPERIODLASTYEAR ( {dcol} )")
        tail = "Nu - Fore" if p == "forandring" else "DIVIDE ( Nu - Fore, Fore )"
        if m.get("skala"):
            tail = f"( {tail} ) * {m['skala']}"
        return ("\n        VAR Nu = " + ref(m["matt"]) +
                f"\n        VAR Fore = CALCULATE ( {ref(m['matt'])}, {shift} )"
                f"\n        RETURN\n            IF ( NOT ISBLANK ( Nu ) && NOT ISBLANK ( Fore ), {tail} )")
    if p == "rullande_12":
        _need(m, "matt")
        return (f"\n        CALCULATE (\n            {ref(m['matt'])},\n"
                f"            DATESINPERIOD ( {dcol}, MAX ( {dcol} ), -12, MONTH )\n        )")
    if p == "rullande_12_kvot":
        _need(m, "taljare", "namnare")
        per = f"DATESINPERIOD ( {dcol}, MAX ( {dcol} ), -12, MONTH )"
        return (f"\n        VAR Period = {per}"
                f"\n        RETURN\n            DIVIDE (\n                CALCULATE ( {ref(m['taljare'])}, Period ),"
                f"\n                CALCULATE ( {ref(m['namnare'])}, Period )\n            )")
    if p == "ackumulerat_ar":
        _need(m, "matt")
        return f"CALCULATE ( {ref(m['matt'])}, DATESYTD ( {dcol} ) )"
    if p == "jamforelse":
        _need(m, "matt", "ta_bort_filter", "filter")
        rem = ", ".join(q_table(t) if "[" not in t else t for t in (m["ta_bort_filter"] if isinstance(m["ta_bort_filter"], list) else [m["ta_bort_filter"]]))
        return f"\n        CALCULATE (\n            {ref(m['matt'])},\n            REMOVEFILTERS ( {rem} ),\n            {m['filter']}\n        )"
    if p == "skillnad":
        _need(m, "matt", "mot")
        return (f"\n        VAR A = {ref(m['matt'])}\n        VAR B = {ref(m['mot'])}"
                "\n        RETURN\n            IF ( NOT ISBLANK ( A ) && NOT ISBLANK ( B ), "
                + (f"( A - B ) * {m['skala']} )" if m.get("skala") else "A - B )"))
    if p == "mal":
        if m.get("kolumn"):
            agg = m.get("aggregering", "AVERAGE").upper()
            if agg not in {"AVERAGE", "MAX", "MIN", "SUM"}:
                raise SpecError(f"'{m['namn']}': aggregering ska vara AVERAGE, MAX, MIN eller SUM")
            return f"{agg} ( {m['kolumn']} )"
        _need(m, "varde", "kalla")
        return repr(float(m["varde"])).rstrip("0").rstrip(".") if isinstance(m["varde"], float) else str(m["varde"])
    if p == "status":
        _need(m, "matt", "mal", "riktning")
        tol = float(m.get("tolerans", 0))
        better = "Varde >= Mal" if m["riktning"] == "hog_ar_bra" else "Varde <= Mal"
        near = f"ABS ( Varde - Mal ) <= {tol:g}"
        return (f"\n        VAR Varde = {ref(m['matt'])}\n        VAR Mal = {ref(m['mal'])}"
                "\n        RETURN\n            SWITCH (\n                TRUE (),"
                "\n                ISBLANK ( Varde ) || ISBLANK ( Mal ), BLANK (),"
                f"\n                {better}, \"good\","
                + (f"\n                {near}, \"neutral\"," if tol > 0 else "") +
                "\n                \"bad\"\n            )")
    if p == "statustext":
        _need(m, "status")
        return (f"\n        SWITCH (\n            {ref(m['status'])},"
                "\n            \"good\", \"▲ Bättre än målet\","
                "\n            \"neutral\", \"● Nära målet\","
                "\n            \"bad\", \"▼ Sämre än målet\","
                "\n            \"Uppgift saknas\"\n        )")
    if p == "alttext":
        _need(m, "delar")
        parts = []
        for part in m["delar"]:
            if isinstance(part, str):
                parts.append(dax_str(part))
            else:
                fmt = part.get("format", "0.0")
                parts.append(f"IF ( ISBLANK ( {ref(part['matt'])} ), \"uppgift saknas\", "
                             f"FORMAT ( {ref(part['matt'])}, {dax_str(fmt)}, \"sv-SE\" ) )")
        return "\n        " + "\n            & ".join(parts)
    if p == "egen":
        _need(m, "uttryck")
        return m["uttryck"]
    raise SpecError(p)


def references(expr: str) -> set[str]:
    """Måttreferenser [Namn] som inte föregås av en tabell (kolumnreferenser 'T'[K] räknas inte)."""
    out = set()
    for mm in re.finditer(r"(?<![\w'\]])\[([^\]]+)\]", expr):
        out.add(mm.group(1))
    return out


def check_balance(expr: str) -> bool:
    depth, in_str, in_tab = 0, False, False
    for ch in expr:
        if ch == '"' and not in_tab:
            in_str = not in_str
        elif ch == "'" and not in_str:
            in_tab = not in_tab
        elif not in_str and not in_tab:
            depth += ch == "("
            depth -= ch == ")"
            if depth < 0:
                return False
    return depth == 0 and not in_str and not in_tab


def generate(spec: dict) -> tuple[str, list[dict], list[str]]:
    """Returnerar (dax-text, måttposter, varningar). Kastar SpecError vid fel i specifikationen."""
    warns: list[str] = []
    table = spec.get("matttabell", "Mått")
    measures = spec.get("matt", [])
    if not measures:
        raise SpecError("Specifikationen saknar mått ('matt').")
    names = [m.get("namn") for m in measures]
    if any(not n for n in names):
        raise SpecError("Varje mått måste ha ett namn ('namn').")
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        raise SpecError(f"Måttnamn förekommer flera gånger: {', '.join(sorted(dup))}")
    known = set(names) | set(spec.get("befintliga_matt", []))
    rows = []
    for m in measures:
        expr = build_measure(m, spec)
        if not check_balance(expr):
            raise SpecError(f"'{m['namn']}': obalanserade parenteser eller citattecken i uttrycket.")
        missing = references(expr) - known
        if missing:
            raise SpecError(f"'{m['namn']}' hänvisar till mått som inte finns: {', '.join(sorted(missing))}. "
                            "Lägg till dem i 'matt' eller i 'befintliga_matt'.")
        if m.get("monster") == "mal" and not m.get("kolumn"):
            warns.append(f"'{m['namn']}' är ett fast målvärde ({m['varde']}) – källa: {m['kalla']}. Kontrollera mot beslutat dokument.")
        if m.get("monster") in ("forandring", "forandring_procent", "foregaende_ar", "rullande_12", "rullande_12_kvot", "ackumulerat_ar") \
                and not spec.get("datum"):
            warns.append(f"'{m['namn']}' kräver en datumtabell markerad som datumtabell. Ange 'datum' i specifikationen.")
        if m.get("monster") == "status" and m.get("tolerans") is not None and not m.get("tolerans_kalla"):
            warns.append(f"'{m['namn']}': toleransen {m['tolerans']} saknar källa ('tolerans_kalla') – bekräfta med verksamheten.")
        rows.append({**m, "uttryck": expr, "beskrivning": m.get("beskrivning") or DESCR[m["monster"]]})

    lines = [f"// {spec.get('titel', 'Måttbibliotek')}",
             "// Genererad av Skillverkets dax_bibliotek.py. Granska varje mått innan det används i beslutsunderlag.",
             f"// Måtten läggs i tabellen {q_table(table)} som måste finnas i modellen.",
             "// Kör i DAX-frågevyn och välj 'Update model with changes' för att lägga in måtten i modellen.",
             "// Formatsträngar sätts i modellen (Måttverktyg > Format) – se dokumentationen.",
             "", "DEFINE"]
    for r in rows:
        for dl in str(r["beskrivning"]).splitlines():
            lines.append(f"    /// {dl}")
        expr = r["uttryck"]
        lines.append(f"    MEASURE {q_table(table)}[{r['namn']}] =" + (expr if expr.startswith("\n") else " " + expr))
        lines.append("")
    eval_measures = [r for r in rows if r.get("monster") not in ("alttext",)][:12]
    d = spec.get("datum")
    if d and d.get("ar"):
        cols = ",\n        ".join(f"{dax_str(r['namn'])}, {ref(r['namn'])}" for r in eval_measures)
        lines += ["EVALUATE", "    SUMMARIZECOLUMNS (", f"        {q_table(d.get('tabell', 'Datum'))}[{d['ar']}],",
                  f"        {cols}", "    )"]
    else:
        cols = ",\n        ".join(f"{dax_str(r['namn'])}, {ref(r['namn'])}" for r in eval_measures)
        lines += ["EVALUATE", "    ROW (", f"        {cols}", "    )"]
    return "\n".join(lines) + "\n", rows, warns


DIRECTION = {"hog_ar_bra": "Högt är bra", "lag_ar_bra": "Lågt är bra", None: "Ingen riktning", "ingen": "Ingen riktning"}


def markdown_doc(spec: dict, rows: list[dict], warns: list[str]) -> str:
    out = [f"# {spec.get('titel', 'Måttbibliotek')}", ""]
    if spec.get("fiktiv"):
        out += ["> Fiktivt exempel (Exempelkommun). Tabell- och kolumnnamn, mål och toleranser är påhittade för demonstration.", ""]
    if spec.get("beskrivning"):
        out += [spec["beskrivning"], ""]
    out += [f"Måtten ligger i tabellen `{spec.get('matttabell', 'Mått')}`. Datumtabell: "
            f"`{spec.get('datum', {}).get('tabell', '–')}`.", "",
            "| Mått | Mönster | Beskrivning | Format | Riktning | Källa/kommentar |", "|---|---|---|---|---|---|"]
    for r in rows:
        src = r.get("kalla") or r.get("tolerans_kalla") or r.get("kommentar") or ""
        out.append(f"| {r['namn']} | {r['monster']} | {r['beskrivning']} | `{r.get('format', '')}` | "
                   f"{DIRECTION.get(r.get('riktning'), r.get('riktning'))} | {src} |")
    out += ["", "## Definitioner", ""]
    for r in rows:
        out += [f"### {r['namn']}", "", r["beskrivning"], "", "```dax",
                f"{r['namn']} =" + (r["uttryck"] if r["uttryck"].startswith("\n") else " " + r["uttryck"]), "```", ""]
    out += ["## Att kontrollera", "",
            "- Att tabell- och kolumnnamn stämmer med modellen och att datumtabellen är markerad som datumtabell.",
            "- Att mål och toleranser är beslutade och har angiven källa.",
            "- Att kvoter (andelar) räknas som kvot av summor, inte medel av kvoter.",
            "- Att saknade värden blir tomma (BLANK) och inte noll.",
            "- Att små tal skyddas enligt organisationens regler för röjandekontroll innan rapporten publiceras."]
    if warns:
        out += ["", "## Varningar från generatorn", ""] + [f"- {w}" for w in warns]
    return "\n".join(out) + "\n"


def html_doc(spec: dict, rows: list[dict], warns: list[str]) -> str:
    e = html.escape
    kw = r"\b(VAR|RETURN|CALCULATE|DIVIDE|SUM|AVERAGE|COUNTROWS|DISTINCTCOUNT|SAMEPERIODLASTYEAR|DATEADD|DATESINPERIOD|DATESYTD|REMOVEFILTERS|IF|ISBLANK|NOT|SWITCH|TRUE|BLANK|FORMAT|MAX|MIN|ABS|MONTH)\b"

    def hl(code):
        c = e(code)
        c = re.sub(r"(&quot;.*?&quot;)", r'<span class="s">\1</span>', c)
        c = re.sub(kw, r'<span class="k">\1</span>', c)
        return c
    cards = []
    groups: dict[str, list] = {}
    for r in rows:
        groups.setdefault(r.get("grupp", "Mått"), []).append(r)
    for g, rs in groups.items():
        cards.append(f'<h2>{e(g)}</h2>')
        for r in rs:
            expr = r["uttryck"]
            code = f"{r['namn']} =" + (expr if expr.startswith("\n") else " " + expr)
            meta = " · ".join(x for x in [r["monster"], r.get("format") and f"format {r['format']}",
                                          DIRECTION.get(r.get("riktning"), "")] if x)
            src = r.get("kalla") or r.get("tolerans_kalla") or ""
            cards.append(f'<article><header><h3>{e(r["namn"])}</h3><span>{e(meta)}</span></header>'
                         f'<p>{e(r["beskrivning"])}</p>' + (f'<p class="src">Källa: {e(src)}</p>' if src else "") +
                         f'<pre><code>{hl(code)}</code></pre></article>')
    wl = "".join(f"<li>{e(w)}</li>" for w in warns)
    fict = '<p class="fict">Fiktivt exempel – namn, mål och toleranser är påhittade för demonstration.</p>' if spec.get("fiktiv") else ""
    return f"""<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><title>{e(spec.get('titel', 'Måttbibliotek'))}</title>
<style>
body{{margin:0;background:#F4F6F7;color:#1B242C;font-family:'Segoe UI',system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:32px 36px 60px}}
h1{{font-family:Georgia,serif;font-size:30px;margin:0 0 6px}} .lead{{color:#55626B;margin:0 0 6px;max-width:80ch}}
.fict{{display:inline-block;background:#FFF4D6;border-left:4px solid #E3A72F;padding:6px 10px;font-size:13px}}
h2{{font-family:Georgia,serif;font-size:20px;margin:30px 0 10px;border-bottom:2px solid #1D4E5F;padding-bottom:4px}}
.grid{{display:block}} article{{background:#fff;border:1px solid #DCE2E5;padding:14px 18px;margin:0 0 12px;break-inside:avoid}}
article header{{display:flex;justify-content:space-between;gap:12px;align-items:baseline}} h3{{margin:0;font-size:16px}}
article header span{{font-size:12px;color:#55626B;white-space:nowrap}} article p{{margin:6px 0;font-size:14px}}
.src{{color:#9C3D1E;font-size:13px}}
pre{{background:#F7F8F9;border-left:3px solid #1D4E5F;padding:10px 12px;white-space:pre-wrap;overflow-wrap:anywhere;font-size:12.5px;line-height:1.45;margin:8px 0 0}}
code{{font-family:Consolas,'SF Mono',Menlo,monospace}} .k{{color:#1D4E5F;font-weight:700}} .s{{color:#9C3D1E}}
.warn{{background:#fff;border:1px solid #DCE2E5;padding:12px 18px;font-size:14px}}
@media (min-width:1100px){{.cols{{columns:2;column-gap:18px}}}}
</style></head><body><main>
<h1>{e(spec.get('titel', 'Måttbibliotek'))}</h1><p class="lead">{e(spec.get('beskrivning', ''))}</p>{fict}
<p class="lead">{len(rows)} mått i tabellen <code>{e(spec.get('matttabell', 'Mått'))}</code>. Klistra in .dax-filen i DAX-frågevyn i Power BI Desktop och välj <em>Update model with changes</em>.</p>
<div class="cols">{''.join(cards)}</div>
<h2>Att kontrollera</h2><div class="warn"><ul>
<li>Tabell- och kolumnnamn mot modellen; datumtabellen markerad som datumtabell.</li>
<li>Mål och toleranser beslutade, med källa. Saknade värden blir tomma, inte noll.</li>
<li>Små tal skyddas enligt organisationens regler för röjandekontroll.</li>{wl}</ul></div>
</main></body></html>"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Genererar ett måttbibliotek i DAX med dokumentation från en JSON-specifikation.")
    ap.add_argument("spec", nargs="?", help="måttspecifikation (JSON)")
    ap.add_argument("--ut", help="utfil för DAX (.dax)")
    ap.add_argument("--dok", help="utfil för dokumentation (.md)")
    ap.add_argument("--html", help="utfil för dokumentation (.html)")
    ap.add_argument("--exempel", action="store_true", help="skriv en exempelspecifikation till standard ut")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
        return 0
    if not a.spec or not a.ut:
        ap.error("ange specifikation och --ut (eller --exempel)")
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    try:
        dax, rows, warns = generate(spec)
    except SpecError as ex:
        print(f"FEL: {ex}")
        return 1
    Path(a.ut).parent.mkdir(parents=True, exist_ok=True)
    Path(a.ut).write_text(dax, encoding="utf-8")
    if a.dok:
        Path(a.dok).write_text(markdown_doc(spec, rows, warns), encoding="utf-8")
    if a.html:
        Path(a.html).write_text(html_doc(spec, rows, warns), encoding="utf-8")
    for w in warns:
        print(f"VARNING: {w}")
    pats = sorted({r['monster'] for r in rows})
    print(f"Skrev {a.ut}: {len(rows)} mått ({', '.join(pats)}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

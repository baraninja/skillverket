#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Kartor på DeSO- och RegSO-nivå för en kommun (eller ett län) från ett områdesextrakt och en JSON-specifikation.

Kartyper (fältet "typ"):
  koroplet  – områden färgade efter klass (andel, kvot, per invånare), med RegSO-gränser,
              kommungräns, inzoomning på centralorten, röjandekontroll av små tal och granskning
  oversikt  – referenskarta med numrerade områden (t.ex. RegSO med namn) och ett register

Utformat (efter --out): .svg (endast standardbiblioteket), .html (interaktiv med datatabell),
.png och .pdf (matplotlib – fungerar i Copilots kodmiljö).

    python deso_karta.py spec.json --out karta.svg
    python deso_karta.py spec.json --out karta.png --dpi 200
    python deso_karta.py spec.json --out karta.html --rapport granskning.json

Gränserna kommer från extraktet (deso_extrakt.py, SCB DeSO/RegSO 2025, CC0) och värdena från
specifikationen. Inget hittas på: områden utan värde visas som "Uppgift saknas" och värden som
inte klarar röjandeskyddet visas skrafferade som "Undertryckt". Fälten beskrivs i
references/specifikation.md.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def _shared_path():
    for p in [HERE, *HERE.parents]:
        if (p / "skillverket_lokalkarta.py").exists():
            return p
        if (p / "shared" / "scripts" / "skillverket_lokalkarta.py").exists():
            return p / "shared" / "scripts"
    return HERE


sys.path.insert(0, str(_shared_path()))
import skillverket_design as ad  # noqa: E402
import skillverket_lokalkarta as L  # noqa: E402
import deso_koder  # noqa: E402
import klassindelning as ki  # noqa: E402

SKYDDAT = {"..", "sekretess", "skyddat", "privacy", "x", "röjanderisk"}
OVERSIKT_FARGER = ["#DCE6EE", "#E9E2D3", "#DDE8DC", "#EADBE0", "#E4E0EE", "#F0E6CF"]


def find_resource(rel: str) -> Path | None:
    for p in [HERE.parent / rel, HERE / rel] + [q / "shared" / rel for q in [HERE, *HERE.parents]]:
        if p.exists():
            return p
    return None


def kommun_names() -> dict:
    p = find_resource("assets/geodata/omradeskoder.csv")
    if not p:
        return {}
    rows = csv.DictReader(io.StringIO(p.read_text(encoding="utf-8-sig")))
    return {r["kod"]: r for r in rows}


# ---------------------------------------------------------------- data


def value_state(v):
    if isinstance(v, dict):
        if str(v.get("status", "")).lower() in {"privacy", "sekretess", "skyddat"}:
            return "skyddat", None
        v = v.get("value", v.get("varde"))
    if v is None or (isinstance(v, str) and not v.strip()):
        return "saknas", None
    if isinstance(v, str) and v.strip().lower() in SKYDDAT:
        return "skyddat", None
    try:
        return "varde", float(str(v).replace(",", ".").replace("−", "-").replace(" ", "").replace(" ", ""))
    except ValueError:
        return "saknas", None


def load_data(spec: dict, base: Path) -> dict:
    data = dict(spec.get("data") or {})
    if spec.get("data_fil"):
        p = (base / spec["data_fil"]).resolve()
        text = p.read_text(encoding="utf-8-sig")
        dialect = csv.Sniffer().sniff(text[:4000], delimiters=",;\t")
        for r in csv.DictReader(io.StringIO(text), dialect=dialect):
            data[r[spec.get("kodkolumn", "kod")]] = r[spec.get("vardekolumn", "varde")]
    return data


def normalize_keys(d: dict, version: str | None, F: list, label="data") -> dict:
    out = {}
    wrong, nover, bad = [], [], []
    for k, v in (d or {}).items():
        p = deso_koder.parse(k)
        if p["niva"] not in ("deso", "regso"):
            bad.append(str(k))
            continue
        if p["version"] and version and p["version"] != version:
            wrong.append(str(k))
            continue
        if p["version"] is None:
            nover.append(str(k))
        out[p["kod"]] = v
    if bad:
        F.append(("FEL", f"{len(bad)} nycklar i {label} är inte DeSO/RegSO-koder och ritas inte: {', '.join(bad[:5])}."))
    if wrong:
        F.append(("FEL", f"{len(wrong)} koder i {label} avser en annan indelning än extraktet ({version}): "
                         f"{', '.join(wrong[:4])} – använd koppling DeSO 2018–2025 från SCB i stället för att rita dem."))
    if nover and label == "data":
        F.append(("VARNING", f"{len(nover)} koder saknar versionssuffix (t.ex. {nover[0]}). Kontrollera att data avser "
                             "2025 års indelning – i SCB:s databas betyder kod utan suffix DeSO 2018/RegSO 2020."))
    return out


def apply_disclosure(values: dict, spec: dict, F: list) -> tuple[dict, set, list]:
    """Röjandekontroll enligt användarens regel. Returnerar (värden, undertryckta koder, noter)."""
    rule = spec.get("rojandeskydd") or {}
    bas = {deso_koder.normalize(k) or k: v for k, v in (spec.get("bas") or {}).items()}
    tal = {deso_koder.normalize(k) or k: v for k, v in (spec.get("taljare") or {}).items()}
    supp, notes = set(), []
    if not rule:
        if spec.get("egna_data"):
            F.append(("VARNING", "Egna verksamhetsdata per område utan angiven röjanderegel. Ange 'rojandeskydd' med "
                                 "organisationens regel (se rojanderiskbedomning) innan kartan sprids."))
        return values, supp, notes
    min_bas = rule.get("min_bas")
    min_antal = rule.get("min_antal")
    if (min_bas or min_antal) and not bas and not tal:
        F.append(("FEL", "Röjanderegel angiven men 'bas' (nämnare) och 'taljare' saknas – regeln kan inte prövas."))
        return values, supp, notes
    for k in list(values):
        b = bas.get(k)
        t = tal.get(k)
        reasons = []
        if min_bas is not None and b is not None and b < min_bas:
            reasons.append("för liten bas")
        if min_antal is not None and t is not None:
            if t < min_antal:
                reasons.append("för få med egenskapen")
            if b is not None and 0 <= b - t < min_antal:
                reasons.append("nästan alla har egenskapen")
        if reasons:
            supp.add(k)
    if supp:
        rule_txt = rule.get("beskrivning") or ", ".join(
            x for x in [f"bas minst {min_bas}" if min_bas else "", f"minst {min_antal} i täljare och rest" if min_antal else ""] if x)
        notes.append(f"Undertryckt: {len(supp)} områden klarar inte röjanderegeln ({rule_txt}).")
        F.append(("OK", f"Röjanderegeln ({rule_txt}) undertrycker {len(supp)} områden."))
        if len(supp) == 1 and rule.get("total_publiceras", True):
            F.append(("VARNING", "Bara ett område är undertryckt. Om kommunens total publiceras kan värdet räknas fram "
                                 "(differensröjande) – undertryck ytterligare ett område eller slå ihop med ett grannområde."))
    else:
        F.append(("OK", "Inga områden faller under röjanderegeln."))
    return values, supp, notes


# ---------------------------------------------------------------- geometri och layout


def inset_bbox(spec, ex):
    z = spec.get("inzoomning")
    if not z:
        return None, None
    if z is True:
        z = {"typ": "centralort"}
    name = z.get("namn")
    if z.get("bbox"):
        return tuple(z["bbox"]), name or "Inzoomning"
    if z.get("koder"):
        fs = [ex.by[k] for k in z["koder"] if k in ex.by]
    else:
        fs = [f for f in ex.features if f["props"].get("typ") == "C"]
        name = name or "Centralorten"
        if len(fs) > 6:
            # Stora C-områden i utkanten gör annars inzoomningen nästan lika stor som kommunen.
            areas = sorted(L.rings_area(f["rings"]) for f in fs)
            med = areas[len(areas) // 2]
            fs = [f for f in fs if L.rings_area(f["rings"]) <= z.get("max_yta_faktor", 4) * med] or fs
    if not fs:
        return None, None
    return L.pad_bbox(L.bbox_union(f["bbox"] for f in fs), 0.03), name


def context_kommuner(view_bb, own: set):
    p = find_resource("assets/geodata/kommuner.json")
    if not p:
        return []
    gj = json.loads(p.read_text(encoding="utf-8"))
    out = []
    for f in gj["features"]:
        if f["properties"]["kod"] in own:
            continue
        rings = [r for poly in f["geometry"]["coordinates"] for r in poly]
        bb = L.bbox_of(rings)
        if bb[2] < view_bb[0] or bb[0] > view_bb[2] or bb[3] < view_bb[1] or bb[1] > view_bb[3]:
            continue
        out.append({"kod": f["properties"]["kod"], "namn": f["properties"]["namn"], "rings": rings})
    return out


def adjacency(features):
    seg_owner: dict = {}
    adj = {f["kod"]: set() for f in features}
    for f in features:
        for r in f["rings"]:
            n = len(r)
            for i in range(n):
                a, b = L._key(r[i]), L._key(r[(i + 1) % n])
                k = (a, b) if a <= b else (b, a)
                o = seg_owner.setdefault(k, f["kod"])
                if o != f["kod"]:
                    adj[o].add(f["kod"])
                    adj[f["kod"]].add(o)
    return adj


def greedy_colors(features, palette):
    adj = adjacency(features)
    col = {}
    for f in sorted(features, key=lambda f: -len(adj[f["kod"]])):
        used = {col[n] for n in adj[f["kod"]] if n in col}
        col[f["kod"]] = next((c for c in palette if c not in used), palette[0])
    return col


# ---------------------------------------------------------------- bygg kartan


def build(spec: dict, base: Path):
    F: list[tuple[str, str]] = []
    t = ad.theme(spec.get("uttryck", "datadriven"))
    ex_path = (base / spec["extrakt"]).resolve()
    if not ex_path.exists():
        raise SystemExit(f"Hittar inte extraktet {ex_path}. Skapa det med deso_extrakt.py.")
    ex = L.Extract(ex_path)
    version = str(ex.meta.get("version") or "").split("_")[0] or None
    niva = ex.meta.get("niva", "deso")
    typ = spec.get("typ", "koroplet")
    knames = kommun_names()
    own_kn = sorted({f["props"].get("kommun") for f in ex.features if f["props"].get("kommun")})
    kn_label = ", ".join(knames.get(k, {}).get("namn", k) for k in own_kn)

    # ---- data och klasser
    values, states, cls, colors, supp, extra_notes = {}, {}, None, [], set(), []
    if typ == "koroplet":
        raw = normalize_keys(load_data(spec, base), version, F)
        unknown = [k for k in raw if k not in ex.by]
        if unknown:
            F.append(("FEL", f"{len(unknown)} koder i data finns inte i extraktet och syns inte: {', '.join(unknown[:6])}."))
        for f in ex.features:
            st, v = value_state(raw.get(f["kod"]))
            states[f["kod"]] = st
            if st == "varde":
                values[f["kod"]] = v
        values, supp, extra_notes = apply_disclosure(values, spec, F)
        for k in supp:
            states[k] = "undertryckt"
            values.pop(k, None)
        if not values:
            raise SystemExit("Inga numeriska värden att rita.")
        kl = spec.get("klassning") or {}
        cls = ki.classify(values, kl.get("metod", "kvantiler"), kl.get("klasser", 5), breaks=kl.get("granser"),
                          reference=(spec.get("referens") or {}).get("varde"), round_breaks=kl.get("avrunda", True),
                          unit=spec.get("enhet", ""), decimals=kl.get("decimaler"))
        for w in cls["warnings"]:
            F.append(("VARNING", w))
        fcfg = spec.get("farg") or {}
        if fcfg.get("farger"):
            colors = list(fcfg["farger"])[: cls["k"]]
        elif cls["method"] == "divergerande":
            full = ad.diverging(kl.get("klasser", cls["k"]), fcfg.get("lag", "#B2182B"), fcfg.get("hog", "#2166AC"))
            colors = [full[i] for i in cls["color_index"]]
        else:
            colors = ad.sequential(cls["k"], fcfg.get("bas", "#1D5C8C"), light=fcfg.get("ljusast", 0.82),
                                   method=fcfg.get("metod", "mix"))
        if spec.get("matt") == "antal":
            F.append(("VARNING", "Absoluta tal på färgade ytor speglar mest områdenas storlek – visa andel eller per invånare."))
            extra_notes.append("Observera: kartan visar absoluta tal; DeSO har olika befolkning och yta.")

    def fill_of(kod):
        if typ == "oversikt":
            return over_col.get(kod, "#E6EAEE"), False
        st = states.get(kod)
        if st == "varde":
            v = round(values[kod], cls["data_decimals"])
            c = ki.assign(v, cls["edges"])
            if c is None:
                F.append(("FEL", f"{kod} ({v}) hamnar utanför klasserna."))
                return L.MISSING_FILL, False
            return colors[c], False
        if st in ("skyddat", "undertryckt"):
            return None, True
        return L.MISSING_FILL, False

    over_col = greedy_colors(ex.features, (spec.get("farg") or {}).get("farger", OVERSIKT_FARGER)) if typ == "oversikt" else {}

    # ---- layout
    W, H = spec.get("storlek", [1200, 840])
    M = 44
    sc = L.Scene(W, H, t)
    top = L.header(sc, spec.get("titel", ""), spec.get("undertitel"), M, 28, W * 0.72, spec.get("kicker"))
    top += 14
    ibb, iname = inset_bbox(spec, ex)
    foot_lines = []
    if spec.get("kalla"):
        k = spec["kalla"]
        foot_lines.append(k if k.lower().startswith("källa") else "Källa: " + k)
    foot_lines += list(spec.get("anmarkningar") or []) + extra_notes
    foot_lines.append(f"Gränser: SCB, {ex.meta.get('indelning', 'DeSO/RegSO')} (version {ex.meta.get('version', '–')}, CC0), "
                      f"förenklade {ex.meta.get('forenkling_m', '–')} m. Omgivande kommuner: SCB, Digitala gränser. {L.PROJ_NOTE}")
    foot_h = 0
    for ln in foot_lines:
        foot_h += len(ad.wrap(ln, W - 2 * M, 8, t["font_body"])) * 8 * 1.4
    if typ == "oversikt":
        foot_h += 8 * 1.4  # plats för en eventuell rad om för små områden
    bottom = H - M + 10 - foot_h - 10
    sidebar_w = 300 if typ == "oversikt" else 0
    if ibb:
        gap = 30
        colA = (M, top, (W - 2 * M - gap - sidebar_w) * 0.47, bottom - top)
        colB = (colA[0] + colA[2] + gap, top, W - 2 * M - colA[2] - gap - sidebar_w - (gap if sidebar_w else 0), bottom - top)
    else:
        colA = (M, top, W - 2 * M - 330, bottom - top)
        colB = (colA[0] + colA[2] + 30, top, 300, bottom - top)

    # Huvudkartan
    main_h = colA[3] if (ibb or typ == "oversikt") else colA[3]
    main_rect = (colA[0], colA[1] + 18, colA[2], main_h - 18 - (0 if ibb else 0))
    if ibb and typ == "koroplet":
        main_rect = (colA[0], colA[1] + 18, colA[2], colA[3] * 0.70)
    view = L.pad_bbox(ex.bbox, 0.03)
    proj = L.Proj(view, main_rect)
    pr = proj.rect
    sc.text(pr[0], colA[1] + 6, (spec.get("rubrik_huvudkarta") or (f"Hela {kn_label} kommun" if len(own_kn) == 1 else "Hela urvalet")).upper(),
            8.5, t["muted"], "bold", spacing=0.6)
    vis_bb = (proj.inv(main_rect[0], main_rect[1] + main_rect[3])[0], proj.inv(main_rect[0], main_rect[1] + main_rect[3])[1],
              proj.inv(main_rect[0] + main_rect[2], main_rect[1])[0], proj.inv(main_rect[0] + main_rect[2], main_rect[1])[1])
    clipA = sc.clip("klippA", rect=(main_rect[0] - 4, main_rect[1], main_rect[2] + 8, main_rect[3]))
    ctx = context_kommuner(vis_bb, set(own_kn)) if spec.get("kontext", True) else []

    def draw_panel(pj, clip, sw_area, sw_group, sw_outer, interactive, labels=None, ctx_labels=True):
        for c in ctx:
            sc.path(pj.rings(c["rings"]), fill=L.CONTEXT_FILL, stroke="#D2D4D7", sw=0.6, clip=clip, group="omgivning")
        for f in ex.features:
            fill, hatch = fill_of(f["kod"])
            attrs = {}
            if interactive:
                nm = f["props"].get("namn") or f["props"].get("regsonamn") or ""
                attrs["data-namn"] = f"{f['kod']}" + (f" ({nm})" if nm else "")
                st = states.get(f["kod"])
                attrs["data-varde"] = (fmt(values[f["kod"]]) if st == "varde" else
                                       {"skyddat": "skyddat (..)", "undertryckt": "undertryckt (röjanderegel)"}.get(st, "uppgift saknas")
                                       ) if typ == "koroplet" else ""
            sc.path(pj.rings(f["rings"]), fill=fill, hatch=hatch, stroke="#FFFFFF", sw=sw_area, clip=clip,
                    kod=f["kod"] if interactive else None, attrs=attrs, group="omraden")
        if gb["inre"] and sw_group:
            for ln in gb["inre"]:
                sc.line([pj(*p) for p in ln], stroke="#26313D", sw=sw_group, alpha=0.55, clip=clip, group="regsogranser")
        for ln in gb["yttre"]:
            sc.line([pj(*p) for p in ln], stroke="#1B2530", sw=sw_outer, clip=clip, group="kommungrans")
        if ctx_labels:
            for c in ctx:
                row = knames.get(c["kod"])
                if row and row.get("x"):
                    x, y = pj(float(row["x"]), float(row["y"]))
                    cr = sc.clips[clip]["rect"]
                    if cr[0] + 30 < x < cr[0] + cr[2] - 30 and cr[1] + 10 < y < cr[1] + cr[3] - 6:
                        sc.try_label(x, y, c["namn"], 8, "#8A96A3", italic=True, halo=True, clip=clip)

    def fmt(v):
        return ki.fmt(round(v, cls["decimals"]), cls["decimals"]) + (" " + spec["enhet"] if spec.get("enhet") else "")

    group_key = spec.get("gransniva", "regso" if niva == "deso" else None)
    gb = L.shared_boundaries(ex.features, (lambda f: f["props"].get(group_key)) if group_key else (lambda f: 0))
    if not group_key:
        gb["inre"] = []

    numbers = {}
    if typ == "oversikt":
        order = sorted(ex.features, key=lambda f: f["kod"])
        numbers = {f["kod"]: i + 1 for i, f in enumerate(order)}
    lab_pts = {}

    labelled: set = set()

    def label_numbers(pj, clip, size, factor=0.6):
        cr = sc.clips[clip]["rect"]
        for f in sorted(ex.features, key=lambda f: -abs(L.rings_area(f["rings"]))):
            if f["kod"] in labelled:
                continue
            if f["kod"] not in lab_pts:
                lab_pts[f["kod"]] = L.label_point(f["rings"])
            x, y = pj(lab_pts[f["kod"]][0], lab_pts[f["kod"]][1])
            r_pt = lab_pts[f["kod"]][2] * pj.s
            if r_pt < size * factor:
                continue
            if not (cr[0] < x < cr[0] + cr[2] and cr[1] < y < cr[1] + cr[3]):
                continue
            if sc.try_label(x, y + size * 0.35, str(numbers[f["kod"]]), size, "#1B2530", "bold", halo=True, clip=clip,
                            bounds=(cr[0], cr[1], cr[0] + cr[2], cr[1] + cr[3])):
                labelled.add(f["kod"])

    def label_groups(pj, clip, size):
        """Namnetiketter för RegSO (grupper av DeSO) – placeras i gruppens största DeSO."""
        cr = sc.clips[clip]["rect"]
        groups: dict = {}
        for f in ex.features:
            g = f["props"].get("regso")
            if g:
                groups.setdefault(g, []).append(f)
        cand = []
        for g, fs in groups.items():
            big = max(fs, key=lambda f: abs(L.rings_area(f["rings"])))
            x, y, r = L.label_point(big["rings"])
            tot = sum(abs(L.rings_area(f["rings"])) for f in fs)
            name = big["props"].get("regsonamn") or g
            cand.append((tot, name, x, y))
        for tot, name, X, Y in sorted(cand, key=lambda c: c[0]):
            x, y = pj(X, Y)
            if not (cr[0] + 20 < x < cr[0] + cr[2] - 20 and cr[1] + 10 < y < cr[1] + cr[3] - 10):
                continue
            sc.try_label(x, y + size * 0.35, name, size, "#1B2530", "semibold", halo=True, clip=clip,
                         bounds=(cr[0], cr[1], cr[0] + cr[2], cr[1] + cr[3]))

    draw_panel(proj, clipA, 0.3 if ibb else 0.5, 0.55, 1.3, interactive=not ibb)
    # Inzoomningsram
    if ibb:
        x0, y0 = proj(ibb[0], ibb[3])
        x1, y1 = proj(ibb[2], ibb[1])
        sc.rect(x0, y0, x1 - x0, y1 - y0, fill=None, stroke="#1B2530", sw=1.1)
        sc.text(x1 + 4, y0 + 9, "A", 9, "#1B2530", "bold", halo=True)
    L.north_arrow(sc, pr[0] + pr[2] - 12, main_rect[1] + 4, 15)
    L.scale_bar(sc, proj, pr[0] + 2, main_rect[1] + main_rect[3] - 18, max_w=min(120, pr[2] * 0.3))

    # Inzoomning
    iproj = None
    if ibb:
        ir_h = colB[3] - 18 if typ == "oversikt" else colB[3] * 0.70
        irect = (colB[0], colB[1] + 18, colB[2], ir_h)
        iproj = L.Proj(ibb, irect)
        sc.text(colB[0], colB[1] + 6, f"A  {iname}".upper(), 8.5, t["muted"], "bold", spacing=0.6)
        clipB = sc.clip("klippB", rect=irect)
        draw_panel(iproj, clipB, 0.7, 1.0, 1.6, interactive=True, ctx_labels=False)
        sc.rect(*irect, fill=None, stroke="#B5BEC8", sw=0.6)
        if typ == "oversikt":
            label_numbers(iproj, clipB, 8.5)
        elif spec.get("etiketter") == "regso" and niva == "deso":
            label_groups(iproj, clipB, 7.4)
        L.scale_bar(sc, iproj, irect[0] + 10, irect[1] + irect[3] - 22, max_w=100)

    if typ == "oversikt":
        label_numbers(proj, clipA, 8.5)
        if iproj:
            label_numbers(iproj, clipB, 7, 0.35)
        label_numbers(proj, clipA, 7, 0.35)
        missing = [numbers[k] for k in numbers if k not in labelled]
        if missing:
            F.append(("VARNING", f"{len(missing)} områden är för små för nummer i kartan: {', '.join(map(str, sorted(missing)))}."))
            foot_lines.insert(1, f"För små för nummer i kartan: {', '.join(map(str, sorted(missing)))} (se datatabellen i HTML-versionen).")
        else:
            F.append(("OK", "Alla områden har nummer i kartan."))

    # ---- teckenförklaring, register och noter
    n_by = {"varde": 0, "saknas": 0, "skyddat": 0, "undertryckt": 0}
    for k, st in states.items():
        n_by[st] = n_by.get(st, 0) + 1
    legend_entries = []
    if typ == "koroplet":
        if ibb:
            lx, ly, lw = colA[0], main_rect[1] + main_rect[3] + 26, colA[2] * 0.62
        else:
            lx, ly, lw = colB[0], colB[1] + 10, colB[2]
        rows = [{"label": lab, "fill": c, "count": n} for lab, c, n in zip(cls["labels"], colors, cls["counts"])]
        if n_by["undertryckt"]:
            rows.append({"label": "Undertryckt (röjanderegel)", "fill": None, "hatch": True, "count": n_by["undertryckt"], "gap": True})
        if n_by["skyddat"]:
            rows.append({"label": "Skyddat värde (..)", "fill": None, "hatch": True, "count": n_by["skyddat"],
                         "gap": not n_by["undertryckt"]})
        if n_by["saknas"]:
            rows.append({"label": "Uppgift saknas", "fill": L.MISSING_FILL, "count": n_by["saknas"],
                         "gap": not (n_by["undertryckt"] or n_by["skyddat"])})
        legend_entries = [r["label"] for r in rows]
        sub = spec.get("legendtext") or f"{cls['method_sv'].split(' –')[0]}, {cls['k']} klasser"
        ly2 = L.legend(sc, lx, ly, lw, spec.get("variabel", "Värde"), rows, sub=sub)
        ref = spec.get("referens")
        nx, nw = (colA[0] + colA[2] * 0.68, colA[2] * 0.32) if ibb else (lx, lw)
        ny = ly if ibb else ly2 + 14
        lines = []
        if ref and ref.get("varde") is not None:
            lines.append((f"{ref.get('etikett', 'Referens')}: {fmt(float(ref['varde']))}", "bold"))
        lines.append((f"{len(ex.features)} {'DeSO' if niva == 'deso' else 'RegSO'}-områden", "normal"))
        if group_key and niva == "deso":
            lines.append(("Mörkare linjer: RegSO-gränser", "normal"))
        for s, wgt in lines:
            ny = sc.para(nx, ny + 2, s, 9.5, nw, t["text"] if wgt == "bold" else t["muted"], wgt, lh=1.3) + 2
        # Rangordnade extremvärden i inzoomningens kolumn
        if ibb:
            bx, by_, bw = colB[0], irect[1] + irect[3] + 26, colB[2]
            hi = sorted(values.items(), key=lambda kv: -kv[1])[:3]
            lo = sorted(values.items(), key=lambda kv: kv[1])[:3]

            def nm(k):
                p = ex.by[k]["props"]
                return p.get("regsonamn") or p.get("namn") or k

            half = bw / 2 - 10
            for col_i, (head, items) in enumerate([("Högst", hi), ("Lägst", lo)]):
                xx = bx + col_i * (half + 20)
                sc.text(xx, by_, head, 10.5, t["text"], "bold")
                yy = by_ + 17
                for k, v in items:
                    sc.text(xx, yy, fmt(v), 10, t["text"], "bold")
                    label = f"{nm(k)} ({k})"
                    for ln in ad.wrap(label, half - 58, 9, t["font_body"])[:2]:
                        sc.text(xx + 56, yy, ln, 9, t["muted"])
                        yy += 11.5
                    yy += 5
    else:
        # Register över numrerade områden
        rx, ry = W - M - sidebar_w + 14, top + 6
        sc.text(rx, ry, (spec.get("registerrubrik") or "Områden").upper(), 8.5, t["muted"], "bold", spacing=0.6)
        ry += 16
        items = sorted(numbers.items(), key=lambda kv: kv[1])
        ncol = 2 if len(items) > 30 else 1
        per = -(-len(items) // ncol)
        colw = (sidebar_w - 14) / ncol
        fs = 7.6 if len(items) > 40 else 8.5
        lh = min(13.5, (bottom - ry) / max(per, 1))
        for i, (k, nr) in enumerate(items):
            c, r_ = divmod(i, per)
            xx, yy = rx + c * colw, ry + r_ * lh
            p = ex.by[k]["props"]
            name = p.get("namn") or p.get("regsonamn") or k
            sc.text(xx + 14, yy, str(nr), fs, t["text"], "bold", anchor="end")
            sc.text(xx + 18, yy, ad.wrap(name, colw - 22, fs, t["font_body"])[0], fs, t["text"])
        legend_entries = [f"{len(items)} områden"]

    L.footer(sc, foot_lines, M, H - M + 10, W - 2 * M)

    # ---- granskning
    if typ == "koroplet":
        drawn = len(ex.features)
        F.append(("OK", f"Alla {drawn} områden i extraktet är ritade."))
        if cls["edges"][0] > cls["min"] + 1e-9 or cls["edges"][-1] < cls["max"] - 1e-9:
            F.append(("FEL", "Klassgränserna täcker inte dataomfånget."))
        else:
            F.append(("OK", "Klassgränserna täcker hela dataomfånget."))
        if len(set(colors)) != len(colors):
            F.append(("FEL", "Två klasser har samma färg."))
        if n_by["saknas"]:
            F.append(("OK" if n_by["saknas"] < drawn * 0.2 else "VARNING",
                      f"{n_by['saknas']} områden saknar uppgift och visas grå med egen post i teckenförklaringen."))
        pairs = ad.distinguishable(colors) if len(colors) > 1 else []
        if pairs:
            F.append(("VARNING", f"{len(pairs)} färgpar kan vara svåra att skilja för personer med nedsatt färgseende."))
    if not spec.get("kalla"):
        F.append(("FEL", "Källa saknas. Ange 'kalla' med tabell-id och hämtdatum."))
    else:
        F.append(("OK", "Källa anges i kartan."))
    if typ == "koroplet" and "SCB" in spec.get("kalla", "") and not any("CKM" in x or "slumpmässig" in x for x in foot_lines):
        F.append(("VARNING", "SCB inför slumpmässigt röjandeskydd (CKM) från referensår 2025 – kontrollera tabellnoten och lägg en not om det gäller data."))

    meta = {"typ": typ, "niva": niva, "extrakt": ex.meta, "antal_omraden": len(ex.features),
            "legend": legend_entries, "kalla": spec.get("kalla"), "granskning": [{"niva": a, "text": b} for a, b in F]}
    if cls:
        meta["klasser"] = {"metod": cls["method"], "granser": cls["edges"], "antal": cls["counts"], "farger": colors}
        meta["tillstand"] = n_by
    title = spec.get("titel", "Karta")
    desc = alt_text(spec, ex, cls, values, n_by, kn_label, typ)
    table_head, table_rows = [], []
    for f in ex.features:
        p = f["props"]
        nm = p.get("namn") or p.get("regsonamn") or ""
        if typ == "koroplet":
            st = states.get(f["kod"])
            table_rows.append([f["kod"], nm, fmt(values[f["kod"]]) if st == "varde" else
                               {"skyddat": "..", "undertryckt": "undertryckt"}.get(st, "–")])
        else:
            table_rows.append([numbers[f["kod"]], f["kod"], nm])
    table_head = ["Kod", "RegSO" if niva == "deso" else "Namn", spec.get("variabel", "Värde")] if typ == "koroplet" else ["Nr", "Kod", "Namn"]
    return sc, meta, F, title, desc, table_head, table_rows, foot_lines


def alt_text(spec, ex, cls, values, n_by, kn_label, typ):
    niva = "DeSO" if ex.meta.get("niva", "deso") == "deso" else "RegSO"
    if typ != "koroplet":
        return f"Översiktskarta över {kn_label} med {len(ex.features)} numrerade {niva}-områden och ett register med namn."
    hi = max(values.items(), key=lambda kv: kv[1])
    lo = min(values.items(), key=lambda kv: kv[1])

    def nm(k):
        p = ex.by[k]["props"]
        return f"{k}" + (f" ({p.get('regsonamn') or p.get('namn')})" if (p.get('regsonamn') or p.get('namn')) else "")

    u = spec.get("enhet", "")
    s = (f"Koropletkarta över {kn_label} på {niva}-nivå: {spec.get('variabel', 'värde')}. "
         f"{cls['k']} klasser ({cls['method_sv'].split(' –')[0].lower()}): " + "; ".join(cls["labels"]) + ". "
         f"Högst {nm(hi[0])} med {ki.fmt(hi[1], cls['decimals'])} {u}, lägst {nm(lo[0])} med {ki.fmt(lo[1], cls['decimals'])} {u}. ")
    if n_by.get("undertryckt") or n_by.get("skyddat"):
        s += f"{n_by.get('undertryckt', 0) + n_by.get('skyddat', 0)} områden är skyddade eller undertryckta. "
    if n_by.get("saknas"):
        s += f"{n_by['saknas']} områden saknar uppgift. "
    return s + "Datatabell finns i HTML-versionen."


def main(argv=None):
    a = argparse.ArgumentParser(description="Rita DeSO/RegSO-kartor från ett områdesextrakt och en JSON-specifikation.")
    a.add_argument("spec", help="Specifikation (JSON)")
    a.add_argument("--out", required=True, help="Utfil: .svg, .html, .png eller .pdf")
    a.add_argument("--dpi", type=int, default=200)
    a.add_argument("--rapport", help="Skriv granskning och metadata som JSON")
    x = a.parse_args(argv)
    sp = Path(x.spec)
    spec = json.loads(sp.read_text(encoding="utf-8"))
    sc, meta, F, title, desc, th, tr, notes = build(spec, sp.parent)
    out = Path(x.out)
    L.save(sc, out, title, desc, meta, th, tr, notes, x.dpi)
    print(f"Skrev {out} ({meta['typ']}, {meta['antal_omraden']} områden).")
    if meta.get("klasser"):
        k = meta["klasser"]
        print("Klasser: " + "; ".join(f"{lab} ({n})" for lab, n in zip(meta["legend"], k["antal"])))
    order = {"FEL": 0, "VARNING": 1, "OK": 2}
    print("Granskning:")
    for lvl, txt in sorted(F, key=lambda f: order[f[0]]):
        print(f"  [{lvl}] {txt}")
    n_err = sum(f[0] == "FEL" for f in F)
    print(f"Resultat: {'godkänd' if not n_err else f'{n_err} fel att rätta'} – granska även bilden visuellt.")
    print(f"Alt-text: {desc}")
    if x.rapport:
        Path(x.rapport).write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())

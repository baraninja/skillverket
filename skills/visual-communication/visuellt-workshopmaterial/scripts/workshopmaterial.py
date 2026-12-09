#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Bygger visuellt workshopmaterial från en JSON-specifikation.

Materialtyper (fältet "typ" i varje post under "material"):
  intressentkarta     ringar runt frågan, valfria sektorer och påminnelser om bortglömda grupper
  paverkan-intresse   2 × 2 med påverkan och intresse (stöd för kontaktplanering, inte rangordning)
  prioriteringsmatris 2 × 2 med nytta och insats (stöd för samtal, inte beslut)
  swot                styrkor, svagheter, möjligheter och hot
  fyrfalt             egen 2 × 2 med valfria axlar och fält
  kundresa            faser × rader, med valfri känslokurva
  retro               kolumner (t.ex. Fortsätt, Sluta, Börja) och en åtgärdsrad
  prickrostning       numrerade alternativ med prickytor, valfritt slumpad ordning

Utdata:
  --pdf FIL        utskriftsfärdig PDF, ett arbetsblad per sida (A3 eller A4, inbäddade typsnitt)
  --svg-mapp MAPP  en SVG per arbetsblad (title/desc för skärmläsare)
  --pptx FIL       arbetsbladen som redigerbara former, en bild per blad i pappersformatet
  --drawio FIL     arbetsbladen som sidor i en draw.io-fil (redigerbar, öppet format)
  --png-mapp MAPP  PNG per blad att lägga som låst bakgrund i en digital whiteboard
  --facilitator FIL  facilitatorsbilder 16:9 (titel, agenda, instruktion per övning, nästa steg)
  --exempel        skriver ut en exempelspecifikation

Exempel:
  python workshopmaterial.py spec.json --pdf blad.pdf --pptx blad.pptx --facilitator facilitator.pptx
  python workshopmaterial.py spec.json --svg-mapp ut/ --drawio blad.drawio --png-mapp ut/

Kräver skillverket_design.py, skillverket_ritning.py och skillverket_tryck.py (samma mapp), matplotlib för PDF/PNG och
python-pptx för PPTX. Gör inga nätverksanrop och raderar inga filer. Licens CC BY 4.0 (Skillverket).
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skillverket_design import check_theme, contrast_ratio, load_profile, mix, readable_text, theme  # noqa: E402
from skillverket_ritning import Scene  # noqa: E402
import skillverket_tryck as tr  # noqa: E402

TYPER = ["intressentkarta", "paverkan-intresse", "prioriteringsmatris", "swot", "fyrfalt", "kundresa", "retro",
         "prickrostning"]

# Förval för 2 × 2-typerna. Fältordning: övre vänster, övre höger, nedre vänster, nedre höger.
FYRFALT = {
    "paverkan-intresse": {
        "x": ("Intresse", "lågt", "högt"), "y": ("Påverkan", "låg", "hög"),
        "falt": [("Håll nöjda", "Vad behöver de veta för att inte överraskas?"),
                 ("Samverka nära", "Hur involverar vi dem tidigt och löpande?"),
                 ("Följ och bevaka", "Vilka signaler ska vi hålla koll på?"),
                 ("Håll informerade", "Vilka kanaler når dem enklast?")],
        "not": "Placeringen är ett stöd för kontaktplanering – inte ett mått på vems behov som räknas.",
        "metod": "Påverkan–intresse efter Mendelow (1981)",
    },
    "prioriteringsmatris": {
        "x": ("Insats", "liten", "stor"), "y": ("Nytta", "liten", "stor"),
        "falt": [("Gör först", "Stor nytta, liten insats"), ("Planera", "Stor nytta, stor insats"),
                 ("Gör om tid finns", "Liten nytta, liten insats"), ("Ifrågasätt", "Liten nytta, stor insats")],
        "not": "Placeringen är gruppens gemensamma bedömning – underlag för samtal, inte ett beslut.",
        "metod": "Nytta–insats-matris (etablerad praxis)",
    },
    "swot": {
        "x": None, "y": None, "kolumner": ("Hjälper", "Hindrar"), "rader": ("Inre faktorer", "Yttre faktorer"),
        "falt": [("Styrkor", "Vad gör vi bra i dag?"), ("Svagheter", "Vad saknas eller fungerar sämre?"),
                 ("Möjligheter", "Vad i omvärlden kan vi dra nytta av?"), ("Hot", "Vad i omvärlden kan försvåra?")],
        "not": "Skriv konkreta iakttagelser – gärna med exempel – i stället för allmänna värdeord.",
        "metod": "SWOT (etablerad praxis)",
    },
}

EXEMPEL = {
    "workshop": {"titel": "Ny e-tjänst för parkeringstillstånd", "datum": "2027-03-04",
                 "arrangor": "Exempelkommun (fiktivt exempel)", "plats": "Stadshuset, sal 2"},
    "uttryck": "pedagogisk", "format": "A3", "liggande": True,
    "material": [
        {"id": "intressenter", "typ": "intressentkarta", "rubrik": "Vilka berörs av e-tjänsten?",
         "instruktion": "Skriv en intressent per lapp. Placera lappen närmare mitten ju mer direkt berörd den är.",
         "tid_min": 15, "centrum": "Parkeringstillstånd för rörelsehindrade",
         "sektorer": ["Invånare", "Förvaltning", "Politik", "Externa"],
         "paminnelser": ["Barn och unga", "Personer med funktionsnedsättning", "Anhöriga och ombud"]},
        {"id": "prioritering", "typ": "prickrostning", "rubrik": "Vilka förbättringar ska vi pröva först?",
         "prickar": 3, "max_per_alternativ": 1, "blanda": True, "fro": 7,
         "alternativ": ["Ansök med e-legitimation", "Ladda upp läkarintyg digitalt", "Se var ärendet befinner sig",
                        "Påminnelse innan tillståndet går ut", "Ansök via ombud", "Lättläst information"]},
    ],
    "facilitator": {
        "agenda": [{"tid": "09.00", "block": "Välkommen och syfte"}, {"tid": "09.15", "block": "Intressentkarta"},
                   {"tid": "09.45", "block": "Prickröstning"}, {"tid": "10.15", "block": "Nästa steg"}],
        "ovningar": [{"material": "intressenter", "syfte": "Se alla som berörs innan vi designar.",
                      "steg": ["Skriv enskilt i 5 minuter, en intressent per lapp.", "Placera lapparna i par.",
                               "Gå igenom kartan tillsammans: vem saknas?"], "tid_min": 15}],
        "nasta_steg": ["Sammanställ kartan i en tabell", "Bjud in två saknade grupper till nästa träff"],
    },
}


class SpecFel(Exception):
    pass


# ---------------------------------------------------------------- validering

def validera(spec: dict) -> list[str]:
    """Kontrollerar specifikationen. Returnerar varningar; kastar SpecFel vid fel som stoppar."""
    varn = []
    if not isinstance(spec.get("material"), list) or not spec["material"]:
        raise SpecFel("Specifikationen saknar 'material' (en lista med minst ett arbetsblad).")
    ids = set()
    for i, m in enumerate(spec["material"], 1):
        typ = m.get("typ")
        if typ not in TYPER:
            raise SpecFel(f"Material {i}: okänd typ '{typ}'. Välj bland: {', '.join(TYPER)}.")
        mid = m.get("id") or f"blad-{i}"
        if mid in ids:
            raise SpecFel(f"Material {i}: id '{mid}' används två gånger.")
        ids.add(mid)
        m["id"] = mid
        if not m.get("rubrik"):
            raise SpecFel(f"Material '{mid}': 'rubrik' saknas – skriv en fråga eller uppgift som rubrik.")
        if typ == "prickrostning":
            alt = m.get("alternativ") or []
            if len(alt) < 2:
                raise SpecFel(f"Material '{mid}': prickröstning kräver minst två alternativ.")
            if len(alt) > 16:
                raise SpecFel(f"Material '{mid}': högst 16 alternativ per blad – gruppera eller dela upp.")
            p = int(m.get("prickar", max(1, round(len(alt) / 3))))
            if p >= len(alt):
                varn.append(f"Material '{mid}': {p} prickar på {len(alt)} alternativ ger svag sållning "
                            "(vanlig tumregel är ungefär en tredjedel av antalet alternativ).")
        if typ == "kundresa":
            if not m.get("faser"):
                raise SpecFel(f"Material '{mid}': kundresa kräver 'faser'.")
            if len(m["faser"]) > 7:
                varn.append(f"Material '{mid}': fler än 7 faser blir trångt på ett blad.")
        if typ == "retro" and m.get("kolumner") and not 2 <= len(m["kolumner"]) <= 5:
            raise SpecFel(f"Material '{mid}': retro kräver 2–5 kolumner.")
        if typ == "fyrfalt" and len(m.get("falt", [])) != 4:
            raise SpecFel(f"Material '{mid}': fyrfält kräver exakt fyra 'falt'.")
        if typ == "intressentkarta" and len(m.get("sektorer", [])) > 8:
            raise SpecFel(f"Material '{mid}': högst åtta sektorer.")
        text = json.dumps(m, ensure_ascii=False)
        if re.search(r"\b(?:(?:19|20)\d{6}[-+]?|\d{6}[-+])\d{4}\b", text):
            raise SpecFel(f"Material '{mid}': innehållet ser ut att innehålla ett personnummer – ta bort det.")
    fac = spec.get("facilitator") or {}
    for o in fac.get("ovningar", []):
        if o.get("material") and o["material"] not in ids:
            varn.append(f"Facilitatorsbild: övningen hänvisar till okänt material '{o['material']}'.")
    return varn


def blandad_ordning(alternativ: list[str], fro: int) -> list[tuple[int, str]]:
    """Slumpar ordningen reproducerbart och numrerar 1..n i den nya ordningen (motverkar ordningseffekt)."""
    idx = list(range(len(alternativ)))
    random.Random(fro).shuffle(idx)
    return [(n + 1, alternativ[i]) for n, i in enumerate(idx)]


# ---------------------------------------------------------------- ritning

class Ritare:
    def __init__(self, spec: dict, profil: dict | None = None):
        self.spec = spec
        self.t = theme(spec.get("uttryck", "pedagogisk"), profil)
        self.font = self.t["font_body"]
        self.hfont = self.t["font_heading"]
        fmt = spec.get("format", "A3")
        self.W, self.H = tr.paper_pt(fmt, landscape=spec.get("liggande", True))
        self.m = tr.mm(12 if fmt in ("A3", "A2", "A1") else 10)
        self.k = self.W / tr.paper_pt("A3", True)[0]  # skalfaktor för typografin
        self.ws = spec.get("workshop", {})
        pal = self.t["palette"]
        self.tints = [mix(c, "#FFFFFF", 0.86) for c in pal[:6]]
        self.edges = [mix(c, "#FFFFFF", 0.35) for c in pal[:6]]

    def s(self, v):
        return v * max(0.72, self.k)

    def scen(self, m: dict) -> Scene:
        sc = Scene(self.W, self.H, bg="#FFFFFF", title=f"{m['rubrik']} – arbetsblad",
                   desc=self.beskrivning(m), font=self.font, font_web=self.t["font_web"])
        return sc

    def beskrivning(self, m):
        typ = m["typ"]
        if typ in FYRFALT or typ == "fyrfalt":
            f = [x[0] if isinstance(x, (list, tuple)) else x.get("namn", "") for x in self.fyrfalt_def(m)["falt"]]
            return f"Arbetsblad med fyra fält: {', '.join(f)}. {m.get('instruktion', '')}".strip()
        if typ == "intressentkarta":
            return f"Intressentkarta med ringar runt '{m.get('centrum', m['rubrik'])}'. Sektorer: {', '.join(m.get('sektorer', [])) or 'inga'}."
        if typ == "kundresa":
            return f"Kundresa med faserna {', '.join(m['faser'])} och raderna {', '.join(self.kundresa_rader(m))}."
        if typ == "retro":
            return f"Retrospektiv med kolumnerna {', '.join(c[0] for c in self.retro_kolumner(m))} och en åtgärdsrad."
        if typ == "prickrostning":
            return "Prickröstning. Alternativ: " + "; ".join(f"{n}. {a}" for n, a in self.alternativ(m)) + "."
        return m["rubrik"]

    # ------------------------------------------------------------ ram
    def ram(self, sc: Scene, m: dict, nr: int, antal: int):
        t, W, H, M = self.t, self.W, self.H, self.m
        acc = t["accent"]
        sc.rect(0, 0, W, tr.mm(4), fill=acc, name="Dekorlinje")
        etikett = f"ARBETSBLAD {nr} AV {antal}" + (f"  ·  {self.ws['titel'].upper()}" if self.ws.get("titel") else "")
        tr.put_text(sc, M, M + tr.mm(1), W * 0.6, etikett, self.s(8.5), bold=True, color=acc, tracking=0.6)
        fw = W * 0.27
        rub = tr.put_text(sc, M, M + tr.mm(7), W - 2 * M - fw - tr.mm(10), m["rubrik"], self.s(25), font=self.hfont,
                          bold=True, color=t["text"], lh=1.1)
        y = rub["y"] + rub["h"] + tr.mm(2)
        instr = m.get("instruktion")
        if instr:
            it = tr.put_text(sc, M, y, W - 2 * M - fw - tr.mm(10), instr, self.s(11.5), color=t["muted"], lh=1.3)
            y = it["y"] + it["h"]
        # Fält att fylla i, uppe till höger
        fx = W - M - fw
        falt = ["Grupp", "Datum"]
        fy = M + tr.mm(7)
        for i, f in enumerate(falt):
            yy = fy + i * tr.mm(9)
            tr.put_text(sc, fx, yy, tr.mm(18), f, self.s(9.5), color=t["muted"])
            sc.line([(fx + tr.mm(18), yy + tr.mm(5)), (W - M, yy + tr.mm(5))], stroke=t["muted"], sw=0.6)
        if m.get("tid_min"):
            pill_w = tr.mm(26)
            sc.rect(fx, fy + tr.mm(19), pill_w, tr.mm(7), fill=mix(acc, "#FFFFFF", 0.85), rx=tr.mm(3.5), name="Tid")
            tr.put_text(sc, fx, fy + tr.mm(19), pill_w, f"Tid: {m['tid_min']} min", self.s(9.5), bold=True,
                        color=t["text"], align="center", h=tr.mm(7), valign="middle")
        top = max(y, fy + tr.mm(28 if m.get("tid_min") else 16)) + tr.mm(6)
        # Sidfot
        fot_y = H - M - tr.mm(4)
        sc.line([(M, fot_y - tr.mm(2.5)), (W - M, fot_y - tr.mm(2.5))], stroke="#D9D9D9", sw=0.5)
        vanster = " · ".join(x for x in [self.ws.get("arrangor"), self.ws.get("titel"), self.ws.get("datum")] if x)
        tr.put_text(sc, M, fot_y, W * 0.5, vanster, self.s(8), color=t["muted"])
        hoger = "Mall: Skillverket, CC BY 4.0" + (f" · Metod: {m['metod']}" if m.get("metod") else "")
        tr.put_text(sc, W * 0.45, fot_y, W * 0.55 - M, hoger, self.s(8), color=t["muted"], align="right")
        return M, top, W - 2 * M, fot_y - tr.mm(5) - top

    def bricka(self, sc, x, y, nr, farg):
        r = tr.mm(4.2) * max(0.8, self.k)
        sc.ellipse(x + r, y + r, r, fill=farg)
        tr.put_text(sc, x, y, 2 * r, str(nr), self.s(11), bold=True, color=readable_text(farg), align="center",
                    h=2 * r, valign="middle")
        return 2 * r

    def zon(self, sc, x, y, w, h, nr, namn, fraga, idx, align="left"):
        fill, edge = self.tints[idx % len(self.tints)], self.edges[idx % len(self.edges)]
        sc.rect(x, y, w, h, fill=fill, stroke=edge, sw=1.0, rx=tr.mm(2.5), name=f"Fält {nr}: {namn}")
        pad = tr.mm(5)
        badge_c = mix(self.t["palette"][idx % 6], "#000000", 0.25)
        if contrast_ratio(badge_c, "#FFFFFF") < 4.5:
            badge_c = mix(badge_c, "#000000", 0.3)
        bw = self.bricka(sc, x + pad, y + pad, nr, badge_c)
        n = tr.put_text(sc, x + pad + bw + tr.mm(3), y + pad + tr.mm(0.6), w - 2 * pad - bw - tr.mm(3), namn,
                        self.s(15), bold=True, color=self.t["text"], font=self.hfont)
        if fraga:
            tr.put_text(sc, x + pad + bw + tr.mm(3), n["y"] + n["h"] + tr.mm(1), w - 2 * pad - bw - tr.mm(3), fraga,
                        self.s(10.5), color=mix(self.t["text"], "#FFFFFF", 0.2), italic=False, lh=1.25)

    # ------------------------------------------------------------ typer
    def fyrfalt_def(self, m):
        base = dict(FYRFALT.get(m["typ"], {"x": None, "y": None, "falt": [], "not": "", "metod": ""}))
        for k in ("x", "y", "not", "metod", "kolumner", "rader"):
            if k in m:
                base[k] = m[k]
        if m.get("falt"):
            base["falt"] = [(f["namn"], f.get("fraga", "")) if isinstance(f, dict) else tuple(f) for f in m["falt"]]
        return base

    def rita_fyrfalt(self, sc, m, box):
        d = self.fyrfalt_def(m)
        m.setdefault("metod", d.get("metod"))
        x, y, w, h = box
        t = self.t
        axel = d.get("x") and d.get("y")
        not_h = tr.mm(8) if d.get("not") else 0
        left = tr.mm(30) if axel else tr.mm(18) if d.get("rader") else 0
        bottom = tr.mm(13) if axel else 0
        top = tr.mm(8) if d.get("kolumner") else 0
        gx, gy, gw, gh = x + left, y + top, w - left, h - bottom - not_h - top
        gap = tr.mm(4)
        cw, ch = (gw - gap) / 2, (gh - gap) / 2
        pos = [(gx, gy), (gx + cw + gap, gy), (gx, gy + ch + gap), (gx + cw + gap, gy + ch + gap)]
        for i, ((px, py), (namn, fraga)) in enumerate(zip(pos, d["falt"])):
            self.zon(sc, px, py, cw, ch, i + 1, namn, fraga, i)
        if d.get("kolumner"):
            for i, k in enumerate(d["kolumner"]):
                tr.put_text(sc, gx + i * (cw + gap), y, cw, k.upper(), self.s(9.5), bold=True, color=t["muted"],
                            align="center", tracking=0.8)
        if d.get("rader"):
            for i, r in enumerate(d["rader"]):
                cy = gy + i * (ch + gap) + ch / 2
                tr.put_text(sc, x, cy - tr.mm(14), left - tr.mm(3), r, self.s(10), bold=True, color=t["muted"],
                            align="center", h=tr.mm(28), valign="middle")
        if axel:
            ax_c = t["text"]
            (xn, xl, xh), (yn, yl, yh) = d["x"], d["y"]
            yb = gy + gh + tr.mm(4)
            sc.line([(gx, yb), (gx + gw, yb)], stroke=ax_c, sw=1.4, arrow_end=True, name="x-axel")
            tr.put_text(sc, gx, yb + tr.mm(2), tr.mm(30), xl, self.s(9.5), color=t["muted"])
            tr.put_text(sc, gx + gw - tr.mm(30), yb + tr.mm(2), tr.mm(30), xh, self.s(9.5), color=t["muted"], align="right")
            tr.put_text(sc, gx + gw / 2 - tr.mm(40), yb + tr.mm(2), tr.mm(80), xn, self.s(11), bold=True,
                        color=ax_c, align="center")
            xa = gx - tr.mm(5)
            sc.line([(xa, gy + gh), (xa, gy)], stroke=ax_c, sw=1.4, arrow_end=True, name="y-axel")
            tr.put_text(sc, x, gy, left - tr.mm(10), yn, self.s(11), bold=True, color=ax_c, align="right")
            tr.put_text(sc, x, gy + tr.mm(7), left - tr.mm(10), yh, self.s(9.5), color=t["muted"], align="right")
            tr.put_text(sc, x, gy + gh - tr.mm(6), left - tr.mm(10), yl, self.s(9.5), color=t["muted"], align="right")
        if d.get("not"):
            tr.put_text(sc, x + left, y + h - tr.mm(5), w - left, "Obs! " + d["not"], self.s(9.5), color=t["muted"])

    def rita_intressentkarta(self, sc, m, box):
        x, y, w, h = box
        t = self.t
        side = w * 0.27
        cx, cy = x + (w - side - tr.mm(8)) / 2, y + h / 2
        R = min((w - side - tr.mm(8)) / 2, h / 2) - tr.mm(2)
        ringar = m.get("ringar") or ["Direkt berörda", "Indirekt berörda", "Omvärld"]
        n = len(ringar)
        r0 = R * 0.24
        step = (R - r0) / n
        for i in reversed(range(n)):
            r = r0 + step * (i + 1)
            sc.ellipse(cx, cy, r, fill=mix(t["accent"], "#FFFFFF", 0.80 + 0.06 * i), stroke=mix(t["accent"], "#FFFFFF", 0.45), sw=1)
        # Sektorlinjer och etiketter
        import math
        sek = m.get("sektorer", [])
        if sek:
            for i, s in enumerate(sek):
                a = -math.pi / 2 + i * 2 * math.pi / len(sek)
                sc.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + R * math.cos(a), cy + R * math.sin(a))],
                        stroke=mix(t["accent"], "#FFFFFF", 0.3), sw=0.9, dash="5 4")
                am = a + math.pi / len(sek)
                lr = R - step * 0.42
                lw = tr.mm(34)
                tr.put_text(sc, cx + lr * math.cos(am) - lw / 2, cy + lr * math.sin(am) - tr.mm(3), lw, s.upper(),
                            self.s(9.5), bold=True, color=mix(t["accent"], "#000000", 0.35), align="center", tracking=0.6)
        sc.ellipse(cx, cy, r0, fill=t["accent"])
        ctext = m.get("centrum", "Frågan")
        csize = tr.fit_size(ctext, r0 * 1.62, r0 * 1.3, self.s(15), self.s(8.5), self.font, bold=True, lh=1.15)
        tr.put_text(sc, cx - r0 * 0.81, cy - r0, r0 * 1.62, ctext, csize, bold=True,
                    color=readable_text(t["accent"]), align="center", h=2 * r0, valign="middle", lh=1.15)
        # Ringetiketter längs lodlinjen nedåt
        for i, rn in enumerate(ringar):
            ry = cy + r0 + step * i + step * 0.5
            lw = tr.mm(40)
            sc.rect(cx - lw / 2, ry - tr.mm(3), lw, tr.mm(6), fill="#FFFFFF", rx=tr.mm(3), opacity=0.9)
            tr.put_text(sc, cx - lw / 2, ry - tr.mm(3), lw, rn, self.s(9), color=t["text"], align="center",
                        h=tr.mm(6), valign="middle")
        # Sidopanel
        px = x + w - side
        sc.rect(px, y, side, h, fill=t["panel"], rx=tr.mm(2.5), name="Stödpanel")
        pad = tr.mm(6)
        yy = y + pad
        it = tr.put_text(sc, px + pad, yy, side - 2 * pad, "Så gör ni", self.s(14), bold=True, color=t["text"], font=self.hfont)
        yy = it["y"] + it["h"] + tr.mm(3)
        steg = m.get("steg") or ["Skriv en intressent per lapp – grupp eller roll, inte namn på privatpersoner.",
                                 "Placera lappen i den ring som passar bäst.",
                                 "Rita pilar mellan intressenter som påverkar varandra.",
                                 "Markera med ! de ni behöver prata med först."]
        for i, s in enumerate(steg, 1):
            bw = self.bricka(sc, px + pad, yy, i, t["accent"])
            it = tr.put_text(sc, px + pad + bw + tr.mm(3), yy + tr.mm(1), side - 2 * pad - bw - tr.mm(3), s, self.s(10.5),
                             color=t["text"], lh=1.3)
            yy = max(yy + bw, it["y"] + it["h"]) + tr.mm(4)
        if m.get("paminnelser"):
            yy += tr.mm(3)
            it = tr.put_text(sc, px + pad, yy, side - 2 * pad, "Har ni tänkt på …", self.s(12), bold=True, color=t["text"])
            yy = it["y"] + it["h"] + tr.mm(2)
            for p in m["paminnelser"]:
                sc.rect(px + pad, yy + tr.mm(1.2), tr.mm(3.4), tr.mm(3.4), fill="#FFFFFF", stroke=t["muted"], sw=0.8)
                it = tr.put_text(sc, px + pad + tr.mm(6), yy, side - 2 * pad - tr.mm(6), p, self.s(10.5), color=t["text"])
                yy = it["y"] + it["h"] + tr.mm(2.5)

    def kundresa_rader(self, m):
        return m.get("rader") or ["Gör", "Tänker och känner", "Kontaktytor", "Smärtpunkter", "Möjligheter"]

    def rita_kundresa(self, sc, m, box):
        x, y, w, h = box
        t = self.t
        faser, rader = m["faser"], self.kundresa_rader(m)
        kansla = m.get("kanslokurva", True)
        lab_w = tr.mm(42)
        head_h = tr.mm(13)
        gap = tr.mm(2)
        cw = (w - lab_w - gap * len(faser)) / len(faser)
        kh = tr.mm(30) if kansla else 0
        n_r = len(rader)
        rh = (h - head_h - gap - (kh + gap if kansla else 0) - gap * (n_r - 1)) / n_r
        # Fashuvuden som pilar
        for i, f in enumerate(faser):
            fx = x + lab_w + gap + i * (cw + gap)
            tip = tr.mm(5)
            pts = [(fx, y), (fx + cw - tip, y), (fx + cw, y + head_h / 2), (fx + cw - tip, y + head_h), (fx, y + head_h)]
            if i:
                pts.append((fx + tip, y + head_h / 2))
            sc.polygon(pts, fill=t["accent"])
            tr.put_text(sc, fx + tr.mm(6), y, cw - tr.mm(12), f"{i + 1}. {f}", self.s(11.5), bold=True,
                        color=readable_text(t["accent"]), align="center", h=head_h, valign="middle")
        yy = y + head_h + gap
        rows = list(rader)
        for r_i, r in enumerate(rows):
            if kansla and r_i == 2:
                yy = self._kanslorad(sc, x, yy, w, kh, lab_w, gap, cw, len(faser)) + gap
            fill = self.tints[r_i % len(self.tints)]
            sc.rect(x, yy, lab_w, rh, fill=mix(fill, "#000000", 0.04), rx=tr.mm(2))
            tr.put_text(sc, x + tr.mm(3), yy, lab_w - tr.mm(6), r, self.s(11), bold=True, color=t["text"],
                        h=rh, valign="middle")
            for i in range(len(faser)):
                fx = x + lab_w + gap + i * (cw + gap)
                sc.rect(fx, yy, cw, rh, fill=fill, stroke=self.edges[r_i % len(self.edges)], sw=0.6, rx=tr.mm(2))
            yy += rh + gap
        if kansla and len(rows) <= 2:
            self._kanslorad(sc, x, yy, w, kh, lab_w, gap, cw, len(faser))

    def _kanslorad(self, sc, x, yy, w, kh, lab_w, gap, cw, n):
        t = self.t
        sc.rect(x, yy, lab_w, kh, fill=t["panel"], rx=tr.mm(2))
        tr.put_text(sc, x + tr.mm(3), yy, lab_w - tr.mm(6), "Känsla", self.s(11), bold=True, color=t["text"],
                    h=kh, valign="middle")
        gx0, gx1 = x + lab_w + gap, x + w
        sc.rect(gx0, yy, gx1 - gx0, kh, fill="#FFFFFF", stroke="#D9D9D9", sw=0.6, rx=tr.mm(2))
        for frac, sym in ((0.18, "+"), (0.5, "0"), (0.82, "−")):
            ly = yy + kh * frac
            sc.line([(gx0 + tr.mm(8), ly), (gx1 - tr.mm(3), ly)], stroke="#BFBFBF", sw=0.6, dash="2 3")
            tr.put_text(sc, gx0 + tr.mm(1.5), ly - tr.mm(2.5), tr.mm(6), sym, self.s(11), bold=True, color=t["muted"], align="center")
        tr.put_text(sc, gx1 - tr.mm(95), yy + tr.mm(1.2), tr.mm(92), "Rita en kurva: hur känns varje fas?", self.s(8.5),
                    color=t["muted"], align="right")
        return yy + kh

    def retro_kolumner(self, m):
        k = m.get("kolumner") or [["Fortsätt", "Vad fungerade och ska vi behålla?"], ["Sluta", "Vad tar energi utan att ge något?"],
                                   ["Börja", "Vad vill vi pröva nästa gång?"]]
        return [(c["namn"], c.get("fraga", "")) if isinstance(c, dict) else tuple(c) for c in k]

    def rita_retro(self, sc, m, box):
        x, y, w, h = box
        t = self.t
        kol = self.retro_kolumner(m)
        gap = tr.mm(4)
        ah = tr.mm(44) if m.get("atgarder", True) else 0
        ch = h - (ah + gap if ah else 0)
        cw = (w - gap * (len(kol) - 1)) / len(kol)
        for i, (namn, fraga) in enumerate(kol):
            self.zon(sc, x + i * (cw + gap), y, cw, ch, i + 1, namn, fraga, i)
        if ah:
            ay = y + ch + gap
            sc.rect(x, ay, w, ah, fill="#FFFFFF", stroke=t["text"], sw=1.0, rx=tr.mm(2.5), name="Åtgärder")
            tr.put_text(sc, x + tr.mm(5), ay + tr.mm(3.5), w * 0.5, "Åtgärder vi tar med oss", self.s(13), bold=True,
                        color=t["text"], font=self.hfont)
            cols = [("Vad", 0.62), ("Vem (roll)", 0.22), ("När", 0.16)]
            hx = x + tr.mm(5)
            iw = w - tr.mm(10)
            row_y = ay + tr.mm(13)
            cx = hx
            for namn, f in cols:
                tr.put_text(sc, cx, row_y, iw * f - tr.mm(3), namn.upper(), self.s(8.5), bold=True, color=t["muted"], tracking=0.6)
                cx += iw * f
            for r in range(3):
                ly = row_y + tr.mm(14) + r * tr.mm(9)
                cx = hx
                for namn, f in cols:
                    sc.line([(cx, ly), (cx + iw * f - tr.mm(4), ly)], stroke="#9A9A9A", sw=0.6)
                    cx += iw * f

    def alternativ(self, m):
        alt = m["alternativ"]
        if m.get("blanda"):
            return blandad_ordning(alt, int(m.get("fro", 1)))
        return [(i + 1, a) for i, a in enumerate(alt)]

    def rita_prickrostning(self, sc, m, box):
        x, y, w, h = box
        t = self.t
        alt = self.alternativ(m)
        n = len(alt)
        p = int(m.get("prickar", max(1, round(n / 3))))
        mx = m.get("max_per_alternativ")
        regel = f"Du har {p} prick{'ar' if p != 1 else ''}." + (f" Högst {mx} per alternativ." if mx else "") \
            + " Rösta samtidigt – läs först, placera sedan."
        bar_h = tr.mm(12)
        sc.rect(x, y, w, bar_h, fill=t["panel"], rx=tr.mm(2.5))
        dots_x = x + tr.mm(5)
        for i in range(min(p, 10)):
            sc.ellipse(dots_x + tr.mm(3) + i * tr.mm(8), y + bar_h / 2, tr.mm(2.8), fill=t["accent2"], stroke=mix(t["accent2"], "#000000", 0.4), sw=0.6)
        tx = dots_x + min(p, 10) * tr.mm(8) + tr.mm(4)
        tr.put_text(sc, tx, y, w - (tx - x) - tr.mm(5), regel, self.s(12), bold=True, color=t["text"], h=bar_h, valign="middle")
        cols = 2 if n <= 6 else 3 if n <= 12 else 4
        rows = -(-n // cols)
        gap = tr.mm(4)
        gy = y + bar_h + gap
        foot = tr.mm(7)
        cw = (w - gap * (cols - 1)) / cols
        ch = (h - bar_h - gap - foot - gap * (rows - 1)) / rows
        for k, (nr, a) in enumerate(alt):
            c, r = k % cols, k // cols
            cx, cy = x + c * (cw + gap), gy + r * (ch + gap)
            sc.rect(cx, cy, cw, ch, fill="#FFFFFF", stroke=mix(t["accent"], "#FFFFFF", 0.3), sw=1.1, rx=tr.mm(2.5), name=f"Alternativ {nr}")
            nb = tr.mm(13)
            sc.rect(cx, cy, nb, ch, fill=mix(t["accent"], "#FFFFFF", 0.85), rx=tr.mm(2.5))
            sc.rect(cx + nb - tr.mm(3), cy, tr.mm(3), ch, fill=mix(t["accent"], "#FFFFFF", 0.85))
            tr.put_text(sc, cx, cy, nb, str(nr), self.s(20), bold=True, color=mix(t["accent"], "#000000", 0.3),
                        align="center", h=ch, valign="middle", font=self.hfont)
            tw = cw * 0.52
            tr.put_text(sc, cx + nb + tr.mm(4), cy, tw - tr.mm(2), a, self.s(13), bold=True, color=t["text"], h=ch,
                        valign="middle", lh=1.2)
            dx = cx + nb + tr.mm(4) + tw
            sc.rect(dx, cy + tr.mm(4), cx + cw - dx - tr.mm(4), ch - tr.mm(8), fill=None,
                    stroke=mix(t["muted"], "#FFFFFF", 0.3), sw=0.9, dash="3 3", rx=tr.mm(2))
            tr.put_text(sc, dx, cy + ch - tr.mm(9.5), cx + cw - dx - tr.mm(4), "prickar", self.s(8), color=t["muted"], align="center")
        note = "Prickröstning visar vad gruppen lutar åt – inte ett beslut. Diskutera de översta alternativen innan ni går vidare."
        if m.get("blanda"):
            note += f" Ordningen är slumpad (frö {m.get('fro', 1)}) för att minska ordningseffekten."
        tr.put_text(sc, x, y + h - foot + tr.mm(2), w, note, self.s(9), color=t["muted"])
        m.setdefault("metod", "Prickröstning (etablerad praxis)")

    # ------------------------------------------------------------ blad
    def blad(self, m: dict, nr: int, antal: int) -> Scene:
        sc = self.scen(m)
        typ = m["typ"]
        if typ in FYRFALT or typ == "fyrfalt":
            m.setdefault("metod", self.fyrfalt_def(m).get("metod"))
        if typ == "prickrostning":
            m.setdefault("metod", "Prickröstning (etablerad praxis)")
        box = self.ram(sc, m, nr, antal)
        if typ in FYRFALT or typ == "fyrfalt":
            self.rita_fyrfalt(sc, m, box)
        else:
            getattr(self, "rita_" + typ.replace("-", "_"))(sc, m, box)
        return sc

    # ------------------------------------------------------------ facilitatorsbilder
    def facilitator(self, blad_namn: dict[str, str]) -> list[Scene]:
        t = self.t
        W, H = 960.0, 540.0
        f = self.spec.get("facilitator") or {}
        ws = self.ws
        out = []
        acc = t["accent"]
        on = readable_text(acc)

        def ny(titel, desc):
            sc = Scene(W, H, bg="#FFFFFF", title=titel, desc=desc, font=self.font, font_web=t["font_web"])
            return sc

        # Titel
        sc = ny(ws.get("titel", "Workshop"), "Titelbild")
        sc.rect(0, 0, W, H, fill=acc)
        sc.rect(0, H - 8, W, 8, fill=t["accent2"])
        tr.put_text(sc, 64, 120, 820, "WORKSHOP", 14, bold=True, color=on, tracking=1.5)
        ti = tr.put_text(sc, 64, 150, 820, ws.get("titel", "Workshop"), 44, bold=True, color=on, font=self.hfont, lh=1.1)
        sub = " · ".join(x for x in [ws.get("datum"), ws.get("plats")] if x)
        tr.put_text(sc, 64, ti["y"] + ti["h"] + 22, 820, sub, 20, color=on)
        tr.put_text(sc, 64, 470, 820, ws.get("arrangor", ""), 14, color=on)
        out.append(sc)
        # Agenda
        if f.get("agenda"):
            sc = ny("Agenda", "Agenda: " + "; ".join(f"{a.get('tid', '')} {a['block']}" for a in f["agenda"]))
            self._rubrik(sc, "Agenda")
            y = 150
            rh = min(56, 330 / len(f["agenda"]))
            for a in f["agenda"]:
                sc.line([(64, y + rh), (896, y + rh)], stroke="#D9D9D9", sw=0.8)
                tr.put_text(sc, 64, y, 120, a.get("tid", ""), 22, bold=True, color=acc, h=rh, valign="middle")
                tr.put_text(sc, 200, y, 690, a["block"] + (f"  –  {a['metod']}" if a.get("metod") else ""), 20,
                            color=t["text"], h=rh, valign="middle")
                y += rh
            out.append(sc)
        # Övningar
        for o in f.get("ovningar", []):
            titel = o.get("titel") or blad_namn.get(o.get("material"), "Övning")
            sc = ny(titel, f"Instruktion: {titel}. " + " ".join(o.get("steg", [])))
            self._rubrik(sc, titel, o.get("syfte"))
            y = 190
            for i, s in enumerate(o.get("steg", []), 1):
                sc.ellipse(64 + 22, y + 22, 22, fill=acc)
                tr.put_text(sc, 64, y, 44, str(i), 20, bold=True, color=on, align="center", h=44, valign="middle")
                it = tr.put_text(sc, 128, y + 7, 520, s, 19, color=t["text"], lh=1.25)
                y = max(y + 44, it["y"] + it["h"]) + 22
            sc.rect(700, 190, 196, 290, fill=t["panel"], rx=10)
            if o.get("tid_min"):
                tr.put_text(sc, 700, 208, 196, "TID", 12, bold=True, color=t["muted"], align="center", tracking=1)
                tr.put_text(sc, 700, 228, 196, f"{o['tid_min']} min", 40, bold=True, color=acc, align="center", font=self.hfont)
            if o.get("material"):
                tr.put_text(sc, 716, 320, 164, "MATERIAL", 12, bold=True, color=t["muted"], align="center", tracking=1)
                tr.put_text(sc, 716, 342, 164, blad_namn.get(o["material"], o["material"]), 15, color=t["text"], align="center", lh=1.25)
            out.append(sc)
        if f.get("nasta_steg"):
            sc = ny("Nästa steg", "Nästa steg: " + "; ".join(f["nasta_steg"]))
            self._rubrik(sc, "Nästa steg")
            y = 160
            for s in f["nasta_steg"]:
                sc.rect(64, y + 9, 14, 14, fill=None, stroke=acc, sw=2)
                it = tr.put_text(sc, 96, y, 780, s, 22, color=t["text"])
                y = it["y"] + it["h"] + 22
            out.append(sc)
        return out

    def _rubrik(self, sc, titel, under=None):
        t = self.t
        sc.rect(0, 0, 960, 6, fill=t["accent"])
        it = tr.put_text(sc, 64, 48, 832, titel, 32, bold=True, color=t["text"], font=self.hfont)
        if under:
            tr.put_text(sc, 64, it["y"] + it["h"] + 8, 832, under, 17, color=t["muted"])


# ---------------------------------------------------------------- export

def drawio_flera(scener: list[Scene], namn: list[str]) -> str:
    diagram = []
    for i, (sc, n) in enumerate(zip(scener, namn), 1):
        x = sc.to_drawio(n)
        d = x[x.index("<diagram"):x.index("</diagram>") + len("</diagram>")]
        diagram.append(d.replace('id="d1"', f'id="d{i}"', 1))
    return '<?xml version="1.0" encoding="UTF-8"?>\n<mxfile host="Skillverket" type="device">' + "".join(diagram) + "</mxfile>\n"


def pptx_flera(scener: list[Scene], path: str, w_pt: float, h_pt: float):
    from pptx import Presentation
    from pptx.util import Emu
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(int(w_pt * 12700)), Emu(int(h_pt * 12700))
    for sc in scener:
        sc.to_pptx(path, prs=prs)
    prs.save(path)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Bygger visuellt workshopmaterial (arbetsblad, prickröstning, facilitatorsbilder).")
    ap.add_argument("spec", nargs="?", help="JSON-specifikation")
    ap.add_argument("--pdf", help="utskriftsfärdig PDF (ett blad per sida)")
    ap.add_argument("--svg-mapp", help="mapp för en SVG per blad")
    ap.add_argument("--png-mapp", help="mapp för en PNG per blad (bakgrund i digital whiteboard)")
    ap.add_argument("--pptx", help="arbetsbladen som redigerbar PowerPoint i pappersformat")
    ap.add_argument("--drawio", help="arbetsbladen som draw.io-fil med en sida per blad")
    ap.add_argument("--facilitator", help="facilitatorsbilder 16:9 som PowerPoint")
    ap.add_argument("--profil", help="grafisk profil (JSON) som ersätter färger och typsnitt")
    ap.add_argument("--png-dpi", type=int, default=150, help="upplösning för PNG (standard 150)")
    ap.add_argument("--exempel", action="store_true", help="skriv ut en exempelspecifikation och avsluta")
    a = ap.parse_args(argv)
    if a.exempel:
        print(json.dumps(EXEMPEL, ensure_ascii=False, indent=2))
        return 0
    if not a.spec:
        ap.error("ange en specifikation eller --exempel")
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    try:
        varn = validera(spec)
    except SpecFel as e:
        print(f"FEL: {e}", file=sys.stderr)
        return 2
    profil = load_profile(a.profil) if a.profil else None
    r = Ritare(spec, profil)
    varn += [f"Tema: {v}" for v in check_theme(r.t)]
    antal = len(spec["material"])
    scener = [r.blad(m, i, antal) for i, m in enumerate(spec["material"], 1)]
    namn = [f"{i}. {m['rubrik']}" for i, m in enumerate(spec["material"], 1)]
    for sc, n in zip(scener, namn):
        for v in sc.check():
            if v.startswith("Överlapp: text") and "text" in v.split("och", 1)[1][:6]:
                continue  # textrutor ovanpå zoner är avsiktliga; textkrockar kontrolleras visuellt
            if "Utanför ytan" in v or "ryms inte" in v or "bredare" in v:
                varn.append(f"{n}: {v}")
    skrivna = []
    if a.svg_mapp:
        d = Path(a.svg_mapp)
        d.mkdir(parents=True, exist_ok=True)
        for m, sc in zip(spec["material"], scener):
            p = d / f"{m['id']}.svg"
            p.write_text(sc.to_svg(), encoding="utf-8")
            skrivna.append(str(p))
    if a.pdf or a.png_mapp:
        info = f"{spec.get('workshop', {}).get('titel', 'Workshop')} · {spec.get('format', 'A3')}"
        tr.render(scener, pdf_path=a.pdf, info=info, title=spec.get("workshop", {}).get("titel", ""))
        if a.pdf:
            skrivna.append(a.pdf)
        if a.png_mapp:
            d = Path(a.png_mapp)
            d.mkdir(parents=True, exist_ok=True)
            for m, sc in zip(spec["material"], scener):
                p = d / f"{m['id']}.png"
                tr.render([sc], png_path=str(p), png_dpi=a.png_dpi)
                skrivna.append(str(p))
    if a.pptx:
        pptx_flera(scener, a.pptx, r.W, r.H)
        skrivna.append(a.pptx)
    if a.drawio:
        Path(a.drawio).write_text(drawio_flera(scener, namn), encoding="utf-8")
        skrivna.append(a.drawio)
    if a.facilitator:
        fs = r.facilitator({m["id"]: n for m, n in zip(spec["material"], namn)})
        pptx_flera(fs, a.facilitator, 960, 540)
        skrivna.append(a.facilitator)
    print(f"{antal} arbetsblad ({spec.get('format', 'A3')}, uttryck {r.t['id']}).")
    for s in skrivna:
        print(f"  skrev {s}")
    if not skrivna:
        print("  Inga utfiler angivna – använd t.ex. --pdf eller --pptx.")
    for v in dict.fromkeys(varn):
        print(f"VARNING: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

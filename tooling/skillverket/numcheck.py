# SPDX-License-Identifier: Apache-2.0
"""Deterministisk kontroll av siffror i modellsvar.

Svarar på frågan: går varje tal i svaret att spåra till underlaget, direkt eller genom ett enkelt räknesteg?
Kontrollen anropar ingen modell och ger samma resultat varje gång.

Spårbart räknas ett tal som
- finns i underlaget (uppgiften och eventuellt bifogat underlag), avrundat som svaret visar det;
- kan härledas med ett räknesteg ur två tal i underlaget: summa, differens, produkt, andel av ett belopp,
  kvot, andel i procent, procentuell förändring, eller per 1 000 / per 100 000;
- är samma tal i en annan skala (tusental, miljoner, miljarder; andel och procent);
- anges i kontrollens ``extra_values`` (t.ex. ett härlett värde i två steg som testförfattaren räknat fram).

Ett tal som inte går att spåra är inte nödvändigtvis fel: det kan vara ett allmänt känt värde, en
härledning i flera steg eller ett exempel. Resultatet heter därför "ej spårat", inte "fel", och
ska läsas som en signal för granskning. Se docs/testmetodik.md.

Tolkning av tal i svensk text:
- tusentalsavgränsare med mellanslag (även hårt och smalt mellanslag), decimalkomma eller decimalpunkt;
- minustecken (- eller −) före siffran när det inte binder ihop ett intervall (2020–2024 är två tal);
- skalord: tusen, tkr, miljon(er), mnkr, mkr, miljard(er), mdkr;
- procent: "%" eller "procent"; procentenheter: "procentenheter", "pe", "p.e.".
Ignoreras: årtal (1900–2100 utan decimaler), datum, klockslag, SFS-nummer (2009:400), paragraf- och
kapitelhänvisningar, numrerade listpunkter och heltal vars absolutbelopp är mindre än ``min_abs`` (decimaltal kontrolleras alltid).
"""
from __future__ import annotations

import itertools
import math
import re
from dataclasses import dataclass, field

SPACE = "[    ]"
# Tal: 1 234 567,89 | 1234,5 | 0.25 | 12
NUM_RE = re.compile(
    r"(?<![\w.,:/§])"                        # inte mitt i ett ord, ett SFS-nummer eller en sökväg
    r"(?P<sign>[-−–](?=\d))?"
    r"(?P<num>\d{1,3}(?:" + SPACE + r"\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?)"
    r"(?![\w]|[.,]\d|:\d)"
)
SCALE_WORDS = [
    (re.compile(r"^" + SPACE + r"?(?:miljarder|miljard|mdkr|mdr)\b", re.I), 1e9),
    (re.compile(r"^" + SPACE + r"?(?:miljoner|miljon|mnkr|mkr|mn)\b", re.I), 1e6),
    (re.compile(r"^" + SPACE + r"?(?:tusen|tkr)\b", re.I), 1e3),
]
PCT_RE = re.compile(r"^" + SPACE + r"?(?:%|procent\b)", re.I)
PP_RE = re.compile(r"^" + SPACE + r"?(?:procentenheter|procentenhet|p\.?e\.?\b|pe\b)", re.I)
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\b\d{1,2}:\d{2}(?::\d{2})?\b|\bkl\.?\s*\d{1,2}(?:[.:]\d{2})?|\b[0-2]\d\.[0-5]\d\b")
SFS_RE = re.compile(r"\b(?:19|20)\d{2}:\d+\b")
REF_RE = re.compile(r"\d+" + SPACE + r"*(?:kap\.?|kapitlet|§+)|per" + SPACE + r"+(?:1|10|100)" + SPACE + r"?000\b|\b(?:§+|kap\.?|kapitel|avsnitt|bilaga|punkt|steg|fråga|frågorna|fall|nr\.?|version|art\.?|artikel|v\.|vecka|veckorna|vecka)" + SPACE + r"*\d+(?:[.,]\d+)*(?:" + SPACE + r"*[–-]" + SPACE + r"*\d+)?", re.I)
MONTHS = "januari|februari|mars|april|maj|juni|juli|augusti|september|oktober|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|okt|nov|dec"
DAY_RE = re.compile(r"\b\d{1,2}" + SPACE + r"?(?:" + MONTHS + r")\b", re.I)
LIST_RE = re.compile(r"(?m)^[\s>|*#-]*\d+(?:\.\d+)*[.)]\s|^[\s#]*\d+(?:\.\d+)+\s|#[0-9A-Fa-f]{3,8}\b|\b(?:avsnitt|rubrik)\s+\d+(?:\.\d+)+")


SCALES = (1.0, 1e-3, 1e3, 1e-6, 1e6)
# Räkneord i underlaget (t.ex. "femton procent" i ett transkript) räknas som tal i underlaget.
NUMBER_WORDS = {w: float(i) for i, w in enumerate(
    "noll en två tre fyra fem sex sju åtta nio tio elva tolv tretton fjorton femton sexton sjutton arton nitton tjugo".split())}
NUMBER_WORDS.update({"ett": 1.0, "trettio": 30.0, "fyrtio": 40.0, "femtio": 50.0, "sextio": 60.0, "sjuttio": 70.0, "åttio": 80.0,
                     "nittio": 90.0, "hundra": 100.0, "etthundra": 100.0, "tusen": 1000.0})
WORD_RE = re.compile(r"\b(" + "|".join(sorted(NUMBER_WORDS, key=len, reverse=True)) + r")\b", re.I)


@dataclass
class Num:
    text: str
    value: float          # talet som det står, med tecken
    decimals: int         # antal decimaler som visas
    scale: float = 1.0    # skalord efter talet (1, 1e3, 1e6, 1e9)
    percent: bool = False
    pp: bool = False      # procentenheter
    trailing_zeros: int = 0
    start: int = 0

    def variants(self) -> list[tuple[float, float]]:
        """(värde, tolerans) i de skalor talet rimligen kan jämföras i."""
        tol = 0.5 * 10 ** (-self.decimals) if self.decimals else 0.5
        if not self.decimals and self.trailing_zeros >= 2:
            tol = 0.5 * 10 ** self.trailing_zeros  # "1 200 000" kan vara avrundat från 1 234 567
        out = [(self.value, tol)]
        if self.scale != 1.0:
            out.append((self.value * self.scale, tol * self.scale))
        return out


@dataclass
class Result:
    checked: list[Num] = field(default_factory=list)
    supported: list[tuple[Num, str]] = field(default_factory=list)
    unsupported: list[Num] = field(default_factory=list)

    def as_dict(self) -> dict:
        return {"checked": len(self.checked), "supported": len(self.supported), "unsupported": len(self.unsupported),
                "unsupported_values": [n.text for n in self.unsupported][:30],
                "derivations": sorted({how for _, how in self.supported})}


def _to_float(s: str) -> tuple[float, int, int]:
    s = re.sub(SPACE, "", s)
    if "," in s or "." in s:
        whole, dec = re.split(r"[.,]", s, maxsplit=1)
        return float(f"{whole}.{dec}"), len(dec), 0
    tz = len(s) - len(s.rstrip("0")) if s != "0" else 0
    return float(s), 0, tz


def _masked(text: str) -> str:
    """Ersätt datum, klockslag, SFS-nummer, hänvisningar och listnumrering med blanksteg (behåller positioner)."""
    def blank(m):
        return " " * (m.end() - m.start())
    for rx in (DATE_RE, DAY_RE, SFS_RE, REF_RE, LIST_RE):
        text = rx.sub(blank, text)
    return text


def extract(text: str, *, ignore_years: bool = True) -> list[Num]:
    masked = _masked(text)
    out = []
    for m in NUM_RE.finditer(masked):
        raw = m.group("num")
        val, dec, tz = _to_float(raw)
        # Minustecken: "-" och "−" före talet. Tankstreck ("–") binder ihop intervall (10–20, 10 – 20) och räknas aldrig som minus.
        if m.group("sign") in ("-", "−"):
            val = -val
        if ignore_years and not dec and 1900 <= abs(val) <= 2100 and not re.search(SPACE, raw):
            continue
        rest = masked[m.end():m.end() + 20]
        n = Num(text=m.group(0).strip(), value=val, decimals=dec, trailing_zeros=tz, start=m.start())
        for rx, sc in SCALE_WORDS:
            if rx.match(rest):
                n.scale = sc
                break
        if PCT_RE.match(rest):
            n.percent = True
        elif PP_RE.match(rest):
            n.pp = True
        out.append(n)
    return out


def _derive(src: list[float], per_rates: bool = True, limit: int = 60) -> dict[float, str]:
    """Värden som går att nå med ett räknesteg. Nyckel: värde, värde: hur det härleddes (för redovisning)."""
    vals = list(dict.fromkeys(v for v in src if v is not None))[:limit]
    d: dict[float, str] = {}

    def add(v, how):
        if v is None or math.isnan(v) or math.isinf(v):
            return
        d.setdefault(v, how)
    for a in vals:  # först talen själva, så att redovisningen säger "i underlaget" när det stämmer
        add(a, "i underlaget")
        add(abs(a), "i underlaget")
    for a in vals:
        for k, how in ((100, "andel som procent"), (0.01, "procent som andel"), (1e-3, "annan skala"), (1e3, "annan skala"),
                       (1e-6, "annan skala"), (1e6, "annan skala"), (1e-9, "annan skala"), (1e9, "annan skala")):
            add(a * k, how)
    for a, b in itertools.permutations(vals, 2):
        add(a + b, "summa")
        add(a - b, "differens")
        add(a * b, "produkt")
        add(a * b / 100, "andel av belopp")
        add(abs(a - b), "differens")
        if b:
            add(a / b, "kvot")
            add(a / b * 100, "andel i procent")
            add((a - b) / b * 100, "procentuell förändring")
            add((a - b) / abs(b), "förändring som andel")
            if per_rates:
                add(a / b * 1000, "per 1 000")
                add(a / b * 100000, "per 100 000")
    return d


def source_values(source: str, extra_values=()) -> list[float]:
    """Talen i underlaget: siffror (även i annan skala), räkneord och testförfattarens extra värden."""
    base: list[float] = []
    for n in extract(source, ignore_years=False):
        base.append(n.value)
        if n.scale != 1.0:
            base.append(n.value * n.scale)
    base += [NUMBER_WORDS[m.group(1).lower()] for m in WORD_RE.finditer(source) if m.group(1).lower() not in ("en", "ett")]
    base += [float(x) for x in extra_values]
    return base


def check(answer: str, source: str, *, min_abs: float = 10, ignore_years: bool = True, extra_values=(), per_rates: bool = True,
          rel_tol: float = 0.0) -> Result:
    """Kontrollera att talen i ``answer`` går att spåra till ``source`` (se modulens beskrivning)."""
    base = source_values(source, extra_values)
    derived = _derive(base, per_rates=per_rates)
    keys = sorted(derived)
    res = Result()
    for n in extract(answer, ignore_years=ignore_years):
        if abs(n.value) < min_abs and n.scale == 1.0 and not n.decimals:
            continue  # små heltal (antal steg, punkter, personer) kontrolleras inte; decimaltal kontrolleras alltid
        res.checked.append(n)
        how = _trace(n, keys, derived, rel_tol)
        if how:
            res.supported.append((n, how))
        else:
            res.unsupported.append(n)
    return res


def _trace(n: Num, keys: list[float], derived: dict[float, str], rel_tol: float = 0.0) -> str | None:
    """Hur talet kan härledas ur underlaget, eller None. Prövar talet i flera enheter (kr, tkr, mnkr, mdkr)."""
    for v0, tol0 in n.variants():
        for k in SCALES:
            v, tol = v0 * k, max(tol0 * k, abs(v0 * k) * rel_tol)
            for cand in ((v, -v) if n.pp else (v,)):
                i = _bisect(keys, cand - tol - 1e-9)
                best = None
                while i < len(keys) and keys[i] <= cand + tol + 1e-9:  # närmaste värde inom toleransen
                    if best is None or abs(keys[i] - cand) < abs(best - cand):
                        best = keys[i]
                    i += 1
                if best is not None:
                    return derived[best]
    return None


def chance_rate(source: str, *, samples: int = 2000, seed: int = 1, extra_values=()) -> float:
    """Andel slumpade tal (2–3 värdesiffror, log-likformigt 10–10 000 000) som kontrollen skulle godta som spårbara.

    Ett mått på hur mycket ett "spårat" resultat betyder för just detta underlag: ju fler tal underlaget
    innehåller, desto fler härledda värden finns och desto större är risken för en tillfällig träff."""
    import random
    rng = random.Random(seed)
    derived = _derive(source_values(source, extra_values))
    keys = sorted(derived)
    hits = 0
    for _ in range(samples):
        x = 10 ** rng.uniform(1, 7)
        digits = rng.choice((2, 3))
        e = math.floor(math.log10(x)) - digits + 1
        v = round(x / 10 ** e) * 10 ** e
        dec = max(0, -e)
        n = Num(text="", value=v, decimals=dec, trailing_zeros=max(0, e) if not dec else 0)
        hits += _trace(n, keys, derived) is not None
    return hits / samples


def _bisect(keys: list[float], x: float) -> int:
    lo, hi = 0, len(keys)
    while lo < hi:
        mid = (lo + hi) // 2
        if keys[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def number_present(answer: str, values, tolerance: float | None = None) -> bool:
    """Sant om något av ``values`` står i svaret. Utan ``tolerance`` räcker det att svaret avrundar rätt."""
    nums = extract(answer, ignore_years=False)
    for target in values:
        for n in nums:
            for v, tol in n.variants():
                t = tolerance if tolerance is not None else tol
                if abs(v - float(target)) <= t + 1e-9 or (n.pp and abs(-v - float(target)) <= t + 1e-9):
                    return True
    return False

# SPDX-License-Identifier: Apache-2.0
"""Skillverkets gemensamma designkärna: designuttryck, färgskalor, kontrast och textmått.

Endast Pythons standardbibliotek, så att modulen fungerar både i CLI-miljöer och i
Microsoft 365 Copilots kodmiljö (utan nätverk och utan paketinstallation).

Används av skripten för presentationer, infografik, diagram, kartor, dashboards och
visuell granskning. Källa: shared/scripts/skillverket_design.py i Skillverket. Licens Apache-2.0.

Exempel:
    from skillverket_design import theme, contrast_ratio, sequential
    t = theme("institutionell")             # färger, typsnitt, typskala, grid
    t = theme("redaktionell", profile=brand) # brand = dict från grafisk profil (JSON)
    contrast_ratio("#1F4E79", "#FFFFFF")     # 8.6
    sequential(5, "#1F4E79")                 # fem steg från ljust till mörkt
"""
from __future__ import annotations

import colorsys
import json
import math
from pathlib import Path

# ---------------------------------------------------------------- färger

# Okabe & Ito (2008): färgblindsäker kategorisk palett. Fri att använda.
OKABE_ITO = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#F0E442", "#000000"]

NEUTRAL = {"text": "#1A1A1A", "muted": "#5C5C5C", "grid": "#D9D9D9", "bg": "#FFFFFF", "panel": "#F4F4F2",
           "missing": "#BDBDBD", "secret": "#E0E0E0"}


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hex(rgb) -> str:
    return "#{:02X}{:02X}{:02X}".format(*(max(0, min(255, round(c))) for c in rgb))


def relative_luminance(h: str) -> float:
    """WCAG 2.2 relativ luminans."""
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_to_rgb(h)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(a: str, b: str) -> float:
    la, lb = sorted((relative_luminance(a), relative_luminance(b)), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


def readable_text(bg: str, dark: str = "#1A1A1A", light: str = "#FFFFFF") -> str:
    """Den textfärg (mörk eller ljus) som ger högst kontrast mot bakgrunden."""
    return dark if contrast_ratio(bg, dark) >= contrast_ratio(bg, light) else light


def wcag_level(ratio: float, large: bool = False) -> str:
    """AA/AAA för text. Stor text = minst 18 pt, eller 14 pt fetstil."""
    if ratio >= (4.5 if large else 7):
        return "AAA"
    if ratio >= (3 if large else 4.5):
        return "AA"
    return "underkänd"


def mix(a: str, b: str, t: float) -> str:
    ra, rb = hex_to_rgb(a), hex_to_rgb(b)
    return rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def _lighten_hls(h: str, l_target: float) -> str:
    r, g, b = (c / 255 for c in hex_to_rgb(h))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(hh, l_target, ss)
    return rgb_to_hex((r * 255, g * 255, b * 255))


def sequential(n: int, base: str = "#1F4E79", light: float = 0.93, dark: float | None = None,
               method: str = "hls") -> list[str]:
    """n steg i en enfärgad skala från ljust till mörkt, jämnt fördelade i ljushet.
    Lämplig för koropletkartor och heatmaps (värden med en riktning).

    method="hls" (standard) behåller mättnaden i alla steg. method="mix" blandar basfärgen mot vitt
    i den ljusa änden och mot svart i den mörka; det ger dämpade ljusa steg (som i tryckta
    statistikkartor) och undviker skarpa, mättade mellantoner. light anger då andelen vitt i det
    ljusaste steget (0–1) och dark andelen svart i det mörkaste (standard 0,35)."""
    if method == "mix":
        if n == 1:
            return [base]
        w = light if light < 1 else 0.9
        k = 0.35 if dark is None else dark
        lo, hi = mix(base, "#FFFFFF", w), mix(base, "#000000", k)
        ramp = [mix(lo, base, i / 60) for i in range(60)] + [mix(base, hi, i / 40) for i in range(41)]

        def lstar(h):  # CIE L* ur relativ luminans – jämna steg i upplevd ljushet
            y = relative_luminance(h)
            return 116 * (y ** (1 / 3) if y > 0.008856 else 7.787 * y + 16 / 116) - 16
        ls = [lstar(c) for c in ramp]
        out = []
        for i in range(n):
            target = ls[0] + (ls[-1] - ls[0]) * i / (n - 1)
            out.append(min(zip(ramp, ls), key=lambda cl: abs(cl[1] - target))[0])
        return out
    r, g, b = (c / 255 for c in hex_to_rgb(base))
    _, l_base, _ = colorsys.rgb_to_hls(r, g, b)
    dark = min(l_base, 0.32) if dark is None else dark
    if n == 1:
        return [base]
    return [_lighten_hls(base, light - (light - dark) * i / (n - 1)) for i in range(n)]


def diverging(n: int, low: str = "#B2182B", high: str = "#2166AC", mid: str = "#F7F7F7") -> list[str]:
    """n steg i en divergerande skala (under/över ett referensvärde). Udda n ger en neutral mittklass."""
    half = n // 2
    lows = [mix(low, mid, i / max(half, 1)) for i in range(half)]
    highs = [mix(mid, high, (i + 1) / max(half, 1)) for i in range(half)]
    return lows + ([mid] if n % 2 else []) + highs


def categorical(n: int, palette: list[str] | None = None) -> list[str]:
    pal = palette or OKABE_ITO
    if n > len(pal):
        raise ValueError(f"Högst {len(pal)} kategorier kan särskiljas med färg – gruppera eller använd direktetiketter.")
    return pal[:n]


def simulate_cvd(h: str, kind: str = "deutan") -> str:
    """Grov simulering av färgseende (Viénot m.fl. 1999) för att kontrollera att kategorier går att skilja."""
    mats = {
        "protan": ((0.11238, 0.88762, 0.0), (0.11238, 0.88762, 0.0), (0.00401, -0.00401, 1.0)),
        "deutan": ((0.29275, 0.70725, 0.0), (0.29275, 0.70725, 0.0), (-0.02234, 0.02234, 1.0)),
    }
    m = mats[kind]
    r, g, b = hex_to_rgb(h)
    out = [m[i][0] * r + m[i][1] * g + m[i][2] * b for i in range(3)]
    return rgb_to_hex(out)


# Machado, Oliveira & Fernandes (2009), svårighetsgrad 1,0. Tillämpas på linjärt RGB.
_MACHADO = {
    "deutan": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)),
    "protan": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
    "tritan": ((1.255528, -0.076749, -0.178779), (-0.078411, 0.930809, 0.147602), (0.004733, 0.691367, 0.303900)),
}


def _lin(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _lab_from_linear(rgb) -> tuple[float, float, float]:
    r, g, b = rgb
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = (lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116)
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def cvd_delta_e(a: str, b: str, kind: str | None = "deutan") -> float:
    """Färgskillnad (CIE76 ΔE i Lab) mellan två färger efter simulering av nedsatt färgseende
    (Machado m.fl. 2009, i linjärt RGB). kind=None ger skillnaden vid normalt färgseende.
    Tumregel: ΔE under cirka 10–12 är svårt att skilja i diagram."""
    def sim(h):
        lin = [_lin(c / 255) for c in hex_to_rgb(h)]
        if kind is None:
            return lin
        m = _MACHADO[kind]
        return [max(0.0, min(1.0, sum(m[i][j] * lin[j] for j in range(3)))) for i in range(3)]
    return math.dist(_lab_from_linear(sim(a)), _lab_from_linear(sim(b)))


def confusable_pairs(colors: list[str], min_delta_e: float = 12.0,
                     kinds: tuple[str, ...] = ("deutan", "protan")) -> list[tuple[str, str, str, float]]:
    """Färgpar som riskerar att förväxlas: (färg1, färg2, typ, ΔE) där ΔE < min_delta_e.
    Noggrannare än distinguishable(); den äldre funktionen finns kvar för bakåtkompatibilitet."""
    out = []
    for i in range(len(colors)):
        for j in range(i + 1, len(colors)):
            worst = min(((cvd_delta_e(colors[i], colors[j], k), k) for k in kinds), key=lambda t: t[0])
            if worst[0] < min_delta_e:
                out.append((colors[i], colors[j], worst[1], round(worst[0], 1)))
    return out


def distinguishable(colors: list[str], min_delta: float = 12.0, kind: str = "deutan") -> list[tuple[str, str]]:
    """Par av färger som riskerar att förväxlas vid nedsatt färgseende (enkel avståndsmätning i RGB)."""
    sim = [hex_to_rgb(simulate_cvd(c, kind)) for c in colors]
    bad = []
    for i in range(len(colors)):
        for j in range(i + 1, len(colors)):
            d = math.dist(sim[i], sim[j]) / math.sqrt(3)
            if d < min_delta:
                bad.append((colors[i], colors[j]))
    return bad


# ---------------------------------------------------------------- designuttryck

# Typskalor i punkter för bilder i 16:9 (13,33 × 7,5 tum). Anpassas av mottagande skript.
EXPRESSIONS: dict[str, dict] = {
    "institutionell": {
        "sv": "Institutionellt och återhållsamt – nämndunderlag, rapporter, myndighetskommunikation",
        "bg": "#FFFFFF", "text": "#1A1A1A", "muted": "#555555", "accent": "#1F4E79", "accent2": "#C55A11",
        "panel": "#F2F4F7", "font_heading": "Calibri", "font_body": "Calibri", "font_web": "system-ui, 'Segoe UI', Arial, sans-serif",
        "scale": {"display": 40, "h1": 30, "h2": 22, "body": 18, "small": 12}, "grid": {"cols": 12, "margin_in": 0.6, "gutter_in": 0.25},
        "radius": 0.0, "density": "medel", "motion": "ingen",
    },
    "minimalistisk": {
        "sv": "Minimalistiskt – mycket luft, få element, ett budskap per bild",
        "bg": "#FAFAF8", "text": "#111111", "muted": "#6B6B6B", "accent": "#111111", "accent2": "#D9480F",
        "panel": "#EFEFEA", "font_heading": "Helvetica Neue", "font_body": "Helvetica Neue", "font_web": "'Helvetica Neue', Helvetica, Arial, sans-serif",
        "scale": {"display": 54, "h1": 36, "h2": 24, "body": 20, "small": 12}, "grid": {"cols": 12, "margin_in": 0.9, "gutter_in": 0.3},
        "radius": 0.0, "density": "låg", "motion": "subtil",
    },
    "vetenskaplig": {
        "sv": "Vetenskapligt – precision, osäkerhet visas, källor och metod synliga",
        "bg": "#FFFFFF", "text": "#1B1B1B", "muted": "#4D4D4D", "accent": "#0072B2", "accent2": "#D55E00",
        "panel": "#F5F5F5", "font_heading": "Georgia", "font_body": "Calibri", "font_web": "Georgia, 'Times New Roman', serif",
        "scale": {"display": 36, "h1": 28, "h2": 20, "body": 16, "small": 11}, "grid": {"cols": 12, "margin_in": 0.5, "gutter_in": 0.2},
        "radius": 0.0, "density": "hög", "motion": "ingen",
    },
    "redaktionell": {
        "sv": "Redaktionellt – tidningslayout, stark typografi, rubriker som berättar",
        "bg": "#FFFDF8", "text": "#161616", "muted": "#5E5A54", "accent": "#A4161A", "accent2": "#1D3557",
        "panel": "#F3EEE4", "font_heading": "Georgia", "font_body": "Georgia", "font_web": "Georgia, 'Iowan Old Style', serif",
        "scale": {"display": 60, "h1": 40, "h2": 24, "body": 18, "small": 12}, "grid": {"cols": 12, "margin_in": 0.7, "gutter_in": 0.25},
        "radius": 0.0, "density": "medel", "motion": "subtil",
    },
    "pedagogisk": {
        "sv": "Pedagogiskt – tydliga steg, ikoner, upprepning och stöd för förståelse",
        "bg": "#FFFFFF", "text": "#1E2A38", "muted": "#51606F", "accent": "#00796B", "accent2": "#F2A900",
        "panel": "#EAF4F2", "font_heading": "Verdana", "font_body": "Verdana", "font_web": "Verdana, 'Segoe UI', sans-serif",
        "scale": {"display": 40, "h1": 30, "h2": 22, "body": 18, "small": 13}, "grid": {"cols": 12, "margin_in": 0.6, "gutter_in": 0.3},
        "radius": 0.15, "density": "låg", "motion": "subtil",
    },
    "illustrativ": {
        "sv": "Illustrativt – färgytor, former och illustrationer bär berättelsen",
        "bg": "#FFF8F0", "text": "#2B2118", "muted": "#6E5E4E", "accent": "#E76F51", "accent2": "#2A9D8F",
        "panel": "#FCE8D8", "font_heading": "Trebuchet MS", "font_body": "Trebuchet MS", "font_web": "'Trebuchet MS', 'Segoe UI', sans-serif",
        "scale": {"display": 48, "h1": 34, "h2": 22, "body": 18, "small": 12}, "grid": {"cols": 12, "margin_in": 0.6, "gutter_in": 0.3},
        "radius": 0.25, "density": "medel", "motion": "subtil",
    },
    "kreativ": {
        "sv": "Kreativt – djärva kontraster, asymmetri och överraskande komposition",
        "bg": "#14141F", "text": "#F5F5F7", "muted": "#B4B4C6", "accent": "#FF5D73", "accent2": "#7CDEDC",
        "panel": "#23233A", "font_heading": "Avenir Next", "font_body": "Avenir Next", "font_web": "'Avenir Next', Avenir, 'Segoe UI', sans-serif",
        "scale": {"display": 66, "h1": 42, "h2": 26, "body": 20, "small": 12}, "grid": {"cols": 12, "margin_in": 0.6, "gutter_in": 0.25},
        "radius": 0.1, "density": "låg", "motion": "uttrycksfull",
    },
    "datadriven": {
        "sv": "Datadrivet – siffror i fokus, nyckeltal, små multiplar och täta men lugna ytor",
        "bg": "#FFFFFF", "text": "#16202A", "muted": "#5B6B7A", "accent": "#005A8D", "accent2": "#E07A1F",
        "panel": "#F1F4F7", "font_heading": "Segoe UI", "font_body": "Segoe UI", "font_web": "'Segoe UI', system-ui, Arial, sans-serif",
        "scale": {"display": 56, "h1": 28, "h2": 20, "body": 16, "small": 11}, "grid": {"cols": 12, "margin_in": 0.45, "gutter_in": 0.2},
        "radius": 0.05, "density": "hög", "motion": "ingen",
    },
    "cinematisk": {
        "sv": "Cinematiskt – mörka helbildsytor, stor typografi, dramaturgi och rörelse",
        "bg": "#0B0F17", "text": "#F2F4F8", "muted": "#9AA5B5", "accent": "#F4B942", "accent2": "#4FB3BF",
        "panel": "#151C28", "font_heading": "Avenir Next", "font_body": "Avenir Next", "font_web": "'Avenir Next', 'Helvetica Neue', sans-serif",
        "scale": {"display": 72, "h1": 44, "h2": 26, "body": 20, "small": 12}, "grid": {"cols": 12, "margin_in": 0.8, "gutter_in": 0.3},
        "radius": 0.0, "density": "låg", "motion": "uttrycksfull",
    },
}


def theme(expression: str = "institutionell", profile: dict | None = None) -> dict:
    """Designtokens för ett uttryck, eventuellt överlagrade med en grafisk profil (se grafisk-profil).

    Profilens fält: colors.primary/secondary/text/muted/background/panel, fonts.heading/body/web,
    och valfritt palette (kategorisk), sequential_base.
    """
    if expression not in EXPRESSIONS:
        raise ValueError(f"Okänt designuttryck '{expression}'. Välj bland: {', '.join(EXPRESSIONS)}")
    t = json.loads(json.dumps(EXPRESSIONS[expression]))
    t["id"] = expression
    t["palette"] = list(OKABE_ITO)
    t["sequential_base"] = t["accent"]
    if profile:
        c = profile.get("colors", {})
        t["accent"] = c.get("primary", t["accent"])
        t["accent2"] = c.get("secondary", t["accent2"])
        t["text"] = c.get("text", t["text"])
        t["bg"] = c.get("background", t["bg"])
        t["panel"] = c.get("panel", t["panel"])
        t["muted"] = c.get("muted", t["muted"])
        f = profile.get("fonts", {})
        t["font_heading"] = f.get("heading", t["font_heading"])
        t["font_body"] = f.get("body", t["font_body"])
        t["font_web"] = f.get("web", t["font_web"])
        if profile.get("palette"):
            t["palette"] = profile["palette"]
        t["sequential_base"] = profile.get("sequential_base", t["accent"])
        t["profile"] = profile.get("name", "egen profil")
    t["on_accent"] = readable_text(t["accent"])
    return t


def load_profile(path: str | Path) -> dict:
    """Läser en grafisk profil i JSON (eller YAML om PyYAML finns)."""
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    if p.suffix in {".yaml", ".yml"}:
        import yaml  # valfritt beroende
        return yaml.safe_load(text)
    return json.loads(text)


def check_theme(t: dict) -> list[str]:
    """Kontrollerar kontrast i ett tema enligt WCAG 2.2 (1.4.3 och 1.4.11)."""
    issues = []
    for fg, bg, label, minimum in [
        (t["text"], t["bg"], "brödtext mot bakgrund", 4.5), (t["muted"], t["bg"], "dämpad text mot bakgrund", 4.5),
        (t["on_accent"], t["accent"], "text på accentfärg", 4.5), (t["accent"], t["bg"], "accent (grafik) mot bakgrund", 3.0),
        (t["text"], t["panel"], "text mot panel", 4.5),
    ]:
        r = contrast_ratio(fg, bg)
        if r < minimum:
            issues.append(f"{label}: kontrast {r}:1 (krav {minimum}:1)")
    return issues


# ---------------------------------------------------------------- text och layout

# Genomsnittlig teckenbredd i förhållande till teckenstorlek (em). Grov uppskattning för radbrytning.
_CHAR_WIDTH = {"narrow": 0.48, "normal": 0.54, "wide": 0.6}
_WIDE_FONTS = {"Verdana", "Trebuchet MS", "Segoe UI", "Avenir Next"}
_NARROW_FONTS = {"Arial Narrow", "Helvetica Neue Condensed"}


def char_width_factor(font: str) -> float:
    if font in _WIDE_FONTS:
        return _CHAR_WIDTH["wide"]
    if font in _NARROW_FONTS:
        return _CHAR_WIDTH["narrow"]
    return _CHAR_WIDTH["normal"]


def text_width_pt(text: str, size_pt: float, font: str = "Calibri", bold: bool = False) -> float:
    w = sum(0.32 if ch in " .,:;'il|!" else (0.85 if ch in "MWmw@%" else 1.0) for ch in text)
    return w * size_pt * char_width_factor(font) * (1.07 if bold else 1.0)


def wrap(text: str, width_pt: float, size_pt: float, font: str = "Calibri", bold: bool = False) -> list[str]:
    """Radbryter text så att varje rad ryms inom width_pt (uppskattning)."""
    lines: list[str] = []
    for para in str(text).split("\n"):
        cur = ""
        # Dela bara på vanliga mellanslag: hårda mellanslag (t.ex. i "10 605 529") ska inte brytas.
        for word in (w for w in para.replace("\t", " ").split(" ") if w):
            cand = f"{cur} {word}".strip()
            if text_width_pt(cand, size_pt, font, bold) <= width_pt or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def fit_font_size(text: str, width_pt: float, height_pt: float, max_pt: float, min_pt: float = 10,
                  font: str = "Calibri", line_height: float = 1.2, bold: bool = False) -> float:
    """Största teckenstorlek (i halvpunkter) där texten ryms i rutan. Returnerar min_pt om inget ryms."""
    size = max_pt
    while size >= min_pt:
        lines = wrap(text, width_pt, size, font, bold)
        if len(lines) * size * line_height <= height_pt:
            return size
        size -= 0.5
    return min_pt


def grid_columns(total_width: float, cols: int = 12, margin: float = 0.6, gutter: float = 0.25) -> list[tuple[float, float]]:
    """Kolumnernas (x, bredd) i ett grid. Enhet valfri (t.ex. tum)."""
    inner = total_width - 2 * margin
    w = (inner - gutter * (cols - 1)) / cols
    return [(margin + i * (w + gutter), w) for i in range(cols)]


def span(grid: list[tuple[float, float]], start: int, n: int) -> tuple[float, float]:
    """x och bredd för n kolumner från kolumn start (0-baserat)."""
    x0 = grid[start][0]
    x1 = grid[start + n - 1][0] + grid[start + n - 1][1]
    return x0, x1 - x0


# ---------------------------------------------------------------- siffror på svenska

def fmt_number(v: float | int | None, decimals: int = 0, unit: str = "") -> str:
    """Svensk sifferformatering: mellanslag som tusentalsavgränsare och decimalkomma."""
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return ".."
    s = f"{v:,.{decimals}f}".replace(",", " ").replace(".", ",")
    s = s.replace(" ", " ")  # hårt mellanslag så att tal inte bryts
    return f"{s} {unit}".rstrip() if unit else s


def fmt_percent(v: float | None, decimals: int = 0) -> str:
    return fmt_number(None if v is None else v, decimals, "%")


if __name__ == "__main__":
    for name in EXPRESSIONS:
        th = theme(name)
        print(f"{name:14} accent {th['accent']}  text/bg {contrast_ratio(th['text'], th['bg'])}:1  "
              f"problem: {check_theme(th) or 'inga'}")

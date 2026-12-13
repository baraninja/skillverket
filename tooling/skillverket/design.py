# SPDX-License-Identifier: Apache-2.0
"""Skillverkets designsystem på Python-sidan: logotyp, ikoner, accentfärger och generativa illustrationer.

Allt här är *regler*, inte enskilda bilder. En ny kategori, verktygslåda eller skill får ikon, färg och
illustration automatiskt: uttryckligt värde i registret om det finns (``icon``, ``accent``), annars ett
stabilt standardval som räknas fram ur id:t. Ingen sidmall behöver ändras när innehållet växer.

Färgerna sätts aldrig här utan via CSS-variabler (website/assets/style.css), så samma SVG fungerar i
ljust och mörkt läge.
"""
from __future__ import annotations

import hashlib
import html

E = html.escape

# Accentfärger för identitet (kategorier, verktygslådor). Värdena finns som --acc-<namn> i style.css.
# Ordningen är fast; nya id:n får en accent genom hash, aldrig genom att färger cyklas om.
ACCENTS = ["forest", "petrol", "ochre", "moss", "clay", "slate", "sage", "plum"]


def _digest(key: str) -> bytes:
    return hashlib.sha256(key.encode("utf-8")).digest()


def accent(obj: dict) -> str:
    """Accent för ett registerobjekt: ``accent`` om den är giltig, annars stabilt hashval från id."""
    a = obj.get("accent")
    if a in ACCENTS:
        return a
    return ACCENTS[_digest(obj.get("id", ""))[0] % len(ACCENTS)]


# ---------------------------------------------------------------- ikoner (24×24, linje, currentColor)

ICONS: dict[str, str] = {
    # kategori- och ämnesikoner
    "research": '<circle cx="10.5" cy="10.5" r="5.5"/><path d="m15 15 5 5"/><path d="M8 10.5h5M10.5 8v5"/>',
    "chart": '<path d="M4 20h16"/><path d="M7 16v-5M12 16V6M17 16v-8"/>',
    "compass": '<circle cx="12" cy="12" r="8"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6" fill="currentColor"/>',
    "speech": '<path d="M5 6h14v9H10l-4 3v-3H5z"/><path d="M9 10h6"/>',
    "people": '<circle cx="9" cy="9" r="3"/><circle cx="16.5" cy="10" r="2.3"/><path d="M3.5 19c.7-3 3-4.5 5.5-4.5s4.8 1.5 5.5 4.5"/><path d="M15 15c2.2-.4 4.6.8 5.5 3.5"/>',
    "coins": '<ellipse cx="10" cy="7" rx="5" ry="2"/><path d="M5 7v4c0 1.1 2.2 2 5 2s5-.9 5-2V7"/><path d="M9 15c0 1.1 2.2 2 5 2s5-.9 5-2v-4c0-1-1.7-1.8-4-2"/>',
    "shield": '<path d="M12 3.5 19 6v5.5c0 4.2-3 7.4-7 9-4-1.6-7-4.8-7-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4"/><path d="m12 8 1.3 2.7L16 12l-2.7 1.3L12 16l-1.3-2.7L8 12l2.7-1.3z"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "home": '<path d="M4 11 12 4.5 20 11"/><path d="M6.5 9.5V19h11V9.5"/><path d="M12 18.5c-2-1.3-3-2.4-3-3.6a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8c0 1.2-1 2.3-3 3.6z"/>',
    "shapes": '<rect x="4" y="4" width="7" height="7" rx="1"/><circle cx="16.5" cy="7.5" r="3.5"/><path d="M7.5 14 11 20H4z"/><path d="M14 14h6v6h-6z"/>',
    "tools": '<path d="M14.5 6.5a3.5 3.5 0 0 0 4.6 4.6L13 17.2a2 2 0 0 1-2.8-2.8z"/><path d="M5 19l3-3"/>',
    "blocks": '<rect x="4" y="4" width="7" height="7" rx="1.2"/><rect x="13" y="4" width="7" height="7" rx="1.2"/><rect x="4" y="13" width="7" height="7" rx="1.2"/><rect x="13" y="13" width="7" height="7" rx="1.2" stroke-dasharray="2 2"/>',
    "layers": '<path d="m12 4 8.5 4.5L12 13 3.5 8.5z"/><path d="m3.5 12.5 8.5 4.5 8.5-4.5"/><path d="m3.5 16 8.5 4.5 8.5-4.5"/>',
    "doc": '<path d="M7 3.5h7l4 4V20.5H7z"/><path d="M14 3.5v4h4"/><path d="M9.5 12h6M9.5 15h6M9.5 18h4"/>',
    "flask": '<path d="M9.5 3.5h5M10.5 3.5v5L5.5 18a1.8 1.8 0 0 0 1.6 2.5h9.8a1.8 1.8 0 0 0 1.6-2.5l-5-9.5v-5"/><path d="M7.5 14.5h9"/>',
    "book": '<path d="M12 6.5c-1.8-1.3-4.3-2-7.5-2v13c3.2 0 5.7.7 7.5 2 1.8-1.3 4.3-2 7.5-2v-13c-3.2 0-5.7.7-7.5 2z"/><path d="M12 6.5v13"/>',
    "lens": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    "horizon": '<path d="M3 16.5h18"/><path d="M6.5 16.5a5.5 5.5 0 0 1 11 0"/><path d="M12 4.5v3M5.2 7.7l2 2M18.8 7.7l-2 2M5 20h14"/>',
    "library": '<path d="M5 4.5v15M9 4.5v15"/><path d="m13 5.5 3.5-1 3.5 14.5-3.5 1z"/><path d="M3.5 19.5h17"/>',
    # gränssnittsikoner
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    "filter": '<path d="M4 6h16M7 12h10M10 18h4"/>',
    "grid": '<rect x="4" y="4" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1"/>',
    "list": '<path d="M9 6.5h11M9 12h11M9 17.5h11"/><circle cx="5" cy="6.5" r=".8" fill="currentColor"/><circle cx="5" cy="12" r=".8" fill="currentColor"/><circle cx="5" cy="17.5" r=".8" fill="currentColor"/>',
    "copy": '<rect x="8.5" y="8.5" width="11" height="11" rx="2"/><path d="M15.5 8.5V6a1.5 1.5 0 0 0-1.5-1.5H6A1.5 1.5 0 0 0 4.5 6v8A1.5 1.5 0 0 0 6 15.5h2.5"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "external": '<path d="M14 4.5h5.5V10M19.5 4.5 11 13"/><path d="M18 14v5.5H4.5V6H10"/>',
    "download": '<path d="M12 4v11M7 10.5l5 5 5-5"/><path d="M4.5 19.5h15"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    "moon": '<path d="M19.5 14.5A7.5 7.5 0 0 1 9.5 4.5a7.5 7.5 0 1 0 10 10z"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "github": '<path d="M9 19c-4 1.3-4-2-5.5-2.5M14.5 21v-3.2c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.3 4.3 0 0 0-.1-3.2s-1-.3-3.3 1.2a11.4 11.4 0 0 0-6 0C6.5 3.1 5.5 3.4 5.5 3.4a4.3 4.3 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.8c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/>',
    "info": '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5"/><circle cx="12" cy="7.8" r=".7" fill="currentColor"/>',
    "alert": '<path d="M12 4 21 19.5H3z"/><path d="M12 10v4.5"/><circle cx="12" cy="17" r=".7" fill="currentColor"/>',
    "terminal": '<rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="m7.5 10 3 2.5-3 2.5M12.5 15.5h4"/>',
    "box": '<path d="m12 3.5 8 4.2v8.6l-8 4.2-8-4.2V7.7z"/><path d="m4 7.7 8 4.3 8-4.3M12 12v8.5"/>',
}

# Standardikoner för kategorierna i registry/taxonomy.yaml. Nya kategorier kan ange ``icon`` själva;
# utan angiven ikon blir det "blocks" – Skillverkets grundsymbol.
DEFAULT_CATEGORY_ICONS = {
    "research-analysis": "research", "data-statistics": "chart", "public-administration": "compass",
    "management-operations": "target", "communication-accessibility": "speech", "hr-workforce": "people",
    "finance-procurement": "coins", "governance-compliance": "shield", "digital-ai": "spark",
    "collaboration-productivity": "link", "welfare-public-services": "home", "visual-communication": "shapes",
    "maintainers": "tools",
}


def icon_name(obj: dict, default: str = "blocks") -> str:
    n = obj.get("icon") or DEFAULT_CATEGORY_ICONS.get(obj.get("id", ""), default)
    return n if n in ICONS else default


def icon(name: str, size: int = 20, cls: str = "ico", label: str = "") -> str:
    """Inbäddad ikon. Med ``label`` får ikonen en tillgänglig text, annars döljs den för skärmläsare."""
    body = ICONS.get(name, ICONS["blocks"])
    a11y = f'role="img" aria-label="{E(label)}"' if label else 'aria-hidden="true" focusable="false"'
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" {a11y}>{body}</svg>')


# ---------------------------------------------------------------- logotyp

# Märket är ett S byggt av tre byggstenar: två vinkelblock och en tvärbalk. Det står för återanvändbara,
# sammanfogade delar – ingen krona, inget vapen och ingen myndighetssymbolik.
_U = 7.0     # enhet i 40×40-rutan
_OX, _OY, _G = 6.0, 2.5, 0.9


def _pts(cells: list[tuple[float, float]]) -> str:
    return " ".join(f"{_OX + x * _U:.2f},{_OY + y * _U:.2f}" for x, y in cells)


def _mark_paths(c1: str, c2: str, c3: str) -> str:
    g = _G / _U
    top = [(0 + g, 0 + g), (4 - g, 0 + g), (4 - g, 1 - g), (1 - g, 1 - g), (1 - g, 2 - g), (0 + g, 2 - g)]
    mid = [(0 + g, 2 + g), (4 - g, 2 + g), (4 - g, 3 - g), (0 + g, 3 - g)]
    bot = [(3 + g, 3 + g), (4 - g, 3 + g), (4 - g, 5 - g), (0 + g, 5 - g), (0 + g, 4 + g), (3 + g, 4 + g)]
    style = 'stroke-linejoin="round" stroke-width="1.4"'
    return (f'<polygon points="{_pts(top)}" fill="{c1}" stroke="{c1}" {style}/>'
            f'<polygon points="{_pts(mid)}" fill="{c2}" stroke="{c2}" {style}/>'
            f'<polygon points="{_pts(bot)}" fill="{c3}" stroke="{c3}" {style}/>')


def logo_inline(size: int = 32) -> str:
    """Märket för sidhuvudet. Färgerna kommer från CSS (--logo-1..3) och följer ljust/mörkt läge."""
    return (f'<svg class="mark" width="{size}" height="{size}" viewBox="0 0 40 40" aria-hidden="true" focusable="false">'
            + _mark_paths("var(--logo-1)", "var(--logo-2)", "var(--logo-3)") + "</svg>")


# Fasta färger för fristående filer (favicon, appikon, sociala medier) där CSS inte finns.
LOGO_COLORS = {"light": ("#173f31", "#2c6e6a", "#c08a2e"), "dark": ("#9fd0b4", "#5fb3ad", "#e2b25a")}
PAPER, FOREST_DEEP = "#f6f3ec", "#0f2c22"


def logo_file(variant: str) -> str:
    """Fristående SVG: ``mark``, ``mark-dark``, ``favicon``, ``app-icon``, ``wordmark``, ``wordmark-dark``."""
    ns = 'xmlns="http://www.w3.org/2000/svg"'
    lc, dc = LOGO_COLORS["light"], LOGO_COLORS["dark"]
    if variant == "mark":
        return f'<svg {ns} viewBox="0 0 40 40">{_mark_paths(*lc)}</svg>\n'
    if variant == "mark-dark":
        return f'<svg {ns} viewBox="0 0 40 40">{_mark_paths(*dc)}</svg>\n'
    if variant == "favicon":
        # Följer webbläsarens färgschema.
        return (f'<svg {ns} viewBox="0 0 40 40"><style>.a{{fill:{lc[0]};stroke:{lc[0]}}}.b{{fill:{lc[1]};stroke:{lc[1]}}}.c{{fill:{lc[2]};stroke:{lc[2]}}}'
                f'@media (prefers-color-scheme:dark){{.a{{fill:{dc[0]};stroke:{dc[0]}}}.b{{fill:{dc[1]};stroke:{dc[1]}}}.c{{fill:{dc[2]};stroke:{dc[2]}}}}}</style>'
                + _mark_paths("x", "y", "z").replace('fill="x" stroke="x"', 'class="a"').replace('fill="y" stroke="y"', 'class="b"').replace('fill="z" stroke="z"', 'class="c"')
                + "</svg>\n")
    if variant == "app-icon":
        return (f'<svg {ns} viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="{FOREST_DEEP}"/>'
                f'<g transform="translate(6.4 6.4) scale(.68)">{_mark_paths(*dc)}</g></svg>\n')
    if variant in ("wordmark", "wordmark-dark"):
        c = dc if variant.endswith("dark") else lc
        ink = "#ece8de" if variant.endswith("dark") else "#17201c"
        return (f'<svg {ns} viewBox="0 0 220 40"><g>{_mark_paths(*c)}</g>'
                f'<text x="48" y="28.5" font-family="Fraunces, Georgia, \'Times New Roman\', serif" font-size="25" font-weight="600" '
                f'letter-spacing="-.3" fill="{ink}">Skillverket</text></svg>\n')
    raise ValueError(variant)


def _lines(title: str) -> list[str]:
    """Delar rubriken efter första meningen, så att den inte krockar med illustrationen."""
    head, sep, rest = title.partition(". ")
    return [head + "." if sep else head] + ([rest] if rest else [])


def social_card(title: str, subtitle: str) -> str:
    """Delningsbild 1200×630 (Open Graph). Text i SVG; en PNG kan tas fram från denna vid behov."""
    ns = 'xmlns="http://www.w3.org/2000/svg"'
    dc = LOGO_COLORS["dark"]
    art = hero_svg(standalone=True)
    return (f'<svg {ns} viewBox="0 0 1200 630" width="1200" height="630"><rect width="1200" height="630" fill="{FOREST_DEEP}"/>'
            f'<g transform="translate(70 70) scale(2.2)">{_mark_paths(*dc)}</g>'
            f'<text x="170" y="128" font-family="Fraunces, Georgia, serif" font-size="56" font-weight="600" fill="#ece8de">Skillverket</text>'
            + "".join(f'<text x="70" y="{290 + i * 76}" font-family="Fraunces, Georgia, serif" font-size="66" font-weight="500" fill="#ece8de">{E(line)}</text>'
                      for i, line in enumerate(_lines(title)))
            + f'<text x="70" y="{290 + len(_lines(title)) * 76 + 10}" font-family="Inter, Arial, sans-serif" font-size="30" fill="#b9c4bc">{E(subtitle)}</text>'
            f'<g transform="translate(700 300) scale(.62)" opacity=".95">{art}</g></svg>\n')


# ---------------------------------------------------------------- generativa omslag

def cover(key: str, cols: int = 4, rows: int = 2, cls: str = "cover") -> str:
    """Geometriskt omslag (kvartscirklar, halvcirklar, block) som räknas fram ur ``key``.

    Används för kategorier och verktygslådor. Färgerna kommer från omgivande CSS (--c1, --c2, --c3),
    som i sin tur sätts av accentklassen. Samma nyckel ger alltid samma bild.
    """
    d = _digest(key)
    s = 40
    shapes = []
    for i in range(cols * rows):
        x, y = (i % cols) * s, (i // cols) * s
        kind, rot, tone = d[i % 32] % 7, d[(i + 11) % 32] % 4, ("c1", "c2", "c3")[d[(i + 5) % 32] % 3]
        f = f'var(--{tone})'
        if kind == 0:
            shapes.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{f}"/>')
        elif kind in (1, 2):
            cx, cy = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)][rot]
            sweep = [(x + s, y, x, y + s), (x + s, y + s, x, y), (x, y + s, x + s, y), (x, y, x + s, y + s)][rot]
            shapes.append(f'<path d="M{cx} {cy} L{sweep[0]} {sweep[1]} A{s} {s} 0 0 1 {sweep[2]} {sweep[3]} Z" fill="{f}"/>')
        elif kind == 3:
            h = s / 2
            arcs = [f"M{x} {y + s} A{h} {h} 0 0 1 {x + s} {y + s} Z", f"M{x} {y} A{h} {h} 0 0 0 {x + s} {y} Z",
                    f"M{x} {y} A{h} {h} 0 0 1 {x} {y + s} Z", f"M{x + s} {y} A{h} {h} 0 0 0 {x + s} {y + s} Z"][rot]
            shapes.append(f'<path d="{arcs}" fill="{f}"/>')
        elif kind == 4:
            shapes.append(f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s / 2 - 4}" fill="{f}"/>')
        elif kind == 5:
            tri = [f"{x},{y} {x + s},{y} {x},{y + s}", f"{x + s},{y} {x + s},{y + s} {x},{y}",
                   f"{x + s},{y + s} {x},{y + s} {x + s},{y}", f"{x},{y + s} {x},{y} {x + s},{y + s}"][rot]
            shapes.append(f'<polygon points="{tri}" fill="{f}"/>')
        # kind 6: tom ruta – luft i kompositionen
    return (f'<svg class="{cls}" viewBox="0 0 {cols * s} {rows * s}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            f'<rect width="{cols * s}" height="{rows * s}" fill="var(--c0)"/>{"".join(shapes)}</svg>')


# ---------------------------------------------------------------- kategoriillustrationer
#
# Formel: glest geometriskt underlag + integrerat motiv + kategorins accentfärg.
# Motiven ritas med ett litet gemensamt formspråk: "papper" (yta med kontur och förskjuten skugga),
# textrader, accentytor och tunna kopplingar. Allt i ett 180×110-fält, linjebredd 2.
# Färger kommer från CSS: --c0 bakgrund, --c1 accent, --c2 mellanton, --c3 neutral,
# --ill-paper och --ill-line. Därför fungerar samma SVG i ljust och mörkt läge.

_LN = 'stroke="var(--ill-line)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'


def _paper(x, y, w, h, r=5, fill="var(--ill-paper)"):
    return (f'<rect x="{x + 6}" y="{y + 6}" width="{w}" height="{h}" rx="{r}" fill="var(--c2)" opacity=".6"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {_LN}/>')


def _rows(x, y, w, n=3, gap=10, color="var(--ill-line)", op=".4"):
    d = "".join(f"M{x} {y + i * gap}h{w if i < n - 1 else round(w * .6)}" for i in range(n))
    return f'<path d="{d}" stroke="{color}" stroke-width="2" stroke-linecap="round" opacity="{op}" fill="none"/>'


def _dot(x, y, r=5, fill="var(--ill-paper)"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {_LN}/>'


def _link(d, dash=False):
    return f'<path d="{d}" fill="none" {_LN}{" stroke-dasharray=\"4 5\"" if dash else ""} opacity=".7"/>'


def _check(x, y, s=1.0, color="var(--c1)"):
    return f'<path d="M{x} {y}l{6 * s} {6 * s} {12 * s} {-13 * s}" fill="none" stroke="{color}" stroke-width="{3 * s}" stroke-linecap="round" stroke-linejoin="round"/>'


def _m_research():
    return (_link("M98 34 L132 20 L164 44 L146 84", True) + _dot(132, 20) + _dot(164, 44) + _dot(146, 84, 5, "var(--c1)")
            + _paper(18, 6, 80, 98) + '<rect x="30" y="20" width="36" height="8" rx="2" fill="var(--c1)"/>' + _rows(30, 42, 56, 5, 10)
            + '<circle cx="96" cy="78" r="22" fill="var(--c1)" opacity=".28"/><circle cx="96" cy="78" r="22" fill="none" ' + _LN + '/>'
            + '<path d="M112 94 L130 112" stroke="var(--ill-line)" stroke-width="6" stroke-linecap="round"/>')


def _m_data():
    bars = [(34, 30, "var(--c2)"), (64, 50, "var(--c1)"), (94, 38, "var(--c2)"), (124, 64, "var(--c1)")]
    out = _paper(10, 4, 160, 102)
    out += "".join(f'<path d="M24 {y}H156" stroke="var(--ill-line)" stroke-width="1" opacity=".18"/>' for y in (26, 46, 66))
    out += "".join(f'<rect x="{x}" y="{92 - h}" width="18" height="{h}" rx="2" fill="{c}" {_LN}/>' for x, h, c in bars)
    pts = [(43, 52), (73, 34), (103, 44), (133, 18)]
    out += '<path d="M24 92H156" ' + _LN + '/>' + _link("M" + " L".join(f"{x} {y}" for x, y in pts))
    return out + "".join(_dot(x, y, 4) for x, y in pts)


def _m_flow():
    return (_link("M54 58 H78") + _link("M118 58 H124 V26 H132") + _link("M118 58 H124 V84 H132")
            + _paper(6, 30, 48, 58) + _rows(16, 46, 28, 4, 9)
            + '<polygon points="98,38 118,58 98,78 78,58" fill="var(--c1)" ' + _LN + '/>'
            + _paper(132, 6, 42, 40) + _check(144, 26) + _paper(132, 64, 42, 40) + _rows(141, 78, 24, 2, 10))


def _m_target():
    return ('<circle cx="62" cy="60" r="44" fill="var(--ill-paper)" ' + _LN + '/>'
            '<circle cx="62" cy="60" r="29" fill="var(--c2)" ' + _LN + '/>'
            '<circle cx="62" cy="60" r="14" fill="var(--c1)" ' + _LN + '/>'
            + _link("M66 56 L156 12") + '<path d="M146 10 L158 11 L154 22" fill="none" ' + _LN + '/>'
            + '<path d="M118 104 V88 H136 V74 H154 V60 H172" fill="none" ' + _LN + '/>' + _dot(172, 60, 4, "var(--c1)"))


def _m_dialog():
    b1 = '<path d="M14 12 h92 a6 6 0 0 1 6 6 v38 a6 6 0 0 1 -6 6 h-62 l-14 12 v-12 h-16 a6 6 0 0 1 -6 -6 v-38 a6 6 0 0 1 6 -6z" '
    b2 = '<path d="M76 52 h86 a6 6 0 0 1 6 6 v34 a6 6 0 0 1 -6 6 h-12 v12 l-14 -12 h-60 a6 6 0 0 1 -6 -6 v-34 a6 6 0 0 1 6 -6z" '
    return (b1.replace('" ', '" transform="translate(6 6)" ', 1) + 'fill="var(--c2)" opacity=".6"/>' + b1 + f'fill="var(--ill-paper)" {_LN}/>'
            + _rows(24, 28, 70, 3, 10) + b2 + f'fill="var(--c1)" {_LN}/>' + _rows(88, 68, 64, 3, 10, "var(--ill-paper)", ".9")
            + '<path d="M150 14a14 14 0 0 1 0 20M158 8a24 24 0 0 1 0 32" fill="none" ' + _LN + ' opacity=".55"/>')


def _person(x, y, fill):
    return (f'<circle cx="{x}" cy="{y}" r="10" fill="{fill}" {_LN}/>'
            f'<path d="M{x - 18} {y + 32} a18 16 0 0 1 36 0z" fill="{fill}" {_LN}/>')


def _m_people():
    out = _paper(8, 10, 66, 94) + _paper(106, 10, 66, 94) + _person(41, 34, "var(--c2)") + _person(139, 34, "var(--c1)")
    for x0, fills in ((18, ("var(--c1)", "var(--c3)", "var(--c2)")), (116, ("var(--c1)", "var(--c2)", "var(--c3)"))):
        out += "".join(f'<rect x="{x0 + i * 16}" y="80" width="12" height="12" rx="2" fill="{f}" {_LN}/>' for i, f in enumerate(fills))
    return out + _link("M74 58 H106", True) + '<circle cx="90" cy="58" r="9" fill="var(--c1)" ' + _LN + '/>'


def _m_finance():
    out = ""
    for i in range(4):
        y = 92 - i * 14
        f = "var(--c1)" if i % 2 else "var(--c2)"
        out += f'<path d="M14 {y} v10 a26 8 0 0 0 52 0 v-10" fill="{f}" {_LN}/><ellipse cx="40" cy="{y}" rx="26" ry="8" fill="{f}" {_LN}/>'
    out += _paper(92, 6, 76, 100) + _rows(104, 24, 52, 4, 11)
    out += '<path d="M104 78 H156" ' + _LN + '/><rect x="134" y="86" width="22" height="8" rx="2" fill="var(--c1)"/>'
    return out


def _m_law():
    return (_paper(14, 6, 82, 100) + '<text x="34" y="76" font-family="Fraunces, Georgia, serif" font-size="58" font-weight="600" fill="var(--c1)">§</text>'
            + _rows(66, 30, 18, 3, 10) + _rows(26, 92, 58, 1)
            + '<path d="M138 26 l28 10 v20 c0 20 -14 32 -28 38 c-14 -6 -28 -18 -28 -38 v-20z" fill="var(--ill-paper)" ' + _LN + '/>'
            + _check(127, 58, 1.0))


def _m_modules():
    pos = [(16 + c * 56, 10 + r * 54) for r in range(2) for c in range(3)]
    fills = ["var(--ill-paper)", "var(--c1)", "var(--ill-paper)", "var(--c2)", "var(--ill-paper)", "var(--c1)"]
    out = _link("M31 25 H143 M31 79 H143 M31 25 V79 M87 25 V79 M143 25 V79")
    for (x, y), f in zip(pos, fills):
        out += f'<rect x="{x}" y="{y}" width="30" height="30" rx="6" fill="{f}" {_LN}/>'
    return out + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="var(--ill-line)"/>' for x, y in ((59, 25), (115, 79), (31, 52), (143, 52)))


def _m_board():
    out = _paper(10, 8, 104, 96) + '<rect x="10" y="8" width="104" height="18" rx="5" fill="var(--c1)" ' + _LN + '/>'
    for r in range(3):
        for c in range(3):
            x, y = 20 + c * 30, 36 + r * 21
            out += f'<rect x="{x}" y="{y}" width="24" height="15" rx="2" fill="{"var(--c2)" if (r + c) % 3 == 0 else "none"}" stroke="var(--ill-line)" stroke-width="1.5" opacity=".8"/>'
    return out + '<circle cx="142" cy="44" r="20" fill="var(--c1)" opacity=".35"/><circle cx="142" cy="44" r="20" fill="none" ' + _LN + '/>' \
        + '<circle cx="158" cy="68" r="20" fill="none" ' + _LN + '/>' + _check(140, 80, .8)


def _m_home():
    return ('<path d="M4 104 H176" ' + _LN + ' opacity=".5"/>'
            + '<rect x="24" y="48" width="70" height="56" fill="var(--c2)" opacity=".6" transform="translate(6 0)"/>'
            + '<rect x="24" y="48" width="70" height="56" fill="var(--ill-paper)" ' + _LN + '/>'
            + '<polygon points="16,52 59,14 102,52" fill="var(--c1)" ' + _LN + '/>'
            + '<rect x="50" y="72" width="18" height="32" fill="var(--c2)" ' + _LN + '/>' + '<rect x="32" y="62" width="12" height="12" fill="none" ' + _LN + '/>'
            + _person(126, 60, "var(--c1)") + _person(158, 66, "var(--c2)"))


def _m_layout():
    return (_paper(8, 6, 106, 98) + '<rect x="18" y="16" width="86" height="40" rx="3" fill="var(--c2)"/>'
            + '<path d="M18 56 L46 32 L64 46 L78 36 L104 56Z" fill="var(--c1)"/><circle cx="88" cy="28" r="6" fill="var(--ill-paper)"/>'
            + '<rect x="18" y="16" width="86" height="40" rx="3" fill="none" ' + _LN + '/>' + _rows(18, 70, 86, 3, 10)
            + "".join(f'<circle cx="148" cy="{20 + i * 34}" r="13" fill="{f}" {_LN}/>' for i, f in enumerate(("var(--c1)", "var(--c2)", "var(--c3)"))))


def _m_icon(name):
    """Reserv för kategorier utan eget motiv: kategorins ikon på ett pappersark, med modulblock."""
    return (_paper(40, 8, 100, 94) + f'<g transform="translate(60 25) scale(2.5)" fill="none" stroke="var(--c1)" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS.get(name, ICONS["blocks"])}</g>'
            + '<rect x="150" y="70" width="22" height="22" rx="4" fill="var(--c1)" ' + _LN + '/><rect x="8" y="22" width="22" height="22" rx="4" fill="var(--c2)" ' + _LN + '/>')


MOTIFS = {
    "research": _m_research, "data": _m_data, "flow": _m_flow, "target": _m_target, "dialog": _m_dialog,
    "people": _m_people, "finance": _m_finance, "law": _m_law, "modules": _m_modules, "board": _m_board,
    "home": _m_home, "layout": _m_layout,
}
DEFAULT_CATEGORY_MOTIFS = {
    "research-analysis": "research", "data-statistics": "data", "public-administration": "flow",
    "management-operations": "target", "communication-accessibility": "dialog", "hr-workforce": "people",
    "finance-procurement": "finance", "governance-compliance": "law", "digital-ai": "modules",
    "collaboration-productivity": "board", "welfare-public-services": "home", "visual-communication": "layout",
}


def motif_name(cat: dict) -> str:
    """Motiv ur kategorins metadata (``motif``), standardtabellen eller – för nya kategorier – ikonen."""
    m = cat.get("motif") or DEFAULT_CATEGORY_MOTIFS.get(cat.get("id", ""))
    return m if m in MOTIFS else f"icon:{icon_name(cat)}"


def _motif_svg(cat: dict) -> str:
    m = motif_name(cat)
    return _m_icon(m[5:]) if m.startswith("icon:") else MOTIFS[m]()


def _backdrop(key: str, w: int, h: int, keep: tuple[float, float]) -> str:
    """Glest underlag: en form per kvadratisk cell, ur ett litet formbibliotek. Ytan bakom motivet hålls lugn."""
    d = _digest(key)
    out = [f'<rect width="{w}" height="{h}" fill="var(--c0)"/>']
    cells = max(1, round(w / h))
    s = w / cells
    for i in range(cells):
        x = i * s
        calm = x + s > keep[0] and x < keep[1]
        kind = d[i % 32] % 5 if not calm else (5 if d[i % 32] % 2 else 4)
        k = d[(i + 7) % 32]
        if kind == 0:   # kvartscirkel i ett hörn
            cx, cy = (x, 0) if k % 4 == 0 else (x + s, 0) if k % 4 == 1 else (x, h) if k % 4 == 2 else (x + s, h)
            out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{h * .62:.0f}" fill="var(--c2)" opacity=".3"/>')
        elif kind == 1:  # halvcirkel mot underkanten
            out.append(f'<circle cx="{x + s / 2:.0f}" cy="{h}" r="{h * .34:.0f}" fill="var(--c3)"/>')
        elif kind == 2:  # ring
            out.append(f'<circle cx="{x + s * .5:.0f}" cy="{h * .45:.0f}" r="{h * .24:.0f}" fill="none" stroke="var(--c2)" stroke-width="2" opacity=".7"/>')
        elif kind == 3:  # block
            out.append(f'<rect x="{x + s * .2:.0f}" y="{h * .55:.0f}" width="{s * .45:.0f}" height="{h * .45:.0f}" fill="var(--c3)"/>')
        elif kind == 4:  # punktnät
            dots = "".join(f'<circle cx="{x + s * .15 + c * 12:.0f}" cy="{h * .18 + r * 12:.0f}" r="1.4"/>' for r in range(int(h * .66 // 12)) for c in range(int(s * .7 // 12)))
            out.append(f'<g fill="var(--ill-line)" opacity=".16">{dots}</g>')
        # kind 5: tom cell (bara bakom motivet)
    out.append(f'<path d="M0 {h * .86:.0f}H{w}" stroke="var(--ill-line)" stroke-width="1" opacity=".12"/>')
    return "".join(out)


def category_illustration(cat: dict, fmt: str = "card", cls: str = "ill") -> str:
    """Kategoriillustration: underlag + motiv. ``card`` för kort (centrerat), ``banner`` för kategorisidor (motiv till höger)."""
    if fmt == "banner":
        w, h, sc = 1200, 200, 1.45
        mx = w - 180 * sc - 120
        par = "xMaxYMid slice"
    else:
        w, h, sc = 400, 140, .88
        mx = (w - 180 * sc) / 2
        par = "xMidYMid slice"
    my = (h - 110 * sc) / 2 + 2
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="{par}" aria-hidden="true" focusable="false">'
            f'{_backdrop(cat.get("id", ""), w, h, (mx - 30, mx + 180 * sc + 30))}'
            f'<g transform="translate({mx:.0f} {my:.0f}) scale({sc})">{_motif_svg(cat)}</g></svg>')


def _m_map():
    """Stiliserad karta (ingen verklig geografi): fält, väg och kartnålar."""
    fields = ["M14 18 L70 10 L84 46 L30 58 Z", "M84 46 L70 10 L150 14 L160 52 Z", "M30 58 L84 46 L96 98 L20 100 Z",
              "M84 46 L160 52 L166 100 L96 98 Z"]
    fills = ["var(--c2)", "var(--ill-paper)", "var(--ill-paper)", "var(--c3)"]
    out = (f'<rect x="16" y="14" width="154" height="92" rx="4" fill="var(--c2)" opacity=".6"/>'
           + "".join(f'<path d="{d}" fill="{f}" stroke="var(--ill-line)" stroke-width="1.5" stroke-linejoin="round"/>' for d, f in zip(fields, fills))
           + '<path d="M10 104 L10 8 L166 8 L170 104 Z" fill="none" stroke="none"/>')
    out += _link("M40 84 C60 70 70 76 90 62 S130 40 140 30", True)
    for x, y, f in ((40, 84, "var(--c1)"), (140, 30, "var(--c1)")):
        out += f'<path d="M{x} {y} c-9 -10 -9 -22 0 -22 c9 0 9 12 0 22z" fill="{f}" {_LN}/><circle cx="{x}" cy="{y - 15}" r="3" fill="var(--ill-paper)"/>'
    return out


MOTIFS["map"] = _m_map


def _m_library():
    """Metodbiblioteket: en bokhylla med böcker av olika höjd och en lupp."""
    books = [(22, 34, "var(--c1)"), (40, 22, "var(--c2)"), (56, 40, "var(--c1)"), (74, 28, "var(--c2)"), (90, 18, "var(--c1)")]
    out = _paper(10, 6, 160, 98)
    out += "".join(f'<rect x="{x}" y="{y}" width="14" height="{88 - y}" rx="2" fill="{c}" {_LN}/>' for x, y, c in books)
    out += '<path d="M108 88 L124 30 L138 34 L122 92 Z" fill="var(--ill-paper)" ' + _LN + '/>'
    out += '<path d="M16 88H164" ' + _LN + '/>' + _rows(140, 40, 18, 3, 10)
    return out


MOTIFS["library"] = _m_library
DEFAULT_CATEGORY_MOTIFS["method-library"] = "library"


def _toolbox(tones: list[str]) -> str:
    """Öppen verktygslåda i ett 120×96-fält med ett block per skill."""
    n = max(len(tones), 1)
    tones = tones or ["var(--c3)"]
    gap = 3
    wb = min(14.0, (100 - (n - 1) * gap) / n)
    x0 = 60 - (n * wb + (n - 1) * gap) / 2
    out = '<path d="M42 50 V20 a6 6 0 0 1 6 -6 h24 a6 6 0 0 1 6 6 V50" fill="none" stroke="var(--ill-line)" stroke-width="4" stroke-linecap="round"/>'
    for i, t in enumerate(tones):
        h = 18 + (i * 7) % 20
        x = x0 + i * (wb + gap)
        if t is None:   # tom plats: här kommer ett nytt bidrag
            out += f'<rect x="{x:.1f}" y="{50 - h}" width="{wb:.1f}" height="{h + 20}" rx="2" fill="none" {_LN} stroke-dasharray="3 3" opacity=".7"/>'
        else:
            out += f'<rect x="{x:.1f}" y="{50 - h}" width="{wb:.1f}" height="{h + 20}" rx="2" fill="{t}" {_LN}/>'
    out += _paper(4, 50, 112, 42) + '<rect x="48" y="64" width="24" height="9" rx="2" fill="var(--c1)" ' + _LN + '/>'
    return out


def collection_illustration(col: dict, member_categories: list[dict], fmt: str = "card", cls: str = "ill") -> str:
    """Verktygslåda: motiv ur lådans huvudkategori (eller ``motif``) + en låda med ett block per skill.

    ``member_categories`` är kategorin för varje skill i lådan, i lådans ordning. Blocken färgas efter
    kategori: huvudkategorin i accentfärg, den näst vanligaste i mellanton, övriga neutralt.
    """
    from collections import Counter
    ranked = [cid for cid, _ in Counter(c.get("id", "") for c in member_categories).most_common()]
    main = next((c for c in member_categories if ranked and c.get("id") == ranked[0]), {"id": col.get("id", "")})
    cm = col.get("motif") or ""
    motif = cm if cm in MOTIFS or (cm.startswith("icon:") and cm[5:] in ICONS) else motif_name(main)
    art = _m_icon(motif[5:]) if motif.startswith("icon:") else MOTIFS[motif]()
    tone = {cid: ("var(--c1)", "var(--c2)")[i] if i < 2 else "var(--c3)" for i, cid in enumerate(ranked)}
    box = _toolbox([tone[c.get("id", "")] for c in member_categories][:14])
    if fmt == "banner":
        w, h, sc = 1200, 200, 1.2      # motiv och låda ryms i de högra ~450 enheterna, som syns även på mobil
        tx = w - 50 - 120 * sc
        mx = tx - 30 - 180 * sc
        par = "xMaxYMid slice"
    else:
        w, h, sc = 400, 140, .8
        mx = 54
        tx = mx + 180 * sc + 14
        par = "xMidYMid slice"
    my, ty = (h - 110 * sc) / 2 + 2, (h - 96 * sc) / 2 + 2
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="{par}" aria-hidden="true" focusable="false">'
            f'{_backdrop(col.get("id", ""), w, h, (mx - 30, tx + 120 * sc + 30))}'
            f'<g transform="translate({mx:.0f} {my:.0f}) scale({sc})">{art}</g>'
            f'<g transform="translate({tx:.0f} {ty:.0f}) scale({sc})">{box}</g></svg>')




def contribute_illustration(cls: str = "ill") -> str:
    """Bidragsbandet: ett förslag blir ett nytt block i verktygslådan. Samma formspråk som kategorierna."""
    tones = ["var(--c3)", "var(--c2)", "var(--c3)", "var(--c2)", None, "var(--c3)", "var(--c2)"]
    n, gap = len(tones), 3
    wb = min(14.0, (100 - (n - 1) * gap) / n)
    sx = 60 - (n * wb + (n - 1) * gap) / 2 + 4 * (wb + gap)       # x för den tomma platsen
    tx, ty, sc = 214, 112, 1.25
    slot_x = tx + sx * sc
    dots = "".join(f'<circle cx="{300 + c * 14}" cy="{40 + r * 14}" r="1.6"/>' for r in range(3) for c in range(6))
    # Två lager: underlaget fyller ytan (slice), motivet ryms alltid med luft runt sig (meet).
    return (f'<svg class="{cls} ill-bg" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            '<rect width="400" height="300" fill="var(--c0)"/>'
            '<circle cx="0" cy="0" r="170" fill="var(--c2)" opacity=".55"/>'
            '<circle cx="400" cy="300" r="90" fill="var(--c3)" opacity=".14"/>'
            f'<g fill="var(--c3)" opacity=".35">{dots}</g>'
            '<path d="M0 250H400" stroke="var(--c3)" stroke-width="1" opacity=".25"/></svg>'
            f'<svg class="{cls} ill-fg" viewBox="-4 30 408 230" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false">'
            f'<g transform="translate(36 96)">{_paper(0, 0, 100, 122)}'
            '<rect x="14" y="16" width="44" height="9" rx="2" fill="var(--c1)"/>' + _rows(14, 42, 72, 5, 12)
            + '<circle cx="96" cy="4" r="15" fill="var(--c1)" ' + _LN + '/>'
            '<path d="M96 -4v16M88 4h16" stroke="var(--ill-line)" stroke-width="2.5" stroke-linecap="round"/></g>'
            f'<path d="M140 120 C175 70 {slot_x - 30:.0f} 50 {slot_x + wb * sc / 2:.0f} 66" fill="none" stroke="var(--ill-paper)" '
            'stroke-width="2" stroke-dasharray="4 6" stroke-linecap="round" opacity=".7"/>'
            f'<g transform="translate({tx} {ty}) scale({sc})">{_toolbox(tones)}</g>'
            f'<g class="float"><rect x="{slot_x:.1f}" y="{ty + 24 * sc - 52:.0f}" width="{wb * sc:.1f}" height="{30 * sc:.0f}" rx="2" fill="var(--c1)" {_LN}/></g>'
            '</svg>')


# ---------------------------------------------------------------- isometrisk illustration

_A = 26.0          # halv rutbredd
_B = _A / 2        # halv ruthöjd (2:1-dimetri)
_H = _A * 0.92     # höjdenhet


def _p(x: float, y: float, z: float) -> tuple[float, float]:
    return ((x - y) * _A, (x + y) * _B - z * _H)


def _poly(pts, **attrs) -> str:
    a = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
    return f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in pts)}" {a}/>'


def _box(x, y, z, dx, dy, dz, tone, extra="", cls="") -> tuple[str, list]:
    top = [_p(x, y, z + dz), _p(x + dx, y, z + dz), _p(x + dx, y + dy, z + dz), _p(x, y + dy, z + dz)]
    left = [_p(x, y + dy, z), _p(x + dx, y + dy, z), _p(x + dx, y + dy, z + dz), _p(x, y + dy, z + dz)]
    right = [_p(x + dx, y, z), _p(x + dx, y + dy, z), _p(x + dx, y + dy, z + dz), _p(x + dx, y, z + dz)]
    f = f"var(--iso-{tone})"
    edge = 'stroke="var(--iso-edge)" stroke-width=".7" stroke-linejoin="round"'
    svg = (f'<g class="{cls}">' if cls else "<g>") + (
        _poly(left, fill=f) + _poly(left, fill="var(--iso-shade-1)")
        + _poly(right, fill=f) + _poly(right, fill="var(--iso-shade-2)")
        + _poly(top, fill=f)
        + _poly(top + [top[0]], fill="none").replace("/>", f" {edge}/>")
        + _poly(left, fill="none").replace("/>", f" {edge}/>")
        + _poly(right, fill="none").replace("/>", f" {edge}/>")
        + extra + "</g>")
    return svg, top + left + right


def _lines_on_top(x, y, z, dx, dy, n=3) -> str:
    out = []
    for i in range(n):
        yy = y + dy * (0.25 + i * 0.22)
        a, b = _p(x + dx * 0.15, yy, z), _p(x + dx * (0.85 if i < n - 1 else 0.55), yy, z)
        out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="var(--iso-line)" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>')
    return "".join(out)


# Scenen: en arbetsyta av moduler. Dokument, diagram och block står på en gemensam platta;
# tunna linjer förbinder dem med noder ovanför – kunskap som kopplas ihop. Ett block är på väg
# ner i sin lucka: nästa bidrag.
_SCENE = [
    # x, y, z, dx, dy, dz, ton, typ
    (0.0, 0.0, 0.0, 9.0, 7.0, 0.35, "paper", "slab"),
    (5.6, 0.6, 0.35, 1.6, 1.6, 3.4, "forest", "tower"),
    (3.6, 0.5, 0.35, 1.5, 1.2, 2.0, "petrol", "block"),
    (0.6, 0.7, 0.35, 2.2, 1.6, 1.0, "sage", "block"),
    (1.1, 1.0, 1.35, 0.9, 0.9, 0.9, "ochre", "block"),
    (7.5, 0.7, 0.35, 1.0, 1.0, 1.2, "graphite", "block"),
    (0.5, 3.4, 0.35, 2.4, 1.7, 0.45, "bone", "doc"),
    (3.6, 2.6, 0.35, 1.8, 1.4, 0.6, "sage", "block"),
    (6.0, 3.3, 0.35, 2.2, 2.0, 0.4, "bone", "chart"),
    (3.4, 4.6, 0.35, 1.4, 1.4, 1.4, "ochre", "block"),
    (0.8, 5.6, 0.35, 1.4, 1.0, 0.7, "forest", "block"),
    (5.2, 5.6, 0.35, 1.2, 1.0, 0.5, "petrol", "block"),
]
_FLOAT = (3.75, 2.75, 1.9, 1.5, 1.1, 0.6, "ochre")   # blocket på väg ner över sagelådan


def hero_svg(standalone: bool = False) -> str:
    """Startsidans illustration som inbäddad SVG. Färger via CSS-variabler (--iso-*)."""
    parts, pts = [], []
    for x, y, z, dx, dy, dz, tone, kind in sorted(_SCENE, key=lambda b: (b[7] != "slab", b[0] + b[1] + b[3] / 2 + b[4] / 2 + b[2] * 2)):
        extra = ""
        if kind == "doc":
            extra = _lines_on_top(x, y, z + dz, dx, dy, 3)
        svg, p = _box(x, y, z, dx, dy, dz, tone, extra)
        parts.append(svg)
        pts += p
        if kind == "chart":
            for i, h in enumerate((0.6, 1.1, 0.8, 1.6)):
                bx = x + 0.25 + i * 0.48
                s, p = _box(bx, y + 0.7, z + dz, 0.3, 0.3, h, ("forest", "petrol", "sage", "ochre")[i])
                parts.append(s)
                pts += p
    # Noder och förbindelser
    nodes = [(6.4, 1.4, 6.2), (4.35, 1.1, 4.6), (1.55, 1.45, 4.0), (8.0, 1.2, 4.4), (7.1, 4.3, 3.2)]
    anchors = [(6.4, 1.4, 3.75), (4.35, 1.1, 2.35), (1.55, 1.45, 2.25), (8.0, 1.2, 1.55), (7.1, 4.3, 1.9)]
    lines = []
    for (nx, ny, nz), (ax, ay, az) in zip(nodes, anchors):
        a, b = _p(ax, ay, az), _p(nx, ny, nz)
        lines.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="var(--iso-ink)" stroke-width=".9" opacity=".5"/>')
        pts.append(b)
    sp = [_p(*n) for n in nodes]
    order = [2, 1, 0, 3, 4, 0]
    path = "M" + " L".join(f"{sp[i][0]:.1f} {sp[i][1]:.1f}" for i in order)
    lines.append(f'<path d="{path}" fill="none" stroke="var(--iso-ink)" stroke-width=".9" stroke-dasharray="3 4" opacity=".45"/>')
    for i, (px, py) in enumerate(sp):
        r = 7 if i == 0 else 5
        lines.append(f'<circle class="node n{i}" cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="var(--iso-node)" stroke="var(--iso-ink)" stroke-width=".9"/>'
                     f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r / 2.6:.1f}" fill="var(--iso-ink)"/>')
    # Svävande block med streckad lucka
    fx, fy, fz, dx, dy, dz, tone = _FLOAT
    slot = [_p(fx, fy, 0.95), _p(fx + dx, fy, 0.95), _p(fx + dx, fy + dy, 0.95), _p(fx, fy + dy, 0.95)]
    slot_svg = _poly(slot, fill="none").replace("/>", ' stroke="var(--iso-ink)" stroke-width="1" stroke-dasharray="3 3" opacity=".6"/>')
    fsvg, p = _box(fx, fy, fz, dx, dy, dz, tone, cls="float")
    pts += p + slot
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    pad = 14
    vb = f"{min(xs) - pad:.0f} {min(ys) - pad:.0f} {max(xs) - min(xs) + 2 * pad:.0f} {max(ys) - min(ys) + 2 * pad:.0f}"
    body = "".join(parts) + slot_svg + "".join(lines) + fsvg
    if standalone:
        style = ("<style>svg{--iso-paper:#1c2722;--iso-bone:#e9e3d4;--iso-forest:#2f6b52;--iso-petrol:#2c6e6a;--iso-sage:#9db99c;"
                 "--iso-ochre:#d4a24a;--iso-graphite:#3a4540;--iso-edge:#0b1410;--iso-ink:#e9e3d4;--iso-node:#1c2722;--iso-line:#17201c;"
                 "--iso-shade-1:rgba(0,0,0,.16);--iso-shade-2:rgba(0,0,0,.32)}</style>")
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{style}{body}</svg>'
    return (f'<svg class="hero-art" viewBox="{vb}" role="img" aria-label="Illustration: moduler och dokument på en arbetsyta, '
            f'sammankopplade med linjer. Ett nytt block sänks ner på sin plats.">{body}</svg>')


def sprite() -> str:
    """Alla ikoner som SVG-sprite (assets/icons.svg) för klientrenderade kort."""
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
                   f'stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg xmlns="http://www.w3.org/2000/svg">{syms}</svg>\n'


# ---------------------------------------------------------------- tokens → CSS

def tokens() -> dict:
    import yaml
    from . import core
    return yaml.safe_load((core.ROOT / "website" / "design" / "tokens.yaml").read_text(encoding="utf-8"))


def tokens_css() -> str:
    """assets/tokens.css: CSS-variabler för ljust läge, mörkt läge (system eller valt) och accentklasser."""
    t = tokens()

    def block(i: int) -> str:
        v = [f"--{k}: {c[i]};" for k, c in t["color"].items()]
        return " ".join(v)

    static = [f"--font-{k}: {v};" for k, v in t["font"].items()]
    static += [f"--fs-{k}: {v};" for k, v in t["size"].items()]
    static += [f"--s-{k}: {v};" for k, v in t["space"].items()]
    static += [f"--r-{k}: {v};" for k, v in t["radius"].items()]
    static += [f"--{k}: {v};" for k, v in t["layout"].items()]
    acc_l = " ".join(f".acc-{n} {{ --acc: {a['acc'][0]}; --acc-soft: {a['soft'][0]}; --acc-mid: {a['mid'][0]}; }}" for n, a in t["accents"].items())
    acc_d = " ".join(f".acc-{n} {{ --acc: {a['acc'][1]}; --acc-soft: {a['soft'][1]}; --acc-mid: {a['mid'][1]}; }}" for n, a in t["accents"].items())
    dark_sel = ":root:not([data-theme=light])"
    acc_dark_sys = " ".join(f"{dark_sel} {s}" for s in acc_d.replace("} ", "}\n").split("\n"))
    acc_dark_set = " ".join(f":root[data-theme=dark] {s}" for s in acc_d.replace("} ", "}\n").split("\n"))
    return (
        "/* SPDX-License-Identifier: Apache-2.0 */\n/* Genererad från website/design/tokens.yaml – redigera inte för hand. */\n"
        f":root {{ color-scheme: light dark; {' '.join(static)} {block(0)} }}\n"
        f":root[data-theme=light] {{ color-scheme: light; }}\n"
        f"@media (prefers-color-scheme: dark) {{ {dark_sel} {{ color-scheme: dark; {block(1)} }}\n{acc_dark_sys} }}\n"
        f":root[data-theme=dark] {{ color-scheme: dark; {block(1)} }}\n"
        f"{acc_l}\n{acc_dark_set}\n"
    )


def _lum(hexc: str) -> float:
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# Par som måste klara WCAG 2.2 AA: (förgrund, bakgrund, minsta kontrast). 3.0 = grafik/fokus/stor text.
CONTRAST_PAIRS = [
    *[(fg, bg, 4.5) for fg in ("ink", "ink-2", "ink-3", "link") for bg in ("bg", "surface", "surface-2")],
    ("ink", "surface-3", 4.5), ("ink-2", "surface-3", 4.5),
    ("on-brand", "brand", 4.5), ("on-band", "band", 4.5), ("on-band-2", "band", 4.5),
    ("ochre-ink", "ochre-soft", 4.5), ("ochre-ink", "bg", 4.5), ("petrol", "bg", 4.5),
    ("ok", "ok-soft", 4.5), ("warn", "warn-soft", 4.5), ("danger", "danger-soft", 4.5), ("info", "info-soft", 4.5),
    ("code-ink", "code-bg", 4.5), ("focus", "bg", 3.0), ("focus", "surface", 3.0), ("line-strong", "bg", 1.6),
]


def contrast_report() -> list[tuple[str, str, str, float, float]]:
    """Alla kontrollerade par i båda lägena: (läge, förgrund, bakgrund, kontrast, krav)."""
    t = tokens()
    c = t["color"]
    out = []
    for i, mode in enumerate(("ljust", "mörkt")):
        for fg, bg, req in CONTRAST_PAIRS:
            out.append((mode, fg, bg, round(contrast(c[fg][i], c[bg][i]), 2), req))
        for n, a in t["accents"].items():
            out.append((mode, f"acc-{n}", f"acc-{n}-soft", round(contrast(a["acc"][i], a["soft"][i]), 2), 4.5))
            out.append((mode, f"acc-{n}", "surface", round(contrast(a["acc"][i], c["surface"][i]), 2), 4.5))
    return out

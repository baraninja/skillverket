# SPDX-License-Identifier: Apache-2.0
"""Skillverkets ikonbibliotek för infografik.

Egenritade, enkla geometriska ikoner (cirklar, rektanglar och polygoner i ett rutnät på 24 × 24).
Eftersom ikonerna bara består av sådana grundformer kan de ritas likadant i SVG och som
redigerbara former i PowerPoint. Licens Apache-2.0 (Skillverket), ingen extern förlaga.

Varje ikon är en lista av delar:
    ("c", cx, cy, r, roll)            cirkel
    ("r", x, y, b, h, rx, roll)       rektangel (rx = hörnradie)
    ("p", [(x, y), ...], roll)        polygon
roll "f" ritas i ikonens färg, roll "b" i bakgrundsfärgen (utsparning).

Användning:
    from ikoner import draw_icon, IKONER
    draw_icon(scene, "hus", x, y, storlek, farg, bakgrund)
"""
from __future__ import annotations

import math


def _arc(cx, cy, r, a0, a1, n=10):
    """Punkter längs en cirkelbåge, vinklar i grader (0 = höger, 90 = nedåt i skärmkoordinater)."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def _person(cx=12.0, top=2.0, scale=1.0):
    s = scale
    head = ("c", cx, top + 4.2 * s, 3.6 * s, "f")
    body = [(cx - 7.5 * s, top + 21.5 * s)] + _arc(cx, top + 15.2 * s, 7.5 * s, 180, 360, 12) + [(cx + 7.5 * s, top + 21.5 * s)]
    return [head, ("p", body, "f")]


def _ellipse(cx, cy, rx, ry, n=28):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def _grow(pts, cx, cy, d):
    """Förstorar en polygon utåt från (cx, cy) med ungefär d enheter (för utsparade konturer)."""
    out = []
    for x, y in pts:
        L = math.hypot(x - cx, y - cy) or 1
        out.append((x + (x - cx) / L * d, y + (y - cy) / L * d))
    return out


def _gear(cx, cy, r_out, r_in, teeth=8):
    pts = []
    for i in range(teeth * 4):
        a = 360 * i / (teeth * 4) - 90
        r = r_out if (i % 4) in (1, 2) else r_in
        pts.append((cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))))
    return pts


def _star(cx, cy, r1, r2, n=5):
    return [(cx + (r1 if i % 2 == 0 else r2) * math.cos(math.radians(-90 + 180 * i / n)),
             cy + (r1 if i % 2 == 0 else r2) * math.sin(math.radians(-90 + 180 * i / n))) for i in range(2 * n)]


def _heart():
    left = _arc(8, 9, 5, 135, 315, 10)
    right = _arc(16, 9, 5, 225, 405, 10)
    return [(12, 21.5)] + left + right


IKONER: dict[str, list] = {
    "person": _person(),
    "personer": [*_person(6.6, 5.5, 0.72), *_person(17.4, 5.5, 0.72),
                 *[(k[0], k[1], k[2], k[3] + 1.3, "b") if k[0] == "c" else ("p", _grow(k[1], 12, 15, 1.3), "b") for k in _person(12, 2.6, 0.9)],
                 *_person(12, 2.6, 0.9)],
    "barn": [("c", 12, 7, 3.4, "f"),
             ("p", [(6.5, 21.5)] + _arc(12, 16.2, 5.5, 180, 360, 10) + [(17.5, 21.5)], "f")],
    "aldre": [*_person(10, 2, 1.0), ("r", 18.6, 9.5, 1.6, 12.5, 0.6, "f"), ("r", 16.5, 9.5, 3.6, 1.6, 0.6, "f")],
    "hus": [("p", [(12, 2.5), (22, 11), (19.5, 11), (19.5, 21.5), (4.5, 21.5), (4.5, 11), (2, 11)], "f"),
            ("r", 10, 14.5, 4, 7, 0.4, "b")],
    "flerbostadshus": [("r", 4, 3, 16, 18.5, 0.8, "f")] + [
        ("r", 6.5 + c * 4.2, 5.5 + rr * 3.6, 2.6, 2.2, 0.3, "b") for rr in range(3) for c in range(3)] + [
        ("r", 10, 16.8, 4, 4.7, 0.3, "b")],
    "skola": [("p", [(12, 2.5), (21, 8), (3, 8)], "f"), ("r", 4.5, 9, 15, 12.5, 0.3, "f"),
              ("r", 10.2, 14.5, 3.6, 7, 0.3, "b"), ("r", 6.2, 11, 2.6, 2.6, 0.3, "b"), ("r", 15.2, 11, 2.6, 2.6, 0.3, "b"),
              ("c", 12, 6.6, 1.3, "b")],
    "sjukhus": [("r", 3, 3, 18, 18.5, 2, "f"), ("r", 10.3, 6.5, 3.4, 11.5, 0.4, "b"), ("r", 6.25, 10.55, 11.5, 3.4, 0.4, "b")],
    "buss": [("r", 3.5, 2.5, 17, 16.5, 3, "f"), ("r", 5.5, 5, 13, 6, 1, "b"), ("c", 7.5, 15.2, 1.4, "b"),
             ("c", 16.5, 15.2, 1.4, "b"), ("r", 5, 18, 3, 3.5, 0.8, "f"), ("r", 16, 18, 3, 3.5, 0.8, "f")],
    "tag": [("r", 5, 2.5, 14, 15.5, 4, "f"), ("r", 7, 5, 10, 5, 1, "b"), ("c", 8.6, 14, 1.3, "b"), ("c", 15.4, 14, 1.3, "b"),
            ("p", [(7.5, 18), (9.5, 18), (6.5, 22), (4.5, 22)], "f"), ("p", [(14.5, 18), (16.5, 18), (19.5, 22), (17.5, 22)], "f")],
    "cykel": [("c", 6, 16, 4.6, "f"), ("c", 6, 16, 3.0, "b"), ("c", 18, 16, 4.6, "f"), ("c", 18, 16, 3.0, "b"),
              ("p", [(6, 16), (10.5, 8), (17, 8), (18, 16), (16.6, 16.4), (15.8, 10), (11.4, 10), (7.2, 16.8)], "f"),
              ("r", 9, 6, 4, 1.8, 0.6, "f")],
    "trad": [("c", 12, 9, 7, "f"), ("c", 7.5, 12, 4.5, "f"), ("c", 16.5, 12, 4.5, "f"), ("r", 10.8, 13, 2.4, 9, 0.5, "f")],
    "lov": [("p", _arc(4, 4, 16, 90, 0, 14) + _arc(20, 20, 16, 270, 180, 14), "f"),
            ("p", [(5.5, 19.5), (18.5, 6.5), (19.2, 7.2), (6.2, 20.2)], "b"), ("p", [(4, 19), (5, 20), (2.6, 22.4), (1.6, 21.4)], "f")],
    "mynt": [("c", 12, 12, 9.5, "f"), ("c", 12, 12, 7.3, "b"), ("c", 12, 12, 6.0, "f"),
             ("r", 8.5, 9.3, 7, 1.6, 0.5, "b"), ("r", 8.5, 13.1, 7, 1.6, 0.5, "b")],
    "myntstapel": [("r", 4, 16.5, 12, 4.5, 2.2, "f"), ("r", 4, 11.5, 12, 4.5, 2.2, "f"), ("r", 4, 6.5, 12, 4.5, 2.2, "f"),
                   ("c", 17, 8.5, 5.2, "f"), ("c", 17, 8.5, 3.4, "b")],
    "dokument": [("p", [(5, 2), (14.5, 2), (19.5, 7), (19.5, 22), (5, 22)], "f"), ("p", [(14, 2.5), (19, 7.5), (14, 7.5)], "b"),
                 ("r", 8, 11, 8.5, 1.6, 0.5, "b"), ("r", 8, 14.5, 8.5, 1.6, 0.5, "b"), ("r", 8, 18, 5.5, 1.6, 0.5, "b")],
    "klocka": [("c", 12, 12, 10, "f"), ("c", 12, 12, 8, "b"), ("r", 11.1, 6, 1.8, 7, 0.8, "f"), ("r", 11.1, 11.1, 5.5, 1.8, 0.8, "f")],
    "kalender": [("r", 3, 4.5, 18, 17, 2, "f"), ("r", 5, 9.5, 14, 10, 0.6, "b"), ("r", 7, 2, 2, 5, 0.8, "f"),
                 ("r", 15, 2, 2, 5, 0.8, "f")] + [("r", 6.5 + c * 3.9, 11 + rr * 3.6, 2.4, 2.2, 0.3, "f") for rr in range(2) for c in range(3)],
    "hjarta": [("p", _heart(), "f")],
    "bock": [("c", 12, 12, 10, "f"), ("p", [(6.5, 12.5), (8.5, 10.5), (10.8, 12.8), (15.8, 7.8), (17.8, 9.8), (10.8, 16.8)], "b")],
    "kryss": [("c", 12, 12, 10, "f"), ("p", [(7.8, 9.2), (9.2, 7.8), (12, 10.6), (14.8, 7.8), (16.2, 9.2), (13.4, 12), (16.2, 14.8),
                                             (14.8, 16.2), (12, 13.4), (9.2, 16.2), (7.8, 14.8), (10.6, 12)], "b")],
    "varning": [("p", [(12, 2.5), (22.5, 21), (1.5, 21)], "f"), ("r", 11, 9, 2, 6.5, 0.8, "b"), ("c", 12, 18, 1.2, "b")],
    "info": [("c", 12, 12, 10, "f"), ("r", 10.9, 10.5, 2.2, 7.5, 0.8, "b"), ("c", 12, 7.3, 1.4, "b")],
    "pratbubbla": [("r", 2.5, 3, 19, 13.5, 3, "f"), ("p", [(6, 15), (11, 15), (6, 21)], "f"),
                   ("c", 7.5, 9.8, 1.4, "b"), ("c", 12, 9.8, 1.4, "b"), ("c", 16.5, 9.8, 1.4, "b")],
    "glodlampa": [("c", 12, 9.5, 7, "f"), ("p", [(8.3, 13), (15.7, 13), (14.5, 17.5), (9.5, 17.5)], "f"),
                  ("r", 9.3, 18.3, 5.4, 1.6, 0.6, "f"), ("r", 10, 20.5, 4, 1.6, 0.6, "f"), ("c", 9.8, 7.8, 1.6, "b")],
    "diagram": [("r", 3, 20, 18, 1.8, 0.4, "f"), ("r", 4.5, 13, 3.5, 7, 0.4, "f"), ("r", 10.2, 8, 3.5, 12, 0.4, "f"),
                ("r", 16, 3.5, 3.5, 16.5, 0.4, "f")],
    "mal": [("c", 12, 12, 10, "f"), ("c", 12, 12, 7.4, "b"), ("c", 12, 12, 5.0, "f"), ("c", 12, 12, 2.6, "b")],
    "byggkran": [("r", 6, 4, 2.2, 17.5, 0.2, "f"), ("r", 3, 4, 18, 2.2, 0.2, "f"), ("p", [(6, 4), (7.1, 1.5), (8.2, 4)], "f"),
                 ("r", 17, 6, 0.9, 6, 0, "f"), ("r", 15.5, 12, 4, 3, 0.3, "f"), ("r", 3, 20.5, 8, 1.8, 0.3, "f")],
    "fabrik": [("p", [(2.5, 21.5), (2.5, 10), (8, 13.5), (8, 10), (13.5, 13.5), (13.5, 10), (16, 11.5), (16, 3), (20, 3), (21.5, 21.5)], "f"),
               ("r", 5, 16, 2.6, 2.6, 0.3, "b"), ("r", 10, 16, 2.6, 2.6, 0.3, "b"), ("r", 15, 16, 2.6, 2.6, 0.3, "b")],
    "droppe": [("p", [(12, 2)] + _arc(12, 14.5, 6.8, -25, 205, 16), "f")],
    "blixt": [("p", [(14, 2), (5, 13.5), (11, 13.5), (9.5, 22), (19, 9.5), (13, 9.5)], "f")],
    "dator": [("r", 3, 4, 18, 12.5, 1.2, "f"), ("r", 5, 6, 14, 8.5, 0.4, "b"), ("p", [(9.5, 16.5), (14.5, 16.5), (15.5, 20), (8.5, 20)], "f"),
              ("r", 7, 19.8, 10, 1.8, 0.6, "f")],
    "telefon": [("r", 7, 2, 10, 20, 2.2, "f"), ("r", 8.6, 4.5, 6.8, 13, 0.4, "b"), ("c", 12, 19.6, 1.1, "b")],
    "kugghjul": [("p", _gear(12, 12, 10, 7.6, 8), "f"), ("c", 12, 12, 3.4, "b")],
    "las": [("r", 4.5, 10.5, 15, 11, 1.6, "f"), ("p", _arc(12, 10.5, 5.5, 180, 360, 12) + _arc(12, 10.5, 3.5, 360, 180, 12), "f"),
            ("r", 7.9, 8.5, 2.1, 2.5, 0, "f"), ("r", 14, 8.5, 2.1, 2.5, 0, "f"), ("c", 12, 15.2, 1.7, "b"), ("r", 11.3, 15.5, 1.4, 3.3, 0.4, "b")],
    "plats": [("p", [(12, 22)] + _arc(12, 9.5, 7.5, 150, 390, 16), "f"), ("c", 12, 9.5, 3, "b")],
    "stjarna": [("p", _star(12, 12.8, 10, 4.3), "f")],
    "pil-upp": [("p", [(12, 2.5), (20.5, 11.5), (15, 11.5), (15, 21.5), (9, 21.5), (9, 11.5), (3.5, 11.5)], "f")],
    "pil-ned": [("p", [(12, 21.5), (20.5, 12.5), (15, 12.5), (15, 2.5), (9, 2.5), (9, 12.5), (3.5, 12.5)], "f")],
    "pil-hoger": [("p", [(21.5, 12), (12.5, 20.5), (12.5, 15), (2.5, 15), (2.5, 9), (12.5, 9), (12.5, 3.5)], "f")],
    "jordglob": [("c", 12, 12, 10, "f"), ("p", _ellipse(12, 12, 5.2, 10.2), "b"), ("p", _ellipse(12, 12, 3.6, 10.2), "f"),
                 ("r", 1.5, 11.25, 21, 1.5, 0, "b"), ("r", 11.25, 1.5, 1.5, 21, 0, "b"),
                 ("r", 3.4, 6.6, 17.2, 1.3, 0, "b"), ("r", 3.4, 16.1, 17.2, 1.3, 0, "b")],
    "kundvagn": [("p", [(2, 4), (5.5, 4), (7.5, 14), (18.5, 14), (21, 7), (7, 7), (6.6, 5.6), (19, 5.6), (19, 5.6)], "f"),
                 ("p", [(2, 4), (5.5, 4), (8, 15.5), (19, 15.5), (19, 17), (6.8, 17), (4.3, 5.6), (2, 5.6)], "f"),
                 ("c", 9, 20, 1.8, "f"), ("c", 17, 20, 1.8, "f")],
    "vag": [("p", [(9, 2), (15, 2), (21, 22), (3, 22)], "f"), ("r", 11.2, 4, 1.6, 3, 0.3, "b"), ("r", 11.1, 9.5, 1.8, 4, 0.3, "b"),
            ("r", 10.9, 16, 2.2, 4.5, 0.3, "b")],
    "skylt": [("r", 11, 8, 2, 14, 0.4, "f"), ("p", [(4, 3), (17, 3), (20.5, 6.5), (17, 10), (4, 10)], "f")],
}

ALIAS = {"folk": "personer", "befolkning": "personer", "bostad": "hus", "lagenhet": "flerbostadshus", "vard": "sjukhus",
         "vardcentral": "sjukhus", "kollektivtrafik": "buss", "miljo": "lov", "natur": "trad", "pengar": "mynt",
         "kronor": "mynt", "euro": "mynt", "ekonomi": "myntstapel", "beslut": "dokument", "tid": "klocka",
         "datum": "kalender", "halsa": "hjarta", "klar": "bock", "fel": "kryss", "risk": "varning", "fraga": "pratbubbla",
         "ide": "glodlampa", "statistik": "diagram", "byggande": "byggkran", "industri": "fabrik", "vatten": "droppe",
         "energi": "blixt", "digital": "dator", "mobil": "telefon", "process": "kugghjul", "sakerhet": "las",
         "ort": "plats", "kvalitet": "stjarna", "okning": "pil-upp", "minskning": "pil-ned", "varld": "jordglob",
         "handel": "kundvagn", "trafik": "vag", "aldreomsorg": "aldre", "forskola": "barn", "elev": "barn"}


def icon_names() -> list[str]:
    return sorted(IKONER)


def resolve(name: str) -> str | None:
    n = (name or "").strip().lower().replace("å", "a").replace("ä", "a").replace("ö", "o")
    if n in IKONER:
        return n
    return ALIAS.get(n)


def draw_icon(scene, name: str, x: float, y: float, size: float, color: str, bg: str) -> bool:
    """Ritar ikonen i rutan (x, y, size × size). Returnerar False om ikonen saknas."""
    key = resolve(name)
    if key is None:
        scene.warnings.append(f"Ikonen '{name}' finns inte. Tillgängliga: {', '.join(icon_names())}.")
        return False
    s = size / 24.0
    for part in IKONER[key]:
        kind, role = part[0], part[-1]
        fill = color if role == "f" else bg
        if kind == "c":
            _, cx, cy, r, _ = part
            scene.ellipse(x + cx * s, y + cy * s, r * s, fill=fill)
        elif kind == "r":
            _, rx0, ry0, w, h, rad, _ = part
            scene.rect(x + rx0 * s, y + ry0 * s, w * s, h * s, fill=fill, rx=rad * s)
        elif kind == "p":
            scene.polygon([(x + px * s, y + py * s) for px, py in part[1]], fill=fill)
    return True


def preview_svg(path: str, cols: int = 8) -> None:
    """Skriver en översikt över alla ikoner (för granskning)."""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from skillverket_ritning import Scene
    names = icon_names()
    rows = math.ceil(len(names) / cols)
    sc = Scene(cols * 90 + 20, rows * 96 + 20, title="Ikonbibliotek", desc="Alla ikoner i Skillverkets infografikbibliotek")
    for i, n in enumerate(names):
        cx, cy = 10 + (i % cols) * 90, 10 + (i // cols) * 96
        draw_icon(sc, n, cx + 25, cy + 8, 40, "#1F4E79", "#FFFFFF")
        sc.text(cx, cy + 56, 90, n, size=9, color="#333333", align="center", check=False)
    Path(path).write_text(sc.to_svg(), encoding="utf-8")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        preview_svg(sys.argv[1])
        print(f"Skrev ikonöversikt till {sys.argv[1]}")
    else:
        print("Ikoner:", ", ".join(icon_names()))

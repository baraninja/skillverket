# SPDX-License-Identifier: Apache-2.0
"""Skillverkets ritmotor: en enkel scengraf som renderas till SVG, PPTX och draw.io.

Skripten (till exempel infografik och visuella diagram) räknar ut layouten en gång och
ritar sedan samma scen i flera format:

* SVG med title/desc, grupper med aria-label och pilspetsar som markörer.
* PPTX med redigerbara former (python-pptx): rektanglar, ellipser, frihandsformer,
  textrutor, figurer med text och kopplingslinjer som sitter fast i figurerna.
* draw.io (mxfile) där figurer och kopplingar går att redigera i diagrams.net.

Enhet: punkter (pt). 1 pt = 12 700 EMU i PowerPoint. Endast standardbiblioteket krävs
för SVG och draw.io; python-pptx krävs bara för PPTX.

Källa: shared/scripts/skillverket_ritning.py i Skillverket. Licens Apache-2.0.
"""
from __future__ import annotations

import math
import re
from contextlib import contextmanager
from xml.sax.saxutils import escape

from skillverket_design import mix, text_width_pt, wrap

PT_EMU = 12700


_NUM_SPACE = re.compile(r"(?<=\d) (?=\d{3}(?!\d))")


def keep_numbers(s: str) -> str:
    """Byter mellanslag i tusentalsgrupper (10 605 529) mot hårda mellanslag så att talen inte radbryts."""
    return _NUM_SPACE.sub("\u00a0", str(s))


def _esc(s) -> str:
    return escape(str(s), {'"': "&quot;"})


def _f(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ---------------------------------------------------------------- geometri

def box_overlap(a, b, pad: float = 0.0) -> bool:
    """a och b är (x, y, b, h). Sant om rutorna överlappar (med marginal pad)."""
    return (a[0] < b[0] + b[2] - pad and b[0] < a[0] + a[2] - pad
            and a[1] < b[1] + b[3] - pad and b[1] < a[1] + a[3] - pad)


def segment_hits_box(p, q, box, pad: float = 0.0) -> bool:
    """Sant om en axelparallell eller sned sträcka p–q skär rutan (krympt med pad)."""
    x, y, w, h = box[0] + pad, box[1] + pad, box[2] - 2 * pad, box[3] - 2 * pad
    if w <= 0 or h <= 0:
        return False
    # Liang–Barsky
    x0, y0 = p
    dx, dy = q[0] - p[0], q[1] - p[1]
    t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, x0 - x), (dx, x + w - x0), (-dy, y0 - y), (dy, y + h - y0)):
        if pp == 0:
            if qq < 0:
                return False
        else:
            t = qq / pp
            if pp < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def bezier(p0, p1, p2, n: int = 24) -> list[tuple[float, float]]:
    """Punkter längs en kvadratisk Bézierkurva (för kurvade pilar)."""
    out = []
    for i in range(n + 1):
        t = i / n
        a, b, c = (1 - t) ** 2, 2 * (1 - t) * t, t * t
        out.append((a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1]))
    return out


# ---------------------------------------------------------------- scen

NODE_SHAPES = {"rect", "rounded", "pill", "diamond", "ellipse", "parallelogram", "document",
               "cylinder", "subprocess", "hexagon", "card"}


class Scene:
    """Scengraf i punkter. Lägg till element och rendera med to_svg, to_pptx eller to_drawio."""

    def __init__(self, width: float, height: float, bg: str = "#FFFFFF", title: str = "", desc: str = "",
                 font: str = "Calibri", font_web: str = "system-ui, 'Segoe UI', Arial, sans-serif", lang: str = "sv"):
        self.width, self.height = width, height
        self.bg, self.title, self.desc = bg, title, desc
        self.font, self.font_web, self.lang = font, font_web, lang
        self.items: list[dict] = []
        self.notes = ""             # talaranteckningar i PPTX (t.ex. datatabell)
        self._group: str | None = None
        self._groups: dict[str, str] = {}
        self.warnings: list[str] = []

    # ------------------------------------------------------------ grupper
    @contextmanager
    def group(self, name: str, alt: str = ""):
        prev = self._group
        self._group = name
        self._groups[name] = alt
        try:
            yield
        finally:
            self._group = prev

    def _add(self, kind: str, **kw) -> dict:
        kw["kind"] = kind
        kw["group"] = self._group
        self.items.append(kw)
        return kw

    # ------------------------------------------------------------ primitiver
    def rect(self, x, y, w, h, fill=None, stroke=None, sw=1.0, rx=0.0, dash=None, opacity=None, name=None):
        return self._add("rect", x=x, y=y, w=w, h=h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash,
                         opacity=opacity, name=name)

    def ellipse(self, cx, cy, rx, ry=None, fill=None, stroke=None, sw=1.0, name=None):
        return self._add("ellipse", cx=cx, cy=cy, rx=rx, ry=ry if ry is not None else rx, fill=fill,
                         stroke=stroke, sw=sw, name=name)

    def polygon(self, points, fill=None, stroke=None, sw=1.0, name=None):
        return self._add("polygon", points=[tuple(p) for p in points], fill=fill, stroke=stroke, sw=sw, name=name)

    def line(self, points, stroke="#333333", sw=1.0, dash=None, arrow_end=False, arrow_start=False, name=None):
        return self._add("line", points=[tuple(p) for p in points], stroke=stroke, sw=sw, dash=dash,
                         arrow_end=arrow_end, arrow_start=arrow_start, name=name)

    def text(self, x, y, w, text, size=12.0, color="#1A1A1A", bold=False, italic=False, align="left",
             font=None, lh=1.2, nowrap=False, max_h=None, caps=False, tracking=0.0, valign="top", h=None,
             check=True, name=None) -> dict:
        """Textruta med övre vänstra hörnet i (x, y) och bredden w. Radbryts med skillverket_design.wrap.

        Returnerar elementet; elementets 'h' är den uppmätta höjden. max_h ger en varning om texten
        inte ryms. valign/h placerar texten vertikalt i en ruta med höjden h.
        """
        font = font or self.font
        s = keep_numbers(str(text).upper() if caps else str(text))
        lines = [s] if nowrap else wrap(s, w * 0.97, size, font, bold)
        th = len(lines) * size * lh
        if h is not None and valign != "top":
            y = y + (h - th) / 2 if valign == "middle" else y + h - th
        it = self._add("text", x=x, y=y, w=w, text=s, lines=lines, size=size, color=color, bold=bold, italic=italic,
                       align=align, font=font, lh=lh, h=th, tracking=tracking, check=check, name=name)
        if max_h is not None and th > max_h + 0.5:
            self.warnings.append(f"Texten '{s[:40]}…' ryms inte: {th:.0f} pt behövs, {max_h:.0f} pt finns.")
        if nowrap and text_width_pt(s, size, font, bold) > w * 1.02:
            self.warnings.append(f"Texten '{s[:40]}' är bredare än sin ruta ({w:.0f} pt).")
        return it

    def node(self, id, x, y, w, h, text="", shape="rounded", fill="#FFFFFF", stroke="#333333", sw=1.0,
             color="#1A1A1A", size=11.0, bold=False, parent=None, dash=None, sub="", sub_color=None):
        """En diagramfigur med text. shape: se NODE_SHAPES. parent = id för en behållare (draw.io)."""
        if shape not in NODE_SHAPES:
            raise ValueError(f"okänd figurform '{shape}'")
        text, sub = keep_numbers(text), keep_numbers(sub)
        inner = self.node_text_width(shape, w)
        lines = wrap(text, inner, size, self.font, bold) if text else []
        sub_lines = wrap(sub, inner, size * 0.82, self.font, False) if sub else []
        need = len(lines) * size * 1.18 + len(sub_lines) * size * 0.82 * 1.18 + (size * 0.3 if sub_lines else 0)
        avail = h * (0.62 if shape in ("diamond", "hexagon") else 0.86 if shape == "ellipse" else 1.0) - 8
        if need > avail + 0.5:
            self.warnings.append(f"Texten i figuren '{id}' ryms inte ({need:.0f} pt behövs, {avail:.0f} pt finns).")
        return self._add("node", id=id, x=x, y=y, w=w, h=h, text=text, lines=lines, sub=sub, sub_lines=sub_lines,
                         shape=shape, fill=fill, stroke=stroke, sw=sw, color=color, size=size, bold=bold,
                         parent=parent, dash=dash, sub_color=sub_color or color)

    @staticmethod
    def node_text_width(shape: str, w: float) -> float:
        # Marginal för att webbläsarens och PowerPoints typsnitt kan vara bredare än uppskattningen.
        return (w * {"diamond": 0.58, "hexagon": 0.72, "ellipse": 0.74, "parallelogram": 0.78,
                     "subprocess": 0.8}.get(shape, 1.0) - 12) * 0.92

    @staticmethod
    def node_height_for(text: str, w: float, size: float, shape: str = "rounded", font: str = "Calibri",
                        bold: bool = False, min_h: float = 40.0, sub: str = "") -> float:
        inner = Scene.node_text_width(shape, w)
        n = len(wrap(text, inner, size, font, bold)) if text else 0
        need = n * size * 1.18 + (len(wrap(sub, inner, size * 0.82, font)) * size * 0.82 * 1.18 + size * 0.3 if sub else 0)
        factor = 0.62 if shape in ("diamond", "hexagon") else 0.86 if shape == "ellipse" else 1.0
        return max(min_h, (need + 14) / factor)

    def edge(self, src, dst, points, label="", stroke="#333333", sw=1.25, dash=None, arrow_end=True,
             arrow_start=False, label_color=None, label_size=9.5, label_at=None, src_side=None, dst_side=None,
             label_bg="#FFFFFF"):
        """Koppling mellan två figurer längs en färdig rutt (lista av punkter)."""
        it = self._add("edge", src=src, dst=dst, points=[tuple(p) for p in points], label=label, stroke=stroke,
                       sw=sw, dash=dash, arrow_end=arrow_end, arrow_start=arrow_start,
                       label_color=label_color or stroke, label_size=label_size, src_side=src_side,
                       dst_side=dst_side, label_bg=label_bg)
        if label:
            pts = it["points"]
            if label_at is None:
                label_at = _polyline_mid(pts)
            lw = text_width_pt(label, label_size, self.font) + 6
            it["label_box"] = (label_at[0] - lw / 2, label_at[1] - label_size * 0.75, lw, label_size * 1.5)
        return it

    # ------------------------------------------------------------ kontroller
    def check(self) -> list[str]:
        """Kontrollerar överlapp mellan texter, figurer och kopplingsetiketter samt att allt ryms på ytan."""
        issues = list(dict.fromkeys(self.warnings))
        boxes = []
        for it in self.items:
            if it["kind"] == "text" and it.get("check", True) and it["text"].strip():
                tw = max(text_width_pt(ln, it["size"], it["font"], it["bold"]) for ln in it["lines"]) if it["lines"] else 0
                x = it["x"] + {"left": 0, "center": (it["w"] - tw) / 2, "right": it["w"] - tw}[it["align"]]
                boxes.append(("text", it["text"][:30], (x, it["y"], tw, it["h"])))
            elif it["kind"] == "node":
                boxes.append(("figur", it["id"], (it["x"], it["y"], it["w"], it["h"])))
            elif it["kind"] == "edge" and it.get("label_box"):
                boxes.append(("etikett", it["label"][:30], it["label_box"]))
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if box_overlap(a[2], b[2], pad=1.0):
                    issues.append(f"Överlapp: {a[0]} '{a[1]}' och {b[0]} '{b[1]}'.")
        nodes = [it for it in self.items if it["kind"] == "node"]
        for e in (it for it in self.items if it["kind"] == "edge"):
            pts = e["points"]
            for n in nodes:
                if n["id"] in (e["src"], e["dst"]):
                    continue
                if any(segment_hits_box(pts[k], pts[k + 1], (n["x"], n["y"], n["w"], n["h"]), pad=2)
                       for k in range(len(pts) - 1)):
                    issues.append(f"Kopplingen {e['src']}→{e['dst']} korsar figuren '{n['id']}'.")
        for kind, label, (x, y, w, h) in boxes:
            if x < -0.5 or y < -0.5 or x + w > self.width + 0.5 or y + h > self.height + 0.5:
                issues.append(f"Utanför ytan: {kind} '{label}'.")
        return issues

    # ------------------------------------------------------------ SVG
    def to_svg(self) -> str:
        W, H = self.width, self.height
        markers = {}
        body = []
        cur_group = None

        def marker(color):
            mid = "pil-" + color.lstrip("#")
            markers[mid] = color
            return mid

        for it in self.items:
            g = it.get("group")
            if g != cur_group:
                if cur_group is not None:
                    body.append("</g>")
                if g is not None:
                    alt = self._groups.get(g, "")
                    aria = f' role="group" aria-label="{_esc(alt)}"' if alt else ""
                    body.append(f'<g id="{_esc(g)}"{aria}>')
                cur_group = g
            body.append(self._svg_item(it, marker))
        if cur_group is not None:
            body.append("</g>")
        defs = "".join(
            f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" '
            f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
            for mid, c in markers.items())
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{_f(W * 4 / 3)}" height="{_f(H * 4 / 3)}" '
                f'viewBox="0 0 {_f(W)} {_f(H)}" role="img" aria-labelledby="svg-titel svg-beskr" xml:lang="{self.lang}" '
                f'font-family="{_esc(self.font_web)}">'
                f'<title id="svg-titel">{_esc(self.title)}</title><desc id="svg-beskr">{_esc(self.desc)}</desc>'
                f'<defs>{defs}</defs><rect x="0" y="0" width="{_f(W)}" height="{_f(H)}" fill="{self.bg}"/>')
        return '<?xml version="1.0" encoding="UTF-8"?>\n' + head + "\n".join(body) + "</svg>\n"

    def _svg_paint(self, fill, stroke, sw, dash=None, opacity=None):
        s = f' fill="{fill or "none"}"'
        if stroke:
            s += f' stroke="{stroke}" stroke-width="{_f(sw)}"'
            if dash:
                s += f' stroke-dasharray="{dash}"'
        if opacity is not None:
            s += f' fill-opacity="{_f(opacity)}"'
        return s

    def _svg_text_lines(self, lines, x, y, w, size, color, bold, italic, align, lh, tracking=0.0, font=None):
        if not lines:
            return ""
        anchor = {"left": "start", "center": "middle", "right": "end"}[align]
        tx = x + {"left": 0, "center": w / 2, "right": w}[align]
        first = y + size * 0.80 + size * (lh - 1) / 2
        attrs = f'font-size="{_f(size)}" fill="{color}" text-anchor="{anchor}"'
        if bold:
            attrs += ' font-weight="700"'
        if italic:
            attrs += ' font-style="italic"'
        if tracking:
            attrs += f' letter-spacing="{_f(tracking)}"'
        out = [f'<text x="{_f(tx)}" y="{_f(first)}" {attrs}>']
        for i, ln in enumerate(lines):
            dy = 0 if i == 0 else size * lh
            out.append(f'<tspan x="{_f(tx)}" dy="{_f(dy)}">{_esc(ln)}</tspan>')
        out.append("</text>")
        return "".join(out)

    def _svg_item(self, it, marker) -> str:
        k = it["kind"]
        if k == "rect":
            return (f'<rect x="{_f(it["x"])}" y="{_f(it["y"])}" width="{_f(it["w"])}" height="{_f(it["h"])}" '
                    f'rx="{_f(it["rx"])}"{self._svg_paint(it["fill"], it["stroke"], it["sw"], it["dash"], it["opacity"])}/>')
        if k == "ellipse":
            return (f'<ellipse cx="{_f(it["cx"])}" cy="{_f(it["cy"])}" rx="{_f(it["rx"])}" ry="{_f(it["ry"])}"'
                    f'{self._svg_paint(it["fill"], it["stroke"], it["sw"])}/>')
        if k == "polygon":
            pts = " ".join(f"{_f(x)},{_f(y)}" for x, y in it["points"])
            return f'<polygon points="{pts}"{self._svg_paint(it["fill"], it["stroke"], it["sw"])} stroke-linejoin="round"/>'
        if k == "line":
            pts = " ".join(f"{_f(x)},{_f(y)}" for x, y in it["points"])
            m = ""
            if it["arrow_end"]:
                m += f' marker-end="url(#{marker(it["stroke"])})"'
            if it["arrow_start"]:
                m += f' marker-start="url(#{marker(it["stroke"])})"'
            return (f'<polyline points="{pts}" fill="none" stroke="{it["stroke"]}" stroke-width="{_f(it["sw"])}" '
                    f'stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{it["dash"]}"' if it["dash"] else "")
                    + f"{m}/>")
        if k == "text":
            return self._svg_text_lines(it["lines"], it["x"], it["y"], it["w"], it["size"], it["color"], it["bold"],
                                        it["italic"], it["align"], it["lh"], it.get("tracking", 0))
        if k == "node":
            return self._svg_node(it)
        if k == "edge":
            pts = " ".join(f"{_f(x)},{_f(y)}" for x, y in it["points"])
            m = ""
            if it["arrow_end"]:
                m += f' marker-end="url(#{marker(it["stroke"])})"'
            if it["arrow_start"]:
                m += f' marker-start="url(#{marker(it["stroke"])})"'
            s = (f'<polyline points="{pts}" fill="none" stroke="{it["stroke"]}" stroke-width="{_f(it["sw"])}" '
                 f'stroke-linejoin="round"' + (f' stroke-dasharray="{it["dash"]}"' if it["dash"] else "") + f"{m}/>")
            if it.get("label_box"):
                x, y, w, h = it["label_box"]
                s += f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" rx="2" fill="{it["label_bg"]}"/>'
                s += self._svg_text_lines([it["label"]], x, y + h * 0.5 - it["label_size"] * 0.6, w,
                                          it["label_size"], it["label_color"], False, False, "center", 1.2)
            return s
        return ""

    def _svg_node(self, n) -> str:
        x, y, w, h = n["x"], n["y"], n["w"], n["h"]
        paint = self._svg_paint(n["fill"], n["stroke"], n["sw"], n.get("dash"))
        sh = n["shape"]
        if sh in ("rect", "card"):
            s = f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}"{paint}/>'
        elif sh == "rounded":
            s = f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" rx="{_f(min(8, h / 4))}"{paint}/>'
        elif sh == "pill":
            s = f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" rx="{_f(h / 2)}"{paint}/>'
        elif sh == "ellipse":
            s = f'<ellipse cx="{_f(x + w / 2)}" cy="{_f(y + h / 2)}" rx="{_f(w / 2)}" ry="{_f(h / 2)}"{paint}/>'
        elif sh == "diamond":
            s = f'<polygon points="{_f(x + w / 2)},{_f(y)} {_f(x + w)},{_f(y + h / 2)} {_f(x + w / 2)},{_f(y + h)} {_f(x)},{_f(y + h / 2)}"{paint}/>'
        elif sh == "hexagon":
            d = min(w * 0.2, h * 0.5)
            s = (f'<polygon points="{_f(x + d)},{_f(y)} {_f(x + w - d)},{_f(y)} {_f(x + w)},{_f(y + h / 2)} '
                 f'{_f(x + w - d)},{_f(y + h)} {_f(x + d)},{_f(y + h)} {_f(x)},{_f(y + h / 2)}"{paint}/>')
        elif sh == "parallelogram":
            d = w * 0.12
            s = f'<polygon points="{_f(x + d)},{_f(y)} {_f(x + w)},{_f(y)} {_f(x + w - d)},{_f(y + h)} {_f(x)},{_f(y + h)}"{paint}/>'
        elif sh == "document":
            wv = h * 0.12
            s = (f'<path d="M{_f(x)},{_f(y)} H{_f(x + w)} V{_f(y + h - wv)} Q{_f(x + w * 0.75)},{_f(y + h - 3 * wv)} '
                 f'{_f(x + w / 2)},{_f(y + h - wv)} T{_f(x)},{_f(y + h - wv)} Z"{paint}/>')
        elif sh == "cylinder":
            e = min(10, h * 0.15)
            s = (f'<path d="M{_f(x)},{_f(y + e)} A{_f(w / 2)},{_f(e)} 0 0 1 {_f(x + w)},{_f(y + e)} V{_f(y + h - e)} '
                 f'A{_f(w / 2)},{_f(e)} 0 0 1 {_f(x)},{_f(y + h - e)} Z"{paint}/>'
                 f'<path d="M{_f(x)},{_f(y + e)} A{_f(w / 2)},{_f(e)} 0 0 0 {_f(x + w)},{_f(y + e)}" fill="none" '
                 f'stroke="{n["stroke"]}" stroke-width="{_f(n["sw"])}"/>')
        elif sh == "subprocess":
            d = w * 0.08
            s = (f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}"{paint}/>'
                 f'<line x1="{_f(x + d)}" y1="{_f(y)}" x2="{_f(x + d)}" y2="{_f(y + h)}" stroke="{n["stroke"]}" stroke-width="{_f(n["sw"])}"/>'
                 f'<line x1="{_f(x + w - d)}" y1="{_f(y)}" x2="{_f(x + w - d)}" y2="{_f(y + h)}" stroke="{n["stroke"]}" stroke-width="{_f(n["sw"])}"/>')
        else:
            s = ""
        size = n["size"]
        th = len(n["lines"]) * size * 1.18 + (len(n["sub_lines"]) * size * 0.82 * 1.18 + size * 0.3 if n["sub_lines"] else 0)
        cy = y + h / 2 - (h * 0.06 if sh == "document" else 0) + (min(10, h * 0.15) / 2 if sh == "cylinder" else 0)
        ty = cy - th / 2
        inner = Scene.node_text_width(sh, w)
        tx = x + (w - inner) / 2
        s += self._svg_text_lines(n["lines"], tx, ty, inner, size, n["color"], n["bold"], False, "center", 1.18)
        if n["sub_lines"]:
            s += self._svg_text_lines(n["sub_lines"], tx, ty + len(n["lines"]) * size * 1.18 + size * 0.3, inner,
                                      size * 0.82, n["sub_color"], False, False, "center", 1.18)
        return s

    # ------------------------------------------------------------ PPTX
    def to_pptx(self, path, fit: str = "exakt", slide_w_in: float = 13.333, slide_h_in: float = 7.5,
                prs=None, notes: str | None = None):
        """Ritar scenen på en bild i en ny (eller given) presentation och sparar till path.

        fit = "exakt": bildstorleken blir scenens storlek. fit = "16:9": scenen skalas in på en 16:9-bild.
        Returnerar skalfaktorn.
        """
        from pptx import Presentation
        from pptx.util import Emu
        if prs is None:
            prs = Presentation()
            if fit == "exakt":
                prs.slide_width, prs.slide_height = Emu(int(self.width * PT_EMU)), Emu(int(self.height * PT_EMU))
            else:
                prs.slide_width, prs.slide_height = Emu(int(slide_w_in * 914400)), Emu(int(slide_h_in * 914400))
        sw_pt, sh_pt = prs.slide_width / PT_EMU, prs.slide_height / PT_EMU
        k = min(sw_pt / self.width, sh_pt / self.height)
        ox, oy = (sw_pt - self.width * k) / 2, (sh_pt - self.height * k) / 2
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        bgfill = slide.background.fill
        bgfill.solid()
        bgfill.fore_color.rgb = _rgb(self.bg)
        r = _PptxRenderer(slide, k, ox, oy, self)
        r.render(self.items, self._groups)
        text = notes if notes is not None else self.notes
        if text or self.desc:
            slide.notes_slide.notes_text_frame.text = (self.desc + "\n\n" + (text or "")).strip()
        prs.save(path)
        return k

    # ------------------------------------------------------------ draw.io
    def to_drawio(self, page_name: str = "Diagram") -> str:
        """mxfile för diagrams.net. Figurer och kopplingar blir redigerbara objekt; kopplingar sitter fast."""
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
        ids = {}
        n_id = [2]

        def nid():
            n_id[0] += 1
            return f"c{n_id[0]}"

        containers = {}
        for it in self.items:
            if it["kind"] == "rect" and it.get("name", "") and str(it["name"]).startswith("container:"):
                containers[it["name"].split(":", 1)[1]] = it
        for it in self.items:
            k = it["kind"]
            if k == "rect":
                cid = nid()
                st = _dio_paint(it["fill"], it["stroke"], it["sw"], it["dash"]) + (
                    f"rounded=1;arcSize={int(min(50, it['rx'] / max(1, min(it['w'], it['h'])) * 100))};" if it["rx"] else "")
                if it.get("name", "") and str(it["name"]).startswith("container:"):
                    ids[it["name"]] = cid
                    st = "container=1;collapsible=0;" + st
                cells.append(f'<mxCell id="{cid}" value="" style="{st}" vertex="1" parent="1">'
                             f'<mxGeometry x="{_f(it["x"])}" y="{_f(it["y"])}" width="{_f(it["w"])}" height="{_f(it["h"])}" as="geometry"/></mxCell>')
            elif k == "ellipse":
                cid = nid()
                st = "ellipse;" + _dio_paint(it["fill"], it["stroke"], it["sw"])
                cells.append(f'<mxCell id="{cid}" value="" style="{st}" vertex="1" parent="1">'
                             f'<mxGeometry x="{_f(it["cx"] - it["rx"])}" y="{_f(it["cy"] - it["ry"])}" width="{_f(2 * it["rx"])}" '
                             f'height="{_f(2 * it["ry"])}" as="geometry"/></mxCell>')
            elif k == "text":
                cid = nid()
                al = {"left": "left", "center": "center", "right": "right"}[it["align"]]
                st = (f"text;html=1;whiteSpace=wrap;align={al};verticalAlign=top;spacing=0;fontSize={_f(it['size'])};"
                      f"fontColor={it['color']};fontFamily={self.font};" + ("fontStyle=1;" if it["bold"] else "")
                      + "strokeColor=none;fillColor=none;")
                cells.append(f'<mxCell id="{cid}" value="{_esc(it["text"])}" style="{st}" vertex="1" parent="1">'
                             f'<mxGeometry x="{_f(it["x"])}" y="{_f(it["y"])}" width="{_f(it["w"])}" height="{_f(max(it["h"], it["size"] * 1.3))}" as="geometry"/></mxCell>')
            elif k == "polygon":
                pts = it["points"]
                xs, ys = [p[0] for p in pts], [p[1] for p in pts]
                cid = nid()
                st = _dio_paint(it["fill"], it["stroke"], it["sw"])
                if len(pts) == 4 and abs(pts[0][1] - pts[2][1]) > 0 and abs(pts[1][0] - pts[3][0]) > 0 and \
                        abs((pts[0][0] + pts[2][0]) / 2 - (pts[1][0] + pts[3][0]) / 2) < 0.5:
                    st = "rhombus;" + st
                cells.append(f'<mxCell id="{cid}" value="" style="{st}" vertex="1" parent="1">'
                             f'<mxGeometry x="{_f(min(xs))}" y="{_f(min(ys))}" width="{_f(max(xs) - min(xs))}" '
                             f'height="{_f(max(ys) - min(ys))}" as="geometry"/></mxCell>')
            elif k == "line":
                cid = nid()
                pts = it["points"]
                st = (f"endArrow={'block' if it['arrow_end'] else 'none'};startArrow={'block' if it['arrow_start'] else 'none'};"
                      f"html=1;rounded=0;strokeColor={it['stroke']};strokeWidth={_f(it['sw'])};endFill=1;"
                      + ("dashed=1;" if it["dash"] else ""))
                mids = "".join(f'<mxPoint x="{_f(x)}" y="{_f(y)}"/>' for x, y in pts[1:-1])
                cells.append(f'<mxCell id="{cid}" style="{st}" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                             f'<mxPoint x="{_f(pts[0][0])}" y="{_f(pts[0][1])}" as="sourcePoint"/>'
                             f'<mxPoint x="{_f(pts[-1][0])}" y="{_f(pts[-1][1])}" as="targetPoint"/>'
                             + (f'<Array as="points">{mids}</Array>' if mids else "") + "</mxGeometry></mxCell>")
            elif k == "node":
                cid = nid()
                ids[it["id"]] = cid
                parent, px, py = "1", 0, 0
                if it.get("parent") and f"container:{it['parent']}" in ids:
                    parent = ids[f"container:{it['parent']}"]
                    c = containers[it["parent"]]
                    px, py = c["x"], c["y"]
                shape_st = {"rect": "rounded=0;", "card": "rounded=0;", "rounded": "rounded=1;arcSize=12;",
                            "pill": "rounded=1;arcSize=50;", "diamond": "rhombus;", "ellipse": "ellipse;",
                            "parallelogram": "shape=parallelogram;perimeter=parallelogramPerimeter;size=0.12;",
                            "document": "shape=document;boundedLbl=1;size=0.18;",
                            "cylinder": "shape=cylinder3;boundedLbl=1;size=8;",
                            "subprocess": "shape=process;size=0.08;", "hexagon": "shape=hexagon;size=0.2;perimeter=hexagonPerimeter2;"}[it["shape"]]
                st = (shape_st + "whiteSpace=wrap;html=1;" + _dio_paint(it["fill"], it["stroke"], it["sw"], it.get("dash"))
                      + f"fontColor={it['color']};fontSize={_f(it['size'])};fontFamily={self.font};"
                      + ("fontStyle=1;" if it["bold"] else ""))
                val = _esc(it["text"]) + (("&lt;br&gt;&lt;font style=&quot;font-size:" + _f(it["size"] * 0.82)
                                           + "px&quot;&gt;" + _esc(_esc(it["sub"])) + "&lt;/font&gt;") if it["sub"] else "")
                cells.append(f'<mxCell id="{cid}" value="{val}" style="{st}" vertex="1" parent="{parent}">'
                             f'<mxGeometry x="{_f(it["x"] - px)}" y="{_f(it["y"] - py)}" width="{_f(it["w"])}" height="{_f(it["h"])}" as="geometry"/></mxCell>')
            elif k == "edge":
                cid = nid()
                pts = it["points"]
                st = (f"edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor={it['stroke']};strokeWidth={_f(it['sw'])};"
                      f"endArrow={'block' if it['arrow_end'] else 'none'};endFill=1;startArrow={'block' if it['arrow_start'] else 'none'};"
                      f"fontSize={_f(it['label_size'])};fontColor={it['label_color']};labelBackgroundColor={it['label_bg']};"
                      + ("dashed=1;" if it["dash"] else ""))
                if len(pts) > 2 and any(abs(a[0] - b[0]) > 0.5 and abs(a[1] - b[1]) > 0.5 for a, b in zip(pts, pts[1:])):
                    st = st.replace("edgeStyle=orthogonalEdgeStyle;", "curved=1;")
                for side, key in ((it.get("src_side"), "exit"), (it.get("dst_side"), "entry")):
                    if side:
                        sx, sy = {"top": (0.5, 0), "bottom": (0.5, 1), "left": (0, 0.5), "right": (1, 0.5)}[side]
                        st += f"{key}X={sx};{key}Y={sy};{key}Dx=0;{key}Dy=0;"
                src, dst = ids.get(it["src"]), ids.get(it["dst"])
                mids = "".join(f'<mxPoint x="{_f(x)}" y="{_f(y)}"/>' for x, y in pts[1:-1])
                attrs = (f' source="{src}"' if src else "") + (f' target="{dst}"' if dst else "")
                geo = (f'<mxGeometry relative="1" as="geometry">'
                       + ("" if src else f'<mxPoint x="{_f(pts[0][0])}" y="{_f(pts[0][1])}" as="sourcePoint"/>')
                       + ("" if dst else f'<mxPoint x="{_f(pts[-1][0])}" y="{_f(pts[-1][1])}" as="targetPoint"/>')
                       + (f'<Array as="points">{mids}</Array>' if mids else "") + "</mxGeometry>")
                cells.append(f'<mxCell id="{cid}" value="{_esc(it["label"])}" style="{st}" edge="1" parent="1"{attrs}>{geo}</mxCell>')
        return ('<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<mxfile host="Skillverket" type="device"><diagram id="d1" name="{_esc(page_name)}">'
                f'<mxGraphModel dx="0" dy="0" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" '
                f'fold="1" page="1" pageScale="1" pageWidth="{int(self.width)}" pageHeight="{int(self.height)}" '
                f'background="{self.bg}" math="0" shadow="0"><root>' + "".join(cells)
                + "</root></mxGraphModel></diagram></mxfile>\n")


def _dio_paint(fill, stroke, sw, dash=None) -> str:
    s = f"fillColor={fill or 'none'};strokeColor={stroke or 'none'};"
    if stroke:
        s += f"strokeWidth={_f(sw)};"
    if dash:
        s += "dashed=1;"
    return s


def _polyline_mid(pts):
    segs = [(pts[i], pts[i + 1], math.dist(pts[i], pts[i + 1])) for i in range(len(pts) - 1)]
    total = sum(s[2] for s in segs) or 1
    half = total / 2
    for a, b, d in segs:
        if half <= d and d > 0:
            t = half / d
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        half -= d
    return pts[-1]


def _rgb(h):
    from pptx.dml.color import RGBColor
    return RGBColor.from_string(h.lstrip("#").upper()[:6])


class _PptxRenderer:
    """Ritar scenens element som redigerbara PowerPoint-former."""

    PRESETS = {"rect": "RECTANGLE", "card": "RECTANGLE", "rounded": "ROUNDED_RECTANGLE", "pill": "FLOWCHART_TERMINATOR",
               "diamond": "DIAMOND", "ellipse": "OVAL", "parallelogram": "FLOWCHART_DATA", "document": "FLOWCHART_DOCUMENT",
               "cylinder": "CAN", "subprocess": "FLOWCHART_PREDEFINED_PROCESS", "hexagon": "HEXAGON"}
    # Kopplingspunkternas index per sida (PowerPoints förinställda former)
    CXN = {"default": {"top": 0, "left": 1, "bottom": 2, "right": 3},
           "OVAL": {"top": 0, "left": 2, "bottom": 4, "right": 6}}

    def __init__(self, slide, k, ox, oy, scene):
        self.slide, self.k, self.ox, self.oy, self.scene = slide, k, ox, oy, scene
        self.node_shapes = {}

    def E(self, v):  # punkter → EMU, skalat
        from pptx.util import Emu
        return Emu(int(round(v * self.k * PT_EMU)))

    def X(self, v):
        from pptx.util import Emu
        return Emu(int(round((self.ox + v * self.k) * PT_EMU)))

    def Y(self, v):
        from pptx.util import Emu
        return Emu(int(round((self.oy + v * self.k) * PT_EMU)))

    def render(self, items, groups):
        # Element i samma grupp i följd hamnar i en PowerPoint-grupp med alt-text.
        i = 0
        while i < len(items):
            g = items[i].get("group")
            j = i
            while j < len(items) and items[j].get("group") == g:
                j += 1
            chunk = items[i:j]
            has_nodes = any(it["kind"] in ("node", "edge") for it in chunk)
            if g is not None and not has_nodes and len(chunk) > 1:
                grp = self.slide.shapes.add_group_shape()
                grp.name = str(g)
                alt = groups.get(g, "")
                if alt:
                    grp._element.nvGrpSpPr.cNvPr.set("descr", alt)
                for it in chunk:
                    self.item(grp.shapes, it)
            else:
                for it in chunk:
                    self.item(self.slide.shapes, it)
            i = j

    def _fill_line(self, shp, fill, stroke, sw, dash=None, opacity=None):
        from pptx.util import Pt
        from pptx.enum.dml import MSO_LINE_DASH_STYLE
        if fill:
            shp.fill.solid()
            shp.fill.fore_color.rgb = _rgb(fill)
            if opacity is not None:
                sf = shp.fill._xPr.find(".//{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr")
                if sf is not None:
                    a = sf.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}alpha", {"val": str(int(opacity * 100000))})
                    sf.append(a)
        else:
            shp.fill.background()
        if stroke:
            shp.line.color.rgb = _rgb(stroke)
            shp.line.width = Pt(max(0.25, sw * self.k))
            if dash:
                shp.line.dash_style = MSO_LINE_DASH_STYLE.DASH
        else:
            shp.line.fill.background()
        shp.shadow.inherit = False

    def _text_frame(self, tf, lines_text, size, color, bold, italic, align, font, lh, anchor="top", margin=0.0):
        from pptx.util import Pt
        from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
        tf.word_wrap = True
        tf.auto_size = MSO_AUTO_SIZE.NONE
        for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
            setattr(tf, side, self.E(margin))
        tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}[anchor]
        paras = lines_text if isinstance(lines_text, list) else [lines_text]
        for pi, ptxt in enumerate(paras):
            p = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
            p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}[align]
            p.line_spacing = Pt(size * lh * self.k)
            r = p.add_run()
            r.text = ptxt["text"] if isinstance(ptxt, dict) else ptxt
            f = r.font
            sz = ptxt.get("size", size) if isinstance(ptxt, dict) else size
            f.size = Pt(max(4, sz * self.k))
            f.bold = ptxt.get("bold", bold) if isinstance(ptxt, dict) else bold
            f.italic = italic
            f.name = font
            f.color.rgb = _rgb(ptxt.get("color", color) if isinstance(ptxt, dict) else color)

    def item(self, shapes, it):
        from pptx.enum.shapes import MSO_SHAPE
        k = it["kind"]
        if k == "rect":
            shp = shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if it["rx"] else MSO_SHAPE.RECTANGLE,
                                   self.X(it["x"]), self.Y(it["y"]), self.E(it["w"]), self.E(it["h"]))
            if it["rx"]:
                shp.adjustments[0] = min(0.5, it["rx"] / max(1e-6, min(it["w"], it["h"])))
            self._fill_line(shp, it["fill"], it["stroke"], it["sw"], it["dash"], it.get("opacity"))
            if it.get("name"):
                shp.name = str(it["name"])
        elif k == "ellipse":
            shp = shapes.add_shape(MSO_SHAPE.OVAL, self.X(it["cx"] - it["rx"]), self.Y(it["cy"] - it["ry"]),
                                   self.E(2 * it["rx"]), self.E(2 * it["ry"]))
            self._fill_line(shp, it["fill"], it["stroke"], it["sw"])
        elif k == "polygon":
            pts = it["points"]
            fb = shapes.build_freeform(self.X(pts[0][0]), self.Y(pts[0][1]), scale=1.0)
            fb.add_line_segments([(self.X(x), self.Y(y)) for x, y in pts[1:]], close=True)
            shp = fb.convert_to_shape()
            self._fill_line(shp, it["fill"], it["stroke"], it["sw"])
        elif k == "line":
            self._polyline(shapes, it["points"], it["stroke"], it["sw"], it["dash"], it["arrow_end"], it["arrow_start"])
        elif k == "text":
            pad = it["size"] * 0.15
            w = it["w"] * 1.04 + 2 * pad
            x = it["x"] - pad - {"left": 0, "center": it["w"] * 0.02, "right": it["w"] * 0.04}[it["align"]]
            tb = shapes.add_textbox(self.X(x), self.Y(it["y"]), self.E(w), self.E(max(it["h"], it["size"] * it["lh"])))
            self._text_frame(tb.text_frame, it["text"], it["size"], it["color"], it["bold"], it["italic"], it["align"],
                             it["font"], it["lh"], margin=pad)
            tb.text_frame.margin_top = tb.text_frame.margin_bottom = self.E(0)
            if it.get("name"):
                tb.name = str(it["name"])
        elif k == "node":
            self._node(shapes, it)
        elif k == "edge":
            self._edge(shapes, it)

    def _polyline(self, shapes, pts, stroke, sw, dash, arrow_end, arrow_start):
        from pptx.enum.shapes import MSO_CONNECTOR
        if len(pts) == 2:
            shp = shapes.add_connector(MSO_CONNECTOR.STRAIGHT, self.X(pts[0][0]), self.Y(pts[0][1]),
                                       self.X(pts[1][0]), self.Y(pts[1][1]))
        else:
            fb = shapes.build_freeform(self.X(pts[0][0]), self.Y(pts[0][1]), scale=1.0)
            fb.add_line_segments([(self.X(x), self.Y(y)) for x, y in pts[1:]], close=False)
            shp = fb.convert_to_shape()
            shp.fill.background()
        self._line_style(shp, stroke, sw, dash, arrow_end, arrow_start)
        return shp

    def _line_style(self, shp, stroke, sw, dash, arrow_end, arrow_start):
        from pptx.util import Pt
        from pptx.enum.dml import MSO_LINE_DASH_STYLE
        shp.line.color.rgb = _rgb(stroke)
        shp.line.width = Pt(max(0.25, sw * self.k))
        if dash:
            shp.line.dash_style = MSO_LINE_DASH_STYLE.DASH
        ln = shp.line._get_or_add_ln()
        ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
        if arrow_start:
            ln.append(ln.makeelement(ns + "headEnd", {"type": "triangle", "w": "med", "len": "med"}))
        if arrow_end:
            ln.append(ln.makeelement(ns + "tailEnd", {"type": "triangle", "w": "med", "len": "med"}))
        try:
            shp.shadow.inherit = False
        except Exception:
            pass

    def _node(self, shapes, n):
        from pptx.enum.shapes import MSO_SHAPE
        preset = self.PRESETS[n["shape"]]
        shp = shapes.add_shape(getattr(MSO_SHAPE, preset), self.X(n["x"]), self.Y(n["y"]), self.E(n["w"]), self.E(n["h"]))
        if n["shape"] == "rounded":
            shp.adjustments[0] = min(0.5, 8 / max(1, min(n["w"], n["h"])))
        self._fill_line(shp, n["fill"], n["stroke"], n["sw"], n.get("dash"))
        shp.name = f"Figur {n['id']}"
        paras = [{"text": n["text"], "size": n["size"], "bold": n["bold"], "color": n["color"]}] if n["text"] else []
        if n["sub"]:
            paras.append({"text": n["sub"], "size": n["size"] * 0.82, "bold": False, "color": n["sub_color"]})
        if paras:
            self._text_frame(shp.text_frame, paras, n["size"], n["color"], n["bold"], False, "center",
                             self.scene.font, 1.12, anchor="middle", margin=3)
        self.node_shapes[n["id"]] = (shp, preset)

    def _edge(self, shapes, e):
        """Raka och Z-formade rutter blir kopplingslinjer som sitter fast i figurerna; övriga blir frihandslinjer."""
        from pptx.enum.shapes import MSO_CONNECTOR
        from pptx.util import Pt
        pts = _simplify(e["points"])
        shp = None
        kind = _route_kind(pts)
        if kind == "straight":
            shp = shapes.add_connector(MSO_CONNECTOR.STRAIGHT, self.X(pts[0][0]), self.Y(pts[0][1]),
                                       self.X(pts[1][0]), self.Y(pts[1][1]))
        elif kind in ("zh", "zv"):
            shp = shapes.add_connector(MSO_CONNECTOR.ELBOW, self.X(pts[0][0]), self.Y(pts[0][1]),
                                       self.X(pts[-1][0]), self.Y(pts[-1][1]))
            self._orient_elbow(shp, pts, kind)
        if shp is None:
            self._polyline(shapes, pts, e["stroke"], e["sw"], e["dash"], e["arrow_end"], e["arrow_start"])
        else:
            self._line_style(shp, e["stroke"], e["sw"], e["dash"], e["arrow_end"], e["arrow_start"])
            self._bind(shp, e)
        if e.get("label_box"):
            x, y, w, h = e["label_box"]
            tb = shapes.add_textbox(self.X(x), self.Y(y), self.E(w), self.E(h))
            tb.fill.solid()
            tb.fill.fore_color.rgb = _rgb(e["label_bg"])
            self._text_frame(tb.text_frame, e["label"], e["label_size"], e["label_color"], False, False, "center",
                             self.scene.font, 1.1, anchor="middle", margin=1)
            tb.name = f"Etikett {e['src']}-{e['dst']}"

    def _orient_elbow(self, shp, pts, kind):
        """Ställer in en böjd koppling (bentConnector3) så att den följer Z-rutten."""
        ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
        (x1, y1), (x2, y2) = pts[0], pts[-1]
        xfrm = shp._element.spPr.find(ns + "xfrm")
        for a in ("flipH", "flipV", "rot"):
            if a in xfrm.attrib:
                del xfrm.attrib[a]
        off, ext = xfrm.find(ns + "off"), xfrm.find(ns + "ext")
        dx, dy = x2 - x1, y2 - y1
        if kind == "zh":
            mid = pts[1][0]
            frac = (mid - x1) / dx if dx else 0.5
            off.set("x", str(int(self.X(min(x1, x2)))))
            off.set("y", str(int(self.Y(min(y1, y2)))))
            ext.set("cx", str(int(self.E(abs(dx)))))
            ext.set("cy", str(int(self.E(abs(dy)))))
            if dx < 0:
                xfrm.set("flipH", "1")
            if dy < 0:
                xfrm.set("flipV", "1")
        else:
            mid = pts[1][1]
            frac = (mid - y1) / dy if dy else 0.5
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            wl, hl = abs(dy), abs(dx)
            off.set("x", str(int(self.X(cx - wl / 2))))
            off.set("y", str(int(self.Y(cy - hl / 2))))
            ext.set("cx", str(int(self.E(wl))))
            ext.set("cy", str(int(self.E(hl))))
            if dy >= 0:
                xfrm.set("rot", "5400000")
                if dx > 0:
                    xfrm.set("flipV", "1")
            else:
                xfrm.set("rot", "16200000")
                if dx < 0:
                    xfrm.set("flipV", "1")
        geom = shp._element.spPr.find(ns + "prstGeom")
        av = geom.find(ns + "avLst")
        if av is None:
            av = geom.makeelement(ns + "avLst", {})
            geom.append(av)
        for c in list(av):
            av.remove(c)
        av.append(av.makeelement(ns + "gd", {"name": "adj1", "fmla": f"val {int(max(0, min(1, frac)) * 100000)}"}))

    def _bind(self, shp, e):
        ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
        nv = shp._element.nvCxnSpPr.cNvCxnSpPr
        for which, nid, side in (("stCxn", e["src"], e.get("src_side")), ("endCxn", e["dst"], e.get("dst_side"))):
            if nid in self.node_shapes and side:
                target, preset = self.node_shapes[nid]
                idx = self.CXN.get(preset, self.CXN["default"])[side]
                nv.append(nv.makeelement(ns + which, {"id": str(target.shape_id), "idx": str(idx)}))


def _simplify(pts):
    out = [pts[0]]
    for p in pts[1:]:
        if math.dist(p, out[-1]) < 0.01:
            continue
        if len(out) >= 2:
            a, b = out[-2], out[-1]
            if (abs(a[0] - b[0]) < 0.01 and abs(b[0] - p[0]) < 0.01) or (abs(a[1] - b[1]) < 0.01 and abs(b[1] - p[1]) < 0.01):
                out[-1] = p
                continue
        out.append(p)
    return out


def _route_kind(pts):
    if len(pts) == 2:
        return "straight"
    if len(pts) == 4:
        (a, b, c, d) = pts
        if abs(a[1] - b[1]) < 0.01 and abs(b[0] - c[0]) < 0.01 and abs(c[1] - d[1]) < 0.01:
            if (b[0] - a[0]) * (d[0] - c[0]) > 0:
                return "zh"
        if abs(a[0] - b[0]) < 0.01 and abs(b[1] - c[1]) < 0.01 and abs(c[0] - d[0]) < 0.01:
            if (b[1] - a[1]) * (d[1] - c[1]) > 0:
                return "zv"
    return "other"


# ---------------------------------------------------------------- isometri

ISO_COS, ISO_SIN = math.cos(math.radians(30)), math.sin(math.radians(30))


def iso_point(ox, oy, ix, iy, iz, s=1.0):
    """Isometrisk projektion: (ix, iy) på marken, iz uppåt. Returnerar skärmkoordinat."""
    return (ox + (ix - iy) * ISO_COS * s, oy + (ix + iy) * ISO_SIN * s - iz * s)


def iso_box(scene: Scene, ox, oy, ix, iy, w, d, h, color, s=1.0, stroke=None, sw=0.6):
    """Ritar ett isometriskt block (tre synliga sidor) och returnerar toppens mittpunkt."""
    P = lambda a, b, c: iso_point(ox, oy, a, b, c, s)
    top = [P(ix, iy, h), P(ix + w, iy, h), P(ix + w, iy + d, h), P(ix, iy + d, h)]
    left = [P(ix, iy + d, 0), P(ix + w, iy + d, 0), P(ix + w, iy + d, h), P(ix, iy + d, h)]
    right = [P(ix + w, iy, 0), P(ix + w, iy + d, 0), P(ix + w, iy + d, h), P(ix + w, iy, h)]
    st = stroke or mix(color, "#000000", 0.35)
    scene.polygon(left, fill=color, stroke=st, sw=sw)
    scene.polygon(right, fill=mix(color, "#000000", 0.22), stroke=st, sw=sw)
    scene.polygon(top, fill=mix(color, "#FFFFFF", 0.35), stroke=st, sw=sw)
    return P(ix + w / 2, iy + d / 2, h)

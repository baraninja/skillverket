# SPDX-License-Identifier: Apache-2.0 AND MIT
# SPDX-FileCopyrightText: Project Nayuki (QR Code generator library, MIT)
# SPDX-FileCopyrightText: Skillverkets bidragsgivare (bearbetning, Apache-2.0)
#
# Bearbetad från Project Nayukis "QR Code generator library", python/qrcodegen.py
# (https://github.com/nayuki/QR-Code-generator, commit 9a217d443937f60cc56c1458c39a211d7f2d3af5).
# Reed–Solomon-beräkningen, format- och versionsinformationen, placeringen av kodord och
# maskvalet följer originalets struktur. Originalets licensnotis:
#
# Copyright (c) Project Nayuki. (MIT License)
# https://www.nayuki.io/page/qr-code-generator-library
#
# Permission is hereby granted, free of charge, to any person obtaining a copy of
# this software and associated documentation files (the "Software"), to deal in
# the Software without restriction, including without limitation the rights to
# use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
# the Software, and to permit persons to whom the Software is furnished to do so,
# subject to the following conditions:
#
# * The above copyright notice and this permission notice shall be included in
#   all copies or substantial portions of the Software.
#
# * The Software is provided "as is", without warranty of any kind, express or
#   implied, including but not limited to the warranties of merchantability,
#   fitness for a particular purpose and noninfringement. In no event shall the
#   authors or copyright holders be liable for any claim, damages or other
#   liability, whether in an action of contract, tort or otherwise, arising from,
#   out of or in connection with the Software or the use or other dealings in the
#   Software.

"""Skillverkets QR-kodare: QR-koder (modell 2) i byte-läge, version 1–10, utan externa paket.

Bearbetad från Project Nayukis QR Code generator library (MIT, se filhuvudet). Implementerar QR-formatet
(ISO/IEC 18004): Reed–Solomon
över GF(256) med polynomet 0x11D, blockindelning och interfoliering per version och felkorrigerings-
nivå, BCH-kodad format- och versionsinformation samt maskval med de fyra straffreglerna.

Endast Pythons standardbibliotek, så att modulen fungerar i CLI-miljöer och i Microsoft 365
Copilots kodmiljö. Inga nätverksanrop.

Exempel:
    from skillverket_qr import qr_matrix, draw_qr
    m = qr_matrix("https://www.exempelkommun.se/bibliotek", ecl="M")   # lista av rader med True/False
    draw_qr(scene, m, x, y, size_pt)                                   # ritar i en skillverket_ritning.Scene

Begränsning: högst version 10 (cirka 213 byte på nivå M). Längre innehåll ger ValueError –
korta adressen i stället. Testa alltid den tryckta koden med två olika mobiler.

Licens: Apache-2.0 för Skillverkets bearbetning och MIT för originalet (se filhuvudet).
"""
from __future__ import annotations

# Felkorrigeringsnivåer: (formatbitar, ungefärlig återställningsförmåga)
ECL = {"L": (1, "cirka 7 %"), "M": (0, "cirka 15 %"), "Q": (3, "cirka 25 %"), "H": (2, "cirka 30 %")}

# Per version och nivå: (EC-kodord per block, [(antal block, datakodord per block), ...])
_BLOCKS = {
    1: {"L": (7, [(1, 19)]), "M": (10, [(1, 16)]), "Q": (13, [(1, 13)]), "H": (17, [(1, 9)])},
    2: {"L": (10, [(1, 34)]), "M": (16, [(1, 28)]), "Q": (22, [(1, 22)]), "H": (28, [(1, 16)])},
    3: {"L": (15, [(1, 55)]), "M": (26, [(1, 44)]), "Q": (18, [(2, 17)]), "H": (22, [(2, 13)])},
    4: {"L": (20, [(1, 80)]), "M": (18, [(2, 32)]), "Q": (26, [(2, 24)]), "H": (16, [(4, 9)])},
    5: {"L": (26, [(1, 108)]), "M": (24, [(2, 43)]), "Q": (18, [(2, 15), (2, 16)]), "H": (22, [(2, 11), (2, 12)])},
    6: {"L": (18, [(2, 68)]), "M": (16, [(4, 27)]), "Q": (24, [(4, 19)]), "H": (28, [(4, 15)])},
    7: {"L": (20, [(2, 78)]), "M": (18, [(4, 31)]), "Q": (18, [(2, 14), (4, 15)]), "H": (26, [(4, 13), (1, 14)])},
    8: {"L": (24, [(2, 97)]), "M": (22, [(2, 38), (2, 39)]), "Q": (22, [(4, 18), (2, 19)]), "H": (26, [(4, 14), (2, 15)])},
    9: {"L": (30, [(2, 116)]), "M": (22, [(3, 36), (2, 37)]), "Q": (20, [(4, 16), (4, 17)]), "H": (24, [(4, 12), (4, 13)])},
    10: {"L": (18, [(2, 68), (2, 69)]), "M": (26, [(4, 43), (1, 44)]), "Q": (24, [(6, 19), (2, 20)]), "H": (28, [(6, 15), (2, 16)])},
}
_ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34], 7: [6, 22, 38], 8: [6, 24, 42],
          9: [6, 26, 46], 10: [6, 28, 50]}
_REMAINDER = {1: 0, 2: 7, 3: 7, 4: 7, 5: 7, 6: 7, 7: 0, 8: 0, 9: 0, 10: 0}
MAX_VERSION = 10


# ---------------------------------------------------------------- Reed–Solomon

def _gf_mul(x: int, y: int) -> int:
    z = 0
    for i in reversed(range(8)):
        z = (z << 1) ^ ((z >> 7) * 0x11D)
        z ^= ((y >> i) & 1) * x
    return z


def rs_divisor(degree: int) -> list[int]:
    result = [0] * (degree - 1) + [1]
    root = 1
    for _ in range(degree):
        for j in range(degree):
            result[j] = _gf_mul(result[j], root)
            if j + 1 < degree:
                result[j] ^= result[j + 1]
        root = _gf_mul(root, 0x02)
    return result


def rs_remainder(data: list[int], divisor: list[int]) -> list[int]:
    result = [0] * len(divisor)
    for b in data:
        factor = b ^ result.pop(0)
        result.append(0)
        for i, coef in enumerate(divisor):
            result[i] ^= _gf_mul(coef, factor)
    return result


# ---------------------------------------------------------------- kapacitet och kodning

def data_capacity(version: int, ecl: str) -> int:
    """Antal datakodord (byte) för version och nivå."""
    _, groups = _BLOCKS[version][ecl]
    return sum(n * k for n, k in groups)


def byte_capacity(version: int, ecl: str) -> int:
    """Hur många byte text som ryms i byte-läge."""
    count_bits = 8 if version <= 9 else 16
    return (data_capacity(version, ecl) * 8 - 4 - count_bits) // 8


def choose_version(n_bytes: int, ecl: str) -> int:
    for v in range(1, MAX_VERSION + 1):
        if n_bytes <= byte_capacity(v, ecl):
            return v
    raise ValueError(f"Innehållet ({n_bytes} byte) ryms inte i en QR-kod version {MAX_VERSION} på nivå {ecl} "
                     f"(högst {byte_capacity(MAX_VERSION, ecl)} byte). Använd en kortare adress.")


def encode_data(payload: bytes, version: int, ecl: str) -> list[int]:
    """Bitström → datakodord med terminator och utfyllnad."""
    bits: list[int] = []

    def put(val: int, n: int):
        bits.extend((val >> i) & 1 for i in reversed(range(n)))

    put(0b0100, 4)
    put(len(payload), 8 if version <= 9 else 16)
    for b in payload:
        put(b, 8)
    cap = data_capacity(version, ecl) * 8
    put(0, min(4, cap - len(bits)))
    put(0, (-len(bits)) % 8)
    out = [int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = [0xEC, 0x11]
    i = 0
    while len(out) < cap // 8:
        out.append(pad[i % 2])
        i += 1
    return out


def add_ec_and_interleave(data: list[int], version: int, ecl: str) -> list[int]:
    ec_len, groups = _BLOCKS[version][ecl]
    div = rs_divisor(ec_len)
    blocks, k = [], 0
    for n, size in groups:
        for _ in range(n):
            d = data[k:k + size]
            k += size
            blocks.append((d, rs_remainder(d, div)))
    out = []
    for i in range(max(len(d) for d, _ in blocks)):
        out += [d[i] for d, _ in blocks if i < len(d)]
    for i in range(ec_len):
        out += [e[i] for _, e in blocks]
    return out


# ---------------------------------------------------------------- matris

class _Grid:
    def __init__(self, version: int):
        self.version = version
        self.size = version * 4 + 17
        self.mod = [[False] * self.size for _ in range(self.size)]
        self.fn = [[False] * self.size for _ in range(self.size)]

    def set_fn(self, x: int, y: int, dark: bool):
        self.mod[y][x] = dark
        self.fn[y][x] = True

    def draw_function_patterns(self):
        s = self.size
        for i in range(s):
            self.set_fn(6, i, i % 2 == 0)
            self.set_fn(i, 6, i % 2 == 0)
        for cx, cy in ((3, 3), (s - 4, 3), (3, s - 4)):
            for dy in range(-4, 5):
                for dx in range(-4, 5):
                    x, y = cx + dx, cy + dy
                    if 0 <= x < s and 0 <= y < s:
                        d = max(abs(dx), abs(dy))
                        self.set_fn(x, y, d not in (2, 4))
        pos = _ALIGN[self.version]
        n = len(pos)
        for i in range(n):
            for j in range(n):
                if (i == 0 and j == 0) or (i == 0 and j == n - 1) or (i == n - 1 and j == 0):
                    continue
                for dy in range(-2, 3):
                    for dx in range(-2, 3):
                        self.set_fn(pos[i] + dx, pos[j] + dy, max(abs(dx), abs(dy)) != 1)
        self.draw_format(0, "M")  # reserverar ytorna; skrivs över efter maskval
        if self.version >= 7:
            rem = self.version
            for _ in range(12):
                rem = (rem << 1) ^ ((rem >> 11) * 0x1F25)
            bits = self.version << 12 | rem
            for i in range(18):
                bit = (bits >> i) & 1 == 1
                a, b = s - 11 + i % 3, i // 3
                self.set_fn(a, b, bit)
                self.set_fn(b, a, bit)

    def draw_format(self, mask: int, ecl: str):
        data = ECL[ecl][0] << 3 | mask
        rem = data
        for _ in range(10):
            rem = (rem << 1) ^ ((rem >> 9) * 0x537)
        bits = (data << 10 | rem) ^ 0x5412
        s = self.size

        def b(i):
            return (bits >> i) & 1 == 1
        for i in range(6):
            self.set_fn(8, i, b(i))
        self.set_fn(8, 7, b(6))
        self.set_fn(8, 8, b(7))
        self.set_fn(7, 8, b(8))
        for i in range(9, 15):
            self.set_fn(14 - i, 8, b(i))
        for i in range(8):
            self.set_fn(s - 1 - i, 8, b(i))
        for i in range(8, 15):
            self.set_fn(8, s - 15 + i, b(i))
        self.set_fn(8, s - 8, True)

    def draw_codewords(self, cw: list[int]):
        s = self.size
        total = len(cw) * 8
        i = 0
        right = s - 1
        while right >= 1:
            if right == 6:
                right = 5
            for vert in range(s):
                for j in range(2):
                    x = right - j
                    upward = ((right + 1) & 2) == 0
                    y = s - 1 - vert if upward else vert
                    if not self.fn[y][x] and i < total:
                        self.mod[y][x] = (cw[i >> 3] >> (7 - (i & 7))) & 1 == 1
                        i += 1
            right -= 2

    def apply_mask(self, mask: int):
        f = [lambda x, y: (x + y) % 2 == 0, lambda x, y: y % 2 == 0, lambda x, y: x % 3 == 0,
             lambda x, y: (x + y) % 3 == 0, lambda x, y: (x // 3 + y // 2) % 2 == 0,
             lambda x, y: x * y % 2 + x * y % 3 == 0, lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,
             lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0][mask]
        for y in range(self.size):
            for x in range(self.size):
                if not self.fn[y][x] and f(x, y):
                    self.mod[y][x] = not self.mod[y][x]


def penalty(m: list[list[bool]]) -> int:
    """Straffpoäng enligt QR-formatets fyra regler (lägre är bättre)."""
    s = len(m)
    p = 0
    lines = [row for row in m] + [[m[y][x] for y in range(s)] for x in range(s)]
    for line in lines:
        run, prev = 0, None
        for v in line:
            if v == prev:
                run += 1
            else:
                if run >= 5:
                    p += 3 + run - 5
                run, prev = 1, v
        if run >= 5:
            p += 3 + run - 5
        bits = "".join("1" if v else "0" for v in line)
        for pat in ("10111010000", "00001011101"):
            start = bits.find(pat)
            while start != -1:
                p += 40
                start = bits.find(pat, start + 1)
    for y in range(s - 1):
        for x in range(s - 1):
            c = m[y][x]
            if c == m[y][x + 1] == m[y + 1][x] == m[y + 1][x + 1]:
                p += 3
    dark = sum(v for row in m for v in row)
    k = abs(dark * 20 - s * s * 10) // (s * s)
    p += k * 10
    return p


def qr_matrix(text: str, ecl: str = "M", version: int | None = None, mask: int | None = None) -> list[list[bool]]:
    """QR-kodens moduler som rader (True = mörk), utan tyst zon."""
    ecl = ecl.upper()
    if ecl not in ECL:
        raise ValueError("Felkorrigeringsnivån ska vara L, M, Q eller H.")
    payload = text.encode("utf-8")
    v = version or choose_version(len(payload), ecl)
    if len(payload) > byte_capacity(v, ecl):
        raise ValueError(f"Innehållet ryms inte i version {v} på nivå {ecl}.")
    cw = add_ec_and_interleave(encode_data(payload, v, ecl), v, ecl)
    best = None
    for mk in ([mask] if mask is not None else range(8)):
        g = _Grid(v)
        g.draw_function_patterns()
        g.draw_codewords(cw)
        g.apply_mask(mk)
        g.draw_format(mk, ecl)
        score = penalty(g.mod)
        if best is None or score < best[0]:
            best = (score, g.mod)
    return best[1]


def info(text: str, ecl: str = "M") -> dict:
    payload = text.encode("utf-8")
    v = choose_version(len(payload), ecl.upper())
    return {"version": v, "moduler": v * 4 + 17, "byte": len(payload), "nivå": ecl.upper(),
            "återställning": ECL[ecl.upper()][1], "kapacitet_byte": byte_capacity(v, ecl.upper())}


def min_size_mm(modules: int, quiet: int = 4, module_mm: float = 0.5) -> float:
    """Minsta tryckta storlek inklusive tyst zon. 0,5 mm per modul är Skillverkets försiktiga utgångsvärde
    för skanning på armlängds avstånd; öka för längre läsavstånd (tumregel: avstånd / 10)."""
    return round((modules + 2 * quiet) * module_mm, 1)


def draw_qr(scene, m: list[list[bool]], x: float, y: float, size: float, dark: str = "#000000",
            light: str = "#FFFFFF", quiet: int = 4, name: str = "QR-kod"):
    """Ritar koden i en skillverket_ritning.Scene som rektanglar (redigerbart i PPTX). size inkluderar tyst zon.

    Mörka moduler slås ihop radvis till längre rektanglar för färre former."""
    n = len(m)
    cell = size / (n + 2 * quiet)
    scene.rect(x, y, size, size, fill=light, name=name)
    for r, row in enumerate(m):
        c = 0
        while c < n:
            if row[c]:
                c0 = c
                while c < n and row[c]:
                    c += 1
                scene.rect(x + (quiet + c0) * cell, y + (quiet + r) * cell, (c - c0) * cell + 0.02, cell + 0.02,
                           fill=dark, sw=0)
            else:
                c += 1
    return cell


def to_svg(m: list[list[bool]], module_px: int = 8, quiet: int = 4) -> str:
    n = len(m) + 2 * quiet
    path = "".join(f"M{c + quiet},{r + quiet}h1v1h-1z" for r, row in enumerate(m) for c, v in enumerate(row) if v)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n * module_px}" height="{n * module_px}" '
            f'viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><rect width="{n}" height="{n}" fill="#fff"/>'
            f'<path d="{path}" fill="#000"/></svg>\n')


if __name__ == "__main__":
    import argparse
    import sys
    ap = argparse.ArgumentParser(description="Skapar en QR-kod som SVG (endast standardbiblioteket).")
    ap.add_argument("text", help="innehållet, t.ex. en webbadress")
    ap.add_argument("--niva", default="M", choices=list(ECL), help="felkorrigeringsnivå (standard M)")
    ap.add_argument("--out", help="SVG-fil (annars standard ut)")
    a = ap.parse_args()
    svg = to_svg(qr_matrix(a.text, a.niva))
    if a.out:
        open(a.out, "w", encoding="utf-8").write(svg)
        print(f"QR-kod skriven till {a.out}: {info(a.text, a.niva)}")
    else:
        sys.stdout.write(svg)

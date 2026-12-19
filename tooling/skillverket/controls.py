# SPDX-License-Identifier: Apache-2.0
"""Kontrollvillkor som skiljer skillens innehåll från kontextens längd och form.

``generic-long``   Den generella instruktionen (villkoret generic) följd av neutral fyllnadstext, så att
                   systemprompten blir lika lång som i villkoret ``skill`` för samma skill. Skillnaden
                   skill − generic-long visar effekten av skillens innehåll med längden hållen konstant.
``skill-mismatch`` En annan skills text, inramad exakt som i villkoret ``skill`` och kapad eller utfylld till
                   samma längd. Skillnaden skill − skill-mismatch visar effekten av rätt innehåll med både
                   längd och form hållna konstanta.

Längden matchas i tecken. Antalet tokens blir ungefär lika för text på samma språk, och råfilen redovisar
de faktiska inläsningstokens per villkor. Fyllnadstexten är egenskriven och fiktiv
(tests/comparative/kontrollvillkor/fyllnadstext.md). Valet av skill i ``skill-mismatch`` är deterministiskt
och redovisas i råfilens proveniens.
"""
from __future__ import annotations

import hashlib
import random
import re

from . import core

FILLER_PATH = core.ROOT / "tests" / "comparative" / "kontrollvillkor" / "fyllnadstext.md"
FILLER_HEADING = "Bakgrundsmaterial (allmän text):"


def _paragraphs() -> list[str]:
    text = FILLER_PATH.read_text(encoding="utf-8")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return [p.strip() for p in text.split("\n\n") if p.strip()]


def _seed(key: str) -> int:
    return int(hashlib.sha256(key.encode()).hexdigest()[:8], 16)


def filler(n_chars: int, key: str) -> str:
    """Neutral text på ungefär ``n_chars`` tecken, i en ordning som bestäms av ``key`` (skillens id)."""
    paras = _paragraphs()
    rng = random.Random(_seed(key))
    out, total = [], 0
    while total < n_chars:
        order = paras[:]
        rng.shuffle(order)
        for p in order:
            if total >= n_chars:
                break
            out.append(p)
            total += len(p) + 2
    text = "\n\n".join(out)
    return _cut(text, n_chars)


def _cut(text: str, n_chars: int) -> str:
    """Kapa vid närmaste meningsslut före ``n_chars`` (eller vid ordgräns), så att texten inte slutar mitt i ett ord."""
    if len(text) <= n_chars:
        return text
    cut = text[:n_chars]
    i = max(cut.rfind(". "), cut.rfind(".\n"))
    if i > n_chars * 0.8:
        return cut[:i + 1]
    j = cut.rfind(" ")
    return cut[:j] if j > 0 else cut


def generic_long(target_chars: int, skill_id: str) -> str:
    from .evaluate import GENERIC_PROMPT
    head = f"{GENERIC_PROMPT}\n\n{FILLER_HEADING}\n\n"
    return head + filler(max(0, target_chars - len(head)), skill_id)


def mismatch_skill(skill: core.Skill, skills: list[core.Skill]) -> core.Skill:
    """Den skill som används i skill-mismatch: samma språk, annan kategori, närmast i längd; vid lika längd
    avgör id-ordningen. Metodskills paras med metodskills i en annan metodfamilj om sådana finns."""
    def length(s):
        return len(s.body)
    cands = [s for s in skills if s.id != skill.id and s.language == skill.language and s.category != skill.category
             and s.meta.get("status") not in ("avvecklad",)]
    if not cands:
        cands = [s for s in skills if s.id != skill.id]
    return min(cands, key=lambda s: (abs(length(s) - length(skill)), s.id))


def skill_mismatch(skill: core.Skill, skills: list[core.Skill], target_chars: int) -> tuple[str, str]:
    """Systemprompt med en annan skills text, i samma inramning som villkoret skill och med samma längd.
    Returnerar (prompt, id för den skill som användes)."""
    from .evaluate import skill_context
    other = mismatch_skill(skill, skills)
    text = skill_context(other, with_refs=False)
    if len(text) < target_chars:
        text = text + "\n\n" + FILLER_HEADING + "\n\n" + filler(target_chars - len(text) - len(FILLER_HEADING) - 4, skill.id)
    return _cut(text, target_chars), other.id

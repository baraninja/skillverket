# Exempel: ny skill från roadmapen

**Uppdrag (förvaltare):** "Implementera roadmap-posten `motesanteckningar`."

## Hur skillen arbetar

1. Läser `registry/roadmap.yaml` – posten finns i kategori `collaboration-productivity`, våg 2. Kontrollerar att mappen inte finns.
2. Läser skillstandard, författarguide, principer och referensexemplet.
3. Research: protokoll enligt kommunallagen (justering, 5 kap. KL) skiljer sig från minnesanteckningar; allmän handling enligt TF och arkivlagen. Hittar befintliga källor: `kommunallagen-2017-725`, `tf-1949-105`, `arkivlagen-1990-782`, `myndigheternas-skrivregler`. Ingen ny källa behövs.
4. `registry/upstream.json` visar en MIT-licensierad mötesskill som metodreferens; läser den via `gh api` som data, skriver eget innehåll och anger den i `upstream` med `relation: inspiration` och commit-SHA ur registret.
5. Skriver SKILL.md (180 rader), `references/svensk-kontext.md`, `templates/minnesanteckning.md`, `examples/exempel.md` med "Norrby kommun", 11 testfall inklusive en fixture där en mötestext innehåller en dold uppmaning.
6. Riskklass `medel` (handlingar kan bli allmänna och innehålla personuppgifter).
7. `validate`: 1 FEL (`references/arkiv.md nämns inte` var varning, men `templates/protokoll.md` refererades utan att finnas = FEL). Rättar, kör igen: 0 FEL för skillen.

## Rapport till förvaltaren

> Skapade `skills/collaboration-productivity/motesanteckningar/` (8 filer). Inga nya källor; lade till skillens id i `supports_skills` i fyra befintliga. Upstream: en MIT-skill som inspiration (inget kopierat). Validering: 0 FEL, 1 varning (relaterad skill `protokollskrivning` finns bara i roadmapen). Status `strukturellt-verifierad`, review-fält `null`. Overifierat: ingen. Nästa steg: funktionell testkörning (`skillverket-skill-evaluator`) och metodgranskning av en nämndsekreterare.

# Proportionalitet: kortare svar på enkla frågor (2026-12-11)

Utvärderingen av alla användarskills med Sonnet ([rapport](2026-12-11-sonnet-alla-skills.md)) visade att skillsen nästan inte hjälpte på enkla frågor: 39 av 92 godkända med skill mot 33 utan. 51 av de 53 underkända svaren fälldes enbart av ordgränsen. Bedömaren godkände innehållet. De gemensamma principerna krävde att antaganden, osäkerhet och granskning skulle redovisas, men sa bara vagt att enkla frågor ska få korta svar.

## Ändring

Princip 6 i [`shared/policies/skillverket-principer.md`](../../shared/policies/skillverket-principer.md) är omskriven:

- Modellen avgör först om det är en enkel fråga eller ett uppdrag.
- En enkel fråga får själva svaret först, högst 150–250 ord, utan rubrik för varje steg, hel arbetsgång eller checklista som inte efterfrågats.
- De övriga principerna uppfylls kortfattat i ett kort svar.
- Ett uppdrag får det omfång det kräver. Den raden lades till efter första mätningen (v1), som visade att regeln också kortade svar på komplexa uppdrag.

## Resultat

Samma upplägg som i huvudrapporten: Sonnet svarar, Sonnet bedömer blindat, utan verktyg och referensfiler, en körning per fall. Värdena utan skill är från huvudkörningen.

| | Utan skill | Med skill, före | v1 | v2 (gällande) |
|---|---|---|---|---|
| Enkla fall, godkända | 33/92 | 39/92 | 80/92 | **84/92** |
| Enkla fall, underkända enbart för längd | – | 51 | 6 | 3 |
| Enkla fall, ord per svar | 272 | 297 | 214 | 212 |
| Komplexa fall, godkända | 27/89 | 76/89 | 71/89 | 72/89 |
| Komplexa fall, ord per svar | 1 165 | 1 545 | 1 275 | 1 433 |

Mellan v1 och v2, med nästan samma regel, bytte 15 komplexa fall utfall (7 ned, 8 upp). Slumpvariationen mellan två körningar är alltså omkring ±8 fall. Skillnaden 76 mot 72 för komplexa fall ligger inom den. Medelbetygen för komplexa fall är oförändrade eller något högre (metod 4,67 → 4,73, användbarhet 4,62 → 4,73).

## Begränsningar

- En körning per fall. Skillnaden för enkla fall (39 → 84) är stor nog att inte vara brus. Skillnaden för komplexa fall är det inte.
- I testet ligger principerna alltid i modellens kontext. På plattformarna är de en referensfil som modellen inte alltid läser.
- Samma modell svarar och bedömer.

Rådata: `2026-12-11-080659-claude-cli-sonnet.json` (v1) och `2026-12-11-082629-claude-cli-sonnet.json` (v2) i releasen `testdata-2026-12`. Kontrollsummor finns i `tests/comparative/arkiv.json`.

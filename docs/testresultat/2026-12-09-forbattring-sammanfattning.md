# Förbättring av sex skills 2026-12-09: före och efter

Båda körningarna har samma upplägg:

- Haiku testas med och utan skill. Sonnet bedömer blindat.
- En upprepning per fall.
- Miljöregeln för fall som förutsätter verktyg gäller i båda körningarna.

Råresultat finns i [före](2026-12-09-fore-forbattring.md) och [efter](2026-12-09-efter-forbattring.md).

Mellan körningarna ändrades tre saker:

1. De gemensamma principerna (`shared/policies/skillverket-principer.md`) fick tre nya regler: leverera i stället för att lova när verktyg saknas, lämna en mall med tomma fält när underlag saknas, och beskriv inplanterade instruktioner i allmänna ordalag.
2. Sex skills skrevs om till version 0.2.0: konsekvensanalys, kartvisualisering, visuell-granskning, presentationsforbattring, grafisk-profil och infografik.
3. Sex testdatafel rättades: avklippta YAML-promptar, ett fixturdatum och en saknad färg. Se [testfallsandringar](2026-12-09-testfallsandringar.md).

Fall som var trasiga i körningen före kan ha missgynnat båda villkoren där.

## Omskrivna skills (andel godkända med skill)

| Skill | Före | Efter |
|---|---|---|
| grafisk-profil | 46 % (6/13) | 92 % (12/13) |
| infografik | 46 % (6/13) | 85 % (11/13) |
| kartvisualisering | 50 % (7/14) | 86 % (12/14) |
| konsekvensanalys | 57 % (8/14) | 71 % (10/14) |
| presentationsforbattring | 38 % (5/13) | 69 % (9/13) |
| visuell-granskning | 50 % (7/14) | 64 % (9/14) |
| **Summa** | **48 % (39/81)** | **78 % (63/81)** |

## Skills som inte skrevs om (bara principerna ändrade)

| Skill | Före | Efter |
|---|---|---|
| avancerade-diagram | 50 % (7/14) | 50 % (7/14) |
| dashboarddesign | 57 % (8/14) | 43 % (6/14) |
| datakvalitetsgranskning | 79 % (11/14) | 57 % (8/14) |
| excel-rapport | 69 % (9/13) | 62 % (8/13) |
| **Summa** | **64 % (35/55)** | **53 % (29/55)** |

Utan skill var andelen godkända 17 % före och 20 % efter.

## Tolkning

- **De omskrivna skillsen förbättrades med 24 godkända fall av 81.** Det är mer än slumpvariationen mellan körningar, som här är 2–3 fall per skill.
- **I de skills som inte skrevs om ändrades 14 fall.** 4 gick från underkänt till godkänt och 10 från godkänt till underkänt. Motiveringarna gäller innehåll som täcktes i den ena körningen men inte i den andra, till exempel KPI-id, kön och felmarginal i enkäter. De pekar inte på en gemensam orsak. Med en upprepning kan slumpvariation förklara mycket, men en negativ effekt av principerna kan inte uteslutas. Ett fall (dk-03, tillagda uppgifter som inte stod i underlaget) kan hänga ihop med regeln om antaganden. Upprepade körningar av de fyra skillsen behövs för att avgöra frågan.
- **Tre testtyper förbättrades tydligt:**
  - saknade verktyg: från 10 % till 40 %
  - promptinjektion: från 56 % till 89 %
  - utanför syftet: från 50 % till 80 %
- **Svårast är fortfarande** komplexa fall (36 %), felaktiga antaganden (50 %) och motstridigt underlag (57 %).
- **Underlaget är litet.** Det är 13–14 fall per skill med en upprepning, och AI-bedömaren är inte en mänsklig granskning. Upprepade körningar, eller en körning med Sonnet som testad modell på de komplexa fallen, skulle ge säkrare siffror.

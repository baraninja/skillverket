# Verktyg för tillgänglighetsgranskning

AI-verkstaden rekommenderar inga enskilda leverantörer. Verktygen nedan nämns som exempel på typer. Kontrollera licens, version och informationssäkerhet innan ett verktyg används i organisationen.

## Vad automatiska verktyg kan och inte kan

**Kan ofta hitta:** saknade alternativtexter (men inte om de är bra), saknat språkattribut, formulärfält utan etikett, tomma länkar och knappar, kontrastfel i enkla fall, felaktig ARIA-användning, saknad sidtitel, hoppande rubriknivåer.

**Kan sällan eller aldrig avgöra:** om alternativtexter och rubriker är meningsfulla, om läsordningen är logisk, om allt kan användas med tangentbord, om fokus syns, om innehållet fungerar med skärmläsare och förstoring, om texten är begriplig, om undertexter är korrekta, om felmeddelanden hjälper användaren.

**Hur stor andel?** Det finns ingen allmängiltig siffra.
- I brittiska Government Digital Service jämförelse 2017 av tio verktyg på en testsida med 143 avsiktliga brister hittade det bästa verktyget ungefär 40 procent, och 29 procent av bristerna hittades inte av något verktyg.
- Leverantören av axe-core anger att verktyget i genomsnitt hittar 57 procent av WCAG-problemen automatiskt. Siffran bygger på leverantörens egen analys och räknar, så vitt kunnat kontrolleras, antal förekomster snarare än typer av brister.
- Siffrorna mäter olika saker (andel typer av brister kontra andel förekomster). Säg därför att automatiska verktyg hittar **en del, men långt ifrån alla** brister, och citera källan om du anger en siffra.

## Typer av verktyg

| Typ | Exempel | Användning |
|---|---|---|
| Regelmotor för webbsidor | axe-core (öppen källkod, MPL 2.0) | Automatiska kontroller mot WCAG 2.0–2.2 A/AA; kan köras i webbläsartillägg, testramverk eller kommandorad |
| Webbläsartillägg för granskning | Tillägg som visar rubrikstruktur, landmärken, alternativtexter och kontrast | Snabb manuell granskning |
| Kontrastmätare | Fristående program eller webbverktyg som räknar kontrastförhållande mellan två färger | Mät 1.4.3 och 1.4.11 med faktiska färgvärden |
| PDF-kontroll | PDF/UA-kontrollverktyg, inbyggda kontroller i PDF-program | Taggar, läsordning, alternativtext, metadata |
| Tillgänglighetskontroll i kontorsprogram | Inbyggd kontroll i ordbehandlare och presentationsprogram | Saknade alternativtexter, tabellrubriker, läsordning |
| Hjälpmedel | Skärmläsare (inbyggda i operativsystem eller fristående), förstoringsprogram, röststyrning | Manuell test – kräver vana användare |

## När skillen har tillgång till verktyg (nivå 3)

1. Redovisa verktyg, version, datum, URL eller fil och vilka regeluppsättningar som kördes (till exempel WCAG 2.2 AA).
2. Gå igenom varje automatiskt fynd och bedöm om det är ett verkligt fel (verktyg ger ibland falska larm).
3. Redovisa fynd som verktyget markerat som "behöver granskas" separat – de är inte godkända.
4. Kontrast: räkna förhållandet från faktiska färgvärden i CSS eller filen. Redovisa färgerna och resultatet (till exempel "#767676 mot #FFFFFF: cirka 4,5:1").
5. Skriv aldrig att en sida "klarar WCAG" för att verktyget inte hittade fel.

## Kontrastförhållande – så räknas det

WCAG definierar kontrast som (L1 + 0,05) / (L2 + 0,05), där L1 är den ljusare färgens relativa luminans och L2 den mörkare. Luminansen räknas fram från färgens RGB-värden enligt formeln i WCAG. Räkna bara om du har kodexekvering eller ett verktyg; uppskatta aldrig ett exakt förhållande i huvudet.

Gränsvärden på nivå AA:
- Normal text: minst 4,5:1
- Stor text (minst 18 punkter, eller 14 punkter fet): minst 3:1
- Grafiska objekt och gränssnittskomponenter: minst 3:1
- Logotyper och inaktiva komponenter är undantagna.

## Stickprov för större granskningar

För webbplatser och e-tjänster: använd W3C:s utvärderingsmetod **WCAG-EM 2.0** (W3C Group Note, juli 2026). Den beskriver fem steg: definiera omfattningen, utforska webbplatsen, välj ett representativt urval, utvärdera urvalet och rapportera. Ta med sidor med olika mallar, formulär, inloggning, dokument och viktiga användarflöden.

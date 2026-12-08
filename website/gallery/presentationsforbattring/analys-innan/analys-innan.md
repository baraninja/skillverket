# Analys av presentationen innan.pptx

7 bilder · format 10.0 × 7.5 tum · temats typsnitt: Calibri / Calibri

Analysen är automatisk och ersätter inte en visuell granskning eller PowerPoints tillgänglighetskontroll. Kontrasten beräknas bara för text på enfärgad bakgrund; text på bilder och övertoningar måste bedömas visuellt.

## Sammanfattning

| Prioritet | Antal |
|---|---|
| 1 – åtgärda före användning | 10 |
| 2 – läsbarhet och struktur | 16 |
| 3 – enhetlighet och form | 5 |

## Översikt per bild

| Bild | Rubrik | Ord | Minsta pt | Typsnitt | Problem (P1/P2/P3) |
|---|---|---|---|---|---|
| 1 | Lägesrapport | 8 | 32.0 | 1 | 0/1/0 |
| 2 | Bakgrund | 58 | 14.0 | 1 | 0/4/0 |
| 3 | *(saknas)* | 74 | 10.0 | 4 | 7/2/1 |
| 4 | Kompetens | 24 | 18.0 | 2 | 1/4/0 |
| 5 | Ekonomi | 7 | 32.0 | 1 | 1/1/1 |
| 6 | Ekonomi | 8 | 32.0 | 1 | 1/2/1 |
| 7 | Frågor? | 1 | 44.0 | 1 | 0/1/0 |

## Åtgärder i prioritetsordning

### Prioritet 1 – åtgärda före användning (tillgänglighet och fel)

- **Bild 3:** 'Rectangle 4' ligger helt eller delvis utanför bilden. *Åtgärd:* Flytta in formen eller ta bort den (forbattra_pptx.py flyttar in den automatiskt).
- **Bild 3:** Bilden saknar rubrik i rubrikplatshållaren. *Åtgärd:* Lägg till en rubrik (gärna en budskapsrubrik). Skärmläsare och dispositionsvyn använder den.
- **Bild 3:** Minsta text är 10.0 pt ('TextBox 2'). *Åtgärd:* Höj till minst 18 pt för brödtext och 12 pt för källor; dela bilden om texten inte ryms.
- **Bild 3:** Låg kontrast 1.92:1 (krav 3.0:1) för 'Status per delprojekt' (#BBBBBB mot #FFFFFF) i 'TextBox 1'. *Åtgärd:* Byt textfärg eller bakgrund så att kontrasten når kravet (WCAG 2.2, 1.4.3).
- **Bild 3:** Låg kontrast 2.85:1 (krav 4.5:1) för 'E-tjänster: 14 av 20 planerade' (#999999 mot #FFFFFF) i 'TextBox 2'. *Åtgärd:* Byt textfärg eller bakgrund så att kontrasten når kravet (WCAG 2.2, 1.4.3).
- **Bild 3:** Låg kontrast 2.85:1 (krav 4.5:1) för 'Digital post: anslutning klar ' (#999999 mot #FFFFFF) i 'TextBox 2'. *Åtgärd:* Byt textfärg eller bakgrund så att kontrasten når kravet (WCAG 2.2, 1.4.3).
- **Bild 3:** Ytterligare 5 textavsnitt med låg kontrast. *Åtgärd:* Se över färgerna på hela bilden.
- **Bild 4:** Bilden 'Picture 3' har bara ett filnamn som alt-text ('image.png'). *Åtgärd:* Skriv en alt-text som säger vad bilden visar och varför den finns, eller markera den som dekorativ.
- **Bild 5:** Diagrammet 'Chart 3' saknar alt-text. *Åtgärd:* Skriv en alt-text med diagrammets budskap och de viktigaste värdena, eller lägg datatabell i bilaga.
- **Bild 6:** Kvarlämnad malltext: 'Klicka här för att lägga till text'. *Åtgärd:* Ta bort eller ersätt texten.

### Prioritet 2 – läsbarhet och struktur

- **Hela presentationen:** 1 bilder har talaranteckningar. *Åtgärd:* Talaranteckningar följer med filen och kan lämnas ut som allmän handling. Kontrollera innehållet innan filen delas.
- **Bild 1:** Rubriken 'Lägesrapport' säger vad bilden handlar om men inte vad den visar. *Åtgärd:* Skriv om till en budskapsrubrik: en hel mening med slutsatsen (t.ex. 'Kostnaden ökade med 4 procent').
- **Bild 2:** Rubriken 'Bakgrund' säger vad bilden handlar om men inte vad den visar. *Åtgärd:* Skriv om till en budskapsrubrik: en hel mening med slutsatsen (t.ex. 'Kostnaden ökade med 4 procent').
- **Bild 2:** 12 punkter – en 'punktvägg'. *Åtgärd:* Gör om till ett diagram, en process, en jämförelse eller kort med ikoner – eller dela bilden.
- **Bild 2:** Punktlistan har 3 nivåer. *Åtgärd:* Använd högst två nivåer; gör undernivåer till egna bilder eller talarmanus.
- **Bild 2:** Minsta text är 14.0 pt ('Content Placeholder 2'). *Åtgärd:* Brödtext bör vara minst 18 pt när bilden visas på skärm i ett rum.
- **Bild 3:** 74 ord på bilden. *Åtgärd:* Sikta på högst 40–60 ord. Flytta detaljer till talarmanus.
- **Bild 3:** Textrutorna 'TextBox 2' och 'TextBox 3' överlappar (8 %). *Åtgärd:* Flytta isär rutorna eller slå ihop texten.
- **Bild 4:** Rubriken 'Kompetens' säger vad bilden handlar om men inte vad den visar. *Åtgärd:* Skriv om till en budskapsrubrik: en hel mening med slutsatsen (t.ex. 'Kostnaden ökade med 4 procent').
- **Bild 4:** Textrutorna 'Content Placeholder 2' och 'TextBox 4' överlappar (100 %). *Åtgärd:* Flytta isär rutorna eller slå ihop texten.
- **Bild 4:** Rubriken läses inte först av skärmläsare (den ligger inte först i läsordningen). *Åtgärd:* Flytta rubriken först i Markeringsfönstret / Läsordning (Granska > Tillgänglighet).
- **Bild 4:** Läsordningen följer inte bildens visuella ordning (uppifrån och ned, vänster till höger). *Åtgärd:* Kontrollera läsordningen i PowerPoint (Granska > Kontrollera tillgänglighet > Läsordning).
- **Bild 5:** Rubriken 'Ekonomi' säger vad bilden handlar om men inte vad den visar. *Åtgärd:* Skriv om till en budskapsrubrik: en hel mening med slutsatsen (t.ex. 'Kostnaden ökade med 4 procent').
- **Bild 6:** Rubriken 'Ekonomi' säger vad bilden handlar om men inte vad den visar. *Åtgärd:* Skriv om till en budskapsrubrik: en hel mening med slutsatsen (t.ex. 'Kostnaden ökade med 4 procent').
- **Bild 6:** Bilden är dold men följer med filen. *Åtgärd:* Ta bort dolda bilder innan filen delas – de kan läsas av mottagaren.
- **Bild 7:** Rubriken 'Frågor?' säger vad bilden handlar om men inte vad den visar. *Åtgärd:* Skriv om till en budskapsrubrik: en hel mening med slutsatsen (t.ex. 'Kostnaden ökade med 4 procent').

### Prioritet 3 – enhetlighet och form

- **Hela presentationen:** 5 typsnitt i presentationen: Calibri, Comic Sans MS, Times New Roman, Arial Black, Georgia. *Åtgärd:* Använd mallens rubrik- och brödtypsnitt (forbattra_pptx.py --typsnitt kan ensa dem).
- **Hela presentationen:** Bildformatet är 1.33:1 (inte 16:9). *Åtgärd:* Överväg 16:9 om presentationen visas på moderna skärmar.
- **Bild 3:** 4 typsnitt på bilden: Comic Sans MS, Times New Roman, Arial Black, Calibri. *Åtgärd:* Använd högst två typsnitt (rubrik och brödtext) från mallen.
- **Bild 5:** Samma rubrik på bilderna 5, 6. *Åtgärd:* Ge varje bild en egen rubrik så att navigering och disposition fungerar.
- **Bild 6:** Samma rubrik på bilderna 5, 6. *Åtgärd:* Ge varje bild en egen rubrik så att navigering och disposition fungerar.

## Nästa steg

1. Kör `forbattra_pptx.py` för säkra automatiska rättningar (teckenstorlek, typsnitt, former utanför bilden, kontrast, tomma platshållare).
2. Skriv om ämnesrubriker till budskapsrubriker och dela täta bilder (se `references/omarbetning.md`).
3. Granska resultatet visuellt och med PowerPoints tillgänglighetskontroll innan presentationen används eller delas.

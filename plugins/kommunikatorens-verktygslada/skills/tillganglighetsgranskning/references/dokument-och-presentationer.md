# Tillgängliga dokument och presentationer

Fördjupning för granskning av Word-dokument, PDF-filer och presentationer. Det mesta av tillgängligheten i en PDF avgörs i källdokumentet – rätta i Word eller motsvarande och exportera på nytt, i stället för att laga i PDF:en.

## Innehåll

1. Grundfrågan: behövs dokumentet?
2. Kontrollpunkter för alla dokument
3. Word och andra ordbehandlare
4. PDF och PDF/UA
5. Presentationer
6. Diagram och infografik
7. Vad som kan bedömas från olika underlag

## 1. Grundfrågan: behövs dokumentet?

Information som många ska läsa fungerar oftast bättre som webbsida än som PDF. Fråga om innehållet kan publiceras som HTML. Om dokumentet behövs (rapport för nedladdning, blankett för utskrift): granska det enligt nedan.

## 2. Kontrollpunkter för alla dokument

| Område | Kontrollera | WCAG |
|---|---|---|
| Rubriker | Rubriker är formaterade som rubriker (rubrikformat), inte bara fet eller stor text. Nivåerna följer varandra utan hopp (Rubrik 1 → 2 → 3). | 1.3.1, 2.4.6 |
| Titel | Dokumentet har en beskrivande titel i egenskaperna, inte filnamnet. | 2.4.2 |
| Språk | Dokumentets språk är angivet; avsnitt på andra språk är märkta. | 3.1.1, 3.1.2 |
| Alternativtexter | Informativa bilder har alternativtext som förmedlar det bilden visar och varför den finns. Dekorativa bilder är markerade som dekorativa. | 1.1.1 |
| Länkar | Länktexter beskriver målet ("Ansökningsblankett för föreningsbidrag (pdf)"), inte "här" eller en lång URL. | 2.4.4 |
| Listor | Listor är formaterade som listor, inte rader med bindestreck. | 1.3.1 |
| Tabeller | Tabeller används för data, inte för layout. Rubrikrad är markerad och upprepas vid sidbrytning. Inga sammanslagna eller tomma celler som bryter strukturen. | 1.3.1 |
| Färg och kontrast | Information förmedlas inte bara med färg. Kontrast mäts (4,5:1 för text, 3:1 för stor text och grafik). | 1.4.1, 1.4.3, 1.4.11 |
| Bilder av text | Ingen löptext eller tabell inklistrad som bild. | 1.4.5 |
| Läsordning | Textrutor, spalter och flytande objekt läses i rätt ordning. | 1.3.2 |
| Språk och begriplighet | Texten är skriven på klarspråk (11 § språklagen). | – (se `klarsprak`) |

### Alternativtexter – riktlinjer

- Beskriv funktionen och innehållet, inte utseendet i detalj: "Diagram: andelen elever med godkända betyg ökade från 72 till 78 procent 2022–2025."
- Skriv inte "Bild på …" – hjälpmedel säger redan att det är en bild.
- Håll alternativtexten kort (ofta en mening). Längre beskrivningar av diagram och kartor läggs i brödtexten eller i en tabell intill.
- Logotyper med funktion (länk) beskrivs efter funktionen: "Norrby kommun – till startsidan".
- Om du skriver förslag på alternativtexter utifrån en bild du inte kan se: säg det. Utan bilden kan du bara föreslå en mall.

## 3. Word och andra ordbehandlare

- Använd inbyggda format för rubriker, listor och tabeller.
- Använd den inbyggda tillgänglighetskontrollen i ordbehandlaren om den finns. Den hittar en del fel (saknade alternativtexter, tabeller utan rubrikrad) men inte alla.
- Undvik textrutor, manuella radbrytningar för layout och tomma stycken för luft.
- Vid export till PDF: välj export som behåller taggar och dokumentstruktur (ofta en inställning för "tillgänglig PDF" eller "dokumentstrukturtaggar"). Utskrift till PDF tar ofta bort strukturen.

## 4. PDF och PDF/UA

**PDF/UA** (ISO 14289) är standarden för tillgängliga PDF-filer. Del 1 (PDF/UA-1, ISO 14289-1) gäller PDF 1.7. Del 2 (PDF/UA-2, ISO 14289-2:2024) gäller PDF 2.0 och ersätter inte del 1. Standarden är upphovsrättsskyddad; beskriv kraven med egna ord.

Grundkrav i korthet:
- **Taggad PDF:** allt innehåll är taggat med rätt struktur (rubriker, stycken, listor, tabeller, figurer) eller markerat som artefakt (sidhuvud, sidfot, dekor).
- **Logisk läsordning** i taggträdet.
- **Alternativtext** på figurer.
- **Dokumenttitel** visas i fönstret och **språk** är angivet.
- **Tabeller** har rubrikceller.
- **Teckensnitt** är inbäddade och text går att extrahera (inte skannad bild).
- **Formulär** har fält med namn och tabbordning.

**Skannade dokument** (bild utan text) är en kritisk brist. Textigenkänning (OCR) är ett första steg men ger inte struktur; dokumentet behöver göras om eller taggas manuellt.

Att en PDF uppfyller PDF/UA garanterar inte att innehållet är begripligt eller att alternativtexterna är bra – det kräver mänsklig bedömning.

**Verktyg:** Det finns kostnadsfria kontrollverktyg för PDF/UA (till exempel PAC, PDF Accessibility Checker) och kontrollfunktioner i PDF-program. Använd dem om de finns; AI-stödet kan inte läsa taggträdet i en PDF utan verktyg.

## 5. Presentationer

- Använd bildlayouter med rubrikplatshållare – varje bild ska ha en unik rubrik.
- Kontrollera läsordningen för objekt på varje bild.
- Alternativtext på bilder, diagram och ikoner som bär information.
- Tillräcklig kontrast och teckenstorlek; undvik text på bilder och mönstrade bakgrunder.
- Undvik animationer och automatiska övergångar som inte går att pausa.
- Videor ska ha undertexter.
- Om presentationen ska delas efter mötet: överväg att publicera innehållet som dokument eller webbsida i stället. En presentation byggd för att visas är sällan begriplig utan talaren.
- Vid fysiska och digitala möten: tänk på syntolkning av bilder ("På bilden ser ni …") och tid för tolkar. Se också `presentationsdesign`.

## 6. Diagram och infografik

- Färg är inte det enda som skiljer serier åt (använd även mönster, etiketter eller direktmärkning).
- Ge en kort slutsats i alternativtexten och lägg underliggande data i en tabell eller bilaga.
- Infografik med mycket text ska också finnas som text.
- Se `statistikvisualisering` och `visuell-kommunikation` för diagramval.

## 7. Vad som kan bedömas från olika underlag

| Underlag | Kan bedömas | Kan inte bedömas |
|---|---|---|
| Inklistrad text | Språk, rubrikernas formuleringar, länktexter, tabellogik, föreslagna alternativtexter | Om rubriker är formaterade, taggar, kontrast, läsordning, språkinställning |
| Källkod (HTML) | Rubrikstruktur, alternativtexter, språkattribut, formuläretiketter, länktexter, tabellmarkering | Kontrast (utan beräkning av CSS), tangentbord, fokus, skärmläsarbeteende |
| Skärmdump | Visuell struktur, färganvändning, text i bild, uppenbara kontrastproblem | Allt i koden; exakt kontrast utan färgvärden |
| Originalfil med verktyg | Det verktyget kontrollerar – redovisa vilket verktyg och version | Begriplighet, alternativtexternas kvalitet, användbarhet med hjälpmedel |

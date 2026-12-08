# Checklista: presentationer

Gäller pptx, webbpresentationer och bildspel som exporteras till PDF. Markera varje punkt som uppfylld, inte uppfylld (med bild och åtgärd) eller ej tillämplig. Prioritet inom parentes: K = kritiskt, V = viktigt, F = förbättring.

## Budskap och struktur
- [ ] Varje bild har en rubrik som säger budskapet ("Väntetiden har halverats sedan 2022"), inte bara ämnet ("Väntetider"). (F)
- [ ] Rubrikerna lästa i följd bildar presentationens berättelse. (F)
- [ ] En huvudpoäng per bild; detaljer finns i talaranteckningar eller bilaga. (F)
- [ ] Inledning säger syfte och vad mottagaren ska göra/besluta; avslutning sammanfattar. (F)
- [ ] Sifferuppgifter har period, enhet och källa på samma bild. (V)

## Layout och grid
- [ ] Element ligger innanför bildytan och säkra marginaler (minst ca 0,4 tum/1 cm från kanten). (V)
- [ ] Element som hör ihop är linjerade mot samma kant eller stödlinje; avstånd mellan element är konsekventa. (F)
- [ ] Rubriken ligger på samma plats och har samma storlek på bilder med samma layout. (F)
- [ ] Ingen text överlappar annan text, diagram eller bild. (K/V)
- [ ] Det finns luft: innehållet fyller inte hela ytan, och visuell vikt är balanserad. (F)
- [ ] Layoutens platshållare används (inte fristående textrutor för rubrik och brödtext). (V – påverkar tillgänglighet)

## Typografi och text
- [ ] Brödtext minst 18 pt, ingen text under 12 pt (källor och fotnoter inräknade). AI-verkstadens rekommendation för visning i rum. (V)
- [ ] Högst två typsnitt (gärna ett) och en typskala med få steg. (F)
- [ ] Inga stycken i versaler; fetstil och kursiv används sparsamt och konsekvent. (F)
- [ ] Rimlig textmängd: riktvärde högst ca 90 ord och 5–6 punkter per bild, högst två nivåer i punktlistor. (V/F)
- [ ] Radlängd högst 60–80 tecken; vänsterställd brödtext (inte centrerad eller marginaljusterad). (F)
- [ ] Klarspråk: aktiva verb, korta meningar, förklarade förkortningar (Myndigheternas skrivregler). (F)
- [ ] Svensk sifferformatering: mellanslag som tusentalsavgränsare, decimalkomma, "procent" vs "procentenheter" rätt använt. (V)

## Färg och kontrast
- [ ] Text minst 4,5:1 mot bakgrunden, stor text (minst 18 pt eller 14 pt fet) minst 3:1 (WCAG 2.2 1.4.3). (K < 3:1, annars V)
- [ ] Grafiska objekt som bär information minst 3:1 mot bakgrunden (1.4.11). (V)
- [ ] Information förmedlas inte enbart med färg (1.4.1) – komplettera med text, form eller mönster. (V)
- [ ] Text på foto har en enfärgad platta eller tillräcklig kontrast i hela textytan. (V)
- [ ] Färgerna följer den grafiska profilen och används med samma betydelse genom hela presentationen. (F/V)

## Tillgänglighet (även inför publicering som fil)
- [ ] Varje bild har en unik rubrik i rubrikplatshållaren (kan placeras utanför synfältet om den inte ska synas). (V)
- [ ] Informativa bilder, diagram och grupper har alt-text som återger budskapet; dekorativa är markerade som dekorativa (1.1.1). (V)
- [ ] Läsordningen (Markeringsfönstret/Läsordning) följer den visuella ordningen; rubriken läses först (1.3.2). (V/F)
- [ ] Tabeller har markerad rubrikrad och inga sammanslagna celler som bryter strukturen (1.3.1). (V)
- [ ] Länktexter är begripliga utan sammanhang; dokumentets språk är svenska. (F)
- [ ] Videor har undertexter; animationer och övergångar är få och inte nödvändiga för förståelsen. (V)
- [ ] PowerPoints egen tillgänglighetskontroll är körd utan kvarstående fel. (V)
- Formell granskning inför webbpublicering: `tillganglighetsgranskning`.

## Diagram och tabeller i bilderna
- [ ] Varje diagram följer `references/checklista-diagram.md` (axlar, etiketter, källa, färg). (K/V)
- [ ] Diagrammet är tillräckligt stort för att läsas längst bak i rummet; diagramtext minst 12 pt. (V)
- [ ] Tabeller i bild har högst ca 6 rader × 5 kolumner; större tabeller i bilaga. (F)

## PowerPoint-specifikt
- [ ] Inga dolda bilder eller element utanför bildytan som inte ska följa med. (F)
- [ ] Inga kvarglömda kommentarer, mallexempel eller platshållartext ("Klicka här för att lägga till text"). (V)
- [ ] Autopassning har inte krympt texten kraftigt. (V)
- [ ] Bilder är inte förvrängda (proportioner låsta) och har tillräcklig upplösning. (F)
- [ ] Talaranteckningar finns för bilder som kräver förklaring. (F)
- [ ] I Copilot i PowerPoint: kör @Review Presentation och jämför resultatet med denna checklista.

## Källor
- WCAG 2.2, kriterierna 1.1.1, 1.3.1, 1.3.2, 1.4.1, 1.4.3, 1.4.11, 2.4.2, 2.4.6 (krav vid digital publicering enligt DOS-lagen). Källa: `wcag-2-2`, `dos-lagen-2018-1937`.
- Myndigheternas skrivregler (`myndigheternas-skrivregler`).
- UK Analysis Function, vägledning om diagram och färger (`uk-af-data-visualisation-charts`, `uk-af-colours-in-charts`).
- Gränser för textmängd, teckenstorlek och typsnitt: AI-verkstadens rekommendation (etablerad praxis).

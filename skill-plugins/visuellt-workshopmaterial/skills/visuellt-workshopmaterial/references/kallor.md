# Källor för Visuellt workshop- och mötesmaterial

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Tryckfrihetsförordningen (1949:105) – 2 kap. om allmänna handlingars offentlighet**, SFS 1949:105 i senaste lydelse. Riksdagen (SFS 1949:105) (1949) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/
  - Stöder: Var och en har rätt att ta del av allmänna handlingar (2 kap. 1 § TF)
  - Stöder: En handling är allmän om den förvaras hos myndighet och är inkommen eller upprättad (2 kap. 4 § TF)
  - Stöder: AI-genererade utkast och promptloggar kan bli allmänna handlingar
  - Begränsning: Bedömningen av när AI-utkast blir allmänna handlingar saknar etablerad praxis – påståendet är en tolkning.

## Etablerad praxis

- **Facilitator's Guide to Participatory Decision-Making**, 3:e upplagan. Kaner S m.fl.; Jossey-Bass/Wiley (2014) – https://www.wiley.com/en-us/Facilitator%27s+Guide+to+Participatory+Decision+Making%2C+3rd+Edition-p-9781118404959
  - Stöder: Gruppbeslut passerar ofta en 'groan zone' mellan divergent och konvergent fas där facilitering behövs mest
  - Begränsning: Kommersiell bok; återge inte modeller ordagrant.
- **Environmental Scanning – The Impact of the Stakeholder Concept**. Mendelow AL; Proceedings of the Second International Conference on Information Systems (ICIS 1981) (1981) – https://aisel.aisnet.org/icis1981/20
  - Stöder: Intressenter kan sorteras efter makt och intresse (Mendelows makt/intresse-matris)
  - Begränsning: Matrisen i sin populära form härrör från senare läroböcker; ursprungstexten handlar om omvärldsbevakning.
- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.
- **Color Universal Design (CUD) – How to make figures and presentations that are friendly to Colorblind people**, Ändrad 2008-02-15 och 2008-09-24. Masataka Okabe (Jikei Medical School) och Kei Ito (University of Tokyo) (2002-11-20) – https://jfly.uni-koeln.de/color/
  - Stöder: En palett med blått, himmelsblått, blågrönt, gult, orange, vermiljon och rödlila går att särskilja för personer med de vanligaste formerna av nedsatt färgseende
  - Stöder: Färg bör kompletteras med form, mönster eller direktetiketter
  - Begränsning: Paletten visas som bild på sidan; hexvärdena i skillverket_design.py (OKABE_ITO) är de allmänt använda värdena och har inte stämts av mot bilden pixel för pixel.
- **draw.io – filformat för att spara diagram**. JGraph Ltd (draw.io) – https://www.drawio.com/doc/faq/save-file-formats
  - Stöder: Filformatet .drawio är en okomprimerad XML-fil med draw.io:s egen filändelse
  - Begränsning: Sidan beskriver inte XML-schemat (mxfile, mxGraphModel, mxCell) i detalj; skillens exportör bygger på öppna exempelfiler och provöppning i draw.io.
- **python-pptx**, 1.0.0 (skripten testade med 1.0.2). Steve Canny m.fl. (öppen källkod, MIT-licens) – https://python-pptx.readthedocs.io/en/latest/
  - Stöder: python-pptx skapar och ändrar PowerPoint-presentationer (.pptx) och har uppräkningen MSO_THEME_COLOR för temafärger
  - Begränsning: Dokumentationen beskriver inte hur temat (färgschema och teckensnitt) ändras; det görs genom att skriva temadelens XML direkt.

Gäller version 0.2.0 (2026-12-11).

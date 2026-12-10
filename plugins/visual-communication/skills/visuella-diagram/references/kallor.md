# Källor för Visuella processkartor, organisationsscheman och systemdiagram

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Officiella rekommendationer och vägledningar

- **Digital tillgänglighet – stöd, tillsyn och tillgänglighetsredogörelse**, Löpande. Myndigheten för digital förvaltning (Digg) (2026) – https://www.digg.se/kunskap-och-stod/digital-tillganglighet
  - Stöder: Digg är tillsynsmyndighet för DOS-lagen och ger stöd för tillgänglighetsredogörelser
  - Begränsning: Digg slås ihop med PTS till Digitaliseringsmyndigheten 2027-01-01 – URL:er kan ändras.
- **Myndigheternas skrivregler**, 8:e upplagan (senaste per 2026-12-08). Språkrådet, Institutet för språk och folkminnen (Isof) (2014) – https://www.isof.se/utforska/publikationer/publikationer/2014-01-01-myndigheternas-skrivregler
  - Stöder: Myndigheternas skrivregler är den offentliga förvaltningens gemensamma skrivregler, förvaltade av Språkrådet
  - Stöder: Senaste upplagan är den åttonde från 2014
  - Begränsning: Ingen nionde upplaga har hittats; kontrollera Isof inför varje revision.

## Etablerad praxis

- **Business Process Model and Notation (BPMN) Version 2.0.2**, 2.0.2 (även ISO/IEC 19510:2013). Object Management Group (OMG) (2013-12) – https://www.omg.org/spec/BPMN/2.0.2/
  - Stöder: BPMN 2.0 är den etablerade notationen för processmodellering med händelser, aktiviteter, gateways och simbanor
  - Begränsning: Notationen är omfattande – för verksamhetsdialog räcker ofta en delmängd.
- **Mermaid – Flowcharts syntax**, Löpande dokumentation. Mermaid (öppen källkod, mermaid-js) – https://mermaid.js.org/syntax/flowchart.html
  - Stöder: Mermaid är ett textbaserat diagramspråk där flödesscheman skrivs med flowchart, riktning (t.ex. LR) och grupperingar med subgraph
  - Stöder: Mermaid-kod visas som diagram endast i verktyg som kan rendera Mermaid
  - Begränsning: Saknar egentlig simbanetyp; subgraph används som approximation. Syntax kan ändras mellan versioner.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Mermaid – Gantt diagrams (syntax)**. Mermaid (öppen källkod, MIT-licens) – https://mermaid.js.org/syntax/gantt.html
  - Stöder: Mermaid gantt har dateFormat (standard YYYY-MM-DD), axisFormat, sektioner (section) och milstolpar (milestone)
  - Stöder: En aktivitets slut anges med ett datum eller en varaktighet efter startdatumet
  - Begränsning: Sidan anger inte uttryckligen om slutdatum är inkluderande eller exkluderande; skriptet anger dagen efter sista dagen och detta bör kontrolleras i den renderare som används.
- **draw.io – filformat för att spara diagram**. JGraph Ltd (draw.io) – https://www.drawio.com/doc/faq/save-file-formats
  - Stöder: Filformatet .drawio är en okomprimerad XML-fil med draw.io:s egen filändelse
  - Begränsning: Sidan beskriver inte XML-schemat (mxfile, mxGraphModel, mxCell) i detalj; skillens exportör bygger på öppna exempelfiler och provöppning i draw.io.
- **python-pptx**, 1.0.0 (skripten testade med 1.0.2). Steve Canny m.fl. (öppen källkod, MIT-licens) – https://python-pptx.readthedocs.io/en/latest/
  - Stöder: python-pptx skapar och ändrar PowerPoint-presentationer (.pptx) och har uppräkningen MSO_THEME_COLOR för temafärger
  - Begränsning: Dokumentationen beskriver inte hur temat (färgschema och teckensnitt) ändras; det görs genom att skriva temadelens XML direkt.
- **Environmental Scanning – The Impact of the Stakeholder Concept**. Mendelow AL; Proceedings of the Second International Conference on Information Systems (ICIS 1981) (1981) – https://aisel.aisnet.org/icis1981/20
  - Stöder: Intressenter kan sorteras efter makt och intresse (Mendelows makt/intresse-matris)
  - Begränsning: Matrisen i sin populära form härrör från senare läroböcker; ursprungstexten handlar om omvärldsbevakning.
- **Service Blueprints – Definition**, granskad 2026-07-15. Nielsen Norman Group (Sarah Gibbons) (2017-08-27) – https://www.nngroup.com/articles/service-blueprints-definition/
  - Stöder: En tjänstekarta (service blueprint) består av kundens handlingar, frontstage- och backstagehandlingar, stödprocesser och bevis
  - Stöder: Interaktionslinjen, synlighetslinjen och den interna interaktionslinjen skiljer kundkontakt, det kunden ser och stödet bakom
  - Begränsning: Artikeln placerar bevis längst ned; många läroböcker (efter Bitner m.fl.) placerar fysiska bevis överst, vilket skillen gör.
- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.
- **Color Universal Design (CUD) – How to make figures and presentations that are friendly to Colorblind people**, Ändrad 2008-02-15 och 2008-09-24. Masataka Okabe (Jikei Medical School) och Kei Ito (University of Tokyo) (2002-11-20) – https://jfly.uni-koeln.de/color/
  - Stöder: En palett med blått, himmelsblått, blågrönt, gult, orange, vermiljon och rödlila går att särskilja för personer med de vanligaste formerna av nedsatt färgseende
  - Stöder: Färg bör kompletteras med form, mönster eller direktetiketter
  - Begränsning: Paletten visas som bild på sidan; hexvärdena i skillverket_design.py (OKABE_ITO) är de allmänt använda värdena och har inte stämts av mot bilden pixel för pixel.

Gäller version 0.2.0 (2026-12-09).

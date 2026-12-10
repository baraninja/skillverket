# Källor för Affisch- och trycksaksdesign

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Språklag (2009:600)**, SFS 2009:600. Riksdagen (SFS 2009:600) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/spraklag-2009600_sfs-2009-600/
  - Stöder: Språket i offentlig verksamhet ska vara vårdat, enkelt och begripligt (11 §)
  - Stöder: Svenska är huvudspråk i Sverige (4 §)
- **Tryckfrihetsförordningen (1949:105) – 2 kap. om allmänna handlingars offentlighet**, SFS 1949:105 i senaste lydelse. Riksdagen (SFS 1949:105) (1949) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/
  - Stöder: Var och en har rätt att ta del av allmänna handlingar (2 kap. 1 § TF)
  - Stöder: En handling är allmän om den förvaras hos myndighet och är inkommen eller upprättad (2 kap. 4 § TF)
  - Stöder: AI-genererade utkast och promptloggar kan bli allmänna handlingar
  - Begränsning: Bedömningen av när AI-utkast blir allmänna handlingar saknar etablerad praxis – påståendet är en tolkning.
- **Offentlighets- och sekretesslag (2009:400)**, SFS 2009:400 i senaste lydelse. Riksdagen (SFS 2009:400) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/offentlighets-och-sekretesslag-2009400_sfs-2009-400/
  - Stöder: Sekretess hindrar inte att uppgifter lämnas till en leverantör som endast tekniskt bearbetar eller lagrar dem för myndighetens räkning, under förutsättningar i 10 kap. 2 a § OSL – relevant vid bedömning av externa AI-tjänster
  - Stöder: Statistiksekretess gäller enligt 24 kap. 8 §
  - Begränsning: Ändrades 2026 (prop. 2025/26:191) bl.a. för enskilda huvudmän i skolväsendet.

## Officiella rekommendationer och vägledningar

- **Klarspråk – stöd och verktyg (bl.a. Klarspråkshjälpen)**, Löpande. Språkrådet, Institutet för språk och folkminnen (Isof) (2026) – https://www.isof.se/svenska-spraket/klarsprak
  - Stöder: Klarspråk innebär att skriva med mottagaren i fokus: viktigast först, tydlig struktur, vardagliga ord och aktiva verb
- **Myndigheternas skrivregler**, 8:e upplagan (senaste per 2026-12-08). Språkrådet, Institutet för språk och folkminnen (Isof) (2014) – https://www.isof.se/utforska/publikationer/publikationer/2014-01-01-myndigheternas-skrivregler
  - Stöder: Myndigheternas skrivregler är den offentliga förvaltningens gemensamma skrivregler, förvaltade av Språkrådet
  - Stöder: Senaste upplagan är den åttonde från 2014
  - Begränsning: Ingen nionde upplaga har hittats; kontrollera Isof inför varje revision.

## Etablerad praxis

- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.
- **ISO 14289 – PDF/UA (Universal Accessibility), del 1 och del 2**, ISO 14289-1 (PDF/UA-1, för PDF 1.7) och ISO 14289-2:2024 (PDF/UA-2, för PDF 2.0, publicerad mars 2024). ISO; PDF Association (2024) – https://pdfa.org/iso-14289-2-pdfua-2/
  - Stöder: PDF/UA är standarden för tillgängliga PDF-filer; PDF/UA-2 gäller PDF 2.0 och ersätter inte PDF/UA-1
  - Stöder: Överensstämmelse med PDF/UA garanterar inte i sig att innehållet är tillgängligt
  - Begränsning: Uppgifter från PDF Associations och ISO:s webbsidor; standardtexten har inte lästs.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Color Universal Design (CUD) – How to make figures and presentations that are friendly to Colorblind people**, Ändrad 2008-02-15 och 2008-09-24. Masataka Okabe (Jikei Medical School) och Kei Ito (University of Tokyo) (2002-11-20) – https://jfly.uni-koeln.de/color/
  - Stöder: En palett med blått, himmelsblått, blågrönt, gult, orange, vermiljon och rödlila går att särskilja för personer med de vanligaste formerna av nedsatt färgseende
  - Stöder: Färg bör kompletteras med form, mönster eller direktetiketter
  - Begränsning: Paletten visas som bild på sidan; hexvärdena i skillverket_design.py (OKABE_ITO) är de allmänt använda värdena och har inte stämts av mot bilden pixel för pixel.
- **python-pptx**, 1.0.0 (skripten testade med 1.0.2). Steve Canny m.fl. (öppen källkod, MIT-licens) – https://python-pptx.readthedocs.io/en/latest/
  - Stöder: python-pptx skapar och ändrar PowerPoint-presentationer (.pptx) och har uppräkningen MSO_THEME_COLOR för temafärger
  - Begränsning: Dokumentationen beskriver inte hur temat (färgschema och teckensnitt) ändras; det görs genom att skriva temadelens XML direkt.

Gäller version 0.2.0 (2026-12-09).

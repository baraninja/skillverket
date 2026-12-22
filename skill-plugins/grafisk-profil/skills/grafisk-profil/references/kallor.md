# Källor för Grafisk profil och designsystem

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **EN 301 549 – Accessibility requirements for ICT products and services**, V4.1.1 (publicerad hösten 2026; ersätter V3.2.1 från 2021). ETSI/CEN/CENELEC (2026-09) – https://www.etsi.org/deliver/etsi_en/301500_301599/301549/
  - Stöder: EN 301 549 är den harmoniserade standarden för tillgänglighet i IKT och grunden för DOS-lagens krav
  - Stöder: Version 4.1.1 flyttar webbaslinjen från WCAG 2.1 till WCAG 2.2
  - Begränsning: Presumtion om överensstämmelse kräver hänvisning i EUT; när V4.1.1 citeras var inte bekräftat 2026-12-08 (sekundärkällor angav ca 30 nov 2026). Uppgifter från sekundärkällor.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Lag (2018:1937) om tillgänglighet till digital offentlig service**, SFS 2018:1937. Riksdagen (SFS 2018:1937) (2019-01-01) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-20181937-om-tillganglighet-till-digital_sfs-2018-1937/
  - Stöder: Offentliga aktörers webbplatser och appar ska uppfylla tillgänglighetskrav (genomför webbtillgänglighetsdirektivet (EU) 2016/2102)
  - Stöder: Offentliga aktörer ska publicera en tillgänglighetsredogörelse
  - Begränsning: Tillsynsmyndighet är Digg, som slås ihop med PTS till Digitaliseringsmyndigheten 2027-01-01.

## Officiella rekommendationer och vägledningar

- **Digital tillgänglighet – stöd, tillsyn och tillgänglighetsredogörelse**, Löpande. Myndigheten för digital förvaltning (Digg) (2026) – https://www.digg.se/kunskap-och-stod/digital-tillganglighet
  - Stöder: Digg är tillsynsmyndighet för DOS-lagen och ger stöd för tillgänglighetsredogörelser
  - Begränsning: Digg slås ihop med PTS till Digitaliseringsmyndigheten 2027-01-01 – URL:er kan ändras.
- **Data visualisation: colours**, Uppdaterad 2026-02-12. UK Government Analysis Function (2021-11-23) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-colours-in-charts/
  - Stöder: Intilliggande grafiska element bör ha kontrast minst 3:1 och text minst 4,5:1
  - Stöder: Färg får inte vara det enda sättet att förmedla information (WCAG 1.4.1); märk linjer och sektorer direkt
  - Stöder: Begränsa antalet färger och serier; kontrollera diagram i gråskala och använd samma färg för samma variabel i en serie diagram
  - Begränsning: Brittisk kontext; paletten är UK-myndigheternas egen.

## Etablerad praxis

- **Web Content Accessibility Guidelines (WCAG) 2.2**, W3C Recommendation (uppdaterad 2024-12). W3C (Web Accessibility Initiative) (2023-10-05) – https://www.w3.org/TR/WCAG22/
  - Stöder: WCAG 2.2 lägger till nio nya framgångskriterier jämfört med WCAG 2.1 (sex på nivå A/AA)
  - Stöder: WCAG bygger på fyra principer: möjlig att uppfatta, hanterbar, begriplig och robust
  - Begränsning: Rättsligt krav uppstår via EN 301 549; WCAG 2.2 blir baslinje i EN 301 549 V4.1.1.
- **Color Universal Design (CUD) – How to make figures and presentations that are friendly to Colorblind people**, Ändrad 2008-02-15 och 2008-09-24. Masataka Okabe (Jikei Medical School) och Kei Ito (University of Tokyo) (2002-11-20) – https://jfly.uni-koeln.de/color/
  - Stöder: En palett med blått, himmelsblått, blågrönt, gult, orange, vermiljon och rödlila går att särskilja för personer med de vanligaste formerna av nedsatt färgseende
  - Stöder: Färg bör kompletteras med form, mönster eller direktetiketter
  - Begränsning: Paletten visas som bild på sidan; hexvärdena i skillverket_design.py (OKABE_ITO) är de allmänt använda värdena och har inte stämts av mot bilden pixel för pixel.
- **python-pptx**, 1.0.0 (skripten testade med 1.0.2). Steve Canny m.fl. (öppen källkod, MIT-licens) – https://python-pptx.readthedocs.io/en/latest/
  - Stöder: python-pptx skapar och ändrar PowerPoint-presentationer (.pptx) och har uppräkningen MSO_THEME_COLOR för temafärger
  - Begränsning: Dokumentationen beskriver inte hur temat (färgschema och teckensnitt) ändras; det görs genom att skriva temadelens XML direkt.
- **python-docx**, 1.2.0. Steve Canny m.fl. (öppen källkod, MIT-licens) – https://python-docx.readthedocs.io/en/latest/
  - Stöder: python-docx skapar och ändrar Word-dokument med formatmallar, tabeller, bilder, sidhuvuden och sidfötter samt avsnitt
  - Stöder: Dokumentationen beskriver inget API för fotnoter
  - Begränsning: Fält (innehållsförteckning, SEQ, sidnummer), numrering, tabellformatmallar och temafärger kräver egen XML-hantering; fältens värden uppdateras först i Word.
- **ECMA-376 Office Open XML file formats**, Del 1 femte utgåvan december 2016; del 2 femte utgåvan december 2021. Ecma International (även ISO/IEC 29500) (2016-12) – https://ecma-international.org/publications-and-standards/standards/ecma-376/
  - Stöder: Office Open XML är filformatet för .docx, .xlsx och .pptx, standardiserat som ECMA-376 och ISO/IEC 29500
  - Begränsning: Detaljregler om elementordning, teman, fält och formatmallar har kontrollerats i skripten men inte återgetts från standarden.

Gäller version 0.2.1 (2026-12-11).

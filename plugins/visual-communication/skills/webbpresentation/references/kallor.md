# Källor för Webbpresentationer och scrollytelling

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
- **Myndigheternas skrivregler**, 8:e upplagan (senaste per 2026-12-08). Språkrådet, Institutet för språk och folkminnen (Isof) (2014) – https://www.isof.se/utforska/publikationer/publikationer/2014-01-01-myndigheternas-skrivregler
  - Stöder: Myndigheternas skrivregler är den offentliga förvaltningens gemensamma skrivregler, förvaltade av Språkrådet
  - Stöder: Senaste upplagan är den åttonde från 2014
  - Begränsning: Ingen nionde upplaga har hittats; kontrollera Isof inför varje revision.
- **Klarspråk – stöd och verktyg (bl.a. Klarspråkshjälpen)**, Löpande. Språkrådet, Institutet för språk och folkminnen (Isof) (2026) – https://www.isof.se/svenska-spraket/klarsprak
  - Stöder: Klarspråk innebär att skriva med mottagaren i fokus: viktigast först, tydlig struktur, vardagliga ord och aktiva verb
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
- **prefers-reduced-motion (CSS media feature)**, Kontrollerad 2026-12-08. MDN Web Docs (Mozilla) – https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
  - Stöder: prefers-reduced-motion har värdena no-preference och reduce och låter sidan ta bort, minska eller ersätta rörelse för användare som slagit på inställningen
  - Stöder: Skalning och panorering av stora objekt kan utlösa besvär vid vestibulära störningar; tona hellre in än flytta
  - Stöder: Funktionen har fungerat i alla större webbläsare sedan januari 2020
  - Begränsning: Referensdokumentation, inte en norm; kravnivån för rörelse finns i WCAG 2.2 (2.2.2 och 2.3.3).
- **Intersection Observer API**, Kontrollerad 2026-12-08. MDN Web Docs (Mozilla) – https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API
  - Stöder: IntersectionObserver rapporterar asynkront när ett element korsar visningsytan, utan att lyssna på varje scrollhändelse
  - Stöder: rootMargin krymper eller växer visningsytan och threshold anger vid vilka synlighetsandelar anropet sker – grunden för scrollstyrda tillstånd
  - Begränsning: Referensdokumentation; scrollytelling som berättarform har ingen normerande källa här.
- **PxWebApi 2 – SCB:s API för Statistikdatabasen**, PxWebApi 2 (apiVersion 2.3.2 enligt /config 2026-12-08). SCB – Statistiska centralbyrån (2025-10) – https://www.scb.se/vara-tjanster/oppna-data/pxwebapi/
  - Stöder: SCB släppte PxWebApi 2 i oktober 2025; version 1 fungerar till årsskiftet 2026/2027
  - Stöder: PxWebApi 2 har en gräns på 150 000 dataceller per anrop och 30 anrop per 10 sekunder per IP-adress
  - Stöder: API:t svarar på https://statistikdatabasen.scb.se/api/v2/ (även https://api.scb.se/OV0104/v2beta/api/v2/ svarade vid kontroll)
  - Begränsning: Vilken bas-URL som är SCB:s långsiktigt officiella har inte bekräftats i skriftlig dokumentation; båda svarade 2026-12-08. v1 avvecklas runt årsskiftet 2026/2027 – skript mot v1 slutar fungera.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

Gäller version 0.2.0 (2026-12-09).

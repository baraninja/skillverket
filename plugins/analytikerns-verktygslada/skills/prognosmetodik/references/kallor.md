# Källor för Prognosmetodik

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Kommunallag (2017:725)**, SFS 2017:725, ändrad t.o.m. SFS 2026:1991. Riksdagen (SFS 2017:725) (2017) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kommunallag-2017725_sfs-2017-725/
  - Stöder: Ärenden som ska avgöras av fullmäktige ska beredas av en nämnd eller fullmäktigeberedning (5 kap. 26 §)
  - Stöder: Nämnderna ska se till att verksamheten bedrivs enligt mål och riktlinjer och att den interna kontrollen är tillräcklig (6 kap. 6 §)
  - Stöder: Delegering av beslutanderätt regleras i 6 kap. 37–40 §§
  - Begränsning: 6 kap. 6 § kontrollerad mot lagtext 2026-12-08; övriga paragrafhänvisningar bör kontrolleras mot aktuell lydelse.

## Officiella rekommendationer och vägledningar

- **Sveriges framtida befolkning 2026–2070**, 2026 års befolkningsframskrivning. SCB – Statistiska centralbyrån (2026-04-16) – https://www.scb.se/publikation/60112
  - Stöder: SCB gör en befolkningsframskrivning för riket varje år; en fördjupad analys med alternativa scenarier görs vart tredje år (nästa planerad 2027)
  - Stöder: Framskrivningen bygger på antaganden om fruktsamhet, dödlighet och migration, bland annat att nuvarande migrationsregler gäller
  - Begränsning: Riksnivå. Kommunala prognoser görs av kommunerna själva eller av konsulter (ofta med SCB:s eller andras modeller) och har andra antaganden.
- **The AQuA Book: guidance on producing quality analysis for government**, 2025 års reviderade utgåva (ersätter 2015). HM Treasury / Government Analysis Function (2025) – https://www.gov.uk/guidance/the-aqua-book
  - Stöder: Kvalitetssäkring av analys ska vara proportionerlig mot analysens betydelse och risk
  - Stöder: Analysprocessen följer faserna avgränsning, design, genomförande samt leverans, kommunikation och godkännande
  - Stöder: Beställare, analytiker och granskare har olika ansvar i kvalitetssäkringen
  - Begränsning: Brittisk statsförvaltning; principerna är överförbara men rollerna motsvarar inte svenska.
- **Analysis Function – Policy store (vägledning om diagram, osäkerhet, statistikpublicering)**, Löpande. UK Government Analysis Function (2025) – https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/
  - Stöder: Diagram ska väljas efter budskapet och vara tillgängliga, med tydliga axlar och undvikande av vilseledande skalor
  - Stöder: Osäkerhet i statistik bör kommuniceras tydligt till icke-specialister
  - Begränsning: Brittisk kontext.

## Forskningsbaserad metodik

- **Forecasting: Principles and Practice (3rd ed)**, 3:e upplagan (onlineversion, senast ändrad 2026-12-05). Rob J Hyndman och George Athanasopoulos (Monash University) (2021) – https://otexts.com/fpp3/
  - Stöder: Enkla referensmetoder (naiv, säsongsnaiv, medelvärde, drift) ska användas som jämförelse för mer avancerade prognosmetoder
  - Stöder: Prognoser bör redovisas med prognosintervall, och träffsäkerhet bör bedömas på data som inte använts för att skatta modellen (t.ex. rullande ursprung)
  - Stöder: MAPE är odefinierat eller missvisande när utfallet är noll eller nära noll; skalade mått som MASE är alternativ
  - Begränsning: Utgivningsåret för tredje upplagan anges inte på startsidan (2021 enligt allmän kunskap). Exemplen är i R.

## Etablerad praxis

- **statsmodels – statistical models, hypothesis tests and data exploration in Python**, stable (aktuell dokumentation). statsmodels-utvecklarna (öppen källkod, BSD-licens) – https://www.statsmodels.org/stable/index.html
  - Stöder: statsmodels tillhandahåller linjär och logistisk regression (OLS, GLM, Logit), robusta standardfel, diagnostik och korrektion för multipla test.
  - Begränsning: Programvarudokumentation; säger inget om när en metod är lämplig.
- **SKR – Sveriges Kommuner och Regioner (stödmaterial, ekonomi, intern kontroll, statistik)**, Löpande. SKR (2026) – https://skr.se/
  - Stöder: SKR ger stöd till kommuner och regioner om bl.a. ekonomi, intern kontroll och verksamhetsjämförelser
  - Stöder: SKR:s skrift om intern kontroll i kommuner och regioner bygger på kommunallagens krav (6 kap. 6 §)
  - Begränsning: Arbetsgivar- och intresseorganisation – inte myndighet. Flera djuplänkar till SKR-material gav 404 vid kontroll.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

Gäller version 0.1.0 (2026-12-11).

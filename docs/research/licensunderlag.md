# Licensunderlag inför publicering av AI-verkstaden

> **Status:** faktaunderlag, inte beslut. Inget licensval är fattat. Underlaget kompletterar `docs/licensmodell.md`.
> **Verifierat:** 2026-12-08 (alla webbkällor hämtade detta datum om inget annat anges).
> **Märkning:** **[V]** = verifierat direkt i angiven källa. **[T]** = tolkning eller slutsats av utredaren. **[O]** = osäkert eller inte verifierat. Källorna har id [K1], [K2] … och listas sist.
> Underlaget är inte juridisk rådgivning. Punkter markerade [T] eller [O] bör stämmas av med jurist innan beslut.

## 0. Utgångsläge i repositoryt

Kontrollerat i repositoryt 2026-12-08:

- Alla 95 skills har `license: CC-BY-4.0` i både `SKILL.md` och `metadata.yaml`. Det är ett förslag, inte ett beslut. [V]
- `LICENSES/` innehåller `Apache-2.0.txt` och `CC-BY-4.0.txt`. Det finns ingen `LICENSE` i roten. [V]
- `docs/licensmodell.md` rekommenderar CC BY 4.0 för innehåll och Apache-2.0 för verktyg och skript. Det rekommenderar också DCO och en separat varumärkespolicy. `CONTRIBUTING.md` hänvisar redan till DCO (`git commit -s`). `docs/villkor.md` anger samma föreslagna licenser. [V]
- `THIRD_PARTY_NOTICES.md` säger att inget externt material har kopierats eller bearbetats in. Tre MIT-licensierade repositories anges som inspiration eller metodreferens. [V]
- `registry/project.yaml` anger ägaren som "AI-verkstaden (förvaltningsgrupp under bildande)" och repot som `baraninja/skillverket`. [V]
- Python-beroenden enligt `requirements.txt` och importer i `skills/` och `tooling/`: PyYAML, jsonschema, pytest, pandas, openpyxl, python-pptx, python-docx, matplotlib, pyshp, shapely, pypdfium2 och lxml (lxml följer med python-docx och python-pptx). pyproj används inte. `tooling/skillverket/geodata.py` säger uttryckligen att kartorna ritas utan pyproj. [V]
- `shared/assets/geodata/` innehåller GeoJSON och CSV som härletts från SCB:s Digitala gränser och kodlistor. Galleriet (`website/gallery/`) innehåller dashboards med Kolada-data, märkta "Källa: Kolada (RKA)" och "Statusmarkeringar och mål är egen bearbetning". [V]
- Microsofts JSON-scheman (Teams-manifest v1.28, declarative agent v1.9) checkas inte in. De refereras bara som `$schema`-URL i genererade manifest (`tooling/skillverket/platforms.py`). [V]

## 1. Svenska aktörers rekommendationer

### 1.1 Digg: rekommendation om öppna licenser (data och innehåll)

Digg:s sida "Rekommendation om öppna licenser och immaterialrätt" var senast uppdaterad 19 maj 2026 [K1]:

- Det är en rekommendation och inget krav: "Det är myndighetens eget val hur, för vad och när denna rekommendation ska tillämpas." [V][K1]
- Myndighetens egen information utan upphovsrättsligt eller annat immaterialrättsligt skydd ska märkas med **PDM eller CC0**. [V][K1]
- **CC0** rekommenderas för databaser som skapats hos en myndighet för myndighetsutövning. [V][K1]
- **CC BY 4.0** rekommenderas för upphovsrättsskyddade verk och prestationer, om myndigheten har förvärvat tillräckliga rättigheter. [V][K1]
- Digg **avråder från CC BY-SA**, eftersom det är "en begränsning" att kräva samma licens för bearbetningar. [V][K1]
- För datorprogram ger sidan **ingen** licensrekommendation. Den länkar till EUPL, OSI och Joinup Licensing Assistant och beskriver dem översiktligt. [V][K1]
- Sidan nämner att anställdas datorprogram normalt övergår till arbetsgivaren. Det är relevant för bidrag som offentliganställda lämnar i tjänsten. [V][K1]

**Motstridig uppgift:** En EU-nyhet från 2022 beskriver en tidigare version av rekommendationen och säger att den pekade ut EUPL (svensk version) som licens för datorprogram [K2]. Den nuvarande sidan gör inte det [K1]. [V för båda källornas innehåll. [T] Den nuvarande lydelsen gäller.]

### 1.2 Digg: styrdokument för öppen programvara

- **Riktlinje för öppen programvara** (Digg, beslutad 2026-04-07, ärende 2026-02797, giltig till 2029-03-06) [K3]. Licensvalet ska göras "utifrån den inriktning som anges i policyn och projektets syfte: ibland är det viktigast att säkerställa att vidareutveckling förblir öppen, ibland att möjliggöra både öppen och sluten vidareutveckling". Licensen ska vara kompatibel med projektets beroenden. Både kod och dokumentation ska ha tydlig upphovsrätts- och licensinformation. [V][K3] Riktlinjen gäller Digg:s egen verksamhet. [T] För andra aktörer är den vägledande, inte bindande.
- **Policy för öppen programvara** (Digg, 2026-04-07) [K4] innehåller principer men ingen konkret licenslista. [V][K4]
- **Riktlinjer för utveckling och publicering av öppen programvara** (Digg, 2022-08-29) [K5] är äldre. [T] De är troligen ersatta av 2026 års riktlinje, men det har inte verifierats. Licensprinciperna i dem [V][K5]:
  1. Följ befintlig licens när Digg bidrar till ett befintligt projekt.
  2. Programvara som ingår i en större plattform eller infrastruktur ska i första hand ha **EUPL 1.2, GPL-3.0 eller AGPL-3.0**.
  3. Om både öppen och sluten vidareutveckling ska vara möjlig rekommenderas en **tillåtande licens som MIT eller Apache 2.0**.
  4. Dokumentation, ända upp till användardokumentation, ska ges ut under "en tillåtande licens som Creative Commons".
  5. Bilaga C beskriver EUPL som "den enda öppna programvarulicensen som är juridiskt bindande på flera språk, däribland svenska" och som ett bra alternativ till AGPL med bättre kompatibilitet. [V][K5]
- **Digg:s öppna checklistor** (diggsweden/opensource-docs, "Licensing") [K6] har samma tredelning. Copyleft rekommenderas när vidareutveckling måste förbli öppen, "in order of priority EUPL, GPL, AGPL". MIT eller Apache-2.0 rekommenderas när både öppen och sluten vidareutveckling ska tillåtas. Licensen ska följa ekosystemets konvention, till exempel "Apache 2.0 for a Spring extension". Dokumentation och exempel ska ha en separat licens, till exempel CC0, CC BY 4.0 eller CC BY-SA 4.0. Kodlicensen ska vara OSI-godkänd. [V][K6]
- **Praxis i Digg:s egen GitHub-organisation** (aktiva, egna publika repositories, räknat via GitHub API 2026-12-08): 9 EUPL-1.2, 8 CC0-1.0, 1 vardera MIT, CC-BY-4.0, BSD-2/BSD-3, och 28 utan angiven licens [K7]. Projektmallen `open-source-project-template` är CC0-1.0 med vissa delar under CC-BY-4.0. Den använder REUSE/SPDX och DCO [K8]. [V]

### 1.3 Övriga aktörer

- **Statens inköpscentral (Kammarkollegiet):** I ramavtalen definieras öppen källkod som programvara med en OSI-godkänd licens [K9]. Ingen rekommendation om vilken licens man ska publicera under hittades. [V för definitionen enligt sökresultat. [O] Dokumentet lästes inte i sin helhet.]
- **eSam, SKR, Statskontoret:** Ingen licensrekommendation för publicering av öppen källkod eller öppet innehåll hittades i sökningarna [K10]. [O] Att inget hittades betyder inte att inget finns. Kontrollera direkt med respektive organisation om det är viktigt.
- **Lag (2022:818) om den offentliga sektorns tillgängliggörande av data** (öppna data-lagen). Den riktiga titeln säger "tillgängliggörande". Lagen reglerar myndigheters och offentliga företags villkor för vidareutnyttjande av sina data: villkor får bara ställas om ett allmänintresse motiverar det, och de ska vara objektiva, proportionerliga och icke-diskriminerande [K11]. [V enligt lagtext i sökresultat] [T] Lagen gäller inte AI-verkstadens egna licensval, eftersom projektet inte är en myndighet. Den är relevant för att SCB:s och Koladas data kan återanvändas. Om en myndighet senare tar över förvaltningen kan lagen och Digg:s rekommendation bli direkt tillämpliga.
- **EU-kommissionen** antog EUPL v1.2 genom genomförandebeslut (EU) 2017/863 av den 18 maj 2017 [K12]. Den använder CC BY 4.0 som standard för sitt eget innehåll sedan 2019. Programvara är undantagen från den regeln [K13]. [V enligt sekundärkällor. [O] Diarienumret för 2019 års beslut, C(2019) 1655, har inte verifierats.]

## 2. EUPL-1.2

Källa för texten: SPDX-kopian av EUPL-1.2 [K14] och den officiella svenska språkversionen [K15].

- **Svenska språkversionen är likvärdig** [V][K14][K15]: "Alla språkversioner av licensen som Europeiska kommissionen godkänt är likvärdiga. Parterna kan fritt välja vilken språkversion de vill utnyttja." (art. 13). Joinup anger 23 godkända språkversioner [K16]. [V]
- **Tillämplig lag:** Lagen i den medlemsstat där licensgivaren har sitt säte eller hemvist gäller (art. 15). För en svensk licensgivare blir det alltså svensk lag. [V][K14]
- **Copyleft-klausul** (art. 5): Den som sprider eller kommunicerar verket eller härledda verk ska göra det under EUPL, eller en senare version om inte "EUPL v. 1.2 only" anges, och får inte lägga till villkor som ändrar eller begränsar licensen. [V][K14]
- **Spridning omfattar nätverksåtkomst:** "Distribution or Communication" omfattar att "providing access to its essential functionalities", alltså SaaS. [V][K14]
- **Copyleftens räckvidd:** Licensen definierar inte hur stor ändring eller hur stort beroende som krävs för att något ska räknas som härlett verk. Det avgörs av upphovsrättslagen i landet enligt art. 15 [V][K14]. Kommissionens vägledning säger att länkning för interoperabilitet är tillåten oavsett licens, att länkade delar behåller sina licenser och att "In most cases, simply aggregating, combining or linking software does not create a derivative" [V][K16]. [T] Copyleften är svagare än GPL-3.0 för länkade bibliotek. För skript som bara importerar MIT-, BSD- eller Apache-bibliotek uppstår normalt ingen konflikt.
- **Kompatibilitetsklausul och bilaga:** Ett härlett verk som bygger på både EUPL-verket och ett verk under en "Compatible Licence" får spridas under den kompatibla licensen. Om villkoren krockar gäller den kompatibla licensens villkor [V][K14]. Bilagan listar: GPL v2 och v3, AGPL v3, OSL v2.1 och v3.0, EPL v1.0, CeCILL v2.0 och v2.1, MPL v2, LGPL v2.1 och v3, **CC BY-SA 3.0 Unported (för andra verk än programvara)**, EUPL v1.1 och v1.2, och LiLiQ-R/R+ [V][K14]. Apache-2.0, MIT, BSD, CC BY 4.0 och CC BY-SA 4.0 finns **inte** med. [V] Joinup skriver att det är "no problem" att kombinera med tillåtande licenser som BSD, Apache och MIT [V][K16]. Kompatibiliteten fungerar alltså så att tillåtande kod kan tas in i ett EUPL-verk, men EUPL-kod kan inte tas in i ett Apache- eller MIT-verk. [T]
- **Lämplighet för skript och verktyg:** EUPL är OSI-godkänd [V][K17]. Kommissionen säger att EUPL kan omfatta dokumentation och tillhörande data som ingår i verket, men att den själv använder CC-licens för fristående dokument [V][K16]. [T] För skript i skills, som kopieras in i organisationers egna miljöer och ofta ändras, innebär EUPL att ändrade versioner som sprids vidare, även som tjänst, ska vara EUPL och att källkoden ska lämnas ut. Det stärker öppenheten men gör det svårare att blanda in skript från Agent Skills-ekosystemet, som mest är Apache och MIT (se avsnitt 5). Det försvårar också för leverantörer som vill bygga in skripten i stängda produkter.
- **Varumärken:** EUPL ger ingen rätt att använda licensgivarens namn eller varumärken, utom för att beskriva verkets ursprung (art. 5, "Legal Protection"). [V][K14]

## 3. Apache-2.0, MIT och EUPL-1.2 för verktyg och kod

| Egenskap | Apache-2.0 | MIT | EUPL-1.2 |
|---|---|---|---|
| Typ | Tillåtande | Tillåtande | Copyleft (svag/medel, nätverksklausul) |
| OSI-godkänd | Ja [V][K17] | Ja [V][K17] | Ja [V][K17] |
| Uttrycklig patentlicens | Ja, §3, med patentvedergällning: licensen upphör vid patentprocess [V][K18] | Nej, ingen uttrycklig [T] | Ja, art. 2: royaltyfri, icke-exklusiv nyttjanderätt till licensgivarens patent i den mån det behövs för att använda verket. Ingen vedergällningsklausul som i Apache. [V][K14] |
| Krav vid spridning | Licenskopia, märkning av ändrade filer, behålla notiser, ta med NOTICE-filen (§4) [V][K18] | Behålla upphovsrätts- och licensnotis [T] | Samma licens, källkod eller länk till källkod, inga extra villkor [V][K14] |
| Varumärken | Ingen rätt, §6 [V][K18] | Inte reglerat [T] | Ingen rätt, art. 5 [V][K14] |
| Juridiskt bindande svensk text | Nej, bara engelska [T] | Nej [T] | Ja [V][K15] |
| Rekommenderas av Digg | Ja, för "öppen och sluten vidareutveckling" [V][K5][K6] | Ja, samma fall [V][K5][K6] | Ja, för plattform eller infrastruktur som ska förbli öppen [V][K5][K6] |

**Beroendenas licenser** enligt PyPI-metadata 2026-12-08 [K19] [V]:

| Paket | Version (PyPI) | Licens |
|---|---|---|
| PyYAML | 6.0.4 | MIT |
| jsonschema | 4.26.0 | MIT |
| pytest | 9.2.0 | MIT |
| pandas | 3.1.2 | BSD-3-Clause |
| openpyxl | 3.1.5 | MIT |
| python-pptx | 1.0.2 | MIT |
| python-docx | 1.2.0 | MIT |
| matplotlib | 3.11.2 | Egen PSF-baserad licens ("License agreement for matplotlib") |
| pyshp | 3.1.13 | MIT |
| shapely | 2.2.0 | BSD-3-Clause |
| pypdfium2 | 5.15.2 | "BSD-3-Clause, Apache-2.0, dependency licenses". Wheels innehåller PDFium och dess beroenden. |
| lxml | 6.2.1 | BSD-3-Clause |
| pyproj (används ej) | 3.8.0 | MIT |

[T] Alla beroenden har tillåtande licenser och fungerar med Apache-2.0, MIT och EUPL-1.2 när de används som separat installerade bibliotek. Projektet sprider inte beroendena själv. Om projektet i framtiden skulle bunta beroenden, till exempel i en offlinezip, gäller deras notiskrav. Apache-2.0-delar (pypdfium2) kan inte tas in i GPL-2.0-only-kod, men det är inte aktuellt här. Den PSF-baserade matplotlib-licensen är inte OSI-listad under SPDX-id `PSF-2.0` [V][K17]. Den är tillåtande och vanligt förekommande [T].

## 4. CC BY 4.0, CC BY-SA 4.0 och CC0 för textinnehåll

- **CC avråder från CC-licenser för programvara:** "We recommend against using Creative Commons licenses for software." Undantaget är CC0, som är "GPL-compatible and acceptable for software". CC-licenser kan användas för dokumentation. [V][K20] [T] Skript i `skills/*/scripts/` och `tooling/` bör därför ha en programvarulicens, även om SKILL.md-texten har CC BY.
- **CC BY 4.0, erkännande:** Den som delar materialet, även i ändrad form, ska ange upphovsperson, upphovsrättsnotis, licensnotis, ansvarsfriskrivning och länk "to the extent reasonably practicable". Den ska också ange om materialet har ändrats och ange licensen med text eller länk (§3(a)(1)) [V][K21]. Kraven får uppfyllas "in any reasonable manner based on the medium, means, and context", till exempel med en länk till en sida med uppgifterna (§3(a)(2)) [V][K21]. Patent- och varumärkesrätter licensieras inte (§2(b)(2)). Licensen ger ingen rätt att antyda att licensgivaren godkänt användningen (§2(a)(6)) [V][K21]. Det finns en officiell svensk översättning ("Erkännande 4.0 Internationell") [V][K22].
- **Erkännande när skills laddas in i AI-verktyg:** CC:s FAQ säger att licenserna ger tillstånd för all användning som kräver tillstånd enligt upphovsrätten, även ny teknik, så länge villkoren följs [V][K20]. Villkoren i §3 gäller bara när någon **delar** (Share) materialet [V][K21]. [T] Följande gäller alltså i praktiken:
  - En organisation som laddar in en skill i sitt eget AI-verktyg för intern användning sprider normalt inte vidare. Erkännandekravet blir då i stort sett inte aktuellt.
  - Den som sprider skillen vidare, till exempel i en egen marknadsplats, en M365-app för andra organisationer eller ett publikt repo, måste behålla attributionen. Det enklaste är att ha den i `LICENSE.txt` eller i SKILL.md-huvudet. Byggsystemet lägger redan in licenstext i varje paket.
  - AI-genererade utdata (dokument, presentationer) blir normalt inte bearbetningar av skillens text, om de inte återger skyddade delar av den. [O] Detta är juridiskt oprövat.
- **CC BY-SA 4.0:** Bearbetningar ska ha samma licens eller en licens som CC godkänt som kompatibel [V][K20]. CC BY-SA 4.0 är envägskompatibel med GPL-3.0 [V][K20]. Digg avråder från BY-SA för myndigheters material [V][K1]. [T] BY-SA skulle hindra att organisationer gör interna anpassningar som sprids under andra villkor, och att innehållet blandas med Apache- och MIT-skills.
- **CC0:** Licensgivaren avstår så långt det går från sina rättigheter. Patent- och varumärkesrätter avstås uttryckligen inte (§4(a)) [V][K23]. Digg rekommenderar CC0 eller PDM för material **utan** upphovsrättsligt skydd och för myndighetsdatabaser [V][K1]. Det finns inget krav på erkännande. [T] Det gör det svårare att spåra en skill till den kvalitetssäkrade originalversionen. Det kan vägas upp av en varumärkespolicy som styr vem som får kalla en version "AI-verkstaden".

## 5. Praxis i Agent Skills-ekosystemet (LICENSE-filerna kontrollerade)

Kontrollerat via GitHub API 2026-12-08:

| Repository | Licens enligt filerna | Källa |
|---|---|---|
| anthropics/skills | Licens per skill i `skills/*/LICENSE.txt`. Alla 18 är Apache-2.0, även docx, pdf, pptx och xlsx. README: "These are also open source (Apache 2.0)". Ingen rotlicens. SKILL.md har `license: Complete terms in LICENSE.txt`. | [V][K24] |
| anthropics/knowledge-work-plugins | Apache-2.0 i roten och i varje plugin | [V][K25] |
| openai/skills | Licens per skill. Av 44 licensfiler är 31 Apache-2.0, 4 Notion Labs med MIT-liknande tillståndstext, 1 MIT (Vercel) och 8 Figma-villkor som inte är öppen källkod ("Use of these Figma skills…"). README: "The license of an individual skill can be found … in the `LICENSE.txt` file." | [V][K26] |
| agentskills/agentskills (specifikationen) | **Kod Apache-2.0, dokumentation CC-BY-4.0**: "Code in this repository is licensed under Apache 2.0 … Documentation is licensed under CC-BY-4.0". Filerna `LICENSE` (Apache) och `docs/LICENSE` (CC BY 4.0) finns. | [V][K27] |
| agentskills.io-specifikationen, fältet `license` | Frivilligt: "License name or reference to a bundled license file", med exemplen `license: Apache-2.0` och `license: Proprietary. LICENSE.txt has complete terms` | [V][K28] |
| microsoft/skills | MIT i roten ("Copyright (c) Microsoft Corporation"), med egna LICENSE-filer per plugin | [V][K29] |
| github/awesome-copilot | MIT | [V][K29] |

[T] Ekosystemets norm är Apache-2.0, och MIT är näst vanligast. Ingen av de stora använder EUPL eller CC BY för SKILL.md. Specifikationen är ändå själv licensierad enligt samma uppdelning som modell A nedan, med Apache för kod och CC BY 4.0 för dokumentation. Licens per skill med en bundlad `LICENSE.txt` är etablerad praxis, och AI-verkstadens byggsystem gör redan så.

## 6. Namnet "AI-verkstaden" och varumärkespolicy

> **Uppdatering 2026-12-09:** projektet har bytt namn till Skillverket. Avsnittet nedan beskriver läget före namnbytet och lämnas oförändrat som underlag.

- **Namnkrock med ett statligt regeringsuppdrag** [V]:
  - Regeringen gav 2026-01-08 (publicerat 2026-01-26, Fi2026/00018) Försäkringskassan och Skatteverket i uppdrag att "etablera en AI-verkstad för den offentliga förvaltningen". En AI-verkstad i begränsad skala skulle tas i bruk senast 1 juli 2026, och uppdraget ska redovisas senast 13 januari 2027 [K30].
  - Skatteverket skriver: "AI-verkstaden etableras stegvis och ska vara fullt utbyggd till år 2030" (nyhet 2026-07-01) [K31].
  - Verksamheten har webbplatserna **aiverkstaden.ai** och **aiverkstaden.se** med rubriken "Välkommen till AI-verkstaden" och en egen logotyp. Målgruppen är "statliga myndigheter, kommuner och regioner" [K32][K33]. Försäkringskassan har en sida om "AI-verkstaden för det offentliga Sverige" [K34].
  - Föregående utredningsuppdrag kom i juli 2025 [K35].
- **Fler som använder namnet:** GitHub-repot `teknikpraktik/ai-verkstaden` (laborationer för gymnasiekursen AI 1) [K36]. [V enligt sökresultat]
- **Varumärkesregistrering:** Ingen träff i sökningen. PRV:s Svensk varumärkesdatabas och EUIPO har **inte** kontrollerats [K37]. [O]
- [T] Konsekvenser:
  - Det statliga initiativet har samma namn och samma målgrupp, alltså svensk offentlig sektor, och har funnits offentligt sedan 2025–2026. Det ger en uppenbar risk för förväxling.
  - Det finns också en risk att AI-verkstaden uppfattas som en del av eller godkänd av det statliga uppdraget. `docs/villkor.md` säger redan att projektet är självständigt.
  - Ett namnbyte, eller samordning med Försäkringskassan och Skatteverket, bör övervägas innan projektet publiceras. Oberoende av licensval skulle ett namnbyte påverka `registry/project.yaml`, M365-manifesten och alla genererade paket.
  - Kolada och SCB förbjuder dessutom att tjänster framställs som "officiellt samarbete" eller "partnerskap" med dem (se avsnitt 7).
- **Varumärkespolicy brukar ingå:**
  - Apache-2.0 §6, EUPL art. 5 och CC BY 4.0 §2(b)(2) ger alla uttryckligen **ingen** varumärkesrätt [V][K18][K14][K21]. Namnet skyddas alltså inte av licensen.
  - Större öppna projekt har ofta en separat varumärkespolicy, till exempel Apache Software Foundation [K38]. [V att policysidan finns. [T] Att detta är vanligt är en bedömning.]
  - Digg:s riktlinjer och checklistor tar inte upp varumärken [V][K6].

## 7. Data: SCB, Kolada och Microsofts scheman

- **SCB, öppna data:** "Vi använder licensen CC0 för dessa data". Det finns inget krav på källangivelse, men SCB rekommenderar "Källa: SCB" [V][K39]. Enligt sammanfattningen av samma sida ska man inte ange SCB som källa för egen bearbetning, och API:t får inte presenteras som officiellt samarbete eller partnerskap med SCB [V][K39]. [O] Den exakta ordalydelsen för bearbetning bör läsas en gång till.
- **SCB, Digitala gränser:** CC0, med förbehållet "Gränserna är inte lämpliga för analyser" [V][K40]. [T] `shared/assets/geodata/` kan licensieras fritt, till exempel under CC0 eller samma licens som innehållet. Källangivelse och förbehållstext är frivilliga men rekommenderas, och det görs redan enligt `docs/research/svenska-geodata.md`.
- **Kolada (RKA):** Ingen CC-licens anges. Villkoren är: "Utnyttjande av data från Koladas API är avgiftsfritt och kräver inget avtal". Kommersiell användning är tillåten. Den som använder data i en tjänst ska ange "Källa: Kolada". "Gör du egna bearbetningar på vår data, får inte Kolada anges som källa". Tjänsten får inte presenteras som "officiellt samarbete" eller "partnerskap" med RKA/Kolada [V][K41].
  - [T] Galleriet kan publiceras. Projektets licens bör dock inte uppfattas som att den sätter licens på Koladas värden.
  - [T] Dashboards som har egna statusmarkeringar och mål men samtidigt skriver "Källa: Kolada (RKA)" kan krocka med regeln om egen bearbetning. En formulering som "Egen bearbetning av data från Kolada" bör övervägas. Det är en tolkning som bör stämmas av mot RKA:s villkor.
  - [T] Enskilda numeriska värden är normalt inte upphovsrättsskyddade. Sammanställningar kan dock ha katalogskydd enligt 49 § upphovsrättslagen. [O] Detta är inte verifierat i källa här.
- **Microsofts JSON-scheman:** Schemana publiceras från GitHub-repot `microsoft/json-schemas`, som har MIT-licens ("Copyright (c) Microsoft Corporation") [V][K42]. Repot `OfficeDev/microsoft-teams-app-schema` har också MIT [V][K42]. [T] Projektet checkar inte in schemafilerna utan refererar dem bara via URL, så ingen tredjepartsnotis krävs. Om de checkas in, till exempel för offlinevalidering, behövs MIT-notis i `THIRD_PARTY_NOTICES.md`.

## 8. Bidragsmodell: DCO eller CLA

- **DCO 1.1** (Linux Foundation): Bidragsgivaren intygar med `Signed-off-by` att hen har rätt att lämna bidraget under projektets licens, och godkänner att bidraget och signeringen, inklusive personuppgifter, publiceras permanent (punkt d) [V][K43].
- **Digg:s checklistor:** Bidragsgivare ska intyga sin rätt att bidra "either via a DCO … or via a CLA" (MUST) [V][K44]. Den som bidrar till ett befintligt projekt med OSI-licens "requires no CLA" [V][K6]. Digg:s projektmall använder DCO och normen "inbound=outbound" [V][K8]. Av Digg:s repositories nämner 28 kodträffar "Developer Certificate of Origin" [V][K7].
- [T] DCO är vanligt i svensk offentlig sektor, i varje fall hos Digg, och har lägre tröskel än en CLA.
  - En CLA behövs främst om förvaltaren vill kunna licensiera om koden. Det kan bli aktuellt om licensen ska ändras senare eller om en myndighet ska ta över.
  - Med DCO och inbound=outbound krävs samtycke från alla bidragsgivare för att byta licens. Det talar för att licensen bör beslutas **innan** externa bidrag tas emot.
  - DCO-signeringen publicerar namn och e-post permanent. Det bör framgå av `docs/integritet.md` och `CONTRIBUTING.md`.
  - Offentliganställda som bidrar i tjänsten behöver arbetsgivarens medgivande. Datorprogram som skapas i tjänsten tillfaller normalt arbetsgivaren [V][K1].

## 9. Jämförelse av tre tänkbara modeller

Tabellen väljer ingen modell. "Kod" avser `tooling/`, `skills/*/scripts/`, webbplatsens CSS och JS samt CI. "Innehåll" avser SKILL.md, `references/`, mallar, dokumentation, `sources/` och galleriets texter. Data (geodata, Kolada- och SCB-värden) behandlas enligt avsnitt 7 i alla tre modellerna.

| | **A: Apache-2.0 för kod, CC BY 4.0 för innehåll** | **B: EUPL-1.2 för kod, CC BY 4.0 för innehåll** | **C: MIT för kod, CC0 för innehåll** |
|---|---|---|---|
| Stöd i svensk vägledning | Digg: tillåtande licens som MIT eller Apache när både öppen och sluten vidareutveckling ska vara möjlig [K5][K6]. CC BY 4.0 för upphovsrättsskyddat material [K1]. | Digg: EUPL först när vidareutvecklingen ska förbli öppen, typiskt för plattformar [K5][K6]. CC BY 4.0 [K1]. | MIT finns i Digg:s lista [K5][K6]. Digg rekommenderar CC0 för material **utan** upphovsrättsligt skydd, och CC BY 4.0 för skyddat material [K1]. |
| Ekosystemets praxis | Samma uppdelning som Agent Skills-specifikationen. anthropics/skills har däremot Apache-2.0 för hela skillmappen (rättat 2026-12-09); jämför även knowledge-work-plugins samt majoriteten av openai/skills. Specifikationen använder samma uppdelning: Apache för kod och CC BY för dokumentation [K24]–[K27]. | Ingen av de granskade skill-katalogerna använder EUPL [K24]–[K29]. | MIT används i microsoft/skills och awesome-copilot [K29]. CC0 för SKILL.md förekommer inte bland de granskade. |
| Patent | Uttrycklig patentlicens med vedergällningsklausul [K18] | Patentlicens i art. 2, men utan vedergällningsklausul [K14] | Ingen uttrycklig patentlicens i MIT [T]. CC0 avstår uttryckligen inte från patent [K23]. |
| Copyleft | Nej | Ja, för kod, inklusive spridning som tjänst. Länkade bibliotek omfattas normalt inte [K14][K16]. | Nej |
| Att ta in externt material | Apache, MIT, BSD, CC BY och CC0 kan tas in. GPL och CC BY-SA kan inte tas in [T]. | Apache, MIT och BSD kan tas in i EUPL-kod [K16]. EUPL-kod kan inte tas in i Apache- eller MIT-projekt. Kompatibla copyleft-licenser enligt bilagan: GPL, AGPL, MPL med flera [K14]. | Bara MIT- och CC0-likvärdigt material kan tas in utan att notiskrav följer med. Apache- och CC BY-material kräver attribution som modell C annars inte har [T]. |
| Attribution och spårbarhet | Innehållet ska attribueras och ändringar anges, vilket ger spårbarhet till originalet [K21]. NOTICE-mekanism för kod [K18]. | Som A för innehållet. Källkod ska lämnas ut vid spridning [K14]. | Inget krav på erkännande för innehållet. Spårbarheten bygger på frivillighet och på en eventuell varumärkespolicy [T]. |
| Juridiskt bindande svensk text | Kod nej, innehåll ja (CC BY 4.0 finns på svenska) [K22] | Ja för både kod och innehåll [K15][K22] | Kod nej. CC0 har inte kontrollerats på svenska [O]. |
| Tröskel för kommuner och leverantörer | Låg. Leverantörer kan bygga in skript i stängda produkter. Krav på NOTICE och märkning av ändrade filer. | Högre. Den som sprider ändrade skript, eller kör dem som tjänst åt andra, ska dela källkoden under EUPL. Det kan uppfattas som hinder för inbyggnad i kommersiella M365- och Copilot-lösningar [T]. | Lägst. Nästan inga villkor. |
| Arbete i repot | Minst. Licenstexterna finns redan i `LICENSES/`, och `license: CC-BY-4.0` står redan i alla skills. Skriptfiler behöver SPDX-huvud med Apache-2.0. | `LICENSES/EUPL-1.2.txt` behöver läggas till. Skriptfiler behöver SPDX-huvud, och README, CONTRIBUTING och villkor behöver uppdateras. | Alla 95 `license:`-fält, licenstexterna och `docs/licensmodell.md` behöver ändras. |
| Särskilda risker | Att CC BY-kravet på att ange ändringar efterlevs dåligt i AI-sammanhang [T] | Att copyleftens räckvidd för skript som anropas av en AI-agent är oprövad [T]. Ovanligt i ekosystemet. | Att innehållet utan erkännandekrav lättare sprids i ändrad form utan koppling till originalet [T]. Digg:s CC0-rekommendation avser oskyddat material, inte metodtexter [K1]. |

## Källor

| Id | Källa | URL |
|---|---|---|
| K1 | Digg, Rekommendation om öppna licenser och immaterialrätt (uppdaterad 2026-05-19) | https://www.digg.se/kunskap-och-stod/oppna-och-delade-data/rekommendation-om-oppna-licenser-och-immaterialratt |
| K2 | Interoperable Europe, "Sweden refers EUPL and JLA" (2022-07-21) | https://interoperable-europe.ec.europa.eu/collection/eupl/news/sweden-refers-eupl-and-jla |
| K3 | Digg, Riktlinje för öppen programvara (2026-04-07) | https://www.digg.se/download/18.7069295d19e7ac21c04747/1780485362831/Riktlinje%20f%C3%B6r%20%C3%B6ppen%20programvara.pdf |
| K4 | Digg, Policy för öppen programvara (2026-04-07) | https://www.digg.se/download/18.7069295d19e7ac21c04746/1780485334476/Policy%20f%C3%B6r%20%C3%B6ppen%20programvara.pdf |
| K5 | Digg, Riktlinjer för utveckling och publicering av öppen programvara (2022-08-29) | https://digg.se/download/18.129a4fef1939e2e1c1f113d8/1664286148293/riktlinjer-for-utveckling-och-publicering-av-oppen-programvara.pdf |
| K6 | Digg opensource-docs, Licensing checklist | https://diggsweden.github.io/opensource-docs/en/checklists/licensing/ (källfil: github.com/diggsweden/opensource-docs, content/en/checklists/licensing.md) |
| K7 | GitHub API, organisationen diggsweden (repos och kodsökning, 2026-12-08) | https://github.com/diggsweden |
| K8 | diggsweden/open-source-project-template (README, CONTRIBUTING.md) | https://github.com/diggsweden/open-source-project-template |
| K9 | Statens inköpscentral, vägledning och villkor för programvaror och tjänster (via sökresultat) | https://www.avropa.se/globalassets/bilagor/1.-aktuella-rao/programvaror-och-tjanster/avropsstod-samtl-delomraden/vagledning-programvaror--och-tjanster.pdf |
| K10 | Websökningar 2026-12-08 efter eSam, SKR och Statskontoret med licens/öppen källkod (inga relevanta träffar) | – |
| K11 | Lag (2022:818) om den offentliga sektorns tillgängliggörande av data | https://www.riksdagen.se/sv/dokument-lagar/dokument/_sfs-2022-818 |
| K12 | Kommissionens genomförandebeslut (EU) 2017/863 | https://eur-lex.europa.eu/eli/dec_impl/2017/863/oj |
| K13 | Creative Commons, "European Commission adopts CC BY and CC0 for sharing information" (2019) | https://creativecommons.org/2019/04/02/european-commission-adopts-cc-by-and-cc0-for-sharing-information/ |
| K14 | EUPL-1.2, engelsk text (SPDX) | https://raw.githubusercontent.com/spdx/license-list-data/main/text/EUPL-1.2.txt |
| K15 | EUPL v1.2, svensk språkversion | https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/EUPL%20v1_2%20SV.txt |
| K16 | Interoperable Europe, "How to use the EUPL" | https://interoperable-europe.ec.europa.eu/collection/eupl/how-use-eupl |
| K17 | SPDX License List (fältet isOsiApproved) | https://raw.githubusercontent.com/spdx/license-list-data/main/json/licenses.json |
| K18 | Apache License 2.0 (SPDX) | https://raw.githubusercontent.com/spdx/license-list-data/main/text/Apache-2.0.txt |
| K19 | PyPI JSON API per paket | https://pypi.org/pypi/{paket}/json |
| K20 | Creative Commons FAQ | https://creativecommons.org/faq/ |
| K21 | CC BY 4.0 Legal Code (SPDX) | https://raw.githubusercontent.com/spdx/license-list-data/main/text/CC-BY-4.0.txt |
| K22 | CC BY 4.0, svensk officiell översättning | https://creativecommons.org/licenses/by/4.0/legalcode.sv |
| K23 | CC0 1.0 (SPDX) | https://raw.githubusercontent.com/spdx/license-list-data/main/text/CC0-1.0.txt |
| K24 | anthropics/skills (skills/*/LICENSE.txt, README.md) | https://github.com/anthropics/skills |
| K25 | anthropics/knowledge-work-plugins | https://github.com/anthropics/knowledge-work-plugins |
| K26 | openai/skills (skills/**/LICENSE.txt, README.md) | https://github.com/openai/skills |
| K27 | agentskills/agentskills (LICENSE, docs/LICENSE, README.md) | https://github.com/agentskills/agentskills |
| K28 | Agent Skills-specifikationen (docs/specification.mdx, publicerad på agentskills.io) | https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx |
| K29 | microsoft/skills och github/awesome-copilot (LICENSE) | https://github.com/microsoft/skills, https://github.com/github/awesome-copilot |
| K30 | Regeringen, uppdrag att etablera en AI-verkstad (Fi2026/00018) | https://regeringen.se/regeringsuppdrag/2026/01/uppdrag-till-forsakringskassan-och-skatteverket-att-etablera-en-ai-verkstad-for-den-offentliga-forvaltningen/ |
| K31 | Skatteverket, nyhet 2026-07-01 | https://www.skatteverket.se/omoss/pressochmedia/nyheter/2026/nyheter/skatteverketbyggergrundenforaianvandninginomoffentligsektor.5.3129d65419ef1497c0610c7.html |
| K32 | AI-verkstaden (statlig) | https://www.aiverkstaden.ai/ |
| K33 | AI-verkstaden (statlig) | https://aiverkstaden.se/ |
| K34 | Försäkringskassan, AI-verkstaden för det offentliga Sverige | https://www.forsakringskassan.se/myndigheter-och-samarbetspartner/samarbeten-och-samarbetspartner/ai-verkstaden-for-det-offentliga-sverige |
| K35 | Skatteverket, AI-verkstad för offentlig förvaltning (utredningsuppdraget 2025) | https://www.skatteverket.se/omoss/samverkan/samverkanmedoffentligaaktorer/aiverkstadforoffentligforvaltning.4.40cab8f8197edf03e644ef1.html |
| K36 | teknikpraktik/ai-verkstaden (enligt sökresultat) | https://github.com/teknikpraktik/ai-verkstaden |
| K37 | PRV, varumärken (databasen inte genomsökt) | https://prv.se/sv/ip-proffs/varumarke |
| K38 | Apache Software Foundation, Trademark Policy | https://www.apache.org/foundation/marks/ |
| K39 | SCB, Öppna data | https://www.scb.se/vara-tjanster/oppna-data/ |
| K40 | SCB, Digitala gränser | https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/digitala-granser/ |
| K41 | Kolada, Om API:t (villkor) | https://kolada.se/om-oss/api/ |
| K42 | microsoft/json-schemas och OfficeDev/microsoft-teams-app-schema (LICENSE, README) | https://github.com/microsoft/json-schemas |
| K43 | Developer Certificate of Origin 1.1 | https://developercertificate.org/ |
| K44 | Digg opensource-docs, Release preparation | https://github.com/diggsweden/opensource-docs/blob/main/content/en/checklists/release-preparation.md |

## Kvarstående osäkerheter

1. PRV:s och EUIPO:s varumärkesregister har inte genomsökts för "AI-verkstaden" [O].
2. Hur EUPL:s copyleft påverkar skript som körs av AI-agenter är juridiskt oprövat [T].
3. Det är oklart om Digg:s riktlinjer från 2022 formellt har upphävt genom 2026 års riktlinje [O].
4. Hur Koladas regel om egen bearbetning ska tillämpas på galleriets dashboards är en tolkning [T].
5. Ingen licensvägledning från eSam, SKR eller Statskontoret hittades [O].

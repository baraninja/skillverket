# Upstream-inventering: visuell kommunikation, grafik och kartor

**Datum:** 2026-12-08
**Förslagsfil (inte införd i registret):** `upstream-visual.json` i agentens scratchpad. Den innehåller 22 poster: 19 nya repon och 3 tillägg till redan registrerade repon (`anthropics--skills`, `github--awesome-copilot`, `kesslernity--awesome-copilot-agent-skills`).
**Status:** Preliminärt. Klassningen `ateranvandbar-efter-anpassning` gäller först efter att skillverket-license-reviewer och skillverket-security-reviewer har granskat materialet.

**Omfång:** infografik, illustration, diagram, kartor/GIS, avancerad datavisualisering, instrumentpaneler (dashboards), scrollberättelser, visuell tillgänglighet, visuell granskning och distribution av skills i organisationer. Repon för PowerPoint, Excel och Word ingår inte, eftersom en annan inventering täcker dem.

## 1. Metod

- Arbetssättet följer `skillverket-upstream-scout` och `skillverket-license-reviewer`. Allt hämtades via `gh api`: metadata, HEAD-SHA, rekursivt filträd, licensfil och innehåll. Inget har klonats, installerats eller körts.
- Sex repon var förutbestämda. Övriga kandidater kom fram genom `gh search repos`, `gh search code --filename SKILL.md` och webbsökning. Sökorden var bland annat choropleth, mapclassify, colorbrewer, vega-lite, observable plot, echarts, scrollytelling, infographic, excalidraw, d2lang, d3-geo, maplibre, Gantt och plotly dashboard.
- Kodsökningen avbröts av GitHubs gräns på 10 anrop per minut. Sökningarna på graphviz, wcag contrast, colorblind, alt text, service blueprint och isometric gav därför inga resultat och bör göras om.
- Varje fynd är märkt med hur långt verifieringen gick:
  - **Läst:** innehållet har lästs.
  - **Delvis läst:** vissa rader eller avsnitt har lästs.
  - **Trädverifierad:** filen finns i filträdet men har inte lästs.
- Allt externt innehåll har behandlats som opålitlig data. Sökningen efter injektionsfraser (”ignore previous”, ”do not tell the user”, `curl -fsSL`, `base64 -d`) gav inga träffar i de lästa filerna.

## 2. Översikt

| Repo | HEAD | Licens (SPDX) | Skills | Klass | Viktigast för |
|---|---|---|---|---|---|
| cathrynlavery/diagram-design | 6b8ce86 | MIT (fil) | 1 (+11 skript) | återanv. efter anpassning | visuella-diagram, visuell-granskning |
| K-Dense-AI/scientific-agent-skills | 06ce43d | MIT (fil); licens per skill varierar | 177 | återanv. efter anpassning | avancerad-datavisualisering, kartvisualisering |
| aref-vc/tufte-claude-skill | a145acf | MIT (fil) | 1 | återanv. efter anpassning | avancerad-datavisualisering, dashboarddesign |
| glebis/humane-agentic-design | 37bf479 | MIT (fil) | 21 | återanv. efter anpassning | datadriven-berattelse (scroll) |
| JimLiu/baoyu-skills | bf1ff07 | MIT (fil) | 23 | metodreferens | infografik, illustration, visuella-diagram |
| QinghongLin/data2story-skill | 63a55c1 | MIT (fil) | 39 | metodreferens | datadriven-berattelse |
| daymade/claude-code-skills | db69cb3 | MIT (fil) | 130 | metodreferens | avancerad-datavisualisering, visuell-granskning |
| fourleaf13-hue/decision-first-dashboard | 0bd3bb7 | MIT (fil) | 1 | metodreferens | dashboarddesign |
| Klimabevaegelsen/landbruget.dk | 0f76b90 | MIT (fil) | 37 | metodreferens | avancerad-datavisualisering (nordiskt exempel) |
| pbakaus/impeccable | 7c25e4f | Apache-2.0 (fil) | 27 (speglingar) | metodreferens | visuell-granskning, grafisk-profil |
| geekplux/markvis | fd13ec9 | MIT (fil) | 1 | teknisk ref. | diagram som text, reservläge med tabell |
| eurostat/gridviz | e828485 | EUPL-1.2 (fil) | 1 | teknisk ref. | kartvisualisering (rutnätsdata) |
| dbt-labs/dbt-charts | f65f197 | Apache-2.0 (api) | 18 | teknisk ref. | dashboarddesign som kod |
| GeoDaCenter/geoda | d9dbc8b | GPL-3.0 (api) | 1 | teknisk ref. | rumslig statistik |
| best-practice-and-impact/afcharts-py | c24435b | MIT (fil) | 0 | teknisk ref. | UK GAF:s paletter, grafisk-profil |
| vercel-labs/skills | 1c51a11 | MIT (fil) | 5 | teknisk ref. | organisationsdistribution (låsfil) |
| anthropics/claude-plugins-official | c089d18 | Apache-2.0 (fil) | 62 | teknisk ref. | pluginformat, marknadsplats |
| NTCoding/claude-skillz | 21c6101 | **ingen** | 22 | ej tillåten licens | – |
| robonuggets/excalidraw-skill | 86a9ff1 | **ingen** | 1 | ej tillåten licens | – |
| *tillägg:* anthropics/skills | c82f95b | Apache-2.0 per mapp | +6 | se nedan | grafisk-profil, dashboarddesign |
| *tillägg:* github/awesome-copilot | ddc1b0b | MIT | +9 | teknisk ref. | visuella-diagram (draw.io, Excalidraw) |
| *tillägg:* kesslernity/awesome-copilot-agent-skills | 54c75fc | CC-BY-SA-4.0 | +4 | metodreferens | dashboard, tillgänglighet, grafisk profil |

## 3. Fynd per repo

### cathrynlavery/diagram-design (MIT) – bästa källan för diagram

Skillen har 54 diagramtyper. De som är mest relevanta för offentlig sektor är organisationsschema, simbanor, tjänsteblueprint, kundresa, Gantt, nätverksplan, tidslinje, fiskben, procedurschema och Sankey.

Arbetssättet går i fem steg:
1. Välj ett semantiskt mönster och sedan diagramtyp.
2. Kontrollera mot en komplexitetsbudget: högst 9 noder, 12 pilar och 2 accentfärger. Blir det mer, dela upp i översikt och detalj.
3. Följ sex obligatoriska regler för kopplingar:
   - bara räta vinklar
   - 6–10 px avstånd mellan etikett och linje
   - inga överlappande linjer
   - separata anslutningspunkter på samma kant, beräknade som `L·k/(N+1)`
   - ingen linje som passerar bakom en nod den inte ansluter till
   - masken ritas före noden
4. Kör statiska kontroller med `self_check.py` och `verify_geometry.py`. Fynden anges i pixlar tillsammans med en åtgärd.
5. Rendera till PNG i skala 1, titta på bilden och lista minst en defekt.

Tillgänglighetskontraktet för SVG kräver `role="img"`, `aria-labelledby` och `<title>` först, med unika id:n.

Import från draw.io, Mermaid, Excalidraw och PlantUML sker genom att innehållet extraheras och ritas om. Källans koordinater och färger kastas, och etiketter i källan behandlas uttryckligen som opålitlig data.

Risker:
- Mallarna länkar Google Fonts, vilket ger nätverksanrop. Byt till systemtypsnitt eller organisationens egna typsnitt.
- `report_issue.py` kan skicka ärenden automatiskt till GitHub om `DIAGRAM_DESIGN_AUTO_REPORT=1` är satt. Ta bort skriptet.
- Tredjepartsikoner inkluderar varumärkeslogotyper (Simple Icons, CC0). Varumärkesrätten gäller ändå.

### K-Dense-AI/scientific-agent-skills (MIT, licens per skill varierar)

- **scientific-visualization** (läst) har strikta regler för ärliga figurer:
  - Hitta aldrig på eller förstärk data.
  - Ange typ av osäkerhetsintervall och n.
  - Skilj saknat, noll, censurerat och exkluderat.
  - Skala yta, inte radie.
  - Förklara logaritmiska axlar.
  - Undvik dubbla axlar.
  - Följ WCAG 2.2: 4.5:1 för text och 3:1 för grafiska objekt, och färg får aldrig vara enda signalen.
  - Interaktivitet ersätter inte alt-text, tabell eller statisk version.

  Skillen exporterar också ett proveniensmanifest (rådata, transformationer, osäkerhet, hantering av saknade data). Den bör anpassas för avancerad-datavisualisering och visuell-granskning.
- **geopandas** och `references/visualization.md` (lästa) behandlar kartan som en analysprodukt. Det innebär att nämnaren redovisas, att klassning sker med mapclassify (kvantiler, lika intervall eller naturliga brytpunkter, med kända svagheter), och att `missing_kwds` används så att saknade områden inte ser ut som bakgrund eller vatten. `sensitive_coordinates_checklist.py` är en publiceringsgrind för exakta punkter, adresser och rörelsemönster.
- **Bild-AI-skills** (infographics, scientific-schematics, generate-image) kräver OpenRouter och betaltjänster, och en modell bedömer kvaliteten. De är olämpliga.
- **Licensfällor:** `matplotlib` och `networkx` anger bibliotekets licens i stället för skillens. `markdown-mermaid-writing` är Apache-2.0 och har en annan upphovsperson.

### aref-vc/tufte-claude-skill (MIT)

Kompakt och väl ordnad: tio principer, diagramval, kill-list, keep-list, 20 kontrollpunkter och förinställningar för HTML/SVG och React. Före- och efterbilder finns i `assets/`.

Tre punkter behöver justeras för offentlig sektor:
- Regeln ”inga förklaringar (legends)” fungerar bara när direkta etiketter är möjliga.
- En ensam röd accentfärg måste kompletteras med form eller etikett för att fungera för färgblinda.
- Alt-text, datatabell och DOS-lagen saknas helt och måste läggas till.

### glebis/humane-agentic-design: narrative-scrollytelling (MIT)

Grundprincipen är att berättelsen är ett dokument innan den blir koreografi.
- Ordningen i `steps[]` är både DOM-ordning och läsordning.
- Vanlig scrollning får aldrig kapas.
- Snap-scroll är avstängt som standard.
- Reducerad rörelse tar bort parallax.
- Reservlägen krävs för avstängt JavaScript, reducerad rörelse, tangentbord och pekskärm.
- Drivmekanismen väljs efter behov: diskret, vyprogression eller scrollprogression.

Detta är den bästa förlagan för scrolldelen av datadriven-berattelse.

### JimLiu/baoyu-skills (MIT): metodreferens

`baoyu-infographic` har ett bra analysramverk:
- innehållstyp kopplas till layout
- 1–3 lärandemål
- komplexitetsnivåer
- datapunkter återges ordagrant
- promptfilen sparas som reproducerbarhetsunderlag
- bekräftelsegrind
- förbud mot att lappa text i den genererade bitmappen

Allt bygger dock på extern bild-AI. Med 11 kommersiella API:er blir svensk text och siffror opålitliga, och data skickas till tredje land. `baoyu-danger-gemini-web` använder ett bakvägsutvecklat (reverse-engineered) Gemini-gränssnitt och är olämplig. `baoyu-diagram` med CSS-variabeltema och temafiler i JSON kan anpassas för grafisk-profil och visuella-diagram.

### QinghongLin/data2story-skill (MIT)

Skillen är en rollkedja: detektiv → analytiker → redaktör → designer → programmerare → granskare → inspektör. Varje mening i HTML-sidan har en ID-kedja tillbaka till beräkningskoden (det_/ana_/edt_/des_). Inspektören kontrollerar spårbarheten mening för mening.

Spårbarheten passar mycket bra för myndighetspublicering. Kravet att alla fem mediekanaler ska användas, inklusive video och musik via OpenRouter, passar inte. `dataviz-craft` beskriver avsikt → diagramtyp med hänvisning till FT Visual Vocabulary, Cleveland–McGill och BBC bbplot, med omskrivna principer. Granskaren analyserar bara källkoden utan att rendera, vilket är för svagt som visuell-granskning.

### daymade/claude-code-skills (MIT, kinesiska)

`data-visualization-discipline` har den bäst genomtänkta regelarkitekturen i inventeringen:
- Reglerna ordnas efter när de behövs, inte efter tema: avsikt → validera data → välj form → kodning → leveransgrind.
- Leveransgrinden har 5–9 punkter, enligt Gawandes forskning om checklistor.
- En metaregel styr tillägg: varje ny regel ska fångas av en kontrollpunkt, och det kontrolleras med grep och synonymer.

`frontend-visual-qa` är en teknisk referens för renderingsbaserad granskning:
- En skärmbild räknas som evidens först när den har öppnats och granskats.
- Påstådd klippning prövas mot DOM-geometri.
- Systemet väntar in typsnitt och animering innan bilden tas.
- Det kontrollerar ”tyst försämring”: typsnitt som deklarerats men aldrig levereras, och CSS-klasser som inte matchar något.

### fourleaf13-hue/decision-first-dashboard (MIT)

Skillen bygger på grindar:
1. **Worthiness gate:** behövs en instrumentpanel alls?
2. **Decision Brief:** beslut och åtgärd måste bekräftas innan något ritas.
3. **Metric Routing:** varje mätvärde dirigeras till en semantisk nod (MetricCluster, Trend, Distribution, Breakdown, Ranking, Relationship, ExceptionList eller Drilldown).

Ett mätvärde får plats i första vyn bara om det kan ändra ett beslut, utlösa en åtgärd eller lyfta fram ett undantag. Radar kräver jämförbara dimensioner. Kompilatorpipelinen är för tung att ta in, men principerna bör återskapas självständigt.

### Övriga

- **eurostat/gridviz (EUPL-1.2):** Eurostats officiella bibliotek för rutnätsdata, med en skill. Relevant för SCB:s befolkningsrutor. Koordinaterna måste ligga i rutnätets egen CRS (EPSG:3035), och för svenska data behövs även SWEREF 99 TM. Copyleft: använd biblioteket som beroende, kopiera ingen text.
- **geekplux/markvis (MIT):** Tabellen är källan och visas som reserv där diagram inte kan ritas. Felkoderna gör att N/A aldrig blir noll. Det är en bra princip för tillgänglighet och redigerbarhet.
- **Klimabevaegelsen/landbruget.dk (MIT, dansk ideell organisation):** `data-viz` förenar Tufte, datajournalistik och tillgänglighet. Repot har kopior av impeccable-skills med oklart ursprung.
- **pbakaus/impeccable (Apache-2.0):** Designvokabulär och kritikmatris. Hookar kör en detektor automatiskt efter ändringar i UI-filer och måste granskas före aktivering.
- **dbt-labs/dbt-charts (Apache-2.0):** Instrumentpaneler som deklarativ YAML ovanpå SQL. Egna SVG-mallar kontrolleras av motorn.
- **GeoDaCenter/geoda (GPL-3.0):** Rumslig statistik (LISA, Moran's I, utjämning av andelar) via lokal MCP. Används som verktyg, inte som text.
- **anthropics/skills (tillägg):**
  - `frontend-design` (Apache-2.0) har en användbar lista över typiska AI-standardmönster och en designplan med 4–6 hex-värden som granskas mot beställningen.
  - `theme-factory` och `brand-guidelines` visar mönstret ”profil som skill”, men innehållet är Anthropics.
  - `web-artifacts-builder` installerar ett hundratal npm-paket och innehåller en tar.gz-fil som inte har granskats.
- **github/awesome-copilot (tillägg):**
  - draw.io- och Excalidraw-generatorer med mallar och valideringsskript, användbara när organisationen redan använder draw.io.
  - Power BI-rådgivning med generisk metod.
  - `web-design-reviewer` kör Playwright MCP i en version som inte är fastlåst.
  - `anti-ui-slop` är reklam för en kommersiell tjänst.
- **kesslernity (tillägg, CC-BY-SA-4.0):**
  - `project-dashboard-builder`: statisk HTML-instrumentpanel helt utan skript och länkar.
  - `document-accessibility-check`: fynd med allvarlighetsgrad och en lista över ”kontroller som inte gjorts här”.
  - `branded-deck-builder`: matris för varumärkesefterlevnad med PASS, FIXED och MANUAL CHECK.

  ShareAlike: används bara som metodreferens.

## 4. Tekniker värda att återskapa självständigt

Dessa beskrivs som metoder. De skrivs om från grunden och kopieras inte.

1. **SVG med viewBox på 4px-rutnät och mätning av textbredd.** Uppskatta textbredden med teckenbredd × antal tecken och en faktor per typsnitt. För svenska, räkna med marginal för å, ä och ö samt långa sammansättningar (till exempel 0,6 em för proportionella typsnitt). Gör boxbredden till en funktion av den längsta etiketten, och ge förklaringsremsan ungefär 60 px extra höjd i viewBox.
2. **Geometrikontroll i målarordning.** Tolka `rect`, `path` och `line`. Kontrollera att:
   - inga noder överlappar
   - etikettmasker inte täcks av noder som ritas senare
   - inga sneda segment förekommer
   - anslutningspunkter ligger minst 12 px isär
   - innehållet ryms inom viewBox

   Rapportera varje fynd med etikettnamn, mätt avstånd och åtgärd.
3. **Rendera med headless Chromium och kontrollera DOM-boxar.** Använd `getBoundingClientRect` för textnoder och jämför med föräldrars klippning och `scrollWidth > clientWidth`. Vänta på `document.fonts.ready`. Ta skärmbilden i skala 1 och låt modellen titta på bilden och lista minst en defekt. Prova påstådda fel mot DOM-geometrin.
4. **Kontrast och färgseende.** Beräkna WCAG-kontrast med relativ luminans: 4.5:1 för text och 3:1 för grafiska objekt mot angränsande färger. Simulera protanopi, deuteranopi och tritanopi (Machado 2009 eller Brettel) och kontrollera minsta ΔE2000 mellan serier. Kräv alltid en andra visuell signal (form, mönster eller direkt etikett).
5. **Klassning för koropletkartor.** Välj mellan kvantiler (lika många områden per klass, men nästan lika värden kan hamna i olika klasser), lika intervall (lätt att tolka, men klasserna kan bli glesa), naturliga brytpunkter enligt Jenks/Fisher (anpassade efter data men svåra att jämföra över tid) och manuella gränser (för policytrösklar). Redovisa alltid valet. Normalisera med en nämnare och visa aldrig råa antal över ytor av olika storlek. Ge sekretessmarkerade och saknade värden en egen stil.
6. **Små tal och sekretess i kartor.** Undertryck eller slå ihop små områden, generalisera punkter till rutor (SCB:s 250 m och 1 km) och kontrollera kvarvarande möjlighet att identifiera personer innan publicering.
7. **Proveniensmanifest per figur.** Ange rådatakälla, transformationer, osäkerhet med typ och n, hantering av saknade data, version och checksumma.
8. **Spårbarhet från mening till evidens i datadrivna berättelser.** Ge varje påstående i texten ett `data-*`-id som pekar på en beräkning.
9. **Tabell som reserv.** Varje diagram ska ha en tillgänglig tabell med samma data, och N/A blir aldrig noll.
10. **Grind för instrumentpaneler.** Behövs instrumentpanelen? Vilket beslut och vilken åtgärd gäller? Därefter dirigeras varje mätvärde till en semantisk nodtyp, och första vyn får bara visa det som kan ändra ett beslut.
11. **Tema som tokenfil.** Lägg den grafiska profilen i JSON eller CSS-variabler (paper, ink, muted, accent, link samt dataskalor). Varje diagram läser profilen, och en kontroll varnar för hårdkodade färger.
12. **Scrollberättelse med kanonisk DOM-ordning.** Styr med IntersectionObserver, använd `prefers-reduced-motion`, ha ingen snap-scroll som standard och hoppa-över-länkar.
13. **Import genom omritning.** Extrahera noder, kanter och behållare från Mermaid, draw.io eller Excalidraw, rita om enligt den egna stilen och redovisa vad som slagits ihop eller tagits bort.

## 5. Licensavvägningar

- **Kan bearbetas med attribution:** MIT (diagram-design, K-Dense med kontroll per skill, tufte, humane-agentic-design, baoyu, data2story, daymade, decision-first-dashboard, markvis, afcharts-py, vercel-labs/skills) och Apache-2.0 (anthropics/skills per mapp, impeccable, dbt-charts). För Apache-2.0 krävs ändringsmärkning och NOTICE.
- **Copyleft:** CC-BY-SA-4.0 (kesslernity) och EUPL-1.2 (gridviz) kan inte blandas in i CC BY 4.0-skills, och GPL-3.0 (GeoDa) gäller kod. Använd dem som metodreferens eller beroende.
- **Ingen licens:** NTCoding och robonuggets. Får inte användas som text, bara som idé.
- **Tredjepartsmaterial i MIT-repon:** OFL-typsnitt (canvas-design, diagram-design) och varumärkeslogotyper (Simple Icons). Ta inte med logotyper i Skillverkets paket.
- **Licensen för webbtext från myndigheter är inte verifierad:**
  - **UK Government Analysis Function** (diagramriktlinjer, färgpaletter och checklista på analysisfunction.civilservice.gov.uk): troligen Open Government Licence v3, som är förenlig med CC BY. Måste verifieras på sidan.
  - **GOV.UK Design System** (`alphagov/govuk-frontend`, `alphagov/govuk-design-system`): MIT för koden, enligt API.
  - **ONS Design System** (`ONSdigital/design-system`): MIT för koden, enligt API.
  - **NHS.UK frontend** (`nhsuk/nhsuk-frontend`): MIT för koden, enligt API.
  - **Urban Institute graphics-styleguide:** Apache-2.0.
  - **Svenskt material:** Digg har ett React-bibliotek på npm (`@digg/design-system`, äldre och arkiverat på npm). Inget repo för designsystem hittades i GitHub-organisationen `diggsweden`, och licensen är okontrollerad. Skatteverkets publika repon saknar designsystem. Regionernas och kommunernas grafiska profiler är i regel inte öppet licensierade.

  Svenskt material klassas därför som `otillrackligt-verifierad`. Skills kan hänvisa till det men ska inte kopiera det. Organisationens egen profil laddas in som användarens indata.
- **Författningar är fria** enligt 1 kap. 9 § upphovsrättslagen: DOS-lagen (2018:1937) och föreskrifterna MDFFS 2019:2. Standarden EN 301 549 och WCAG 2.2 (W3C Document License) refereras, och normtexten kopieras inte.

## 6. Organisationsdistribution av skills

- **Claude Team och Enterprise:** Administratören provisionerar skills under Organization settings > Plugins & skills, antingen för hela organisationen eller för en grupp genom att paketera dem i en plugin (Enterprise). Användare kan stänga av provisionerade skills för egen del men inte ta bort dem. Det finns ett granskningsläge där en ägare godkänner inskickade skills. Delning med hela organisationen saknar godkännandesteg och bör därför vara avstängd. Det finns automatisk säkerhetsskanning (Enterprise) och en inventarieflik. Kod- och filkörning måste vara påslagen. Källor: support.claude.com, artikel 13119606, och claude.com/blog/organization-skills-and-directory, kontrollerade 2026-12-08. Menyvägarna kan ändras.
- **vercel-labs/skills (`npx skills`):** Låsfilen `skills-lock.json` version 2 har `computedHash` och fastlåst commit. `install --frozen-lockfile` ger reproducerbar spridning. Telemetri är på som standard och stängs av med `DISABLE_TELEMETRY=1` eller `DO_NOT_TRACK=1`.
- **anthropics/claude-plugins-official:** Pluginformat med `marketplace.json`. Tredjepartsplugins flyttas till claude.ai/directory.
- **Aggregatorer:** majiayu000/claude-skill-registry och andra speglar tusentals skills utan att proveniens eller licens kan spåras. De ska inte användas som källa.
- **Rekommendation:** Skillverkets byggsteg bör kunna exportera en plugin för Claude-administration och en låsfil i `npx skills`-format med SHA och innehållshash. Till det hör en kort administratörsguide för myndigheter: granskningsläge på, organisationsdelning av, skanning på och telemetri av.

## 7. Rekommendationer per planerad skill

| Planerad skill | Huvudkällor | Relation | Kommentar |
|---|---|---|---|
| **visuella-diagram** | diagram-design; baoyu-diagram; awesome-copilot draw-io och excalidraw; markdown-mermaid-writing | **adapted** (diagram-design, MIT) + technical-reference | Ta typval, komplexitetsbudget, kopplingsregler, SVG-kontrakt och omritningsimport. Byt till svenska exempel (beslutsprocess, organisationsschema, tjänsteblueprint för e-tjänst) och lokala typsnitt. Ta bort report_issue. |
| **infografik** | baoyu-infographic; K-Dense infographics; tufte | **method-reference** | Självständig skill som bygger SVG/HTML med kod i stället för bild-AI. Ta ordagrann data, lärandemål, layoutkatalog och bekräftelsegrind från baoyu. Lägg till alt-text och tabellreserv. Bild-AI får vara ett frivilligt läge med varning om dataskydd och textfel. |
| **illustration** | baoyu-article-illustrator och cover-image; canvas-design | **inspiration** | Briefstruktur (typ, stil, palett, stämning, var bilder behövs), upphovsrättsvarning och krav på alt-text. Ingen egen bildgenerering. |
| **kartvisualisering** | K-Dense geopandas (visualization.md, sensitive_coordinates); gridviz; GeoDa | **adapted** (geopandas-delarna, MIT) + technical-reference | Lägg till SWEREF 99 TM och RT90, SCB:s rutor och regionindelningar, statistiksekretess, klassningsval och saknade värden. |
| **avancerad-datavisualisering** | scientific-visualization; dataviz-craft; data-visualization-discipline; tufte; landbruget data-viz | **adapted** (scientific-visualization, MIT) + method-reference | Kodningsregler, osäkerhet, saknade data, proveniensmanifest och fasvis regelstruktur. Anpassa till SCB:s och UK GAF:s praxis. |
| **dashboarddesign** | decision-first-dashboard; kesslernity project-dashboard-builder; power-bi-report-design-consultation; tufte | **method-reference** | Grind för behov, beslutsunderlag och dirigering av mätvärden. Statisk offlineversion som standard. Kopplas till indikatorutveckling. |
| **datadriven-berattelse** | narrative-scrollytelling; data2story | **adapted** (scrollytelling, MIT) + method-reference (data2story) | Kanonisk dokumentordning och reservlägen, spårbarhet från mening till evidens, inga krav på video eller ljud. Klarspråk. |
| **grafisk-profil** | baoyu-diagram-teman; diagram-design style-guide och onboarding; kesslernity branded-deck-builder; afcharts-py; frontend-design | **method-reference** + technical-reference | Profil som tokenfil med kontrastkontroll av paletten och efterlevnadsmatris (PASS/FIXED/MANUAL). Användarens egen profil är indata; Skillverket levererar ingen myndighetsprofil. |
| **visuell-granskning** | diagram-design verify_geometry och self_check; daymade frontend-visual-qa; scientific-visualization palette_audit; kesslernity document-accessibility-check; impeccable audit | **technical-reference** + method-reference | Egna Apache-2.0-skript: geometrikontroll av SVG, kontroll av DOM-boxar i headless Chromium, kontrast och färgseende, alt-text och tabell. Fynd med åtgärd och allvarlighetsgrad, en lista över kontroller som inte gjorts, och skillen påstår aldrig att något uppfyller kraven. |

## 8. Öppna frågor och nästa steg

1. Licensgranska `skills/diagram-design` och `skills/scientific-visualization` och `skills/geopandas` (inklusive frontmatter-licens) innan de bearbetas.
2. Säkerhetsgranska skripten som ska stå som förlaga: `verify_geometry.py`, `self_check.py`, `export_png.py` och `palette_audit.py`. Läs dem i sin helhet.
3. Gör om de kodsökningar som stoppades av gränsen på 10 anrop per minut: graphviz, wcag contrast, colorblind, alt text, service blueprint, isometric, org chart och kepler.gl.
4. Verifiera licensen för UK Analysis Functions webbtext och fråga Digg om licens och källkod för Designsystem för Sverige.
5. Ta beslut om bild-AI i infografik och illustration ska vara tillåten alls, med hänsyn till dataskydd, tredjelandsöverföring och textfel.

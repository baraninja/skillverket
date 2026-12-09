# Slutrapport fas 2: visuell kommunikation, Office-skills och organisationsdistribution

Datum: 2026-12-08. Gren: `fas2-visuell`. Inget är publicerat, driftsatt eller installerat i någon organisation.

## 1. Skillnad mot utgångsläget (gapanalys)

| Område | Före fas 2 | Efter fas 2 |
|---|---|---|
| Visuella skills | Fyra metodskills (statistikvisualisering, processkartläggning och liknande) som gav råd men inte producerade några filer | Tolv produktionsskills i den nya kategorin *Visuell kommunikation och design*. De skapar redigerbara pptx-, docx-, xlsx-, SVG-, HTML-, drawio- och Mermaid-filer, med granskning |
| Plattformar | En SKILL.md till alla plattformar. M365-exporten underkände olämpliga filtyper | Plattformsutgåvor per grupp (`cli`, `m365`) med plattformsblock, `platforms/`-mappar och delade filer. Gränserna tillämpas vid export (ADR-0008) |
| Office | Inget stöd | Funktionsnivå per miljö (Chat, agent, Cowork, PowerPoint, Excel, Word). Office-taggar i M365-utgåvan. Avsnitt för varje app i skillsen. Research om vad Copilot faktiskt kan (`docs/research/office-copilot.md`) |
| Distribution | Personliga zip-filer och plugins | Dessutom 29 organisationspaket i tre former: Agent Builder, deklarativ agent och plugin-app. Alla kontrolleras mot Microsofts scheman |
| Distributionsmetadata | Plattformsstatus | Åtta distributionsformer med installationsnivå, administratörskrav, licens, kostnad och behörigheter (`registry/platform-profiles.yaml`). Externa integrationer per skill (`integrations`) |
| Geodata | Saknades | SCB:s kommun- och länsgränser (CC0), LA-regioner, kodlista med Kolada-id och indelningsändringar sedan 1992 |
| Designkärna | Saknades | `shared/scripts/skillverket_design.py`: nio designuttryck, färgskalor, WCAG-kontrast, simulering av nedsatt färgseende, grid, textmått och svensk sifferformatering. `skillverket_ritning.py`: ritscen för SVG, PPTX och draw.io. `pptx_forhandsvisning.py`: förhandsrenderare för pptx |
| Marknadsplats | Katalog med filter för kategori och plattform | Galleri med 47 verkliga resultat, filter för format, Office-program, installationsform och "kräver ingen administratör", en IT-sida, samt tabeller för miljöer och distribution på varje skills sida |
| Utvärdering | Textbaserade jämförelser | Dessutom körs alla demos som produktionstester (47 st), granskningsskript, rendering och rubrik för visuell kvalitet (`docs/testmetodik.md`), och jämförelse mellan CLI- och M365-utgåvan (`skill-m365`) |

## 2. Återanvända komponenter

- **Bygg-, validerings-, säkerhets- och kvalitetssystemet från fas 1.** Det är utökat, inte ersatt. Inga parallella register har skapats.
- **Taxonomi, metadataschema, källregistret (`sources/`), verktygslådor och roadmap.** De är utökade.
- **Utvärderingsramverket (`skillverket eval`).** Det har fått villkoren `skill-m365` och `skill-refs-m365`.
- **Befintliga metodskills.** De är kopplade till produktionsskillsen genom `related` och avsnittet *Visuell produktion*: statistikvisualisering, processkartläggning, kommunanalys, rapportskrivning, tillgänglighetsgranskning, svenska datakällor, workshopdesign, intressentanalys, projektplanering och verksamhetsuppföljning.

## 3. Nya och förbättrade skills

| Skill | Producerar | Höjdpunkter |
|---|---|---|
| `presentationsdesign` | pptx | 17 layouter, native-diagram med alt-text, talaranteckningar, klickbar agenda och rörelse som kan stängas av. Markdown kan omvandlas till en specifikation |
| `presentationsforbattring` | rapport och pptx | Prioriterad analys (P1–P3). Säkra automatiska rättningar till en ny fil, med ändringslogg |
| `webbpresentation` | html | Fristående bildspel med presentatörsvy och översikt, samt ett läge för scrollytelling |
| `infografik` | svg, pptx | 13 modultyper på ett 12-kolumnsgrid, piktogram, isometriska figurer och 45 egenritade ikoner. Kräver en källa |
| `visuella-diagram` | svg, drawio, mmd, pptx | 13 diagramtyper: simbana, tjänstekarta, Gantt, organisationsschema, RACI med kontroll, orsakssamband och fler. Kopplingar som följer formerna i pptx |
| `kartvisualisering` | svg, html, png | Kodmatchning (tappade nollor, Kolada, gamla koder). Exakt Jenks-indelning. Inzoomningar för storstäderna. Skyddade värden. Små multiplar, symbol- och flödeskartor. Integritetsgranskning |
| `avancerade-diagram` | svg, html, png, pdf | 14 typer, bland annat sankey, treemap, befolkningspyramid och osäkerhetsband. Interaktiv HTML med tangentbordsstyrning och datatabell |
| `dashboarddesign` | html | Filter, statusrutor, jämförelser, sparklines, avsnitt om datakvalitet, CSV-export och utskrift |
| `dokumentdesign` | docx | Formatmallar, innehållsförteckning, faktarutor, diagram med alt-text och profil till Office-temat. Granskningsskript |
| `excel-rapport` | xlsx | Formler, villkorsstyrd formatering, listval, sex diagramtyper och alt-text. Granskningsskript |
| `grafisk-profil` | json, pptx, docx, css, mplstyle | Profilmall, validering, export till alla format och profilkontroll |
| `visuell-granskning` | json, md, html | Kontrollerar geometri, typografi, kontrast, alt-text, läsordning, vilseledande diagram och siffror mot underlag. Granskar SVG och pptx |

Totalt 162 nya testfall och 47 demos med data från SCB och Kolada, eller med fiktiva exempel som är tydligt märkta. Tio befintliga skills har uppdaterats till version 0.1.1 och fem förvaltningsskills till version 0.2.0.

## 4. Plattformsutgåvor

- **CLI-utgåvan** (Claude Code, Codex, Gemini CLI): alla 95 skills, 24 plugins.
- **M365-utgåvan:** alla 95 skills, 0 med varningar. SVG, PNG och andra otillåtna filtyper utesluts automatiskt. Valideringen underkänner M365-text som hänvisar till uteslutna filer. Plattformsspecifika referenser finns för Copilot i PowerPoint, Excel och Word.
- **Funktionsnivåer per miljö** visas i `docs/kompatibilitet.md` och på varje skills sida. Exempel: `presentationsdesign` ligger på nivån *full* i CLI, *skript* i Chat, agent och Cowork, *instruktion* i PowerPoint och *råd* i begränsade miljöer.

## 5. Distributionsformer som faktiskt fungerar

| Form | Byggs | Kontrollerad |
|---|---|---|
| Plugins och marketplace (Claude Code, Codex) | Ja | Format verifierat i fas 1 |
| Gemini-arkiv | Ja | Strukturellt |
| Personlig M365-zip, också för PowerPoint och Excel | Ja, 95 st | Strukturellt mot dokumenterade gränser |
| Agent Builder-paket (högst 8 skills och instruktion) | 29 st | Strukturellt |
| Deklarativ agent (app-paket) | 29 st | Mot Microsofts scheman: 0 fel |
| Plugin-app-paket med `agentSkills` | 24 st | Mot Microsofts scheman: 0 fel |
| Tematiska samlingar (zip) | Ja | Strukturellt |

Ingen form är provad i en riktig Microsoft 365-tenant. Status för M365 är därför fortfarande *paketerad*.

## 6. Testresultat och visuella exempel

- `skillverket validate`: 95 skills och 337 källor, 0 fel och 0 varningar. `skillverket scan` hittar inget.
- `pytest`: 93 tester godkända. Det omfattar 47 demos som körs och vars filer öppnas med python-pptx, python-docx eller openpyxl eller tolkas som XML, HTML, JSON eller PNG, 14 enhetstester för kartskripten och 32 verktygstester.
- `skillverket m365-check`: 53 app-paket kontrollerade mot Microsofts scheman (teams 1.28 och deklarativ agent v1.9), 0 fel. Ett negativt test bekräftade att kontrollen fångar fel.
- `skillverket check-reproducible`: 335 filer med identiska kontrollsummor.
- **Galleriet:** 47 demos och 42 förhandsbilder (`website/gallery/`, webbplatsens sida *Galleri*). Jag har granskat alla bilder visuellt. Stickprov på siffror (SCB-presentationen: 34 %, 146 000, "tre gånger") stämmer mot underlaget.
- **Jämförande modellutvärdering** (`docs/testresultat/2026-12-08-visuella-skills.md`)
  - Upplägg: kartvisualisering, presentationsdesign och visuell-granskning, 42 körningar per villkor, en upprepning. Haiku är testad modell och Sonnet är blindad bedömare. Körningarna gjordes utan verktyg.
  - Andel godkända: baseline 7 %, skill 33 %, skill-m365 40 %.
  - Medelbetyg (1–5): baseline 2,7–3,2, med skill 3,5–3,9.
  - Tolkning: skillsen ger en tydlig förbättring. Den absoluta andelen godkända är ändå låg. Det beror på att kriterierna är strikta och att produktionsskillsens styrka, skripten, inte kan användas när testet körs utan verktyg. Fallen av typen *saknade-verktyg* och *samverkan* misslyckades under alla villkor och bör ses över, både testfallen och skilltexten.
  - M365-utgåvan presterar i nivå med CLI-utgåvan. Det tyder på att plattformsfiltreringen inte tar bort något väsentligt.
  - Urvalet är litet och bedömningen är gjord av AI. Ingen status har höjts på grund av utvärderingen.

## 7. Upstream och licensavvägningar

- **Registret:** 32 nya repos inom presentationer, Office, diagram, kartor och dataviz. Registret har nu 81 repos (`docs/research/upstream-visuell-office.md`, `upstream-visuell-grafik.md`).
- **Ingen kod är kopierad från upstream.** Alla skript är skrivna från grunden. Upstream har bara använts som teknisk referens eller metodreferens.
- **Anthropics dokumentskills (pptx, docx, xlsx)** är Apache-2.0 först från commit 2c5958e (2026-11-06). Äldre versioner är proprietära. Inget är kopierat. Ändringen bevakas.
- **CC BY-SA-material** (bland annat kesslernity) har inte bearbetats, eftersom det skulle binda licensvalet.
- **Geodata:** SCB:s Digitala gränser och kodlistor är CC0 och ingår. Lantmäteriets data (CC BY 4.0, kräver konto) ingår inte, och inte heller GISCO LAU (icke-kommersiell). DeSO och RegSO (CC0) är för stora för paketen och hämtas lokalt enligt skillens instruktion.
- **Ikonerna i `infografik`** är egenritade.
- **Microsofts JSON-scheman** används vid kontrollen men checkas inte in, eftersom licensen är oklar. CI hämtar dem vid körning.
- **Licensmodellen** för projektet är fortfarande inte vald. Skillsen bär `CC-BY-4.0` som förslag, precis som i fas 1.

## 8. Blockeringar

- **LibreOffice kunde inte installeras.** Installationen nekades i miljön, och jag har inte försökt kringgå det. pptx renderas därför med Skillverkets egen approximativa förhandsrenderare. docx och xlsx får ingen bildförhandsvisning, bara strukturkontroll och en beskrivning i galleriet.
- **Keynote-export** avbröts av tidsgräns och användes inte.
- **Ingen tillgång till en Microsoft 365-tenant.** Ingen plattformsfunktion är verifierad där.

## 9. Behöver verifieras i en M365-tenant (protokoll: `docs/plattformstester/m365-copilot.md`, avsnitt E–H)

1. Att personliga zip-filer accepteras i Copilot Chat och syns under **+ → Välj skills** i PowerPoint och via `@` i Excel.
2. Om skillskript kan köras inne i PowerPoint och Excel. Det är inte dokumenterat och antas inte.
3. Att plugin-app-paketet går att ladda upp i administrationscentret och når Chat, Cowork, PowerPoint och Excel.
4. Att den deklarativa agenten kan sidladdas och använder sina skills.
5. Att python-pptx, python-docx, openpyxl och matplotlib finns i sandlådan och ger filer som går att ladda ner.
6. Hur Copilot i Excel hanterar fyllda kartdiagram och svenska menynamn.

**Inget av detta får göras i en verklig organisation utan uttryckligt godkännande.**

## 10. Rekommenderade nästa steg

1. Gör ett tenanttest med en testgrupp, enligt avsnitt E–H i protokollet. Höj status bara med ett ifyllt protokoll.
2. Installera LibreOffice i CI, eller lokalt efter godkännande, för att få riktiga förhandsbilder av docx, xlsx och pptx och för att jämföra mot den egna renderaren.
3. Låt formgivare och kommunikatörer göra en mänsklig granskning av galleriet och de visuella skillsen, och dokumentera den i `review.human_review`.
4. Utöka modellutvärderingen till alla tolv visuella skills, med fler upprepningar och bedömning av de producerade filerna.
5. Fortsätt med våg 5: DeSO- och RegSO-kartor, tillgänglighetskartor, Power BI-rapportdesign och workshopmaterial.
6. Fatta beslut om licensmodell och om repositoryt ska publiceras. Det är separata beslut och ingår inte i fas 2.

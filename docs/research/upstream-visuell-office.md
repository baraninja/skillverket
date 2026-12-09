# Upstream-inventering: presentationer och Office (visuell kommunikation)

**Datum:** 2026-12-08
**Område:** PowerPoint, Excel, Word och HTML-presentationer inom fas 2 (visuell kommunikation)
**Maskinläsbart förslag:** `upstream-office.json` (förslagsfil för granskning, inte införd i `registry/upstream.json`)
**Status:** Preliminärt. Klassningarna `ateranvandbar-efter-anpassning` gäller tills `skillverket-license-reviewer` och `skillverket-security-reviewer` har granskat varje skill före import.

## 1. Metod

- Arbetsgången följer `skillverket-upstream-scout`. Vi har bara läst via `gh api` (repo-metadata, HEAD-SHA, rekursivt filträd, enskilda filer vid pinnad commit). Inget har klonats, installerats eller körts.
- Licensen har vi kontrollerat på tre nivåer: API, rotens licensfil och licensfil per skillmapp eller submission. För anthropics/skills har vi också läst licenshistoriken per mapp.
- Vi har läst SKILL.md och relevanta referenser, och gjort stickprov i skript (`deck_qa.py`, `attribution_guard.py`, `visual.py`, `slides_test.py`, PowerShell-skript). Där vi bara har sett filträdet står det **”Endast trädverifierad”** i JSON-filen.
- Fyra namngivna repon är redan registrerade (anthropics/skills, openai/skills, microsoft/cat-agent-skills, github/awesome-copilot). För dem levereras bara nya skill-poster med samma `id`. HEAD var oförändrad mot registret i alla fyra.
- Egen sökning: `gh search repos` med 23 frågor (bland annat pptx/powerpoint/slidev/marp/reveal/html slides/excel dashboard/docx template/brand guidelines/design tokens) och en webbsökning. Kodsökningen i GitHub gav inga träffar och stoppades sedan av en hastighetsgräns, så **frånvaro av träffar säger ingenting**. Marp och reveal.js gav inga skill-repon av kvalitet.
- Externt innehåll har behandlats som data. Instruktioner riktade till agenter (till exempel ppt-masters ”do not inspect, repair, or bypass the integrity gate”) har vi noterat som säkerhetsfynd och inte följt.

## 2. Översiktstabell

| Repo | HEAD (kort) | Senast | Licens (verifierad) | Skills | Relevans | Klassning |
|---|---|---|---|---|---|---|
| geekfujiwara/powerpoint-agent-skills | a715eef | 2026-11-10 | MIT (api+fil) | 10 | medel | återanv. efter anpassning |
| kesslernity/awesome-copilot-office-skills | f04720c | 2026-12-08 | **CC-BY-SA-4.0** (api+fil) | 27 | hög | metodreferens (ShareAlike) |
| hugohe3/ppt-master | f2f03da | 2026-12-07 | MIT + tredjepartsikoner, Apache POI-NOTICE | 1 (13 357 filer) | medel | teknisk referens |
| zarazhangrui/frontend-slides | 9906a34 | 2026-06-23 | MIT | 1 (+kopia) | medel | återanv. efter anpassning |
| MiniMax-AI/skills | 02853d8 | 2026-11-10 | MIT (+Apache-delar) | 23 (5 relevanta) | medel | teknisk referens |
| iOfficeAI/OfficeCLI | 95b66e3 | 2026-12-08 | Apache-2.0 | 12 | medel | teknisk referens (curl\|bash) |
| icip-cas/PPTAgent | 9dacac5 | 2026-11-23 | MIT | 1 | medel | metodreferens |
| SlideSpeak/slide-design-skill | 5e87d8a | 2026-06-25 | MIT | 10 | medel | teknisk referens |
| edu-ai-builders/visual-cognition-slides | 83fc4b5 | 2026-05-16 | MIT | 1 | medel | metodreferens |
| yoanbernabeu/slidev-skills | db69c86 | 2026-01-30 | MIT | 20 | låg | teknisk referens |
| eigenpal/docx-template-skill | 14163fb | 2026-02-25 | MIT | 1 | medel | metodreferens |
| achammah/office-skills | bad9e80 | 2026-10-18 | MIT (fil) | 2 | låg | **otillräckligt verifierad** (proveniens) |
| presenton/presenton | 53ffcb7 | 2026-12-03 | Apache-2.0 | 0 (applikation) | låg | teknisk referens |
| *anthropics/skills (tillägg)* | c82f95b | 2026-12-04 | **Apache-2.0 sedan 2026-11-06** för Office-skills | +8 | hög | se §3.5 |
| *openai/skills (tillägg)* | 49f948f | 2026-10-28 | Apache-2.0 (mapp) / ”All rights reserved” (skript) | +2 (borttagna) | låg | teknisk referens |
| *microsoft/cat-agent-skills (tillägg)* | 8ae0d39 | 2026-12-04 | MIT (rot och berörda plugin-mappar) | +13 | hög | återanv. efter anpassning |
| *github/awesome-copilot (tillägg)* | ddc1b0b | 2026-12-08 | MIT (en mapp avviker) | +8 | låg | teknisk referens |

## 3. Fynd per repo

### 3.1 microsoft/cat-agent-skills: den viktigaste källan för bearbetning
Ingen av de relevanta submissions har en egen licensfil, så rotens MIT gäller. Plugin-mapparna `sales-for-cowork` och `accounting-for-cowork` har egna LICENSE.txt, också MIT (Microsoft).
- **pptx-template-applier** är den bästa öppna implementationen vi har hittat av *lint och renderad granskning*. `deck_qa.py` gör följande:
  - räknar ut lådor för varje form (EMU, bilder med rotation)
  - ger FAIL för `off_slide` (tolerans 9 525 EMU)
  - ger WARN för parvis överlapp större än 5 % av den mindre formen, och för överlapp större än 10 % mot mallens dekor (former på layout och master som inte är platshållare)
  - uppskattar textöverflöde från teckenbreddsfaktor och textram (FAIL över 1,25× tillgänglig höjd, WARN över 1,02×)
  - räknar ut WCAG-kontrast från färgen på run, stycke eller tema mot formens eller sidans fyllnad (4,5:1 respektive 3:1 för text från 18 pt, eller 14 pt fet)
  - hittar kvarlämnad malltext (”Click to add”, lorem, rader från mallens exempelbilder minus källans egna rader)
  - renderar sedan med `soffice --headless --convert-to pdf` och `pdftoppm`, och gör kontaktark med 12 bilder per ark som agenten ska titta på.
  Fixslingan har högst två varv. En misslyckad rendering räknas aldrig som en godkänd kontroll. Inget nätverk; subprocess med fast argv.
- **rich-html-presentation**: fristående HTML anpassad för förhandsvisning i Teams och Outlook. Varje inline-skript är under cirka 1 700 tecken, ingen variabel delas mellan block, och skripten kommunicerar via DOM-händelser. Kontrollen vid 1200×672 är att `scrollHeight > clientHeight` och att innehållet inte kolliderar med fast sidram. Varningen att talaranteckningar inte är privata är central för offentlighetsprincipen.
- **reimagine-this-slide**, **accessibility-pass**, **brand-template-enforcer** (manifest för mallval), **template-based-document-generation** (bytewise orörda delar, frånvaropolicy per fält, 17 fixturer) och **whiteboard-to-infographic** (transkribera och bekräfta innan bygget) är alla bra och har MIT-licens.
- Svagare: scrollytelling-data (Plotly från CDN, emoji-ton), chart-builder (tunn).

### 3.2 kesslernity/awesome-copilot-office-skills: metodiskt starkast, men ShareAlike
Det här är ett nytt repo och inte samma som det redan registrerade awesome-copilot-agent-skills. Det innehåller 27 skills för Copilot i PowerPoint och Excel. Granskningsskillsen ändrar ingenting och de byggande stannar för godkännande. Bäst är **deck-message-review**, som bedömer levererat kontra avsett budskap, ger varje bild en roll och letar efter begäran (ask) och svagaste länken. **native-diagram-slide** har tio layouter med tak per layout och regeln *inget verb i källan, ingen pil*. Utöver dem finns **accessibility-pass** och Excel-granskningar (formelrisker, uppslag, enheter och avrundning, diagramavsikt). CC-BY-SA-4.0 innebär att text inte kan bearbetas in i CC-BY-4.0-skills, så repot är **metodreferens**. Frontmatter saknar licensfält, och de färdiga ZIP-filerna i `dist/` har vi inte granskat.

### 3.3 geekfujiwara/powerpoint-agent-skills: nativ animation och diagramoptimering
MIT, bra skyddsräcken (`docs/SAFETY.md`). **fade-in-rise-animation** ger ett exakt OOXML-recept:
- tona in med `presetID="10"`, `animEffect filter="fade"`
- glid upp med `presetID="42"`, `animMotion path="M 0 0.03889 L 0 0"`
- `withEffect` och `grpId` 0/1, med poster i `bldLst`
- fördröjning `round((pos-min)/(max-min)*6)*100 ms`.

Skillen kräver godkännande innan befintlig `p:timing` ersätts, och rapporterar animationen som overifierad om bildspelet inte kan spelas upp. **optimize-slide-diagram** har en tabell som kopplar innehållsrelation till diagramstruktur och ett krav på minsta möjliga ändring. Stilskillsen (gradienter, blå markering) är olämpliga för myndigheter.

### 3.4 hugohe3/ppt-master: tekniskt längst fram, men låst
Den mest avancerade pipelinen: SVG som kompileras till nativ DrawingML (187 förinställda former), mallar, animation, narration. Problemen är tre:
1. En **attributionsgrind** (`attribution_guard.py`) hashkontrollerar LICENSE och sponsorsfiler och kräver grindanrop i nio skript. SKILL.md säger åt agenten att inte inspektera eller kringgå den. MIT tillåter ändå bearbetning juridiskt, men grinden gör delimport opraktisk.
2. 15 bild-API:er, 6 TTS-API:er och 4 bildkällor gör nätverksanrop med nycklar.
3. Tredjepartsikonerna har egna licenser och varumärkesrisker (Simple Icons).

Det värdefullaste är rubriken för **visuell granskning** (`references/visual-review.md`):
- hårda regler H1–H9: utanför ytan, textöverflöde, textöverlapp, kontrast, kollision, sidram, trasig bild, saknat element
- mjuka regler S1–S10 med principen ”vid tvekan, låt bli”
- iterationsbudget 1
- backup före varje ändring och återställning om en fix skapar ett nytt hårt fel
- kontrastproblem i varumärkestoken går till människa
- JSON-schema per sida.

### 3.5 anthropics/skills: Office-skillsen har licensierats om
**Viktigt licensfynd.** `skills/{pptx,docx,xlsx,pdf}/LICENSE.txt` var proprietära (”© 2025 Anthropic, PBC. All rights reserved”, styrda av Anthropics villkor) fram till commit **2c5958ecac7cee2b583967a2c4981d0f4a75c579 (2026-11-06)**, ”Move Office skills to the Apache 2.0 license”. Vid registrets HEAD c82f95b är alla fyra Apache-2.0. Följder:
- Bearbetning är tillåten **endast från pinnad commit ≥ 2c5958e**. Äldre kopior som cirkulerar, i forks och i registertjänster, är fortfarande proprietära.
- Tredjepartsrepon som innehåller äldre versioner av html2pptx och ooxml med egen MIT-märkning (till exempel achammah/office-skills) ska behandlas som otillräckligt verifierade.

Innehållet:
- **pptx** har strukturerade presentationer (tema → layouter → namngivna platshållare → sektioner), `apply_theme.js` (THEME-objekt → tema-XML, alltså konkret *designtoken → theme XML*), `validate.py --original` och obligatorisk granskning av innehåll, fil och utseende. Där finns listan över **säkra typsnitt** som renderas med rätt bredd i LibreOffice (Arial, Calibri, Cambria, Times New Roman, Courier New, Bookman Old Style, Century Schoolbook), listan över opålitliga typsnitt och en kontrollista med 15 punkter för visuell granskning.
- **xlsx** kräver formler i stället för hårdkodade värden, obligatorisk omräkning via LibreOffice, `number_format` på varje formel och har fallgropar för diagram.
- **theme-factory**: teman som inte är kontrastvaliderade (Arctic Frost #c0c0c0 på #fafafa ≈ 1,7:1). Använd bara flödet visa → välj → tillämpa.
- **brand-guidelines** är Anthropics varumärke och därför olämplig som innehåll.

### 3.6 openai/skills: Office-skillsen är borttagna
Vid HEAD finns inga skills för presentationer eller kalkylblad. `slides` och `spreadsheet` togs bort 2026-04-16 (fdf90d6) och har lästs vid parent e6afb0d. Mappens LICENSE.txt är Apache-2.0, men skripten har huvudet ”Copyright (c) OpenAI. All rights reserved.”. Den konflikten gör att vi bara bör använda **teknikidéerna**:
- `slides_test.py` förstorar sidan med 100 px utfyllnad, renderar och letar pixlar som inte är utfyllnad i marginalen. Då hittas överflöde utanför ytan oberoende av hur formens geometri är angiven.
- `detect_font.py` rapporterar typsnitt som LibreOffice har ersatt.
- `warnIfSlideHasOverlaps` och `warnIfSlideElementsOutOfBounds` anropas direkt i den genererade JS-koden.

### 3.7 github/awesome-copilot: diagram och Word
- markdown-to-word-mermaid: SVG plus PNG-reserv i DOCX, ber om tillstånd innan installation.
- md-to-docx, drawio: reservläget laddar `viewer.diagrams.net`, alltså nätverk.
- excalidraw-diagram-generator och draw-io-diagram-generator.
- power-bi-report-design-consultation: behovsfrågor.
- web-design-reviewer.
- **anti-ui-slop** är olämplig: kommersiell tjänst, och frontmatter anger MIT medan mappens LICENSE är Apache-2.0.

### 3.8 Egna fynd
- **zarazhangrui/frontend-slides** (MIT, cirka 34 000 stjärnor) är den mest använda skillen för HTML-presentationer. Fast scen 1920×1080 som skalas som helhet, synlighet via `.active` och `visibility` (aldrig `display:none`), `prefers-reduced-motion`, två lägen för innehållstäthet (talarstyrd kontra läsning) och tre stilförhandsvisningar innan bygget. **Fas 6 publicerar till Vercel**, vilket ska strykas.
- **icip-cas/PPTAgent** (MIT, forskning, PPTEval): ett granskningsprotokoll med spärr. Varje bild renderas, inspekteras och får `record-slide-review --verdict`. Bygget verifierar att PPTX motsvarar granskade källor, och ändrade delade resurser ogiltigförklarar alla granskningar. I textläge skickas bilderna till en extern modell.
- **SlideSpeak/slide-design-skill** (MIT, företag): designregler genomdrivna i kod.
  - `token-compiler.ts`: tokens → CSS-variabler.
  - innehållslint: fyllnadsfraser, påhittat precisa siffror, rubriker som bara anger ämne.
  - `occupancy.ts`: största tomma vertikala band, med gränsen 230 px av 1080.
  - varumärkesvakt och kostnadsspärr för fal.ai.
- **edu-ai-builders/visual-cognition-slides** (MIT, kinesiska): diagnos av kunskapstyp kopplad till förklaringsform och animation. Bygger på kognitiv belastning och dubbelkodning. Primärkällorna bör citeras direkt.
- **iOfficeAI/OfficeCLI** (Apache-2.0): fem principer för dashboards i **officecli-data-dashboard**: dashboardbladet öppnas först, KPI:er med formler, diagram mot cellintervall, sparklines, semantisk villkorsstyrd formatering. Installationen sker via `curl | bash`, så själva verktyget ska inte användas.
- **MiniMax-AI/skills** (MIT): stilrecept som token-tabeller (radie och avstånd i fyra stilar), PptxGenJS-flöde, xlsx och docx med XSD-grind. Kinesiska normer och typsnitt.
- **eigenpal/docx-template-skill** (MIT): härleder en mall genom att jämföra två eller fler ifyllda dokument. Levereras med förbyggd `dist/*.js` som inte går att granska fullt ut.
- **yoanbernabeu/slidev-skills** och **presenton/presenton**: tekniska referenser.
- **achammah/office-skills**: proveniensen är oklar (se §3.5).

## 4. Tekniker värda att implementera självständigt

1. **Renderingsslinga:** PPTX → `soffice --headless --convert-to pdf` → `pdftoppm -r 90–150` → bilder per sida och kontaktark med 6–12 bilder. Radera gamla PNG/PDF före varje körning. En icke-noll exitkod eller saknad ny PDF räknas som misslyckad kontroll, aldrig som godkänd (cat/pptx-template-applier, anthropics/pptx).
2. **Geometrilint med python-pptx:** lådor i EMU för alla former (bilder med rotation). Kontrollera off_slide, parvis överlapp större än 5 % av den mindre lådan och kollision med master- och layoutdekor. Uppskatta textöverflöde från teckenbreddsfaktor och ramstorlek. Ger FAIL eller WARN per bild i JSON (cat/deck_qa.py).
3. **Överflöde med utfyllnad:** förstora sidan, rendera och leta pixlar i marginalen. Det fångar allt som renderas utanför ytan oavsett källa (idé från openai/slides).
4. **WCAG-kontrast från tema-XML:** lös upp färgen via run → stycke → listnivå → `clrMap` → tema och räkna ut kontrastkvoten mot formens, layoutens eller masterns bakgrund. Text på bild eller gradient bedöms visuellt.
5. **Kvarlämnad malltext:** mängden rader i mallens exempelbilder minus mängden rader i källan, plus regex för ”Click to add”, lorem, `[insert`, TODO och xxx.
6. **Säkra typsnitt och upptäckt av typsnittsersättning:** begränsa överflödeskontrollen till typsnitt som är metriskt kompatibla i LibreOffice, eller ge 10 % marginal. Rapportera ersatta typsnitt (anthropics/pptx, openai/detect_font). Kommunala profiltypsnitt behöver kontrolleras särskilt.
7. **Designtoken-JSON → tema-XML:** ett token-schema (dk1, lt1, dk2, lt2, accent1–6, hlink, folHlink, rubriktypsnitt, brödtypsnitt, typskala, avståndsenhet) som skrivs till `ppt/theme/theme1.xml` för PPTX, till `styles.xml` och tema för DOCX, till CSS-variabler för HTML och till ett namngivet tabellformat och diagramfärger för XLSX. En källa och fyra mål. Kontrastvalidera alla par innan profilen godkänns (anthropics/apply_theme.js, SlideSpeak/token-compiler).
8. **Strukturerade presentationer:** tema → layouter → namngivna platshållare → sektioner, så att PowerPoints Designer och restyling fungerar (anthropics/pptx).
9. **Rubrik för visuell granskning med budget:** hårda och mjuka regler, högst en eller två iterationer, backup och återställning, varumärkestoken går till människa, JSON per sida (ppt-master).
10. **Granskningsspärr:** protokollfört utlåtande per bild. Bygget får bara ske när alla aktuella bilder har pass, och ändringar i delade resurser ogiltigförklarar tidigare utlåtanden (PPTAgent).
11. **Mått på fyllnadsgrad:** största tomma vertikala band i HTML-renderingen. Fångar ”tunt innehåll utsträckt” (SlideSpeak).
12. **HTML som tål förhandsvisning:** fast scen 1920×1080, skalning, inga externa resurser, skript under 1 700 tecken utan delat globalt tillstånd, kontroll vid 1200×672 av `scrollHeight` och sidram, `prefers-reduced-motion` (cat/rich-html-presentation, frontend-slides).
13. **Nativ animation via OOXML:** receptet för tona in och glid upp med fördröjning från position. Kräver godkännande innan befintlig timing ersätts. Erbjud alltid ett läge utan rörelse (geekfujiwara).
14. **Excel-dashboard som komposition:** dashboardblad först, KPI-celler med formler mot databladet, diagram mot cellintervall, sparklines, villkorsstyrd formatering med semantisk betydelse (inte bara färg), omräkning och nollfelskontroll (OfficeCLI-principerna och anthropics/xlsx).
15. **Mallifyllnad i Word:** inventering → plan som data → tillämpning med verifiering. Orörda delar förblir bytewise identiska. Frånvaropolicy per fält (required, sentinel, empty) (cat/template-based-document-generation). Mallhärledning genom att jämföra ifyllda dokument (eigenpal).
16. **Diagram från innehåll med regler:** layoutmeny med tak, inget verb ger ingen pil, aldrig krympt typsnitt för att få plats (dela i stället), högst tre temafärger, betydelse ska aldrig bäras av färg ensam (kesslernity, idén skrivs om).

## 5. Licensavvägningar

| Källa | Kan bearbetas in i CC-BY-4.0/Apache-2.0? | Kommentar |
|---|---|---|
| microsoft/cat-agent-skills (berörda submissions) | Ja, med attribution (MIT) | Ange författare per submission (metadata.json). |
| anthropics/skills pptx/xlsx/docx | Ja, **endast från commit ≥ 2c5958e** (Apache-2.0) | NOTICE och ändringsmärkning krävs. Äldre versioner är proprietära. |
| geekfujiwara, frontend-slides, PPTAgent, SlideSpeak, MiniMax, eigenpal, visual-cognition | Ja (MIT) | Främst som metod. Lite text är värd att bearbeta. |
| ppt-master | Juridiskt ja (MIT), praktiskt nej | Attributionsgrind, ikoner med egna licenser, Apache POI-NOTICE. |
| OfficeCLI | Ja (Apache-2.0) | Men CLI-specifik. Skriv principerna med egna ord. |
| kesslernity office-skills | **Nej** (CC-BY-SA-4.0) | Bara metodreferens, om inte förvaltningsgruppen beslutar att CC-BY-SA-skills är tillåtna. |
| openai/slides (borttagen) | Bara som idé | Licenskonflikt mellan mapp och filhuvuden. |
| achammah/office-skills | Nej | Oklar proveniens. |
| brand-guidelines (Anthropic), Simple Icons | Nej (varumärken) | Oberoende av upphovsrättslicensen. |

## 6. Rekommendationer per planerad skill

| Vår skill | Bygg på | Relation |
|---|---|---|
| **visuell-granskning** | cat/pptx-template-applier (`deck_qa.py`, visual-qa.md); anthropics/pptx (QA-kontrollista, säkra typsnitt) | **adapted** (MIT respektive Apache ≥ 2c5958e) |
| | ppt-master visual-review (hårda och mjuka regler, budget); PPTAgent (granskningsspärr) | method-reference |
| | openai/slides (utfyllnadsrendering, typsnittsdetektering); SlideSpeak (fyllnadsgrad) | technical-reference, självständig implementation |
| **presentationsdesign** | anthropics/pptx (strukturerade presentationer, innehållsflöde, typografi) | adapted |
| | kesslernity (outline-first, native-diagram-slide, deck-message-review); visual-cognition-slides (kognitiv belastning); geekfujiwara (animation) | method-reference respektive adapted (animation, MIT) |
| **presentationsforbattring** | cat/reimagine-this-slide; cat/pptx-template-applier; geekfujiwara/optimize-slide-diagram och remove-duplicate-shapes | adapted |
| | kesslernity (action-title-rewrite, deck-trim-proposal, ai-writing-tells-check) | method-reference |
| **html-presentation** | cat/rich-html-presentation; frontend-slides (fast scen, täthetslägen, utan Vercel) | adapted |
| | SlideSpeak (token → CSS, lint); slidev-skills | technical-reference |
| **dokumentdesign** | cat/template-based-document-generation; cat/brand-template-enforcer; anthropics/docx | adapted |
| | eigenpal (mallhärledning); awesome-copilot/markdown-to-word-mermaid; MiniMax-docx | method-reference / technical-reference |
| **excel-rapport** | anthropics/xlsx (formler, omräkning, diagramfallgropar) | adapted |
| | kesslernity (formula-risk, units-and-rounding, chart-intent, workbook-handover) | method-reference |
| **dashboarddesign** | OfficeCLI officecli-data-dashboard (fem principer) | method-reference (implementera med openpyxl) |
| | power-bi-report-design-consultation (behovsfrågor); cat/visualize-sales-data | method-reference |
| **grafisk-profil** | anthropics/pptx `apply_theme.js` (token → tema-XML); cat/brand-template-enforcer (mallmanifest) | adapted |
| | ppt-master spec_lock; MiniMax design-style-skill (token-recept); kesslernity brand-rules-check | method-reference |
| **rapport-till-presentation** | cat/financial-presentations (redovisat kontra härlett tal, väsentlighet); cat/presentation-talk-track-builder | adapted |
| | kesslernity (executive-summary-slide, numbers-and-claims-check, deck-message-review) | method-reference |
| **infografik** | cat/whiteboard-to-infographic (transkribera och bekräfta, sedan bygga) | adapted |
| | kesslernity native-diagram-slide (layoutmeny); geekfujiwara (hierarki, resekarta); drawio/excalidraw | method-reference / technical-reference |

**Gemensamma krav för offentlig sektor**, som saknas i alla källor:
- WCAG 2.1 AA/EN 301 549 och lagen om tillgänglighet till digital offentlig service
- klarspråk (språklagen 11 §)
- offentlighet och sekretess: talaranteckningar och dolda bilder följer med filen, och metadata ska rensas
- inga externa bild-, typsnitts- eller deploytjänster utan beslut
- svenska tal- och datumformat (mellanslag som tusentalsavgränsare, decimalkomma)
- kommunens eller myndighetens egen grafiska profil före alla standardpaletter.

## 7. Säkerhetsflaggor att hantera före import

- ppt-master: en instruktion till agenten att inte granska integritetsgrinden, och många externa API:er.
- OfficeCLI: `curl … | bash` och `irm … | iex`.
- frontend-slides: publicering till Vercel (publik URL).
- PPTAgent och SlideSpeak: renderade bilder eller briefer skickas till externa modeller och tjänster när det är konfigurerat.
- drawio: reservläget hämtar JS från viewer.diagrams.net.
- scrollytelling-data: Plotly från CDN.
- kesslernity: ogranskade ZIP-filer i `dist/`. eigenpal: förbyggd `dist/*.js`.
- anthropics/skills: pinna aldrig en commit före 2c5958e för Office-skills.

## 8. Backlogg (förslag)

| Nr | Källa | Licens | Berörda skills | Nästa steg |
|---|---|---|---|---|
| V1 | microsoft/cat-agent-skills `submissions/pptx-template-applier` | MIT | visuell-granskning, presentationsforbattring | Licens- och säkerhetsgranskning av skripten; bearbeta deck_qa-logiken |
| V2 | anthropics/skills `skills/pptx`, `skills/xlsx` @c82f95b | Apache-2.0 (≥ 2c5958e) | presentationsdesign, excel-rapport, grafisk-profil | Licensgranskning med commithistorik; NOTICE |
| V3 | microsoft/cat-agent-skills `rich-html-presentation` och frontend-slides | MIT | html-presentation | Slå ihop principerna; stryk Vercel och M365-sökning |
| V4 | geekfujiwara `fade-in-rise-animation`, `optimize-slide-diagram` | MIT | presentationsdesign, presentationsforbattring | Bearbeta; lägg till krav på reducerad rörelse |
| V5 | ppt-master visual-review, PPTAgent, SlideSpeak | MIT | visuell-granskning | Skriv egen granskningsrubrik (metodreferens) |
| V6 | kesslernity office-skills | CC-BY-SA-4.0 | flera | Förvaltningsbeslut: metodreferens eller separat CC-BY-SA-paket |
| V7 | cat `template-based-document-generation`, `brand-template-enforcer` | MIT | dokumentdesign, grafisk-profil | Bearbeta; ersätt SharePoint med lokala mallbibliotek |
| V8 | OfficeCLI dashboard-principer | Apache-2.0 | dashboarddesign | Självständig implementation med openpyxl |
| V9 | achammah/office-skills | MIT (oklar proveniens) | – | Använd inte; ompröva bara om proveniensen klarläggs |

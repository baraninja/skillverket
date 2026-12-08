# Agent Skills i Microsoft 365 Copilots Office-ytor – underlag för AI-verkstaden

Åtkomstdatum för samtliga källor: **2026-12-08**. Sidornas egna datum (`updated_at`, "Last updated" eller publiceringsdatum) anges i källistan. Många support.microsoft.com-sidor visar inget datum; det framgår då.

Dokumentet kompletterar `plattformar.md` avsnitt 5. Det upprepar inte personlig uppladdning i Copilot Chat, Agent Builder, Copilot Studio-grunderna eller Cowork-grunderna, utom där något har ändrats eller behöver preciseras.

Klassning per påstående:

- **[OFFICIELL]**: står i Microsofts (eller respektive leverantörs) officiella dokumentation eller schema
- **[PREVIEW]**: förhandsversion, Insider, Frontier eller "rolling out"
- **[MILJÖ]**: beror på licens, tenantinställning, region, kanal eller version
- **[OVERIFIERAT]**: egen slutsats eller sekundärkälla, inte bekräftad mot primärkälla

---

## 0. Sammanfattning

1. **PowerPoint och Excel laddar egna SKILL.md-skills direkt i appen.** Skills väljs via **+ > Choose skills** (PowerPoint) eller **@namn** (Excel). Personliga skills sparas i en **Skills-mapp i OneDrive**, alltså inte i samma lager som personliga skills i Copilot Chat (SharePoint Embedded). [OFFICIELL]
2. **Skills i PowerPoint och Brand Kit i PowerPoint är GA** med Microsoft 365 Copilot-licens (Microsoft Copilot Blog, 2026-09-11/14). [OFFICIELL]
3. **Admin kan distribuera skills till PowerPoint** för alla eller utvalda användare och grupper. Det görs med ett vanligt M365-app-paket (`manifest.json` med `agentSkills`) som laddas upp i M365 admin center. Microsofts exempel använder `manifestVersion` **1.30**. [OFFICIELL]
4. **Word har inget dokumenterat stöd för egna skills i appen.** Däremot är deklarativa agenter nu "supported in Word and PowerPoint". [OFFICIELL] Om agentens `agent_skills` fungerar där är inte dokumenterat. [OVERIFIERAT]
5. **Excel-skills med Office.js-skript** (JavaScript i `scripts/` som anropar `Excel.run`) finns för utvecklare men är **preview** (Insider Beta/Current Channel Preview, version 2608+). [PREVIEW]
6. **Kodsandboxen har `python-pptx`**, liksom `python-docx`, `openpyxl`, `xlsxwriter`, `pptxgenjs`, `docx`, LibreOffice, Pandoc, matplotlib, plotly, Inkscape och ImageMagick. Filer kan returneras som nedladdningsbara `.pptx`, `.docx` och `.xlsx` men lagras bara under sessionen. [OFFICIELL]
7. **Filtyperna skiljer sig mellan ytorna.** Chat och agenter tillåter `.png` men inte `.svg`. PowerPoints zip-uppladdning tillåter `.svg` men **inte PNG, PDF eller nästlade zip-filer**. `.geojson` nämns ingenstans. [OFFICIELL]
8. **Senaste schemaversionen av app-manifestet är 1.31.** Schemafilerna för 1.28–1.31 finns publicerade och har identisk `agentSkills`-definition (högst 20 poster, `folder` högst 256 tecken). Learn dokumenterar 1.28 (handskrivet), 1.29 (wiqd) och 1.30 (PowerPoint-admin). [OFFICIELL] (schemafiler hämtade 2026-12-08)
9. **EU-regionen påverkas.** Office-ytornas "Edit with Copilot" och Cowork använder delvis Anthropic-modeller. De är **avstängda som standard i EU/EFTA** och ligger utanför EU Data Boundary. I Cowork inom EU Data Boundary stöds bara GPT-modeller. [OFFICIELL]/[MILJÖ]
10. **Excels COPILOT()-funktion är borttagen sedan 2026-09-14.** Den var preview och nådde aldrig GA. [OFFICIELL]

---

## 1. Office-ytorna: laddar de skills, och vad kan Copilot göra?

### 1.1 Översikt: skill-stöd per yta

| Yta | Laddar SKILL.md? | Hur skills kommer in | Gränser som anges | Status |
|---|---|---|---|---|
| **Copilot i PowerPoint** | **Ja** | Personligt: + > Choose skills > Manage skills > Add skill (uppladdning, dra-och-släpp eller inklistring). Sparas i OneDrive-mappen *Skills*. Alternativt läggs mappar direkt i OneDrive (Custom skills > Create OneDrive folder) och sedan väljs Refresh. Org: admin-distribution (avsnitt 4). Inbyggda: @Review Presentation, @Prepare for Questions, @Visualize Slide | Mappnamnet måste vara lika med `name`, annars hoppas skillen över. Zip: "md, txt, csv, json, xml, html, **svg**, py, js" stöds; "**PNG and PDF files, as well as nested ZIP folders, aren't currently supported**". Inga storleks- eller antalsgränser anges | GA (blogg 2026-09). Plattformar: PowerPoint för M365 (Windows), Mac och iPad [OFFICIELL]. Webb nämns inte på skills-sidan [OVERIFIERAT] |
| **Copilot i Excel** | **Ja** | @skill-builder, inspelning av en skill från ändringar i arbetsboken, eller manuellt: Settings (...) > Manage plugins > Custom skills > Create OneDrive folder. Plugin-skills från Microsoft, organisationen eller tredje part. Inbyggda: @brandkit, @chart-design, @clean-data, @skill-builder, @theme-design | Mappar `scripts/`, `references/` och `assets/` stöds. Inga gränser anges. Inaktiverade skills kan ändå anropas med @namn | Skills: status anges inte på sidan. @skill-builder: "rolling out" [PREVIEW]. Utvecklarskills med Office.js: **preview** [PREVIEW] |
| **Copilot i Word** | **Inget dokumenterat stöd** | – | – | Ingen officiell sida hittades. Sekundärkällor beskriver en meny som "rolling out" [OVERIFIERAT] |
| **Deklarativa agenter i Word och PowerPoint** | Agenter: ja. Skills i agenten: odokumenterat | Agent installeras som app | 8 skills per agent (generellt) | "Declarative agents ... are now supported in Word and PowerPoint" [OFFICIELL]; att `agent_skills` körs i Word/PowerPoint är [OVERIFIERAT] |
| **Copilot Cowork** (agerar på Office-filer i OneDrive/SharePoint) | **Ja** | Personligt: `OneDrive/Documents/Cowork/skills/<namn>/SKILL.md`, **högst 50 egna skills**. Plugins via App Store eller admin. Inbyggda skills: Word, Excel, PowerPoint, PDF m.fl. | Companion-filer: 20 st, 5 MB per fil, 10 MB totalt. Högst 20 skills per paket. Bifogade filer under 200 MB | Användningsbaserad debitering. Cowork-FAQ anger ingen Frontier-märkning; App-skillen är Frontier [MILJÖ]/[PREVIEW] |
| **Copilot Chat** (personliga skills) | Ja | Se `plattformar.md` | Se `plattformar.md` | GA, kräver Microsoft Copilot (Premium) [OFFICIELL] |

**Viktigt om lagring** [OFFICIELL]: Excel- och PowerPoint-skills ligger i användarens OneDrive-mapp *Skills*. Cowork-skills ligger i `Documents/Cowork/skills/`. Personliga Chat-skills ligger i SharePoint Embedded. En skill som laddas upp i Chat syns alltså inte automatiskt i PowerPoint. Enligt Learn är det **plugin-paketerade** skills som når flera ytor via plugin-registret. Cowork-FAQ tillägger att "Microsoft still needs to publish product-specific migration and compatibility guidance". [OFFICIELL]

**Brand Kit kan innehålla skills** [OFFICIELL]: Enligt FAQ:n om Brand Kit kan ett kit innehålla "skills and connectors", och "Brand Kit skills allow you to share skills with anyone who has access to the Brand Kit". Hur skills fästs i ett kit beskrivs inte. [OVERIFIERAT] (mekanismen)

### 1.2 PowerPoint: dokumenterade förmågor

| Förmåga | Dokumenterat via Copilot? | Kräver användaren/admin | Kan en skill styra? | Status |
|---|---|---|---|---|
| Skapa presentation från prompt | Ja. Copilot kan ställa följdfrågor om målgrupp, längd, mall och bilder | – | Ja, med instruktioner (struktur, ton, bildspråk) [OVERIFIERAT] | GA [OFFICIELL] |
| Skapa från fil | **Word-dokument** (bäst under 24 MB). PDF nämns inte | Användaren väljer filen | Ja, instruktioner | [OFFICIELL] |
| Organisationsmall | "start with this file before creating a presentation"; Copilot använder mallens layouter | **Användaren** öppnar mallen först | Skillen kan be användaren öppna rätt mall men kan inte själv ladda en .potx i appen [OVERIFIERAT] | [OFFICIELL] |
| Brand Kit (logotyper, mallar, typsnitt, färger, bilder, ikoner, varumärkesröst, skills) | Ja, via + > Select brand. Strikt läge för varumärkesföljsamhet finns | **Admin/Brand Manager** skapar och publicerar kitet. **Användaren** väljer det. IT styr policyer ("Enterprise Brand Manager and Brand Kit restriction policies") | Indirekt: skills kan ingå i ett kit [OFFICIELL]. En skill kan be användaren välja kit [OVERIFIERAT] | GA med M365 Copilot-licens [OFFICIELL]. "Select brand" rullas ut från mitten av juni 2026 [MILJÖ] |
| Organisationens bildbank | Brand Kit-bilder, SharePoint **Organizational Asset Library (OAL)** kopplat till Brand Kit, eller Templafy via Graph-connector. Rekommendationen är minst 1 000 bilder med metadata | **Admin** | Nej (konfiguration) | [OFFICIELL] |
| Nya bilder, redigera befintliga | Ja | – | Ja | [OFFICIELL] |
| Lägga till eller uppdatera bilder, omstrukturera avsnitt | Ja | – | Ja | [OFFICIELL] |
| Diagram | Bara som exempelprompt ("add a chart on a new slide using data from…") | – | Troligen via instruktioner [OVERIFIERAT] | [OFFICIELL] (exempel) |
| SmartArt | Bara som exempelprompt ("replace bullet list with a SmartArt timeline") | – | Troligen [OVERIFIERAT] | [OFFICIELL] (exempel) |
| Interaktiva bilder (dashboards, tidslinjer) | Ja | – | Troligen [OVERIFIERAT] | [OFFICIELL] |
| Animationer, övergångar, Designer, talaranteckningar, tabeller | **Nämns inte** som förmågor på Copilot-sidorna. GA-bloggen nämner animationer bara som ett exempel på appförståelse | Användaren gör det själv i appen | Okänt [OVERIFIERAT] | – |
| Sammanfatta och svara på frågor om en presentation | Ja | – | Ja | [OFFICIELL] |
| Skriva om och korta befintliga bilder | Allmänt ("update existing content") | – | Ja, instruktioner | [OFFICIELL] (allmänt) |
| Begränsning | "Large or complex presentations may exceed system limits" | – | – | [OFFICIELL] |

### 1.3 Excel: dokumenterade förmågor

Lägen: **Allow editing** (standard), **Plan** och **Chat only**. Redigeringsläget finns i Windows, Mac och webben; på iPad och iPhone är det "rolling out". Kräver att Calculation Options är satt till **Automatic**. Fungerar inte med SharePoint-bibliotek som kräver utcheckning eller med Strict Open XML. [OFFICIELL]

| Förmåga | Dokumenterat via Copilot? | Kan en skill styra? | Status |
|---|---|---|---|
| Diagram | "Create and edit charts, PivotTables, and shapes", med redigerbara och uppdateringsbara länkar till källdata. Inbyggd @chart-design | Ja, instruktioner. Office.js-skript i preview | [OFFICIELL] |
| Kartdiagram (filled map) | **Nämns inte** | Möjligen via Office.js-skript, men inte verifierat att API:t finns [OVERIFIERAT] | – |
| Pivottabeller | Ja | Ja | [OFFICIELL] |
| Villkorsstyrd formatering, datavalidering, kantlinjer, format | Ja | Ja | [OFFICIELL] |
| Formler över flera blad | Ja ("Generate data and formulas") | Ja | [OFFICIELL] |
| Dashboards, planeringsverktyg, mallar från grunden | Ja | Ja. Microsofts exempel på en Excel-skill är just en dashboard ("Workbook output") | [OFFICIELL] |
| Teman och varumärke | @theme-design, @brandkit. Brand Kit kan användas i Excel enligt Brand Kit-FAQ | Ja | [OFFICIELL] |
| Python i Excel | Ingår inte i Copilot-redigeringen. FAQ: "advanced data analysis with Python ... do not currently have an analog capability in Copilot". Python i Excel som egen funktion är GA i Windows (äldre blogg) | Nej, inte via Copilot-skill [OVERIFIERAT] | [OFFICIELL]/[MILJÖ] |
| COPILOT()-funktionen | **Borttagen 2026-09-14**. Ger `#NAME?` vid omräkning | – | [OFFICIELL] |
| Språk | Cirka 45 promptspråk enligt FAQ:n. Om svenska ingår har inte kontrollerats [OVERIFIERAT]. Ett sökutdrag från skills-sidan sade att "Excel skills currently work only in English", men det stod inte i den hämtade sidversionen [OVERIFIERAT] | – | – |

**Utvecklarskills för Excel (preview)** [PREVIEW]:

- `SKILL.md` ska ha `metadata.tags: excel`.
- Avsnittet "Workbook output" ersätter "Output Format", och ett avsnitt "Common pitfalls" rekommenderas.
- JavaScript-skript i `scripts/` som anropar `Excel.run(...)`. De får inte anropa `Office.onReady`.
- Två referensfiler rekommenderas: datavakter, och riktlinjer för att köra i respektive utanför Excel.
- Inget `extensions`-block behövs i manifestet; Copilot i Excel skapar runtime själv. Därför går det inte att kräva en viss requirement set.
- Kräver version 2608 (Build 20305.20002) eller senare, kanalerna Beta eller Current Channel (Preview). "Don't use them in a production Copilot extension."

### 1.4 Word: dokumenterade förmågor

| Förmåga | Dokumenterat | Status |
|---|---|---|
| Edit with Copilot: skapa, förfina, formatera, sammanfatta och omorganisera i dokumentet; Auto Rewrite; text till tabell; infoga genererad bild | Ja (Word för M365 och Mac) | [OFFICIELL] |
| Inbyggda format | Sökresultat från supportsidan anger att Word använder "Word's built-in styles". Det stod inte på den hämtade sidversionen | [OVERIFIERAT] |
| Utkast från filer | Välj filer med "/", upp till 20 referenser. Kan utgå från en mall eller ett befintligt dokument och behålla formatering och struktur | [OFFICIELL] (copilot-word, via sökutdrag) |
| Respekterar spåra ändringar; kan inte skapa nya filer från Word-panelen | Sökutdrag från supportsidan | [OVERIFIERAT] |
| Egna skills i Word | Inte dokumenterat | [OVERIFIERAT] |
| Deklarativa agenter i Word | Stöds | [OFFICIELL] |

**Agentiska förmågor i Word, Excel och PowerPoint** ("Agent Mode", numera "Edit with Copilot") är **GA sedan 2026-04-22**, med följande formuleringar i GA-bloggen [OFFICIELL]:

- de är "the default experience" för Microsoft 365 Copilot och Microsoft 365 Premium, och finns även för Personal och Family
- "respecting your company's templates"
- "preferences about structure, style, and brand are respected"

Edit with Copilot använder delvis Anthropic-modeller ("custom multi-agent approach"). [OFFICIELL]

---

## 2. Filgenerering från skill-skript i sandboxen

Källa: Learn "Skills in declarative agents" (2026-11-19). Samma sandbox och paketlista gäller för agentskills och Chat-skills. [OFFICIELL]

| Kategori | Paket och verktyg (verbatim) |
|---|---|
| Dokument och kalkylblad | `python-docx`, `python-pptx`, `openpyxl`, `xlsxwriter`, `docx`, `pptxgenjs`; LibreOffice, Pandoc |
| PDF | `pypdf`, `pymupdf`, `pdfplumber`, `reportlab`, `pdf-lib`, `pdfjs-dist`; Poppler, Ghostscript |
| Data | `numpy`, `pandas`, `scipy`, `scikit-learn` |
| Diagram | `matplotlib`, `plotly`, `seaborn` |
| Bild och vektor | `pillow`, `sharp`; ImageMagick, **Inkscape** |
| OCR | `pytesseract`, `ocrmypdf`; Tesseract |
| Övrigt | FFmpeg, TeX Live, `jq`, TypeScript, `ts-node`, Jupyter, Playwright |

- Inget nätverk (utom vid webbläsaranvändning). Ingen paketinstallation. Inga autentiserade anrop. Connectors och MCP kan inte anropas från skript. [OFFICIELL]
- "Service updates can change package availability and versions." [OFFICIELL]
- Nedladdningsbara filer: kodtolken (Code Interpreter) "can generate and host downloadable files … spreadsheets, or documents". Copilot lägger automatiskt in en nedladdningslänk. Filerna finns **bara under den aktiva sessionen**. [OFFICIELL]
- Kodtolken finns för användare med M365 Copilot-licens och för Copilot Chat-användare "without metered usage enabled". Den är alltid på i Agent Builder och på som standard för in-context-agenter. [OFFICIELL]/[MILJÖ]
- Copilot Studio (Copilot-harness, preview): skapade filer visas som ett filkort med Download-knapp. Högst 10 MB per fil, 28 dagars lagring. Dokumenterade paket är `python-docx`, `openpyxl`, `python-pptx`, `reportlab`, `pandas` och `matplotlib`. [OFFICIELL]/[PREVIEW]
- Cowork skapar Word-, Excel-, PowerPoint- och PDF-filer i OneDrive/SharePoint, kan redigera befintliga Office-filer på plats med versionshistorik, och har "Download All" som zip. [OFFICIELL]
- **Inte dokumenterat**: om Copilot i PowerPoint kör en skills `.py`/`.js` i appen. Sidan säger bara att filtyperna accepteras i zip. [OVERIFIERAT]

---

## 3. Paket och manifest

### 3.1 Manifestversioner och schema

Schemafilerna hämtades 2026-12-08 från `https://developer.microsoft.com/json-schemas/teams/v{1.28,1.29,1.30,1.31}/MicrosoftTeams.schema.json`. Alla fyra gav HTTP 200. [OFFICIELL]

| Version | Används i dokumentation | `agentSkills` | `copilotAgents` | Skillnad mot 1.28 på rotnivå |
|---|---|---|---|---|
| 1.28 | Cowork-guidens handskrivna exempel | Ja (högst 20, `folder` högst 256) | Ja | – |
| 1.29 | `wiqd plugin create`. `agentConnectors` är enbart URL; `mcpToolDescription` valfri | Ja | Ja | Inga nya rotegenskaper |
| 1.30 | PowerPoint "Deploy organization skills" | Ja | Ja | Inga nya rotegenskaper |
| 1.31 | Ingen Learn-sida hittades | Ja | Ja | Inga nya rotegenskaper |

- Obligatoriskt i roten: `manifestVersion`, `version` (semver), `id` (GUID), `developer`, `name`, `description`, `icons`, `accentColor`. `additionalProperties: false`. [OFFICIELL]
- `developer` kräver `name` (högst 32 tecken), `websiteUrl`, `privacyUrl` och `termsOfUseUrl`. `name.short` får vara högst 30 tecken och `full` högst 100. `description.short` högst 80 och `full` högst 4 000. [OFFICIELL]
- Ikoner: `color.png` 192×192 och `outline.png` 32×32 (transparent, vit kontur). Båda krävs. [OFFICIELL]
- `copilotAgents.declarativeAgents`: exakt 1 post med `{ "id", "file" }`. [OFFICIELL]
- `declarativeAgent.json` v1.9: obligatoriskt är `version` (const `"v1.9"`), `name` och `description`. `agent_skills` får ha högst 8 poster `{ "folder": "…" }` (andra nycklar bara `x-*`). `instructions` högst 8 000 tecken. Schema-URL: `https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.9/schema.json`. v1.10 finns inte (404). [OFFICIELL]

### 3.2 Validering

| Verktyg | Vad det gör | Offline? |
|---|---|---|
| `wiqd plugin validate` | "the offline static check over the declarative-agent surface". En plugin med bara skills passerar "with nothing to check" | **Ja** [OFFICIELL] |
| `wiqd plugin validate --mode deep` | Paketerar och validerar zipfilen mot "the same App Validation Library the upload uses" (ASKILL-koder). "runs these same rules locally" | Lokalt enligt dokumentationen. Om inloggning eller provision krävs först är [OVERIFIERAT] |
| `atk validate --validate-method validation-rules` (eller `--package-file`) | Manifestschema, valideringsregler eller testfall | Okänt [OVERIFIERAT]. Obs: Agents Toolkit-CLI-sidan säger att Toolkit är "deprecated for Teams agent and app development"; Learn rekommenderar WIQD för deklarativa agenter och plugins |
| Egen JSON Schema-validering mot schemafilerna ovan | Struktur | Ja (schemafilerna kan cachas) [OVERIFIERAT] (metod) |

ASKILL-regler [OFFICIELL]:

- M001: `folder` krävs
- M002: högst 20 skills
- M003: högst 256 tecken
- P001: mappen finns i zipfilen
- P002: `SKILL.md` finns
- P003: giltig YAML
- P004: `name` finns
- P005: `description` finns
- P006: `name` är lika med mappnamnet
- P007: `name` är kebab-case
- P008: inga dubbletter

Companion-regler: 20 filer, 5 MB per fil och 10 MB totalt.

### 3.3 Agents Toolkit för deklarativ agent med skills

- Miljövariabeln `TEAMSFX_AGENT_SKILLS=true` krävs. Kommandon: `atk add skill --name … --description …` eller `atk add skill --from <mapp>`, och sedan `atk provision --env local`. [OFFICIELL] [PREVIEW] (flagga)
- Skills läggs till som **mappar, inte zip**. Hela app-paketet får vara högst 10 MB, högst 8 skills, djup högst 3 och högst 350 filer. [OFFICIELL]
- Tenanten måste tillåta uppladdning av egna appar ("Upload custom apps"), annars misslyckas Provision. Government-tenanter kan inte publicera via Agents Toolkit. [OFFICIELL]/[MILJÖ]
- WIQD-vägen `wiqd agent add skill` kräver feature-flaggan `agent-skills` (avstängd som standard). [OFFICIELL]

---

## 4. Distribution i organisationen (admin)

| Fråga | Svar | Klass |
|---|---|---|
| Var laddar admin upp? | **Agents > Tools > Registry > Upload** (plugins och skills). PowerPoint-sidan beskriver i stället **Agents > All agents > ... > Add agent**, och Cowork-guiden **Manage apps > Upload custom app > ... > Add agent**. Alla tar emot samma zipformat | [OFFICIELL] (navigationen skiljer sig mellan sidorna) |
| Paketformat | M365-app-paket: `manifest.json` + `color.png` + `outline.png` + `skills/<namn>/SKILL.md`. Admin kan inte ladda upp en lös SKILL.md; "a developer needs to package it into a manifest file" | [OFFICIELL] |
| Avgränsning till användare och grupper | Ja: **All users / No users / Specific users and groups**, per paket (inte per skill i paketet) | [OFFICIELL] |
| Blockera eller tillåta | Block per plugin- eller skillpaket. Organisationsnivå per utgivarkategori (Microsoft / your organization / certified external publishers) under **Agents > Settings > Agent and plugin access** | [OFFICIELL] |
| Begäran om åtkomst | Användaren ser "blocked by your organization's policy" och kan välja **Request access**. Admin godkänner under **Agents > Tools > Requests** | [OFFICIELL] |
| Godkännandeflöden | Cowork-delning med enskilda personer kräver inget admingodkännande. **Org-wide sharing requires admin approval.** `wiqd plugin share` hamnar under "Shared with me" och admin-uppladdning under "Discover" | [OFFICIELL] |
| Adminroller | **AI Administrator** eller **Global Administrator** för MCP-godkännande och tenant-consent. Vilken minsta roll som krävs för ren skill-uppladdning anges inte uttryckligen; agenthantering kräver en roll med behörighet för M365-, Copilot- eller Agent 365-inställningar | [OFFICIELL]/[OVERIFIERAT] (minsta roll för skill-uppladdning) |
| Hur användaren ser org-skills | PowerPoint: under **+ > Choose skills**, och bara för användare som ingår i distributionen. Cowork: admin-distribuerade plugins är "automatically available to you and can't be removed" | [OFFICIELL] |
| Tid tills de syns | Anges inte för skills. MCP-servrar: upp till 30 min i Copilot Studio | [OFFICIELL] |
| Information Barriers | Skills stöds inte i Chat i IB-tenanter. Plugin- och skillhantering stöds inte; uppladdning blockeras | [OFFICIELL] |
| Lagring och känslighet | SharePoint Embedded (Chat- och agentskills), med känslighetsetiketter. DKE stöds inte. PowerPoint- och Excel-skills ligger i användarens OneDrive | [OFFICIELL] |
| Datahemvist | Claude-modeller i Copilot, Researcher, Copilot Studio och Copilot i M365-appar "are currently excluded from the EU Data Boundary". De är **avstängda som standard i EU/EFTA/UK** och kan slås på av AI-admin under Copilot > Settings > AI providers operating as Microsoft subprocessors. Ändringar i den inställningen träder i kraft **2026-12-09**. Cowork inom EU Data Boundary: "only GPT models are supported" | [OFFICIELL]/[MILJÖ] |

---

## 5. Copilot Studio

- Skills kan laddas upp som `.md` eller zip med `SKILL.md`. **Download** ger bara en Markdown-fil, inte resursfilerna. Översikten nämner export "as Markdown files or skill packages". [OFFICIELL]
- Skills kan delas inom organisationen (preview): **Share** med personer eller grupper och **Browse skills** för att lägga till delade skills som snapshot med uppdateringsnotiser. [PREVIEW]
- **Power Platform-lösningar (solution packages) nämns inte** i skills-dokumentationen. Det finns inget dokumenterat exportformat för lösningar som vi kan generera. [OVERIFIERAT] (frånvaro)
- Kostnad: Copilot-harness-agenter är användningsbaserade, och "using, building, testing, and evaluating agents might consume Copilot Credits". [OFFICIELL]
- Inbyggda skills för att analysera `.csv`, `.docx`, `.html`, `.md`, `.pdf`, `.pptx` och `.xlsx` ("create charts" för Excel). [OFFICIELL]
- Begränsningar: inga storleksgränser anges. Beskrivningen får inte vara "too long". UTF-8 utan BOM. [OFFICIELL]

---

## 6. Gränser per yta (omverifierade 2026-12-08)

| Yta | Skills | Storlek | Filer | Djup | Tecken | Tillåtna typer |
|---|---|---|---|---|---|---|
| Chat (personlig) | – | Inte angivet | Inte angivet | "Keep shallow" | SKILL.md under 20 000 (rekommendation) | Lista i `plattformar.md`; **ingen .svg och ingen .geojson** |
| Agent Builder | 8 per agent | zip högst 50 MB, fil högst 25 MB | högst 350 | 3 | Instruktioner under 20 000 | Samma lista som Chat |
| Agents Toolkit | 8 per agent | App-paket högst 10 MB | högst 350 | 3 | Agentinstruktioner högst 8 000 | Samma lista |
| App-paket (`agentSkills`) | högst 20 per paket | Companion: 5 MB per fil, 10 MB totalt per skill | högst 20 companion-filer per skill | – | `folder` högst 256 | – |
| Cowork personligt | högst 50 | Som ovan | Som ovan | – | Anpassade instruktioner högst 20 KB | Bifogat: bred lista inklusive `.svg` |
| PowerPoint zip | Inte angivet | Inte angivet | Inte angivet | Nästlade zip-filer stöds inte | – | md, txt, csv, json, xml, html, **svg**, py, js ("not limited to"); **inte PNG eller PDF** |
| Excel | Inte angivet | Inte angivet | Inte angivet | – | – | `scripts/`, `references/`, `assets/` |
| Copilot Studio | Inte angivet | Skapad fil högst 10 MB | – | – | Beskrivningen får inte vara för lång | md eller zip |

`.geojson` nämns inte för någon yta. Paket bör därför använda `.json` om geodata ska bäddas in. [OVERIFIERAT] (rekommendation)

---

## 7. Andra leverantörer (kort)

**OpenAI (ChatGPT).** "Skills in ChatGPT" finns för Business, Enterprise, Healthcare och Edu. Uppladdning sker via Add > Upload from your computer, med skanning som kan ge "Needs Review" eller "Blocked". Skills kan delas och publiceras i ett **workspace library**. Admin styr per roll vem som får skapa, använda, ladda upp, dela, publicera och installera (Permissions & roles), och kan ladda upp, ladda ned och radera skills på adminsidan Skills. Skills är avstängda som standard i Enterprise och Edu; OpenAI planerade att slå på dem som standard från 2026-07-23. Sidan namnger inga inbyggda Office-skills (bara skill-creator). Källa: help.openai.com/en/articles/20001066 ("Updated 7 days ago", inget exakt datum). [OFFICIELL] Office-filgenerering via skills är [OVERIFIERAT]. Codex-skills: se `plattformar.md`.

**Google (Gemini app och Workspace).** Skills bygger på "the open, Markdown-native SKILL.md standard". De rullades ut i Workspace-appar med start 2026-10-05 (Rapid) och 2026-10-19 (Scheduled); "Skills in Workspace have started rolling out" (uppdatering 2026-11-09). Utgåvor: Business och Enterprise Starter, Standard och Plus m.fl. Endast användare över 18 år. Skills synkas **inte** mellan Gemini-appen och Workspace. Docs har en skill-byggare. Gems ersätts av skills (borttagning tidigast 2027-03-01). Enligt Workspace-bloggen kan admin "curate, manage, and distribute verified organizational skills", och hanteringen sker i Agent Registry. Källa: workspaceupdates.googleblog.com/2026/09/skills-gemini-app-workspace.html (2026-09-30, uppdaterad 2026-11-09). [OFFICIELL] Att Slides och Sheets namnges uttryckligen som skill-ytor bekräftades inte på sidan [OVERIFIERAT]. Gemini CLI: se `plattformar.md`.

**Anthropic (Claude-appar).** Inbyggda "Anthropic skills" ger "enhanced document creation for Excel, Word, PowerPoint, and PDF files". De finns på Free, Pro, Max, Ultra, Team och Enterprise och kräver kodexekvering (support.claude.com/en/articles/12512176, 2026-10-30). Organisationsdistribution på Team och Enterprise: ägare laddar upp en zip med `SKILL.md` under Organization settings > Plugins & skills (flikarna Policy, Inventory och Requests). Skillen provisioneras då direkt till alla. **Enterprise kan rikta skills till grupper genom att bunta dem i en plugin.** Publiceringsläget kan vara "Requires review", "Open" eller "Off". Ett katalogavsnitt "Organization skills" finns, och Enterprise kan slå på skanning. Användare kan stänga av provisionerade skills för egen del men inte ta bort dem (support.claude.com/en/articles/13119606, "Updated over 3 weeks ago"). [OFFICIELL]

---

## 8. Konsekvenser för AI-verkstaden

### 8.1 Vad en skill realistiskt kan styra

| Kategori | Office-förmågor | Krav |
|---|---|---|
| **Enbart instruktioner** (fungerar i PowerPoint- och Excel-appen, Chat, agenter och Cowork) | Disposition och berättarstruktur för presentationer; klarspråk och ton; antal bilder och textmängd per bild; uppmaning att använda diagram eller SmartArt-tidslinje; omskrivning och kortning av befintliga bilder; frågeförberedelse; granskning. I Excel: diagramval, pivottabeller, villkorsstyrd formatering, formler, datavalidering och dashboardlayout ("Workbook output"), datavakter ("Do not invent missing data") | Copilot-licens. PowerPoint/Excel: skillen ligger i användarens OneDrive Skills-mapp eller distribueras av admin |
| **Skript i sandboxen** (Chat, agenter, Cowork, Studio; inte dokumenterat i PowerPoint-appen) | Deterministisk generering av `.pptx` (python-pptx/pptxgenjs), `.docx` (python-docx/docx), `.xlsx` (openpyxl/xlsxwriter) med exakta format, diagram (matplotlib/plotly), SVG→PNG (Inkscape/ImageMagick), PDF. Resultatet blir en **nedladdningsbar fil som bara finns under sessionen** | Inget nätverk: all referensdata och alla mallar måste ligga i skillen. Kontrollera tillåtna filtyper per yta |
| **Office.js-skript i Excel** | Skriva direkt i arbetsboken (blad, diagram, format) | **Preview**, kräver Insider-kanal. Inte för produktion 2026-12 |
| **Kräver användarhandling** | Öppna organisationsmallen innan skapande; välja Brand Kit (+ > Select brand); välja skill (+ > Choose skills / @namn); animationer, övergångar, Designer och talaranteckningar (inte dokumenterat som Copilot-förmågor); slå på Calculation = Automatic i Excel; spara och flytta genererade filer | – |
| **Kräver admin** | Brand Kit-policyer och Official kits; OAL- och Templafy-koppling; org-distribution av skills; utgivarkategorier; Anthropic-modeller i EU (Edit with Copilot och Cowork kan påverkas); "Upload custom apps" för sideload; Information Barriers stänger ute skills | – |

**Designregler för AI-verkstadens Office-skills** (slutsatser, [OVERIFIERAT] som helhet):

1. Skriv en kärna med bara instruktioner som fungerar i appen. Lägg skriptdelen som ett valfritt spår med tydliga villkor ("Kör `scripts/bygg_pptx.py` endast när användaren ber om en nedladdningsbar fil och du kör i Chat eller Cowork; i PowerPoint-appen: redigera presentationen direkt").
2. Lägg ett avsnitt "Om du kör utanför appen" i varje skill, enligt Microsofts Excel-mönster.
3. Bädda inte in `.png` eller `.pdf` om skillen ska fungera i PowerPoint-appen. Använd `.svg` eller textformat där. För Chat och Agent Builder gäller omvänt att `.svg` inte är tillåtet. **Bygg därför separata varianter per yta, eller använd bara textformat (`.md`, `.json`, `.csv`, `.py`, `.js`).**
4. Håll varje skill inom de strängaste gränserna: högst 20 companion-filer, 5 MB per fil, 10 MB totalt, djup 3, SKILL.md under 20 000 tecken och `description` högst 1 024 tecken.
5. Lägg in `metadata.tags` (t.ex. `powerpoint`, `excel`) för Office-skills. Detta är dokumenterat för Excel.

### 8.2 Paketspecifikationer

**(a) Agent Builder-bunt (och personlig uppladdning i Chat).** En zip per skill med `SKILL.md` i roten och ingen extra mappnivå. Fältet `name` måste vara lika med det avsedda mappnamnet. [OFFICIELL]

```text
presentation-klarsprak.zip
├── SKILL.md
├── references/
│   └── bildregler.md
└── scripts/
    └── bygg_pptx.py
```

```markdown
---
name: presentation-klarsprak
description: "Bygg eller granska en presentation för offentlig sektor i klarspråk: disposition, högst 40 ord per bild, diagram i stället för tabeller. Använd när användaren ber om bilder, presentation eller PowerPoint."
metadata:
  version: 1.0.0
  tags: powerpoint
---
```

**(b) Deklarativ agent, app-paket via Agents Toolkit.** [OFFICIELL] för struktur och fält. Kombinationen `agentSkills` + `copilotAgents` i samma manifest tillåts av schemat; om det är meningsfullt är [OVERIFIERAT].

```text
appPackage/
├── manifest.json
├── declarativeAgent.json
├── color.png            (192×192)
├── outline.png          (32×32, transparent, vit kontur)
└── skills/
    └── presentation-klarsprak/
        └── SKILL.md
```

`manifest.json`:

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/teams/v1.28/MicrosoftTeams.schema.json",
  "manifestVersion": "1.28",
  "version": "1.0.0",
  "id": "00000000-0000-0000-0000-000000000000",
  "developer": {
    "name": "AI-verkstaden",
    "websiteUrl": "https://example.se",
    "privacyUrl": "https://example.se/integritet",
    "termsOfUseUrl": "https://example.se/villkor"
  },
  "name": { "short": "Presentationshjälpen", "full": "AI-verkstaden Presentationshjälpen" },
  "description": {
    "short": "Klarspråkspresentationer för offentlig sektor",
    "full": "Agent som bygger och granskar presentationer i klarspråk med AI-verkstadens metodskills."
  },
  "icons": { "color": "color.png", "outline": "outline.png" },
  "accentColor": "#2B579A",
  "copilotAgents": {
    "declarativeAgents": [ { "id": "presentationshjalpen", "file": "declarativeAgent.json" } ]
  }
}
```

`declarativeAgent.json`:

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.9/schema.json",
  "version": "v1.9",
  "name": "Presentationshjälpen",
  "description": "Bygger och granskar presentationer i klarspråk.",
  "instructions": "Använd skillen presentation-klarsprak när användaren vill skapa, korta eller granska en presentation.",
  "capabilities": [ { "name": "CodeInterpreter" } ],
  "agent_skills": [ { "folder": "./skills/presentation-klarsprak" } ]
}
```

Bygg med `TEAMSFX_AGENT_SKILLS=true atk add skill --from ./skills/presentation-klarsprak`, sedan `atk package` och `atk provision --env local`.

**(c) Cowork- och plugin-app-paket (även för PowerPoint-org-skills och Chat-plugins).** [OFFICIELL]

```text
ai-verkstaden-office.zip
├── manifest.json
├── color.png
├── outline.png
└── skills/
    ├── presentation-klarsprak/SKILL.md
    └── excel-dashboard-kommun/
        ├── SKILL.md
        ├── references/datavakter.md
        └── scripts/skapa-dashboard.js
```

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/teams/v1.28/MicrosoftTeams.schema.json",
  "manifestVersion": "1.28",
  "version": "1.0.0",
  "id": "00000000-0000-0000-0000-000000000000",
  "developer": {
    "name": "AI-verkstaden",
    "websiteUrl": "https://example.se",
    "privacyUrl": "https://example.se/integritet",
    "termsOfUseUrl": "https://example.se/villkor"
  },
  "name": { "short": "Office-metoder", "full": "AI-verkstaden Office-metoder" },
  "description": {
    "short": "Metodskills för presentationer och kalkylblad",
    "full": "Kvalitetssäkrade skills för PowerPoint och Excel i offentlig sektor."
  },
  "icons": { "color": "color.png", "outline": "outline.png" },
  "accentColor": "#2B579A",
  "agentSkills": [
    { "folder": "./skills/presentation-klarsprak" },
    { "folder": "./skills/excel-dashboard-kommun" }
  ]
}
```

Om versionen: Cowork-guiden använder 1.28, wiqd 1.29 och PowerPoint-guiden 1.30. För paket med bara skills är `agentSkills` identisk i 1.28–1.31. **Rekommendation: 1.28 med motsvarande `$schema`.** Byt till 1.30 om PowerPoint-uppladdningen skulle avvisa 1.28. Det bör provas i en testtenant. [OVERIFIERAT] (rekommendationen)

**(d) Admin-uppladdning.** Samma zip som (c). Steg [OFFICIELL]:

1. M365 admin center > **Agents > Tools > Registry > Upload** (alternativt Agents > All agents > ... > Add agent).
2. Granska komponenterna och välj **Scope users**: All users eller Specific users or groups.
3. Välj **Install**. Kontrollera sedan under **Agents > Settings > Agent and plugin access** att kategorin "your organization" är tillåten.
4. Verifiera med en testanvändare i PowerPoint (+ > Choose skills), Excel (@namn), Chat och Cowork (Plugins > Discover).

Exportkrav för byggsystemet (tillägg till `plattformar.md`):

- `dist/m365/office/<plugin>.zip` med manifestet ovan.
- Kontroll per skill: ingen `.png` eller `.pdf` om `tags` innehåller `powerpoint`, och ingen `.svg` om skillen även ska till Chat eller Agent Builder.
- Skriptspår som klarar sig utan nätverk.
- JSON Schema-validering offline mot cachade schemafiler (v1.28 och DA v1.9) plus egna ASKILL-kontroller (P001–P008, companion-gränser).

---

## 9. Motsägelser och ändringar jämfört med `plattformar.md`

| `plattformar.md` | Nytt läge 2026-12-08 |
|---|---|
| "Notebooks/Pages: inget stöd hittades". Office-apparna nämns inte | **PowerPoint och Excel laddar SKILL.md direkt**, med OneDrive-lagring och admin-distribution (PowerPoint GA) |
| Manifest 1.28 (handskrivet) och 1.29 (wiqd) | Även **1.30** används i officiell dokumentation (PowerPoint) och **1.31** finns som schema. `agentSkills` är oförändrad |
| `.svg` saknas i tillåtna filtyper | Stämmer för Chat och agenter, men **PowerPoint-zip tillåter `.svg` och avvisar PNG och PDF** |
| "Sandboxen har … python-docx, openpyxl, pypdf, matplotlib" | Fullständig lista: **python-pptx**, xlsxwriter, pptxgenjs, LibreOffice, Pandoc, Inkscape m.fl. |
| Cowork: "M365 Copilot-licens per användare" | Licens krävs fortfarande enligt utvecklarguiden, men Cowork **debiteras användningsbaserat** och admin kan begränsa via spending policies (FAQ 2026-12-02). I EU Data Boundary stöds bara GPT-modeller |
| Admin-uppladdning: Agents > Tools > Registry > Upload | Stämmer, men PowerPoint- och Cowork-sidorna anger andra menyvägar till samma funktion |
| – | Excels COPILOT()-funktion är borttagen (2026-09-14). Python-analys ingår inte i Copilot-redigeringen i Excel |
| – | Agents Toolkit-CLI-sidan anger att Toolkit är "deprecated for Teams agent and app development". För Copilot-agenter och plugins rekommenderar Learn WIQD |

---

## 10. Källor (åtkomst 2026-12-08)

Microsoft – Office-ytor

- https://support.microsoft.com/en-us/powerpoint/copilot/copilot-in-powerpoint-skills (inget datum)
- https://support.microsoft.com/en-us/powerpoint/copilot/deploy-organization-skills-for-copilot-in-powerpoint (inget datum)
- https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/brand-kit-and-skills-in-copilot-in-powerpoint/4554932 (Microsoft Copilot Blog, 2026-09-11/14)
- https://support.microsoft.com/en-us/powerpoint/edit-with-copilot-in-powerpoint (Last updated Oct 2026)
- https://support.microsoft.com/en-us/copilot-powerpoint (Last updated Oct 2026)
- https://support.microsoft.com/topic/agent-mode-in-powerpoint-frontier-008f17aa-8e5f-4cda-ba6c-0588000bdad7 (Oct 2026)
- https://support.microsoft.com/en-us/office/copilot-frontier/get-started-editing-with-copilot-in-office (inget datum)
- https://www.microsoft.com/en-us/microsoft-365/blog/2026/04/22/copilots-agentic-capabilities-in-word-excel-and-powerpoint-are-generally-available/ (2026-04-22)
- https://support.microsoft.com/excel/copilot/copilot-in-excel-skills (inget datum)
- https://support.microsoft.com/en-us/office/agent-mode-in-excel-a2fd6fe4-97ac-416b-b89a-22f4d1357c7a (inget datum)
- https://support.microsoft.com/office/frequently-asked-questions-about-agent-mode-in-excel-1cfd906d-40b4-46be-8e2d-65b893e28a02 (inget datum)
- https://support.microsoft.com/en-us/excel/copilot-function (anger borttagning 2026-09-14)
- https://learn.microsoft.com/en-us/office/dev/add-ins/excel/excel-skills (2026-08-14)
- https://support.microsoft.com/en-us/word/edit-with-copilot-in-word (inget datum)
- https://support.microsoft.com/en-us/copilot-word (sökutdrag; inte helt hämtad)
- https://support.microsoft.com/en-US/Microsoft-365-Copilot/create-and-manage-official-brand-kits-in-the-microsoft-365-copilot-app (Oct 2026)
- https://support.microsoft.com/microsoft-365-copilot/configure-brand-kit-access-and-governance (Nov 2026)
- https://learn.microsoft.com/en-us/sharepoint/enable-enterprise-brand-images-powerpoint-copilot (2026-08-18)

Microsoft – utveckling, paket och sandbox

- https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills (2026-11-19)
- https://learn.microsoft.com/en-us/plugins/declarative-agent-skills (2026-11-19)
- https://learn.microsoft.com/en-us/plugins/build-declarative-agents-add-custom-skills (2026-11-16)
- https://learn.microsoft.com/en-us/plugins/build-declarative-agents (2026-11-16)
- https://learn.microsoft.com/en-us/plugins/code-interpreter (2026-11-16)
- https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/cowork-plugin-development (2026-11-17)
- https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/cowork-faq (2026-12-02)
- https://learn.microsoft.com/en-us/microsoftteams/platform/toolkit/microsoft-365-agents-toolkit-cli (2026-11-24)
- https://developer.microsoft.com/json-schemas/teams/v1.28/MicrosoftTeams.schema.json, …/v1.29/…, …/v1.30/…, …/v1.31/… (hämtade 2026-12-08)
- https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.9/schema.json (hämtad 2026-12-08; v1.10 ger 404)

Microsoft – admin och styrning

- https://learn.microsoft.com/en-us/plugins/publish (2026-11-16)
- https://learn.microsoft.com/en-us/plugins/deploy-plugin (2026-11-16)
- https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers (2026-11-25)
- https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-registry (sökutdrag)
- https://learn.microsoft.com/en-us/microsoft-365/copilot/connect-to-ai-subprocessor (2026-11-20)

Microsoft – Copilot Studio

- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview (2026-11-27)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing (2026-11-27)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-manage (2026-11-17)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/created-files-overview (2026-12-02)

Andra leverantörer

- https://help.openai.com/en/articles/20001066-skills-in-chatgpt ("Updated 7 days ago")
- https://workspaceupdates.googleblog.com/2026/09/skills-gemini-app-workspace.html (2026-09-30, uppdaterad 2026-10-13 och 2026-11-09)
- https://workspace.google.com/blog/product-announcements/teach-gemini-your-teams-know-hows-with-skills-in-google-workspace (sökutdrag)
- https://support.claude.com/en/articles/12512176-what-are-skills (2026-10-30)
- https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization ("Updated over 3 weeks ago")

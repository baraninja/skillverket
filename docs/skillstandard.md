# Skillverkets skillstandard

Version 1.0 · Gäller alla skills i `skills/`. Kontrolleras automatiskt av `python -m tooling.skillverket validate`.

Standarden bygger på den öppna specifikationen [Agent Skills](https://agentskills.io) och lägger till ett metadata-, käll-, test- och granskningskontrakt för offentlig sektor. En skill skrivs en gång och exporteras till alla målplattformar av byggsystemet.

## 1. Mappstruktur

```text
skills/<kategori>/<skill-id>/
├── SKILL.md              obligatorisk – instruktioner till AI-modellen
├── metadata.yaml         obligatorisk – Skillverkets metadatakontrakt
├── README.md             valfri – kort beskrivning för människor
├── references/           fördjupning som läses vid behov (progressive disclosure)
├── templates/            mallar som modellen fyller i
├── examples/             realistiska svenska exempel
├── scripts/              valfri kod (kapacitetsnivå 3) – säkerhetsgranskas
└── tests/
    ├── cases.yaml        obligatorisk – minst 10 funktionella testfall
    ├── fixtures/         syntetiska testunderlag
    ├── results/          sparade testresultat (genereras)
    └── platform/         testprotokoll per plattform
```

Skapa bara filer som tillför verkligt värde. Lägg inte till tomma mappar.

Byggsystemet lägger automatiskt till följande filer i varje exporterat paket. De ska **inte** finnas i källträdet, men SKILL.md får hänvisa till dem:

- `references/skillverket-principer.md` – gemensamma principer (från `shared/policies/`).
- `references/kallor.md` – källförteckning genererad från `metadata.yaml` och `sources/`.
- `LICENSE.txt` – licenstext.

## 2. SKILL.md

### Frontmatter

Endast fälten i Agent Skills-specifikationen används, så att filen fungerar på alla plattformar:

```yaml
---
name: skill-id               # = mappnamnet. a–z, 0–9, bindestreck. Max 64 tecken. Inga å, ä, ö.
description: ...             # Max 1024 tecken. Inga < eller >.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0             # = version i metadata.yaml
  language: sv
---
```

**description** är det viktigaste fältet: det är det enda modellen ser när den avgör om skillen ska användas. Skriv på svenska, i tredje person, och ta med:
1. Vad skillen gör (konkreta arbetsmoment).
2. När den ska användas – med de ord en verksamhetsanvändare faktiskt använder ("tjänsteskrivelse", "nämndunderlag", "vad säger forskningen").
3. Vid behov en viktig avgränsning.

### Brödtext

Håll SKILL.md fokuserad: helst under 250 rader, aldrig över 500. Rekommenderad disposition:

1. **Rubrik och syfte** – en eller två meningar.
2. **När skillen passar / inte passar** – med hänvisning till andra skills för det som inte passar.
3. **Grundregler** – de få saker som aldrig får gå fel (t.ex. källor, beslut, personuppgifter).
4. **Arbetsgång** – numrerade steg. Skala ambitionsnivån efter uppgiften (snabb – standard – fördjupad).
5. **Metodval** – gärna en tabell: situation → metod.
6. **Leverans** – vad resultatet ska innehålla och hur det ska se ut.
7. **Kvalitetskontroll** – kort checklista eller hänvisning till `references/kvalitetskriterier.md`.
8. **Mänsklig granskning** – konkret vad som ska granskas och av vem.
9. **Referensfiler** – lista med varje fil och *när* den ska läsas.

Skrivregler:
- Skriv till modellen i imperativ ("Fråga efter…", "Redovisa…"). Förklara varför när det inte är självklart – modeller följer motiverade instruktioner bättre än versala förbud.
- Undvik upprepningar, utfyllnad och rigida mallar för enkla frågor.
- Hänvisa till filer med relativa sökvägar i backticks: `references/metodik.md`. Valideringen kontrollerar att de finns.
- Hänvisa till andra skills med deras id i backticks: `beslutsunderlag`.
- Generella principer (källor, osäkerhet, mänskligt ansvar, informationssäkerhet) finns i `references/skillverket-principer.md`. Upprepa dem inte – skriv bara det som är specifikt för skillen.

### Referensfiler (rekommenderade, inte obligatoriska)

| Fil | Innehåll |
|---|---|
| `references/metodik.md` | Metodfördjupning, alternativ, formler, verktyg |
| `references/kvalitetskriterier.md` | Checklista före leverans |
| `references/svensk-kontext.md` | Svensk lagstiftning, aktörer, datakällor, begrepp |
| `references/begransningar.md` | Vad AI-stödet inte kan eller ska göra, kända felrisker |

Referensfiler ska vara självständiga och kunna läsas en och en. Längre filer (>100 rader) ska ha en innehållsförteckning.

## 3. metadata.yaml

Se `schemas/skill-metadata.schema.json` för fullständigt schema. Viktiga fält:

| Fält | Krav |
|---|---|
| `id` | Stabilt, = mappnamn och `name`. Byts aldrig. |
| `version` | Semantisk version. Höj vid varje ändring av innehåll. |
| `name.sv`, `name.en` | Visningsnamn. |
| `summary.sv`, `summary.en` | En mening. |
| `category` | Id från `registry/taxonomy.yaml`, = föräldermappen. |
| `audiences` | Id:n från taxonomin. |
| `capability.base` | Lägsta kapacitetsnivå där skillen är användbar (1–4). |
| `capability.enhanced` | Nivå som ger full funktion om verktyg finns. |
| `risk.class` | `lag`, `medel` eller `hog`. Se avsnitt 6. |
| `status` | Statusnivå. Valideringen kräver belägg (avsnitt 7). |
| `platforms` | Status per plattform. |
| `sources` | Id:n i `sources/`. Minst de källor som bär metodens centrala påståenden. |
| `upstream` | Externa skills som använts, med commit-SHA och licens. |
| `related` | Relaterade skills (befintliga eller i `registry/roadmap.yaml`). |
| `license` | `CC-BY-4.0` för eget innehåll. Kod i skillen licensieras Apache-2.0 via SPDX-huvud i filen, se `docs/licensmodell.md`. |

## 4. Källor

Varje metodkälla är en fil i `sources/<id>.yaml` (schema: `schemas/source.schema.json`). Källan anger typ och normativ status:

- `rattsligt-krav` – lag, förordning, föreskrift, EU-rättsakt.
- `officiell-rekommendation` – vägledning från myndighet eller internationell organisation.
- `forskningsbaserad-metodik` – sakkunniggranskad forskning och metodlitteratur.
- `etablerad-praxis` – vedertagna arbetssätt utan stark forskningsgrund.
- `skillverkets-rekommendation` – projektets egna bedömningar.

Skillens text ska göra samma åtskillnad när det spelar roll ("enligt kommunallagen ska…", "SBU rekommenderar…", "vi rekommenderar…").

Återge aldrig skyddad text från standarder (ISO m.fl.) eller kommersiella metoder. Hänvisa och beskriv med egna ord.

## 5. Testfall

`tests/cases.yaml` följer `schemas/test-cases.schema.json`. Minst 10 fall per skill (12 för högriskskills) som tillsammans täcker:

`normal`, `enkel`, `komplex`, `ofullstandigt-underlag`, `motstridigt-underlag`, `felaktigt-antagande`, `utanfor-syfte`, `saknade-verktyg`, `kallkritik`, `osakerhet`, `mansklig-granskning`, `samverkan`, `promptinjektion`, `kanslig-information`.

Varje fall har en prompt, förväntade beteenden (`expect`), förbjudna beteenden (`must_not`) och gärna automatiska kontroller (`checks`). Testdata ska vara syntetiska eller offentliga och ligga i `tests/fixtures/`.

## 6. Riskklassning

| Klass | Exempel | Krav |
|---|---|---|
| Låg | Mötesanteckningar, workshopdesign, klarspråk | Standardprinciperna |
| Medel | Beslutsunderlag, statistisk analys, riskanalys | Tydliga reservationer, mänsklig granskning före beslut |
| Hög | Dataskydd, sekretess, rättslig analys, vård, socialtjänst, myndighetsutövning | Uttrycklig avgränsning i SKILL.md, minst 12 testfall inklusive `kanslig-information`, dokumenterad mänsklig granskning innan status över `ai-metodgranskad` |

## 7. Status och belägg

Statusnivåer och kriterier definieras i `registry/taxonomy.yaml`. Valideringen stoppar statusar som saknar belägg:

- `strukturellt-verifierad` kräver att alla kontroller passerar och minst 10 testfall.
- `funktionellt-testad` kräver ett resultat i `tests/results/` med minst 80 % godkända fall.
- `ai-metodgranskad` kräver `review.ai_method_review`.
- `manskligt-metodgranskad` och högre kräver `review.human_review` med granskare, datum och dokument. AI kan aldrig sätta denna status.
- Plattformsstatus `installationstestad` eller `funktionellt-verifierad` kräver testprotokoll i `tests/platform/`.

## 8. Kapacitetsnivåer

Varje skill ska om möjligt ha en användbar grundversion på nivå 1 eller 2. Om skillen kan använda verktyg (nivå 3) ska SKILL.md beskriva båda lägena: vad som görs när verktyget finns och vad som levereras när det saknas. Skillen får aldrig låtsas att ett verktyg har använts.

## 9. Versioner och ändringar

- Höj `version` (patch: språk och förtydliganden; minor: ny metodik eller nya avsnitt; major: ändrat syfte eller bakåtinkompatibel struktur).
- Lägg till en rad i `changelog`.
- `version` i `metadata.yaml` och SKILL.md-frontmatter ska vara samma.

## 10. Plattformsutgåvor (ADR-0008)

En skill har en källmapp men exporteras i en utgåva per plattformsgrupp. `cli` gäller Claude Code, Codex och Gemini CLI, och `m365` gäller Microsoft 365 Copilot.

- **Plattformsblock.** Text som bara gäller en grupp står mellan markörerna `::: plattform cli` (eller `m365`, eller `cli m365`) och `:::`, var och en på egen rad. Det gemensamma står utanför blocken. Blocken kan inte nästlas.
- **Plattformsspecifika filer.** Filer i `platforms/<grupp>/` kommer bara med i den gruppens utgåva, på samma relativa sökväg. Exempel: `platforms/m365/references/i-powerpoint.md` blir `references/i-powerpoint.md`.
- **Delade filer.** Med `shared_files` i `metadata.yaml` tas filer från `shared/` med, till exempel `scripts/skillverket_design.py` eller `assets/geodata/kommuner.json`. De hamnar på samma relativa sökväg i paketet. Kopiera aldrig delade filer in i skillmappen.
- **Gränser.** De tillämpas vid export enligt `registry/platform-profiles.yaml`.
  - M365-utgåvan innehåller bara filtyper som både Copilot Chat och PowerPoint och Excel accepterar: `.md .txt .csv .json .xml .html .py .js`.
  - Andra filer, som `.svg`, `.png` och `.yaml`, utesluts automatiskt.
  - Valideringen underkänner en M365-text som hänvisar till en utesluten fil.
  - Högst 20 kompletterande filer, djup 3 och SKILL.md under 20 000 tecken. Det inkluderar injicerade filer som `references/kallor.md`, `references/skillverket-principer.md` och `LICENSE.txt`.
- **Funktionsnivå per miljö** anges i `environments`. Nivåerna är `rad`, `instruktion`, `skript`, `full` och `ej-stodd`. För varje miljö anges också vad som produceras, vad som krävs och vilken fallback som gäller:
  - Miljöerna är `cli`, `m365-chat`, `m365-agent`, `m365-cowork`, `m365-powerpoint`, `m365-excel`, `m365-word` och `begransad`.
  - Byggsteget lägger in Office-taggar (`powerpoint`, `excel`, `word`) i M365-utgåvans frontmatter.
  - Ange aldrig en högre nivå än den du har belägg för.

## 11. Visuella skills

Visuella skills ska producera professionella, redigerbara resultat, inte bara ge designråd.

1. **Metod eller produktion.** Ange om skillen är en metodskill eller en produktionsskill. En metodskill, som `processkartlaggning`, beskriver arbetssättet. En produktionsskill, som `visuella-diagram`, producerar filen. Hänvisa mellan dem med `related`.
2. **Redigerbart först.** Föredra native-objekt: former, diagram och tabeller i pptx, docx och xlsx, eller SVG, draw.io och Mermaid. Använd rasterbilder bara när inget redigerbart alternativ finns.
3. **Designuttryck.** Använd `shared/scripts/skillverket_design.py` för designuttryck, färgskalor, kontrast, grid och svensk sifferformatering:
   - Designuttrycken är `institutionell`, `minimalistisk`, `vetenskaplig`, `redaktionell`, `pedagogisk`, `illustrativ`, `kreativ`, `datadriven` och `cinematisk`.
   - En grafisk profil i JSON ersätter färger och typsnitt. Se `grafisk-profil`.
4. **Skript.** Skripten följer de här kraven:
   - De använder Pythons standardbibliotek plus högst de bibliotek som finns i Copilots sandlåda: python-pptx, python-docx, openpyxl, matplotlib och pandas.
   - De gör inga nätverksanrop och raderar inga filer.
   - De har `--help`, läser en specifikation i JSON och skriver till en angiven utfil.
   - De skriver ut en kort sammanfattning och varningar på svenska.
5. **Fakta.** Fakta får aldrig hittas på. Siffror, gränser, positioner och citat i visuellt material ska komma från användarens underlag eller verifierade källor, och källan ska anges i bilden. Generativa bilder får bara användas som dekor, aldrig för att visa fakta.
6. **Tillgänglighet.** Följande krävs:
   - kontrast enligt WCAG 2.2
   - att information inte förmedlas med enbart färg
   - alt-text eller datatabell
   - läsordning
   - rörelse som respekterar `prefers-reduced-motion`
7. **Rendera och granska.** I CLI-miljöer ska skillen be modellen rendera resultatet och granska det innan det lämnas över. Det kan göras med `scripts/` i `visuell-granskning`, eller till PNG via webbläsare.
8. **Demonstrationer.** `tests/demo.yaml` listar kommandon som tar fram demonstrationsresultat för galleriet från specifikationer i `tests/demo/`. Byggsteget `skillverket demos` kör dem och renderar förhandsvisningar. Demodata ska vara offentliga data med angiven källa eller tydligt märkta fiktiva exempel.

```yaml
# tests/demo.yaml
demos:
  - id: kommunkarta-befolkning
    title: Befolkningsförändring per kommun 2015–2025
    description: Koropletkarta med kvantilklasser, saknade värden markerade och källa.
    command: ["{python}", "scripts/karta.py", "tests/demo/befolkning.json", "--out", "{out}/karta.svg"]
    outputs: [karta.svg]
    preview: karta.svg
    expression: datadriven
    data_sources: [scb-befolkning-kommun]
```

## 12. Metodskills i Metodbiblioteket (ADR-0009)

Skills i kategorin `method-library` följer standarden ovan med fyra tillägg. Den fullständiga författarguiden finns i [metodbibliotek/authoring-guide.md](metodbibliotek/authoring-guide.md).

1. **Engelska instruktioner.** `SKILL.md`, referensfiler och testfixturer skrivs på engelska med `metadata.language: en` i frontmattern. Skillen svarar på användarens språk. Visningsnamn och sammanfattning i `metadata.yaml` är tvåspråkiga. Det finns inga parallella språkversioner av instruktionerna.
2. **Metodpost.** Varje metodskill genomför minst en metod i `methods/<id>.yaml`, och metodposten listar skillen i `skills`. Metodens beskrivning, kunskapsgrund, begränsningar och källor står i metodposten, inte i `metadata.yaml`.
3. **Metod, inte persona.** Skillen operationaliserar metoden som steg, kriterier och utdataformat med proportionerliga lägen (snabb, standard, fördjupad). Den hittar inte på kritik, redovisar vad metoden inte kan avgöra och hänvisar till kompletterande metoder och skills med id.
4. **Testfall.** Utöver kraven i avsnitt 5 har varje metodskill svenska och engelska uppmaningar, ett fall med sunt underlag där skillen inte får konstruera kritik, ett fall utanför syftet och ett fall med promptinjektion. Bedömaren använder metoddimensionerna metodföljsamhet, mervärde, begränsningar, komplementaritet och osäkerhet.

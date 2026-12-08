# AI-verkstadens skillstandard

Version 1.0 · Gäller alla skills i `skills/`. Kontrolleras automatiskt av `python -m tooling.aiv validate`.

Standarden bygger på den öppna specifikationen [Agent Skills](https://agentskills.io) och lägger till ett metadata-, käll-, test- och granskningskontrakt för offentlig sektor. En skill skrivs en gång och exporteras till alla målplattformar av byggsystemet.

## 1. Mappstruktur

```text
skills/<kategori>/<skill-id>/
├── SKILL.md              obligatorisk – instruktioner till AI-modellen
├── metadata.yaml         obligatorisk – AI-verkstadens metadatakontrakt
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

- `references/ai-verkstaden-principer.md` – gemensamma principer (från `shared/policies/`).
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
  publisher: AI-verkstaden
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
- Generella principer (källor, osäkerhet, mänskligt ansvar, informationssäkerhet) finns i `references/ai-verkstaden-principer.md`. Upprepa dem inte – skriv bara det som är specifikt för skillen.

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
| `license` | `CC-BY-4.0` för eget innehåll (föreslagen licens, se `docs/licensmodell.md`). |

## 4. Källor

Varje metodkälla är en fil i `sources/<id>.yaml` (schema: `schemas/source.schema.json`). Källan anger typ och normativ status:

- `rattsligt-krav` – lag, förordning, föreskrift, EU-rättsakt.
- `officiell-rekommendation` – vägledning från myndighet eller internationell organisation.
- `forskningsbaserad-metodik` – sakkunniggranskad forskning och metodlitteratur.
- `etablerad-praxis` – vedertagna arbetssätt utan stark forskningsgrund.
- `ai-verkstadens-rekommendation` – projektets egna bedömningar.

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

# Skillverket

**Skillverket är en öppen och leverantörsoberoende samling AI-färdigheter för offentlig sektor.** Här hittar du exempel, metodstöd och återanvändbara skills som kan inspirera, användas och vidareutvecklas i olika AI-miljöer.

Webbplats: [skillverket.se](https://skillverket.se) · [English README](README.en.md)

En *skill* är en mapp med instruktioner, metodstöd, mallar och exempel som en AI-assistent läser in när uppgiften kräver det. Skillverkets skills täcker utredning, analys och statistik, styrning och uppföljning, juridiskt och förvaltningsrättsligt stöd, kommunikation och klarspråk, HR, upphandling, digitalisering och AI – och visuellt arbete som presentationer, kartor, infografik och rapportdesign. De följer den öppna standarden [Agent Skills](https://agentskills.io) och skrivs en gång för att sedan paketeras för flera plattformar:

| Plattform | Distribution | Skillverkets paket |
|---|---|---|
| Claude Code | Plugin-marketplace i det här repositoryt | Strukturellt verifierade (`claude plugin validate`) |
| OpenAI Codex | Plugin-marketplace och fristående skills | Strukturellt verifierade mot dokumenterat format |
| Antigravity CLI | Plugin direkt från GitHub (`agy plugin install`) | Strukturellt verifierade (`agy plugin validate`) |
| Gemini CLI (företagslicens eller betald API-nyckel) | `gemini skills install` och extensions | Delvis verifierade (format enligt dokumentation) |
| Microsoft 365 Copilot | Zip per skill för Copilot Chat och Agent Builder, app-paket för organisationer | Strukturellt verifierade mot Microsofts scheman och gränser |

Funktionella tester i plattformarna redovisas i [docs/plattformar.md](docs/plattformar.md) och [docs/testresultat/](docs/testresultat/).

Skillverket är byggt för svenska kommuner, regioner och myndigheter, och innehållet är på svenska. Strukturen, kvalitetssystemet och många metoder kan ändå inspirera och återanvändas i andra länder.

**Metodbiblioteket** ([skillverket.se/metodbibliotek](https://skillverket.se/metodbibliotek/)) samlar etablerade metoder, teorier och tankeverktyg i nio områden – perspektiv och kritiskt tänkande, beslutsfattande, kreativitet, strategisk framsyn, problemdiagnos, lärande, förhandling och samarbete, organisationstänkande och vetenskapliga metoder. Varje metod beskrivs på svenska och engelska med teori, användning, exempel, kunskapsgrund, begränsningar och källor, och kan laddas ned som AI-skill. Metodskillsens instruktioner är på engelska och svarar på användarens språk. Se [docs/metodbibliotek.md](docs/metodbibliotek.md) och [ADR-0009](docs/adr/0009-metodbibliotek.md).

## Bra att veta innan du använder en skill

- **Skills är exempel och stöd för arbete, inte garantier för korrekta resultat.** Testa, granska och anpassa dem till din verksamhet.
- **Skills har olika mognad.** Nästan alla är i dag på nivån *Testad*: testfallen har körts mot en AI-modell med minst 80 % godkända. De övriga är på nivån *Exempel*. Ingen skill är ännu granskad av människa. Mognaden står på varje skill, se [kvalitet och status](#kvalitet-och-status).
- **Plattformsstödet varierar.** Det framgår per skill och plattform vad som är paketerat och vad som faktiskt är testat.
- **Bedöm AI-genererade resultat utifrån uppgiftens karaktär och risk.** Skills ersätter inte professionell bedömning, juridisk prövning eller verksamhetens ansvar. Skills inom juridik, sekretess, dataskydd, personalärenden och beslutsstöd har särskilda begränsningar och kräver mänsklig granskning före skarp användning.
- **Skillverket är ett självständigt initiativ.** Trots namnet är det ingen myndighet, och det är inte en produkt från eller godkänt av SKR, någon myndighet eller någon AI-leverantör.

## Snabbstart

**Claude Code**

```text
/plugin marketplace add baraninja/skillverket
/plugin install utredarens-verktygslada@skillverket
```

**Codex**

```bash
codex plugin marketplace add baraninja/skillverket
codex plugin add utredarens-verktygslada@skillverket
```

**Antigravity CLI**

```bash
agy plugin install https://github.com/baraninja/skillverket/tree/main/plugins/utredarens-verktygslada
```

**Gemini CLI** (företagslicens eller betald API-nyckel)

```bash
gemini skills install https://github.com/baraninja/skillverket.git --path plugins/utredarens-verktygslada/skills
```

**Microsoft 365 Copilot:** ladda ner skillens zip från releasen eller webbplatsen. Välj sedan *Agenter → Fler agenter → Lägg till → Ladda upp skill* i Copilot Chat.

**En enskild skill** installeras på samma sätt, med skillens id: `/plugin install enkatanalys@skillverket` eller `codex plugin add enkatanalys@skillverket`.

Fullständiga instruktioner finns i [docs/installation.md](docs/installation.md).

## Innehåll

- **Metodbiblioteket** med drygt 95 metoder och ett sjuttiotal metodskills, en verktygslåda per metodområde ([docs/metodbibliotek.md](docs/metodbibliotek.md)).
- **Verksamhetsskills** i elva kategorier. Fullständig lista finns i [docs/katalog.md](docs/katalog.md).
- **Verktygslådor** för yrkesroller: utredare, analytiker, chefer, HR, kommunikatörer, digitaliseringsstrateger, ekonomer och upphandlare, informationsförvaltare och verksamhetsutvecklare.
- **Förvaltningsskills** som hjälper AI-agenter att utveckla, granska, testa och publicera Skillverket.
- **Källregister** med lagar, vägledningar, standarder och forskning (`sources/`).
- **Upstream-register** över externa skillbibliotek med licens- och säkerhetsbedömning ([UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md)).
- **Roadmap** med 145 planerade skills ([registry/roadmap.yaml](registry/roadmap.yaml)).

## Repositoryts struktur

```text
skills/<kategori>/<skill-id>/   Källan för varje skill (SKILL.md, metadata.yaml, references/, tests/)
methods/                        Metodbiblioteket – en fil per metod (svenska och engelska), gemensam källa för webb, register och verktygslådor
shared/policies/                Gemensamma principer som följer med varje paket (svenska och engelska)
sources/                        Källregister – en fil per metodkälla
registry/                       Taxonomi, verktygslådor, roadmap, upstream-register, projektinställningar
schemas/                        JSON-scheman för metadata, källor, testfall och upstream
tooling/skillverket/                    Validering, bygge, export, säkerhetsskanning, utvärdering, webbplats
plugins/                        GENERERAD: plugin-mappar för Claude Code, Codex, Antigravity och Gemini CLI
skill-plugins/                  GENERERAD: en plugin per skill, för installation av enskilda skills
.claude-plugin/, .agents/       GENERERAD: marketplace-manifest
website/                        Webbplatsens stilmall, skript och textsidor
docs/                           Dokumentation, arkitekturbeslut, research och testresultat
tests/                          Tester av verktygen och jämförande testkörningar
```

## Utveckla

```bash
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -m tooling.skillverket validate            # strukturella kontroller
.venv/bin/python -m tooling.skillverket build               # register, paket, plugins, webbplats
.venv/bin/python -m tooling.skillverket check-reproducible  # bygg två gånger och jämför kontrollsummor
.venv/bin/python -m pytest tests                    # tester av verktygen
.venv/bin/python -m tooling.skillverket eval --provider dry-run   # budgetuppskattning för modelltester
```

Webbplatsen byggs till `dist/stable/site/` och kan öppnas direkt i en webbläsare. Den driftsätts på Cloudflare Workers Static Assets, se [docs/drift-cloudflare.md](docs/drift-cloudflare.md).

Läs [CONTRIBUTING.md](CONTRIBUTING.md), [docs/skillstandard.md](docs/skillstandard.md) och [docs/forfattarguide.md](docs/forfattarguide.md) innan du skapar en skill.

## Kvalitet och status

Varje skill har en mognadsnivå som bygger på dokumenterade tester och granskningar:

| Nivå | Betyder |
|---|---|
| Experimentell | Under utveckling, bara i den experimentella kanalen |
| Exempel | Klarar alla automatiska kontroller och har minst tio testfall. Inte granskad av människa. |
| Testad | Testfallen har körts mot en AI-modell med minst 80 % godkända |
| Granskad | Metodiken är granskad av en namngiven person med relevant kompetens |
| Rekommenderad | Godkänd för pilot eller produktion efter dokumenterad prövning |

Nivåerna grupperar de formella statusarna (från *strukturellt verifierad* till *produktionsklar*). Valideringen stoppar status som saknar belägg, och ingen skill kan märkas som granskad av människa utan ett sparat granskningsprotokoll. Riskklassen avgör vilka försiktighetsåtgärder som gäller. Se [docs/kvalitetssystem.md](docs/kvalitetssystem.md) och testresultaten i [docs/testresultat/](docs/testresultat/).

## Bidra

Alla kan bidra, även utan att programmera: föreslå en skill, rapportera fel, dela metodkunskap, föreslå källor, rapportera plattformstester eller granska innehåll inom ditt sakområde. Läs [CONTRIBUTING.md](CONTRIBUTING.md) och [docs/bidra/](docs/bidra/). Säkerhetsproblem rapporteras enligt [SECURITY.md](SECURITY.md).

## Licens

- **Kod:** Apache-2.0 ([LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt)).
- **Innehåll** (skills, referenser, mallar, dokumentation): CC BY 4.0 ([LICENSES/CC-BY-4.0.txt](LICENSES/CC-BY-4.0.txt)).
- **Data** följer källans villkor, se [NOTICE](NOTICE).
- **Namnet Skillverket** omfattas inte av licenserna, se [varumärkespolicyn](docs/varumarkespolicy.md).
- **Bidrag** tas emot enligt Developer Certificate of Origin (DCO).

Se [LICENSE](LICENSE) och [docs/licensmodell.md](docs/licensmodell.md).

## Styrning

Se [GOVERNANCE.md](GOVERNANCE.md). Ingen extern organisation deltar formellt i projektet i dag.

# Skillverket

**En öppen, kvalitetssäkrad och leverantörsoberoende marketplace för AI-skills i offentlig sektor.**

Skillverket samlar arbetsmetoder, så kallade *skills*, för utredning, analys, statistik, styrning, kommunikation och verksamhetsutveckling i svenska kommuner, regioner och myndigheter. En skill är en mapp med instruktioner, metodstöd, mallar och exempel. En AI-assistent läser in skillen när den behövs. Samma metod fungerar i:

| Plattform | Distribution | Status |
|---|---|---|
| Claude Code | Plugin-marketplace i det här repositoryt | Officiellt stöd för Agent Skills och plugins |
| OpenAI Codex | Plugin-marketplace och fristående skills | Officiellt stöd |
| Gemini CLI | `gemini skills install` och extensions | Officiellt stöd |
| Microsoft 365 Copilot | Zip per skill för Copilot Chat och Agent Builder | Officiellt stöd (kräver Copilot-licens) |

Se [docs/plattformar.md](docs/plattformar.md) för detaljer om vad som är verifierat per plattform.

> **Förhandsversion.** Skillverket är ett självständigt projekt. Trots namnet är det ingen myndighet, och det är inte godkänt av någon myndighet, SKR eller AI-leverantör. Skills är stöd för människor, inte beslut. Ingen skill är ännu mänskligt metodgranskad. Se [kvalitetsstatus](#kvalitet-och-status).

## Snabbstart

**Claude Code**

```text
/plugin marketplace add baraninja/ai-verkstaden
/plugin install utredarens-verktygslada@skillverket
```

**Codex**

```bash
codex plugin marketplace add baraninja/ai-verkstaden
codex plugin add utredarens-verktygslada@skillverket
```

**Gemini CLI**

```bash
gemini skills install https://github.com/baraninja/ai-verkstaden.git --path plugins/utredarens-verktygslada/skills
```

**Microsoft 365 Copilot:** ladda ner skillens zip från releasen eller webbplatsen. Välj sedan *Agenter → Fler agenter → Lägg till → Ladda upp skill* i Copilot Chat.

Fullständiga instruktioner finns i [docs/installation.md](docs/installation.md).

## Innehåll

- **Verksamhetsskills** i elva kategorier. Fullständig lista finns i [docs/katalog.md](docs/katalog.md).
- **Verktygslådor** för yrkesroller: utredare, analytiker, chefer, HR, kommunikatörer, digitaliseringsstrateger, ekonomer och upphandlare, informationsförvaltare och verksamhetsutvecklare.
- **Förvaltningsskills** som hjälper AI-agenter att utveckla, granska, testa och publicera Skillverket.
- **Källregister** med lagar, vägledningar, standarder och forskning (`sources/`).
- **Upstream-register** över externa skillbibliotek med licens- och säkerhetsbedömning ([UPSTREAM_SOURCES.md](UPSTREAM_SOURCES.md)).
- **Roadmap** med 145 planerade skills ([registry/roadmap.yaml](registry/roadmap.yaml)).

## Repositoryts struktur

```text
skills/<kategori>/<skill-id>/   Källan för varje skill (SKILL.md, metadata.yaml, references/, tests/)
shared/policies/                Gemensamma principer som följer med varje paket
sources/                        Källregister – en fil per metodkälla
registry/                       Taxonomi, verktygslådor, roadmap, upstream-register, projektinställningar
schemas/                        JSON-scheman för metadata, källor, testfall och upstream
tooling/aiv/                    Validering, bygge, export, säkerhetsskanning, utvärdering, webbplats
plugins/                        GENERERAD: plugin-mappar för Claude Code, Codex och Gemini CLI
.claude-plugin/, .agents/       GENERERAD: marketplace-manifest
website/                        Webbplatsens stilmall, skript och textsidor
docs/                           Dokumentation, arkitekturbeslut, research och testresultat
tests/                          Tester av verktygen och jämförande testkörningar
```

## Utveckla

```bash
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -m tooling.aiv validate            # strukturella kontroller
.venv/bin/python -m tooling.aiv build               # register, paket, plugins, webbplats
.venv/bin/python -m tooling.aiv check-reproducible  # bygg två gånger och jämför kontrollsummor
.venv/bin/python -m pytest tests                    # tester av verktygen
.venv/bin/python -m tooling.aiv eval --provider dry-run   # budgetuppskattning för modelltester
```

Webbplatsen byggs till `dist/stable/site/` och kan öppnas direkt i en webbläsare eller hostas statiskt (GitHub Pages, Cloudflare Pages).

Läs [CONTRIBUTING.md](CONTRIBUTING.md), [docs/skillstandard.md](docs/skillstandard.md) och [docs/forfattarguide.md](docs/forfattarguide.md) innan du skapar en skill.

## Kvalitet och status

Varje skill har en statusnivå: kandidat, under utveckling, strukturellt verifierad, funktionellt testad, AI-metodgranskad, mänskligt metodgranskad, plattformstestad, pilot, produktionsklar, behöver uppdateras eller avvecklad. Valideringen stoppar status som saknar belägg. Ingen skill kan till exempel märkas som mänskligt granskad utan ett dokumenterat granskningsprotokoll. Se [docs/kvalitetssystem.md](docs/kvalitetssystem.md).

## Licens

**Föreslagen, inte beslutad:** CC BY 4.0 för innehåll (skills, dokumentation) och Apache-2.0 för verktyg. Se [docs/licensmodell.md](docs/licensmodell.md). Tills licensen är beslutad är repositoryt privat.

## Styrning

Se [GOVERNANCE.md](GOVERNANCE.md). Ingen extern organisation deltar formellt i projektet i dag.

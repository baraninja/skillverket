# Arkitektur

## Översikt

```text
                 ┌──────────────────────────────────────────────────────────┐
  KÄLLA          │ skills/<kategori>/<id>/  SKILL.md · metadata.yaml ·        │
  (redigeras)    │                          references/ · templates/ ·        │
                 │                          examples/ · scripts/ · tests/     │
                 │ methods/  shared/policies/  sources/  registry/  schemas/  │
                 └───────────────┬──────────────────────────────────────────┘
                                 │  python -m tooling.skillverket validate
                                 ▼
                 ┌──────────────────────────────────────────────────────────┐
  KONTROLL       │ Agent Skills-spec · metadataschema · referenser · källor │
                 │ testfall · statusbelägg · säkerhetsskanning · storlekar   │
                 └───────────────┬──────────────────────────────────────────┘
                                 │  python -m tooling.skillverket build
                                 ▼
                 ┌──────────────────────────────────────────────────────────┐
  NORMALISERAT   │ build/<kanal>/skills/<id>/  SKILL.md + resurser +          │
  PAKET          │   references/skillverket-principer.md (injicerad)        │
                 │   references/kallor.md (genererad) · LICENSE.txt          │
                 └──────┬──────────┬──────────┬──────────┬──────────┬───────┘
                        ▼          ▼          ▼          ▼          ▼
  EXPORT          plugins/<p>/  .claude-plugin/  .agents/plugins/  dist/…/m365/  dist/…/registry/
                  (Claude,      marketplace.json marketplace.json  <id>.zip      catalog.json m.fl.
                  Codex, Gemini)                                    (SKILL.md     dist/…/site/
                                                                    i roten)      (webbplats)
```

## Designbeslut

Arkitekturbesluten finns som korta ADR:er i `docs/adr/`. Här är de viktigaste:

1. **Agent Skills-specifikationen är grunden** ([ADR-0001](adr/0001-agent-skills-som-karnformat.md)). Alla fyra målplattformarna läser `SKILL.md` med samma frontmatter. Källfilen använder bara specifikationens sex fält, så samma fil fungerar överallt. Plattformsspecifika tillägg görs vid export.
2. **En källa, generering för resten** ([ADR-0002](adr/0002-en-kalla-genererade-exporter.md)). Metodinnehåll skrivs en gång. Gemensamma principer och källförteckningar injiceras vid bygget. Plugin-mappar, marketplace-manifest, register, katalogdokument och webbplats genereras.
3. **Genererade plugins checkas in** ([ADR-0003](adr/0003-genererade-plugins-i-repot.md)). Claude Code och Codex installerar plugins direkt från git, med relativa sökvägar inom marketplace-repot. Därför måste `plugins/` finnas i repositoryt. CI kontrollerar att innehållet är i synk med källan. Övriga paket (zip, register, webbplats) är release-artefakter.
4. **Separat metadata från SKILL.md** ([ADR-0004](adr/0004-metadata-yaml.md)). Katalogdata (målgrupper, risk, status, källor, testresultat) ligger i `metadata.yaml`. Då hålls `SKILL.md` ren för modellen och kompatibel med strikta validerare (`skills-ref`, claude.ai-uppladdning).
5. **Källregister som en fil per källa** ([ADR-0005](adr/0005-kallregister.md)). Det skalar till hundratals källor, ger granskningsbara ändringar och undviker konflikter när många arbetar samtidigt.
6. **Statisk webbplats utan ramverk** ([ADR-0006](adr/0006-statisk-webbplats.md)). Webbplatsen är ren HTML och CSS plus en liten JavaScript-fil för sökning, genererad från registret. Den har inga byggberoenden, kräver minimalt underhåll och driftsätts som statiska filer på Cloudflare Workers Static Assets ([drift](drift-cloudflare.md)). Den fungerar utan JavaScript och är tillgänglig.
7. **Status kräver belägg** ([ADR-0007](adr/0007-status-kraver-belagg.md)). Statusnivåer kontrolleras maskinellt mot testresultat, granskningsprotokoll och plattformsprotokoll.
8. **Kanaler.** Den stabila kanalen innehåller skills med minst status `strukturellt-verifierad` och utan valideringsfel. Den experimentella kanalen (`--channel experimental`) innehåller även skills under utveckling och byggs bara till `dist/`.
9. **Metodbiblioteket: metodpost och skill är skilda saker** ([ADR-0009](adr/0009-metodbibliotek.md)). En metod beskrivs en gång i `methods/<id>.yaml` (svenska och engelska) och genomförs av en eller flera skills, nya engelska skills i kategorin `method-library` eller befintliga svenska skills. Metodsidor, `methods.json`, `docs/metodbibliotek.md` och en genererad verktygslåda per metodområde byggs från metodposterna. Engelska skills får `references/skillverket-principles.md` och `references/sources.md` injicerade.

## Plugin-indelning

- **En plugin per kategori**, till exempel `research-analysis` och `public-administration`.
- **En plugin per verktygslåda** (`registry/collections.yaml`), till exempel `utredarens-verktygslada`.
- **En plugin per metodområde** (`<område>-toolbox`), genererad från metodposterna i `methods/` (ADR-0009).
- **`skillverket-forvaltning`** innehåller interna förvaltningsskills. Den ingår inte i den publika katalogen.

En skill kan ingå i flera plugins. Innehållet kopieras vid bygget och dupliceras aldrig i källan. I Claude Code får skills namnrymd per plugin (`plugin:skill`), så dubbletter krockar inte.

## Skalbarhet

- Kategorimappar och stabila id:n gör att nya skills läggs till utan omstrukturering. Kategorier byter aldrig id. Om en skill flyttas mellan kategorier ändras mappen, men id:t behålls.
- Taxonomin (kategorier, målgrupper, statusar) ligger i ett register och läses av valideringen och webbplatsen.
- Bygget tar några sekunder för hela biblioteket. Kostnaden växer linjärt med antalet skills.

## Plattformsutgåvor och delade resurser (fas 2)

Varje skill har en källa men kan ha flera utgåvor (ADR-0008):

```text
skills/<kat>/<id>/SKILL.md ── plattformsblock (::: plattform cli|m365) filtreras per grupp
                 platforms/<grupp>/  ── filer som bara ingår i gruppens utgåva
shared/scripts, shared/assets ──── delade filer (shared_files), t.ex. skillverket_design.py, geodata
registry/platform-profiles.yaml ── filtyper och gränser per grupp + distributionsformer
        │
        ├─ build/<kanal>/cli/skills/<id>/  → plugins/ och skill-plugins/ (Claude Code, Codex, Gemini CLI)
        └─ build/<kanal>/m365/skills/<id>/ → dist/…/m365/<id>.zip
                                            dist/…/packages/m365-agent-builder|m365-app|m365-plugin/
```

Demonstrationer (`tests/demo.yaml`) körs i det byggda CLI-paketet av `skillverket demos` (galleriet `website/gallery/`) och av `pytest` (`tests/skills/`), som kontrollerar att filerna går att öppna.

## Verktyg

| Modul | Ansvar |
|---|---|
| `tooling/skillverket/core.py` | Läsa skills, källor och taxonomi |
| `tooling/skillverket/validate.py` | Strukturella kontroller och statusbelägg |
| `tooling/skillverket/security.py` | Säkerhetsskanning |
| `tooling/skillverket/build.py` | Normaliserade paket, register, kontrollsummor, reproducerbarhet |
| `tooling/skillverket/platforms.py` | Plattformsadaptrar och marketplace-manifest |
| `tooling/skillverket/docsgen.py` | Genererade dokument (upstream, notices, katalog, kompatibilitet) |
| `tooling/skillverket/website.py` | Statisk webbplats |
| `tooling/skillverket/methodsite.py` | Metodbibliotekets sidor på svenska och engelska (ADR-0009) |
| `tooling/skillverket/evaluate.py` | Funktionella och jämförande modelltester |
| `tooling/skillverket/watch.py` | Bevakning av upstream, länkar och källor |
| `tooling/skillverket/profiles.py` | Exportprofiler per plattformsgrupp: filurval, filtyper och gränser (ADR-0008) |
| `tooling/skillverket/m365check.py` | Kontroll av M365-app-paket, valfritt mot Microsofts JSON-scheman |
| `tooling/skillverket/geodata.py` | Genererar `shared/assets/geodata` från SCB:s öppna gränser och kodlistor |
| `tooling/skillverket/demos.py` | Kör skillsens demonstrationer och renderar galleriet |

# Styrning och förvaltning

## Nuläge

Skillverket är i dag ett självständigt projekt med en förvaltare (repositoryts ägare). **Ingen extern organisation har bekräftat ägarskap, finansiering eller deltagande.** Modellen nedan beskriver hur projektet kan växa från ett open source-projekt till en bredare samverkansorganisation utan att strukturen behöver göras om.

## Principer

1. **Öppenhet.** Beslut, granskningar och testresultat dokumenteras i repositoryt.
2. **Kvalitet före kvantitet.** Ingen skill märks som granskad eller produktionsklar utan dokumenterat belägg.
3. **Leverantörsoberoende.** Inget metodinnehåll får göras beroende av en enskild AI-leverantör.
4. **Mänskligt ansvar.** Metodbeslut fattas av människor med relevant kompetens.
5. **Saklighet.** Projektet tar inte politisk ställning och tillskriver inte organisationer ståndpunkter.

## Roller

| Roll | Ansvar | Hur man blir det |
|---|---|---|
| **Bidragsgivare** | Föreslår ändringar, testfall, källor och granskningar | Öppet för alla |
| **Metodgranskare** | Granskar och godkänner metodinnehåll inom sitt kompetensområde. Undertecknar granskningsprotokoll. | Utses av förvaltningsgruppen utifrån dokumenterad kompetens |
| **Skillansvarig** | Ansvarar för en eller flera skills: uppdateringar, källor, öppna ärenden | Utses av förvaltningsgruppen |
| **Förvaltare (maintainer)** | Granskar och för in pull requests, ansvarar för releaser, CI och säkerhet | Utses av förvaltningsgruppen |
| **Förvaltningsgrupp** | Strategi, prioritering av roadmap, statusbeslut (pilot, produktionsklar), licens, utnämningar | I dag repositoryts ägare. Kan breddas till representanter för deltagande organisationer. |

## Beslut

- **Vardagliga ändringar** (rättelser, nya testfall, språk) förs in av en förvaltare efter godkänd CI och en granskning.
- **Ny skill eller ändrad metodik** kräver godkänd CI och en metodgranskning. För högriskskills krävs dessutom säkerhetsgranskning.
- **Status `pilot` och `produktionsklar`** beslutas av förvaltningsgruppen utifrån kriterierna i `registry/taxonomy.yaml`.
- **Licens, styrningsmodell och publicering** beslutas av förvaltningsgruppen. Licensmodell A (Apache-2.0 för kod, CC BY 4.0 för innehåll) beslutades av ägaren 2026-12-09. Byte av licens, att göra repositoryt publikt och publik lansering av webbplatsen kräver uttryckligt beslut av ägaren.
- Beslut fattas i första hand i konsensus. Vid oenighet avgör förvaltningsgruppen med enkel majoritet.

## Utvecklingssteg för samverkan

1. **Nu: open source-projekt.** En förvaltare, öppna bidrag via pull requests.
2. **Pilotsamverkan.** Ett antal kommuner, regioner eller myndigheter testar skills i pilot och bidrar med metodgranskare. Avsiktsförklaring utan formell organisation.
3. **Samverkansorganisation.** En formell huvudman, till exempel en ideell förening, ett kommunalförbund, ett avtal mellan myndigheter eller en befintlig samverkansorganisation. Förvaltningsgruppen består då av representanter för medlemmarna. Repositoryt och processerna är oförändrade.

## Förvaltning av innehåll

- **Källor** kontrolleras senast vid `next_check` i `sources/`. Veckovis automatisk kontroll av länkar och upstream-ändringar skapar ärenden, aldrig automatiska ändringar.
- **Plattformsformat** följs upp vid varje release. Se `docs/plattformar.md`.
- **Avveckling:** en skill som inte längre kan förvaltas märks `behover-uppdateras` och därefter `avvecklad`. Den finns kvar för spårbarhet.

## Intressekonflikter

Granskare ska anmäla jäv och intressekonflikter, till exempel kommersiella intressen i en metod eller ett verktyg. Leverantörer av AI-plattformar kan bidra, men får inte ensamma granska innehåll som gäller den egna plattformen.

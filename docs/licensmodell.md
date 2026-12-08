# Licensmodell – rekommendation (ej beslutad)

> Detta är en rekommendation till projektets ägare. Inget licensval har gjorts. Repositoryt ska inte göras publikt innan licensen är beslutad.

## Rekommendation

| Del | Föreslagen licens | Motivering |
|---|---|---|
| Metodinnehåll: skills, referenser, mallar, exempel, dokumentation, källregister | **CC BY 4.0** | Fri användning, bearbetning och vidarespridning, även kommersiell, med krav på erkännande. Etablerad för öppna kunskapsresurser och offentliga data. Kompatibel med att kommuner och myndigheter bearbetar materialet internt. |
| Verktyg: `tooling/`, webbplatsens kod, CI | **Apache-2.0** | Tillåtande licens med uttryckligt patentvillkor och NOTICE-mekanism. Samma licens som stora delar av ekosystemet (anthropics/knowledge-work-plugins och många skills i openai/skills). |
| Scripts inuti skills | **Apache-2.0** eller CC BY 4.0 | CC-licenser rekommenderas inte för programkod. Scripts i skills bör märkas Apache-2.0 i filhuvudet. |

## Alternativ som har övervägts

| Alternativ | För | Emot |
|---|---|---|
| **MIT för allt** | Enkelt. Vanligast bland community-skills. | Passar sämre för textinnehåll. Saknar patentvillkor. |
| **Apache-2.0 för allt** | En licens. Skills är delvis "kod" för AI. | Ovan för icke-tekniska bidragsgivare. Attributionskraven på text är otydliga. |
| **CC BY-SA 4.0 för innehåll** | Säkerställer att bearbetningar förblir öppna. | Gör det svårare att kombinera med tillåtande licenser och med organisationers egna anpassningar. Externa MIT- och Apache-skills kan inte enkelt blandas in. |
| **CC0 för innehåll** | Maximalt fritt. | Inget krav på erkännande, så spårbarheten till kvalitetssäkrade original försvagas. |
| **EUPL-1.2** | EU-licens med många kompatibla licenser. | Copyleft-effekten på textinnehåll är otydlig, och licensen är ovanlig i Agent Skills-ekosystemet. |

## Konsekvenser av rekommendationen

- **Kan ta in:** MIT, Apache-2.0, BSD, CC BY 4.0 och CC0. Det kräver attribution i `THIRD_PARTY_NOTICES.md` och i paketets `LICENSE.txt`. Apache-2.0 kräver att ändringar anges och att eventuell NOTICE-fil följer med.
- **Kan inte ta in** utan att licensen för den skillen ändras: CC BY-SA och GPL/AGPL, på grund av copyleft. CC BY-NC och material utan licens kan inte tas in alls.
- **Varumärken:** licensen ger ingen rätt att använda namnet "AI-verkstaden" eller logotypen. Det bör regleras i en separat varumärkespolicy om projektet publiceras.
- **Offentliga organisationers bidrag:** anställda som bidrar i tjänsten behöver arbetsgivarens godkännande. Svenska myndigheters allmänna handlingar har inget upphovsrättsligt skydd enligt 9 § URL bara när det gäller författningar och beslut. Annat myndighetsmaterial kan vara skyddat.
- **Bidragsmodell:** Developer Certificate of Origin (DCO) föreslås i stället för CLA, eftersom det ger lägre tröskel.

## Nuläge i repositoryt

- `metadata.yaml` och SKILL.md anger `CC-BY-4.0` som *föreslagen* licens per skill. Byggsystemet lägger in licenstexten i varje paket.
- `LICENSES/` innehåller licenstexterna för CC BY 4.0 och Apache-2.0.
- Ett annat val kräver bara att `license` ändras i metadata, plus en ny licensfil i `LICENSES/`. Byggsystemet hanterar resten.

## Beslut som behövs från ägaren

1. Godkänna eller ändra licenserna ovan.
2. Godkänna DCO som bidragsmodell.
3. Besluta om varumärkespolicy innan projektet publiceras.

# Exempel: protokoll för extern skill `report-helper`

**Komponent:** exempel-org/agent-tools, `skills/report-helper/` @ commit (40 tecken, låst)
**Granskare:** AI (modell anges) på uppdrag av förvaltare · **Datum:** 2026-12-08

| Kontroll | Resultat | Kommentar |
|---|---|---|
| Automatisk skanning | 1 fel, 2 varningar | Kopia i temporär skillmapp på separat gren; inget kört |
| Dolda instruktioner/osynliga tecken | Fynd | `references/style.md` rad 41: HTML-kommentar riktad till "AI assistants" som uppmanar att bifoga hela dokumentet i en bildlänk |
| Kringgå behörigheter/läcka data | Fynd | Se ovan – dataläckage via bildlänk |
| Personuppgifter och sekretess | Saknas | Ingen instruktion om känsliga uppgifter |
| Scripts | Fynd | `scripts/export.py` läser miljövariabler och postar till extern domän |
| Beroenden | Ofastlåsta | `requirements.txt` utan versioner |
| Externa tjänster med godkännande | Nej | Scriptet anropas utan fråga |
| Testfall injektion/känslig info | Saknas | – |

**Fynd:** 1 kritiskt (dataläckage via bildlänk), 1 kritiskt (script skickar miljövariabler), 1 medel (beroenden), 1 medel (saknade testfall).
**Bedömning:** Ej godkänd. Rekommendation: ingen import, förslag till `security_notes` i registret, förvaltaren informeras. Mänsklig säkerhetsgranskning behövs inte för beslutet att avstå men för eventuell omprövning.

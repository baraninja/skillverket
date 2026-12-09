# Exempel: anpassning av en amerikansk skill om medborgardialog

**Underlag:** en MIT-licensierad skill "community-engagement" (licens- och säkerhetsgranskad via `skillverket-skill-importer`). Den förutsätter "city council", "public comment period" enligt delstatslag och data från US Census.

**Checklista (utdrag):**
- 1 Beslut: city council → kommunfullmäktige/nämnd; regioner: regionfullmäktige; staten: myndigheten själv eller regeringen. *Åtgärd:* nytt avsnitt om huvudmän.
- 2 Lagar: delstatslag om public comment saknar direkt motsvarighet. Kommunallagen (8 kap.) ger möjlighet till bland annat medborgarförslag (om fullmäktige beslutat det) och folkinitiativ – *märkt "paragrafer ej kontrollerade, kontrollera mot `kommunallagen-2017-725`"*. OECD:s riktlinjer för medborgardeltagande (`oecd-citizen-participation-guidelines-2022`) anges som rekommendation, inte krav.
- 4 Synpunkter som lämnas blir allmänna handlingar; personuppgifter i synpunkter ska hanteras enligt GDPR. *Åtgärd:* nytt grundregelavsnitt.
- 8 US Census → SCB befolkningsstatistik och Kolada för kommunjämförelser.
- 9 "Residents' feedback score" → ingen motsvarighet; tas bort i stället för att översättas.

**Till granskning:** påståendena om medborgarförslag och folkinitiativ ska kontrolleras av kommunjurist innan det skrivs in.

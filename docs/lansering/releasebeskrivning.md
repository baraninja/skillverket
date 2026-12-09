# Utkast: releasebeskrivning för första publika version

> Versionsnummer och datum fastställs vid release. Siffrorna gäller byggt läge 2026-12-09 och ska kontrolleras mot `dist/stable/registry/catalog.json` vid release.

## Skillverket – första publika versionen

Skillverket är en öppen och leverantörsoberoende samling AI-färdigheter för offentlig sektor. Den här första publika versionen innehåller:

- **92 verksamhetsskills** i tolv kategorier: utredning och analys, statistik och data, förvaltning och juridik, styrning och verksamhetsutveckling, kommunikation och tillgänglighet, ekonomi och upphandling, digitalisering och AI, HR, välfärd och visuell kommunikation (19 skills för presentationer, kartor, infografik, dashboards och trycksaker).
- **11 verktygslådor** för yrkesroller, till exempel utredare, analytiker, chefer, kommunikatörer och HR.
- **11 förvaltningsskills** som hjälper AI-agenter att skapa, granska, testa och publicera skills.
- **1 175 testfall**, ett källregister med **359 källor** och ett galleri med **72 exempel**.
- **Paket för fyra plattformar:** Claude Code- och Codex-marketplaces, Gemini CLI-extensions och Microsoft 365 Copilot (skills, Agent Builder-paket och app-paket för organisationer).

### Mognad

De flesta skills är på nivån **Exempel**: de klarar alla automatiska kontroller och har minst tio testfall, men är inte granskade av människa. Jämförande tester med och utan skill redovisas i `docs/testresultat/`. Ingen skill är ännu granskad av en mänsklig sakkunnig. Det är det bidrag vi helst vill ha.

### Viktigt

Skills är exempel och stöd för arbete, inte garantier för korrekta resultat. De ersätter inte professionell bedömning, juridisk prövning eller verksamhetens ansvar. Skillverket är ett självständigt initiativ, inte en myndighet, och är inte en produkt från SKR, någon myndighet eller AI-leverantör.

### Installation

Se README eller [skillverket.se](https://skillverket.se). Alla paket har SHA-256-kontrollsummor i `SHA256SUMS`.

### Licens

Innehåll CC BY 4.0, kod Apache-2.0. Tredjepartsmaterial redovisas i THIRD_PARTY_NOTICES.md.

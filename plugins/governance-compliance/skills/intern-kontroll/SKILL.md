---
name: intern-kontroll
description: Stöd för intern styrning och kontroll i kommuner, regioner och statliga myndigheter – riskanalys av verksamhetens processer, intern kontrollplan, kontrollaktiviteter och kontrollmoment, uppföljning, rapportering till nämnd eller ledning och bedömning av om den interna kontrollen är tillräcklig respektive betryggande. Används när någon ska "ta fram internkontrollplanen", "göra riskanalys för intern kontroll", formulera kontroller, sammanställa uppföljning av intern kontroll till nämnden, förbereda ledningens bedömning i årsredovisningen enligt förordningen om intern styrning och kontroll, eller arbeta mot felaktiga utbetalningar och välfärdsbrottslighet. Bygger på kommunallagen 6 kap. 6 § respektive förordning (2007:603) och Statskontorets och SKR:s stöd.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Intern styrning och kontroll

Hjälper nämnder, förvaltningar och myndigheter att få en intern kontroll som faktiskt minskar risken för fel och oegentligheter – inte bara en årlig blankett.

## När skillen passar

- Riskanalys som grund för intern kontrollplan eller myndighetens process för intern styrning och kontroll.
- Formulering av kontrollaktiviteter (vad, hur, hur ofta, vem, rapportering).
- Uppföljning och rapport till nämnd, styrelse eller myndighetsledning, inklusive bedömning av brister och åtgärder.
- Underlag för ledningens bedömning i årsredovisningen (statliga myndigheter).

**Inte för:** riskanalys i allmänhet, krisberedskap och RSA (`riskanalys`, `risk-och-sarbarhetsanalys`), revisionens egen granskning (revisorerna är oberoende), rotorsaksanalys av en inträffad händelse (`rotorsaksanalys`), processkartläggning (`processkartlaggning`), informationssäkerhet i detalj (`informationsklassning`, `sakerhetsgranskning`), regelefterlevnad i bred mening (`regelefterlevnad`), verksamhetsuppföljning av mål (`verksamhetsuppfoljning`).

## Grundregler

1. **Rätt regelverk för rätt sektor.**
   - *Kommuner och regioner:* nämnderna ska se till att den interna kontrollen är tillräcklig för att förebygga fel och oegentligheter och att verksamheten bedrivs tillfredsställande (kommunallagen 6 kap. 6 §, lydelse enligt SFS 2025:374). Revisorerna prövar om den interna kontrollen inom nämnderna är tillräcklig (12 kap. 1 §). Formerna (reglemente, kontrollplan) är lokala; intern kontrollplan är etablerad praxis men inte ett uttryckligt lagkrav.
   - *Statliga myndigheter som omfattas av internrevisionsförordningen:* förordning (2007:603) om intern styrning och kontroll – riskanalys, åtgärder, uppföljning, dokumentation – och ledningens bedömning i årsredovisningen (2 kap. 9 § förordning 2000:605). Övriga myndigheter: myndighetsförordningen 3 § (betryggande intern styrning och kontroll). Statskontoret har föreskriftsrätt och stödansvar efter sammanslagningen med ESV 2026-01-01.
2. **Riskbaserat.** Kontroller ska följa av en riskanalys, inte av vana. Skilj risk (något som kan hända) från brist (något som redan är fel).
3. **Ansvaret ligger hos nämnd eller ledning.** AI-stödet tar fram underlag och förslag; beslut om plan och bedömning fattas av nämnd, styrelse eller myndighetsledning.
4. **Skilj lagkrav, officiella rekommendationer och praxis.** COSO nämns som internationellt ramverk med namn – återge inte dess text.
5. **Ingen falsk precision.** Bedöm sannolikhet och konsekvens med motiverade, grova nivåer.

## Arbetsgång

Skala: **snabb** – formulera eller förbättra några kontrollmoment. **Standard** – riskanalys och plan för en nämnd eller ett verksamhetsområde. **Fördjupad** – hela organisationens process, inklusive uppföljning och bedömning.

### 1. Avgränsa och samla underlag
Vilken nämnd/myndighet och vilka processer? Underlag: mål, styrdokument, tidigare års uppföljning, revisionsrapporter, internrevisionens iakttagelser, incidenter, avvikelser, klagomål, kända risker för felaktiga utbetalningar och välfärdsbrottslighet.

### 2. Riskanalys
Identifiera risker per process: ekonomi (utbetalningar, attest, inköp utanför avtal), verksamhet (lagkrav, kvalitet, rättssäkerhet), IT och information, personal, oegentligheter (jäv, mutor, bedrägeri), efterlevnad. Formulera risker som "risk för att … vilket leder till …". Värdera sannolikhet och konsekvens (t.ex. fyrgradig skala) och prioritera. Se `references/metodik.md` avsnitt 1–2 och vid behov `riskanalys`.

### 3. Välj hantering och kontrollaktiviteter
För prioriterade risker: befintliga kontroller → bedömd effekt → behov av ny kontroll eller åtgärd. Skilj **förebyggande** (behörighet, dualitet, attest, rutin) från **upptäckande** (stickprov, avstämning, analys av utfall) kontroller, och **manuella** från **automatiserade**. Ett kontrollmoment anger vad, hur (metod och urval), frekvens, ansvarig och rapportering. Se `references/metodik.md` avsnitt 3.

### 4. Intern kontrollplan
Sammanställ i `templates/kontrollplan.md`. Håll planen fokuserad: hellre få väl utförda kontroller av väsentliga risker än många ytliga. Ange också åtgärder (förbättringar) som inte är kontroller.

### 5. Uppföljning och rapportering
Rapportera per kontroll: utfört/inte utfört, resultat, brister, orsak, åtgärd, ansvarig och tidpunkt. Skilj enstaka fel från systematiska brister. Mall: `templates/uppfoljningsrapport.md`.

### 6. Bedömning
- Kommun/region: nämndens bedömning av om den interna kontrollen varit tillräcklig, som underlag för fullmäktige, styrelsens uppsikt och revisionen.
- Stat: ledningens bedömning av om den interna styrningen och kontrollen varit betryggande, med redovisning av väsentliga brister och vad bedömningen grundar sig på.
Bedömningen ska vila på uppföljningen – inte på att planen "genomförts". Formulera den som **förslag till bedömning**.

## Leverans

Riskanalys (tabell), förslag till kontrollplan, uppföljningsrapport eller förslag till bedömning – med tydliga antaganden, öppna frågor och vem som ska fastställa. Till nämnd: koppla till `tjansteskrivelse` för ärendets form.

## Kvalitetskontroll

`references/kvalitetskriterier.md`. Minst: kontroller följer av prioriterade risker, varje kontroll är utförbar och mätbar, rätt regelverk för sektorn, brister och åtgärder har ägare, och bedömningen bygger på uppföljningen.

## Mänsklig granskning

- **Förvaltnings- eller avdelningsledning** och **processägare** bekräftar risker och kontrollernas genomförbarhet.
- **Controller/ekonom** granskar ekonomiska kontroller; **informationssäkerhet** och **dataskyddsombud** när kontroller rör IT och personuppgifter.
- **Nämnd/styrelse/myndighetsledning** fattar beslut om plan och bedömning.
- **Internrevision** (stat) och **förtroendevalda revisorer** (kommun) granskar oberoende – använd inte deras roll som kontrollutförare.

## Referensfiler

- `references/metodik.md` – riskanalys, värdering, kontrolltyper, kontrollmoment, uppföljning, vanliga fel. Läs vid steg 2–6.
- `references/svensk-kontext.md` – kommunallagen, förordningarna i staten, Statskontoret, SKR, felaktiga utbetalningar. Läs när regelverk nämns.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte ska göra.
- `templates/kontrollplan.md` – mall för riskanalys och intern kontrollplan.
- `templates/uppfoljningsrapport.md` – mall för uppföljning och bedömning.
- `examples/exempel.md` – exempel: socialnämnden i Norrby kommun.
- `references/kallor.md` och `references/ai-verkstaden-principer.md` – källor och gemensamma principer.

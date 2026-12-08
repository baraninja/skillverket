# Metodik för automatiseringsanalys

## Innehåll

1. Bedömning av kandidater
2. Lösningstyper och kombinationer
3. Nyttokalkyl
4. Övervakning och undantagshantering

Metoden är AI-verkstadens rekommendation och bygger på etablerad praxis för processutveckling och automatisering, Diggs vägledning i nyttorealisering och svensk förvaltningsrätt. Kriterierna är inte standardiserade; anpassa dem efter verksamheten.

## 1. Bedömning av kandidater

Bedöm varje kandidat (ett steg eller en ärendetyp, inte en hel förvaltning) med kriterierna i SKILL.md steg 2 på en tregradig skala. Komplettera med:

- **Andel som passar regeln:** hur stor del av ärendena kan avgöras utan bedömning? Uppskatta med verksamheten, gärna genom att gå igenom ett stickprov av avslutade ärenden (avidentifierat). En regel som täcker en liten andel ger liten nytta men samma förvaltningskostnad.
- **Upptäckbarhet av undantag:** kan systemet säkert avgöra att ett ärende *inte* passar? Om inte, riskerar undantag att avgöras felaktigt automatiskt.
- **Rättslig karaktär:** faktiskt handlande, beredning, beslut utan överklagbarhet, eller beslut i myndighetsutövning mot enskild? Ju närmare det sista, desto högre krav.

Placera kandidaterna i en enkel tabell: *automatisera* (hög lämplighet, låg rättslig och praktisk risk), *automatisera delvis* (t.ex. bara beredning eller bara bifall i enkla fall), *förbättra processen först*, *behåll manuellt*.

**Bifall och avslag:** att automatisera enbart bifall i entydiga fall och låta människor pröva alla övriga ärenden är ett vanligt sätt att minska risken. Det tar bort den svåraste delen – automatiska avslag som kräver motivering och drabbar den enskilde – men kräver ändå likabehandling och dokumentation.

## 2. Lösningstyper och kombinationer

| Lösning | Styrkor | Svagheter | Förvaltning |
|---|---|---|---|
| Processdesign (ta bort, förenkla, ändra ordning) | Billigt, robust | Kräver mandat att ändra arbetssätt eller regler | Låg |
| E-tjänst med strukturerade fält | Bättre data in, färre kompletteringar | Kräver användbarhet och tillgänglighet | Medel |
| Integration/API | Hållbart, säkert, spårbart | Kräver it-resurser och stöd i system | Medel |
| Regelmotor/beslutsfunktion | Förklarbar, spårbar, deterministisk | Reglerna måste översättas korrekt från lag och praxis; förvaltas vid regeländringar | Medel |
| RPA | Snabbt att införa, kräver inga systemändringar | Skört vid gränssnittsändringar, svårt att överblicka, risk för "skuggautomatisering" | Hög per robot |
| AI – klassificering och extraktion | Hanterar ostrukturerad text och variation | Sannolikhetsbaserat, kräver träningsdata eller test, kan vara ojämlikt mellan grupper | Hög (övervakning, omtest) |
| AI – generativ (språkmodeller) | Utkast, sammanfattningar, svarsförslag | Kan hitta på, inte deterministiskt, ändras vid modellbyte | Hög |

**Tumregler (AI-verkstadens rekommendation):**
- Använd deterministiska lösningar (regelmotor, integration) för själva beslutet när det är möjligt – de går att förklara och testa fullständigt.
- Använd AI för att *förbereda* (läsa, sortera, extrahera), med kontroll av osäkra fall, snarare än för att ensam *avgöra* ärenden om enskilda.
- Se RPA som en tillfällig brygga; planera för integration.
- Om AI används i ett beslutsflöde: pröva klassning enligt AI-förordningen (`ai-riskbedomning`) och test (`ai-agentutvardering`).

## 3. Nyttokalkyl

**Tidsnytta per år (intervall):**

```text
Tidsnytta = V × a × (t_manuell − t_auto) − V × u × t_undantag − T_kontroll − T_förvaltning
```

- V = antal ärenden per år
- a = andel som hanteras automatiskt
- t_manuell, t_auto = tid per ärende före och efter (t_auto ofta nära noll, men inte alltid)
- u = andel undantag som kräver extra arbete jämfört med i dag (t.ex. felaktigt utsorterade)
- t_undantag = extra tid per undantag
- T_kontroll = tid för stickprov och uppföljning per år
- T_förvaltning = tid för regelförvaltning, ändringar och test per år

Räkna med låg, trolig och hög nivå på a och u. Lägg till engångskostnader (utveckling, upphandling, juridik, test, utbildning) och löpande kostnader (licenser, drift, robotlicenser, förbrukning för AI).

**Kvalitativa nyttor och risker:** kortare väntetid för den enskilde, enhetligare beslut, bättre arbetsmiljö (färre monotona moment) – men också risk för mer komplexa kvarvarande ärenden, ökad sårbarhet och förlorad kompetens.

Frigjord tid är inte en besparing förrän den används till något annat eller kostnader faktiskt minskar. Redovisa hur tiden är tänkt att användas. Uppföljning efter införande: `nyttorealisering`.

## 4. Övervakning och undantagshantering

**Indikatorer i drift:**
- andel automatiskt avgjorda ärenden (förändring kan tyda på ändrad inströmning eller fel)
- andel och typ av undantag
- beslut som ändras vid omprövning, rättelse eller överklagande
- klagomål och frågor från enskilda
- fel upptäckta vid stickprov, per feltyp
- driftstopp och tid i reservrutin
- för AI: kvalitet per grupp, drift i indata, effekt av modellbyten

**Rutiner:**
- stickprovskontroll med fast frekvens, av någon som inte byggt reglerna
- larm vid avvikelse från normalnivå
- ändringsrutin när lag, föreskrift, taxa eller praxis ändras – med test före driftsättning och versionsmärkning
- reservrutin för manuell handläggning
- tydlig ägare (roll) och förvaltningsorganisation
- återrapportering till nämnd eller ledning (för kommuner även anmälan av delegationsbeslut enligt delegationsordningen)

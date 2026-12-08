---
name: informationsklassning
description: Stöd för informationsklassning i kommuner, regioner och myndigheter – inventering av informationsmängder och informationsägare, bedömning av konsekvenser vid brister i konfidentialitet, riktighet och tillgänglighet (ibland spårbarhet), val av nivåer och kriterier, koppling till skyddsåtgärder och riskanalys, och skillnaden mot sekretessprövning enligt OSL och säkerhetsskyddsklassificering. Används när någon ska "klassa information", "göra en informationsklassning", använda KLASSA eller MCF:s metodstöd, sätta K-R-T-nivåer på ett system, en e-tjänst eller en molntjänst, eller behöver underlag för säkerhetskrav i en upphandling.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Informationsklassning

Hjälper verksamheten att bedöma hur skyddsvärd dess information är – så att skyddet blir tillräckligt där det behövs och inte onödigt dyrt där det inte behövs.

## När skillen passar

- Klassning av informationsmängder inför ett nytt system, en e-tjänst, molntjänst eller AI-tjänst.
- Förberedelse eller kvalitetsgranskning av klassning i KLASSA eller egen modell.
- Inventering av informationsmängder och utseende av informationsägare.
- Översättning av klassning till skyddsåtgärder och krav.

**Inte för:** sekretessprövning vid begäran om allmän handling (`offentlighet-sekretess`), konsekvensbedömning enligt GDPR (`konsekvensbedomning-dataskydd`), riskanalys av hot och sårbarheter i detalj (`riskanalys`, `sakerhetsgranskning`), säkerhetsskyddsanalys och säkerhetsskyddsklassificering enligt säkerhetsskyddslagen (kräver säkerhetsskyddschef), kravformulering i upphandling (`kravspecifikation`).

## Grundregler

1. **Klassningen görs av verksamheten.** Informationsägaren (den som ansvarar för verksamheten och informationen) beslutar om klassningen. AI-stödet strukturerar och föreslår med motivering. För statliga myndigheter har ansvaret för klassning enligt MSBFS 2020:6 inte fått överlåtas till någon annan – kontrollera aktuellt regelverk.
2. **Klassa informationsmängden, inte systemet.** Ett system ärver den högsta klassningen av de informationsmängder det behandlar (aggregering kan höja nivån).
3. **Informationsklassning är inte sekretessprövning.** Klassning bedömer skyddsbehov i förväg för att välja åtgärder; sekretessprövning görs i det enskilda fallet när någon begär ut en handling. Att information klassas högt för konfidentialitet betyder inte att den är sekretessbelagd – och omvänt. Säkerhetsskyddsklassificering (säkerhetsskyddslagen) är ytterligare ett separat system.
4. **Använd organisationens modell.** Antal nivåer och kriterier bestäms av organisationen (för verksamhetsutövare enligt cybersäkerhetslagen: 3 kap. 11 § MCFFS 2026:11). Fråga efter modellen; föreslå annars en enkel fyrgradig skala och säg att den är ett exempel.
5. **Inga verkliga uppgifter behövs.** Beskriv informationstyper, inte innehåll.

## Arbetsgång

Skala: **snabb** – preliminär K-R-T-bedömning av en informationsmängd. **Standard** – klassning av ett system eller en tjänst med flera informationsmängder. **Fördjupad** – inventering för en hel verksamhet med ägare, aggregering och åtgärdskoppling.

### 1. Avgränsa och identifiera informationsmängder
Vilken verksamhet, vilket system eller vilken tjänst? Lista informationsmängder (t.ex. "ansökan om försörjningsstöd", "schemauppgifter", "larmloggar") med beskrivning, källa, mottagare och informationsägare. Mall: `templates/klassningsmall.md`.

### 2. Bedöm konsekvenser per aspekt
För varje informationsmängd: vad blir konsekvensen om informationen
- **röjs** för obehöriga (konfidentialitet),
- **ändras felaktigt** eller inte är äkta (riktighet, inklusive autenticitet),
- **inte finns tillgänglig** när den behövs, och hur länge det kan pågå (tillgänglighet),
- i vissa modeller: **inte kan spåras** till vem som gjort vad (spårbarhet).

Bedöm konsekvenser för enskilda (liv, hälsa, integritet, ekonomi), för verksamheten (uppdrag, ekonomi, förtroende), för samhället och för efterlevnad av lag. Utgå från rimligt värsta fall, inte från befintligt skydd. Se `references/metodik.md` avsnitt 2.

### 3. Sätt nivå med motivering
Välj nivå per aspekt enligt organisationens kriterier. Motivera med konkret konsekvens ("felaktig dos i läkemedelslista kan leda till allvarlig skada för patient → riktighet hög"). Hänvisa till rättsliga krav som påverkar nivån (sekretessbestämmelser, dataskydd, arkivkrav, krav på tillgänglighet i lag).

### 4. Pröva aggregering och beroenden
Sammanställningar av många uppgifter kan vara mer skyddsvärda än enstaka uppgifter. Beroenden mellan system påverkar tillgänglighetskraven.

### 5. Koppla till skyddsåtgärder och riskanalys
Översätt nivåer till grundläggande skyddsåtgärder (se `references/metodik.md` avsnitt 4) och använd klassningen som ingång till riskanalysen. Enligt MCF:s allmänna råd bör nivåerna i klassning och riskanalys vara identiska eller kunna relateras till varandra.

### 6. Dokumentera, besluta och följ upp
Informationsägaren fastställer klassningen. Ange när den ska ses över (förändrad verksamhet, nytt system, ny leverantör, minst periodiskt).

## Leverans

En klassningstabell per informationsmängd (K, R, T, ev. S) med motivering, rättsliga krav som påverkat bedömningen, aggregeringsbedömning, förslag på skyddsåtgärder per nivå, öppna frågor och vem som ska fastställa. Märk förslaget **"Förslag – fastställs av informationsägaren"**.

## Kvalitetskontroll

`references/kvalitetskriterier.md`. Minst: informationsmängder (inte system) är klassade, varje nivå har konkret motivering, rimligt värsta fall används, sekretess och klassning hålls isär, informationsägare är angiven.

## Mänsklig granskning

- **Informationsägaren** fastställer klassningen.
- **Informationssäkerhetssamordnare** kvalitetssäkrar metod och konsekvens mellan klassningar.
- **Verksamhetskunniga** bekräftar konsekvensbedömningarna; **jurist/registrator** bekräftar tillämpliga sekretessbestämmelser.
- **Säkerhetsskyddschef** konsulteras om säkerhetskänslig verksamhet kan beröras.

## Referensfiler

- `references/metodik.md` – inventering, konsekvensbedömning, nivåskala, aggregering, åtgärder per nivå. Läs vid steg 1–5.
- `references/svensk-kontext.md` – cybersäkerhetslagen, MCFFS 2026:11, MSBFS 2020:6, KLASSA, MCF:s metodstöd, OSL och säkerhetsskydd. Läs när regelverk eller verktyg nämns.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte ska göra.
- `templates/klassningsmall.md` – mall för klassning.
- `examples/exempel.md` – exempel: digitalt trygghetslarm i Norrby kommun.
- `references/kallor.md` och `references/ai-verkstaden-principer.md` – källor och gemensamma principer.

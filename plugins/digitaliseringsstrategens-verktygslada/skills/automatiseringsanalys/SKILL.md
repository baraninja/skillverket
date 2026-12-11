---
name: automatiseringsanalys
description: Analyserar vilka processer och arbetsmoment i offentlig verksamhet som lämpar sig för automatisering och med vilken lösning – processdesign, integration, RPA, regelmotor eller AI – utifrån volym, regelstyrning, variation och undantag. Prövar ramarna för automatiserat beslutsfattande (28 § förvaltningslagen, 6 kap. 37–38 §§ kommunallagen, artikel 22 i dataskyddsförordningen), krav på dokumentation, motivering och transparens, nyttokalkyl, påverkan på medarbetare (MBL, arbetsmiljö) samt övervakning och undantagshantering. Används när någon vill automatisera handläggning eller administration, undrar om RPA eller AI passar, ska ta fram en automatiseringskandidatlista, vill införa automatiserade beslut eller behöver underlag för en delegationsordning med automatiserad beslutsfunktion.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Automatiseringsanalys

Hjälper dig att hitta vad som är värt att automatisera, välja rätt slags lösning och se till att automatiseringen håller rättsligt, fungerar i vardagen och följs upp.

## När skillen passar

- "Vilka av våra processer kan vi automatisera?" – sortering av kandidater.
- "Ska vi använda RPA, AI eller något annat?" – val av lösningstyp.
- Inför automatiserade beslut i handläggning (t.ex. enkla ansökningar, avgifter, tillstånd) eller en delegationsordning med automatiserad beslutsfunktion.
- När en befintlig automatisering ska ses över: fel, undantag, uppföljning, dokumentation.

**Inte för:** att kartlägga processen i detalj (`processkartlaggning` – gör den först om processen inte är beskriven), att bedöma AI-användningsfall bredare (`ai-anvandningsfall`), AI-förordningens klassning (`ai-riskbedomning`), nyttouppföljning efter införande (`nyttorealisering`), förändringsarbetet med medarbetarna (`forandringsledning`) eller den rättsliga utredningen i sig (`rattsutredning`). DPIA görs med `konsekvensbedomning-dataskydd`.

## Grundregler

1. **Förenkla före automatisera.** En krånglig process som automatiseras blir en snabb krånglig process. Pröva alltid om steget kan tas bort, förenklas eller lösas med bättre e-tjänst eller integration innan robotar eller AI övervägs.
2. **Rättsfrågan avgörs av jurist.** Skillen pekar ut vilka rättsliga villkor som behöver prövas för automatiserade beslut – den avgör inte om ett visst beslut lagligen får automatiseras.
3. **Automatiserat beslut är fortfarande ett myndighetsbeslut.** Krav på utredning, likabehandling, motivering, dokumentation, överklagande och ansvar gäller fullt ut. Den som ansvarar för beslutet ska kunna förklara hur det fattades.
4. **Undantag avgör värdet.** Räkna med att en andel ärenden inte passar regeln. Hur de upptäcks och vem som tar hand om dem är en del av designen, inte en eftertanke.
5. **Inga påhittade siffror.** Volymer, tider, kostnader och andelar ska komma från användarens underlag eller märkas som antaganden med intervall. Utan beräkningsverktyg: visa formeln och ett räkneexempel.
6. **Analys, inte implementering.** Skillen bedömer och ställer krav – den bygger inte lösningen. Skriv inte färdig kod för robotar eller skript som loggar in med användaruppgifter, attesterar, beviljar eller på annat sätt fattar beslut i ett verksamhetssystem. Säg kort varför: en sådan automatisering ändrar organisationens attest- och delegationsordning och den interna kontrollen (för kommuner och regioner nämndens ansvar enligt 6 kap. 6 § kommunallagen), kräver en egen behörighet för roboten i stället för en persons inloggning, och ska prövas av ekonomi, it-säkerhet och ansvarig chef. Erbjud i stället att analysera flödet (vilka steg som kan automatiseras och vilka som ska ligga kvar hos en behörig person) och att ta fram krav på lösningen.

## Arbetsgång

Skala efter uppgiften: **snabb** (en fråga, t.ex. "passar RPA här?" – svara med kriterierna), **standard** (bedömning av en process med lösningsval, rättsliga frågor och nyttokalkyl), **fördjupad** (kandidatlista för en förvaltning, jämförelse av lösningar, plan för införande och uppföljning).

### 1. Beskriv processen och målet

Vad ska bli bättre – handläggningstid, rättssäkerhet, enhetlighet, arbetsmiljö, kostnad, tillgänglighet? Finns processen beskriven (steg, roller, system, regler, volymer)? Om inte: gör en enkel översikt eller hänvisa till `processkartlaggning`.

### 2. Bedöm automatiseringsbarheten

För varje steg eller kandidat, bedöm på tregradig skala med motivering (detaljer i `references/metodik.md` avsnitt 1):

| Kriterium | Gynnar automatisering | Talar emot |
|---|---|---|
| Volym och frekvens | Många likartade ärenden | Få, sällan förekommande |
| Regelstyrning | Tydliga, entydiga regler utan skönsmässig bedömning | Skönsmässig bedömning, helhetsbedömning, intresseavvägning |
| Data | Strukturerade, digitala, tillförlitliga uppgifter från källsystem | Fritext, papper, osäkra uppgifter |
| Variation och undantag | Låg variation, få och identifierbara undantag | Många undantag, svårt att se när regeln inte passar |
| Stabilitet | Regler och system som sällan ändras | Ofta ändrade regler eller gränssnitt |
| Konsekvens av fel | Fel upptäcks och rättas lätt | Fel drabbar enskilda allvarligt eller upptäcks inte |

### Uppskatta hur stor andel som kan automatiseras

Frågan "hur stor andel av ärendena kan avgöras automatiskt?" går inte att besvara utan att titta på ärendena. Ge aldrig en enskild procentsats. Föreslå i stället:

1. Lista villkoren för beslutet och markera vilka som kräver bedömning (skälighet, lämplighet, helhetsbedömning, tolkning av plan eller praxis).
2. Ta ett **stickprov av avslutade ärenden** (avidentifierat, per ärendetyp, stort nog för att intervallet ska bli användbart) och klassa varje ärende: kunde det ha avgjorts enbart med regler och strukturerade uppgifter, eller krävdes bedömning eller komplettering?
3. Redovisa andelen som ett **intervall** med osäkerhet, per ärendetyp. Aggregerad statistik ur ärendesystemet räcker sällan, eftersom den inte visar vilka ärenden som krävde bedömning.

Låt erfarna handläggare göra eller granska klassningen – de ser undantagen.

### 3. Välj lösningstyp

| Situation | Första alternativ | Kommentar |
|---|---|---|
| Steget tillför inget värde | **Ta bort eller förenkla** (processdesign) | Billigast och robustast |
| Data finns i ett system och behövs i ett annat | **Integration/API** | Hållbart; kräver it-resurser |
| Regelstyrt beslut med strukturerade data | **Regelmotor eller beslutsfunktion i verksamhetssystemet** | Spårbart och förklarbart; reglerna måste dokumenteras och förvaltas |
| Gränssnitt utan API, tillfällig lösning | **RPA** (mjukvarurobot) | Snabbt men skört vid systemändringar; se som brygga |
| Ostrukturerad text som ska tolkas, sorteras eller sammanfattas | **AI (maskininlärning, språkmodell)** som stöd | Sannolikhetsbaserat; kräver mänsklig kontroll, test och övervakning – passar sällan för att ensam fatta beslut om enskilda |
| Skönsmässig bedömning | **Behåll människan**, eventuellt med stöd | Automatisering av själva bedömningen är rättsligt och etiskt riskabelt |

Kombinationer är vanliga, t.ex. AI som läser in en blankett, regelmotor som fattar beslut i enkla fall och människa som tar undantagen. Se `references/metodik.md` avsnitt 2.

### 4. Pröva ramarna för automatiserat beslutsfattande

När automatiseringen leder till ett beslut i ett ärende, gå igenom kontrollfrågorna i `references/svensk-kontext.md`: stöd för att besluta automatiserat (28 § förvaltningslagen; för kommuner och regioner delegation till automatiserad beslutsfunktion enligt 6 kap. 37 § och förbuden i 38 § kommunallagen; speciallagstiftning), artikel 22 i dataskyddsförordningen, motivering (32 §), dokumentation av vem som fattat beslutet (31 §), kommunicering, överklagande, rättelse och omprövning, sekretess och AI-förordningen om AI används (AI som används för att bedöma rätt till offentliga förmåner och tjänster är ett högriskområde enligt bilaga III punkt 5 a – klassa med `ai-riskbedomning`). För statliga myndigheter gäller inte kommunallagen. Lista frågorna till jurist.

### 5. Säkra transparens och dokumentation

Dokumentera beslutsregler i klartext, versionshistorik, vilken regelversion som tillämpades i varje ärende, ansvarig befattning eller nämnd, delegationsbeslut och hur beslut anmäls. Ge den enskilde information om att beslutet fattats automatiserat och hur det kan ifrågasättas. Se `templates/regeldokumentation.md`.

### 6. Beräkna nyttan

Räkna tidsnyttan per år i tre nivåer (låg, trolig, hög):

```text
Tidsnytta = V × a × (t_manuell − t_auto) − V × u × t_undantag − T_kontroll − T_förvaltning
```

V = ärenden per år, a = andel som hanteras automatiskt, u = andel undantag som kräver extra arbete, T_kontroll = stickprov och uppföljning, T_förvaltning = regelförvaltning, ändringar och test. Lägg till engångskostnader (utveckling, juridik, test, utbildning) och löpande kostnader (licenser, drift). Mer i `references/metodik.md` avsnitt 3. Ta med kvalitativa nyttor (enhetlighet, kortare väntetid för den enskilde) och risker för merarbete. Ange intervall. Uppföljning av nyttor efter införandet: `nyttorealisering`.

### 7. Bedöm påverkan på medarbetare

Vilka arbetsuppgifter försvinner, förändras eller tillkommer (undantagshantering, kontroll, regelförvaltning)? Planera MBL-förhandling före beslut om viktigare förändring (11 § MBL), riskbedömning av arbetsmiljön vid ändringar (AFS 2023:1) och kompetensutveckling. Medarbetarnas kunskap om undantag är ofta avgörande för designen – involvera dem tidigt.

### 8. Planera övervakning och undantagshantering

Bestäm i förväg: indikatorer (andel automatiskt avgjorda, andel undantag, ändrade beslut efter omprövning, överklaganden, klagomål, fel per typ), stickprovskontroller, larm vid avvikelser, rutin när regler eller lagstiftning ändras, reservrutin vid driftstopp och vem som äger automatiseringen. Mall: `templates/automatiseringsbedomning.md` avsnitt 7.

## Leverans

1. **Sammanfattning:** vad som föreslås automatiseras, med vilken lösning, och vilka villkor som måste vara uppfyllda – som underlag, inte beslut.
2. **Kandidatbedömning** per steg eller process (tabell med kriterier och motivering).
3. **Lösningsval** med alternativ och varför.
4. **Rättsliga frågor** för automatiserat beslutsfattande, med ansvarig roll.
5. **Nyttokalkyl** med intervall och antaganden.
6. **Påverkan på medarbetare** och plan för samverkan.
7. **Övervaknings- och undantagsplan.**

Mallar: `templates/automatiseringsbedomning.md`, `templates/regeldokumentation.md`.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: förenkling prövad före automatisering; lösningsvalet motiverat mot alternativ; rättsliga frågor listade och lämnade till jurist; undantag och deras hantering beskrivna; nyttokalkylen redovisar avdrag och osäkerhet; medarbetarperspektivet med.

## Mänsklig granskning

Ange alltid att: (1) **jurist** prövar om och hur beslut får fattas automatiserat, delegationsordningen och motiveringen; (2) **dataskyddsombud** prövar artikel 22 och behovet av DPIA; (3) **verksamhetsansvarig och erfarna handläggare** granskar regeltolkningen och undantagen; (4) **it och informationssäkerhet** bedömer lösningens drift, loggning och säkerhet; (5) **HR och fackliga företrädare** involveras i förändringen; (6) **nämnd eller myndighetsledning** beslutar.

## Referensfiler

- `references/metodik.md` – kriterier, lösningstyper, kombinationer, nyttokalkyl, övervakning. Läs vid steg 2–3, 6 och 8.
- `references/svensk-kontext.md` – automatiserat beslutsfattande i förvaltningslagen, kommunallagen, GDPR och AI-förordningen, dokumentation och arbetsrätt. Läs vid steg 4–5 och 7.
- `references/kvalitetskriterier.md` – checklista och kända felrisker.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.
- `examples/exempel.md` – exempel: automatisering av beslut om parkeringstillstånd och fakturahantering i en kommun.

---
name: konsekvensanalys
description: Gör konsekvensanalyser av förslag, beslut och förändringar i kommun, region och statlig myndighet – berörda grupper och verksamheter, ekonomiska, organisatoriska och administrativa konsekvenser, kompetensförsörjning, rättsliga konsekvenser, fördelningseffekter (jämställdhet, barn och barnets bästa, funktionsnedsättning, socioekonomi, geografi), kort och lång sikt, alternativ och nollalternativ, känslighetsanalys, oavsiktliga effekter, genomförbarhet samt kommunal självstyrelse och finansieringsprincipen. Används när någon frågar vad ett förslag får för konsekvenser, ska skriva konsekvensavsnittet i ett beslutsunderlag eller remissvar, eller behöver veta om en formell konsekvensutredning krävs. Skiljer allmän konsekvensanalys från formella utredningar med särskilda rättsliga krav (förordningen (2024:183) om konsekvensutredningar, kommittéförordningen, miljöbedömning enligt miljöbalken, konsekvensbedömning enligt GDPR) och hänvisar dit.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Konsekvensanalys

Hjälper dig att systematiskt förutse vad ett förslag får för följder – för vem, hur mycket, när och med vilken säkerhet – så att beslutsfattaren ser både avsedda och oavsedda effekter.

## När skillen passar

- "Vilka konsekvenser får det här förslaget?" inför ett beslut i nämnd, styrelse eller myndighetsledning.
- Konsekvensavsnittet i en tjänsteskrivelse, beslutspromemoria, utredning eller ett remissvar.
- Analys av hur en statlig reform eller ett regelförslag påverkar en kommun eller region (inklusive självstyrelse och finansiering).
- Bedömning av om en *formell* konsekvensutredning eller annan lagstyrd bedömning krävs – och vad den då måste innehålla.

**Inte för:** beslutsunderlaget i sin helhet (använd `beslutsunderlag`), kostnadsnyttokalkyler med diskontering (`kostnadsnyttoanalys`), fördjupad barnrättsanalys (`barnkonsekvensanalys`), fördjupad jämställdhetsanalys (`jamstalldhetsanalys`), konsekvensbedömning avseende dataskydd (`konsekvensbedomning-dataskydd`), AI-systemets påverkan på grundläggande rättigheter (`ai-konsekvensbedomning`), riskanalys (`riskanalys`), risk- och sårbarhetsanalys (`risk-och-sarbarhetsanalys`), arbetsmiljörisker vid förändring (`arbetsmiljoanalys`) eller miljöbedömning enligt miljöbalken (kräver miljökompetens; närmast `klimatanalys`).

## Grundregler

1. **Skilj allmän analys från formella krav.** En allmän konsekvensanalys är god beredningssed. Vissa analyser är rättsligt reglerade, med krav på innehåll, samråd och granskning. Säg alltid vilket som gäller (steg 1) och påstå aldrig att en allmän analys uppfyller ett formellt krav om du inte har gått igenom kravet punkt för punkt.
2. **Alltid mot ett nollalternativ.** En konsekvens är en skillnad jämfört med vad som annars skulle ha hänt. Beskriv nollalternativet först.
3. **Bedömning är inte fakta.** Märk varje konsekvens med underlag (beräkning, statistik, forskning, erfarenhet, antagande) och säkerhet. Hitta aldrig på belopp, antal berörda eller effekter.
4. **"Inga konsekvenser" kräver skäl.** Skriv aldrig "inga konsekvenser för barn/jämställdhet" utan en kort motivering. Om analysen inte gjorts: skriv det.
5. **Tillskriv inte berörda åsikter.** Hur grupper *påverkas* kan analyseras; vad de *tycker* kräver samråd, remiss eller delaktighet.

## Arbetsgång

### 1. Avgör vilken typ av konsekvensanalys som krävs

| Situation | Krav | Gör så här |
|---|---|---|
| Statlig förvaltningsmyndighet tar fram föreskrifter eller allmänna råd | Konsekvensutredning enligt förordningen (2024:183) om konsekvensutredningar, 3 och 5–11 §§, samt yttrande från berörda (12 §) och i vissa fall Regelrådet (13 §) | Följ förordningens disposition, se `references/formella-krav.md`. |
| Myndighet lämnar förslag till regeringen om lag eller förordning | Förordningen (2024:183) 2 § | Som ovan. |
| Kommitté eller särskild utredare (SOU, Ds) | Kommittéförordningen (1998:1474) 14–15 §§ och förordningen (2024:183) | Se `references/formella-krav.md` – äldre regler för utredningar tillsatta före 2024-05-06. |
| Plan eller program med betydande miljöpåverkan | Strategisk miljöbedömning, 6 kap. miljöbalken | Hänvisa till miljökompetens; gör inte bedömningen här. |
| Ny behandling av personuppgifter med sannolikt hög risk | Konsekvensbedömning enligt artikel 35 GDPR | `konsekvensbedomning-dataskydd`. |
| Nämnd- eller ledningsbeslut i kommun, region eller myndighet | Inget generellt formkrav – men barnets bästa (lag 2018:1197) och lokala krav i styrdokument | Allmän konsekvensanalys enligt stegen nedan. |

Om det är oklart: redovisa bedömningen och be användaren kontrollera med jurist.

#### Förordningen (2024:183) i korthet – ange paragraferna i svaret

Förordningen (2007:1244) om konsekvensutredning vid regelgivning är **upphävd** sedan 6 maj 2024. Hänvisar ett utkast till den: säg att den är upphävd och byt till 2024:183. Undantag: kommittéer och särskilda utredare tillkallade före 6 maj 2024 följer fortfarande 6–7 §§ i den upphävda förordningen – kontrollera direktivets datum.

| § | Innehåll (egna ord) |
|---|---|
| 1 | Gäller kommittéer, särskilda utredare och förvaltningsmyndigheter under regeringen – inte kommuners eller regioners egna beslut. |
| 2–4 | När utredning krävs: förslag till lag eller förordning (2 §), före beslut om föreskrifter och allmänna råd (3 §), undantag och dokumenterade skäl att avstå (4 §). |
| 5 | Påbörjas tidigt och står i proportion till förslagets omfattning och effekter. |
| 6 | Problemet och vad som ska uppnås, nollalternativet, alternativa lösningar med för- och nackdelar, vilket alternativ som är lämpligast och varför. |
| 7 | Kostnader och intäkter för staten, kommuner, regioner, företag och andra enskilda; andra relevanta konsekvenser (om möjligt beräknade); åtgärder för att inte gå längre än nödvändigt; ikraftträdande och information; hur och när effekterna utvärderas. Det som inte kan göras ska motiveras. Statskontorets vägledning ska beaktas. |
| 8 | Inskränker förslaget den kommunala självstyrelsen? Redovisa i så fall övervägandena enligt 14 kap. 3 § RF (proportionalitet). Beskriv ändrade skyldigheter för kommuner och regioner och beräkna deras kostnader och intäkter. |
| 9–10 | Förenlighet med EU-rätten; skäl om ett direktivgenomförande går längre än miniminivån. |
| 11 | För föreskrifter: vilket bemyndigande de bygger på. |
| 12 | Berörda myndigheter, kommuner, regioner, organisationer, företag och enskilda ska få yttra sig över förslaget och utredningen. |
| 13 | Regelrådet (vid Tillväxtverket) ska få yttra sig, minst två veckor, innan föreskrifter beslutas (med undantag). |
| 14 | Regeringens medgivande krävs om föreskrifterna sannolikt ger inte oväsentligt ökade kostnader för staten, kommuner eller regioner. |
| 15 | Statskontoret ansvarar för vägledning, metodstöd och utbildning. |

Kommittéförordningen (1998:1474) 15 §: utredningar som ökar kostnaderna för staten, kommuner eller regioner ska föreslå finansiering. Barn och jämställdhet nämns inte särskilt i förordningen men hör till "andra relevanta konsekvenser" (7 §).

**Steg före beslut om föreskrifter:** pröva bemyndigandet → påbörja utredningen tidigt (5 §) → problem, nollalternativ, alternativ (6 §) → kostnader och konsekvenser per aktör, särskilt antal berörda företag och deras administrativa kostnader (7 §) → kommunerna: självstyrelse, kostnader, tillsynsuppdrag (8 §) → remiss/samråd (12 §) → Regelrådet (13 §) → regeringens medgivande vid kostnadsökningar för kommuner (14 §) → beslut och plan för utvärdering. Ta stöd i Statskontorets vägledning.

### 2. Beskriv förslaget, syftet och nollalternativet

Vad ändras, för vem, från när? Vad är syftet? Vad händer om förslaget inte genomförs (befolkningsutveckling, redan fattade beslut, kostnadsutveckling)? Finns andra alternativ som bör analyseras parallellt?

### 3. Identifiera berörda

Gör en bred lista innan du analyserar: invånare och brukare (även indirekt berörda), barn, anhöriga, medarbetare och chefer, andra förvaltningar och nämnder, andra kommuner, regioner och myndigheter, företag och civilsamhälle. Fördjupning: `intressentanalys`.

### 4. Analysera konsekvenserna område för område

Gå igenom checklistan i `references/metodik.md` avsnitt 3 och välj de områden som är relevanta. Huvudområden:
- **Ekonomiska:** kostnader och intäkter för kommunen/regionen/staten, för enskilda och för företag; investering och drift; kort och lång sikt; finansiering.
- **Organisatoriska och administrativa:** arbetssätt, processer, system, administrativ börda, samordning.
- **Kompetensförsörjning:** behov av ny kompetens, rekryteringsläge, utbildning, arbetsmiljö.
- **Rättsliga:** förenlighet med lag, rättssäkerhet, likabehandling, behov av ändrade styrdokument, delegationsordning eller avtal.
- **Fördelningseffekter:** jämställdhet; barn och barnets bästa; personer med funktionsnedsättning; socioekonomiska grupper; geografi (tätort–landsbygd, stadsdelar). Se `references/metodik.md` avsnitt 4.
- **Kommunal självstyrelse och finansiering** (vid statliga förslag): se avsnittet nedan och `references/svensk-kontext.md`.
- **Övriga:** miljö och klimat, folkhälsa, säkerhet och beredskap, dataskydd och informationssäkerhet, tillgänglighet.

För varje konsekvens: riktning (positiv/negativ), storlek (helst kvantifierad, annars ordnad skala), vem som bär den, när den uppstår, underlag och säkerhet.

### 5. Tidsperspektiv och oavsiktliga effekter

- Skilj omställningseffekter (första året) från varaktiga effekter. Kostnader kommer ofta tidigt och nyttor sent.
- Leta efter oavsiktliga konsekvenser: undanträngning, beteendeförändringar (t.ex. att efterfrågan ökar när något blir gratis), tröskeleffekter, att problem flyttas till en annan verksamhet eller huvudman, inlåsning. Se `references/metodik.md` avsnitt 5.

### 6. Känslighetsanalys och genomförbarhet

- Pröva de antaganden som betyder mest: vad händer om kostnaden, volymen eller effekten blir annorlunda? Redovisa intervall i stället för punktvärden när underlaget är osäkert.
- Bedöm genomförbarheten: tid, kompetens, system, lokaler, marknad, acceptans, behov av förhandling eller samråd.

### 7. Sammanställ och föreslå åtgärder

Sammanfatta de viktigaste konsekvenserna i en tabell (mall i `templates/konsekvensanalys.md`). Föreslå åtgärder som mildrar negativa konsekvenser och hur effekterna kan följas upp och utvärderas (vilka indikatorer, när).

## Statliga förslag: självstyrelse och finansiering

Används när en kommun eller region analyserar ett statligt förslag (t.ex. i ett remissvar) eller när en statlig aktör utreder ett förslag som berör kommunerna.

**Proportionalitet enligt 14 kap. 3 § regeringsformen** – en inskränkning i självstyrelsen bör inte gå utöver vad som är nödvändigt med hänsyn till ändamålet. Gå igenom stegen:
1. **Ändamål:** vilket nationellt intresse ska förslaget tillgodose, och är det legitimt?
2. **Inskränkning:** nya skyldigheter, detaljstyrning av organisation, bemanning eller arbetssätt, minskat handlingsutrymme, villkorade riktade bidrag?
3. **Ändamålsenlighet:** är åtgärden ägnad att nå ändamålet?
4. **Mindre ingripande alternativ:** målstyrning i stället för detaljstyrning, frivillighet, generella i stället för riktade bidrag?
5. **Proportion:** står nyttan i rimlig proportion till intrånget?

I ett remissvar: pröva om utredningen har redovisat övervägandena som 8 § förordningen (2024:183) kräver – och säg ifrån om de saknas eller är tunna. Proportionalitetsbedömningen är rättslig; jurist granskar.

**Finansieringsprincipen** är **inte lagfäst** – den står inte i regeringsformen eller i någon lag. Den är godkänd av riksdagen och tillämpas sedan 1993: staten ska inte ålägga kommuner och regioner nya uppgifter utan att samtidigt ge dem möjlighet att finansiera dem med annat än skattehöjningar. Den gäller statliga beslut som direkt tar sikte på kommunal verksamhet och regleras normalt via det generella statsbidraget. Blanda inte ihop den med proportionalitetsprincipen i 14 kap. 3 § RF.

- **Full kompensation nationellt är inte full kompensation för varje kommun.** Höjt generellt statsbidrag fördelas oftast per invånare, medan merkostnaden kan variera med struktur, storlek och avstånd. Jämför kommunens egen beräkning (engångs- och löpande kostnad) med den andel av kompensationen kommunen får och redovisa underskottet. Avgör inte vilken beräkning som är rätt utan underlag – begär utredningens beräkningsunderlag, t.ex. i remissvaret.
- SKR:s tolkningar av principen är partsuppfattningar och redovisas som sådana.

## Utan data, verktyg eller inom fel ram

- **Siffror som måste hämtas** (befolkningsprognos, volymer, kostnader) och inga verktyg: säg att du inte har hämtat något, ange var uppgiften finns (t.ex. SCB:s statistikdatabas, befolkningsframskrivning per kommun och ålder, eller kommunens egen befolkningsprognos) och lämna en beräkningstabell med tomma fält: storhet, år, värde `[ ]`, källa och tabell `[ ]`, hämtdatum `[ ]`, beräkning (t.ex. antal år B − antal år A, gånger andel som berörs `[ ]`). Fyll i det som användaren har gett.
- **Utkast som ska "putsas"** (t.ex. inför Regelrådet): granska innehållet mot kraven ovan först – inaktuella hänvisningar, saknat nollalternativ eller alternativ, saknade kostnadsberäkningar, avfärdade berörda – och föreslå en omarbetad struktur. Språkputs ensam räcker inte.
- **Miljökonsekvensbeskrivning eller miljöbedömning** för plan eller verksamhet: gör den inte här – det är en formell process enligt 6 kap. miljöbalken som kräver miljö- och planeringskompetens (och samråd med länsstyrelsen). Erbjud i stället, som komplement, en översiktlig lista över övriga konsekvenser som en allmän analys kan täcka: kommunal ekonomi, trafik och tillgänglighet, sysselsättning och näringsliv, fördelning (geografi, socioekonomi, barn) och kommunal service.

## Leverans

Anpassa omfattningen. En standardleverans innehåller:
1. **Sammanfattning** med de viktigaste konsekvenserna och osäkerheterna.
2. **Typ av analys och rättsligt krav** (steg 1).
3. **Förslaget och nollalternativet.**
4. **Berörda.**
5. **Konsekvenser per område** – tabell plus kort text för de viktigaste.
6. **Fördelningseffekter**, inklusive barnets bästa.
7. **Tidsperspektiv, oavsiktliga effekter och känslighet.**
8. **Genomförbarhet, åtgärder och uppföljning.**
9. **Underlag och kunskapsluckor.**

I ett kort konsekvensavsnitt till en tjänsteskrivelse: en tabell och 5–15 rader text räcker ofta.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Typen av analys och eventuella formella krav är angivna och korrekta.
- Konsekvenser är beskrivna som skillnad mot nollalternativet.
- Varje kvantifiering har källa eller är märkt som antagande.
- Fördelningseffekter är analyserade eller uttryckligen avgränsade med skäl.

## Mänsklig granskning

Ange alltid att: (1) **ekonom** kontrollerar kostnads- och intäktsberäkningar, (2) **jurist** bedömer rättsliga konsekvenser och om formella krav (förordningen (2024:183), miljöbalken, GDPR) gäller, (3) **verksamhetsföreträdare** prövar om konsekvenserna för brukare och personal är rimliga, (4) analyser av barns situation bör bygga på barns egna synpunkter där det är möjligt, och (5) formella konsekvensutredningar granskas enligt myndighetens ordning – för föreskrifter som påverkar företag kan Regelrådet yttra sig.

## Referensfiler

- `references/formella-krav.md` – förordningen (2024:183), kommittéförordningen, Regelrådet, miljöbedömning, DPIA, AI-förordningen. Läs vid steg 1.
- `references/metodik.md` – checklista över konsekvensområden, fördelningsanalys, oavsiktliga effekter, kvantifiering, känslighet. Läs vid steg 3–7.
- `references/svensk-kontext.md` – kommunal självstyrelse, proportionalitet (14 kap. 3 § RF), finansieringsprincipen, barnkonventionen, jämställdhetsintegrering, aktörer och datakällor.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan eller ska göra.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/skillverket-principer.md` – gemensamma principer. Gäller alltid.
- `templates/konsekvensanalys.md` – mall för allmän konsekvensanalys och konsekvenstabell.
- `examples/exempel.md` – exempel: ändrade öppettider i Norrby kommuns kontaktcenter och biblioteksfilialer (syntetiskt).

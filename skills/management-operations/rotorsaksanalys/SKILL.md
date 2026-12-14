---
name: rotorsaksanalys
description: Leder en rotorsaksanalys i offentlig verksamhet – från problemformulering och händelseförlopp till orsaksanalys med fiskbensdiagram, 5 varför och felträd, prövning av hypoteser mot data och åtgärder rangordnade efter styrka. Används när något har gått fel eller ett problem återkommer och man undrar varför det händer, ska göra en händelseanalys, avvikelseutredning, lex Maria- eller lex Sarah-utredning, analysera klagomål eller ta fram åtgärder som faktiskt förhindrar upprepning. Har ett systemperspektiv och letar inte efter skyldiga individer.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Rotorsaksanalys

Hjälper dig att förstå varför ett problem eller en händelse uppstod och att välja åtgärder som minskar risken för upprepning – med fokus på system, inte på syndabockar.

## När skillen passar

- En händelse eller avvikelse ska utredas: felaktig utbetalning, missat beslut, IT-incident, vårdskada, missförhållande i omsorgen.
- Ett problem återkommer (långa handläggningstider, upprepade klagomål, återkommande fel i en process) och man vill förstå mekanismerna.
- Någon har ett förslag på "orsak" eller "åtgärd" och vill pröva om det håller.
- Planering och dokumentation av en händelseanalys enligt vårdens och omsorgens etablerade metod.

**Inte för:** framåtblickande riskbedömning av något som ännu inte hänt (`riskanalys`, `risk-och-sarbarhetsanalys`), personalärenden, disciplinära bedömningar eller utredning av enskild medarbetares skuld (HR och arbetsrätt), kartläggning av hela processer (`processkartlaggning`), effektmätning av genomförda åtgärder (`effektutvardering`). Rättsliga bedömningar av om en händelse är anmälningspliktig gör verksamhetens ansvariga, med stöd av jurist vid behov.

## Grundregler

1. **System före individ.** Fråga vad i förutsättningarna (rutiner, bemanning, IT-stöd, utbildning, kommunikation, organisation, miljö) som gjorde att händelsen kunde inträffa. Beskriv handlingar, inte personer. Använd funktioner ("handläggare A", "nattpersonal") – aldrig namn. Om användaren söker en skyldig: förklara varför det sällan förhindrar upprepning och var individärenden hör hemma.
2. **Orsaker är hypoteser tills de prövats.** Skilj mellan vad som är belagt i underlaget, vad som är en rimlig hypotes och vad som är okänt. Föreslå hur hypoteser kan prövas med data.
3. **Inga personuppgifter i onödan.** Utredningen kan genomföras med avidentifierade uppgifter. Be användaren ta bort namn, personnummer och journaluppgifter. Om sådana redan finns i underlaget: använd dem inte i leveransen och påpeka det.
4. **Åtgärder ska vara starka nog.** Föreslå inte bara utbildning och "påminnelse om rutinen" – de är svaga åtgärder. Sträva efter minst en stark eller medelstark åtgärd per huvudorsak.

## Arbetsgång

### 1. Välj ambitionsnivå

| Situation | Nivå | Leverans |
|---|---|---|
| Enkel avvikelse, tydligt förlopp | Snabb | Kort förlopp, 2–4 orsaker, 1–3 åtgärder. 5 varför kan räcka. |
| Återkommande problem eller allvarligare händelse | Standard | Problemformulering, förlopp, fiskben, prövade hypoteser, åtgärdsplan. |
| Allvarlig händelse, flera enheter, lex Maria/lex Sarah | Fördjupad | Händelseanalys med analysteam, intervjuer, tidslinje, orsaksträd, åtgärder med mått, rapport. Kräver människor som gör intervjuer och analys. |

### 2. Formulera problemet

Skriv en problemformulering som är **beskrivande, inte förklarande**: vad hände (eller händer), var, när, hur ofta, med vilken konsekvens – och vad som borde ha hänt. Undvik att bygga in orsak eller lösning ("problemet är att personalen inte följer rutinen" är redan en slutsats). Avgränsa vad som ingår.

### 3. Beskriv förloppet

- Enskild händelse: tidslinje med händelser, beslut och informationsflöden. Markera var förloppet avvek från det förväntade och var det fanns möjlighet att upptäcka eller stoppa det (barriärer som fungerade eller inte fungerade).
- Återkommande problem: beskriv mönstret med data – frekvens, variation över tid, var och för vilka det inträffar (stratifiering). Ett paretodiagram visar ofta var problemet är koncentrerat (gör så här: `references/metodik.md` avsnitt 6; 80/20 är en tumregel, inte en lag).

### 4. Identifiera orsaker

Välj metod efter problemet (fördjupning i `references/metodik.md`):

| Problemtyp | Metod |
|---|---|
| Enkelt, linjärt förlopp | 5 varför – men följ flera grenar och stanna vid påverkbara systemfaktorer |
| Flera samverkande faktorer | Fiskbensdiagram (Ishikawa) med kategorier anpassade till verksamheten |
| Allvarlig händelse, behov av struktur | Orsaksträd/händelseanalys: från händelse till bakomliggande orsaker, med "och"/"eller"-logik |
| Säkerhetskritiska system, flera barriärer | Felträdsanalys (grunder) |
| Mönster i stora datamängder | Stratifiering, paretoanalys, run chart – innan man frågar varför |

Fråga i varje led: "Varför var det möjligt?" snarare än "Vem gjorde fel?". Täck in kategorier som rutiner och instruktioner, kompetens och introduktion, bemanning och arbetsbelastning, IT-stöd och teknik, kommunikation och överlämningar, organisation och ansvar, styrning och resurser, fysisk miljö, samt patient- eller brukarfaktorer.

### 5. Pröva hypoteserna

För varje trolig orsak: vilket belägg finns, vad skulle vi förvänta oss att se om den stämmer, och vilka data kan pröva det (ärendesystem, loggar, avvikelserapporter, stickprov, intervjuer, observation)? Märk varje orsak som **belagd**, **trolig** eller **möjlig/opprövad**. Har du inte tillgång till data: säg det och föreslå hur användaren prövar hypotesen. Påstå aldrig att en kontroll gjorts som inte gjorts.

### 6. Välj åtgärder

Rangordna förslag efter styrka (se `references/metodik.md` avsnitt 5):

- **Starka:** förändringar som gör felet svårt eller omöjligt – ändrad design av system eller process, tvingande funktioner i IT-stöd, förenkling, standardisering av utrustning, ändrad bemanning eller organisation.
- **Medelstarka:** checklistor, minskad arbetsbelastning, påminnelser i systemet, dubbelkontroll med tydlig metod, ökad redundans, simuleringsträning.
- **Svaga:** utbildning, ny eller ändrad skriftlig rutin, information, varningsskyltar, "uppmana till uppmärksamhet".

Varje åtgärd ska ha ansvarig funktion, tidplan, och mått – ett processmått (är åtgärden genomförd?) och ett utfallsmått (minskar problemet?). Ange att åtgärdernas effekt ska följas upp.

### 7. Sammanställ och kommunicera

Använd `templates/rotorsaksrapport.md`. Återkoppla till dem som berörs, inklusive de som rapporterade händelsen – det stärker rapporteringskulturen.

## Svensk kontext i korthet

- **Vård:** vårdgivaren ska utreda händelser som medfört eller kunnat medföra vårdskada och anmäla allvarliga till IVO (lex Maria, patientsäkerhetslagen 2010:659, 3 kap. 3 och 5 §§). SKR:s handbok för händelseanalys är etablerad metod.
- **Socialtjänst och LSS:** lex Sarah – rapportering, utredning och vid allvarligt missförhållande anmälan till IVO. Kontrollera aktuellt lagrum: ny socialtjänstlag gäller sedan 2025.
- **Övriga verksamheter:** avvikelsehantering, systematiskt arbetsmiljöarbete (AFS 2023:1 vid tillbud och olyckor), informationssäkerhetsincidenter, felaktiga utbetalningar och intern kontroll.

Detaljer, och vad som är rättsliga krav kontra praxis: `references/svensk-kontext.md`.

## Leverans

Skala efter nivå. En standardleverans innehåller: problemformulering, förlopp eller mönster, orsaksanalys (diagram i text eller tabell), tabell med orsaker och evidensstatus, åtgärdsplan med styrka, ansvar och mått, osäkerheter och vad som återstår att pröva, samt instruktion för mänsklig granskning.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: inga namn eller skuldbeläggande formuleringar; varje orsak har evidensstatus; minst en stark eller medelstark åtgärd per huvudorsak eller en motivering till varför det saknas; åtgärderna har mått.

## Mänsklig granskning

Ange att: (1) orsaksanalysen ska prövas av ett analysteam med personer som kan verksamheten och som inte själva var direkt inblandade, (2) faktauppgifter i förloppet ska stämmas av med de inblandade, (3) bedömningen av anmälningsskyldighet (lex Maria, lex Sarah, IMY-incident, arbetsmiljöanmälan) görs av den som verksamheten utsett, (4) åtgärdsplanen ska beslutas av ansvarig chef med mandat och resurser.

## Referensfiler

- `references/metodik.md` – 5 varför och dess begränsningar, fiskben, orsaksträd, felträd, datastöd, åtgärdshierarki. Läs vid steg 3–6.
- `references/svensk-kontext.md` – lex Maria, lex Sarah, händelseanalys i vården, arbetsmiljö, informationssäkerhet, rättvis kultur.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan göra i en utredning.
- `templates/rotorsaksrapport.md` – mall för rapport.
- `examples/exempel.md` – exempel: felaktiga utbetalningar av försörjningsstöd.
- `references/kallor.md` och `references/skillverket-principer.md` – källor och gemensamma principer.

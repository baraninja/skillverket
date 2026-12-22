# Metodik för riskanalys

Fördjupning till SKILL.md. Processen följer den logik som beskrivs i den internationella standarden ISO 31000 och i HM Treasurys *Orange Book* – sammanhang, identifiering, analys, värdering, behandling, uppföljning och kommunikation – men beskrivs här med egna ord. Standardtexten återges inte.

## Innehåll

1. Begrepp
2. Riskidentifiering
3. Skalor för sannolikhet och konsekvens
4. Riskmatriser och deras svagheter
5. Orsaker, konsekvenser och kontroller – flugan (bow-tie)
6. Åtgärder och kvarstående risk
7. Scenarier, antaganden och osäkerhet
8. Uppföljning
9. Workshopupplägg

## 1. Begrepp

| Begrepp | Betydelse i skillen |
|---|---|
| Risk | Möjligheten att något inträffar som påverkar möjligheten att nå ett mål. Beskrivs som orsak → händelse → konsekvens |
| Orsak | Det som kan utlösa händelsen (sårbarhet, hot, brist, omvärldsförändring) |
| Händelse | Det som inträffar (det centrala i flugan) |
| Konsekvens | Följden för mål, människor, verksamhet, ekonomi, förtroende, rättssäkerhet |
| Kontroll | Befintlig åtgärd som påverkar sannolikhet eller konsekvens |
| Bruttorisk / inneboende risk | Risken utan kontroller – svår att bedöma realistiskt; används sparsamt |
| Nettorisk / nuvarande risk | Risken med befintliga kontroller |
| Kvarstående risk | Risken efter planerade åtgärder |
| Riskaptit | Hur mycket risk organisationen är beredd att ta för att nå sina mål |
| Riskägare | Den som ansvarar för att risken hanteras och följs upp |

Risk kan också vara positiv (möjlighet). Ta med möjligheter om uppdraget gäller det.

## 2. Riskidentifiering

### Metoder
- **Målbaserad:** för varje mål – vad kan hindra att det nås?
- **Processbaserad:** gå igenom processen steg för steg – var kan det gå fel, vad händer då?
- **Erfarenhetsbaserad:** avvikelser, incidenter, klagomål, tillsyns- och revisionsrapporter, tidigare internkontroll.
- **Kategoribaserad checklista:** verksamhet, personal och kompetens, ekonomi, IT och information, juridik och regelefterlevnad, leverantörer, förtroende, oegentligheter och korruption, extern omvärld, miljö och klimat.
- **Pre-mortem:** "Det är ett år senare och projektet har misslyckats – vad hände?" Motverkar övertro.
- **Perspektivbyte:** brukare, medarbetare, leverantör, granskare, någon som vill missbruka systemet.

### Formulering
| Svag formulering | Bättre formulering |
|---|---|
| "Personalbrist" | "Brist på legitimerade sjuksköterskor under sommaren (orsak) leder till att läkemedelsdelegeringar inte hinner följas upp (händelse), vilket kan leda till felmedicinering hos brukare (konsekvens)" |
| "IT-risk" | "Driftstopp i verksamhetssystemet längre än en arbetsdag gör att besluten inte kan registreras, vilket försenar utbetalningar till enskilda" |

En risk ska vara konkret nog för att någon ska kunna äga den och göra något åt den.

## 3. Skalor för sannolikhet och konsekvens

### Principer
- **3–5 steg.** Fler steg ger skenbar precision.
- **Verbala etiketter med beskrivningar.** "Mindre sannolik" betyder olika saker för olika personer; studier av verbala sannolikhetsuttryck visar stor spridning i tolkning. Ge därför en beskrivning och gärna ett frekvensintervall per steg.
- **Intervall, inte punktvärden:** "inträffar sannolikt någon gång per år" eller "mer sällan än vart tionde år", inte "15 %".
- **Konsekvens per område:** definiera vad "allvarlig" betyder för människors liv och hälsa, verksamhetens förmåga, ekonomi, förtroende och rättssäkerhet. Bedöm efter det allvarligaste rimliga utfallet – och redovisa vilket utfall som bedömts.
- **Tidshorisont:** ange vilken period sannolikheten avser (t.ex. under projektets löptid eller per år).

### Ordinal, inte aritmetisk
Skalstegen 1–4 betyder ordning, inte avstånd. Steg 4 är inte "dubbelt så sannolikt" som steg 2. Därför:
- **multiplicera inte** sannolikhet × konsekvens till ett "riskvärde" och rangordna inte risker på det;
- **räkna inte medelvärden** av bedömningar från flera personer – redovisa spannet och diskutera;
- **summera inte** risker till ett totalt riskvärde.

Använd i stället en förutbestämd uppslagstabell (matris) där varje kombination tilldelas en nivå, och regler som att allvarliga konsekvenser alltid lyfts.

### Om kvantitativ analys
När data finns och beslutet motiverar det (t.ex. investeringar, försäkringsfrågor) kan sannolikheter och konsekvenser skattas kvantitativt med intervall och känslighetsanalys. Det kräver statistisk kompetens och redovisade antaganden. Blanda inte kvantitativa skattningar med ordinala skalsteg.

## 4. Riskmatriser och deras svagheter

Riskmatriser är vanliga och användbara för att skapa samtal och översikt. Cox (2008) visade att de samtidigt har inbyggda svagheter:

| Svaghet | Innebörd | Motåtgärd |
|---|---|---|
| Dålig upplösning | Risker som är mycket olika hamnar i samma ruta | Motivera bedömningen i text; jämför risker inom samma ruta |
| Felaktig rangordning | Matrisen kan placera en mindre risk högre än en större, särskilt nära rutgränser | Använd matrisen som stöd, inte som ensam prioriteringsgrund |
| Komprimering av intervall | Stora skillnader i sannolikhet eller konsekvens döljs i ett skalsteg | Skriv ut frekvens- och konsekvensintervall |
| Subjektiv tolkning | Olika bedömare tolkar steg olika | Definierade skalor, kalibrering i workshop, redovisa oenighet |
| Osäkerhet syns inte | En prick i en ruta ser säker ut | Redovisa osäkerhet (t.ex. spann över två rutor) och underlag |
| Låg sannolikhet–hög konsekvens | Allvarliga men osannolika händelser hamnar i "medel" och nedprioriteras | Särskild regel för allvarliga konsekvenser; scenarioanalys |
| Beroenden | Risker som samverkar eller har gemensam orsak behandlas var för sig | Identifiera gemensamma orsaker (bow-tie); bedöm kedjor |

Förklara alltid kort för läsaren att matrisen är en förenkling.

## 5. Orsaker, konsekvenser och kontroller – flugan (bow-tie)

Flugan visualiserar en risk med händelsen i mitten:

```text
 ORSAKER          FÖREBYGGANDE         HÄNDELSE         BEGRÄNSANDE          KONSEKVENSER
                  KONTROLLER                            KONTROLLER
 Orsak 1 ──────── [kontroll] ───┐                  ┌─── [kontroll] ──────── Konsekvens 1
 Orsak 2 ──────── [kontroll] ───┼───► HÄNDELSE ────┼─── [kontroll] ──────── Konsekvens 2
 Orsak 3 ──────── [saknas!]  ───┘                  └─── [kontroll] ──────── Konsekvens 3
```

Används för de allvarligaste riskerna. Den visar:
- om varje orsak har minst en förebyggande kontroll;
- om det finns begränsande kontroller om händelsen ändå inträffar;
- vilka kontroller som är gemensamma och därför kritiska;
- **eskaleringsfaktorer** – det som kan försvaga en kontroll (t.ex. hög personalomsättning, semester).

Bedöm kontrollernas **effektivitet i praktiken** (finns, används, fungerar, följs upp), inte bara att de finns på papper.

## 6. Åtgärder och kvarstående risk

| Strategi | Exempel |
|---|---|
| Undvika | Avstå från aktiviteten, välja annan lösning |
| Minska sannolikhet | Utbildning, rutiner, fyra ögon-princip, behörighetsstyrning, tekniska spärrar |
| Begränsa konsekvens | Kontinuitetsplan, reservrutin, backup, kommunikationsplan |
| Dela eller överföra | Avtal, försäkring, samverkan – ansvaret för verksamheten kan ofta inte överföras |
| Acceptera | När risken är inom toleransen eller åtgärden kostar mer än den ger – beslut och motivering dokumenteras |

För varje åtgärd: ansvarig, tidpunkt, resurser, förväntad verkan (sannolikhet, konsekvens eller båda), och hur verkan följs upp. Bedöm därefter kvarstående risk och om den ligger inom riskaptiten. Åtgärder kan skapa nya risker – kontrollera det.

## 7. Scenarier, antaganden och osäkerhet

### Scenarier
För händelser med stora konsekvenser eller stor osäkerhet: beskriv ett eller flera konkreta scenarier (vad händer, hur förlopp utvecklas, vilka beroenden slås ut, hur länge). Scenarier gör abstrakta risker begripliga och prövar om kontroller och planer räcker. Fördjupad scenarioanalys görs med `scenarioanalys`.

### Antaganden
Skriv ut de viktigaste antagandena (t.ex. "leverantören levererar enligt avtal", "bemanningen är oförändrad"). Pröva: vad händer om antagandet inte håller? Antaganden som är både osäkra och avgörande blir egna risker eller bevakningspunkter.

### Osäkerhet
Skilj på:
- **Variation** – slumpmässig spridning som är känd (t.ex. sjukfrånvaro över året).
- **Kunskapsosäkerhet** – vi vet inte tillräckligt (ny verksamhet, nytt system). Redovisa som spann och som kunskapslucka.
- **Djup osäkerhet** – vi vet inte ens vilka utfall som är möjliga. Använd scenarier och robusta åtgärder i stället för sannolikhetsbedömningar.

Ange för varje bedömning om den bygger på data, erfarenhet eller antagande, och hur säker den är (t.ex. "hög/medel/låg tilltro").

## 8. Uppföljning

- Bestäm uppföljningsfrekvens efter risknivå och förändringstakt.
- Använd **indikatorer** (tidiga varningssignaler) där det går: antal avvikelser, vakanser, förseningar, ärendebalanser.
- Följ upp att åtgärder genomförts **och** haft verkan.
- Gör om analysen vid större förändringar, efter allvarliga incidenter och minst enligt organisationens årscykel (t.ex. inför ny internkontrollplan).

## 9. Workshopupplägg

1. **Före:** skicka mål, avgränsning, skalor och tidigare analyser. Bjud in olika perspektiv.
2. **Identifiering** (enskilt först, sedan gemensamt) – minskar grupptänkande och dominans.
3. **Gruppering och formulering** orsak → händelse → konsekvens.
4. **Bedömning** – gärna enskild bedömning först och diskussion av spridningen.
5. **Åtgärdsförslag** för de högst prioriterade riskerna.
6. **Efter:** sammanställ, låt deltagarna kommentera, lämna till riskägare och ledning för beslut.

Workshopdesign i detalj: `workshopdesign`.

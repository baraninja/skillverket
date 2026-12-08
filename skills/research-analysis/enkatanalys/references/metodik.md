# Metodik för enkätanalys

## Innehåll
1. Datatvätt
2. Svarsfrekvens och bortfall
3. Viktning
4. Likertdata
5. Konfidensintervall för andelar
6. Gruppjämförelser, små grupper och multipla test
7. Öppna svar

## 1. Datatvätt

Gör tvätten i en kopia och för en logg (regel, antal berörda svar, motivering). Vanliga steg:

| Problem | Hantering |
|---|---|
| Dubbletter (samma svarande flera gånger) | Behåll första kompletta svaret om inget annat är bestämt. Vid anonyma länkar går dubbletter ofta inte att upptäcka – säg det. |
| "Vet ej", "Ej aktuellt", "Vill inte svara" | Koda som särskilda saknade värden, inte som mittsteg på skalan. Redovisa andelen separat när den är stor. |
| Partiellt ifyllda | Bestäm i förväg en gräns (t.ex. minst hälften av huvudfrågorna besvarade). Redovisa hur många som exkluderats. |
| Raka svarsmönster, orimligt snabba svar | Flagga, granska och besluta. Ta inte bort automatiskt – vissa svarande har faktiskt samma uppfattning om allt. |
| Omvända frågor | Koda om innan index bildas och dokumentera. |
| Öppna "Annat, nämligen" | Koda tillbaka till befintliga alternativ när svaret tydligt hör dit; dokumentera. |

Imputering av saknade värden är sällan motiverad i förvaltningsenkäter. Om det övervägs: använd etablerad metod (t.ex. multipel imputering, se van Buuren) och låt statistiker granska.

## 2. Svarsfrekvens och bortfall

- **Svarsfrekvens** = antal svar / (antal i urvalet − övertäckning). Övertäckning = personer som inte tillhör populationen (avlidna, flyttade, fel adress). AAPOR:s standarddefinitioner beskriver flera varianter (t.ex. om partiella svar räknas). Ange vilken du använder.
- **Självselekterade enkäter** (öppen länk på webben) har ingen svarsfrekvens – det finns ingen definierad nämnare. Ange antal svar och beskriv vilka som svarat.
- **Bortfallsanalys:** jämför svarande och icke svarande (eller svarande och population) på variabler som finns för alla: ålder, kön, område, enhet, tid som brukare. Visa tabell med andel i populationen och andel bland svarande.
- **Tolkning:** forskning om bortfall visar att sambandet mellan svarsfrekvens och bias är svagt i genomsnitt men kan vara starkt för enskilda frågor – särskilt när ämnet påverkar viljan att svara (t.ex. missnöjda eller mycket nöjda svarar oftare). Resonera därför per fråga: finns skäl att tro att svarsbenägenheten hänger ihop med svaret?
- **Känslighetsresonemang:** för en central andel kan man visa vad resultatet skulle bli om icke svarande svarat annorlunda (t.ex. hälften så ofta positivt). Det är ett resonemang om möjligt utfallsrum, inte en skattning.

## 3. Viktning

Tre steg i standardlitteraturen (se Haziza & Beaumont 2017):
1. **Designvikter** = 1 / urvalssannolikhet. Krävs när strata har olika urvalsandelar, annars blir totalskattningen fel.
2. **Bortfallsjustering** inom celler eller med modell för svarsbenägenhet.
3. **Kalibrering** (t.ex. poststratifiering eller raking) mot kända populationstotaler från register.

Reservationer att alltid redovisa:
- Viktning hjälper bara om hjälpvariablerna förklarar både svarsbenägenhet och studievariabeln.
- Vikterna ökar variansen. Effektivt urval kan uppskattas med Kish: n_eff = (Σw)² / Σw². Stora vikter (få svarande representerar många) gör resultatet instabilt – överväg trimning och redovisa den.
- Små celler i viktningen ger extrema vikter. Slå ihop celler hellre än att vikta på allt.
- Viktning kan inte göra en självselekterad enkät representativ.
- Redovisa viktade och oviktade resultat när de skiljer sig märkbart, och beskriv viktningsvariablerna.

Utan statistiker eller kodverktyg: föreslå viktning som en möjlighet och beskriv den, men gör inte en viktning för hand på mer än en variabel.

## 4. Likertdata

- Svar på en Likertfråga är ordinala: ordningen är känd, men avståndet mellan stegen är det inte.
- Debatten: en sida (t.ex. Jamieson 2004) betonar ordinala metoder (fördelning, median, icke-parametriska test). Norman (2010) visar att parametriska metoder ofta är robusta även för Likertdata, särskilt för index av flera frågor.
- Praktisk rekommendation (AI-verkstadens): visa alltid fördelningen; sammanfatta med andel positiva (t.ex. 4–5 på en femgradig skala) – den är lätt att förstå; använd medelvärde som komplement och för index; säg vilken sammanfattning som använts och varför. Jämför inte medelvärden mellan frågor med olika antal skalsteg.
- "Nöjd kund-index" och liknande omräkningar till 0–100 ska redovisas med formel.

## 5. Konfidensintervall för andelar

- Förutsätter sannolikhetsurval. Intervallet fångar slumpmässig urvalsosäkerhet, inte bortfallsbias, mätfel eller täckningsfel.
- **Wald-intervallet** p ± 1,96·√(p(1−p)/n) är enkelt men fungerar dåligt vid små n och andelar nära 0 eller 100 % (Brown, Cai & DasGupta 2001).
- **Wilson-intervallet** rekommenderas i stället:
  - centrum = (p + z²/2n) / (1 + z²/n)
  - halvbredd = z·√(p(1−p)/n + z²/4n²) / (1 + z²/n), med z = 1,96 för 95 %.
- **Ändlighetskorrektion:** vid stora urval ur små populationer (t.ex. 300 av 500 brukare) kan intervallet multipliceras med √((N−n)/(N−1)). Vid totalundersökning med bortfall är korrektionen omdiskuterad; redovisa om den använts.
- **Tumregel för läsaren:** med n = 100 är felmarginalen för en andel kring 50 % ungefär ±10 procentenheter, med n = 400 ungefär ±5. Använd detta för att avråda från att tolka små skillnader.
- **Avrundning:** heltal i procent räcker nästan alltid. En decimal bara när n är stort (flera tusen).

## 6. Gruppjämförelser, små grupper och multipla test

- Redovisa korstabeller med radprocent och n per rad. Ange vilken riktning procenten räknas.
- Skillnad mellan två andelar: redovisa skillnaden med konfidensintervall i stället för bara ett p-värde. Ett icke-signifikant resultat betyder inte "ingen skillnad" (se ASA:s uttalande om p-värden).
- **Små grupper:** under cirka 30 svarande per grupp är jämförelser mycket osäkra; skriv det. Under röjandegränsen redovisas inget (markera "–" eller "för få svar").
- **Multipla jämförelser:** 20 test på 5 %-nivån ger i genomsnitt ett falskt positivt fynd. Välj jämförelser i förväg utifrån frågeställningarna; vid många jämförelser, justera (t.ex. Benjamini–Hochberg) eller redovisa resultaten som hypotesgenererande.
- **Rangordning av enheter** (skolor, hemtjänstgrupper) med små n ger slumpmässiga topplistor. Använd hellre intervall och visa vilka enheter som tydligt avviker.
- **Simpsons paradox:** ett samband i totalen kan vända inom grupper. Kontrollera viktiga jämförelser inom strata (t.ex. ålder).

## 7. Öppna svar

- Redovisa hur många som skrivit något (nämnaren för fritext är ofta mycket mindre än för slutna frågor).
- Enkel kategorisering med räkning räcker ofta; för djupare tolkning, använd `tematisk-analys`.
- Citat: ordagrant, utan detaljer som kan identifiera svarande eller tredje person, och märkta med svars-id i arbetsmaterialet (inte i publicerad rapport om id kan kopplas till person).
- Fritextsvar kan innehålla känsliga personuppgifter (hälsa, uppgifter om andra). Behandla dem som sådana.

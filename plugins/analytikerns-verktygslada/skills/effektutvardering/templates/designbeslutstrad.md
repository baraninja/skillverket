# Beslutsträd för val av utvärderingsdesign

Börja uppifrån. Svara på frågorna utifrån hur insatsen **faktiskt** fördelas eller fördelades. Flera grenar kan vara möjliga – välj den starkaste som är genomförbar och kombinera gärna med processutvärdering.

```text
1. Är frågan om insatsen ORSAKADE en förändring?
   ├─ Nej → Processutvärdering och/eller resultatuppföljning. Påstå inga effekter.
   └─ Ja → 2

2. Kan vi (fortfarande) påverka vem som får insatsen och när?
   ├─ Ja → 3
   └─ Nej (insatsen är redan fördelad) → 4

3. Finns överefterfrågan, eller kan införandet ske stegvis?
   ├─ Ja, och lottning är rättsligt och etiskt godtagbar → RANDOMISERAT FÖRSÖK
   │      (individ- eller klusterslumpning, eller stegvis införande i slumpad ordning)
   ├─ Ja, men lottning går inte → Inför stegvis i en ordning som inte beror på
   │      förväntat utfall → DiD MED STEGVIST INFÖRANDE (planerad) → 4b
   └─ Nej → 4

4. Fördelades insatsen efter en tydlig gräns i en mätbar variabel
   (poäng, ålder, inkomst, datum, adress)?
   ├─ Ja, och gränsen följdes (i stort sett) → REGRESSIONSDISKONTINUITET
   │      Kontrollera manipulation vid gränsen. Effekten gäller nära gränsen.
   └─ Nej → 4b

4b. Finns data FÖRE och EFTER för både dem som fick insatsen och en
    jämförelsegrupp som inte fick den?
   ├─ Ja → Började alla behandlade samtidigt?
   │      ├─ Ja → DIFFERENCE-IN-DIFFERENCES. Pröva parallella förtrender.
   │      └─ Nej → DiD MED METOD FÖR STEGVIST INFÖRANDE
   │              (skattning per införandekohort, inte vanlig tvåvägs fixa effekter)
   └─ Nej → 5

5. Gäller insatsen en eller några få enheter (kommun, region, enhet) och finns
   långa tidsserier för många jämförbara enheter?
   ├─ Ja → SYNTETISK KONTROLL. Kräver god anpassning före och placebotest.
   └─ Nej → 6

6. Finns en lång tidsserie (minst ca 8–12 mätpunkter före och efter) och en
   skarp införandetidpunkt?
   ├─ Ja → AVBRUTEN TIDSSERIE, helst med jämförelseserie som inte påverkades.
   └─ Nej → 7

7. Finns rika bakgrundsdata mätta FÖRE insatsen för deltagare och icke-deltagare,
   och är det rimligt att de fångar de viktigaste skillnaderna?
   ├─ Ja → MATCHNING/VIKTNING (t.ex. propensity score). Redovisa tydligt att
   │      oobserverade skillnader (t.ex. motivation) inte hanteras.
   └─ Nej → 8

8. Ingen trovärdig jämförelse går att få fram
   → TEORIBASERAD UTVÄRDERING (t.ex. contribution analysis) och resultatuppföljning.
     Redovisa som bedömning av bidrag, inte som skattad effekt.
     Överväg att planera en starkare design för nästa omgång av insatsen.
```

## Efter valet – fyll i

| Fråga | Svar |
|---|---|
| Vald design | |
| Varför inte en starkare design? | |
| Nyckelantaganden | |
| Hur antagandena prövas | |
| Kvarstående alternativa förklaringar | |
| Vilken population effekten gäller för | |
| Hur stark slutsats designen tillåter (se `tolkning.md` avsnitt 3) | |

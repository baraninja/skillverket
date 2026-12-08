---
name: omvarldsanalys
description: Planerar omvärldsbevakning och genomför omvärldsanalys för kommun, region eller myndighet – bevakningsplan med områden, källor och frekvens, PESTEL/STEEP som stöd för bredd, svaga signaler, skillnaden mellan trender, drivkrafter och osäkerheter, påverkan–osäkerhetsmatris och syntes till konsekvenser och handlingsalternativ för den egna organisationen. Innehåller en lista över svenska och europeiska offentliga källor (regeringen.se, riksdagen.se, EUR-Lex, myndigheter, SKR, OECD, Eurostat). Används när någon vill "göra en omvärldsanalys", "starta omvärldsbevakning", "ta fram en bevakningsplan", "vilka trender påverkar oss?", "omvärldsanalys inför verksamhetsplanen" eller "sammanfatta vad som händer inom vårt område".
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Omvärldsbevakning och omvärldsanalys

Hjälper organisationen att se vad som händer utanför den – och vad det betyder för den. Bevakning är att samla in; analys är att tolka och dra slutsatser om konsekvenser.

## När skillen passar

- Uppstart eller förbättring av omvärldsbevakning: vad ska bevakas, var, hur ofta och av vem.
- Omvärldsanalys inför verksamhetsplan, budget, strategi eller översiktsplan.
- Sammanställning av omvärldsförändringar inom ett område (t.ex. kompetensförsörjning, digitalisering, äldreomsorg).
- Analys av vad en ny lag, ett EU-förslag eller en trend kan innebära för organisationen.

**Inte för:** scenarier och framtidsbilder (använd `scenarioanalys`), kvantitativa prognoser (`prognosmetodik`), statistisk trendanalys av en tidsserie (`trendanalys`), forskningsläget i en fråga (`forskningsoversikt`), intressentkartläggning (`intressentanalys`), riskanalys (`riskanalys`) eller strategiarbetet i sig (`strategisk-planering`).

## Grundregler

1. **Utgå från organisationens frågor.** Omvärldsanalys utan syfte blir en lista av trender. Fråga: vilka beslut ska analysen stödja?
2. **Skilj observation från tolkning.** "Riksdagen beslutade X den …" är en observation med källa. "Det kommer att innebära Y för oss" är en tolkning – märk den så.
3. **Inga påhittade händelser eller siffror.** Utan sökverktyg kan du inte veta vad som hänt nyligen. Säg det, leverera bevakningsplan och analysstruktur, och märk allt från din allmänna kunskap med "kontrollera aktualitet".
4. **PESTEL och liknande ramar är checklistor, inte vetenskap.** De hjälper dig att inte missa områden; de förklarar ingenting.

## Arbetsgång

### 1. Syfte och avgränsning

Ta reda på: vilket beslut eller vilken process analysen ska stödja (verksamhetsplan, strategi, investering), tidshorisont (1–3 år för verksamhetsplanering, 5–15 år för strategi), geografisk och tematisk räckvidd, mottagare. Välj nivå:

| Nivå | När | Leverans |
|---|---|---|
| Snabb | En fråga, ett område | En sida: viktigaste förändringar, konsekvenser, källor |
| Standard | Inför verksamhetsplan | Analys per område, matris, konsekvenser och förslag |
| Systematisk | Löpande bevakning | Bevakningsplan, rutin, mall för signalrapportering, årlig syntes |

### 2. Bevakningsplan (för löpande bevakning)

Bestäm per bevakningsområde: varför det bevakas, vilka källor, hur ofta, vem som ansvarar och hur fynd rapporteras. Mall: `templates/bevakningsplan.md`. Källor i `references/svensk-kontext.md`. Håll planen liten nog att den faktiskt följs.

### 3. Samla in

- Bredd: använd PESTEL (politiska, ekonomiska, sociala, teknologiska, miljömässiga, legala) eller STEEP som checklista. Lägg till områden som är specifika för verksamheten (t.ex. kompetensförsörjning, demografi).
- Djup: gå till förstahandskällor – propositioner, utredningar, EU-förslag, statistik.
- Svaga signaler: tidiga, osäkra tecken på förändring (försök i andra länder, nya aktörer, ovanliga händelser). Samla dem separat; de är inte trender än.
- Med webbverktyg: redovisa sökningar och datum. Utan: leverera sökplan och analysera det användaren har.

### 4. Sortera: trend, drivkraft, osäkerhet, händelse

| Begrepp | Betydelse | Exempel |
|---|---|---|
| Megatrend | Långsiktig, global förändring som kan observeras nu | Demografiska förändringar, digitalisering, klimatförändringar |
| Trend | Förändring med riktning som kan beläggas med data | Fler äldre över 80 i kommunen |
| Drivkraft | Kraft som orsakar förändring | Teknikutveckling, lagstiftning, värderingsförskjutning |
| Osäkerhet | Faktor med stor påverkan men oklar utveckling | Statsbidragens utveckling, AI-regleringens tillämpning |
| Svag signal | Tidigt tecken som kan bli trend – eller inte | Ett par kommuner provar en ny driftform |
| Händelse | Avgränsad förändring | En ny lag träder i kraft ett visst datum |

Belägg trender med data där det går (riktning, takt, källa). Se `references/metodik.md` avsnitt 2.

### 5. Analysera påverkan och osäkerhet

Placera faktorerna i en **påverkan–osäkerhetsmatris**:
- Hög påverkan, låg osäkerhet → planera för (in i verksamhetsplanen).
- Hög påverkan, hög osäkerhet → bevaka noga; kandidater till scenarier (`scenarioanalys`).
- Låg påverkan → bevaka översiktligt.

Bedömningarna är kvalitativa. Ange dem i ord eller grovt (hög/medel/låg), inte med falsk precision. Gör dem gärna tillsammans med verksamheten i workshop (se `workshopdesign`).

### 6. Syntes: vad betyder det för oss?

För varje viktig faktor: konsekvens för organisationen (verksamhet, ekonomi, kompetens, målgrupper), möjligheter och hot, tidshorisont, och vad organisationen kan göra (anpassa, påverka, bevaka). Avsluta med 3–7 slutsatser och förslag till åtgärder eller beslut. Se `references/metodik.md` avsnitt 4.

## Leverans

**Omvärldsanalys:** sammanfattning (en sida) – syfte och avgränsning – metod och källor (med datum) – analys per område – matris – konsekvenser och förslag – bevakningsbehov framåt. Mall: `templates/omvarldsanalys.md`.
**Bevakningsplan:** områden, frågor, källor, frekvens, ansvar, rapportering.
**Snabbanalys:** högst en sida.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: syftet styr urvalet; varje observation har källa och datum eller är märkt; tolkningar och observationer är åtskilda; analysen leder till konsekvenser för organisationen, inte bara en lista med trender.

## Mänsklig granskning

- Verksamhetsföreträdare ska bedöma påverkan och konsekvenser – de känner verksamheten.
- Kontrollera aktualiteten i alla uppgifter om lagstiftning och politiska förslag före användning; läget ändras snabbt.
- Slutsatserna är underlag för planering, inte beslut. Ledning eller politik prioriterar.

## Referensfiler

- `references/metodik.md` – PESTEL/STEEP, svaga signaler, trendbedömning, matris, syntes, vanliga fel. Läs vid steg 3–6.
- `references/svensk-kontext.md` – källförteckning: svenska och europeiska offentliga källor och vad de är bra för.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/bevakningsplan.md`, `templates/omvarldsanalys.md` – mallar.
- `examples/exempel.md` – exempel: omvärldsanalys för äldreomsorgen i en kommun.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.

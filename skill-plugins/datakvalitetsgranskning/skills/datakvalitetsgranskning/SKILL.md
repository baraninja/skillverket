---
name: datakvalitetsgranskning
description: Granskar kvaliteten i data och statistik innan de används i en analys – fullständighet, korrekthet, giltighet, aktualitet, konsistens, dubbletter, saknade värden, extremvärden, definitioner och metadata, jämförbarhet över tid och mellan kommuner, klassificeringsbyten, bortfall, täckning och röjanderisk i små tal. Används när någon undrar "kan vi lita på de här siffrorna", "är data tillräckligt bra", ska använda ett kalkylblad, en CSV-fil, Kolada- eller SCB-data i ett underlag, eller behöver en kvalitetslogg. Utgår från SCB:s kvalitetsbegrepp och ESS uppförandekod och avslutar alltid med en bedömning av om data duger för den aktuella analysfrågan.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Datakvalitetsgranskning

Hjälper dig att ta reda på om data är tillräckligt bra för det du ska använda dem till – och att dokumentera bristerna så att de syns i analysen.

## När skillen passar

- Innan en analys, ett nyckeltalsunderlag eller en jämförelse byggs på ett kalkylblad, en CSV-fil eller ett registeruttag.
- När siffror från Kolada, SCB eller ett verksamhetssystem ska användas och man undrar om de går att jämföra över tid eller mellan kommuner.
- När något "ser konstigt ut" i data och man vill hitta orsaken.
- När en kvalitetslogg eller kvalitetsdeklaration för ett eget dataset ska tas fram.

**Inte för:** själva den statistiska analysen (`statistisk-analys`), att hitta rätt datakälla (`svenska-datakallor`), en formell röjandekontroll inför publicering (`rojanderiskbedomning`), dokumentation av metadata i katalog (`metadatadokumentation`), databearbetning och tvätt som huvuduppgift (`databearbetning`) eller jämförelser mellan kommuner som huvuduppgift (`nyckeltalsanalys`, `kommunanalys`).

## Grundregler

1. **Lämplighet är målet.** Datakvalitet bedöms alltid mot en fråga. Samma data kan duga för en trendbeskrivning men inte för en rangordning av kommuner. Avsluta varje granskning med en uttrycklig lämplighetsbedömning (steg 7).
2. **Rapportera bara det du faktiskt har kontrollerat.** Skilj mellan (a) kontroller du gjort på data du har sett, (b) kontroller som kräver data eller metadata du inte har, och (c) bedömningar utifrån allmän kunskap. Påstå aldrig att en profilering, en räkning eller ett skript har körts om det inte har gjorts i sessionen.
3. **Saknat är inte noll.** Tomma celler, "..", "-" och liknande kan betyda sekretess, uppgift saknas, ej tillämpligt eller faktiskt noll. Ta reda på vilket i metadata innan något räknas.
4. **Rätta inte i tysthet.** Föreslå åtgärder och dokumentera dem i kvalitetsloggen. Ta aldrig bort extremvärden, dubbletter eller rader utan att redovisa det.
5. **Små tal kan röja personer.** Flagga celler med få individer, kombinationer och fritextanmärkningar som kan identifiera någon. Säg också *vad* som skulle röjas: insatser som boendestöd, LSS eller ekonomiskt bistånd kan avslöja uppgifter om hälsa, funktionsnedsättning eller social situation, och det avgör hur allvarlig risken är. Den formella bedömningen görs av den som ansvarar för publiceringen (`rojanderiskbedomning`).
6. **Datafel, slump eller verklig förändring.** När en siffra ändras oväntat: pröva alla tre förklaringarna och fastslå ingen utan underlag. Börja med antalet bakom andelen. Den här skillen utreder datafel och jämförbarhet; hänvisa till `statistisk-analys` för att bedöma om förändringen är större än slumpvariationen (t.ex. med konfidensintervall).

## Arbetsgång

Skala efter uppgiften:
- **Snabb:** kontrollera de dimensioner som är mest kritiska för frågan och ge en kort lämplighetsbedömning.
- **Standard:** alla steg nedan med kvalitetslogg.
- **Fördjupad:** som standard + profilering med skript, jämförelse mot källa eller oberoende data, dokumentation för återanvändning.

### 1. Klargör analysfrågan och användningen

Fråga (eller anta och säg): Vad ska data användas till? Beskriva, jämföra mellan enheter, följa över tid, fördela resurser, publicera? Vilken precision behövs? Vem fattar beslut på underlaget? Det avgör vilka kvalitetsbrister som är allvarliga.

### 2. Förstå data och metadata

- Källa, producent och uttagsdatum. Är det officiell statistik, ett nyckeltal i Kolada, ett verksamhetssystem eller egen insamling?
- **Population och enhet:** vem eller vad räknas (folkbokförda, brukare med beslut, utförda timmar)? Vilken tidpunkt eller period?
- **Definitioner:** hur är varje variabel definierad? Har definitionen ändrats? Kräv metadata eller kvalitetsdeklaration om de finns.
- Saknas metadata: säg det och lista de frågor som måste besvaras av dataägaren.

### 3. Granska data mot kvalitetsdimensionerna

Gå igenom dimensionerna i tabellen och notera fynd. Detaljer och kontrollfrågor i `references/metodik.md`.

| Dimension | Kärnfråga | Exempel på kontroll |
|---|---|---|
| Fullständighet | Finns alla enheter, perioder och variabler? | Antal kommuner/år jämfört med förväntat, andel saknade per kolumn |
| Saknade värden | Varför saknas de, och påverkar det resultatet? | Mönster i bortfall; MCAR, MAR eller MNAR (se nedan) |
| Unikhet | Finns dubbletter? | Upprepade rader, upprepade nycklar (t.ex. kommunkod + år) |
| Giltighet | Följer värdena format och tillåtna värden? | Kommunkoder med fyra siffror, datum, kategorier, intervall 0–100 för andelar |
| Korrekthet | Stämmer värdena med verkligheten? | Rimlighet, jämförelse med källa eller oberoende data, extremvärden |
| Konsistens | Hänger värdena ihop inom och mellan dataset? | Delar summerar till total, samma kommun med samma kod, logiska samband |
| Aktualitet och punktlighet | Är data tillräckligt färska för frågan? | Referensperiod, publiceringsdatum, preliminära eller slutliga uppgifter |
| Jämförbarhet | Går det att jämföra över tid och mellan enheter? | Definitionsändringar, klassificeringsbyten, olika registreringspraxis |
| Täckning och bortfall | Motsvarar data målpopulationen? | Över- och undertäckning, svarsfrekvens, vilka som saknas |
| Röjanderisk | Kan uppgifter om enskilda röjas? | Små celler, dominerande enheter, kombinationer i mikrodata |

**Bortfallsmekanism – varför det spelar roll:**
- **MCAR** (helt slumpmässigt bortfall): analys av fullständiga fall är väntevärdesriktig men har sämre precision.
- **MAR** (bortfallet beror på observerade variabler): analys av fullständiga fall kan bli snedvriden; viktning eller imputation med de observerade variablerna kan hjälpa.
- **MNAR** (bortfallet beror på själva det saknade värdet, t.ex. missnöjda svarar inte): ingen metod löser det helt; redovisa känslighetsanalyser och osäkerheten.
Det går sällan att bevisa vilken mekanism som gäller. Resonera utifrån hur data samlats in och jämför bortfall mellan grupper.

### 4. Kontrollera jämförbarheten särskilt noga

Det vanligaste felet i kommunala jämförelser är att jämföra sådant som inte är jämförbart. Kontrollera:
- **Klassificeringsbyten:** t.ex. SNI 2007 → SNI 2025 (branscher), SSYK 96 → SSYK 2012 (yrken), ändrade kommunkoder eller kommunindelning, omorganiserade verksamhetsindelningar.
- **Ändrade nyckeltalsdefinitioner** i Kolada eller hos andra producenter – läs definition och eventuella anmärkningar för varje år.
- **Olika registreringspraxis** mellan kommuner eller verksamhetssystem (t.ex. vad som räknas som en hemtjänsttimme).
- **Organisatoriska förändringar:** verksamhet som flyttats mellan nämnder, bolagiseringar, kommunalförbund.
Se `references/svensk-kontext.md`.

### 5. Profilera data (när du har filen)

- **Med kodexekvering (nivå 3):** kör `scripts/profilera.py` på användarens lokala fil och använd rapporten som underlag. Se avsnittet "Skriptet" nedan.
- **Utan kodexekvering (nivå 2):** granska det användaren har klistrat in eller beskrivit. Gör manuella stickprov och säg att det inte är en fullständig profilering. Ge användaren instruktioner för att göra kontrollerna själv i Excel (filter, ANTAL.OM och ANTAL.TOMMA, villkorsstyrd formatering för dubbletter) eller med skriptet.

### 6. Dokumentera i kvalitetsloggen

För varje fynd: dimension, beskrivning, omfattning (antal rader eller enheter), trolig orsak, påverkan på analysfrågan (hög/medel/låg), föreslagen åtgärd, ansvarig och status. Mall: `templates/kvalitetslogg.md`.

### 7. Gör lämplighetsbedömningen

Bedöm uttryckligen om data duger för analysfrågan:

| Bedömning | Innebörd |
|---|---|
| **Lämpliga** | Inga brister som påverkar slutsatserna nämnvärt. Redovisa kända begränsningar. |
| **Lämpliga med förbehåll** | Kan användas om angivna åtgärder vidtas eller begränsningar redovisas tydligt i analysen. |
| **Inte lämpliga för denna fråga** | Bristerna gör att slutsatserna kan bli missvisande. Föreslå alternativ data eller en annan fråga som data kan besvara. |

Motivera bedömningen med de fynd som väger tyngst. Säg vad som skulle ändra bedömningen.

## Skriptet `scripts/profilera.py`

Ett litet, beroendesnålt skript (endast pandas, och openpyxl för Excel) som läser en lokal CSV- eller Excelfil och skriver en profileringsrapport i markdown: rader, kolumner, tolkade typer, saknade värden per kolumn (inklusive dolda markeringar som ".." och "-"), dubbletter (hela rader och valfri nyckel), numerisk sammanfattning, extremvärden, små tal, tappade inledande nollor i koder, kategorivarianter och framtida datum.

```bash
python scripts/profilera.py data.csv --key kommunkod ar
python scripts/profilera.py data.csv --sep ";" --decimal "," --output rapport.md
python scripts/profilera.py data.xlsx --sheet Blad1 --small 5
```

- Skriptet gör inga nätverksanrop och skriver bara till `--output` om det anges.
- Rapportera resultat från skriptet **endast om det faktiskt har körts** i sessionen. Citera då siffrorna ur rapporten. Har det inte körts: säg det, och ge användaren kommandot.
- Rapporten innehåller exempelvärden ur filen (kategorier, koder, dubblettnycklar). Innehåller filen personuppgifter: säg att rapporten ska granskas och vid behov rensas innan den delas eller klistras in.
- Skriptets fynd är signaler att följa upp, inte slutsatser. Det bedömer inte korrekthet mot verkligheten, definitioner eller lämplighet.
- Kontrollera decimaltecken och avgränsare: svenska filer har ofta semikolon och decimalkomma, och fel antagande ger felaktiga tal.

## Leverans

1. **Sammanfattning:** lämplighetsbedömning och de två–fem viktigaste fynden.
2. **Data och metadata:** källa, uttag, population, definitioner, vad som saknas i metadata.
3. **Fynd per dimension:** vad som kontrollerats, hur, och resultat – med tydlig markering av vad som inte kunnat kontrolleras.
4. **Kvalitetslogg** (tabell).
5. **Rekommendationer:** åtgärder före analys, hur begränsningar ska redovisas, frågor till dataägaren.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Lämplighetsbedömningen är uttrycklig och kopplad till analysfrågan.
- Inga siffror från profilering som inte faktiskt har beräknats.
- Saknade värden har inte behandlats som noll.
- Jämförbarhet över tid och mellan enheter är prövad.
- Små tal är flaggade.

## Mänsklig granskning

Ange alltid att: (1) dataägaren eller systemförvaltaren ska bekräfta definitioner, orsaker till brister och föreslagna rättningar, (2) en analytiker eller statistiker ska granska lämplighetsbedömningen innan data används för beslut eller resursfördelning, (3) den som ansvarar för publicering ska göra röjandekontroll, (4) rättningar i data ska göras i källan eller dokumenteras spårbart, inte bara i analysfilen.

## Referensfiler

- `references/metodik.md` – kvalitetsramverk, kontrollfrågor per dimension, bortfall, extremvärden, konsistensregler. Läs vid steg 3–5.
- `references/svensk-kontext.md` – SCB:s kvalitetsbegrepp, officiell statistik, Kolada, klassificeringar, kommunkoder, röjandeskydd. Läs vid steg 2 och 4.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stöd och skriptet kan och inte kan.
- `templates/kvalitetslogg.md` – mall för kvalitetslogg och lämplighetsbedömning.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/skillverket-principer.md` – gemensamma principer. Gäller alltid.
- `examples/exempel.md` – exempel: hemtjänstdata inför en kostnadsjämförelse.

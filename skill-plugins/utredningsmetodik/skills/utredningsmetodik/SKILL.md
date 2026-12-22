---
name: utredningsmetodik
description: Planerar och leder en utredning i offentlig sektor från uppdrag till rapport – tolkar direktiv eller uppdrag, bygger problemträd, formulerar utredningsfrågor, avgränsar, väljer metoder (dokumentstudier, intervjuer, data, fallstudier, internationell jämförelse), gör tidsplan och förankringsplan med referensgrupp, analyserar och drar slutsatser med triangulering, formulerar rekommendationer och disponerar rapporten enligt SOU/Ds-praxis eller som utredning till nämnd. Används när någon ska "göra en utredning", "tolka ett utredningsuppdrag", "ta fram en projektplan för utredningen", "skriva utredningsfrågor", "strukturera betänkandet" eller "lägga upp en översyn" i kommun, region eller statlig myndighet. Hänvisar till kommittéförordningen och förordningen om konsekvensutredningar där de gäller.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.2
  language: sv
---

# Utredningsmetodik

Stöd för att lägga upp och genomföra en utredning så att slutsatserna går att lita på och förslagen går att fatta beslut om.

## När skillen passar

- Ett nytt utredningsuppdrag ska tolkas och planeras (statlig kommitté, myndighetsuppdrag, kommunal utredning till nämnd, intern översyn).
- Utredningsfrågor, avgränsningar och metodval ska formuleras.
- En pågående utredning behöver struktur för analys, slutsatser och rekommendationer.
- En rapport eller ett betänkande ska disponeras.

**Inte för:** själva forskningsöversikten (använd `forskningsoversikt`), konsekvensutredningen i detalj (`konsekvensanalys`), det slutliga beslutsunderlaget till politiken (`beslutsunderlag` eller `tjansteskrivelse`), intervjuteknik i detalj (`intervjumetodik`), enkäter (`enkatkonstruktion`), analys av intervjuer (`tematisk-analys`), internationella jämförelser i detalj (`internationell-jamforelse`) eller rättsutredningar (`rattsutredning`).

## Grundregler

1. **Uppdraget styr.** Utredaren besvarar det uppdrag som har getts – inte ett annat. Otydligheter klaras ut med uppdragsgivaren och dokumenteras, de "tolkas inte bort".
2. **Frågor före metoder.** Välj metod efter vad utredningsfrågan kräver, inte efter vad som är bekvämt.
3. **Slutsatser ska gå att spåra.** Varje slutsats ska kunna kopplas till underlag och analys. Skilj iakttagelser, bedömningar och förslag.
4. **Utredaren föreslår, politiken beslutar.** Formulera förslag som förslag, med alternativ och konsekvenser – inte som fattade beslut.
5. **Säg vad som gäller rättsligt.** Skilj krav i författning (t.ex. kommittéförordningen (1998:1474), förordningen (2024:183) om konsekvensutredningar, kommunallagen) från praxis och egna rekommendationer. Rätta felaktiga antaganden om regelverket direkt och precist:
   - Förordningen (2024:183) om konsekvensutredningar ersatte förordningen (2007:1244) den 6 maj 2024. Sedan dess hänvisar 14 § kommittéförordningen till 2024:183 för kommitténs konsekvensutredning, och 15 § kräver finansieringsförslag när förslag ökar kostnaderna eller minskar intäkterna för det allmänna.
   - Övergångsregel: för kommittéer och särskilda utredare som tillsattes före den 6 maj 2024 gäller fortfarande 6–7 §§ i 2007:1244. Fråga därför efter, eller utgå från, datumet då utredningen tillsattes.
6. **Författningsförslag är alltid utkast.** Du kan skriva utkast till författningsförslag och författningskommentar, men säg tydligt att de måste granskas av jurist (utredningens sekreterare eller rättssakkunniga, och i staten Regeringskansliets granskning) innan de lämnas över, och att utredaren eller kommittén ansvarar för innehållet. Beskriv aldrig ett utkast som färdigt att lämna över.
7. **Arbeta med det underlag som finns i samtalet.** Saknas det som behövs (direktivet, förslagen som ska författas, insamlat material): leverera det som går – struktur, mall, utkast med markerade luckor – och säg vad du behöver. Leta inte efter filer som användaren inte har pekat ut.

## Arbetsgång

Skala efter uppdraget: en intern översyn på fyra veckor behöver en sida plan, en statlig utredning på två år behöver en fullständig arbetsplan.

### 1. Tolka uppdraget

Läs direktivet eller uppdragsbeslutet mening för mening och sortera: **ska-uppdrag** (måste besvaras), **får/kan** (frihet), **bakgrund och motiv** (vad uppdragsgivaren vill uppnå), **ramar** (tid, ekonomi, finansieringskrav, avgränsningar), **redovisningskrav** (form, datum, delredovisningar). Notera oklarheter och motsägelser och föreslå hur de ska klaras ut. Mall: `templates/uppdragstolkning.md`.

### 2. Förstå problemet

Bygg ett **problemträd**: kärnproblem i mitten, orsaker under, konsekvenser över. Det hjälper att skilja symtom från orsaker och visar var utredningsfrågorna finns. Formulera problemet utan att lösningen redan är inbyggd ("det saknas tillräckligt många platser" är ett lösningsförslag förklätt till problem). Se `references/metodik.md` avsnitt 1.

### 3. Formulera utredningsfrågor

Bryt ner uppdraget i en huvudfråga och 3–8 delfrågor. Märk varje fråga: beskrivande (hur ser det ut?), förklarande (varför?), värderande (är det bra nog, mot vilken norm?) eller normativ (vad bör göras?). Kontrollera att varje ska-uppdrag täcks av minst en fråga och att varje fråga går att besvara inom ramarna.

### 4. Avgränsa

Ange vad som ingår och inte (verksamheter, aktörer, tidsperiod, geografi, rättsområden) och motivera. Avgränsningar som påverkar slutsatsernas räckvidd ska stå i rapporten.

### 5. Välj metod och underlag

Koppla varje delfråga till metod och källa i en **frågematris** (mall i `templates/utredningsplan.md`):

| Behov | Metod | Se |
|---|---|---|
| Vad säger regler, förarbeten, styrdokument? | Dokumentstudier, rättsutredning | `dokumentanalys`, `rattsutredning` |
| Hur fungerar det i praktiken, hur upplevs det? | Intervjuer, fokusgrupper, observation | `intervjumetodik`, `tematisk-analys` |
| Hur stort, hur vanligt, hur har det utvecklats? | Registerdata, statistik, nyckeltal, enkät | `svenska-datakallor`, `nyckeltalsanalys`, `enkatkonstruktion` |
| Vad har insatsen gett för effekt? | Effektutvärdering | `effektutvardering` |
| Vad säger forskningen? | Forskningsöversikt | `forskningsoversikt` |
| Hur gör andra? | Fallstudier, internationell jämförelse | `internationell-jamforelse` |
| Vad blir följderna av förslagen? | Konsekvensutredning | `konsekvensanalys` |

Planera **triangulering**: viktiga slutsatser bör vila på mer än en metod eller källa. Samstämmighet stärker tilltron men bevisar inget, och underlag som går isär är information som ska förklaras. Se `references/metodik.md` avsnitt 3.

### 6. Planera tid, resurser och förankring

- Tidsplan baklänges från redovisningsdatum. Lägg in tid för remiss/förankring, språkgranskning, layout och – i staten – tryck och överlämnande. Avsätt minst en fjärdedel av tiden till analys och skrivande.
- **Förankring:** identifiera vem som behöver involveras (referensgrupp, expertgrupp, berörda förvaltningar, fackliga organisationer, brukarorganisationer). En referensgrupp ger synpunkter men tar inte ansvar för slutsatserna. Se `intressentanalys`.
- Planera för offentlighet: utredningens handlingar är som huvudregel allmänna.

### 7. Samla in och analysera

- Dokumentera underlaget löpande (källa, datum, vad det belägger).
- Granska varje källa källkritiskt innan den används: vem som står bakom, vilket intresse avsändaren har, vilken metod, vilket urval och vilka data uppgiften bygger på. Underlag från en part med egenintresse (t.ex. en leverantör som rapporterar effekter av sin egen produkt) används som hypotes, inte som belägg, tills det har bekräftats med oberoende källor eller egen data. Hänvisa till `kallkritik` för fördjupad källgranskning.
- Analysera per delfråga: vad visar underlaget, var är det samstämmigt, var spretar det, vad saknas?
- Pröva alternativa förklaringar och motbilder innan du drar slutsatser.
- Bedöm validitet och tillförlitlighet: mäter vi det vi tror, skulle någon annan komma till samma resultat? Se `references/kvalitetskriterier.md`.

### 8. Slutsatser och rekommendationer

- **Slutsats** = svar på utredningsfrågan, med styrka ("underlaget visar" / "tyder på" / "vi har inte kunnat belägga").
- **Förslag** ska följa av slutsatserna, vara genomförbara, ha en adressat och redovisa alternativ som övervägts, inklusive nollalternativet.
- Konsekvenser av förslag analyseras enligt förordningen (2024:183) när den är tillämplig (statliga kommittéer och myndigheter vid regelgivning), annars enligt god praxis – se `konsekvensanalys`. För kommittéer gäller även kommittéförordningen om finansiering av förslag som ökar kostnaderna eller minskar intäkterna för det allmänna.

### 9. Disponera rapporten

Standarddisposition och skillnader mellan SOU/Ds och kommunal utredning finns i `templates/rapportdisposition.md`. Skriv klarspråk; sammanfattningen ska kunna läsas fristående.

## Leverans

Beroende på var i processen användaren är:
- **Uppdragstolkning** (1–2 sidor): ska/får/ramar/oklarheter.
- **Utredningsplan**: problem, frågor, avgränsningar, frågematris, tidsplan, förankringsplan, risker.
- **Analysstöd**: strukturerad genomgång per delfråga med iakttagelse–bedömning–slutsats.
- **Rapportdisposition** med innehållsbeskrivning per kapitel.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: varje ska-uppdrag är besvarat eller förklarat; slutsatser kan spåras till underlag; förslag har alternativ och konsekvenser; avgränsningar och begränsningar står i rapporten.

## Mänsklig granskning

- Uppdragstolkningen ska stämmas av med uppdragsgivaren (departement, förvaltningschef, nämndens presidium) innan arbetet låses.
- Rättsliga bedömningar och författningsförslag ska granskas av jurist.
- Slutsatser och förslag bör prövas i referensgrupp eller av en kollega som inte deltagit i analysen.
- Utredaren (eller kommittén) ansvarar för innehållet; AI-stödet tar fram utkast och struktur.

## Referensfiler

- `references/metodik.md` – problemträd, frågetyper, metoder, triangulering, analysmodeller. Läs vid steg 2–8.
- `references/svensk-kontext.md` – kommittéväsendet, kommittéförordningen, kommunal utredning, myndighetsuppdrag, offentlighet.
- `references/kvalitetskriterier.md` – validitet, tillförlitlighet och checklista.
- `references/begransningar.md` – vad AI-stödet kan och inte kan i en utredning.
- `templates/uppdragstolkning.md`, `templates/utredningsplan.md`, `templates/rapportdisposition.md` – mallar.
- `examples/exempel.md` – exempel: utredning om samordnad varudistribution i en kommun.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer.

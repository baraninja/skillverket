---
name: kallkritik
description: Bedömer hur trovärdig och användbar en källa är för ett visst syfte – webbsida, rapport, studie, preprint, tankesmedjerapport, lobbyunderlag, nyhetsartikel, Wikipedia, sociala medier, bild, video eller AI-genererat innehåll. Använder de klassiska källkritiska kriterierna äkthet, tid, beroende och tendens tillsammans med moderna arbetssätt som lateral läsning och SIFT, granskar avsändare, finansiering och intressekonflikter, och ger en motiverad bedömning med en mall. Används när någon frågar "kan jag lita på den här källan?", "är det här en seriös rapport?", "vem ligger bakom?", "är bilden äkta?", "kan vi hänvisa till det här?" eller behöver källkritik inför en utredning, rapport eller kommunikation.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Källkritik

Hjälper dig att bedöma om en källa går att använda – till det du tänker använda den till. En källa är aldrig bara "bra" eller "dålig"; den är mer eller mindre användbar för ett syfte.

## När skillen passar

- Bedömning av en eller flera källor inför en utredning, rapport, nämndunderlag eller kommunikation.
- Frågor om vem som står bakom en rapport, webbplats eller kampanj och vilka intressen som finns.
- Preprints, tankesmedjor, intresseorganisationer, konsultrapporter, Wikipedia och sociala medier.
- Misstänkt manipulerade eller AI-genererade bilder, videor, ljud och texter.

**Inte för:** kontroll av enskilda påståenden i en text (använd `faktagranskning`), sammanställning av forskningsläget (`forskningsoversikt`), gradering av vetenskaplig evidens (`evidensgradering`), granskning av referenslistor (`referensgranskning`) eller analys av en organisations egna styrdokument (`dokumentanalys`). Påverkanskampanjer som kan vara säkerhetshot ska rapporteras enligt organisationens rutiner, inte bara analyseras.

## Grundregler

1. **Bedöm mot syftet.** En intresseorganisations rapport kan vara utmärkt belägg för organisationens ståndpunkt men svagt belägg för sakfrågan. Fråga alltid: källa *för vad*?
2. **Lämna källan för att bedöma den.** Det som en källa säger om sig själv räcker inte. Kontrollera avsändaren i andra, oberoende källor (lateral läsning). Utan webbverktyg: säg vad som behöver kontrolleras och var.
3. **Skilj iakttagelse från slutsats.** Redovisa vad du faktiskt har sett (avsändare angiven, finansiär okänd, datum saknas) skilt från din bedömning.
4. **Ingen källa är tendensfri** – inte heller myndigheter. Tendens diskvalificerar inte; den ska vägas in.

## Arbetsgång

### 1. Klargör syfte och nivå

Vad ska källan användas till (bakgrund, belägg för ett faktapåstående, exempel på en ståndpunkt, citat)? Hur mycket hänger på den?

| Nivå | När | Vad |
|---|---|---|
| Snabb (minuter) | Bakgrundsinformation, låg insats | SIFT: stanna, undersök avsändaren, hitta bättre bevakning, spåra till ursprung |
| Standard | Källan ska citeras eller bära ett påstående | Fyra klassiska kriterier + avsändare, finansiering, metod |
| Fördjupad | Avgörande underlag, kontroversiell fråga, misstänkt manipulation | Allt ovan + jämförelse med oberoende källor, teknisk kontroll av bild/video, dokumenterad bedömning |

### 2. Identifiera källan

Vad är det för typ av källa (se tabellen nedan)? Vem är avsändare – person, organisation, finansiär? När skapades den och när uppdaterades den? Är det ursprungskällan eller en återgivning?

### 3. Pröva de klassiska kriterierna

| Kriterium | Fråga |
|---|---|
| **Äkthet** | Är källan vad den utger sig för att vara? Är avsändaren den som anges? Är dokumentet, bilden eller citatet oförändrat? |
| **Tid** | När tillkom källan i förhållande till det den beskriver? Är den aktuell för frågan (lagstiftning, statistik, organisation)? |
| **Beroende** | Är källan självständig eller bygger den på andra? Finns det två *oberoende* källor som bekräftar samma sak, eller citerar alla samma ursprung? |
| **Tendens** | Har avsändaren intresse av att framställa saken på ett visst sätt? Vem finansierar? Vad utelämnas? |

### 4. Lägg till moderna kontroller

- **Lateral läsning:** sök på avsändarens namn i andra källor – vad säger oberoende källor om organisationen, finansieringen, tidigare granskningar?
- **SIFT:** Stanna (särskilt vid stark känsloreaktion) – Undersök källan – Hitta bättre bevakning – Spåra påståenden, citat och media till ursprunget.
- **Finansiering och intressekonflikter:** vem betalar, vem beställde, har författarna bindningar?
- **Metod:** går det att se hur slutsatserna togs fram (data, urval, metod)? Går det att granska?
- **Typspecifika kontroller:** se `references/metodik.md` avsnitt 3 för preprints, tankesmedjor, Wikipedia, sociala medier, AI-innehåll och deepfakes.

### 5. Gör en samlad bedömning

Väg ihop – räkna inte poäng. Ange:
- **Användbarhet för syftet:** god / begränsad / olämplig – med motivering.
- **Vad källan kan och inte kan belägga.**
- **Vad som behöver kompletteras** (oberoende bekräftelse, förstahandskälla).
- **Osäkerhet** i bedömningen själv: vad du inte kunde kontrollera.

Mall: `templates/kallbedomning.md`.

## Källtyper – snabbguide

| Källtyp | Styrka | Vanlig fallgrop |
|---|---|---|
| Lag, förordning, föreskrift | Rättsligt bindande | Inaktuell lydelse |
| Officiell statistik | Kvalitetsdeklarerad, transparent | Fel definition eller period för frågan |
| Myndighetsrapport | Saklighetskrav, ofta transparent metod | Myndigheten kan ha eget intresse (t.ex. i egen verksamhet) |
| Sakkunniggranskad studie | Granskad före publicering | En enskild studie är inte forskningsläget |
| Preprint | Aktuell | Inte granskad; kan ändras eller dras tillbaka |
| Tankesmedja, intresseorganisation, lobbyrapport | Kan ha unik kunskap och data | Beställd slutsats, selektivt urval, otydlig finansiering |
| Konsultrapport | Praktiknära | Beställarens intresse, sällan granskad metod |
| Nyhetsjournalistik | Snabb, granskande | Andrahandskälla för sakuppgifter; rubriker förenklar |
| Wikipedia | Bra ingång och referenslista | Andrahandskälla; ändras; varierande kvalitet |
| Sociala medier | Tidiga signaler, ögonvittnen | Oklar avsändare, manipulation, avsaknad av sammanhang |
| AI-genererat innehåll | Snabb sammanfattning | Påhittade källor och fakta; ingen egen avsändare som ansvarar |

## Med och utan verktyg

- **Med webbsökning:** gör lateral läsning och spårning på riktigt; redovisa vad du sökte och vad du hittade, med datum.
- **Utan verktyg:** bedöm utifrån det som syns i källan och användarens underlag, märk allt om avsändaren som "att kontrollera" och ge en konkret kontrollista (sök organisationsnamn + "finansiering", kontrollera organisationsnummer, se publikationens metodbilaga).
- **Bild och video:** du kan beskriva kontrollsteg (omvänd bildsökning, metadata, ursprunglig publicering, inkonsekvenser), men utan verktyg kan du inte avgöra äkthet. Säg det.

## Leverans

För en enskild källa: kort bedömning (5–15 rader) med användbarhet, motivering per kriterium som spelar roll, vad källan kan belägga och vad som behöver kompletteras. För flera källor: tabell med en rad per källa. För en enkel fråga: ett kort svar.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: bedömningen är kopplad till syftet; iakttagelser och slutsatser är åtskilda; uppgifter om avsändare och finansiering är kontrollerade eller märkta; inget påstående om äkthet utan teknisk kontroll.

## Mänsklig granskning

- Den som använder källan ansvarar för bedömningen. Låt en kollega granska bedömningen när källan bär en central slutsats eller är kontroversiell.
- Misstänkt påverkanskampanj eller manipulerat material som rör organisationen: kontakta kommunikationsansvarig eller säkerhetsfunktion.
- Bedömningar av enskilda personers trovärdighet hör inte hit; bedöm källor och påståenden, inte personer.

## Referensfiler

- `references/metodik.md` – kriterierna i detalj, lateral läsning, SIFT, typspecifika kontroller (preprints, tankesmedjor, Wikipedia, AI-innehåll, deepfakes). Läs vid steg 3–4.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/svensk-kontext.md` – svenska aktörer, register och offentlighetsprincipen som verktyg.
- `templates/kallbedomning.md` – mall för bedömning av en eller flera källor.
- `examples/exempel.md` – exempel: tankesmedjerapport om skolval.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.

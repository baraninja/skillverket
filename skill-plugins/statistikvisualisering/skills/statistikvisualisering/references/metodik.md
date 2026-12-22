# Metodik för statistikvisualisering

Fördjupning till SKILL.md. Läs det avsnitt som behövs.

Innehåll: 1. Diagramval – 2. Utformning – 3. Tabell eller diagram – 4. Osäkerhet och brister – 5. Kod och formatering – 6. Tillgänglighet

## 1. Diagramval efter budskap

Börja med frågan: vad ska läsaren jämföra? Ögat bedömer position längs en gemensam skala säkrast, därefter längd, sedan vinkel och yta. Därför fungerar staplar och prickar bättre än cirklar och bubblor för exakta jämförelser (etablerad perceptionsforskning, bl.a. Cleveland & McGill; här sammanfattad med egna ord).

| Budskap | Rekommenderat | Kommentar |
|---|---|---|
| Jämföra några kategorier | Liggande stapel, sorterad efter värde | Liggande ger plats för långa kategorinamn (t.ex. kommunnamn). Sortera inte om kategorierna har naturlig ordning (åldersgrupper). |
| Jämföra två tidpunkter för många enheter | Hantel- eller lutningsdiagram | Visar förändring och nivå samtidigt. |
| Utveckling över tid | Linje | Högst 3–4 linjer i samma diagram, annars småmultiplar eller markera en linje och gör övriga grå. |
| Få tidpunkter (2–5) | Stående stapel | Linjer antyder kontinuitet mellan mätpunkter. |
| Fördelning | Histogram, lådagram, prickdiagram (strip plot) | Visa spridning, inte bara medelvärde. Medianen är ofta bättre för sneda fördelningar (inkomster, väntetider). |
| Sammansättning | 100 %-staplad stapel; cirkel endast 2–4 delar | Jämförelse av mellersta segment i staplade staplar är svår – överväg grupperade staplar. |
| Samband mellan två mått | Punktdiagram | Säg uttryckligen att samband inte visar orsak. Märk ut avvikande enheter direkt. |
| Rangordning | Prickdiagram med osäkerhetsintervall | Ranglistor utan osäkerhet överdriver skillnader, särskilt för små kommuner. |
| Geografi | Koropletkarta med andelar/per invånare, eller staplar | Stora glesa områden dominerar visuellt; komplettera med stapel. Se `kartvisualisering`. |
| Avvikelse från ett referensvärde | Divergerande stapel kring riket/målvärdet | Referenslinjen ska vara märkt. |

### Undvik i regel
- 3D-effekter, skuggor, mönstrade bakgrunder.
- Dubbla y-axlar: läsaren tolkar skärningspunkter som meningsfulla fast de beror på skalvalet. Använd två diagram eller indexera (basår = 100).
- Cirkeldiagram med många eller jämnstora delar.
- Ytor eller ikoner som skalas i två dimensioner (dubbel höjd ger fyrdubbel yta).

## 2. Utformning

- **Rubrik:** påstående som diagrammet faktiskt stöder. Undvik värderande ord om data inte bär dem ("kraftig ökning" vid 1 procentenhet).
- **Underrubrik:** mått, enhet, population, period ("Andel, procent. Elever i årskurs 9, 2021–2025").
- **Axlar:** stapelaxlar från noll. Linjediagram får börja på annat värde om förändringen är poängen och axeln är tydligt märkt; undvik att få små förändringar att se dramatiska ut. Lika tidsintervall på x-axeln, eller markera luckor.
- **Stödlinjer:** få och ljusa. Ta bort ramar.
- **Etiketter:** direkt på linjer och staplar. Värdeetiketter när exakta värden spelar roll, annars axel.
- **Ordning och färg konsekvent** mellan diagram i samma rapport (samma kommun = samma färg).
- **Småmultiplar:** samma skala och ordning i alla paneler, annars blir jämförelsen fel. Ange tydligt om skalan är fri.

## 3. Tabell eller diagram

| Välj tabell när | Välj diagram när |
|---|---|
| Läsaren behöver exakta värden eller slå upp en viss enhet | Mönster, trend eller skillnad är budskapet |
| Många mått för få enheter | Få mått för många enheter eller tidpunkter |
| Underlaget ska kunna återanvändas | Läsaren har kort tid |

Tabeller: högerjustera tal, samma antal decimaler i en kolumn, enhet i kolumnrubrik, markera saknade värden med förklarad symbol (t.ex. ".." för uppgift saknas, "–" för noll – förklara alltid symbolerna i not).

## 4. Osäkerhet och brister

- **Statistisk osäkerhet:** felstaplar eller band för konfidensintervall (urvalsundersökningar), prognosintervall (prognoser). Förklara i klartext: "Den skuggade ytan visar var det verkliga värdet sannolikt ligger." UK Analysis Function rekommenderar att osäkerhet kommuniceras tydligt till icke-specialister.
- **Prognoser:** skilj utfall (heldragen linje) från prognos (streckad linje eller band). Visa flera scenarier som separata linjer med namn, inte som en enda "sanning".
- **Små tal:** procentandelar bygger ibland på några få personer. Visa antal (n) i underrubrik eller tabell, slå ihop år eller grupper, eller avstå. Se även `rojanderiskbedomning`.
- **Tidsseriebrott:** lodrät linje eller avbrott i linjen med fotnot ("Ny definition från 2023").
- **Saknade och sekretessmarkerade värden:** visa som lucka, inte noll. Förklara i not.
- **Preliminära uppgifter:** markera (ljusare färg, "prel.").

## 5. Kod och formatering

Kod ska bara presenteras som körd om den faktiskt körts i sessionen. Principer:

- **matplotlib:** sätt decimalkomma via en egen formatterare för axlarna, t.ex. `FuncFormatter(lambda x, p: f"{x:,.1f}".replace(",", " ").replace(".", ","))` (byt tusentalskomma mot mellanrum och decimalpunkt mot komma). Locale-inställningar fungerar olika mellan system – kontrollera resultatet.
- **plotly:** `separators=", "` i layouten ger decimalkomma och mellanrum som tusentalsavgränsare. Kontrollera även hovertext.
- Exportera alltid datatabellen (CSV/Excel) tillsammans med bilden.
- Använd en testad färgblindsäker palett (t.ex. UK Analysis Functions palett eller Okabe–Ito) och pröva i gråskala.
- Sätt alt-text i publiceringsverktyget; den följer inte med bildfilen automatiskt.

## 6. Tillgänglighet

- Alt-text: diagramtyp + huvudbudskap + eventuellt viktigaste värden. Inte "diagram över data".
- Längre beskrivning eller datatabell i anslutning till diagrammet för komplexa diagram.
- Kontrast: 3:1 för grafiska element, 4,5:1 för text (WCAG 2.2, nivå AA). UK Analysis Function använder samma gränser.
- Skriv inte "se den gröna linjen" – hänvisa till etiketten.
- Text i diagram ska inte vara mindre än brödtextens ungefärliga storlek vid publicering.
- Interaktiva diagram: tangentbordsnavigering och tillgänglig tabellvy.

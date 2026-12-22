# Metodik för tematiska kartor

Innehåll
1. När en karta passar – och när den inte gör det
2. Kartyper
3. Normalisering
4. Klassindelning
5. Färg
6. Teckenförklaring, rubrik och text
7. Projektion
8. Inzoomningar, etiketter och skalstock
9. Små multiplar och jämförelser över tid
10. Flödeskartor
11. Interaktiva kartor och tillgänglighet

Påståenden markeras när det spelar roll: *forskningsbaserat* (källor i `references/kallor.md`), *officiellt* (myndighet) eller *vår rekommendation*.

## 1. När en karta passar – och när den inte gör det

En karta är rätt när läsaren behöver se **var**: regionala mönster, kluster, skillnader mellan kust och inland, grannkommuner som liknar varandra. Den är fel när frågan är **hur mycket** eller **vem är bäst** – ytan styr uppmärksamheten, inte värdet.

Typiska fallgropar i Sverige:
- **Ytan ljuger.** Kiruna (nästan 19 000 km² landareal) dominerar bilden, medan Sundbyberg (knappt 9 km²) är en prick. Tio glesbygdskommuner kan se ut som halva landet. Komplettera med tabell, stapeldiagram eller proportionella symboler.
- **Storstäderna försvinner.** Hälften av befolkningen bor i områden som knappt syns i riksskala. Använd inzoomningar.
- **Få områden.** Med 21 län säger kartan lite som ett stapeldiagram inte säger bättre. Med under 15 områden: välj diagram, eller visa båda.
- **Små tal ger brus.** Andelar i små kommuner varierar mycket mellan år av slumpskäl. Extrema färger i glesbygd kan vara slump. Överväg flerårsmedel, färre klasser eller en not.

*Vår rekommendation:* Fråga alltid om kartan kompletterar eller ersätter ett diagram. Ett nämndunderlag mår oftast bäst av karta (mönster) + diagram eller tabell (exakta värden).

## 2. Kartyper

| Kartyp | Visar | Data | Undvik när |
|---|---|---|---|
| Koroplet | Områden färgade efter klass | Andel, kvot, per invånare, förändring | Absoluta tal; mycket olika stora områden utan komplement |
| Proportionella symboler | Cirklar med yta proportionell mot värdet | Antal, volymer, kronor | Negativa värden; tusentals små områden |
| Små multiplar | Flera koropleter sida vid sida | Samma mått flera år eller grupper | Fler än 6–8 paneler; olika klassgränser per panel |
| Flödeskarta | Linjer mellan områden, bredd efter värde | Pendling, flyttningar, remisser | Alla flöden på en gång (urval krävs) |
| Interaktiv HTML | Koroplet med verktygstips, sök och tabell | Utforskning, webb | Tryck, beslutsunderlag som pdf |

Cirklarnas **yta** (inte radie) ska vara proportionell mot värdet – annars överdrivs skillnaderna kvadratiskt. Skriptet skalar radien med kvadratroten och ritar stora cirklar först så att små syns ovanpå. Symbolerna placeras i områdenas etikettpunkter (en punkt inne i polygonen), inte i tätorten – säg det i en not.

## 3. Normalisering

Koropleter ska visa mått som är jämförbara mellan områden av olika storlek:

| Absolut tal | Normaliserat alternativ |
|---|---|
| Antal invånare 65+ | Andel 65+ av befolkningen |
| Antal anmälda brott | Per 1 000 eller 100 000 invånare |
| Kostnad för hemtjänst (kr) | Kostnad per invånare 80+ eller per brukare |
| Antal nyfödda | Födda per 1 000 invånare, summerad fruktsamhet |
| Befolkning | Befolkningstäthet (inv./km² landareal) eller förändring i procent |

Välj nämnare som motsvarar populationen som kan drabbas eller nyttja (invånare 80+ för äldreomsorg, elever för skola). Specifikationens fält `normalisering` räknar `värde / nämnare × faktor`; saknas nämnaren blir resultatet "uppgift saknas".

Om användaren ändå vill färglägga absoluta tal: skriptet varnar och lägger en not i kartan. Föreslå proportionella symboler.

## 4. Klassindelning

Klassindelningen avgör vad kartan säger. Samma data kan se jämnt fördelade eller dramatiskt polariserade ut.

| Metod | Hur | Passar | Varning |
|---|---|---|---|
| Kvantiler | Lika många områden per klass | Rangordning, jämnt fördelad färg, okända fördelningar | Närliggande värden kan hamna i olika klasser; skeva fördelningar ger mycket breda ytterklasser |
| Lika intervall | Lika breda klasser | Jämnt fördelade data, intuitiva gränser | Skeva data hamnar i en eller två klasser |
| Naturliga brytpunkter (Fisher-Jenks) | Minimerar variationen inom klasser (exakt optimering) | Data med tydliga grupper | Gränserna blir "udda" och ändras mellan år – dåligt för jämförelser över tid |
| Standardavvikelse | Steg om en standardavvikelse kring medelvärdet | Normalfördelade data, avvikelse från medel | Svårt för läsare utan statistikvana |
| Manuella gränser | Användarens gränser (jämna tal, målvärden, lagkrav) | Jämförelser över tid, kommunikation, målstyrning | Motivera gränserna |
| Divergerande | Symmetriska klasser under och över ett referensvärde | Avvikelse från riket, noll eller ett mål | Referensvärdet måste vara meningsfullt |

*Forskningsbaserat:* Fisher (1958) visade hur en serie delas i k grupper med minsta kvadratsumma inom grupperna; det är grunden för Jenks naturliga brytpunkter. Skriptet implementerar den exakta dynamiska programmeringen. Måttet GVF (goodness of variance fit, 0–1) anger hur mycket av variationen klasserna fångar – högt GVF är inte i sig ett skäl att välja metoden.

Regler i skriptet och *vår rekommendation*:
- **4–6 klasser**, högst 7. Fler går inte att skilja med färg.
- **Avrundade gränser.** Inre gränser avrundas till jämna tal; yttre gränser är datas min och max. Värdena avrundas till visningsprecisionen före klassningen, så att klasserna stämmer med de tal läsaren ser i tabellen.
- **Etiketter utan överlapp:** "70,0–74,9" när data har en decimal, "under 75" annars. Nedre gränsen ingår i klassen.
- **Små n:** under 15 områden varnar skriptet; kvantiler kräver minst tre områden per klass; antalet klasser minskas automatiskt.
- **Visa antal per klass** i teckenförklaringen – det avslöjar tomma eller överfulla klasser.
- **Divergerande skala:** referensvärdet blir en klassgräns (jämnt antal klasser) eller mitten av en neutral klass (udda antal). Yttre klasser utan områden tas bort men behåller sin färg, så att färgstyrkan alltid motsvarar avståndet till referensen.
- **Jämförelser över tid:** samma gränser alla år (små multiplar beräknar gränserna på alla år tillsammans, eller ange manuella).

## 5. Färg

*Forskningsbaserat (Harrower & Brewer 2003):* välj skaltyp efter datatyp – sekventiell för värden med en riktning, divergerande för avvikelser från ett mittvärde, kvalitativ för kategorier.

- **Sekventiell:** en kulör från ljus till mörk, jämna steg i upplevd ljushet (skriptet använder L* via `skillverket_design.sequential(..., method="mix")`). Mörkt = mer.
- **Divergerande:** två kulörer som möts i en ljus neutral mitt. Undvik röd–grön (nedsatt färgseende). Brun–blågrön, orange–lila och röd–blå fungerar. Rött läses som "dåligt" – använd det bara när högt eller lågt verkligen är sämre.
- **Saknat och skyddat:** grått för "Uppgift saknas", vit med grå skraffering för "Skyddat värde (..)". De ska inte kunna förväxlas med någon klassfärg.
- **Kontrast:** text minst 4,5:1 mot bakgrunden, grafiska element minst 3:1 (WCAG 2.2). Information får inte bära enbart av färg – klasserna har etiketter och HTML-versionen har tabell och verktygstips.
- **Organisationens grafiska profil:** ange `farg.bas` eller `farg.farger`; kontrollera att skalan fortfarande är ordnad i ljushet.

## 6. Teckenförklaring, rubrik och text

- **Rubriken säger budskapet**, underrubriken vad som mäts: mått, enhet, år, population.
- **Teckenförklaringen** har variabelnamn, enhet, klassetiketter i svensk sifferformat (mellanslag för tusental, decimalkomma, typografiskt minus), antal områden per klass, poster för skyddade och saknade värden och referensvärdet (t.ex. "Riket: 78,9 %").
- **Källraden** anger producent, tabell eller nyckeltal och år. Lägg till "Egen beräkning" när du räknat om (förändring, per invånare). Kolada får inte anges som källa för egen bearbetning utan "egen bearbetning av data från Kolada".
- **Noter** för metodförbehåll: få svarande, tidsseriebrott, SCB:s slumpmässiga röjandeskydd, symbolplacering.

## 7. Projektion

Paketets gränser är förprojicerade i **SWEREF 99 TM** (EPSG:3006), Sveriges nationella referenssystem. *Officiellt (Lantmäteriet):* en transversal Mercatorprojektion med medelmeridian 15° Ö, skalfaktor 0,9996, avsedd för att avbilda hela landet skarvlöst.

**Varför inte Web Mercator** (Google Maps, OpenStreetMaps plattor)? Den förstorar ytor med 1/cos²(latitud): vid Malmö (55,6° N) ungefär 3,1 gånger, vid Kiruna (67,9° N) ungefär 7,1 gånger. Norrland blir drygt dubbelt så stort i förhållande till Skåne som i verkligheten – just det som gör koropleter missvisande. *Forskningsbaserat (Battersby m.fl. 2014):* Web Mercator är olämplig när ytor ska jämföras. Använd inte heller ogeoreferenserade bilder eller hemsnickrade koordinater.

Eftersom data är förprojicerade behövs inga GIS-bibliotek; skripten skalar koordinaterna linjärt. Nordpilen utelämnas eftersom norr är uppåt i SWEREF 99 TM; skalstocken är korrekt i kartans mitt.

## 8. Inzoomningar, etiketter och skalstock

- **Inzoomningar** (`inzoomning`): Stockholms-, Göteborgs- och Malmöområdet ritas i egna rutor (A, B, C) med samma färger, och rutornas läge markeras på huvudkartan. Använd dem på kommunkartor i riksskala.
- **Etiketter** (`etiketter`): bara några få orienteringspunkter (residensstäder, de största kommunerna eller de som texten nämner). Etikettpunkterna kommer från kodlistan.
- **Skalstock:** ritas automatiskt.

## 9. Små multiplar och jämförelser över tid

- Samma klassgränser, färger och skala i alla paneler – annars går panelerna inte att jämföra.
- 2–6 paneler; fler blir för små. Visa riket per år under panelrubriken (`referens_per_serie`).
- Kontrollera indelningsändringar innan du jämför år (se `references/geodata-och-koder.md`); efter 2007 är kommunkoderna desamma.
- Vill läsaren se **förändringen**: gör hellre en koroplet över förändringen (procentenheter eller procent) med divergerande skala.

## 10. Flödeskartor

- Visa ett **urval**: de N största flödena (`topp`) eller flöden över ett tröskelvärde (`min_varde`). Säg i kartan att mindre flöden finns i tabellen.
- Linjebredd proportionell mot värdet; böjda linjer så att A→B och B→A går att skilja; pil mot målet.
- Linjerna går mellan etikettpunkter, inte mellan faktiska bostäder och arbetsplatser – säg det i en not.
- Avgränsa med `utsnitt` (län eller kommuner) när flödena är regionala.

## 11. Interaktiva kartor och tillgänglighet

HTML-versionen är fristående (inga externa kartplattor, typsnitt eller skript), har verktygstips vid hovring och fokus, sökfält, tangentbordsnavigering, markering av klasser och en datatabell som alternativ till kartan. SVG:n har `title` och `desc` med alt-text. Kontrollera ändå med `tillganglighetsgranskning` före webbpublicering, särskilt fokusordning och skärmläsare.

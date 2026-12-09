---
name: kartvisualisering
description: Gör tematiska kartor över Sveriges kommuner och län för offentlig sektor – koropletkartor, små multiplar över år, proportionella symboler, flödeskartor (pendling, flyttningar) och interaktiva HTML-kartor – med SCB:s gränser i SWEREF 99 TM. Matchar användarens tabell mot kommun- och länskoder (även Kolada-id, tappade nollor, gamla koder och namnvarianter), väljer klassindelning (kvantiler, Jenks, lika intervall, divergerande runt riket), färgskala och teckenförklaring, hanterar saknade och sekretessmarkerade värden och granskar kartans integritet. Används när någon vill "visa på en karta", "göra en kommunkarta", "karta över länen", "koroplet", "jämföra kommuner geografiskt", "kartan till nämnden" eller undrar hur Kolada- eller SCB-data ska visas per kommun. Hittar aldrig på gränser, positioner eller värden.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Kartvisualisering

Produktionsskill för tematiska kartor över Sveriges 290 kommuner och 21 län: från användarens tabell till en granskad karta med rätt koder, klassindelning, färger, teckenförklaring, källa och projektion.

## När skillen passar – och inte

Passar när geografin själv bär budskapet: regionala mönster, skillnader mellan inland och storstad, grannkommuner, pendlingsströmmar, förändring över tid i hela landet.

Passar inte, eller bara som komplement (se även Samverkan nedan):
- Rangordning eller exakta jämförelser mellan några få kommuner – ett stapeldiagram är bättre (`statistikvisualisering`). Med 21 län ritar skriptet ett rangordnat stapeldiagram bredvid kartan.
- Detaljplaner, fastighetsgränser, adresser, areor, mätning eller GIS-analys – gränserna är förenklade för tematisering. Rita eller uppskatta inga gränser eller ytor; hänvisa till kommunens GIS- eller lantmäterifunktion och Lantmäteriets data.
- Kartor på personnivå eller med punkter för enskilda hushåll, brukare eller ärenden – avböj, eftersom punkterna röjer vem som får insatser. Ta inte emot adresslistor och avråd från att skicka dem till externa geokodnings- eller karttjänster. Föreslå aggregering till områden (hemtjänstområden, DeSO, RegSO) med röjandekontroll av små tal (`rojanderiskbedomning`) innan kartan visas.

## Samverkan med andra skills

Nämn skillen vid namn när en del av uppgiften hör hemma där, och säg i vilken ordning stegen görs. Kartan är oftast sista steget.

| Del av uppgiften | Skill |
|---|---|
| Hitta och hämta data (SCB, Kolada, tabell-id, hämtdatum) | `svenska-datakallor` |
| Jämförelse med liknande kommuner, val av jämförelsegrupp, tolkning av nyckeltal | `kommunanalys`, `nyckeltalsanalys` |
| Statistisk analys, osäkerhet, små tal | `statistisk-analys` |
| Diagram för få områden, rangordning, exakta värden | `statistikvisualisering` |
| Röjanderisk i små tal och små områden | `rojanderiskbedomning` |
| DeSO- och RegSO-kartor | `deso-regso-kartor` |
| Alt-text, kontrast och datatabell före webbpublicering | `tillganglighetsgranskning` |

## Grundregler

1. **Hitta aldrig på geografi eller siffror.** Gränser och etikettpunkter kommer bara från paketets geodata (SCB, Digitala gränser, CC0). Värden kommer bara från användarens underlag eller en angiven källa. Saknas data för ett område visas det som "Uppgift saknas" – aldrig som ett gissat värde.
2. **Koppla på kod, aldrig på namn.** Kör kodmatchningen först. Tvetydiga namn (Stockholm, Gotland, Jönköping, Uppsala som både kommun och län) och namn som bara liknar ett område rättas av användaren, inte av dig.
3. **Normalisera före koroplet.** Absoluta tal (antal invånare, ärenden, kronor) på färgade ytor speglar mest områdenas storlek. Använd andel, per 1 000 invånare eller förändring i procent – eller proportionella symboler för antal. Säg uttryckligen till om användaren ändå vill färglägga absoluta tal.
4. **Skyddat är inte saknat och inte noll.** Sekretessmarkerade värden ("..", Koladas "Privacy") får egen skraffering och egen post i teckenförklaringen, skilda från "Uppgift saknas". Små tal kan röja enskilda; se `rojanderiskbedomning`.
5. **Källa, gränser och projektion står i bilden.** Varje karta har källrad, "Gränser: SCB, Digitala gränser" och "SWEREF 99 TM (EPSG:3006)".
6. **En färgklass är ingen dom.** Klassgränserna avgör hur stora skillnaderna ser ut – andra gränser kan flytta ett område från ljusast till mörkast. Små kommuner har få individer eller svarande, så extrema färger kan vara slump. Skriv inte "bäst" eller "sämst" utifrån färgen; redovisa antal, flerårsmedel eller osäkerhetsintervall och formulera försiktigt.

## Arbetsgång

Skala efter uppgiften. **Snabb:** en koroplet med standardval och kort motivering. **Standard:** alla steg. **Fördjupad:** jämförelse av klassindelningar, små multiplar eller flera kartyper, tillgänglig HTML-version och skriftlig metodnot.

1. **Klargör budskap och mått.** Vad ska kartan visa och för vem? Vilken nivå (kommun eller län), vilket år, vilket mått (andel, kvot, förändring, antal)? Behöver mottagaren exakta värden – lägg då till tabell eller stapeldiagram.
2. **Matcha koderna.** Kör `scripts/kodmatchning.py` på användarens fil och redovisa täckningen: matchade, omatchade, dubbletter och områden som saknas – och hur många områden underlaget innehåller av 290 kommuner eller 21 län. Med ett tiotal områden blir en riks- eller länskarta tunn: säg det och föreslå komplett underlag, ett utsnitt eller ett diagram. Kontrollera tolkningarna (återställda nollor, Kolada-id 0001–0025 → län 01–25, riket 0000/00, Heby 1917 → 0331). Läs `references/geodata-och-koder.md` vid tidsserier, Kolada/SCB-blandning eller DeSO/RegSO.
3. **Välj kartyp.** Se metodvalstabellen nedan och `references/metodik.md`.
4. **Välj klassindelning och färger.** Kör gärna `scripts/klassindelning.py --jamfor` och välj efter syfte, inte efter vad som ser dramatiskt ut. Sekventiell skala för värden med en riktning, divergerande runt ett meningsfullt referensvärde (riket, målvärde, noll). Högst 7 klasser, oftast 4–6, och visa antal områden per klass i teckenförklaringen. Kvantiler passar rangordning, naturliga brytpunkter (Jenks) data med tydliga grupper, manuella eller lika intervall begripliga gränser. Ska flera år jämföras: samma gränser alla år – manuella eller beräknade på alla år tillsammans, aldrig Jenks per år.
5. **Skriv specifikationen och rita.** Fälten beskrivs i `references/specifikation.md`. Rubriken säger budskapet ("Befolkningen växte i storstadsregionerna"), underrubriken vad som mäts, år och enhet.
6. **Granska.** Skriptet kör integritetskontrollen automatiskt; läs utskriften och åtgärda alla FEL. Granska sedan bilden visuellt mot `references/kvalitetskriterier.md`.
7. **Leverera** karta, kort metodnot (klassindelning, normalisering, saknade och skyddade värden, källa och hämtdatum) och vid behov datatabell.

::: plattform cli
### Skripten i CLI-miljöer

```bash
python scripts/kodmatchning.py underlag.xlsx --out matchad.csv --rapport matchning.md
python scripts/klassindelning.py matchad.csv --kolumn andel --jamfor
python scripts/karta.py spec.json --out karta.svg      # vektor, redigerbar
python scripts/karta.py spec.json --out karta.html     # interaktiv, fristående
python scripts/karta.py spec.json --out karta.png      # kräver matplotlib
python scripts/kartgranskning.py karta.svg --spec spec.json
```

Rendera alltid resultatet och titta på det innan du lämnar över, till exempel SVG eller HTML till PNG med en headless webbläsare (Chrome `--headless --screenshot`). Kontrollera att inzoomningarna är läsbara, att etiketter inte krockar och att teckenförklaringen stämmer med kartan.

HTML-kartan har verktygstips, sökfält, tangentbordsnavigering (Tabb mellan områden, Esc stänger), markering av klasser från teckenförklaringen och en datatabell. Den laddar inga externa kartplattor, typsnitt eller skript.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör skripten i kodmiljön (utan nätverk). Skriv PNG med matplotlib (`python scripts/karta.py spec.json --out karta.png`) eller HTML. Användarens Excelfil läses med openpyxl i `scripts/kodmatchning.py`. Filerna finns bara under sessionen – be användaren ladda ner dem.
- **Excel och PowerPoint:** se `references/office-kartor.md`. I Excel kan användaren infoga ett fyllt kartdiagram från kommunnamn, men det geokodas av Bing och kan matcha fel. Rekommendera skriptkartan när kartan ska vara exakt eller publiceras. I PowerPoint infogas den färdiga PNG-bilden med alt-text och källa.
:::

## Utan kodkörning – leverera underlaget komplett

Gäller när du inte själv kan köra skripten i sessionen, även om användaren säger att hen har kodkörning. Säg först: "Ingen karta har ritats och inga skript har körts här." Rita ingen karta och beskriv inte hur den ser ut, var gränser går eller var områden ligger. Leverera sedan, komplett och inte som mall:

1. **Manuell kodmatchning** som tabell – rad i underlaget, tolkning, kod, status – med skriptets regler:
   - *Matchad:* giltig kod eller exakt namn.
   - *Tolkad (redovisa):* tappad nolla (114 → 0114), Kolada-id 0001–0025 → län 01–25, gammal kod (Heby 1917 → 0331), ändelser som "kommun", "stad", "län", versaler, bindestreck och å/ä/ö skrivna som a/o (Goteborg, Malmo stad, UPPLANDS-BRO).
   - *Dubblett:* samma område på flera rader – utesluts tills användaren valt.
   - *Omatchad – fråga användaren:* stavning som bara liknar ett namn, okända namn, fel nivå (t.ex. "Region Skåne" eller ett län i kommundata) och tvetydiga namn (Gotland, Stockholm, Uppsala, Jönköping som kommun eller län). Ställ en fråga per rad; matcha inte på eget förslag.
   - *Referens:* riket (00/0000) ritas inte men kan bli referensvärde.
   - Skriv bara kommunkoder du är säker på; annars "kontrolleras i kodmatchningen". Avsluta med täckningen: antal matchade, omatchade, dubbletter, skyddade (..) och saknade värden, och hur många av 290 kommuner (21 län) som får färg.
2. **Klassindelning** beräknad på de givna värdena: metod, gränser och antal områden per klass – visa räkningen.
3. **Färger** med hexkoder per klass plus "Skyddat värde (..)" och "Uppgift saknas".
4. **Texter:** rubrik med budskap, underrubrik (mått, år, enhet), teckenförklaring med gränser i svenskt sifferformat och antal per klass, källrad, "Gränser: SCB, Digitala gränser", "SWEREF 99 TM (EPSG:3006)" och alt-text.
5. **Tabell sorterad efter värde**; vid 21 län eller färre än 15 områden även ett förslag på rangordnat stapeldiagram, som ofta är bättre än kartan.
6. **Körklar JSON-specifikation** med alla värden på kod (inga "…"), till exempel:
   ```json
   {"typ": "koroplet", "niva": "lan", "titel": "…", "undertitel": "…", "variabel": "…", "enhet": "%",
    "matt": "andel", "kalla": "Källa: …", "klassning": {"metod": "manuell", "granser": [10, 20, 30]},
    "farg": {"farger": ["#…", "#…", "#…", "#…"]}, "data": {"01": 12.5, "03": "..", "04": null}}
   ```
   Fält: `references/specifikation.md`. `klassning.metod` är `kvantiler`, `lika`, `jenks`, `manuell` (med `granser`) eller `divergerande` (med `referens`); `data` tar tal, `".."` för skyddat och `null` för saknat.
7. **Kommandona:** `python scripts/kodmatchning.py …` vid behov, sedan `python scripts/karta.py spec.json --out karta.svg` (eller `.html`/`.png`) och granskning av utskriften.

**Länskoder (SCB):** 01 Stockholm, 03 Uppsala, 04 Södermanland, 05 Östergötland, 06 Jönköping, 07 Kronoberg, 08 Kalmar, 09 Gotland, 10 Blekinge, 12 Skåne, 13 Halland, 14 Västra Götaland, 17 Värmland, 18 Örebro, 19 Västmanland, 20 Dalarna, 21 Gävleborg, 22 Västernorrland, 23 Jämtland, 24 Västerbotten, 25 Norrbotten. Kolada-id för regionerna är "00" + länskod (Region Gotland 0009, kommunen Gotland 0980).

## Metodval

| Situation | Kartyp och val |
|---|---|
| Andel, kvot, per invånare, förändring i procent | Koroplet, sekventiell skala; kvantiler eller Jenks |
| Avvikelse från riket eller ett målvärde | Koroplet, divergerande skala centrerad på referensvärdet |
| Antal (invånare, ärenden, kronor) | Proportionella symboler i etikettpunkterna – inte koroplet |
| Samma mått flera år | Små multiplar med samma klassgränser och färger alla år |
| Pendling, flyttningar, samarbeten mellan kommuner | Flödeskarta med linjebredd efter värde, urval av de största flödena |
| 21 län eller under 15 områden | Koroplet + rangordnat stapeldiagram, eller bara diagram |
| Storstadskommuner som syns dåligt | Inzoomning (Stockholms-, Göteborgs- och Malmöområdet) |
| Utforskning, webb, intranät | Interaktiv HTML med datatabell |
| Mottagaren behöver exakta värden | Kartan som översikt plus tabell eller stapeldiagram |
| DeSO eller RegSO | Använd skillen `deso-regso-kartor` (extrakt ur SCB:s GeoPackage, koder och röjandekontroll) |

## Leverans

- Kartfil (SVG, HTML, PNG eller PDF) med rubrik som säger budskapet, underrubrik med mått, år och enhet, teckenförklaring med klassgränser i svensk sifferformat och antal områden per klass, poster för skyddade och saknade värden, källa med tabell-id eller nyckeltal, gräns- och projektionsrad.
- Metodnot: matchningsresultat, klassindelning och varför, normalisering, hur saknade och skyddade värden visas, kända begränsningar (t.ex. få svarande, SCB:s slumpmässiga röjandeskydd från 2025, gränsändringar).
- Alt-text: kartans typ, budskap, högsta och lägsta område och klasserna. SVG och HTML har den inbyggd.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: alla 290 kommuner eller 21 län ritade, inga omatchade rader kvar utan att användaren vet om det, värden kopplade på kod, klasserna täcker hela omfånget, teckenförklaringen stämmer med kartan, skyddade och saknade värden syns och förklaras, källa och projektion finns, absoluta tal inte färglagda utan varning.

## Mänsklig granskning

- Den som äger data bekräftar mått, år, definition och hur skyddade värden ska visas.
- En analytiker eller statistiker granskar klassindelning och budskap innan kartan används i beslutsunderlag – samma data kan se dramatiska eller harmlösa ut beroende på klassgränser.
- Den som publicerar gör röjandekontroll om data bygger på få individer.
- Kommunikatör eller tillgänglighetsansvarig granskar alt-text, kontrast och datatabell inför webbpublicering (`tillganglighetsgranskning`).

## Referensfiler

- `references/metodik.md` – när kartor passar, kartyper, normalisering, klassindelningsmetoder, färg, teckenförklaring, projektion (SWEREF 99 TM, varför inte Web Mercator), små multiplar och flöden. Läs vid steg 3–5.
- `references/geodata-och-koder.md` – paketets geodata, kodregler för SCB och Kolada, kodändringar och jämförelser över tid, skyddade värden, DeSO och RegSO. Läs vid steg 2.
- `references/specifikation.md` – alla fält i kartspecifikationen med exempel. Läs vid steg 5.
- `references/kvalitetskriterier.md` – checklista för integritet, geografisk datakvalitet, design och tillgänglighet. Läs vid steg 6.
::: plattform m365
- `references/office-kartor.md` – fyllt kartdiagram i Excel, kartor i PowerPoint och vad Copilot kan och inte kan. Läs när användaren arbetar i Excel eller PowerPoint.
:::
- `scripts/kodmatchning.py`, `scripts/klassindelning.py`, `scripts/karta.py`, `scripts/kartgranskning.py` – skripten (endast standardbiblioteket; matplotlib för PNG/PDF, openpyxl eller pandas för Excel).
- `assets/geodata/kommuner.json`, `assets/geodata/lan.json`, `assets/geodata/omradeskoder.csv`, `assets/geodata/kodandringar.csv` – gränser, koder med etikettpunkter och kodändringar (SCB, CC0).
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

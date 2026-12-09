---
name: kartvisualisering
description: Gör tematiska kartor över Sveriges kommuner och län för offentlig sektor – koropletkartor, små multiplar över år, proportionella symboler, flödeskartor (pendling, flyttningar) och interaktiva HTML-kartor – med SCB:s gränser i SWEREF 99 TM. Matchar användarens tabell mot kommun- och länskoder (även Kolada-id, tappade nollor, gamla koder och namnvarianter), väljer klassindelning (kvantiler, Jenks, lika intervall, divergerande runt riket), färgskala och teckenförklaring, hanterar saknade och sekretessmarkerade värden och granskar kartans integritet. Används när någon vill "visa på en karta", "göra en kommunkarta", "karta över länen", "koroplet", "jämföra kommuner geografiskt", "kartan till nämnden" eller undrar hur Kolada- eller SCB-data ska visas per kommun. Hittar aldrig på gränser, positioner eller värden.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Kartvisualisering

Produktionsskill för tematiska kartor över Sveriges 290 kommuner och 21 län: från användarens tabell till en granskad karta med rätt koder, klassindelning, färger, teckenförklaring, källa och projektion.

## När skillen passar – och inte

Passar när geografin själv bär budskapet: regionala mönster, skillnader mellan inland och storstad, grannkommuner, pendlingsströmmar, förändring över tid i hela landet.

Passar inte, eller bara som komplement:
- Rangordning eller exakta jämförelser mellan några få kommuner – ett stapeldiagram är bättre (`statistikvisualisering`). Med 21 län ritar skriptet ett rangordnat stapeldiagram bredvid kartan.
- Själva analysen av data (`statistisk-analys`, `nyckeltalsanalys`, `kommunanalys`).
- Att hitta rätt datakälla (`svenska-datakallor`) eller att bedöma om små tal röjer enskilda (`rojanderiskbedomning`).
- Detaljplaner, fastighetsgränser, adresser, mätning eller GIS-analys – gränserna är förenklade för tematisering. Hänvisa till kommunens GIS-funktion eller Lantmäteriet.
- Kartor på personnivå eller med punkter för enskilda hushåll, brukare eller ärenden – avböj och föreslå aggregerade områden.

## Grundregler

1. **Hitta aldrig på geografi eller siffror.** Gränser och etikettpunkter kommer bara från paketets geodata (SCB, Digitala gränser, CC0). Värden kommer bara från användarens underlag eller en angiven källa. Saknas data för ett område visas det som "Uppgift saknas" – aldrig som ett gissat värde.
2. **Koppla på kod, aldrig på namn.** Kör kodmatchningen först. Tvetydiga namn (Stockholm, Gotland, Jönköping, Uppsala som både kommun och län) och namn som bara liknar ett område rättas av användaren, inte av dig.
3. **Normalisera före koroplet.** Absoluta tal (antal invånare, ärenden, kronor) på färgade ytor speglar mest områdenas storlek. Använd andel, per 1 000 invånare eller förändring i procent – eller proportionella symboler för antal. Säg uttryckligen till om användaren ändå vill färglägga absoluta tal.
4. **Skyddat är inte saknat och inte noll.** Sekretessmarkerade värden ("..", Koladas "Privacy") får egen skraffering och egen post i teckenförklaringen, skilda från "Uppgift saknas". Små tal kan röja enskilda; se `rojanderiskbedomning`.
5. **Källa, gränser och projektion står i bilden.** Varje karta har källrad, "Gränser: SCB, Digitala gränser" och "SWEREF 99 TM (EPSG:3006)".

## Arbetsgång

Skala efter uppgiften. **Snabb:** en koroplet med standardval och kort motivering. **Standard:** alla steg. **Fördjupad:** jämförelse av klassindelningar, små multiplar eller flera kartyper, tillgänglig HTML-version och skriftlig metodnot.

1. **Klargör budskap och mått.** Vad ska kartan visa och för vem? Vilken nivå (kommun eller län), vilket år, vilket mått (andel, kvot, förändring, antal)? Behöver mottagaren exakta värden – lägg då till tabell eller stapeldiagram.
2. **Matcha koderna.** Kör `scripts/kodmatchning.py` på användarens fil och redovisa täckningen: matchade, omatchade, dubbletter och områden som saknas. Kontrollera tolkningarna (återställda nollor, Kolada-id 0001–0025 → län 01–25, riket 0000/00, Heby 1917 → 0331). Läs `references/geodata-och-koder.md` vid tidsserier, Kolada/SCB-blandning eller DeSO/RegSO.
3. **Välj kartyp.** Se metodvalstabellen nedan och `references/metodik.md`.
4. **Välj klassindelning och färger.** Kör gärna `scripts/klassindelning.py --jamfor` och välj efter syfte, inte efter vad som ser dramatiskt ut. Sekventiell skala för värden med en riktning, divergerande runt ett meningsfullt referensvärde (riket, målvärde, noll). Högst 7 klasser, oftast 4–6.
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

**Utan kodkörning** (nivå 2): rita ingen karta och beskriv inga gränser eller lägen. Leverera i stället kodmatchningsplan, föreslagen klassindelning med gränser beräknade på de värden användaren gett (visa räkningen), färgval med hexkoder, teckenförklaringens text, källrad och en tabell sorterad efter klass – samt en färdig specifikation som kan köras senare. Säg tydligt att ingen karta har ritats.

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
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer, gäller alltid.

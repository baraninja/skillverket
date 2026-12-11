---
name: deso-regso-kartor
description: Gör kartor och analyser inom en kommun på SCB:s statistikområden DeSO (demografiska statistikområden) och RegSO (regionala statistikområden), 2025 års indelning – för att visa skillnader mellan stadsdelar och bostadsområden i befolkning, utbildning, inkomst, sysselsättning, boende, skola och omsorg. Extraherar och förenklar kommunens områden ur SCB:s öppna GeoPackage, tolkar och matchar DeSO- och RegSO-koder (versionssuffix, tappade nollor, 2018 mot 2025), ritar koroplet med inzoomning på centralorten eller numrerad översiktskarta med register, och prövar små tal mot organisationens röjanderegel. Används när någon säger "karta per DeSO", "skillnader inom kommunen", "segregation", "socioekonomiska skillnader mellan områden", "RegSO-karta", "stadsdelskarta" eller "statistikområden". Hittar aldrig på gränser eller värden.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Kartor på DeSO och RegSO

Produktionsskill för kartor inom en kommun på SCB:s statistikområden: från SCB:s öppna gränser och en tabell per område till en granskad karta med rätt version, klassindelning, röjandeskydd, källa och metodnot.

## När skillen passar – och inte

Passar när skillnader *inom* kommunen är budskapet: socioekonomiska mönster, utbildningsnivå, låg ekonomisk standard, åldersstruktur, boendeform, underlag för områdesutveckling, skolplanering eller trygghetsarbete.

Passar inte, eller bara som komplement:
- Jämförelser mellan kommuner eller län – `kartvisualisering`.
- Avstånd och restid till service – `tillganglighetskartor` (som kan använda samma områdesextrakt för befolkningen).
- Själva analysen eller tolkningen av orsaker – `statistisk-analys`, `kommunanalys`.
- Formell röjandekontroll inför publicering – `rojanderiskbedomning` (skillen tillämpar bara den regel som organisationen anger).
- Fastighetsgränser, detaljplaner eller punktdata om enskilda hushåll, elever eller brukare – avböj och föreslå aggregerade områden.

## Grundregler

1. **Hitta aldrig på gränser eller värden.** Gränser kommer från SCB:s DeSO/RegSO-filer (CC0) via `scripts/deso_extrakt.py`; värden från användarens underlag eller en namngiven tabell. Område utan värde visas som "Uppgift saknas".
2. **Rätt version.** Statistik från och med referensår 2024/2025 redovisas på DeSO 2025/RegSO 2025. I SCB:s statistikdatabas har sådana koder suffixet `_DeSO2025`/`_RegSO2025`; koder *utan* suffix i samma tabell avser den äldre indelningen (DeSO 2018/RegSO 2020) – samma kodsträng kan betyda olika geografi. Blanda aldrig versioner i en karta; använd SCB:s kopplingstabeller för jämförelser över tid.
3. **Normalisera.** DeSO har i de flesta fall 700–3 000 invånare men varierar i yta. Visa andelar, per invånare eller förändring – inte absoluta tal på färgade ytor.
4. **Små tal skyddas.** SCB:s egna tabeller är redan skyddade (sekretessmarkering eller från referensår 2025 slumpmässigt brus, CKM). Kommunens egna data per område (t.ex. brukare, elever, ärenden) ska prövas mot organisationens röjanderegel innan kartan sprids – se `references/rojande-sma-omraden.md`.
5. **Undvik stigmatisering.** Rubriken beskriver mönstret, inte människorna. Skriv "andelen med eftergymnasial utbildning är lägre i …", inte värdeladdade områdesomdömen. Visa gärna flera mått och påpeka att DeSO-gränser inte är stadsdelar som invånarna själva använder.
6. **Källa, version, projektion i bilden.** Tabell-id, år, hämtdatum, "Gränser: SCB, DeSO 2025" och "SWEREF 99 TM".

## Arbetsgång

Skala efter uppgiften. **Snabb:** en koroplet med standardval. **Standard:** alla steg. **Fördjupad:** flera mått, RegSO och DeSO sida vid sida, HTML med datatabell, metodnot och röjandedokumentation.

1. **Klargör kommun, mått, år, datakälla, budskap och nivå.** Fråga efter det som saknas – särskilt vilket referensår kartan ska avse, eftersom det avgör indelningsversion och om CKM-brus gäller – men ge förval i samma svar. DeSO för detaljerade mönster; RegSO när DeSO-värdena blir osäkra eller skyddade, eller när mottagaren behöver namngivna områden. Läs `references/metodik.md`.
2. **Hämta geometrin.** Användaren laddar ned DeSO_2025.gpkg (ca 42 MB) och vid behov RegSO_2025.gpkg från SCB (länkar i `references/metodik.md`). Kör extraktet för kommunen och redovisa antal områden, förenklingen (tolerans och att topologin bevaras) och filstorleken (normalt 50–200 kB). Har du inte kört det: säg vad användaren ska kontrollera i utdata.
3. **Hämta och matcha data.** Tabeller per DeSO/RegSO finns i SCB:s statistikdatabas (t.ex. TAB6574 folkmängd, TAB6534 utbildningsnivå, TAB6685 ekonomisk standard, TAB6680 arbetsmarknadsstatus). Kör `scripts/deso_koder.py` mot extraktet och redovisa matchade, omatchade, versionsfel och områden utan data.
4. **Beräkna måttet** med täljare och nämnare synliga i specifikationen (`taljare`, `bas`) så att röjanderegeln och granskningen kan prövas.
5. **Skriv specifikationen och rita.** Fälten finns i `references/specifikation.md`. Välj klassindelning efter syfte (kvantiler för rangordning inom kommunen, manuella gränser för jämförelse över tid eller mot mål, divergerande runt kommunens värde).
6. **Granska.** Läs skriptets granskning (FEL, VARNING, OK) och åtgärda alla FEL. Granska bilden mot `references/kvalitetskriterier.md`.
7. **Leverera** karta, metodnot och vid behov datatabell. Skriv metodnoten som färdig text med platshållare för det som ännu inte är känt – inte som en lista över vad den ska innehålla.

::: plattform cli
### Skripten i CLI-miljöer

```bash
python scripts/deso_extrakt.py DeSO_2025.gpkg --kommun 0380 --regso RegSO_2025.gpkg --out deso.json
python scripts/deso_extrakt.py RegSO_2025.gpkg --kommun 0380 --out regso.json
python scripts/deso_koder.py tabell.csv --extrakt deso.json --rapport matchning.md
python scripts/deso_karta.py spec.json --out karta.svg      # vektor
python scripts/deso_karta.py spec.json --out karta.html     # interaktiv med datatabell
python scripts/deso_karta.py spec.json --out karta.png      # matplotlib
```

Extraktet förenklas topologibevarande (grannar delar gränser exakt, inga glipor) och kontrolleras mot självkorsningar. Rendera alltid resultatet till PNG (t.ex. Chrome `--headless --screenshot`) och titta på det: etiketter, inzoomning, teckenförklaring och att ljusaste klassen skiljer sig från omgivande kommuner.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** skripten kräver bara Pythons standardbibliotek (PNG via matplotlib). Ladda upp ett färdigt områdesextrakt (JSON) och tabellen, och rita med `python scripts/deso_karta.py spec.json --out karta.png`. GeoPackagen på 42 MB är ofta för stor att ladda upp; gör då extraktet i en CLI-miljö eller exportera kommunens DeSO som GeoJSON ur QGIS och kör `scripts/deso_extrakt.py` på den.
- **Excel och PowerPoint:** se `references/office-deso.md`. Excels kartdiagram känner inte igen DeSO eller RegSO – använd skriptkartan som bild.
:::

## Utan verktyg

Rita ingen karta och beskriv inga gränser eller lägen. Leverera i stället: vilken SCB-tabell och vilka koder (med suffix) som ska hämtas, en kodkontroll av det användaren klistrat in (version, tappade nollor, kommunkod i koden), måttets beräkning med täljare och nämnare, klassgränser beräknade på de givna värdena (visa räkningen), förslag på röjandeprövning, färgval med hexkoder, teckenförklaringens text, källrad, alt-text, metodnot som färdig text och en färdig specifikation som kan köras senare. Säg tydligt att ingen karta har ritats.

## Metodval

| Situation | Val |
|---|---|
| Andel, kvot eller per invånare per DeSO | Koroplet, sekventiell skala, kvantiler eller Jenks, inzoomning på centralorten |
| Avvikelse från kommunens värde | Divergerande klasser runt `referens.varde` |
| Många skyddade eller osäkra DeSO-värden | Byt till RegSO eller slå ihop år |
| Mottagaren behöver orientering och namn | Översiktskarta (`typ: oversikt`) på RegSO med register |
| Kommunens egna verksamhetsdata per område | Aggregera till DeSO/RegSO, pröva röjanderegeln, visa undertryckta värden skrafferade |
| Jämförelse 2018–2025 | Koppla DeSO 2018 → 2025 med SCB:s kopplingstabell först; jämför bara oförändrade områden |
| Segregationsmått för hela kommunen | Beräkna t.ex. olikhetsindex på områdesdata (se `references/metodik.md`) och visa kartan som komplement |

## Leverans

- Karta med rubrik som beskriver mönstret, underrubrik med mått, population, år och enhet, teckenförklaring med antal områden per klass, poster för saknade och skyddade/undertryckta värden, kommunens referensvärde, högsta och lägsta områden, källa, gränsversion och projektion.
- Metodnot: tabell och beräkning, version, matchning, klassindelning, röjandeprövning och regel, CKM-not, begränsningar (DeSO omfattar även vatten ut till territorialgränsen; personer utan känd adress är fördelade på centralorten).
- Alt-text (inbyggd i SVG och HTML) och datatabell (HTML eller CSV).

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: alla områden i extraktet ritade, inga koder från annan version, klasserna täcker omfånget, saknade och skyddade värden syns och förklaras, röjanderegeln prövad för egna data, källa och version i bilden, inga värdeladdade områdesomdömen.

## Mänsklig granskning

- Dataägaren bekräftar mått, år, population och version.
- Statistiker eller analytiker granskar klassindelning, normalisering och tolkning innan kartan används i beslutsunderlag.
- Den som ansvarar för röjandekontroll (ofta statistikansvarig eller dataskyddsombud) godkänner regeln och utfallet för egna data – se `rojanderiskbedomning`.
- Kommunikatör granskar formuleringar om områden och invånare, och tillgänglighet inför webbpublicering (`tillganglighetsgranskning`).

## Samverkan

När uppdraget kombinerar flera analyser: säg vilken skill som gör vilken del, att de delar samma områdesextrakt, och nämn `rojanderiskbedomning` så snart egna verksamhetsdata eller sammankopplade tabeller per område kan ingå.

- `kartvisualisering` för kommun- och länskartor; samma klassindelningsmodul (`scripts/klassindelning.py`) används här.
- `tillganglighetskartor` läser samma områdesextrakt för befolkningsviktad täckning.
- `rojanderiskbedomning` för regeln och dokumentationen; `svenska-datakallor` för att hitta tabeller; `statistikvisualisering` när ett rangordnat diagram säger mer än kartan; `presentationsdesign` och `dokumentdesign` för att placera kartan i nämndunderlag.
- Människor: GIS-funktionen (egna områdesindelningar, exakta gränser), statistikansvarig, områdesutvecklare och kommunikatörer.

## Referensfiler

- `references/metodik.md` – DeSO och RegSO, versioner och koder, hämtning av geodata och tabeller, val av nivå, normalisering, klassindelning, segregationsmått, tolkningsrisker. Läs vid steg 1–4.
- `references/rojande-sma-omraden.md` – när värden ska undertryckas, regelns fält, differensröjande, koppling till `rojanderiskbedomning`. Läs när egna data eller små tal ingår.
- `references/specifikation.md` – extraktets format och alla fält i kartspecifikationen. Läs vid steg 2 och 5.
- `references/kvalitetskriterier.md` – checklista före leverans. Läs vid steg 6.
::: plattform m365
- `references/office-deso.md` – kartan i Excel, PowerPoint och Word med Copilot. Läs när användaren arbetar i en Office-app.
:::
- `scripts/deso_extrakt.py`, `scripts/deso_koder.py`, `scripts/deso_karta.py` – skillens skript; `scripts/skillverket_lokalkarta.py`, `scripts/klassindelning.py`, `scripts/skillverket_design.py` – delade moduler (kartmotor, klassindelning, design).
- `assets/geodata/kommuner.json`, `assets/geodata/omradeskoder.csv` – omgivande kommuner och kommunnamn (SCB, CC0).
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

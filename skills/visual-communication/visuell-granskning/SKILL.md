---
name: visuell-granskning
description: Visuell kvalitetsgranskning av presentationer, diagram, kartor, dokument, dashboards och infografik innan de lämnas ut. Kontrollerar layout och grid, typografi, textmängd, kontrast och färgblindhet, alt-text och läsordning, konsekvens och grafisk profil, statistisk korrekthet i diagram (trunkerade axlar, cirkeldiagram som inte summerar, saknad källa) och stämmer av siffror mot källunderlaget. Kör skript på pptx- och SVG-filer, renderar förhandsvisningar och tittar på dem, och levererar prioriterade fynd (kritiskt, viktigt, förbättring) med bild- och elementhänvisning, konkret åtgärd och en JSON-rapport. Används när någon säger "granska presentationen", "kolla diagrammen innan nämnden", "är bilderna tillgängliga", "stämmer siffrorna i bildspelet", "följer det vår grafiska profil" eller "gör en sista kontroll innan publicering".
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Visuell kvalitetsgranskning

Hittar det som gör visuellt material svårt att läsa, otillgängligt eller vilseledande – och säger exakt var felet sitter och hur det rättas.

## När skillen passar

- Sista kontroll av en presentation, ett diagrampaket, en karta, en dashboard eller en infografik före nämnd, ledningsgrupp eller publicering.
- När ett AI-genererat eller snabbt ihopsatt bildspel ska kvalitetssäkras.
- När någon vill veta om materialet följer den grafiska profilen och är konsekvent.
- När siffrorna i materialet ska stämmas av mot underlaget.

**Inte för:**
- Formell tillgänglighetsgranskning mot WCAG/EN 301 549 inför webbpublicering, med tillgänglighetsredogörelse – använd `tillganglighetsgranskning` (den här skillen gör en visuell förkontroll och hänvisar dit).
- Att välja och utforma diagram från början – `statistikvisualisering` och `avancerade-diagram`.
- Djup faktagranskning av påståenden mot förstahandskällor – `faktagranskning`.
- Röjandekontroll av små tal – `rojanderiskbedomning`.
- Att göra om presentationen – `presentationsforbattring` (efter granskningen) eller `presentationsdesign`.

**Ber användaren om något utanför syftet** – till exempel att skapa en ny presentation, ett diagram eller en text: säg kort att den här skillen granskar färdigt material, peka på skillen som gör jobbet (`presentationsdesign`, `statistikvisualisering`, `kartvisualisering`, `dokumentdesign`) och erbjud att granska materialet när det finns. Börja inte producera materialet här.

## Grundregler

1. **Säg hur varje fynd är kontrollerat.** Skilj på (a) skriptkontroll som faktiskt körts, (b) visuell inspektion av en rendering du har sett och (c) bedömning utan att ha sett materialet. Påstå aldrig att ett skript körts eller att en bild granskats om det inte har gjorts i sessionen.
2. **Förhandsvisningen är approximativ.** `pptx_forhandsvisning.py` ritar om bilderna med webbläsarens typsnitt – radbrytning och exakt placering kan skilja sig från PowerPoint. Bekräfta fynd som bara syns i förhandsvisningen med skriptens mätvärden eller be användaren kontrollera i PowerPoint. Säger skriptet att något inte ryms men det ser rätt ut i PowerPoint: PowerPoint har företräde för den exakta renderingen, men kontrollera marginalen – text som ligger nära kanten kan brytas annorlunda på en annan dator, med ett annat typsnitt eller i PDF. Har det marginal: avfärda fyndet och skriv varför. Saknas marginal: behåll fyndet som förbättring och föreslå kortare text eller större ruta.
3. **Hitta aldrig på siffror eller rätta värden.** Säg att en siffra avviker från underlaget och vad underlaget säger. Utan underlag: lista siffrorna som okontrollerade, gissa inte. **Olika värden för samma sak** (i bilderna eller mot underlaget) är ett kritiskt fynd. Välj aldrig ett av värdena som rätt eller som "utgångspunkt" – lista alla värden med plats, ange möjliga orsaker (olika tidpunkt eller period, olika definition eller avgränsning, preliminära och slutliga uppgifter, skrivfel) och be användaren kontrollera mot förstahandskällan. Rekommendera ett och samma värde överallt, med period och källa.
4. **Varje fynd har plats och åtgärd.** Bild/sida, element och en konkret åtgärd ("mörka texten till #595959", inte "förbättra kontrasten").
5. **Krav och rekommendationer hålls isär.** WCAG 2.2 AA är krav för offentlig sektor vid digital publicering (DOS-lagen). Gränser som "högst 6 punkter per bild" är Skillverkets rekommendationer – skriv det.
6. **Ändra inte materialet i tysthet.** Föreslå ändringar. Gör ändringar bara på begäran och granska igen efteråt.

## Prioritering

| Prioritet | Innebörd | Exempel |
|---|---|---|
| **Kritiskt** | Fel, oläsligt eller vilseledande – måste rättas före användning | Siffra som avviker från källan, trunkerad axel i stapeldiagram, kontrast under 3:1, överlappande text, andelar som inte summerar |
| **Viktigt** | Brister mot krav eller tydlig kvalitetsbrist | Saknad alt-text eller rubrik, kontrast under AA, text under 12 pt, källa saknas, färger som förväxlas vid nedsatt färgseende |
| **Förbättring** | Rekommendation som höjer kvaliteten | Nästan-linjerade kanter, för många typsnitt, versaler, lång radlängd, läsordning, rubrik som hoppar |

## Arbetsgång

Skala efter uppgiften: **enstaka fråga** (en färg, ett diagram, en siffra – svara direkt med besked, värde, krav och åtgärd i några meningar, utan fyndtabell), **snabb** (skriptkörning och de viktigaste fynden), **standard** (alla steg) eller **fördjupad** (också sifferavstämning mot källor, profilkontroll och omgranskning efter åtgärd).

**Kontrast utan skript.** Krav (WCAG 2.2 1.4.3): normal text 4,5:1, stor text (minst 18 pt, eller 14 pt fet) 3:1. Vanliga gråtoner mot vitt: #595959 7,0:1 · #666666 5,7:1 · #767676 4,5:1 (ljusaste godkända för normal text) · #777777 4,48:1 (underkänd) · #808080 3,9:1 · #888888 3,5:1 · #999999 2,8:1 · #BBBBBB 1,9:1. Andra färgpar: räkna ut relativ luminans för hand och ange värdet som ungefärligt, eller ge kommandot till `scripts/kontrast.py`.

### 1. Klargör underlaget

Fråga efter (eller anta och säg): materialtyp och fil, mottagare och kanal (möte, webb, tryck), om det ska publiceras digitalt (då gäller WCAG 2.2 AA), grafisk profil (JSON eller beskrivning) och källunderlag för siffrorna (tabell, CSV, rapport). Saknas filen: be om den eller granska utifrån beskrivning och skärmbilder och säg vad som inte gick att kontrollera.

### 2. Kör de automatiska kontrollerna

::: plattform cli
Skripten ligger i `scripts/` och gör inga nätverksanrop.

```bash
python scripts/granska_pptx.py deck.pptx --json granskning.json --md granskning.md \
    --html granskning.html --forhandsvisning forhandsvisning/ --png [--profil profil.json] [--kalla underlag.csv]
python scripts/granska_svg.py diagram.svg --json svg.json --html svg.html [--palett "#0072B2,#E69F00"]
python scripts/siffror.py rapport.docx --kalla underlag.csv --json siffror.json
python scripts/kontrast.py "#777777:#FFFFFF" --palett "#D62728,#2CA02C,#1F77B4"
```
:::

::: plattform m365
Kör skripten i kodmiljön (Copilot Chat, agent eller Cowork) – de använder bara python-pptx, python-docx och standardbiblioteket. Ladda upp filen och kör:

```bash
python scripts/granska_pptx.py deck.pptx --json granskning.json --md granskning.md [--kalla underlag.csv]
python scripts/granska_svg.py diagram.svg --json svg.json --md svg.md
python scripts/siffror.py rapport.docx --kalla underlag.csv
python scripts/kontrast.py "#777777:#FFFFFF" --palett "#D62728,#2CA02C,#1F77B4"
```

Det finns ingen webbläsare för rendering i sandlådan. Gör därför de strukturella kontrollerna med skripten och be användaren om skärmbilder (eller exportera bilderna i PowerPoint) för det visuella helhetsintrycket. Säg tydligt att ingen rendering har granskats.
:::

Vad skripten kontrollerar och deras begränsningar: `references/skript.md`.

::: plattform cli
### 3. Rendera, titta och iterera

1. Rendera: `python scripts/pptx_forhandsvisning.py deck.pptx --out forhandsvisning/ --png` (eller `--forhandsvisning` i `granska_pptx.py`). SVG/HTML renderas till PNG med headless Chrome.
2. **Titta på varje PNG** (öppna bilderna). Leta efter det skripten inte ser: visuell hierarki, om budskapet framgår, trängsel, obalans, bildspråk, om diagrammet besvarar rubriken, om färgerna fungerar ihop.
3. Jämför med skriptfynden: bekräfta, avfärda (motivera) eller komplettera.
4. Har du fått i uppdrag att åtgärda: ändra, rendera igen och titta igen tills de kritiska och viktiga fynden är lösta. Redovisa vad som ändrats.
:::

::: plattform m365
### 3. Titta på materialet

Sandlådan kan inte rendera. Be om skärmbilder (eller PDF-export) för helhetsintrycket och granska dem enligt avsnittet Utan kodkörning nedan. I PowerPoint-appen körs inga skript – arbeta som i stycket om PowerPoint i samma avsnitt.
:::

### Utan kodkörning – granska ändå, bild för bild

Gäller när du inte själv kan köra skript i sessionen (även om användaren säger att kodkörning finns) och i PowerPoint-appen. Säg en gång vad som inte har körts, och leverera sedan granskningen av det du har:

- **Textutdrag ur filen** (former med position, storlek, typsnitt, färg, alt-text, diagramdata): gå igenom varje bild mot checklistan för materialtypen. Utdraget räcker för att kontrollera rubrik (platshållare eller fristående textruta), läsordning (formernas ordning), textmängd (räkna ord), teckenstorlek, typsnitt per bild, kontrast (färgen mot bakgrunden, se tabellen ovan), former utanför bildytan (x + bredd mot bildformatet), överlapp (jämför koordinaterna), alt-text, malltext och diagramdata (axel, andelar som ska summera till 100 %, samma tal på flera bilder). Märk fynden "kontrollerat i utdraget". Kontrast när färgen ärvs från mallen (None) och allt som kräver att bilden ses – hierarki, trängsel, bildspråk – märks "inte kontrollerat".
- **Skärmbilder:** visuell inspektion av det som syns, men mät inte – ange kontrast som uppskattning.
- **Bara beskrivning:** bedöm det beskrivna mot checklistan och märk varje fynd som bedömning.
- **Copilot i PowerPoint:** be användaren köra den inbyggda **@Review Presentation** och PowerPoints tillgänglighetskontroll (Granska > Kontrollera tillgänglighet) och klistra in resultatet. Gå sedan igenom presentationens checklista bild för bild tillsammans med användaren: rubrik i rubrikfältet, textmängd och minst 18 pt, kontrast, alt-text, läsordning i markeringsfönstret, färg som enda bärare, källa på bilder med siffror. Ge en konkret åtgärd per brist. Skript körs inte i appen – mätbara värden (kontrast, siffror mot underlag) tas fram med skripten i Copilot Chat eller Cowork.
- **Avsluta med kommandona** som gör de mätbara kontrollerna på användarens filer (se steg 2), med filnamnen ifyllda, och säg vad de skulle tillföra.

### 4. Granska manuellt enligt checklistan för materialtypen

Använd checklistan som passar och gå igenom den systematiskt. Checklistorna har konkreta kriterier och källor:

| Material | Checklista | Kärnpunkter |
|---|---|---|
| Presentation (pptx, webbpresentation) | `references/checklista-presentation.md` | Budskapsrubrik i rubrikfältet, textmängd, brödtext minst 18 pt och inget under 12 pt, kontrast, alt-text, läsordning, överlapp och former utanför bilden, malltext, källa på bilder med siffror |
| Diagram och tabeller | `references/checklista-diagram.md` | Rätt diagramtyp, stapelaxel från noll, andelar som summerar, etiketter och enhet, färg inte enda bärare, källa och period |
| Karta | `references/checklista-karta.md` | Normaliserade värden (inte absoluta tal), klassindelning och klassgränser, skyddade och saknade värden med egen symbol (aldrig lägsta klass), teckenförklaring, källa för data och gränser |
| Dokument och rapport (docx, pdf) | `references/checklista-dokument.md` | Rubrikformat i logisk ordning, titel och språk, tabeller med rubrikrad, figurer med nummer, alt-text och källa, samma siffror i text, tabell och figur, taggad PDF |
| Dashboard | `references/checklista-dashboard.md` | Viktigaste nyckeltalen först, uppdateringsdatum och period, synliga filter, konsistenta siffror, saknade värden inte som noll, tangentbord och zoom |
| Infografik och visuell sammanfattning | `references/checklista-infografik.md` | Ett huvudbudskap, källa för varje siffra, proportionella ikoner och ytor, kontrast, textversion av hela innehållet |

Fördjupning: diagramprinciper i `statistikvisualisering`, tillgänglighetskriterier i `tillganglighetsgranskning`, kartspecifika kontroller (klassindelning, projektion, skyddade värden) i `kartvisualisering`.

### 5. Stäm av siffror och påståenden

- Lista alla siffror med plats och sammanhang (`siffror.py` eller sifferlistan i `granska_pptx.py`).
- Med källunderlag: jämför och rapportera *avviker* som kritiskt och *saknar motsvarighet* som viktigt.
- Kontrollera inre konsistens: summor i tabeller, andelar som ska bli 100 %, samma tal på flera bilder, procent kontra procentenheter, period och enhet i rubrik och axel.
- Siffror eller påståenden utan källa: viktigt fynd (kritiskt om det inte går att belägga före publicering). Säg vad som behöver spåras – undersökning eller register, utgivare, år, population och urval, frågans formulering – och hänvisa till `faktagranskning` för att spåra påståendet till förstahandskällan. Föreslå aldrig en källa du inte har sett.
- Små tal om personer (t.ex. färre än tio i en cell): flagga och hänvisa till `rojanderiskbedomning`.

### 6. Prioritera och rapportera

Slå ihop skriptfynd och egna fynd, ta bort dubbletter och falska larm (motivera), och sortera efter prioritet och bild.

## Samverkan med andra skills

- **Material från `kartvisualisering`:** granska kartan mot kartchecklistan (normalisering, klassindelning, skyddade och saknade värden, teckenförklaring, källa) och använd kartskillens egen integritetskontroll `kartgranskning.py` (karta.svg, karta.html eller spec.json) tillsammans med `scripts/granska_svg.py` (textstorlek, överlapp, kontrast, palett med `--palett`). Ligger kartan bredvid diagram: kontrollera att samma mått har samma färgskala, klassgränser, period, enhet och källa i karta och diagram, och att siffrorna stämmer mellan dem.
- **Diagram från `statistikvisualisering` eller `avancerade-diagram`:** `scripts/granska_svg.py` på SVG-filerna och diagramchecklistan.
- **Presentationer:** åtgärderna görs i `presentationsforbattring` (befintlig fil) eller `presentationsdesign` (ombyggnad). Granska igen efteråt.
- **Webbpublicering:** WCAG 2.2 AA gäller enligt DOS-lagen. Den här granskningen är en förkontroll; formell granskning görs med `tillganglighetsgranskning`.
- **Påståenden utan källa:** `faktagranskning`. **Små tal om personer:** `rojanderiskbedomning`.

## Leverans

1. **Sammanfattning** (3–5 meningar): helhetsbedömning, antal fynd per prioritet och de tre viktigaste åtgärderna.
2. **Fyndtabell** i prioritetsordning: id, prioritet, bild/sida, element, problem, åtgärd, kriterium/källa, hur kontrollerat (skript/visuellt/bedömning).
3. **Sifferavstämning**: stämmer, avviker, saknas, utan källa.
4. **JSON-rapport** (fältet `fynd` med samma struktur som skripten skriver, se `references/skript.md`) när filer granskats.
5. **Vad som inte kontrollerats** och vad som kräver människa (t.ex. test med skärmläsare).

Skriv på svenska, kort och konkret. Hänvisa till bild och element så att fynden går att hitta i filen.

## Kvalitetskontroll före leverans

- [ ] Varje fynd har plats, åtgärd och prioritet; kritiska fynd är verkligen kritiska.
- [ ] Det framgår vilka fynd som kommer från skript, från visuell inspektion och från bedömning.
- [ ] Inga siffror eller rätta värden är påhittade; avvikelser anger underlagets värde och källa.
- [ ] Krav (WCAG 2.2) och rekommendationer är åtskilda.
- [ ] Förhandsvisningen är märkt som approximativ där den används.
- [ ] Falska larm från skripten är avfärdade med motivering, inte bara borttagna.

## Mänsklig granskning

- **Avsändaren/ansvarig handläggare** bedömer om budskap och prioriteringar stämmer och fattar beslut om ändringar.
- **Kommunikatör eller ansvarig för grafisk profil** godkänner avvikelser från profilen.
- **Tillgänglighetsansvarig** gör formell kontroll och test med hjälpmedel före webbpublicering (`tillganglighetsgranskning`).
- **Statistikansvarig** granskar sifferavvikelser och röjanderisk innan publicering.

## Referensfiler

- `references/skript.md` – vad skripten kontrollerar, flaggor, JSON-format, gränsvärden och kända begränsningar. Läs innan du tolkar skriptresultat.
- `references/checklista-presentation.md` – presentationer: struktur, layout, typografi, tillgänglighet, PowerPoint-specifikt.
- `references/checklista-diagram.md` – diagram och tabeller: diagramval, axlar, färg, etiketter, källa, osäkerhet.
- `references/checklista-karta.md` – tematiska kartor: klassindelning, färgskala, normalisering, skyddade värden.
- `references/checklista-dokument.md` – rapporter och dokument: rubrikstruktur, tabeller, figurer, PDF.
- `references/checklista-dashboard.md` – dashboards: hierarki, filter, uppdatering, tillgänglighet, test.
- `references/checklista-infografik.md` – infografik: budskap, proportioner, ikoner, källor, alternativ text.

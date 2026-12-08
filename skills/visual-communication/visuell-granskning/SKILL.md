---
name: visuell-granskning
description: Visuell kvalitetsgranskning av presentationer, diagram, kartor, dokument, dashboards och infografik innan de lämnas ut. Kontrollerar layout och grid, typografi, textmängd, kontrast och färgblindhet, alt-text och läsordning, konsekvens och grafisk profil, statistisk korrekthet i diagram (trunkerade axlar, cirkeldiagram som inte summerar, saknad källa) och stämmer av siffror mot källunderlaget. Kör skript på pptx- och SVG-filer, renderar förhandsvisningar och tittar på dem, och levererar prioriterade fynd (kritiskt, viktigt, förbättring) med bild- och elementhänvisning, konkret åtgärd och en JSON-rapport. Används när någon säger "granska presentationen", "kolla diagrammen innan nämnden", "är bilderna tillgängliga", "stämmer siffrorna i bildspelet", "följer det vår grafiska profil" eller "gör en sista kontroll innan publicering".
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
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

## Grundregler

1. **Säg hur varje fynd är kontrollerat.** Skilj på (a) skriptkontroll som faktiskt körts, (b) visuell inspektion av en rendering du har sett och (c) bedömning utan att ha sett materialet. Påstå aldrig att ett skript körts eller att en bild granskats om det inte har gjorts i sessionen.
2. **Förhandsvisningen är approximativ.** `pptx_forhandsvisning.py` ritar om bilderna med webbläsarens typsnitt – radbrytning och exakt placering kan skilja sig från PowerPoint. Bekräfta fynd som bara syns i förhandsvisningen med skriptens mätvärden eller be användaren kontrollera i PowerPoint.
3. **Hitta aldrig på siffror eller rätta värden.** Säg att en siffra avviker från underlaget och vad underlaget säger. Utan underlag: lista siffrorna som okontrollerade, gissa inte.
4. **Varje fynd har plats och åtgärd.** Bild/sida, element och en konkret åtgärd ("mörka texten till #595959", inte "förbättra kontrasten").
5. **Krav och rekommendationer hålls isär.** WCAG 2.2 AA är krav för offentlig sektor vid digital publicering (DOS-lagen). Gränser som "högst 6 punkter per bild" är AI-verkstadens rekommendationer – skriv det.
6. **Ändra inte materialet i tysthet.** Föreslå ändringar. Gör ändringar bara på begäran och granska igen efteråt.

## Prioritering

| Prioritet | Innebörd | Exempel |
|---|---|---|
| **Kritiskt** | Fel, oläsligt eller vilseledande – måste rättas före användning | Siffra som avviker från källan, trunkerad axel i stapeldiagram, kontrast under 3:1, överlappande text, andelar som inte summerar |
| **Viktigt** | Brister mot krav eller tydlig kvalitetsbrist | Saknad alt-text eller rubrik, kontrast under AA, text under 12 pt, källa saknas, färger som förväxlas vid nedsatt färgseende |
| **Förbättring** | Rekommendation som höjer kvaliteten | Nästan-linjerade kanter, för många typsnitt, versaler, lång radlängd, läsordning, rubrik som hoppar |

## Arbetsgång

Skala efter uppgiften: **snabb** (skriptkörning och de viktigaste fynden), **standard** (alla steg) eller **fördjupad** (också sifferavstämning mot källor, profilkontroll och omgranskning efter åtgärd).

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
### 3. Granska i PowerPoint (Copilot i PowerPoint)

I PowerPoint-appen styr skillen appens egna funktioner – skript körs inte där:
1. Be användaren köra den inbyggda granskningen **@Review Presentation** och klistra in eller sammanfatta resultatet.
2. Gå igenom bilderna med checklistan i `references/checklista-presentation.md` och be Copilot förklara eller åtgärda konkreta punkter (rubriker, textmängd, alt-text, kontrast).
3. Påminn om PowerPoints egen tillgänglighetskontroll (Granska › Kontrollera tillgänglighet) och läsordningsfönstret.
4. Behövs mätningar (kontrast, siffror mot underlag): hänvisa till skripten i Copilot Chat eller Cowork.
:::

### 4. Granska manuellt enligt checklistan för materialtypen

Använd checklistan som passar och gå igenom den systematiskt. Checklistorna har konkreta kriterier och källor:

| Material | Checklista |
|---|---|
| Presentation (pptx, webbpresentation) | `references/checklista-presentation.md` |
| Diagram och tabeller | `references/checklista-diagram.md` |
| Karta | `references/checklista-karta.md` |
| Dokument och rapport (docx, pdf) | `references/checklista-dokument.md` |
| Dashboard | `references/checklista-dashboard.md` |
| Infografik och visuell sammanfattning | `references/checklista-infografik.md` |

Fördjupning: diagramprinciper i `statistikvisualisering`, tillgänglighetskriterier i `tillganglighetsgranskning`, kartspecifika kontroller (klassindelning, projektion, skyddade värden) i `kartvisualisering`.

### 5. Stäm av siffror och påståenden

- Lista alla siffror med plats och sammanhang (`siffror.py` eller sifferlistan i `granska_pptx.py`).
- Med källunderlag: jämför och rapportera *avviker* som kritiskt och *saknar motsvarighet* som viktigt.
- Kontrollera inre konsistens: summor i tabeller, andelar som ska bli 100 %, samma tal på flera bilder, procent kontra procentenheter, period och enhet i rubrik och axel.
- Påståenden och citat som kräver källspårning: gör en översiktlig kontroll och hänvisa till `faktagranskning` för en fullständig granskning.
- Små tal om personer (t.ex. färre än tio i en cell): flagga och hänvisa till `rojanderiskbedomning`.

### 6. Prioritera och rapportera

Slå ihop skriptfynd och egna fynd, ta bort dubbletter och falska larm (motivera), och sortera efter prioritet och bild.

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

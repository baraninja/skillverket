---
name: infografik
description: Gör infografik och visuella sammanfattningar för offentlig sektor – statistik som infografik, whiteboard eller skiss till ren grafik, förklaringsmodeller, tidslinjer, jämförelser, processer, sammanfattningar på en sida, affischer, piktogram ("3 av 10"), ikoner och isometriska översikter. Bygger bilden från en JSON-specifikation i ett rutnät med 12 kolumner och levererar SVG och redigerbar PowerPoint (PPTX med riktiga former, alt-text och datatabeller i anteckningarna). Används när någon vill "göra en infografik", "visualisera siffrorna", "en snygg sammanfattning på en sida", "en affisch", "rita om whiteboarden", "en bild till sociala medier", "en tidslinje" eller "en förklaringsbild". Varje tal kommer från underlaget och källan står i bilden; generativa bilder används bara som dekor.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: sv
---

# Infografik

Produktionsskill för infografik, visuella sammanfattningar och illustrationer i offentlig sektor: från underlag och budskap till en granskad bild där varje tal går att spåra till källan.

## När skillen passar – och inte

Passar för ett tydligt budskap med få tal eller steg: statistik i korthet, "så fungerar det", tidslinjer, jämförelser, sammanfattningar av rapporter, affischer och bilder till webb, intranät, presentationer och sociala medier.

Passar inte, eller bara som komplement:
- Analys och exakta jämförelser av många värden – använd `statistikvisualisering` (diagram) eller `dashboarddesign`.
- Processkartor med simbanor, organisationsscheman, Gantt-scheman, intressentmatriser och systemdiagram – använd `visuella-diagram`.
- Kartor – använd `kartvisualisering`.
- Hela presentationer – använd `presentationsdesign`; hela rapporter – `dokumentdesign`.
- Fotorealistiska bilder eller bilder på verkliga personer – skillen ritar inte sådana.

## Grundregler

1. **Varje tal kommer från underlaget.** Skriptet ritar bara tal som står i specifikationen. Härledda tal (summor, andelar, förändring) dokumenteras i `berakningar` och i fotnoten. Saknas ett tal: fråga eller utelämna – hitta aldrig på det.
2. **Källan står i bilden.** Utgivare, tabell eller dokument och hämtdatum. Skriptet avbryter utan källa (utom `--utkast`, som märker bilden UTKAST).
3. **Ett budskap.** Rubriken är ett påstående. Högst 3–4 moduler på en 16:9-bild, 4–7 på en A4.
4. **Ärlig form.** Staplar från noll, piktogram avrundade med redovisad avrundning, isometri bara som illustration med utskrivna värden, inga ikoner skalade efter värde.
5. **Generativa bilder är dekor, aldrig fakta.** Inga AI-genererade diagram, kartor, tal eller texter som ska litas på. Se `references/bildgenerering.md`.
6. **Tillgänglig.** Kontrast enligt WCAG 2.2, färg aldrig ensam informationsbärare, alt-text och datatabell följer med.
7. **Inga personuppgifter** i bilden eller i underlag till externa tjänster. Citat anges med roll, inte namn på privatpersoner.

## Arbetsgång

Skala efter uppgiften. **Snabb:** en bild med standardval. **Standard:** alla steg. **Fördjupad:** flera format (A4 + 16:9 + kvadrat), skisser av två layouter att välja mellan, tillgänglighetsgranskning och lättläst version.

1. **Brief.** Budskap, mottagare, kanal, format, uttryck, grafisk profil och underlag. Använd `templates/infografikbrief.md` vid större uppdrag. Fråga hellre än att gissa om budskapet är oklart.
2. **Underlag till innehåll.** Välj de tal eller steg som bär budskapet och kontrollera varje tal mot källan. Från statistik, whiteboard, rapport eller anteckningar: följ `references/fran-underlag-till-infografik.md`. Vid foto av whiteboard: transkribera, visa och få bekräftat innan du bygger.
3. **Disposition.** Skissa läsordningen: rubrik → huvudelement → 2–4 stödmoduler → källa. Välj moduler efter fråga (tabellen nedan) och bredder i 12-kolumnsrutnätet.
4. **Specifikation.** Skriv JSON enligt `references/specifikation.md`. Rubrik som påstående, underrubrik med mått, område och period, källa och fotnot.
5. **Bygg och titta.** Kör skriptet, läs varningarna, rendera bilden och granska den visuellt. Åtgärda allt som överlappar, klipps eller är svårläst.
6. **Granska** mot kvalitetskontrollen nedan och `references/designprinciper.md`.
7. **Leverera** bild(er), alt-text, datatabell och en kort not om källor och beräkningar.

| Fråga | Modul |
|---|---|
| Hur mycket eller många? | `hero` (ett tal), `nyckeltal` (flera) |
| Hur stor andel? | `piktogram` för grova andelar, annars `stapel` |
| Hur har det förändrats? | `linje`, lodrät `stapel`, `isometrisk` för illustrativa översikter |
| Hur fördelar det sig? | vågrät `stapel`, sorterad |
| Vad skiljer två eller tre alternativ? | `jamforelse` |
| I vilken ordning? | `tidslinje` (datum), `process` (steg) |
| Vad säger någon? | `citat` |
| Förklaring eller fakta i punkter | `text` |

::: plattform cli
### Skriptet i CLI-miljöer

```bash
python scripts/bygg_infografik.py --exempel > spec.json          # startfil
python scripts/bygg_infografik.py --ikoner                       # ikonlista
python scripts/bygg_infografik.py spec.json --out infografik.svg --pptx infografik.pptx --beskrivning alt.md
```

Skriptet använder `scripts/skillverket_design.py` (uttryck, färger, kontrast, textbrytning, svenskt sifferformat) och `scripts/skillverket_ritning.py` (ritning till SVG och PPTX). SVG kräver bara standardbiblioteket; PPTX kräver `python-pptx`.

Rendera alltid SVG-filen till PNG och titta på den innan du lämnar över, till exempel med Chrome i headless-läge (`--headless --screenshot --window-size=…`). Kontrollera att inga texter överlappar eller klipps, att tal inte bryts och att läsordningen fungerar. Öppna PPTX-filen eller en förhandsvisning av den om den ska levereras.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/bygg_infografik.py` i kodmiljön med `--out infografik.pptx`. PowerPoint-filen har redigerbara former, alt-text per modul och datatabeller i anteckningarna. Skriv även `--beskrivning alt.md`. Filerna finns bara under sessionen – be användaren ladda ner dem eller spara dem i OneDrive.
- **Copilot i PowerPoint:** skillen kan inte köra skript i appen. Vägled Copilot steg för steg med former, ikoner, SmartArt och diagram enligt `references/powerpoint-copilot.md`, med talen inklistrade ordagrant, och kontrollera varje tal efteråt. Alternativt: bygg PPTX i Copilot Chat och öppna den i PowerPoint.
:::

**Utan kodkörning** (nivå 2): rita ingen bild och påstå inte att en fil har skapats. Leverera i stället disposition med läsordning, rubrik och underrubrik, varje modul med tal, enhet och etikett, källrad, alt-text, färgval med hexkoder och en färdig JSON-specifikation som kan köras senare – eller instruktioner för att bygga bilden i PowerPoint.

## Leverans

- Infografik som SVG (webb, tryck, vidare formgivning) och/eller PPTX (redigerbar i PowerPoint).
- Alt-text som säger budskapet och huvudtalen, och datatabell för webbpublicering.
- Not om källor, hämtdatum, beräkningar och avrundningar.
- Vid generativ dekor: prompt, verktyg och märkningen "AI-genererad illustration".

## Kvalitetskontroll

- [ ] Rubriken säger budskapet; underrubriken säger mått, område och period.
- [ ] Varje tal finns i underlaget eller i `berakningar`; inga tal är påhittade eller "ungefärliga" utan att det står.
- [ ] Svenskt sifferformat, inga tal brutna över rader, enheter utskrivna.
- [ ] Källa och hämtdatum i bilden.
- [ ] Inga varningar kvar från skriptet: överlapp, klippt text, låg kontrast, för mycket innehåll för formatet.
- [ ] Bilden renderad och granskad visuellt.
- [ ] Färg är inte enda informationsbärare; alt-text och datatabell finns.
- [ ] Piktogram och isometri används ärligt och med utskrivna värden.
- [ ] Inga personuppgifter, inga generativa bilder som bär fakta.

## Mänsklig granskning

- Den som äger underlaget bekräftar tal, definitioner och avrundningar.
- En kommunikatör granskar budskap, ton och grafisk profil innan publicering.
- Tillgänglighetsansvarig granskar alt-text, kontrast och alternativ text vid webbpublicering (`tillganglighetsgranskning`).
- Förklaringsmodeller om rättigheter, skyldigheter eller handläggning granskas av sakkunnig.

## Referensfiler

- `references/specifikation.md` – alla fält och modultyper i specifikationen. Läs vid steg 4.
- `references/designprinciper.md` – budskap, rutnät, typografi, färg, ikoner, ärliga tal, uttryck, format och tillgänglighet. Läs vid steg 3 och 6.
- `references/fran-underlag-till-infografik.md` – statistik, whiteboard, förklaringsmodell, sammanfattning, affisch och ofullständigt underlag. Läs vid steg 2.
- `references/bildgenerering.md` – generativa bilder som dekor, riktlinjer och promptmallar. Läs när användaren vill ha illustrationer.
- `references/powerpoint-copilot.md` – skriptvägen och instruktionsvägen i PowerPoint, promptmall och kontroller. Läs när användaren arbetar i Microsoft 365.
- `templates/infografikbrief.md` – brief för större uppdrag.
- `scripts/bygg_infografik.py`, `scripts/ikoner.py` – byggskriptet och det egna ikonbiblioteket (fria att använda, CC BY 4.0). `scripts/skillverket_design.py` och `scripts/skillverket_ritning.py` är gemensamma moduler.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

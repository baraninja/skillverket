---
name: visuella-diagram
description: Ritar processkartor med simbanor (BPMN-lite), flödesscheman, organisationsscheman, beslutsträd, makt/intresse-matriser, ekosystemkartor, kundresor, tjänstekartor (service blueprint), orsaksloopdiagram, Gantt-scheman och färdplaner med svenska datum och veckor, beroendenätverk och RACI-matriser för offentlig sektor. Räknar ut layouten automatiskt, drar kopplingar runt figurerna, kontrollerar överlapp och levererar SVG, redigerbar draw.io-fil, Mermaid-text och PowerPoint med riktiga former och kopplingslinjer. Används när någon vill "rita processen", "göra en processkarta med simbanor", "ett organisationsschema", "en tidplan som Gantt", "en färdplan", "en tjänstekarta", "kundresan som bild", "intressenterna i en matris", "ett beslutsträd" eller "en RACI". Kompletterar metodskillarna för processkartläggning, intressentanalys, rotorsaksanalys och projektplanering. Ritar bara det som finns i underlaget.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Visuella diagram

Produktionsskill för strukturdiagram i offentlig sektor: från en kartläggning, en tidplan eller en lista över roller till ett diagram med konsekvent visuellt språk, teckenförklaring och källa – och filer som går att arbeta vidare med.

## När skillen passar – och inte

Passar när innehållet redan finns (eller tas fram i samtalet) och ska bli ett tydligt, redigerbart diagram.

Arbetsdelning med metodskillarna – de tar fram innehållet, den här skillen ritar:
- `processkartlaggning` – kartlägga nuläge och börläge; här ritas simbanor och flöden.
- `intressentanalys` – identifiera och analysera intressenter; här ritas matris och ekosystemkarta.
- `rotorsaksanalys` – orsaker och samband; här ritas orsaksloopdiagram och beslutsträd.
- `projektplanering` – aktiviteter, tidplan och ansvar; här ritas Gantt, färdplan, beroenden och RACI.

Passar inte: diagram med kvantitativa data (`statistikvisualisering`), kartor (`kartvisualisering`), förklaringsbilder och affischer för allmänheten (`infografik`), full BPMN för processautomation (BPMN-verktyg).

## Grundregler

1. **Rita bara det som finns i underlaget.** Inga påhittade steg, roller, datum, samband eller placeringar. Luckor markeras eller frågas om.
2. **Underlag och läge i bilden.** Källa eller underlag med datum, och "nuläge", "förslag" eller "beslutat" i rubriken. Skriptet avbryter utan källa (utom `--utkast`).
3. **Ett visuellt språk.** Samma form betyder samma sak i alla diagram; teckenförklaringen visar det som används. Se `references/diagramval.md`.
4. **Läsbart och utan överlapp.** Skriptet kontrollerar överlapp och kopplingar genom figurer. Leverera inte med kvarstående varningar.
5. **Tillgängligt.** Färg aldrig ensam informationsbärare, kontrast enligt WCAG 2.2, textalternativ följer med.
6. **Roller, inte personer.** Inga personnamn i processer, RACI och organisationsscheman om de inte redan är offentliga och behövs.
7. **Matriser är inte rangordningar.** Makt/intresse-placering är ett stöd för kontaktplanering, inte ett mått på vems behov som räknas.

## Arbetsgång

Skala efter uppgiften. **Snabb:** ett diagram från en färdig lista. **Standard:** alla steg. **Fördjupad:** nuläge och förslag sida vid sida, uppdelning i delprocesser, flera exportformat och granskning med verksamheten.

1. **Klargör syfte och typ.** Vilken fråga ska diagrammet besvara, för vem, och i vilket sammanhang (workshop, beslutsunderlag, presentation, wiki)? Välj typ med `references/diagramval.md`.
2. **Samla och strukturera innehållet.** Steg, roller, beslut, datum eller relationer – från användarens underlag eller med `templates/processintervju.md`. Visa strukturen som lista och få den bekräftad om underlaget var otydligt.
3. **Skriv specifikationen** enligt `references/specifikation.md`. Verb först i aktiviteter, frågor i beslut, roller i simbanor.
4. **Rita och kontrollera.** Kör skriptet, läs kontrollresultatet, rendera och titta. Åtgärda överlapp, långa omvägar och svårlästa etiketter – ofta genom att korta texter, låsa `kolumn` för ett steg eller dela upp diagrammet.
5. **Exportera** till de format användaren behöver (`references/export-och-redigering.md`).
6. **Granska** mot `references/kvalitetskriterier.md` och leverera med textalternativ.

::: plattform cli
### Skriptet i CLI-miljöer

```bash
python scripts/diagram.py --exempel simbana > spec.json
python scripts/diagram.py spec.json --out diagram.svg --drawio diagram.drawio --mermaid diagram.mmd --pptx diagram.pptx
python scripts/diagram.py spec.json --pptx diagram.pptx --pptx-format exakt   # bild i diagrammets storlek
```

Layout och dragning finns i `scripts/dia_layout.py` (lagerlayout, träd, ortogonal dragning), diagramtyperna i `scripts/dia_typer.py`. Gemensamma moduler: `scripts/aiv_design.py` och `scripts/aiv_ritning.py`. SVG, draw.io och Mermaid kräver bara standardbiblioteket; PPTX kräver `python-pptx`.

Rendera alltid SVG-filen till PNG och titta på den innan du lämnar över, till exempel med Chrome i headless-läge. Kontrollera att kopplingarna är lätta att följa, att etiketter sitter vid rätt koppling och att inget klipps.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/diagram.py` i kodmiljön med `--pptx diagram.pptx` (former och kopplingslinjer som sitter fast i figurerna) och vid behov `--drawio diagram.drawio` och `--mermaid diagram.mmd`. Filerna finns bara under sessionen – be användaren ladda ner dem eller spara dem i OneDrive.
- **Copilot i PowerPoint:** skillen kan inte köra skript i appen. Enkla flöden, organisationsscheman och matriser kan byggas med SmartArt enligt `references/powerpoint-copilot.md`; simbanor, tjänstekartor och Gantt-scheman med beroenden byggs med skriptet i Copilot Chat och öppnas i PowerPoint.
:::

**Utan kodkörning** (nivå 2): rita ingen bild och påstå inte att en fil har skapats. Leverera i stället strukturen som tabell (steg, roll, typ, nästa steg, villkor), Mermaid-text där typen har en motsvarighet, en färdig JSON-specifikation och vid behov instruktioner för SmartArt i PowerPoint.

## Leverans

- Diagram som SVG och de redigerbara format som behövs: draw.io, PPTX, Mermaid.
- Textalternativ (steg och kopplingar som lista eller tabell) och alt-text.
- Not om underlag, avgränsningar, förenklingar och vad som återstår att utreda.
- För RACI och organisationsscheman: märkning som utkast tills de är beslutade.

## Kvalitetskontroll

- [ ] Allt i diagrammet finns i underlaget; luckor markerade.
- [ ] Rubrik med läge, källa med datum, teckenförklaring.
- [ ] Skriptets kontroll utan varningar; diagrammet renderat och granskat visuellt.
- [ ] Typspecifika krav uppfyllda (en start, beslut med etiketter, exakt ett A i RACI, polaritet på samband, datum som i underlaget).
- [ ] Inga personnamn; färg inte enda informationsbärare; textalternativ finns.

## Mänsklig granskning

- Processägaren eller verksamheten bekräftar att processkartan stämmer med hur arbetet faktiskt görs.
- Organisationsscheman och RACI granskas av den som beslutar om organisation och ansvar innan de sprids.
- Tidplaner och färdplaner stäms av med projektägaren; planerat och beslutat hålls isär.
- Orsakssamband prövas mot data innan de används som grund för beslut.

## Referensfiler

- `references/diagramval.md` – vilken typ för vilken fråga, gemensamt visuellt språk, BPMN-lite, svenska datum och ärliga diagram. Läs vid steg 1.
- `references/specifikation.md` – alla fält per diagramtyp och utdata. Läs vid steg 3.
- `references/export-och-redigering.md` – SVG, draw.io, PPTX och Mermaid: när vilket format och vad som går förlorat. Läs vid steg 5.
- `references/kvalitetskriterier.md` – checklista för innehåll, typspecifika krav, layout och tillgänglighet. Läs vid steg 6.
- `references/powerpoint-copilot.md` – skriptvägen, SmartArt i PowerPoint och Gantt i Excel. Läs när användaren arbetar i Microsoft 365.
- `templates/processintervju.md` – frågor för att samla underlag till simbanor och flöden.
- `scripts/diagram.py`, `scripts/dia_typer.py`, `scripts/dia_layout.py` – skripten. `scripts/aiv_design.py` och `scripts/aiv_ritning.py` är gemensamma moduler.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer, gäller alltid.

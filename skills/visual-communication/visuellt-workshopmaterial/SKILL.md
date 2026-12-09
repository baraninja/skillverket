---
name: visuellt-workshopmaterial
description: Producerar visuellt material för workshoppar och möten i offentlig sektor – arbetsblad och canvas i A3 eller A4 (intressentkarta, påverkan–intresse, kundresa med känslokurva, prioriteringsmatris nytta–insats, SWOT, retrospektiv, egna fyrfält), prickröstningstavlor med numrerade och slumpade alternativ, facilitatorsbilder med agenda och instruktioner, samt filer för digitala whiteboards. Levererar utskriftsfärdig PDF, SVG, redigerbar PowerPoint och draw.io. Används när någon vill "göra arbetsblad till workshoppen", "skriva ut en canvas i A3", "en intressentkarta att fylla i", "en tavla för prickröstning", "facilitatorsbilder", "en mall till Miro eller Whiteboard" eller "en kundresa vi kan fylla i tillsammans". Hur workshoppen läggs upp hör till metodskillen workshopdesign; den här skillen producerar materialet.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: sv
---

# Visuellt workshopmaterial

Produktionsskill: från en workshopplan till arbetsblad, tavlor och facilitatorsbilder som går att skriva ut, redigera och använda digitalt – med samma visuella språk genom hela workshoppen.

## När skillen passar – och inte

Passar när upplägget finns (eller tas fram i samtalet) och materialet ska bli tryckbart och redigerbart: arbetsblad för grupper, väggtavlor, prickröstning, instruktionsbilder och mallar för digitala whiteboards.

Arbetsdelning:
- `workshopdesign` – syfte, flöde, metodval, tidplan och facilitering. Börja där om upplägget saknas.
- `intressentanalys`, `prioriteringsmatris` – metoden bakom kartan och matrisen; här blir de tomma arbetsblad.
- `visuella-diagram` – ifyllda diagram efter workshoppen (makt/intresse-matris med placerade intressenter, kundresa med innehåll).
- `presentationsdesign` – hela presentationer utöver facilitatorsbilderna.
- `motessammanfattning` – dokumentationen efteråt.

Passar inte: att ta beslut åt gruppen, att fylla i arbetsbladen med påhittat innehåll eller att bygga proprietära whiteboardfiler (Miro, Mural) utan dokumenterat format.

## Grundregler

1. **Tomma ytor, inte påhittat innehåll.** Arbetsbladen innehåller frågor och struktur. Förifyll bara med det användaren har gett (till exempel alternativ till prickröstning).
2. **Rubriken är uppgiften.** Varje blad har en fråga eller uppgift som rubrik, en kort instruktion, tid och fält för grupp och datum.
3. **Stöd, inte beslut.** Matriser och prickröstning visar vad gruppen lutar åt. Skriptet skriver det på bladet; ta inte bort det.
4. **Läsbart på avstånd och utan färg.** Fälten har nummer och namn, inte bara färg. Text i minst 10 pt på A3, kontrast enligt WCAG 2.2.
5. **Roller, inte personer.** Inga personnamn eller personnummer i förifyllt material. Skriptet stoppar personnummer.
6. **Allmän handling.** Ifyllda arbetsblad och digitala tavlor hos en myndighet kan bli allmänna handlingar. Påminn om det när känsliga ämnen ska behandlas.

## Arbetsgång

Skala efter uppgiften. **Snabb:** ett blad av en standardtyp. **Standard:** alla blad till en workshop plus facilitatorsbilder. **Fördjupad:** fysisk och digital version, anpassning till grafisk profil och provutskrift.

1. **Utgå från planen.** Vilka övningar, i vilken ordning, hur många grupper och deltagare, fysiskt, digitalt eller hybrid? Saknas plan: använd `workshopdesign` först eller fråga.
2. **Välj material per övning** med `references/materialval.md`: typ, format (A3 för grupp, A4 för enskilt), antal exemplar.
3. **Skriv specifikationen** enligt `references/specifikation.md`. Formulera rubriker som frågor, instruktioner med verb först.
4. **Producera, rendera och titta.** Kör skriptet, läs varningarna, öppna PDF:en eller PNG-filen och kontrollera att texten ryms och att fälten är tillräckligt stora för lappar.
5. **Digital version** vid behov: draw.io eller PNG som låst bakgrund, se `references/digitala-whiteboards.md`.
6. **Granska** mot `references/kvalitetskriterier.md` och lämna över med utskriftsråd.

::: plattform cli
### Skriptet i CLI-miljöer

```bash
python scripts/workshopmaterial.py --exempel > spec.json
python scripts/workshopmaterial.py spec.json --pdf blad.pdf --svg-mapp ut/ --pptx blad.pptx \
    --drawio blad.drawio --png-mapp ut/ --facilitator facilitator.pptx
```

Skriptet använder de gemensamma modulerna `scripts/skillverket_design.py`, `scripts/skillverket_ritning.py` (scen som ritas till SVG, PPTX och draw.io) och `scripts/skillverket_tryck.py` (PDF med inbäddade typsnitt och exakt textmätning via matplotlib). Rendera alltid resultatet och titta på det innan du lämnar över, till exempel PNG-filerna eller SVG med headless Chrome.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/workshopmaterial.py` i kodmiljön med `--pdf`, `--pptx`, `--facilitator` och vid behov `--drawio` och `--png-mapp`. Filerna finns bara under sessionen – be användaren ladda ner dem.
- **Copilot i PowerPoint:** skript körs inte i appen. Bygg PPTX i Chat eller Cowork och öppna den i PowerPoint, eller be Copilot skapa enkla bilder: en bild per övning med rubrik som fråga, numrerade steg, tid och material. Arbetsbladen redigeras som vanliga former.
- **Copilot i Word:** ett arbetsblad kan byggas som tabell i A4 liggande (fyrfält eller kolumner) när enkelhet är viktigare än form.
:::

## Utan verktyg

Utan kodkörning: rita ingen bild och påstå inte att en fil har skapats. Leverera i stället för varje blad rubrik, instruktion, fält (nummer, namn, stödfråga), format och tid, en färdig JSON-specifikation som kan köras senare, och vid behov en tabellversion för Word. Facilitatorsbilderna levereras som text bild för bild.

## Samverkan

- **Med andra skills:** ta upplägget från `workshopdesign`, metoden från `intressentanalys` eller `prioriteringsmatris`, och skicka resultatet efter workshoppen till `visuella-diagram` (ifyllda diagram) och `motessammanfattning` (dokumentation). Använd `grafisk-profil` för organisationens färger och typsnitt.
- **Med personer:** facilitatorn godkänner materialet och provskriver ut ett blad. Den som ansvarar för tillgänglighet eller deltagare med synnedsättning bör få materialet i förväg i ett format som fungerar för dem (till exempel textversionen eller större utskrift).

## Leverans

- PDF för utskrift (ett blad per sida), PPTX att redigera, SVG per blad och vid behov draw.io och PNG för digital whiteboard.
- Facilitatorsbilder 16:9 med titel, agenda, instruktion per övning och nästa steg.
- Utskriftsråd: format, "faktisk storlek" i utskriftsdialogen, antal exemplar, lappstorlek.
- Not om vad som är fiktivt eller förifyllt och vad som återstår att bestämma.

## Kvalitetskontroll

- [ ] Varje blad har rubrik som uppgift, instruktion, tid och fält för grupp och datum.
- [ ] Inga påhittade sakuppgifter, inga personnamn.
- [ ] Skriptet utan varningar, PDF:en renderad och granskad visuellt.
- [ ] Matriser och prickröstning har texten om stöd, inte beslut.
- [ ] Fälten är numrerade och namngivna; kontrast och textstorlek räcker.
Se `references/kvalitetskriterier.md`.

## Mänsklig granskning

- Facilitatorn kontrollerar att bladen passar övningarna och gruppstorleken och gör en provutskrift.
- Den som äger frågan granskar rubriker och förifyllda alternativ – formuleringen styr svaren.
- Vid känsliga ämnen: bedöm med registrator eller jurist hur ifyllda blad och digitala tavlor ska hanteras och arkiveras.

## Referensfiler

- `references/materialval.md` – vilket blad för vilken övning, format, lappar och utskrift. Läs vid steg 2.
- `references/specifikation.md` – alla fält per materialtyp och för facilitatorsbilderna. Läs vid steg 3.
- `references/digitala-whiteboards.md` – draw.io, PNG som bakgrund och vad som går att säga om Miro, Mural och Whiteboard. Läs vid steg 5.
- `references/kvalitetskriterier.md` – checklista före leverans. Läs vid steg 6.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

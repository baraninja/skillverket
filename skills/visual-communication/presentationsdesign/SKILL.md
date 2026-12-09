---
name: presentationsdesign
description: Planerar och bygger presentationer för offentlig sektor – från storyline och budskapsrubriker till färdig, redigerbar PowerPoint (16:9) med riktiga former, inbyggda diagram, tabeller, ikoner, talarmanus, källrader, bildnummer, länkad dagordning, övergångar och animationer. Omvandlar rapporter och dokument till presentationer (SCQA, pyramidprincipen), väljer designuttryck från stram nämndpresentation till spektakulär keynote, följer grafisk profil och WCAG 2.2. Används när någon vill "göra en presentation", "bygga bildspel", "PowerPoint till nämnden", "keynote", "göra om rapporten till bilder", "talarmanus", "dagordning med länkar" eller "snygga bilder till konferensen". Hittar aldrig på siffror eller citat.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: sv
---

# Presentationsdesign

Produktionsskill för presentationer: från underlag och syfte till en storyline, en bild-för-bild-plan och en färdig, redigerbar .pptx. Metoden gäller i alla miljöer; skriptet används där kod kan köras.

## När skillen passar – och inte

Passar för nya presentationer: nämnd- och styrelseunderlag, lägesrapporter, utbildningar, konferenstal, keynotes, workshopar och presentationer av rapporter eller statistik.

Passar inte, eller bara som komplement:
- Att förbättra en befintlig .pptx – använd `presentationsforbattring` (analys, säkra rättningar, omarbetning).
- Presentation som webbsida eller scrollande datastory – använd `webbpresentation`.
- Själva analysen eller texten bakom budskapen (`rapportskrivning`, `ledningssammanfattning`, `klarsprak`), avancerade diagram (`statistikvisualisering`) eller en organisations grafiska profil (`grafisk-profil`).
- Att efterlikna en verklig organisations logotyp eller profil utan att användaren tillhandahåller den – avböj och föreslå en neutral profil.

## Grundregler

1. **Budskapet först.** Varje bild har en budskapsrubrik – en hel mening som säger slutsatsen ("Behovet av hemtjänst ökar med en tredjedel till 2035"), inte ett ämne ("Hemtjänst"). Rubrikerna i följd ska ensamma berätta historien.
2. **Hitta aldrig på fakta.** Siffror, citat, namn och datum kommer från användarens underlag eller angivna källor. Saknas ett värde: lämna en markerad lucka (`[UPPGIFT SAKNAS: …]`) och säg det. Varje bild med siffror har en källrad.
3. **En idé per bild.** Högst cirka 40 ord på en bild (undantag: tabell- och beslutsbilder). Detaljer flyttas till talarmanus, bilaga eller utdelat material.
4. **Tillgängligt från början.** Varje bild har en riktig rubrik (även om den är visuellt diskret), text minst 18 pt (källor och sidfot minst 12 pt), kontrast enligt WCAG 2.2 (4,5:1, stor text 3:1), alt-text på bilder och diagram, logisk läsordning och information som inte bara bärs av färg.
5. **Rörelse med syfte.** Animationer används för att styra uppmärksamheten (visa steg i tur och ordning), aldrig som dekor. Nämnd- och myndighetspresentationer har som standard ingen rörelse.

## Arbetsgång

Skala efter uppgiften. **Snabb:** storyline och bildplan i text. **Standard:** alla steg och en .pptx. **Fördjupad:** flera designförslag, talarmanus i talspråk, provkörning med tidtagning, utdelat material.

1. **Klargör uppdraget.** Mottagare, syfte (informera, förankra, besluta, utbilda, inspirera), tid, lokal och format (projektor, Teams, utskrift, läsplatta), mall eller grafisk profil, och vad publiken ska veta, tycka eller göra efteråt. Fråga om det som saknas – gissa inte.
2. **Skriv storylinen.** Välj berättarstruktur efter syfte: SCQA, pyramidprincipen (svaret först), problem–lösning, före–efter eller kronologi. Formulera huvudbudskapet i en mening och 3–5 stödjande budskap. Se `references/berattelse.md` – där finns också metoden för att göra om en rapport eller ett dokument till en presentation.
3. **Gör bildplanen.** En rad per bild: budskapsrubrik, layout, innehåll, källa och talarstöd. Välj layout efter vad bilden ska göra (`references/layoutbibliotek.md`). Läs rubrikerna i följd – håller historien?
4. **Välj designuttryck.** Ett av nio uttryck, eller organisationens grafiska profil (`references/designuttryck.md`). Stram nämndpresentation: `institutionell`. Utbildning: `pedagogisk`. Konferens-keynote: `cinematisk` eller `kreativ`. Statistik: `datadriven`.
5. **Skriv talarmanus och stöd.** Talarmanus i talspråk under varje bild, övergångsmeningar, tidsplan och frågeberedskap (`references/talarmanus-och-pedagogik.md`).
6. **Bygg presentationen** (se plattformsavsnitten). Specifikationen beskrivs i `references/specifikation.md`.
7. **Granska.** Gå igenom `references/kvalitetskriterier.md`: rubrikkedjan, fakta mot underlaget, textmängd, kontrast, alt-text, läsordning, källrader och rörelse.

::: plattform cli
### Bygga .pptx i CLI-miljöer

```bash
python scripts/disposition.py rapport.md --out spec.json --uttryck institutionell   # utkast från Markdown
python scripts/bygg_presentation.py spec.json --out presentation.pptx
python scripts/bygg_presentation.py spec.json --out keynote.pptx --uttryck cinematisk --motion uttrycksfull
python scripts/bygg_presentation.py spec.json --out profil.pptx --profil var-profil.json
python scripts/bygg_presentation.py --layouter        # layouter, fält, ikoner, diagramtyper
```

Skriptet bygger 16:9 med temafärger och typsnitt i temat, 17 layouter med riktiga former, inbyggda redigerbara diagram (stapel, liggande, staplad, linje, cirkel, ring) med alt-text, tabeller, ikoner av PowerPoint-former, talarmanus, bildnummer, sidfot med källa, dagordning med klickbara länkar till avsnitten och tillbaka, övergångar och animationer (inga om `motion` är `ingen`). Text anpassas till rutan; skriptet varnar för text som inte ryms, former utanför bilden, överlapp och text under 12 pt.

Rendera alltid resultatet och titta på det innan du lämnar över, till exempel med förhandsvisningen i `visuell-granskning` (pptx → SVG/PNG) eller genom att öppna filen i PowerPoint. Förhandsvisningen är ungefärlig: diagramtext och axeltitlar kan avvika.
:::

::: plattform m365
### I Microsoft 365 Copilot

**Copilot Chat, agenter och Cowork** – kör `scripts/bygg_presentation.py` i kodmiljön (python-pptx finns, inget nätverk). Skriv specifikationen enligt `references/specifikation.md`, bygg filen och be användaren ladda ner den; filen finns bara under sessionen. `scripts/disposition.py` gör ett utkast från en Markdown-text.

**Copilot i PowerPoint** – skriptet körs inte i appen. Styr i stället Copilot med instruktioner enligt `references/copilot-powerpoint.md`:
1. Be användaren öppna organisationens mall eller välja Brand Kit (+ > Select brand) **innan** något skapas.
2. Ge Copilot storyline och bildplan: en prompt per avsnitt eller bild, med budskapsrubrik, högst 40 ord, önskad layout och var diagram, tabell eller SmartArt ska användas.
3. Be om diagram från användarens data och kontrollera varje värde mot underlaget.
4. Animationer, övergångar och talaranteckningar är inte dokumenterade Copilot-förmågor. Ge användaren stegen för att göra dem själv (fliken Övergångar, fliken Animeringar, Infoga > Zoom > Sammanfattningszoom för en klickbar översikt, talaranteckningar under bilden).
5. Avsluta med Tillgänglighetskontrollen (Granska > Kontrollera tillgänglighet).
:::

**Utan kodkörning** (nivå 2): leverera storyline, bildplan i tabellform, text per bild, talarmanus, förslag på diagram med data och källa, designuttryck med färger och typsnitt, samt en färdig specifikation som kan byggas senare. Säg att ingen fil har skapats.

## Designuttryck i korthet

| Uttryck | Passar | Rörelse |
|---|---|---|
| `institutionell` | Nämnd, styrelse, myndighetsdialog – stramt och neutralt | ingen |
| `minimalistisk` | Strategi, ledningsgrupp – mycket luft, få element | subtil |
| `vetenskaplig` | Forskning, metod, utvärdering – precision, figurer | ingen |
| `redaktionell` | Rapportlansering, seminarium – magasinskänsla | subtil |
| `pedagogisk` | Utbildning, introduktion – tydliga steg, ikoner | subtil |
| `illustrativ` | Medborgardialog, intern kommunikation – varmt | subtil |
| `kreativ` | Inspiration, innovation – djärva färger | uttrycksfull |
| `datadriven` | Statistik, uppföljning – diagram i centrum | ingen |
| `cinematisk` | Konferens-keynote – mörkt, stora tal, dramaturgi | uttrycksfull |

Detaljer, typografi, färg och grid: `references/designuttryck.md`.

## Leverans

- Presentationen (.pptx) eller, utan kodkörning, bildplan och specifikation.
- En kort följetext: storyline i 3–5 meningar, designval, vilka källor siffrorna kommer från, luckor som behöver fyllas och vad som bör granskas.
- Talarmanus i bildernas anteckningar (eller som separat text) och tidsplan.

## Kvalitetskontroll

Minst: rubrikkedjan berättar historien, varje siffra finns i underlaget och har källa, ingen bild över cirka 40 ord utan skäl, ingen text under 18 pt utom källa och sidfot, alla bilder har unika rubriker, diagram och bilder har alt-text, kontrasten klarar WCAG 2.2, animationer bara där de stöder förståelsen. Hela listan: `references/kvalitetskriterier.md`.

## Mänsklig granskning

- Den som äger underlaget kontrollerar siffror, citat och slutsatser innan presentationen visas.
- Beslutsbilder (att-satser) stäms av mot tjänsteskrivelsen och nämndsekreteraren.
- Presentationer som publiceras eller lämnas ut granskas för tillgänglighet (`tillganglighetsgranskning`). Talaranteckningar följer med filen och kan bli allmän handling – skriv inget där som inte tål att lämnas ut.

## Referensfiler

- `references/berattelse.md` – budskapsrubriker, SCQA, pyramidprincipen, berättarstrukturer per syfte, rapport → presentation och dokument → presentation. Läs vid steg 2–3.
- `references/layoutbibliotek.md` – layouter och när de används, grid, bildtyper för data, process och jämförelse. Läs vid steg 3.
- `references/designuttryck.md` – de nio uttrycken, typografi, färg, kontrast, mallar och teman, grafisk profil. Läs vid steg 4.
- `references/talarmanus-och-pedagogik.md` – talarmanus, tidsplan, frågeberedskap, pedagogiska presentationer och workshopar. Läs vid steg 5.
- `references/rorelse-och-interaktion.md` – övergångar, animationer, länkad dagordning, zoomliknande navigering och när rörelse ska undvikas. Läs vid steg 6.
- `references/specifikation.md` – JSON-specifikationen för `scripts/bygg_presentation.py`, alla layouter och fält. Läs vid steg 6.
- `references/kvalitetskriterier.md` – checklista för innehåll, design, tillgänglighet och rörelse. Läs vid steg 7.
::: plattform m365
- `references/copilot-powerpoint.md` – att styra Copilot i PowerPoint: mall och Brand Kit, promptmönster per bildtyp, diagram, SmartArt och vad användaren gör själv. Läs när användaren arbetar i PowerPoint-appen.
:::
- `scripts/bygg_presentation.py` och `scripts/disposition.py` – skripten (python-pptx och `scripts/skillverket_design.py`).
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

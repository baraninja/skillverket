# Design och rörelse för webben

## Uttryck

Uttrycken kommer från `scripts/skillverket_design.py` och är desamma som för PowerPoint (se `presentationsdesign`). För webben passar särskilt:

| Uttryck | Användning | Känsla |
|---|---|---|
| `cinematisk` | Keynote på konferensskärm | Mörk bakgrund, guldaccent, mycket stora tal, ljusgloria på titelbilden |
| `redaktionell` | Scrollytelling, rapportsammanfattning | Varmvit bakgrund, seriff, mörkröd accent, tidningsrytm |
| `kreativ` | Inspiration, innovation | Mörk bakgrund, djärv accent |
| `minimalistisk` | Strategi, ledning | Luft, svart accent |
| `institutionell` | Saklig information | Vitt, mörkblått, inga effekter |
| `datadriven` | Statistik | Diagram i fokus |

En grafisk profil i JSON (`--profil`, se `grafisk-profil`) ersätter färger och typsnitt. Webbtypsnitt anges som systemtypsnitt (`fonts.web` och `fonts.web_heading` i profilen); inga typsnitt laddas från nätet.

## Typografi och mått

Bildspelet ritas på en fast yta 1920 × 1080 som skalas till fönstret – proportionerna är alltid desamma. Rubriker 68–150 px, brödtext 34–44 px, källor 22 px. Scrollytelling använder flytande storlekar (`clamp`) och en textspalt på cirka 65 tecken.

## Färg och kontrast

- Skriptet kontrollerar kontrasten för text, dämpad text och accent mot bakgrunden (WCAG 2.2: 4,5:1, stor text 3:1). Accentfärg som inte räcker för text används bara för ytor och linjer.
- Diagrammen använder accent för det markerade och en kontextfärg för resten; serierna väljs så att de skiljer sig tydligt.
- Information bärs aldrig av enbart färg: värden står som etiketter och i datatabellen.

## Rörelse

| `motion` | Bildspel | Scrollytelling |
|---|---|---|
| `ingen` | Bildbyte utan toning, inga animationer | Tillståndsbyten utan toning, inga räknare |
| `subtil` | Toning mellan bilder, innehåll glider in | Toning mellan tillstånd, räknare |
| `uttrycksfull` | Längre toningar, element i följd, staplar växer, linjer ritas, tal räknas upp, titelbildens ring roterar långsamt | Som subtil |

- `prefers-reduced-motion: reduce` stänger av alla animationer och övergångar oavsett inställning.
- Ingen effekt blinkar mer än tre gånger per sekund; inga parallax- eller zoomeffekter på stora ytor.
- **Fragment** (`"fragment": true` på en bild) visar punkter, kort eller steg ett i taget vid pil höger – samma roll som animationer i PowerPoint. Pil vänster döljer dem i omvänd ordning.
- **Räknare** (`varde` eller `varde_tal`) räknar upp till det slutliga talet; slutvärdet står i HTML från början, så skärmläsare och utskrift får rätt tal.

## Styrning och talarvy

- Pilar, Page Up/Down, mellanslag, svep och klick (höger del av skärmen framåt, vänster bakåt).
- **O** eller **Esc**: översikt med alla bilder grupperade per avsnitt.
- **S**: talarvy – anteckningar, nästa bild och timer i en panel till höger. Visa presentationen på en skärm och talarvyn på en annan genom att öppna filen i två fönster.
- **F**: helskärm. **?**: tangenthjälp. **Home/End**: första och sista bilden.
- Adressen uppdateras (`#5`), så en länk kan gå direkt till en bild.

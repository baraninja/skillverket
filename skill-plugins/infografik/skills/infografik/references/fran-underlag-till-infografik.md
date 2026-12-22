# Från underlag till infografik

Fyra vanliga utgångslägen och hur de omvandlas till en specifikation.

## 1. Statistik till infografik

1. **Hitta budskapet i data.** Vad är det största, det som förändrats mest eller det som överraskar? Formulera det som en mening.
2. **Välj 3–6 tal som bär budskapet.** Ett hjältetal, några stödtal, gärna en tidsserie eller fördelning. Resten stannar i rapporten.
3. **Kontrollera varje tal mot källan.** Tabell-id, år, enhet, område, definition. Skriv in härledda tal (summor, andelar, förändring) i `berakningar` med uträkningen.
4. **Välj modul efter fråga:**

| Fråga | Modul |
|---|---|
| Hur mycket/många? | `hero`, `nyckeltal` |
| Hur stor andel? | `piktogram` (grova andelar), `stapel` |
| Hur har det förändrats? | `linje`, `stapel` lodrät, `isometrisk` för illustrativ översikt |
| Hur fördelar det sig? | `stapel` vågrät, sorterad |
| Vad skiljer två grupper? | `jamforelse` |
| I vilken ordning händer saker? | `tidslinje`, `process` |

5. **Skriv rubrik, underrubrik, källa och fotnot.**
6. **Bygg, rendera, titta, rätta.** Läs varningarna och åtgärda dem.

Hämta data via den skill eller källa användaren anger (`svenska-datakallor`, SCB:s API, Kolada). Skriptet gör inga nätverksanrop.

## 2. Whiteboard eller skiss till infografik

Användaren laddar upp ett foto av en whiteboard, ett blädderblock eller en skiss.

1. **Transkribera ordagrant** allt som går att läsa: rubriker, lådor, pilar, siffror. Markera det som är oläsligt med [oläsligt] – gissa aldrig.
2. **Beskriv strukturen** du ser: "fyra steg från vänster till höger", "tre grupper runt ett centrum", "en tidslinje med fem datum".
3. **Visa transkriptionen och strukturen för användaren och få dem bekräftade** innan du bygger. Pilars riktning och vad som hör ihop är ofta tvetydigt.
4. **Välj modul efter struktur:** steg → `process`, datum → `tidslinje`, motsatser → `jamforelse`, nyckelord → `nyckeltal` eller `text`. För nätverk, flöden med förgreningar eller ansvarsfördelning – använd `visuella-diagram`.
5. **Renskriv språket** (klarspråk, parallella formuleringar) men ändra inte innehållet. Siffror på tavlan förs över exakt; okända siffror lämnas tomma.
6. Ange källan som "Workshop [datum], [grupp]" – inte deltagarnas namn.

## 3. Förklaringsmodell

För "så fungerar det"-bilder: ansökan, beslutsgång, budgetprocess, lagstiftning.

- Begränsa till 4–7 steg. Fler steg blir ett processdiagram (`visuella-diagram`).
- Varje steg: kort rubrik (verb först), en mening, eventuellt ikon.
- Visa vem som gör vad bara om det är viktigt för läsaren; annars hör det hemma i en processkarta.
- Lägg till en ruta "Bra att veta" för undantag och tidsgränser.
- Kontrollera sakuppgifterna mot en normativ källa (lag, förordning, myndighetens vägledning) och ange den.

## 4. Sammanfattning på en sida

För rapporter, utredningar och beslutsunderlag.

1. Läs sammanfattningen och slutsatserna. Välj 3–5 huvudpunkter som rapporten själv lyfter fram – inte dina egna tolkningar.
2. En modul per huvudpunkt: tal där rapporten har tal, text där den inte har det.
3. Hänvisa till rapporten med titel, utgivare, år och sida.
4. Skriv "Sammanfattning av [rapport]" i underrubriken så att ingen tror att bilden ersätter rapporten.

## 5. Affisch och kampanj

- Ett budskap, läsbart på tre meter: stor rubrik, ett tal eller en bild, en uppmaning.
- A3 eller A4 liggande/stående med `illustrativ` eller `redaktionell` uttryck.
- Generativa bilder kan användas som dekor (se `references/bildgenerering.md`), aldrig för fakta.

## 6. Ofullständigt underlag

- Saknas ett tal – fråga, eller lämna modulen bort. Hitta aldrig på ett tal "som exempel" i en bild som kan spridas.
- Vill användaren se en skiss utan data: använd `--utkast` och tydligt fiktiva värden med "Exempeldata" i underrubriken.
- Motstridiga uppgifter i underlaget: redovisa båda och be användaren välja.

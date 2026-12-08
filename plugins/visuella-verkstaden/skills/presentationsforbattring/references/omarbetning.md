# Omarbetning

Automatiska rättningar gör en presentation läsbar. Omarbetning gör den tydlig. Den kräver omdöme och användarens godkännande.

## 1. Rubrikkedjan

1. Skriv ner alla rubriker i ordning (analysen listar dem).
2. Skriv om varje innehållsrubrik till en budskapsrubrik – en hel mening med slutsatsen. Hämta slutsatsen från bildens innehåll eller talaranteckningarna; hittar du ingen, fråga användaren.
3. Läs den nya kedjan. Saknas ett steg? Finns två bilder som säger samma sak? Kommer slutsatsen för sent? Flytta, slå ihop eller dela.

| Före | Efter |
|---|---|
| Lägesrapport | Digitaliseringsprogrammet följer planen – utom intranätet |
| Bakgrund | Programmet består av fem delprojekt |
| Ekonomi | Kostnaden överstiger budget från 2025 |
| Frågor? | Förslag till beslut |

## 2. Dela och välj bildtyp

En bild med mer än en idé delas. Välj sedan bildtyp efter vad innehållet är:

| Innehållet är … | Bildtyp |
|---|---|
| Steg eller faser | `process` eller `tidslinje` |
| Två alternativ, före/efter | `jamforelse` |
| Några få tal | `nyckeltal` eller `stort-tal` |
| En tidsserie eller jämförelse mellan grupper | `diagram` (inte tabell) |
| Exakta värden som ska läsas | `tabell` (högst cirka 6 × 6) |
| Teman eller status per område | `kort` med ikoner |
| Verkligen en lista | `punkter`, högst 6, en nivå |

## 3. Flytta i stället för att ta bort

- Detaljer, budgetposter, mötesfrekvens och bakgrundsfakta → talarmanus.
- Fullständiga tabeller och metod → bilaga sist eller separat dokument.
- Interna kommentarer i anteckningar och dolda bilder → tas bort efter samråd (de följer med filen).

## 4. Specifikationsutkastet

`analysera_pptx.py --spec-utkast` läser ut presentationen till presentationsdesigns JSON-format:
- rubriker, punkter (högst 6 – resten flyttas till `anteckningar`), tabeller och diagramdata,
- befintliga talaranteckningar,
- `_att_gora` på bilder som behöver arbete (ämnesrubrik, för mycket text, saknad rubrik),
- dolda bilder tas inte med.

Arbeta i utkastet: skriv nya rubriker, byt `layout`, dela bilder, lägg till `kalla`. Visa ändringarna för användaren (gärna som en tabell före–efter, som `_omarbetning` i `examples/lagesrapport-efter.json`) och bygg först när de är godkända.

## 5. Exempel: lägesrapporten

Originalet (fiktivt) hade sju bilder: ämnesrubriker, en bild med tolv punkter i tre nivåer, en bild utan rubrik med 74 ord i grå text, en dekorbild utan alt-text, ett diagram utan slutsats, en dold bild med malltext och "Frågor?" sist. Omarbetningen gav åtta bilder:

1. Titel med budskap om programmets läge.
2. Process: de fem delprojekten (detaljer till talarmanus).
3. Nyckeltal: leveranser.
4. Kort med statusikoner: vad som går och vad som står still.
5. Stort tal: utbildningens resultat.
6. Diagram med markerat prognosår och slutsats.
7. Jämförelse: konsekvenser för intranätet.
8. Förslag till beslut.

Inga nya siffror tillkom – allt fanns i originalet eller dess anteckningar.

## 6. Kontrollera omarbetningen

- Varje siffra i den nya versionen finns i originalet eller i underlag som användaren gett.
- Inget innehåll har försvunnit utan att användaren vet om det (redovisa vad som flyttats och strukits).
- Kör analysen på den nya filen och jämför antal problem före och efter.

# Scrollytelling

Scrollytelling är en berättelse där läsaren rullar och en grafik förändras i takt med texten. Grafiken står still ("klistrad") medan textstegen passerar; varje steg byter grafikens tillstånd.

## När det passar

- En förändring över tid som ska upplevas i etapper (befolkning 1968–2024 i fyra steg).
- En rangordning där olika grupper ska lyftas fram i tur och ordning (län som växer mest, sedan minst).
- En förklaring som bygger upp förståelse: först helheten, sedan detaljen, sedan avvikelsen.

Passar inte när läsaren behöver slå upp exakta värden (använd tabell eller interaktivt diagram), när innehållet är kort (en bild räcker) eller när sidan främst läses utskriven.

## Struktur

1. **Inledning** (`hero`): rubrik som budskap, ingress på två–tre meningar, avsändare och datakälla.
2. **Text** som ger sammanhang innan grafiken dyker upp.
3. **Scrollsekvens** med 3–6 steg. Ett diagram, samma axlar i alla steg.
4. **Stort tal** som andning mellan sekvenser.
5. **Ny sekvens** eller text.
6. **Avslutning** med vad det betyder och **källor och metod**.

## Steg och tillstånd

Varje steg har en kort text (1–3 meningar, en poäng) och ett tillstånd för grafiken:

| Tillstånd | Fält i `grafik` | Användning |
|---|---|---|
| Visa de första n kategorierna | `visa` | Tidsserie som växer fram år för år |
| Markera kategorier | `markera` | Lyft fram grupper; övriga blir kontextfärg |
| Notering | `notering: {kategori, text}` | Händelse eller brytpunkt i serien |
| Rubrik för tillståndet | `rubrik` | Kort etikett ovanför grafiken |
| Beskrivning | `beskrivning` | Text som läses upp av skärmläsare vid bytet |

Regler:
- **Fasta axlar.** Axlarna beräknas för hela datamängden, så att jämförelsen mellan steg är ärlig. Ändra aldrig skalan mellan steg.
- **Texten säger samma sak som grafiken.** Fet stil (`**…**`) i steget matchar den markerade kategorin.
- **Varje steg har en ny sak.** Steg som bara upprepar kan strykas.
- **Börja med helheten** eller med utgångsläget – aldrig med detaljen.

## Mobil

På smala skärmar ligger grafiken överst (klistrad) och textkorten rullar över den nederkant. Håll texten kort och diagrammet enkelt; liggande stapeldiagram med många kategorier blir trånga – överväg färre kategorier.

## Tillgänglighet

- Skärmläsare får meddelande när grafiken byter tillstånd (rubrik + beskrivning).
- En datatabell bakom diagrammet innehåller alla värden.
- Allt innehåll finns i texten – grafiken förstärker. Utan JavaScript visas alla steg och alla grafikens tillstånd efter varandra.
- Utskrift visar alla steg i ordning.

## Teknik

Stegen följs med IntersectionObserver: ett steg blir aktivt när det passerar mitten av fönstret. Ingen rullningskapning – läsaren styr tempot, och vanlig rullning, tangentbord och sökfunktion fungerar.

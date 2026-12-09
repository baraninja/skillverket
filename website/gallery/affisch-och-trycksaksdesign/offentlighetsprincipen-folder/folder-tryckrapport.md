# Tryckrapport – Så tar du del av allmänna handlingar

Skapad 2026-12-09 med Skillverkets trycksak.py. Kontrollera alltid med tryckeriets egna krav.

## Format

- Produkt: folder, slutformat 297 × 210 mm (A4)
- Utfall: 3 mm på alla sidor (dokumentformat 303 × 216 mm)
- Skärmärken: ja; falsmärken vid [[97, 197], [100, 200]] mm
- PDF: 2 sidor, TrimBox 2, BleedBox 2, inbäddade typsnitt 4 (Arial-BoldMT, ArialMT)
- Färgläge: **RGB utan utdataprofil** (inte PDF/X). Be tryckeriet konvertera med sin profil och begär korrektur.
- Bilder: inga rasterbilder – all grafik och text är vektor.

## Läsbarhet på avstånd (tumregel: cirka 3 mm versalhöjd per meter)

| Nivå | Minsta storlek | Versalhöjd | Läsbar till cirka | Mål |
|---|---|---|---|---|
| rubrik | 17 pt | 4.3 mm | 1.4 m | – |
| brodtext | 10 pt | 2.5 mm | 0.8 m | – |

Tumregeln är en grov uppskattning. Skriv ut i full storlek och läs på det avstånd där affischen ska sitta.

## Kontrast (WCAG 2.2 som riktmärke)

- All text uppfyller 4,5:1 (3:1 för stor text).
- 'ENGLISH' är 8.0 pt – under 9 pt är svårläst i tryck.

## Färger (grov profillös omräkning – inte för tryck)

| Färg | RGB | C M Y K (ungefär) |
|---|---|---|
| Accent | #1F4E79 | 74 36 0 53 |
| Accent 2 | #C55A11 | 0 54 91 23 |
| Text | #1A1A1A | 0 0 0 90 |
| Panel | #F2F4F7 | 2 1 0 3 |

## QR-kod

- Adress: https://www.exempelkommun.se/handlingar
- Version 3 (29 × 29 moduler), felkorrigering M (cirka 15 %)
- Tryckt storlek 40.0 mm inklusive tyst zon (minst 40.0 mm för läsavstånd 0.4 m)
- Kodad med Skillverkets egen kodare (skillverket_qr.py). **Testa den tryckta koden med minst två mobiler före tryck.**
- Adressen står också i klartext under koden, så att den fungerar utan kamera.

## Före tryck – checklista

- [ ] Fakta (datum, tider, adresser, telefonnummer) kontrollerade mot underlaget av ansvarig
- [ ] Korrektur läst av någon annan än den som skrev texten
- [ ] Tryckeriets krav på utfall, märken och färgprofil kontrollerade – och PDF:en anpassad
- [ ] Provutskrift i full storlek läst på avstånd
- [ ] QR-koden testad med två mobiler i utskriften
- [ ] Digital version (text eller tillgänglig webbsida) finns för den som inte kan läsa trycket

## Varningar från skriptet

- 'ENGLISH' är 8.0 pt – under 9 pt är svårläst i tryck.

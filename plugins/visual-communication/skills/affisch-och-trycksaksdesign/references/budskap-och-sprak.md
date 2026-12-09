# Budskap, läsavstånd, QR och språk

Läs när du formulerar innehållet (steg 1 och 3).

## Innehåll

1. Hierarki
2. Läsavstånd och typografi
3. QR-kod
4. Klarspråk
5. Tillgänglighet
6. Språkversioner

## 1. Hierarki

Läsaren ska på ett ögonkast förstå **vad**, **när och var** och **vad jag ska göra**. Skriptets ordning:

1. Etikett (kategori, t.ex. "Öppet hus") – valfri
2. Rubrik – 3–8 ord, säger vad det gäller
3. Underrubrik – en mening som förklarar eller lockar
4. När och var – stort och tydligt
5. Brödtext eller punkter – högst cirka 40 ord på en affisch
6. Uppmaning – vad läsaren ska göra ("Fri entré – ingen anmälan", "Anmäl dig senast 3 maj")
7. QR-kod med adress i klartext – valfri
8. Avsändare och kontakt

## 2. Läsavstånd och typografi

**Tumregel (AI-verkstadens rekommendation, inte en standard):** cirka 3 mm versalhöjd per meters läsavstånd. Versalhöjden är ungefär 0,72 av teckengraden för vanliga sans-serif-typsnitt.

| Läsavstånd | Minsta versalhöjd | Ungefärlig teckengrad |
|---|---|---|
| 0,5 m (flygblad i handen) | 1,5 mm | 6 pt → använd minst 9–10 pt |
| 1 m (anslagstavla) | 3 mm | cirka 12 pt |
| 2 m | 6 mm | cirka 24 pt |
| 4 m (korridor) | 12 mm | cirka 47 pt |
| 8 m (entréhall) | 24 mm | cirka 94 pt |

Ange `lasavstand_m` i specifikationen (`rubrik`, `fakta`, `brodtext`, `qr`) så kontrollerar tryckrapporten varje nivå. Tumregeln är grov: belysning, kontrast, typsnitt och läsarens syn spelar in. **Skriv ut i full storlek och läs på riktigt avstånd.**

Övrigt:
- Sans-serif för brödtext på avstånd. Vänsterställd text, inte centrerad i längre stycken.
- Undvik versaler i längre text och avstavning i rubriker.
- Minst 9 pt i tryck för allt utom juridisk text (skriptet varnar under 9 pt).

## 3. QR-kod

- Skriptet kodar QR med en egen kodare (byte-läge, version 1–10, felkorrigering M som standard). Det klarar adresser på upp till cirka 200 tecken; använd en kort adress.
- **Storlek:** minst 20 mm inklusive tyst zon, ungefär en tiondel av läsavståndet och minst 0,5 mm per modul. Tryckrapporten anger storleken.
- **Adressen i klartext** under koden, så att den fungerar utan kamera och läsaren ser vart koden leder.
- Använd en adress som organisationen kontrollerar (helst den egna domänen) och som lever lika länge som trycksaken. Undvik korta länkar via externa tjänster – de kan spåra och sluta fungera.
- **Testa** den tryckta koden med minst två olika mobiler före tryck.

## 4. Klarspråk

Språket i offentlig verksamhet ska vara vårdat, enkelt och begripligt (11 § språklagen). På en trycksak betyder det: det viktigaste först, du-tilltal, vardagliga ord, datum och tider skrivna fullt ut ("lördag 17 april kl. 11–15"). Låt `klarsprak` granska texten.

## 5. Tillgänglighet

- Kontrast minst 4,5:1 för text och 3:1 för stor text (WCAG 2.2 som riktmärke även i tryck). Tryckrapporten kontrollerar varje text mot sin bakgrund.
- Färg bär aldrig information ensam.
- **Tryck räcker inte för alla.** Publicera samma information digitalt i tillgängligt format; skriptets textversion (`--text`) är en början.
- Skriptets SVG har titel och beskrivning för skärmläsare. Tryck-PDF:en är inte en tillgänglig PDF.

## 6. Språkversioner

- `sprakversioner` lägger korta texter på andra språk i en egen ruta: `{"sprak": "English", "kod": "en", "text": "…"}`. För längre texter – gör en separat trycksak per språk.
- **Översättningen granskas av en person som behärskar språket.** Skriptet översätter inte.
- Nationella minoritetsspråk (finska, meänkieli, samiska, romani chib, jiddisch) kan ha särskild ställning i förvaltningsområden – kontrollera vad som gäller i organisationen.
- **Höger-till-vänster-skrift** (arabiska, persiska, hebreiska) formas inte korrekt av matplotlib i PDF och PNG. Skriptet varnar. Använd SVG eller HTML i en webbläsare, eller låt en formgivare sätta texten i ett DTP-program.

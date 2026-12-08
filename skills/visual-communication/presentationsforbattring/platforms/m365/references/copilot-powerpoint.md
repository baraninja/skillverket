# Förbättra en presentation med Copilot i PowerPoint

Skillens skript körs inte i PowerPoint-appen. Copilot kan däremot sammanfatta, skriva om, lägga till och omstrukturera bilder. Läget gäller december 2026; förmågorna ändras ofta.

## Arbetsgång

1. **Spara en kopia först** (Arkiv > Spara en kopia). Copilot ändrar i den öppna filen.
2. **Mall eller Brand Kit.** Om presentationen ska följa organisationens profil: be användaren välja Brand Kit (+ > Select brand) eller använda organisationens mall.
3. **Låt Copilot sammanfatta** presentationen – det visar snabbt om huvudbudskapet går fram.
4. **Granska.** Gå igenom bilderna mot `references/kontrollpunkter.md`. Om listan **+ > Choose skills** innehåller en inbyggd granskningsskill för presentationer kan den användas som komplement; kontrollera i listan vilka som finns.
5. **Förbättra bild för bild** med prompterna nedan.
6. **Tillgänglighet.** Användaren kör Granska > Kontrollera tillgänglighet och rättar rubriker, alt-text och läsordning (Start > Ordna > Markeringsfönster).

## Promptmönster

> Lista rubrikerna på alla bilder. Föreslå för varje bild en budskapsrubrik – en hel mening som säger slutsatsen – utifrån bildens innehåll. Ändra inget ännu.

> Skriv om rubriken på bild 3 till: "[godkänd rubrik]". Ändra inget annat.

> Bild 2 har tolv punkter i tre nivåer. Dela upp innehållet på två bilder med högst fem punkter i en nivå vardera. Flytta detaljer om budget och möten till talaranteckningarna. Lägg inte till någon ny information.

> Gör om punktlistan på bild 4 till en SmartArt-process med fem steg.

> Korta texten på bild 5 till högst 40 ord utan att ta bort några siffror. Visa vad som togs bort.

Regler:
- En ändring i taget, och be Copilot redovisa vad som ändrats.
- Säg uttryckligen "lägg inte till ny information" när text skrivs om.
- Jämför varje ändrad bild med kopian: siffror, namn och slutsatser ska vara oförändrade.

## Det användaren gör själv

- **Teckenstorlek och typsnitt:** Visa > Bildbakgrund för att ändra i layouterna, eller markera textrutor och sätt minst 18 pt. Byt typsnitt för hela presentationen via Design > Varianter > Teckensnitt.
- **Kontrast:** byt textfärg till temats mörka eller ljusa färg; kontrollera med Tillgänglighetskontrollen.
- **Alt-text:** högerklicka på bilden > Visa alternativ text. Beskriv syfte och slutsats på en eller två meningar; markera dekor som dekorativ.
- **Läsordning:** Markeringsfönstret visar objekten i omvänd läsordning (överst läses sist) – dra rubriken så att den läses först.
- **Dolda bilder och anteckningar:** gå igenom och ta bort det som inte ska följa med filen.

Behövs en mätbar analys (minsta teckenstorlek, kontrastvärden, överlapp) eller automatiska rättningar: ladda upp filen i Copilot Chat eller Cowork och kör skripten där.

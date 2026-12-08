# Copilot i Word – vad som går och hur

Läget 2026-12-08. Funktionerna ändras ofta, så kontrollera mot Microsofts supportsidor.

## Vad som är dokumenterat

- **Edit with Copilot** i Word kan skapa, förfina, formatera, sammanfatta och omorganisera innehåll direkt i dokumentet. Det kan också skriva om text, omvandla text till tabell och infoga en genererad bild. Resultatet kan ersätta markeringen eller infogas under den.
- **Egna skills i Word är inte dokumenterade.** Den här skillen kan alltså inte laddas i Word. Den används i Copilot Chat, i en agent eller i Cowork, och därifrån ger den användaren färdiga uppmaningar och manuella steg för Word.
- Cowork kan skapa och redigera Word-filer i OneDrive eller SharePoint. Med kodkörning kan skripten bygga hela dokumentet där.

## Arbetsgång

1. **Bygg om möjligt filen med skriptet** i Copilot Chat eller Cowork och öppna den i Word. Formatmallarna finns då redan.
2. **Finslipa i Word** med uppmaningarna nedan.
3. **Gör de manuella stegen** som Copilot inte säkert klarar: formatmallar, figurtexter, innehållsförteckning och dokumentegenskaper.

## Färdiga uppmaningar för Copilot i Word

Klistra in en i taget och granska resultatet före "Ersätt".

**Rubrikstruktur**
> Gå igenom dokumentet och föreslå en rubrikstruktur i högst tre nivåer där varje rubrik säger budskapet i avsnittet. Ändra inte brödtexten. Visa förslaget som en lista först.

**Text till tabell**
> Gör om de markerade uppgifterna till en tabell med kolumnerna Alternativ, Beskrivning, Kostnad per år (mnkr), Kontinuitet och Arbetsmiljö. Använd bara uppgifterna i texten och skriv ".." där ett värde saknas. Hitta inte på värden.

**Sammanfattning för beslutsfattare**
> Skriv en sammanfattning på högst fem meningar av dokumentet för en nämnd: vad som föreslås, varför, vad det kostar och vilka risker som finns. Använd bara uppgifter som står i dokumentet.

**Från bildspel till löptext**
> Skriv om de markerade punktlistorna till sammanhängande stycken med fullständiga meningar. Behåll alla sakuppgifter och siffror exakt. Lägg inte till nya påståenden.

**Faktaruta**
> Skriv en faktaruta med rubriken "Så har underlaget tagits fram" som i tre punkter anger vilka källor, vilket datum och vilka som deltagit, enligt det som står i dokumentet. Saknas en uppgift, skriv [uppgift saknas].

**Alt-text**
> Föreslå en alternativtext för det markerade diagrammet som säger diagramtyp, budskap och de viktigaste värdena, högst 250 tecken.

Copilot kan föreslå alt-text, men kontrollera alltid att värdena stämmer med diagrammet.

## Manuella steg i Word

| Uppgift | Så gör du |
|---|---|
| Använda formatmallar | Startfliken > Format. Markera rubriker och välj Rubrik 1–3. Ändra utseendet genom att högerklicka på formatet > Ändra, inte genom att formatera texten direkt. |
| Numrerade rubriker | Startfliken > Lista med flera nivåer > välj listan som är kopplad till Rubrik 1–3. |
| Figur- och tabelltexter | Referenser > Infoga beskrivningstext. Välj Figur eller Tabell. Lägg källraden i ett eget stycke under. |
| Innehållsförteckning | Referenser > Innehållsförteckning. Uppdatera före leverans. |
| Upprepad rubrikrad | Markera tabellens första rad > Tabellayout > Upprepa rubrikrader. |
| Alt-text | Högerklicka på bilden > Visa alternativtext. Markera som dekorativ om bilden inte bär information. |
| Dokumentegenskaper | Arkiv > Information > Egenskaper > Titel. |
| Språk | Granska > Språk > Ange språk för korrektur > svenska. |
| Kontroll | Granska > Kontrollera hjälpmedel. Åtgärda alla fel. |
| PDF | Arkiv > Spara som > PDF > Alternativ > Dokumentstrukturtaggar för tillgänglighet. |

## Begränsningar att säga till användaren

- Copilot i Word kan formatera, men det är inte dokumenterat att det använder organisationens formatmallar konsekvent. Kontrollera Format-panelen efteråt.
- Det är inte bekräftat att Copilot kan skapa en ny fil från Word-panelen. Skapa nya dokument i Copilot Chat eller Cowork.
- Siffror som Copilot skriver i sammanfattningar ska alltid stämmas av mot underlaget.

# Copilot i Excel och den här skillen

Läget 2026-12-08. Funktionerna ändras ofta, så kontrollera mot Microsofts supportsidor.

## Skills i Excel

- Copilot i Excel kan använda egna skills. En skill anropas genom att man skriver `@` och skillens namn i uppmaningen, till exempel `@excel-rapport`.
- Egna skills sparas i en särskild mapp i användarens OneDrive, som Copilot skapar. Varje skill ligger i en egen mapp med `SKILL.md`. Mappnamnet måste vara samma som `name` i SKILL.md, annars hoppar Copilot över skillen. Mapparna `scripts`, `references` och `assets` får finnas med.
- Copilot i Excel kan skapa och redigera diagram, pivottabeller, villkorsstyrd formatering och formler över flera blad direkt i arbetsboken. Utsnitt nämns inte som en dokumenterad förmåga.
- Utvecklarskills som kör Office.js-skript är förhandsversion. Den här skillen använder dem inte. I Excel arbetar den med instruktioner till Copilot, och skripten körs i Copilot Chat eller Cowork.

## Två sätt att arbeta

**A. Bygg arbetsboken med skriptet, finslipa i Excel.** Kör `bygg_excel.py` i Copilot Chat eller Cowork, ladda ner filen och öppna den i Excel. Där kan Copilot lägga till pivottabeller och ändra formatering.

**B. Arbeta direkt i användarens arbetsbok med Copilot i Excel.** Skillen vägleder Copilot steg för steg enligt principerna i `references/rapportprinciper.md`. Ge en uppmaning i taget och kontrollera resultatet innan nästa.

## Färdiga uppmaningar

**Gör data till en tabell**
> Gör om området på bladet Data till en Excel-tabell med namnet tblData. Behåll kommunkoderna som text med inledande nollor.

**Rapportmatris med formler**
> Skapa ett nytt blad Kostnad med kommunerna i kolumn A och åren 2019–2025 i rad 5. Räkna varje cell med AVERAGEIFS mot tblData, filtrerat på Nyckeltal-id N21006, och visa #N/A om värde saknas – aldrig 0. Använd samma formel i hela matrisen.

**Förändring**
> Lägg till en kolumn med förändring mellan de två senaste åren i procent. Visa ".." om något av värdena saknas.

**Villkorsstyrd formatering**
> Markera med fet stil och ljus bakgrund de celler i matrisen som är högre än rikets värde samma år. Lägg en förklaring under tabellen.

**Pivottabell och utsnitt**
> Skapa en pivottabell på ett nytt blad från tblData med Kommun som rader, År som kolumner och medelvärdet av Värde, filtrerad på N21704. Visa tomma celler som "..".

Utsnittet läggs till manuellt (Pivottabellanalys > Infoga utsnitt), eftersom utsnitt inte är en dokumenterad Copilot-förmåga. Se `references/pivot-och-utsnitt.md`.

**Dashboard**
> Skapa ett blad Översikt med en listruta för kommun (dataverifiering mot kommunerna på bladet Kostnad), tre nyckeltalskort som hämtar senaste årets värde för vald kommun med INDEX och MATCH, och ett linjediagram med vald kommun och riket.

**Källa och definitioner**
> Lägg till ett blad Om data med källa, webbadress, hämtdatum, definitioner av nyckeltalen och kvalitetsnoter. Använd bara uppgifter som jag ger dig.

**Granskning**
> Gå igenom formlerna i arbetsboken och lista celler där en formel har skrivits över med ett tal, formler som avviker från resten av kolumnen, och tal som är inskrivna i formler.

## Kontrollera alltid

- Att Copilot använt rätt aggregering (medel eller summa) och rätt filter.
- Att tomma värden inte blivit 0.
- Att inga värden lagts till som inte finns i data.
- Att diagrammen har rubrik och axeltitlar.
- Kör granskningsskriptet på den färdiga filen i Copilot Chat eller Cowork om kodkörning finns.

# Kartor i Excel och PowerPoint med Copilot

Innehåll
1. Vad som fungerar var
2. Excel: fyllt kartdiagram
3. Excel: förbered data för skriptkartan
4. PowerPoint: infoga och beskriv kartan
5. Om du kör utanför appen

## 1. Vad som fungerar var

| Yta | Kartan görs med | Begränsning |
|---|---|---|
| Copilot Chat, agent, Cowork | `scripts/karta.py` i kodmiljön → PNG eller HTML | Filen finns bara under sessionen; inget nätverk – data måste finnas i underlaget |
| Copilot i Excel | Användaren infogar ett fyllt kartdiagram; Copilot hjälper att förbereda kolumnerna | Kartdiagram nämns inte bland Copilots dokumenterade förmågor; geokodning via Bing |
| Copilot i PowerPoint | Användaren infogar den färdiga PNG-bilden; Copilot skriver rubrik, alt-text och talarstöd | Copilot i PowerPoint ritar inga kartor ur data; att skript körs i PowerPoint-appen är inte dokumenterat |

## 2. Excel: fyllt kartdiagram

Excel för Microsoft 365 har kartdiagram (Infoga > Kartor > Fylld karta; menynamnen kan variera mellan versioner). Enligt Microsofts dokumentation:
- Diagrammet bygger på platsnamn som geokodas av tjänsten Bing Maps – att skapa eller uppdatera kartan kräver internetanslutning.
- Det passar länder, delstater/regioner, "counties" och postnummer; städer och adresser ritas inte som punkter.
- Tvetydiga namn ska kompletteras med en högre nivå i **egen kolumn**, t.ex. en kolumn "Land" med "Sverige".
- Värdekartor visar en färggradient; kategorikartor en färg per grupp.

Ärliga begränsningar för svenska kommuner (vår bedömning):
- Matchningen sker på **namn, inte kod**. Namn som finns på flera håll (Stockholm som kommun och län, orter med samma namn i andra länder) kan hamna fel eller saknas. Kontrollera varje område och läs Excels meddelande om hur många platser som inte kunde matchas.
- Gränserna kommer från Microsofts karttjänst, inte från SCB, och du kan inte välja projektion i SWEREF 99 TM eller lägga in egna gränser.
- Klassindelning, skyddade värden ("..") och "uppgift saknas" kan inte styras på samma sätt; ".." måste vara tom cell och syns då som saknad.
- Det finns ingen inzoomning för storstadsområdena.

Instruktion till Copilot och användaren:
1. Lägg data i en tabell med kolumnerna **Kommun** (namnet exakt enligt SCB, t.ex. "Upplands Väsby", "Malung-Sälen"), **Län**, **Land** = "Sverige" och värdekolumnen.
2. Ersätt ".." med tom cell och redovisa antalet skyddade värden i en not under diagrammet.
3. Infoga Fylld karta, kontrollera antalet omatchade platser och rätta namnen.
4. Lägg till rubrik med budskap, källa och år i diagrammet.

**Rekommendation:** när kartan ska vara exakt, publiceras eller ingå i ett beslutsunderlag – använd koder och skriptkartan (Copilot Chat eller Cowork) i stället.

## 3. Excel: förbered data för skriptkartan

Copilot i Excel kan hjälpa till att:
- formatera kommunkoder som text med fyra tecken (formel `=TEXT(A2;"0000")`) och länskoder med två;
- lägga till en kolumn med andel eller per 1 000 invånare (normalisering) när nämnaren finns i arbetsboken;
- markera dubbletter och tomma celler med villkorsstyrd formatering;
- spara bladet som CSV eller xlsx som sedan läses av `scripts/kodmatchning.py` i Copilot Chat eller Cowork.

Copilot får inte hitta på värden för kommuner som saknas.

## 4. PowerPoint: infoga och beskriv kartan

1. Skapa kartan som PNG i Copilot Chat eller Cowork (`python scripts/karta.py spec.json --out karta.png --dpi 200`) och ladda ner den.
2. I PowerPoint: Infoga > Bilder > Den här enheten. Placera kartan på en egen bild; stående kartor passar i en tvåspaltslayout med budskap och nyckeltal i den andra spalten.
3. Be Copilot i PowerPoint skriva bildrubriken som ett budskap och en alt-text: kartyp, vad som visas, högsta och lägsta område, klasserna och källan.
4. Behåll källraden i bilden. Beskär inte bort teckenförklaringen.
5. Lägg datatabellen i bilaga eller talaranteckningar om mottagaren behöver exakta värden.

## 5. Om du kör utanför appen

I Copilot Chat, agenter och Cowork körs skripten i kodmiljön utan nätverk. Data hämtas inte från Kolada eller SCB av skripten – användaren laddar upp ett uttag eller klistrar in värden. Leverera PNG (matplotlib) eller HTML; HTML-kartan kan öppnas i webbläsaren och delas på intranätet.

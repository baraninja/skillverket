# Tillgänglighetsanalys i Office med Copilot

## Excel
- Förbered servicepunkter som tabell med namn och koordinater (lat/lon eller SWEREF 99 TM E/N) och befolkning per ruta eller område. Formatera koder som text.
- Copilot i Excel kan räkna fågelvägen mellan koordinater i SWEREF 99 TM med formeln `=ROT((E2-E$1)^2+(N2-N$1)^2)` och sammanställa täckningstabellen (SUMMA.OM per gräns) när avstånden finns. Nätverksavstånd och kartan görs med skripten i Copilot Chat eller Cowork.
- Excels kartdiagram kan inte rita zoner eller avstånd.

## PowerPoint
- Infoga PNG-kartan från skriptet med alt-texten som skriptet skriver. Visa täckningen som ett stapeldiagram bredvid kartan (andel inom varje gräns) och skriv metoden i en fotnot.
- Vid jämförelse av alternativ: en bild per alternativ med samma gränser och färger, och en sammanfattande tabell.

## Word
- Lägg kartan med figurtext, täckningstabellen och metodnoten (metod, antaganden, befolkningsunderlag, kanteffekter, källor och licenser).

## Vad Copilot inte ska göra
- Uppskatta avstånd eller restider ur minnet eller från ortnamn.
- Placera servicepunkter utan koordinater från ett underlag.
- Använda kartplattformars restider eller kartbilder utan licens.

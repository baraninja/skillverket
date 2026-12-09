# DeSO- och RegSO-kartor i Office med Copilot

## Excel
- Excels fyllda kartdiagram geokodar på namn via Bing och känner inte igen DeSO- eller RegSO-koder. Använd det inte för statistikområden.
- Använd Excel för tabellen: en kolumn med kod (med suffix `_DeSO2025` om data kommer från SCB), täljare, nämnare och beräknad andel. Formatera kodkolumnen som text så att inledande nollor inte försvinner.
- Copilot i Excel kan hjälpa till att räkna andelar, sortera och markera områden under röjanderegeln (villkorsstyrd formatering). Kartan ritas sedan med skriptet i Copilot Chat eller Cowork.

## PowerPoint
- Infoga den färdiga PNG-kartan (`deso_karta.py … --out karta.png --dpi 200`). Lägg alt-texten som skriptet skriver ut i bildens alternativa text.
- En bild per budskap: kartan till vänster, två till tre meningar om mönstret och källan till höger. Be Copilot formulera texten utifrån skriptets utskrift av högsta och lägsta områden, inte utifrån bilden.

## Word
- Infoga kartan med figurtext (mått, år, källa) och lägg datatabellen som bilaga när beslutsfattare behöver exakta värden.

## Vad Copilot inte ska göra
- Rita gränser eller placera områden ur minnet.
- Gissa vilket DeSO en adress eller ett namn hör till.
- Ange värden för områden som saknas i underlaget.

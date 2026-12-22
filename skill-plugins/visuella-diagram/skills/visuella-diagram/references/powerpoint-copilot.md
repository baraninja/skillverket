# Diagram i PowerPoint och Microsoft 365 Copilot

## Skriptvägen (Copilot Chat, agenter, Cowork)

Kör `scripts/diagram.py spec.json --pptx diagram.pptx` i kodmiljön. Filen innehåller redigerbara former och kopplingslinjer som sitter fast i figurerna, teckenförklaring, rubrik och källa, och en textversion i anteckningarna. Det är den säkra vägen för simbanor, tjänstekartor, Gantt-scheman och organisationsscheman. Be användaren ladda ner filen eller spara den i OneDrive – den finns bara under sessionen.

## Instruktionsvägen (Copilot i PowerPoint)

Copilot i PowerPoint kan inte köra skillens skript i appen. För enkla diagram kan Copilot bygga med SmartArt och former:

| Diagram | SmartArt eller form i PowerPoint |
|---|---|
| Enkelt flöde, 3–7 steg | SmartArt Process (t.ex. "Grundläggande process") |
| Organisationsschema | SmartArt Hierarki ("Organisationsschema") |
| Tidslinje med få datum | SmartArt Process ("Grundläggande tidslinje") |
| Cykel | SmartArt Cykel |
| Makt/intresse-matris | SmartArt Matris ("Rutnätsmatris") eller fyra rektanglar och textrutor |
| RACI | Tabell med rollkolumner och bokstäverna R, A, C, I |

Simbanor, tjänstekartor och Gantt-scheman med beroenden blir sällan bra med SmartArt – använd skriptvägen.

### Promptmall

```
Skapa ett organisationsschema med SmartArt (Hierarki > Organisationsschema).
Översta rutan: Socialchef.
Under den: Individ- och familjeomsorg, Äldreomsorg, Funktionsstöd.
Stab (assistentruta) kopplad till Socialchef.
Under Individ- och familjeomsorg: Barn och unga, Vuxen och missbruk, Ekonomiskt bistånd.
Använd vår mall. Lägg till källraden "Underlag: [beslut, datum]" i liten text längst ned.
Lägg inte till rutor som inte finns i listan.
```

### Kontrollera alltid

- Att alla steg, roller och kopplingar finns med och inga har lagts till.
- Kopplingarnas riktning och etiketter (Ja/Nej).
- Läsordning och alt-text (Granska > Kontrollera tillgänglighet).

## Excel

Gantt-scheman i Excel kan byggas som villkorsstyrd formatering i ett rutnät (en kolumn per vecka) eller som staplat liggande stapeldiagram. Copilot i Excel kan hjälpa till med formlerna, men resultatet saknar beroendepilar och blir svårt att underhålla. För tidplaner som ska visas rekommenderas skriptet; för tidplaner som ska följas upp ett projektverktyg eller Microsoft Planner.

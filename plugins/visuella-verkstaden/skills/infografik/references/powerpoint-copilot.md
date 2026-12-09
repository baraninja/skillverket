# Infografik i PowerPoint och Microsoft 365 Copilot

## Två vägar

1. **Skriptvägen (Copilot Chat, agenter, Cowork):** kör `scripts/bygg_infografik.py` i kodmiljön och lämna en PPTX-fil. Alla former och textrutor är redigerbara, grupperade per modul och har alt-text. Det är den säkraste vägen när tal och layout ska vara exakta.
2. **Instruktionsvägen (Copilot i PowerPoint):** Copilot i PowerPoint bygger bilden med appens egna former, ikoner, SmartArt och diagram utifrån en noggrann beskrivning. Resultatet varierar mer och måste kontrolleras tal för tal.

## Instruktionsvägen steg för steg

Ge Copilot en sak i taget och kontrollera resultatet efter varje steg.

1. **Förbered innehållet först i chatten:** rubrik, underrubrik, de 3–6 talen med enhet, ordningen och källraden. Klistra in det ordagrant i prompten – låt inte Copilot hitta på tal.
2. **Layout:** "Skapa en bild med rubriken '…' överst. Under rubriken ett stort tal '10 605 529' med texten 'invånare i Sverige 2025'. Därunder tre lika breda kort i en rad med talen … och etiketterna … Sist en källrad i liten text: '…'."
3. **Ikoner:** "Lägg till en enkel ikon för personer ovanför första kortet. Använd PowerPoints inbyggda ikoner i en färg."
4. **Process och tidslinje:** "Gör om punktlistan till en SmartArt-tidslinje med fem steg" eller "Gör en grundläggande process-SmartArt med stegen …".
5. **Diagram:** "Infoga ett stapeldiagram med kategorierna … och värdena …. Ta bort stödlinjer, visa värdena på staplarna." Kontrollera i diagramdata att värdena stämmer.
6. **Designer/Designidéer** kan föreslå layouter. Välj en enkel; kontrollera att talen inte har flyttats eller förvanskats.
7. **Tillgänglighet:** "Lägg till alt-text för varje bild och diagram som beskriver budskapet." Kör sedan Granska > Kontrollera tillgänglighet.

### Promptmall för PowerPoint

```
Skapa en infografikbild i 16:9 med enbart redigerbara former och text.
Rubrik: [påstående]
Underrubrik: [mått, område, period]
Huvudtal: [tal + enhet] – [etikett]
Stödtal (tre kort i rad): [tal, etikett] / [tal, etikett] / [tal, etikett]
Källa längst ned i liten text: [källa, tabell, hämtdatum]
Använd vår mall/grafiska profil. En accentfärg, i övrigt grå. Inga stockfoton.
Ändra inte talen och lägg inte till egna tal.
```

## Helt för hand, utan Copilot och kodkörning

1. Utgå från organisationens mall och dispositionen från skillen (rubrik, moduler i läsordning, tal, etiketter, källrad).
2. Rubriken som textruta överst. Varje modul som ett kort: en rektangel, en stor textruta för talet och en mindre för etiketten. Gör korten lika breda och placera dem enligt dispositionen. Gruppera varje korts former.
3. Ikoner ur PowerPoints inbyggda ikoner, i en färg och alltid med text intill.
4. Steg och tidslinjer med SmartArt, till exempel en grundläggande process.
5. Staplar som infogat stapeldiagram. Skriv in värdena i diagramdata, låt axeln börja på noll och visa värdena på staplarna.
6. Källraden i liten text längst ned.
7. Alt-text på bilder och diagram, och Granska > Kontrollera tillgänglighet.

## Kontrollera alltid

- Varje tal mot underlaget (Copilot kan avrunda, byta format eller "förbättra" text).
- Att talen står med mellanslag som tusentalsavgränsare och decimalkomma.
- Att källraden finns kvar.
- Kontrast och läsordning (Granska > Kontrollera tillgänglighet).

## Begränsningar

- Copilot i PowerPoint kan inte köra skillens skript i appen (enligt nuvarande dokumentation). Bygg PPTX i Copilot Chat eller Cowork och öppna den i PowerPoint.
- Filer från kodmiljön finns bara under sessionen. Ladda ner dem eller spara till OneDrive.
- SmartArt passar listor, processer och enkla hierarkier – inte piktogram, isometri eller exakta proportioner.

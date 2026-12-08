---
name: dokumentanalys
description: Analyserar dokument som data – styrdokument, policyer, planer, protokoll, utredningar, rapporter, remissvar och verksamhetsberättelser – med kvalitativ innehållsanalys, idé- och ideologianalys och argumentationsanalys. Bygger kodningsram, jämför dokument mellan organisationer eller över tid och redovisar varje slutsats med exakt citat och platsangivelse (dokument, sida, avsnitt). Används när någon vill "gå igenom styrdokumenten", "jämföra kommunernas planer", "se hur målen har förändrats", "vad står det egentligen i protokollen", "analysera argumenten i utredningen" eller "hur beskrivs problemet i dokumenten". Bedömer dokumentens äkthet, sammanhang och syfte och skiljer vad dokumenten säger från vad som faktiskt görs.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Dokumentanalys

Hjälper dig att systematiskt ta reda på vad dokument säger, hur de säger det och hur de skiljer sig åt – med varje slutsats spårbar till en exakt plats i texten.

## När skillen passar

- Kartläggning av vad styrdokument, planer eller policyer innehåller (mål, ansvar, prioriteringar, begrepp).
- Jämförelse mellan organisationers dokument (t.ex. tio kommuners äldreomsorgsplaner) eller över tid (versioner av en strategi).
- Analys av hur ett problem beskrivs, vilka idéer och värden som finns i texten, eller hur argumentationen är uppbyggd.
- Genomgång av protokoll, rapporter eller utredningar för att hitta beslut, motiv och förändringar.

**Inte för:** granskning av styrdokument mot krav på styrkedjor och målstyrning (`styrdokumentsanalys`), tematisk analys av intervjuer eller fritextsvar (`tematisk-analys`), sammanställning av remissvar enligt Regeringskansliets praxis (`remissammanstallning`), källvärdering av enskilda påståenden (`kallkritik`, `faktagranskning`), rättslig tolkning av författningar (`rattsutredning`) eller automatisk klassificering av tusentals dokument (`textklassificering`).

## Grundregler

1. **Varje slutsats har en plats.** Ange dokument, sida och avsnitt (eller paragraf, punkt, rad) för varje belägg. Citat återges ordagrant; korta med [...] men ändra aldrig orden.
2. **Frånvaro är också ett fynd – men bara om du har läst allt.** "Dokumentet nämner inte X" får bara skrivas om hela dokumentet är genomläst och sökt. Har du bara sett delar: säg vilka.
3. **Dokument är inte verklighet.** Ett styrdokument visar vad som är beslutat eller avsett, inte vad som görs. Ett protokoll visar vad som protokollförts, inte allt som sades. Skriv "planen anger", inte "kommunen arbetar med".
4. **Tolkningen ska gå att pröva.** Redovisa kodningsram, analysfrågor och tolkningsregler så att någon annan kan göra om analysen. Skilj manifest innehåll (vad som står) från latent (tolkad mening) och märk tolkningar som tolkningar.
5. **Tillskriv inga avsikter.** Beskriv vad texten gör (argumenterar, prioriterar, utelämnar), inte vad författarna "egentligen vill", om inte underlaget visar det.

## Arbetsgång

Skala efter uppgiften:
- **Snabb** (ett eller två dokument, en fråga): läs, svara med citat och platsangivelse.
- **Standard** (en jämförelse eller kartläggning): steg 1–6 med kodningsram och jämförelsematris.
- **Fördjupad** (forskningsliknande, publicering): som standard + pilotkodning, dubbelkodning av urval och dokumenterade tolkningsbeslut.

### 1. Fråga och dokumenturval

Formulera analysfrågan och vilka dokument som ska ingå och varför (population av dokument, urvalskriterier, tidsperiod, version). Kontrollera att alla dokument är rätt version – antagen, inte remissversion – och notera beslutsdatum och beslutsinstans. Mall för dokumentförteckning i `templates/kodningsram.md`.

### 2. Bedöm dokumenten som källor

För varje dokument: vem har skrivit och beslutat det, när, för vilken mottagare och i vilket syfte (styra, informera, legitimera, uppfylla ett lagkrav)? Är det äkta och fullständigt (bilagor, ändringar)? Det påverkar vad dokumentet kan belägga. Se `references/metodik.md` avsnitt 1.

### 3. Välj analysmetod

| Fråga | Metod | Kännetecken |
|---|---|---|
| Vad innehåller dokumenten? Vilka teman, mål, åtgärder? | Kvalitativ innehållsanalys – konventionell (induktiv) | Kategorier från texten |
| Finns X, Y, Z enligt ett ramverk, lagkrav eller en teori? | Riktad innehållsanalys (deduktiv) | Kodningsram i förväg, öppen för nya kategorier |
| Hur ofta förekommer begrepp? Hur har språket ändrats? | Summativ innehållsanalys | Räkna, sedan tolka sammanhanget |
| Vilka värden, problembilder och lösningar uttrycks? | Idé- och ideologianalys | Analysdimensioner (t.ex. verklighetsbild, värden, handlingsförslag) |
| Håller argumenten? Vilka premisser bär slutsatsen? | Argumentationsanalys | Tes, argument, premisser, motargument, dolda premisser |

Säg vilken metod du använder och varför. Metodbeskrivningar i `references/metodik.md`.

### 4. Bygg och pröva kodningsramen

Definiera kategorier med beskrivning, kodningsregel (när används den, när inte) och ett exempel. Pilotkoda ett dokument, justera, och koda sedan alla dokument med samma ram. Notera textavsnitt som inte passar.

### 5. Koda och sammanställ

- Koda systematiskt hela dokumenten (eller de avgränsade avsnitten), med platsangivelse för varje kodning.
- Bygg en matris: dokument × kategorier, med citat eller kondenserad mening och plats i varje cell. Tom cell = "inte funnet vid genomläsning", inte "finns inte".
- Vid jämförelse över tid: jämför samma typ av dokument och avsnitt, och ange vad som tillkommit, försvunnit och omformulerats.

### 6. Tolka och pröva

Formulera mönster (likheter, skillnader, förändringar) och pröva dem mot matrisen. Sök aktivt efter dokument som avviker. Skilj mellan vad som står (manifest), vad det kan betyda (latent) och vad det säger om praktiken (oftast inget utan annat underlag).

## Verktygsläge

- **Med dokumenten i sessionen:** läs dem i sin helhet, eller säg vilka delar som lästs. Vid många eller långa dokument: dela upp, koda delvis och redovisa täckningen.
- **Med sökverktyg:** hämta dokument från officiella källor och ange URL och hämtningsdatum.
- **Utan dokument:** leverera analysfråga, urvalsplan och kodningsram. Beskriv aldrig innehållet i dokument du inte har läst.

## Leverans

1. **Sammanfattning** med huvudfynd och reservationer.
2. **Metod**: fråga, dokumentförteckning (titel, utgivare, datum, version, beslutsinstans), metod, kodningsram, vem som kodat, täckning.
3. **Resultat** per kategori eller analysdimension med citat och platsangivelse; jämförelsematris.
4. **Tolkning och begränsningar** – särskilt skillnaden mellan text och praktik.
5. **Bilaga:** kodningsram och spårbarhetstabell.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: varje citat finns ordagrant på angiven plats; frånvaropåståenden bygger på fullständig läsning; kodningsramen är redovisad; dokumentversioner stämmer.

## Mänsklig granskning

Ange alltid att: (1) en ansvarig utredare ska stämma av citat och platsangivelser mot originalen, (2) ett urval av kodningen ska kontrollkodas av en andra person när resultatet ska användas i beslut eller publiceras, (3) tolkningar av latent innehåll och ideologi ska granskas av någon med ämneskunskap, (4) dokumentversioner och beslutsstatus ska kontrolleras mot diariet eller beslutsprotokollet.

## Referensfiler

- `references/metodik.md` – dokument som källa, innehållsanalys (konventionell, riktad, summativ), idé- och ideologianalys, argumentationsanalys, jämförelser över tid. Läs vid steg 2–6.
- `references/kvalitetskriterier.md` – checklista och kända felrisker för AI-stöd.
- `references/svensk-kontext.md` – svenska dokumenttyper, var de finns och vad de kan belägga.
- `templates/kodningsram.md` – dokumentförteckning, kodningsram och jämförelsematris.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.
- `examples/exempel.md` – exempel: digitaliseringsstrategier i tre fiktiva kommuner.

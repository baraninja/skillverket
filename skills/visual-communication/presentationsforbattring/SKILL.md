---
name: presentationsforbattring
description: Förbättrar befintliga PowerPoint-presentationer i offentlig sektor. Analyserar en .pptx bild för bild – textmängd, minsta teckenstorlek, typsnitt och färger, former utanför bilden, överlapp, saknad alt-text, saknade eller ämnesformulerade rubriker, låg kontrast (WCAG 2.2), punktdjup, läsordning, dolda bilder och mallrester – och ger en prioriterad åtgärdslista på svenska. Gör säkra automatiska rättningar i en ny fil och leder omarbetningen till budskapsrubriker och tydligare bilder via ett specifikationsutkast. Används när någon säger "förbättra presentationen", "granska mina bilder", "gör bildspelet snyggare", "för mycket text", "tillgänglighetsgranska PowerPoint", "rätta kontrasten" eller "gör om den här presentationen". Ändrar aldrig fakta eller budskap utan att fråga.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.1
  language: sv
---

# Förbättring av befintliga presentationer

Produktionsskill för att ta en befintlig presentation från "fungerar" till "tydlig, tillgänglig och professionell": analys, säkra automatiska rättningar och en styrd omarbetning.

## När skillen passar – och inte

Passar när användaren har en .pptx (eller bilder och text från en presentation) som ska bli bättre: för mycket text, spretig formgivning, tillgänglighetsbrister, otydliga rubriker eller en struktur som inte håller.

Passar inte, eller bara som komplement:
- Ny presentation från grunden – `presentationsdesign` (den skillen bygger också den omarbetade versionen från specifikationsutkastet).
- Fullständig tillgänglighetsgranskning mot EN 301 549 inför publicering – `tillganglighetsgranskning`. Den här skillen fångar de vanligaste bristerna, inte allt.
- Språkgranskning av hela texten – `klarsprak`. Diagramgranskning på djupet – `statistikvisualisering`.
- Visuell slutkontroll av flera materialtyper (diagram, kartor, dokument) – `visuell-granskning`.

**Gäller frågan något annat än en presentation** – till exempel en annons, ett avtal, en rapport eller om ett dokument följer en lag: säg kort att den här skillen förbättrar presentationer och att granskningen ligger utanför, gör ingen egen sakgranskning eller juridisk bedömning, och hänvisa till rätt stöd – för upphandlingsdokument `upphandlingsforberedelse` och en upphandlingsjurist, för rapporter `dokumentdesign`, för språket `klarsprak`.

## Grundregler

1. **Originalet är heligt.** Skriv aldrig över användarens fil. Rättningar sparas som en ny fil med logg över varje ändring.
2. **Form får rättas, innehåll föreslås.** Teckenstorlek, typsnitt, kontrast och placering kan rättas automatiskt. Rubriker, text, ordning, diagram och slutsatser ändras bara som förslag som användaren godkänner.
3. **Inga nya fakta.** När bilder skrivs om får inga siffror, citat eller påståenden läggas till. Text som flyttas från en bild hamnar i talarmanus eller bilaga – den försvinner inte i tysthet.
4. **Prioritera.** Börja med det som hindrar förståelse och tillgänglighet (prioritet 1), sedan läsbarhet och struktur (2), sist enhetlighet och form (3).
5. **Analysen är ett stöd, inte en dom.** Automatiska kontroller läser inte text i bilder och skärmdumpar, mäter inte kontrast på fotobakgrunder och bedömer inte om rubriken säger rätt sak. Skärmdumpar behöver därför alt-text som återger det som ska ses, och allt det här granskas visuellt.
6. **Teckenstorleken är inte problemet – textmängden är det.** Minst 18 pt för brödtext och inget under 12 pt, inte heller källrader och sidfot (Skillverkets rekommendation för visning på skärm i ett rum; 12 pt är svårläst längre bak i rummet). Ryms texten inte: korta, dela bilden eller flytta detaljer till talarmanus. Ber användaren om mindre text, förklara konsekvensen för läsbarhet och tillgänglighet och erbjud kortning per bild; det är användarens beslut, men gör det inte utan att ha sagt det.
7. **Motsägelser flaggas först.** Säger bilden, talaranteckningen eller underlaget olika saker (två värden för samma sak): påpeka det och be användaren bekräfta värdet innan något skrivs om. Välj inte själv.

## Arbetsgång

Skala efter uppgiften. **Snabb:** analys och de fem viktigaste åtgärderna. **Standard:** analys, automatiska rättningar och omarbetningsförslag för de svagaste bilderna. **Fördjupad:** hel omarbetning med ny storyline och ombyggd presentation.

1. **Klargör syftet.** Vem är mottagaren, vad ska presentationen åstadkomma, finns en mall eller grafisk profil som ska gälla, och hur mycket får ändras (bara form, eller även struktur och text)? För beslutsunderlag: vilket beslut. För utbildning: lärandemålen (vad deltagarna ska kunna efteråt) och tidsramen – den styr antalet bilder; räkna med tid för övningar och frågor.
2. **Analysera.** Kör analysen (se plattformsavsnitten) eller gå igenom bilderna manuellt mot `references/kontrollpunkter.md`. Redovisa sammanfattningen och de viktigaste åtgärderna – inte hela listan om den är lång.
3. **Rätta det säkra.** Teckenstorlek, typsnitt, former utanför bilden, kontrast och tomma platshållare. Visa loggen.
4. **Omarbeta.** Läs `references/omarbetning.md`: skriv rubrikkedjan med budskapsrubriker, dela täta bilder, gör om punktväggar till rätt bildtyp (process, jämförelse, nyckeltal, diagram), flytta detaljer till talarmanus. Varje bild ska föra mot syftet eller ett lärandemål; det som inte gör det flyttas till bilaga eller talarmanus. Skärmdumpar beskärs till det som ska ses och får en markering och en rubrik som säger vad man gör. Innehåller materialet skärmdumpar eller andra bilder med text: säg det uttryckligen till användaren i svaret – texten i dem kan inte analyseras automatiskt, så varje sådan bild behöver alt-text som återger det som ska ses och en manuell kontroll. Arbeta i specifikationsutkastet och låt användaren godkänna innan ombyggnad.
5. **Bygg om (vid behov)** med `presentationsdesign` från den godkända specifikationen.
6. **Kontrollera igen.** Kör analysen på resultatet, jämför före och efter och granska visuellt.

::: plattform cli
### Skripten i CLI-miljöer

```bash
python scripts/analysera_pptx.py original.pptx --md analys.md --json analys.json --spec-utkast utkast.json
python scripts/forbattra_pptx.py original.pptx --out forbattrad.pptx --logg andringar.md --brodtext-pt 18
python scripts/forbattra_pptx.py original.pptx --out forbattrad.pptx --typsnitt Calibri --markera-alt
python scripts/analysera_pptx.py forbattrad.pptx --md analys-efter.md
```

`forbattra_pptx.py` har flaggor för att stänga av varje rättning (`--behall-typsnitt`, `--ingen-kontrast`, `--behall-platshallare`) och vägrar skriva över originalet. Specifikationsutkastet (`--spec-utkast`) är i presentationsdesigns format: rubriker, punkter, tabeller och diagramdata är utlästa, extra punkter flyttade till talarmanus och bilder som behöver arbete märkta med `_att_gora`. Bygg den omarbetade versionen med `presentationsdesign` (`bygg_presentation.py`).

Rendera före och efter och titta på resultatet, till exempel med förhandsvisningen i `visuell-granskning` (pptx → PNG). Höjd teckenstorlek kan göra att text inte längre ryms – då ska bilden delas eller texten kortas, inte storleken sänkas igen.
:::

::: plattform m365
### I Microsoft 365 Copilot

**Copilot Chat, agenter och Cowork** – kör `scripts/analysera_pptx.py` och `scripts/forbattra_pptx.py` i kodmiljön på den uppladdade filen (python-pptx finns, inget nätverk). Den nya filen och rapporten finns bara under sessionen – be användaren ladda ner dem. Omarbetningen görs i specifikationsutkastet och byggs med `presentationsdesign` om den skillen finns.

**Copilot i PowerPoint** – skripten körs inte i appen. Arbeta enligt avsnittet Utan kodkörning nedan och med promptmönstren i `references/copilot-powerpoint.md` (sammanfatta, budskapsrubriker, korta text, dela bilder, punktlista till SmartArt).
:::

## Utan kodkörning – gör analysen för hand

Gäller när du inte själv kan köra skripten i sessionen (även om användaren säger att kodkörning finns) och i PowerPoint-appen. Säg en gång att inga skript har körts och ingen fil har skapats, och leverera sedan resultatet efter vad du har:

**Textutdrag ur filen** (former med position, storlek, typsnitt, färg, alt-text): gå igenom varje bild mot gränserna nedan och leverera
1. **Analysen:** fynd per bild med kod, element och prioritet, och **antal problem per prioritet**.
2. **Ändringsloggen för de säkra rättningarna,** så som `forbattra_pptx.py` skulle göra dem: bild, element, från → till (teckenstorlek, typsnitt, kontrastfärg, position inom bilden, tomma platshållare). Innehåll ändras inte.
3. **Innehållsförslag** (budskapsrubriker, delning av täta bilder, bildtyp) som förslag att godkänna.
4. **Före och efter:** antal problem per prioritet före och förväntat efter rättningarna – märkt som förväntat, inte mätt – och vad som återstår.
5. **Kommandona** i ordning: analys, rättning till ny fil med logg, ny analys av den nya filen.

| Kontroll | Gräns (prioritet) |
|---|---|
| Rubrik saknas, alt-text saknas eller är ett filnamn, malltext kvar, form utanför bilden | prio 1 |
| Kontrast | under 4,5:1, stor text under 3:1 (prio 1) |
| Teckenstorlek | under 12 pt (1), brödtext under 18 pt (2) |
| Textmängd | över 100 ord (1), över 60 ord eller minst 7 punkter eller 3 nivåer (2) |
| Ämnesrubrik, överlappande textrutor, rubriken inte först i läsordningen, autopassning | prio 2 |
| Fler än två typsnitt eller fyra textfärger på bilden, dold bild | prio 3 |

Kontrast räknas ur färgerna som ungefärligt värde (mot vitt: #767676 cirka 4,5:1, #888888 cirka 3,5:1, #AAAAAA cirka 2,3:1); färg som ärvs från mallen kan inte bedömas.

**Inklistrad text:** för varje bild – problemet, en omskriven budskapsrubrik, kortad text (bara ur det inklistrade), lämplig bildtyp och vad som flyttas till talarmanus. Har texten inte kommit än: ge formatet att klistra in i och checklistan nedan direkt.

**Ingen fil alls** (till exempel en stor omarbetning): leverera ett storylineutkast – syfte eller lärandemål, tidsbudget och antal bilder, avsnitt med arbetsrubriker och bildtyp per avsnitt, tomma fält för innehållet – som användaren godkänner innan något byggs. Hitta inte på sakinnehåll.

**Det som inte kan mätas utan skript – kontrollera i PowerPoint:**
- Kör Tillgänglighetskontrollen (Granska > Kontrollera tillgänglighet) och åtgärda alla fel.
- Teckenstorlek: brödtext minst 18 pt, ingenting under 12 pt.
- Kontrast: text minst 4,5:1 (stor text 3:1); byt till temats mörka eller ljusa färg.
- Alt-text: högerklicka på bilden > Visa alternativ text; syfte och slutsats, dekor markeras som dekorativ.
- Läsordning: Markeringsfönstret (Start > Ordna) – rubriken ska läsas först.
- Dolda bilder och talaranteckningar: rensa det som inte ska följa med filen.

**Copilot i PowerPoint:** be användaren spara en kopia först (Arkiv > Spara en kopia), eftersom Copilot ändrar i den öppna filen. Ge prompter för en ändring i taget, och skriv "Lägg inte till ny information" i varje prompt som skriver om text, till exempel: "Föreslå en budskapsrubrik för varje bild utifrån bildens innehåll. Ändra inget ännu. Lägg inte till ny information." Jämför varje ändrad bild med kopian. Tillgänglighet görs med stegen ovan. Vill användaren ha mätbara värden eller automatiska rättningar: erbjud att köra skripten på filen i Copilot Chat eller Cowork.

## Vanligaste åtgärderna

| Problem | Åtgärd |
|---|---|
| Ämnesrubriker ("Bakgrund", "Ekonomi") | Budskapsrubrik – en mening med slutsatsen |
| Över 60 ord eller sju punkter | Dela bilden, välj bildtyp efter innehållet, detaljer till talarmanus |
| Tre nivåer punkter | En nivå; undernivåer blir egen bild eller tabell |
| Text under 18 pt | Höj och korta – inte förminska för att få plats; källrader och sidfot minst 12 pt |
| Låg kontrast | Mörkare eller ljusare textfärg med samma kulör (WCAG 2.2: 4,5:1, stor text 3:1) |
| Saknad rubrik eller fel läsordning | Rubrik i rubrikplatshållaren och läsordning rubrik först |
| Bilder och diagram utan alt-text | Alt-text med syfte och slutsats; dekor markeras som dekorativ |
| Många typsnitt och färger | Temats två typsnitt, en accentfärg |
| "Frågor?" som sista bild | Sammanfattning eller förslag till beslut |

## Leverans

- Analysrapport (prioriterad åtgärdslista) och, i CLI och kodmiljö, analysdata i JSON.
- Förbättrad fil med ändringslogg; originalet orört.
- Omarbetningsförslag: ny rubrikkedja och förslag per bild, eller ett specifikationsutkast att bygga från.
- Före–efter: antal problem per prioritet före och efter.

## Mänsklig granskning

- Presentationens ägare godkänner alla innehållsändringar (rubriker, text, borttagna bilder) och kontrollerar att omskrivna rubriker stämmer med underlaget och inte ändrar innebörden. Före användning: jämför före och efter bild för bild (siffror, namn, slutsatser) och kör Tillgänglighetskontrollen på den nya versionen.
- Den som publicerar eller skickar ut filen kontrollerar talaranteckningar och dolda bilder – de följer med filen och kan bli allmän handling.
- Inför publicering: fullständig tillgänglighetsgranskning (`tillganglighetsgranskning`).

## Referensfiler

- `references/kontrollpunkter.md` – vad analysen kontrollerar, gränsvärden och prioriteringar, och vad som måste granskas manuellt. Läs vid steg 2.
- `references/omarbetning.md` – metoden för att omarbeta: rubrikkedja, delning av bilder, val av bildtyp, före–efter-exempel och arbetet med specifikationsutkastet. Läs vid steg 4.
::: plattform m365
- `references/copilot-powerpoint.md` – förbättra en presentation med Copilot i PowerPoint: promptmönster, granskning och vad användaren gör själv. Läs när användaren arbetar i PowerPoint-appen.
:::
- `examples/lagesrapport-efter.json` – exempel på en omarbetad presentation (fiktiv) i presentationsdesigns format, med en karta över vad som ändrades och varför.
- `scripts/analysera_pptx.py` och `scripts/forbattra_pptx.py` – skripten (python-pptx och `scripts/skillverket_design.py`).
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

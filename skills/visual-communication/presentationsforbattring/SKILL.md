---
name: presentationsforbattring
description: Förbättrar befintliga PowerPoint-presentationer i offentlig sektor. Analyserar en .pptx bild för bild – textmängd, minsta teckenstorlek, typsnitt och färger, former utanför bilden, överlapp, saknad alt-text, saknade eller ämnesformulerade rubriker, låg kontrast (WCAG 2.2), punktdjup, läsordning, dolda bilder och mallrester – och ger en prioriterad åtgärdslista på svenska. Gör säkra automatiska rättningar i en ny fil och leder omarbetningen till budskapsrubriker och tydligare bilder via ett specifikationsutkast. Används när någon säger "förbättra presentationen", "granska mina bilder", "gör bildspelet snyggare", "för mycket text", "tillgänglighetsgranska PowerPoint", "rätta kontrasten" eller "gör om den här presentationen". Ändrar aldrig fakta eller budskap utan att fråga.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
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

## Grundregler

1. **Originalet är heligt.** Skriv aldrig över användarens fil. Rättningar sparas som en ny fil med logg över varje ändring.
2. **Form får rättas, innehåll föreslås.** Teckenstorlek, typsnitt, kontrast och placering kan rättas automatiskt. Rubriker, text, ordning, diagram och slutsatser ändras bara som förslag som användaren godkänner.
3. **Inga nya fakta.** När bilder skrivs om får inga siffror, citat eller påståenden läggas till. Text som flyttas från en bild hamnar i talarmanus eller bilaga – den försvinner inte i tysthet.
4. **Prioritera.** Börja med det som hindrar förståelse och tillgänglighet (prioritet 1), sedan läsbarhet och struktur (2), sist enhetlighet och form (3).
5. **Analysen är ett stöd, inte en dom.** Automatiska kontroller missar text i bilder, kontrast på fotobakgrunder och om rubriken faktiskt säger rätt sak. Granska alltid visuellt.

## Arbetsgång

Skala efter uppgiften. **Snabb:** analys och de fem viktigaste åtgärderna. **Standard:** analys, automatiska rättningar och omarbetningsförslag för de svagaste bilderna. **Fördjupad:** hel omarbetning med ny storyline och ombyggd presentation.

1. **Klargör syftet.** Vem är mottagaren, vad ska presentationen åstadkomma, finns en mall eller grafisk profil som ska gälla, och hur mycket får ändras (bara form, eller även struktur och text)?
2. **Analysera.** Kör analysen (se plattformsavsnitten) eller gå igenom bilderna manuellt mot `references/kontrollpunkter.md`. Redovisa sammanfattningen och de viktigaste åtgärderna – inte hela listan om den är lång.
3. **Rätta det säkra.** Teckenstorlek, typsnitt, former utanför bilden, kontrast och tomma platshållare. Visa loggen.
4. **Omarbeta.** Läs `references/omarbetning.md`: skriv rubrikkedjan med budskapsrubriker, dela täta bilder, gör om punktväggar till rätt bildtyp (process, jämförelse, nyckeltal, diagram), flytta detaljer till talarmanus. Arbeta i specifikationsutkastet och låt användaren godkänna innan ombyggnad.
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

**Copilot i PowerPoint** – skripten körs inte i appen. Arbeta med Copilots egna funktioner enligt `references/copilot-powerpoint.md`: be Copilot sammanfatta presentationen, skriva om rubriker till budskap, korta text, flytta detaljer till nya bilder och göra om punktlistor till SmartArt. Kontrollera varje ändrad bild mot originalet. Användaren kör själv Tillgänglighetskontrollen (Granska > Kontrollera tillgänglighet) och rättar läsordning och alt-text i markeringsfönstret.
:::

**Utan kodkörning** (nivå 2): granska utifrån bilder eller inklistrad text mot `references/kontrollpunkter.md`, ge en prioriterad åtgärdslista och omskrivna rubriker och texter bild för bild. Säg att mått som teckenstorlek och kontrast inte har kunnat mätas.

## Vanligaste åtgärderna

| Problem | Åtgärd |
|---|---|
| Ämnesrubriker ("Bakgrund", "Ekonomi") | Budskapsrubrik – en mening med slutsatsen |
| Över 60 ord eller sju punkter | Dela bilden, välj bildtyp efter innehållet, detaljer till talarmanus |
| Tre nivåer punkter | En nivå; undernivåer blir egen bild eller tabell |
| Text under 18 pt | Höj och korta – inte förminska för att få plats |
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

- Presentationens ägare godkänner alla innehållsändringar (rubriker, text, borttagna bilder).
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

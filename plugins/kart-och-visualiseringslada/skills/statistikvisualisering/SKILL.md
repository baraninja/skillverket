---
name: statistikvisualisering
description: Hjälper till att välja och utforma diagram och tabeller för statistik i offentlig sektor – diagramtyp efter budskap (jämförelse, utveckling över tid, fördelning, sammansättning, samband, geografi), axlar och nollpunkt, småmultiplar, färg och tillgänglighet (färgblindsäkra paletter, alt-text, datatabell), rubriker, källangivelse, osäkerhet och svensk sifferformatering. Används när någon ska göra ett diagram till en rapport, ett nämndunderlag eller en presentation, undrar vilket diagram som passar, vill granska om en graf är vilseledande eller behöver göra diagram tillgängliga. Kan ge kod (matplotlib, plotly) men påstår aldrig att ett diagram är ritat om koden inte har körts.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Statistikvisualisering och diagramval

Hjälper dig att visa statistik så att budskapet går fram, siffrorna inte förvrängs och alla kan ta del av dem.

## När skillen passar

- "Vilket diagram ska jag använda för …?" inför en rapport, ett nämndunderlag, en årsredovisning eller en presentation.
- Granskning av befintliga diagram: är de tydliga, korrekta, tillgängliga – eller vilseledande?
- Utformning av rubrik, axlar, färger, källangivelse, alt-text och datatabell.
- Visning av osäkerhet (konfidensintervall, prognosintervall, små tal).
- Kod för diagram (matplotlib, plotly) när användaren vill ha det och verktyg finns.

**Inte för:** själva analysen av data (använd `statistisk-analys`), kartor med geografisk analys (`kartvisualisering`), tillgänglighetsgranskning av hela webbplatser eller dokument (`tillganglighetsgranskning`), bildspelets helhet (`presentationsdesign`) eller att avgöra om tabeller röjer enskilda (`rojanderiskbedomning`).

## Grundregler

1. **Budskapet först.** Formulera vad diagrammet ska visa i en mening innan du väljer form. Saknas ett budskap är en tabell ofta bättre.
2. **Förvräng inte.** Stapel- och ytdiagram börjar på noll. Avvikelser från konventioner ska vara motiverade och synliga.
3. **Färg får aldrig bära information ensam.** Komplettera med direktetiketter, mönster eller placering.
4. **Varje diagram har en textversion.** Alt-text som säger budskapet och en tillgänglig datatabell eller beskrivning.
5. **Hitta inte på data.** Använd bara siffror från underlaget. Exempeldata märks som påhittade.
6. **Säg vad som faktiskt har gjorts.** Har du inte kört koden: säg att diagrammet inte är ritat eller kontrollerat och att användaren behöver köra och granska det.

## Arbetsgång

Skala efter uppgiften. En snabb fråga ("stapel eller linje?") får ett kort svar med motivering. Ett helt diagrampaket till en rapport får hela arbetsgången.

### 1. Klargör budskap, mottagare och kanal
Fråga bara efter det som saknas: vad ska läsaren förstå eller göra, vilka läser (förtroendevalda, allmänhet, analytiker), var publiceras det (tryck, webb, bildspel, Excel). Webb och digitala dokument från offentliga aktörer omfattas av krav på digital tillgänglighet.

### 2. Välj diagram efter budskap

| Budskap | Förstahandsval | Undvik |
|---|---|---|
| Jämförelse mellan kategorier | Liggande stapel, sorterad | 3D, cirkel med många delar |
| Utveckling över tid | Linjediagram (stapel vid få tidpunkter) | Ojämna tidsintervall utan markering |
| Fördelning | Histogram, lådagram, prickdiagram | Medelvärde utan spridning |
| Sammansättning (del av helhet) | Staplad stapel 100 %, cirkel bara vid 2–4 delar med en dominerande | Många staplade serier |
| Samband | Punktdiagram (scatter) | Dubbla y-axlar |
| Rangordning med osäkerhet | Prickdiagram med intervall | Ranglista utan osäkerhet |
| Geografi | Karta (koropleth med normaliserade tal) eller stapel per område | Absoluta tal på karta |
| Många grupper över tid | Småmultiplar med samma skala | Spagettidiagram |
| Exakta värden behövs | Tabell | Diagram med alla värden utskrivna |

Fördjupning och fler fall: `references/metodik.md` avsnitt 1–2.

### 3. Utforma
- **Rubrik som säger budskapet** ("Andelen behöriga ökade 2022–2025"), underrubrik med mått, enhet, population och period.
- **Axlar:** märk med enhet. Staplar från noll. Linjer får ha bruten axel om det är tydligt markerat och motiverat. Samma skala i småmultiplar.
- **Etiketter:** direktetiketter i stället för förklaringsruta när det går. Vågrät text.
- **Färg:** så få färger som möjligt, en accentfärg för det viktiga, grått för resten. Kontrast minst 3:1 mot bakgrund och mellan intilliggande färger, 4,5:1 för text. Pröva i gråskala.
- **Källa och not:** "Källa: …" med år och eventuell bearbetning ("egen bearbetning"). Fotnot för definitionsändringar, tidsseriebrott och sekretessmarkerade värden.
- **Svensk sifferformatering:** decimalkomma, mellanrum som tusentalsavgränsare, ett mellanrum före %-tecken. Se `references/svensk-kontext.md`.

### 4. Visa osäkerhet och brister
Konfidens- eller prognosintervall som band eller felstaplar, förklarade i klartext. Markera tidsseriebrott, preliminära värden, saknade och sekretessmarkerade värden (saknat är inte noll). Små grupper: visa antal eller slå ihop. Se `references/metodik.md` avsnitt 4.

### 5. Gör tillgängligt
Alt-text som anger diagramtyp och huvudbudskap (1–2 meningar), datatabell eller länkad nedladdning, inga budskap som bara finns i färg. Mall: `templates/diagramspecifikation.md`.

### 6. Granska mot vanliga fel
Gå igenom `references/kvalitetskriterier.md`, särskilt listan över vilseledande grepp (avkortad stapelaxel, dubbla axlar, ojämna tidsintervall, ytor som skalas fel, körsbärsplockade perioder, absoluta tal där andelar behövs).

## Kod (kapacitetsnivå 3)

- **Med kodverktyg:** skriv koden, kör den, granska resultatet (axlar, etiketter, kontrast) och redovisa vad som kontrollerats. Spara bilden och datatabellen.
- **Utan kodverktyg:** leverera en diagramspecifikation (`templates/diagramspecifikation.md`) och vid behov kod som användaren själv kör. Skriv tydligt: "Koden är inte körd – kontrollera resultatet."
- Ställ in svensk formatering (decimalkomma, tusentalsmellanrum) i koden, se `references/metodik.md` avsnitt 5.

## Visuell produktion

Den här skillen väljer och granskar diagram. Själva produktionen görs av andra skills: `avancerade-diagram` (bland annat sankey, heatmap, befolkningspyramid och osäkerhetsband som SVG, PNG eller interaktiv HTML), `kartvisualisering` (kommun- och länskartor), `dashboarddesign`, `excel-rapport` (native Excel-diagram) och `presentationsdesign` (native PowerPoint-diagram). Den färdiga grafiken granskas med `visuell-granskning`.

## Leverans

Anpassa efter frågan. Standard för ett diagram:
1. Budskap i en mening och rekommenderad diagramtyp med motivering (och vad som valts bort).
2. Specifikation: rubrik, underrubrik, axlar, skala, sortering, färger, etiketter, källa, fotnoter.
3. Alt-text och plan för datatabell.
4. Risker för feltolkning och hur de hanteras.
5. Eventuell kod, märkt som körd eller inte körd.

Vid granskning: lista fynd i prioritetsordning (förvränger – försvårar – kosmetiskt) med konkret förbättring.

## Mänsklig granskning

Ange att (1) siffrorna i diagrammet ska stämmas av mot källdata av den som äger analysen, (2) diagram som publiceras externt bör testas på någon ur målgruppen och tillgänglighetsgranskas (gärna med skärmläsare), (3) diagram med små tal eller känsliga grupper granskas för röjanderisk innan publicering, (4) budskapsrubriker i politiska underlag granskas för saklighet så att de inte drar starkare slutsatser än data bär.

## Referensfiler

- `references/metodik.md` – diagramval i detalj, småmultiplar, osäkerhet, tabeller, kodinställningar. Läs vid steg 2–5.
- `references/kvalitetskriterier.md` – granskningslista och vilseledande grepp. Läs vid steg 6 och vid granskningsuppdrag.
- `references/svensk-kontext.md` – sifferformatering enligt Myndigheternas skrivregler, tillgänglighetskrav, källangivelse för svenska datakällor.
- `references/begransningar.md` – vad AI-stödet kan och inte kan göra med diagram.
- `templates/diagramspecifikation.md` – mall för specifikation, alt-text och datatabell.
- `examples/exempel.md` – exempel: väntetider i hemtjänst till en nämnd.
- `references/kallor.md` – metodkällor.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

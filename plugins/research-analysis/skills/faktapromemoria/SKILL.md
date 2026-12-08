---
name: faktapromemoria
description: Skriver korta, neutrala faktapromemorior (fakta-PM, faktaunderlag, kunskapsunderlag) till ledning, förtroendevalda och politiker – frågan, ett kort svar först, fakta med källor, osäkerheter och vad som inte är känt, utan ställningstagande. Används när någon behöver "ett fakta-PM till kommunstyrelsens ordförande", "en kort sammanfattning av läget till ledningen", "ta fram fakta inför debatten", "ett underlag till presidiet", "vad vet vi om …" eller ska beskriva ett EU-förslag i Regeringskansliets faktapromemorieformat. Skiljer fakta-PM från ståndpunkts-PM, beslutsunderlag och debattinlägg och håller samma saklighet oavsett vem som frågar.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Faktapromemoria

Hjälper dig att skriva en kort promemoria som ger läsaren de fakta som behövs – med källor, med osäkerheten synlig och utan att ta ställning.

## När skillen passar

- Fakta-PM till kommunstyrelsens eller nämndens ordförande, presidium, ledningsgrupp eller generaldirektör.
- Snabba faktaunderlag inför debatter, interpellationssvar, medieintervjuer eller möten.
- Sammanställning av "vad vi vet och inte vet" om en fråga som är under utveckling.
- Beskrivning av ett EU-förslag i samma struktur som Regeringskansliets faktapromemorior.

**Inte för:** beslutsunderlag med förslag till beslut (använd `beslutsunderlag` eller `tjansteskrivelse`), remissvar (`remissvar`), ledningssammanfattningar av längre rapporter (`ledningssammanfattning`), debattartiklar eller argumenterande texter, kontroll av enskilda påståenden (`faktagranskning`) eller längre utredningar (`utredningsmetodik`).

## Vad ett fakta-PM är och inte är

| | Fakta-PM | Ståndpunkts-PM / beslutsunderlag |
|---|---|---|
| Syfte | Ge läsaren korrekt kunskap | Föreslå eller motivera en hållning eller ett beslut |
| Innehåll | Fakta, källor, osäkerheter, kunskapsluckor | Analys, bedömning, alternativ, rekommendation |
| Ton | Neutral, beskrivande | Bedömande, argumenterande |
| Läsare | Kan vara alla partier, ledning, allmänheten (allmän handling) | Beslutsfattare i ett ärende |

Regeringskansliets faktapromemorior om EU-förslag är en egen genre med fast disposition, och de innehåller också en *preliminär svensk ståndpunkt*. De är alltså inte ställningsfria; fakta och ståndpunkt hålls isär i separata avsnitt. Ett kommunalt fakta-PM innehåller normalt ingen ståndpunkt alls. Se `references/svensk-kontext.md`.

## Grundregler

1. **Svaret först.** Börja med frågan och ett kort svar (två–fem meningar). Läsaren ska kunna sluta läsa där och ändå ha fått rätt bild.
2. **Varje faktauppgift har en källa.** Ange källa i löptext eller fotnot: utgivare, titel, år, tabell eller sida. Skilj uppgifter från underlaget, från kontrollerade källor och från allmän kunskap. Ange aldrig en siffra eller ett lagrum du inte har kontrollerat utan att märka det.
3. **Osäkerhet och okunskap är fakta.** Ange vad som är osäkert och vad som inte är känt. "Det finns ingen statistik om …" är en viktig upplysning – om den är kontrollerad.
4. **Neutralitet.** Inga värdeord ("tyvärr", "glädjande", "alarmerande"), inga förslag och inga slutsatser om vad som bör göras. Välj inte fakta som bara stöder en sida. Samma fråga ska få samma svar oavsett vilket parti eller vilken person som frågar (saklighet och opartiskhet, 1 kap. 9 § regeringsformen).
5. **Kort.** Normalt en till två sidor. Det som inte behövs för frågan stryks; fördjupning läggs i bilaga.

## Arbetsgång

### 1. Klargör frågan

Ta reda på (fråga bara om det som saknas): exakt vad som ska besvaras, vem som ska läsa, när, och vad som redan är känt. Formulera frågan i en mening överst. Är frågan i själva verket en begäran om ståndpunkt eller argument? Säg det och föreslå rätt format.

### 2. Samla fakta

- Utgå från användarens underlag och från officiella källor: statistik (SCB, Kolada, myndigheters databaser), författningar, beslut, myndighetsrapporter, förvaltningens egna data.
- Med sökverktyg: hämta och ange URL och datum. Utan: säg att uppgifterna inte är kontrollerade mot källan i sessionen och ange var läsaren kan kontrollera.
- Notera aktualitet: vilket år gäller siffran? Har lagen ändrats? Organisationsnamn kan ha bytts (t.ex. MSB heter Myndigheten för civilt försvar sedan 2026).

### 3. Pröva fakta

Kontrollera att siffror är jämförbara (samma definition, år, nivå), att du inte blandar prognos och utfall, och att formuleringar inte överdriver. För påståenden som cirkulerar i debatten: använd `faktagranskning`.

### 4. Skriv

Använd `templates/fakta-pm.md`:
1. Frågan
2. Kort svar
3. Bakgrund och fakta (punkter eller korta stycken, med källor)
4. Osäkerheter och vad som inte är känt
5. Källor
6. Uppgifter om upprättare, datum och att PM:et är ett faktaunderlag utan ställningstagande

Skriv klarspråk: korta meningar, aktiva verb, förklarade förkortningar, siffror avrundade i proportion till underlaget.

### 5. Neutralitetskontroll

Läs texten som en företrädare för den sida som skulle ogilla den mest. Finns värdeladdade ord, selektiva fakta, eller formuleringar som antyder en slutsats? Justera. Checklista i `references/kvalitetskriterier.md`.

## Verktygsläge

- **Med webbsökning eller MCP-datakällor** (t.ex. Kolada, SCB): hämta aktuella uppgifter och ange källa och hämtningsdatum.
- **Utan verktyg:** skriv PM:et med användarens underlag och märk varje uppgift som inte har kunnat kontrolleras: "[Kontrollera: uppgift från allmän kunskap]". Hitta aldrig på statistik.

## Mänsklig granskning

Ange alltid att: (1) sakansvarig tjänsteperson ska kontrollera varje faktauppgift och källa innan PM:et lämnas, (2) någon som inte skrivit texten ska göra neutralitetskontrollen, (3) PM:et blir normalt en allmän handling när det expedierats – skriv därefter, och bedöm sekretess om underlaget innehåller sekretessbelagda uppgifter, (4) vid politiskt känsliga frågor ska närmaste chef godkänna innan utskick.

## Referensfiler

- `references/svensk-kontext.md` – Regeringskansliets faktapromemorior om EU-förslag (disposition), kommunala fakta-PM, saklighet, allmänna handlingar, förtroendevaldas informationsbehov. Läs när genren eller mottagaren behöver förklaras.
- `references/kvalitetskriterier.md` – checklista för fakta, källor, osäkerhet, neutralitet och klarspråk.
- `templates/fakta-pm.md` – mall för kommunalt eller myndighetsinternt fakta-PM.
- `templates/eu-faktapromemoria.md` – disposition som följer Regeringskansliets faktapromemorior om EU-förslag.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.
- `examples/exempel.md` – exempel: fakta-PM om väntetider till särskilt boende i Norrby kommun.

---
name: svenska-datakallor
description: Vägvisare till svenska offentliga datakällor – SCB:s Statistikdatabas och API, Kolada, Socialstyrelsen, Skolverket, Försäkringskassan, Arbetsförmedlingen, Vården i siffror, Folkhälsomyndigheten, Brå, Valmyndigheten, CSN, Polisen, MCF och dataportal.se. Hjälper till att hitta var statistiken finns, på vilken nivå (riket, län, kommun, enhet), hur ofta den uppdateras, vilka definitioner och fallgropar som gäller, om det är officiell statistik och hur sekretessmarkerade värden och källangivelse hanteras. Används när någon frågar var man hittar statistik eller data om något, vilken källa som är bäst, hur man hämtar data via API eller vad ett nyckeltal egentligen mäter. Fungerar både utan verktyg (pekar ut var och hur) och med API- eller MCP-verktyg.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Svenska offentliga datakällor

Hjälper dig att hitta rätt statistik, förstå vad den mäter och hämta den på ett spårbart sätt.

## När skillen passar

- "Var hittar jag statistik om …?" (befolkning, skola, äldreomsorg, sjukfrånvaro, brott, arbetslöshet, studiestöd, val).
- Val mellan källor som verkar mäta samma sak (t.ex. arbetslöshet enligt SCB:s AKU kontra inskrivna arbetslösa hos Arbetsförmedlingen).
- Förståelse av definitioner, nivåer, uppdateringstakt, tidsseriebrott och sekretessmarkeringar.
- Hämtning via API eller MCP-server när sådana verktyg finns.

**Inte för:** själva analysen (använd `statistisk-analys`, `nyckeltalsanalys` eller `kommunanalys`), bedömning av datakvalitet i egna data (`datakvalitetsgranskning`), utlämnande av egna uppgifter (`rojanderiskbedomning`, `offentlighet-sekretess`) eller beställning av mikrodata för forskning (kontakta respektive myndighet).

## Grundregler

1. **Skilj på "var" och "vad".** Utan verktyg pekar du ut källa, tabell eller nyckeltal och sökväg – du anger inga värden som om du hade hämtat dem. Siffror ur minnet märks "ej kontrollerad, hämta aktuell uppgift".
2. **Med verktyg:** redovisa källa, tabell- eller nyckeltals-id, hämtningsdatum och eventuella filter. Säg vad som inte gick att hämta.
3. **Saknat värde är inte noll.** Sekretessmarkerade (t.ex. "..", "x", "Privacy") och saknade värden återges som sådana och räknas aldrig fram ur totaler.
4. **Definitionen före siffran.** Kontrollera täljare, nämnare, population, period och om definitionen ändrats innan siffror jämförs.
5. **Officiell statistik eller inte.** Ange om statistiken är officiell statistik enligt lagen (2001:99) om den officiella statistiken – det påverkar krav på kvalitetsdeklaration och opartiskhet, inte automatiskt om den är "rätt".
6. **Datakällor och myndigheter förändras.** API-versioner, webbadresser och myndighetsnamn ändras. Säg när uppgiften kan vara inaktuell.

## Arbetsgång

### 1. Klargör frågan
Vad ska mätas, för vilken population, vilken geografisk nivå (riket, län, region, kommun, stadsdel/DeSO, enhet), vilken period och i vilket syfte (jämförelse, trend, underlag till beslut)? Gör rimliga antaganden och säg dem.

### 2. Välj källa
Använd översikten i `references/kallkatalog.md`. Tumregler:
- **Befolkning, ekonomi, arbetsmarknad, utbildningsnivå, regional statistik:** SCB.
- **Kommunala och regionala nyckeltal, jämförelser mellan kommuner:** Kolada (sammanställer från många källor – gå till ursprungskällan för definitioner).
- **Skola:** Skolverket. **Vård och omsorg, socialtjänst:** Socialstyrelsen; vårdens resultat per region och enhet: Vården i siffror. **Folkhälsa:** Folkhälsomyndigheten.
- **Socialförsäkring:** Försäkringskassan. **Arbetslöshet:** SCB (AKU) och Arbetsförmedlingen (inskrivna) – olika definitioner. **Brott:** Brå. **Val:** Valmyndigheten (resultat) och SCB (valdeltagandeundersökningar). **Studiestöd:** CSN.
- **Datamängder och API:er i övrigt:** dataportal.se.

Flera källor kan passa. Redovisa valet och varför.

### 3. Kontrollera definition och kvalitet
Läs nyckeltalsbeskrivningen eller kvalitetsdeklarationen (SCB-mallens rubriker: relevans, tillförlitlighet, aktualitet och punktlighet, tillgänglighet och tydlighet, jämförbarhet och samanvändbarhet). Fallgropar: `references/fallgropar.md`.

### 4. Hämta eller peka ut
- **Utan verktyg:** ge sökväg (databas → ämne → tabell), tabellnamn eller nyckeltals-id om du är säker, annars sökord. Ge vid behov ett API-anrop som exempel och märk det "inte testat".
- **Med API/MCP:** se `references/api-och-verktyg.md`. Hämta metadata först, sedan värden. Respektera anropsgränser. Skicka inte känsliga uppgifter från användarens underlag i anrop.

### 5. Redovisa
Värden (om hämtade) med källa, hämtningsdatum, definition, nivå, period, status (preliminär/slutlig), sekretessmarkeringar och kända brott i tidsserien. Mall: `templates/kallredovisning.md`.

## Visuell produktion

Geografiska koder: kommunkoderna är desamma hos SCB och Kolada (fyra tecken, spara som text). Kolada anger län som "00" följt av länskoden. `kartvisualisering` innehåller SCB:s kodlista, indelningsändringar sedan 1992 och förenklade kommun- och länsgränser (CC0).

## Leverans

Anpassa efter frågan. En enkel fråga ("var finns statistik om …") får 3–6 rader: källa, var i källan, nivå, uppdateringstakt, en fallgrop. En datahämtning får källredovisning enligt mallen.

## Kvalitetskontroll

- Inga värden utan källa och hämtningsdatum; inga värden "ur minnet" utan märkning.
- Definition, nivå och period anges.
- Sekretessmarkerade värden återges, inte uppskattas.
- Officiell statistik eller inte anges när det spelar roll.
- Källangivelse enligt källans villkor (t.ex. "Källa: Kolada", "Källa: SCB"). Kolada får enligt sina villkor inte anges som källa för egna bearbetningar (beräknade snitt, index, omräkningar, sammanvägningar): skriv då "Egen bearbetning av data från Kolada" och ange nyckeltalen.

## Mänsklig granskning

Ange att (1) värden som ska in i beslutsunderlag stäms av mot källan av den som ansvarar för underlaget, (2) definitionsfrågor som avgör slutsatsen bör ställas till den statistikansvariga myndigheten (kontaktuppgifter finns i kvalitetsdeklarationen), (3) uttag av mikrodata eller sekretessprövade uppgifter beslutas av den myndighet som har uppgifterna.

## Referensfiler

- `references/kallkatalog.md` – källa för källa: innehåll, nivå, uppdatering, officiell statistik, fallgropar. Läs vid steg 2.
- `references/fallgropar.md` – definitioner, nämnare, tidsseriebrott, sekretess, revideringar. Läs vid steg 3.
- `references/api-och-verktyg.md` – SCB PxWebApi 2, Kolada API v3, öppna data, MCP. Läs vid steg 4 när verktyg finns eller användaren vill hämta data själv.
- `references/svensk-kontext.md` – officiell statistik, statistiksekretess, öppna data och källangivelse.
- `templates/kallredovisning.md` – mall för redovisning av hämtade data.
- `examples/exempel.md` – exempel: underlag om äldres hälsa och omsorg i en kommun.
- `references/kallor.md` – metodkällor.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

---
name: processkartlaggning
description: Kartlägger och analyserar verksamhetsprocesser i offentlig sektor – avgränsning med start, slut, kund och värde, SIPOC, nuläge och önskat läge, aktiviteter, beslutspunkter, roller och ansvar (RACI), informationsflöden, överlämningar, flaskhalsar, dubbelarbete, ledtider, väntetider och flödeseffektivitet. Används när någon vill rita eller beskriva ett flöde, kartlägga ett arbetssätt eller en ärendeprocess, förstå varför handläggningen tar lång tid, ta fram en simbana eller ett processflöde, förbereda en processworkshop eller ta fram en förbättringslogg. Levererar SIPOC-tabell, simbanor som tabell och Mermaid-kod samt förbättringsförslag. Leanmetoder presenteras med forskningens reservationer.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Processkartläggning

Hjälper dig att beskriva hur arbetet faktiskt går till, hitta var tid och kvalitet går förlorad och formulera förbättringar som går att pröva – i text som fungerar utan särskilda ritverktyg.

## När skillen passar

- Kartlägga en ärende-, tjänste- eller stödprocess (t.ex. bygglov, försörjningsstöd, fakturahantering, rekrytering, utskrivning från slutenvård).
- Förbereda och dokumentera intervjuer eller workshoppar om ett arbetsflöde.
- Analysera ledtider, väntetider, överlämningar, flaskhalsar och dubbelarbete.
- Ta fram SIPOC, simbanor, RACI och en förbättringslogg.
- Beskriva ett önskat läge (målbild för processen) och skillnaden mot nuläget.

**Inte för:** att hitta grundorsaken till ett avgränsat problem (använd `rotorsaksanalys`), att leda en förändring med många berörda medarbetare (`forandringsledning`), att analysera vem som påverkas och ska involveras (`intressentanalys`), att bedöma om ett steg kan automatiseras (`automatiseringsanalys`), att bygga en organisationsövergripande processarkitektur (`verksamhetsarkitektur`) eller att designa själva workshopen i detalj (`workshopdesign`).

## Grundregler

1. **Nuläget beskrivs som det är, inte som rutinen säger.** Skilj tydligt på vad som kommer från användarens underlag (intervjuer, rutiner, ärendedata), vad som är antagande och vad som är ditt förslag. Markera antaganden med *[antagande]*.
2. **Hitta aldrig på tider, volymer eller frekvenser.** Saknas mätdata: lämna fälten tomma eller markera uppskattningar som uppskattningar och föreslå hur de kan mätas.
3. **Rättssäkerhet går före snabbhet.** Ett steg som ser ut som slöseri kan vara ett rättsligt krav (kommunicering, beslutsmotivering, delegationsordning, registrering, dokumentation). Föreslå aldrig att ett sådant steg tas bort utan att det prövas av någon med juridisk kompetens. Se `references/svensk-kontext.md`.
4. **Ingen personbedömning.** Processkartläggning handlar om flödet och förutsättningarna, inte om enskilda medarbetares prestation. Använd roller, inte namn.
5. **Lean och liknande metoder är verktyg, inte garantier.** Säg inte att en metod "bevisat" ger effekt i offentlig sektor. Forskningen visar blandade och ofta lokala resultat (se `references/metodik.md` avsnitt 8).

## Arbetsgång

Skala efter uppgiften: en enkel fråga ("vad är SIPOC?") får ett kort svar. En hel kartläggning följer stegen nedan. Fråga bara efter det som saknas och inte går att anta.

### 1. Avgränsa processen

Ta reda på eller föreslå:
- **Syfte med kartläggningen** – vilket problem eller beslut ska den stödja (t.ex. långa handläggningstider, inför nytt system, ny lagstiftning).
- **Startpunkt och slutpunkt** – vilken händelse som startar processen och vilket resultat som avslutar den (t.ex. "ansökan inkommer" → "beslut expedierat").
- **Kund och mottagare** – vem processen finns till för (invånare, företag, annan förvaltning) och vad som är värde för dem.
- **Omfattning** – vad som ingår och inte ingår, vilka varianter som finns (enkla och komplexa ärenden).
- **Detaljnivå** – översikt (5–10 huvudsteg) eller detaljnivå (aktiviteter per roll).

Leverera en SIPOC som första avgränsning (mall: `templates/sipoc.md`).

### 2. Samla in underlag om nuläget

Föreslå metod efter läge: intervjuer per roll, gemensam workshop, observation ("gå processen"), genomgång av rutiner och ärendedata. Använd frågeguiden i `references/intervjuguide.md`. Påminn om att utföraren, inte bara chefen, behöver komma till tals – det är där avvikelserna och omvägarna syns.

Om användaren lämnar underlag (intervjuanteckningar, rutin, ärendelogg): utgå från det och redovisa var underlaget går isär.

### 3. Beskriv nuläget

För varje steg: aktivitet (verb + objekt), roll, in- och utdata, system eller informationskälla, beslutspunkt (fråga med ja/nej eller flera utfall), överlämning till annan roll eller enhet, och eventuella tider. Ta med de vanligaste avvikelserna och återflödena (komplettering, retur, omtag) – de förklarar ofta mest av ledtiden.

Leverera som simbana i tabellform och vid behov som Mermaid-kod (mall: `templates/simbana.md`). Ange att Mermaid-koden kräver ett visningsverktyg som kan rendera Mermaid (t.ex. vissa wikis, kodplattformar eller Markdown-redigerare) och att tabellen är huvudformatet.

Ta fram RACI för steg där ansvaret är otydligt (se `references/metodik.md` avsnitt 4).

### 4. Analysera

Gå igenom flödet systematiskt (detaljer i `references/metodik.md` avsnitt 5–7):
- **Tid**: ledtid (start till slut), bearbetningstid och väntetid per steg. Beräkna flödeseffektivitet (bearbetningstid / ledtid) bara när data finns. Ange alltid källan till siffrorna.
- **Överlämningar**: antal, var information tappas eller måste kompletteras.
- **Flaskhalsar och köer**: var ärenden ligger och väntar, och varför (resurs, beslutsfattare, sammanträdescykel, extern part).
- **Dubbelarbete och omtag**: samma uppgift registreras eller kontrolleras flera gånger; manuella överföringar mellan system.
- **Beroenden**: andra processer, system, externa aktörer, nämndens sammanträdesplan, lagstadgade tidsfrister.
- **Värde**: vilka steg som skapar värde för mottagaren, vilka som är nödvändiga av rättsliga eller styrningsskäl och vilka som inte tillför något. Använd de tre kategorierna – inte bara "värde/slöseri".
- **Variation**: skillnader mellan handläggare, enheter eller ärendetyper.

### 5. Beskriv önskat läge

Formulera målbilden för processen: vad som ska vara annorlunda för mottagaren och för medarbetarna, vilka steg som förändras och vilka principer som styr (t.ex. "rätt från början", "en väg in", "beslut på lägsta lämpliga nivå enligt delegationsordningen"). Visa skillnaden mot nuläget i en jämförelsetabell. Ett önskat läge är en hypotes som ska prövas, inte en färdig lösning.

### 6. Förbättringsförslag

Samla förslagen i en förbättringslogg (mall: `templates/forbattringslogg.md`) med problem, orsak (belagd eller antagen), förslag, förväntad effekt, hur effekten ska mätas, ansvarig roll, beroenden och behov av rättslig prövning, samverkan (MBL) eller riskbedömning av arbetsmiljön. Föreslå små, prövbara steg och uppföljning (t.ex. PDSA-cykler) framför stora omtag. Om förslaget innebär viktigare förändring för medarbetarna: hänvisa till `forandringsledning`.

## Metodval

| Situation | Metod |
|---|---|
| Första avgränsning, oklart vad processen omfattar | SIPOC |
| Flera roller eller enheter, många överlämningar | Simbana (tabell + Mermaid) |
| Otydligt ansvar, "alla och ingen" | RACI per steg |
| Långa handläggningstider | Tidslinje per steg, ledtid, väntetid, flödeseffektivitet |
| Processen ska in i ett IT-system eller automatiseras | Detaljerad kartläggning, BPMN 2.0 som valfri notation |
| Många varianter av samma ärende | Huvudflöde plus variant- och avvikelsetabell |
| Kort tid, behöver gemensam bild | En workshop med post-it-flöde, dokumenterat som tabell |

## Visuell produktion

Den här skillen beskriver metoden. Ska kartan bli ett professionellt, redigerbart diagram, till exempel en simbana i draw.io, Mermaid, SVG eller PowerPoint-former, används produktionsskillen `visuella-diagram`.

## Leverans

Anpassa omfattningen. En fullständig leverans innehåller:

1. **Sammanfattning** (högst en halv sida): processens syfte, de viktigaste problemen och förslagen, och vad som bygger på data respektive antaganden.
2. **Avgränsning och SIPOC.**
3. **Nuläge**: simbana som tabell, Mermaid-kod (valfritt), RACI vid behov.
4. **Analys**: tider (med källa), överlämningar, flaskhalsar, dubbelarbete, beroenden, värdekategorier.
5. **Önskat läge** och jämförelse med nuläget.
6. **Förbättringslogg** med mätbara uppföljningspunkter.
7. **Öppna frågor och osäkerheter**, inklusive vad som behöver valideras med medarbetarna.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Start, slut och mottagare är definierade.
- Varje steg har en roll och ett verb.
- Inga tider eller volymer utan källa eller märkning som uppskattning.
- Rättsligt nödvändiga steg är identifierade och inte märkta som slöseri.
- Kartan är validerad – eller märkt som "ej validerad med utförarna".

## Mänsklig granskning

Ange alltid att:
1. **Medarbetare som utför processen** ska granska och rätta kartan innan den används – en karta som bara bygger på rutiner eller chefers bild är ofta fel.
2. **Processägaren eller ansvarig chef** ska bekräfta avgränsning, mål och prioritering av förslag.
3. **Jurist eller person med kunskap om regelverket** ska granska förslag som tar bort, slår ihop eller flyttar steg i myndighetsutövning, delegation, kommunicering, dokumentation eller registrering.
4. **Informationssäkerhets- eller dataskyddskompetens** ska granska förslag som ändrar informationsflöden med personuppgifter eller sekretessbelagda uppgifter.
5. Förslag som påverkar medarbetarnas arbetssituation kräver **riskbedömning av arbetsmiljön och samverkan med arbetstagarorganisationerna** innan beslut (se `forandringsledning`).

## Referensfiler

- `references/metodik.md` – avgränsning, SIPOC, simbanor, RACI, tidsmått och flödeseffektivitet, slöserityper, BPMN-grunder, förbättringsarbete och lean med forskningens reservationer. Läs vid steg 1 och 3–6.
- `references/intervjuguide.md` – frågeguide för intervjuer och workshoppar. Läs vid steg 2.
- `references/svensk-kontext.md` – förvaltningsrättsliga krav som påverkar processer, informationshantering, samverkan. Läs vid steg 4–6.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan eller ska göra.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
- `templates/sipoc.md`, `templates/simbana.md`, `templates/forbattringslogg.md` – mallar.
- `examples/exempel.md` – exempel: handläggning av bygglov för enbostadshus i en fiktiv kommun.

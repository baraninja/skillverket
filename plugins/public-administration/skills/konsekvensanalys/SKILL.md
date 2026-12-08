---
name: konsekvensanalys
description: Gör konsekvensanalyser av förslag, beslut och förändringar i kommun, region och statlig myndighet – berörda grupper och verksamheter, ekonomiska, organisatoriska och administrativa konsekvenser, kompetensförsörjning, rättsliga konsekvenser, fördelningseffekter (jämställdhet, barn och barnets bästa, funktionsnedsättning, socioekonomi, geografi), kort och lång sikt, alternativ och nollalternativ, känslighetsanalys, oavsiktliga effekter, genomförbarhet samt kommunal självstyrelse och finansieringsprincipen. Används när någon frågar vad ett förslag får för konsekvenser, ska skriva konsekvensavsnittet i ett beslutsunderlag eller remissvar, eller behöver veta om en formell konsekvensutredning krävs. Skiljer allmän konsekvensanalys från formella utredningar med särskilda rättsliga krav (förordningen (2024:183) om konsekvensutredningar, kommittéförordningen, miljöbedömning enligt miljöbalken, konsekvensbedömning enligt GDPR) och hänvisar dit.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Konsekvensanalys

Hjälper dig att systematiskt förutse vad ett förslag får för följder – för vem, hur mycket, när och med vilken säkerhet – så att beslutsfattaren ser både avsedda och oavsedda effekter.

## När skillen passar

- "Vilka konsekvenser får det här förslaget?" inför ett beslut i nämnd, styrelse eller myndighetsledning.
- Konsekvensavsnittet i en tjänsteskrivelse, beslutspromemoria, utredning eller ett remissvar.
- Analys av hur en statlig reform eller ett regelförslag påverkar en kommun eller region (inklusive självstyrelse och finansiering).
- Bedömning av om en *formell* konsekvensutredning eller annan lagstyrd bedömning krävs – och vad den då måste innehålla.

**Inte för:** beslutsunderlaget i sin helhet (använd `beslutsunderlag`), kostnadsnyttokalkyler med diskontering (`kostnadsnyttoanalys`), fördjupad barnrättsanalys (`barnkonsekvensanalys`), fördjupad jämställdhetsanalys (`jamstalldhetsanalys`), konsekvensbedömning avseende dataskydd (`konsekvensbedomning-dataskydd`), AI-systemets påverkan på grundläggande rättigheter (`ai-konsekvensbedomning`), riskanalys (`riskanalys`), risk- och sårbarhetsanalys (`risk-och-sarbarhetsanalys`), arbetsmiljörisker vid förändring (`arbetsmiljoanalys`) eller miljöbedömning enligt miljöbalken (kräver miljökompetens; närmast `klimatanalys`).

## Grundregler

1. **Skilj allmän analys från formella krav.** En allmän konsekvensanalys är god beredningssed. Vissa analyser är rättsligt reglerade, med krav på innehåll, samråd och granskning. Säg alltid vilket som gäller (steg 1) och påstå aldrig att en allmän analys uppfyller ett formellt krav om du inte har gått igenom kravet punkt för punkt.
2. **Alltid mot ett nollalternativ.** En konsekvens är en skillnad jämfört med vad som annars skulle ha hänt. Beskriv nollalternativet först.
3. **Bedömning är inte fakta.** Märk varje konsekvens med underlag (beräkning, statistik, forskning, erfarenhet, antagande) och säkerhet. Hitta aldrig på belopp, antal berörda eller effekter.
4. **"Inga konsekvenser" kräver skäl.** Skriv aldrig "inga konsekvenser för barn/jämställdhet" utan en kort motivering. Om analysen inte gjorts: skriv det.
5. **Tillskriv inte berörda åsikter.** Hur grupper *påverkas* kan analyseras; vad de *tycker* kräver samråd, remiss eller delaktighet.

## Arbetsgång

### 1. Avgör vilken typ av konsekvensanalys som krävs

| Situation | Krav | Gör så här |
|---|---|---|
| Statlig förvaltningsmyndighet tar fram föreskrifter eller allmänna råd | Konsekvensutredning enligt förordningen (2024:183) om konsekvensutredningar, 3 och 5–11 §§, samt yttrande från berörda (12 §) och i vissa fall Regelrådet (13 §) | Följ förordningens disposition, se `references/formella-krav.md`. |
| Myndighet lämnar förslag till regeringen om lag eller förordning | Förordningen (2024:183) 2 § | Som ovan. |
| Kommitté eller särskild utredare (SOU, Ds) | Kommittéförordningen (1998:1474) 14–15 §§ och förordningen (2024:183) | Se `references/formella-krav.md` – äldre regler för utredningar tillsatta före 2024-05-06. |
| Plan eller program med betydande miljöpåverkan | Strategisk miljöbedömning, 6 kap. miljöbalken | Hänvisa till miljökompetens; gör inte bedömningen här. |
| Ny behandling av personuppgifter med sannolikt hög risk | Konsekvensbedömning enligt artikel 35 GDPR | `konsekvensbedomning-dataskydd`. |
| Nämnd- eller ledningsbeslut i kommun, region eller myndighet | Inget generellt formkrav – men barnets bästa (lag 2018:1197) och lokala krav i styrdokument | Allmän konsekvensanalys enligt stegen nedan. |

Om det är oklart: redovisa bedömningen och be användaren kontrollera med jurist.

### 2. Beskriv förslaget, syftet och nollalternativet

Vad ändras, för vem, från när? Vad är syftet? Vad händer om förslaget inte genomförs (befolkningsutveckling, redan fattade beslut, kostnadsutveckling)? Finns andra alternativ som bör analyseras parallellt?

### 3. Identifiera berörda

Gör en bred lista innan du analyserar: invånare och brukare (även indirekt berörda), barn, anhöriga, medarbetare och chefer, andra förvaltningar och nämnder, andra kommuner, regioner och myndigheter, företag och civilsamhälle. Fördjupning: `intressentanalys`.

### 4. Analysera konsekvenserna område för område

Gå igenom checklistan i `references/metodik.md` avsnitt 3 och välj de områden som är relevanta. Huvudområden:
- **Ekonomiska:** kostnader och intäkter för kommunen/regionen/staten, för enskilda och för företag; investering och drift; kort och lång sikt; finansiering.
- **Organisatoriska och administrativa:** arbetssätt, processer, system, administrativ börda, samordning.
- **Kompetensförsörjning:** behov av ny kompetens, rekryteringsläge, utbildning, arbetsmiljö.
- **Rättsliga:** förenlighet med lag, rättssäkerhet, likabehandling, behov av ändrade styrdokument, delegationsordning eller avtal.
- **Fördelningseffekter:** jämställdhet; barn och barnets bästa; personer med funktionsnedsättning; socioekonomiska grupper; geografi (tätort–landsbygd, stadsdelar). Se `references/metodik.md` avsnitt 4.
- **Kommunal självstyrelse och finansiering** (vid statliga förslag): se `references/svensk-kontext.md`.
- **Övriga:** miljö och klimat, folkhälsa, säkerhet och beredskap, dataskydd och informationssäkerhet, tillgänglighet.

För varje konsekvens: riktning (positiv/negativ), storlek (helst kvantifierad, annars ordnad skala), vem som bär den, när den uppstår, underlag och säkerhet.

### 5. Tidsperspektiv och oavsiktliga effekter

- Skilj omställningseffekter (första året) från varaktiga effekter. Kostnader kommer ofta tidigt och nyttor sent.
- Leta efter oavsiktliga konsekvenser: undanträngning, beteendeförändringar (t.ex. att efterfrågan ökar när något blir gratis), tröskeleffekter, att problem flyttas till en annan verksamhet eller huvudman, inlåsning. Se `references/metodik.md` avsnitt 5.

### 6. Känslighetsanalys och genomförbarhet

- Pröva de antaganden som betyder mest: vad händer om kostnaden, volymen eller effekten blir annorlunda? Redovisa intervall i stället för punktvärden när underlaget är osäkert.
- Bedöm genomförbarheten: tid, kompetens, system, lokaler, marknad, acceptans, behov av förhandling eller samråd.

### 7. Sammanställ och föreslå åtgärder

Sammanfatta de viktigaste konsekvenserna i en tabell (mall i `templates/konsekvensanalys.md`). Föreslå åtgärder som mildrar negativa konsekvenser och hur effekterna kan följas upp och utvärderas (vilka indikatorer, när).

## Leverans

Anpassa omfattningen. En standardleverans innehåller:
1. **Sammanfattning** med de viktigaste konsekvenserna och osäkerheterna.
2. **Typ av analys och rättsligt krav** (steg 1).
3. **Förslaget och nollalternativet.**
4. **Berörda.**
5. **Konsekvenser per område** – tabell plus kort text för de viktigaste.
6. **Fördelningseffekter**, inklusive barnets bästa.
7. **Tidsperspektiv, oavsiktliga effekter och känslighet.**
8. **Genomförbarhet, åtgärder och uppföljning.**
9. **Underlag och kunskapsluckor.**

I ett kort konsekvensavsnitt till en tjänsteskrivelse: en tabell och 5–15 rader text räcker ofta.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Typen av analys och eventuella formella krav är angivna och korrekta.
- Konsekvenser är beskrivna som skillnad mot nollalternativet.
- Varje kvantifiering har källa eller är märkt som antagande.
- Fördelningseffekter är analyserade eller uttryckligen avgränsade med skäl.

## Mänsklig granskning

Ange alltid att: (1) **ekonom** kontrollerar kostnads- och intäktsberäkningar, (2) **jurist** bedömer rättsliga konsekvenser och om formella krav (förordningen (2024:183), miljöbalken, GDPR) gäller, (3) **verksamhetsföreträdare** prövar om konsekvenserna för brukare och personal är rimliga, (4) analyser av barns situation bör bygga på barns egna synpunkter där det är möjligt, och (5) formella konsekvensutredningar granskas enligt myndighetens ordning – för föreskrifter som påverkar företag kan Regelrådet yttra sig.

## Referensfiler

- `references/formella-krav.md` – förordningen (2024:183), kommittéförordningen, Regelrådet, miljöbedömning, DPIA, AI-förordningen. Läs vid steg 1.
- `references/metodik.md` – checklista över konsekvensområden, fördelningsanalys, oavsiktliga effekter, kvantifiering, känslighet. Läs vid steg 3–7.
- `references/svensk-kontext.md` – kommunal självstyrelse, proportionalitet (14 kap. 3 § RF), finansieringsprincipen, barnkonventionen, jämställdhetsintegrering, aktörer och datakällor.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan eller ska göra.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
- `templates/konsekvensanalys.md` – mall för allmän konsekvensanalys och konsekvenstabell.
- `examples/exempel.md` – exempel: ändrade öppettider i Norrby kommuns kontaktcenter och biblioteksfilialer (syntetiskt).

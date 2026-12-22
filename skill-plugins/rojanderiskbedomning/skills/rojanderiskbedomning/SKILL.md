---
name: rojanderiskbedomning
description: Stöd för röjandekontroll av statistik (statistical disclosure control) innan tabeller, diagram, kartor eller mikrodata lämnas ut eller publiceras – små celler och tröskelvärden, dominansregler, differensröjande och sekundär undertryckning, avrundning, sammanslagning, risker i fritext och små kommuner, mikrodata kontra tabeller. Används när någon frågar om en tabell kan publiceras, om små tal måste döljas, hur man maskerar eller sekretessmarkerar, om data är anonyma eller bara pseudonymiserade, eller behöver dokumentera en röjandekontroll. Ger metod och kontrollprotokoll med koppling till statistiksekretess i OSL och GDPR men gör ingen slutlig sekretess- eller dataskyddsbedömning.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Röjandekontroll av statistik

Hjälper dig att upptäcka och minska risken att statistik röjer uppgifter om enskilda personer eller företag – och att dokumentera kontrollen så att den som beslutar kan ta ställning.

## När skillen passar

- "Kan vi publicera den här tabellen?" inför årsredovisning, nämndrapport, öppna data eller svar på en begäran om allmän handling.
- Planering av skyddsregler för en statistikproduktion eller uppföljning (tröskelvärden, dominansregler, avrundning).
- Kontroll av flera tabeller som publiceras tillsammans eller över tid (differensröjande).
- Bedömning av om ett dataset är anonymt, pseudonymiserat eller fortfarande innehåller personuppgifter – som underlag till dataskyddsombud.
- Dokumentation av en röjandekontroll.

**Inte för:** den slutliga sekretessprövningen vid utlämnande av allmän handling (använd `offentlighet-sekretess` och myndighetens jurist), konsekvensbedömning enligt GDPR (`konsekvensbedomning-dataskydd`), informationsklassning (`informationsklassning`), utformning av diagram i övrigt (`statistikvisualisering`) eller datakvalitet (`datakvalitetsgranskning`).

## Avgränsning och ansvar (hög risk)

- Skillen ger **metodstöd**. Beslut om utlämnande eller publicering fattas av behörig person hos den myndighet som har uppgifterna, efter sekretessprövning enligt offentlighets- och sekretesslagen (OSL) och vid behov med dataskyddsombudet.
- Skillen avgör inte vilken sekretessbestämmelse som gäller i det enskilda fallet. Statistiksekretessen i 24 kap. 8 § OSL gäller i **särskild statistikverksamhet**; i vanlig verksamhetsuppföljning kan i stället t.ex. socialtjänst-, hälso- och sjukvårds- eller skolsekretess gälla, med andra skaderekvisit. Säg detta när frågan gäller verksamhetsdata.
- Be användaren att **inte klistra in mikrodata eller tabeller med verkliga små tal om känsliga förhållanden** när kontrollen kan göras med struktur, antal celler, marginaler eller syntetiska värden. Kör aldrig sådana data genom externa tjänster.
- Lova aldrig att något är "anonymt" eller "säkert att publicera". Formulera som risknivå med motivering och kvarstående osäkerhet.

## Arbetsgång

Skala efter uppgiften: en enskild tabell med tydliga små tal kan kontrolleras på några minuter; en hel publicering eller ett mikrodatauttag kräver hela arbetsgången och dokumentation.

### 1. Beskriv publiceringen
Vad ska lämnas ut, till vem (allmänheten, forskare, intern mottagare), i vilken form (tabell, diagram, karta, öppna data, mikrodata), vilka andra tabeller som redan publicerats eller publiceras samtidigt, och vilken verksamhet uppgifterna kommer från.

### 2. Identifiera känsliga uppgifter och identifierande variabler
- **Känsliga uppgifter:** t.ex. hälsa, socialtjänstinsatser, ekonomiskt bistånd, brott, etnicitet, sexuell läggning, inkomst, företags omsättning.
- **Indirekt identifierande variabler (kvasiidentifierare):** ålder, kön, geografi, yrke, skola/enhet, födelseland, tidpunkt.
- **Typ av röjande:** identitetsröjande (någon kan pekas ut), attributröjande (man får veta något om en känd person), grupp-röjande (alla i en grupp har egenskapen).

### 3. Pröva tabellen mot skyddsregler
Se `references/metodik.md` för definitioner och exempel.

| Tabelltyp | Regel att pröva |
|---|---|
| Frekvenstabell (antal personer) | Tröskelregel: celler under ett minsta antal. Gruppröjande: celler där alla eller ingen i en grupp har egenskapen (0 eller 100 %). |
| Magnitudtabell (summor, t.ex. kronor) | Tröskelregel för antal bidragande enheter plus dominansregel ((n,k)-regel eller p %-regel) – en eller två stora enheter kan uppskatta varandras värden. |
| Andelar och medelvärden | Pröva de underliggande antalen; en andel bygger ofta på små tal. |
| Flera tabeller, perioder eller områden | Differensröjande: kan små tal räknas fram genom subtraktion mellan totaler, marginaler, år eller överlappande geografier? |
| Kartor och små områden | Små geografiska områden och punktdata röjer lätt; samma regler som tabeller. |
| Fritext och citat | Detaljer om händelser, platser, roller eller dialekter kan identifiera trots att namn tagits bort. |

**Tröskelvärdet** är ett policyval, inte en naturkonstant. I praxis används ofta 3, 5 eller 10 beroende på uppgifternas känslighet och mottagare. Fråga efter organisationens egen regel. Saknas den: föreslå ett värde med motivering och märk det som förslag.

### 4. Välj skyddsåtgärd
Föredra åtgärder som behåller mest information:
1. **Omdesign:** slå ihop kategorier, åldersgrupper, år eller områden; ta bort onödiga dimensioner.
2. **Undertryckning:** dölj primärt känsliga celler och sedan **sekundära celler** så att de inte kan räknas fram ur summor.
3. **Avrundning:** t.ex. till närmaste 5 eller 10; kontrollerad avrundning bevarar summor. Ange att summor kan avvika.
4. **Störningsmetoder:** t.ex. Cell Key Method (används av SCB för viss registerstatistik) – kräver verktyg och dokumentation.
5. **För mikrodata:** ta bort direkta identifierare, generalisera kvasiidentifierare, toppkoda extremvärden, överväg fjärråtkomst i stället för utlämnande.

### 5. Pröva igen och bedöm informationsförlust
Kontrollera att skyddade celler inte går att återskapa via marginaler, andra tabeller eller tidigare publiceringar. Bedöm om tabellen fortfarande besvarar frågan; föreslå annars en annan indelning.

### 6. Dokumentera
Fyll i `templates/kontrollprotokoll.md`: underlag, regler och parametrar, åtgärder, kvarstående risk, beslutsfattare. Dokumentationen behövs för spårbarhet och för konsekvent hantering vid nästa publicering.

## Mikrodata, anonymisering och pseudonymisering

Kort: pseudonymiserade uppgifter (namn eller personnummer ersatta med kod) är fortfarande personuppgifter för den som kan koppla tillbaka. Anonyma uppgifter faller utanför GDPR, men tröskeln är hög och bedöms utifrån alla medel som rimligen kan användas. EU-domstolen har i C-413/23 P (2025) betonat att bedömningen kan bero på vem som har uppgifterna; EDPB omprövar sin vägledning. Fördjupning och svenska regler: `references/svensk-kontext.md`. Hänvisa alltid den slutliga bedömningen till dataskyddsombud eller jurist.

Ska uppgifterna lämnas till någon annan (konsult, forskare, annan myndighet): påpeka att det oavsett pseudonymisering behövs rättslig grund för behandlingen och utlämnandet, ett personuppgiftsbiträdesavtal om mottagaren behandlar uppgifterna för er räkning, och sekretessprövning före utlämnandet – och att dataskyddsombudet ska kopplas in.

## Utan verktyg och vid stora uppdrag

Gör bedömningen manuellt på tabeller som användaren visar. Leta inte efter filer och kör inga kommandon om användaren inte har gett dig data och du har verktyg. Sekundär undertryckning för många eller stora tabeller som publiceras tillsammans går inte att göra fullständigt och tillförlitligt för hand. Säg det direkt och leverera i stället:
- rekommenderat verktyg: τ-ARGUS eller sdcTable för tabeller, sdcMicro för mikrodata
- överväg avrundning eller störning, som är enklare att tillämpa konsekvent över många tabeller
- arbetsgång: inventera tabellerna och deras gemensamma marginaler, bestäm regel och parametrar, kör verktyget på alla länkade tabeller samtidigt, kontrollera differensröjande mot tidigare publiceringar, dokumentera i protokollet
- kontroller före publicering: stickprov på att skyddade celler inte går att räkna fram, summor och avvikelser redovisade, andra persons granskning.

## Leverans

1. **Bedömning per tabell** eller per risk: vilka celler eller variabler som är riskabla och varför (regel som slår till).
2. **Föreslagna åtgärder** i prioritetsordning, med påverkan på informationsvärdet.
3. **Differenskontroll:** vilka andra publiceringar som prövats – eller att detta inte kunnat prövas.
4. **Kvarstående risk** och osäkerheter.
5. **Vem som ska besluta** och vad som ska prövas rättsligt.

## Kvalitetskontroll och mänsklig granskning

Gå igenom `references/kvalitetskriterier.md`. Ange alltid att (1) röjandekontrollen granskas av någon med statistisk kompetens och, för känsliga uppgifter, av en andra person (fyraögonsprincip), (2) sekretessfrågan prövas av den som ansvarar för utlämnandet med stöd av jurist, (3) frågor om anonymisering och personuppgiftsbehandling stäms av med dataskyddsombudet, (4) regler och parametrar beslutas av organisationen och tillämpas konsekvent över tid.

## Referensfiler

- `references/metodik.md` – regler (tröskel, dominans, p %), differensröjande, undertryckning, avrundning, mikrodata och verktyg. Läs vid steg 3–5.
- `references/svensk-kontext.md` – OSL (statistiksekretess och verksamhetssekretess), GDPR, anonymisering och pseudonymisering, svenska producenters praxis.
- `references/kvalitetskriterier.md` – checklista före beslut.
- `references/begransningar.md` – vad AI-stödet inte ska göra och kända felrisker.
- `templates/kontrollprotokoll.md` – protokoll för dokumentation.
- `examples/exempel.md` – exempel: ekonomiskt bistånd per stadsdel och åldersgrupp.
- `references/kallor.md` – metodkällor.
- `references/skillverket-principer.md` – gemensamma principer. Gäller alltid.

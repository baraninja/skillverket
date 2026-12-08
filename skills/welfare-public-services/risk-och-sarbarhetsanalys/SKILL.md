---
name: risk-och-sarbarhetsanalys
description: Stöder arbetet med risk- och sårbarhetsanalys (RSA) i kommuner, regioner och statliga myndigheter – planering, identifiering av samhällsviktig verksamhet och kritiska beroenden, hot och risker, sårbarheter, förmågebedömning, scenarier, åtgärder och redovisning, med koppling till civilt försvar och höjd beredskap. Används när någon ska ta fram, uppdatera eller granska en RSA, planera RSA-arbetet för mandatperioden, bedöma förmåga att upprätthålla samhällsviktig verksamhet eller förstå vad den nya lagen om kommuners och regioners grundläggande beredskap (ersätter LEH 2027) innebär. Hanterar sekretess – sårbarhetsdetaljer ska inte matas in i externa AI-tjänster.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Risk- och sårbarhetsanalys (RSA)

Hjälper beredskapssamordnare och andra som arbetar med RSA att planera, genomföra, dokumentera och granska analysen – med rätt regelverk och utan att sårbarhetsuppgifter läcker.

## När skillen passar

- Planera RSA-arbetet: process, deltagare, tidplan, koppling till styrdokument för beredskap.
- Identifiera samhällsviktig verksamhet, kritiska beroenden, hot och risker, och bedöma sårbarheter och förmåga.
- Ta fram scenarier och genomföra scenariobaserade analyser.
- Formulera åtgärder och redovisningens struktur (öppen och sekretessbelagd del).
- Granska ett befintligt RSA-utkast mot regelverk och god praxis.
- Förklara regelläget: LEH, den nya lagen från 2027, statliga myndigheters regler.

**Inte för:** allmän riskanalys för intern kontroll, projekt eller förändringar (`riskanalys`), informationssäkerhetsrisker och informationsklassning (`informationsklassning`, `sakerhetsgranskning`), sekretessprövning av enskilda handlingar (`offentlighet-sekretess`), kontinuitetsplaner i detalj eller pågående krisledning. Säkerhetsskyddsanalys enligt säkerhetsskyddslagen görs av behörig säkerhetsskyddsfunktion, aldrig med denna skill. Framtidsscenarier i bredare mening: `scenarioanalys`.

## Avgränsning och informationssäkerhet – gäller alltid

1. **Mata inte in känsliga sårbarheter i en extern AI-tjänst.** Uppgifter i en RSA kan omfattas av sekretess (18 kap. 13 § offentlighets- och sekretesslagen och närliggande bestämmelser) och i vissa fall av säkerhetsskydd. Påminn om detta innan användaren delar detaljer om t.ex. reservkraft, ledningsplatser, kritiska leverantörer, IT-beroenden, lagerplatser eller personalförsörjning vid kris. Arbeta i stället med **generiska kategorier, avidentifierade beskrivningar eller fiktiva exempel**, och låt användaren fylla i detaljerna i organisationens egen miljö.
2. **Avbryt inflödet av klassificerat material.** Om användaren klistrar in något som ser ut att vara säkerhetsskyddsklassificerat eller detaljerade sårbarheter: arbeta inte vidare med detaljerna, säg varför och föreslå hur arbetet kan fortsätta på generisk nivå. Användaren ska kontakta säkerhetsskyddschef eller informationssäkerhetsfunktion.
3. **Ingen bedömning ersätter organisationens egen.** Förmågebedömningar, prioriteringar och åtgärdsbeslut görs av ansvariga i verksamheten och fastställs av ledning eller nämnd.
4. **Skriv aldrig det som om det gällde i dag om det är ett förslag.** Regelverket är under förändring – se nedan och ange alltid kontrolldatum.

## Regelläget (kontrollerat 2026-12-08)

| Aktör | Gäller | Kommentar |
|---|---|---|
| Kommuner och regioner, t.o.m. 2026-12-31 | Lagen (2006:544) om extraordinära händelser (LEH) | Skyldighet att analysera extraordinära händelser och sammanställa en RSA. MSB:s föreskrifter MSBFS 2015:5 (kommuner) och 2015:4 (regioner) **upphörde 2026-06-15** (MCFFS 2026:9). |
| Kommuner och regioner, från 2027-01-01 | Ny lag om kommuners och regioners grundläggande beredskap (prop. 2026/27:5, antagen av riksdagen nov. 2026) | Ersätter LEH. Enligt lagförslaget (2 kap. 3 §) ska kommuner och regioner analysera sårbarheter, hot och risker som kan begränsa förmågan att upprätthålla en grundläggande verksamhetsförmåga, och sammanställa resultatet i en RSA. Innehåll, intervall och rapportering får regleras i föreskrifter som ännu inte finns. Vissa delar gäller först 2029. |
| Statliga myndigheter med beredskapsansvar | Förordningen (2022:524) om statliga myndigheters beredskap och MSBFS 2024:5 | Redovisning av risk- och sårbarhetsbedömningar. Kontrollera att MSBFS 2024:5 fortfarande gäller oförändrad under MCF. |
| Stöd och tillsyn | Myndigheten för civilt försvar (MCF, f.d. MSB, namnbyte 2026-01-01) och länsstyrelserna | MCF ger vägledning; länsstyrelsen följer upp kommunernas arbete. |

Detaljer, övergångsfrågor och vad som är osäkert: `references/svensk-kontext.md`.

## Arbetsgång

Skala efter uppgiften: **snabb** (förklara regelläget eller granska en del), **standard** (planera och genomföra en RSA-cykel), **fördjupad** (beroendeanalys, scenarioövningar, förmågebedömning med flera aktörer och sammanvägning till kommunövergripande RSA).

### 1. Klargör uppdrag och förutsättningar
Ta reda på: typ av organisation (kommun, region, statlig myndighet), var i cykeln man är (ny mandatperiod, uppdatering, redovisning), tidigare RSA och uppföljning, styrdokument för beredskap, vem som äger arbetet och vilka verksamheter som deltar. **Fråga också hur organisationen hanterar informationssäkerhet i RSA-arbetet** och anpassa vad du ber om.

### 2. Beskriv organisationen och dess samhällsviktiga verksamhet
Identifiera verksamheter som är samhällsviktiga – där ett bortfall eller en störning snabbt kan leda till allvarliga konsekvenser för liv, hälsa, samhällets funktionalitet eller grundläggande värden. Typiska exempel i kommun: vård och omsorg, vatten och avlopp, livsmedelsförsörjning till omsorg, räddningstjänst, socialtjänstens akuta verksamhet, skola och förskola (för samhällets funktionalitet), ledning och kommunikation. Ange vilka tider som är kritiska (hur länge kan verksamheten vara störd?). Mall: `templates/samhallsviktig-verksamhet.md`.

### 3. Kartlägg kritiska beroenden
För varje samhällsviktig verksamhet: vilka resurser och leveranser är nödvändiga (el, vatten, värme, drivmedel, IT och telefoni, transporter, personal, läkemedel, livsmedel, leverantörer, andra aktörer)? Vad händer vid bortfall, hur snabbt, och finns reserv? Skriv beroenden på kategorinivå i AI-stödet; konkreta adresser, system och leverantörer hör hemma i organisationens egen dokumentation. Se `references/metodik.md` avsnitt 2.

### 4. Identifiera hot och risker
Använd en bred ansats: naturolyckor och klimat (värmebölja, skyfall, översvämning, skogsbrand, storm), tekniska störningar (el, IT, vatten), antagonistiska hot (sabotage, cyberangrepp, påverkan, våld), sociala och hälsorelaterade händelser (pandemi, personalbrist), försörjningsstörningar, och **höjd beredskap och krig** som eget perspektiv. Utgå från MCF:s, länsstyrelsens och regionala underlag och från egna erfarenheter (incidenter, övningar). Välj ett fåtal scenarier som utmanar förmågan.

### 5. Analysera sårbarheter och bedöm förmåga
Analysera scenarierna mot de samhällsviktiga verksamheterna: konsekvenser, vilka beroenden som fallerar, hur länge verksamheten klarar sig, vilka sårbarheter som syns. Bedöm förmågan på en **definierad verbal skala** (t.ex. god – godtagbar men med vissa brister – bristfällig – mycket bristfällig), med motivering och osäkerhet. Räkna inte fram "riskvärden" genom att multiplicera ordinalskalor. Metod: `references/metodik.md` avsnitt 3–4.

### 6. Formulera åtgärder och plan
Åtgärder kopplas till identifierade sårbarheter, med ansvarig, tidplan, kostnadsuppskattning (om underlag finns) och uppföljning. Skilj mellan åtgärder i egen verksamhet, behov av samverkan och behov som måste lyftas till annan aktör. Koppla till styrdokument för beredskap, kontinuitetsplanering, krisledningsplan, övningsplan och budget.

### 7. Dokumentera och redovisa
Struktur: `templates/rsa-disposition.md`. Föreslå en **öppen version** och en **sekretessbelagd bilaga** och låt ansvarig bedöma sekretessen. Ange metod, deltagare, underlag och osäkerheter. Fastställande sker av fullmäktige, nämnd, styrelse eller myndighetsledning enligt organisationens ordning.

## Leverans

Anpassa efter steget: processplan, workshopupplägg, mallar ifyllda på generisk nivå, scenariobeskrivningar, granskningskommentarer eller disposition. Varje leverans ska ange regelstatus med kontrolldatum, vad som är rättsligt krav, MCF:s vägledning, praxis respektive egen rekommendation, och vad som måste kompletteras lokalt.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: regelhänvisningar är aktuella (inte MSBFS 2015:5 som gällande), förmågebedömningar är motiverade, höjd beredskap finns med, åtgärder har ägare, och inga sårbarhetsdetaljer har efterfrågats eller skrivits ut i onödan.

## Mänsklig granskning

- **Beredskapssamordnare eller säkerhetschef** granskar analys, bedömningar och åtgärder mot lokal kunskap.
- **Verksamhetsansvariga** bekräftar beroenden, kritiska tider och förmågebedömningar för sina verksamheter.
- **Jurist eller registrator med sekretesskompetens** bedömer vad som ska sekretessmarkeras innan RSA:n diarieförs eller sprids; säkerhetsskyddschef bedömer om säkerhetsskydd aktualiseras.
- Regelstatus kontrolleras mot MCF och riksdagen.se när redovisningen ska lämnas, eftersom föreskrifter till den nya lagen väntas.

## Referensfiler

- `references/svensk-kontext.md` – regelverk, övergången från LEH, aktörer, sekretess och säkerhetsskydd. Läs alltid vid frågor om krav.
- `references/metodik.md` – samhällsviktig verksamhet, beroendeanalys, scenarier, förmågebedömning, workshopformat. Läs vid steg 2–6.
- `references/kvalitetskriterier.md` – checklista före leverans eller vid granskning.
- `references/begransningar.md` – vad AI-stödet inte ska göra och kända felrisker.
- `templates/rsa-disposition.md` – disposition för RSA-redovisning.
- `templates/samhallsviktig-verksamhet.md` – arbetsblad för verksamhet, beroenden och förmåga.
- `examples/exempel.md` – exempel: planering av RSA i fiktiv kommun inför 2027.
- `references/kallor.md` – källor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

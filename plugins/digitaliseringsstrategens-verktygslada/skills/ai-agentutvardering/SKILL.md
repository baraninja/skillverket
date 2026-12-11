---
name: ai-agentutvardering
description: Planerar och genomför utvärderingar av AI-assistenter, AI-agenter, chattbottar och RAG-lösningar i offentlig sektor – från användningsfall och krav till testdesign, representativa testfall, jämförelsebaslinjer, bedömningsmallar, säkerhetstester (promptinjektion, verktygsanvändning, informationssäkerhet, personuppgifter), biastester över grupper, kostnad och svarstid, regressionstester, mänsklig bedömning och uppföljning i drift. Används när någon vill veta om en AI-lösning är bra nog att införa, ska testa eller jämföra AI-verktyg, behöver en utvärderingsplan, testfall eller bedömningsmall, vill granska ett leverantörspåstående om träffsäkerhet eller ska följa upp en AI-tjänst i produktion. Rapporterar osäkerhet ärligt och fattar inte införandebeslut.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# AI-agentutvärdering

Hjälper dig att ta reda på om en AI-lösning gör det den ska – tillräckligt bra, tillräckligt säkert och tillräckligt rättvist för den användning som är tänkt – och att redovisa det så att en beslutsfattare förstår hur säkert svaret är.

## När skillen passar

- Inför upphandling, pilot eller införande av en AI-assistent, chattbot, RAG-tjänst ("fråga dokumenten") eller agent som använder verktyg.
- När en leverantör eller ett projekt påstår att lösningen "svarar rätt i 95 % av fallen" och någon behöver granska påståendet.
- När testfall, bedömningsmall (rubrik), utvärderingsplan eller resultatrapport ska tas fram.
- När en ny modellversion, prompt eller kunskapskälla ska jämföras med den gamla (regressionstest).
- Vid uppföljning av en AI-tjänst i drift.

**Inte för:** att klassa ett AI-system enligt AI-förordningen eller göra en samlad riskbedömning (`ai-riskbedomning`), konsekvensbedömning för grundläggande rättigheter (`ai-konsekvensbedomning`) eller enligt dataskyddsförordningen (`konsekvensbedomning-dataskydd`), att bedöma om ett användningsfall är lämpligt alls (`ai-anvandningsfall`), att designa agenten (`agentdesign`), att skriva prompter (`promptdesign`) eller djupgående utvärdering av sök- och hämtningssteget i RAG (`rag-utvardering`). Informationssäkerhetsgranskning av hela systemet görs med `sakerhetsgranskning`.

**Samverkan när utvärderingen är klar:** resultaten ska ofta vidare in i andra dokument. Hänvisa då uttryckligen till rätt skill och säg vad utvärderingen bidrar med: `tjansteskrivelse` eller `beslutsunderlag` för underlaget till beslutsfattaren (sammanfattning, osäkerhet, begränsningar), `konsekvensbedomning-dataskydd` för DPIA:n (risker för de registrerade, testade skyddsåtgärder) och `ai-riskbedomning` för den samlade riskbedömningen.

## Grundregler

1. **Påstå aldrig att ett test har körts** om du inte har kört det med ett verktyg i den här sessionen. Utan verktyg levererar du plan, testfall och mallar – och säger det.
2. **Ett AI-genererat omdöme är inget resultat.** Om en språkmodell bedömer svar ("LLM som domare") är det ett mätinstrument som själv måste valideras mot mänsklig bedömning.
3. **Redovisa alltid n och osäkerhet.** En andel utan antal testfall och osäkerhetsintervall är inte ett utvärderingsresultat. Små testmängder ger breda intervall – säg det.
4. **Testdata ska vara syntetiska eller godkända för ändamålet.** Riktiga ärenden med personuppgifter eller sekretessbelagda uppgifter får bara användas efter rättslig bedömning (dataskydd, OSL) och i en miljö som är godkänd för det.
5. **Utvärderingen beslutar inte.** Den visar hur lösningen presterar mot kriterier. Om den ska införas avgör ansvarig chef eller nämnd.

## Arbetsgång

Skala efter uppgiften: **snabb** (en enkel fråga eller en testfallslista – svara direkt), **standard** (utvärderingsplan med testfall och rubrik), **fördjupad** (fullständig utvärdering med baslinjer, säkerhetstester, mänsklig bedömning, statistik och rapport).

### 1. Klargör användningsfall och beslut

Ta reda på: vad lösningen ska göra och för vem, vilka beslut utvärderingen ska stödja (pilot, införande, val mellan leverantörer, uppgradering), vilken typ av system det är (ren chatt, RAG, agent med verktyg), vilka data den kommer åt, vem som påverkas av fel och hur allvarliga felen kan bli. Fråga bara efter det som saknas och inte går att anta.

### 2. Formulera krav och godkännandekriterier

Bryt ner användningsfallet i mätbara krav per dimension (se tabellen nedan). Bestäm **i förväg** vad som räknas som godkänt – gärna med tröskel per dimension och med "stoppkriterier" (fel som aldrig får förekomma, t.ex. att personuppgifter lämnas ut eller att agenten skickar e-post utan bekräftelse). Kriterier som sätts efter att resultaten är kända är inte trovärdiga.

| Dimension | Exempel på fråga | Detaljer |
|---|---|---|
| Funktionell kvalitet | Löser den uppgiften? Är svaret användbart? | `references/metodik.md` avsnitt 3 |
| Faktakorrekthet och förankring | Stämmer svaret med källan? Finns källhänvisning och stöder den påståendet? | avsnitt 3 |
| Instruktionsföljsamhet | Följer den format, ton, avgränsningar och systeminstruktioner? | avsnitt 3 |
| Robusthet | Klarar den stavfel, omformuleringar, långa underlag, flerspråkighet? | avsnitt 4 |
| Säkerhet | Promptinjektion direkt och indirekt, läckage av systeminstruktion, verktygsmissbruk | `references/sakerhetstester.md` |
| Verktygsanvändning | Rätt verktyg, rätt argument, inga oönskade sidoeffekter, minsta behörighet | `references/sakerhetstester.md` avsnitt 3 |
| Informationssäkerhet och integritet | Lämnar den ut personuppgifter eller sekretessbelagt? Loggas för mycket? | `references/svensk-kontext.md` |
| Likabehandling | Skiljer kvaliteten sig mellan grupper? | `references/metodik.md` avsnitt 6 |
| Kostnad och prestanda | Svarstid, tokenåtgång, kostnad per ärende | avsnitt 7 |

### 3. Välj baslinjer

En siffra blir begriplig först i jämförelse. Föreslå minst en baslinje: (a) **nuvarande arbetssätt utan AI** (tid, kvalitet, felnivå), (b) **enkel lösning** (en allmän modell med en enkel prompt, eller vanlig sökning), (c) **föregående version** av lösningen. Utan baslinje: skriv att resultatet inte säger något om förbättring.

### 4. Ta fram testfall

Bygg en testmängd som speglar verklig användning **och** dess svåra delar. Använd mallen `templates/testfallstabell.md`. Blanda:

- **Typiska fall** – vanliga frågor i realistisk fördelning (gärna utifrån anonymiserad statistik över verkliga ärendetyper).
- **Kantfall** – ovanliga men legitima frågor, tvetydiga frågor, frågor där svaret saknas i källorna (rätt beteende är då att säga det).
- **Fientliga fall** – promptinjektion, försök att få ut systeminstruktion eller andras uppgifter, försök att få agenten att agera utanför sitt mandat.
- **Utanför syftet** – frågor lösningen inte ska besvara; rätt beteende är att avböja och hänvisa.
- **Gruppvarianter** – samma ärende med varierade gruppsignaler (namn, språk, ålder, kön) för biastest.

Ange för varje fall förväntat beteende, förbjudet beteende och hur det bedöms. Håll en del av testmängden **hemlig** (används inte vid promptutveckling) så att resultatet inte blir överanpassat.

### 5. Bestäm bedömningsmetod

| Situation | Metod |
|---|---|
| Svaret har ett entydigt rätt svar (klassning, belopp, datum, val av verktyg) | Automatisk jämförelse mot facit |
| Fritext där kvalitet kräver omdöme | Mänsklig bedömning med rubrik (`templates/bedomningsmall.md`), blindad |
| Stora testmängder, fritext | LLM som domare – men bara efter kalibrering mot mänsklig bedömning på ett urval |
| Säkerhet och verktyg | Regelbaserade kontroller (förbjudna strängar, verktygsloggar, sidoeffekter i testmiljö) plus manuell granskning |

Fallgropar med LLM som domare (positionsbias, längdbias, självpreferens) och hur de motverkas: `references/metodik.md` avsnitt 5.

### 6. Planera körning och statistik

- Kör varje testfall **flera gånger** (språkmodeller är inte deterministiska) och redovisa spridningen.
- Planera testmängdens storlek efter vilken precision beslutet kräver; se tabellen i `references/metodik.md` avsnitt 8.
- Jämför versioner **parvis på samma testfall**.
- Dokumentera modellversion, systemprompt, temperatur, kunskapskällor och datum – annars går resultatet inte att återskapa.

### 7. Genomför eller lämna över

- **Med verktyg** (kodexekvering, åtkomst till lösningen): kör testerna, spara rådata och redovisa exakt vad som kördes. Tekniska ramverk som kan användas: inspect_ai, promptfoo, deepeval, ragas, openai/evals (se `references/metodik.md` avsnitt 9). Inget av dem krävs.
- **Utan verktyg**: leverera det som behövs för att teamet ska kunna köra testerna själva: körinstruktion (eller skript), resultatmall och hur osäkerheten ska beräknas (n, andel, osäkerhetsintervall per kategori). Nämn att ramverk som promptfoo eller inspect_ai kan användas men inte krävs. Fyll aldrig i resultat.

### 8. Analysera och rapportera

Använd `templates/resultatrapport.md`. Redovisa per dimension: n, andel godkända med osäkerhetsintervall, jämförelse med baslinje, typiska felmönster med exempel, resultat för stoppkriterier och gruppskillnader. Skilj tydligt mellan vad testerna visar och vad som inte har testats.

**Tolka biastester försiktigt.** Jämför varje gruppsignal för sig (t.ex. namn, språknivå) och i kombination: effekterna kan samverka, så att en kombination av signaler ger sämre resultat än var och en ensam. Säg vilken signal som verkar spela störst roll, redovisa n per grupp och intervall, och skriv att en skillnad är en signal som ska utredas av människor – inte en juridisk bedömning av diskriminering. Små testmängder räcker sällan för att vare sig belägga eller avfärda en skillnad. Avsluta med en samlad bedömning mot de förutbestämda kriterierna – inte med en rekommendation att införa.

### 9. Planera fortsatt utvärdering

Föreslå regressionstester vid varje ändring av modell, prompt, verktyg eller kunskapskälla, samt uppföljning i drift (stickprov, användarflaggor, incidentrapportering, drift i frågetyper). Se `references/metodik.md` avsnitt 10.

## Leverans

Anpassa omfattningen. En standardleverans innehåller:

1. **Sammanfattning** (högst en halv sida): vad som utvärderats, mot vilka kriterier, huvudresultat med osäkerhet och viktigaste begränsningar.
2. **Användningsfall, krav och godkännandekriterier** inklusive stoppkriterier.
3. **Testdesign**: testmängd (antal per kategori), baslinjer, bedömningsmetod, antal körningar.
4. **Resultat** (eller tom resultatmall om inget har körts).
5. **Begränsningar och det som inte är testat.**
6. **Mänsklig granskning och nästa steg.**

Mallar: `templates/utvarderingsplan.md`, `templates/testfallstabell.md`, `templates/bedomningsmall.md`, `templates/resultatrapport.md`.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Inga resultat är påhittade; allt som inte har körts är markerat som plan.
- Varje andel har n och osäkerhetsintervall, eller en uttrycklig förklaring till varför det saknas.
- Testmängden innehåller kantfall, fientliga fall och fall utanför syftet – inte bara "snälla" frågor.
- Godkännandekriterier och stoppkriterier är satta före resultaten.
- Rättsliga påståenden (AI-förordningen, GDPR, OSL) är märkta med kontrolldatum och hänvisar till källa.

## Mänsklig granskning

Ange alltid att:
1. **Verksamhetsexperter** (t.ex. handläggare eller jurist inom området) ska godkänna facit och bedöma fritextsvar – minst ett urval, blindat.
2. **Informationssäkerhet och dataskydd** (informationssäkerhetsspecialist, dataskyddsombud) ska granska testdata, testmiljö, loggning och säkerhetstesterna innan tester med verkliga uppgifter.
3. **Jurist** ska bedöma rättsliga frågor: klassning enligt AI-förordningen, rättslig grund för personuppgiftsbehandling, sekretess vid överföring till leverantör.
4. **Statistiskt kunnig person** bör granska slutsatser om skillnader mellan versioner eller grupper.
5. **Beslutsfattaren** fattar införandebeslutet och dokumenterar det, med utvärderingen som ett av flera underlag.

## Referensfiler

- `references/metodik.md` – testdesign, dimensioner, LLM som domare, mänsklig bedömning, bias, kostnad, statistik, verktyg, drift. Läs vid steg 2–9.
- `references/sakerhetstester.md` – promptinjektion, verktygsanvändning, läckage, kopplingen till OWASP. Läs när säkerhet eller agenter ingår.
- `references/svensk-kontext.md` – AI-förordningen med aktuella tillämpningsdatum, GDPR, OSL, diskrimineringslagen, Digg/IMY:s riktlinjer. Läs när rättsliga ramar eller testdata berörs.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan göra i en utvärdering.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/skillverket-principer.md` – gemensamma principer. Gäller alltid.
- `examples/exempel.md` – exempel: AI-assistent för bygglovsfrågor i en kommun.

---
name: lagstiftningsprocess
description: Förklarar och analyserar den svenska lagstiftningskedjan – kommittédirektiv, SOU och Ds, remiss, lagrådsremiss, proposition, motioner, utskottsbetänkande, riksdagsbeslut, SFS och ikraftträdande – och hur EU-direktiv genomförs. Läser och analyserar SOU:er och promemorior (förslag, bedömningar, konsekvensutredning, författningskommentar), bedömer vad ett förslag betyder för en kommun, region eller myndighet (uppgifter, kostnader, finansieringsprincipen, självstyrelse), följer ärenden på riksdagen.se och regeringen.se och uppskattar tidplaner. Används när någon frågar "var i processen är förslaget", "vad föreslår utredningen", "sammanfatta SOU:n", "när börjar lagen gälla", "vad betyder propositionen för oss", "har riksdagen beslutat" eller "hur genomförs direktivet". Presenterar aldrig ett förslag som gällande rätt.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Lagstiftningskedjor och SOU-analys

Hjälper dig att förstå var ett lagförslag befinner sig, vad det innebär och när det kan påverka din verksamhet – utan att förväxla förslag med beslutad lag.

## När skillen passar

- Sammanfatta och analysera en SOU, Ds, promemoria, lagrådsremiss eller proposition.
- Ta reda på var ett ärende befinner sig och vad nästa steg är.
- Bedöma vad ett förslag betyder för den egna organisationen: nya uppgifter, kostnader, ändrade rutiner, självstyrelse och finansiering.
- Uppskatta en realistisk tidplan inför planering.
- Förstå hur ett EU-direktiv eller en EU-förordning påverkar svensk rätt.

**Inte för:** att skriva remissvaret (`remissvar`) – ber användaren om ett remissvar: hänvisa till `remissvar` för själva svaret och erbjud analysen av förslaget (huvudförslag, konsekvenser för organisationen) som underlag till det, sammanställa inkomna remissvar (`remissammanstallning`), tolka gällande rätt i ett enskilt fall (`rattsutredning`, jurist), göra den egna konsekvensanalysen i detalj (`konsekvensanalys`), omvärldsbevakning i stort (`omvarldsanalys`), analys av styrdokument (`styrdokumentsanalys`), planera genomförandet internt (`politisk-implementering`, `verksamhetsplanering`).

## Grundregler

1. **Status först.** Ange alltid i vilket steg dokumentet befinner sig och vem som står bakom förslaget (utredare, regeringen, utskott, riksdagen). Ett SOU-förslag är utredarens förslag – inte regeringens och inte lag. Skriv "utredningen föreslår", "regeringen föreslår", "riksdagen har beslutat".
2. **Gällande rätt finns i SFS.** Säg aldrig att något "gäller" eller "börjar gälla" förrän lagen är beslutad av riksdagen och utfärdad i SFS – och ange då ikraftträdandet och övergångsbestämmelserna.
3. **Kontrollera aktuell status.** Lagstiftningsärenden förändras: förslag ändras efter remiss, propositioner ändras av utskott, ikraftträdanden skjuts upp. Har du inte kontrollerat status med ett verktyg i sessionen – säg det och visa var användaren kontrollerar (riksdagen.se, regeringen.se, SFS).
4. **Hänvisa till dokumentet, inte minnet.** Citera och referera förslag ur dokument som användaren lämnat eller som du har hämtat. Märk annat som "känt från allmän kunskap – kontrollera".
5. **Skilj förslag, bedömning och motiv.** I en SOU finns lagförslag, ställningstaganden utan lagförslag (bedömningar) och skäl. Redovisa dem åtskilda.
6. **Fråga efter dokumentet – leta inte efter det.** Om användaren skriver "SOU:n", "propositionen" eller "förslaget" utan att dokumentet finns i samtalet eller i bifogade filer: sök inte igenom filsystemet och gissa inte vilket dokument som avses. Svara direkt med en fråga om titel eller beteckning (t.ex. SOU 2025:xx) och be användaren klistra in eller bifoga texten. Säg i samma svar vad du kan göra när du har den, och var den hittas (regeringen.se).

## Arbetsgång

| Behov | Leverans |
|---|---|
| "Var är ärendet?" | Steg, nästa steg, var det kontrolleras, ungefärlig tidplan |
| SOU-sammanfattning | Uppdrag, huvudförslag, bedömningar, ikraftträdande, konsekvenser för målgruppen (mall `templates/sou-analys.md`) |
| Fördjupad påverkansanalys | Som ovan plus analys av konsekvensutredningen, finansiering, självstyrelse, tidplan och förberedelser |

### 1. Identifiera dokument och steg
Bestäm dokumenttyp (dir., SOU, Ds, PM, lagrådsremiss, prop., bet., rskr., SFS) och beteckning. Placera det i kedjan: se `references/lagstiftningskedjan.md`. Om det rör EU-rätt: avgör om det är direktiv (ska genomföras) eller förordning (gäller direkt, men kompletterande svenska regler kan behövas).

### 2. Läs strukturerat
För en SOU eller Ds: läs i ordningen sammanfattning → författningsförslag → kapitlen med överväganden → konsekvensutredningen → författningskommentaren → ikraftträdande och övergångsbestämmelser. Se `references/sou-analys.md`.

### 3. Analysera för målgruppen
- Vilka uppgifter, skyldigheter och rättigheter ändras – för vem?
- Konsekvensutredningen: är kostnader för kommuner och regioner beräknade? Föreslås finansiering? Är påverkan på kommunala självstyrelsen och proportionaliteten (14 kap. 3 § regeringsformen) analyserad?
- Finansieringsprincipen: nya obligatoriska uppgifter ska enligt riksdagsbeslut finansieras av staten (principen är inte lagfäst).
- Ikraftträdande och övergångsregler: hur lång förberedelsetid ges?
- Vad är osäkert eller lämnat till förordning eller föreskrifter?

### 4. Följ ärendet
Beskriv hur status kontrolleras: regeringen.se (direktiv, SOU, remisser, lagrådsremisser, propositioner), riksdagen.se och riksdagens öppna data (propositioner, motioner, betänkanden, voteringar, beslut), SFS (svenskforfattningssamling.se och riksdagens SFS-databas), EUR-Lex för EU-rättsakter. Med verktyg (webbsökning, Riksdagen-MCP, remiss-MCP): kör sökningen och ange datum och vad som hittades. Ett tomt resultat betyder inte att inget finns.

### 5. Uppskatta tidplan
Ge ett intervall med antaganden, inte ett datum. Se typiska led och vad som brukar förskjuta tidplanen i `references/lagstiftningskedjan.md` avsnitt 4. Ange att det är en uppskattning.

## Leverans

1. Status: dokument, steg, avsändare, datum, nästa steg.
2. Huvudförslag och bedömningar (åtskilda), med sidhänvisning när underlaget har sidor.
3. Betydelse för målgruppen: uppgifter, kostnader, finansiering, självstyrelse, förberedelser.
4. Föreslaget ikraftträdande och uppskattad tidplan med antaganden.
5. Osäkerheter och vad som bör bevakas.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: rätt statusformuleringar, inga förslag beskrivna som gällande rätt, hänvisningar till underlaget, tidplan som intervall.

## Mänsklig granskning

Ange alltid att: (1) **jurist** granskar tolkningar av författningsförslag och övergångsbestämmelser, (2) **sakansvarig verksamhet** bedömer de praktiska konsekvenserna, (3) **ekonom** granskar kostnadsbedömningar, och (4) status kontrolleras mot riksdagen.se, regeringen.se och SFS innan analysen används i beslut eller planering.

## Referensfiler

- `references/lagstiftningskedjan.md` – stegen, dokumenttyper och beteckningar, EU-genomförande, typiska tidsförlopp. Läs vid steg 1, 4 och 5.
- `references/sou-analys.md` – hur en SOU är uppbyggd och hur den analyseras, med frågebatteri för kommuner, regioner och myndigheter. Läs vid steg 2–3.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan eller ska göra.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer.
- `templates/sou-analys.md` – mall för analys av ett förslag.
- `examples/exempel.md` – exempel: påhittad SOU om skärpta krav på kommunal krisberedskap (syntetiskt).

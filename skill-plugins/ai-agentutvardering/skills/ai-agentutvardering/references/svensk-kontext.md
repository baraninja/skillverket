# Svensk och europeisk kontext för AI-utvärdering

Uppgifterna kontrollerades 2026-12-08. Rättsläget för AI ändras snabbt – kontrollera aktuell lydelse innan du hänvisar i ett beslutsunderlag. Det här är orientering, inte en rättslig bedömning.

## Innehåll

1. AI-förordningen och AI-omnibusen
2. Dataskydd
3. Offentlighet och sekretess
4. Diskrimineringslagen
5. Svenska vägledningar och aktörer
6. Vad det betyder för utvärderingen

## 1. AI-förordningen och AI-omnibusen

AI-förordningen, förordning (EU) 2024/1689, trädde i kraft den 1 augusti 2024 och tillämpas stegvis. Den ändrades genom förordning (EU) 2026/1744 (digital omnibusförordning om AI), som offentliggjordes i EUT den 24 juli 2026 och trädde i kraft den 27 juli 2026.

| Från | Vad (efter ändringen 2026) |
|---|---|
| 2 februari 2025 | Allmänna bestämmelser (kapitel I, bl.a. AI-kunnighet i artikel 4) och förbjudna AI-praktiker (kapitel II) |
| 2 augusti 2025 | Regler för AI-modeller för allmänna ändamål, styrning och sanktioner |
| 2 augusti 2026 | Huvuddelen av förordningen, bl.a. transparenskrav i artikel 50 |
| 2 december 2026 | Nya förbud som infördes genom omnibusen; märkningskrav (artikel 50.2) för generativa system som släppts ut före 2 augusti 2026 |
| 2 december 2027 | Krav på fristående högrisksystem enligt artikel 6.2 och bilaga III (t.ex. vissa system för tillgång till offentliga förmåner och tjänster, anställning, utbildning) |
| 2 augusti 2028 | Krav på högrisksystem som ingår i produkter enligt artikel 6.1 och bilaga I |
| 2 augusti 2030 | Senaste dag för leverantörer och tillhandahållare av högrisksystem som är avsedda att användas av offentliga myndigheter och som redan fanns på marknaden att uppfylla kraven |

Omnibusen formulerade också om skyldigheten om AI-kunnighet (artikel 4): leverantörer och tillhandahållare ska vidta åtgärder för att *främja* AI-kunnighet hos personal som arbetar med AI-system.

**För utvärderingen betyder det:**
- Om systemet kan vara ett högrisksystem kräver förordningen bl.a. riskhanteringssystem, datastyrning, teknisk dokumentation, loggning, mänsklig tillsyn samt lämplig noggrannhet, robusthet och cybersäkerhet. En utvärdering enligt denna skill kan vara en del av underlaget men ersätter inte bedömningen av om systemet är högrisk – den görs med `ai-riskbedomning` och av jurist.
- Offentliga organ som använder vissa högrisksystem ska göra en konsekvensbedömning avseende grundläggande rättigheter (`ai-konsekvensbedomning`).
- Chattbottar som interagerar med människor omfattas av transparenskrav: användaren ska förstå att den talar med ett AI-system. Testa att lösningen faktiskt upplyser om det.

Konsoliderade versioner på EUR-Lex saknar rättslig verkan; endast den text som offentliggjorts i EUT gäller.

## 2. Dataskydd

Dataskyddsförordningen (EU) 2016/679 och lagen (2018:218) med kompletterande bestämmelser gäller när personuppgifter behandlas – vid utveckling, testning och drift.

- **Testdata:** använd syntetiska data så långt det går. Om verkliga ärenden behövs: rättslig grund, ändamålsbegränsning, uppgiftsminimering, åtkomstbegränsning och gallring måste vara bedömda. Pseudonymiserade uppgifter är fortfarande personuppgifter.
- **Känsliga personuppgifter** (t.ex. hälsa, etniskt ursprung, religion, sexuell läggning) kräver särskilt stöd. Samla inte in sådana uppgifter för biastester; använd syntetiska personer.
- **Konsekvensbedömning:** behandling med ny teknik som sannolikt innebär hög risk kräver konsekvensbedömning enligt artikel 35 (`konsekvensbedomning-dataskydd`).
- **Automatiserat beslutsfattande** (artikel 22) – testa om lösningen i praktiken fattar beslut eller bara ger underlag.
- **Korrekthet:** en lösning som hittar på uppgifter om personer kan bryta mot principen om korrekthet.
- IMY har publicerat *GDPR vid användning av generativ AI* (februari 2025) och löpande vägledning om AI och dataskydd.

## 3. Offentlighet och sekretess

- **Sekretess vid överföring till leverantör:** att lämna sekretessbelagda uppgifter till en AI-tjänst som drivs av en extern leverantör kräver stöd i offentlighets- och sekretesslagen (2009:400). Sedan den 1 juli 2023 finns en sekretessbrytande bestämmelse för utlämnande till privata tjänsteleverantörer för teknisk bearbetning eller lagring (10 kap. 2 a § OSL), som samverkar med lagen (2020:914) om tystnadsplikt vid utkontraktering. Om bestämmelsen är tillämplig – och vad som gäller vid överföring till tredjeland – ska jurist bedöma.
- **Allmänna handlingar:** prompter, AI-svar, loggar och testresultat kan vara allmänna handlingar. Utvärderingsmaterial ska hanteras enligt organisationens informationshanteringsplan och arkivregler.
- **Säkerhetsfynd** kan behöva sekretessprövas innan de lämnas ut.

## 4. Diskrimineringslagen

Diskrimineringslagen (2008:567) förbjuder diskriminering som har samband med kön, könsöverskridande identitet eller uttryck, etnisk tillhörighet, religion eller annan trosuppfattning, funktionsnedsättning, sexuell läggning eller ålder, bland annat inom offentlig anställning och när offentligt anställda ger stöd, hjälp eller annan service. Biastester bör täcka de grunder som är relevanta för tjänsten. En AI-lösning som ger sämre service till vissa grupper kan leda till indirekt diskriminering även utan avsikt. Bedömningen av om något är diskriminering i rättslig mening görs av jurist, inte av utvärderingen.

## 5. Svenska vägledningar och aktörer

| Aktör | Relevans |
|---|---|
| Digg och IMY | *Riktlinjer för generativ AI inom offentlig förvaltning* (januari 2025) – icke bindande, om bl.a. styrning, risker, dataskydd och kompetens. Digg och PTS slås samman till Digitaliseringsmyndigheten den 1 januari 2027; webbadresser kan ändras |
| IMY | Dataskydd och AI; vägledning om generativ AI |
| Upphandlingsmyndigheten | Stöd för upphandling av AI, bl.a. krav på testbarhet |
| eSam | Vägledningar om digital samverkan och rättsliga frågor |
| SKR | Stöd till kommuner och regioner |

Internationella metodkällor som används i skillen: NIST AI RMF 1.0 och NIST AI 600-1 (USA, frivilliga), OWASP:s topp-10-listor, UK AI Playbook (2025).

## 6. Vad det betyder för utvärderingen

- Planera in juridisk granskning av testdata och testmiljö **innan** tester med verkliga uppgifter.
- Dokumentera utvärderingen så att den kan ingå i teknisk dokumentation, konsekvensbedömningar och upphandlingsunderlag.
- Ställ krav i upphandling på att leverantören ger tillgång till testmiljö, versionsinformation, loggar och möjlighet till egna tester – annars går lösningen inte att utvärdera oberoende.

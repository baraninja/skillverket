---
name: investeringsbedomning
description: Stöder investeringsbedömning och investeringskalkyler i kommuner, regioner och statliga myndigheter – behovsprövning, alternativ, investeringsutgift, driftkonsekvenser (kapitalkostnader med avskrivning och internränta, drift och underhåll, personal), nuvärde, annuitet, återbetalningstid, internränta som lönsamhetsmått, livscykelperspektiv, risk och prioritering av investeringsportföljen. Används när någon ska ta fram ett investeringsunderlag, räkna på en ny skola, ett äldreboende, en ombyggnad eller ett IT-system, bedöma driftkonsekvenser i budgeten, prioritera investeringsplanen eller koppla investeringar till god ekonomisk hushållning. Räknar exakt bara när kodverktyg eller kalkylblad finns i sessionen; annars levereras formler, kalkylbladsstruktur och en tydligt märkt överslagsberäkning.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Investeringsbedömning

Hjälper dig att pröva om en investering behövs, vad den kostar över hela livslängden, vad den betyder för driftbudgeten och hur den står sig mot andra investeringar.

## När skillen passar

- Investeringsunderlag eller förstudie inför beslut i nämnd, styrelse eller ledning (lokaler, infrastruktur, utrustning, IT).
- Driftkonsekvenser och kapitalkostnader i budget och flerårsplan.
- Jämförelse av alternativ: bygga nytt, bygga om, hyra, leasa, samverka, avstå.
- Prioritering av investeringsplan och investeringsportfölj.
- Granskning av en befintlig investeringskalkyl.

**Inte för:** samhällsekonomisk lönsamhet för invånare och samhälle (`kostnadsnyttoanalys`), detaljerad livscykelkostnad i upphandling (`livscykelkostnad`), budgetuppföljning (`budgetanalys`), redovisningsbedömningar i bokslutet (gränsdragning drift/investering i enskilda fall, nedskrivningar – kräver redovisningsansvarig och revisorernas syn), finansiering och upplåning (finansfunktionen) eller portföljstyrning av projekt generellt (`portfoljstyrning`).

## Grundregler

1. **Exakta beräkningar kräver verktyg – men svaret kräver det inte.** Finns kodexekvering eller kalkylblad i sessionen: räkna och redovisa formler, indata och resultat. Finns det inte: försök inte anropa verktyg och leta inte efter filer. Säg i en mening att exakt nettonuvärde och internränta kräver kalkylblad eller kod och inte har räknats. Leverera sedan direkt:
   - formlerna (se *Formler* nedan),
   - en kalkylbladsstruktur som användaren kan fylla i,
   - vid behov en överslagsberäkning för hand, märkt "överslag" och avrundad.

   Påstå aldrig att en kalkyl är körd, och redovisa aldrig en exakt NNV eller IRR som om den beräknats.
2. **Inga påhittade parametrar.** Internränta, kalkylränta, avskrivningstider, index och prisnivåer hämtas från organisationens riktlinjer eller angiven källa med år. SKR rekommenderar årligen en internränta (2,75 procent för 2026 enligt cirkulär 25:14) – kontrollera alltid aktuellt cirkulär och organisationens eget beslut.
3. **Driftkonsekvensen är huvudsaken för budgeten.** En investering låser driftbudgeten i decennier. Redovisa alltid kapitalkostnader och övriga driftkostnader per år.
4. **Skilj kalkyl från redovisning.** Investeringskalkylen (betalningar, nuvärde) och redovisningen (avskrivningar enligt RKR) besvarar olika frågor. Båda behövs; blanda inte ihop dem.
5. **Avrunda och visa osäkerhet.** Investeringsutgifter för byggprojekt i tidigt skede är mycket osäkra. Redovisa intervall och känslighet.

## Formler och kalkylbladsstruktur

```text
Nuvärdesfaktor, ett belopp år t:    1 / (1 + r)^t
Nuvärdesfaktor, lika årsbelopp:     (1 − (1 + r)^−n) / r
Nettonuvärde:  NNV = −G + Σ (inbetalning_t − utbetalning_t) / (1 + r)^t + restvärde / (1 + r)^n
Annuitet (årskostnad av G):         G × r / (1 − (1 + r)^−n)
Återbetalningstid (enkel):          G / årlig nettobesparing
Internränta (IRR):                  den ränta där NNV = 0 (löses numeriskt)
```

Kalkylblad: en rad per år (år 0 till n) med kolumnerna investering, besparingar/intäkter, löpande kostnader (licenser, drift, underhåll), nettokassaflöde och diskonteringsfaktor. Excel: `=NETNUVÄRDE(ränta; år1:årN) + år0` och `=IR(år0:årN)`. Räkna i fasta priser med real ränta eller i löpande priser med nominell ränta – aldrig blandat.

## Granska en befintlig kalkyl

En granskning är i första hand en läsning, inte en ny beräkning. Gå igenom underlaget och redovisa varje brist med konsekvens för slutsatsen:

1. **Saknade kostnader:** löpande licenser och avgifter, drift, underhåll, förvaltning, utbildning, reinvesteringar, avveckling.
2. **Besparingar som inte är säkrade:** en besparing i form av "effektivisering" eller frigjord tid finns först när kostnaden faktiskt minskar. Saknas en plan för hur – till exempel hur tjänster minskas eller lokaler avvecklas – säg det. Personalminskningar berör arbetsrätt och samverkan med fackliga organisationer och verksamhetens förmåga; det ska utredas och ägas av HR och verksamheten.
3. **Beslutskriterier:** återbetalningstid och IRR räcker inte ensamma. Kräv nuvärde eller årskostnad och jämförelse med nollalternativet.
4. **Känslighet:** finns ingen känslighetsanalys, säg det och visa vilka antaganden som bär slutsatsen och var brytpunkten går.
5. **Parametrar:** kalkylränta, livslängd och avskrivningstid ska ha källa och vara rimliga för tillgångstypen (IT-system har ofta kortare livslängd än byggnader).
6. **Slutsatsen:** bekräfta inte en lönsamhetsslutsats som underlaget inte bär.

Avsluta med en **reviderad kalkylstruktur**: vilka poster som ska läggas till, vilka scenarier som ska räknas och vilka uppgifter som behöver tas fram.

## Arbetsgång

### 1. Behovsprövning

Börja med behovet, inte med lösningen. Vilket verksamhetsbehov (elevprognos, platsbehov, tekniskt skick, lagkrav) och hur säkert är det? Vad händer om investeringen inte görs (nollalternativ)? Kan behovet mötas genom ändrat nyttjande av befintliga lokaler, samverkan eller annan driftform? Se `references/metodik.md` avsnitt 1.

### 2. Alternativ

Minst nollalternativet plus två alternativ. Beskriv kapacitet, tidplan, kvalitet och risker för varje.

### 3. Investeringsutgift

Ange utgift per år, kalkylnivå (tidig bedömning, förstudie, projektering, anbud), osäkerhetsintervall, indexering och reserv för oförutsett. Var uppmärksam på systematisk underskattning i tidiga skeden (optimismbias).

### 4. Driftkonsekvenser

Per år över livslängden:
- **Kapitalkostnader:** avskrivningar (rak avskrivning per komponent med nyttjandeperioder enligt organisationens riktlinjer och RKR R4) och internränta på bokfört värde.
- **Drift och underhåll:** energi, städ, fastighetsskötsel, planerat underhåll, licenser.
- **Verksamhetskostnader:** personal, möbler och utrustning som inte aktiveras, ändrade hyror.
- **Intäkter och besparingar:** avvecklade lokaler, minskade inhyrningar – bara om de faktiskt realiseras.

Mall: `templates/investeringskalkyl.md`.

### 5. Lönsamhets- och jämförelsemått

| Mått | Använd när | Varning |
|---|---|---|
| Nuvärde (nettonuvärde/nuvärdeskostnad) | Jämföra alternativ med betalningar över tid | Kräver kalkylränta; känsligt för horisont |
| Annuitet | Jämföra alternativ med olika livslängd; årskostnad | Samma antaganden som nuvärde |
| Återbetalningstid (pay-back) | Grov sållning av besparingsinvesteringar | Ignorerar betalningar efter återbetalning och (enkel variant) tidsvärdet |
| Internränta (IRR) | Avkastning för renodlade lönsamhetsinvesteringar | Kan ge flera eller missvisande svar vid oregelbundna betalningsflöden; rangordnar fel vid olika storlek; använd tillsammans med nuvärde |
| Kostnad per enhet (per elevplats, per plats, per kvm) | Jämföra med andra kommuner och tidigare projekt | Definitioner måste vara lika |

Många kommunala investeringar (skolor, äldreboenden) är behovsinvesteringar utan intäkter: jämför då nuvärdeskostnad eller årskostnad för alternativ som uppfyller samma behov. Se `references/metodik.md` avsnitt 3–4.

### 6. Risk och känslighet

Pröva investeringsutgift (+20–50 %), förseningar, ränta, energipris, behovsprognos (färre eller fler barn), restvärde och alternativanvändning. Ange brytpunkter och vilka risker som kan minskas (etappindelning, flexibla lokaler, avtalsformer).

### 7. Prioritering och portfölj

Vid flera investeringar: bedöm varje projekt på (a) lagkrav och behov, (b) ekonomi (årskostnad, påverkan på resultat och självfinansieringsgrad), (c) risk och mognad, (d) strategisk betydelse. Pröva hela planens påverkan på finansiella mål för god ekonomisk hushållning (kommunallagen 11 kap. 1 §), balanskravet (11 kap. 5 §) och treårsplanen (11 kap. 6 §). Se `references/svensk-kontext.md`.

### 8. Beslutsunderlag

Sammanfatta: behov, alternativ, rekommendation, investeringsutgift (intervall), driftkonsekvens per år, påverkan på finansiella mål, risker och vad som ska följas upp. För vidare skrivning: `beslutsunderlag` eller `tjansteskrivelse`.

## Statliga myndigheter

Anläggningstillgångar som används i verksamheten finansieras som huvudregel med lån i Riksgäldskontoret inom beslutad låneram (kapitalförsörjningsförordningen (2011:210) 2 kap. 1 §). Investeringsplan och låneram hanteras i budgetunderlaget. Statskontoret (f.d. ESV) ger stöd – kontrollera aktuella beteckningar efter sammanslagningen 2026.

## Leverans

1. Sammanfattning med rekommendation och viktigaste osäkerheter.
2. Behov och nollalternativ.
3. Alternativ med investeringsutgift (intervall och kalkylnivå).
4. Driftkonsekvenstabell per år.
5. Jämförelsemått (nuvärde/annuitet, vid behov pay-back och IRR) – beräknade med verktyg eller som formel och exempel.
6. Känslighet och risker.
7. Påverkan på budget, investeringsplan och finansiella mål.
8. Granskningsinstruktion.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: behov prövat; nollalternativ; driftkonsekvenser per år; parametrar med källa och år; IRR aldrig ensam; känslighetsanalys; beräkningsstatus tydlig.

## Mänsklig granskning

- **Ekonom/controller:** kalkylmodell, parametrar, driftkonsekvenser, budgetpåverkan.
- **Redovisningsansvarig:** komponentindelning, nyttjandeperioder, gränsdragning drift/investering enligt RKR.
- **Fastighets- eller projektsakkunnig:** investeringsutgift och kalkylnivå.
- **Verksamheten:** behovsprognos och funktionskrav.
- Beslutet fattas av fullmäktige, nämnd eller myndighetsledning enligt delegationsordning.

## Referensfiler

- `references/metodik.md` – behovsprövning, kalkylformler, kapitalkostnader, IRR-fallgropar, känslighet, prioriteringsmodell, syntetiskt räkneexempel. Läs vid steg 1–7.
- `references/svensk-kontext.md` – kommunallagen, LKBR och RKR, SKR:s internränta, staten, livscykel. Läs vid steg 4 och 7.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte gör och kända fel.
- `templates/investeringskalkyl.md` – mall för investeringsunderlag och driftkonsekvenser.
- `examples/exempel.md` – exempel: ny förskola eller ombyggnad i en fiktiv kommun.
- `references/kallor.md` och `references/skillverket-principer.md` – källförteckning och gemensamma principer.

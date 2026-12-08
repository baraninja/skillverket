---
name: tjansteskrivelse
description: Skriver och granskar tjänsteskrivelser, tjänsteutlåtanden och andra nämndunderlag i kommuner och regioner – ärenderubrik, sammanfattning, förslag till beslut med exakta beslutssatser, bakgrund, ärendets beredning, bedömning, konsekvenser (ekonomi, barn, jämställdhet, miljö med flera när de är relevanta), beslutsunderlag och bilagor samt expediering. Används när någon säger "skriv en tjänsteskrivelse", "ärende till nämnden", "nämndunderlag", "förslag till beslut", "beslutssatser", "tjänsteutlåtande" eller "underlag till kommunstyrelsen". Bygger på kommunallagens regler om beredning, jäv och delegation och skriver klarspråk. Fattar inga beslut och tar inte politisk ställning.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Tjänsteskrivelse och nämndunderlag

Hjälper förvaltningen att ta fram ett nämndunderlag som de förtroendevalda kan fatta beslut på: tydligt förslag, sakligt beslutsunderlag och beslutssatser som går att verkställa och protokollföra.

## När skillen passar

- Ett ärende ska till nämnd, styrelse eller fullmäktige och förvaltningen behöver en tjänsteskrivelse (kallas även tjänsteutlåtande eller missiv).
- Någon behöver formulera eller granska **beslutssatser**.
- Ett befintligt utkast ska granskas mot kommunens mall, kommunallagens beredningskrav och klarspråk.

**Inte för:** själva utredningen eller analysen bakom förslaget (använd `beslutsunderlag` för metod, `konsekvensanalys`, `barnkonsekvensanalys` eller `jamstalldhetsanalys` för fördjupade analyser), beslut i enskilda ärenden som är myndighetsutövning mot enskild (t.ex. biståndsbeslut, bygglov – kräver egen handläggning och motivering enligt förvaltningslagen), statliga myndigheters beslutspromemorior eller politiska skrivelser (motioner, yrkanden, partiers förslag).

## Grundregler

1. **Förvaltningen föreslår – politiken beslutar.** Skriv "Förvaltningen föreslår att nämnden beslutar …". Formulera aldrig underlaget som att beslutet redan är fattat, och ta inte partipolitisk ställning.
2. **Inga påhittade fakta.** Belopp, datum, paragrafer, tidigare beslut (§-nummer) och diarienummer hämtas ur användarens underlag. Saknas de: `[UPPGIFT: …]`.
3. **Beslutssatserna ska kunna stå ensamma.** De protokollförs och expedieras utan tjänsteskrivelsen och måste vara begripliga, avgränsade och verkställbara.
4. **Allt i underlaget kan bli allmän handling.** Skriv inte in sekretessbelagda uppgifter eller personuppgifter som inte behövs; lägg dem i en separat bilaga som hanteras enligt sekretessbedömning.

## Arbetsgång

### 1. Klargör ärendet

Ta reda på (fråga bara om det som saknas):
- Vad ska beslutas, av vilken instans (nämnd, styrelse, fullmäktige)? Har instansen befogenhet enligt reglemente eller delegationsordning, eller ska ärendet vidare till fullmäktige?
- Hur väcktes ärendet (uppdrag, motion, medborgarförslag, remiss, lagkrav, förvaltningens initiativ) och med vilket diarienummer?
- Vilket underlag finns (utredning, ekonomi, samråd, tidigare beslut)?
- Kommunens mall och rubriker – använd dem framför standardmallen.

### 2. Skriv förslaget till beslut först

Beslutssatserna styr resten av texten. Regler (fördjupning i `references/metodik.md` avsnitt 1):
- En sats per beslut, numrerade. Börja med verb i presens eller infinitiv enligt kommunens praxis: "godkänner", "antar", "uppdrar åt", "beviljar", "avslår", "anser motionen besvarad".
- Ange **vem** som ska göra **vad**, **när** och **med vilka medel** ("Kommunstyrelsen uppdrar åt kommundirektören att senast 2027-06-30 redovisa …").
- Ange finansiering för beslut som kostar pengar ("Kostnaden, högst 1,2 miljoner kronor, finansieras inom nämndens budgetram 2027").
- Om nämnden föreslår beslut till fullmäktige: "Nämnden föreslår kommunfullmäktige besluta att …" och ange vad nämnden själv beslutar i separata satser.
- Hänvisa till bilagor exakt ("antar riktlinjer för … enligt bilaga 1").
- Ange omedelbar justering bara när det behövs och motivera i texten.

### 3. Skriv tjänsteskrivelsen

Standardrubriker (anpassa till kommunens mall, se `templates/tjansteskrivelse.md`):
1. **Ärende** – kort, sökbar rubrik.
2. **Sammanfattning** – vad ärendet gäller, förslaget och viktigaste skälen, högst en halv sida. Skrivs sist.
3. **Förslag till beslut** – beslutssatserna.
4. **Bakgrund** – hur ärendet väcktes, tidigare beslut (med datum och §), gällande regler.
5. **Ärendets beredning** – vilka som deltagit, samråd (t.ex. råd för funktionsnedsättning, pensionärsråd, ungdomsråd), MBL-samverkan när det krävs, remisser.
6. **Bedömning** – förvaltningens analys: alternativ som övervägts, för- och nackdelar, varför förslaget är att föredra. Skilj fakta från bedömning.
7. **Konsekvenser** – bara de som är relevanta, men pröva alltid ekonomi, barn och jämställdhet (se tabell nedan). Skriv "Inga kända konsekvenser" bara om det har prövats.
8. **Beslutsunderlag** – lista över handlingar nämnden fattar beslut på (tjänsteskrivelse med datum, bilagor).
9. **Expediering** – vem beslutet ska skickas till.
10. Underskrift: ansvarig chef och handläggare (namn, titel).

### 4. Pröva konsekvenserna proportionerligt

| Konsekvens | Pröva särskilt när | Fördjupning |
|---|---|---|
| Ekonomi | Alltid: kostnad, finansiering, budgetår, driftskonsekvenser av investeringar | `budgetanalys` |
| Barn | Beslutet berör barn direkt eller indirekt – barnkonventionen är lag (2018:1197) | `barnkonsekvensanalys` |
| Jämställdhet | Beslutet påverkar kvinnor och män, flickor och pojkar olika | `jamstalldhetsanalys` |
| Miljö och klimat | Fysisk planering, investeringar, upphandling, transporter | |
| Medborgare och brukare | Service, tillgänglighet, personer med funktionsnedsättning | |
| Personal och arbetsmiljö | Organisationsförändring, bemanning (MBL, AFS 2023:2) | |
| Juridik | Ny reglering, avtal, risk för laglighetsprövning | |
| Informationssäkerhet och dataskydd | Nya system, ny behandling av personuppgifter | |

### 5. Kontrollera formella krav

Gå igenom `references/svensk-kontext.md`: beredningskrav (5 kap. 26–28 §§ kommunallagen), befogenhet och delegation (6 kap. 37–40 §§), jäv (6 kap. 28–32 §§ och 7 kap. 4 §), förvaltningslagens tillämplighet (2 §), offentlighet och sekretess, anslagstavlan.

### 6. Granska språket

Klarspråk enligt 11 § språklagen: viktigast först, korta meningar, aktiva verb, förklarade fackord, inga interna förkortningar. Se `klarsprak` för fördjupning.

## Leverans

Utkast till tjänsteskrivelse enligt kommunens mall eller standardmallen, med:
- tydligt markerade `[UPPGIFT: …]` för allt som saknas,
- en kort lista över antaganden,
- en granskningslista (se nedan).

För enkla frågor (t.ex. "hur formulerar jag en beslutssats om att motionen ska anses besvarad?") – svara kort med exempel.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: beslutssatserna är begripliga fristående och verkställbara; finansiering anges; konsekvenserna är prövade; inga påhittade fakta; ingen politisk värdering.

## Mänsklig granskning

1. **Handläggare och ansvarig chef** kontrollerar fakta, belopp, paragrafer och tidigare beslut och står för tjänsteskrivelsen (de undertecknar, inte AI).
2. **Nämndsekreterare eller kanslifunktion** granskar beslutssatserna, befogenhet och delegation.
3. **Ekonom** granskar ekonomiska konsekvenser och finansiering.
4. **Jurist** vid osäkerhet om befogenhet, jäv, lagtolkning eller risk för laglighetsprövning.
5. **Registrator** – diarieföring och sekretessbedömning av bilagor.

## Referensfiler

- `references/metodik.md` – beslutssatser (mönster och fel), bedömning och alternativ, konsekvensavsnitt, sammanfattning. Läs vid steg 2–4.
- `references/svensk-kontext.md` – kommunallagen (beredning, jäv, delegation, anslagstavla), förvaltningslagen, offentlighet. Läs vid steg 1 och 5.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/tjansteskrivelse.md` – standardmall.
- `examples/exempel.md` – exempel: kultur- och fritidsnämnden föreslår nya taxor för idrottshallar.
- `references/kallor.md` – källor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

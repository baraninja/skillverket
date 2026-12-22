---
name: scenarioanalys
description: Leder scenario- och framtidsanalys för offentlig sektor – väljer mellan explorativa och normativa scenarier, identifierar drivkrafter och kritiska osäkerheter, bygger scenariokors (2x2), skriver scenarioberättelser, genomför backcasting från en önskad framtid och vindtunneltestar strategier och planer mot flera framtider, med horisontspaning som underlag. Används när någon vill "ta fram scenarier", "göra en framtidsanalys", "framtidsspaning", "scenarioworkshop", "hur kan kommunen se ut 2040?", "stresstesta strategin", "backcasting" eller "robusta beslut under osäkerhet". Presenterar aldrig scenarier som prognoser.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.2.0
  language: sv
---

# Scenario- och framtidsanalys

Hjälper organisationen att tänka systematiskt om flera möjliga framtider, så att strategier och beslut håller även om framtiden inte blir som man tror.

## När skillen passar

- Långsiktig planering under stor osäkerhet: strategi, översiktsplan, lokalförsörjning, kompetensförsörjning, infrastruktur.
- Stresstest ("vindtunnel") av en befintlig strategi, plan eller investering.
- Backcasting: vägen från ett politiskt mål (t.ex. klimatneutralitet) tillbaka till i dag.
- Planering och facilitering av scenarioworkshoppar.

**Inte för:** kvantitativa prognoser och framskrivningar (använd `prognosmetodik` eller `demografisk-analys`), löpande omvärldsbevakning och trendanalys (`omvarldsanalys`, `trendanalys`), riskanalys av specifika händelser (`riskanalys`, `risk-och-sarbarhetsanalys`), strategin i sig (`strategisk-planering`) eller känslighetsanalys av en kalkyl (`sensitivity-analysis`).

## Grundregler

1. **Scenarier är inte prognoser.** De beskriver vad som *kan* hända, inte vad som *kommer* att hända. Sätt inte sannolikheter på scenarierna och utse inte ett "troligaste" scenario utan att uttryckligen byta metod. Skriv det i varje leverans.
2. **Scenarierna ska vara rimliga, olika och utmanande** – inte ett bra, ett dåligt och ett mitt-emellan. Det gör att man väljer mitten och slutar tänka.
3. **Värdet ligger i processen och användningen.** Scenarier som inte används för att pröva beslut har gjort liten nytta. Planera användningen från början.
4. **Bygg på belagda drivkrafter.** Observationer om trender och nuläge ska ha källa eller märkas. Scenarioberättelserna är konstruktioner och ska märkas så.
5. **Rekommendera inte kommersiella metodleverantörer.** Hänvisa till offentliga källor som OECD, EU:s JRC och forskning.

## Arbetsgång

### 1. Fokusfråga, horisont och scenariotyp

Formulera en **fokusfråga** kopplad till ett beslut ("Hur bör kommunen planera för skollokaler fram till 2040?"). Välj tidshorisont – tillräckligt lång för att genuin osäkerhet ska spela roll (ofta 10–25 år). Välj typ (indelning efter Börjeson m.fl. 2006):

| Typ | Fråga | Används när | Exempel på teknik |
|---|---|---|---|
| Prediktiv (prognos, "tänk om") | Vad kommer att hända? | Osäkerheten är liten | Framskrivning – se `prognosmetodik` |
| Explorativ | Vad kan hända? | Stor osäkerhet om omvärlden | Scenariokors, morfologisk analys |
| Normativ | Hur kan ett mål nås? | Målet är givet | Backcasting |

### 2. Drivkrafter och horisontspaning

Samla drivkrafter brett (använd gärna PESTEL som checklista och omvärldsanalysens resultat, se `omvarldsanalys`). Inkludera horisontspaning: svaga signaler och möjliga störningar. Offentliga utgångspunkter: JRC:s Megatrends Hub, OECD:s framsynsarbete, myndigheters långsiktiga analyser. Skilj **förutbestämda element** (t.ex. åldersstrukturen om 15 år är till stor del given av dagens befolkning) från **osäkerheter**.

### 3. Välj kritiska osäkerheter

Bedöm drivkrafterna efter påverkan på fokusfrågan och osäkerhet. Välj två osäkerheter med hög påverkan och hög osäkerhet som är **oberoende av varandra**. Formulera varje som en axel med två tydliga ytterlägen. Se `references/metodik.md` avsnitt 2.

### 4. Bygg scenarierna

**Scenariokors (2x2):** de två axlarna ger fyra scenarier. Ge varje scenario ett minnesvärt namn och kontrollera att alla fyra är rimliga och internt konsistenta. Alternativ när två axlar inte räcker: morfologisk analys (fler faktorer med kombinationer) eller ett mindre antal "intuitiva" scenarier byggda kring kärnosäkerheter. Mall: `templates/scenariokors.md`.

### 5. Skriv scenarioberättelser

För varje scenario: hur ser världen ut vid horisonten, vilken väg ledde dit (tidslinje med några händelser), vad betyder det för organisationen och dess målgrupper, vilka tidiga tecken skulle visa att vi rör oss mot scenariot? Håll berättelserna korta (en halv–en sida) och konkreta. Märk dem som konstruerade.

### 6. Använd scenarierna

- **Vindtunneltest:** pröva strategin, planen eller alternativen mot varje scenario. Vad fungerar i alla (robust)? Vad fungerar bara i ett (sårbart)? Vad behöver justeras, och vad saknas helt i planen (luckor)? Välj inte strategin efter det "troligaste" scenariot. Mall: `templates/vindtunnel.md`.
- **Backcasting** (normativa scenarier): beskriv målbilden och de antaganden om omvärlden den förutsätter, arbeta baklänges till i dag med milstolpar, identifiera nödvändiga beslut, vem som äger dem och hinder. Det är ingen prognos baklänges. Se `references/metodik.md` avsnitt 4.
- **Signaler att bevaka:** formulera indikatorer per scenario och för in dem i omvärldsbevakningen.
- **Beslut:** robusta åtgärder nu, förberedda åtgärder som kan aktiveras, och sådant som kan vänta.

## Ambitionsnivå

| Nivå | Tid | Innehåll |
|---|---|---|
| Snabb | Timmar | Fokusfråga, drivkrafter, två axlar, korta scenarioskisser, en vindtunnelomgång |
| Standard | Veckor | Drivkraftsanalys med verksamheten, 2–3 workshoppar, scenarioberättelser, vindtunnel, signaler |
| Fördjupad | Månader | Bred horisontspaning, intervjuer, flera workshoppar med olika aktörer, kvantitativa illustrationer, förankring i planeringsprocessen |

## Med och utan verktyg

Utan webbverktyg kan du strukturera processen, föreslå drivkrafter från allmän kunskap (märkta "kontrollera"), bygga kors och skriva berättelser. Faktauppgifter om nuläge och trender ska komma från användarens underlag eller kontrolleras. Med verktyg: hämta underlag om trender och redovisa källor och datum.

## Leverans

1. Fokusfråga, horisont och scenariotyp med motivering.
2. Drivkrafter: förutbestämda element och osäkerheter (med källor för observationer).
3. Scenariokors med axlar och namn.
4. Scenarioberättelser (märkta som konstruktioner).
5. Konsekvenser och vindtunnelresultat, eller backcastingplan.
6. Signaler att bevaka.
7. Tydlig text: "Scenarierna är inte prognoser och har inga sannolikheter."

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: scenarierna är rimliga, olika och utmanande; axlarna är oberoende; inga sannolikheter eller "troligaste scenario"; tydlig koppling till fokusfrågan och användning.

## Mänsklig granskning

- Verksamhet och, vid strategiska frågor, politik bör delta i att välja osäkerheter och pröva scenarierna – annars blir de AI:ns eller utredarens framtidsbilder.
- En person med kunskap om området bör granska att scenarierna är rimliga och att drivkrafterna är riktigt beskrivna.
- Kontrollera faktauppgifter om nuläge och trender mot källor.
- Beslut som tas med stöd av scenarierna fattas av ansvariga i ordinarie ordning.

## Referensfiler

- `references/metodik.md` – scenariotyper, val av osäkerheter, scenariokors, berättelser, backcasting, vindtunnel, horisontspaning, workshopupplägg. Läs vid steg 1–6.
- `references/svensk-kontext.md` – offentliga framsynskällor (OECD, EU JRC, Institutet för framtidsstudier m.fl.) och hur scenarier kopplas till planering i kommun, region och stat.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/scenariokors.md`, `templates/vindtunnel.md` – mallar.
- `examples/exempel.md` – exempel: lokalförsörjning för skolan 2040.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer.

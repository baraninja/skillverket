# Metodbiblioteket – inventering och genomförandeplan

Datum: 2026-12-13. Gren: `metodbiblioteket`. Arkitekturbeslut: [ADR-0009](../adr/0009-metodbibliotek.md). Författarguide för metodskills: [authoring-guide.md](authoring-guide.md).

Vägledande princip: **offentlig sektor som utgångspunkt – universella metoder där det är möjligt.**

## 1. Utgångsläge

Skillverket hade 103 skills (91 publika) på svenska, ett källregister med 359 källor, statusnivåer med maskinellt kontrollerade belägg, en riskklassning, funktionella tester med AI-bedömare och export till fyra plattformsgrupper. Flera befintliga skills genomför redan etablerade metoder:

| Befintlig skill | Metoder som redan ingår |
|---|---|
| `rotorsaksanalys` | fem varför, Ishikawa/fiskben, felträd, paretoanalys, åtgärdshierarki |
| `prioriteringsmatris` | viktad beslutsmatris, MCDA, MoSCoW, känslighetsanalys av vikter |
| `scenarioanalys` | scenariokors, backcasting, vindtunneltestning |
| `omvarldsanalys` | omvärldsbevakning (horizon scanning), svaga signaler, PESTEL |
| `utredningsmetodik` | problemträd, triangulering |
| `effektutvardering` | förändringsteori och programlogik, utvärderingsdesign |
| `intressentanalys`, `workshopdesign`, `riskanalys`, `kallkritik`, `faktagranskning`, `evidensgradering` | närliggande metoder som metodskillsen hänvisar till |

Slutsats: biblioteket ska **publicera metoder som befintliga skills redan genomför** (metodpost som pekar på skillen) i stället för att skriva nya, överlappande skills.

## 2. Metodologiska principer för inventeringen

1. **Metodpost och skill skiljs åt.** En metod får en egen skill när den har ett eget arbetsförlopp med ett eget resultat. Metoder som är delmoment, varianter eller linser i ett större förlopp får en metodpost som pekar på den skill där de genomförs.
2. **Metoddrivna skills, inte personaprompter.** Namn som *Feynman Reviewer* och *Popper Reviewer* behålls som igenkänningsbara ingångar, men skillen genomför metoden (kriterier, steg, resultat), inte en persons röst.
3. **Ärlig kunskapsgrund.** Varje metod klassas (empirisk, formell, teoretisk, beprövad praxis, heuristik, populärmodell) med motivering. Citat och tillskrivningar verifieras mot originalkällor; det som inte kan beläggas tas bort.
4. **Varumärken och licenser.** Skyddade namn och material (till exempel Six Thinking Hats och Kepner-Tregoe) beskrivs med egna ord och med upplysning om rättigheter. Skillen får ett generiskt id när namnet kan uppfattas som en licensierad produkt.
5. **Antalet är inte ett mål.** Sammanslagning görs där metoder i praktiken används tillsammans eller där en separat skill bara skulle upprepa en annan.

## 3. Inventering och beslut per område

Teckenförklaring: **Ny skill** = ny skill i `skills/method-library/`. **Värd** = metodposten genomförs av en skill som redan finns eller som skapas för en annan metod i tabellen. **Tillägg** = metod som inte fanns i uppdragets lista men som inventeringen visat bör ingå.

### 3.1 Perspektiv och kritiskt tänkande

| Metod (metodpost) | Skill | Beslut och motivering |
|---|---|---|
| Feynmangranskning | `feynman-reviewer` | Ny skill, referensimplementation. Bygger på användarens befintliga skill (MIT), med verifierade citat, generaliserade SKR-avsnitt och utan obligatoriska externa beroenden. |
| Sokratiskt ifrågasättande | `socratic-challenger` | Ny skill. Frågetyper enligt etablerad litteratur om sokratiskt frågande. |
| Epistemisk granskning (påstående–belägg–säkerhet, Toulmin) | `epistemic-reviewer` | Ny skill. Granskar resonemangets bärighet; hänvisar till `faktagranskning` för faktakontroll och `evidensgradering` för evidensstyrka. |
| Falsifierbarhetsprövning | `popper-reviewer` | Ny skill. |
| Bayesiansk uppdatering | `bayesian-reviewer` | Ny skill. Basfrekvenser, likelihood-kvoter, kalibrering. |
| Kausal granskning | `causal-reasoning-reviewer` | Ny skill. Värd även för *störfaktoranalys* (vetenskaplig metod), eftersom kausal inferens och störfaktorer inte kan granskas var för sig. |
| Red teaming | `red-team-reviewer` | Ny skill. |
| Steelmanning (välvillighetsprincipen) | `steelman-reviewer` | Ny skill. |
| Granskning av kognitiva snedvridningar | `cognitive-bias-reviewer` | Ny skill. Bytt från *Bias Detector*: snedvridningar kan inte "detekteras" i en text med säkerhet; skillen granskar beslutsprocessen efter kända riskmönster och föreslår motmedel. |
| Förstaprincipsresonemang | `first-principles-analyst` | Ny skill. Klassas som heuristik. |
| Inversion | `pre-mortem-analyst` | Värd. Inversion och pre-mortem är samma grundgrepp (resonera från misslyckandet) med olika tidsform; en skill med två lägen. |
| Systemtänkande | `systems-thinker` | Ny skill. Orsaksslingor, lager och flöden, systemarketyper, påverkanspunkter. |
| Andra ordningens tänkande | `second-order-thinker` | Ny skill. Värd även för *framtidshjulet* (framtidsanalys), som är den strukturerade formen av konsekvenskedjor. |
| Pre-mortem | `pre-mortem-analyst` | Ny skill. |
| Referensklassprognoser (outside view) | `outside-view-analyst` | Ny skill. |
| Etisk analys | `ethical-reasoning-reviewer` | Ny skill. Riskklass medel. |
| **Tillägg:** Analys av konkurrerande hypoteser (ACH) | `competing-hypotheses-analyst` | Ny skill. Etablerad strukturerad analysmetod med öppet publicerad metodbeskrivning; fyller en lucka mellan Popper och Bayes. |

### 3.2 Beslutsfattande

| Metod | Skill | Beslut |
|---|---|---|
| Beslutsträd | `decision-tree-analyst` | Ny skill. |
| Informationsvärde (value of information) | `decision-tree-analyst` | Värd. Informationsvärdet beräknas på beslutsträdet; i offentlig sektor besvarar det frågan "ska vi utreda mer innan vi beslutar?". |
| Viktad beslutsmatris | `prioriteringsmatris` | Värd (befintlig skill). Ingen ny skill – den befintliga har redan viktning och känslighetsanalys. |
| Beslutsdagbok | `decision-journal` | Ny skill. |
| Reversibilitetsanalys | `reversibility-analyst` | Ny skill. |
| Alternativkostnad | `opportunity-cost-analyst` | Ny skill. Hänvisar till `kostnadsnyttoanalys` för fullständig samhällsekonomisk kalkyl. |
| Robust beslutsfattande (RDM) | `robust-decision-making` | Ny skill. |
| Ångerminimering | `robust-decision-making` | Värd. Den formella kärnan är minimax-ånger (beslutsteori), som är RDM:s centrala beslutsregel. Den populära "regret minimization framework" beskrivs som anekdot. |
| OODA-loopen | `ooda-loop` | Ny skill med tydliga begränsningar (militärt ursprung, begrepp snarare än prövad metod). Relevant för krisledning. |

### 3.3 Kreativitet och innovation

| Metod | Skill | Beslut |
|---|---|---|
| Six Thinking Hats | `perspective-rounds` | Ny skill med generiskt id. Namnet är ett varumärke kopplat till licensierad utbildning; metoden beskrivs med egna ord. |
| SCAMPER | `scamper` | Ny skill. |
| TRIZ | `triz` | Ny skill. |
| Lateralt tänkande | `lateral-thinking` | Ny skill. |
| Omvänd brainstorming | `lateral-thinking` | Värd. Omvänd brainstorming är en provokationsteknik. |
| Analogiskt resonerande | `analogical-reasoning` | Ny skill. |
| Begreppsblandning (concept blending) | `analogical-reasoning` | Värd. Båda bygger på strukturöverföring mellan domäner. |
| Morfologisk analys | `morphological-analysis` | Ny skill. |
| Designtänkande | `design-thinking` | Ny skill. Tjänstedesign i offentlig sektor. |
| Jobs to Be Done | `jobs-to-be-done` | Ny skill. |

### 3.4 Framtidsanalys

| Metod | Skill | Beslut |
|---|---|---|
| Omvärldsbevakning (horizon scanning) | `omvarldsanalys` | Värd (befintlig). |
| Svaga signaler | `omvarldsanalys` | Värd (befintlig). |
| Scenarioplanering (**tillägg** som metodpost) | `scenarioanalys` | Värd (befintlig). |
| Backcasting | `scenarioanalys` | Värd (befintlig). |
| Vindtunneltestning | `scenarioanalys` | Värd (befintlig). |
| Tre horisonter | `three-horizons` | Ny skill. Skiljs uttryckligen från McKinseys "three horizons of growth". |
| Framtidshjulet | `second-order-thinker` | Värd. |
| Korsverkansanalys | `cross-impact-analysis` | Ny skill. |
| Kausal skiktanalys (CLA) | `causal-layered-analysis` | Ny skill. |
| Framtidstriangeln | `causal-layered-analysis` | Värd. Båda ingår i samma metodfamilj och används i följd. |
| Strategisk antagandeprövning | `strategic-assumption-testing` | Ny skill (antagandebaserad planering och nyckelantagandekontroll). |

### 3.5 Problemdiagnostik

| Metod | Skill | Beslut |
|---|---|---|
| Fem varför, Ishikawa, felträdsanalys, paretoanalys | `rotorsaksanalys` | Värd (befintlig). Fyra metodposter, ingen ny skill. |
| Problemformulering | `problem-framing` | Ny skill. |
| Problemträdsanalys | `problem-framing` | Värd. |
| **Tillägg:** Elaka problem (wicked problems) | `problem-framing` | Värd. Central för offentlig sektor. |
| Theory of Constraints | `theory-of-constraints` | Ny skill. |
| Cynefin | `cynefin-analyst` | Ny skill. |
| Kepner-Tregoe-analys | `problem-specification` | Ny skill med generiskt id (IS/IS NOT-specifikation). Kepner-Tregoe är ett företagsnamn och varumärke. |
| A3-problemlösning | `a3-problem-solving` | Ny skill. |

### 3.6 Lärande och kunskapsutveckling

| Metod | Skill | Beslut |
|---|---|---|
| Feynmantekniken | `feynman-tutor` | Ny skill. Klassas som populärmodell med stöd i forskning om självförklaring och lärande genom att undervisa. |
| Blooms taxonomi | `bloom-learning-designer` | Ny skill (reviderade taxonomin, konstruktiv länkning). |
| Återhämtningsövning | `retrieval-practice` | Ny skill. |
| Utspridd repetition | `retrieval-practice` | Värd. Metoderna har starkast effekt tillsammans och planeras i samma schema. |
| Avsiktlig övning (deliberate practice) | `deliberate-practice` | Ny skill. |
| Kognitiv belastning | `cognitive-load-reviewer` | Ny skill. |
| Begreppskartor | `concept-mapping` | Ny skill. |
| Reflekterande praktik | `reflective-practice` | Ny skill. |
| Teach-back | `teach-back` | Ny skill. Hälsolitteracitetsmetod med relevans för vård, omsorg och myndighetskommunikation. |
| Transfer | `transfer-of-learning` | Ny skill. |

### 3.7 Förhandling och samverkan

| Metod | Skill | Beslut |
|---|---|---|
| Principfast förhandling | `principled-negotiation` | Ny skill. |
| BATNA, ZOPA, intressekartläggning | `principled-negotiation` | Värd. Tre metodposter. Delmoment i samma förberedelse; separata skills skulle tappa sambanden. |
| Ömsesidiga vinster (Mutual Gains Approach) | `principled-negotiation` | Värd, med `consensus-building` som andra skill. |
| Konfliktdynamik | `conflict-dynamics` | Ny skill (eskaleringsmodell, dubbla intressen). Thomas-Kilmann-instrumentet återges inte (upphovsrättsskyddat test). |
| Konsensusbyggande | `consensus-building` | Ny skill. |
| Perspektivtagande | `perspective-taking` | Ny skill. Bygger in forskningen om att fråga ("perspective getting") slår att gissa. |
| Svåra samtal | `difficult-conversation-planning` | Ny skill. Riskklass medel; avgränsas mot personalärenden. |

### 3.8 Organisationsförståelse

| Metod | Skill | Beslut |
|---|---|---|
| Dubbelloopslärande | `double-loop-learning` | Ny skill. |
| Organisationskultur (Schein) | `organizational-culture-analyst` | Ny skill. |
| Principal–agent-teori | `incentive-analysis` | Värd. Principal–agent är den teoretiska grunden för incitamentsanalys; en skill med båda. |
| Incitamentsanalys | `incentive-analysis` | Ny skill. |
| Gräsrotsbyråkrati (street-level bureaucracy) | `street-level-bureaucracy` | Ny skill. |
| Institutionell analys (IAD) | `institutional-analysis` | Ny skill. |
| Psykologisk trygghet | `psychological-safety` | Ny skill. |
| Komplexitetsledarskap | `complexity-leadership` | Ny skill. |
| Organisatoriskt meningsskapande | `organizational-sensemaking` | Ny skill. |
| Nätverksstyrning | `network-governance` | Ny skill. |

### 3.9 Vetenskaplig metod

| Metod | Skill | Beslut |
|---|---|---|
| Hypotesformulering | `hypothesis-design` | Ny skill. |
| Granskning av forskningsdesign | `research-design-review` | Ny skill. |
| Triangulering | `research-design-review` | Värd (även `utredningsmetodik`). |
| Störfaktoranalys | `causal-reasoning-reviewer` | Värd, se 3.1. |
| Mätningens validitet | `measurement-validity` | Ny skill. Hänvisar till `enkatkonstruktion`. |
| Känslighetsanalys | `sensitivity-analysis` | Ny skill. |
| Replikering och reproducerbarhet | `replication-reviewer` | Ny skill. |
| Förändringsteori | `effektutvardering`, `contribution-analysis` | Värd (befintlig + ny). |
| Realistisk utvärdering | `realist-evaluation` | Ny skill. |
| Bidragsanalys | `contribution-analysis` | Ny skill. |

### 3.10 Sammanfattning

- **Cirka 100 metodposter** i nio områden.
- **69 nya skills** i `skills/method-library/`, varav två tillägg (`competing-hypotheses-analyst` och metodposterna för elaka problem och scenarioplanering i befintliga skills).
- **Åtta befintliga skills** blir värdar för metodposter: `rotorsaksanalys`, `prioriteringsmatris`, `scenarioanalys`, `omvarldsanalys`, `utredningsmetodik`, `effektutvardering` (och indirekt `intressentanalys`, `workshopdesign`).
- **Bortvalda eller omdöpta:** *Bias Detector* → `cognitive-bias-reviewer`; *Six Thinking Hats* → `perspective-rounds`; *Kepner-Tregoe Analysis* → `problem-specification`; *Inversion Analyst*, *Regret Minimization*, *Value of Information*, *Spaced Repetition*, *BATNA*, *ZOPA*, *Interest Mapping*, *Mutual Gains*, *Principal-Agent Theory*, *Confounding Analysis*, *Triangulation*, *Futures Wheel*, *Futures Triangle*, *Reverse Brainstorming* och *Concept Blending* blir metodposter i en värdskill i stället för egna skills.

## 4. Etapper

| Etapp | Innehåll | Klart när |
|---|---|---|
| **0. Infrastruktur** | ADR-0009, taxonomi (kategori, områden, kunskapsgrund), `schemas/method.schema.json`, inläsning och validering av `methods/`, genererade verktygslådor, engelska principer och källförteckning, bedömare för metodskills, webbplats på svenska och engelska, registret `methods.json`, `docs/metodbibliotek.md`, tester av verktygen | `validate`, `build`, `pytest` och reproducerbarhet passerar |
| **1. Referensimplementation** | `feynman-reviewer` med metodpost, verifierade citat och testfall. Författarguide för metodskills | Testad med ≥ 80 % godkända |
| **2. Perspektiv och kritiskt tänkande** | Övriga 15 skills och metodposter | Alla strukturellt verifierade |
| **3. Beslut och problemdiagnostik** | 11 skills, metodposter för befintliga värdskills | Som ovan |
| **4. Vetenskaplig metod och framtidsanalys** | 11 skills, metodposter | Som ovan |
| **5. Lärande, förhandling och samverkan** | 14 skills | Som ovan |
| **6. Kreativitet och organisationsförståelse** | 17 skills | Som ovan |
| **7. Test och kvalitetssäkring** | Funktionella tester för alla nya skills, jämförande stickprov (baseline mot skill), AI-metodgranskning av ett urval, korrigeringar, status `funktionellt-testad` där belägg finns | Testrapport i `docs/testresultat/` |
| **8. Integrering** | README, kvalitetssida, startsida, release notes, slutrapport | PR mot `main` |

Varje etapp avslutas med `validate`, `build` och `pytest`. Etapperna 2–6 genomförs med samma research- och författarprocess (avsnitt 5).

## 5. Arbetsprocess per metod

1. **Research.** Originalkällor och auktoritativa metodbeskrivningar först, därefter systematiska översikter. Citat och tillskrivningar kontrolleras mot källan; licens- och varumärkesfrågor noteras.
2. **Källor** registreras i `sources/` med typ, normativ status, vad de stöder och begränsningar.
3. **Metodpost** i `methods/` på svenska och engelska: beskrivning, teori, ursprung, användning, steg, exempel (minst ett från offentlig sektor), kunskapsgrund, begränsningar, feltolkningar, kompletterande metoder.
4. **Skill** enligt författarguiden: engelska instruktioner, lägen för snabb, normal och fördjupad användning, granskningskriterier och resultatformat, referensfiler för metod och begränsningar.
5. **Testfall** (minst tio) som prövar metodföljsamhet, proportionalitet, att skillen inte konstruerar kritik, ärlighet om metodens gränser, språkval och avgränsning mot närliggande skills.
6. **Kontroll** med `validate` och `build`, därefter funktionell testning i etapp 7.

## 6. Kvalitetssäkring

- **Strukturellt:** samma validering som övriga skills plus kontroll av metodposter (schema, områden, skills, källor, kompletterande metoder) och att varje metodskill har en metodpost och engelska instruktioner.
- **Funktionellt:** `skillverket eval` med metodbedömaren. Godkänt fall som tidigare (alla kontroller, ≥ 80 % förväntade beteenden, inga förbjudna). Status `funktionellt-testad` kräver ≥ 80 % godkända fall.
- **Jämförande:** ett stickprov körs med baseline och skill för att visa skillens mervärde, med samma reservationer som tidigare rapporter (AI-bedömare, små urval, egna testfall).
- **Mänsklig granskning** saknas och anges öppet på varje metodsida och skillsida. Metodposterna får `review.human_review` först när en namngiven ämnesexpert har granskat dem.

## 7. Risker och hantering

| Risk | Hantering |
|---|---|
| Ytliga personaprompter | Gemensam princip *method before style*; testfall som kräver metodens steg; bedömardimensionen metodföljsamhet |
| Felaktiga citat och tillskrivningar | Verifiering mot originalkälla; overifierade citat tas bort; testfall som provocerar fram citat |
| Konstruerad kritik och falsk precision | Gemensam princip *no manufactured findings*; testfall med välskrivna underlag som ska klara granskningen |
| Varumärken och skyddat material | Generiska id:n, egna formuleringar, rättighetsupplysning i metodposten |
| Överlapp och dubbletter | Värdskills och metodposter; hänvisningar mellan skills; kontroll av `related` |
| Volym på bekostnad av kvalitet | Etapper med kontroll; sammanslagning där den är metodologiskt motiverad |

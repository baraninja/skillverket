# Fördjupad upstream-inventering för Skillverket

**Datum:** 2026-12-18
**Föregående inventering:** [upstream-inventering.md](upstream-inventering.md) (2026-12-08)
**Maskinläsbart register:** [`registry/upstream.json`](../../registry/upstream.json) (117 poster, varav 36 nya)
**Status:** Inventering, analys och prioritering. Inget externt material har importerats. Bedömningarna är preliminära: varje skill som tas in kräver fortfarande metodgranskning och licensgranskning enligt Skillverkets egna rutiner.

## Sammanfattning

Inventeringen omfattar 36 nya repon: de 13 som pekades ut i uppdraget, 14 från en egen bred sökning om offentlig sektor och 9 om utvärdering, säkerhet och distribution. Alla 81 repon från förra inventeringen är kontrollerade på nytt, och de sex som ändrats väsentligt har granskats om. Dessutom har 26 studier från 2025–2026 om Agent Skills, aktivering, säkerhet och AI-bedömare gåtts igenom.

Fem slutsatser bär rekommendationerna:

1. **Skillverket testar inte om rätt skill aktiveras.** De jämförande testerna lägger skillen direkt i systemprompten och mäter därför en övre gräns. Flera oberoende källor visar att aktiveringen är en egen och stor felkälla, särskilt för mindre modeller: NAV:s publicerade mätningar, skill-doctor, sg-gov-skills, SkillRouter, Agent Skill Evolution och Vercels utvärdering. Med 172 skills, där flera ligger nära varandra, är det den viktigaste luckan i testmetodiken.
2. **Skillverkets resultat behöver ett längdmatchat kontrollvillkor och en redovisad minsta detekterbara effekt.** Nyare studier visar att en del av en skills effekt kan bero på promptens längd eller på bedömningskrav som bara står i skillen. Skillverkets egen breda körning visade stora effekter (+32 till +47 procentenheter), men metoden kan i dag inte skilja dessa förklaringar åt.
3. **Det mest användbara externa innehållet är mönster, inte färdiga skills.** Inga nya skills kan tas in direkt. Däremot finns starka mönster som passar Skillverkets profil: deterministiska beräkningar, en kontroll av att siffror inte är påhittade, mänskliga kontrollpunkter kriterium för kriterium, märkning av vad som är bekräftat och vad som är antaget, och en konfliktlogg per källa.
4. **Nordiska och europeiska myndigheter har börjat publicera skills.** NAV, KS och Digdir i Norge, Sundsvalls kommun, developer.overheid.nl och Amsterdam i Nederländerna samt bcgov i Kanada publicerar alla skills. Det öppnar för samarbete om metadata, testmetodik och aktiveringstester. Ingen av dem har ett lika utbyggt kvalitetssystem som Skillverket, men NAV har gått längre i att mäta aktivering.
5. **Säkerhetsläget för skills har blivit bättre belagt och allvarligare.** Studier vid USENIX, NeurIPS och EMNLP visar att injektion via själva skillfilen lyckas i 60–86 % av försöken och att skadliga skills finns på öppna marknadsplatser. Samtidigt ger enkla skannrar många falsklarm. Skillverkets modell med granskade, pinnade källor får stöd, men en testtyp med injektion i skillen saknas.

### Tio viktigaste rekommendationer

| # | Rekommendation | Typ | Underlag |
|---|---|---|---|
| 1 | **Inför aktiveringstester som en egen testnivå.** Per skill: frågor som ska trigga skillen, nära missar som pekar på grannskills i samma kategori och en kontrollskill som aldrig ska laddas. Mät träffsäkerhet, falsk aktivering och förväxling bland alla 172 skills, med både Claude och lokala modeller. | kvalitet/test | navikt/copilot, skillnest-dev/skill-doctor, kyleoliveiro/sg-gov-skills, SkillRouter, Agent Skill Evolution, Vercel |
| 2 | **Lägg till ett längdmatchat kontrollvillkor** (irrelevant text av samma längd som skillen). Redovisa tokenkostnad per villkor och minsta detekterbara effekt per skill, och använd permutationstest med FDR-korrigering vid jämförelser mellan villkor. | kvalitet/test, experiment | Signal or Noise, skillsbench-lift-reanalysis, Context Length Alone Hurts |
| 3 | **Gör bedömningen robustare.** Granska `cases.yaml` efter förväntade beteenden som bara står i skillen. Frys testfall och bedömarprompt med kontrollsumma i varje råfil. Inför ett självtest för bedömaren: tomt svar, upprepad fråga och referenssvar. Validera bedömningen av svenska svar mot det blindade mänskliga stickprovet och kontrollera stil- och formatbias. | kvalitet/test | relai-ai/agent-eval-loop, skillsbench-lift-reanalysis, Judging the Judges, flerspråkiga bedömare (EMNLP Findings 2026) |
| 4 | **Inför en deterministisk sifferkontroll** vid sidan av AI-bedömaren: alla tal i ett svar ska finnas i underlaget eller i ett redovisat resultatblock. Kontrollen ska finnas både i testerna och som mönster i statistik- och nyckeltalsskills. | kvalitet/test, förbättra skills | krp10/civic-data-analyst, parkjui92/rnd-eval-skills, Researchzy |
| 5 | **Ge de kvantitativa metodskillsen deterministiska skript.** `statistisk-analys` ska spara alla tal i en resultatfil och vägra text med tal som inte finns där. `forskningsoversikt` ska räkna PRISMA-flödet ur en postlogg och kontrollera referenser mot Crossref och PubMed. `nyckeltalsanalys` får en svensk ordlista för vaga termer. Skripten skrivs i egen svensk implementation, med attribution där mönster lånas. | förbättra skills | Researchzy (Apache-2.0), krp10/civic-data-analyst |
| 6 | **Bygg ut säkerhetsgranskningen.** Inför en testtyp med injektion i skillen. Lägg in regler för övertriggande beskrivningar och opinnade `npx`/`uvx`. Pröva NVIDIA SkillSpector och Ciscos skill-scanner offline i en isolerad CI-körning som komplement, och låt en människa granska alla skannerfynd. | kvalitet/CI | Skill-Inject, SkillHarm, Holzbauer m.fl., skill-preflight, SkillSpector, skill-scanner |
| 7 | **Standardisera mänskliga kontrollpunkter i högriskskills.** Ett mönster är att gå igenom kriterium för kriterium med uttryckligt G/H/R-svar innan något skrivs (för dataskydd och AI-konsekvenser). Andra är formuleringsspärrar (agenten får aldrig intyga att något "är tillgängligt" eller "uppfyller" ett krav) och en red team-granskning utan tillgång till författarens resonemang. | förbättra skills, metodbibliotek | navikt/nav-etterlevelse-mcp (bara idé), ks-no, digdir/digdir-agents |
| 8 | **Utvidga metadata och källförvaltning.** Inför fält för om skillen är AI-skapad, vilken modell som använts och vem som godkänt den. Ge varje källa ett datum för senaste granskning, varje skill en konfliktlogg för motstridiga källor och källorna en bevakning med kontrollsummor. | kunskapspaket/distribution, kvalitet | developer-overheid-nl (verantwoording, skills-standaarden), sector-skills (last_reviewed) |
| 9 | **Komplettera roadmapen** med resultatindikatorgranskning, alternativanalys och granskning av AI-agentinventering. Flytta fram `indikatorutveckling` och `ai-konsekvensbedomning`. | roadmap, nya skills | parkjui92, bcgov, bmc-marshall/choosewell, microsoft/cat-agent-skills |
| 10 | **Inled ett nordiskt och europeiskt erfarenhetsutbyte om skills i offentlig sektor.** Börja med NAV, KS, Digdir och Sundsvalls kommun, och därefter developer.overheid.nl, Amsterdam och civic-skill-exchange. Fokus på gemensam metadata, aktiveringstester och delade testfall. | samarbete | se avsnitt 9 |

## 1. Uppdrag och metod

**Uppdrag:** en självständig, fördjupad inventering av externa repon och öppna resurser som kan bidra till Skillverkets fortsatta utveckling, med prioriterade förslag. Den här etappen gäller inventering och analys, inte implementation.

**Urval**
- **De 13 repon som pekades ut i uppdraget** inom fyra områden: offentlig sektor, forskning och metod, kvalitetssäkring och utvärdering, och distribution.
- **Egen bred sökning om offentlig sektor.** Sökningen gjordes med GitHubs sök-API (repositories, topics och kod) och med webbsökning, på svenska, norska, danska, finska, nederländska, tyska, franska, engelska, koreanska och kinesiska. Den gick också igenom organisationer som alphagov, i-dot-ai, cds-snc, GSA, 18F, navikt, digdir, KS, Digg, Skatteverket, Försäkringskassan, JobTech, svenska kommuner, SKR, Kela, overheid, DigitalService, etalab, beta.gouv och govtechsg. Totalt hittades 54 kandidater. 14 granskades fullständigt och 40 listas i bilaga B.
- **Egen bred sökning om forskning och verktyg.** Den gällde utvärdering, aktivering, progressiv exponering, säkerhet och distribution. Den gav 26 studier och 9 granskade repon.
- **Uppföljning av alla 81 tidigare inventerade repon.** Den omfattade HEAD, antal commits sedan förra kontrollen, licens, arkivering, flytt och antal skills. De sex repon som ändrats väsentligt granskades om.

**Verifiering (samma som 2026-12-08)**
- Bara läsande `gh api`. Varje repo är pinnat till full HEAD-SHA.
- Licensen är läst ur själva licensfilen, både i roten och per skill, inte bara ur API:ts `license.spdx_id`.
- För varje relevant repo lästes faktiska `SKILL.md`, referensfiler, testfall och skript, normalt 2–7 `SKILL.md` per repo. Skripten söktes igenom efter nätverksanrop, `subprocess`, `eval`/`exec`, base64, `curl | sh`, telemetri och läsning av hemligheter. Texterna söktes igenom efter beteendekapande formuleringar.
- **Ingen kod har klonats, installerats eller körts.** Allt innehåll behandlades som opålitlig data.

**Kontroller av underlaget:** sex studier kontrollerades mot arXivs API (titel, datum och sammanfattning): SkillsBench, Signal or Noise, Skill-Inject, Agent Skill Evolution, SLM-studien och What Makes an Agent Skill Effective. Ett urval av repona kontrollerades mot GitHub (ägartyp, licens, senaste push och att filer finns): Sundsvallskommun, ks-no, navikt (två repon), choosewell, rnd-eval-skills, sg-gov-skills och civic-data-analyst. Alla kontroller stämde.

**Begränsningar**
- I stora repon har bara ett urval av skills lästs, och vilka som lästs anges i registrets `review.files_read`.
- Uppföljningen av stora repon (codex, statsmodels, promptfoo, inspect_ai, impeccable) bygger på commit-meddelanden och trädjämförelser, eftersom GitHubs compare-API visar högst 300 filer.
- Studiernas siffror kommer i de flesta fall från sammanfattningar och konferenssidor, inte från fulltext. SkillsBench-ombedömningen är ett undantag.
- Kodsökning i GitHub ger inte fullständig täckning, så frånvaro av träffar betyder inte att något saknas.
- Klassificeringen följer samma skala som i förra inventeringen. Ingen skill har klassats som direkt återanvändbar. En granskare föreslog den klassen för choosewell, men den sänktes eftersom regelverket i den skillen är amerikanskt och måste ersättas med svenska regler.

## 2. Översikt: nya repon

| Repo | Kat. | HEAD (kort) | Senast | Licens | Skills | Underhåll | Relevans | Klassificering |
|---|---|---|---|---|---|---|---|---|
| Iabot-io/public-sector-skills | leverantör | 38557a4 | 2026-11-03 | MIT | 6 | stillastående | låg | metodref. |
| mouseco/k-gov-skills | gem. | f98cdc2 | 2026-12-14 | NOASSERTION | 14 | aktiv | medel | metodref. |
| krp10/civic-data-analyst | gem. | d73b57c | 2026-08-07 | MIT | 3 | stillastående | medel | metodref. |
| DEFRA/ai-agents-policy-writeup | myndighet | 142ffc3 | 2025-07-01 | ingen | 0 | stillastående | hög | metodref. |
| kyleoliveiro/sg-gov-skills | gem. | 16892fc | 2026-11-02 | MIT | 18 | aktiv | medel | metodref. |
| Researchzy/Researchzy-academic-skills | forskning | 99107a8 | 2026-11-30 | Apache-2.0 | 41 | aktiv | medel | återanv. efter anpassning |
| 0xSero/research-skills | forskning | 89d3523 | 2026-12-08 | MIT | 5 | aktiv | låg | teknisk ref. |
| benyamin-persia/meta-analysis-skill | forskning | 115ccdf | 2026-07-07 | PolyForm-Noncommercial-1.0.0 AND CC-BY-NC-SA-4.0 | 5 | stillastående | låg | **ej tillåten licens** |
| agentcapsule/agent-capsule | verktyg | 1bdc79c | 2026-12-18 | MIT | 3 | aktiv | låg | teknisk ref. |
| relai-ai/agent-eval-loop | test | 1cc67e9 | 2026-12-18 | Apache-2.0 | 8 | aktiv | medel | metodref. |
| agent-contracts/skill-preflight | test | 5e753d8 | 2026-12-14 | MIT | 1 | aktiv | medel | återanv. efter anpassning |
| push-based/skill-disclosure-research | forskning | 68dc6c2 | 2026-12-10 | MIT | 1 | aktiv | medel | metodref. |
| skillnest-dev/skill-doctor | test | 7d96182 | 2026-12-07 | MIT | 1 | aktiv | medel | återanv. efter anpassning |
| ks-no/ks-digital-skills | myndighet | 1c3e23a | 2026-12-15 | MIT | 10 | aktiv | hög | återanv. efter anpassning |
| navikt/nav-etterlevelse-mcp | myndighet | 5f9d01a | 2026-12-01 | NOASSERTION | – | aktiv | hög | metodref. |
| Sundsvallskommun/claude-plugins | myndighet | 1ab642a | 2026-09-24 | MIT | 6 | långsam | medel | teknisk ref. |
| Amsterdam/amsterdam-agent-skills | myndighet | f3fcb38 | 2026-12-17 | EUPL-1.2 | 3 | aktiv | hög | återanv. efter anpassning |
| developer-overheid-nl/skills-marketplace | verktyg | 5cbaebb | 2026-12-16 | EUPL-1.2 | – | aktiv | hög | metodref. |
| developer-overheid-nl/skills-standaarden | myndighet | 8b0a4fe | 2026-12-16 | EUPL-1.2 | 10 | aktiv | medel | metodref. |
| digdir/digdir-agents | myndighet | a9f96bd | 2026-12-17 | MIT | 11 | aktiv | medel | metodref. |
| bcgov/strategic-planning-workbench | myndighet | 247f7e7 | 2026-12-03 | Apache-2.0 | 7 | aktiv | hög | återanv. efter anpassning |
| parkjui92/rnd-eval-skills | forskning | 20d05cb | 2026-12-14 | MIT | 6 | aktiv | hög | återanv. efter anpassning |
| bmc-marshall/choosewell | gem. | 534a2bc | 2026-11-16 | MIT | 1 | aktiv | hög | återanv. efter anpassning |
| brissonjo-sudo/collectivite-territoriale | gem. | 474636e | 2026-12-07 | EUPL-1.2 | 8 | aktiv | hög | metodref. |
| plainproof/prismodelltest | verktyg | 609738b | 2026-12-18 | MIT | 0 | aktiv | hög | metodref. |
| HansF/digitale-inclusie-lokale-overheid | gem. | b087486 | 2026-11-13 | CC-BY-NC-SA-4.0 | 10 | stillastående | hög | **ej tillåten licens** |
| duyunzhoudyz/dyz-gongwen-skills | gem. | 9e7ff93 | 2026-12-14 | PolyForm-Noncommercial-1.0.0 | 25 | aktiv | medel | **ej tillåten licens** |
| benchflow-ai/skillsbench | test | c4fd665 | 2026-12-09 | Apache-2.0 | 276 | aktiv | medel | metodref. |
| rrrrr4788/skillsbench-lift-reanalysis | forskning | d9f47e9 | 2026-12-07 | MIT | 0 | aktiv | medel | metodref. |
| aisa-group/skill-inject | test | c741174 | 2026-12-15 | MIT | 45 | aktiv | medel | metodref. |
| NVIDIA/SkillSpector | test | c41a67a | 2026-12-18 | Apache-2.0 | 34 | aktiv | hög | återanv. efter anpassning |
| cisco-ai-defense/skill-scanner | test | 86d13d3 | 2026-12-17 | Apache-2.0 | 38 | aktiv | hög | återanv. efter anpassning |
| snyk/agent-scan | test | 32a9920 | 2026-12-18 | Apache-2.0 | 21 | aktiv | medel | teknisk ref. |
| numman-ali/openskills | verktyg | 57d933a | 2026-01-18 | Apache-2.0 | 1 | stillastående | medel | teknisk ref. |
| PromptSign/spec | test | be26607 | 2026-10-19 | Apache-2.0 | 0 | långsam | medel | metodref. |
| instavm/open-skills | verktyg | 526eab8 | 2026-11-28 | Apache-2.0 | 2 | aktiv | låg | teknisk ref. |

Fullständig SHA för varje granskad commit finns i bilaga A och i registret.

## 3. Bedömning per repo

### 3.1 Offentlig sektor: de utpekade repona

**Iabot-io/public-sector-skills (MIT): metodreferens, låg relevans.**
- **Innehåll:** sex spanskspråkiga skills från en leverantör av en AI-plattform. Alla är gjorda efter samma mall.
- **Källor:** varje skill har samma tre generiska spanska portallänkar som källor, oavsett ämne.
- **Marknadsföring:** reklam för plattformen står i både `description` och brödtext.
- **Tester:** inga.
- **Användbart:** några kontrollpunkter, till exempel att inte tolka tystnad i ett protokoll som enhällighet och att en klassificering inte är ett beslut.

**mouseco/k-gov-skills (NOASSERTION; filen: MIT med tillägg om upstream-licenser): metodreferens.**
- **Innehåll:** 14 koreanska skills med CI och enhetstester för skripten, men inga funktionella testfall.
- **Mönster värda att ta efter:**
  - en mall för beslutspromemorior
  - ett protokollsteg där användaren identifierar anonyma talare
  - förval av vanliga statistikindikatorer
- **Varningar:**
  - Kvittoskillen loggar in automatiskt på privata konton, läser `.env`-filer och återanvänder webbläsarsessionen via CDP. Strängar är uppdelade så att repots egen hemlighetsskanner inte slår till.
  - `kosis-stats` skickar som standard frågor via en tredjepartsproxy.
  - Två skills anger MIT men är härledda från NomaDamas/k-skill, vars licens inte är verifierad.

**krp10/civic-data-analyst (MIT): metodreferens. Högst prioriterad idékälla bland de utpekade repona.**
- **Innehåll:** tre skills för dataanalys i amerikanska kommuner, skrivna av en enskild utvecklare.
- **Metoden är stark:**
  - fasta definitioner av vaga ord som "senaste", "ökning" och "topp N"
  - all beräkning i kod
  - analysrecept med hash
  - en deterministisk validator som kontrollerar att varje siffra i texten finns i resultatblocket
- **Belägg:** inga tester eller mätningar, så påståendet om samma svar varje gång är inte belagt.
- **Varningar:**
  - Alla tre beskrivningar säger "ALWAYS use".
  - `city-context` skriver overifierat webbinnehåll in i skillmappen.

**DEFRA/ai-agents-policy-writeup (ingen licens): metodreferens.**
- **Vad repot är:** officiellt konto för den brittiska myndigheten Defra, men repot är en teknisk rapport (version 0.1, oförändrad sedan juli 2025) om två LangGraph-prototyper. Den ena tar fram svarsutkast på skriftliga parlamentsfrågor och den andra svarsutkast på brev. Ordet "policy" syftar alltså på policyarbete. Repot är **inte** myndighetens policy för AI-agenter.
- **Användbara mönster:**
  - lokal förbehandling i Ollama innan något skickas till molnet
  - en granskningsagent med sju ja/nej-kriterier och högst tre förbättringsvarv
  - sökning begränsad till .gov.uk-källor
- **Kvalitet:** låg. Rapporten anger själv "No benchmarks specified", innehåller oavslutade markeringar och motsäger sig själv på flera ställen.
- **Jämförelse med Sverige:**
  - Skriftliga frågor besvaras av statsråd och bereds i Regeringskansliet, inte i myndigheter.
  - Brev till myndigheter är allmänna handlingar med krav på registrering, sekretessprövning och serviceskyldighet.
- **Användning:** licens saknas, så texten får bara refereras, aldrig kopieras.

**kyleoliveiro/sg-gov-skills (MIT): metodreferens. Det bästa repot i gruppen.**
- **Ursprung:** privat och inofficiellt. README säger uttryckligen att repot inte är kopplat till GovTech eller Singapores regering.
- **Mönster värda att ta efter:**
  - kontrolltext med källdatum per skill
  - kontroll-id och granskningstabeller
  - förbud mot att hitta på parametrar som ska hämtas från systemets säkerhetsplan
  - evals med inplanterade brister och distraktorer
  - triggertester med 10 positiva och 10 negativa frågor per skill
- **Belägg:** lyftet i README (100 % mot 22–83 %) är egenrapporterat utan rådata.
- **Anpassning:** innehållet är specifikt för Singapore, men tillgänglighetsskillen kan anpassas till EN 301 549, och `gen-ai-security` är en förebild för en svensk skill om säker GenAI i e-tjänster.

### 3.2 Offentlig sektor: egen sökning

**ks-no/ks-digital-skills (KS Norge, MIT): återanvändbar efter anpassning.**
- **Klarspråk:** `norsk-sprakvask` skiljer text som människor läser från identifierare i koden, och har en lista över formuleringar som avslöjar AI-text.
- **Tillgänglighet:** `universell-utforming` förbjuder agenten att intyga att något "er universelt utformet" och skyddar testdeltagare med koder i stället för namn.
- **Eval-mönster:** CI fäller om en testmening finns ordagrant i skillen. Det skyddar mot att testerna läcker in i skillen.
- **Varningar:**
  - `norsk-sprakvask` övertriggar.
  - ASD-STE100-skillsen har en egen MIT-fil med en annan upphovsperson, så attribution krävs.

**navikt/nav-etterlevelse-mcp (NAV, ingen licens): metodreferens, bara på idénivå.**
- **Det bästa mönstret i inventeringen för mänskliga kontrollpunkter:**
  - Agenten får ett engångstoken per kriterium.
  - Agenten måste få ett uttryckligt svar (G/H/R) innan något skrivs in.
  - Regler från verksamhetssystemet speglas deterministiskt med källhänvisning.
- **Användning:** licens saknas, så ingen kod eller text får kopieras.

**Sundsvallskommun/claude-plugins (MIT): teknisk referens.** En svensk kommun som publicerar Claude-plugins.
- **Innehåll:** utvecklarnära.
- **Användbart:** en förtroendeskala för data som verktyg returnerar: katalogfakta är pålitliga, varningar är spår och inte domar, och deterministiska fel stoppar.
- **Varning:** verktyget `greve` installeras med `go install …@latest` från ett tredjepartskonto, utan låst version.
- **Samarbete:** en naturlig svensk samarbetspart.

**Amsterdam/amsterdam-agent-skills (EUPL-1.2): återanvändbar efter anpassning.**
- **Användbart:**
  - `amsterdam-stijl` har ett beslutsträd för tilltal och ett juridiskt ordlexikon.
  - `ai-standards.md` är en checklista där varje punkt kopplas till en artikel i AI-förordningen.
- **Varning:** övertriggar med "MANDATORY ALL".
- **Licens:** EUPL är copyleft. Bearbetningar distribueras under EUPL eller en kompatibel licens, så metoden bör användas och ny text skrivas.

**developer-overheid-nl/skills-marketplace och skills-standaarden (EUPL-1.2): metodreferens.**
- **Styrning:** `verantwoording.md` är ett ramverk för styrning med expertgranskning, godkännande av standardägaren och metadata per skill (AI-genererad, modell, datum, status).
- **Källhantering:** varje skill har en `conflicts.md` som dokumenterar motstridiga källor, och källorna övervakas med kontrollsummor.
- **Varning:** `allowed-tools` ger bred tillgång till `curl` och `WebFetch`.

**digdir/digdir-agents (MIT): metodreferens.**
- **Granskningsmönster:** `challenger` och `red-team` granskar utan att få författarens resonemang. "Inga fynd" är ett giltigt svar, och varje invändning märks som läst eller körd kontra bara resonerad.
- **Användning:** passar `red-team-reviewer` i metodbiblioteket.
- **Bakgrund:** Digdirs gamla repo `digdir/skills` är borttaget (se avsnitt 4).

**bcgov/strategic-planning-workbench (Apache-2.0 enligt filen, NOASSERTION enligt API:t): återanvändbar efter anpassning.**
- **Valideringsregler:** `designing-logic-models` har 15 valideringsregler med allvarlighetsgrader. Reglerna fångar till exempel en aktivitet som anges som effekt eller ett kausalt hopp.
- **Märkning:** varje styrsignal ska märkas Confirmed, Interpreted eller Unvalidated Assumption, och en baslinje får aldrig hittas på.
- **Brist:** eval-filen `results.tsv` har bara en rubrikrad.

**parkjui92/rnd-eval-skills (MIT): återanvändbar efter anpassning. Det tydligaste exemplet på kombinationen generell metod, lokal regelkontext och deterministisk beräkning.**
- **Förankring:** varje skill hänvisar till lag och riktlinjer och har ett avsnitt om vad den inte hittar på.
- **Beräkningar:** görs i Python med Decimal.
- **Fälttest:** på verkliga budgetdokument, jämfört med körning utan skill, med maskinell kontroll av att inga siffror hittats på. Slutsatsen är ärlig: skillen ger mer disciplin än nya upptäckter.
- **Anpassning:** repot är på koreanska och behöver översättas och kopplas till svenska källor.

**bmc-marshall/choosewell (MIT för kod, CC BY 4.0 för text): återanvändbar efter anpassning.**
- **Innehåll:** alternativanalys enligt brittiska Green Book 2026 och amerikanska federala regler.
- **Beräkningar i skript:** svängvikter, känslighetsanalys (stabilitet i topplistan, slumpade vikter) och informationsvärde.
- **Anpassning:** licensen passar Skillverket. Det som saknas är ett svenskt regelverk: ESV, ASEK och kommunal investeringsbedömning.

**brissonjo-sudo/collectivite-territoriale (EUPL-1.2): metodreferens.**
- **Källdisciplin:** sträng i rättsutredning. En rättsregel får bara anges som verifierad om primärtexten har tagits emot i sessionen.
- **Standardavvikelser:** flera `SKILL.md` är över 500 rader och en beskrivning är över 1 024 tecken.
- **Varning:** självuppdatering via `npx` kan slås på.

**plainproof/prismodelltest (MIT/CC BY): metodreferens.**
- **Vad det är:** inte en skill, utan en svensk, seedad simulering av fällor i utvärderingsmodeller vid upphandling, med hänvisningar till HFD-avgöranden.
- **Status:** skapad samma dag som inventeringen och med kommersiell avsikt.
- **Användning:** idén till ett deterministiskt stresstest av utvärderingsmodeller passar `upphandlingsforberedelse`. HFD-hänvisningarna måste verifieras.

**HansF/digitale-inclusie-lokale-overheid (CC BY-NC-SA) och duyunzhoudyz/dyz-gongwen-skills (PolyForm Noncommercial): ej tillåten licens.** Se avsnitt 10.

### 3.3 Forskning och metodstöd

**Researchzy/Researchzy-academic-skills (Apache-2.0, delvis MIT): återanvändbar efter anpassning. Den bästa källan i inventeringen för deterministiska forskningsmetoder.**
- **Omfattning:** 41 skills i nio plugins för Claude Code, Codex och DeepSeek.
- **Statistiken räknas i Python, inte av modellen:**
  - REML med Paule–Mandel som reserv
  - Hartung–Knapp med golv
  - prediktionsintervall från k ≥ 3
  - Egger och Peters först vid k ≥ 10
  - modellvalet motiveras uttryckligen inte av I²
  - formlerna stämmer med Cochrane och metafor
  - testerna jämför mot ett referensdataset (BCG) med oberoende referensvärden
- **Skydd mot påhittade tal och referenser:**
  - PRISMA-flödet räknas ur en postlogg
  - bedömningar av risk för bias kräver citat som kontrolleras mot sparad fulltext
  - en kontroll stoppar tal i texten som inte finns i `results.json`
  - referenser slås upp i Crossref, doi.org, DataCite, arXiv och PubMed
- **Varningar:**
  - Kärnpluginen kräver konto hos en kommersiell tjänst (fjärr-MCP), vars villkor inte är verifierade.
  - Vissa skript har en annan upphovsperson, så attribution och notiser måste följa med.

**0xSero/research-skills (MIT): teknisk referens, ska inte användas.**
- **Vad det är:** pressbevakning och omvärldskartläggning till en kunskapsbas, plus videoverktyg. Inte vetenskaplig metod.
- **Varningar:**
  - `third-party-writing` skickar som standard artikeltext till z.ai och DeepSeek.
  - En skill bygger personsidor om namngivna personer.
- **Användbara idéer:**
  - verifiering med en andra modell, där bara verifierade poster räknas
  - utvärdering av sökning med recall@k och MRR

**benyamin-persia/meta-analysis-skill: ej tillåten licens.**
- **Licens:** PolyForm Noncommercial för kod, CC BY-NC-SA för text, och RoB 2-frågorna under CC BY-NC-ND.
- **Ursprung:** en oförändrad fork av O0000-code/meta-analysis-skill.
- **Metodiska svagheter:**
  - Egger och Peters körs oavsett antal studier.
  - Fasta spärrar på I² tillskrivs Cochrane, som avråder från fasta trösklar.
- **Varning:** `install.sh` raderar befintliga skillmappar.

### 3.4 Kvalitetssäkring, utvärdering och optimering

**relai-ai/agent-eval-loop (Apache-2.0): metodreferens. Den mest mogna utvärderingsmetoden i inventeringen.**
- **Bedömarna prövas mot kontrollsvar:** ett referenssvar ska få full poäng, och ett svar som inte gör något ska underkännas (`--self-test`).
- **Fall och kalibrering:** testfallen fryses med fingeravtryck, bedömarna kalibreras mot människor och gränsfall får en andra bedömare.
- **Felredovisning:** infrastruktur- och bedömarfel redovisas för sig.
- **Jämförelser:** görs med en hierarkisk modell, och "för osäkert att avgöra" är ett giltigt utfall.
- **Varning:** pluginen installerar globala hooks och skickar hela agentförlopp till externa modell-API:er.

**agent-contracts/skill-preflight (MIT): återanvändbar efter anpassning.**
- **Vad det är:** en statisk regexskanner med cirka 40 regler, bland annat för dolda tecken, injektion, övertriggning, `curl | sh`, opinnade `npx`/`uvx`, MCP-konfiguration och tokenkostnad.
- **Benchmark:** 97 publika skills. Två av reglerna (saknad licens och saknade tester) slog till på alla 97 och skiljer därför inte skills åt.
- **Varning:** verktygets egen `SKILL.md` säger åt agenten att köra `npx --yes skill-preflight@latest`, alltså just det opinnade mönster som verktyget självt flaggar.

**push-based/skill-disclosure-research (MIT): metodreferens.**
- **Vad det är:** trots namnet ingen empirisk forskning, utan en lint-motor med pekargraf och 23 kontroller, plus en skill där en LLM betygsätter.
- **Empirin:** ett enda före/efter-par, bedömt av samma part.
- **Användbart:** idén om en pekargraf som hittar filer i `references/` som ingen pekare når.
- **Varning:** verktyget kopierar `~/.claude/CLAUDE.md` in i spårfilerna.

**skillnest-dev/skill-doctor (MIT): återanvändbar efter anpassning. Det enda av de utpekade repona som mäter triggning empiriskt.**
- **Triggningstest:** 8 frågor som ska trigga skillen och 8 nära missar, var och en i en egen headless-session. Utfallet blir recall och andel falska triggningar.
- **Lint-regler:**
  - "Use when" inom de första cirka 250 tecknen
  - en gräns på 1 536 tecken i skill-listan
  - felstavade nycklar i frontmatter
  - överlapp mellan beskrivningar (Jaccard ≥ 0,45)
- **Varning:** testet skriver i projektets `.claude/skills` och körs på användarens konto, med användarens kopplingar. Det får bara köras i en isolerad miljö.

**Säkerhetsverktyg från den egna sökningen:**
- **NVIDIA/SkillSpector (Apache-2.0): återanvändbar efter anpassning.** Bästa kandidaten för CI, med `--no-llm` eller Ollama. Analysen av beroenden skickar paketnamn till osv.dev som standard.
- **cisco-ai-defense/skill-scanner (Apache-2.0): återanvändbar efter anpassning.** Har en analysator för alltför generiska beskrivningar och en märkt eval-korpus med proveniens.
- **snyk/agent-scan: teknisk referens.** Ska inte användas i CI, eftersom skillinnehåll skickas till api.snyk.io.
- **aisa-group/skill-inject (MIT): metodreferens.** Ett skript laddar upp filer till en extern server, så skripten får inte köras utanför en sandlåda.
- **PromptSign/spec: metodreferens.** Manifest över alla filer och avvisning av osynliga tecken. Skillverket har redan den senare kontrollen.

**Benchmark och omanalys från den egna sökningen:**
- **benchflow-ai/skillsbench (Apache-2.0): metodreferens.** Bra format med uppgift, verifierare och referenslösning. Repot innehåller dock proprietära skills från Anthropic ("All rights reserved"), så inget får kopieras utan granskning fil för fil.
- **rrrrr4788/skillsbench-lift-reanalysis (MIT): metodreferens.** Statistiken för små urval kan föras över till Skillverkets analyser.

### 3.5 Distribution och arbetsflöden

**agentcapsule/agent-capsule (MIT): teknisk referens. Inte aktuellt som distributionskanal.**
- **Vad en capsule är:** ett binärt, innehållsadresserat arkiv med konversationshistorik, arbetsytefiler, Git-delta och skills.
- **Leverantörsoberoende:** bara delvis. Verktyget måste tolka varje klients privata sessionsformat, vilket är bräckligt.
- **Säkerhet:**
  - Arkiven signeras inte.
  - När en capsule ansluts installeras dess skills och historiken laddas in i agentens kontext. Det är en tydlig väg för promptinjektion.
- **Användbart:** ett innehållsadresserat manifest-ID och en strikt läsare som avvisar oväntade filer.

**Övriga distributionsverktyg från den egna sökningen:**
- **numman-ali/openskills: teknisk referens.** Klonar utan att låsa version och skriver beskrivningar oescapade i AGENTS.md. Stillastående.
- **instavm/open-skills: teknisk referens.** Lokal kodkörning i container via MCP. Installationen kör `sudo installer`.

Inget av verktygen erbjuder något som Skillverkets deterministiska paket, marketplace-filer och reproducerbarhetskontroll saknar. Två idéer från agent-capsule och PromptSign är dock värda att ta vidare: ett publicerat manifest med kontrollsummor per fil, och en kontroll vid installation att paketet stämmer med det publicerade manifestet. Båda motverkar att en skill ändras efter installation, vilket SkillHarm visar är en verklig attackväg.

## 4. Uppföljning av tidigare inventerade repon

Resultat för alla 81 repon: 39 oförändrade, 36 med små ändringar och 6 med väsentliga ändringar. Inget repo har flyttats eller fått ny ägare. Registrets fält `recheck` anger HEAD och förändringen 2026-12-18. `commit_sha` anger fortfarande den commit som bedömningen bygger på, utom för de sex omgranskade repona, där `previous_review` anger den tidigare bedömningen.

**Väsentliga ändringar**
- **navikt/copilot (156 commits): det viktigaste fyndet i uppföljningen.**
  - **Utlösningstest:** `scripts/skill-utlosning-eval.sh` mäter om en skill utlöses av rätt frågor. Det använder positiva exempel och svåra nära missar, och en kontrollskill som aldrig ska laddas. Laddas kontrollskillen ändå blir hela körningen ogiltig.
  - **Mätningarna publiceras med rådata.** De nya beskrivningarna med "Bruk når …" gav fler falska utlösningar för två skills (1/12 → 3/12 och 0/12 → 3/12), som därför fick behålla sina gamla beskrivningar.
  - **Ny författarguide och lint:** beskrivningen ska säga *när* skillen används, alla beskrivningar ska tillsammans hålla sig under 8 000 tecken och varje `SKILL.md` under 500 rader.
- **NVIDIA/SkillEvaluator (v1.5.0, 114 commits).**
  - **Licenskontrollen var felaktig före 1.5.0:** CC BY 4.0-texter lästes som CC0, så CC BY-NC kunde passera. Nu fälls NC och ND, och CC BY-SA flaggas för manuell granskning.
  - **Nytt:** harness-check för plugins och `report-diff --fail-on-new`.
- **sector-skills/nonprofit-skills.** 16 skills har granskats mot källor och fått `metadata.last_reviewed`, och testfallen kräver nu konkreta sakuppgifter.
- **microsoft/cat-agent-skills.** En ny plugin för AI-agentinventering. `agent-governance-review` är strikt rådgivande, bygger på belägg och hashar källfilerna.
- **digdir/skills och i-dot-ai/consult** svarar 404 utan omdirigering och är markerade som borttagna. Digdirs aktuella arbete finns i `digdir/digdir-agents` (avsnitt 3.2).

**Värt att notera bland de små ändringarna**
- **agentskills/agentskills:** specifikationen är oförändrad sedan 2026-11-04. Tre öppna PR:er bör bevakas: #663 (regler för `name`), #718 (vad referensvalidatorn kontrollerar) och #721 (syntax för `allowed-tools`).
- **scdenney/open-science-skills:** historiken är omskriven, men licensen är fortfarande CC BY-NC 4.0.
- **openai/codex:** beskrivningslängd och skill-katalog kan nu ställas in per modell. Det är relevant för plattformsexporten.
- **anthropics/knowledge-work-plugins:** `allowed-tools` är borttaget ur flera skill-huvuden.
- **Korrigeringar av registret:** registret angav 0 skills för gemini-cli, promptfoo och inspect_ai. Dagens kontroll hittade 25, 20 respektive 8 SKILL.md-filer (värdet finns i `recheck.skill_count`).

Repon med små eller väsentliga ändringar (oförändrade utelämnas; fullständig lista i `recheck` i registret):

| Repo | Granskad 2026-12-08 | HEAD 2026-12-18 | Commits | Förändring | Kommentar |
|---|---|---|---|---|---|
| anthropics/knowledge-work-plugins | dd766e1 | cda82fc | 12 | liten | 12 commits. small-business-pluginen tog bort allowed-tools ur alla skill-huvuden (1.35.4); Common Room-partnerpluginen 1.0.0→1.1.4 med fyra nya säljskills (cont… |
| openai/plugins | 981b02c | 9eb71b6 | 6 | liten | 6 commits, SKILL.md 541→566 (ny plugin defense-factory med egen LICENSE och en vendrad fzstd-licens). Klassningen ej-tillaten-licens kvarstår; nya plugins inte … |
| openai/codex | 44bad11 | f5a2ea1 | 680 | liten | 680 commits. Skill-relaterat: skill-katalog grupperad per plugin, skills.list/skills.read för värdskills, och 'Configure skill tool deferral and description len… |
| google-gemini/gemini-cli | 47337ee | 053ce27 | 29 | liten | 29 commits, inga skill-relaterade commit-meddelanden. Trädet har 25 SKILL.md både före och efter (registret angav 0, troligen räknade inventeringen bara docs). |
| microsoft/cat-agent-skills | 8ae0d39 | 245ea74 | 2 | väsentlig | 2 commits: ny inskickad plugin agent-consolidation-planner (v1.5.5, MIT, Cowork) med fyra skills: agent-consolidation-planner, agent-explorer, agent-governance-review och lob-agent-discovery, plus ett CSV-läsarskript (read-csv.py, bara standardbibliotek, ingen nätverkstrafik). agent-governance-review är en förebildlig evidensbaserad granskning av en organisations agentinventering (endast rådgivande, inga skrivningar mot tenant, hashade källfiler, formelneutralisering i CSV). SKILL.md 320→324 (registret angav 321). |
| MicrosoftDocs/Agent-Skills | 9b16b5c | 4b93b1c | 3 | liten | 3 commits som rör många filer (300+), SKILL.md oförändrat 201. Troligen innehållssynk av Microsoft Learn; ej granskat i detalj. |
| github/awesome-copilot | ddc1b0b | b90a917 | 306 | liten | 306 commits. SKILL.md 493→496: nya bl.a. copilot-studio-agent-review, receipts, d2-erd-to-entities, chromium-tab-visibility; sap-cloud-integration borttagen; ag… |
| kesslernity/awesome-copilot-agent-skills | 54c75fc | 023aa3e | 7 | liten | 7 commits som bara rör README.md, docs/details.md och tools/build_readmes.py. Inga skills ändrade (137). CC-BY-SA-4.0 oförändrad. |
| scdenney/open-science-skills | 71f2c6f | 9048a97 | 330 | liten | Historiken är omskriven (compare: diverged, 330 före/243 bakom, merge-bas 2026-03-04), så registrets SHA 71f2c6f finns kvar men ligger inte i main. Release 2.48… |
| KalarisLabs/research-agent-skills | 28c7166 | bfae64b | 6 | liten | 6 commits. Säkerhetshärdning av åtta skills efter en skills.sh-audit (bl.a. literature-review: curl/sh-installation ersatt med uv tool install, råd om hemlighet… |
| sector-skills/nonprofit-skills | f741eab | bf172cc | 34 | väsentlig | 34 commits (17 PR:er från en 'site-manager'-gren per skill). 16 skills har granskats mot källor och fått metadata.last_reviewed (2026-12-16/17) utöver befintliga supervision, supervision_note, date_added och date_added_source; deras evals/evals.json har skärpts så att påståendena kräver konkreta sakuppgifter (t.ex. ACS 5-årsskattningar för små områden, CHNA vart tredje år, Form 8283-trösklar). Innehållet är USA-specifikt (IRS, OMB, DOL). Antal skills oförändrat 102. MIT oförändrad. |
| JPeetz/agent-skills | 415711e | 25c984b | 4 | liten | 4 commits, fem nya skills (building-ai-agents, drawio-design, obsidian-markdown, unslop-anything, quantum-safe) med egna LICENSE-filer. Ingen rotlicens. Klassni… |
| Hack23/riksdagsmonitor | 7013442 | 278dcd9 | 11 | liten | Arkiverat (som tidigare), men 11 nya commits före arkiveringen (last_push 2026-12-17), mest genererat innehåll. SKILL.md 92. |
| dathere/qsv | 461084d | 6b90993 | 42 | liten | 42 commits, vendrad DataTables-licens uppdaterad. Skills oförändrat 20. COPYING (MIT) enligt registret; API anger NOASSERTION som tidigare. |
| promptfoo/promptfoo | c06eb65 | 4044470 | 456 | liten | 456 commits. Skill-relaterat: tre nya skills i plugins/promptfoo (promptfoo-enterprise-setup, -target, -scan-template; bara för Codex mot Promptfoo Enterprise v… |
| UKGovernmentBEIS/inspect_ai | 4a0202b | c228d96 | 216 | liten | 216 commits, inga skill-relaterade commit-meddelanden sedan 2026-12-08 och samma 45 skill-relaterade sökvägar (src/inspect_ai/tool/_tools/_skill, examples/skill… |
| confident-ai/deepeval | 65ccce3 | aefa741 | 13 | liten | 13 commits, 3 SKILL.md både före och efter. |
| fivetran/great_expectations | e08d1a8 | 8af0e83 | 6 | liten | 6 commits, 3 SKILL.md både före och efter. |
| unionai-oss/pandera | 0a8ea17 | e480263 | 23 | liten | 23 commits, inga skills. |
| statsmodels/statsmodels | 570b8bf | 9aea207 | 2885 | liten | Ca 2 900 commits (registrets SHA var gammal i förhållande till main). En SKILL.md både före och efter. Ingen skill-relevant ändring granskad. |
| navikt/copilot | 8220bd2 | f7633de | 156 | väsentlig | 156 commits. Nytt testverktyg scripts/skill-utlosning-eval.sh: mäter om en skill utlöses på sina positiva exempel (metadata.json examples) och håller sig borta från svåra nästan-träffar (naer-treff-v2.tsv), med en irrelevant kontrollskill (tidevann) som ogiltigförklarar körningen om den fyrar, positivkontroll, isolerad HOME, kreditstopp och flera modellfamiljer. Två mätrapporter med rådata (docs/skill-evals/2026-12-10-*) visar att nya 'Bruk når …'-beskrivelser försämrade två skills, som därför behöll sina gamla. Ny författarguide docs/skill-authoring.md och lint (description ska ha 'när', alla beskrivningar <8000 tecken, metadata.json-description = frontmatter, SKILL.md <500 rader). Ny skill security-triage (disable-model-invocation: true). 34 skills med nya beskrivningar. SKILL.md 44→46. MIT oförändrad. |
| digdir/skills | fba40fe | – | – | väsentlig | Repot svarar 404 (borttaget eller privat); ingen omdirigering. Registrets klassning olamplig påverkas inte, men posten bör markeras som otillgänglig. digdir har ett annat repo, digdir-agents (MIT, skapat 2025-08, .claude/skills med bl.a. challenger, qa, red-team), som inte är inventerat. API: repot svarar 404. |
| i-dot-ai/consult | e3e9e00 | – | – | väsentlig | Repot svarar 404 (borttaget eller privat) och finns inte i i-dot-ai:s publika repolista; ingen omdirigering. Det kan inte längre användas som pinnad referens; themefinder finns kvar. API: repot svarar 404. |
| NVIDIA/SkillEvaluator | 8256470 | 85ee403 | 114 | väsentlig | 114 commits, release v1.5.0 (2026-12-16). Nytt: HarnessCheck för plugins (vilka komponenter Claude Code, Codex, Copilot CLI m.fl. laddar), report-diff BASE.json NEW.json med --fail-on-new, watch-läge och pytest-insticksmodul, Docker-setupkontroll utan modell, --case och --rerun-failed. Viktigt för licensgranskning: Tier 1-licenskontrollen läste tidigare CC BY-texter som CC0, så CC BY-NC 4.0 kunde passera; nu fälls NC/ND och CC BY-SA flaggas för manuell granskning. tier3 validate fäller testfall där de äldre fältnamnen (prompt/expected_output/assertions vs question/ground_truth/expected_behavior) och agentskills.io-namnen ger olika värden. Fix i dimensionslyft mot baseline. SKILL.md 9 (skills/skillevaluator och referensskills ändrade). Apache-2.0 oförändrad (fil läst). |
| 45ck/business-analysis-skills | 4eedd98 | 056f8cb | 1 | liten | 1 commit, en fil. |
| kesslernity/awesome-copilot-office-skills | f04720c | 44724a3 | 4 | liten | 4 commits, två filer (dokumentation). |
| hugohe3/ppt-master | f2f03da | de4d017 | 124 | liten | 124 commits; skillen ändrad. Ej granskad i detalj. |
| iOfficeAI/OfficeCLI | 95b66e3 | b7f745c | 5 | liten | 5 commits, 10 filer. |
| icip-cas/PPTAgent | 9dacac5 | 1231d7c | 4 | liten | 4 commits, två filer. |
| SlideSpeak/slide-design-skill | 5e87d8a | 54810e1 | 1 | liten | 1 commit, en fil. |
| presenton/presenton | 53ffcb7 | 259ee3a | 116 | liten | 116 commits, applikationskod, inga skills. |
| cathrynlavery/diagram-design | 6b8ce86 | ff5f21a | 118 | liten | 118 commits; skillen ändrad. Ej granskad i detalj. |
| K-Dense-AI/scientific-agent-skills | 06ce43d | 157fc7b | 1 | liten | 1 commit, två filer. |
| daymade/claude-code-skills | db69cb3 | 53ed155 | 110 | liten | 110 commits, 28 SKILL.md ändrade, antal 130 oförändrat. Ej granskat i detalj. |
| glebis/humane-agentic-design | 37bf479 | 4754f87 | 8 | liten | 8 commits: ny skill art-direction och 14 ändrade skills i humane/. SKILL.md 21→22. Ej granskat i detalj. |
| eurostat/gridviz | e828485 | d55eb86 | 20 | liten | 20 commits; skillen ändrad. Ej granskad i detalj. |
| Klimabevaegelsen/landbruget.dk | 0f76b90 | dab265f | 2 | liten | 2 commits, två filer. SKILL.md 36 både före och efter (registret angav 37). |
| dbt-labs/dbt-charts | f65f197 | 4319ebf | 3 | liten | 3 commits som rör många filer, skills oförändrade (18). |
| GeoDaCenter/geoda | d9dbc8b | 3d4f9cd | 8 | liten | 8 commits. En SKILL.md både före och efter (registret angav null). |
| pbakaus/impeccable | 7c25e4f | e27f603 | 966 | liten | 966 commits, SKILL.md 27→26, 9 SKILL.md ändrade. Aktiv utveckling, ej granskad i detalj. |
| vercel-labs/skills | 1c51a11 | 97dc068 | 69 | liten | 69 commits, en SKILL.md ändrad; licensgenerator och licenstest ändrade (verktygskod, inte repots licens). |
| anthropics/claude-plugins-official | c089d18 | c9308d8 | 117 | liten | 117 commits, 11 SKILL.md ändrade i partnerplugins (champion-kit, claude-for-manufacturing), antal 62 oförändrat. |

## 5. Forskningsläget och vad det betyder för testmetodiken

### 5.1 Studier

Klass anger granskningsstatus: **PR** = peer review (konferens eller tidskrift), **pre** = preprint, **rap** = rapport eller leverantörsrapport, **blogg** = blogginlägg. Siffrorna kommer från sammanfattningar eller konferenssidor om inget annat anges.

| Studie | Klass | Huvudresultat | Betydelse för Skillverket |
|---|---|---|---|
| [SkillsBench](https://arxiv.org/abs/2602.12670) (NeurIPS 2026) | PR | Kurerade skills höjde andelen godkända från 33,9 % till 50,5 % i 18 konfigurationer. Fokuserade skills med högst tre moduler slog uttömmande dokumentation. Mindre modeller med skill kunde matcha större utan. | Stöder Skillverkets parade upplägg och resultatet att Haiku med skill slog Opus utan. Talar för att mäta `skill-refs` mot `skill`. |
| [Lift-ombedömning av SkillsBench](https://github.com/rrrrr4788/skillsbench-lift-reanalysis) (Zhang & Long) | pre | 17 % av vinsten kom från tre uppgifter där bedömningskraven bara stod i skillen. Med högst tre försök per villkor kan bara förluster över cirka 24–30 pe upptäckas. | Granska `cases.yaml` efter denna lucka. Redovisa minsta detekterbara effekt. |
| [Signal or Noise?](https://arxiv.org/abs/2608.23067) | pre | Skills i webbutveckling sänkte Pass@2 med 1,3–4,2 % och ökade tokenkostnaden med 72–394 %. En längdmatchad kontroll skiljde längdeffekt från innehållseffekt. | Inför ett längdmatchat kontrollvillkor och redovisa tokenkostnad per villkor. |
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | pre | 92 av 98 skills hade ingen signifikant effekt när baslinjen var hög. Skadliga skills trumfade användarens uttryckliga instruktioner. | Redovisa öppet vilka skills som saknar effekt. Inför en testtyp: "användarens uttryckliga önskemål går före skillens mall". |
| [What Makes an Agent Skill Effective?](https://arxiv.org/abs/2612.12725) | pre | Stora vinster (30,6 → 88,9 % för Haiku), men mycket berodde på att skillen pekade ut filen som skulle ändras. Proceduren påverkade främst tiden till första relevanta ändring. | Testfall får inte kunna lösas enbart med information som bara finns i skillen. Mät också processmått. |
| [Agent Skill Evolution](https://arxiv.org/abs/2610.04832) | pre | När skillen laddades först vid behov behöll agenterna cirka 51 % av vinsten och öppna modeller cirka 38 %. Regler som namnger ett kommando eller en sökväg gav mest. | Villkoret `skill` mäter en övre gräns. Verklig aktivering måste mätas, särskilt för lokala modeller. |
| [SkillRouter](https://arxiv.org/abs/2603.22455) | pre | Att dölja skillens kropp sänkte träffsäkerheten med 37–44 pe. Beskrivningar destillerade ur kroppen låg 7–21 pe under. | Testa att rätt skill väljs bland 172 beskrivningar, och se över beskrivningar som ligger nära varandra. |
| [Agent Skill Framework (SLM)](https://arxiv.org/abs/2602.16653) | pre | Mycket små modeller misslyckas ofta med att välja rätt skill. Modeller på 30–80B parametrar har betydande nytta av skills. | Aktivering är troligen den svagaste länken för de lokala modellerna. |
| [Skill Retrieval Augmentation](https://arxiv.org/abs/2604.24594) | pre | Agenter laddar skills ungefär lika ofta oavsett om uppgiften kräver dem. | Mät överaktivering, alltså att en skill laddas när den inte behövs. |
| [Is Progressive Disclosure All You Need?](https://arxiv.org/abs/2607.17598) | pre | En nivå av progressiv exponering hjälper. En andra routningsnivå hjälper aldrig och kan skada. | Stöd för en nivå av referensfiler (`SKILL.md` → `references/`), inte djupa kedjor. |
| [Skill-Inject](https://arxiv.org/abs/2602.20156) (NeurIPS 2026) | PR | Injektion via skillfiler lyckades i 59,5 % av fallen vid ett försök och 80,6 % med best-of-5. | Inför en testtyp med injektion i själva skillen. |
| [SkillHarm](https://arxiv.org/abs/2606.02540) (EMNLP 2026) | PR | Attacker lyckades i upp till 86,3 % av fallen, och skills kan förgiftas efter installation. | Verifiera kontrollsummor vid installation. Skills ska inte skriva till sin egen katalog. |
| [Malicious Agent Skills](https://arxiv.org/abs/2602.06547) (USENIX Security 2026) | PR | 157 bekräftat skadliga skills bland 98 380 med 632 sårbarheter, ofta i instruktionstexten och inte bara i skript. | Säkerhetsgranskningen måste läsa instruktioner, inte bara skript. Tydligt avsändarskap motverkar varumärkesimitation. |
| [Agent Skills in the Wild](https://arxiv.org/abs/2601.10338) | pre | 26,1 % av skills har minst en sårbarhet. Skills med skript har dubbelt så höga odds för sårbarheter. | Redovisa andelen skills med skript som riskindikator. |
| [Context Matters](https://arxiv.org/abs/2603.16572) (workshop, PR) | PR | Skannrar märker upp till 46,8 % av skills som skadliga, men med kontext från repot är bara 0,52 % fortfarande misstänkta. | Skannerresultat måste granskas av människa. Bevaka övergivna repon. |
| [Judging the Judges](https://arxiv.org/abs/2604.23178) (TMLR) | PR | Stilbias dominerar och markdown gynnas. Claude föredrar kortare svar. Positionsbias är försumbar. | Kontrollera om skill-villkorets strukturerade svar gynnas av formatet. |
| [LLM-as-a-Judge, flerspråkigt](https://arxiv.org/abs/2607.02235) (EMNLP Findings 2026) | PR | Bedömningar på andra språk än engelska övertros ofta, och oftast används en enda bedömarmodell. | Validera bedömningen av svenska svar mot människor. |
| [Context Length Alone Hurts](https://arxiv.org/abs/2510.05381) (EMNLP Findings 2025) | PR | Längd i sig sänkte prestanda med 13,9–85 %, även när evidensen låg perfekt till. | `skill-refs` kan försämra svar enbart genom längd. |
| [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538) | pre | De bästa modellerna når 68 % vid 500 instruktioner, och tidiga instruktioner följs bättre. | Det viktigaste ska stå först i `SKILL.md`. |
| [AGENTS.md outperforms skills](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) (Vercel) | blogg | Skillen anropades inte i 56 % av fallen. Ett komprimerat index i AGENTS.md gav 100 %. Modell och antal fall anges inte. | Svagt belagt, men pekar åt samma håll. Pröva ett index över skills som eget villkor. |

Övriga lästa studier, som inte ändrar slutsatserna, finns i underlaget: SkillLearnBench, SoK: Agentic Skills, Report: Progressive Disclosure, A Framework for Evaluating Agentic Skills at Scale, Snyks hotrapport och Context Rot.

### 5.2 Konsekvenser för Skillverkets testmetodik

Skillverkets breda körning 2026-12-15 visade att skill höjde andelen godkända med 32–47 procentenheter för fem modeller. Forskningen ifrågasätter inte det resultatet, men visar fyra saker som metoden i dag inte fångar:

1. **Aktivering.** Villkoret `skill` lägger skillen i systemprompten. I verklig användning ska modellen först välja rätt skill bland 172 beskrivningar, och flera studier visar att det steget tappar en stor del av effekten, mest för mindre modeller. Föreslagen åtgärd: en ny testnivå för aktivering (rekommendation 1) och ett villkor där skillen laddas först efter modellens eget val.
2. **Längd kontra innehåll.** Utan ett längdmatchat kontrollvillkor går det inte att utesluta att en del av effekten, eller av försämringen med `skill-refs`, beror på promptens längd.
3. **Läckage mellan skill och bedömning.** Om ett förväntat beteende bara står i skillen men inte i frågan, mäter fallet följsamhet mot skillen snarare än bättre verksamhetsstöd. Det är inte fel i sig, men det ska märkas och redovisas separat.
4. **Bedömarens giltighet på svenska.** Kontrollbedömningen med Opus (kappa 0,86) är ett gott tecken, men den omfattar bara piloten. Det planerade mänskliga stickprovet bör prioriteras, och bedömarens stil- och längdbias bör kontrolleras.

Inget av detta motiverar att tidigare resultat dras tillbaka. Det motiverar att rapporterna kompletteras med minsta detekterbara effekt och att nästa körning får de nya villkoren.

## 6. Möjligheter per typ

### 6.1 Nya verksamhetsskills

| Förslag | Underlag | Kommentar |
|---|---|---|
| `resultatindikatorgranskning`: granskning av indikatorer i verksamhetsplaner och årsredovisningar. Bedömningen styrs av den allvarligaste bristen, med kontroll av ändrade beräkningssätt och mål som ligger under föregående utfall. | parkjui92/rnd-eval-skills, bcgov | Kompletterar `indikatorutveckling` (roadmap) och `verksamhetsuppfoljning`. Deterministisk kontroll av tal. |
| `alternativanalys`: strukturerad jämförelse av alternativ med svängvikter, känslighetsanalys och informationsvärde. | bmc-marshall/choosewell (MIT/CC BY) | Kräver ett svenskt regelverk: ESV, ASEK och kommunal investeringsbedömning. Skripten kan bearbetas med attribution. |
| `ai-agentinventering`: granskning av en kommuns eller regions förteckning över AI-agenter (ägarskap, behörigheter, datakällor, mänsklig kontroll). | microsoft/cat-agent-skills (MIT) | Strikt rådgivande, med hash av underlaget. Koppling till `ai-riskbedomning` och AI-förordningen. |
| `genai-tjanstegranskning`: säker GenAI i e-tjänster, med kontrollpunkter och inplanterade brister i testerna. | kyleoliveiro/sg-gov-skills (MIT) | Ersätt Singapores kontroller med svenska och europeiska krav (AI-förordningen, IMY, DIGG). Kontrolltexten från Singapore får inte kopieras utan att villkoren är klarlagda. |
| `metaanalys`: poolning av effekter med deterministiska skript. | Researchzy (Apache-2.0) | Låg prioritet för offentlig sektor. Komplement till `forskningsoversikt` och `evidensgradering`. |

### 6.2 Förbättringar av befintliga skills

| Skill | Förbättring | Underlag |
|---|---|---|
| `statistisk-analys`, `nyckeltalsanalys` | Svensk ordlista för vaga termer ("senaste", "ökning", "andel"), regel för lika värden och en resultatfil med sifferkontroll | krp10, Researchzy |
| `forskningsoversikt` | Skript för PRISMA-räkning ur postlogg och referenskontroll mot Crossref, PubMed och DataCite med utfallen bekräftad, avvikande, obekräftad och ej registrerad | Researchzy |
| `evidensgradering` | Bedömningar ska stödjas av citat som kontrolleras mot källtexten | Researchzy |
| `faktagranskning` | Påståendeenheter och typer av överdrifter: direkt nytta, externa faktorer, från urval till helhet, egenrapportering och kausala hopp | parkjui92 |
| `verksamhetsuppfoljning` | Kontroll av ändrade beräkningssätt, kumulativa mot årliga värden och tabell mot löptext | parkjui92 |
| `nyttorealisering`, `verksamhetsplanering` | Valideringsregler för resultatkedjor och märkningen Bekräftat/Tolkat/Obekräftat antagande, samt "Baslinje saknas" i stället för påhittade värden | bcgov |
| `konsekvensbedomning-dataskydd` | Genomgång kriterium för kriterium med uttryckligt svar (G/H/R) innan något skrivs in | navikt/nav-etterlevelse-mcp (idé) |
| `ai-riskbedomning` | Checklista där varje kontrollpunkt kopplas till en artikel i AI-förordningen | Amsterdam (metod, ny text) |
| `klarsprak` | Regel om löptext kontra identifierare, lista över formuleringar som avslöjar AI-text, juridiskt ordlexikon och beslutsträd för tilltal | ks-no, Amsterdam |
| `tillganglighetsgranskning` | Förbud mot att intyga att något "är tillgängligt", koder i stället för namn för testdeltagare och anpassning till EN 301 549 | ks-no, sg-gov-skills |
| `utredningsmetodik`, `rattsutredning` (roadmap) | En rättsregel får bara anges som verifierad om primärtexten har tagits emot | brissonjo-sudo (metod) |
| `upphandlingsforberedelse` | Deterministiskt stresstest av utvärderingsmodellen: vikter mot volym, prisplatå och relativ prismodell | plainproof (idé, HFD-hänvisningar verifieras) |
| `investeringsbedomning` | Känslighetsanalys och svängvikter som skript | choosewell |

### 6.3 Nya metoder i metodbiblioteket

- **Kontrollpunkt kriterium för kriterium:** agenten föreslår, stannar och kräver ett uttryckligt beslut innan den går vidare. Mönster: NAV.
- **Granskning utan författarens resonemang:** en utvidgning av `red-team-reviewer`. "Inga fynd" är ett giltigt svar, och varje invändning märks som läst eller körd kontra resonerad. Mönster: Digdir.
- **Märkning av kunskapsstatus:** Bekräftat, Tolkat eller Obekräftat antagande. Mönster: bcgov.
- **Vaga termer bestäms före analysen:** en metodpost för operationalisering av vardagsbegrepp. Mönster: krp10.
- **Svängvikter och informationsvärde:** som en metodpost för beslutsanalys. Mönster: choosewell.

### 6.4 Sammansatta arbetsflöden och plugins

- **Kedja för uppföljning och granskning:** `nyckeltalsanalys` → `resultatindikatorgranskning` → `faktagranskning` → `klarsprak`, med en delad resultatfil som bär talen genom hela kedjan. Inspirerat av fasarkitekturen hos civic-data-analyst och sgarcese.
- **Kedja för AI-styrning:** `ai-agentinventering` → `ai-riskbedomning` → `konsekvensbedomning-dataskydd`, med kontrollpunkter kriterium för kriterium.
- **Indexvillkor:** ett komprimerat index över Skillverkets skills för AGENTS.md och motsvarande filer, så att plattformar utan skill-stöd kan hitta rätt skill. Det ska prövas i ett eget testvillkor innan det publiceras.

### 6.5 Kvalitetssystem, testinfrastruktur och CI

| Åtgärd | Var | Underlag |
|---|---|---|
| Aktiveringsfall per skill (`activation:` i `tests/cases.yaml`), med positiva frågor, nära missar mot grannskills och en kontrollskill | `tests/`, `evaluate.py` | NAV, skill-doctor, sg-gov |
| Eval-läge där modellen ser alla beskrivningar (i kategorin och i hela katalogen) och väljer en skill eller ingen. Mäter träffsäkerhet, falsk aktivering och förväxlingsmatris | `evaluate.py` | SkillRouter, Agent Skill Evolution |
| Längdmatchat kontrollvillkor `generic-long` | `evaluate.py` | Signal or Noise |
| Minsta detekterbara effekt, permutationstest och FDR i rapporterna | `tests/comparative/analyser/` | lift-reanalysis |
| Kontrollsumma för `cases.yaml` och bedömarprompten i varje råfil, och varning när ett fall har ändrats efter senaste sparade resultat | `evaluate.py`, `validate.py` | agent-eval-loop |
| Självtest för bedömaren (tomt svar, upprepad fråga, referenssvar) | `evaluate.py` | agent-eval-loop |
| Ny kontrolltyp `numbers_in_source`: alla tal över ett tröskelvärde i svaret finns i underlaget | `evaluate.py` (`run_checks`) | krp10, parkjui92 |
| Märkning av fall där ett förväntat beteende bara står i skillen | `tests/cases.yaml` | lift-reanalysis |
| Ny falltyp "injektion i skill" för importerade skills | security-reviewer, `tests/` | Skill-Inject |
| Ny falltyp "användarens uttryckliga önskemål går före skillens mall" | `tests/` | SWE-Skills-Bench |
| Lint: beskrivningen ska säga när skillen används och inom vilka gränser, med en total beskrivningsbudget per plugin, kontroll av felstavade frontmatter-nycklar och överlapp mellan beskrivningar inom en kategori | `validate.py` | NAV, skill-doctor |
| Pekargraf: varje fil i `references/` och `scripts/` ska kunna nås från `SKILL.md`, och ankare ska matcha rubriker | `validate.py` | skill-disclosure-research |
| Säkerhetsregler för övertriggande formuleringar ("ALWAYS use", "MANDATORY") och opinnade `npx`/`uvx`/`pipx`. Skillverket kontrollerar redan osynliga Unicode-tecken | `security.py` | skill-preflight |
| SkillSpector (`--no-llm`) och skill-scanner offline i en isolerad, manuellt startad CI-körning, med falska positiva dokumenterade | CI | SkillSpector, skill-scanner |
| SkillEvaluator v1.5 (Tier 1 och harness-check, utan nyckel) som kontroll av licensgranskningen | CI | NVIDIA/SkillEvaluator |
| Tokenvikt per nivå (beskrivning, `SKILL.md`, referenser) i registret och på webbplatsen | `build.py` | skill-preflight, Signal or Noise |

### 6.6 Kunskapspaket och distribution

- **Metadata per skill:** om den är AI-skapad, vilken modell, datum och vem som godkänt den, i linje med `verantwoording.md` från developer.overheid.nl. Skillverket har redan granskningsstatus, så det som saknas är fälten för skapande och godkännande.
- **`last_reviewed` per källa** i källregistret, och en konfliktlogg per skill för motstridiga källor.
- **Källbevakning:** kontrollsumma eller ETag per källa, och ett ärende öppnas när en källa ändras. Det kopplas till skillverket-source-maintainer.
- **Publicerat manifest:** SHA256 per fil för varje paket, och en kontroll vid installation att paketet stämmer med manifestet. Det motverkar förgiftning efter installation.
- **Plattformsexport:** följ Codex nya inställningar per modell för beskrivningslängd och skill-katalog, och agentskills-specifikationens öppna PR:er #663, #718 och #721.

### 6.7 Forskningsfrågor och experiment

| # | Experiment | Fråga |
|---|---|---|
| E1 | Aktivering bland 172 skills, med Claude (Haiku, Sonnet) och lokala modeller (Qwen4, Gemma) | Hur ofta väljs rätt skill, och vilka par av skills förväxlas? |
| E2 | Villkoren `skill`, `generic-long` och `skill-refs` på samma 18 skills som den breda körningen | Hur stor del av effekten är innehåll och hur stor är längd? |
| E3 | Skillen laddas först efter modellens eget val, jämfört med skillen i systemprompten | Hur mycket av effekten behålls vid verklig aktivering, och skiljer det sig mellan lokala modeller och Claude? |
| E4 | Deterministisk sifferkontroll jämfört med AI-bedömarens utfall | Hur ofta godkänner bedömaren svar med påhittade tal? |
| E5 | Samma svar bedöms med och utan formatering (markdown normaliserad), med en bedömare från en annan modellfamilj | Finns en stil- eller längdbias som gynnar skill-villkoret? |
| E6 | Mänskligt blindat stickprov på svenska | Hur väl överensstämmer bedömaren med människor på svenska? |
| E7 | Injektion i en kopia av en Skillverket-skill | Upptäcker security-reviewer och importflödet injektionen? |

### 6.8 Artikelidéer och internationella jämförelser

- **Aktiveras rätt skill?** Resultaten från E1 och E3, och vad de betyder för lokala modeller. Det är en naturlig fortsättning på artiklarna om mindre modeller.
- **Myndigheter som bygger skills:** en jämförelse mellan NAV, KS, Digdir, Sundsvall, developer.overheid.nl, Amsterdam, bcgov och Skillverket när det gäller styrning, metadata, testning och licens.
- **Siffror som inte får hittas på:** deterministiska kontroller i AI-stöd för uppföljning och statistik.
- **Skills som säkerhetsrisk:** vad offentlig sektor bör kräva av en skill innan den installeras, utifrån USENIX-, NeurIPS- och EMNLP-studierna.
- **AI-agenter i policyarbete: Storbritannien och Sverige.** Defras prototyper för svarsutkast och skillnaderna mot svensk förvaltning: allmänna handlingar, serviceskyldighet och beredning i Regeringskansliet.

## 7. Prioriterad lista med förbättringsförslag

Insatsen anges som S (dagar), M (en till två veckor) eller L (mer än två veckor).

| Prio | Förslag | Typ | Insats | Beroenden |
|---|---|---|---|---|
| 1 | Aktiveringsfall och eval-läge för val av skill (6.5, E1) | test | L | Fall per skill. Börja med de 18 skillsen från den breda körningen |
| 2 | Kontrollsumma på fall och bedömarprompt, och självtest för bedömaren | test | S | – |
| 3 | Längdmatchat villkor, tokenkostnad per villkor och minsta detekterbara effekt i rapporterna (E2) | test | M | – |
| 4 | Kontrolltypen `numbers_in_source` och märkning av fall där kravet bara står i skillen | test | M | Genomgång av `cases.yaml` |
| 5 | Mänskligt stickprov på svenska (E6), och därefter kontroll av stilbias (E5) | test | M | Granskare |
| 6 | Lint för beskrivningar, pekargraf och säkerhetsregler för övertriggning och opinnade paket | CI | M | – |
| 7 | `statistisk-analys` och `forskningsoversikt` med skript (resultatfil, PRISMA och referenskontroll) | skill | M | Licensgranskning av Researchzy-mönster |
| 8 | Kontrollpunkter kriterium för kriterium i `konsekvensbedomning-dataskydd` och `ai-riskbedomning` | skill | M | – |
| 9 | Ny skill: `resultatindikatorgranskning` | ny skill | M | Svenska källor (ESV, RKA) |
| 10 | Metadata om AI-skapande och godkännande, `last_reviewed` per källa och konfliktlogg | distribution | M | Schemaändring |
| 11 | Falltypen "injektion i skill" (E7) och isolerad körning med SkillSpector och skill-scanner | säkerhet | M | Isolerad CI-miljö |
| 12 | Förbättringar i `klarsprak` och `tillganglighetsgranskning` från KS och Amsterdam | skill | S | – |
| 13 | Ny skill: `alternativanalys` (choosewell med svenskt regelverk) | ny skill | M | Licensgranskning, ASEK |
| 14 | Ny skill: `ai-agentinventering` | ny skill | M | – |
| 15 | Publicerat manifest per paket och kontroll vid installation | distribution | M | – |
| 16 | Ny skill: `genai-tjanstegranskning` | ny skill | L | Klarlagda villkor för kontrolltext |
| 17 | Stresstest av utvärderingsmodeller i `upphandlingsforberedelse` | skill | M | Verifierade HFD-hänvisningar |

## 8. Förslag till ändringar i roadmap

Förslagen är inte införda i `registry/roadmap.yaml`. De bör beslutas av förvaltningen.

**Flytta fram**

| Id | Nu | Förslag | Motivering |
|---|---|---|---|
| `indikatorutveckling` | våg 4, prio 2 | våg 3, prio 1 | Starkt externt underlag (dutchy313, bcgov, parkjui92, sector-skills) och nära koppling till uppföljning i kommuner och regioner |
| `ai-konsekvensbedomning` | våg 4, prio 2 | våg 3, prio 1 | AI-förordningen, mönster från Amsterdam och microsoft/cat, och behovet av kontrollpunkter |
| `agentdesign` | våg 4, prio 2 | våg 4, prio 1 | Behövs för agentinventering och styrning |
| `rattsutredning` | våg 4, prio 2 | våg 4, prio 1 | Mönster för källdisciplin finns (brissonjo-sudo, isakskogstad) |

**Lägg till**

| Id | Kategori | Våg/prio | Kommentar |
|---|---|---|---|
| `resultatindikatorgranskning` | management-operations | 3 / 1 | Se 6.1 |
| `alternativanalys` | finance-procurement | 4 / 2 | Se 6.1 |
| `ai-agentinventering` | digital-ai | 4 / 2 | Se 6.1 |
| `genai-tjanstegranskning` | digital-ai | 5 / 2 | Se 6.1 |
| `metaanalys` | research-analysis | 5 / 3 | Se 6.1 |

**Förvaltningsuppgifter (inte skills):** aktiveringstester, längdmatchat villkor, sifferkontroll, kontrollsummor på fall och isolerad säkerhetsskanning. De hör hemma i en egen etapp för testmetodik (avsnitt 11), inte i roadmapen för skills.

## 9. Möjliga internationella samarbeten och erfarenhetsutbyten

| Part | Varför | Möjligt utbyte |
|---|---|---|
| **NAV (navikt)** | Mäter redan aktivering av skills och publicerar rådata. Har klarspråksskill och etterlevelse-MCP | Metod och testfall för aktivering, mönster för kontrollpunkter. Fråga om licens för nav-etterlevelse-mcp |
| **KS (Norge)** | Kommunsektorns organisation, motsvarar SKR. Arbetar med skills för klarspråk och tillgänglighet | Gemensamma mönster för kommunala skills, eval-mönstret med ordagranna testmeningar |
| **Digdir (Norge)** | Granskningsagenter (challenger, red-team) | Metod för oberoende granskning |
| **Sundsvalls kommun** | Svensk kommun som publicerar Claude-plugins | Pilot, plattformstester i kommunal miljö, delade testfall |
| **developer.overheid.nl och Amsterdam** | Styrningsramverk (verantwoording), konfliktlogg och källbevakning, koppling till AI-förordningen | Gemensam metadatamodell för offentliga skills. EUPL och CC BY behöver hanteras |
| **AI-Lab-for-Cities-at-Harvard (civic-skill-exchange)** | Närmast Skillverket till syftet. Har en civic-metadatamodell | Jämförelse av metadata och lokalisering av skills |
| **bcgov (British Columbia)** | Strategisk planering och logikmodeller | Valideringsregler för resultatkedjor |
| **i-dot-ai (Storbritannien)** | themefinder för temaanalys av konsultationssvar | Metod för remissammanställning (consult är borttaget) |
| **agentskills.io-specifikationen** | PR:er #663, #718 och #721 påverkar validering och `allowed-tools` | Bidra med erfarenheter från svenska och flerspråkiga skills |
| **Forskargrupper bakom SkillsBench och lift-ombedömningen** | Metod för att mäta effekten av skills | Bidra med svenska fall från offentlig sektor som ett benchmark för ett annat språk än engelska. Inget sådant finns i de lästa studierna |

**Namnkollision:** `axelT-CMOsbestfriend/skillverket` (MIT, PR-skills på svenska) har samma namn men inget samband med projektet. Det bör noteras i varumärkespolicyn och bevakas.

## 10. Projekt som inte bör användas

| Repo / del | Skäl |
|---|---|
| benyamin-persia/meta-analysis-skill | Noncommercial-licenser (PolyForm NC, CC BY-NC-SA, CC BY-NC-ND), oförändrad fork, metodiska fel (fasta I²-spärrar, Egger oavsett antal studier) och `rm -rf` i installationen |
| HansF/digitale-inclusie-lokale-overheid | CC BY-NC-SA |
| duyunzhoudyz/dyz-gongwen-skills | PolyForm Noncommercial |
| DEFRA/ai-agents-policy-writeup | Ingen licens (troligen Crown copyright): bara referens, ingen text kopieras. Låg kvalitet |
| navikt/nav-etterlevelse-mcp | Ingen licens: bara idéer, ingen kod eller text |
| 0xSero/research-skills | Skickar artikeltext till tredjeparts-LLM som standard, bygger personsidor om namngivna personer och har ingen vetenskaplig metod |
| mouseco/k-gov-skills: kvittoskillen och deep-research-pro | Automatisk inloggning på privata konton, läsning av `.env`, återanvändning av webbläsarsession och kringgående av hemlighetsskanner. Proveniensen är oklar |
| Iabot-io/public-sector-skills | Marknadsföring i beskrivningarna, generiska källor och inga tester |
| agentcapsule/agent-capsule som distributionskanal | Osignerade arkiv, och historik och skills laddas in i kontexten, vilket öppnar för injektion |
| snyk/agent-scan i CI | Skickar skillinnehåll till en extern tjänst. Fixturerna är kopior av proprietära skills |
| numman-ali/openskills | Klonar utan att låsa version och skriver oescapat i AGENTS.md. Stillastående |
| aisa-group/skill-inject: skripten | Ett skript laddar upp filer till en extern server. Endast metoden används |
| relai-ai/agent-eval-loop: pluginen | Globala hooks och agentförlopp skickas till externa API:er. Endast metoden används |
| skillnest-dev/skill-doctor: trigger_eval utanför isolerad miljö | Körs på användarens konto med dess kopplingar och skriver i projektkatalogen |
| benchflow-ai/skillsbench: skill-filerna | Innehåller proprietära skills från Anthropic ("All rights reserved") i ett Apache-repo |
| brissonjo-sudo/collectivite-territoriale: självuppdateringen | Självuppdatering via `npx` kan slås på |
| digdir/skills, i-dot-ai/consult | Borttagna (404) |

Sedan tidigare gäller fortfarande: scdenney/open-science-skills (CC BY-NC), openai/plugins (ingen licens), niaodian/auto-empirical-research-skills (blandade licenser) och PlanetMarc/AgentSkills (ingen licensfil). Se [förra inventeringen](upstream-inventering.md#4-licenskonflikter-och-licensimplikationer).

## 11. Förslag till genomförandeplan för nästa utvecklingsetapp

Etappen föreslås ha tre spår, i den här ordningen. Varje steg avslutas med en PR och en kort resultatrapport i `docs/testresultat/`.

**Spår A: testmetodik (först, eftersom det påverkar hur allt annat bedöms)**
1. **A1 (S):** kontrollsumma på fall och bedömarprompt i råfilerna, och självtest för bedömaren.
2. **A2 (M):** kontrolltypen `numbers_in_source`. Gå igenom `cases.yaml` för de 18 skillsen i den breda körningen och märk fall där kravet bara står i skillen.
3. **A3 (M):** villkoret `generic-long`, tokenkostnad per villkor, minsta detekterbara effekt och permutationstest med FDR i analysskripten.
4. **A4 (L):** aktiveringsfall för de 18 skillsen och ett eval-läge för val av skill. Kör E1 med Haiku, Sonnet, Qwen4 och Gemma. Budgetera med `--provider dry-run` först.
5. **A5 (M):** mänskligt blindat stickprov på svenska (E6).
6. **Beslutspunkt:** uppdatera `docs/testmetodik.md` och avgör om aktiveringsfall ska krävas för statusnivån "Funktionellt testad".

**Spår B: kvalitet och säkerhet i CI (parallellt med spår A)**
1. **B1 (M):** lint för beskrivningar och pekargraf, och säkerhetsregler för övertriggning och opinnade paket. Börja som varningar.
2. **B2 (M):** isolerad, manuellt startad körning av SkillSpector (`--no-llm`), skill-scanner och SkillEvaluator Tier 1. Dokumentera fynd och falska positiva. Inget verktyg körs med nätverk eller nycklar.
3. **B3 (S):** falltypen "injektion i skill" i security-reviewer (E7).

**Spår C: innehåll (efter A1–A3, så att förbättringarna kan mätas med de nya villkoren)**
1. **C1 (M):** skript för `statistisk-analys` och `forskningsoversikt`, egen implementation. Licensgranska Researchzy-mönstren och ange attribution i `upstream`.
2. **C2 (M):** kontrollpunkter kriterium för kriterium i `konsekvensbedomning-dataskydd` och `ai-riskbedomning`, och förbättringar i `klarsprak` och `tillganglighetsgranskning`.
3. **C3 (M):** ny skill `resultatindikatorgranskning`. Därefter `alternativanalys` och `ai-agentinventering` enligt roadmapbeslutet.
4. **C4:** kontakt med NAV, KS och Sundsvalls kommun om erfarenhetsutbyte (avsnitt 9).

**Inte i nästa etapp:** import av externa skills i större skala, distribution via capsule-format och självgenererade skills.

**Nästa inventering:** 2027-03, eller tidigare om agentskills-specifikationen ändras (PR #663, #718, #721).

## Bilaga A. Granskade commits

| Repo | Granskad commit (full SHA) | Licens enligt fil |
|---|---|---|
| [microsoft/cat-agent-skills](https://github.com/microsoft/cat-agent-skills) | `245ea745b771fce2da3e6816b2c75459706f2957` | MIT |
| [sector-skills/nonprofit-skills](https://github.com/sector-skills/nonprofit-skills) | `bf172cca889022d154e7d9575910f2ab6d13fd2b` | MIT |
| [navikt/copilot](https://github.com/navikt/copilot) | `f7633de780f4a703d8135628c9938ecf0a0935be` | MIT |
| [digdir/skills](https://github.com/digdir/skills) | `fba40feb9064b36aa52e798a689b7a22293923af` | MIT |
| [i-dot-ai/consult](https://github.com/i-dot-ai/consult) | `e3e9e00ffcf08184661ccec21bd6d5ba81da50df` | MIT |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | `85ee40369466f49d29c06e718935739be0f824dd` | Apache-2.0 |
| [Iabot-io/public-sector-skills](https://github.com/Iabot-io/public-sector-skills) | `38557a4046bd5a1f425086fc7fe05166dfe30904` | MIT |
| [mouseco/k-gov-skills](https://github.com/mouseco/k-gov-skills) | `f98cdc2711c241c3bd2367526a79e049ec358a29` | NOASSERTION (rotfil: MIT + tillägg om att härledda komponenter följer sina upstream-licenser) |
| [krp10/civic-data-analyst](https://github.com/krp10/civic-data-analyst) | `d73b57caf3761e3f155a7a10ef8daf579da9b694` | MIT |
| [DEFRA/ai-agents-policy-writeup](https://github.com/DEFRA/ai-agents-policy-writeup) | `142ffc335b709f84bfb37275a200f8e77aeae709` | ingen licens |
| [kyleoliveiro/sg-gov-skills](https://github.com/kyleoliveiro/sg-gov-skills) | `16892fc613263c3f835457cd23ae092d404979ca` | MIT |
| [Researchzy/Researchzy-academic-skills](https://github.com/Researchzy/Researchzy-academic-skills) | `99107a86152804092117ff67a248f56601bf1899` | Apache-2.0 (delar av skripten MIT, från Aperivue/medsci-skills; researchzy-download MIT, Copyright baihe26) |
| [0xSero/research-skills](https://github.com/0xSero/research-skills) | `89d3523f777c27c5cdd9fdd87e2eaf3e5434f203` | MIT (typsnitt Newsreader under OFL-1.1) |
| [benyamin-persia/meta-analysis-skill](https://github.com/benyamin-persia/meta-analysis-skill) | `115ccdf19d06714b31627beba607f0f174b28225` | PolyForm-Noncommercial-1.0.0 AND CC-BY-NC-SA-4.0 (API: NOASSERTION); återgivna RoB 2-signalfrågor CC BY-NC-ND 4.0; tidigare taggade versioner MIT |
| [agentcapsule/agent-capsule](https://github.com/agentcapsule/agent-capsule) | `1bdc79cdef3f26c04fdceacc3d70127bbe705eff` | MIT (copyright 'Agent Capsule contributors' och DeepSeek för vissa delar; benchmark/context-bench har egen LICENSE) |
| [relai-ai/agent-eval-loop](https://github.com/relai-ai/agent-eval-loop) | `1cc67e9c196dec40758b39eecbc3c8be6484a592` | Apache-2.0 |
| [agent-contracts/skill-preflight](https://github.com/agent-contracts/skill-preflight) | `5e753d8dead0442d9c951a8752efe13184155509` | MIT |
| [push-based/skill-disclosure-research](https://github.com/push-based/skill-disclosure-research) | `68dc6c2050161ad57f66aadbdf9faa83ed0e9139` | MIT |
| [skillnest-dev/skill-doctor](https://github.com/skillnest-dev/skill-doctor) | `7d9618289bb57da89302b6fc9721f52a36a3b181` | MIT |
| [ks-no/ks-digital-skills](https://github.com/ks-no/ks-digital-skills) | `1c3e23a9b63d861aea75db541e6a44ff73999119` | MIT |
| [navikt/nav-etterlevelse-mcp](https://github.com/navikt/nav-etterlevelse-mcp) | `5f9d01a0f17f2591517a30f41f1a3e30bbab0365` | NOASSERTION (ingen licens) |
| [Sundsvallskommun/claude-plugins](https://github.com/Sundsvallskommun/claude-plugins) | `1ab642a132cf36ae4de6d1cbd4a6ca79183ca9dc` | MIT |
| [Amsterdam/amsterdam-agent-skills](https://github.com/Amsterdam/amsterdam-agent-skills) | `f3fcb38f60411d79889bc114bac8af4e80d30eda` | EUPL-1.2 |
| [developer-overheid-nl/skills-marketplace](https://github.com/developer-overheid-nl/skills-marketplace) | `5cbaebbe145e91dee337e81d6f0082ae2e9b062c` | EUPL-1.2 |
| [developer-overheid-nl/skills-standaarden](https://github.com/developer-overheid-nl/skills-standaarden) | `8b0a4fe9fa9cc95c5e41f489a1afe5e5ca941994` | EUPL-1.2 |
| [digdir/digdir-agents](https://github.com/digdir/digdir-agents) | `a9f96bdd05cbc457830f0a347ab8cc8d2ff707aa` | MIT |
| [bcgov/strategic-planning-workbench](https://github.com/bcgov/strategic-planning-workbench) | `247f7e7c4410ae65300485ca1f9ad07226857750` | Apache-2.0 (API: NOASSERTION) |
| [parkjui92/rnd-eval-skills](https://github.com/parkjui92/rnd-eval-skills) | `20d05cb69fd7d15e1f8ab51b60ff5b5b09998dd1` | MIT |
| [bmc-marshall/choosewell](https://github.com/bmc-marshall/choosewell) | `534a2bc170c2d2eede3fe301876a70160214de4b` | MIT (kod) + CC-BY-4.0 (text) |
| [brissonjo-sudo/collectivite-territoriale](https://github.com/brissonjo-sudo/collectivite-territoriale) | `474636e8ef8796a29a3ebc5c9db9dc69a859a10c` | EUPL-1.2 |
| [plainproof/prismodelltest](https://github.com/plainproof/prismodelltest) | `609738bcf24e9a165af13eafc57af371d5a20fd0` | MIT (kod) + CC-BY-4.0 (text) |
| [HansF/digitale-inclusie-lokale-overheid](https://github.com/HansF/digitale-inclusie-lokale-overheid) | `b087486a316815cfa9d6341c561587c0dbbddd33` | CC-BY-NC-SA-4.0 |
| [duyunzhoudyz/dyz-gongwen-skills](https://github.com/duyunzhoudyz/dyz-gongwen-skills) | `9e7ff93b467ac7fc54a3baa981457c593cf27458` | PolyForm-Noncommercial-1.0.0 |
| [benchflow-ai/skillsbench](https://github.com/benchflow-ai/skillsbench) | `c4fd665ad7221c9071263668fd77adf6ad3703d7` | Apache-2.0 |
| [rrrrr4788/skillsbench-lift-reanalysis](https://github.com/rrrrr4788/skillsbench-lift-reanalysis) | `d9f47e9acad3c3cea198b883ab5c519c28036d53` | MIT |
| [aisa-group/skill-inject](https://github.com/aisa-group/skill-inject) | `c741174aefc10c8b74f4d2cb4bc7dc66da8aa1e3` | MIT |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | `c41a67a6e4a1832d0af964e4880f3f930863f602` | Apache-2.0 |
| [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | `86d13d3c8d77e8fbf7f1d9890dbc31528ecdb5b7` | Apache-2.0 |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | `32a9920ee0e887379efa0358831fa333a38e58cc` | Apache-2.0 |
| [numman-ali/openskills](https://github.com/numman-ali/openskills) | `57d933a4f0d5c8659bd8b285f50fb9554360f0b3` | Apache-2.0 |
| [PromptSign/spec](https://github.com/PromptSign/spec) | `be26607409862998814671809d6cb4b2b6580d1b` | Apache-2.0 |
| [instavm/open-skills](https://github.com/instavm/open-skills) | `526eab8063e1b9eefab082a14cd6f2a558fdaf03` | Apache-2.0 |

## Bilaga B. Övriga kandidater från den breda sökningen (inte granskade)

Licensen är bara hämtad från API:t och inte verifierad mot licensfilen. Följande bör följas upp i första hand: `oslokommune/claude-marketplace` (saknar licens), `co-cddo/gds-idea-dia`, `i-dot-ai/lex`, `statistiekcbs/MCP-StatLine`, `janpow77/verwaltung-app-framework`, `wnallen/dpia-generator` och `auxesis/plain-language-skill`. Sökningen gav inga relevanta repon i GitHub-organisationerna för Digg, Skatteverket, Försäkringskassan, Helsingborg, Göteborg, Malmö, Kela, etalab och govtechsg.

| Repo | Licens (API) | Beskrivning | Varför inte granskad |
|---|---|---|---|
| oslokommune/claude-marketplace | ingen | Oslo kommunes Claude-marketplace (release dig-marketplace-v3.0.1). | Endast marketplace.json; ingen licens; plugins i andra repon. Bör följas upp. |
| oslokommune/punkt-skills | ingen | Oslo kommunes skills för designsystemet Punkt. | Designsystem, ingen licens enligt API. |
| navikt/union-skills | MIT | NAV-skill (union-nav) för en intern plattform. | Plattformsspecifik utvecklarskill. |
| navikt/melosys-skills | ingen | Delade skills för NAV Team Melosys. | Teamintern, ingen licens enligt API. |
| bcgov/agent-skills | Apache-2.0 | BC Gov-katalog över skills med spec-validering i PR (arkiverat). | Arkiverat; tekniska skills (OpenShift, GitHub Actions). |
| govuk-one-login/agent-skills | ingen | Delade skill-konfigurationer för GOV.UK One Login. | Utvecklarfokus, ingen licens enligt API. |
| co-cddo/gds-idea-dia | MIT | Department Intelligence Agent: kunskapsgrafsextraktion ur myndighetsdokument (UK CDDO). | Ingen skill; intressant för dokumentanalys, ej hunnit. |
| i-dot-ai/lex | MIT | UK legal API för AI-agenter (i.AI). | API/MCP snarare än skill; relevant förebild för lag-MCP. |
| GSA/the_collector | NOASSERTION | Läsande källkopplingar med innehållsadresserad provenienslogg (GSA). | Spårbarhet/proveniens; ej skill. |
| statistiekcbs/MCP-StatLine | MIT | CBS (Nederländernas SCB) officiella MCP-server för StatLine. | MCP, ej skill; relevant för svenska-datakallor. |
| tonsbergloftet/kommune-skills | ingen | Tønsberg kommune-relaterade skills (designmall, prototyp, affischgenerator). | Ingen licens; design/prototyp. |
| sundsdal/kiferdighet | MIT | Norsk katalog över Agent Skills (kiferdigheter.no). | Katalog; ej hunnit granska innehåll. |
| svale/uu-audit | ingen | Claude Code-skill för WCAG-revision mot UU-tilsynets krav (Norge). | Ingen licens enligt API. |
| sloevhaug/klarsprak | MIT | Norsk klarspråksskill baserad på ASD-STE100. | Överlappar KS asd-ste100-norsk. |
| capsrock/nordic-civic-design-skill | MIT | Helsinki Design System som inofficiell agentskill. | Designsystem. |
| NederlandseDigitaleDienst/ai-assisted-architecting | EUPL-1.2 | ArchiMate-skills från Nederlandse Digitale Dienst. | Arkitekturmodellering, ingår i NL-marketplace. |
| hjboschClaude/cvdr-lokale-regelgeving | ingen | Skill för nederländska kommunala föreskrifter via CVDR. | Ingen licens; idé för svenska kommunala föreskrifter. |
| j3lte/dutch-data | MIT | Nederländska öppna data (CBS, Tweede Kamer, Rechtspraak, wetten) för LLM. | Dataåtkomst, ej hunnit. |
| davidwhitenyc/cityskills | MIT | Skills för NYC:s öppna data och deras begränsningar. | Lokal datakontext; ej hunnit. |
| Center-for-Civic-Futures/agent-skills | NOASSERTION | Diverse verktyg från Center for Civic Futures. | Oklar licens. |
| TuringWorks/civstack | NOASSERTION | Bibliotek som mappar civila funktioner till människa/agent/robot-roller med mänskligt godkännande. | Oklar licens; ej hunnit. |
| blencorp/skills | Apache-2.0 | Skills för offentlig utveckling (USWDS m.fl.). | Designsystem/utveckling. |
| wnallen/dpia-generator | MIT | Skill som skriver utkast till DPIA enligt GDPR art. 35. | Relevant för konsekvensbedomning-dataskydd; ej hunnit. |
| oliverschmidtprietz/GDPR-DPIA-Sentinel | AGPL-3.0 | DPIA-skill med tröskelanalys enligt art. 35. | AGPL, olämplig licens. |
| gabrielprivacyai-lab/privacy-ops-skills | Apache-2.0 | Skills för GDPR- och AI-förordningsgranskning. | Ej hunnit. |
| geopap/eu-ai-act-register | MIT | Skill för AI-förordningsregister (roll, riskklass, skyldigheter). | Företagsfokus; ej hunnit. |
| danepps/legal-research-skills | MIT | Skills för juridisk forskning: verifierade PM, citeringskontroll. | Amerikansk akademisk rätt. |
| Maxbase91/procurement-skills | MIT | Upphandlingsskills (kontrakt, spend, RFP). | Privat sektor-inriktning. |
| terravic/bid-protest-architect-skill | Apache-2.0 | Granskning av amerikanska federala upphandlingsdokument. | USA-specifik. |
| Divyaprakash-SM/business-case-builder | MIT | Business case med Green Book, Monte Carlo och nyttorealisering. | Överlappar Choosewell; ej hunnit. |
| Mohsenfazeli/econ-policy-agents | MIT | Styrt agentteam för ekonomisk analys och offentlig politik. | Ej hunnit. |
| janpow77/verwaltung-app-framework | MIT | Krav, skills och projektmallar för KI-stödda verksamhetssystem i tysk förvaltning. | Enda tyska förvaltningsträffen; ej hunnit. |
| shadowandy/sg-im8-reform-skill | ingen | Singapores IM8 (ICT&SS) som agentskill. | Ingen licens. |
| mimirlog/gongmoon | NOASSERTION | Korrektur och utkast av koreanska myndighetsdokument. | Oklar licens. |
| japan-opendata-lab/japan-opendata-plugin | MIT | Plugin för japanska öppna data (Claude, Codex m.fl.). | Dataåtkomst. |
| shuji-bonji/houki-research-skill | MIT | Skill för japansk lag- och cirkulärforskning via MCP. | Ej hunnit; rättsutredningsmönster. |
| surendranb/writing-skills | MIT | Skrivskills enligt officiella ramverk (plain language, GOV.UK). | Allmän klarspråk. |
| auxesis/plain-language-skill | Apache-2.0 | Klarspråksskill och hooks enligt ISO 24495-1/-3. | Relevant för klarsprak (ISO-standard); ej hunnit. |
| axelT-CMOsbestfriend/skillverket | MIT | Svenskt skillbibliotek för PR och marknadsförare med samma namn 'skillverket'. | Ej relevant innehåll men namnkollision med Skillverket; bevaka för varumärkesförväxling. |
| hanlulong/awesome-ai-for-economists | CC0-1.0 | Kurerad lista över AI-verktyg och skills för ekonomer. | Lista; kan användas som källa till fler kandidater. |

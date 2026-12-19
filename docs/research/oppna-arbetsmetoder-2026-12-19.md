# Researchunderlag: från öppen källkod till öppna arbetsmetoder

**Datum:** 2026-12-19
**Artikel:** [`insights/articles/fran-oppen-kallkod-till-oppna-arbetsmetoder/`](../../insights/articles/fran-oppen-kallkod-till-oppna-arbetsmetoder/) (utkast)
**Utgångspunkt:** [upstream-inventering-2026-12-18.md](upstream-inventering-2026-12-18.md) och [`registry/upstream.json`](../../registry/upstream.json)
**Status:** Omvärldsanalys för en artikel. Inget externt material har importerats till Skillverket. Nya repon har lagts in i upstream-registret som referenser (se avsnitt 7).

## Sammanfattning

Inventeringen gick igenom offentliga organisationers publicering av arbetsmetoder, instruktioner och verksamhetskunskap i format som AI-agenter kan använda: Agent Skills, plugin-marknadsplatser, promptbibliotek, MCP-servrar och kunskapspaket. Den omfattade Norge, Nederländerna och övriga Europa, EU-nivån, länder utanför Europa och Storbritannien samt den svenska kontexten.

Sex slutsatser bär artikeln:

1. **Fenomenet finns, men det är ungt och smalt.** Det finns verifierade, officiella publiceringar av Agent Skills från Nav, KS Digital, Digdir, Oslo kommune, developer.overheid.nl (på uppdrag av BZK), Amsterdam, DINUM/etalab och British Columbias GitHub-organisation. Nästan allt är skapat under 2026, och nästan allt riktar sig till utvecklare. Undantagen som rör verksamheten är få: Amsterdams skrivhandbok (`amsterdam-stijl`), DINUM:s AI-användningsguide som skill (`usage-ia-agents-etat`), Tønsbergs prototyp- och designrecept och BC:s strategiska planering.
2. **Japans Digitala byrå är, bland de initiativ inventeringen har identifierat, den enda nationella regering** som i ett styrdokument har slagit fast att ett skillbibliotek ska byggas och delas mellan departementen (源内ライブラリ, Gennai-biblioteket). Det är under utveckling och inte i drift.
3. **Motiveringen återkommer i nästan alla genomgångna initiativ: att undvika dubbelarbete.** VNG ("zonder de lasten 342 keer apart te dragen"), Japan ("車輪の再発明", att uppfinna hjulet igen), Storbritannien ("avoid duplication"), Harvard ("hand the solution to the next hundred cities"), Digg ("dubbelarbete, begränsad återanvändning").
4. **Kvalitetssäkringen är under uppbyggnad, och initiativen säger det själva.** Japan: granskning, kvalitetsbedömning, säkerhetskontroll, versionshantering och avveckling "behöver byggas". Nederländerna: alla tio skills i skills-standaarden har status `concept`. Storbritannien: promptbiblioteket "has not been formally evaluated". Harvard: granskningsnivån är "not an independent audit". Nav är ensam om att publicera förregistrerade aktiveringstester med negativa resultat.
5. **Belägg för användning finns för plattformar, knappast för delade metoder.** Singapore (80 procent av 150 000 tjänstepersoner har använt Pair Chat), Japan (cirka 100 000 med tillgång) och Navs egna siffror. Inga nedladdnings- eller användningssiffror har hittats för något skill- eller promptbibliotek.
6. **Inventeringen har inte hittat något svenskt beslut om skills eller kunskapspaket.** Satsningarna gäller infrastruktur och tjänster (AI-verkstaden, Svea, Eneo) och paketerat verksamhetsstöd för människor (DELA, den kommungemensamma AI-satsningen, regionernas färdplan). Flera dokument beskriver ändå just de problem som ett lager med delade arbetsmetoder och kunskap skulle kunna adressera.

## 1. Metod

**Fyra parallella genomgångar** gjordes med AI-stöd (Claude) 2026-12-19, en per område: Norge; Nederländerna, övriga Europa och EU; utanför Europa och Storbritannien; Sverige. Varje genomgång sökte på relevanta nationella språk (norska, nederländska, tyska, franska, danska, finska, japanska, koreanska, svenska, engelska), både på GitHub och utanför, och skilde mellan:

- **[V]** verifierat i primärkälla (repofil, officiell webbsida, författningstext eller officiell PDF som lästs),
- **[S]** sekundärkälla eller sökmotorsammanfattning som inte kunnat öppnas,
- **[A]** egen analys.

**Repon** lästes genom grunda kloner (`git clone --depth 1 --filter=blob:none`) i en tillfällig katalog. HEAD-SHA och datum togs med `git log -1`, licensen lästes ur licensfilen och antalet `SKILL.md` räknades i trädet. Inget skript ur något repo kördes, och allt innehåll behandlades som opålitlig data. GitHubs API var inte tillgängligt i sessionen. Därför har skapandedatum, verifierade organisationsmärken och antal stjärnor inte kunnat kontrolleras.

**Egen kontroll.** Följande citat och uppgifter kontrollerades separat mot primärkällan av artikelförfattarens AI-stöd efter genomgångarna:

| Uppgift | Källa | Resultat |
|---|---|---|
| "vi deler oppskriften, ikke appen" och statuskolumnen | tonsbergloftet/kommune-skills README, HEAD b16b6cf | Stämmer |
| Navs negativa resultat ("Regelen for description-PR-er er ikke oppfylt for to skills") och "Resultatet er et hint, ikke en dom" | navikt/copilot docs/skill-evals | Stämmer |
| Navs användningssiffror (766 → 1 609 sessioner, klarsprak oftast laddad) | ki-utvikling.nav.no, 2 december 2026 | Stämmer |
| KS Digitals frågor om delning av agenter och systemprompter, och att ingen anskaffning är beslutad | ksdigital.no, marknadsdialog | Stämmer |
| "geen compliance garantie", "als software worden behandeld", test med minst två AI-assistenter | developer-overheid-nl/skills-marketplace docs/verantwoording.md | Stämmer |
| Officiell och experimentell nivå hos DINUM | etalab-ia/skills README | Stämmer |
| Gennai-biblioteket: marknadsplats, "車輪の再発明", förbehållet om att granskning m.m. ska byggas, "開発中" | 源内基準 första upplagan, s. 16–17 | Stämmer |
| "a city that solves a problem once…", "not an endorsement", "not an independent audit" | civic-skill-exchange README | Stämmer |
| "egna tolkningar av regelverken", "överföra" | AI-verkstadsrapporten 2026-01-12 | Stämmer |
| "Hur lösningar och underlag för AI på bästa sätt ska delas mellan regionerna kommer utredas", metodstöd för att paketera m.m. | Färdplan för AI i regionerna, mål och aktiviteter | Stämmer |
| "försvårar för offentliga aktörer att dela AI-lösningar och kompetens" | Sveriges AI-strategi | Stämmer |
| "Fokus ligger på att fler ska få tillgång till gemensam teknik, arbetssätt och kunskap." | aiverkstaden.ai, Frågor och svar | Stämmer |
| Implementeringsstöd våren 2027, vägledning om klass 3-information hösten 2027 | SKR, kommungemensam AI-satsning | Stämmer |
| "not been formally evaluated" i Storbritanniens promptbibliotek | ai.gov.uk | Sidan blockerade automatisk hämtning vid den egna kontrollen (403). Uppgiften bygger på genomgångens hämtning samma dag |

**Begränsningar.** Flera australiska myndighetssidor och hks.harvard.edu blockerade automatisk hämtning. Uppgifter om dem är sekundära och används inte bärande i artikeln. Frånvaro av träffar betyder inte att något saknas: GitHubs organisationssökning var blockerad, och sökningen efter skills från enskilda kommuner och ministerier är inte uttömmande.

## 2. Klassificering

Artikeln skiljer mellan fem typer. Klassificeringen är egen [A].

| Typ | Kännetecken | Exempel |
|---|---|---|
| **Agent Skills** | Mapp med `SKILL.md` enligt agentskills.io, laddas av agenten vid behov, fungerar i flera verktyg | Nav, KS, Oslo Punkt, Tønsberg, developer.overheid.nl, Amsterdam, DINUM, BC, Sundsvall, Civic Skill Exchange |
| **Promptbibliotek** | Fristående instruktionstexter som användaren klistrar in, ofta verktygsoberoende | UK AI Knowledge Hub, GovAI Chat Prompt Library (AU), Prompts on the Job (NL), City AI Connect |
| **Agentplattform** | Miljö där agenter körs och där konfigurerade assistenter kan delas inom plattformen | Nav nav-pilot/cplt, Digdir agentctl, Gennai, Pair/AIBots, OS2ai, KommI, Eneo, Svea, AI-verkstaden |
| **Kunskapsinfrastruktur** | Maskinläsbar kunskap via register, API eller MCP | nav-etterlevelse-mcp, datagouv-mcp, skills-registret i NL, JobTech-taxonomin |
| **Bredare samverkan** | Organisationer, nätverk och program för delning | KS Felles KI-løft, VNG-kollektivisering, EuropAI, DELA, kommungemensam AI-satsning, regionernas färdplan |

## 3. Norden

### Nav (Norge) [V]

- **Repo:** [navikt/copilot](https://github.com/navikt/copilot), HEAD `f7633de780f4a703d8135628c9938ecf0a0935be` (2026-12-16), MIT ("Copyright (c) 2025 Nav"), 46 `SKILL.md`.
- **Vad det är:** en agentplattform (CLI:t nav-pilot, sandlådan [navikt/cplt](https://github.com/navikt/cplt), MCP-gateway), ett skillbibliotek och webbplatsen [ki-utvikling.nav.no](https://ki-utvikling.nav.no). Formatet *agentpakke* (JSON Schema) låter team publicera egna paket. [nais/pilot](https://github.com/nais/pilot) återanvänder Navs paket, men Nais hör till Nav.
- **Utvärdering:** förregistrerade aktiveringstester med två modellfamiljer, nära missar och en kontrollskill som ogiltigförklarar körningen om den laddas ([docs/skill-evals](https://github.com/navikt/copilot/tree/main/docs/skill-evals)). Ett negativt resultat publicerades 2026-12-10: nya beskrivningar gjorde två skills sämre, och de gamla behölls.
- **Användning (självrapporterad):** sessionerna via nav-pilot ökade från 766 i oktober till 1 609 i november 2026, omkring 750 användare i november, `klarsprak` är den skill som laddas oftast ([ki-utvikling.nav.no, 2 december 2026](https://ki-utvikling.nav.no/nyheter/copilot-bruk-hosten-2026)).
- **Motivering för öppenheten:** "offentlig finansierte løsninger bør være offentlig tilgjengelige" ([5 maj 2026](https://ki-utvikling.nav.no/nyheter/ki-utvikling-offentlig)).
- **Osäkert:** Navs uppgift att Kartverket, SSB och Cloud Native Bergen kör agenter i cplt är inte verifierad. [navikt/nav-etterlevelse-mcp](https://github.com/navikt/nav-etterlevelse-mcp) saknar licensfil och är "kun dev".

### KS Digital (Norge) [V]

- **Repo:** [ks-no/ks-digital-skills](https://github.com/ks-no/ks-digital-skills), HEAD `1c3e23a9b63d861aea75db541e6a44ff73999119` (2026-12-11), MIT ("Copyright (c) 2026 KS Digital"), 10 skills (norsk språktvätt, ASD-STE100, universell utforming, säkerhet m.m.). "Repoet er nytt."
- **Testmönster:** testmeningar som inte får stå i skillen. Inga publicerade resultat. Ingen offentlig lansering hittad.
- **Marknadsdialog** om "Felles nasjonal KI-satsing for kommuner og fylkeskommuner" ([ksdigital.no](https://ksdigital.no/markedsdialoger-og-anskaffelser/felles-nasjonal-ki-satsing-for-kommuner-og-fylkeskommuner/), möte 16 september 2026). Frågor till marknaden: "Hvordan kan kommuner dele oppsett, agenter, systemprompter, RAG-oppsett og integrasjoner uten å dele personopplysninger eller taushetsbelagt informasjon?" och "Hvordan bør delte komponenter godkjennes, versjoneres, forvaltes og avvikles?" Samtidigt: "Dette er en markedsdialog, ikke et konkurransegrunnlag" och "Det er ikke besluttet om det skal gjennomføres en anskaffelse, hvordan den eventuelt skal innrettes eller hva den skal omfatte." Status på sidan: "Gjennomført". Frist för skriftliga inspel 30 september 2026.
- **Utgångspunkt** (läst på nytt 2026-12-19): "Et viktig utgangspunkt er gjenbrukbare komponenter i et modulært økosystem, uten å låse kommunesektoren til én eller noen få leverandører." Dialogen är en del av "Felles KI-løft for kommunesektoren", med målet "trygg bruk av KI gjennom samarbeid, deling, gjenbruk og felles standarder". Möjliga modeller som nämns: ramavtal, dynamiskt inköpssystem, gemensamma kravspecifikationer och "etablering eller videreutvikling av en åpen norsk fellesløsning, inspirert av nordiske erfaringer". Problembild: kommunerna gör "de samme vurderingene om kunstig intelligens hver for seg".
- **Koppling repo–dialog:** varken repot eller dialogsidan hänvisar till den andra. Artikeln beskriver dem som två parallella spår hos samma organisation, inte som delar av samma beslut.
- **Övriga ksdigital.no** (genomgånget 2026-12-19: startsida, [Kunstig intelligens](https://ksdigital.no/kunstig-intelligens/), sidan om marknadsdialoger och fyra nyheter från juni–november 2026): ingen av sidorna nämner skills eller repot. [12 juni 2026](https://ksdigital.no/2026/06/12/skal-vi-lykkes-med-ki-ma-vi-samarbeide-bedre/): "Det som mangler, er felles måter å jobbe på – strukturer, standarder og løsninger som kan brukes på tvers" (gäller AI generellt). [30 juni 2026](https://ksdigital.no/2026/06/30/ks-digital-leder-an-i-et-felles-ki-loft-2-2/): "samordnet leverandørdialog for å unngå avhengighet og sikre åpne løsninger", förslag till gemensamma riktlinjer, samarbete med Digdir, Nav, Skatteetaten, Norsk helsenett och KI Norge; Oslos KI-fabrik, Vestlands Mimir och IKT Nordhordlands Veten nämns som förebilder.
- **SandboKS** ([11 november 2026](https://ksdigital.no/2026/11/11/sandboks-kommuner-skal-teste-ki-i-en-oppdiktet-kommune/)): övningskommun med syntetiska invånare, ärenden och data. Första scenarier: TT-kort och politiattest. "Erfaringer, tester og forbedringer skal kunne deles med andre." "En vellykket test i SandboKS betyr likevel ikke at en løsning automatisk er klar for ordinær bruk." Status: under etablering; pilot planerad till november/december 2026 med två till tre kommuner under sex veckor; prismodell och tillgång inte avklarade. Gäller AI-lösningar generellt, inte skills.
- **Portabilitet:** README: "Skillene er skrevet uten stier eller kommandoer som bare finnes i ett verktøy. De kan brukes i GitHub Copilot, Claude Code, Codex, OpenCode og Pi." Påståendet är leverantörens eget och har inte testats här.

### Digdir (Norge) [V]

- [digdir/digdir-agents](https://github.com/digdir/digdir-agents), HEAD `cf26c3cc9219933e37cb6808429a1065c56a5d6f` (2026-12-19; registret hade `a9f96bd`), MIT. En agentplattform (agentctl, sandlåde-SDK) med 11 skills för plattformens egen utveckling. README är en platshållare under städning.
- [Altinn/altinn-studio](https://github.com/Altinn/altinn-studio), HEAD `1dfb8a17ba6cfd00cfac39bcd476326c75e0687f` (2026-12-19), MIT: 16 domänskills i Studio Assistant, en agenttjänst i den nationella plattformen för att bygga digitala tjänster. Produktionsstatus inte verifierad.
- Ingen Digdir-vägledning om AI-agenter hittades. Digital Norways vägledning om KI-agenter (18 november 2026) tar inte upp delning av instruktioner.

### Oslo kommune [V]

- [oslokommune/claude-marketplace](https://github.com/oslokommune/claude-marketplace), HEAD `271f48a6e00be71815af366fa63693946d18abdd` (2026-12-11), **ingen licensfil**. "Official Claude Code plugins for Digitaliseringsetaten (DIG)", 9 plugins. De flesta källrepon gick inte att nå och är troligen privata.
- [oslokommune/punkt-skills](https://github.com/oslokommune/punkt-skills), HEAD `da0eb22fcba3eed40ad3ccdccab361e1a4c1e4e8` (2026-12-17), **ingen licensfil**, 10 skills för designsystemet Punkt, minst tre testfall per skill, inklusive aktivering och ett negativt fall. Inga publicerade resultat. "This plugin is somewhat experimental".
- KI-portalen ki.utvikler.oslo.kommune.no: "En skill er en gjenbrukbar oppskrift for Claude Code" och "Ikke installer plugins fra andre tredjeparter fordi de kan inneholde skadevare."

### Tønsberg [V]

- [tonsbergloftet/kommune-skills](https://github.com/tonsbergloftet/kommune-skills), HEAD `b16b6cf10ca26ed9558e9217b6362f840bc3e43d` (2026-11-26), **ingen licensfil**, 4 skills med statuskolumn ("I bruk", "Første test gjort", "Ikke prøvd på ny app").
- **Formuleringen** finns i README ("Metode for å gjøre en app som virker om til en gjenbrukbar skill («vi deler oppskriften, ikke appen»).") och i `skills/lag-app-skill/SKILL.md` ("Prinsipp: **vi deler oppskriften, ikke appen.**"). Ingen bloggpost eller presentation med formuleringen har hittats.
- Andra citat ur `lag-app-skill`: "En oppskrift fra en app ingen har brukt, inneholder bare antakelser." och "En app-skill er **ikke ferdig** når den er skrevet. Den er ferdig når noen har bygget en ny app med den, i en ny sammenheng."
- **Avsändare:** organisationen "tonsbergloftet" har inga publika medlemmar och inget synligt verifieringsmärke. SKILL.md hänvisar till LLP ("Lære Lage Prøve"), som är TønsbergLØFTETs arbetsmodell, Tønsbergs kommuns innovationsteam. Kopplingen till kommunen är en slutsats, inte bekräftad. Artikeln skriver därför "Tønsbergs kommuns innovationsteam TønsbergLØFTET" endast med försiktighet ("en GitHub-organisation som hör till …" undviks) och namnger ingen person.

### Övrigt Norge

- [sundsdal/kiferdighet](https://github.com/sundsdal/kiferdighet) (kiferdigheter.no), MIT, 13 skills som `nav-brevhjelp` och `skattemelding-hjelp`. Inofficiellt, och ingen ansvarsfriskrivning om att det saknar koppling till myndigheterna hittades. Exempel på risk.
- **Parallella klarspråksskills [A]:** minst fyra separata norska klarspråksskills (Nav `klarsprak`, KS `norsk-sprakvask`, Oslo `punkt-ux-writing`, en privat).

### Danmark [V/S]

- [OS2ai](https://www.os2.eu/os2ai): "En åben og fælles AI-platform", "under etablering", med "Mulighed for at opbygge og dele specialiserede chatbots og AI-assistenter". Delning inom plattformen, inte i portabelt format.
- KL:s Videncenter publicerar promptmallar [S].

### Finland [S]

- Finansministeriets GenAI-nätverk 2026–2028. Primärsidan blockerade hämtning. Inga skills eller promptbibliotek hittade.

## 4. Nederländerna, Frankrike, Tyskland och EU

### developer.overheid.nl [V]

- **Avsändare:** ett experiment "in opdracht van Ministerie van Binnenlandse Zaken" (`docs/verantwoording.md`). Geonovum är organisatorisk hemvist. Registret anger BZK, VNG och Forum Standaardisatie som sponsorer.
- [skills-marketplace](https://github.com/developer-overheid-nl/skills-marketplace), HEAD `5cbaebbe145e91dee337e81d6f0082ae2e9b062c` (2026-12-16), EUPL-1.2. Katalogen listar 10 plugins med 61 skills från sex avsändare.
- [skills-standaarden](https://github.com/developer-overheid-nl/skills-standaarden), HEAD `8b0a4fe9fa9cc95c5e41f489a1afe5e5ca941994` (2026-12-16), EUPL-1.2, 10 skills, **alla med status `concept`**, skapade med AI enligt metadata. Varje skill har `conflicts.md`, och källorna bevakas med kontrollsummor. Testerna gäller bevakningsskripten, inte skillsens beteende.
- **Styrning** ([verantwoording.md](https://github.com/developer-overheid-nl/skills-marketplace/blob/main/docs/verantwoording.md)): åtta steg från AI-utkast via expertgranskning och validatorer till godkännande av standardens ägare. Citat: "Het inzetten van skills bij ontwikkelen van software moet niet gezien worden als een compliance garantie." "Skills zijn geen software als zodanig maar kunnen wel, middels instructies, gedrag van andere software beïnvloeden. Hierdoor moeten ze in bepaalde context als software worden behandeld." Alla tester ska göras "met minimaal twee AI-assistants, waarvan minimaal één open-source of Europese AI-assistant".
- **Registret** [skills.developer.overheid.nl](https://skills.developer.overheid.nl): "in beta: dit is een verkenning, geen vastgestelde standaard". Visade 0 skills vid hämtningen på grund av ett backendfel; inget antal används.
- **Blogg** 2026-03-25: samma prompt gav 16 lintfel utan skill och 0 med. En demonstration, inte en utvärdering. Används inte i artikeln.

### Amsterdam [V]

- [Amsterdam/amsterdam-agent-skills](https://github.com/Amsterdam/amsterdam-agent-skills), HEAD `f3fcb38f60411d79889bc114bac8af4e80d30eda` (2026-12-17), EUPL-1.2, 3 skills. Ägare enligt AGENTS.md: "Innovation team, Gemeente Amsterdam".
- `amsterdam-stijl` paketerar kommunens skrivhandbok (Schrijfwijzer, Stijlweb, Correspondentiewijzer, B1/A2). Citat: "niet van 'de gemeente' naar 'de burger', maar van mij naar u/jou." Övertriggande formulering ("MANDATORY"), inga tester, inga offentliga uttalanden om repot.

### VNG och andra nederländska initiativ [V]

- [VNG:s kollektiviseringsförslag för AI](https://vng.nl/sites/default/files/2025-10/20251031-07-voorstel-collectivisering-digitalisering-1-opdracht-ai.pdf) (2025-10-31): "zonder de lasten 342 keer apart te dragen", "80% generiek en 20% lokaal maatwerk". Utfallet av allmänna mötet 2026-09-30 är inte verifierat.
- Prompts on the Job (Nijmegen, Leiden, Tilburg, 2026): promptbibliotek och lärplattform, inga användningssiffror.
- EuropAI (NL, BE, LU, DK, samordnat av BZK, Digital Europe).

### Frankrike: DINUM/etalab [V]

- [etalab-ia/skills](https://github.com/etalab-ia/skills), HEAD `bf9bbc7362f68c5c5bb8e7f1d4274797b9a1f5fc` (2026-12-02), MIT, men licensfilens upphovsrättsrad anger en privatperson. 14 `SKILL.md`. Två nivåer: "skills **officielles**, portées par le département IAE de la DINUM" och experimentella "non portées par la DINUM".
- `usage-ia-agents-etat` gör den statliga AI-användningsguiden (DINUM/DITP/DGAFP, juni 2026) till en skill för alla statsanställda: "signalez-le clairement, sans bloquer, expliquez la règle, et proposez l'alternative conforme."
- [datagouv/datagouv-mcp](https://github.com/datagouv/datagouv-mcp) (MIT, DINUM): publik MCP-server.

### Tyskland och Österrike [V/S]

- KommI (openCode.de, KDN i Nordrhein-Westfalen): kommunal community på OpenWebUI med ett bibliotek av adaptrar och "Wissenssammlungen". "von der kommunalen Familie für die kommunale Familie". Inte i SKILL.md-format.
- KIPITZ, F13, MaKI och BMDS Agentic AI Hub ("Einer prüft für alle"): plattformar och system, inte metodpaket.
- Inga Agent Skills från förbundsmyndigheter hittade. En experimentell samling från en privatperson på openCode.

### EU-nivå [V]

- **Förordning (EU) 2024/903:** art. 2.4 räknar "riktlinjer" och "dokumenterade tekniska komponenter" till interoperabilitetslösningar. Art. 4.1 ålägger delning på begäran, men bara för lösningar som stöder transeuropeiska digitala offentliga tjänster. Art. 4.6: prioritera lösningar utan restriktiva licenser. Art. 8.3 e: lösningar på portalen ska underhållas regelbundet av ägaren. **Tolkning [A]:** för de flesta skills är förordningen en förebild, inte en skyldighet.
- **AI Toolbox** för offentlig sektor (Apply AI Strategy): under uppbyggnad, nämner inte prompter eller skills.
- **Open Source-strategin** (3 juni 2026): återanvändning av programvara som offentliga förvaltningar utvecklat eller köpt.
- Inget promptbibliotek eller skillkatalog på EU-nivå hittades.

## 5. Utanför Europa och Storbritannien

### Japan: Gennai och Gennai-biblioteket [V]

- **Källor:** 源内基準 (Gennai-standarden), [andra upplagan, december 2026](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/b033337d-dad1-4493-9316-d929597e4667/947a42d0/20261204_policies_genai_guideline_01.pdf) (54 sidor, ändringslogg: "第2版 2026年12月3日 源内工房の仕様変更に伴う改訂及び時点更新など"), och [första upplagan, oktober 2026](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/b033337d-dad1-4493-9316-d929597e4667/9bbaf559/20261020_policies_genai_guideline_02.pdf). Digitala byrån har publicerat en preliminär engelsk översättning av första upplagan ("Provisional Translation", oktober 2026). Båda länkas från [digital.go.jp](https://www.digital.go.jp/policies/genai/agent-safety-standard) (uppdaterad 2026-12-08).
- **Jämförelse mellan upplagorna** (textjämförelse 2026-12-19): ändringarna i andra upplagan gäller främst agentmiljön Gennai Kobo (源内工房), där fri webbåtkomst med blocklista ersätts av en tillåtelselista och enbart GET-anrop, samt en ny bilaga 2 med förteckning över AI-tillämpningarna. Enligt bilagan erbjöds den 1 december 2026 36 tillämpningar till departementen och myndigheterna och 48 inom Digitala byrån. **Avsnitten om skills och Gennai-biblioteket (s. 14–17) är oförändrade**, inklusive förteckningen över förvaltningsområden och märkningen "開発中".
- **Definition** (s. 14): medarbetare beskriver i dialog med AI arbetets syfte, bedömningskriterier, referensmaterial, arbetsmoment, kontrollmetoder, undantagshantering och utdataformat, och omvandlar därmed "暗黙知" (tyst kunskap) till reproducerbar och verifierbar "形式知" (explicit kunskap). Delning inom och mellan departement ska göra individuell kunskap till organisationens "集合知" (kollektiva intelligens).
- **Biblioteket** (s. 16): "源内ライブラリを整備する" (Gennai-biblioteket ska byggas). Som en marknadsplats ska det koppla ihop leverantörer och användare, göra resultaten lätta att hitta och välja ut och förbättra det som fungerar genom betyg och användning. Befintliga skills ska kunna vidareutvecklas, och "車輪の再発明" (att uppfinna hjulet igen) förebyggas.
- **Omfattning** (s. 17): biblioteket är tänkt att omfatta "幅広い行政分野" (breda förvaltningsområden): utredning, dataanalys/statistik/hypotesprövning, policyplanering, riksdagsärenden, råd och kommittéer, lagstiftningsarbete, förvaltningsförfaranden och beslut, bidrag, upphandling och avtal, planering och projektledning, budgetäskanden, dokumentproduktion, sammanfattningar och protokoll, presentationer, översättning, personal- och organisationsfrågor, utbildning, IT, kommunikation, allmän administration, krisberedskap och revision. **Förteckningen fanns redan i första upplagan.**
- **Förbehåll** (s. 17): det är inte lämpligt att dela skills villkorslöst; granskning, kvalitetsbedömning, säkerhetskontroll, versionshantering och avveckling "今後整備する必要がある" (behöver byggas upp framöver). Där uppgiften påverkar medborgarnas rättigheter och skyldigheter krävs kontroll och ansvarsfull bedömning av tjänstepersonen. Skills för tillståndsprövning, förmåner, ingripande beslut m.m. ska kontrolleras av respektive departement (s. 18–19).
- **Status, uppdelat:**
  - *Beslutad inriktning:* standarden slår fast att biblioteket ska byggas.
  - *Planerad funktionalitet:* marknadsplatsfunktioner, granskning, kvalitetsbedömning, säkerhetskontroll, versionshantering, avveckling. Bilden av biblioteket är märkt "開発中" (under utveckling). Inget lanseringsdatum har hittats.
  - *I drift:* plattformen Gennai med 36 AI-tillämpningar för departementen (1 december 2026). Agentchatten började rullas ut 20 oktober 2026 till de omkring 180 000 statsanställda; Gennai Kobo skulle införas omkring december 2026; agentmiljön planeras släppas som öppen källkod ("源内OSS Ver.2.0") omkring februari 2027 (webbsidan, uppdaterad 2026-12-08). Cirka 100 000 av 180 000 hade tillgång till Gennai den 29 maj 2026 (tidigare källa).
- **Format:** inga belägg för att biblioteket använder SKILL.md-formatet. Den öppna koden ([digital-go-jp/genai-web](https://github.com/digital-go-jp/genai-web), MIT) innehåller inga skills.

### Harvard: Civic Skill Exchange [V]

- [AI-Lab-for-Cities-at-Harvard/civic-skill-exchange](https://github.com/AI-Lab-for-Cities-at-Harvard/civic-skill-exchange), HEAD `549b0539e37b8f3609ec8ed25f93bd17cb0853cb` (2026-12-07), MIT, 10 `SKILL.md`, beta.
- "This registry exists so that a city that solves a problem once can hand the solution to the next hundred cities." Två nivåer: Community ("not an endorsement") och Reviewed ("not an independent audit"). En skill är granskad.
- Metadata `civic.localization: generalized | localized`, med skills som flyttar en skill mellan lägena.
- **Ingen posts avsändare är en stad eller myndighet** (`civic.affiliation`). Ingen officiell lanseringstext från Harvard hittades, och labbets exakta institutionella hemvist är osäker. Artikeln skriver "ett labb vid Harvard".

### British Columbia [V]

- [bcgov/strategic-planning-workbench](https://github.com/bcgov/strategic-planning-workbench), HEAD `247f7e7c4410ae65300485ca1f9ad07226857750` (2026-12-03), Apache-2.0, "Copyright 2025 British Columbia", 7 skills, version 0.1.0. Anpassad för Court Services Branch. En enskild författare, ingen officiell sida eller lansering hittad. "Strategic planning skills never fabricate organizational facts, baselines, or leadership mandates."

### Storbritannien [V/S]

- [AI Knowledge Hub](https://ai.gov.uk/knowledge-hub/), i.AI (en del av GDS sedan januari 2025). GOV.UK 11 juli 2025: hubben ska hjälpa departementen att "learn from each other, avoid duplication". Promptbiblioteket: "user-submitted", "the library has not been formally evaluated"; 47 prompter, varav 17 märkta "Verified" (räknat 2026-12-19). Verktygsoberoende prompter, inte skills.
- [DEFRA/trade-imports-workspace](https://github.com/DEFRA/trade-imports-workspace): 23 skills för ett utvecklingsteams arbetsflöde, ingen licensfil.

### Singapore [V]

- [MDDI:s svar på en riksdagsfråga 5 november 2025](https://www.mddi.gov.sg/newsroom/mddi-s-response-to-pq-on-progress-of-adopting-ai-tools-within-public-service/): "About 80% of our 150,000 officers have used Pair Chat"; över 20 000 AIBots. AIBots delas inom team, inte i ett bibliotek mellan myndigheter. sg-gov-skills är inofficiellt.

### Australien [S]

- GovAI Chat med ett "Prompt Library of APS-specific prompts", tillgängligt för myndigheter i försöket, och ett planerat "APS AI Library". Primärsidorna blockerade hämtning. Används inte bärande i artikeln.

### USA, Kanada, Sydkorea, Nya Zeeland [V/S]

- OMB M-25-21 (3 april 2025) kräver delning av egenutvecklad AI-kod och modeller, men nämner inte prompter eller instruktioner.
- Plattformar (USAi, CANChat, Sydkoreas gemensamma AI-plattform), en samverkan kring policymallar (GovAI Coalition) och inofficiella skillsamlingar från en leverantör och en privatperson (whitegloveai/claude-skills-gov, BrianPillmore/MayorGPT). Inget officiellt skillbibliotek.

## 6. Svensk kontext

| Initiativ | Primärkälla | Vad som delas | Beröringspunkt med arbetsmetoder och kunskap [A] |
|---|---|---|---|
| **Sveriges AI-strategi** (beslutad 19 februari 2026) och handlingsplanen | [regeringen.se](https://www.regeringen.se/contentassets/bb4fd7346ff64e50a0b25c20ca2e2ae2/sveriges-ai-strategi.pdf) | Mål: "bäst i världen på att använda AI" i offentlig förvaltning. Problembild: splittrade infrastrukturer "försvårar för offentliga aktörer att dela AI-lösningar och kompetens". Nämner inte öppen källkod. | Talar om att dela "resurser, kunskap och kompetens", inte i vilken form. |
| **AI-verkstaden**, uppdrag Fi2025/01523 och Fi2026/00018 | [Etableringsuppdraget](https://regeringen.se/regeringsuppdrag/2026/01/uppdrag-till-forsakringskassan-och-skatteverket-att-etablera-en-ai-verkstad-for-den-offentliga-forvaltningen/), [redovisningen 2026-01-12](https://www.skatteverket.se/download/18.1522bf3f19aea8075ba3e99/1768291738141/svar-pa-regeringsuppdraget-att-utreda-forutsattningarna-for-en-ai-verkstad-for-den-%20offentliga-forvaltningen.pdf), [aiverkstaden.ai](https://www.aiverkstaden.ai/fragor-och-svar) | Labb, utvecklings- och produktionsmiljö, katalog över kvalitetsgranskade AI-tjänster, vägledningsportal, upphandlingsstöd. I bruk i begränsad skala från 1 juli 2026; redovisning senast 13 januari 2027. | Kataloglogiken (redovisade kvalitetskrav per tjänst) och vägledningsportalen. "Fokus ligger på att fler ska få tillgång till gemensam teknik, arbetssätt och kunskap." Rapporten nämner inte prompter eller agenter. |
| **DELA** (SKR, med Adda) | [dela.skr.se](https://dela.skr.se/), [Dela lösning](https://dela.skr.se/delalosning/), [SKR](https://skr.se/styrningochledningikommunerochregioner/delalosningarforeninnovativvalfard.9193.html) | Kurerade, beprövade lösningar: "ett arbetssätt, en process eller en teknisk applikation", paketerade av SKR och Adda. Ett nittiotal lösningar 2026-12-19. Kriterier (Dela lösning): lösningen ska vara "skarpt implementerad i minst en kommunal eller regional verksamhet", ha "påvisade effekter och resultat", bidra till nödvändiga omställningar, gå att använda "i en majoritet av kommuner eller regioner" och kommunen eller regionen ska kunna bidra med information. | Ligger närmast form 3, men för människor. Kurering liknar granskning av skills. |
| **Dela Digitalt** (SKR och Göteborgsregionens kommunalförbund) | [deladigitalt.se/omoss](https://deladigitalt.se/omoss) | Mötesplats sedan november 2016 för att "dela utvecklingsidéer, metoder och verktyg". "Innehållet genereras av enskilda personer och verksamheter. Det är också dessa som ansvarar för innehållet." | Erfarenhetsutbyte där de som publicerar ansvarar för innehållet, inte paketering. |
| **Kommungemensam AI-satsning** inom Handslaget | [SKR](https://skr.se/digitaliseringivalfarden/handslagfordigitalisering/initiativinomhandslagfordigitalisering/kommungemensamaisatsning.9906.html), [fördjupat underlag](https://skr.se/download/18.159cf62419c6cfd21a112d33/1771402097987/Kommungemensamt-samarbete-kring-AI-fordjupat-informationsunderlag.pdf) | "Konkreta underlag", implementeringsstöd för AI-stödd schemaläggning och mötesdokumentation våren 2027, vägledning om klass 3-information hösten 2027. Sprids via DELA. Inga egna applikationer. | Producerar verksamhetskunskap som i dag har formen av dokument. |
| **Färdplan för AI i regionerna** | [Mål och aktiviteter](https://skr.se/download/18.7bc31c4019afcc28a803e5dc/1765360820682/Fardplan-for-AI-i-regionerna-mal-och-aktiviteter.pdf) | Mål om 10–15 gemensamt hanterade tillämpningar, en gemensam plattform för underlag, metodstöd för att "identifieras, kvalificeras, paketeras, delas, skalas och följas upp", kvalitetsgranskning, dubbelriktat lärande. "Hur lösningar och underlag för AI på bästa sätt ska delas mellan regionerna kommer utredas." | Tydligast beskrivna livscykel för delade underlag. Formen är öppen. |
| **Svea** (AI Sweden) | [ai.se](https://www.ai.se/sv/projekt/svea-en-gemensam-digital-assistent-offentlig-sektor), [öppet släpp](https://www.ai.se/sv/sektorsinitiativ-projekt/digitala-assistenten-svea/information-om-oppet-slapp-av-sveas-kallkod) | Gemensam assistent och infrastruktur, över 120 deltagande organisationer i etapp 3 (till 31 mars 2027). Källkoden planeras släppas första kvartalet 2027; de nationella kunskapskällorna ingår inte i det första släppet. | Gemensam kunskapsbas för RAG ligger nära kunskapsinfrastruktur. |
| **Eneo** (Sundsvall, Ånge, användarförening) | [utveckling.sundsvall.se](https://utveckling.sundsvall.se/digital-infrastruktur/ai-plattformen-eneo), [github.com/eneo-ai/eneo](https://github.com/eneo-ai/eneo) (AGPL-3.0) | Plattform för assistenter; användarföreningen ska dela AI-tillämpningar och erfarenheter om "lösningar, prompting m.m.". | Delning av promptar inom en plattform; föreningen är en möjlig förvaltningsmodell. |
| **Sundsvalls kommun**, Claude-plugins | [Sundsvallskommun/claude-plugins](https://github.com/Sundsvallskommun/claude-plugins) (MIT, 6 skills) | Tekniska skills för kommunens utvecklare. | Enda verifierade svenska offentliga publiceringen av Agent Skills; gäller systemutveckling. |
| **FormA(I)** (Helsingborgs stad) | [helsingborg-stad/FormA-I](https://github.com/helsingborg-stad/FormA-I/tree/f0bcd238e395c190c9a8d4776c14a3e7d2d85899) (EUPL-1.2), [kort på Dela Digitalt](https://deladigitalt.se/delameddig?visakort=4205) (kräver inloggning, inte läst) | Plattform för AI-stödd apputveckling på egen server, med 37 mallar och byggrecept. | Byggrecept per apptyp i den instruktion modellen får. Inte Agent Skills. Se fördjupningen nedan. |
| **Digg** | [Förslag på samverkansstruktur och tjänster för data och AI](https://www.digg.se/download/18.79d76e6b19e094f427b938/1779976877700/Slutrapport_Fo%CC%88rslag%20pa%CC%8A%20samverkansstruktur%20och%20tja%CC%88nster%20fo%CC%88r%20data%20och%20AI_Anpassad.pdf) (2026-05-29) | Problembild: "dubbelarbete, begränsad återanvändning och svårigheter att skala lösningar". Förslag om metadata om AI-modeller i Sveriges dataportal. Digg och PTS blir Digitaliseringsmyndigheten 1 januari 2027. | Metadata och upptäckbarhet är en naturlig plats även för kunskapspaket. |

### FormA(I), Helsingborgs stad [V]

Tillagt 2026-12-19 på författarens begäran.

- **Repo:** [helsingborg-stad/FormA-I](https://github.com/helsingborg-stad/FormA-I), HEAD `f0bcd238e395c190c9a8d4776c14a3e7d2d85899` (2026-12-11, version 1.0.7). Första commit 2026-12-03 ("första versionen av kommunpaketet"), nio commits. EUPL-1.2 (licensfil). Repobeskrivningen: "Öppen källkod från Helsingborgs stad (EUPL-1.2)". README: "Den byggdes av en svensk kommun för att ersätta osupporterade 'vibe coding'-tjänster i molnet och delas här som öppen källkod så att fler kan köra den själva." Inga åtaganden om support, underhåll eller ansvar. Kontaktväg: kortet på Dela Digitalt (4205) och GitHub Issues. Kortet kräver inloggning och har inte lästs.
- **Funktion (befintlig):** medarbetare beskriver en app med egna ord; modellen skriver koden, bygget sker i en slängbar container med förkontroll och rök-test, reparationsloop med högst tre försök. Klassning styr modellval: intern information och personuppgifter går bara till den lokala modellen. Utbildning och kunskapstest före åtkomst.
- **Mallar (befintliga):** `config/mallar/index.yaml` listar 37 mallar med namn, när mallen passar, dataklass och startprompt; varje mall har en `project.md`. Sju mallar har ett `scaffold` (körbar Vite/React-app med `SLOT:`-markörer som modellen fyller i). Två mallar är "exakta" och byggs utan modell. `SCAFFOLDS.md` motiverar: fri generering "fäller svaga modeller", diff mot ett känt skelett ger "mycket högre träffsäkerhet". BESLUT.md: mallarna "fungerar som de är, men byt gärna exemplen mot sådant som känns igen hos er".
- **Byggrecept (befintliga, av som standard):** `app-sandbox/app/recept/`: `_gemensamt.md` (gäller alla appar: kravlista först, påhittade testdata, datumhjälpare, svenska i gränssnittet, tillgänglighet m.m.), `_ai.md`, `_andring.md` och tio recept per apptyp (bokning, formulär och lista, enkät, dashboard, AI-omskrivning, AI-strukturering, frågor till dokument, ljud och transkript, verktyg i webbläsaren, informationssida). Varje recept beskriver filer, anrop, flöde, fallgropar och en checklista. `index.yaml` ("beslut 2026-12-11"): recepten "innehåller inga användardata" och väljs genom poängsatt ordmatchning mot beställningen (högst två recept). `lokal_lyft.recepttext()` lägger texten efter systemprompten med rubriken "BYGGRECEPT (beprövade mönster för den här sortens app – följ dem där de passar beställningen; beställningen går alltid först)". Styrs av `LOKAL_RECEPT`, som är `false` som standard (env.example). CHANGELOG 1.0.7: "I vårt prov gav `LOKAL_RECEPT=true` och `LOKAL_KODKOLL=true` fler appar som byggdes på första försöket och högre kodbetyg." Recepten och kodkontrollen prövades alltså tillsammans; receptens egen effekt kan inte utläsas. Inga siffror publicerade. Tester finns för receptvalet (`app-sandbox/tests/test_lokal_lyft.py`).
- **Ordet "recept" används även** i `forma-ui/src/lib/paketera.ts` om hur färdig HTML paketeras ("RECEPTET ÄR INTE GODTYCKLIGT. Det är utprovat med sju varianter genom den riktiga byggkedjan").
- **Agent Skills:** inga `SKILL.md`, inga `AGENTS.md`, och ordet "skill" förekommer inte i repot (sökning gav bara "skillnad" o.d.). Recepten är skrivna mot plattformens egna vägar (`./data`, `./ai`, `_sammanstall`). Artikeln påstår inte att FormA(I) använder standarden.
- **Förhållande till Eneo:** framgår inte av repot. En webbsökning gav inget oberoende material om FormA(I) utöver repot.
- **Analys [A]:** liksom Tønsberg illustrerar FormA(I) hur återanvändbara instruktioner och etablerade utvecklingsmönster kan förbättra AI-stödd apputveckling, men delningsformen skiljer sig. Tønsberg delar fristående recept i ett portabelt format; Helsingborg delar plattformen med recepten inbyggda. Kopplingen till klassning, byggkontroller och tester ger förutsättningar för en mer kontrollerad utvecklingsprocess men gör recepten mindre portabla. Den plattformsoberoende delen (kravlista först, påhittade testdata, tillgänglighet, svensk text, checklistor per apptyp) skulle kunna brytas ut som metod eller skills. Det är en tänkbar framtida möjlighet; inga planer har hittats.

**Inventeringen har inte hittat något beslut hos någon svensk aktör om att använda skills eller kunskapspaket.** Artikeln formulerar alla kopplingar som möjligheter och markerar dem som tolkningar.

**Osäkerheter i den svenska delen:**
- Handlingsplanen anger "Fi2025/00018", troligen ett skrivfel för Fi2026/00018.
- Antalet deltagare i AI-verkstaden skiljer sig mellan källorna (tio vid starten, 14 listade 15 oktober 2026). Artikeln anger inget antal.
- Antalet kommuner i den kommungemensamma AI-satsningen och antalet Eneo-användare är inte bekräftade.
- KB:s slutredovisning om språkmodeller kunde inte hämtas.
- Om den politiska inriktningen efter valet 2026 har ändrats har inte undersökts. Artikeln beskriver strategin som det regeringen beslutade i februari 2026.

## 7. Nya poster i upstream-registret

Följande repon har lagts till i `registry/upstream.json` med fältet `inventoried: 2026-12-19`. De har lästs men inte granskats skill för skill på samma djup som i inventeringen 2026-12-18; `review.files_read` anger vad som lästs. Ingen klassas som direkt återanvändbar.

| Repo | Licens (fil) | SKILL.md | Klassificering | Kommentar |
|---|---|---|---|---|
| tonsbergloftet/kommune-skills | ingen | 4 | ej tillåten licens | Metoden (recept, inte app) refereras, texten får inte återanvändas utan licens |
| oslokommune/punkt-skills | ingen | 10 | ej tillåten licens | Testmönster med aktivering och negativt fall |
| oslokommune/claude-marketplace | ingen | 0 | teknisk referens | Index; de flesta källor privata |
| navikt/cplt | MIT | 0 | teknisk referens | Sandlåda för kodagenter |
| nais/pilot | MIT | 10 | teknisk referens | Agentpakke ovanpå navikt/copilot |
| Altinn/altinn-studio | MIT | 22 | metodreferens | Skills inbyggda i en nationell plattform |
| etalab-ia/skills | MIT (privat upphovsrättsrad) | 14 | metodreferens | Officiell och experimentell nivå; `usage-ia-agents-etat` |
| datagouv/datagouv-mcp | MIT | 0 | teknisk referens | Publik MCP-server från DINUM |
| NederlandseDigitaleDienst/NeRDS | EUPL-1.2 | 14 | metodreferens | Statens riktlinje för digitala system som skills |
| DEFRA/trade-imports-workspace | ingen | 23 | ej tillåten licens | Utvecklingsteamets arbetsflödesskills |
| digital-go-jp/genai-web | MIT | 0 | teknisk referens | Öppen del av Gennai |
| sundsdal/kiferdighet | MIT | 13 | olämplig | Inofficiella skills i myndigheters namn utan friskrivning |
| whitegloveai/claude-skills-gov | MIT | 68 | otillräckligt verifierad | Leverantör |
| BrianPillmore/MayorGPT | MIT | 95 | otillräckligt verifierad | Privatperson |
| helsingborg-stad/FormA-I | EUPL-1.2 | 0 | metodreferens | Byggrecept och mallar inbyggda i en kommunal plattform för AI-stödd apputveckling (tillagd senare samma dag) |

Dessutom uppdaterades `recheck` för `digdir--digdir-agents` (ny HEAD `cf26c3cc`).

## 8. Redaktionella beslut

1. **Typ: analys.** Artikeln är en omvärldsanalys med ett strategiskt resonemang. Påståenden om initiativen bygger på primärkällor. Resonemangen om svenska beröringspunkter och om en federerad modell för kunskapspaket är märkta som tolkning eller hypotes.
2. **Inledningen** använder Tønsberg eftersom formuleringen fångar skillnaden mellan att dela en app och en metod, och eftersom repot själv redovisar att tre av fyra recept inte är prövade på en ny app. Det gör berättelsen ärlig från början.
3. **Urval.** Fördjupade exempel: Tønsberg, Nav, developer.overheid.nl, DINUM, Japan och Harvard. Övriga nämns kort. Promptbibliotek (Storbritannien) och plattformar (Singapore) används för att visa skillnaden mellan typerna.
4. **Ramverket med fyra former** prövas, men artikeln landar i att de två senare formerna är nära sammankopplade och att gränsen mellan arbetsmetod och kunskap är praktisk, inte principiell.
5. **Budskapet** i uppdraget ("offentlig sektor behöver samverka inte bara kring tekniken utan också kring arbetsmetoder och kunskap") håller som riktning men preciseras: delning av metoder och kunskap är ännu mest utvecklarorienterad, olika förvaltad och nästan helt outvärderad. Det svåra är inte publiceringen utan förvaltningen.
6. **Legal Pathways** används som exempel på en tänkbar federerad modell. Det framgår uttryckligen att ingen myndighetssamverkan finns.
7. **Skillverket** nämns bara kort, som ett oberoende initiativ bland flera.
8. **Personnamn** på enskilda utvecklare nämns inte.

## 9. Kunskapsluckor och förslag

- Inga effektstudier eller användningssiffror för delade skills eller promptbibliotek har hittats. En jämförelse mellan Navs, Oslos och KS testmetoder och Skillverkets vore ett naturligt nordiskt samarbete.
- Gennai-bibliotekets format och lanseringsdatum är okända. Bör följas upp 2027.
- Förvaltningen av skills med ägargodkännande (NL) har ännu inte prövats i praktiken. Bör följas upp.
- Licensfrågan (repon utan licensfil) är ett hinder för återanvändning i Norden och bör tas upp i ett eventuellt erfarenhetsutbyte.

## 10. Bearbetning efter författarens granskning (2026-12-19)

Artikeln bearbetades redaktionellt efter författarens synpunkter. Underlaget kompletterades samtidigt:

- **Japan:** andra upplagan av Gennai-standarden (december 2026) och den engelska översättningen av första upplagan lästes och jämfördes med första upplagan (se avsnitt 5). Förteckningen över förvaltningsområden fanns redan i första upplagan; artikeln anger därför inte att den är ny. Artikeln skiljer nu mellan beslutad inriktning, planerad funktionalitet och det som är i drift.
- **KS Digital:** dialogsidan lästes på nytt. Utgångspunkten om återanvändbara komponenter utan inlåsning till leverantörer och kopplingen till Felles KI-løft lades till (avsnitt 3). Artikeln anger att repot och dialogen inte hänvisar till varandra.
- **Dela Digitalt och DELA:** Om-sidan för Dela Digitalt och DELA:s publiceringskriterier lästes (avsnitt 6). Artikeln skiljer nu mellan de två och säger uttryckligen att experimentella skills inte uppfyller DELA:s kriterier bara för att de är publicerade.
- **AI-verkstaden:** Försäkringskassans sida kontrollerades: "AI-verkstaden är i sin linda. Verksamheten etableras successivt fram till och med 2030. 2026 är en pilotfas".
- **Nav:** utvärderingen 2026-12-10 lästes på nytt. Tre skills behöll den gamla beskrivningen: två eftersom regeln för beskrivningsändringar inte uppfylldes, och security-review eftersom paret inte hade mätts. Artikeln nämner de två som blev sämre. Citatet "Resultatet er et hint, ikke en dom" står i baslinjemätningen 2026-12-09.
- **Kategoriska formuleringar** ("enda", "mest genomarbetade", "överallt", "inga studier", "ingen har beslutat") har avgränsats till vad inventeringen har identifierat, både i artikeln och i sammanfattningen ovan.
- **Portabilitet och licenser:** artikeln skiljer nu mellan instruktioner, som i första hand är portabla, och skript, verktygskopplingar, behörigheter, integrationer och automatisk aktivering, som kan behöva anpassas och testas separat. Licensavsnittet skiljer mellan att läsa och referera och att kopiera, ändra och sprida vidare. Det är en allmän beskrivning, inte en juridisk bedömning av enskilda repon.
- **Källhänvisningar:** länkar till GitHub i artikelns källförteckning pekar på de commits som analyserades. Sundsvalls repo kontrollerades med `git ls-remote` (HEAD `1ab642a132cf36ae4de6d1cbd4a6ca79183ca9dc`).

**Tillägg samma dag:** resten av ksdigital.no gicks igenom på författarens fråga (avsnitt 3). Artikeln har fått ett citat om "felles måter å jobbe på" i avsnittet om mönster och ett stycke om SandboKS i teststycket, båda med förbehållet att de gäller AI generellt och inte skills.

**Tillägg samma dag, FormA(I):** på författarens begäran undersöktes Helsingborgs stads FormA(I) (avsnitt 6). Artikeln har fått en rad i den svenska tabellen, ett faktastycke om mallar och byggrecept och en tolkningsruta som jämför med Tønsberg och beskriver en tänkbar, inte planerad, utbrytning av den plattformsoberoende delen som metod eller skills. Registret har fått posten `helsingborg-stad--FormA-I`.

**Sista redaktionella bearbetning (2026-12-19):** inledningen presenterar de tre formerna av samverkan tidigt; Svea används som exempel på skillnaden mellan att dela teknik och kunskap (sidan om det öppna släppet lästes på nytt: Svea Data Fetcher ingår i källkoden, innehållet i de nationella kunskapskällorna ingår inte i det första släppet); Helsingborgsexemplet anger att byggrecept och kodkontroll prövades tillsammans; "dubbelarbetet har redan börjat" har blivit "parallell utveckling"; kvarvarande kategoriska formuleringar om lager, organisationer och dubbelarbete har nyanserats; bildtexten till figur 3 avgränsas till Legal Pathways.

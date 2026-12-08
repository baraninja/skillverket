# Metodkällor för AI-verkstaden – källregister och läget 2026-12-08

Detta dokument sammanfattar källregistret `registry/sources.json` (140 källor). Varje källa har typ, normativ status, licens, verifieringsstatus och datum för nästa kontroll. Kontrollen gjordes 2026-12-08 mot officiella webbplatser (riksdagen.se, regeringen.se/arkiv.regeringen.se, myndigheternas webbplatser, EUR-Lex, gov.uk, NIST, OWASP med flera) och med automatisk kontroll av alla URL:er.

Verifieringsläge: 100 verifierade, 37 delvis verifierade, 3 overifierade.

## 1. Viktiga organisatoriska och rättsliga förändringar

| Förändring | Vad det betyder för skills | Källa i registret |
|---|---|---|
| **ESV finns inte längre.** Statskontoret och Ekonomistyrningsverket slogs samman 2026-01-01 under namnet Statskontoret (instruktion SFS 2025:681; ESV:s instruktion 2016:1023 upphävd). esv.se ger 404. Vissa uppgifter om felaktiga utbetalningar gick till Utbetalningsmyndigheten. | Hänvisa till Statskontoret (statskontoret.se, forum.statskontoret.se) för ekonomisk styrning, intern styrning och kontroll samt konsekvensutredningar. Gamla ESV-länkar fungerar inte. | `statskontoret`, `statskontoret-instruktion-2025-681`, `regeringen-pm-nya-statskontoret-2025` |
| **MSB heter Myndigheten för civilt försvar (MCF)** sedan 2026-01-01 (prop. 2024/25:205). msb.se omdirigeras till mcf.se. Nya föreskrifter heter MCFFS. | Använd "MCF (f.d. MSB)" i riskanalys-skillen. | `mcf-risk-och-sarbarhetsanalyser`, `regeringen-pm-msb-blir-mcf-2025` |
| **Kommuners och regioners RSA-föreskrifter är upphävda.** MSBFS 2015:4 och 2015:5 upphörde 2026-06-15 (MCFFS 2026:9). Skyldigheten enligt LEH (2006:544) finns kvar. En ny lag (LKRB, SOU 2024:65) föreslås ersätta LEH. Enligt MCF kommer nya föreskrifter sannolikt först runt 2029. | Riskanalys-skillen får inte hänvisa till MSBFS 2015:5 som gällande. | `mcffs-2026-9-upphavande-rsa-kommuner`, `leh-2006-544` |
| **Statliga myndigheters RSA** redovisas enligt MSBFS 2024:5 (i kraft 2024-07-01, ersatte MSBFS 2016:7). Förordningen (2022:524) gäller, ändrad t.o.m. SFS 2026:620. Förordningen 2015:1052 är upphävd. | Hänvisa till 2022:524 och MSBFS 2024:5. | `forordning-2022-524-beredskap`, `msbfs-2024-5` |
| **Förordningen 2007:1244 om konsekvensutredning är upphävd.** Förordningen (2024:183) om konsekvensutredningar gäller från 2024-05-06, ändrad genom 2025:1239 (i kraft 2026-01-01). Kommittéförordningen 14–15 §§ har ny lydelse, och 15 a § är upphävd (SFS 2024:185). Metodansvaret har flyttats från Tillväxtverket/ESV till Statskontoret. | Konsekvensanalys-skillen ska utgå från 6–8 §§ i 2024:183. Undantag: kommittéer tillsatta före 2024-05-06. | `forordning-2024-183-konsekvensutredningar`, `forordning-2007-1244-upphavd`, `kommitteforordningen-1998-1474` |
| **Digg och PTS slås ihop till Digitaliseringsmyndigheten 2027-01-01.** Vissa Digg- och Kammarkollegieuppgifter skulle föras över till Upphandlingsmyndigheten 2026-07-01 (genomförandet är inte bekräftat). | Digg-länkar (riktlinjer för generativ AI, DOS-tillsyn) kan ändras inom några veckor. Kontrollera dem i februari 2027. | `regeringen-pm-digitaliseringsmyndigheten-2026`, `digg-imy-riktlinjer-generativ-ai`, `digg-digital-tillganglighet` |
| **Arbetsmiljöverkets nya föreskriftsstruktur** gäller från 2025-01-01. SAM finns i AFS 2023:1, där riskbedömning vid ändringar finns i 11 § andra stycket. OSA (tidigare AFS 2015:4) finns i AFS 2023:2 kap. 2. | Förändringsledning ska hänvisa till AFS 2023:1 och 2023:2, inte till AFS 2001:1 eller 2015:4. | `afs-2023-1-sam`, `afs-2023-2-osa` |
| **AI-förordningen har ändrats genom AI-omnibusen (EU) 2026/1744** (EUT 2026-07-24, i kraft 2026-07-27). Högriskkraven gäller från 2027-12-02 för bilaga III och 2028-08-02 för bilaga I. Förbud och AI-kunnighet gäller från 2025-02-02, GPAI från 2025-08-02. | Datumet 2 augusti 2026 för högrisk är inaktuellt. | `eu-ai-act-2024-1689`, `eu-ai-omnibus-2026-1744` |
| **Green Book har reviderats:** ny utgåva 2026-02-05 (40 % kortare, ny syn på BCR och "value for money"), med uppdaterad diskontering 2026-10-28. 2022-utgåvan är ersatt. | Beslutsunderlag ska citera 2026-utgåvan. | `hm-treasury-green-book-2026` |
| **AQuA Book har en ny utgåva 2025** som ersätter 2015. | Statistisk analys och kvalitetssäkring | `uk-aqua-book-2025` |
| **EN 301 549 V4.1.1** publicerades hösten 2026 med WCAG 2.2 som baslinje. Hänvisningen i EUT var inte bekräftad 2026-12-08. | Målgruppsanpassning: ange både V3.2.1 (gällande presumtion) och V4.1.1. | `en-301-549`, `wcag-2-2` |
| **OWASP Top 10 for Agentic Applications 2026** publicerades 2025-12-09. | AI-agentutvärdering | `owasp-agentic-top10-2026` |
| **Liberating Structures har bytt licens** från CC BY-NC till CC BY-SA 4.0, så kommersiell användning är tillåten. | Workshopdesign: rätta äldre licensuppgift. | `liberating-structures` |
| **Övriga lagändringar 2026:** Arkivlagen ändrad genom SFS 2026:715 (ingen ny arkivlag). LOU ändrad 2026-07-01 (förenklad leverantörskontroll). Kommunallagen ändrad t.o.m. SFS 2026:1991. Förvaltningslagen ändrad genom SFS 2025:582 (33 §). EU-kommissionen föreslog 2026-09-09 en upphandlingsförordning. | Tvärgående | respektive lag |
| **Ingen ny version** finns av: Myndigheternas skrivregler (8:e uppl. 2014), ES Code of Practice (2017), ESS QAF (v2.0, 2019), Cochrane Handbook (v6.5, 2024) eller Digg/IMY:s riktlinjer för generativ AI (januari 2025). | – | – |
| regeringen.se omdirigerar äldre pressmeddelanden till **arkiv.regeringen.se**. | Använd arkiv-URL:er. | – |

## 2. Källandskapet per skill

**forskningsoversikt.** PRISMA 2020 (CC BY 4.0), PRISMA-ScR, Arksey & O'Malley, Cochrane Handbook v6.5, JBI Manual, Campbell, SBU:s metodbok (2023, rev. dec 2024), GRADE och EQUATOR. Det finns en svag punkt: narrativa översikter har bara praktikerstöd.

**tematisk-analys.** Braun & Clarke 2006, 2019, 2021 och 2022 (bok), Gale m.fl. 2013 (framework, CC BY), COREQ och SRQR. Skillen bör kräva att användaren anger variant (reflexiv, kodbok eller coding reliability). Interbedömarreliabilitet passar inte med reflexiv tematisk analys.

**datakvalitetsgranskning.** SCB:s kvalitetsdeklaration har fem rubriker (relevans; tillförlitlighet; aktualitet och punktlighet; tillgänglighet och tydlighet; jämförbarhet och samanvändbarhet). Andra källor är SCB-FS 2016:17, lagen och förordningen om officiell statistik, ES CoP 2017, ESS QAF 2.0, förordning 223/2009 i ändrad lydelse 2024/3018 och UK GDQF (sex dimensioner). ISO 8000 och ISO/IEC 25012 anges bara med namn. DAMA-dimensioner är inte standardiserade, så de ska presenteras som praxis.

**statistisk-analys.** ASA-uttalandet om p-värden 2016, Wasserstein m.fl. 2019, AQuA Book 2025, GovS 010, Analysis Function-vägledning och Gelman, Hill & Vehtari 2020. Svensk motsvarighet till AQuA saknas. SCB:s handbok om kvalitet är närmast.

**effektutvardering.** Magenta Book 2020, IFAU, Statskontoret (nytt), Tillväxtverket, OECD/DAC 2019, WWC Handbook v5.0, Vedung, Riksrevisionen och CFIR 2.0. WWC/IES skars ned kraftigt 2025, så underhållet av handboken är osäkert.

**kommunanalys.** Kolada/RKA (öppna data), SKR:s kommungruppsindelning 2023 (nio grupper), kommunalekonomisk utjämning (SCB OE0115, lag 2004:773), Öppna jämförelser, Skolverket och Vården i siffror. Ändringar i kostnadsutjämningen remitterades i november 2025, men beslut är inte bekräftat.

**konsekvensanalys.** Förordning 2024:183 med övergångsregel för 2007:1244, kommittéförordningen, Regelrådet, Statskontorets stöd, SB PM 2025:4, finansieringsprincipen (riksdagsbeslut 1993, ej lag), RF 14 kap. 3 §, barnkonventionslagen 2018:1197, Barnombudsmannen och Jämställdhetsmyndigheten. Kravet på könsuppdelning finns i 14 § förordningen 2001:100.

**beslutsunderlag.** Green Book 2026, Kommunallagen (5 kap. 26 § beredning, 6 kap. 6 § intern kontroll, 6 kap. 37–40 §§ delegation), förvaltningslagen (23, 28 och 32 §§), myndighetsförordningen 3 § och SB PM. Statsrådsberedningens "Svara på remiss" kunde inte verifieras med aktuell URL.

**riskanalys.** ISO 31000 (bara namn), MCF:s RSA-stöd, MSBFS 2024:5, MCFFS 2026:9, förordning 2022:524, LEH, förordning 2007:603 (senast ändrad 2025:1209), Statskontorets stöd för intern styrning och kontroll, COSO (bara namn) och SKR.

**processkartlaggning.** BPMN 2.0.2 (OMG), SIPOC (praxis, ingen normerande källa) och Radnor & Osborne 2013 (kritik av Lean i offentlig sektor). Det här är det tunnaste området. Svenska myndighetskällor om processkartläggning hittades inte med stabil URL.

**forandringsledning.** Kotter 1995 (praktikermodell med svagt empiriskt stöd), Lewin 1947 med Cummings m.fl. 2016 (tre steg-modellen är en efterhandskonstruktion), Fixsen/NIRN 2005, CFIR 2.0, Weiner 2009, Socialstyrelsen, AFS 2023:1 och 2023:2, AML 6 kap. och MBL 11 och 19 §§.

**intressentanalys.** Mendelow 1981 (originalet i ICIS-proceedings), Bryson 2004, Reed m.fl. 2009, OECD:s riktlinjer för medborgardelaktighet 2022 och OECD:s rekommendation om öppen förvaltning 2017.

**malgruppsanpassning.** Språklagen 11 §, Myndigheternas skrivregler (2014), Klarspråk (Isof), DOS-lagen, webbtillgänglighetsdirektivet, WCAG 2.1/2.2, EN 301 549, MTM lättläst och Digg. Observera att förvaltningslagen inte innehåller kravet på "vårdat, enkelt och begripligt". Det finns i språklagen 11 §.

**workshopdesign.** Liberating Structures (CC BY-SA 4.0), Double Diamond, Kaner (3:e uppl.), IAF:s kärnkompetenser och OECD:s riktlinjer för medborgardelaktighet.

**ai-agentutvardering.** NIST AI RMF 1.0, NIST AI 600-1, AI-förordningen med omnibus, OWASP LLM Top 10 2025, OWASP Agentic Top 10 2026, OWASP Agentic Threats, ISO/IEC 42001 (bara namn), Digg/IMY-riktlinjerna (2025-01-20), IMY:s GDPR-vägledning om generativ AI (2025-02-05), IMY som marknadskontrollmyndighet, UK AI Playbook (2025-02-10), OECD AI-rekommendationen (rev. 2024), Inspect (MIT) och promptfoo (MIT).

**Tvärgående.** GDPR, dataskyddslagen, OSL (10 kap. 2 a § om teknisk bearbetning), TF 2 kap., arkivlagen, LOU, Upphandlingsmyndigheten, IMY:s vägledning om konsekvensbedömning, eSam, SKR och upphovsrättslagen.

## 3. Upphovsrätt och återanvändning

- **Författningar och myndighetsbeslut** är fria att återge (1 kap. 9 § upphovsrättslagen). Det gäller SFS, myndighetsföreskrifter (AFS, MSBFS, MCFFS, SCB-FS) och EU-rättsakter (beslut 2011/833/EU).
- **Myndigheters vägledningar och handböcker** omfattas inte automatiskt av 1 kap. 9 §. Exempel är SBU:s metodbok, Isof, MCF och Statskontoret. Citera kortare avsnitt med källhänvisning (2 kap. 22 § URL) och återge inte hela texter. Myndigheternas skrivregler ges ut av Språkrådet/Norstedts och finns som gratis PDF, men licensen är inte öppen.
- **ISO-, ISO/IEC- och COSO-standarder** (ISO 8000, ISO/IEC 25012, ISO 31000, ISO/IEC 42001, COSO) anges bara med namn och nummer. Återge inga definitioner, figurer eller listor.
- **Förlagsartiklar** är copyright: Braun & Clarke, COREQ, SRQR, Bryson, Reed, Kotter, Lewin, Cummings, Radnor & Osborne och Mendelow. Sammanfatta med egna ord.
- **Öppna licenser:** PRISMA 2020 (CC BY 4.0), Gale m.fl. (CC BY 2.0), CFIR 2.0 (CC BY 4.0), Weiner (CC BY 2.0), OWASP (CC BY-SA 4.0, dela-lika vid bearbetning), Liberating Structures (CC BY-SA 4.0), UK-material (Open Government Licence v3.0), NIST (public domain i USA), W3C (W3C Document License), Inspect och promptfoo (MIT), samt Kolada och Vården i siffror (öppna data med källangivelse).
- **Design Councils Double Diamond-figur** ska inte kopieras. Rita en egen variant och hänvisa.

## 4. Kunde inte verifieras eller är osäkert

- **Overifierade:** Vedung (upplaga och URL), SIPOC (ingen normerande källa, ASQ blockerar), Statsrådsberedningens "Svara på remiss" (aktuell URL och PM-nummer).
- **Delvis verifierade på grund av bot-blockering** (ISO, OECD, Taylor & Francis, SAGE, Emerald): metadata är säkra men URL:en kunde inte hämtas automatiskt.
- **Osäkra sakuppgifter som bör följas upp:**
  - om MSBFS 2024:5 gäller oförändrat under MCF
  - när LKRB börjar gälla
  - när EN 301 549 V4.1.1 hänvisas i EUT
  - om överföringen av uppgifter till Upphandlingsmyndigheten 2026-07-01 har genomförts
  - om ESV:s föreskrifter och vägledningar till förordning 2007:603 har fått nya beteckningar hos Statskontoret
  - IMY:s roll som marknadskontrollmyndighet enligt AI-förordningen
  - SCB:s kvalitetshandboks årtal
  - om WWC-handboken fortfarande underhålls
- **Nästa kontroll:** Digg-relaterade källor senast 2027-02-08 (sammanslagningen). Rättsliga och AI-källor 2027-06-08. Forskningslitteratur 2027-12-08.

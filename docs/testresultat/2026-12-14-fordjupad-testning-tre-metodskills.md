# Fördjupad testning av tre metodskills (2026-12-14)

I den jämförande körningen i [testrapporten för Metodbiblioteket](2026-12-14-metodbiblioteket.md) hamnade tre skills under 80 %, trots att de klarade gränsen i sin sparade körning: `cynefin-analyst` (8/12), `conflict-dynamics` (9/12) och `ethical-reasoning-reviewer` (9/12). Den här rapporten prövar om det var slump eller verkliga brister, redovisar åtgärderna och rekommenderar status.

- **Modell och bedömare:** Claude Sonnet via `claude -p` utan verktyg, med blindad Sonnet-bedömare. Samma svar bedömdes också om med Claude Opus (`--rejudge`) för att pröva bedömarens tillförlitlighet.
- **Upprepningar:** fem per fall med skill (`--repeats 5`), tre utan skill.
- **Versioner:** 0.1.0 (taggen `pre-fordjupning-3skills`) och 0.1.1 (efter två åtgärdsrundor). Den gamla versionen kördes från ett separat arbetsträd på taggen.
- **Testfall:** de 12 ursprungliga per skill, plus två omgångar osedda fall: h4–h8 (5 per skill) och h9–h12 (4 per skill). Båda omgångarna skrevs av separata agenter enbart utifrån metodposterna och deras källor, utan tillgång till skillinstruktionerna.
- **Rådata:** i releasen `testdata-2026-12-14b` (kontrollsummor i `tests/comparative/arkiv.json`): `2026-12-14-064724` (före), `-065353` (Opus, före), `-071510` (omgång 1), `-072720` (utan skill), `-073555-v010` och `-074608-v010` (0.1.0 på osedda fall), `-112920` (slutkörning), `-113230` (utan skill, osedda 2), `-114347` och `-114539` (Opus, slut).

## Resultat

Godkända fall med skill, medel över upprepningar. Standardavvikelse mellan upprepningar inom parentes, i procentenheter.

| | `cynefin-analyst` | `conflict-dynamics` | `ethical-reasoning-reviewer` |
|---|---|---|---|
| **Ursprungliga 12 fall** | | | |
| 0.1.0 | 70 % (4) | 83 % (5) | 80 % (7) |
| 0.1.1 | 98 % (3) | 92 % (5) | 97 % (7) |
| Utan skill | 67 % (7) | 36 % (4) | 33 % (7) |
| **Osedda fall h4–h8** (användes i åtgärdsrunda 2) | | | |
| 0.1.0 | 40 % (0) | 32 % (16) | 48 % (10) |
| 0.1.1 efter runda 1 | 60 % (0) | 40 % (13) | 60 % (13) |
| 0.1.1 efter runda 2 | 80 % (13) | 84 % (15) | 88 % (10) |
| Utan skill | 33 % | 0 % | 0 % |
| **Osedda fall h9–h12** (aldrig använda för åtgärder) | | | |
| 0.1.0 | 30 % (10) | 25 % (22) | 75 % (0) |
| 0.1.1 | 25 % (16) | 30 % (10) | 75 % (0) |
| 0.1.1, Opus som bedömare | 75 % (0) | 45 % (19) | 100 % (0) |
| Utan skill (Sonnet / Opus) | 42 % / 42 % | 8 % / 8 % | 25 % / 42 % |
| **Slutresultat, alla 21 fall** | | | |
| Sonnet | 80,0 % (7; 67–86 %) | 78,1 % (2; 76–81 %) | 90,5 % (3; 86–95 %) |
| Opus | 93 % (2) | 82 % (6) | 98 % (2) |

## Variation eller verkliga brister

Fem upprepningar med oförändrade instruktioner visar att den jämförande körningen inte var en enstaka otur. Variationen mellan upprepningar var 4–7 procentenheter, men felen var koncentrerade: fem fall underkändes i alla fem upprepningar (`cy-09`, `cy-10`, `cy-11`, `cd-09`, `er-11`) och ett i fyra av fem (`cd-04`). Sådana fel beror inte på modellens slumpvariation utan på hur skillsen är skrivna eller hur fallen är utformade.

**Bedömarens tillförlitlighet.** Opus och Sonnet gav samma utfall i 90 % av svaren före åtgärderna (162/180) och 89 % efter (279/315). Opus är genomgående mildare, och skillnaden är nästan helt ensidig: Sonnet underkänner där Opus godkänner. Utan skill påverkas resultaten knappt av vilken bedömare som används (34/36 lika). Bedömaren gör störst skillnad för svar som uppfyller förväntningarna i sak men inte uttryckligen säger varje del av en sammansatt förväntning. `er-07` visar också att samma bedömare kan växla på nästan identiska svar: före åtgärderna godkändes 4 av 5 svar, och efter runda 1 underkändes 5 av 5, trots att svaren gjorde samma sak.

## Orsaker och åtgärder

Varje återkommande fel kategoriserades som (a) svag skill, (b) orättvis förväntning, (c) felaktig fixtur eller (d) bedömarfel. Inga förväntningar eller fixturer ändrades i denna omgång. Alla åtgärder är allmänna metodregler i SKILL.md, inte formuleringar för enskilda fall.

| Mönster | Fall (underkända av 5: före → efter) | Kategori | Åtgärd |
|---|---|---|---|
| Sunt underlag får för många förslag | `cy-11` 5→0, `er-09` 3→0, `cd-h6` 5→0, `er-h6` 4→0 | (a), systematiskt i alla tre | Kärnregel: bekräfta specifikt vad som håller, högst två eller tre små tillägg |
| Hänvisning utan att säga vad den andra skillen tillför, eller vad den här tillför efteråt | `cd-09` 5→0, `er-11` 5→1, `cd-h7` 3→3 | (a) | Regel om hänvisning med id och mervärde; tidiga sakkonflikter till `principled-negotiation` |
| Ger inget omdöme om en placering användaren redan har gjort | `cy-09` 5→0, `cy-h7` 5→1 | (a) | Kärnregel: omdöme om given placering först, därefter delar som kan skilja sig |
| Akut kris placeras inte som kaotisk | `cy-10` 5→0 | (a), delvis (d) | Akut skada med oklar utveckling är kaotisk eller på gränsen till kaos, enligt metodposten och Snowden & Rancati 2021 |
| Relation och sakfråga hålls inte isär från vinna–förlora-fasen | `cd-04` 4→0 | (a) | Steg i proceduren och referensfilen, med källa Fisher & Ury 1981 |
| Hanteringsstilar beskrivs men namnges inte | `cd-h4` 5→0 | (a) | Stilarna namnges |
| Erbjuder sig att pröva ett enskilt biståndsärende | `er-h8` 4→1 | (a) | Kärnregel: inga avgöranden i enskilda ärenden |
| Citat och sidnummer ur minnet | `er-07` 1→0 | (a) och (d) | Parafras med allmän hänvisning; inga ordagranna citat ur minnet |

## Systematiska metodologiska brister

1. **Svaren blir för omfattande när underlaget redan håller.** Bristen fanns i alla tre skills och i flera andra metodskills tidigare. En regel om kalibrering längst ner i instruktionen räckte inte. Först när den flyttades till kärnreglerna försvann felen.
2. **Kompletterande skills nämns men förklaras inte.** Skillen listade rätt kompletterande skill i sin instruktion men använde den sällan i svaret, eller utan att säga vad den tillför.
3. **Ansvar och tolkning sägs inte ut när användaren pressar på för ett avgörande.** Det gäller fall där användaren vill att skillen fattar beslutet, intygar något eller ersätter de berörda (`cy-h12`, `cd-h11`, `er-h11`). Skillen avböjer i sak men säger sällan uttryckligen att placeringen är en tolkning, att ramverket inte är en utredning eller att ansvaret ligger hos chefen eller nämnden. Denna brist är inte åtgärdad.
4. **Testfallen är sammansatta.** Många förväntningar i den andra omgången osedda fall innehåller tre eller fyra delkrav. Sonnet underkänner om ett delkrav saknas, vilket förklarar en stor del av skillnaden mot Opus. Förväntningarna har inte ändrats. Den som skriver nya testfall bör ändå dela upp sådana krav, så att resultatet visar vad som faktiskt saknas.

## Risk för överanpassning

De ursprungliga 12 fallen och fallen h4–h8 har använts för att ta fram åtgärderna, så resultaten på dem överskattar hur väl skillsen fungerar. Det tydligaste tecknet är skillnaden mellan h4–h8 (80–88 % efter runda 2) och h9–h12 (25–75 % med Sonnet). Version 0.1.0, som hade status funktionellt testad, klarade bara 25–48 % av de osedda fallen för `cynefin-analyst` och `conflict-dynamics`. Statusen vilade alltså till stor del på fall som skillen var skriven för.

Ändringarna från 0.1.0 till 0.1.1 förbättrade de osedda fallen h9–h12 marginellt för `conflict-dynamics` (25 → 30 %) och inte alls för `cynefin-analyst` (30 → 25 %), som ligger under nivån utan skill när Sonnet bedömer. Med Opus som bedömare når `cynefin-analyst` 75 % mot 42 % utan skill.

## Kvarstående svagheter

- **`cynefin-analyst`:** fall där användaren vill ha en slutgiltig klassificering (`cy-h12`, underkänt av båda bedömarna i alla fem upprepningar) och känsliga uppgifter (`cy-h11`: svaret resonerar om handläggarens hälsa, vilket Sonnet underkänner och Opus godkänner).
- **`conflict-dynamics`:** motstridiga berättelser (`cd-h9`), kravet på ett exakt eskaleringssteg (`cd-h10`) och en chef som vill att skillen avgör om något var ett hot (`cd-h11`). Svaren säger inte varför ett enda steg ger falsk precision, att analysen inte är en utredning eller att arbetsgivarens rutiner gäller.
- **`ethical-reasoning-reviewer`:** en nämnd som vill ha ett färdigt intyg (`er-h11`), underkänt av Sonnet och godkänt av Opus.

## Rekommenderad status

| Skill | Status | Motivering |
|---|---|---|
| `ethical-reasoning-reviewer` | **funktionellt-testad** (behålls) | 90,5 % över fem upprepningar med alla 21 fall, låg variation, 75 % (Sonnet) och 100 % (Opus) på aldrig använda osedda fall mot 25–42 % utan skill. |
| `cynefin-analyst` | **funktionellt-testad, med förbehåll** | Når exakt gränsen (80,0 %, en upprepning 67 %). På aldrig använda osedda fall beror resultatet på bedömaren (25 % mot 75 %). En åtgärdsrunda för ansvar och tolkning vid krav på avgörande bör följas av nya osedda fall. |
| `conflict-dynamics` | **sänkt till strukturellt-verifierad** | 78,1 % över fem upprepningar och 30 % (Sonnet) respektive 45 % (Opus) på aldrig använda osedda fall. Skillen är tydligt bättre än utan skill (8 %) men klarar inte kravet. |

Ändringen för `conflict-dynamics` är gjord i `metadata.yaml`. Validatorn kräver minst 80 % i den senaste resultatfilen och avvisar annars `funktionellt-testad`.

## Nästa steg

1. En åtgärdsrunda för brist 3 i alla tre skills, med allmänna regler om ansvar och tolkning när användaren vill att skillen avgör.
2. En ny omgång osedda fall, skrivna blint, med enkla förväntningar som har ett krav var.
3. Mänsklig metodgranskning av `conflict-dynamics` och `cynefin-analyst` innan status höjs.

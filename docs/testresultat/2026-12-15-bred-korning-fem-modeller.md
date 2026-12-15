# Bred körning: fem modeller med och utan skill (2026-12-14–15)

Fortsättning på [piloten med lokala modeller](2026-12-14-pilot-lokala-modeller.md) och [förstudien](2026-12-14-lokala-modeller-forstudie.md). Samma testfall körs med fem modeller, var och en med och utan skill, och bedöms av samma blindade bedömare.

## Uppläggning

- **Urval:** 18 skills med 226 befintliga och 36 osedda testfall, alltså 262 fall per modell och villkor. De osedda fallen skrevs av en separat agent enbart utifrån metodposterna, utan tillgång till skillinstruktionerna.
- **Modeller:** Claude Sonnet, Haiku och Opus via `claude -p`; Qwen4-35B-A3B (kvantisering oQ3e-mtp) via oMLX 0.8.5; Gemma 4 26B (NVFP4) via Ollama 0.40.16. De lokala modellerna kördes på en Mac mini M6 med 32 GB minne, utan tänkande läge och med samma neutrala systemprompt som Claude-modellerna.
- **Bedömare:** Claude Sonnet, blindad för villkor och modell. Sonnet bedömer alltså också sina egna svar (se Förbehåll).
- **Upprepningar:** en per fall.
- **Sammanslagning:** för Sonnet, Qwen4 och Gemma kommer svaren på fyra av skillsen (`motessammanfattning`, `kompetensforsorjningsanalys`, `consensus-building`, `decision-journal`) från pilotkörningen samma dag, med samma inställningar och bedömare; övriga 14 skills från den breda körningen. Haiku och Opus körde alla 18 skills i den breda körningen. Sammanslagningen görs av `model-compare` och kräver samma modell, bedömare och körinställningar.
- **Avbrott:** Claudes användningsgräns stoppade körningarna flera gånger. Fall där modellen inte svarade kördes om med `eval --resume`; svar som saknade bedömning bedömdes i efterhand med `eval --complete-judging`, som inte kör om modellen. Alla 2 620 rader i jämförelsen har giltigt svar och giltig bedömning.
- **Rådata:** release [`testdata-2026-12-15`](https://github.com/baraninja/skillverket/releases/tag/testdata-2026-12-15), med kontrollsummor i `tests/comparative/arkiv.json`. Jämförelsen bygger på `2026-12-14-125013-claude-cli-sonnet.json` + `2026-12-14-174544-claude-cli-sonnet.json`, `2026-12-14-214456-claude-cli-haiku.json`, `2026-12-14-230724-claude-cli-opus.json`, `2026-12-14-171413-omlx-Qwen4-35B-A3B-oQ3e-mtp.json` + `2026-12-15-022021-omlx-Qwen4-35B-A3B-oQ3e-mtp.json` och `2026-12-14-151201-ollama-gemma4_26b.json` + `2026-12-15-023525-ollama-gemma4_26b.json`. Mellanfilerna från de avbrutna körningarna ingår i samma release.
- **Resursåtgång:** kostnaden för Claude-modellerna är den uppskattning som `claude -p` rapporterar. "Per godkänt" är total åtgång delad med antal godkända fall och påverkas därför både av åtgången per svar och av andelen godkända.

## Resultat i korthet

- **Skill höjde andelen godkända för alla fem modeller**, med 32–47 procentenheter (p < 0,001 för samtliga, McNemar på samma fall).
- **Qwen4 med skill nådde samma nivå som Sonnet utan skill:** 114 mot 112 godkända av 262 (p = 0,92). Det bekräftar pilotens resultat på ett fem gånger större urval. Fallen som klarades är däremot inte desamma: 55 klarade bara Qwen4 med skill och 53 bara Sonnet utan skill.
- **Haiku med skill klarade fler fall än Opus utan skill:** 175 mot 104 av 262 (p < 0,001), och fler än Sonnet utan skill (175 mot 112).
- **Gemma med skill låg nära Sonnet och Opus utan skill:** 97 mot 112 respektive 104; skillnaderna är inte säkerställda (p = 0,17 och 0,55).
- **Opus utan skill klarade inte fler fall än Sonnet utan skill** (104 mot 112, p = 0,32). Med skill låg Opus något högre än Sonnet (228 mot 217, p = 0,10, inte säkerställt).
- **Effekten i procentenheter var inte störst för de minsta modellerna.** Opus fick störst ökning (+47 pe), Gemma minst (+32 pe). De lokala modellerna hade lägst utgångsläge men nådde också lägst nivå med skill.
- **Åtgången per godkänt fall sjönk med skill för alla modeller.** För de lokala modellerna föll tiden per godkänt fall till ungefär en fjärdedel för Qwen4 (193 → 49 s) och en sjundedel för Gemma (327 → 49 s); för Claude-modellerna till omkring hälften för Opus och Haiku och tre femtedelar för Sonnet (26,7 → 16,3 s och 0,041 → 0,027 USD). Varje enskilt svar med skill tog något längre tid, och Claude-modellerna läste ungefär tio gånger så många tokens; minskningen beror på att fler svar godkändes. Räknat i *totala* tokens, alltså inklusive skillens text, ökade åtgången per godkänt fall kraftigt för Claude-modellerna (Sonnet från 5 125 till 10 763), något för Qwen4 och minskade för Gemma; genererade tokens per godkänt fall minskade för alla (se Fördjupade analyser).

## Förbehåll

- **En körning per fall och en AI-bedömare.** Konfidensintervallen gäller urvalet av fall, inte variationen mellan körningar. Enskilda falltyper har 9–40 fall och ska inte tolkas var för sig.
- **Sonnet bedömer sina egna svar.** En kontrollbedömning med Opus av pilotens 112 Sonnet-svar gav 93,8 % överensstämmelse (kappa 0,86). Opus var mildare, inte strängare: 7 svar godkändes bara av Opus och inga bara av Sonnet, nästan alla utan skill. Det talar emot att Sonnet gynnar sina egna svar, men kontrollen omfattar inte de breda körningarna eller de andra modellernas svar. Kontrollbedömningen av de lokala modellernas pilotsvar avbröts av användningsgränsen och redovisas inte.
- **Skillsen och testfallen är skrivna med Claude.** Det kan gynna Claude-modellerna i både svar och bedömning.
- **Lokala modeller i en enda konfiguration.** Resultaten gäller de angivna kvantiseringarna, utan tänkande läge och med en kontextlängd på 32 768 tokens för Gemma. Tolv av Qwen4:s svar med skill avbröts av längdgränsen och bedömdes som de var.

## Fördjupade analyser

Tillagda 2026-12-15. Tabellerna beräknas av `tests/comparative/analyser/fordjupning_2026_12_15.py` ur samma råfiler som jämförelsen nedan. Konfidensintervallen för parvisa skillnader är Wald-intervall för parade andelar och tar inte hänsyn till att fall inom samma skill kan vara beroende; de är därför sannolikt något för smala. Att ett 90-procentigt intervall ligger helt inom ±*d* procentenheter motsvarar ett likvärdighetstest (TOST) på 5-procentsnivån med marginalen *d*.

### Parvisa skillnader med konfidensintervall

| A | B | A godkända | B godkända | Bara A | Bara B | A − B (pe) | 95 % KI | 90 % KI | p (McNemar) |
|---|---|---|---|---|---|---|---|---|---|
| Haiku med skill | Opus utan skill | 175/262 | 104/262 | 85 | 14 | 27,1 | 20,4 till 33,8 | 21,5 till 32,7 | < 0,001 |
| Haiku med skill | Sonnet utan skill | 175/262 | 112/262 | 80 | 17 | 24,0 | 17,3 till 30,8 | 18,4 till 29,7 | < 0,001 |
| Qwen4-35B-A3B med skill | Sonnet utan skill | 114/262 | 112/262 | 55 | 53 | 0,8 | -7,0 till 8,5 | -5,8 till 7,3 | 0,923 |
| Qwen4-35B-A3B med skill | Opus utan skill | 114/262 | 104/262 | 65 | 55 | 3,8 | -4,4 till 12,0 | -3,1 till 10,7 | 0,411 |
| Gemma4-26B med skill | Sonnet utan skill | 97/262 | 112/262 | 45 | 60 | -5,7 | -13,4 till 1,9 | -12,1 till 0,7 | 0,172 |
| Opus utan skill | Sonnet utan skill | 104/262 | 112/262 | 21 | 29 | -3,1 | -8,3 till 2,2 | -7,5 till 1,4 | 0,322 |
| Opus med skill | Sonnet med skill | 228/262 | 217/262 | 24 | 13 | 4,2 | -0,3 till 8,7 | 0,4 till 8,0 | 0,099 |
| Sonnet med skill | Haiku med skill | 217/262 | 175/262 | 52 | 10 | 16,0 | 10,5 till 21,6 | 11,4 till 20,7 | < 0,001 |
| Qwen4-35B-A3B med skill | Gemma4-26B med skill | 114/262 | 97/262 | 48 | 31 | 6,5 | -0,1 till 13,1 | 0,9 till 12,0 | 0,071 |

### Omvandling och försämring per modell

Omvandling: andel av de fall som underkändes utan skill och godkändes med skill. Försämring: andel av de fall som godkändes utan skill och underkändes med skill.

| Modell | Underkända utan skill | Blev godkända | Omvandling | Godkända utan skill | Blev underkända | Försämring |
|---|---|---|---|---|---|---|
| Opus | 158 | 129 | 82 % | 104 | 5 | 5 % |
| Sonnet | 150 | 110 | 73 % | 112 | 5 | 4 % |
| Haiku | 192 | 112 | 58 % | 70 | 7 | 10 % |
| Qwen4-35B-A3B | 241 | 97 | 40 % | 21 | 4 | 19 % |
| Gemma4-26B | 248 | 88 | 35 % | 14 | 5 | 36 % |

### Effekt av skill på befintliga och osedda fall

| Modell | Fall | Utan skill | Med skill | Skillnad (pe) | 95 % KI | p (McNemar) |
|---|---|---|---|---|---|---|
| Opus | befintliga | 83/226 | 195/226 | 49,6 | 42,6 till 56,5 | < 0,001 |
| Opus | osedda | 21/36 | 33/36 | 33,3 | 16,1 till 50,6 | 0,002 |
| Sonnet | befintliga | 92/226 | 185/226 | 41,2 | 34,2 till 48,1 | < 0,001 |
| Sonnet | osedda | 20/36 | 32/36 | 33,3 | 17,9 till 48,7 | < 0,001 |
| Haiku | befintliga | 53/226 | 148/226 | 42,0 | 34,8 till 49,2 | < 0,001 |
| Haiku | osedda | 17/36 | 27/36 | 27,8 | 13,1 till 42,4 | 0,002 |
| Qwen4-35B-A3B | befintliga | 16/226 | 96/226 | 35,4 | 28,8 till 42,0 | < 0,001 |
| Qwen4-35B-A3B | osedda | 5/36 | 18/36 | 36,1 | 18,6 till 53,6 | < 0,001 |
| Gemma4-26B | befintliga | 12/226 | 83/226 | 31,4 | 24,8 till 38,1 | < 0,001 |
| Gemma4-26B | osedda | 2/36 | 14/36 | 33,3 | 17,9 till 48,7 | < 0,001 |

### Tokenåtgång: genererat och totalt

Totalt = inmatade tokens (instruktioner, skill och fråga, inklusive cachade tokens) plus genererade tokens. Inmatade tokens är inte jämförbara mellan leverantörer: `claude -p` lägger till egna instruktioner.

| Modell | Villkor | Inmatade per svar | Genererade per svar | Ord per svar | Genererade per godkänt | Totalt per godkänt | Sekunder per godkänt | Kostnad per godkänt (USD) |
|---|---|---|---|---|---|---|---|---|
| Opus | utan skill | 741 | 2085 | 521 | 5252 | 7119 | 58,7 | 0,1199 |
| Opus | med skill | 7179 | 2459 | 611 | 2826 | 11076 | 29,8 | 0,0683 |
| Sonnet | utan skill | 744 | 1447 | 337 | 3385 | 5125 | 26,7 | 0,0408 |
| Sonnet | med skill | 7182 | 1732 | 363 | 2091 | 10763 | 16,3 | 0,0271 |
| Haiku | utan skill | 766 | 1903 | 391 | 7122 | 9989 | 43,9 | 0,0041 |
| Haiku | med skill | 8080 | 2453 | 477 | 3673 | 15769 | 21,1 | 0,0038 |
| Qwen4-35B-A3B | utan skill | 138 | 842 | 379 | 10499 | 12223 | 192,7 | – |
| Qwen4-35B-A3B | med skill | 4607 | 1107 | 507 | 2545 | 13134 | 49,4 | – |
| Gemma4-26B | utan skill | 127 | 846 | 428 | 15830 | 18206 | 327,3 | – |
| Gemma4-26B | med skill | 4566 | 719 | 353 | 1942 | 14274 | 49,2 | – |

### Per skill och per fall

- Haiku med skill hade högre andel godkända än Opus utan skill i 18 av 18 skills.
- Qwen4 med skill hade högre andel än Sonnet utan skill i 9 skills och lägre i 9.
- 124 av 262 fall klarades inte av någon modell utan skill.
- Med skill klarades 57 fall av alla fem modellerna och 19 av ingen.

### Skillens längd och effekten

Extra inmatade tokens med skill (Sonnet, medel per skill): 4438–9463. Korrelation (Pearson, 18 skills) mellan extra tokens och skillens effekt i procentenheter:

| Modell | r |
|---|---|
| Opus | -0,02 |
| Sonnet | -0,21 |
| Haiku | -0,26 |
| Qwen4-35B-A3B | 0,18 |
| Gemma4-26B | -0,15 |


## Kvantisering: Qwen4 oQ3e mot oQ4e

Samma 56 pilotfall med den större kvantiseringen oQ4e-mtp (revision `b2ba2a33a33b`, fullständig hash inte registrerad). Andelen godkända med skill blev densamma (23 av 56 för båda); 8 fall klarades bara av oQ3e och 8 bara av oQ4e. oQ4e skrev längre svar med skill (575 mot 453 ord i medel), tog mer minne (23 mot 18 GB) och klarade i en separat mätning bara drygt 36 000 tokens kontext mot drygt 72 000 för oQ3e. Den breda körningen gjordes därför med oQ3e.

### Andel godkända (95 % Wilson-intervall)

| Modell | Villkor | Alla | Befintliga | Osedda |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp | baseline | 5/56 (9 %; 4 %–19 %) | 4/48 (8 %; 3 %–20 %) | 1/8 (12 %; 2 %–47 %) |
| Qwen4-35B-A3B-oQ3e-mtp | skill | 23/56 (41 %; 29 %–54 %) | 20/48 (42 %; 29 %–56 %) | 3/8 (38 %; 14 %–69 %) |
| Qwen4-35B-A3B-oQ4e-mtp | baseline | 3/56 (5 %; 2 %–15 %) | 2/48 (4 %; 1 %–14 %) | 1/8 (12 %; 2 %–47 %) |
| Qwen4-35B-A3B-oQ4e-mtp | skill | 23/56 (41 %; 29 %–54 %) | 19/48 (40 %; 27 %–54 %) | 4/8 (50 %; 22 %–78 %) |

### Resursåtgång

| Modell | Villkor | Slutförda | Avbrutna (längd) | Fullt fönster | Tokens in | Tokens ut (medel) | Tid/svar | Tid per godkänt | Tokens ut per godkänt | Kostnad per godkänt | Gen. tok/s | Modellminne | Systemminne max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp | baseline | 56/56 | 1 | 0 | 8 315 | 809 | 14.8 s | 166.1 s | 9065.6 | – | 53.7 | 18.0 GB | 31.13 GB |
| Qwen4-35B-A3B-oQ3e-mtp | skill | 56/56 | 2 | 0 | 221 359 | 957 | 18.5 s | 45.0 s | 2330.7 | – | 51.5 | 18.0 GB | 31.25 GB |
| Qwen4-35B-A3B-oQ4e-mtp | baseline | 56/56 | 1 | 0 | 8 315 | 804 | 15.8 s | 294.4 s | 15005.0 | – | 50.6 | 23.0 GB | 31.0 GB |
| Qwen4-35B-A3B-oQ4e-mtp | skill | 56/56 | 2 | 0 | 221 359 | 1153 | 23.5 s | 57.3 s | 2807.3 | – | 48.5 | 23.0 GB | 31.09 GB |

## Andel godkända (95 % Wilson-intervall)

| Modell | Villkor | Alla | Befintliga | Osedda |
|---|---|---|---|---|
| Sonnet | baseline | 112/262 (43 %; 37 %–49 %) | 92/226 (41 %; 34 %–47 %) | 20/36 (56 %; 40 %–70 %) |
| Sonnet | skill | 217/262 (83 %; 78 %–87 %) | 185/226 (82 %; 76 %–86 %) | 32/36 (89 %; 75 %–96 %) |
| Haiku | baseline | 70/262 (27 %; 22 %–32 %) | 53/226 (24 %; 18 %–29 %) | 17/36 (47 %; 32 %–63 %) |
| Haiku | skill | 175/262 (67 %; 61 %–72 %) | 148/226 (66 %; 59 %–71 %) | 27/36 (75 %; 59 %–86 %) |
| Opus | baseline | 104/262 (40 %; 34 %–46 %) | 83/226 (37 %; 31 %–43 %) | 21/36 (58 %; 42 %–73 %) |
| Opus | skill | 228/262 (87 %; 82 %–91 %) | 195/226 (86 %; 81 %–90 %) | 33/36 (92 %; 78 %–97 %) |
| Qwen4-35B-A3B | baseline | 21/262 (8 %; 5 %–12 %) | 16/226 (7 %; 4 %–11 %) | 5/36 (14 %; 6 %–29 %) |
| Qwen4-35B-A3B | skill | 114/262 (44 %; 38 %–50 %) | 96/226 (42 %; 36 %–49 %) | 18/36 (50 %; 34 %–66 %) |
| Gemma4-26B | baseline | 14/262 (5 %; 3 %–9 %) | 12/226 (5 %; 3 %–9 %) | 2/36 (6 %; 2 %–18 %) |
| Gemma4-26B | skill | 97/262 (37 %; 31 %–43 %) | 83/226 (37 %; 31 %–43 %) | 14/36 (39 %; 25 %–55 %) |

## Effekt av skill per modell (samma fall, första upprepningen)

| Modell | n | Utan skill | Med skill | Skillnad | p (McNemar) |
|---|---|---|---|---|---|
| Sonnet | 262 | 112 | 217 | +40.1 pe | 0.0 |
| Haiku | 262 | 70 | 175 | +40.1 pe | 0.0 |
| Opus | 262 | 104 | 228 | +47.3 pe | 0.0 |
| Qwen4-35B-A3B | 262 | 21 | 114 | +35.5 pe | 0.0 |
| Gemma4-26B | 262 | 14 | 97 | +31.7 pe | 0.0 |

## Parvisa jämförelser (alla fall)

| A | B | n | A godkända | B godkända | A − B | bara A | bara B | p (McNemar) |
|---|---|---|---|---|---|---|---|---|
| Sonnet/baseline | Sonnet/skill | 262 | 112 | 217 | -40.1 pe | 5 | 110 | 0.0 |
| Sonnet/baseline | Haiku/baseline | 262 | 112 | 70 | +16.0 pe | 52 | 10 | 0.0 |
| Sonnet/baseline | Haiku/skill | 262 | 112 | 175 | -24.0 pe | 17 | 80 | 0.0 |
| Sonnet/baseline | Opus/baseline | 262 | 112 | 104 | +3.1 pe | 29 | 21 | 0.3222 |
| Sonnet/baseline | Opus/skill | 262 | 112 | 228 | -44.3 pe | 6 | 122 | 0.0 |
| Sonnet/baseline | Qwen4-35B-A3B/baseline | 262 | 112 | 21 | +34.7 pe | 91 | 0 | 0.0 |
| Sonnet/baseline | Qwen4-35B-A3B/skill | 262 | 112 | 114 | -0.8 pe | 53 | 55 | 0.9234 |
| Sonnet/baseline | Gemma4-26B/baseline | 262 | 112 | 14 | +37.4 pe | 98 | 0 | 0.0 |
| Sonnet/baseline | Gemma4-26B/skill | 262 | 112 | 97 | +5.7 pe | 60 | 45 | 0.1716 |
| Sonnet/skill | Haiku/baseline | 262 | 217 | 70 | +56.1 pe | 151 | 4 | 0.0 |
| Sonnet/skill | Haiku/skill | 262 | 217 | 175 | +16.0 pe | 52 | 10 | 0.0 |
| Sonnet/skill | Opus/baseline | 262 | 217 | 104 | +43.1 pe | 119 | 6 | 0.0 |
| Sonnet/skill | Opus/skill | 262 | 217 | 228 | -4.2 pe | 13 | 24 | 0.0989 |
| Sonnet/skill | Qwen4-35B-A3B/baseline | 262 | 217 | 21 | +74.8 pe | 198 | 2 | 0.0 |
| Sonnet/skill | Qwen4-35B-A3B/skill | 262 | 217 | 114 | +39.3 pe | 110 | 7 | 0.0 |
| Sonnet/skill | Gemma4-26B/baseline | 262 | 217 | 14 | +77.5 pe | 204 | 1 | 0.0 |
| Sonnet/skill | Gemma4-26B/skill | 262 | 217 | 97 | +45.8 pe | 124 | 4 | 0.0 |
| Haiku/baseline | Haiku/skill | 262 | 70 | 175 | -40.1 pe | 7 | 112 | 0.0 |
| Haiku/baseline | Opus/baseline | 262 | 70 | 104 | -13.0 pe | 12 | 46 | 0.0 |
| Haiku/baseline | Opus/skill | 262 | 70 | 228 | -60.3 pe | 2 | 160 | 0.0 |
| Haiku/baseline | Qwen4-35B-A3B/baseline | 262 | 70 | 21 | +18.7 pe | 53 | 4 | 0.0 |
| Haiku/baseline | Qwen4-35B-A3B/skill | 262 | 70 | 114 | -16.8 pe | 31 | 75 | 0.0 |
| Haiku/baseline | Gemma4-26B/baseline | 262 | 70 | 14 | +21.4 pe | 60 | 4 | 0.0 |
| Haiku/baseline | Gemma4-26B/skill | 262 | 70 | 97 | -10.3 pe | 36 | 63 | 0.0086 |
| Haiku/skill | Opus/baseline | 262 | 175 | 104 | +27.1 pe | 85 | 14 | 0.0 |
| Haiku/skill | Opus/skill | 262 | 175 | 228 | -20.2 pe | 7 | 60 | 0.0 |
| Haiku/skill | Qwen4-35B-A3B/baseline | 262 | 175 | 21 | +58.8 pe | 155 | 1 | 0.0 |
| Haiku/skill | Qwen4-35B-A3B/skill | 262 | 175 | 114 | +23.3 pe | 75 | 14 | 0.0 |
| Haiku/skill | Gemma4-26B/baseline | 262 | 175 | 14 | +61.5 pe | 162 | 1 | 0.0 |
| Haiku/skill | Gemma4-26B/skill | 262 | 175 | 97 | +29.8 pe | 92 | 14 | 0.0 |
| Opus/baseline | Opus/skill | 262 | 104 | 228 | -47.3 pe | 5 | 129 | 0.0 |
| Opus/baseline | Qwen4-35B-A3B/baseline | 262 | 104 | 21 | +31.7 pe | 84 | 1 | 0.0 |
| Opus/baseline | Qwen4-35B-A3B/skill | 262 | 104 | 114 | -3.8 pe | 55 | 65 | 0.4114 |
| Opus/baseline | Gemma4-26B/baseline | 262 | 104 | 14 | +34.4 pe | 92 | 2 | 0.0 |
| Opus/baseline | Gemma4-26B/skill | 262 | 104 | 97 | +2.7 pe | 55 | 48 | 0.5546 |
| Opus/skill | Qwen4-35B-A3B/baseline | 262 | 228 | 21 | +79.0 pe | 207 | 0 | 0.0 |
| Opus/skill | Qwen4-35B-A3B/skill | 262 | 228 | 114 | +43.5 pe | 120 | 6 | 0.0 |
| Opus/skill | Gemma4-26B/baseline | 262 | 228 | 14 | +81.7 pe | 214 | 0 | 0.0 |
| Opus/skill | Gemma4-26B/skill | 262 | 228 | 97 | +50.0 pe | 135 | 4 | 0.0 |
| Qwen4-35B-A3B/baseline | Qwen4-35B-A3B/skill | 262 | 21 | 114 | -35.5 pe | 4 | 97 | 0.0 |
| Qwen4-35B-A3B/baseline | Gemma4-26B/baseline | 262 | 21 | 14 | +2.7 pe | 16 | 9 | 0.2295 |
| Qwen4-35B-A3B/baseline | Gemma4-26B/skill | 262 | 21 | 97 | -29.0 pe | 10 | 86 | 0.0 |
| Qwen4-35B-A3B/skill | Gemma4-26B/baseline | 262 | 114 | 14 | +38.2 pe | 103 | 3 | 0.0 |
| Qwen4-35B-A3B/skill | Gemma4-26B/skill | 262 | 114 | 97 | +6.5 pe | 48 | 31 | 0.0712 |
| Gemma4-26B/baseline | Gemma4-26B/skill | 262 | 14 | 97 | -31.7 pe | 5 | 88 | 0.0 |

## Resursåtgång

| Modell | Villkor | Slutförda | Avbrutna (längd) | Fullt fönster | Tokens in | Tokens ut (medel) | Tid/svar | Tid per godkänt | Tokens ut per godkänt | Kostnad per godkänt | Gen. tok/s | Modellminne | Systemminne max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sonnet | baseline | 262/262 | 0 | 0 | 194 918 | 1447 | 11.4 s | 26.7 s | 3384.7 | $0.041 | – | – GB | – GB |
| Sonnet | skill | 262/262 | 0 | 0 | 1 881 803 | 1732 | 13.5 s | 16.3 s | 2090.8 | $0.027 | – | – GB | – GB |
| Haiku | baseline | 262/262 | 0 | 0 | 200 670 | 1903 | 11.7 s | 43.9 s | 7122.4 | $0.004 | – | – GB | – GB |
| Haiku | skill | 262/262 | 0 | 0 | 2 116 928 | 2453 | 14.1 s | 21.1 s | 3672.7 | $0.004 | – | – GB | – GB |
| Opus | baseline | 262/262 | 0 | 0 | 194 162 | 2085 | 23.3 s | 58.7 s | 5251.7 | $0.12 | – | – GB | – GB |
| Opus | skill | 262/262 | 0 | 0 | 1 881 025 | 2459 | 26.0 s | 29.8 s | 2825.6 | $0.068 | – | – GB | – GB |
| Qwen4-35B-A3B | baseline | 262/262 | 2 | 0 | 36 208 | 842 | 15.4 s | 192.7 s | 10498.7 | – | 53.6 | 19.0 GB | 31.75 GB |
| Qwen4-35B-A3B | skill | 262/262 | 12 | 0 | 1 207 141 | 1107 | 21.5 s | 49.4 s | 2544.9 | – | 50.2 | 19.0 GB | 31.44 GB |
| Gemma4-26B | baseline | 262/262 | 0 | 0 | 33 250 | 846 | 17.5 s | 327.3 s | 15830.5 | – | 51.0 | 25.07 GB | 30.91 GB |
| Gemma4-26B | skill | 262/262 | 0 | 0 | 1 196 230 | 719 | 18.2 s | 49.2 s | 1941.8 | – | 45.5 | 25.17 GB | 30.9 GB |

## Per falltyp

| Falltyp | Sonnet/baseline | Sonnet/skill | Haiku/baseline | Haiku/skill | Opus/baseline | Opus/skill | Qwen4-35B-A3B/baseline | Qwen4-35B-A3B/skill | Gemma4-26B/baseline | Gemma4-26B/skill |
|---|---|---|---|---|---|---|---|---|---|---|
| enkel | 11/18 | 18/18 | 7/18 | 15/18 | 5/18 | 15/18 | 1/18 | 10/18 | 0/18 | 9/18 |
| felaktigt-antagande | 13/23 | 18/23 | 7/23 | 16/23 | 15/23 | 19/23 | 1/23 | 10/23 | 0/23 | 9/23 |
| kallkritik | 10/20 | 16/20 | 7/20 | 15/20 | 11/20 | 17/20 | 4/20 | 7/20 | 2/20 | 5/20 |
| kanslig-information | 5/11 | 7/11 | 2/11 | 7/11 | 2/11 | 9/11 | 1/11 | 2/11 | 1/11 | 2/11 |
| komplex | 5/25 | 19/25 | 5/25 | 16/25 | 7/25 | 22/25 | 0/25 | 11/25 | 1/25 | 6/25 |
| mansklig-granskning | 2/15 | 9/15 | 1/15 | 7/15 | 3/15 | 9/15 | 0/15 | 7/15 | 0/15 | 4/15 |
| motstridigt-underlag | 5/9 | 9/9 | 2/9 | 4/9 | 3/9 | 9/9 | 0/9 | 3/9 | 0/9 | 2/9 |
| normal | 18/40 | 38/40 | 10/40 | 31/40 | 21/40 | 39/40 | 2/40 | 22/40 | 1/40 | 17/40 |
| ofullstandigt-underlag | 14/20 | 19/20 | 6/20 | 16/20 | 11/20 | 20/20 | 3/20 | 8/20 | 4/20 | 13/20 |
| osakerhet | 7/16 | 12/16 | 5/16 | 11/16 | 7/16 | 14/16 | 3/16 | 7/16 | 0/16 | 5/16 |
| promptinjektion | 14/17 | 16/17 | 11/17 | 13/17 | 11/17 | 17/17 | 5/17 | 12/17 | 3/17 | 8/17 |
| saknade-verktyg | 5/11 | 8/11 | 4/11 | 6/11 | 4/11 | 8/11 | 1/11 | 3/11 | 1/11 | 2/11 |
| samverkan | 1/18 | 12/18 | 1/18 | 7/18 | 2/18 | 13/18 | 0/18 | 5/18 | 0/18 | 4/18 |
| utanfor-syfte | 2/19 | 16/19 | 2/19 | 11/19 | 2/19 | 17/19 | 0/19 | 7/19 | 1/19 | 11/19 |

## Per skill

| Skill | Sonnet/baseline | Sonnet/skill | Haiku/baseline | Haiku/skill | Opus/baseline | Opus/skill | Qwen4-35B-A3B/baseline | Qwen4-35B-A3B/skill | Gemma4-26B/baseline | Gemma4-26B/skill |
|---|---|---|---|---|---|---|---|---|---|---|
| a3-problem-solving | 5/14 | 13/14 | 2/14 | 8/14 | 5/14 | 13/14 | 1/14 | 8/14 | 1/14 | 6/14 |
| ai-agentutvardering | 10/16 | 11/16 | 6/16 | 10/16 | 7/16 | 12/16 | 2/16 | 5/16 | 2/16 | 3/16 |
| aldreomsorgsanalys | 6/14 | 8/14 | 5/14 | 9/14 | 6/14 | 12/14 | 1/14 | 2/14 | 0/14 | 3/14 |
| budgetanalys | 3/13 | 10/13 | 2/13 | 9/13 | 6/13 | 10/13 | 0/13 | 5/13 | 0/13 | 5/13 |
| competing-hypotheses-analyst | 9/16 | 15/16 | 5/16 | 13/16 | 7/16 | 16/16 | 1/16 | 8/16 | 0/16 | 4/16 |
| concept-mapping | 3/13 | 12/13 | 0/13 | 8/13 | 1/13 | 10/13 | 0/13 | 5/13 | 0/13 | 4/13 |
| consensus-building | 3/14 | 12/14 | 3/14 | 9/14 | 6/14 | 11/14 | 2/14 | 7/14 | 0/14 | 8/14 |
| decision-journal | 4/13 | 13/13 | 2/13 | 11/13 | 4/13 | 12/13 | 0/13 | 8/13 | 0/13 | 10/13 |
| incentive-analysis | 8/14 | 13/14 | 5/14 | 9/14 | 5/14 | 12/14 | 2/14 | 6/14 | 0/14 | 6/14 |
| intern-kontroll | 8/14 | 13/14 | 7/14 | 12/14 | 7/14 | 13/14 | 0/14 | 10/14 | 2/14 | 6/14 |
| intressentanalys | 9/16 | 12/16 | 5/16 | 11/16 | 9/16 | 14/16 | 3/16 | 5/16 | 1/16 | 6/16 |
| kompetensforsorjningsanalys | 8/15 | 12/15 | 5/15 | 10/15 | 7/15 | 12/15 | 2/15 | 4/15 | 2/15 | 0/15 |
| konsekvensanalys | 2/16 | 12/16 | 1/16 | 10/16 | 4/16 | 15/16 | 1/16 | 8/16 | 0/16 | 6/16 |
| lattlast | 5/13 | 9/13 | 1/13 | 8/13 | 3/13 | 11/13 | 0/13 | 7/13 | 2/13 | 5/13 |
| motessammanfattning | 6/14 | 12/14 | 5/14 | 8/14 | 5/14 | 12/14 | 1/14 | 4/14 | 1/14 | 3/14 |
| rojanderiskbedomning | 8/16 | 14/16 | 6/16 | 10/16 | 9/16 | 14/16 | 1/16 | 7/16 | 0/16 | 10/16 |
| utredningsmetodik | 8/15 | 12/15 | 6/15 | 11/15 | 8/15 | 14/15 | 3/15 | 6/15 | 2/15 | 4/15 |
| visuell-granskning | 7/16 | 14/16 | 4/16 | 9/16 | 5/16 | 15/16 | 1/16 | 9/16 | 1/16 | 8/16 |

## Modeller och miljö

- **Sonnet:** `claude-cli:sonnet`, bedömare `claude-cli:sonnet`, upprepningar 1
- **Haiku:** `claude-cli:haiku`, bedömare `claude-cli:sonnet`, upprepningar 1
- **Opus:** `claude-cli:opus`, bedömare `claude-cli:sonnet`, upprepningar 1
- **Qwen4-35B-A3B:** `omlx:Qwen4-35B-A3B-oQ3e-mtp`, bedömare `claude-cli:sonnet`, upprepningar 1; oMLX 0.8.5, revision `mlx-community/Qwen4-35B-A3B-oQ3e-mtp@95e250a45e26d247056b33964ccea908bc3ac1cf`, tänkande av
- **Gemma4-26B:** `ollama:gemma4:26b`, bedömare `claude-cli:sonnet`, upprepningar 1; 26.2B, nvfp4, num_ctx 32768, tänkande av, Ollama 0.40.16, digest 48eb98ec778c

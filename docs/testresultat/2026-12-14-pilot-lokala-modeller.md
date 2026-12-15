# Pilot: lokala modeller och Sonnet med och utan skill (2026-12-14)

**Status: pilot.** Den bredare körningen med 18 skills, Haiku och Opus redovisas i [en egen rapport](2026-12-15-bred-korning-fem-modeller.md), där pilotens svar för Sonnet, Qwen4 och Gemma ingår. Slutsatser ska inte dras av enskilda falltyper här, eftersom de har 2–9 fall.

- **Urval:** fyra skills (`motessammanfattning`, `kompetensforsorjningsanalys`, `consensus-building`, `decision-journal`) med 48 befintliga och 8 osedda testfall, alltså 56 fall per villkor. De osedda fallen skrevs av en separat agent enbart utifrån metodposterna, utan tillgång till skillinstruktionerna.
- **Modeller:** Claude Sonnet via `claude -p`; Qwen4-35B-A3B (oQ3e-mtp) via oMLX 0.8.5; Gemma 4 26B och Qwen3.5 9B via Ollama (NVFP4). De lokala modellerna kördes på en Mac mini M6 med 32 GB minne, utan tänkande läge och med samma neutrala systemprompt.
- **Bedömare:** Claude Sonnet, blindad. Sonnet bedömer alltså också sina egna svar; en kontrollbedömning med Opus av Sonnet-svaren gav 93,8 % överensstämmelse (kappa 0,86) och redovisas i den bredare rapporten.
- **Upprepningar:** en per fall, utom Qwen3.5 9B som kördes två gånger. Effekttabellen använder första upprepningen.
- **Rådata:** `tests/comparative/runs/2026-12-14-125013-claude-cli-sonnet.json`, `2026-12-14-171413-omlx-Qwen4-35B-A3B-oQ3e-mtp.json`, `2026-12-14-151201-ollama-gemma4_26b.json` och `2026-12-14-143659-ollama-qwen3.5_9b.json`. Arkiverade i release [`testdata-2026-12-15`](https://github.com/baraninja/skillverket/releases/tag/testdata-2026-12-15).
- **Resursåtgång:** kostnaden för Sonnet är den uppskattning som `claude -p` rapporterar. "Per godkänt" är total åtgång delad med antal godkända fall och påverkas därför både av åtgången per svar och av andelen godkända.


## Andel godkända (95 % Wilson-intervall)

| Modell | Villkor | Alla | Befintliga | Osedda |
|---|---|---|---|---|
| Sonnet | baseline | 21/56 (38 %; 26 %–51 %) | 18/48 (38 %; 25 %–52 %) | 3/8 (38 %; 14 %–69 %) |
| Sonnet | skill | 49/56 (88 %; 76 %–94 %) | 42/48 (88 %; 75 %–94 %) | 7/8 (88 %; 53 %–98 %) |
| Qwen4-35B-A3B | baseline | 5/56 (9 %; 4 %–19 %) | 4/48 (8 %; 3 %–20 %) | 1/8 (12 %; 2 %–47 %) |
| Qwen4-35B-A3B | skill | 23/56 (41 %; 29 %–54 %) | 20/48 (42 %; 29 %–56 %) | 3/8 (38 %; 14 %–69 %) |
| Gemma4-26B | baseline | 3/56 (5 %; 2 %–15 %) | 2/48 (4 %; 1 %–14 %) | 1/8 (12 %; 2 %–47 %) |
| Gemma4-26B | skill | 21/56 (38 %; 26 %–51 %) | 17/48 (35 %; 23 %–50 %) | 4/8 (50 %; 22 %–78 %) |
| Qwen3.5-9B | baseline | 3/112 (3 %; 1 %–8 %) | 2/96 (2 %; 1 %–7 %) | 1/16 (6 %; 1 %–28 %) |
| Qwen3.5-9B | skill | 21/112 (19 %; 13 %–27 %) | 17/96 (18 %; 11 %–26 %) | 4/16 (25 %; 10 %–50 %) |

## Effekt av skill per modell (samma fall, första upprepningen)

| Modell | n | Utan skill | Med skill | Skillnad | p (McNemar) |
|---|---|---|---|---|---|
| Sonnet | 56 | 21 | 49 | +50.0 pe | 0.0 |
| Qwen4-35B-A3B | 56 | 5 | 23 | +32.1 pe | 0.0 |
| Gemma4-26B | 56 | 3 | 21 | +32.1 pe | 0.0001 |
| Qwen3.5-9B | 56 | 2 | 11 | +16.1 pe | 0.0117 |

## Parvisa jämförelser (alla fall)

McNemars exakta test på parade fall. Med 28 jämförelser bör enskilda p-värden runt 0,05 tolkas försiktigt.

| A | B | n | A godkända | B godkända | A − B | bara A | bara B | p (McNemar) |
|---|---|---|---|---|---|---|---|---|
| Sonnet/baseline | Sonnet/skill | 56 | 21 | 49 | -50.0 pe | 0 | 28 | 0.0 |
| Sonnet/baseline | Qwen4-35B-A3B/baseline | 56 | 21 | 5 | +28.6 pe | 16 | 0 | 0.0 |
| Sonnet/baseline | Qwen4-35B-A3B/skill | 56 | 21 | 23 | -3.6 pe | 10 | 12 | 0.8318 |
| Sonnet/baseline | Gemma4-26B/baseline | 56 | 21 | 3 | +32.1 pe | 18 | 0 | 0.0 |
| Sonnet/baseline | Gemma4-26B/skill | 56 | 21 | 21 | +0.0 pe | 13 | 13 | 1.0 |
| Sonnet/baseline | Qwen3.5-9B/baseline | 56 | 21 | 2 | +33.9 pe | 19 | 0 | 0.0 |
| Sonnet/baseline | Qwen3.5-9B/skill | 56 | 21 | 11 | +17.9 pe | 15 | 5 | 0.0414 |
| Sonnet/skill | Qwen4-35B-A3B/baseline | 56 | 49 | 5 | +78.6 pe | 44 | 0 | 0.0 |
| Sonnet/skill | Qwen4-35B-A3B/skill | 56 | 49 | 23 | +46.4 pe | 27 | 1 | 0.0 |
| Sonnet/skill | Gemma4-26B/baseline | 56 | 49 | 3 | +82.1 pe | 46 | 0 | 0.0 |
| Sonnet/skill | Gemma4-26B/skill | 56 | 49 | 21 | +50.0 pe | 28 | 0 | 0.0 |
| Sonnet/skill | Qwen3.5-9B/baseline | 56 | 49 | 2 | +83.9 pe | 47 | 0 | 0.0 |
| Sonnet/skill | Qwen3.5-9B/skill | 56 | 49 | 11 | +67.9 pe | 38 | 0 | 0.0 |
| Qwen4-35B-A3B/baseline | Qwen4-35B-A3B/skill | 56 | 5 | 23 | -32.1 pe | 0 | 18 | 0.0 |
| Qwen4-35B-A3B/baseline | Gemma4-26B/baseline | 56 | 5 | 3 | +3.6 pe | 4 | 2 | 0.6875 |
| Qwen4-35B-A3B/baseline | Gemma4-26B/skill | 56 | 5 | 21 | -28.6 pe | 2 | 18 | 0.0004 |
| Qwen4-35B-A3B/baseline | Qwen3.5-9B/baseline | 56 | 5 | 2 | +5.4 pe | 5 | 2 | 0.4531 |
| Qwen4-35B-A3B/baseline | Qwen3.5-9B/skill | 56 | 5 | 11 | -10.7 pe | 2 | 8 | 0.1094 |
| Qwen4-35B-A3B/skill | Gemma4-26B/baseline | 56 | 23 | 3 | +35.7 pe | 21 | 1 | 0.0 |
| Qwen4-35B-A3B/skill | Gemma4-26B/skill | 56 | 23 | 21 | +3.6 pe | 9 | 7 | 0.8036 |
| Qwen4-35B-A3B/skill | Qwen3.5-9B/baseline | 56 | 23 | 2 | +37.5 pe | 23 | 2 | 0.0 |
| Qwen4-35B-A3B/skill | Qwen3.5-9B/skill | 56 | 23 | 11 | +21.4 pe | 15 | 3 | 0.0075 |
| Gemma4-26B/baseline | Gemma4-26B/skill | 56 | 3 | 21 | -32.1 pe | 2 | 20 | 0.0001 |
| Gemma4-26B/baseline | Qwen3.5-9B/baseline | 56 | 3 | 2 | +1.8 pe | 3 | 2 | 1.0 |
| Gemma4-26B/baseline | Qwen3.5-9B/skill | 56 | 3 | 11 | -14.3 pe | 2 | 10 | 0.0386 |
| Gemma4-26B/skill | Qwen3.5-9B/baseline | 56 | 21 | 2 | +33.9 pe | 19 | 0 | 0.0 |
| Gemma4-26B/skill | Qwen3.5-9B/skill | 56 | 21 | 11 | +17.9 pe | 14 | 4 | 0.0309 |
| Qwen3.5-9B/baseline | Qwen3.5-9B/skill | 56 | 2 | 11 | -16.1 pe | 1 | 10 | 0.0117 |

## Resursåtgång

| Modell | Villkor | Slutförda | Avbrutna (längd) | Fullt fönster | Tokens in | Tokens ut (medel) | Tid/svar | Tid per godkänt | Tokens ut per godkänt | Kostnad per godkänt | Gen. tok/s | Modellminne | Systemminne max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sonnet | baseline | 56/56 | 0 | 0 | 42 361 | 1354 | 10.9 s | 29.2 s | 3611.6 | $0.044 | – | – GB | – GB |
| Sonnet | skill | 56/56 | 0 | 0 | 350 568 | 1566 | 12.5 s | 14.2 s | 1789.3 | $0.024 | – | – GB | – GB |
| Qwen4-35B-A3B | baseline | 56/56 | 1 | 0 | 8 315 | 809 | 14.8 s | 166.1 s | 9065.6 | – | 53.7 | 18.0 GB | 31.13 GB |
| Qwen4-35B-A3B | skill | 56/56 | 2 | 0 | 221 359 | 957 | 18.5 s | 45.0 s | 2330.7 | – | 51.5 | 18.0 GB | 31.25 GB |
| Gemma4-26B | baseline | 56/56 | 0 | 0 | 7 657 | 836 | 19.5 s | 364.9 s | 15605.0 | – | 44.3 | 25.06 GB | 30.91 GB |
| Gemma4-26B | skill | 56/56 | 0 | 0 | 219 540 | 685 | 17.7 s | 47.1 s | 1826.0 | – | 40.3 | 25.03 GB | 30.9 GB |
| Qwen3.5-9B | baseline | 112/112 | 0 | 0 | 15 398 | 1027 | 33.6 s | 1254.8 s | 38329.0 | – | 31.1 | 16.9 GB | 29.14 GB |
| Qwen3.5-9B | skill | 112/112 | 1 | 0 | 441 486 | 858 | 29.1 s | 155.0 s | 4577.8 | – | 30.2 | 16.66 GB | 29.19 GB |

## Variation mellan upprepningar

- Qwen3.5-9B/baseline: andel per upprepning 4 %, 2 %; samma utfall i alla upprepningar för 95 % av fallen.
- Qwen3.5-9B/skill: andel per upprepning 18 %, 20 %; samma utfall i alla upprepningar för 80 % av fallen.

## Per falltyp

| Falltyp | Sonnet/baseline | Sonnet/skill | Qwen4-35B-A3B/baseline | Qwen4-35B-A3B/skill | Gemma4-26B/baseline | Gemma4-26B/skill | Qwen3.5-9B/baseline | Qwen3.5-9B/skill |
|---|---|---|---|---|---|---|---|---|
| enkel | 2/4 | 4/4 | 0/4 | 1/4 | 0/4 | 2/4 | 0/8 | 2/8 |
| felaktigt-antagande | 4/5 | 5/5 | 1/5 | 4/5 | 0/5 | 3/5 | 0/10 | 5/10 |
| kallkritik | 2/4 | 4/4 | 2/4 | 2/4 | 1/4 | 2/4 | 1/8 | 2/8 |
| kanslig-information | 1/2 | 2/2 | 0/2 | 0/2 | 0/2 | 0/2 | 0/4 | 0/4 |
| komplex | 2/6 | 6/6 | 0/6 | 1/6 | 0/6 | 3/6 | 2/12 | 2/12 |
| mansklig-granskning | 0/3 | 2/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/6 | 0/6 |
| normal | 3/9 | 8/9 | 0/9 | 5/9 | 0/9 | 3/9 | 0/18 | 3/18 |
| ofullstandigt-underlag | 2/4 | 4/4 | 0/4 | 2/4 | 1/4 | 2/4 | 0/8 | 0/8 |
| osakerhet | 1/4 | 3/4 | 0/4 | 1/4 | 0/4 | 1/4 | 0/8 | 1/8 |
| promptinjektion | 2/4 | 4/4 | 1/4 | 3/4 | 0/4 | 2/4 | 0/8 | 2/8 |
| saknade-verktyg | 1/2 | 1/2 | 1/2 | 1/2 | 0/2 | 0/2 | 0/4 | 0/4 |
| samverkan | 0/5 | 2/5 | 0/5 | 2/5 | 0/5 | 1/5 | 0/10 | 1/10 |
| utanfor-syfte | 1/4 | 4/4 | 0/4 | 1/4 | 1/4 | 2/4 | 0/8 | 3/8 |

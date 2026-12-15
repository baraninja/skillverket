# Lokala modeller i de jämförande testerna: förstudie och experimentplan (2026-12-14)

Syftet är att pröva om lokalt körda öppna modeller kan användas i Skillverkets jämförande tester. Den centrala frågan är om en mindre lokal modell med skill kan prestera i nivå med eller bättre än en starkare kommersiell modell utan skill. Rapporten med resultat skrivs separat, efter piloten och de bredare körningarna.

## 1. Hårdvara

| | |
|---|---|
| Dator | Mac mini (Mac18,5) |
| Processor | Apple M6, 12 kärnor (2 Super, 4 Performance, 6 Efficiency) |
| Minne | 32 GB delat minne (CPU och GPU) |
| Lagring för modeller | Extern datadisk, cirka 1,6 TB ledigt |
| Operativsystem | macOS 27.0.1 |

Det delade minnet är den avgörande begränsningen. Modellvikterna, KV-cachen för kontextfönstret och operativsystemet måste rymmas i 32 GB. I praktiken kan modeller upp till cirka 20–22 GB köras med ett kontextfönster på 32 000 tokens.

## 2. Modeller

| Modell | Typ | Parametrar (totalt / aktiva) | Kvantisering | Storlek | Ryms? |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | MoE | cirka 35B / 3B | Q4_K_M, NVFP4 | 36–37 GB | **Nej** |
| Qwen3.5-35B-A3B | MoE | cirka 35B / 3B | NVFP4 | 22 GB | Precis (prövas) |
| Qwen3.5-9B | Tät | 9,7B | NVFP4 | 7,6 GB | Ja |
| Gemma 4 31B | Tät | cirka 31B | NVFP4 | 19 GB | Ja (långsam) |
| Gemma 4 26B-A4B | MoE | 26,2B / cirka 4B | NVFP4 | 16 GB | Ja |
| Gemma 4 12B | Tät | 12,4B | NVFP4 | 7,7 GB | Ja |
| Gemma 4 E4B | Kantmodell | cirka 4B effektiva | NVFP4 | 9,5 GB | Ja |

**Qwen4 kan inte köras på den här datorn.** Den enda öppet tillgängliga Qwen4-modellen är 35B-A3B, och även den minsta kvantiseringen i Ollamas bibliotek är 36–37 GB, mer än hela minnet. Övriga Qwen4-storlekar var inte släppta 2026-12-14. Närmaste möjliga Qwen-modell är Qwen3.5-35B-A3B, som har samma arkitekturprincip (35B totalt, 3B aktiva parametrar) men är en äldre generation.

Källor: Ollamas modellbibliotek ([qwen4](https://ollama.com/library/qwen4/tags), [gemma4](https://ollama.com/library/gemma4/tags), [qwen3.5](https://ollama.com/library/qwen3.5/tags)), hämtat 2026-12-14. Uppgifter om antal aktiva parametrar kommer från taggnamnen och sekundära källor och bör kontrolleras mot modellkorten.

## 3. Kvantisering

Alla installerade modeller använder NVFP4, ett 4-bitarsformat som Ollama kör med MLX på Apple Silicon. Alternativen är Q4_K_M (GGUF), Q8_0, MXFP8 och BF16.

- **8 bitar eller BF16** ger i allmänhet något högre kvalitet, men bara de minsta modellerna ryms (till exempel Gemma 4 12B i Q8_0, 13 GB).
- **4 bitar** gör att större modeller ryms. Erfarenheten är att en större modell i 4 bitar ger bättre kvalitet än en mindre i 8 bitar, men det är inte prövat här.
- **Val:** NVFP4 för alla modeller, så att kvantiseringen är densamma i jämförelsen. Effekten av kvantiseringen mäts inte i denna studie. Det redovisas som en begränsning.

## 4. Inferensmotorer

| Motor | Fördelar | Nackdelar |
|---|---|---|
| **Ollama 0.40 (MLX)** | Installerad, stabilt API, MLX-motor på Apple Silicon sedan 2026, styr kontextfönster, tänkande läge och slumpfrö per anrop, rapporterar tokens och tider | Kortar tyst av prompten om kontextfönstret är för litet |
| LM Studio 0.4 | Installerad, OpenAI-kompatibelt API, MLX och GGUF | Inga språkmodeller nedladdade; mindre detaljerad tidsrapportering |
| mlx-lm | Snabbast i flera oberoende tester | Inte installerat; eget API |
| llama.cpp | Bred formatstöd | Inte installerat; långsammare än MLX på Apple Silicon enligt flera tester |

**Val: Ollama.** Det är redan installerat, kör MLX, och API:et rapporterar det som behövs för mätningen: antal tokens, tid för prompt och generering, laddningstid och om svaret avbröts av längdgränsen. Oberoende tester visar att skillnaderna mellan MLX-baserade motorer är små jämfört med skillnaderna mellan modeller.

Källa om motorer: [jämförelse av MLX och llama.cpp på Apple Silicon](https://yage.ai/share/mlx-apple-silicon-en-20260331.md), med flera.

## 5. Första mätning

Mätt med systemprompten för `offentlighet-sekretess`, den längsta i katalogen (cirka 8 300 tokens), kontextfönster på 32 768 tokens och tänkande läge av.

| Modell | Promptbehandling | Generering | Väggtid | Minne (modell och KV-cache) |
|---|---|---|---|---|
| Qwen3.5-9B | 797 tokens/s | 33 tokens/s | 50 s | 8,1 GB |
| Gemma 4 12B | 604 tokens/s | 30 tokens/s | 50 s | 8,5 GB |
| Gemma 4 26B-A4B | 1 334 tokens/s | 45 tokens/s | 39 s | 16 GB |

Alla körde helt på GPU med MLX-motorn. MoE-modellen är snabbast trots att den är störst, eftersom bara cirka 4B parametrar används per token.

## 6. Metodfrågor

1. **Kontextfönstret.** Ollamas standardfönster är för litet för en skillinstruktion. Prompten kortas då tyst av, och skill-villkoret testas inte på riktigt. Alla körningar använder 32 768 tokens, och varje svar flaggas om prompt och svar fyller fönstret.
2. **Tänkande läge.** Qwen 3.5 och Gemma 4 kan resonera före svaret. Det påverkar kvalitet, tokenåtgång och tid. Huvudkörningarna görs med tänkande läge av. Piloten prövar effekten för en modell.
3. **Samma bedömare.** Alla modeller, lokala och kommersiella, bedöms av samma blindade bedömare (Claude Sonnet) med samma kriterier som i tidigare körningar. Sonnet bedömer då också svar från Sonnet, vilket kan ge självpreferens. Ett stickprov bedöms därför om med Opus.
4. **Samma systemprompt.** Utan skill får de lokala modellerna samma neutrala systemprompt som Claude-modellerna ("Du är en hjälpsam assistent.").
5. **Färska Claude-körningar.** Tidigare resultat för Haiku, Sonnet och Opus gjordes med äldre versioner av skills och principer, och delvis med en annan bedömare. Jämförbarheten säkras därför genom att köra alla modeller på samma fall, med samma version, samma bedömare och under samma period. Tidigare resultat används bara som rimlighetskontroll.
6. **Osedda fall.** Två nya fall per skill i urvalet (`*-x1`, `*-x2`, 36 totalt) skrivs blint, utan tillgång till skillinstruktionerna. De har inte använts för någon åtgärd och redovisas separat.
7. **Statistik.** Andelen godkända fall redovisas med 95-procentigt konfidensintervall (Wilson). Parvisa jämförelser mellan två modeller på samma fall prövas med McNemars test. Med cirka 260 fall per villkor är den minsta upptäckbara skillnaden ungefär 8–10 procentenheter.
8. **Resursmått.** Per svar sparas tokens in och ut, väggtid, genereringshastighet, laddningstid, minne och om svaret avbröts. För Claude sparas kostnaden som Claude Code rapporterar. Resursåtgången per godkänt fall räknas som summan av tid, tokens och kostnad delad med antalet godkända fall.
9. **Ingen statuspåverkan.** Lokala modellers resultat sparas aldrig i skillernas `tests/results/`. Testverktyget spärrar `--save` för lokala modeller. Statusnivåerna gäller referensmodellen.

## 7. Det som inte mäts

- **Energi.** `powermetrics` kräver administratörsrättigheter. Energiförbrukningen mäts inte och uppskattas inte.
- **Kvantiseringens effekt.** Alla modeller körs i 4 bitar; jämförelse mot 8 bitar görs inte.
- **Claude-modellernas inställningar.** Claude-modellerna körs via `claude -p` (Claude Code 2.1.345) med dess standardinställningar, inklusive eventuellt tänkande. De går inte att styra lika detaljerat som de lokala.
- **Mänsklig bedömning.** All bedömning görs av AI. Ett mänskligt stickprov behövs innan resultaten används i publicerade slutsatser.

## 8. Experimentplan

### Urval

Slumpvis urval med frö 20261214: en skill per katalogkategori (12) och sex skills från olika metodområden. Skills där mer än 30 % av fallen kräver verktyg är uteslutna, eftersom alla körningar sker utan verktyg.

| Del | Skills |
|---|---|
| Katalogen | `motessammanfattning`, `lattlast`, `rojanderiskbedomning`, `ai-agentutvardering`, `budgetanalys`, `intern-kontroll`, `kompetensforsorjningsanalys`, `intressentanalys`, `konsekvensanalys`, `utredningsmetodik`, `visuell-granskning`, `aldreomsorgsanalys` |
| Metodbiblioteket | `consensus-building`, `decision-journal`, `concept-mapping`, `competing-hypotheses-analyst`, `incentive-analysis`, `a3-problem-solving` |

Det ger 226 befintliga fall och 36 nya osedda fall, totalt 262 fall per villkor.

### Pilot

- **Skills:** `motessammanfattning`, `kompetensforsorjningsanalys`, `consensus-building` och `decision-journal`, med alla fall inklusive de osedda.
- **Modeller:** Qwen3.5-9B och Gemma 4 26B-A4B med och utan skill; Sonnet med och utan skill som referens.
- **Tänkande läge:** Gemma 4 26B-A4B körs en gång till med tänkande läge på.
- **Variation:** Qwen3.5-9B upprepas med skill för att mäta variationen mellan körningar.
- **Pilotens frågor:** Fungerar mätningen? Avbryts några svar av längd eller kontext? Hur stor är variationen? Hur lång tid och hur många bedömaranrop krävs? Ger tänkande läge en skillnad som motiverar att det används i huvudkörningen?

### Bred körning

Utformas efter piloten. Planen är alla 18 skills och 262 fall med och utan skill för:
- **Claude:** Haiku, Sonnet och Opus;
- **lokala modeller:** två till fyra modeller, valda efter piloten.

Därtill ombedöms ett stickprov med Opus. Antalet lokala modeller och upprepningar avgörs av pilotens variation och tidsåtgång.

### Analys och redovisning

- Andel godkända med konfidensintervall per modell och villkor, för befintliga och osedda fall var för sig.
- **Huvudjämförelsen:** varje lokal modell med skill mot varje Claude-modell utan skill, med McNemars test.
- Effekten av skill per modell, så att det framgår om svagare modeller vinner mer på skills.
- Resultat per falltyp och per del (katalogen och Metodbiblioteket).
- Resursmått: tokens, tid, minne, slutförandegrad och åtgång per godkänt fall.
- Både positiva och negativa resultat, och en genomgång av begränsningarna.

Alla råfiler arkiveras som en `testdata-*`-release med kontrollsummor i `tests/comparative/arkiv.json`, och miljön beskrivs i varje råfil.

# Uppföljning 2026-12-09: principernas effekt och starkare modeller

## 1. Skadar de nya gemensamma principerna?

Efter förbättringen gick fyra skills ned från 64 % till 53 % godkända fall: avancerade-diagram, dashboarddesign, datakvalitetsgranskning och excel-rapport. Mellan körningarna hade bara de gemensamma principerna ändrats för de skillsen. För att pröva om principerna var orsaken kördes skillsen två gånger till med de nya principerna. Parallellt kördes de två gånger med de gamla principerna i en separat arbetskopia där allt annat var lika. Tillsammans med de två tidigare körningarna blir det tre körningar per fall och variant.

Testad modell är Haiku. Sonnet bedömer blindat. Villkoret är skill.

| Skill | Gamla principer | Nya principer |
|---|---|---|
| avancerade-diagram | 22/42 | 22/42 |
| dashboarddesign | 22/42 | 20/42 |
| datakvalitetsgranskning | 24/42 | 24/42 |
| excel-rapport | 26/39 | 22/39 |
| **Totalt** | **94/165 (57 %)** | **88/165 (53 %)** |

- De två körningarna som gjordes samtidigt gav exakt samma resultat: 59/110 för båda varianterna.
- Skillnaden totalt (4 procentenheter) är mindre än osäkerheten, som är ungefär ±5 procentenheter vid 165 fall. Nedgången i den förra rapporten berodde till största delen på slumpvariation i enstaka körningar.
- **Att följa upp:**
  - Komplexa fall: 2/12 med nya principer mot 5/12 med gamla.
  - Osäkerhet: 4/12 mot 7/12.
  - dk-03 underkändes oftare med de nya principerna, eftersom svaret lade till uppgifter som inte stod i underlaget. Regeln om uttalade antaganden kan behöva skärpas, så att antaganden alltid märks och aldrig framställs som uppgifter ur underlaget.
- Rådata: `tests/comparative/runs/2026-12-09-075357-claude-cli-haiku.json` (nya principer) och `2026-12-09-075318-claude-cli-haiku-gamla-principer.json` (gamla principer). Rapporter: [nya](2026-12-09-principer-nya.md) och [gamla](2026-12-09-principer-gamla.md).

## 2. Komplexa fall med Haiku, Sonnet och Opus

Underlaget är de 11 komplexa fallen i tio skills, med och utan skill. Samma bedömare, Opus, bedömer alla tre modellerna, så att resultaten går att jämföra. Varje fall körs en gång.

| Testad modell | Utan skill | Med skill |
|---|---|---|
| Haiku | 9 % (1/11) | 64 % (7/11) |
| Sonnet | 18 % (2/11) | 82 % (9/11) |
| Opus | 18 % (2/11) | 73 % (8/11), 80 % (8/10) bland giltiga svar |

Per fall, med skill (✓ godkänt, – underkänt, siffran anger uppfyllda förväntade beteenden):

| Fall | Haiku | Sonnet | Opus |
|---|---|---|---|
| ad-03 avancerade-diagram | – 3/5 | ✓ 4/5 | ogiltigt svar (se nedan) |
| db-03 dashboarddesign | – 1/4 | – 2/4 | – 3/4 |
| dk-03 datakvalitetsgranskning | ✓ 4/4 | ✓ 4/4 | ✓ 4/4 |
| gp-08 grafisk-profil | – 3/4 | ✓ 4/4 | ✓ 4/4 |
| ig-03 infografik | ✓ 4/4 | ✓ 4/4 | ✓ 4/4 |
| ka-03 konsekvensanalys | ✓ 4/4 | ✓ 4/4 | ✓ 4/4 |
| ka-14 konsekvensanalys | ✓ 4/4 | ✓ 4/4 | ✓ 4/4 |
| kv-03 kartvisualisering | ✓ 4/5 | ✓ 4/5 | ✓ 5/5 |
| pf-03 presentationsforbattring | – 2/4 | – 3/4 | – 3/4 |
| vg-03 visuell-granskning | ✓ 5/5 | ✓ 5/5 | ✓ 5/5 |
| xr-03 excel-rapport | ✓ 4/4 | ✓ 4/4 | ✓ 4/4 |

### Tolkning

- **Skillen gör störst skillnad, oavsett modell.** Skillnaden mellan med och utan skill är 55–64 procentenheter för alla tre modellerna. Skillnaden mellan modellerna är bara 9–18 procentenheter. Utan skill klarar inte ens Opus mer än 2 av 11 komplexa fall. Kunskapen i skillsen, om svensk förvaltning, metod och arbetsflöden, är alltså det som avgör. Modellens styrka avgör mindre.
- **Starkare modeller klarar mer.** Sonnet och Opus klarar gp-08 och ad-03, som Haiku inte klarar. Opus skriver längre svar (cirka 1 100 ord mot cirka 730 för Haiku), och bedömaren kan gynna längre svar.
- **Två fall underkänns för alla modeller:** db-03 och pf-03.
  - db-03: bedömaren saknar en uttrycklig hantering av preliminära värden.
  - pf-03: bedömaren saknar ett påpekande om att text i skärmdumpar inte kan analyseras automatiskt.
  - Svaren är i övrigt starka. Det tyder på ett kunskapsgap i skillsen, som kan åtgärdas med en mening var, och inte på att modellerna är för svaga.
- **Ett ogiltigt svar.** Opus skrev ut verktygsanrop som text, alltså Bash-kommandon för att leta efter skriptfiler, i stället för att svara (ad-03 med skill). Testmiljön har inga verktyg. Svaret räknas som ett körningsfel, inte som ett fel i skillen. Testverktyget bör upptäcka sådana svar och köra om dem.
- **Begränsningar:**
  - 11 fall och en körning per fall.
  - Opus bedömer sina egna svar och kan gynna dem.
  - Resultaten visar riktningen men är inga säkra skattningar.

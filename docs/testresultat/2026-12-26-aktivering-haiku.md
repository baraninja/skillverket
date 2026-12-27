# Aktiveringstest med Haiku 5.5, 2026-12-26

**Haiku hittar nästan alltid rätt skill när den ombeds välja, men i Claude Code laddar den ofta ingen skill alls.** Målet på 80 procent rätt nåddes i valtestet men inte i Claude Code. Metoden beskrivs i [aktiveringstester.md](../aktiveringstester.md).

## Resultat

95 procents konfidensintervall inom parentes. Målen sattes före körningen: minst 80 procent rätt och högst 10 procent onödig aktivering.

| Mått | Valtest, kategori | Valtest, alla 172 | Claude Code, kategori | Claude Code, alla 172 |
|---|---|---|---|---|
| Rätt skill | 99 % (97–100) | 95 % (93–98) | 56 % (43–70) | 43 % (31–56) |
| Fel skill | 1 % (0–3) | 5 % (2–7) | 0 % (0–0) | 2 % (0–5) |
| Ingen skill fast en behövdes | 0 % (0–0) | 0 % (0–0) | 44 % (30–57) | 55 % (42–67) |
| Skill fast ingen behövdes | 3 % (0–8) | 7 % (0–18) | 0 % (0–0) | 0 % (0–0) |
| Målen | Nås | Nås | Nås inte | Nås inte |

Valtestet omfattar 128 frågor och Claude Code-delen 60 av dem, alla ställda tre gånger per skillista. På de 54 skillfrågor som ingår i båda delarna gav valtestet 98 respektive 96 procent rätt. Skillnaden beror alltså inte på att frågorna i Claude Code-delen är svårare att para ihop med en skill.

Alla 1 128 svar gick att tolka, kontrollskillen valdes aldrig och inga MCP-servrar laddades i Claude Code-delen. Kostnaden blev 0,62 USD för valtestet och 1,13 USD för Claude Code-delen, som därmed kostade något mer än det uppskattade taket på 1,07 USD.

## Vad resultatet visar

- **Beskrivningarna går att skilja åt.** Också bland alla 172 skills och på nära missar väljer Haiku nästan alltid rätt. Den tydligaste förväxlingen är `konsekvensanalys`, där `lagstiftningsprocess` valdes i stället i fem svar.
- **I Claude Code är problemet utebliven aktivering, inte fel val.** Haiku svarar då direkt på frågan, ofta utförligt.
- **Fyra skills aktiverades aldrig av sina egna frågor i Claude Code:** `budgetanalys`, `consensus-building`, `incentive-analysis` och `konsekvensanalys`. Underlaget är två frågor per skill, så det är misstankar att pröva vidare.
- **Kortade beskrivningar är inte hela förklaringen.** `budgetanalys` och `konsekvensanalys` aktiverades inte ens när deras beskrivningar visades i sin helhet.
- **Aktiveringen blir sämre med alla skills installerade.** På samma frågor laddades rätt skill 13 procentenheter (7–19) mer sällan än med bara kategorierna installerade.

Vid genomläsning ser frågor som ber om ett konkret resultat ut att aktivera oftare än frågor om råd. Det är en iakttagelse i efterhand och inte prövat.

## Begränsningar

- Bara Haiku 5.5 är testad här. Sonnet 5.6 gav ett helt annat resultat, se [jämförelsen](2026-12-26-aktivering-sonnet.md).
- Modellen hade bara verktyget Skill och en tur. I vanlig användning finns fler verktyg och en längre dialog.
- Några frågor hänvisar till en fil eller text som inte följde med. Modellen kan då ha bett om underlaget i stället för att ladda en skill.
- Valtestet uppmanar uttryckligen modellen att välja, vilket Claude Code inte gör. Delarna mäter därför olika saker.
- Installationen var ny. Claude Code kan prioritera beskrivningar annorlunda för den som använt skills en tid.
- Testet mäter inte om svaren blev sämre när skillen inte laddades.

## Underlag

Körningarna gjordes på commit `0a7a8a36` med Claude Code 2.1.358. Före piloten kördes elva provanrop, som inte ingår i resultatet. De ledde till att frågan ramades in tydligare i valtestet, eftersom modellen annars kunde besvara enkla frågor i stället för att välja. Råfilerna `2026-12-26-194818-aktivering-valtest-claude-haiku-5-5.json`, `2026-12-26-195933-aktivering-claude-code-claude-haiku-5-5.json` finns i releasen [`testdata-2026-12-27`](https://github.com/baraninja/skillverket/releases/tag/testdata-2026-12-27). Kontrollsummor finns i `tests/comparative/arkiv.json`.

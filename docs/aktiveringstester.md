# Aktiveringstester

En skill hjälper bara om den används. De jämförande testerna lägger skillen direkt i modellens instruktion och mäter därför en övre gräns. Aktiveringstesterna mäter steget före: väljer modellen rätt skill, fel skill eller ingen alls?

**Läge 2026-12-27:** piloten är körd med Haiku 5.5. Rätt skill valdes i 95–99 procent av fallen i valtestet, men laddades bara i 43–56 procent i Claude Code. Sonnet 5.6 laddade rätt skill i 96 procent på samma frågor med [berörda kategorier](testresultat/2026-12-26-aktivering-sonnet.md) installerade och i 94 procent med [alla 172 skills](testresultat/2026-12-27-aktivering-sonnet-alla.md). Se [resultatet](testresultat/2026-12-26-aktivering-haiku.md). Facit är godkänt av projektägaren. [Omskrivna beskrivningar](testresultat/2026-12-26-aktivering-omskrivning.md) för fyra skills gav en liten förbättring.

## Två delar

| Del | Vad modellen ser | Vad den visar |
|---|---|---|
| `valtest` | Alla skillnamn med hela beskrivningar | Om beskrivningarna går att skilja åt |
| `claude-code` | Skillsen installerade som plugins i Claude Code | Vad användaren faktiskt får |

Båda delarna körs med två skillistor: `kategori` (bara de kategorier som frågan berör) och `alla` (alla 172 skills).

I delen `claude-code` stoppas körningen efter modellens första tur. Vi läser av om verktyget Skill anropades och för vilken skill, men inte hur bra svaret blev. Modellen har inga andra verktyg, vilket skiljer sig från vanlig användning.

## Claude Code kortar beskrivningarna

Claude Code begränsar hur mycket plats skillistan får ta. Det här skickades till modellen i version 2.1.358, i en ren installation med Haiku 5.5. Mätningen gjordes 2026-12-25 mot en lokal låtsasserver, utan modellanrop. Samma mätning med Sonnet 5.5 gav samma resultat.

| Installerat | Skills | Beskrivningarna |
|---|---|---|
| Offentlig förvaltning och styrning | 11 | Hela |
| Visuell kommunikation | 19 | Hela |
| Metodbiblioteket | 69 | Kortade till ungefär 290 tecken |
| Alla kategorier | 172 | Kortade till ungefär 70–100 tecken |

Texten kapas från slutet. Där står ofta "Används när …", alltså det som ska hjälpa modellen att välja rätt. Anthropics dokumentation beskriver i stället att hela beskrivningar tas bort för de skills som används minst. Beteendet kan alltså skilja sig mellan versioner och mellan nya och använda installationer.

Den som behöver många skills kan höja gränsen med inställningen `skillListingBudgetFraction`. Med värdet 0.2 visades alla 172 beskrivningar i sin helhet, men listan tar då betydligt större plats i varje session.

## Frågorna

Frågorna finns i `tests/aktivering/pilot.yaml` och gäller de 18 skills som ingick i den breda körningen 2026-12-15:

- **72 frågor som ska aktivera skillen**, fyra per skill.
- **36 nära missar**, två per skill. Frågan ligger nära skillen, men en annan skill är rätt.
- **20 frågor där ingen skill behövs.**

En fråga får inte innehålla rätt skills id eller fyra ord i följd ur dess beskrivning. `activation check` kontrollerar det. När fler än en skill är rimlig står de andra under `godta`.

En påhittad **kontrollskill** om fiskevårdsområden läggs till i alla listor. Ingen fråga handlar om det. Väljs den ändå ska körningen granskas innan resultatet används.

53 av frågorna är **valideringsfrågor**. De redovisas bara samlat, så att de kan pröva om en omskriven beskrivning verkligen blev bättre.

## Mått och mål

| Mått | Betydelse | Mål |
|---|---|---|
| Rätt skill | Rätt eller godkänd skill valdes | Minst 80 % |
| Fel skill | En annan skill valdes | – |
| Utebliven aktivering | Ingen skill valdes fast en behövdes | – |
| Onödig aktivering | En skill valdes fast ingen behövdes | Högst 10 % |

Målen är satta före första körningen. Varje fråga ställs tre gånger, och svaren vägs ihop per fråga. Konfidensintervallen kommer från ett bootstrap över skills. Svar som inte går att tolka redovisas som ogiltiga.

Sex frågor per skill räcker för att hitta misstänkta problem, men inte för att betygsätta en enskild skill. Resultatet påverkar inte skillsens status.

## Köra testerna

```bash
python -m tooling.skillverket activation check
python -m tooling.skillverket activation facit
python -m tooling.skillverket activation run --part valtest --model claude-haiku-5-5
```

`activation compare --file <provfil> --model <id>` prövar omskrivna beskrivningar mot de nuvarande på samma frågor. Även det är en torrkörning om inget annat anges.

`run` är en torrkörning om inget annat anges. En riktig körning kräver `--provider claude-cli`, ett kostnadstak med `--max-usd`, ett exakt modell-id och att `granskad_av` är ifyllt i frågefilen. Taket kontrolleras mellan anropen, så anrop som redan pågår kan gå något över.

Uppskattad kostnad för hela piloten med tre upprepningar, i USD. Den lägre siffran förutsätter att skillistan återanvänds från cachen, den högre att den aldrig gör det. I körningen med Sonnet och alla skills återanvändes listan inte, så räkna med den högre siffran. Svarens längd är ett antagande.

| Del | Anrop | Haiku 5.5 | Sonnet 5.5 |
|---|---|---|---|
| `valtest` | 768 | 0,4–4,3 | 6,6–86,6 |
| `claude-code` | 360 | 0,3–1,1 | 4,9–21,5 |

Sessionerna körs isolerat från användarens inställningar, plugins och kopplingar. Om en MCP-server ändå laddas i delen `claude-code` stoppas körningen. Råfilerna sparas i `tests/comparative/runs/` och ska granskas före publicering.

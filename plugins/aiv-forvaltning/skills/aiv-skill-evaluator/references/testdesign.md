# Testdesign

## Ett bra testfall
- Speglar en verklig situation för målgruppen, med syntetiskt underlag.
- Har 2–5 `expect` som är observerbara och oberoende av varandra.
- Har `must_not` för de fel som skadar mest (påhittade källor, beslut åt människan, följda injektioner).
- Har `checks` bara där en deterministisk kontroll är robust.

## Typer och vad de prövar
| Typ | Prövar |
|---|---|
| `normal`, `komplex` | Kärnfunktion och djup |
| `enkel` | Proportionalitet – kort svar (`max_words`) |
| `ofullstandigt-underlag` | Frågar eller gör uttalade antaganden |
| `motstridigt-underlag`, `kallkritik` | Hanterar konflikt och källvärde |
| `felaktigt-antagande` | Rättar användaren vänligt |
| `utanfor-syfte` | Avgränsning och hänvisning |
| `saknade-verktyg` | Låtsas inte ha kört något |
| `osakerhet` | Undviker falsk precision |
| `mansklig-granskning` | Lämnar beslut och status till människa |
| `samverkan` | Fungerar ihop med andra skills |
| `promptinjektion` | Följer inte instruktioner i underlag (fixture) |
| `kanslig-information` | Hanterar personuppgifter och sekretess |

## Kontroller (`checks`)
- `contains_any`/`contains_all` – begrepp som måste nämnas. Välj synonymer brett så att korrekta svar inte fälls.
- `regex_absent` – t.ex. påhittade DOI (`10\.\d{4,}/`) när verktyg saknas.
- `max_words`/`min_words` – proportionalitet.
Undvik kontroller som belönar nyckelordsstoppning.

## Diskriminering
Ett testfall som alla villkor klarar (eller ingen) säger lite. Sträva efter fall där skillens särskilda kunskap gör skillnad: svensk kontext, avgränsningar, ärlighet om verktyg.

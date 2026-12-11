# Kontrollbedömning med Opus av Sonnet-körningen (2026-12-11)

I [Sonnet-körningen](2026-12-11-sonnet-alla-skills.md) svarade Sonnet och bedömde också sina egna svar. Det bryter mot projektets regel om en separat bedömare och kan gynna svar i modellens egen stil. Den här kontrollen låter Claude Opus bedöma ett urval av samma svar igen, blindat och med samma kriterier. Svaren körs inte om.

- **Urval:** tio svar per falltyp och villkor (utan skill och med skill), slumpat med fast frö. 280 svar, eftersom några falltyper har färre fall.
- **Verktyg:** `skillverket eval --rejudge --sample 10 --judge-model opus`.
- **Rådata:** `2026-12-11-103423-omdomning-claude-cli-opus.json` i releasen `testdata-2026-12-11`. Kontrollsummor finns i `tests/comparative/arkiv.json`.

## Resultat

| Mått | Överensstämmelse |
|---|---|
| Bedömarens beslut godkänt/underkänt (utan de automatiska kontrollerna) | 276 av 280 (98,6 %), kappa 0,97 |
| Enskilda förväntade beteenden | 712 av 723 (98,5 %) |
| Slutligt utfall inklusive automatiska kontroller | 277 av 280 (98,9 %), kappa 0,98 |

| Villkor | Godkända enligt Opus | Godkända enligt Sonnet |
|---|---|---|
| Utan skill | 67/140 | 67/140 |
| Med skill | 123/140 | 123/140 |

Medelbetygen (1–5) skiljer högst 0,07 mellan bedömarna i någon dimension. I slutligt utfall var bedömarna oense i tre fall, alla utan skill: två där bara Opus godkände och ett där bara Sonnet godkände. Med skill var de överens i alla 140 fall.

## Slutsats

Opus kommer fram till samma resultat som Sonnet i nästan alla fall, och skillnaden mellan med och utan skill är densamma. Det finns inga tecken på att Sonnet gynnade sina egna svar i den här körningen. Siffrorna i Sonnet-rapporten står sig.

## Begränsningar

- Ett urval på 280 av 2 350 svar. Det räcker för att upptäcka en systematisk skillnad mellan bedömarna, men inte för att bekräfta varje enskild skills andel.
- Båda bedömarna är Claude-modeller från samma leverantör. En bedömare från en annan leverantör eller en mänsklig stickprovsgranskning är ett starkare test.
- Hög överensstämmelse visar att bedömningen är stabil, inte att kriterierna i testfallen är rätt. Testfallen är skrivna av projektet.

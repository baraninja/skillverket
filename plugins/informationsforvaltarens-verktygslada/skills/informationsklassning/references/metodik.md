# Metodik för informationsklassning

Innehåll: 1. Inventering · 2. Konsekvensbedömning · 3. Nivåskala · 4. Skyddsåtgärder per nivå · 5. Vanliga fel

## 1. Inventering av informationsmängder

En informationsmängd är information som hör ihop verksamhetsmässigt och har samma skyddsbehov (t.ex. "utredningar enligt socialtjänstlagen", "personalens schema", "publicerade nyheter"). För varje mängd: namn, beskrivning, verksamhetsprocess, källa, system där den finns, mottagare, informationsägare, gallring/bevarande.

Utgå gärna från processer (`processkartlaggning`) eller från dokumenthanteringsplanen/informationshanteringsplanen – de beskriver redan handlingstyper.

## 2. Konsekvensbedömning

Frågor per aspekt (bedöm rimligt värsta fall utan att räkna med befintligt skydd):

| Aspekt | Fråga | Exempel på konsekvenser |
|---|---|---|
| Konfidentialitet | Vad händer om obehöriga får del av informationen? | Hot mot skyddad person, kränkning av integritet, försämrad förhandlingsposition, brott mot sekretess |
| Riktighet | Vad händer om informationen är felaktig, ofullständig eller manipulerad? | Felaktiga beslut, felaktiga utbetalningar, patientskada |
| Tillgänglighet | Vad händer om informationen inte finns tillgänglig – efter en timme, en dag, en vecka? | Insatser uteblir, lagstadgade tidsfrister missas, samhällsviktig verksamhet stoppas |
| Spårbarhet (om modellen har den) | Vad händer om det inte går att se vem som gjort vad? | Oegentligheter kan inte utredas, bristande rättssäkerhet |

Konsekvensområden: enskilda (liv, hälsa, integritet, ekonomi), verksamheten (förmåga att utföra uppdraget, ekonomi), förtroende, rättslig efterlevnad, samhället/nationell säkerhet.

För tillgänglighet: ange maximal acceptabel avbrottstid och om informationen behövs vid kris eller höjd beredskap.

## 3. Nivåskala (exempel)

Organisationen bestämmer själv antal nivåer och kriterier. Om ingen modell finns kan följande fyrgradiga exempel användas – säg att det är ett exempel och att det ska anpassas och fastställas.

| Nivå | Konsekvens | Vägledande exempel |
|---|---|---|
| 1 Låg/försumbar | Ingen eller ringa skada | Publicerad information |
| 2 Måttlig | Viss skada, hanterbar inom ordinarie verksamhet | Interna arbetsdokument utan känsliga uppgifter |
| 3 Betydande/hög | Allvarlig skada för enskild eller verksamhet | Uppgifter om enskildas personliga förhållanden inom socialtjänst, hälsa |
| 4 Allvarlig/mycket hög | Mycket allvarlig skada, fara för liv eller hälsa, allvarlig samhällspåverkan | Skyddade personuppgifter, styrning av samhällsviktiga system |

KLASSA och andra modeller har egna nivåer och frågor – använd dem när organisationen använder dem.

## 4. Skyddsåtgärder per nivå (exempel på grundnivåer)

| Aspekt och nivå | Exempel på åtgärder |
|---|---|
| Konfidentialitet 3–4 | Behörighetsstyrning efter behov, stark autentisering, kryptering vid lagring och överföring, logguppföljning, restriktioner för molntjänster och tredjeland, prövning av röjande till leverantör |
| Riktighet 3–4 | Validering vid inmatning, versionshantering, behörighetskontroll för ändringar, spårbar ändringslogg, kontroll av AI-genererat innehåll |
| Tillgänglighet 3–4 | Redundans, säkerhetskopiering med testad återläsning, kontinuitetsplan, avtalade återställningstider |
| Spårbarhet 3–4 | Loggning av åtkomst och ändringar, skydd av loggar, rutin för logguppföljning |

Kopplingen till konkreta krav görs i `kravspecifikation` och fördjupas i riskanalysen.

## 5. Vanliga fel

- Klassa systemet i stället för informationen.
- Räkna med befintliga skydd ("vi har ju kryptering, så konfidentialitet är låg").
- Sätta allt på högsta nivå "för säkerhets skull" – skyddet blir dyrt och respekten för klassningen minskar.
- Förväxla konfidentialitet med sekretess.
- Glömma riktighet och tillgänglighet när fokus är dataskydd.
- Glömma aggregering och kopior (exporter, testmiljöer, AI-promptar).

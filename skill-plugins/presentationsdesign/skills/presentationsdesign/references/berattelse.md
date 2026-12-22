# Berättelse och struktur

## Budskapsrubriker

En budskapsrubrik är en hel mening som säger vad bilden visar – slutsatsen, inte ämnet.

| Ämnesrubrik (undvik) | Budskapsrubrik |
|---|---|
| Befolkningsutveckling | Antalet invånare över 80 år ökar med en tredjedel till 2035 |
| Ekonomi | Kostnaden överstiger budget från 2025 |
| Enkätresultat | Nio av tio deltagare tyckte att utbildningen var användbar |
| Frågor? | Förslag till beslut |

Regler:
- Högst två rader, helst under 12 ord. Verb i aktiv form.
- Rubriken ska kunna beläggas av innehållet på bilden – inte lova mer.
- **Rubrikkedjan:** läs bara rubrikerna i ordning. Om de berättar historien är strukturen rätt. Om inte: flytta, slå ihop eller skriv om.
- Undantag: titelbild, avsnittsbilder, dagordning och beslutsbild har funktionsrubriker.

## Huvudbudskap och stödjande budskap

1. Skriv huvudbudskapet i en mening: vad ska publiken veta, tycka eller göra efteråt?
2. Skriv 3–5 stödjande budskap som tillsammans motiverar huvudbudskapet. Varje stödjande budskap blir ett avsnitt.
3. Under varje stödjande budskap: belägg (data, exempel, citat) – en bild per belägg.

Detta är pyramidprincipen: svaret först, sedan argumenten grupperade logiskt, sedan beläggen. Den passar ledning och beslutsfattare som vill ha slutsatsen direkt.

## SCQA

| Del | Fråga | Exempel |
|---|---|---|
| Situation | Vad är läget som alla känner igen? | Socialnämnden ansvarar för hemtjänst till 1 200 personer. |
| Komplikation | Vad har förändrats eller hotar? | Antalet invånare över 80 år ökar snabbt. |
| Fråga | Vilken fråga väcker det? | Hur säkrar vi kapaciteten till 2030? |
| Svar | Vad föreslår vi? | Tre alternativ – förvaltningen rekommenderar B. |

SCQA ger en kort inledning (1–3 bilder) som leder till huvudbudskapet. För beslutsfattare kan ordningen bli ASC: svaret först.

## Berättarstruktur efter syfte

| Syfte | Struktur | Typisk längd |
|---|---|---|
| Beslut | SCQA → alternativ → rekommendation → konsekvenser → förslag till beslut | 8–12 bilder, 10–15 min |
| Lägesrapport | Läget i en mening → det som går enligt plan → avvikelser → åtgärder → beslut/info | 6–10 bilder |
| Förankring | Varför (problem) → vad (förslag) → hur (genomförande) → vad det betyder för er | 10–15 bilder |
| Utbildning | Mål → förkunskap → moment i steg med övning → sammanfattning → test/reflektion | se `talarmanus-och-pedagogik.md` |
| Keynote | Krok (stort tal, fråga, berättelse) → spänning → vändpunkt → insikt → uppmaning | 15–30 bilder, en idé per bild |
| Rapportlansering | Huvudslutsats → 3–4 fynd med ett diagram vardera → rekommendationer → var rapporten finns | 8–12 bilder |

## Från rapport till presentation

En rapport är skriven för läsning; en presentation för lyssnande. Översättningen är ett urval, inte en förkortning.

1. **Läs sammanfattningen och slutsatserna först.** Formulera huvudbudskapet i en mening.
2. **Välj 3–5 fynd** som bär huvudbudskapet. Resten stannar i rapporten.
3. **Ett fynd = en bild** med budskapsrubrik och det diagram, nyckeltal eller exempel som belägger det. Gör om tabeller till diagram där jämförelsen är poängen.
4. **Förenkla diagrammen:** färre kategorier, markera det som rubriken talar om, avrunda (1 decimal räcker oftast), behåll källan.
5. **Metod och förbehåll** på en bild eller i talarmanus – inte utelämnade.
6. **Avsluta med vad som ska hända:** rekommendationer, beslut eller var rapporten finns.
7. **Kontrollera varje siffra** mot rapporten – sidnummer i talarmanus underlättar.

`scripts/disposition.py` gör ett första utkast från en Markdown-version av texten: `#` blir titelbild, `##` avsnitt med länkad dagordning, `###` punktbilder, tabeller blir tabellbilder och löptext går till talarmanus. Bilder som behöver arbete märks med `_att_gora`. Utkastet är en startpunkt – rubrikerna måste skrivas om till budskap.

## Från dokument (tjänsteskrivelse, PM) till presentation

- Ärendemeningen → titelbild.
- Bakgrund → 1–2 bilder (situation, komplikation).
- Ärendets beredning och alternativ → jämförelsebild eller tabell med alternativen.
- Ekonomiska konsekvenser → diagram eller nyckeltal med källa.
- Förslag till beslut → beslutsbild med att-satserna ordagrant.

## Vanliga fel

- Dagordning som räknar upp rubriker utan budskap – ge hellre varje avsnitt en mening.
- "Bakgrund" som tar halva tiden. Publiken vill veta varför de är där.
- Bilden som manus: läser talaren upp bilden, behövs inte talaren (eller bilden).
- Slutbilden "Frågor?" – avsluta med budskapet eller beslutet och visa det under frågestunden.

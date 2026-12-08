# Svensk kontext – sekretess och dataskydd

Detta är en översikt för metodarbetet, inte en rättslig bedömning. Kontrollera aktuell lydelse och låt jurist eller dataskyddsombud bedöma det enskilda fallet.

## Offentlighets- och sekretesslagen (2009:400)

### Statistiksekretess – 24 kap. 8 §
- Gäller i myndigheters **särskilda verksamhet som avser framställning av statistik** (och viss jämförbar verksamhet, t.ex. hos Riksrevisionen och Statskontoret enligt bestämmelsen).
- Uppgifter om en enskilds personliga eller ekonomiska förhållanden som kan hänföras till den enskilde omfattas av sekretess utan skaderekvisit (absolut sekretess).
- Uppgifter som inte kan hänföras till den enskilde, eller som behövs för forsknings- eller statistikändamål, kan lämnas ut om det står klart att den enskilde eller någon närstående inte lider skada eller men.
- Sekretesstid: högst 70 år för personliga förhållanden, annars högst 20 år.
- 24 kap. 9 §: tystnadsplikten inskränker rätten att meddela och offentliggöra uppgifter (meddelarfriheten).
- Lagen ändras löpande (ändrad t.o.m. SFS 2026:2141 vid kontroll 2026-12-08) – kontrollera lydelsen.

### Verksamhetssekretess
Kommuners och regioners uppföljningar är ofta **inte** särskild statistikverksamhet. Då gäller verksamhetens egen sekretess, till exempel:
- socialtjänstsekretess (26 kap. 1 § OSL),
- hälso- och sjukvårdssekretess (25 kap. 1 § OSL),
- sekretess i skolväsendet (23 kap. OSL).

Dessa har i regel ett **omvänt skaderekvisit** (sekretess om det inte står klart att uppgiften kan röjas utan men). En tabell som gör det möjligt att identifiera en person kan därför vara sekretessbelagd även i en verksamhetsrapport. Röjandekontroll är metoden för att visa att uppgifter inte kan hänföras till enskilda.

### Begäran om allmän handling
Tabeller och sammanställningar kan vara allmänna handlingar. Prövningen görs av den myndighet som har handlingen, vid begäran, i det enskilda fallet. Skillen kan ta fram underlag (vilka celler som riskerar att röja), inte fatta beslutet.

## Officiell statistik
Lagen (2001:99) och förordningen (2001:100) om den officiella statistiken kräver bl.a. att statistiken är objektiv och allmänt tillgänglig. Statistikansvariga myndigheter har egna regler för röjandekontroll; SCB:s handbok (2015) är framtagen för systemet för den officiella statistiken. SCB använder Cell Key Method i viss registerbaserad statistik.

## GDPR – anonymisering och pseudonymisering

| | Pseudonymiserade uppgifter | Anonyma uppgifter |
|---|---|---|
| Definition | Kan inte kopplas till person utan tilläggsuppgifter som hålls separat (art. 4.5) | Kan inte kopplas till en identifierad eller identifierbar person med medel som rimligen kan användas (skäl 26) |
| Omfattas av GDPR | Ja | Nej |
| Exempel | Personnummer ersatt med löpnummer, nyckeln finns kvar | Aggregerad tabell som klarar röjandekontroll |

- **Artikel 29-gruppens yttrande 05/2014 (WP216)** bedömer anonymiseringstekniker utifrån tre risker: utpekande (singling out), länkbarhet och slutledning. Pseudonymisering är inte anonymisering. Yttrandet är från tiden före GDPR men citeras fortfarande.
- **EDPB:s riktlinjer 01/2025 om pseudonymisering** (samrådsversion januari 2025) beskriver pseudonymisering som skyddsåtgärd. Slutlig version kunde inte bekräftas 2026-12-08.
- **EU-domstolen, C-413/23 P EDPS mot SRB (2025-09-04):** om pseudonymiserade uppgifter är personuppgifter kan bedömas utifrån den som har uppgifterna och vilka identifieringsmedel den rimligen har; för den som har nyckeln förblir de personuppgifter. Tolkningen är omdiskuterad och EDPB omprövar sin vägledning. Använd inte domen som generellt stöd för att utlämnade pseudonymiserade data är "anonyma" utan juridisk bedömning.
- **IMY** är tillsynsmyndighet och har vägledning om pseudonymisering; eSam har en vägledning om pseudonymisering för offentlig sektor (2022).

## Praktiska svenska riskfaktorer
- **Små kommuner** med några tusen invånare: en cell för en åldersgrupp och insats kan motsvara en enda känd person.
- **Personnummer innehåller födelsedatum och (juridiskt) kön** – även "avidentifierade" filer kan röja om personnummer eller födelsedatum finns kvar.
- **Offentlighetsprincipen** gör att andra tabeller ofta kan begäras ut – differensröjande måste beaktas bredare än den egna publiceringen.
- **Kolada och andra källor** visar redan sekretessmarkerade värden; egna tabeller får inte göra det möjligt att räkna fram dem.

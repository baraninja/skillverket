# API:er och verktyg

Använd bara verktyg som faktiskt finns i sessionen. Påstå aldrig att ett anrop har gjorts om det inte har gjorts. Exempelanrop som inte körts märks "inte testat".

## SCB – PxWebApi 2
- Lanserades i Statistikdatabasen i oktober 2025. Inte bakåtkompatibel med version 1, som enligt SCB fungerar till årsskiftet 2026/2027.
- Bas-URL som svarade vid kontroll 2026-12-08: `https://statistikdatabasen.scb.se/api/v2/` (SCB:s långsiktigt officiella adress är inte skriftligt bekräftad – kontrollera på scb.se).
- Gränser enligt SCB: 150 000 dataceller per uttag och 30 anrop per 10 sekunder per IP-adress (bör kontrolleras).
- Arbetsgång: sök tabell → hämta metadata (variabler och värdekoder) → hämta data med urval. Ange alltid urval för alla variabler; annars kan du få ett standardurval du inte avsåg.
- Öppna data, källangivelse "Källa: SCB".

## Kolada – API v3
- Släpptes 2025-04-04; version 2 är avvecklad. Dokumentation och testgränssnitt på kolada.se (sidan "API").
- Ändpunkter för nyckeltal, kommuner/regioner, kommungrupper, enheter och värden. Kommun-id är fyrsiffriga koder (0180 Stockholm), 0000 är riket.
- Villkor: fri användning, även kommersiell; "Källa: Kolada"; egen bearbetning får inte tillskrivas Kolada; tjänster får inte framställas som samarbete med RKA.
- Svaren har statusfält för saknade och sekretessmarkerade värden – återge dem.

## Socialstyrelsen, Skolverket, Försäkringskassan, CSN m.fl.
Flera myndigheter har öppna data och API:er eller nedladdningsbara filer. Kontrollera aktuell dokumentation på myndighetens webbplats eller via dataportal.se innan du skriver kod. Socialstyrelsens statistikdatabas anges som öppna data (CC0).

## MCP-servrar
I vissa miljöer finns MCP-servrar för t.ex. Kolada, SCB, Vården i siffror, Skolverket, Försäkringskassan, CSN och Valmyndigheten. Om sådana finns:
- Följ serverns egna instruktioner om arbetsgång och källangivelse.
- Hämta metadata och definition innan värden.
- Återge serverns statusmarkeringar (sekretess, saknat, preliminärt).
- Räkna inte om eller summera på sätt som servern varnar för.
- Skicka inte personuppgifter eller sekretessbelagda uppgifter från användarens underlag i anrop.

## Utan verktyg
Leverera: källa, sökväg, tabellnamn eller nyckeltalsnamn (id bara om du är säker), filter (region, år, kön) och, om användaren vill, ett exempelanrop märkt "inte testat". Be användaren klistra in resultatet om analysen ska fortsätta.

## Kodsäkerhet
Hårdkoda inga nycklar (de öppna API:erna ovan kräver inga). Lägg in paus mellan anrop för att hålla anropsgränser. Spara rådata och hämtningsdatum.

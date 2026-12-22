# Exempel: Ekonomiskt bistånd per stadsdel och åldersgrupp

*Syntetiskt exempel. Kommunen och alla tal är påhittade.*

## Uppdraget
> Norrby kommun (fiktiv, 9 000 invånare) vill publicera en tabell i årsredovisningen över antal hushåll med ekonomiskt bistånd 2025 per stadsdel (4 stadsdelar) och sökandens åldersgrupp (18–24, 25–44, 45–64, 65+). Uppgifterna kommer från socialtjänstens verksamhetssystem. Förra året publicerades samma tabell utan åldersgrupp, och kommuntotalen finns i Kolada.

## Hur skillen hanterar det

**1. Avgränsning.** Uppgifterna kommer från socialtjänsten, inte från särskild statistikverksamhet. Socialtjänstsekretess (26 kap. 1 § OSL, omvänt skaderekvisit) kan vara aktuell – frågan ställs till kommunjuristen. Skillen bedömer röjanderisken.

**2. Struktur (användaren delar bara cellstorlekar, inga personuppgifter).**

| Stadsdel | 18–24 | 25–44 | 45–64 | 65+ | Summa |
|---|---|---|---|---|---|
| Centrum | 14 | 41 | 22 | 4 | 81 |
| Norr | 6 | 19 | 11 | 1 | 37 |
| Söder | 2 | 9 | 7 | 0 | 18 |
| Bruket | 3 | 5 | 2 | 1 | 11 |

**3. Prövning (tröskel n = 5, kommunens egen regel).**
- Primärt känsliga: Centrum 65+ (4), Norr 65+ (1), Söder 18–24 (2), Bruket 18–24 (3), Bruket 45–64 (2), Bruket 65+ (1).
- Söder 65+ = 0: inte röjande i sig, men visar att ingen äldre i Söder har bistånd – pröva om det är känsligt (bedöms som låg risk).
- Differensrisk: Bruket-raden har summa 11 och fyra små celler – även med undertryckning går mycket att räkna fram. Förra årets tabell plus Kolada-totalen ger fler möjligheter till differenser.

**4. Föreslagen åtgärd (minst informationsförlust).** Slå ihop åldersgrupperna till 18–24, 25–44 och 45+ samt slå ihop Söder och Bruket till "Söder och Bruket". Då klarar alla celler gränsen (minsta cell: Söder och Bruket 18–24 = 5), men en cell precis på gränsen bör prövas mot förra årets tabell. Alternativ: publicera bara stadsdel, som förra året, och ålder för hela kommunen.

**5. Protokoll.** Fylls i enligt `templates/kontrollprotokoll.md`. Kvarstående risk bedöms som låg efter sammanslagning, med förbehåll för att andra tabeller i årsredovisningen (t.ex. bistånd per hushållstyp) inte har setts.

**6. Mänsklig granskning.** En kollega med statistikkompetens granskar, kommunjuristen bekräftar sekretessbedömningen och förvaltningschefen beslutar om publicering.

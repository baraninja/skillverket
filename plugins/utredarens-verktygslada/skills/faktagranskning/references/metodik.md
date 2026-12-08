# Metodik för faktagranskning

Fördjupning till SKILL.md.

## Innehåll
1. Plocka ut påståenden
2. Prioritera (granskningsvärde)
3. Granska siffror och statistik
4. Utlåtandeskalan med definitioner
5. Citat
6. Orsakssamband och forskningspåståenden
7. AI-genererad text

## 1. Plocka ut påståenden

Ett påstående är en avgränsad utsaga som kan vara sann eller falsk. Dela upp sammansatta meningar:

> "Sedan reformen 2022 har väntetiderna halverats och kostnaderna minskat."

blir (a) väntetiderna har halverats sedan 2022, (b) kostnaderna har minskat sedan 2022, (c) underförstått: förändringen beror på reformen.

Skriv om varje påstående entydigt: **vem/vad** – **mått** – **värde** – **period** – **population/geografi**. Om något av elementen saknas i texten är det i sig en iakttagelse ("period anges inte").

Typer som brukar missas:
- Underförstådda jämförelser ("högst i länet", "rekordmånga").
- Påståenden i diagram, bildtexter och fotnoter.
- Hänvisningar ("enligt SCB", "forskningen visar") – själva hänvisningen är ett påstående som ska kontrolleras.

## 2. Prioritera

Granskningsvärde är en bedömning, inte en poäng. Ställ tre frågor:

| Fråga | Hög | Låg |
|---|---|---|
| Centralt för budskap eller beslut? | Bär slutsatsen | Bakgrundsdetalj |
| Konsekvens om fel? | Påverkar beslut, enskilda, förtroende | Marginell |
| Varningstecken? | Rund eller anmärkningsvärd siffra, stor förändring, källa saknas, vag hänvisning, för bra för att vara sant | Allmänt känt och lätt kontrollerat |

Redovisa alltid vilka påståenden som valdes bort.

## 3. Granska siffror och statistik

Gå igenom för varje siffra:

- **Bas och nämnare.** Andel av vad? "30 procent av eleverna" – alla elever, elever i årskurs 9, de som svarade på enkäten?
- **Period.** Vilket år, vilken mätperiod? Kalenderår eller läsår? Är perioden vald så att förändringen ser större ut (basårseffekt)?
- **Definition.** Hur mäts begreppet? Definitioner ändras (tidsseriebrott). Jämförs lika definitioner?
- **Procent och procentenheter.** Från 10 till 15 procent är 5 procentenheter men 50 procents ökning.
- **Absoluta och relativa tal.** En fördubbling av en sällsynt händelse kan vara få fall.
- **Löpande och fasta priser.** Kostnadsjämförelser över tid kräver fasta priser eller angiven prisnivå.
- **Per capita.** Jämförelser mellan kommuner av olika storlek kräver normering.
- **Urval och osäkerhet.** Bygger siffran på en urvalsundersökning? Är skillnaden större än felmarginalen? Små tal varierar slumpmässigt.
- **Revideringar.** Preliminära siffror kan ha reviderats. Ange vilken version som kontrollerades.
- **Avrundning och summering.** Summerar delarna till helheten? Är räkneoperationen rätt?
- **Saknade värden.** Ett saknat eller sekretessmarkerat värde är inte noll.

Räkna om när det går. Har du inte kodexekvering: visa uträkningen steg för steg så att den kan kontrolleras, eller säg att den inte är gjord.

## 4. Utlåtandeskalan

Skalan är ordinal och gäller påståendet *i det sammanhang det används*.

| Utlåtande | Definition | Krav för att använda |
|---|---|---|
| **Stämmer** | Påståendet överensstämmer i allt väsentligt med förstahandskälla. Mindre avrundningar som inte ändrar innebörden accepteras. | Källa har jämförts i sessionen eller finns i underlaget. |
| **Stämmer delvis** | Kärnan stämmer, men något väsentligt saknas, är överdrivet eller förenklat, eller påståendet tas ur sitt sammanhang så att innebörden ändras. | Källa jämförd; avvikelsen beskrivs. |
| **Saknar stöd** | Ingen tillgänglig källa bekräftar påståendet, och avsändaren har inte angett någon. Det är inte visat vara fel. | Rimlig sökning gjord eller källan efterfrågad utan resultat. |
| **Felaktigt** | Förstahandskälla visar att påståendet är fel på en punkt som ändrar innebörden. | Källa jämförd; korrekt uppgift anges. |
| **Går inte att kontrollera** | Påståendet kan inte avgöras med tillgängliga källor eller verktyg (t.ex. intern uppgift, framtida förhållande, verktyg saknas). | Skälet anges, liksom hur kontroll kan göras. |

Beslutsregler:
- Tveksamt mellan två nivåer: välj den mer försiktiga och förklara.
- "Saknar stöd" och "går inte att kontrollera" är inte mildare former av "felaktigt". Formulera dem så att läsaren inte uppfattar dem så.
- Ett formellt korrekt påstående som ger fel bild (t.ex. vald basperiod) är "stämmer delvis".

## 5. Citat

- Kontrollera mot original: inspelning, protokoll, skriftligt uttalande.
- Kontrollera tillskrivning (vem sa det, när, i vilken roll).
- Är citatet förkortat på ett sätt som ändrar innebörden? Är det översatt?
- Citat som bara finns i andrahandskällor: "saknar stöd" tills originalet har hittats.

## 6. Orsakssamband och forskningspåståenden

- "Ledde till", "beror på", "tack vare" är orsakspåståenden. Kräver design som kan belägga orsak (experiment, kvasiexperiment) – se `effektutvardering`.
- "Forskningen visar" – vilken forskning? En studie, en översikt, en konsensus? Se `forskningsoversikt`.
- Relativ riskminskning utan absolut nivå är ofta vilseledande.

## 7. AI-genererad text

AI-text har typiska fel: påhittade referenser och DOI, felaktiga lagrum, inaktuella organisationsnamn, plausibla men obekräftade siffror och citat som aldrig yttrats. Granska därför **varje** referens och siffra, inte ett urval. En referens som inte går att hitta efter rimlig sökning bedöms "saknar stöd" och märks som möjligen påhittad.

## Metodkällor

IFCN:s principer (transparens om källor och metod, opartiskhet, rättelser) är förebild för dokumentationen. Lateral läsning (Wineburg & McGrew) och SIFT (Caulfield) beskriver hur man snabbt lämnar texten för att kontrollera mot andra källor. Utlåtandeskalan är AI-verkstadens rekommendation, inspirerad av etablerad praxis hos faktagranskande redaktioner.

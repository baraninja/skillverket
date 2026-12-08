# Metodik för analys av AI-användningsfall

## Innehåll

1. Från idé till problem
2. Bedömningskriterier
3. Risktriage
4. Kostnadsmodell
5. Portföljprioritering
6. Pilotdesign

Metoden är AI-verkstadens rekommendation. Den bygger på etablerad praxis för nyttoanalys (Diggs vägledning i nyttorealisering), alternativjämförelse med nollalternativ (som i HM Treasurys Green Book), principerna om att förstå problemet och AI:s begränsningar i UK AI Playbook och Digg/IMY:s riktlinjer för generativ AI. Den är inte en standard.

## 1. Från idé till problem

Översätt teknikidéer till problem med tre frågor:

| Idé (teknikspråk) | Fråga | Problem (verksamhetsspråk) |
|---|---|---|
| "En chattbot på webben" | Vad är det invånarna inte får i dag? | "Invånare väntar 20 minuter i telefon för enkla frågor om sophämtning; kontaktcenter hinner inte med svåra ärenden" |
| "AI som sammanfattar remissvar" | Vad är svårt med remissarbetet? | "Handläggare lägger flera dagar på att sammanställa 80 remissvar och riskerar att missa minoritetssynpunkter" |
| "AI i registraturen" | Vad går fel eller tar tid? | "Inkommande handlingar fördelas fel eller sent, vilket fördröjer handläggningen" |

Om svaret på "vad är problemet?" är "vi vill testa AI" – säg det öppet. Ett lärandeprojekt kan vara legitimt, men ska då bedömas som lärande, inte som effektivisering.

## 2. Bedömningskriterier

Bedöm på en tregradig skala (låg/medel/hög) med en mening motivering per kriterium. Siffror kan användas för sortering, men visa alltid delbedömningarna.

**Nytta**
- Problemets storlek (volym, tid, väntetid, felkostnad) – belagd eller uppskattad?
- Vem som får nytta – invånare, medarbetare, organisation – och om någon kan få det sämre.
- Strategisk koppling (mål, uppdrag, regleringsbrev, verksamhetsplan).

**Genomförbarhet**
- **Uppgiftens passform:** generativ AI är stark på att formulera, sammanfatta, översätta, strukturera och klassificera text; svag på exakt räkning, aktuella fakta utan källor, juridiska slutsatser och uppgifter där varje fel är allvarligt.
- **Data:** finns, åtkomliga, tillräcklig kvalitet, får användas för ändamålet.
- **Feltålighet:** kan fel upptäckas och rättas innan de når den enskilde? Granskar en människa varje utdata?
- **Teknik och förvaltning:** passar befintlig plattform och avtal, behövs integration, finns förvaltningsorganisation?
- **Organisation:** kompetens, acceptans, ägare med mandat.

**Risk** – se avsnitt 3.

**Kostnad** – se avsnitt 4.

## 3. Risktriage

Triagen avgör hur mycket mer bedömning som behövs, inte om fallet är lagligt.

| Signal | Triage |
|---|---|
| Internt stöd, inga personuppgifter eller sekretess, människa granskar allt, lätt att rätta fel | Låg – riktlinjer och AI-kunnighet räcker normalt |
| Personuppgifter, extern kommunikation (invånare), påverkar service eller arbetsmiljö | Förhöjd – riskbedömning med `ai-riskbedomning` före pilot, ofta DPIA |
| Påverkar beslut om enskilda, myndighetsutövning, känsliga personuppgifter, barn, rekrytering, utbildningsbedömning, förmåner | Hög – full riskbedömning, juridisk prövning, möjlig högrisk enligt AI-förordningen |

## 4. Kostnadsmodell

| Kostnadspost | Engång | Löpande | Kommentar |
|---|---|---|---|
| Förstudie, upphandling, juridik | x | | Ofta underskattat |
| Licenser per användare | | x | Kontrollera om befintliga avtal redan täcker |
| Förbrukning (tokens, anrop, lagring) | | x | Skalar med volym och längd på underlag; räkna på låg och hög volym |
| Integration och anpassning | x | x | Underhåll vid ändringar i verksamhetssystem |
| Test och utvärdering | x | x | Regressionstest vid modellbyten |
| Utbildning och stöd (AI-kunnighet) | x | x | |
| Förvaltning, uppföljning, incidenthantering | | x | |
| Granskningstid för medarbetare | | x | Granskning av AI-utdata tar tid – dra av från nyttan |

**Tokenkostnad – enkel uppskattning:** antal ärenden per år × genomsnittlig längd på indata och utdata (i tokens) × pris per token enligt leverantörens aktuella prislista. Ange intervall (låg/hög volym, kort/långt underlag). Svensk text ger ofta fler tokens per ord än engelsk. Räkna aldrig fram en exakt summa utan prisuppgift från användaren eller ett verktyg; visa i stället formeln och vad som behövs.

**Nytta i tid:** sparad tid = (tid i dag – tid med AI – granskningstid) × volym. Sparad tid är inte en besparing i kronor förrän den används till något annat eller leder till minskade kostnader; säg det. Se `nyttorealisering`.

## 5. Portföljprioritering

1. Lista idéerna med en mening problem och en mening lösning.
2. Bedöm nytta, genomförbarhet och risk (låg/medel/hög) med motivering.
3. Placera:
   - **Börja här** – hög nytta, hög genomförbarhet, låg eller förhöjd risk.
   - **Förbered** – hög nytta men data, juridik eller avtal saknas; ange vad som måste lösas.
   - **Pröva senare** – oklar nytta eller låg genomförbarhet; kan bli aktuellt.
   - **Avstå eller lös utan AI** – låg nytta, hög risk utan motsvarande nytta, eller ett bättre alternativ finns.
4. Redovisa beroenden (samma data, samma plattform) och vad portföljen lär organisationen.

Undvik att multiplicera poäng till ett "AI-index" – det döljer att en hög risk kan väga tyngre än all nytta.

## 6. Pilotdesign

- **Avgränsning:** ärendetyper, användargrupp, tidsperiod, vad som uttryckligen inte ingår.
- **Baslinje:** mät nuläget före start (tid, kvalitet, fel, nöjdhet) – annars går nyttan inte att visa.
- **Framgångskriterier** satta i förväg, gärna med lägsta godtagbara nivå.
- **Stoppkriterier:** t.ex. sekretessincident, systematiska fel för en grupp, felaktiga besked till invånare.
- **Kvalitetsbedömning:** stickprov bedömda av verksamhetsexperter, gärna blindat; för test av själva lösningen, se `ai-agentutvardering`.
- **Mänsklig kontroll:** vem granskar vad, med vilken tid och vilket mandat att avvika.
- **Efter piloten:** beslut om att avveckla, justera eller skala – och vem som fattar det.
- **Dokumentation:** prompter, modellversion, konfiguration och resultat, så att piloten kan upprepas och granskas.

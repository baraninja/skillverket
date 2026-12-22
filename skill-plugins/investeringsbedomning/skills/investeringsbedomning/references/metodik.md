# Metodik för investeringsbedömning

## Innehåll
1. Behovsprövning och investeringsprocess
2. Kapitalkostnader
3. Kalkylmetoder och formler
4. Internräntans fallgropar
5. Känslighet och risk
6. Prioritering av investeringsportfölj
7. Syntetiskt räkneexempel

## 1. Behovsprövning och investeringsprocess

Många kommuner och regioner arbetar med en stegvis process (praxis, varierar lokalt):
1. **Behovsanalys** – verksamheten beskriver behovet (prognos, lagkrav, tekniskt skick) utan att låsa lösningen.
2. **Lokalförsörjnings- eller förstudie** – alternativ inklusive nollalternativ, grov kalkyl.
3. **Inriktningsbeslut** – val av alternativ och ram.
4. **Projektering och genomförandebeslut** – fastare kalkyl, ofta efter upphandling.
5. **Uppföljning och efterkalkyl** – utfall mot kalkyl, erfarenheter.

Kontrollfrågor i behovsprövningen: Hur säker är prognosen (befolkningsprognosens osäkerhet ökar med tidshorisont och minskar med områdets storlek)? Kan befintliga lokaler nyttjas bättre? Finns kapacitet hos grannkommuner? Kan behovet vara tillfälligt (paviljonger, inhyrning)?

## 2. Kapitalkostnader

Kapitalkostnad = avskrivning + internränta.

- **Avskrivning (rak, per komponent):** `Avskrivning = Anskaffningsvärde för komponenten / nyttjandeperiod`. RKR R4 Materiella anläggningstillgångar styr redovisningen; organisationens riktlinjer anger komponenter och nyttjandeperioder. Mark skrivs inte av.
- **Internränta:** kalkylmässig ränta på bundet kapital, oftast `Internränta = Bokfört värde (vid årets början, eller genomsnitt) × internräntesats`. Ange vilken bas som används. SKR rekommenderar en sats årligen; kommunen beslutar själv.
- Internräntan är en intern fördelning mellan förvaltningar – på kommunnivå motsvaras den av faktiska räntekostnader och avkastningskrav. Den ska inte förväxlas med kalkylränta i en nuvärdeskalkyl, även om samma sats ibland används.

## 3. Kalkylmetoder och formler

Real kalkylränta *r*, år *t*, livslängd *n*.

```text
Nuvärdesfaktor för ett belopp:      1 / (1 + r)^t
Nuvärdesfaktor för lika årsbelopp:  (1 − (1 + r)^−n) / r
Nettonuvärde:                       NNV = −G + Σ_t (Inbetalning_t − Utbetalning_t) / (1 + r)^t + Restvärde / (1 + r)^n
Annuitet (årskostnad av G):         G × r / (1 − (1 + r)^−n)
Återbetalningstid (enkel):          G / årlig nettobesparing
Internränta (IRR):                  den ränta där NNV = 0 (löses numeriskt)
```

- För behovsinvesteringar utan intäkter: jämför **nuvärdeskostnad** (investering + nuvärde av alla driftkostnader − restvärde) eller **årskostnad** mellan alternativ som uppfyller samma behov.
- Räkna i fasta priser med real ränta, eller i löpande priser med nominell ränta – aldrig blandat.
- Livscykelperspektiv: ta med drift, underhåll, reinvesteringar och avveckling över hela livslängden (se `livscykelkostnad` för upphandlingsfallet).

## 4. Internräntans fallgropar

- Vid betalningsflöden som byter tecken flera gånger (t.ex. stor reinvestering mitt i perioden) kan det finnas flera internräntor eller ingen.
- IRR rangordnar fel mellan projekt av olika storlek eller livslängd – ett litet projekt kan ha hög IRR men liten nytta i kronor.
- IRR förutsätter implicit återinvestering till samma ränta.
- Använd därför IRR som komplement till nuvärde, aldrig ensamt.

## 5. Känslighet och risk

| Parameter | Typisk prövning |
|---|---|
| Investeringsutgift | +20 %, +50 % (tidigt skede); jämför med erfarenheter från egna projekt |
| Tidplan | 6–12 månaders försening (dubbla hyror, tillfälliga lösningar) |
| Ränta | ±1–2 procentenheter |
| Energi- och driftkostnader | ±25 % |
| Behov | Låg/hög befolkningsprognos – vad händer med lokaler som inte behövs? |
| Restvärde och alternativanvändning | Kan byggnaden användas till annat? |

Redovisa brytpunkter: "Alternativ B är billigast så länge investeringsutgiften inte överstiger X mnkr."

## 6. Prioritering av investeringsportfölj

Exempel på kriterier (egen rekommendation – anpassa till lokala riktlinjer):

| Kriterium | Fråga |
|---|---|
| Lagkrav och säkerhet | Krävs investeringen för att uppfylla lag eller myndighetskrav, eller av säkerhetsskäl? |
| Verksamhetsbehov | Hur säkert och hur stort är behovet? |
| Ekonomi | Årskostnad, driftkonsekvens, besparingspotential |
| Risk och mognad | Kalkylnivå, genomförandeförmåga, beroenden |
| Strategi | Koppling till mål och översiktsplan |

Pröva sedan hela planen: summa investeringar per år, självfinansieringsgrad (andel av investeringarna som finansieras med egna medel från resultat och avskrivningar), låneskuld, kapitalkostnadernas andel av driftbudgeten och påverkan på resultatmål. Redovisa vad som skjuts upp och konsekvensen av det.

## 7. Syntetiskt räkneexempel

*Påhittade siffror. Beräknat med kod 2026-12-08 vid framtagandet av skillen; avrundat.*

**A. Kapitalkostnader för en förskola, investering 60 mnkr** (mark ej medräknad), komponenter: stomme 30 mnkr/50 år, installationer 18 mnkr/25 år, ytskikt och inredning 12 mnkr/15 år. Internränta 2,75 % (exempelsats) på bokfört värde vid årets början.

| År | Avskrivning | Internränta | Kapitalkostnad |
|---|---|---|---|
| 1 | 2,12 | 1,65 | 3,77 |
| 2 | 2,12 | 1,59 | 3,71 |
| 3 | 2,12 | 1,53 | 3,65 |

Kapitalkostnaden är högst första åren och sjunker när bokfört värde minskar. Lägg till drift, underhåll och verksamhetskostnader för full driftkonsekvens. Som jämförelse är annuiteten för 60 mnkr över 30 år vid 2,75 % cirka 2,96 mnkr per år.

**B. Energiinvestering 2 mnkr som sparar 0,3 mnkr per år i 15 år.** Enkel återbetalningstid ≈ 6,7 år. Nuvärdesfaktor 15 år vid 3 % ≈ 11,94 → nuvärde av besparingen ≈ 3,58 mnkr, NNV ≈ +1,6 mnkr. IRR ≈ 12 %. Om besparingen bara blir 0,15 mnkr per år är NNV ≈ −0,2 mnkr – visa sådana brytpunkter.

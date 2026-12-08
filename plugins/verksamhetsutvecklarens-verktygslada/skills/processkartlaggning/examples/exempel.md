# Exempel: Bygglov för enbostadshus i Norrby kommun

*Syntetiskt exempel. Norrby kommun, alla siffror och personer är fiktiva. Exemplet visar arbetsgången, inte en verklig process.*

## Uppdraget

> Bygg- och miljönämnden i Norrby kommun har fått kritik för långa handläggningstider för bygglov. Förvaltningschefen ber en verksamhetsutvecklare kartlägga processen för bygglov för enbostadshus och föreslå förbättringar till nämndens sammanträde om tre månader. Underlag: ärendeexport för 2025 (412 ärenden), intervjuer med två bygglovshandläggare, en administratör och en byggnadsinspektör, samt kommunens rutin från 2021.

## Hur skillen hanterar det

**1. Avgränsning.** Start: ansökan registreras. Slut: beslut om bygglov expedierat till sökanden. Startbesked och slutbesked ingår inte (egen process). Mottagare: sökande privatpersoner. Värde för mottagaren: förutsägbar tid, begriplig information om vad som saknas, korrekt beslut.

**2. SIPOC (utdrag).**

| Leverantörer | Underlag | Process | Resultat | Mottagare |
|---|---|---|---|---|
| Sökande, e-tjänst | Ansökan, ritningar, situationsplan | 1. Registrera och fördela | Beslut om bygglov eller avslag | Sökande |
| Lantmäteri/GIS-enhet | Nybyggnadskarta | 2. Kontrollera fullständighet | Underrättelse till grannar (vid avvikelse) | Grannar och andra berörda |
| Grannar och berörda | Yttranden | 3. Pröva mot detaljplan och PBL | Faktura | Byggnadsnämnden (delegationsbeslut anmäls) |
| | | 4. Kommunicera vid avvikelse | | |
| | | 5. Fatta beslut, expediera, kungöra | | |

Krav: beslut inom tio veckor från fullständig ansökan, med möjlighet till förlängning (9 kap. 27 § plan- och bygglagen); avgiften reduceras om tidsfristen överskrids (12 kap. 8 a § samma lag). *Kontrollera aktuell lydelse.*

**3. Nuläge – simbana (utdrag, huvudflöde och vanligaste återflöde).**

| Steg | Bana | Aktivitet | Beslut och utfall | Nästa | Bearbetning | Väntan före nästa | Källa |
|---|---|---|---|---|---|---|---|
| 1 | Administratör | Registrera ansökan i ärendesystemet | – | 2 | 10–15 min (uppsk.) | median 4 arbetsdagar | Ärendeexport |
| 2 | Bygglovshandläggare | Kontrollera fullständighet | Komplett? Ja → 3, Nej → 2a | | 30–45 min (uppsk.) | – | Intervju |
| 2a | Bygglovshandläggare | Begära komplettering | – | 2 | 15 min (uppsk.) | median 19 kalenderdagar | Ärendeexport |
| 3 | Bygglovshandläggare | Pröva mot detaljplan | Avvikelse? Nej → 5, Ja → 4 | | 1–3 h (uppsk.) | – | Intervju |
| 4 | Bygglovshandläggare | Underrätta berörda (kommunicering) | – | 5 | 30 min (uppsk.) | minst den tid som anges i underrättelsen | Rutin |
| 5 | Bygglovshandläggare (delegat) | Fatta beslut, expediera, kungöra | – | Slut | 1 h (uppsk.) | – | Intervju |

Ärendeexporten visar att 61 % av ärendena behövde minst en komplettering. Ledtid från registrering till beslut: median 52 kalenderdagar, 90:e percentilen 118 dagar. *(Fiktiva siffror i exemplet. I ett riktigt uppdrag ska de komma från användarens data, och beräkningen redovisas.)*

**4. Mermaid-kod (kräver Mermaid-kompatibelt visningsverktyg; ej renderad här).**

```mermaid
flowchart LR
  subgraph ADM["Administratör"]
    A1["1. Registrera ansökan"]
  end
  subgraph BH["Bygglovshandläggare"]
    B2{"2. Komplett?"}
    B2a["2a. Begär komplettering"]
    B3{"3. Avvikelse från plan?"}
    B4["4. Underrätta berörda"]
    B5["5. Beslut och expediering"]
  end
  subgraph SOK["Sökande"]
    S1["Kompletterar"]
  end
  A1 --> B2
  B2 -->|Nej| B2a --> S1 --> B2
  B2 -->|Ja| B3
  B3 -->|Nej| B5
  B3 -->|Ja| B4 --> B5
```

**5. Analys.**
- **Tid:** Summa bearbetningstid för ett typärende utan avvikelse är cirka 3–5 arbetstimmar (uppskattning). Med median 52 kalenderdagars ledtid är flödeseffektiviteten låg – väntan dominerar. Den största enskilda väntan är kompletteringsloopen.
- **Överlämningar:** Registrering sker i genomsnitt 4 dagar efter inkomst på grund av en gemensam e-postlåda som töms två gånger i veckan.
- **Flaskhals:** Fullständighetskontrollen görs först när handläggaren tilldelas ärendet, ofta 1–2 veckor efter registrering. Sökanden får alltså veta sent vad som saknas.
- **Dubbelarbete:** Handläggarna för egna kalkylblad över tidsfrister eftersom ärendesystemet inte visar när tiofristen startade.
- **Nödvändiga steg:** Kommunicering med berörda vid avvikelse (steg 4) är rättsligt motiverad och är inte slöseri. Väntetiden där kan inte kortas under den tid som berörda ska få för att yttra sig.

**6. Förbättringslogg (utdrag).**

| Nr | Problem | Orsak | Förslag | Mått | Rättslig prövning? | Riskbedömning/samverkan? |
|---|---|---|---|---|---|---|
| 1 | Kompletteringar i 61 % av ärendena | Antagen: otydlig vägledning i e-tjänsten | Obligatoriska fält och checklista i e-tjänsten; prövas i tre månader | Andel ärenden med komplettering | Nej | Nej |
| 2 | Fullständighetskontroll sent | Belagd: tilldelning sker veckovis | Fullständighetskontroll inom 3 dagar av en roterande handläggare | Tid registrering → första kontakt | Nej | Ja – ändrade arbetsuppgifter |
| 3 | Egna kalkylblad för tidsfrister | Belagd: systemet saknar fältet | Begär fält för fristens startdatum i ärendesystemet | Antal parallella listor | Nej | Nej |

**7. Mänsklig granskning.** Handläggarna och administratören granskar kartan. Förvaltningens jurist granskar att förslag 2 inte påverkar delegationsordningen. Förslag 2 riskbedöms tillsammans med skyddsombud och behandlas i samverkansgruppen innan beslut.

## Formuleringsexempel för sammanfattningen

> Kartläggningen bygger på ärendedata för 2025 och intervjuer med fyra medarbetare, och kartan har granskats av medarbetarna. Den största delen av ledtiden består av väntan, framför allt i samband med kompletteringar. Tre förbättringar föreslås för prövning under våren; effekten mäts som andel ärenden med komplettering och tid till första kontakt med sökanden. Bearbetningstiderna är uppskattningar och bör mätas under prövoperioden.

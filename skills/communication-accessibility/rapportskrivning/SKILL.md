---
name: rapportskrivning
description: Stödjer skrivandet av rapporter i offentlig verksamhet – disposition med sammanfattning, inledning, metod, resultat, analys, slutsatser och rekommendationer, hållbar argumentation, tydlig åtskillnad mellan resultat och tolkning, figurer och tabeller, referenser och kortrapportformat – enligt Myndigheternas skrivregler och klarspråk. Används när någon ska skriva, strukturera, granska eller förbättra en rapport, utredningsrapport, uppföljningsrapport, utvärderingsrapport, kartläggning, förstudie eller PM, eller när ett utkast känns rörigt och slutsatserna inte hänger ihop med resultaten. Pekar på tillgänglighetskrav för Word och PDF.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.2
  language: sv
---

# Rapportskrivning

Hjälper dig att skriva rapporter som är lätta att läsa, där slutsatserna följer av resultaten och där läsaren kan se vad som är fakta, tolkning och förslag.

## När skillen passar

- Disposition och skrivplan för en ny rapport.
- Utkast till kapitel: inledning, metod, resultat, analys, slutsatser, rekommendationer.
- Granskning av ett utkast: struktur, argumentation, röd tråd, språk, tabeller och figurer.
- Omarbetning av en lång rapport till kortrapport.

**Inte för:** själva analysen eller utredningsmetoden (`utredningsmetodik`, `statistisk-analys`, `tematisk-analys`, `forskningsoversikt`), sammanfattning på en sida för ledningen (`ledningssammanfattning`), formella beslutsunderlag (`beslutsunderlag`, `tjansteskrivelse`), tillgänglighetsgranskning av färdiga dokument (`tillganglighetsgranskning`), diagramdesign i detalj (`statistikvisualisering`), klarspråksbearbetning av enskilda texter (`klarsprak`).

## Grundregler

1. **Resultat är inte tolkning.** Håll isär vad som observerats eller mätts (resultat), vad det kan betyda (analys) och vad som bör göras (rekommendation). Läsaren ska kunna ta ställning till varje led.
2. **Inga påhittade uppgifter.** Fyll aldrig i resultat, siffror, citat eller referenser som inte finns i underlaget. Markera luckor tydligt ("[resultat från enkät saknas]").
3. **Slutsatser måste ha täckning.** Varje slutsats ska kunna spåras till resultat i rapporten. Rekommendationer ska kunna spåras till slutsatser.
4. **Skriv för läsaren.** Klarspråk är ett lagkrav för myndigheter (språklagen 11 §). Viktigast först, aktiva verb, förklarade facktermer.

## Arbetsgång

### 1. Klargör läsare, syfte och format

Vem läser och vad ska de göra med rapporten (besluta, lära, följa upp, informera sig)? Vilken omfattning passar? Finns organisationens rapportmall och grafiska profil (se `grafisk-profil`)? Välj format:

| Behov | Format |
|---|---|
| Underlag för beslut, kort tid | Kortrapport eller PM (4–10 sidor), se `templates/kortrapport.md` |
| Utredning, utvärdering, uppföljning | Fullständig rapport, se `templates/rapportdisposition.md` |
| Löpande läge | Statusrapport (avvikelser, beslut som behövs) |

### 2. Gör en disposition

Standarddisposition för en utredande rapport:

1. **Sammanfattning** – fristående, slutsatserna först (skrivs sist).
2. **Inledning** – bakgrund, syfte, frågeställningar, avgränsningar, läsanvisning.
3. **Metod och underlag** – hur frågorna har besvarats, vilka data, urval, begränsningar.
4. **Resultat** – vad som har kommit fram, ordnat efter frågeställningarna.
5. **Analys** – tolkning, jämförelser, förklaringar, alternativa förklaringar.
6. **Slutsatser** – svar på frågeställningarna.
7. **Rekommendationer** – vad som bör göras, av vem.
8. **Referenser och bilagor.**

Kombinera resultat och analys per frågeställning när det gör texten lättare att följa – men markera ändå vad som är resultat och vad som är tolkning. Fördjupning: `references/metodik.md`.

### 3. Bygg argumentationen

För varje slutsats: påstående → belägg (resultat, källa) → resonemang som kopplar ihop dem → förbehåll och motargument. Pröva: Följer slutsatsen av resultaten? Finns andra förklaringar? Är slutsatsen starkare än underlaget? Se `references/metodik.md` avsnitt 2.

### 4. Skriv – eller hjälp användaren skriva

- Skriv eller bearbeta kapitel för kapitel; börja ofta med metod och resultat.
- Följ Myndigheternas skrivregler för form (siffror, förkortningar, citat, referenser) – se `references/svensk-kontext.md`.
- Tabeller och figurer: varje tabell och figur ska ha nummer, beskrivande rubrik, källa och kommenteras i texten. Välj tabell när läsaren behöver exakta värden och figur när mönstret är viktigast. Fördjupning: `statistikvisualisering`.
- Referenser: konsekvent referenssystem; bara källor som faktiskt använts och som finns i underlaget eller har kontrollerats.

### 5. Granska

Gå igenom `references/kvalitetskriterier.md`. Vid granskning av ett befintligt utkast: lämna konkreta förslag med motivering, ordnade efter betydelse – struktur och argumentation före språkdetaljer.

### 6. Tillgänglighet och publicering

Rapporter som publiceras digitalt ska vara tillgängliga enligt lagen (2018:1937) om tillgänglighet till digital offentlig service. I Word: använd formatmallar för rubriker, alternativtext för bilder, riktiga tabeller med rubrikrader, tillräcklig kontrast och läsordning. Kontrollera PDF-exporten (taggad PDF). Detaljerad granskning: `tillganglighetsgranskning`.

## Visuell produktion

Den här skillen handlar om innehåll och struktur. Layout och produktion av ett Word-dokument, med formatmallar, innehållsförteckning, figurtexter och faktarutor, görs med `dokumentdesign`.

## Leverans

Beroende på uppdrag: disposition med innehåll per kapitel, utkast till kapitel med markerade luckor, eller granskningskommentarer i prioritetsordning. Avsluta med vad som behöver kontrolleras av en människa.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: sammanfattningen är fristående; syfte och frågeställningar besvaras i slutsatserna; resultat och tolkning är åtskilda; alla siffror och referenser finns i underlaget; tabeller och figurer har rubrik och källa.

## Mänsklig granskning

Ange att: (1) ansvarig utredare kontrollerar att alla resultat och siffror stämmer mot underlaget, (2) en kollega med sakkunskap granskar argumentation och slutsatser (intern granskning eller extern läsare vid viktiga rapporter), (3) referenser kontrolleras mot originalkällorna, (4) tillgängligheten kontrolleras före publicering.

## Referensfiler

- `references/metodik.md` – disposition, argumentation, resultat kontra tolkning, tabeller och figurer, kortrapport.
- `references/svensk-kontext.md` – Myndigheternas skrivregler, klarspråk, tillgänglighet, offentlighet och arkiv.
- `references/kvalitetskriterier.md` – checklista för egen text och granskning.
- `templates/rapportdisposition.md` och `templates/kortrapport.md` – mallar.
- `examples/exempel.md` – exempel: granskning av uppföljningsrapport om sommarjobb.
- `references/kallor.md` och `references/skillverket-principer.md`.

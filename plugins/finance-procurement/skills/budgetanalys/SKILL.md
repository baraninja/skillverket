---
name: budgetanalys
description: Stödjer budgetanalys och ekonomisk uppföljning i kommun, region och statlig myndighet – budget mot utfall, avvikelseanalys, helårsprognos, volym- och priseffekter, kostnadsdrivare, åtgärder vid underskott, balanskravet, resultatreserv, finansiella mål för god ekonomisk hushållning, skatteunderlagsprognoser och statsbidrag, samt anslag, anslagssparande och avgifter för statliga myndigheter. Används när någon säger "månadsuppföljning", "budgetavvikelse", "prognos för helåret", "varför går vi back", "delårsrapport", "budgetunderlag", "ekonomisk rapport till nämnden", "anslagsuppföljning" eller "underskott – vilka åtgärder". Räknar bara på underlag som finns och märker antaganden.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Budgetanalys och ekonomisk uppföljning

Hjälper dig att förstå varför ekonomin avviker från budget, vad helåret troligen landar på och vad som kan göras – och att förklara det begripligt för nämnd, styrelse eller myndighetsledning.

## När skillen passar

- Månads- eller tertialuppföljning: budget mot utfall, avvikelser och förklaringar.
- Helårsprognos och känslighet i prognosen.
- Analys av volym-, pris- och strukturförklaringar och kostnadsdrivare.
- Ekonomiavsnitt i delårsrapport, årsredovisning eller rapport till nämnd.
- Underlag för budgetarbete: ramar, förutsättningar, skatteintäkter, statsbidrag, demografi.
- Statliga myndigheter: anslagsuppföljning, sparande och kredit, avgiftsbelagd verksamhet, budgetunderlag.

**Inte för:** kostnadsberäkningar av en tjänst eller självkostnad (`kostnadsanalys`), lönsamhet för investeringar (`investeringsbedomning`), samhällsekonomisk kalkyl (`kostnadsnyttoanalys`), jämförelser med andra kommuner (`kommunanalys`, `kostnadsjamforelse`), demografiska prognoser (`demografisk-analys`, `prognosmetodik`), verksamhetsmål och indikatorer (`verksamhetsuppfoljning`), bokslutsarbete och redovisningsfrågor som kräver redovisningsekonom.

## Grundregler

1. **Bara underlagets siffror.** Räkna på data som användaren lämnat eller som du hämtat med verktyg i sessionen. Har du inte kunnat räkna (saknat kalkylverktyg, för stort underlag) – säg det. Hitta aldrig på utfall, budget eller prognosvärden.
2. **Avvikelse är inte förklaring.** En avvikelse ska förklaras med orsak (volym, pris, struktur, periodisering, engångsposter, beslut). Märk vad som är belagt och vad som är hypotes som verksamheten ska bekräfta.
3. **Periodisering först.** Kontrollera om avvikelsen beror på att budgeten är jämnt fördelad men kostnaderna inte (semester, fakturering, statsbidrag som bokas i klump) innan du drar slutsatser om helåret.
4. **Prognos är ett intervall.** Ange huvudscenario och vad som kan ändra det. Undvik falsk precision – avrunda till en nivå som underlaget bär.
5. **Rätt regelverk.** Kommuner och regioner följer kommunallagen och lagen (2018:597) om kommunal bokföring och redovisning; statliga myndigheter budgetlagen, anslagsförordningen, avgiftsförordningen och förordningen (2000:605). Blanda inte.

## Arbetsgång

| Behov | Leverans |
|---|---|
| Snabb förklaring till en avvikelse | Några meningar plus de frågor som behöver svar |
| Månads-/tertialuppföljning | Avvikelsetabell, förklaringar, prognos, åtgärder (mall `templates/ekonomisk-uppfoljning.md`) |
| Fördjupad analys | Volym-/prisanalys, kostnadsdrivare över tid, scenarier och åtgärdsplan |

### 1. Förstå underlaget
Vilken organisation (kommun/region/stat), vilken nivå (nämnd, verksamhet, enhet), vilken period och vilket budgetbegrepp (nettokostnad, ram, anslag)? Finns tidigare prognos? Är budgeten periodiserad? Fråga bara om det som inte går att anta – och säg vad du antar.

### 2. Beräkna avvikelser
Budget – utfall för perioden och ackumulerat, i kronor och procent. Sortera efter storlek i kronor, inte procent. Ta med jämförelse mot samma period föregående år när det finns. Se `references/metodik.md` avsnitt 1.

### 3. Förklara
Dela upp de stora avvikelserna i:
- **Volym** (fler brukare, elever, ärenden, timmar),
- **Pris/kostnad per enhet** (löner, avtal, index, köpt verksamhet, vikarier, övertid),
- **Struktur/mix** (tyngre ärenden, dyrare insatsformer),
- **Periodisering och engångsposter**,
- **Intäkter** (statsbidrag, avgifter, ersättningar).

Volym- och priseffekter: formler i `references/metodik.md` avsnitt 2. Kostnadsdrivare: avsnitt 3.

### 4. Gör helårsprognos
Utgå från ackumulerat utfall, kända förändringar och säsongsmönster – inte bara linjär uppräkning. Redovisa antagandena och ett intervall eller alternativa scenarier. Se `references/metodik.md` avsnitt 4.

### 5. Koppla till styrningen
- Kommun/region: konsekvens för balanskravet, finansiella mål och riktlinjer för god ekonomisk hushållning, eventuell resultatreserv. Se `references/svensk-kontext.md`.
- Stat: anslagsutrymme, sparande och kredit, informationsplikt om anslaget befaras bli otillräckligt, avgiftsbelagd verksamhet.

### 6. Åtgärder
Föreslå åtgärder med effekt i kronor och tid, genomförbarhet och konsekvenser för verksamheten (länka `konsekvensanalys`). Skilj mellan åtgärder som förvaltningen kan besluta och sådana som kräver politiskt beslut eller regeringens beslut.

## Leverans till nämnd eller ledning

Börja med det viktigaste: prognos för helåret, de 3–5 största avvikelserna med orsak, åtgärder och beslut som behövs. Tabeller med avrundade belopp (tkr eller mnkr). Diagram över utfall mot budget över tid när det hjälper (`statistikvisualisering`). Klarspråk: undvik ekonomjargong eller förklara den.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: summor stämmer, tecken (+/–) är konsekventa och förklarade, varje förklaring är märkt som belagd eller hypotes, prognosens antaganden syns.

## Mänsklig granskning

Ange alltid att: (1) **controller eller ekonom** stämmer av siffror mot ekonomisystemet och prognosen, (2) **verksamhetschef** bekräftar förklaringar och åtgärder, (3) **ekonomichef/redovisningsansvarig** bedömer frågor om periodisering, balanskravsutredning, resultatreserv eller avgiftsöverskott, och (4) åtgärder som påverkar brukare eller personal konsekvensanalyseras innan beslut.

## Referensfiler

- `references/metodik.md` – avvikelseanalys, volym/pris, kostnadsdrivare, prognosmetoder, vanliga fel. Läs vid steg 2–4.
- `references/svensk-kontext.md` – kommunallagen 11 kap., balanskrav, resultatreserv, delårsrapport, skatteunderlag, statsbidrag; statens anslags- och avgiftsregler, budgetunderlag.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan eller ska göra.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.
- `templates/ekonomisk-uppfoljning.md` – mall för uppföljning med prognos.
- `examples/exempel.md` – exempel: socialnämnden i Norrby kommun, augustiprognos (syntetiskt).

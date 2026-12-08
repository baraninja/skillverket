---
name: kostnadsanalys
description: Gör kostnadsanalyser för kommun, region och statlig myndighet – kostnadsbegrepp (direkta och indirekta, fasta och rörliga, marginalkostnad, alternativkostnad), fullständig kostnadskalkyl och självkostnad för taxor och avgifter (självkostnadsprincipen i kommunallagen, full kostnadstäckning i avgiftsförordningen), fördelning av overhead, aktivitetsbaserad kalkyl, styckkostnader som kostnad per brukare, elev eller ärende, kostnad för en process och användning av Räkenskapssammandraget och Kolada. Används när någon frågar "vad kostar det", "kostnad per brukare", "självkostnadskalkyl", "räkna fram taxan", "vad kostar ett ärende", "vad sparar vi om vi lägger ned", "overhead" eller "varför är våra kostnader högre". Redovisar fördelningsval och osäkerhet och hittar aldrig på belopp.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Kostnadsanalys

Hjälper dig att räkna fram och förklara vad en verksamhet, en tjänst, en process eller ett beslut kostar – med de kostnadsbegrepp som passar frågan och med öppet redovisade fördelningsval.

## När skillen passar

- Kostnad för en tjänst, insats eller verksamhet (totalt och per enhet).
- Självkostnadskalkyl som underlag för taxor och avgifter.
- Vad sparas eller kostar en förändring (nedläggning, utökning, ändrat arbetssätt)?
- Kostnad för en process eller ett ärende.
- Tolkning av kostnadsuppgifter från RS och Kolada inför jämförelser.

**Inte för:** budgetuppföljning och prognoser (`budgetanalys`), investeringskalkyler över tid (`investeringsbedomning`), samhällsekonomiska kalkyler med nyttor (`kostnadsnyttoanalys`), livscykelkostnad vid upphandling (`livscykelkostnad`), jämförelser av kostnadsnivåer mellan kommuner (`kostnadsjamforelse`, `kommunanalys`), rättslig prövning av om en taxa är laglig (jurist).

## Grundregler

1. **Frågan styr kostnadsbegreppet.** "Vad kostar det?" har olika svar beroende på om frågan gäller taxa (självkostnad), ett beslut på marginalen (undvikbara kostnader) eller jämförelse (enhetlig fördelning). Säg vilket begrepp du använder och varför.
2. **Fördelningsval ska synas.** Overhead, lokaler och gemensamma resurser fördelas med nycklar som är val, inte fakta. Redovisa nycklarna och hur resultatet ändras med andra rimliga val.
3. **Undvikbara kostnader är inte samma som fördelade kostnader.** En nedläggning sparar bara det som faktiskt försvinner. Fördelad overhead finns ofta kvar.
4. **Inga påhittade belopp.** Räkna på användarens underlag eller data hämtade i sessionen. Märk antaganden. Utan kalkylverktyg: håll beräkningen enkel och visa den.
5. **Jämförbarhet före slutsats.** Kostnad per enhet kan skilja sig på grund av definitioner, fördelning och kvalitet. Pröva det innan någon kallas dyr eller billig.

## Arbetsgång

| Behov | Leverans |
|---|---|
| Snabb uppskattning | Kostnadsbegrepp, grov beräkning med antaganden, osäkerhet |
| Standard | Kalkyl enligt `templates/kostnadskalkyl.md` med fördelningsnycklar och känslighet |
| Fördjupad | Aktivitetsbaserad kalkyl, processkostnad eller självkostnadskalkyl för taxa med dokumentation |

### 1. Klargör frågan och objektet
Kostnadsobjekt (tjänst, enhet, process, ärende, brukare), period, organisatorisk avgränsning och syfte (taxa, beslut, jämförelse, uppföljning). Välj kostnadsbegrepp ur tabellen i `references/metodik.md` avsnitt 1.

### 2. Samla kostnader
Utgå från ekonomisystemets utfall per ansvar och kostnadsslag: personal (inklusive PO-pålägg), köpt verksamhet, lokaler, material, IT, kapitalkostnader (avskrivning och internränta), gemensamma kostnader. Skilj direkta från indirekta.

### 3. Fördela indirekta kostnader
Välj nycklar som speglar resursförbrukningen (tid, ärenden, ytor, årsarbetare). Vid stor andel overhead eller varierande resursförbrukning: överväg aktivitetsbaserad kalkyl (`references/metodik.md` avsnitt 3).

### 4. Beräkna enhetskostnad
Total kostnad / volym. Ange volymmåttet exakt (beviljade eller utförda timmar, inskrivna eller närvarande elever). Kostnad per brukare kan räknas som enkelt genomsnitt eller med KPB-metoden (individrelaterad kostnadsredovisning, SKR) – säg vilket.

### 5. Kostnad för en process (vid behov)
Kartlägg aktiviteter och tidsåtgång (`processkartlaggning`), multiplicera med kostnad per timme för respektive roll och lägg till systemkostnader och väntetidernas följdkostnader om de är relevanta.

### 6. Självkostnad för taxa (vid behov)
Följ `references/svensk-kontext.md`: vilka kostnader som får ingå, kapitalkostnader, periodisering och hantering av över- och underskott. Kommuner: självkostnadsprincipen (2 kap. 6 § kommunallagen) sätter ett tak, inte ett golv. Statliga myndigheter: full kostnadstäckning (5 § avgiftsförordningen) och samråd med Statskontoret (7 §).

### 7. Känslighet och tolkning
Visa hur resultatet ändras med andra fördelningsnycklar, volymer och antaganden. Jämför med RS och Kolada bara efter kontroll av definitioner (`references/svensk-kontext.md`).

## Leverans

1. Svar på frågan, med kostnadsbegrepp och storleksordning.
2. Kalkyl: kostnadsposter, källor, fördelningsnycklar, volym, enhetskostnad.
3. Känslighet och osäkerhet.
4. Tolkning och förbehåll (jämförbarhet, undvikbarhet).
5. Vad som behöver kontrolleras och av vem.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: kostnadsbegrepp angivet, nycklar redovisade, summor stämmer, undvikbara och fördelade kostnader inte blandade, inga påhittade belopp.

## Mänsklig granskning

Ange alltid att: (1) **ekonom/controller** kontrollerar underlaget, nycklarna och kapitalkostnaderna, (2) **verksamhetsföreträdare** bekräftar tidsåtgång och volymer, (3) **jurist** granskar taxekonstruktion och om kostnaderna får ingå i avgiftsuttaget (speciallagar kan ha egna regler), och (4) beslut om nedläggning eller besparing konsekvensanalyseras (`konsekvensanalys`).

## Referensfiler

- `references/metodik.md` – kostnadsbegrepp, fullständig kalkyl, fördelning, aktivitetsbaserad kalkyl, enhets- och processkostnad, fallgropar. Läs vid steg 1–5.
- `references/svensk-kontext.md` – självkostnadsprincipen, avgiftsförordningen, kapitalkostnader, KPB, RS och Kolada.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan eller ska göra.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.
- `templates/kostnadskalkyl.md` – mall för kostnadskalkyl.
- `examples/exempel.md` – exempel: kostnad per bygglovsärende i Norrby kommun (syntetiskt).

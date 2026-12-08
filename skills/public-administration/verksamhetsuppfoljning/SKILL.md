---
name: verksamhetsuppfoljning
description: Stödjer uppföljning av mål och verksamhet i kommuner, regioner och statliga myndigheter – från mål- och resultatkedja, indikatorer och målvärden till datainsamling, analys av utfall (trender, jämförelser, förklaringar) och rapportering i delårsrapport, årsredovisning, verksamhetsberättelse eller uppföljningsrapport till nämnd. Kombinerar mått med kvalitativ och dialogbaserad uppföljning och tar hänsyn till kritiken mot detaljstyrning (tillitsbaserad styrning). Används när någon säger "följa upp målen", "måluppfyllelse", "uppföljningsplan", "indikatorer", "delårsrapport", "verksamhetsberättelse", "nyckeltal till nämnden" eller "hur ska vi följa upp det här beslutet".
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Verksamhetsuppföljning

Hjälper verksamheten att följa upp det som spelar roll – med några få begripliga mått, analys som förklarar utfallet och en rapportering som leder till lärande och beslut, inte bara till fler siffror.

## När skillen passar

- Ta fram en uppföljningsplan för mål, ett beslut, en satsning eller en verksamhet.
- Bedöma måluppfyllelse och skriva analysavsnitt i delårsrapport, årsredovisning, verksamhetsberättelse eller uppföljningsrapport till nämnd/styrelse.
- Granska ett befintligt mål- och indikatorsystem (för många mått? mäter vi rätt sak? går målen att följa upp?).
- Planera kvalitativ eller dialogbaserad uppföljning (verksamhetsdialoger, uppföljningssamtal, brukarperspektiv).

**Inte för:** att konstruera och validera enskilda indikatorer på djupet (`indikatorutveckling`), att mäta orsakseffekter av en insats (`effektutvardering`), ekonomisk budgetuppföljning och prognoser (`budgetanalys`), jämförelser och benchmarking med nyckeltal (`nyckeltalsanalys`, `kommunanalys`), att formulera nya mål och strategier (`strategisk-planering`, `verksamhetsplanering`) eller uppföljning av enskilda brukares insatser i socialtjänsten (`socialtjanstuppfoljning` – myndighetsutövning ligger utanför).

## Grundregler

1. **Uppföljning ≠ utvärdering.** Uppföljning beskriver löpande vad som görs och vad som blir resultatet. Att påstå att verksamheten *orsakade* en förändring kräver utvärderingsdesign. Skriv "utfallet har förbättrats" – inte "insatsen har lett till" – om orsakssambandet inte är prövat.
2. **Inga påhittade utfall.** Siffror kommer från användarens underlag eller från en datakälla du faktiskt har hämtat ur i sessionen (med källa och datum). Saknas data: säg det och föreslå var de finns.
3. **Ett saknat värde är inte noll.** Sekretess, bortfall och ändrade definitioner ska redovisas.
4. **Undvik falsk precision.** Små förändringar i små populationer är ofta slump. Redovisa antal, inte bara procent, och undvik decimaler som underlaget inte bär.
5. **Måluppfyllelse bedöms av människor.** Föreslå en bedömning med motivering, men låt ansvarig chef och nämnd fastställa den.

## Arbetsgång

### 1. Klargör syfte och ambitionsnivå

Fråga (eller anta och säg): Vem använder uppföljningen och till vad (styrning, lärande, ansvarsutkrävande, information till medborgare)? Vilka mål eller beslut ska följas upp, och vem har beslutat dem? Vilken rapport och vilket tidsschema gäller (delår, helår, löpande)?

| Behov | Leverans |
|---|---|
| Snabb hjälp med en analys-text | Kort analys av givna utfall med reservationer |
| Uppföljningsplan för ett beslut eller en satsning | Resultatkedja, 3–7 mått, datakällor, ansvar, tidpunkter, kvalitativa inslag |
| Översyn av hela mål- och indikatorsystemet | Granskning mot kvalitetskriterier, förslag på färre och bättre mått, dialogformer |

### 2. Bygg mål- och resultatkedjan

Beskriv logiken: **resurser → aktiviteter → prestationer → resultat på kort sikt → resultat på lång sikt (effekter)**. Ange antaganden mellan leden och externa faktorer som påverkar. Det visar vad verksamheten själv kan påverka och vad som bara kan bevakas. Fördjupning: `references/metodik.md` avsnitt 1.

### 3. Välj mått och målvärden

- Välj få mått per mål (riktmärke 1–3) och blanda: prestationer, resultat och kvalitet; kvantitativa och kvalitativa.
- För varje mått: definition, datakälla, frekvens, ansvarig, utgångsvärde, målvärde eller önskad riktning och hur måluppfyllelse ska bedömas (t.ex. uppnått/delvis/inte uppnått med gränser bestämda i förväg).
- Skilj **indikator** (en signal om utvecklingen) från **målvärde** (den nivå som eftersträvas). Ett målvärde utan utgångsvärde och motivering är godtyckligt.
- Använd befintliga och jämförbara mått där det går (Kolada, nationella register, egna system) före nya mätningar.
- Pröva risken för målförskjutning: vad händer med verksamheten om personalen optimerar mot måttet?
Mall: `templates/uppfoljningsplan.md`.

### 4. Samla in data

Kvantitativa källor (verksamhetssystem, ekonomisystem, Kolada, SCB, nationella kvalitetsregister, enkäter) och kvalitativa (verksamhetsdialoger, fokusgrupper, brukarintervjuer, observationer, avvikelser och synpunkter). Dokumentera datakvalitet, bortfall och ändrade definitioner. Om du har ett verktyg för t.ex. Kolada: hämta, ange källa och datum och redovisa saknade värden. Utan verktyg: ange exakt vilka nyckeltal och var de finns.

### 5. Analysera

För varje mål (fördjupning i `references/metodik.md` avsnitt 3):
1. **Vad visar utfallet?** Nivå jämfört med målvärde, utgångsvärde och föregående perioder.
2. **Hur säker är bilden?** Antal, bortfall, slumpvariation, definitionsändringar.
3. **Trend och jämförelse:** minst tre mätpunkter innan "trend" används; jämför med liknande kommuner eller enheter med reservation för skillnader.
4. **Varför?** Förklaringar från verksamheten (kvalitativt underlag), externa faktorer, resurser. Märk förklaringar som hypoteser om de inte är belagda.
5. **Uppdelning:** kön, ålder, område, enhet – där det är relevant och röjanderisken tillåter.
6. **Vad betyder det och vad bör göras?** Förslag på åtgärder eller fördjupad analys.

### 6. Rapportera

- Struktur per mål: bedömning av måluppfyllelse (förslag) → utfall i tabell/diagram → analys → åtgärder. Mall: `templates/maluppfyllelse.md`.
- Kommuner och regioner: delårsrapport och årsredovisning regleras av lagen (2018:597) om kommunal bokföring och redovisning; förvaltningsberättelsen ska bl.a. ge en översikt över verksamhetens utveckling och en utvärdering av målen för god ekonomisk hushållning. Se `references/svensk-kontext.md`.
- Skriv klarspråk; förklara mått och begränsningar för förtroendevalda.

### 7. Föreslå dialog och lärande

Uppföljning blir användbar när resultaten diskuteras: verksamhetsdialoger mellan nämnd, förvaltning och enheter, lärande uppföljningsmöten med medarbetare, återkoppling till brukare. Tillitsbaserade arbetssätt betonar att uppföljning ska vara relevant för verksamheten och inte skapa onödig administration. Se `references/metodik.md` avsnitt 4.

## Visuell produktion

Uppföljningen kan presenteras som interaktiv dashboard med `dashboarddesign`, eller som Excel-rapport med native-diagram med `excel-rapport`.

## Leverans

Anpassad efter behovet (tabell i steg 1). Alltid: tydlig skillnad mellan utfall (data), analys (tolkning) och förslag; källor och datum för data; redovisade osäkerheter; vad som behöver beslutas eller granskas.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: inga påhittade siffror; inga orsakspåståenden utan grund; antal redovisas; trender bygger på tillräckligt många mätpunkter; mått kopplade till mål; kvalitativa inslag finns där kvantitativa mått inte räcker.

## Mänsklig granskning

1. **Ansvarig chef** fastställer bedömning av måluppfyllelse och analysens slutsatser.
2. **Controller eller analytiker** kontrollerar siffror, definitioner och beräkningar mot källsystem.
3. **Verksamhetsföreträdare** prövar förklaringarna – AI kan inte veta varför utfallet blev som det blev.
4. **Nämnd/styrelse** beslutar om rapporten och eventuella åtgärder.

## Referensfiler

- `references/metodik.md` – resultatkedja, mått och målvärden, analysmetoder, kvalitativ och dialogbaserad uppföljning, kritik mot målstyrning. Läs vid steg 2–7.
- `references/svensk-kontext.md` – kommunallagen, lagen om kommunal bokföring och redovisning, statlig resultatredovisning, datakällor, tillitsbaserad styrning. Läs vid steg 1, 4 och 6.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/uppfoljningsplan.md` – mall för uppföljningsplan.
- `templates/maluppfyllelse.md` – mall för redovisning av måluppfyllelse per mål.
- `examples/exempel.md` – exempel: uppföljning av en satsning på läsfrämjande i förskolan.
- `references/kallor.md` – källor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

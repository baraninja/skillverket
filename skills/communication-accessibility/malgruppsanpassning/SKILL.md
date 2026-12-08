---
name: malgruppsanpassning
description: Anpassar innehåll från offentlig sektor till olika målgrupper och kanaler – förtroendevalda, invånare, professionella, media, barn och unga, personer som behöver lättläst eller information på andra språk. Gör målgruppsanalys, väljer språk, ton, kunskapsnivå och kanal, tar fram sammanfattningar på olika nivåer och kontrollerar med en trohetskontroll att fakta, siffror och viktiga reservationer finns kvar i varje version. Används när någon vill "göra om rapporten för invånare", skriva en version för nämnden eller pressen, förklara något för barn, anpassa information till nyanlända eller undrar hur samma budskap ska nå olika grupper.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Målgruppsanpassning

Hjälper dig att säga samma sak till olika mottagare – så att var och en förstår det de behöver, och utan att fakta eller viktiga förbehåll försvinner på vägen.

## När skillen passar

- Göra versioner av en rapport, ett beslut eller ett utredningsresultat för flera målgrupper.
- Analysera vilka målgrupper som finns och vad de behöver veta.
- Välja kanal, format, ton och kunskapsnivå.
- Skriva sammanfattningar på olika nivåer (en mening, ett stycke, en sida).
- Planera information till barn och unga, på lättläst eller på andra språk.

**Inte för:**
- Språkgranskning av en enskild text – använd `klarsprak`.
- Lättläst svenska enligt etablerade lättlästregler – använd `lattlast` (den här skillen identifierar behovet och planerar versionen).
- Teknisk tillgänglighet i dokument och på webben – använd `tillganglighetsgranskning`.
- En hel kommunikationsplan med mål, budget och tidplan – använd `kommunikationsplanering`.
- Sammanfattning till ledningen som enda leverans – använd `ledningssammanfattning`.
- Kartläggning av intressenters intressen och inflytande – använd `intressentanalys`.

## Grundregler

1. **Trohet före förenkling.** Varje version ska vara sann mot källan. Förenkla formen, inte sanningen. Siffror, villkor, osäkerheter och reservationer som är viktiga för mottagarens förståelse eller beslut ska finnas kvar – eller utelämnas medvetet med en redovisad motivering.
2. **Gör alltid en trohetskontroll** när en version ska användas utanför den egna arbetsgruppen. Se steg 5 och `templates/trohetskontroll.md`.
3. **Ingen målgrupp får mer eller mindre sanning.** Versionerna får skilja sig i detaljnivå och vinkel, men får inte motsäga varandra eller ge olika bild av osäkerheten. Media och invånare ska inte få en mer positiv bild än nämnden.
4. **Saklighet och opartiskhet.** En version till förtroendevalda får inte färgas politiskt. En version till media är information, inte argumentation.
5. **Översättning kräver mänsklig kontroll.** Maskinöversättning och AI-översättning får användas som utkast, men texter som ska publiceras eller skickas till enskilda ska granskas av en kvalificerad översättare eller en person med språket som modersmål och kunskap om ämnet.

## Arbetsgång

Skala efter uppgiften. En enskild omskrivning för en målgrupp kräver inte en full analys.

### 1. Förstå källan och syftet

- Vad är kärnbudskapet i en mening?
- Vilka fakta, siffror, slutsatser och reservationer bär budskapet? Lista dem – listan används i trohetskontrollen.
- Vad är syftet med kommunikationen: informera, påverka beteende, ge underlag för beslut, bjuda in till dialog?
- Finns krav på kommunikationen, till exempel informationsskyldighet till nationella minoriteter, tolkning eller tillgänglighet?

### 2. Analysera målgrupperna

För varje målgrupp, kartlägg (mall: `templates/malgruppsanalys.md`):

| Dimension | Frågor |
|---|---|
| Behov | Vad behöver de veta, och vad ska de kunna göra efteråt? |
| Förkunskap | Vad vet de om ämnet, begreppen och verksamheten? |
| Situation | När och var möter de informationen? Hur mycket tid har de? |
| Relation | Vilken relation har de till avsändaren – förtroende, misstro, beroende? |
| Påverkan | Hur berörs de? Är frågan känslig för dem? |
| Språk och tillgänglighet | Svenska som andraspråk, lässvårigheter, syn- eller hörselnedsättning, ålder, digital vana |
| Kanal | Var når vi dem – webb, brev, möte, sociala medier, skola, föreningar, vårdpersonal? |

Undvik att göra målgrupper till stereotyper. "Äldre" och "nyanlända" är inte homogena grupper. Utgå från behov och situation hellre än demografi.

Profiler för vanliga målgrupper finns i `references/malgrupper.md`.

### 3. Välj nivå, ton och kanal

- **Kunskapsnivå:** hur mycket bakgrund behövs? Vilka begrepp måste förklaras?
- **Ton:** saklig och respektfull för alla. Mer direkt och personlig till invånare, mer kortfattad och beslutsorienterad till förtroendevalda, mer exakt till professionella.
- **Kanal och format:** se kanaltabellen i `references/metodik.md`. Välj kanal efter var målgruppen faktiskt finns och vad de ska göra, inte efter vad som är enklast för avsändaren.

### 4. Skriv versionerna

- Börja med en **nivåsammanfattning** som alla versioner bygger på: en mening, ett stycke och en halv sida. Se `references/metodik.md` avsnitt 3.
- Skriv sedan varje version med målgruppens viktigaste fråga först.
- Använd samma siffror och samma beskrivning av osäkerheten i alla versioner, men anpassa förklaringen.
- För barn, lättläst och andra språk: följ `references/malgrupper.md` och `references/sprak-och-oversattning.md`.

### 5. Gör trohetskontrollen

Gå igenom listan från steg 1 för varje version:

| Uppgift i källan | Typ | Version A | Version B | … |
|---|---|---|---|---|
| "Halten överskred gränsvärdet 3 av 12 månader" | Siffra | ✔ Bevarad | ✔ Förenklad: "en fjärdedel av året" | |
| "Mätningen gäller en mätstation" | Reservation | ✔ | ✘ Utelämnad – **måste läggas till** | |
| "Orsaken är inte fastställd" | Osäkerhet | ✔ | ✔ | |

För varje uppgift: **bevarad**, **förenklad** (kontrollera att förenklingen är korrekt), **medvetet utelämnad** (med motivering, till exempel "detaljnivå irrelevant för barn och påverkar inte budskapet") eller **saknas** (åtgärda). Reservationer som påverkar hur budskapet ska tolkas får inte utelämnas.

Kontrollera också att ingen version har fått **nya** påståenden som inte finns i källan.

### 6. Leverera

- Målgruppsanalys (kort eller fullständig efter uppdrag).
- Versionerna, med målgrupp, kanal och syfte angivet överst.
- Trohetskontrollen.
- Rekommendationer om test med målgruppen, översättningsgranskning eller lättläst bearbetning.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Trohetskontrollen är gjord och alla brister är åtgärdade eller motiverade.
- Versionerna motsäger inte varandra.
- Varje version har sitt viktigaste budskap först.
- Översättningar är märkta som utkast som kräver granskning.

## Mänsklig granskning

Ange alltid att:
1. Den som äger sakfrågan (utredare, handläggare, sakkunnig) ska granska trohetskontrollen och godkänna varje version.
2. Översättningar ska granskas av kvalificerad översättare eller person med språket som modersmål och kunskap om ämnet; texter på nationella minoritetsspråk gärna av språkkonsulent eller organisation med särskild kompetens.
3. Versioner för barn och lättläst bör testas med personer ur målgruppen.
4. Pressversioner ska godkännas enligt organisationens rutin för mediekontakter.

## Referensfiler

- `references/metodik.md` – målgruppsanalys, kanalval, nivåsammanfattningar och trohetskontroll i detalj. Läs vid steg 2–5.
- `references/malgrupper.md` – profiler och råd för förtroendevalda, invånare, professionella, media, barn och unga, lättläst och andra språk. Läs vid steg 2 och 4.
- `references/sprak-och-oversattning.md` – språklagen, minoritetslagen, tolkning, teckenspråk, översättning och maskinöversättning. Läs när en version ska finnas på annat språk än svenska.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan göra i målgruppsanpassning.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
- `templates/malgruppsanalys.md` – mall för målgruppsanalys.
- `templates/trohetskontroll.md` – mall för trohetskontroll av fakta och reservationer.
- `examples/exempel.md` – exempel: mätning av luftkvalitet anpassad för fem målgrupper.

---
name: forskningsoversikt
description: Planerar och genomför forskningsöversikter för offentlig sektor – från forskningsfråga, sökstrategi och urvalskriterier till kvalitetsgranskning, evidenssyntes och kunskapsluckor. Används när någon vill veta vad forskningen säger om en insats, ett problem eller en fråga, ska göra en litteraturöversikt, kunskapssammanställning eller scoping review, eller behöver granska och sammanfatta ett antal studier. Skiljer systematiska, kartläggande och narrativa översikter och hittar aldrig på referenser.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.2.0
  language: sv
---

# Forskningsöversikt

Hjälper dig att ta reda på vad forskningen säger – på en ambitionsnivå som passar frågan och med full spårbarhet till källorna.

## När skillen passar

- "Vad säger forskningen om …?" inför ett beslut, en utredning eller en verksamhetsförändring.
- Planering av en litteraturöversikt, kunskapssammanställning eller scoping review (protokoll, sökstrategi, kriterier).
- Granskning och syntes av studier som användaren redan har hittat.
- Bedömning av hur stark evidensen är och var kunskapsluckorna finns.

**Inte för:** en enskild studies statistik (använd `statistisk-analys`), analys av egna intervjuer (`tematisk-analys`), faktagranskning av enskilda påståenden (`faktagranskning`) eller kliniska rekommendationer till enskilda patienter.

## Grundregel om källor

Varje studie du nämner ska antingen (a) finnas i användarens underlag, (b) ha hittats med ett sökverktyg i den här sessionen, eller (c) tydligt märkas som "känd från allmän kunskap – kontrollera innan användning". Hitta aldrig på författare, titlar, år, DOI eller resultat. Har du inget sökverktyg: säg det, leverera sökstrategin och låt användaren köra sökningen.

## Arbetsgång

### 1. Klargör uppdraget och välj ambitionsnivå

Ta reda på (fråga bara om det som saknas och inte går att anta):
- Vilket beslut eller vilken fråga översikten ska stödja, och vem som ska läsa den.
- Tidsram och resurser.
- Om det finns underlag (studier, tidigare översikter) att utgå från.

Välj sedan typ av översikt och säg vilken och varför:

| Behov | Typ | Kännetecken |
|---|---|---|
| Snabb orientering, timmar | Narrativ översikt / snabböversikt | Transparent men inte uttömmande sökning. Ange begränsningarna tydligt. |
| Vad finns det för forskning? Kartlägga ett fält | Kartläggande översikt (scoping review) | Bred fråga, systematisk sökning, ingen evidensgradering krävs. PRISMA-ScR. |
| Fungerar insatsen? Underlag för viktiga beslut | Systematisk översikt | Protokoll, uttömmande sökning, dubbelgranskning, kvalitetsbedömning, syntes. PRISMA 2020. Kräver normalt veckor–månader och ett team. |
| Finns det redan översikter? | Översikt av översikter (umbrella) | Sök först efter systematiska översikter (SBU, Cochrane, Campbell). |

Börja alltid med att föreslå en sökning efter befintliga systematiska översikter – ofta behövs ingen ny.

### 2. Formulera forskningsfrågan

Använd en frågeram som passar frågan: PICO (population, insats, jämförelse, utfall) för effektfrågor, PCC (population, koncept, kontext) för kartläggningar, SPIDER för kvalitativa frågor. Skriv frågan i en mening och bryt ner den i elementen. Se `references/metodik.md` avsnitt 1.

### 3. Sätt inklusions- och exklusionskriterier

Ange för varje element vad som ingår och inte: population, insats/fenomen, jämförelse, utfall, studiedesign, språk, tidsperiod, geografisk och institutionell kontext (överförbarhet till svenska förhållanden), publikationstyp (sakkunniggranskad, preprint, grå litteratur). Motivera de kriterier som påverkar resultatet mest.

### 4. Ta fram sökstrategin

- Föreslå databaser efter ämne (se `references/metodik.md` avsnitt 2) och relevanta källor för grå litteratur (myndigheter, SBU, IFAU, Statskontoret, OECD).
- Bygg söksträngen block för block: synonymer med OR inom block, AND mellan block, trunkering, frasökning, ämnesord (MeSH m.fl.) där det finns.
- Om du har sökverktyg: kör sökningen, redovisa exakt söksträng, datum och antal träffar per källa. Om du inte har det: lämna söksträngen färdig att köras och säg att den inte är testad.

### 5. Urval och dokumentation

Gallra i två steg (titel/abstrakt, fulltext) mot kriterierna. Redovisa flödet: identifierade, dubbletter, gallrade, granskade i fulltext, exkluderade med skäl, inkluderade. För systematiska och kartläggande översikter: använd PRISMA-flödesschemat (mall i `templates/prisma-flode.md`). Påpeka att systematiska översikter bör ha två oberoende granskare.

### 6. Granska studiernas kvalitet

Välj granskningsverktyg efter studiedesign (RoB 2 för randomiserade studier, ROBINS-I för icke-randomiserade, CASP/JBI för kvalitativa, AMSTAR 2 för systematiska översikter). Redovisa bedömningen per studie och domän, inte bara en totalpoäng. Detaljer i `references/metodik.md` avsnitt 3.

### 7. Syntetisera

- Metaanalys bara om studierna är tillräckligt lika och data finns – annars strukturerad narrativ syntes (gruppera efter insats, utfall, population; redovisa riktning och storlek på effekter; följ SWiM-principerna).
- Redovisa motstridiga resultat öppet och pröva förklaringar (population, kontext, design, mätning, kvalitet) i stället för att "rösta" fram ett svar.
- Gradera tillförlitligheten för de viktigaste slutsatserna (GRADE eller GRADE-CERQual för kvalitativ evidens) när översikten ska ligga till grund för beslut.
- Pröva överförbarheten till svensk offentlig sektor (se `references/svensk-kontext.md`).

### 8. Identifiera kunskapsluckor

Skilj mellan "inte studerat", "studerat men otillräckligt/låg kvalitet" och "motstridigt". Formulera luckorna så att de kan bli uppdrag eller forskningsfrågor.

## Leverans

Anpassa omfattningen. En standardleverans innehåller:

1. **Sammanfattning** (högst en halv sida): huvudslutsatser med evidensstyrka och viktigaste reservationer.
2. **Fråga och avgränsning** inklusive typ av översikt och varför.
3. **Metod**: kriterier, källor, söksträngar, datum, urvalsflöde – eller planerad metod om sökningen inte är gjord.
4. **Resultat**: tabell över inkluderade studier (referens, land, design, population, insats, utfall, huvudresultat, kvalitet) och syntes per delfråga.
5. **Evidensstyrka och kunskapsluckor.**
6. **Begränsningar** i översikten själv.
7. **Referenslista** – bara verifierade referenser, med märkning av allt som inte är verifierat.

Mall för protokoll: `templates/protokoll.md`.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Varje påstående om forskningsläget går att spåra till en namngiven studie eller översikt.
- Inga referenser utan märkning av verifieringsstatus.
- Översiktens typ och begränsningar står tydligt, och slutsatserna är inte starkare än typen tillåter.
- Motstridiga resultat är redovisade, inte bortvalda.

## Mänsklig granskning

Ange alltid att: (1) referenser och resultat ska kontrolleras mot originalkällorna, (2) urval och kvalitetsbedömning i systematiska översikter ska göras eller dubbelgranskas av människor, (3) slutsatser inför viktiga beslut bör granskas av någon med ämnes- och metodkompetens (t.ex. bibliotekarie för sökstrategin).

## Referensfiler

- `references/metodik.md` – frågeramar, databaser, söktekniker, granskningsverktyg, syntesmetoder, GRADE. Läs vid steg 2–7.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/svensk-kontext.md` – svenska kunskapsproducenter, grå litteratur och överförbarhet.
- `references/begransningar.md` – vad AI-stöd kan och inte kan i en översikt.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
- `examples/exempel.md` – exempel: förebyggande hembesök till äldre.

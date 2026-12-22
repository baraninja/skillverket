# Metodik för forskningsöversikter

Fördjupning till SKILL.md. Läs det avsnitt som behövs för steget du arbetar med.

## 1. Frågeramar

| Ram | Används för | Element |
|---|---|---|
| PICO | Effekt av insatser | Population, Intervention, Comparison, Outcome (ibland + Time, Setting) |
| PCC | Kartläggande översikter (JBI) | Population, Concept, Context |
| SPIDER | Kvalitativ och blandad forskning | Sample, Phenomenon of Interest, Design, Evaluation, Research type |
| PEO | Samband och erfarenheter | Population, Exposure, Outcome |
| SPICE | Verksamhets- och policyfrågor | Setting, Perspective, Intervention, Comparison, Evaluation |

Exempel (PICO): "Leder förebyggande hembesök (I) till äldre personer 75+ som bor hemma (P), jämfört med sedvanlig verksamhet (C), till färre fall, inläggningar eller flyttar till särskilt boende (O)?"

Tips: En för bred fråga ger ohanterliga träffmängder; en för smal missar relevant forskning. Pröva frågan mot beslutet den ska stödja.

## 2. Källor och sökteknik

### Databaser efter ämnesområde

| Område | Databaser (exempel) |
|---|---|
| Medicin, vård, omsorg | PubMed/MEDLINE, Embase, CINAHL, Cochrane Library |
| Socialt arbete, socialpolitik | Social Services Abstracts, ASSIA, Campbell Library, SocINDEX |
| Utbildning | ERIC, Education Source |
| Psykologi, beteende | PsycINFO |
| Ekonomi, arbetsmarknad | EconLit, IZA DP, NBER, IFAU |
| Samhällsvetenskap, offentlig förvaltning | Scopus, Web of Science, Sociological Abstracts |
| Svensk forskning | SwePub, DiVA |
| Bred kompletterande sökning | Google Scholar (begränsad reproducerbarhet; ange de första N träffarna), OpenAlex, Semantic Scholar |

Vilka databaser organisationen har tillgång till varierar. Fråga eller föreslå öppna alternativ (PubMed, ERIC, OpenAlex, SwePub, DiVA).

### Bygga söksträngen

1. Dela frågan i block (oftast 2–3: population, insats, eventuellt utfall eller design).
2. Samla synonymer, stavningsvarianter, förkortningar och ämnesord per block.
3. Kombinera: `(synonym1 OR synonym2 OR ...) AND (block2 ...)`.
4. Använd trunkering (`prevent*`), frassökning (`"home visit*"`), fältbegränsning (titel/abstrakt) och ämnesord (MeSH: `"Home Care Services"[Mesh]`).
5. Lägg vid behov till ett designfilter (t.ex. Cochrane-filter för randomiserade studier).
6. Pröva strängen mot 3–5 kända relevanta studier: hittar den dem? Justera annars.
7. Dokumentera exakt söksträng, databas, plattform, datum och antal träffar.

### Kompletterande sökmetoder

- Kedjesökning bakåt (referenslistor) och framåt (citerande artiklar).
- Handsökning i centrala tidskrifter.
- Grå litteratur: myndighetsrapporter, avhandlingar, utvärderingar, kommunala rapporter.
- Kontakt med experter.

### Publikationstyper

| Typ | Styrka | Risk |
|---|---|---|
| Sakkunniggranskad artikel | Kvalitetsgranskad före publicering | Publiceringsbias (positiva resultat publiceras oftare) |
| Preprint | Aktuell | Ej granskad; resultat kan ändras. Märk alltid. |
| Grå litteratur | Relevant kontext, svenska förhållanden, motverkar publiceringsbias | Varierande kvalitet och transparens; granska metoden |
| Systematisk översikt | Sammanväger mycket forskning | Kan vara inaktuell; kontrollera sökdatum och AMSTAR 2-kvalitet |

## 3. Kvalitetsgranskning (risk för bias)

| Studiedesign | Verktyg |
|---|---|
| Randomiserade studier | Cochrane RoB 2 |
| Icke-randomiserade effektstudier | ROBINS-I (version 2 under införande) |
| Observationsstudier (kohort, fall-kontroll) | ROBINS-E, Newcastle–Ottawa |
| Kvalitativa studier | CASP Qualitative, JBI Checklist for Qualitative Research |
| Systematiska översikter | AMSTAR 2, ROBIS |
| Blandade metoder | MMAT |
| Grå litteratur/policydokument | AACODS |

Redovisa per domän (t.ex. randomisering, avvikelser från planerad insats, bortfall, mätning av utfall, selektiv rapportering) och ett samlat omdöme (låg, viss, hög risk). SBU:s granskningsmallar finns på svenska.

## 4. Syntes

### Metaanalys
Kräver tillräckligt likartade populationer, insatser, jämförelser och utfall samt effektmått med osäkerhet. Bedöm heterogenitet (I², prediktionsintervall) och publiceringsbias (funnel plot vid ≥10 studier). Gör inte metaanalyser utan statistikverktyg och redovisa aldrig sammanvägda effekter som inte faktiskt har beräknats.

### Strukturerad narrativ syntes (SWiM)
När metaanalys inte är möjlig:
1. Gruppera studier (insats, population, utfall).
2. Välj ett standardiserat sätt att beskriva effekter (riktning, effektstorlek om tillgänglig).
3. Använd "vote counting" endast baserat på effektriktning, aldrig på statistisk signifikans.
4. Redovisa i tabell och gärna effektriktningsdiagram.
5. Beskriv heterogenitet och vilka studier som väger tyngst och varför.

### Kvalitativ syntes
Tematisk syntes (Thomas & Harden), meta-etnografi eller ramverkssyntes. Bevara spårbarheten från studier till teman.

### Kartläggande översikt
Ingen effektsyntes; kartlägg omfattning, typ och fördelning av forskning (tabeller, evidenskartor).

## 5. Evidensgradering

- **GRADE** för effektfrågor: startar högt för randomiserade studier, lågt för observationsstudier; nedgradering för risk för bias, inkonsistens, indirekthet, bristande precision och publiceringsbias; uppgradering för stora effekter, dos-respons. Fyra nivåer: hög, måttlig, låg, mycket låg tillförlitlighet. SBU använder GRADE.
- **GRADE-CERQual** för kvalitativa resultat: metodologiska begränsningar, koherens, datamängd, relevans.

Gör en förenklad gradering endast om du redovisar att den är förenklad och vilka bedömningar den bygger på.

## 6. Motstridiga resultat

Pröva i tur och ordning: skillnader i population och kontext, insatsens innehåll och dos, jämförelsealternativ, utfallsmått och uppföljningstid, studiekvalitet, finansiering och intressekonflikter, slumpvariation (små studier). Redovisa vilka förklaringar som är rimliga och vilka som inte kan prövas.

## 7. Rapportering

- PRISMA 2020 (27 punkter + flödesschema) för systematiska översikter.
- PRISMA-ScR för kartläggande översikter.
- PRISMA-S för rapportering av sökningen.
- Registrera protokoll för systematiska översikter (PROSPERO för hälsa, OSF för övriga) när det är relevant.

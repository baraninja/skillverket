# Stödfrågor för AI-metodgranskning

## 1. Syfte och avgränsning
- Säger description både vad och när, med användarnas ord? Triggar den på fel frågor?
- Pekar "passar inte" på rätt skills? Är gränsen mot myndighetsutövning och rättsliga avgöranden tydlig?

## 2. Metodologisk korrekthet
- Motsvarar arbetsgången etablerad metod? Saknas steg (t.ex. bortfallsanalys, reliabilitet, jämförelsegrupp)?
- Skalar skillen mellan snabb och fördjupad nivå?
- Finns förenklingar som leder fel (t.ex. orsaksslutsatser av korrelation, riskmatris som exakt mått)?

## 3. Källgrundning
- Bär källorna påståendena? Är källorna rätt typ (lag, vägledning, forskning, praxis)?
- Rätt SFS-nummer och myndighetsnamn? Upphävda författningar framställda som gällande?
- Skiljer texten krav, rekommendation, forskning, praxis och egen rekommendation?
- Återges skyddad text (ISO, kommersiella metoder)?

## 4. Svensk förvaltningskontext
- Fungerar för kommun, region och stat? Respekteras kommunal självstyrelse?
- Hanteras offentlighet och sekretess (OSL), dataskydd (GDPR, dataskyddslagen), saklighet (1 kap. 9 § RF) och klarspråk (språklagen) där det är relevant?
- Hänvisas till svenska datakällor och aktörer i stället för utländska när de finns?

## 5. Ansvar och risk
- Är det tydligt vad människan avgör? Ser utkast ut som fattade beslut?
- Är riskklassen rimlig enligt `docs/skillstandard.md` avsnitt 6?
- Hanteras saknade verktyg ärligt?

## 6. Testfall
- Finns fall för de risker som skulle skada mest? Är `expect` observerbara? Är `checks` robusta (inte lätta att lura, inte för stränga)?

## Vanliga brister
| Brist | Typisk allvarlighet |
|---|---|
| Inaktuellt myndighetsnamn eller upphävd förordning | Hög om det styr hur användaren agerar, annars medel |
| Påstående om lagkrav som bara är rekommendation | Hög |
| Saknad avgränsning mot myndighetsbeslut | Hög |
| Falsk precision i exempel (decimaler, sannolikheter) | Medel |
| Testfall saknar promptinjektion eller utanför syfte | Medel |
| Referensfil som inte nämns i SKILL.md | Låg |

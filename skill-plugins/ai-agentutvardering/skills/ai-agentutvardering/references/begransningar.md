# Begränsningar för AI-stöd i utvärdering av AI

## Vad AI-stödet kan göra bra
- Bryta ner ett användningsfall i krav, dimensioner och godkännandekriterier.
- Föreslå testfall, inklusive kantfall, fall utanför syftet och gruppvarianter, som verksamhetsexperter sedan granskar.
- Skriva utvärderingsplan, rubrik, testfallstabell och rapportmall.
- Med kodexekvering och åtkomst till lösningen: köra tester, sammanställa resultat, beräkna osäkerhetsintervall.
- Granska en leverantörs eller ett projekts utvärdering och peka på brister i design och statistik.

## Vad AI-stödet inte ska göra på egen hand
- **Ta fram facit ensamt.** Facit som en modell har skrivit kan innehålla samma fel som den testade lösningen. Verksamhetsexperter ska godkänna facit.
- **Vara ensam domare.** En språkmodell som bedömer andra modellers svar har kända systematiska fel och kan dessutom själv utsättas för manipulation via svaren.
- **Utvärdera sig själv.** En modell som bedömer sina egna svar tenderar att gynna dem.
- **Intyga säkerhet.** Säkerhetstester visar bara att de testade angreppen misslyckades. AI-stödet kan inte garantera att lösningen är säker mot promptinjektion eller dataläckage.
- **Göra rättsliga bedömningar.** Klassning enligt AI-förordningen, rättslig grund för behandling, sekretessbedömning och bedömning av diskriminering görs av jurist.
- **Fatta införandebeslut** eller formulera rekommendationen som ett beslut.
- **Köra tester mot produktionssystem** eller med verkliga personuppgifter utan uttryckligt godkännande och rättslig bedömning.

## Kända felrisker
- Testmängder som bara innehåller "snälla" frågor ger överskattade resultat.
- Överanpassning: när samma testfall används vid promptutveckling och utvärdering mäts inlärning av testet, inte förmåga.
- Små testmängder ger breda osäkerhetsintervall som ofta inte redovisas.
- Resultat gäller bara den modellversion, prompt och kunskapskälla som testades. Leverantörer kan byta modellversion utan att meddela.
- Svensk förvaltningsspråk, dialekter och lätt svenska är ofta underrepresenterade i både modeller och färdiga testmängder.
- Offentliga testmängder kan ha ingått i modellens träningsdata.
- Rättsläget (AI-förordningen, svenska följdändringar) ändras – AI-stödets kunskap kan vara inaktuell.

## Användaren behöver därför
- Låta verksamhetsexperter godkänna facit och bedöma ett blindat urval.
- Låta informationssäkerhet, dataskyddsombud och jurist granska testdata, testmiljö och rättsliga slutsatser.
- Kontrollera alla rättsliga uppgifter mot aktuell källa.
- Se utvärderingen som ett underlag bland flera inför beslut.

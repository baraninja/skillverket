# AI-förordningen för riskbedömning i offentlig sektor

Kontrollerad 2026-12-08 mot EUT-texten för förordning (EU) 2024/1689 och ändringsförordningen (EU) 2026/1744 (AI-omnibusen, offentliggjord i EUT 2026-07-24, i kraft 2026-07-27). Konsoliderade versioner på EUR-Lex saknar rättslig verkan. Detta är en orientering för att strukturera en preliminär bedömning – inte en rättslig tolkning.

Svensk terminologi i förordningen: *leverantör* = provider, *tillhandahållare* = deployer (den som använder systemet under sin behörighet).

## Innehåll

1. Tillämpningsdatum
2. Är det ett AI-system?
3. Förbjudna AI-praktiker (artikel 5)
4. Roller och skyldigheter
5. Högrisk: bilaga I, bilaga III och undantaget i artikel 6.3
6. Transparenskrav (artikel 50)
7. AI-modeller för allmänna ändamål
8. AI-kunnighet (artikel 4)
9. Vanliga offentliga användningar – preliminär sortering

## 1. Tillämpningsdatum (efter omnibusen)

| Från | Vad |
|---|---|
| 2 februari 2025 | Kapitel I (bl.a. definitioner, AI-kunnighet) och kapitel II (förbud) |
| 2 augusti 2025 | AI-modeller för allmänna ändamål, styrning, sanktioner |
| 2 augusti 2026 | Huvuddelen av övriga bestämmelser, bl.a. transparenskraven i artikel 50 |
| 2 december 2026 | Nya förbud mot vissa sexuella deepfakes och övergreppsmaterial (artikel 5.1 ba och bb); märkningskrav enligt 50.2 för generativa system som fanns på marknaden före 2 augusti 2026 |
| 2 december 2027 | Krav på högrisksystem enligt artikel 6.2 och bilaga III |
| 2 augusti 2028 | Krav på högrisksystem enligt artikel 6.1 och bilaga I |
| 2 augusti 2030 | Senaste dag för högrisksystem avsedda för offentliga myndigheter som redan fanns på marknaden att uppfylla kraven |

Att högriskkraven börjar gälla 2027 betyder inte att de kan ignoreras i dag: system som upphandlas eller byggs nu kommer ofta att vara i drift då. Planera för kraven redan i upphandling och design.

## 2. Är det ett AI-system?

Artikel 3.1 beskriver ett maskinbaserat system som är utformat för att fungera med varierande grad av autonomi, som kan uppvisa anpassningsförmåga efter införande och som utifrån indata drar slutsatser om hur det ska generera utdata som förutsägelser, innehåll, rekommendationer eller beslut. Kommissionen har gett ut riktlinjer om definitionen. Enkla regelbaserade system som bara utför regler som människor har formulerat (t.ex. klassisk RPA eller beslutsregler i ett verksamhetssystem) faller normalt utanför – men förvaltningsrätten och GDPR gäller fortfarande, särskilt vid automatiserade beslut.

## 3. Förbjudna AI-praktiker (artikel 5)

Förbjudna sedan 2 februari 2025 (sammanfattning med egna ord; läs artikeltexten):

- Manipulativa eller vilseledande tekniker som väsentligt snedvrider beteende och orsakar betydande skada.
- Utnyttjande av sårbarhet på grund av ålder, funktionsnedsättning eller social eller ekonomisk situation.
- Social poängsättning som leder till skadlig eller oproportionerlig behandling.
- Bedömning av risken att en person begår brott enbart utifrån profilering eller personlighetsdrag.
- Ej riktad skrapning av ansiktsbilder för att bygga databaser för ansiktsigenkänning.
- Känsloigenkänning på arbetsplatser och i utbildning (utom av medicinska skäl eller säkerhetsskäl).
- Biometrisk kategorisering för att härleda bl.a. etnicitet, politiska åsikter, religion eller sexuell läggning.
- Biometrisk fjärridentifiering i realtid på allmän plats för brottsbekämpning (med snäva undantag).

Från 2 december 2026 (omnibusen): system som genererar realistiska intima bilder eller sexuellt explicit material av identifierbara personer utan samtycke, och system som genererar material om sexuella övergrepp mot barn, under de förutsättningar som anges i artikel 5.1a.

**Varningssignaler i offentlig sektor:** riskpoäng på invånare som påverkar bemötande i andra sammanhang (social poängsättning), "stämningsanalys" av anställdas röster eller ansikten, AI-baserade "riskprofiler" för brottslighet hos enskilda, och verktyg som riktar sig till barn eller personer i utsatta situationer med beteendepåverkan.

## 4. Roller och skyldigheter

| Situation | Trolig roll | Viktigaste skyldigheter |
|---|---|---|
| Kommunen köper en färdig AI-tjänst och använder den enligt leverantörens ändamål | Tillhandahållare | AI-kunnighet (art. 4); transparens (art. 50.3–4 när tillämpligt); vid högrisk art. 26 och 27 |
| Myndigheten bygger eget system, t.ex. på en öppen modell, och använder det själv | Leverantör och tillhandahållare | Vid högrisk hela kapitel III för leverantörer: riskhantering, datastyrning, teknisk dokumentation, loggning, mänsklig kontroll, noggrannhet och robusthet, bedömning av överensstämmelse, registrering |
| Regionen sätter sitt namn på ett högrisksystem, gör en väsentlig ändring eller använder ett allmänt system för ett högriskändamål | Blir leverantör (art. 25) | Som ovan |
| Kommunen använder en allmän chattassistent (t.ex. för skrivstöd) | Tillhandahållare av ett system som bygger på en GPAI-modell | AI-kunnighet; transparens vid publicering av AI-genererad text i vissa fall; interna riktlinjer |

**Tillhandahållare av högrisksystem (artikel 26),** i korthet: använd enligt bruksanvisning; utse personer med kompetens, utbildning, auktoritet och stöd för mänsklig kontroll; säkerställ att indata som ni kontrollerar är relevanta och representativa; övervaka driften och rapportera risker och allvarliga incidenter; spara loggar minst sex månader; informera arbetstagarrepresentanter och arbetstagare före användning på arbetsplatsen; offentliga myndigheter ska registrera användningen (art. 49) och får inte använda ett oregistrerat system; använd leverantörens information i DPIA; informera fysiska personer som är föremål för beslut som systemet fattar eller hjälper till att fatta (bilaga III).

**Konsekvensbedömning avseende grundläggande rättigheter (artikel 27):** offentligrättsliga organ och privata utförare av offentliga tjänster ska göra den före första användning av ett högrisksystem enligt artikel 6.2 (utom kritisk infrastruktur, bilaga III punkt 2). Den ska beskriva processen, tidsperiod och frekvens, berörda grupper, specifika risker för skada, åtgärder för mänsklig kontroll och vad som görs om riskerna förverkligas (inklusive klagomålsmekanismer). Resultatet anmäls till marknadskontrollmyndigheten. Omnibusen förtydligade att FRIA kan hänvisa till eller ta in relevanta delar av en DPIA. Fullständig arbetsgång: `ai-konsekvensbedomning`.

## 5. Högrisk

**Bilaga I (artikel 6.1):** AI som är säkerhetskomponent i eller själv är en produkt som omfattas av viss EU-produktlagstiftning och kräver tredjepartsbedömning (t.ex. medicintekniska produkter, maskiner, leksaker, hissar). Omnibusen förtydligade att AI som bara används för icke-säkerhetsrelaterat användarstöd, effektivisering eller bekvämlighet inte är säkerhetskomponent, om inte ett fel skulle äventyra hälsa och säkerhet. Relevant för regioner (medicinteknik).

**Bilaga III (artikel 6.2)** – områden, sammanfattade:
1. Biometri (fjärridentifiering, kategorisering, känsloigenkänning – i den mån det inte är förbjudet).
2. Kritisk infrastruktur (säkerhetskomponenter i t.ex. vatten, el, trafik, digital infrastruktur).
3. Utbildning (antagning, bedömning av lärandeutfall, styrning av nivå, övervakning vid prov).
4. Anställning och arbetsledning (rekrytering, urval, beslut om befordran eller uppsägning, fördelning av uppgifter utifrån beteende eller egenskaper, övervakning och utvärdering av anställda).
5. Tillgång till väsentliga offentliga och privata tjänster och förmåner (offentliga myndigheters bedömning av rätt till förmåner och tjänster, inklusive hälso- och sjukvård, och beslut om att bevilja, minska, återkalla eller återkräva dem; kreditvärdighet; prissättning av liv- och sjukförsäkring; bedömning och prioritering av nödsamtal och larm, inklusive triage i akutsjukvård).
6. Brottsbekämpning. 7. Migration, asyl och gränskontroll. 8. Rättskipning och demokratiska processer.

**Undantaget i artikel 6.3:** ett system i bilaga III är inte högrisk om det inte medför en betydande risk för skada, t.ex. för att det bara utför en snäv procedurmässig uppgift, förbättrar resultatet av en redan slutförd mänsklig aktivitet, upptäcker beslutsmönster eller avvikelser utan att ersätta eller påverka en mänsklig bedömning utan ordentlig mänsklig granskning, eller utför en förberedande uppgift. **Undantaget gäller aldrig om systemet profilerar fysiska personer.** Den leverantör som åberopar undantaget ska dokumentera bedömningen. Var försiktig: "beslutsstöd" som i praktiken styr handläggarens bedömning är ofta inte en "förberedande uppgift".

## 6. Transparenskrav (artikel 50)

- System som interagerar direkt med människor ska utformas så att personen informeras om att det är ett AI-system, om det inte är uppenbart (leverantörens skyldighet – men tillhandahållaren bör kontrollera det i sin tjänst).
- Syntetiskt ljud, bild, video och text ska vara maskinläsbart märkt (leverantörens skyldighet).
- Tillhandahållare av känsloigenkänning eller biometrisk kategorisering ska informera de som exponeras.
- Tillhandahållare ska upplysa om deepfakes, och om AI-genererad text som publiceras för att informera allmänheten om frågor av allmänt intresse – utom när texten har genomgått mänsklig granskning eller redaktionell kontroll och någon bär det redaktionella ansvaret.
- Informationen ska ges tydligt senast vid första interaktionen och uppfylla tillgänglighetskrav.

## 7. AI-modeller för allmänna ändamål (GPAI)

Skyldigheterna i kapitel V (teknisk dokumentation, information till leverantörer längre ned i kedjan, upphovsrättspolicy, sammanfattning av träningsdata; extra krav för modeller med systemrisk) ligger på modellleverantören. En kommun eller myndighet som bara använder en tjänst byggd på en GPAI-modell har normalt inte dessa skyldigheter, men bör i upphandling begära den dokumentation som leverantören ska ta fram.

## 8. AI-kunnighet (artikel 4)

Efter omnibusen ska leverantörer och tillhandahållare *vidta åtgärder för att främja* AI-kunnighet hos personal och andra som arbetar med drift och användning av AI-system, med hänsyn till kunskaper, erfarenhet, sammanhang och vilka personer systemen används på. Skyldigheten kräver inte att en viss kunskapsnivå garanteras hos varje person. Gäller alla AI-system, inte bara högrisk. Dokumentera vilka åtgärder som vidtagits (utbildning, riktlinjer, stöd).

## 9. Vanliga offentliga användningar – preliminär sortering

| Användning | Trolig klass (preliminär) | Att pröva särskilt |
|---|---|---|
| Skrivstöd, sammanfattning av egna dokument, klarspråk | Minimal risk | Sekretess och personuppgifter i indata; AI-kunnighet |
| Chattbot som svarar invånare om allmän information | Transparenskrav (art. 50.1) | Felaktiga svar om rättigheter; tillgänglighet; loggar som allmänna handlingar |
| Sortering och fördelning av inkommande e-post i registraturen | Oftast minimal risk; kan vara procedurmässig uppgift | Om sorteringen påverkar prioritering av ärenden om förmåner |
| Prioritering eller riskbedömning av ansökningar om försörjningsstöd, bistånd eller bostadsanpassning | Trolig högrisk (bilaga III punkt 5 a); profilering gör undantaget otillämpligt | FRIA, DPIA, förvaltningslagen, socialtjänstsekretess |
| CV-sortering eller rangordning av sökande | Högrisk (bilaga III punkt 4) | Diskriminering, MBL, information till sökande |
| Bedömning av elevers prestationer, provövervakning | Högrisk (bilaga III punkt 3) | Barn, rättssäkerhet |
| Triage av larm eller vårdsökande | Högrisk (bilaga III punkt 5 d) eller medicinteknik (bilaga I) | Patientsäkerhet, MDR |
| Känsloanalys av anställda i möten | Förbjudet (art. 5.1 f) | Stoppa |

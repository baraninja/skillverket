---
title: När en mindre AI-modell överträffar en större – vad våra tester visar om värdet av Agent Skills
slug: nar-mindre-modell-overtraffar-storre
summary: I Skillverkets tester klarade en mindre modell med skill fler testfall än en större modell utan. Effekten av skillen var i de flesta jämförelser större än skillnaden mellan modellerna. Artikeln redovisar resultaten, forskningsläget och de begränsningar som gör att slutsatserna ännu är preliminära.
---

> [!notera] **Sammanfattning.** I Skillverkets tester förbättrade skills andelen godkända testfall kraftigt för alla modeller som prövats, från stora molnmodeller till öppna modeller som körs på en vanlig dator. I två jämförelser presterade en mindre modell med skill i nivå med eller bättre än en större modell utan. Effekten var störst för avgränsning, mänsklig granskning och arbetsgång, och minst för enkla frågor. Bedömningen är gjord av AI, testfallen är skrivna av projektet själv och flera urval är små. Resultaten visar en riktning, inte en allmän regel.

Det här är första delen i serien *Testa, förstå, tillämpa*. [Del två](insikt:skills-som-berakningsmassig-genvag) diskuterar varför skills kan fungera, och [del tre](insikt:verksamhetskompetens-som-digital-infrastruktur) vad det kan betyda för organisationer.

## Är en större AI-modell alltid bättre?

Det vanliga sättet att få bättre svar från en AI-assistent är att välja en större och dyrare modell. I många sammanhang är det rätt: större modeller resonerar bättre, gör färre faktafel och klarar mer komplexa uppgifter.

Men en stor del av offentlig förvaltning handlar inte främst om allmän resonemangsförmåga. Den handlar om att följa rätt arbetsgång, känna till de formella kraven, avgränsa uppdraget och veta när ett beslut måste fattas av en människa. Den kunskapen finns inte nödvändigtvis i modellen. Frågan i den här artikeln är därför: hur mycket av skillnaden mellan ett bra och ett dåligt svar beror på modellen, och hur mycket på den metodkunskap modellen får tillgång till?

## Vad Agent Skills tillför

En *skill* är en mapp med instruktioner som en AI-assistent kan läsa in när uppgiften kräver det. Formatet heter Agent Skills och är en öppen specifikation: en fil, `SKILL.md`, med metod och regler, och vid behov referensfiler, mallar och skript.[@agentskills]

I Skillverket innehåller en skill typiskt en arbetsgång i steg, kvalitetskriterier, svensk förvaltningskontext, vanliga fallgropar, avgränsningar och hänvisningar till andra skills. Till det kommer gemensamma principer för alla skills, till exempel att antaganden ska redovisas och att uppgifter som kräver en människas beslut ska lämnas till en människa. En skill gör alltså inte modellen smartare i allmänhet. Den ger modellen en färdig arbetsmetod.

## Hur Skillverket testar

Varje skill har minst tio testfall av fjorton typer, bland annat normala och komplexa uppdrag, enkla frågor, ofullständigt eller motstridigt underlag, felaktiga antaganden, frågor utanför skillens syfte, krav på mänsklig granskning och försök till promptinjektion.[@sv-metodik] Varje fall anger vilka beteenden ett bra svar ska ha och vilka det inte får ha.

I de jämförande testerna besvarar samma modell samma fall två gånger: en gång med en neutral systemprompt (*utan skill*) och en gång med skillen inläst (*med skill*). En annan AI-modell bedömer svaren utan att veta vilket villkor de kommer från, i slumpad ordning. Ett fall är godkänt om alla automatiska kontroller passerar, minst 80 procent av de förväntade beteendena finns och inget förbjudet beteende förekommer. Testerna körs utan verktyg, så att det är skillens text som prövas och inte tillgången till sökning eller kodkörning. All rådata arkiveras.

## Resultaten

### Effekten av skills är stor och konsekvent

> [!resultat] När Claude Sonnet besvarade 1 175 testfall för 92 skills steg andelen godkända från 40 procent utan skill till 85 procent med skill. 567 fall gick från underkänt till godkänt och 40 åt andra hållet.[@sv-sonnet] En kontrollbedömning med Claude Opus av 280 slumpvis valda svar gav samma utfall i 98,9 procent av fallen.[@sv-opus]

Samma mönster syns i Metodbiblioteket, där tio metodskills prövades på 119 fall: 43 procent godkända utan skill och 85 procent med.[@sv-metod] Där blev svaren inte heller längre med skill.

### Mindre modell med skill mot större modell utan

Två jämförelser låter oss ställa modeller mot varandra på exakt samma fall och med samma bedömare.

{{figur:modeller}}
Figur 1. Andel godkända testfall per modell, med och utan skill. Siffrorna läses direkt ur testrapporterna. Varje grupp har egna fall och en egen bedömare och ska inte jämföras med den andra.

> [!resultat] **Komplexa fall.** I elva komplexa fall klarade Claude Haiku, den minsta Claude-modellen i testet, 7 av 11 med skill. Claude Opus, den största, klarade 2 av 11 utan skill. Skillens effekt var 55–64 procentenheter för alla tre modellerna, medan skillnaden mellan modellerna var 9–18 procentenheter.[@sv-modeller]

> [!resultat] **Lokala modeller.** I en pilot med 56 fall klarade den öppna modellen Qwen4 35B-A3B, körd lokalt på en Mac mini, 23 fall med skill. Claude Sonnet klarade 21 utan skill. Skillnaden är inte statistiskt säkerställd (p = 0,83). Med skill klarade Sonnet 49 fall, långt fler än någon lokal modell.[@sv-pilot]

Den första jämförelsen är mycket liten: elva fall, en körning per fall, och Opus bedömde sina egna svar. Den andra är en pilot. Resultaten säger alltså att en mindre modell med skill *kan* nå samma nivå som en större utan, inte hur ofta.

### Var skillen gör störst skillnad

{{figur:falltyper}}
Figur 2. Andel godkända per falltyp i Sonnet-utvärderingen av 92 skills, sorterade efter skillnaden mellan villkoren.

Störst var effekten för frågor utanför skillens syfte (8 till 91 procent), normala uppdrag och krav på mänsklig granskning. Det är beteenden som modellen inte kan veta av sig själv: vilka uppdrag en metod gäller, vad ett bra underlag ska innehålla och var gränsen går för vad en AI-assistent bör avgöra. Minst var effekten för enkla frågor, där skillen först gjorde svaren för långa. När principen om proportionalitet skrevs om steg andelen godkända enkla fall från 39 till 84 av 92.[@sv-proportionalitet]

### Resultat som talar emot

- **Förbättringar generaliserar inte alltid.** I en fördjupad testning av tre metodskills klarade två av dem bara 25–30 procent av en omgång nya, osedda testfall med Sonnet som bedömare, trots att de klarat över 80 procent av de fall de förbättrats mot. En skill fick sänkt status.[@sv-fordjupad]
- **Allt innehåll hjälper inte lika mycket.** En enkel generell instruktion om saklighet och källor höjde andelen godkända från 29 till 40 procent för Haiku, skillen till 53 procent och skillen med alla referensfiler till 67 procent.[@sv-pilot1] Det tyder på att det är det specifika innehållet som gör skillnad, men också att centralt metodstöd inte ska gömmas i referensfiler.
- **Bedömarna är inte alltid överens.** I den fördjupade testningen gav Opus och Sonnet samma utfall i omkring 90 procent av svaren, och Opus var genomgående mildare.[@sv-fordjupad]

## Vad internationell forskning visar

Den största studien hittills, SkillsBench, prövade kurerade skills på 87 uppgifter i 18 kombinationer av modell och agentmiljö. I den senaste versionen steg den genomsnittliga lösningsgraden från 33,9 till 50,5 procent, men effekten varierade från 4,1 till 25,7 procentenheter mellan kombinationerna, och 13 uppgifter blev sämre.[@skillsbench] Författarna konstaterar att skills "delvis kan kompensera" för modellkapacitet. En tidigare version jämförde Claude Haiku med skills mot Claude Opus utan, men den jämförelsen finns inte kvar i den senaste versionen. Studien är accepterad till NeurIPS 2026 men har ändrats väsentligt mellan versionerna.

Andra studier ger en mer splittrad bild:

- **Ingen effekt i programvaruutveckling.** SWE-Skills-Bench prövade 98 publika skills på verkliga programmeringsuppgifter. 92 av dem hade ingen statistiskt säkerställd effekt, och andelen godkända krav steg bara från 76,6 till 76,9 procent. Två skills försämrade resultaten genom att agenten låste sig vid skillens egna mallar.[@sweskills]
- **Skills kan öka avståndet mellan modeller.** En studie på samma 87 uppgifter fann att skills förbättrade både en stark och en mindre öppen modell, men mest den starka. I en agentmiljö ökade avståndet mellan dem från 10,7 till 19,2 procentenheter.[@cheng]
- **Självskrivna skills hjälper inte.** När modellerna skrev sina egna skills hamnade resultaten under nivån utan skill i alla tre prövade kombinationer i SkillsBench.[@skillsbench]
- **Optimerade arbetsflöden hjälper.** Agent Workflow Memory, som låter en agent återanvända arbetsflöden från tidigare uppgifter, ökade andelen lösta webbuppgifter med 51 procent relativt och minskade antalet steg.[@awm] Microsofts SkillOpt förbättrade skills automatiskt mot en valideringsmängd och fann att både mänskligt och AI-skrivna skills i vissa fall försämrade resultaten.[@skillopt]

> [!tolkning] Forskningen stöder att skills ofta förbättrar resultaten, men inte att de alltid gör det, och inte att mindre modeller generellt kommer ikapp större. Effekten beror på uppgiften, modellen, agentmiljön och hur skillen är skriven. De flesta studier gäller tekniska uppgifter som programmering, där modellerna redan är starka. Skillverkets uppgifter handlar mer om förvaltningskunskap, där modellernas förkunskaper är svagare. Det kan förklara varför effekten i våra tester är större.

Nästan all forskning på området är preprints från 2026. Den enda sakkunniggranskade studien som nämns här är Agent Workflow Memory, som prövar en närliggande men inte identisk teknik.

## Möjliga förklaringar

> [!tolkning] Den troligaste förklaringen är att testfallen till stor del mäter *verksamhetskunskap och arbetsgång*, inte allmän förmåga. En större modell kan resonera bättre, men den vet inte utan vidare att en viss fråga ligger utanför metodens syfte eller att ett beslut ska lämnas till behörig tjänsteperson. Skillen ger den informationen direkt.

> [!hypotes] En skill kan fungera som förberedd problemlösning: metodval, prioriteringar och kvalitetskriterier är redan gjorda, så modellen behöver inte komma fram till dem själv. Hypotesen utvecklas i seriens andra del. Den förutsäger inte självklart att mindre modeller vinner mest: i piloten förbättrades Sonnet med 50 procentenheter och den minsta lokala modellen med 16. En mindre modell behöver också förmågan att följa metoden.

Det finns också en mindre smickrande förklaring. Testfallen är skrivna av samma projekt som skillsen. Om fallen speglar skillens formuleringar mäter testet delvis hur väl modellen följer en text, inte hur bra svaret är för en verklig handläggare.

## Metodologiska begränsningar

- **AI-bedömning.** Alla resultat bygger på bedömningar av Claude-modeller. Forskning visar att AI-bedömare kan påverkas av svarens ordning och längd,[@zheng] och att modeller kan känna igen och gynna sina egna svar.[@panickssery] Kontrollbedömningarna minskar men eliminerar inte risken, eftersom bedömarna kommer från samma leverantör.
- **Egna testfall.** Projektet har skrivit både skills och testfall. Osedda fall, skrivna av separata agenter utan tillgång till skillen, är ett delvis skydd, men även de är AI-genererade.
- **Ingen mänsklig granskning.** Ingen skill och inget svar har ännu granskats av en mänsklig expert.
- **Små urval och en körning.** De flesta jämförelser körs en gång per fall. Upprepade körningar visar att utfallet kan variera med omkring ±8 fall av 89 mellan två körningar.[@sv-proportionalitet]
- **Utan verktyg.** Testerna körs utan sökning och kodkörning. I en riktig AI-miljö kan resultaten bli både bättre och sämre.

## Vad resultaten kan betyda i praktiken

> [!tolkning] För uppgifter som styrs av en etablerad arbetsgång, som många i offentlig förvaltning, kan det vara mer verkningsfullt att investera i en välskriven och testad skill än i en större modell. Den större modellen behövs fortfarande för de svåraste uppgifterna, och den bästa kombinationen i testerna var alltid den starkaste modellen med skill.

Resultaten talar också för att mindre och lokalt körda modeller kan bli användbara för vissa uppgifter när de får rätt metodstöd. Det kan ha betydelse för kostnad, energiförbrukning och informationssäkerhet. I piloten låg de lokala modellerna dock långt under Sonnet med skill, och svaren behöver granskas av människor.

## Nästa steg

Skillverket kör nu en bredare jämförelse med fler skills, Haiku, Sonnet, Opus och flera lokala modeller, med osedda testfall och mätning av tid, tokens och minne per godkänt fall. Därefter behövs:

1. upprepade körningar av ett urval fall för att skatta variationen
2. en bedömare från en annan leverantör
3. en blindad granskning av ett stickprov svar gjord av verksamhetsexperter
4. testfall från verkliga ärenden, formulerade av verksamheten.

Artikeln uppdateras när den bredare körningen är klar. Skillverket är ett oberoende och öppet projekt, inte en officiell satsning från någon arbetsgivare eller offentlig organisation. Testfall, rapporter och rådata finns öppet i [testresultaten](https://github.com/baraninja/skillverket/tree/main/docs/testresultat).

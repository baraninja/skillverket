---
title: Skills som beräkningsmässig genväg – vad metodstöd kostar och vad det sparar
slug: skills-som-berakningsmassig-genvag
summary: En skill innehåller procedurkunskap som en AI-modell annars måste ta fram själv. I Skillverkets tester krävde varje svar med skill fler tokens totalt och mer tid, men per godkänt svar minskade både den genererade texten och tiden. Artikeln reder ut vilka resurser det handlar om, skiljer det som är mätt från det som ännu är en hypotes och diskuterar när en skill blir en belastning.
---

Det här är andra delen i serien *Testa, förstå, tillämpa*. [Den första delen](insikt:nar-mindre-modell-overtraffar-storre) visade att skills kraftigt höjde andelen godkända testfall för fem olika AI-modeller. Här prövas en förklaring: att en skill fungerar som en *beräkningsmässig genväg*. Uttrycket är en pedagogisk bild, inte en etablerad vetenskaplig mekanism, och resultaten visar att bilden behöver preciseras.

## Arbete som redan är gjort

När en AI-modell får en uppgift utan metodstöd måste den själv avgöra vad uppgiften kräver, välja arbetssätt, komma ihåg relevanta regler, planera, utföra och kontrollera resultatet. Mycket av det har redan gjorts av någon annan, många gånger, i organisationer som har löst samma slags uppgift. En skill tar tillvara det arbetet. Metodvalet är gjort, planeringen är strukturerad i steg och kvalitetssäkringen är formulerad som kriterier, innan modellen ens har sett frågan.

{{figur:arbetsprocess}}
Figur 1. En agents arbetsprocess utan och med skill, så som hypotesen beskriver den. Konceptuell illustration – antalet steg är inte mätt, och i mätningarna blev varje svar med skill i regel längre, inte kortare.

Det är det psykologin kallar *procedurkunskap*: kunskap om hur något görs, till skillnad från kunskap om vad som är sant. Att språkmodeller kan ändra beteende utifrån instruktioner i kontexten, utan ny träning, är väl belagt,[@brown] och studier av uppgiftsuppdelning visar att en uppgift som delats upp i rätt delsteg kan lösas betydligt bättre.[@zhou] Inom kognitionsvetenskapen finns en närliggande idé, *amorterad inferens*: att återanvända resultatet av tidigare beräkningar i stället för att räkna om från början, ungefär som när en erfaren handläggare känner igen ett ärende i stället för att resonera sig fram från grunden. Det närmaste konkreta exemplet i AI-forskningen är Microsofts SkillOpt, där en skill förbättras automatiskt i en träningsfas som kostar 21–214 miljoner tokens. Den färdiga skillen är omkring 400–2 000 tokens och används sedan utan att optimeringen behöver göras om.[@skillopt] Kostnaden betalas en gång, i förväg.

Frågan är vad genvägen faktiskt sparar. Svaret beror på vilken resurs man talar om.

## Sex saker som ofta blandas ihop

I diskussioner om AI och resurser används orden kapacitet, budget och kostnad ofta som om de vore samma sak. De är det inte, och skillnaden avgör om en skill hjälper.

*Modellkapacitet* är vad modellen kan: kunskap och resonemangsförmåga som är bestämd när modellen är tränad. En skill ändrar inte kapaciteten, men den kan kompensera för en del av det modellen inte vet.

*Kontextbudget* är hur mycket text modellen kan ta in på en gång: instruktioner, skill, underlag och samtal. En skill *förbrukar* kontext. I Skillverkets tester lade skillen och de gemensamma principerna till mellan 4 400 och 9 500 inmatade tokens per fråga.[@sv-bred]

*Beräkningsbudget* är den beräkning modellen utför. Den går åt både när modellen bearbetar indata, som instruktioner och skill, och när den genererar sitt svar, inklusive dolt resonemang som aldrig syns. Bearbetningen av indata går snabbare per token, men den är inte gratis. Här mäts beräkningen indirekt, genom antalet inmatade och genererade tokens. Forskningen om beräkning vid svarstillfället visar att mer resonemang under svaret i vissa fall kan ge lika mycket som en större modell.[@snell] Det är i genereringen som genvägen skulle kunna spara mest, om modellen behöver resonera mindre för att hitta rätt metod.

*Exekveringstid* är hur länge användaren väntar. Den beror på både inmatade och genererade tokens och på hårdvaran.

*Operationer och verktygsanrop* är hur många steg en agent tar: sökningar, filläsningar, kodkörningar. Testerna kördes helt utan verktyg, så den delen är inte mätt.

*Kvalitet per resursenhet* är det som till sist spelar roll för den som betalar: hur mycket användbart resultat man får för en given insats.

## Vad mätningarna visar

I den breda körningen besvarade fem modeller samma 262 testfall med och utan skill, och för varje svar registrerades inmatade och genererade tokens, tid och, för Claude-modellerna, uppskattad kostnad.[@sv-bred]

Räknat per svar blev arbetet *större* med skill. Claude Sonnet läste i genomsnitt 7 182 tokens i stället för 744 och genererade 1 732 i stället för 1 447, och varje svar tog 13,5 sekunder i stället för 11,4. Mönstret är detsamma för de andra Claude-modellerna. Bara Gemma genererade färre tokens per svar med skill. Det finns också en indikation på att skillen inte minskade modellernas dolda resonemang. Claude-modellerna genererade fyra till fem tokens per synligt ord, mot ungefär två för de lokala modellerna, vilket kan tyda på dolt resonemang, men skillnaden kan också bero på att modellerna delar upp svensk text i tokens på olika sätt. Med skill var kvoten oförändrad för Opus och steg något för Sonnet och Haiku. Det är en tolkning av indirekta data, men den talar emot den enklaste versionen av hypotesen, att modellen "tänker mindre" när den har en metod.

Räknat per *godkänt* svar är bilden en annan.

{{figur:resurser}}
Figur 2. Resursåtgång per godkänt testfall utan och med skill: genererade tokens, totala tokens (inklusive instruktioner och skill) och tid. Varje panel har en egen skala. Lägre är bättre.

> [!resultat] Med skill minskade de genererade tokens per godkänt fall för alla fem modellerna, för Sonnet från 3 385 till 2 091 och för Gemma från 15 830 till 1 942. Tiden per godkänt fall minskade också för alla, för Qwen4 till ungefär en fjärdedel och för Gemma till ungefär en sjundedel. Men räknat i *totala* tokens, inklusive skillens text, ökade åtgången per godkänt fall för Claude-modellerna: för Sonnet från 5 125 till 10 763. Den uppskattade kostnaden per godkänt fall sjönk ändå för Opus och Sonnet (för Sonnet från 0,041 till 0,027 dollar) och var i stort sett oförändrad för Haiku.[@sv-bred]

Att tid och kostnad per godkänt fall sjönk trots att de totala tokens ökade beror framför allt på nämnaren. För Sonnet steg den uppskattade kostnaden per svar med omkring 30 procent, men antalet godkända svar nästan fördubblades. Att ökningen per svar inte blev större beror på att inmatade tokens är billigare och snabbare att bearbeta än genererade, och att text som återkommer i varje fråga kan mellanlagras. Kostnaderna är de uppskattningar som kommandoradsverktyget redovisar, inte fakturerade belopp.

Genvägen ser alltså annorlunda ut än man kunde tro. Modellen gör inte mindre per svar. Den lämnar *färre underkända svar*, och därmed går det åt mindre per godkänt svar. Om ett underkänt svar är förlorat arbete, och någon måste fråga om, ändra eller göra om, är det kostnaden per godkänt resultat som är det relevanta måttet. Faktiska omförsök har däremot inte testats: hur många nya frågor ett underkänt svar leder till, och vad de kostar, ingår inte i mätningarna.

Det måttet har en svaghet som bör sägas rakt ut: det förutsätter att ett underkänt svar saknar värde och att ett godkänt svar är färdigt. I verkligheten kan ett nästan godkänt svar vara användbart, och även ett godkänt svar måste läsas och granskas av en människa. Kostnaden för den granskningen ingår inte i någon av siffrorna.

## Vilken budget binder?

Av mätningarna följer en slutsats som är viktigare än något enskilt tal: om en skill är en genväg beror på vilken resurs som är knapp.

I Skillverkets tester varierades resursgränserna inte systematiskt som experimentvariabel. Tekniska gränser fanns ändå. De lokala modellerna hade ett tak på 4 000 genererade tokens per svar, och tolv av Qwen4:s svar med skill, och två utan, avbröts av det taket. Gemma kördes med en kontextlängd på 32 768 tokens, och Claude-modellerna med kommandoradsverktygets egna gränser, där inget svar avbröts. Det som har observerats är alltså resursåtgången per godkänt resultat under fasta och för de flesta svar tillräckliga gränser. Hur en skill fungerar när en resurs medvetet görs knapp är en hypotes som återstår att pröva, men mätningarna gör det möjligt att formulera den precist.

Om det är *generering eller tid* som begränsar, till exempel en lokal modell på en vanlig dator där varje genererad token tar tid, talar mätningarna för att skillen kan vara en genväg, eftersom den minskade både generering och tid per godkänt svar. Om det är *kontexten* som begränsar, kostar skillen tvärtom utrymme, och en lång skill kan tränga ut underlag som behövs. Om det är *pengar* som begränsar beror utfallet på prismodellen. Med prissättning per token och mellanlagring blev den uppskattade kostnaden per godkänt svar lägre för två av tre Claude-modeller och i stort sett oförändrad för den tredje. För de lokala modellerna har ingen kostnad i pengar beräknats, och med en prismodell som tar betalt för varje inmatad token utan rabatt kunde kalkylen se annorlunda ut. Och om det är *antalet operationer* som begränsar finns ännu inga mätningar.

## Microsoft 365 Copilot och andra begränsade miljöer

Många organisationer använder AI via Microsoft 365, där användaren har begränsad kontroll över både modell och resurser. Förutsättningarna skiljer sig mellan produkterna och ska inte blandas ihop. I Microsoft 365 Copilot Chat kan användare med Microsoft Copilot (Premium) ladda upp egna skills, och Microsoft rekommenderar att SKILL.md hålls under 20 000 tecken. Skript körs utan nätverksåtkomst, utom vid webbläsaranvändning.[@ms-chat] Användaren kan välja mellan lägen som Auto, Quick response och Think deeper. Någon dokumentation om att användaren kan välja en specifik modell har inte gått att hitta.[@ms-copilot] I Agent Builder kan en agent ha högst åtta skills, varje SKILL.md *måste* vara under 20 000 tecken, och agentens egna instruktioner är begränsade till 8 000 tecken. Gränsen på åtta skills gäller uttryckligen Agent Builder och Agents Toolkit; andra utvecklingsvägar har egna gränser.[@ms-builder] I Copilot Studio väljer utvecklaren modell, och i webbappen och Teams har varje enskild ström av modellsvar en tidsgräns på fem minuter som inte går att ändra.[@ms-studio] Inte heller har det gått att hitta dokumentation om att användaren i någon av produkterna kan styra tokenbudget eller antal verktygsanrop.

Här är det framför allt kontexten som är uttryckligt begränsad, och gränsen påverkar redan Skillverket: två skills, för tjänsteskrivelser och för offentlighet och sekretess, är drygt 20 400 tecken långa och ingår därför inte i paketen för Microsoft 365 förrän de har kortats.

> [!hypotes] I miljöer där användaren inte kan välja en större modell eller ge agenten mer tid kan en välskriven skill vara ett av få sätt att förbättra resultatet. Samtidigt gör längdgränserna att varje stycke i skillen måste förtjäna sin plats. Inget av detta är prövat: Skillverkets skills har ännu inte funktionstestats i Microsoft 365 Copilot, och mätningarna gäller en annan miljö utan verktyg.

## När genvägen blir en omväg

En skill är inte gratis, och forskningen visar flera sätt den kan göra skada. När hela SKILL.md lades in i början av varje session för webbutveckling sjönk andelen lösta uppgifter (mätt som Pass@2) med 1,3–4,2 procent, och tokenkostnaden ökade med 72–91 procent för tre av fyra modeller och med 394 procent för den fjärde.[@signal] I SkillsBench förbättrades uppgifter med en till tre skills med 18–19 procentenheter, men uppgifter med fyra eller fler bara med 10, och skills som modellerna skrev själva var sämre än inga skills alls i de tre kombinationer där det prövades.[@skillsbench] Modeller använder information mitt i lång kontext sämre än i början och slutet,[@liu] och prestandan kan sjunka när mängden inmatad text växer, även för enkla uppgifter.[@chroma]

I Skillverkets egna data finns motsvarande varningstecken. För de svagaste modellerna underkändes en del fall med skill som de klarade utan. Överarbetning var den vanligaste bristen i Skillverkets tidigare tester: svar som blev för långa på enkla frågor. Innan en regel om proportionalitet infördes fälldes 51 av de 53 underkända svaren på enkla frågor enbart av ordgränsen. När regeln infördes kortades svaren från 297 till 212 ord, och andelen godkända steg från 39 till 84 av 92, framför allt för att svaren inte längre överskred ordgränsen.[@sv-proportionalitet] En regel mot att överarbeta svar fungerade först när den flyttades från slutet av instruktionen till kärnreglerna.[@sv-fordjupad]

Det ligger nära till hands att dra slutsatsen att skills ska vara så korta som möjligt. Den slutsatsen är förhastad. En studie av kostnadsmedveten omskrivning fann att en hårt förkortad skill kan göra agenten *dyrare*, eftersom den tappar de korta anvisningar som hindrar onödigt letande.[@skillremember] Och i den breda körningen fanns inget tydligt samband mellan hur lång en skill var och hur mycket den hjälpte: korrelationen över 18 skills låg mellan −0,26 och 0,18 för de fem modellerna.[@sv-bred] Med 18 skills går det inte att utesluta ett måttligt samband, men data ger inget stöd för att längre skills hjälper mer.

> [!tolkning] Det relevanta måttet är *informationsvärde per token*: hur mycket av det modellen inte själv kan komma fram till som varje del av skillen tillför. En rad som anger vilken förordning som gäller sedan 2024 kan vara värd mer än en sida allmänna råd om god struktur, som modellen redan behärskar. En effektiv skill är därför inte den kortaste, utan den där varje del bär information som modellen saknar: beslutsregler, avgränsningar, kvalitetskriterier, kända fallgropar och aktuella hänvisningar.

{{figur:budgetkurva}}
Figur 3. Hypotetiskt samband mellan resursbudget och kvalitet. Kurvorna är påhittade och illustrerar hypotesen, inte mätdata.

## Hur hypotesen kan prövas

Den skärpta hypotesen är att en skill byter en fast kostnad i kontext mot en lägre andel underkända svar, och att bytet lönar sig mer ju knappare genereringen och tiden är och ju mindre modellen själv vet om uppgiften. Den kan prövas på tre sätt med Skillverkets testmotor.

Det första är *budgetvarianter*: samma uppgifter med olika tak för genererade tokens, kontext och tid, och i agentmiljöer för antal verktygsanrop. Hypotesen förutsäger att skillens fördel ökar när generering och tid begränsas, men minskar när kontexten begränsas. Det andra är *borttagningsförsök*, där delar av skillen tas bort en i taget för att mäta informationsvärdet hos metodsteg, beslutsregler, kriterier och exempel, kompletterat med en irrelevant text av samma längd som kontroll. Det tredje är att alltid redovisa resursåtgång per godkänd uppgift tillsammans med andelen godkända, och att skilja genererade tokens från totala. Ett liknande krav på att redovisa kostnad tillsammans med träffsäkerhet har framförts i forskningen om AI-agenter.[@kapoor]

Det som redan har stöd i Skillverkets tester är mer begränsat men praktiskt: lägg det som alltid behövs i SKILL.md (testerna kördes utan referensfiler, så resultaten gäller SKILL.md ensam), skriv in proportionalitet så att enkla frågor får korta svar, ge skillen en tydlig avgränsning och mät vad den kostar. Att skills sparar resurser i allmänhet är inte visat. Vad Skillverkets tester visar är att de minskade den genererade texten och tiden per godkänt resultat, men inte de totala tokens för Claude-modellerna, i en miljö där resursgränserna inte varierades och för det mesta inte var bindande.

Skillverket är ett oberoende och öppet projekt, inte en officiell satsning från någon arbetsgivare eller offentlig organisation. [Seriens tredje del](insikt:verksamhetskompetens-som-digital-infrastruktur) diskuterar vad resultaten kan betyda för organisationer.

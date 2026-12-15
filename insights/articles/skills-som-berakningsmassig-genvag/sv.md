---
title: Skills som beräkningsmässig genväg – när AI behöver göra mindre för att åstadkomma mer
slug: skills-som-berakningsmassig-genvag
summary: En skill kan ge en AI-agent färdig procedurkunskap som den annars måste ta fram själv. Det kan spara tokens, tid och arbetssteg – men forskningen visar att skills lika ofta ökar resursåtgången. Artikeln prövar hypotesen och föreslår hur den kan testas.
---

Det här är andra delen i serien *Testa, förstå, tillämpa*. [Den första delen](insikt:nar-mindre-modell-overtraffar-storre) visade att skills kraftigt förbättrade andelen godkända testfall i Skillverkets tester. Här diskuteras en möjlig förklaring: att en skill fungerar som en *beräkningsmässig genväg*. Uttrycket används som en pedagogisk bild, inte som en etablerad vetenskaplig mekanism.

## Problemet: AI måste ofta uppfinna arbetsflödet på nytt

När en AI-agent får en uppgift utan metodstöd måste den själv avgöra vad uppgiften kräver, välja arbetssätt, leta efter relevant kunskap, planera stegen, utföra dem och kontrollera resultatet. Om första försöket inte räcker börjar den om.

En erfaren handläggare gör inte så. Hon eller han vet redan hur en tjänsteskrivelse ska byggas upp, vilka kontroller som krävs och vilka fallgropar som är vanliga. Den kunskapen är förvärvad en gång och används sedan gång på gång.

{{figur:arbetsprocess}}
Figur 1. En agents arbetsprocess utan och med skill. Konceptuell illustration – antalet steg är inte mätt.

## Modellkapacitet är inte samma sak som resursbudget

En kraftfull modell med generös budget kan ofta klara uppgiften ändå: den har bred kunskap och kan resonera sig fram till en rimlig metod. Men i praktiken arbetar AI-agenter ofta med begränsade resurser: en tokenbudget, ett kontextfönster, en tidsgräns eller ett begränsat antal verktygsanrop. En mindre modell har dessutom mindre förkunskap att resonera utifrån.

> [!hypotes] Skills kompenserar inte bara för begränsad modellkapacitet, utan också för begränsad tid, kontextlängd, tokenbudget och antal tillåtna operationer. Om metodval, prioriteringar och kvalitetskriterier redan finns i skillen kan en större del av budgeten användas till själva uppgiften.

{{figur:budget}}
Figur 2. Hur en begränsad budget kan fördelas utan och med skill. Hypotetisk illustration med påhittade andelar.

## Skillen som återanvändbar procedurkunskap

En skill innehåller den sortens kunskap som psykologin kallar *procedurkunskap*: kunskap om hur något görs. I Skillverket består den av metodsteg, beslutsregler, prioriteringar, kvalitetskriterier, vanliga fallgropar, avgränsningar och ibland mallar och skript.

Att modeller kan ändra beteende utifrån instruktioner i kontexten, utan träning, visades tidigt i forskningen om språkmodeller.[@brown] Studier av uppgiftsuppdelning visar att en uppgift som delats upp i rätt delsteg kan lösas med betydligt färre exempel än annars.[@zhou]

Inom kognitionsvetenskapen finns en närliggande idé, *amorterad inferens*: att återanvända resultat av tidigare beräkningar i stället för att räkna om från början. Det är en analogi, inte samma mekanism. Det närmaste konkreta exemplet i AI-forskningen är Microsofts SkillOpt, där en skill förbättras automatiskt i en träningsfas som kostar 21–214 miljoner tokens. Den färdiga skillen är 300–2 000 tokens och kräver inga extra modellanrop vid användning.[@skillopt] Kostnaden betalas alltså en gång, i förväg.

## Vad forskningen säger om kvalitet och resursåtgång

Forskningen ger stöd för att skills ofta förbättrar kvaliteten. Stödet för att de minskar resursåtgången är svagare och splittrat.

- **Både mer och mindre.** I SkillsBench minskade tokenåtgången med skills för vissa modeller och ökade kraftigt för andra. Författarna skriver att skills "inte flyttar tokenåtgången i en enda riktning". Kostnaden per körning sjönk för de dyraste modellerna och steg för de billigaste. Tiden var i stort sett oförändrad, men den långsammare hälften av konfigurationerna blev snabbare.[@skillsbench]
- **Färre steg med arbetsflödesminne.** Agent Workflow Memory, som återanvänder arbetsflöden från tidigare uppgifter, löste fler webbuppgifter med i genomsnitt 5,9 steg i stället för 7,9.[@awm] Det är det tydligaste sakkunniggranskade belägget för färre steg, men gäller inte SKILL.md-formatet.
- **Lång skill i början kostar.** När hela SKILL.md lades in i början av varje session för webbutveckling sjönk andelen lösta uppgifter med 1,3–4,2 procent och tokenkostnaden ökade med 72–394 procent. Bara 17–36 procent av kombinationerna av skill och projekt blev bättre.[@signal]
- **Kortare är inte alltid billigare.** En studie av kostnadsmedveten omskrivning fann att en hårt förkortad skill kan göra agenten *dyrare*, eftersom den tappar de korta anvisningar som hindrar onödigt letande och felsökning.[@skillremember]
- **Fokuserad kontext hjälper.** Modeller använder information i mitten av lång kontext sämre,[@liu] och en företagsrapport visar att korta, fokuserade underlag ger bättre resultat än fulla.[@chroma] Det stöder idén att skills laddas först när de behövs.

> [!notera] Ingen studie som vi har hittat har prövat skills mot uttryckliga gränser för antal operationer eller verktygsanrop. Den delen av hypotesen är otestad. Forskningen om att mindre modeller kan matcha större med mer beräkning vid inferens gäller dessutom bara under särskilda villkor, till exempel matematiska problem av måttlig svårighet.[@snell]

### Vad Skillverkets egna tester visar

> [!resultat] I den breda körningen med 262 fall per modell läste Claude Sonnet ungefär tio gånger fler tokens med skill, och varje svar tog något längre tid (13,5 mot 11,4 sekunder). Men eftersom betydligt fler fall godkändes minskade åtgången *per godkänt fall*: från 3 385 till 2 091 genererade tokens, från 27 till 16 sekunder och från 0,041 till 0,027 dollar i uppskattad kostnad. För Opus halverades tiden per godkänt fall, och för de lokala modellerna Qwen4 och Gemma sjönk den till ungefär en fjärdedel (från 193 respektive 327 sekunder till 49).[@sv-bred]

Effekten kommer alltså främst av att fler svar blir användbara, inte av att varje svar blir billigare. Det är ett resultat från 56 fall per villkor och ska tolkas försiktigt.

Svarslängden visar samma dubbelhet. I Sonnet-utvärderingen av 92 skills blev svaren i genomsnitt 55 procent längre med skill (467 mot 725 ord).[@sv-sonnet] I Metodbiblioteket blev de inte längre alls.[@sv-metod] När en regel om proportionalitet infördes kortades svaren på enkla frågor från 297 till 212 ord, och andelen godkända steg från 39 till 84 av 92.[@sv-proportionalitet]

Placeringen av innehållet spelar också roll. I den tidigaste piloten gav en generell instruktion 40 procent godkända, SKILL.md 53 procent och SKILL.md med alla referensfiler 67 procent.[@sv-pilot1] När centralt innehåll i de sju svagaste skillsen flyttades från referensfiler till SKILL.md steg andelen godkända från 48 till 90 procent, men samtidigt ändrades de gemensamma principerna, så effekterna går inte att skilja åt.[@sv-forbattring] En regel om att inte överarbeta svar fungerade först när den flyttades från slutet av instruktionen till kärnreglerna.[@sv-fordjupad]

## Varför detta kan vara särskilt relevant i Microsoft 365 Copilot

I många organisationer används AI via Microsoft 365. Där har användaren begränsad kontroll över resurserna, och förutsättningarna skiljer sig mellan produkterna:

- **Microsoft 365 Copilot Chat:** användare med Microsoft Copilot (Premium) kan ladda upp egna skills. Microsoft rekommenderar att SKILL.md hålls under 20 000 tecken. Användaren kan välja mellan lägena Auto, Quick response och Think deeper, men inte en specifik modell. Skript körs utan nätverksåtkomst.[@ms-chat]
- **Agent Builder:** en agent kan ha högst åtta skills, och SKILL.md *måste* vara under 20 000 tecken. Agentens egna instruktioner är begränsade till 8 000 tecken – Microsoft motiverar skills med att de ger plats för längre vägledning utan att instruktionsföljandet försämras.[@ms-builder]
- **Copilot Studio:** utvecklaren väljer modell. Varje modellsvar har en tidsgräns på fem minuter, och allt innehåll måste rymmas i modellens kontextfönster.[@ms-studio]

Ingen av produkterna dokumenterar att användaren kan styra tokenbudget eller antal verktygsanrop.

> [!hypotes] När användaren inte kan välja en större modell eller ge agenten mer tid kan en välskriven skill vara ett av få sätt att förbättra resultatet. Det är inte prövat: Skillverkets skills har ännu inte funktionstestats i Microsoft 365 Copilot.

Gränserna påverkar redan Skillverket. Skillen för tjänsteskrivelser är 20 465 tecken lång och utesluts därför ur paketen för Microsoft 365 tills den kortats.

## När skills själva blir en belastning

En skill kostar kontext och kan styra fel. Forskningen pekar på flera risker: skills som pekar ut en tung arbetsgång när en enkel lösning hade räckt, skills som tränger undan modellens egen bättre strategi,[@skillsbench] och skills som gör kontrollistor till obligatoriskt extraarbete.[@signal] Självskrivna skills presterade sämre än ingen skill alls.[@skillsbench]

I Skillverkets tester var överarbetning den vanligaste bristen: svar som blev för långa på enkla frågor eller föreslog för många ändringar när underlaget redan höll.

{{figur:budgetkurva}}
Figur 3. Hypotetiskt samband mellan resursbudget och kvalitet. Kurvorna är påhittade och illustrerar hypotesen, inte mätdata.

## Hur hypotesen kan testas

Skillverkets testmotor kan byggas ut för att pröva hypotesen:

1. **Budgetvarianter.** Samma uppgifter körs med olika tak för genererade tokens, kontextfönster, tid och, i agentmiljöer, antal verktygsanrop. Hypotesen förutsäger att skillens fördel *ökar* när budgeten minskar.
2. **Resursåtgång per godkänd uppgift** som nyckeltal: tokens, tid, minne och kostnad delat med antal godkända fall, redovisat tillsammans med andelen godkända. Ett liknande krav på att alltid redovisa kostnad tillsammans med träffsäkerhet har framförts i forskningen om AI-agenter.[@kapoor]
3. **Ablationstester.** Delar av skillen tas bort en i taget – metodsteg, beslutsregler, kvalitetskriterier, fallgropar, exempel – för att se vad som faktiskt gör nytta.
4. **Längdmatchad kontroll.** En irrelevant text av samma längd som skillen visar hur mycket av effekten som bara beror på mer kontext.

## Konsekvenser för hur skills bör utformas

> [!tolkning] Om hypotesen stämmer bör skills vara korta, fokuserade och innehålla det modellen inte själv kan komma fram till: beslutsregler, avgränsningar, kvalitetskriterier och kända fallgropar. Allmän kunskap som modellen redan har tillför kostnad men inte värde.

Praktiska slutsatser som redan stöds av tester: lägg det viktigaste i SKILL.md och inte i referensfiler, skriv in proportionalitet så att enkla frågor får korta svar, och ge skillen en tydlig avgränsning. Att skills sparar resurser i allmänhet är däremot inte visat. Det är en hypotes som behöver testas.

Skillverket är ett oberoende och öppet projekt, inte en officiell satsning från någon arbetsgivare eller offentlig organisation. [Seriens tredje del](insikt:verksamhetskompetens-som-digital-infrastruktur) diskuterar vad resultaten kan betyda för organisationer.

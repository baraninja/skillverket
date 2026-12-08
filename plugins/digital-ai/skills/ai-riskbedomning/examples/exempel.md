# Exempel: AI-stöd för prioritering av ansökningar om försörjningsstöd

*Syntetiskt exempel. Norrby kommun är fiktiv. Visar arbetsgången, inte en rättslig bedömning.*

## Uppdraget

> Socialförvaltningen i Norrby kommun överväger en tjänst från en leverantör som läser inkomna ansökningar om ekonomiskt bistånd, sammanfattar dem och markerar ärenden som "troligen komplicerade" så att erfarna handläggare tar dem först. Förvaltningschefen frågar: "Är det här högrisk enligt AI-förordningen, och vad behöver vi göra?"

## Klassning (utdrag ur klassnings-PM)

| Steg | Svar | Motivering |
|---|---|---|
| AI-system? | Ja | Språkmodell som drar slutsatser och genererar sammanfattningar och markeringar (art. 3.1) |
| Förbjuden praktik? | Nej, preliminärt | Ingen social poängsättning så länge markeringen bara används för ärendefördelning; pröva om den återanvänds i andra sammanhang |
| Bilaga III? | Troligen ja, punkt 5 a | Används av offentlig myndighet i handläggningen av rätt till en offentlig förmån |
| Undantag art. 6.3? | Troligen inte | Markeringen bygger på uppgifter om den sökande (profilering), och då gäller undantaget aldrig. Även sammanfattningen kan påverka bedömningen |
| Transparens? | Ej direkt interaktion med sökande | Men art. 26.11 – information till sökande om att högrisksystem används |

**Preliminär slutsats:** trolig högrisk (bilaga III punkt 5 a); kraven gäller från 2 december 2027. Kommunen är tillhandahållare – men blir leverantör om den ändrar ändamålet eller gör väsentliga ändringar. FRIA (art. 27) krävs före första användning när kraven gäller. *Preliminär – juridisk bedömning krävs.*

## Riskregister (utdrag)

| Id | Skadekedja | Nivå | Befintliga åtgärder | Föreslagna åtgärder |
|---|---|---|---|---|
| R-01 | Ansökan skriven på enkel svenska eller med stöd av tolk → systemet markerar den oftare som komplicerad → sökande med annat modersmål → systematiskt längre handläggningstid | Hög (konsekvens allvarlig, sannolikhet medel – känt mönster i språkmodeller, inte testat här) | Leverantören uppger att "modellen är biastestad" (P) | Gruppvis test med syntetiska ansökningar (T-01, `ai-agentutvardering`); mäta väntetid per grupp i drift |
| R-02 | Sammanfattningen utelämnar uppgift om akut behov → handläggaren läser bara sammanfattningen → sökande med akut behov → nödprövning fördröjs | Hög | Inga | Krav på att originalansökan alltid öppnas; särskild regel för akuta signaler som inte bygger på AI |
| R-03 | Ansökningar med socialtjänstuppgifter skickas till leverantörens molntjänst → utlämnande utan prövat lagstöd → sökande → sekretessincident | Medel–hög | Avtal utlovar EU-lagring (P) | Jurist prövar 10 kap. 2 a § OSL och avtalet; DPIA |
| R-04 | Hög ärendebelastning → handläggare följer markeringen utan egen bedömning → sökande → felprioritering som ingen upptäcker | Medel | Planerad utbildning (Pl) | Mäta andel avvikelser från markeringen; stickprov |
| R-05 | Leverantören byter underliggande modell → beteendet ändras utan test → alla sökande → okänd kvalitetsförändring | Medel | Inga | Avtalskrav på förhandsbesked och regressionstest vid modellbyte |

## Sammanfattning till förvaltningschefen

Användningen är troligen ett högrisksystem eftersom den används i handläggningen av försörjningsstöd och bygger på uppgifter om den sökande. De allvarligaste riskerna är att vissa grupper systematiskt får längre handläggningstid och att akuta behov missas i sammanfattningen. Innan en pilot behövs juridisk prövning av klassning och sekretess, DPIA, ett biastest med syntetiska ansökningar och MBL-förhandling. Ingen av leverantörens påstådda åtgärder är ännu belagd.

*Granskas av: kommunjurist (klassning, OSL), dataskyddsombud (DPIA), informationssäkerhetssamordnare (leverantör och drift), enhetschef försörjningsstöd (konsekvenser för sökande).*

# Svensk kontext för enkätanalys

## Rättsliga krav
- **Dataskyddsförordningen (GDPR) och dataskyddslagen (2018:218)** gäller så länge svaren kan kopplas till en person – även indirekt (kodnyckel, unika kombinationer av bakgrundsvariabler, IP-adress). "Anonym enkät" är ofta i själva verket pseudonymiserad. Analysen ska hålla sig inom det ändamål som angavs i informationen till de svarande, och uppgiftsminimering gäller även analysfiler: ta bort variabler som inte behövs.
- **Känsliga personuppgifter** (hälsa, etniskt ursprung, religion m.m., art. 9 GDPR) kräver särskild försiktighet, både i slutna frågor och i fritext.
- **Offentlighet och sekretess:** inkomna enkätsvar hos en myndighet kan vara allmänna handlingar (2 kap. tryckfrihetsförordningen). Sekretess kan gälla enligt offentlighets- och sekretesslagen (2009:400), t.ex. statistiksekretess i 24 kap. 8 § för uppgifter som behandlas för statistikändamål, eller sekretess inom socialtjänst och vård. Bedömningen görs av myndigheten; skillen gör inte sekretessprövning.
- **Etikprövning:** om enkäten ingår i forskning och behandlar känsliga personuppgifter krävs etikprövning enligt lagen (2003:460) om etikprövning av forskning som avser människor. Ordinarie verksamhetsuppföljning är normalt inte forskning, men gränsen kräver bedömning.

## Röjandekontroll och små grupper
- Det finns ingen enhetlig lagstadgad gräns för minsta antal svarande i en redovisad cell. Många organisationer använder 5 eller 10 svarande som minimum (etablerad praxis, varierar). SCB har en handbok i statistisk röjandekontroll och Eurostat-finansierade ESSnet har en handbok om statistical disclosure control (Hundepool m.fl.).
- Även celler över gränsen kan röja: om alla i en liten grupp svarat samma sak vet läsaren vad var och en svarat (dominans). Kombinationer av bakgrundsvariabler (enhet × kön × åldersgrupp) kan peka ut en person.
- Sekundär röjning: om totalen och alla celler utom en redovisas kan den undertryckta cellen räknas fram.
- För större publiceringar eller öppna data: använd `rojanderiskbedomning`.

## Svenska referenser och jämförelser
- **SCB** har handböcker om frågekonstruktion (Frågor och svar) och om kvalitet i statistik; SCB:s kvalitetsdeklarationer är förebild för metodredovisning.
- **Kommunala och regionala jämförelser:** nationella brukarundersökningar (t.ex. Socialstyrelsens undersökning om vad äldre tycker om äldreomsorgen, SCB:s medborgarundersökning som kommuner beställer) har egna metoder. Jämför bara egna resultat med dem om frågor, population och metod överensstämmer – annars som kontext, inte som jämförelse.
- **Kolada (RKA)** innehåller resultat från flera nationella brukarundersökningar per kommun.

## Normativ status i den här skillen
| Typ | Exempel |
|---|---|
| Rättsligt krav | GDPR, dataskyddslagen, OSL, etikprövningslagen |
| Officiell rekommendation | SCB:s handböcker, Eurostat/ESS-kvalitetsramverk |
| Forskningsbaserad metodik | Wilson-intervall, viktningsmetoder, bortfallsforskning, Likertdebatten |
| Etablerad praxis | Röjandegränser på 5–10, AAPOR:s definitioner, andel positiva som huvudmått |
| AI-verkstadens rekommendation | Visa alltid fördelning för Likert; metodruta först |

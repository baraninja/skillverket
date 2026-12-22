# Exempel: Underlag om äldres hälsa och omsorg i Norrby kommun

*Syntetiskt exempel. Visar arbetsgången utan verktyg; inga verkliga värden anges.*

## Uppdraget
> En utredare i Norrby kommun (fiktiv) ska ta fram ett faktaunderlag inför en äldreplan: antal äldre nu och framöver, hälsa, hemtjänst och särskilt boende samt hur Norrby står sig mot liknande kommuner.

## Hur skillen hanterar det

| Delfråga | Källa | Var | Nivå och uppdatering | Fallgrop |
|---|---|---|---|---|
| Antal invånare 65+, 80+ i dag | SCB | Statistikdatabasen, befolkning efter ålder och kön per kommun | Kommun, årligen (31 dec) | Mätdag; publiceras i början av året efter |
| Antal äldre framöver | Kommunens egen befolkningsprognos; SCB:s framskrivning gäller riket | Kommunens planeringsavdelning | Kommun | SCB:s rikets framskrivning kan inte brytas ner till Norrby utan modell – se `prognosmetodik` |
| Hälsa hos äldre | Folkhälsomyndigheten (Hälsa på lika villkor), Socialstyrelsen (dödsorsaker, läkemedel) | Folkhälsodata; Socialstyrelsens statistikdatabas | Ofta län eller sammanslagna år | Kommunvärden kan saknas eller vara osäkra |
| Hemtjänst och särskilt boende | Socialstyrelsen (insatser enligt SoL); Kolada | Statistikdatabasen; Kolada-nyckeltal för äldreomsorg | Kommun, årligen | Definition av "beviljad" kontra "verkställd"; privat regi |
| Brukarnas upplevelse | Socialstyrelsen, "Vad tycker de äldre om äldreomsorgen?" via Kolada | Kolada, enhetsdata för boenden | Kommun och enhet | Svarsfrekvens; små enheter maskeras |
| Jämförelse | Kolada | Jämförelsegruppen "Liknande kommuner, äldreomsorg" | Kommun | Gruppens sammansättning ändras; se `nyckeltalsanalys` |

**Utan verktyg** skriver skillen: "Jag har inte hämtat några värden. Tabellen anger var uppgifterna finns. Klistra in uttagen, så hjälper jag till med sammanställningen." Med Kolada- eller SCB-verktyg hämtas värdena och redovisas med `templates/kallredovisning.md`.

**Mänsklig granskning:** utredaren stämmer av värdena mot källorna och kontrollerar med Socialstyrelsen om definitionen av hemtjänsttimmar ändrats under perioden.

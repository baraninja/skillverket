# Vanliga fel i demografisk analys

| Fel | Varför det är fel | Gör i stället |
|---|---|---|
| Prognos och utfall blandas i samma serie | Läsaren tror att framskrivna år är registrerade, och gamla framskrivningar ligger kvar när utfall finns | Märk typ per år (utfall/framskrivning/prognos), streckad linje efter sista utfall, byt ut framskrivna år mot utfall |
| Jämför prognoser med olika startår som om de vore samma | En framskrivning från 2024 har ett annat 2025 än utfallet | Ange startår och källa; jämför förändring från respektive startår eller kalibrera till senaste utfall |
| Procent på små tal | +50 % kan vara 4 personer | Redovisa antal, poola år, använd perioder |
| Egna dödsrisker och fruktsamhetstal i en liten kommun | Slumpen styr per ålder | Referensens mönster med SMR respektive skalning |
| Ett enda skattningsår | Tillfälliga toppar (invandring, ett bostadsområde, pandemi) blir permanenta | Pool flera år och motivera valet |
| Nettoflyttning som risk | Ger orimliga resultat när befolkningen växer eller krymper kraftigt | Utflyttning som risk, inflyttning som antal |
| Indelningsändring missas | Ett hopp i folkmängden tolkas som verklig förändring | Kontrollera kommun- och länsändringar (se `kartvisualisering`) och oförklarad rest i balansekvationen |
| Summan av delar tas för total efter 2025 | SCB:s röjandeskydd gör att delar och total skiljer | Använd publicerad total, kalibrera åldersfördelningen, redovisa resten |
| Åldersbegrepp blandas | Ålder 31 december, ålder vid händelsen och födelseår ger olika tal | Använd ålder uppnådd under året konsekvent (SCB:s standard) |
| Försörjningskvot med andra åldersgränser | 15–64 och 20–64 ger olika värden | Ange gränserna; använd SCB:s definition för svenska jämförelser |
| Trend förlängs mekaniskt | Täckningsgrad som går mot noll eller tillväxt utan tak | Scenarier med motiverade nivåer |
| Riksframskrivningen används för en kommun | Kommunens flyttmönster skiljer sig helt | Jämför med index eller använd SCB:s regionala framskrivning |
| Mittscenariot presenteras som det sannolika | Inget sannolikhetsresonemang gjort | Kalla det huvudalternativ och visa spannet |
| Bostadsbyggande antas ge bara nya invånare | En del inflyttare kommer från andra delar av kommunen | Lägg extra inflyttning som scenario och stäm av med samhällsbyggnad |
| Behov likställs med platser | Täckningsgrad, beläggning och huvudman avgör | Redovisa antagandena från behov till platser separat |
| Modellen redovisas som kommunens prognos | Skillens modell är en analysmodell | Märk "inte en officiell prognos" och hänvisa till kommunens egen prognos |

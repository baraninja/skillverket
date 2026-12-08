# Regressionsutdata från en kollega (syntetiska)

Utfall: sjukfrånvaro i procent av ordinarie arbetstid per arbetsplats, Norrby kommun 2026. Linjär regression (OLS). n = 64 arbetsplatser.

| Variabel | Koefficient | Std.fel | p-värde | 95 % KI |
|---|---|---|---|---|
| Konstant | 3,10 | 1,02 | 0,003 | 1,06 till 5,14 |
| Antal anställda per chef | 0,08 | 0,03 | 0,010 | 0,02 till 0,14 |
| Andel timanställda (%) | 0,05 | 0,04 | 0,22 | −0,03 till 0,13 |
| Verksamhet: äldreomsorg (ref. administration) | 2,40 | 0,71 | 0,001 | 0,98 till 3,82 |
| Verksamhet: skola (ref. administration) | 1,10 | 0,69 | 0,12 | −0,28 till 2,48 |

R² = 0,41

Kollegans slutsats: "Om vi minskar antalet anställda per chef med 10 sjunker sjukfrånvaron med 0,8 procentenheter. Andelen timanställda har ingen betydelse."

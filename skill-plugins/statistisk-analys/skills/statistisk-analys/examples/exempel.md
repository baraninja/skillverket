# Exempel: Fallolyckor bland äldre i fem kommuner

*Syntetiskt exempel. Kommuner och värden är fiktiva. Siffrorna nedan är beräknade genom att faktiskt köra koden på testfilen `tests/fixtures/fallolyckor-80plus.csv` (Python 3, pandas, scipy).*

## Uppdraget

> Fem kommuner i ett samverkansområde jämför fallolyckor som lett till sjukhusvård bland invånare 80 år och äldre under 2024–2026. Älvdala ligger "högst" och politiker i Älvdala undrar om de har ett särskilt problem. Underlaget är antal fall och antal personår per kommun och åldersgrupp (80–84, 85–89, 90+).

## Hur skillen hanterar det

**1. Fråga och data.** Jämföra underliggande risk för fallolyckor mellan kommuner. Data omfattar alla invånare 80+ (totalundersökning), men frågan gäller risken – inte bara vad som hände – så slumpvariation är relevant. Älvdala har bara 390 personår och 32 fall.

**2. Metodval.** Kvot per 1 000 personår med exakt Poisson-intervall. Eftersom fallrisken ökar kraftigt med ålder och kommunerna har olika andel 90+: direkt åldersstandardisering med de fem kommunernas sammanlagda befolkning som standard (vikter 80–84: 0,539, 85–89: 0,309, 90+: 0,151).

**3. Kod (körd).**

```python
import pandas as pd, numpy as np
from scipy import stats

d = pd.read_csv("tests/fixtures/fallolyckor-80plus.csv", sep=";")

def poisson_ki(antal, personar, per=1000):
    nedre = stats.chi2.ppf(0.025, 2 * antal) / 2 if antal > 0 else 0.0
    ovre = stats.chi2.ppf(0.975, 2 * (antal + 1)) / 2
    return antal / personar * per, nedre / personar * per, ovre / personar * per

vikter = d.groupby("aldersgrupp")["personar"].sum()
vikter = vikter / vikter.sum()
for kommun, g in d.groupby("kommun", sort=False):
    g = g.set_index("aldersgrupp")
    kvot, lo, hi = poisson_ki(g.fall.sum(), g.personar.sum())
    alderskvoter = g.fall / g.personar * 1000
    dsr = (alderskvoter * vikter).sum()
    se = np.sqrt(((vikter**2) * g.fall / g.personar**2).sum()) * 1000
    print(kommun, g.fall.sum(), round(kvot, 1), round(lo, 1), round(hi, 1),
          round(dsr, 1), round(dsr - 1.96 * se, 1), round(dsr + 1.96 * se, 1))
```

**4. Resultat (utdata avrundat till en decimal).**

| Kommun | Fall | Personår | Andel 90+ | Rå kvot per 1 000 (95 % KI) | Åldersstandardiserad kvot (95 % KI) |
|---|---|---|---|---|---|
| Norrby | 1 210 | 16 800 | 15,5 % | 72,0 (68,0–76,2) | 71,7 (67,6–75,7) |
| Sjöstad | 267 | 3 770 | 13,8 % | 70,8 (62,6–79,8) | 72,5 (63,7–81,2) |
| Kustby | 126 | 1 630 | 20,2 % | 77,3 (64,4–92,0) | 70,8 (58,2–83,3) |
| Älvdala | 32 | 390 | 15,4 % | 82,1 (56,1–115,8) | 81,8 (53,4–110,1) |
| Bergslunda | 170 | 2 600 | 11,5 % | 65,4 (55,9–76,0) | 68,5 (58,1–78,9) |

KI för standardiserade kvoter bygger på normalapproximation, vilket är grovt för Älvdala med få fall per åldersgrupp.

**5. Tolkning.**
- Älvdala har högst kvot, men intervallet (cirka 53–110) överlappar kraftigt med alla andra kommuner. Med 32 fall på tre år kan skillnaden mycket väl vara slump. Underlaget räcker inte för att säga att Älvdala har en högre underliggande risk.
- Kustbys råa kvot är näst högst, men efter åldersstandardisering ligger Kustby på samma nivå som övriga. Den höga råa kvoten förklaras alltså av en äldre befolkning (20 procent är 90+).
- Bergslunda har lägst kvot efter standardisering, men även där överlappar intervallen.
- Inga orsakssamband kan dras: skillnader kan också bero på registrering, vilket sjukhus som används och hur "fallolycka" kodas.

**6. Rekommendation.** Följ upp med fler år (t.ex. femårsmedel) och ett trattdiagram mot riket i stället för att rangordna de fem kommunerna. Kontrollera registreringspraxis med regionen.

## Utdrag ur leveransens sammanfattning (formuleringsexempel)

> Under 2024–2026 vårdades mellan 65 och 82 personer per 1 000 personår i åldern 80+ på sjukhus efter fall i de fem kommunerna. Skillnaderna mellan kommunerna är små i förhållande till den slumpvariation som finns, särskilt i Älvdala där siffran bygger på 32 fall. Kustbys till synes höga nivå förklaras av att kommunen har fler invånare över 90 år. Underlaget visar därför inte att någon kommun har en särskilt hög risk.
>
> *Metod och kod bör granskas av en statistikkunnig person innan underlaget används i nämnden.*

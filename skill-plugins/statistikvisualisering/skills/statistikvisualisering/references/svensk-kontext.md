# Svensk kontext

## Sifferformatering enligt Myndigheternas skrivregler

Myndigheternas skrivregler (Språkrådet, 8:e upplagan 2014) är förvaltningens gemensamma skrivregler – en officiell rekommendation, inte lag. Tillämpat på diagram och tabeller:

| Regel | Exempel |
|---|---|
| Decimalkomma | 3,7 procent |
| Mellanrum (helst fast) som tusentalsavgränsare i tal med fler än fyra siffror; fyrsiffriga tal får skrivas ihop | 12 450 invånare, 2 300 eller 2300 |
| Mellanrum före procent- och enhetstecken | 14 %, 25 kr |
| I löptext skrivs "procent" gärna ut | 14 procent |
| Procentenheter för skillnad mellan andelar | ökade med 3 procentenheter (inte "3 procent") |
| Minustecken, inte bindestreck | −2,1 |
| Datum | 2026-12-08 eller 8 december 2026 |
| Tidsintervall med tankstreck utan mellanrum | 2021–2025 |
| Årtal och kommunkoder utan mellanrum | 2026, kommunkod 0180 |

Programvara har ofta engelsk standard (decimalpunkt, tusentalskomma). Kontrollera axlar, etiketter och hovertexter.

## Krav på tillgänglighet

- **Lagen (2018:1937) om tillgänglighet till digital offentlig service (DOS-lagen)** gäller offentliga aktörers webbplatser och dokument på webben och hänvisar till standarden EN 301 549, som bygger på WCAG (nivå AA). Diagram i publicerade rapporter omfattas alltså i regel. Digg har varit tillsynsmyndighet; uppgiften förs över till Digitaliseringsmyndigheten 2027-01-01 – kontrollera aktuell tillsynsmyndighet.
- WCAG-kriterier som berör diagram: 1.1.1 (textalternativ), 1.4.1 (färg inte enda sättet), 1.4.3 (textkontrast), 1.4.11 (kontrast för grafiska objekt).
- **Språklagen 11 §**: språket i offentlig verksamhet ska vara vårdat, enkelt och begripligt – gäller även rubriker och förklaringar i diagram.

## Källangivelse för svenska datakällor

Ange källa, år och om data är bearbetade. Flera källor har egna krav:
- Kolada: "Källa: Kolada" – vid egen bearbetning anges inte Kolada som källa till bearbetningen ("Egen bearbetning av data från Kolada").
- SCB: "Källa: SCB" och tabellnamn/år.
- Vården i siffror: "Källa: Vården i siffror (SKR)".
Se `svenska-datakallor` för fler källor.

## Sekretessmarkerade värden

Svenska statistikkällor maskerar små tal (t.ex. "..", "x" eller tom cell). Visa dem som luckor och förklara i fotnot. Räkna inte fram maskerade värden ur totaler – det kan röja uppgifter (se `rojanderiskbedomning`).

## Förtroendevalda som mottagare

Nämnd- och fullmäktigeunderlag läses ofta utskrivna i gråskala eller på surfplatta. Pröva diagrammet i gråskala och i liten storlek. Saklighet (1 kap. 9 § regeringsformen) innebär att budskapsrubriker inte får vinklas.

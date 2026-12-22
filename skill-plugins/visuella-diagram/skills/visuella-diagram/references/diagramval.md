# Välja diagramtyp och visuellt språk

## Vilken typ för vilken fråga?

| Fråga | Diagramtyp | Kommentar |
|---|---|---|
| I vilken ordning sker stegen, och var finns valen? | `flode` | Upp till cirka 15 steg. Fler: dela upp i delprocesser. |
| Vem gör vad, och var sker överlämningarna? | `simbana` | En bana per roll eller enhet. Bra för nuläge och förbättringsarbete (`processkartlaggning`). |
| Hur är organisationen uppbyggd? | `hierarki` | Funktioner, inte personer. Stab streckad. |
| Vilket utfall gäller i vilket fall? | `beslutstrad` | Ja/nej-frågor för vägledning. Kontrollera mot regelverket. |
| Vilka intressenter behöver vilken kontakt? | `matris` | Makt/intresse (Mendelow) eller annan 2 × 2. Inte en rangordning av vems behov som räknas (`intressentanalys`). |
| Vilka aktörer finns runt en tjänst eller fråga? | `ekosystem` | Ringar efter närhet eller påverkan. |
| Hur upplever invånaren tjänsten steg för steg? | `kundresa` | Bygger på intervjuer eller observationer, inte antaganden. |
| Vad krävs bakom kulisserna för varje steg? | `tjanstekarta` | Service blueprint med interaktions-, synlighets- och intern interaktionslinje. |
| Vilka samband förstärker eller dämpar ett problem? | `orsakslopp` | Hypoteser om orsaker (`rotorsaksanalys`). |
| När görs vad, och vad hänger ihop? | `gantt` | Projekttidplan med beroenden och milstolpar (`projektplanering`). |
| Vad planeras på längre sikt? | `fardplan` | Kvartal eller halvår, per spår. Skilj beslutat från planerat. |
| Vad måste vara klart innan något annat kan börja? | `beroenden` | Nätverk utan tidsaxel. |
| Vem utför, beslutar, konsulteras och informeras? | `raci` | Exakt ett A per aktivitet. |

Passar ingen typ? Diagram med kvantitativa data hör till `statistikvisualisering`, kartor till `kartvisualisering`, förklaringsbilder för allmänheten till `infografik`.

## Gemensamt visuellt språk

- **Former betyder samma sak i alla diagram:** rundad rektangel = aktivitet, romb = beslut, rundad stav = start eller slut, dokumentform = dokument, cylinder = system eller register, streckad ram = extern part eller stabsfunktion.
- **Färg kodar kategori, aldrig ensam.** Kategorier har text eller förklaring. Paletterna är färgblindsäkra och kontrasten kontrolleras (WCAG 2.2: 4,5:1 för text, 3:1 för grafiska objekt).
- **Kopplingar:** heldragen pil = flöde eller beroende, streckad = information eller stöd (förklaras). Etiketter som "Ja"/"Nej" nära källan.
- **Teckenförklaring** visar bara det som används i diagrammet.
- **Läsriktning:** vänster till höger för processer och tid, uppifrån och ned för hierarkier och enkla flöden.
- **Text:** verb först i aktiviteter ("Registrerar ärendet"), frågor i beslut ("Är ansökan komplett?"), substantiv i hierarkier. Korta etiketter, klarspråk.

## BPMN-lite

Simbanor och flöden följer en förenklad delmängd av BPMN 2.0: start- och sluthändelse, aktivitet, exklusiv gateway (beslut) och sekvensflöde, plus dokument och system som artefakter. Det räcker för de flesta verksamhetsbeskrivningar och är begripligt för icke-specialister. Behövs full BPMN (meddelandeflöden mellan pooler, händelsetyper, parallella gateways) ska ett BPMN-verktyg användas.

## Tid i svensk form

- Datum skrivs "7 maj 2027", månader med svenska förkortningar (jan, feb, mars, apr, maj, juni, juli, aug, sep, okt, nov, dec).
- Veckor anges med ISO-veckonummer ("v.11"), som i svensk almanacka.
- Kvartal "K1–K4". Färdplaner längre än ett år ritas med kvartal.
- Lägesdatum ("idag") ritas bara när det anges – skriptet gissar aldrig dagens datum.

## Ärliga diagram

- Diagrammet visar underlaget, inte en idealbild. Skriv "nuläge" eller "förslag" i rubriken.
- Rita inte in steg, roller, datum eller samband som inte finns i underlaget. Lucka i underlaget = fråga eller markera "att utreda".
- Förenklingar och avgränsningar står i fotnoten.
- Organisationsscheman och RACI kan påverka människors roller: märk utkast som utkast.

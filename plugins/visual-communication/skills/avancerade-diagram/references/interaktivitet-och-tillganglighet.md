# Interaktivitet och tillgänglighet

Webbplatser och digitala dokument från offentliga aktörer omfattas av lagen om tillgänglighet till digital offentlig service, som hänvisar till WCAG 2.1 nivå AA (WCAG 2.2 är aktuell version av riktlinjerna). Ett diagram är tillgängligt när informationen går att ta del av utan att se färger, utan mus och utan att se bilden alls.

## Vad HTML-utdata innehåller

`--out diagram.html` ger en fristående fil – inga externa skript, typsnitt eller CDN. Den fungerar offline och på intranät med strikta säkerhetsregler.

| Funktion | Hur |
|---|---|
| Verktygstips | Hovring eller fokus visar namn, period och värde med svensk sifferformatering |
| Tangentbord | Tabb till diagrammet, piltangenterna bläddrar mellan datapunkter, Home/End till första och sista, Esc döljer etiketten. Aktuell punkt läses upp via en `aria-live`-region |
| Serieväxling | Knappar under diagrammet (med `aria-pressed`) tonar ned eller visar serier. Döljer aldrig data helt i tabellen |
| Datatabell | Under diagrammet, med rubrikceller och svensk sifferformatering; saknade värden som ".." |
| CSV-nedladdning | Semikolon som avgränsare, decimalkomma och BOM så att filen öppnas rätt i svenskt Excel |
| Alt-text | `role="img"` med titel och beskrivning på SVG:n, och beskrivningen synlig under "Beskrivning av diagrammet" |
| Animering | Bildrutor (befolkningspyramid) med reglage och uppspelningsknapp. Startar bara på användarens begäran. Med reducerad rörelse byts bilden direkt utan övergång |
| Utskrift | Kontroller döljs, diagram och tabell skrivs ut |

SVG-utdata har titel, beskrivning och `<title>` per datapunkt (inbyggda verktygstips i webbläsaren). PNG och PDF behöver alt-text där de infogas.

## Färg

- Kategoriska färger utgår från Okabe och Itos färgblindsäkra palett, med svart ersatt av mörkgrått och gult sist. Färgerna justeras till minst 3:1 kontrast mot bakgrunden (WCAG 1.4.11 för grafiska objekt).
- Skriptet varnar för färgpar som kan förväxlas vid nedsatt färgseende. Använd då direktetiketter, linjetyp eller färre serier.
- Sekventiella skalor går från ljust till mörkt i en kulör; divergerande skalor har två kulörer och neutral mitt. Regnbågsskalor används inte.
- Text har minst 4,5:1 kontrast (1.4.3). Etiketter på färgade ytor får automatiskt ljus eller mörk text och vid behov en kontur.
- Status och kategorier har alltid något mer än färg: etikett, mönster (skrafferade saknade värden), linjetyp (streckad prognos) eller placering.

## Alt-text

Skriptet skriver en alt-text med diagramtyp, rubrik, de viktigaste värdena (högst, lägst, förändring) och källa. Förbättra den när budskapet kräver det (`alt_text` i specifikationen):

1. Börja med diagramtypen och budskapet.
2. Ge de två–fyra värden som bär budskapet.
3. Hänvisa till tabellen för resten.
4. Högst cirka 250 tecken för korta sammanhang; längre beskrivning i löptext eller tabell.

Exempel (från demon med SCB-data): "Befolkningspyramid: Sverige 2025 och framskrivning 2040. Andelen 80 år och äldre ökar från 6,4 till 8,3 procent medan andelen barn 0–14 år minskar från 16,5 till 14,7 procent. Källa: SCB."

## Rörelse

- Animering ska stödja förståelsen, aldrig dekorera.
- Inget spelas automatiskt. Användaren kan pausa och stega manuellt.
- `prefers-reduced-motion` respekteras: övergångar stängs av.
- Undvik blinkande eller snabba förändringar (WCAG 2.3.1).

## Checklista inför publicering

- [ ] Diagrammet nås och kan läsas med tangentbordet.
- [ ] Alt-texten säger budskapet.
- [ ] Datatabellen innehåller samma värden som diagrammet.
- [ ] Information bärs inte av färg ensam.
- [ ] Texten är läsbar vid 200 % zoom.
- [ ] Källa och hämtdatum syns.

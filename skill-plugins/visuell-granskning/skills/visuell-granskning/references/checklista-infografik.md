# Checklista: infografik och visuella sammanfattningar

Gäller infografik, sketchnotes, affischer och visuella sammanfattningar (SVG, PNG, PDF, HTML). Prioritet: K = kritiskt, V = viktigt, F = förbättring. Fördjupning i produktion: `infografik`.

## Budskap och fakta
- [ ] Ett tydligt huvudbudskap syns inom några sekunder; rubriken säger det. (V)
- [ ] Varje siffra, citat och påstående har källa (gärna samlad källruta) och stämmer mot underlaget (`siffror.py --kalla`). (K)
- [ ] Inga generativa bilder visar fakta (t.ex. påhittade diagram, kartor, personer eller byggnader som påstås vara verkliga). (K)
- [ ] Fiktiva exempel är tydligt märkta. (V)

## Proportioner och statistik
- [ ] Ikoner, cirklar och ytor är proportionella mot värdet (yta, inte radie eller höjd skalad i två dimensioner). (K)
- [ ] Piktogram (t.ex. "3 av 10") har rätt antal och samma storlek på varje symbol. (K)
- [ ] Procent, procentenheter och bas (av vad?) anges. (V)
- [ ] Diagram följer `references/checklista-diagram.md`. (K/V)

## Visuell hierarki och läsväg
- [ ] Tydlig läsväg (uppifrån och ned, numrerade steg eller pilar) och rimlig gruppering. (F)
- [ ] Typografi med få nivåer; brödtext läsbar i avsedd storlek (skärm minst 16 px, tryck minst 9–10 pt). (V)
- [ ] Ikoner är konsekventa i stil och betydelse och förklaras med text. (F)
- [ ] Tillräckligt med luft; inget element trängs eller klipps vid kanten. (V)

## Färg och tillgänglighet
- [ ] Text 4,5:1 mot bakgrund (stor text 3:1), även text på färgfält och foton. (K/V) WCAG 2.2 1.4.3.
- [ ] Information inte enbart med färg; fungerar vid nedsatt färgseende och i gråskala. (V) 1.4.1.
- [ ] Alt-text eller textversion som återger hela innehållet i läsordning (infografik är ofta informationstät – en kort alt-text räcker inte). (V) 1.1.1.
- [ ] SVG har `<title>` och `<desc>`; text är riktig text, inte konturer. (V)
- [ ] Grafisk profil och logotyp används enligt riktlinjerna; ingen annan organisations profil. (V)

## Källor
- `wcag-2-2`, `uk-af-data-visualisation-charts`, `okabe-ito-2008-cud`, `myndigheternas-skrivregler`.

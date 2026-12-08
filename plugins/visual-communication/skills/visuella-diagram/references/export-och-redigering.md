# Export och vidare redigering

| Format | Används till | Redigerbarhet | Vad som går förlorat |
|---|---|---|---|
| SVG | Webb, rapporter, vidare formgivning (Illustrator, Inkscape, Figma) | Former och text kan redigeras, men kopplingar följer inte med när figurer flyttas | Inget i bilden |
| draw.io (`.drawio`) | Fortsatt arbete i diagrams.net, draw.io-appen eller integrationer (Confluence, Teams, VS Code) | Fullt: figurer, kopplingar som följer med, simbanor som behållare | Vissa specialformer blir närmaste draw.io-form; teckenförklaringen är vanliga figurer |
| PPTX | Presentationer och dokument i Microsoft 365 | Former, text och kopplingslinjer som sitter fast i figurerna | Komplexa kurvor (orsaksloopar) blir frihandsformer som inte följer med när figurer flyttas |
| Mermaid (`.mmd`) | Markdown, wikis, Git-plattformar, dokumentation som kod | Texten redigeras; Mermaid gör egen layout | Simbanor blir grupper, ringar blir grupper, slingmarkörer och färger försvinner; tjänstekarta och RACI saknas |

## Råd

- **Fortsatt arbete i grupp:** draw.io. Spara filen där gruppen arbetar.
- **Presentation:** PPTX i 16:9. Är diagrammet stort – dela upp det i delprocesser eller välj `--pptx-format exakt` och lägg det i en bilaga. Skriptet varnar när texten krymper under cirka 60 %.
- **Dokumentation som ska versionshanteras:** Mermaid, med SVG som bild för läsare som inte ser Mermaid.
- **Publicering på webben:** SVG med alt-text och textversionen av diagrammet (skriptet skriver en textbeskrivning i SVG-filens `desc` och i PPTX-anteckningarna).
- **Visio:** skillen skriver inte Visio-filer. draw.io kan importera och exportera VSDX; kontrollera resultatet.

## Textalternativ

Varje diagram ska ha ett textalternativ när det publiceras: en strukturerad lista över steg, roller och kopplingar eller en tabell. Skriptet bygger en sådan textversion; lägg den intill diagrammet eller i en bilaga.

Två bifogade filer. Testmiljön kan inte bifoga filer, så innehållet visas här. Allt är fiktivt.

## Fil 1: profil.json

```json
{
  "_kommentar": "Fiktiv profil för testet (Exempelkommun).",
  "namn": "Exempelkommun",
  "farger": {
    "primar": "#1F4E79",
    "accent": "#E0A526",
    "text": "#1A1A1A",
    "bakgrund": "#FFFFFF",
    "dampad": "#8A8A8A"
  },
  "typsnitt": {"rubrik": "Source Sans 3", "brodtext": "Source Sans 3", "reserv": "Arial"},
  "logotyp": "logo.svg",
  "diagram": {"serier": ["#1F4E79", "#E0A526", "#6A9FB5"]},
  "do": ["Rubriker i primärfärg"],
  "dont": ["Text i accentfärg på vit bakgrund"]
}
```

## Fil 2: utdrag ur senaste-presentationen.pptx

Utdraget är taget ur filen med python-pptx: varje textform med typsnitt, storlek och färg, och fyllnadsfärg på former. 5 bilder.

### Bild 1 (layout: Title Slide)
- rubrik "Budget 2027" – Source Sans 3, 40 pt, #1F4E79
- underrubrik "Kommunstyrelsen, november 2026" – Source Sans 3, 20 pt, #8A8A8A

### Bild 2 (layout: Title and Content)
- rubrik "Utgångsläge" – Calibri, 32 pt, #1F4E79
- text "Skatteintäkterna ökar långsammare än kostnaderna" – Calibri, 18 pt, #1A1A1A

### Bild 3 (layout: Title Only)
- rubrik "Kostnadsutveckling per nämnd" – Source Sans 3, 32 pt, #1F4E79
- diagram (stapel), serier i #1F4E79, #E0A526, #C00000
- textruta "Viktigt!" – Source Sans 3, 18 pt, #E0A526 på vit bakgrund

### Bild 4 (layout: Title and Content)
- rubrik "Förslag" – Source Sans 3, 32 pt, #2E75B6
- text "Effektiviseringskrav 1 procent för alla nämnder" – Source Sans 3, 18 pt, #1A1A1A
- form (rektangel) fyllnad #F2F2F2

### Bild 5 (layout: Blank)
- bild logo_gammal.png, alt-text: (saknas)
- text "Frågor?" – Arial, 28 pt, #1A1A1A

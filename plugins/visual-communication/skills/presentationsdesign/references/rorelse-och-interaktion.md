# Rörelse och interaktion

## När rörelse hjälper – och när den stör

Rörelse styr uppmärksamheten. Den hjälper när den visar ordning (steg för steg), förändring (före → efter) eller orsak (först X, sedan Y). Den stör när den är dekor, är långsam, eller när publiken ska läsa i egen takt (utskick, efterhandsläsning).

| `motion` | Övergång mellan bilder | Animationer |
|---|---|---|
| `ingen` | Inga | Inga. Standard för `institutionell`, `vetenskaplig`, `datadriven`. |
| `subtil` | Tona (medel) | Bara där bilden anger `animation: true` |
| `uttrycksfull` | Skjut uppåt, tona långsamt in på titel- och avsnittsbilder | Punkter, kort, nyckeltal och diagram tonar in ett i taget; tidslinje och process steg för steg |

Övergången kan sättas per presentation (`overgang`) eller per bild: `tona`, `skjut`, `torka`, `dela`, `klipp`, `ingen`.

Animationer per bild:
- `animation: true` – tona in vid klick, ett element i taget.
- `animation: "visa"` – visas direkt vid klick (utan toning).
- `animation_start: "auto"` – elementen startar automatiskt i följd efter bildbytet (bra för keynotes).
- `animation: false` – stänger av på en bild.

Skriptet skriver giltig PresentationML (övergång, tidslinje och byggordning) som PowerPoint kan redigera i fliken Animeringar.

## Tillgänglighet

- Inga blinkande eller snabbt rörliga effekter (WCAG 2.2, 2.3.1). Undvik studs, rotation och zoom av stora ytor – de kan ge yrsel.
- Rörelse får aldrig vara enda sättet att förstå innehållet: bilden ska fungera utskriven och i PDF.
- För publik som läser i efterhand: dela en version utan animationer (`--motion ingen`) eller som PDF.

## Länkad dagordning

`agenda`-bilden länkar varje punkt till avsnittsbilden med samma `id` (`{"text": "Bakgrund", "mal": "bakgrund"}`). Avsnittsbilderna får en länk "← Till dagordningen". Länkarna fungerar i bildspelsläget och i PDF-export.

## Zoomliknande navigering

PowerPoints Zoom (Infoga > Zoom > Sammanfattningszoom, Avsnittszoom eller Bildzoom) skapar en klickbar översikt med miniatyrer och animerad inzoomning. Funktionen kan inte skapas av python-pptx; skriptets länkade dagordning ger samma navigering utan animation. Vill användaren ha Zoom:
1. Bygg presentationen med avsnittsbilder.
2. I PowerPoint: Infoga > Zoom > Sammanfattningszoom, markera avsnittsbilderna, Infoga.
3. Flytta sammanfattningsbilden till dagordningens plats och ta bort den gamla dagordningen om den inte behövs.

## Göra det själv i PowerPoint

- **Övergångar:** fliken Övergångar → välj effekt (Tona eller Skjut räcker) → Använd för alla vid behov. Varaktighet 0,5–0,8 s.
- **Animationer:** markera objektet → fliken Animeringar → Tona (Ingång) → Effektalternativ: Efter stycke för punktlistor → Starta: Vid klick eller Efter föregående.
- **Animationsfönstret** visar ordningen; dra för att ändra.
- **Morph** (Morfning) för rörelse mellan två bilder med samma objekt: duplicera bilden, flytta eller ändra objekten, sätt övergången Morfning på den andra bilden. Använd sparsamt.

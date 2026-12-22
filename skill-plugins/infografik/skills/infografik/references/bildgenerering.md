# Generativa bilder i infografik

## Grundregel

Generativa bilder (från bildmodeller som Copilots Designer, DALL·E, Midjourney, Firefly, Gemini och liknande) får bara vara **dekor**: stämning, bakgrund, illustration av ett tema. De får **aldrig bära fakta** – inga tal, diagram, kartor, tidslinjer, processer, logotyper eller text som läsaren ska lita på. Bildmodeller hittar på detaljer, stavar fel och ritar diagram som ser riktiga ut men inte är det.

Allt som är fakta ritas med skriptet (eller med PowerPoints former) från underlaget.

## Före generering

- Kontrollera organisationens riktlinjer för generativ AI och vilka verktyg som är godkända.
- Skicka inte personuppgifter, interna handlingar eller bilder på verkliga personer till tjänsten.
- Avbilda inte verkliga, igenkännbara personer, platser i en missvisande situation, myndighetslogotyper eller varumärken.
- Undvik stereotyper: variera ålder, kön, funktionsförmåga och bakgrund medvetet, och granska resultatet.

## Efter generering

- Granska bilden för konstiga detaljer (händer, text, symboler) och för oavsiktliga budskap.
- Märk bilden: "Illustration: AI-genererad bild" i sidfoten eller bildtexten.
- Kontrollera tjänstens villkor för användning och upphovsrätt.
- Alt-text: beskriv bildens funktion ("dekorativ illustration av en stadsdel") eller markera den som dekorativ.
- Text ovanpå bilden måste ha tillräcklig kontrast; lägg en tonad platta bakom vid behov.

## Promptmallar

Skriv prompten på engelska om verktyget fungerar bättre så, men be aldrig om text i bilden.

**Platt vektorillustration (passar `pedagogisk`, `institutionell`):**
```
Flat vector illustration of [motiv], simple geometric shapes, limited palette of [2–3 hex colours from the profile] on a light background, generous negative space on the [left/right] for text, no text, no letters, no logos, no numbers.
```

**Isometrisk översikt (passar `illustrativ`):**
```
Isometric illustration of [a small Swedish town district / a service centre / a school], clean low-poly style, soft shadows, palette [hex colours], white background, no people's faces in detail, no text, no signs with letters, no logos.
```

**Redaktionell bakgrund (passar `redaktionell`, affischer):**
```
Abstract editorial background suggesting [tema], subtle gradient from [hex] to [hex], soft shapes, calm, no text, no numbers, no symbols, high resolution, [16:9 / A4 portrait] composition with empty space at the top for a headline.
```

**Människor i vardag (använd sparsamt):**
```
Friendly flat illustration of diverse people of different ages [doing activity] in a Swedish municipal setting, simple shapes, palette [hex], no text, no logos, faces simplified.
```

## Placera bilden

- I SVG eller PPTX: lägg bilden som bakgrund eller i en egen modul, och bygg tal och text ovanpå med skriptet eller i PowerPoint.
- Bilden får inte ta mer än en tredjedel av ytan i en faktabaserad infografik.
- Spara prompten och verktygets namn tillsammans med källfilerna.

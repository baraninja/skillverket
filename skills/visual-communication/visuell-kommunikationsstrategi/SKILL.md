---
name: visuell-kommunikationsstrategi
description: Planerar den visuella delen av kommunikation i kommuner, regioner och myndigheter – kedjan budskap, målgrupp, kanal och visuellt uttryck, val bland Skillverkets nio designuttryck, enhetlighet mellan kanaler, tillgänglighet och klarspråk i bild, bildetik (AI-genererade bilder och märkning, representation, samtycke och bildrättigheter) och den grafiska profilen i praktiken. Tar fram en visuell brief som beställning till formgivare, kommunikatörer eller AI-verktyg, och ett skript gör briefen till HTML med uttrycksjämförelse, moodboard i färg och ord och granskning av bildrättigheter, samtycke, märkning och alt-text. Används när någon säger "visuell brief", "vilken bildstil ska vi ha", "kampanjens uttryck", "får vi använda AI-bilder", "hur får alla kanaler att hänga ihop", "moodboard" eller "visuell identitet i kommunikationsplanen". Skapar inga bilder, hittar inte på fakta och ersätter inte den grafiska profilen.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: sv
---

# Visuell kommunikationsstrategi

Metodskill för att bestämma hur kommunikation ska se ut innan något formges. Den knyter ihop budskap, målgrupp, kanal och visuellt uttryck, gör valen motiverade och granskningsbara, och sammanfattar dem i en visuell brief.

## När skillen passar – och inte

Passar för:
- **Planera en kampanj eller insats:** vilket uttryck, vilka bilder, vilka format per kanal.
- **Välja designuttryck** bland Skillverkets nio och motivera valet.
- **Hålla ihop kanaler** – webb, sociala medier, tryck, skärmar, presentationer, rapporter.
- **Bildetik:** AI-genererade bilder, märkning, representation, samtycke och rättigheter.
- **Skriva en visuell brief** till formgivare, byrå, kollega eller ett AI-verktyg.
- **Krisinformation:** snabbt, igenkännbart och tillgängligt uttryck.

Passar inte, eller bara som komplement:
- **Ta fram eller ändra en grafisk profil** → `grafisk-profil`.
- **Producera materialet:** presentation → `presentationsdesign`, affisch och trycksak → `affisch-och-trycksaksdesign`, infografik → `infografik`, rapport → `dokumentdesign`, Power BI → `powerbi-rapportdesign`, diagram → `statistikvisualisering`.
- **Texten:** klarspråk → `klarsprak`, målgruppsanpassad text → `malgruppsanpassning`.
- **Generera bilder.** Skillen skriver underlag och bildbeskrivningar men skapar inga bilder.
- **Juridiska bedömningar** av upphovsrätt eller personuppgifter i enskilda fall – hänvisa till jurist eller dataskyddsombud.

## Grundregler

1. **Budskapet först.** Formge inget innan kärnbudskapet finns i en mening och målgruppen är beskriven. Saknas de: fråga.
2. **Avsändaren ska kännas igen.** Organisationens grafiska profil gäller. Uttrycket anpassar tonen inom profilen – det ersätter den inte. Använd aldrig en annan organisations logotyp eller profil.
3. **Tillgänglighet i bild är ett krav.** Kontrast, alt-text, ingen viktig text bara i bild, information inte bara med färg, textad video.
4. **Bildetik:** märk AI-genererade bilder, visa inte AI-bilder som om de vore verkliga personer eller platser, kräv samtycke för bilder av identifierbara personer, kontrollera licens för allt material, och var medveten om vem som syns och inte syns.
5. **Hitta inte på.** Fakta, siffror, citat och personer i materialet kommer från verksamheten. Exempel märks som fiktiva.

## Arbetsgång

Skala efter uppgiften. **Snabb:** välj uttryck och ge tre råd. **Standard:** steg 1–6 med visuell brief. **Fördjupad:** flera målgrupper och kanaler, kris eller känsligt ämne, bildetisk bedömning.

1. **Budskap och syfte.** Kärnbudskap i en mening, högst tre stödbudskap, en uppmaning. Läs `references/kommunikationsplanering.md`.
2. **Målgrupper.** Vad de behöver, vad de redan vet, språk och läströsklar, var de nås.
3. **Kanaler.** Välj kanaler efter målgruppen och bestäm varje kanals roll och anpassning. Läs `references/konsekvens-och-kanaler.md`.
4. **Uttryck.** Välj uttryck med `references/designuttryck.md`, jämför gärna två eller tre, och motivera valet. Utgå från den grafiska profilen.
5. **Bilder och etik.** Bestäm bildspråk, källor och rättigheter, samtycke och märkning. Läs `references/bildetik.md`.
6. **Tillgänglighet och klarspråk.** Gå igenom `references/tillganglighet-och-klarsprak-i-bild.md`.
7. **Brief och granskning.** Fyll i `templates/visuell-brief.md` eller `templates/visuell-brief.json`, och kontrollera mot `references/kvalitetskriterier.md`. Ange vem som granskar vad.

::: plattform cli
### Skriptet i CLI-miljöer

```bash
python scripts/visuell_brief.py brief.json --html brief.html --md brief.md
python scripts/visuell_brief.py --exempel > brief.json
```

Skriptet gör briefen till en HTML-sida med budskap, målgrupper, kanaltabell med tumregler, valt uttryck bredvid alternativen (färger, typsnitt, kontrast och ett exempel med kärnbudskapet), moodboard i färg och ord, bildtabell och checklistor. Det granskar kärnbudskapets längd, kanaler, okända uttryck, kontrast, källa och licens, samtycke, märkning av AI-bilder och alt-text, och särskilda risker i krisläge. Felkod 1 vid fel. **Rendera och titta** på sidan innan du lämnar över.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/visuell_brief.py` i kodmiljön (bara standardbiblioteket) och leverera HTML och Markdown för nedladdning. Utan kodkörning: fyll i `templates/visuell-brief.md` direkt i svaret.
- **Copilot i Word:** be om briefen som dokument med rubrikerna i `templates/visuell-brief.md`.
- **Copilot i PowerPoint:** briefen kan bli ett kort bildspel för beslut – en bild per avsnitt, med uttrycksjämförelsen som egen bild.
- **Bildgenerering i Copilot:** följ `references/bildetik.md` – märk bilden, använd inte AI-bilder av verkliga personer eller platser, och kontrollera att verktyget är godkänt i organisationen.
:::

## Utan verktyg

Leverera briefen som text enligt `templates/visuell-brief.md`: budskap, målgrupper, kanaltabell, valt uttryck med motivering och ett alternativ, färger och typsnitt från profilen, bildlista med källa, samtycke, märkning och alt-text, tillgänglighetschecklista och granskning. Säg att ingen kontrast har beräknats av skript; ange de färgpar som behöver kontrolleras.

## Samverkan

- `grafisk-profil` äger färger, typsnitt och logotyp. Briefen använder profilen och föreslår ändringar till profilägaren i stället för att göra dem.
- `klarsprak` och `malgruppsanpassning` för texten, `tillganglighetsgranskning` för slutgranskning. I kris följer briefen organisationens krisledning och MCF:s stöd för samordnad kriskommunikation.
- Produktionsskillar (`presentationsdesign`, `infografik`, `dokumentdesign`, `powerbi-rapportdesign`, `dashboarddesign`, `webbpresentation`) tar emot briefen och valt uttryck.
- `visuell-granskning` granskar det färdiga materialet mot briefen.
- **Personer:** kommunikationsansvarig beslutar budskap och uttryck; verksamheten ansvarar för sakuppgifterna; personer i bild godkänner bilder; dataskyddsombud och jurist vid frågor om samtycke och rättigheter; tillgänglighetsansvarig granskar.

## Leverans

- **Visuell brief** (HTML och Markdown, eller text) med budskap, målgrupper, kanaler, uttryck och motivering, moodboard, bilder och bildetik, tillgänglighet och granskning.
- **Lista över öppna frågor:** saknat samtycke, oklara licenser, beslut om AI-bilder, språkversioner.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: kärnbudskap i en mening, målgrupp och kanaler beskrivna, uttrycket motiverat och inom profilen, kontrast kontrollerad, varje bild har källa och licens, samtycke när personer syns, märkning av AI-bilder, alt-text, och angivna granskare.

## Mänsklig granskning

- Kommunikationsansvarig godkänner budskap, uttryck och kanalplan.
- Verksamheten granskar sakuppgifter och löften.
- Personer som syns i bild godkänner bild och sammanhang.
- Dataskyddsombud eller jurist vid osäkerhet om samtycke, rättigheter eller AI-genererat material.

## Referensfiler

- `references/kommunikationsplanering.md` – kedjan budskap, målgrupp, kanal, uttryck. Läs i steg 1–2.
- `references/designuttryck.md` – de nio uttrycken, när de passar och inte, och hur valet motiveras. Läs i steg 4.
- `references/konsekvens-och-kanaler.md` – enhetlighet mellan kanaler, kanalernas krav och profilen i praktiken. Läs i steg 3.
- `references/bildetik.md` – AI-genererade bilder och märkning, representation, samtycke, rättigheter. Läs i steg 5.
- `references/tillganglighet-och-klarsprak-i-bild.md` – kontrast, alt-text, text i bild, lättläst och språk. Läs i steg 6.
- `references/kvalitetskriterier.md` – checklista före beställning. Läs i steg 7.
- `templates/visuell-brief.md` och `templates/visuell-brief.json` – mallar för briefen.
- `scripts/visuell_brief.py` – gör briefen till HTML och granskar den. `scripts/skillverket_design.py` – designuttryck, kontrast och färger.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

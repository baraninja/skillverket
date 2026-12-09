---
name: affisch-och-trycksaksdesign
description: Gör affischer, flygblad, roll-ups och foldrar för offentlig sektor som tryckfärdig PDF med utfall, skärmärken och falsmärken, plus skärm-PDF, redigerbar PowerPoint, SVG, tryckrapport och textversion. Typografi dimensionerad för läsavstånd, QR-kod med adress i klartext, klarspråk, kontroll av kontrast och språkversioner – och ärlig om färg (RGB, inte PDF/X) och vad tryckeriet behöver göra. Används när någon vill "göra en affisch", "ett flygblad till brevlådorna", "en roll-up till mässan", "en folder om vår tjänst", "en anslagstavla-affisch med QR-kod" eller "trycksaken på flera språk". Informationsgrafik med data hör till infografik; den här skillen ansvarar för format, tryckproduktion och budskap på avstånd.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: sv
---

# Affisch- och trycksaksdesign

Produktionsskill: från budskap och fakta till en trycksak som syns, går att läsa på rätt avstånd och kan lämnas till ett tryckeri – eller skrivas ut på kontoret.

## När skillen passar – och inte

Passar för trycksaker med kort budskap: affischer (A4–A0 eller egen storlek), flygblad (A5, A6, DL, fram- och baksida), roll-ups (850 eller 1000 × 2000 mm) och tredelade A4-foldrar.

Arbetsdelning:
- `infografik` – informationsgrafik med data och flöden. Den kan placeras i en trycksak, men datavisualiseringen görs där.
- `dokumentdesign` – rapporter, broschyrer med många sidor och tillgängliga PDF-dokument.
- `grafisk-profil` – organisationens färger, typsnitt och logotyp. Den här skillen använder profilen men skapar ingen.
- `klarsprak`, `lattlast`, `malgruppsanpassning`, `kommunikationsplanering` – text, målgrupp och kanalval.

Passar inte: att använda en verklig organisations logotyp eller profil utan underlag och tillstånd, fotomontage eller bildbearbetning, PDF/X-certifierade tryckoriginal eller tryckfärdig sättning av höger-till-vänster-skrift.

## Grundregler

1. **Ett budskap.** Rubriken säger vad det gäller, när/var och uppmaningen säger vad läsaren ska göra. Allt annat får vika.
2. **Bara fakta från underlaget.** Datum, tider, adresser, priser och telefonnummer kommer från användaren. Saknas de – fråga, eller markera tydligt som platshållare. Påhittade uppgifter märks "exempel".
3. **Läsbart där den sitter.** Dimensionera rubrik och text för läsavståndet och kontrollera i tryckrapporten. Kontrast minst 4,5:1 (3:1 för stor text).
4. **Ärlig om tryck.** PDF:en är RGB utan utdataprofil. Säg det, och lämna tryckeriets krav och korrektur till människor.
5. **QR är ett tillägg.** Adressen står alltid i klartext, och koden testas med mobiler i utskriften.
6. **Ingen verklig organisations profil eller logotyp** utan underlag från organisationen. Inga personuppgifter – skriptet stoppar personnummer.

## Arbetsgång

Skala efter uppgiften. **Snabb:** en affisch för kontorsutskrift. **Standard:** trycksak med tryck-PDF, tryckrapport och textversion. **Fördjupad:** flera format och språk, profilanpassning och provtryck.

1. **Klargör budskap, målgrupp och plats.** Var sitter eller delas trycksaken, på vilket avstånd läses den, vilka språk behövs? Se `references/budskap-och-sprak.md`.
2. **Välj produkt och format** med `references/format-och-tryck.md`. Fråga efter tryckeriets krav (utfall, märken, färgprofil) om trycket beställs.
3. **Skriv texten kort** – rubrik 3–8 ord, högst cirka 40 ord brödtext på affisch – och skriv specifikationen enligt `references/specifikation.md`.
4. **Producera, rendera och titta.** Kör skriptet, läs varningarna och tryckrapporten, öppna PNG eller skärm-PDF och bedöm hierarki, luft och läsbarhet. Rätta och kör om.
5. **Kontrollera före tryck** enligt `references/kvalitetskriterier.md`: fakta, korrektur, provutskrift i full storlek, QR-test, digital textversion.

::: plattform cli
### Skriptet i CLI-miljöer

```bash
python scripts/trycksak.py --exempel > affisch.json
python scripts/trycksak.py affisch.json --pdf tryck.pdf --pdf-skarm skarm.pdf --png forhand.png \
    --pptx redigerbar.pptx --rapport tryckrapport.md --text textversion.md
```

Skriptet använder de gemensamma modulerna `scripts/skillverket_design.py`, `scripts/skillverket_ritning.py`, `scripts/skillverket_tryck.py` (PDF med TrimBox och BleedBox, skär- och falsmärken, inbäddade typsnitt, exakt textmätning) och `scripts/skillverket_qr.py` (QR-kodare utan externa paket). Grafisk profil läses med `--profil profil.json`.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/trycksak.py` i kodmiljön. Leverera tryck-PDF, skärm-PDF, PPTX och tryckrapport för nedladdning. Typsnitt ersätts med det sandlådan har – kontrollera i rapporten vilka som bäddades in.
- **Copilot i PowerPoint:** skript körs inte i appen. Öppna PPTX-filen från Chat eller Cowork och redigera texten där, eller be Copilot göra en bild i rätt format (Design → Bildstorlek → Anpassad bildstorlek) med samma hierarki: etikett, rubrik, när/var, uppmaning, avsändare. PowerPoint ger ingen tryck-PDF med utfall och skärmärken – säg det.
- **Copilot i Word:** passar för enkla A4-affischer och flygblad för kontorsutskrift, inte för tryckeri.
:::

## Utan verktyg

Utan kodkörning: rita ingen bild och påstå inte att en PDF finns. Leverera texten i hierarkisk ordning (etikett, rubrik, underrubrik, när/var, punkter, uppmaning, QR-adress, avsändare), rekommenderade teckengrader för läsavståndet, färgval med kontrast, en tryckbeställning (format, utfall, färg, upplaga, papper att fråga om) och den färdiga JSON-specifikationen.

## Samverkan

- **Med andra skills:** texten granskas med `klarsprak` (eller `lattlast`), profilen hämtas från `grafisk-profil`, kanal och tidpunkt från `kommunikationsplanering`, och en eventuell datagrafik görs i `infografik`. Granska resultatet med `visuell-granskning`.
- **Med personer:** kommunikatören eller verksamheten äger budskap och fakta. Tryckeriet anger sina krav och tar fram korrektur. Översättningar granskas av en person som behärskar språket. Den som ansvarar för grafisk profil godkänner användning av logotyp.

## Leverans

- Tryck-PDF (utfall, skärmärken, falsmärken för folder), skärm-PDF utan märken, PNG-förhandsvisning, redigerbar PPTX och SVG.
- Tryckrapport: format, utfall, inbäddade typsnitt, läsavstånd per textnivå, kontrast, färgrisker, QR-uppgifter och checklista före tryck.
- Textversion för webben och för den som inte kan läsa trycket.
- En kort not om vad som är exempel eller platshållare och vad som ska kontrolleras.

## Kvalitetskontroll

- [ ] Rubriken går att förstå på 3 sekunder; uppmaningen säger vad läsaren ska göra.
- [ ] Alla fakta från underlaget; platshållare markerade.
- [ ] Tryckrapporten utan ✗ för läsavstånd och kontrast, eller avvikelser förklarade.
- [ ] Tryck-PDF och förhandsvisning granskade visuellt; inget viktigt i utfallet eller fotzonen.
- [ ] QR-adressen i klartext; koden testad i utskrift.
Se `references/kvalitetskriterier.md`.

## Mänsklig granskning

- Ansvarig för budskapet kontrollerar fakta: datum, tider, adresser, telefonnummer, priser.
- Någon annan än skribenten läser korrektur, även språkversioner (gärna en person med språket som modersmål).
- Tryckeriet kontrollerar PDF:en mot sina krav och lämnar korrektur; färgkritiska trycksaker kräver färgkorrektur.

## Referensfiler

- `references/format-och-tryck.md` – format, utfall, märken, falsning, roll-up, RGB och CMYK, PDF/X och vad tryckeriet behöver. Läs vid steg 2.
- `references/budskap-och-sprak.md` – hierarki, läsavstånd och typografi, QR, klarspråk, tillgänglighet och språkversioner. Läs vid steg 1 och 3.
- `references/specifikation.md` – alla fält per produkt med exempel. Läs vid steg 3.
- `references/kvalitetskriterier.md` – checklista före tryck. Läs vid steg 5.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

# Begränsningar för AI-stöd i tillgänglighetsgranskning

## Vad AI-stödet kan göra bra
- Granska struktur och innehåll i text och källkod: rubriknivåer, länktexter, tabellmarkering, formuläretiketter, språkattribut.
- Bedöma om alternativtexter är meningsfulla – om alternativtexten eller bilden finns i underlaget.
- Föreslå alternativtexter, länktexter, rubriker och tabellstruktur.
- Förklara WCAG-kriterier, DOS-lagen och tillgänglighetsredogörelsens innehåll.
- Sammanställa och prioritera fynd från automatiska verktyg som användaren kört.
- Med kodexekvering: räkna kontrastförhållanden från färgvärden och köra regelmotorer som axe-core.

## Vad AI-stödet inte kan verifiera på egen hand
- **Kontrast utan färgvärden.** En skärmdump komprimeras och färgerna kan ändras. Mät med verktyg.
- **Tangentbordsnavigering, fokusordning och synligt fokus.** Kräver att någon navigerar i den verkliga tjänsten.
- **Skärmläsarstöd.** Kräver test med riktiga hjälpmedel, gärna flera kombinationer av skärmläsare och webbläsare, och helst av vana användare.
- **Förstoring, omflödning och textavstånd.** Kräver test i webbläsare eller på enhet.
- **Taggar och läsordning i PDF** utan ett PDF-verktyg.
- **Kvaliteten på undertexter och syntolkning** utan tillgång till mediefilen.
- **Användbarhet för personer med kognitiva funktionsnedsättningar.** Kräver användartest.
- **Rättslig efterlevnad.** Bedömningen av om en aktör uppfyller DOS-lagen, om något är oskäligt betungande eller om ett undantag gäller är aktörens och tillsynsmyndighetens.

## Kända felrisker
- **Falsk trygghet:** "inga fel hittades" tolkas som "tillgängligt".
- **Gissad kontrast:** exakta förhållanden anges utan mätning.
- **Inaktuella versioner:** WCAG 2.0 eller 2.1 eller fel version av EN 301 549 anges som gällande krav.
- **Förväxling av nivåer:** AAA-kriterier presenteras som krav.
- **Inaktuella myndighetsnamn och länkar:** Digg upphör som egen myndighet 31 december 2026.
- **Påhittade alternativtexter:** förslag på alternativtext för en bild som AI-stödet inte har sett.
- **Överdrivna procentsiffror** om hur mycket automatiska verktyg hittar.

## Användaren behöver därför
- Mäta kontrast med verktyg.
- Låta någon testa med tangentbord och hjälpmedel, helst tillsammans med användare med funktionsnedsättning.
- Använda en kvalificerad granskare inför tillgänglighetsredogörelse, upphandling eller tvist.
- Kontrollera aktuell lagtext, standardversion och tillsynsmyndighetens vägledning.

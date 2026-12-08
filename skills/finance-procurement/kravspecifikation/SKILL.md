---
name: kravspecifikation
description: Skriver och granskar kravspecifikationer i offentlig upphandling – funktionskrav och tekniska krav, ska-krav och bör-krav/tilldelningskriterier, proportionalitet, mätbara och verifierbara krav, hänvisning till standarder med "eller likvärdigt", tillgänglighetskrav (EN 301 549), IT-, säkerhets- och dataskyddskrav (personuppgiftsbiträdesavtal, tredjelandsöverföring, informationsklassning) och krav på AI-system enligt AI-förordningen. Används när någon ska "skriva krav", "granska kravspecen", formulera ska-krav, utvärderingskriterier eller avtalsvillkor, eller undrar om ett krav är för hårt, otydligt eller pekar ut ett varumärke. Ger metodstöd, inte bindande juridisk rådgivning.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Kravspecifikation

Hjälper dig att formulera krav som speglar verksamhetens behov, går att verifiera, håller för överprövning och inte stänger ute leverantörer i onödan.

## När skillen passar

- Skriva kravspecifikation, kvalificeringskrav, tilldelningskriterier eller särskilda kontraktsvillkor.
- Granska ett utkast: otydliga, omätbara, oproportionerliga eller varumärkesbundna krav.
- Krav på tillgänglighet, informationssäkerhet, dataskydd, molntjänster och AI.

**Inte för:** val av förfarande, värdeberäkning och tidsplan (`upphandlingsforberedelse`), poängsättning och prismodeller vid utvärdering i detalj (`anbudsutvardering`), djup teknisk arkitektur (`teknisk-kravstallning`), själva konsekvensbedömningen enligt GDPR (`konsekvensbedomning-dataskydd`), klassning av informationen (`informationsklassning`), AI-riskbedömning (`ai-riskbedomning`).

## Grundregler

1. **Varje krav ska spåras till ett behov.** Ett krav utan behov är en konkurrensbegränsning utan nytta. Fråga efter behovet om det saknas.
2. **Ska-krav måste gå att verifiera.** Ange hur leverantören visar att kravet är uppfyllt (intyg, dokumentation, test, referens) och hur det följs upp under avtalstiden.
3. **Proportionalitet och likabehandling** (4 kap. 1 § LOU): krav ska ha koppling till det som anskaffas och inte vara mer långtgående än nödvändigt.
4. **Inga varumärken, fabrikat eller ursprung** om det gynnar eller missgynnar leverantörer. Undantag när det annars inte går att beskriva det som anskaffas tillräckligt tydligt – då med "eller likvärdigt" (9 kap. 6 § LOU). Standarder följs av "eller likvärdig" (9 kap. 4 §).
5. **Ingen bindande juridisk rådgivning.** Markera krav där rättslig bedömning behövs (dataskydd, tredjeland, sekretess, AI-förordningen, immateriella rättigheter) och rekommendera granskning av upphandlingsjurist, dataskyddsombud eller informationssäkerhetsfunktion.

## Arbetsgång

Skala: **snabb** – granska eller skriv om enstaka krav. **Standard** – kravspecifikation för en avgränsad anskaffning. **Fördjupad** – fullständig kravstruktur med spårbarhetsmatris, verifiering och avtalsvillkor.

### 1. Utgå från behovet
Hämta behov, användare, volymer och risker från behovsanalysen (se `upphandlingsforberedelse`). Gruppera behoven (funktion, kvalitet, leverans, säkerhet, hållbarhet, avslut).

### 2. Välj kravtyp och placering
| Behov | Placera som |
|---|---|
| Leverantörens förmåga (ekonomi, erfarenhet, kompetens) | Kvalificeringskrav |
| Absolut nödvändig egenskap hos varan/tjänsten | Ska-krav i kravspecifikationen |
| Egenskap där mer är bättre och ett mervärde kan prissättas | Tilldelningskriterium (bör-krav) |
| Hur avtalet ska fullgöras (rapportering, arbetsvillkor, exit) | Särskilt kontraktsvillkor |

För många ska-krav ger få anbud och ökar risken för att alla förkastas. Pröva varje ska-krav: vad händer om det tas bort?

### 3. Formulera kravet
Välj funktions- eller prestandakrav när det går (9 kap. 3 § LOU) – de ger utrymme för innovation. Använd standarder när interoperabilitet eller säkerhet kräver det. Varje krav ska vara entydigt, mätbart, verifierbart, oberoende av andra krav och skrivet med "ska". Se `references/metodik.md` avsnitt 2 för formuleringsregler och exempel.

### 4. Lägg till tvärgående krav
- **Tillgänglighet:** när det som köps ska användas av människor ska kraven ta hänsyn till tillgänglighet för personer med funktionsnedsättning; undantag bara vid särskilda skäl (9 kap. 2 § LOU). För IKT: hänvisa till EN 301 549 (och WCAG). Se `references/svensk-kontext.md`.
- **Informationssäkerhet:** utgå från informationsklassningen (`informationsklassning`) – krav ska stå i proportion till klassningen.
- **Dataskydd:** personuppgiftsbiträdesavtal (artikel 28 GDPR), plats för behandling, tredjelandsöverföring (kapitel V GDPR), underbiträden, incidentrapportering, radering vid avtalets slut.
- **Sekretess och utlämnande:** röjanderisk vid molntjänster, OSL och eSam:s uttalanden.
- **AI:** roller och skyldigheter enligt AI-förordningen. Se `references/metodik.md` avsnitt 4.
- **Hållbarhet:** Upphandlingsmyndighetens kriterietjänst; välj nivå (bas, avancerad, spjutspets) efter marknad och uppföljningsförmåga.
- **Exit och portabilitet:** dataexport i öppet format, överlämning, inget inlåsande licensvillkor.

### 5. Verifiering och uppföljning
För varje ska-krav: hur visas uppfyllelse i anbudet och hur följs det upp under avtalstiden? Krav som inte följs upp blir verkningslösa.

### 6. Granska helheten
Kör checklistan i `references/kvalitetskriterier.md`. Leta särskilt efter dolda varumärkeskrav (mått, filformat, protokoll som bara en leverantör har), dubbla krav, motsägelser och krav som inte går att verifiera.

## Leverans

- Kravspecifikation eller granskningsrapport. Mall: `templates/kravmatris.md` (krav-id, behov, kravtext, typ, verifiering, uppföljning, kommentar).
- Vid granskning: per krav – problem, risk (t.ex. överprövning, få anbud), förslag på ny formulering.
- Lista **"Behöver granskas av"** (upphandlingsjurist, dataskyddsombud, informationssäkerhet, tillgänglighetsexpert, verksamhet).

## Kvalitetskontroll

`references/kvalitetskriterier.md`. Minst: varje krav har behov och verifieringssätt, inga varumärken utan "eller likvärdigt" och motivering, tillgänglighet och dataskydd är hanterade när de är relevanta, och osäkra rättsliga frågor är flaggade.

## Mänsklig granskning

- **Verksamheten:** att kraven motsvarar behovet och att nivåerna är realistiska.
- **Upphandlare/upphandlingsjurist:** proportionalitet, kravens placering, risk för överprövning.
- **Dataskyddsombud och informationssäkerhet:** dataskydd, tredjeland, säkerhetskrav.
- **Tillgänglighetskompetens:** krav enligt EN 301 549 och hur de verifieras.
- Kravspecifikationen fastställs av den som har beslutsrätt enligt delegationsordningen.

## Referensfiler

- `references/metodik.md` – kravtyper, formuleringsregler, verifiering, krav på IT, dataskydd och AI. Läs vid steg 2–5.
- `references/svensk-kontext.md` – LOU 9 kap., tillgänglighetsregler, GDPR, OSL, AI-förordningen med datum. Läs när lagrum nämns.
- `references/kvalitetskriterier.md` – granskningschecklista.
- `references/begransningar.md` – vad AI-stödet inte ska göra.
- `templates/kravmatris.md` – kravmatris med verifiering.
- `examples/exempel.md` – exempel: granskning av krav för ett e-tjänstesystem.
- `references/kallor.md` och `references/ai-verkstaden-principer.md` – källor och gemensamma principer.

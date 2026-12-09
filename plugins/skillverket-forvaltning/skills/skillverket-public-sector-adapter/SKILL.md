---
name: skillverket-public-sector-adapter
description: Anpassar en metod eller skill till svensk offentlig sektor – skillnaderna mellan kommun, region och statlig myndighet, kommunal självstyrelse, lagstöd (KL, FL, RF, TF, OSL, GDPR och dataskyddslagen, språklagen, arkivlagen), aktuella myndighetsnamn, svenska datakällor (SCB, Kolada, Socialstyrelsen, dataportal.se), klarspråk och ansvarsgränser mot myndighetsutövning – med en checklista och ett ändringsförslag. Används av förvaltare när de säger "anpassa till svensk offentlig sektor", "försvenska skillen", "gör den här metoden relevant för kommuner", "byt ut amerikanska exempel" eller "lokalisera upstream-skillen". Intern förvaltningsskill för Skillverkets skills, inte rättslig rådgivning.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Anpassa en metod till svensk offentlig sektor

Översättning är inte anpassning. En metod är anpassad när den fungerar i svensk förvaltningsrätt och styrning, använder svenska begrepp, aktörer och datakällor, respekterar skillnaderna mellan huvudmännen och drar rätt gräns mot myndighetsutövning.

## När skillen passar – och inte

Passar: en importerad eller generisk skill ska få svensk kontext, en befintlig skill har utländska antaganden, eller en ny skill behöver en `references/svensk-kontext.md`.

Passar inte:
- Skriva en skill från grunden → `skillverket-skill-creator` (som kan anropa detta steg).
- Licens- eller importfrågor → `skillverket-license-reviewer`, `skillverket-skill-importer`.
- Rättslig bedömning i ett enskilt ärende → ingen skill i denna kategori; hänvisa till jurist.
- Klarspråksbearbetning av en text för verksamheten → `klarsprak`.

## Grundregler

1. **Lagrum bara om du har underlag.** Hänvisa till lag och paragraf när källan finns i `sources/` eller har lästs i sessionen. Annars: beskriv principen och märk "lagrum ej kontrollerat". Hitta aldrig på SFS-nummer eller paragrafer.
2. **Kontrollera aktualitet** mot `docs/research/metodkallor.md` innan du skriver myndighetsnamn eller författningar. Exempel per 2026-12-08: MCF (f.d. MSB) sedan 2026-01-01; ESV uppgick i Statskontoret 2026-01-01; förordning (2007:1244) ersatt av (2024:183); RSA-föreskrifterna för kommuner och regioner (MSBFS 2015:4 och 2015:5) upphävda 2026-06-15; Digg och PTS blir Digitaliseringsmyndigheten 2027-01-01; AI-förordningen ändrad genom (EU) 2026/1744.
3. **Skilj normativ status.** Lag och förordning (krav), föreskrift (krav inom bemyndigande), myndighetsvägledning och SKR-stöd (rekommendation – SKR är en arbetsgivar- och intresseorganisation, inte en myndighet), forskning, praxis och Skillverkets rekommendation.
4. **Respektera självstyrelsen.** Staten styr kommuner och regioner genom lag. Skriv inte att en kommun "ska" följa en statlig vägledning om det inte finns lagstöd; skriv "kan" eller "rekommenderas".
5. **Ingen myndighetsutövning i skillen.** Skillen får ta fram underlag, utkast och checklistor – aldrig besluta, pröva sekretess slutligt eller avgöra rätt till förmån.
6. **Fiktiva exempel.** Norrby kommun, Region Västmark, Myndigheten för exempel. Inga verkliga personer, inga personnummer.

## Arbetsgång

1. **Läs metoden** och lista antagandena: vem fattar beslut, vilken lag styr, vilka data används, vilken målgrupp, vilket språk.
2. **Gå igenom checklistan** i `templates/anpassningschecklista.md`. Markera för varje punkt: relevant / ej relevant / oklart.
3. **Huvudmannaskillnader.** Ange vad som skiljer kommun, region och stat för just denna metod (beslutsorgan, styrdokument, uppföljning, tillsyn). Se `references/svensk-kontext.md`.
4. **Rättsliga ramar.** Ta med det som faktiskt påverkar metoden: t.ex. offentlighet och sekretess (TF, OSL), personuppgifter (GDPR, dataskyddslagen, sektorslagar), förvaltningslagens krav på service och motivering, beredningskrav i KL, arkivlagen, språklagen. Hänvisa till källid.
5. **Aktörer och datakällor.** Byt utländska datakällor mot svenska när de finns (SCB, Kolada/RKA, Socialstyrelsen, Skolverket, Försäkringskassan, dataportal.se). Säg när motsvarighet saknas.
6. **Språk och begrepp.** Klarspråk enligt 11 § språklagen och Myndigheternas skrivregler. Byt affärsbegrepp ("kund", "intäkt", "konvertering") mot förvaltningsbegrepp ("invånare", "brukare", "anslag", "nämnd") där det är rätt – inte mekaniskt.
7. **Ansvarsgränser och risk.** Omvärdera riskklass: personuppgifter, sekretess, myndighetsutövning, vård och socialtjänst ger `hog`.
8. **Leverera ändringsförslag** som konkreta ändringar per fil, eller som ny `references/svensk-kontext.md`. Kör `.venv/bin/python -m tooling.skillverket validate` om filer ändrats.

## Metodval

| Antagande i ursprungsmetoden | Svensk anpassning |
|---|---|
| En chef eller styrelse beslutar | Nämnd, fullmäktige, delegat eller myndighetschef; delegationsordning |
| "Policy" utan rättslig status | Skilj lag, förordning, föreskrift, styrdokument (t.ex. fullmäktigebeslut) och vägledning |
| Kunddata och CRM | Personuppgifter i allmänna handlingar; OSL och GDPR; gallring enligt arkivregler |
| Federala/nationella datakällor (t.ex. US Census) | SCB, Kolada, myndigheternas statistikdatabaser; ange när motsvarighet saknas |
| FOIA | Offentlighetsprincipen (2 kap. TF), sekretessprövning enligt OSL, skyndsamhetskrav |
| Plain language-lag | Språklagen 11 §, klarspråk, Isof |
| Generiska AI-riktlinjer | Digg/IMY:s riktlinjer för generativ AI, AI-förordningen (med 2026/1744) |

## Leverans

1. Ifylld checklista (kort).
2. Ändringsförslag per fil eller ny svensk-kontext-fil.
3. Lista över påståenden som behöver juridisk eller ämnesmässig kontroll.

## Kvalitetskontroll

- [ ] Alla tre huvudmän behandlade eller avgränsade med motivering.
- [ ] Varje lagrum har källid eller är märkt ej kontrollerat.
- [ ] Inga inaktuella myndighetsnamn eller upphävda författningar.
- [ ] "Ska" bara där det finns rättsligt krav.
- [ ] Riskklass omprövad.

## Mänsklig granskning

Förvaltningsjurist eller kommunjurist granskar rättsliga påståenden. Verksamhetsföreträdare från minst en kommun eller region bedömer om anpassningen fungerar i praktiken. Statliga perspektiv prövas av någon med myndighetserfarenhet.

## Referensfiler

- `references/svensk-kontext.md` – huvudmän, rättsliga ramar, aktörer och datakällor med källid. Läs i steg 3–5.
- `templates/anpassningschecklista.md` – checklista att fylla i. Använd i steg 2.
- `examples/exempel.md` – anpassning av en amerikansk skill om medborgardialog.

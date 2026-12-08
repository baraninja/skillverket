---
name: lattlast
description: Skriver och granskar lättläst svenska för offentlig sektor enligt Myndigheten för tillgängliga mediers (MTM) råd – för personer med intellektuell eller neuropsykiatrisk funktionsnedsättning, dyslexi, afasi eller demens, för den som lär sig svenska och för ovana läsare. Väljer innehåll, ord, meningar, struktur, layout och bilder, gör lättlästa versioner av webbtexter, broschyrer, brev och information om rättigheter och skyldigheter, och kontrollerar att inget rättsligt viktigt försvinner. Används när någon vill "skriva på lättläst", "göra en lättläst version", "lättläst sida på webben", "enkel svenska" eller granska en text som ska vara lättläst. Skiljer lättläst från klarspråk och kräver test med läsare och granskning av erfaren lättlästskribent.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Lättläst svenska

Hjälper dig att göra information begriplig för läsare med lässvårigheter – utan att de förlorar det de har rätt att veta.

## När skillen passar

- Lättläst version av en webbsida, broschyr, ett informationsblad eller en samhällsinformation.
- Lättläst sammanfattning av ett beslut, en kallelse eller ett brev – som komplement till originalet.
- Granskning av en text som påstås vara lättläst.
- Planering av lättläst information: målgrupp, omfattning, test med läsare.

**Inte för:** klarspråk för den breda allmänheten (`klarsprak`), versioner för flera målgrupper och kanaler (`malgruppsanpassning`), teknisk tillgänglighet på webben och i dokument (`tillganglighetsgranskning`), översättning till andra språk eller teckenspråk (kräver auktoriserad översättare respektive tolk), lättläst skönlitteratur.

## Lättläst och klarspråk

| | Klarspråk | Lättläst |
|---|---|---|
| Vem | Alla mottagare | Läsare med lässvårigheter |
| Grund | Språklagen 11 §: vårdat, enkelt och begripligt | Anpassning utöver klarspråk – MTM:s råd (rekommendation) |
| Innehåll | Allt som behövs | Det viktigaste, ofta mindre detaljer, mer förklaring |
| Längd | Ofta kortare än originalet | Kan bli längre per sakpunkt, eftersom svåra saker förklaras |

Enligt MTM betyder språklagens krav klarspråk för stora delar av befolkningen, medan lättläst behövs för läsare som behöver ännu enklare texter.

## Grundregler

1. **Rättigheter och skyldigheter får inte försvinna.** Det som påverkar läsarens rätt eller plikt – frister, krav, vad som händer om man inte gör något, hur man överklagar, avgifter, vart man vänder sig – ska finnas med, förklarat. Förenkla formen, inte rättsläget. Gör en trohetskontroll (steg 5).
2. **Lättläst kompletterar, ersätter inte.** I beslut och myndighetsbrev är originaltexten den rättsligt gällande. Märk den lättlästa texten som en förklaring och hänvisa till originalet.
3. **Skriv för läsaren med störst behov** inom målgruppen, men skriv inte barnsligt till vuxna.
4. **Inga påhittade sakuppgifter.** Lägg inte till exempel, belopp eller löften som inte finns i originalet. Behövs ett förtydligande som underlaget inte ger: markera det som fråga till avsändaren.
5. **Test och granskning före publicering.** AI-utkast till lättläst ska granskas av en erfaren lättlästskribent och helst testas med personer ur målgruppen.

## Arbetsgång

| Behov | Leverans |
|---|---|
| Kort text, enkel information | Lättläst text plus kort trohetskontroll |
| Standard | Målgrupp, urval av innehåll, lättläst text, trohetslista, testförslag |
| Större material eller rättslig information | Som standard plus disposition, bildförslag, plan för test och granskning |

### 1. Målgrupp och syfte
Vem ska läsa och varför? Vad ska läsaren kunna göra efteråt? Vilken förkunskap kan man räkna med? Om målgruppen är okänd: anta en bred lättlästmålgrupp och säg det.

### 2. Välj innehåll
Lista sakpunkterna i originalet. Markera vad som är **nödvändigt** (rättigheter, skyldigheter, handling, kontakt), **bra att veta** och **kan strykas**. Det viktigaste först, ett ämne i taget, gärna i den ordning saker händer.

### 3. Skriv
Följ råden i `references/metodik.md`: vardagliga ord, samma ord för samma sak, förklara nödvändiga svåra ord i sammanhanget, korta meningar (sällan över cirka 20 ord, MTM), huvudsats före bisats, aktiva verb och "du"/"vi", skriv vad något är snarare än vad det inte är, inga bildspråk eller idiom, få siffror och förkortningar.

### 4. Form och bilder
Tydliga rubriker som sammanfattar, korta stycken, punktlistor för uppräkningar, inga avstavningar, korta rader, god kontrast. Bilder ska stödja texten, inte dekorera. Beskriv bildförslag i ord om du inte kan ta fram bilder. På webben: följ även tillgänglighetskraven (`tillganglighetsgranskning`).

### 5. Trohetskontroll
Jämför med originalet punkt för punkt: vilka rättigheter, skyldigheter, frister, belopp och kontaktvägar finns i originalet – finns de i den lättlästa texten, och stämmer de? Redovisa listan. Mall: `templates/trohetskontroll.md`.

### 6. Test och granskning
Föreslå hur texten kan testas: läs högt, låt 3–5 personer ur målgruppen läsa och berätta vad texten säger, fråga om det de ska göra. Se `references/metodik.md` avsnitt 5.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: trohetslistan är komplett, inga nya sakuppgifter, meningar och ord granskade, texten är märkt som utkast.

## Mänsklig granskning

Ange alltid att: (1) en **erfaren lättlästskribent** granskar texten, (2) **sakkunnig eller handläggare** kontrollerar att innehållet stämmer, (3) **jurist** granskar när texten förklarar beslut, rättigheter, skyldigheter eller överklagande, och (4) texten bör testas med **personer ur målgruppen** – till exempel via brukarorganisationer – före publicering.

## Referensfiler

- `references/metodik.md` – skrivråd för ord, meningar, struktur, layout, bilder, siffror och test. Läs vid steg 2–6.
- `references/svensk-kontext.md` – MTM, språklagen, DOS-lagen och tillgänglighetsredogörelsen, målgrupper.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – AI-fallgropar i lättläst.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.
- `templates/trohetskontroll.md` – trohetskontroll mot originalet.
- `examples/exempel.md` – exempel: avgift för hemtjänst i Norrby kommun (syntetiskt).

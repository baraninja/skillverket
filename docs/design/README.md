# Designlyftet: visuell identitet, designsystem och UX

Det här dokumentet beskriver designlyftet av skillverket.se: vilka riktningar som prövades, vad som valdes och varför, hur designsystemet är uppbyggt, hur webbplatsen genererar sig själv ur registret och hur resultatet har testats.

Den levande referensen för komponenterna är sidan **/designsystem/** på webbplatsen. Den byggs ur samma tokens och komponenter som resten av sidan och kan därför inte glida isär från det som faktiskt visas.

## Utgångsläge

Den tidigare webbplatsen var funktionell och tillgänglig men generisk: systemtypsnitt, en grön standardpalett, ett textblock som hjälte, en katalog med filter men utan fritextsökning på uppgifter, och skillsidor som en lång textkolumn. Projektet saknade egen logotyp, egna illustrationer och en dokumenterad visuell grammatik. Se [fore-efter/](fore-efter/).

## Tre riktningar

| | A. Skog och papper | B. Verkstad | C. Byggblock |
|---|---|---|---|
| Känsla | Nordisk, redaktionell, lugn. Benvitt papper, skogsgrönt, serifrubriker. | Mörk, teknisk, exakt. Grafit, monospace-detaljer, tunna linjer, som Linear eller Raycast. | Geometrisk, lekfull, Bauhaus-inspirerad. Kvartscirklar, block och klara accentfärger. |
| Styrka | Förtroende och läsbarhet för en bred offentlig målgrupp. Känns inte som en myndighet och inte som en AI-startup. | Tydlig för utvecklare och IT. Bra för kod, versioner och testdata. | Ger ett eget bildspråk som kan genereras för varje kategori och verktygslåda utan illustratör. |
| Svaghet | Kan bli anonym och stillsam. | Stänger ute handläggare och chefer, och mörkt som standard är sämre för långläsning. | Ensam blir den för lekfull för riskklassning och beslutsunderlag. |

### Val: A som grund, C som bildspråk, B som detaljering

- **A** ger palett, typografi och tonläge: benvitt (`#f6f3ec`), skogsgrönt (`#173f31`), petrol, salvia, ockra och grafit. Rubriker i Fraunces, brödtext i Inter.
- **C** ger de generativa omslagen. Varje kategori och verktygslåda får ett eget geometriskt omslag som räknas fram ur dess id. Samma geometri finns i logotypen och i den isometriska hjältebilden.
- **B** ger den tekniska precisionen: kodblock med kopieringsknapp, tunna ramar, tabulära siffror, ett genomarbetat mörkt läge och flikar för installation.

Det valda uttrycket undviker medvetet AI-klichéer: inga gradienter, robotar, neonfärger, glaseffekter eller "magiska" gnistor.

## Logotyp

Märket är ett **S** byggt av tre block, ett per färg: skogsgrönt, petrol och ockra. Det står för idén bakom projektet, att små återanvändbara byggblock blir en helhet. Formen är medvetet inte ett vapen, en krona eller ett sigill och ska inte kunna förväxlas med en myndighetssymbol.

Alla versioner genereras från `tooling/skillverket/design.py` (`logo_file`) och skrivs till `assets/brand/` vid bygget:

| Fil | Användning |
|---|---|
| `mark.svg`, `mark-dark.svg` | Symbol för ljus och mörk bakgrund |
| `wordmark.svg`, `wordmark-dark.svg` | Symbol och namn |
| `favicon.svg` | Favicon, byter färg med `prefers-color-scheme` |
| `app-icon.svg` | App-ikon för webbmanifestet |
| `social-card.svg`, `social-card.png` | Delningsbild 1200×630 (Open Graph). PNG:en renderas från SVG:en. |
| `hero.svg` | Fristående version av hjältebilden |

## Färg

Alla färger definieras en gång i [`website/design/tokens.yaml`](../../website/design/tokens.yaml) som par `[ljust, mörkt]` och renderas till `assets/tokens.css`. Mörkt läge följer systemets inställning och kan växlas manuellt. Valet sparas lokalt i webbläsaren.

Åtta kategoriaccenter (forest, petrol, ochre, moss, clay, slate, sage, plum) ger kategorier och verktygslådor en egen färg. En post kan välja accent och ikon i registret (`accent`, `icon`). Annars väljs de stabilt ur id:t, så att en ny kategori alltid får en färg utan att någon mall ändras.

Kontrasten kontrolleras automatiskt: `design.contrast_report()` räknar WCAG-kontrast för alla definierade par i båda lägena, och testet `test_designtokens_klarar_wcag_aa` stoppar bygget om något par understiger 4,5:1 för text eller 3:1 för grafik.

## Typografi

| Roll | Typsnitt | Licens |
|---|---|---|
| Rubriker | Fraunces (variabel) | SIL Open Font License 1.1 |
| Brödtext och gränssnitt | Inter (variabel) | SIL Open Font License 1.1 |
| Kod | Systemets monospace | – |

Typsnitten ligger lokalt i `website/assets/fonts/` med licenstexter, så att inga anrop går till externa typsnittstjänster. Skalan är flytande (`clamp`) från mobil till desktop.

## Illustrationer och ikoner

- **Hjältebilden** är en isometrisk verkstadsbänk med byggblock, dokument och diagram, ritad i kod (`design.hero_svg`). Ett block svävar långsamt över en tom plats. Animeringen stängs av vid `prefers-reduced-motion`.
- **Kategoriillustrationerna** (`design.category_illustration`) följer formeln *glest geometriskt underlag + integrerat motiv + kategorins accentfärg*. Se nästa avsnitt.
- **Verktygslådorna** (`design.collection_illustration`) använder samma system, kompletterat med en verktygslåda. Se nedan.
- **Det geometriska omslaget** (`design.cover`) finns kvar som dekor i bidragsbandet på startsidan.
- **Ikonerna** är ett eget linjeset med 36 ikoner på ett rutnät om 24 px. De samlas i en SVG-sprite (`assets/icons.svg`) och ärver textfärgen.

## Kategoriillustrationer

De första generativa omslagen för verksamhetsområdena var snygga men sa för lite om innehållet. De ersattes av ett eget illustrationssystem.

**Tre alternativ jämfördes** i skärmbilder, i ljust och mörkt läge:

| Alternativ | Beskrivning | Bedömning |
|---|---|---|
| A. Vinjett | Glest geometriskt underlag med ett motiv i "papper och accentfärg": ytor med kontur och förskjuten skugga | **Valt.** Säger mest om området, har samma formspråk som hjältebilden och fungerar i båda lägena. |
| B. Emblem | Stor ikon ur ikonbiblioteket i en cirkel | Enklast, men generiskt och svårt att skilja områdena åt. |
| C. Ritning | Motivet som ren linjeteckning | Elegant men platt och blek, särskilt i ljust läge. |

**Uppbyggnad:**
- Varje motiv ritas i ett fält om 180×110 med samma formspråk: papper, textrader, accentytor, tunna kopplingar och linjebredd 2.
- Underlaget delas i kvadratiska celler. Varje cell får en form ur ett litet bibliotek: kvartscirkel, halvcirkel, ring, block eller punktnät. Formen väljs med kategori-id:t som frö, och ytan bakom motivet hålls lugn.
- Formaten är `card` (kort, motivet centrerat) och `banner` (kategorisidor, motivet till höger). Båda beskärs responsivt med `preserveAspectRatio`.
- Alla färger är CSS-variabler från accentklassen (`--c0`–`--c3`, `--ill-paper`, `--ill-line`). Därför fungerar samma SVG i ljust och mörkt läge.

**Motiv per verksamhetsområde:**

| Kategori | Motiv |
|---|---|
| Utredning och analys | Dokument, förstoringsglas och samband |
| Data och statistik | Stapeldiagram, datapunkter och rutnät |
| Offentlig förvaltning och styrning | Beslutsflöde: underlag, beslutspunkt och utfall |
| Ledning och verksamhetsutveckling | Mål, riktning och trappsteg |
| Kommunikation och tillgänglighet | Dialog, budskap och informationsflöde |
| HR och kompetensförsörjning | Personprofiler, kompetensblock och matchning |
| Ekonomi och upphandling | Myntstapel och underlag med summa |
| Juridik, informationshantering och regelefterlevnad | Dokument med paragraf och verifieringssköld |
| Digitalisering och AI | Sammankopplade moduler och noder |
| Samarbete och vardagsproduktivitet | Planeringstavla och sammanlänkade ringar |
| Välfärd och samhällsservice | Hus, människor och mark |
| Visuell kommunikation och design | Layoutblock, bild och färgprover |

**Nya kategorier:**
- En kategori kan välja motiv med fältet `motif` i taxonomin.
- Utan det används standardtabellen.
- En helt ny kategori får automatiskt ett reservmotiv: sin ikon på ett pappersark med modulblock, i sin accentfärg.

Inget av detta kräver ändringar i komponentkoden, och `test_kategoriillustrationer` kontrollerar det.

### Verktygslådor

En verktygslådas illustration är **motiv + låda**:
- **Motivet** hämtas från lådans huvudkategori, alltså den kategori som flest av lådans skills tillhör. Det kan också sättas med fältet `motif` i `registry/collections.yaml`.
- **Lådan** innehåller ett block per skill. Blocken färgas efter skillens kategori: huvudkategorin i accentfärg, den näst vanligaste i mellanton och övriga neutralt. Lådans innehåll syns därmed i bilden.

Två lådor delade huvudkategori och har därför fått egna motiv i `collections.yaml`:
- **Kart- och visualiseringslådan** har en stiliserad karta. Den är dekorativ och visar ingen verklig geografi.
- **Verksamhetsutvecklarens låda** har ett processflöde.

Testet `test_verktygsladeillustrationer` stoppar bygget om två lådor skulle få samma motiv. En ny låda utan skills eller metadata får ändå en fungerande illustration.

## Designsystemet

Tokens: färg, typografi, avstånd, radier, skuggor, brytpunkter och layoutbredder. Komponenter, alla i `website/assets/style.css` och visade på /designsystem/:

- sidhuvud med mobilmeny (under 1 200 px) och sidfot med oberoende-formulering
- knappar, chips, märken för mognad och risk
- sökfält med förslag
- skillkort (rutnät och lista), omslagskort, verktygslådskort
- filterpanel som blir helskärm på mobil, sortering och vyväxlare
- tomt läge, laddningsskelett och felmeddelande
- flikar (WAI-ARIA), kodblock med kopiering, utfällbara sektioner
- staplar, förloppsindikatorer och testtratt
- tabeller, faktaruta, innehållsförteckning och steg

Skillkortet har **en enda källa**: `card_html()` används både för serverrenderade kort och som `<template>` som katalogens JavaScript fyller med escapade värden.

## Webbplatsen bygger sig själv

Webbplatsen genereras helt ur registret vid bygget (`website.build_site`). Ingen sida skrivs för hand per skill, kategori, verktygslåda, plattform eller status.

| Källa | Styr |
|---|---|
| `registry/catalog.json` (byggt ur `skills/*/metadata.yaml`) | skillsidor, kort, sökindex, nyckeltal, kvalitetssidan |
| `registry/taxonomy.yaml` | kategorier, plattformar, statusar, mognadsnivåer, riskklasser, filter |
| `registry/collections.yaml` | verktygslådor och deras sidor |
| `tests/results/*.json` per skill | testsiffror, staplar, tratt och tabell |
| `website/site.yaml` | utvalda skills, uppgiftsingångar, användningsfall (saknade id hoppas över) |
| `website/i18n/*.yaml` | gränssnittstexter och söksynonymer per språk; saknade nycklar faller tillbaka på svenska |
| `website/design/tokens.yaml` | alla färger och mått |

Katalogsidan renderas i webbläsaren från `katalog/sokindex.json`. Filtren byggs ur taxonomin och räknas om för varje val. Sökningen förstår naturliga meningar: utfyllnadsord tas bort, svenska böjningsändelser kortas ned och synonymer ur `sv.yaml` läggs till. Till exempel ger *"Jag vill analysera en enkät"* först *Analys av enkätsvar* och *Enkätkonstruktion*. Filtrerade vyer har egna adresser, till exempel `katalog/?platform=m365-copilot&tier=testad`.

Utan JavaScript fungerar allt utom den interaktiva filtreringen. Kategorisidorna (`katalog/<kategori>/`) och alla skillsidor är vanlig HTML, och installationsflikarna visas som sektioner.

### Acceptanstester

De åtta acceptanstesterna finns i [`tests/tooling/test_website.py`](../../tests/tooling/test_website.py). Varje test ändrar bara källdata och bygger om webbplatsen. Inget test ändrar en mall.

| # | Ändring i källdata | Kontrolleras | Resultat |
|---|---|---|---|
| 1 | Ny skill | Skillsida, sökindex, kategorisida, inga trasiga länkar | Godkänt |
| 2 | Ny kategori utan ikon och färg | Egen sida, automatisk accent och ikon, nytt filterval | Godkänt |
| 3 | Ny verktygslåda, med en skill som inte finns | Egen sida, listad, saknad skill hoppas över | Godkänt |
| 4 | Ändrad status | Rätt mognadsmärke, ny facett i sökindexet | Godkänt |
| 5 | Ny AI-plattform | Filterval, generisk installationsflik, plattformsmatris, startsidan | Godkänt |
| 6 | Nya testresultat | Kvalitetstabellen och skillsidans testtratt | Godkänt |
| 7 | Borttagen skill som andra länkar till | Inga trasiga länkar på någon sida | Godkänt |
| 8 | Ytterligare språk | Lokaliserade fält med reserv till svenska, engelska gränssnittstexter | Godkänt |

Dessutom kontrollerar `deploy-prepare` alla interna länkar i den byggda webbplatsen före varje driftsättning.

## Kvalitetsvisualisering utan påhittade data

Kvalitetssidan och skillsidorna skiljer på fem steg: **publicerade**, **definierade testfall**, **genomförda testkörningar**, **godkända** och **mänskligt granskade**. Alla tal räknas ur registret vid bygget. Vid designlyftet var läget 103 publicerade skills, 1 175 definierade testfall, 22 skills med genomförda körningar (286 körda testfall, 145 godkända) och 0 mänskligt granskade. Siffran 0 visas som den är. Ingen skill kan visas som granskad av människa utan ett sparat granskningsprotokoll.

## Formuleringen "kvalitetssäkrade AI-färdigheter"

Briefen bad om en översyn av formuleringen. Den används inte på webbplatsen och ska inte användas: det finns inga mänskligt granskade skills ännu, och de flesta är strukturellt verifierade exempel. Startsidan säger i stället vad skills är ("återanvändbara arbetsmetoder som gör AI-assistenter bättre på verkliga uppgifter") och visar mognaden öppet. Om projektet senare vill använda ett kvalitetsord föreslås *"öppet granskade"* eller *"med öppen kvalitetsredovisning"*, som beskriver processen snarare än utlovar ett resultat.

## Oberoende

Den gula varningsrutan från den tidigare webbplatsen och den smala notisen överst är borttagna. Oberoendet framgår i stället på tre ställen:
- **Menyn:** "Om Skillverket" finns sist i huvudmenyn på varje sida.
- **Under rubriken på startsidan:** "Öppen källkod · Oberoende projekt".
- **Sidfoten** på varje sida har den fullständiga formuleringen: Skillverket är inte en myndighet och inte godkänt av någon myndighet, SKR eller AI-leverantör.

Sidan /om/ förklarar under rubriken "Ingen myndighet, trots namnet".

## Tillgänglighet

- **axe-core** (WCAG 2.0, 2.1 och 2.2 A/AA plus best practice): 0 fel på 18 sidtyper i både ljust och mörkt läge.
- **Tangentbord**: skiplänk, synligt fokus, flikar med piltangenter, Escape stänger menyn och filterpanelen, och fokus återställs.
- **Skärmläsare**: landmärken, rubrikhierarki utan hopp, `aria-live` för antal träffar och kopiering, `aria-current` i navigeringen.
- **Rörelse och kontrast**: `prefers-reduced-motion`, `forced-colors` och utskriftsstil stöds.
- **Testat manuellt** med Playwright: filterpanel, chips, tomt läge, "Visa fler", listvy, mobilmeny, temaväxling som sparas, djuplänkar och sidor utan JavaScript.

Det som inte är testat: riktiga skärmläsare (VoiceOver, NVDA) och användartester med målgruppen.

## Responsivitet och prestanda

Skärmbilder har tagits i fyra storlekar (mobil 390×844, surfplatta 820×1180, laptop 1366×900, desktop 1920×1080) i båda färglägena. Ingen av de 18 sidtyperna har horisontell scroll vid 390 eller 820 px bredd.

Lokalt uppmätt i Chromium (mobil, fyrdubbelt strypt CPU, utan nätverksfördröjning): LCP under 0,15 s och CLS 0,000 på startsida, katalog och skillsida. Värdena säger mest om att sidorna saknar blockerande arbete. Riktiga fältvärden måste mätas på dev-miljön.

Överförd storlek, gzip: startsidan 13 KB, CSS 11 KB, JavaScript 6 KB, typsnitt 85 KB (cachas), sökindex 65 KB.

## Kvar att förbättra

1. **Sökindex vid stora volymer.** Indexet växer linjärt, och vid 10 000 skills blir det flera MB. Nästa steg är att dela upp det: ett litet facettindex som laddas direkt och textdelar per kategori som laddas vid behov, eller sökning i en Worker.
2. **Engelska gränssnittet** är förberett (`en.yaml` och lokaliserade fält) men inte publicerat som egen sökväg.
3. **Riktiga skärmläsare och användartester** med handläggare, chefer och IT-administratörer.
4. **Fältmätning av Core Web Vitals** på dev.skillverket.se.
5. **Logotypen** bör provas i små storlekar och i svartvitt tryck innan den används utanför webben.

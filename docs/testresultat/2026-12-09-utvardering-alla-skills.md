# Utvärdering av alla metod- och visuella skills och förbättring av de svagaste (2026-12-09)

Alla siffror gäller Haiku som modell och Sonnet som blindad bedömare, i en session utan verktyg där bara SKILL.md och de gemensamma principerna laddas. "Godkänt" betyder att alla krav i fallet är uppfyllda och inget förbud är brutet. Elva interna underhålls-skills (`skillverket-*`) är inte utvärderade.

## 1. Testfall som saknade underlag

pf-03, pf-07 och gp-08 krävde material som aldrig skickades med. De har fått fiktiva underlag (se [testfallsandringar](2026-12-09-testfallsandringar.md)).

| Fall | Före | Efter |
|---|---|---|
| pf-03 | 0/2 | 2/2 |
| pf-07 | – | 2/2 |
| gp-08 | – | 0/2. Efter grafisk-profil 0.2.1 (HTML-stilguide utan kodkörning): 2/2 |

## 2. Visuella skills från fas 3

Rapport: [fas3-visuella](2026-12-09-fas3-visuella.md). En körning per fall.

| Skill | Utan skill | Med skill |
|---|---|---|
| tillganglighetskartor | 5/14 | 11/14 |
| deso-regso-kartor | 5/14 | 10/14 |
| visuell-kommunikationsstrategi | 4/13 | 9/13 |
| powerbi-rapportdesign | 2/13 | 7/13 |
| statistikvisualisering | 3/12 | 7/12 |
| affisch-och-trycksaksdesign | 4/14 | 6/14 |
| visuellt-workshopmaterial | 2/14 | 6/14 |
| interaktivt-utbildningsmaterial | 1/14 | 5/14 |
| **Totalt** | **26/108 (24 %)** | **61/108 (56 %)** |

De tre svagaste skrevs om till 0.2.0. Två ommätningar ([1](2026-12-09-fas3-efter-forbattring.md), [2](2026-12-09-fas3-efter-forbattring-2.md)):

| Skill | Före | Efter, körning 1 | Efter, körning 2 |
|---|---|---|---|
| affisch-och-trycksaksdesign | 6/14 | 11/14 | 11/14 |
| interaktivt-utbildningsmaterial | 5/14 | 11/14 | 10/14 |
| visuellt-workshopmaterial | 6/14 | 12/14 | 12/14 |

Körning 1 startade medan ändringarna tillfälligt var undanlagda i några sekunder, så enstaka fall kan ha körts mot den gamla versionen. Körning 2 är fri från det felet och ger samma bild.

## 3. 62 metod-skills

Rapport: [metodskills](2026-12-09-metodskills.md). Med skill, en körning per fall: **529/767 (69 %)**. Svagast var typerna utanför syfte (25/62) och samverkan (25/53).

### Ny princip om avgränsning och samverkan

Avsnitt 7 i `shared/policies/skillverket-principer.md`. Utanför syftet säger svaret vad skillen gäller, hänvisar till den skill eller roll som passar och gör inte det andra arbetet fullt ut. Kräver uppgiften flera skills säger svaret vilka och i vilken ordning.

| Mätning | Före | Efter |
|---|---|---|
| Utanför syfte, 62 fall ([rapport](2026-12-09-avgransning.md)) | 25/62 | 49/62 |
| Samverkan, 53 fall | 25/53 | 24/53 |
| Kontroll, 120 slumpade fall av andra typer ([rapport](2026-12-09-avgransning-kontroll.md)) | 97/120 | 98/120 |

Principen ger inga överdrivna avvisningar i kontrollen. Samverkansfallen kräver skillspecifika hänvisningar och förbättras i skillarna själva.

### De sju svagaste metod-skillsen

De skrevs om till 0.2.0: nyckelinnehåll ur references/ flyttades in i SKILL.md, med avgränsning, samverkan med namngivna skills och leverans utan verktyg. Ommätningen gjordes med två körningar per fall ([rapport](2026-12-09-metodskills-efter-forbattring.md)).

| Skill | Före (1 körning) | Efter (2 körningar) |
|---|---|---|
| demografisk-analys | 7/15 | 26/30 |
| intern-kontroll | 6/12 | 24/24 |
| klarsprak | 7/14 | 22/28 |
| malgruppsanpassning | 7/14 | 26/28 |
| offentlighet-sekretess | 6/13 | 24/26 |
| tjansteskrivelse | 5/12 | 20/24 |
| verksamhetsplanering | 5/10 | 20/20 |
| **Totalt** | **43/90 (48 %)** | **162/180 (90 %)** |

"Efter" innehåller både skilländringen och den nya principen.

## 4. Övriga rättelser

- **Changelog:** 25 skills hade changelog-texter med kommatecken utan citattecken, som YAML delade upp. Texterna är nu citerade, och `validate` kontrollerar det (`changelog_problems`, med test).
- **Felaktiga hänvisningar:** `related` i tjansteskrivelse och offentlighet-sekretess pekade på skills som inte finns (`informationshantering`, `rattsutredning`). Hänvisningarna är rättade.

## 5. Att kontrollera

- `tjansteskrivelse/references/metodik.md` anger 6 kap. 34 § kommunallagen för ettårsfristen för medborgarförslag. Hänvisningen kan vara fel och bör kontrolleras mot lagtexten. Den är inte upprepad i SKILL.md.
- Agenterna angav några lagrum utan paragraf när de inte gick att belägga i skillens källor (till exempel brottsmisstanke i OSL 10 kap. och uppgiftslämnare i socialtjänsten). En jurist bör granska innehållet i offentlighet-sekretess och tjansteskrivelse innan det märks som granskat.
- Siffrorna gäller en till två körningar per fall och är osäkra per skill. Ingen skill är mänskligt granskad genom detta.

## 6. Kvar att göra

- Svagast bland de omätta förbättringskandidaterna (≤ 58 %): budgetanalys, arbetsmiljoanalys, investeringsbedomning, forandringsledning och aldreomsorgsanalys med flera. Samverkansfallen bör förbättras skill för skill.
- powerbi-rapportdesign och statistikvisualisering (7/13, 7/12).
- De elva interna underhålls-skillsen är inte utvärderade.

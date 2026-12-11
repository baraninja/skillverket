---
name: dashboarddesign
description: Utformar och bygger dashboards för verksamhetsuppföljning i kommuner, regioner och myndigheter – från syfte, målgrupp och urval av nyckeltal till layout (översikt före detalj), nyckeltalsrutor med jämförelse mot mål, föregående period och riket, sparklines, statusmarkering som inte bara bygger på färg, filter, uppdateringsrytm och noter om datakvalitet. Ett skript gör en fristående interaktiv HTML-dashboard från CSV eller JSON med filter för enhet och period, rutor, linje- och stapeldiagram, tabell, CSV-export och utskriftsvy utan externa resurser. Ger också anvisningar för dashboards i Excel med Copilot och en kort jämförelse med Power BI. Används när någon vill "bygga en dashboard", "följa upp nyckeltal", "månadsuppföljning", "styrkort", "visa KPI:er för nämnden" eller undrar vilka mått och vilken layout en uppföljning ska ha. Hittar aldrig på värden, mål eller status.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.2
  language: sv
---

# Dashboards för verksamhetsuppföljning

Produktionsskill för dashboards som hjälper chefer, nämnder och medarbetare att följa verksamheten: rätt mått, rätt jämförelser, tydlig status och ärlig redovisning av datakvalitet. Skillen ger metoden och bygger en interaktiv HTML-dashboard med ett skript.

## När skillen passar – och inte

Passar när samma mått ska följas regelbundet för en eller flera enheter: månadsuppföljning, delårsrapport, nämndens styrkort, uppföljning av ett utvecklingsarbete, jämförelse med liknande kommuner.

Passar inte, eller bara som komplement:
- **Vilka nyckeltal som mäter verksamhetens mål** – `nyckeltalsanalys` och `verksamhetsuppfoljning` äger urvalet och tolkningen. Den här skillen omsätter valda mått till en dashboard.
- **Var data och jämförelsevärden finns och hur de hämtas** (Kolada, SCB, nationella undersökningar) – `svenska-datakallor`.

Saknas urvalet av mått: säg ordningen – mått och tolkning med `nyckeltalsanalys` och `verksamhetsuppfoljning`, datakällor med `svenska-datakallor`, sedan dashboarden här – och erbjud under tiden en layout med platshållare för måtten.
- **En enstaka analys eller ett enskilt diagram** – `statistikvisualisering` eller `avancerade-diagram`.
- **Excelarbetsböcker som ska byggas med formler och diagram** – `excel-rapport`. Här finns anvisningar för Copilot i Excel, men arbetsboken byggs där.
- **Driftsatta BI-lösningar** (Power BI, Qlik, Tableau) med databaskopplingar och behörigheter – skillen ger designprinciper och en specifikation som kan användas där, men bygger inga sådana filer.
- **Uppföljning på individnivå** (enskilda medarbetare, brukare, elever) – avböj och föreslå aggregerade mått.

## Grundregler

1. **Syftet styr innehållet.** En dashboard ska svara på bestämda frågor för en bestämd målgrupp. Fråga vem som använder den, hur ofta och vilka beslut den ska stödja.
2. **Hitta aldrig på värden, mål eller status.** Mål är politiska eller verksamhetsmässiga beslut och kan inte letas fram eller härledas – de kommer från beslutade dokument (budget, verksamhetsplan, nämndens mål) eller från användaren. Saknas beslutade mål: visa måtten med värde och jämförelser men utan status, eller använd exempelmål som märks tydligt som exempel. Saknade värden visas som ".." – aldrig som noll, och de räknas inte in i status.
3. **Få mått, tydliga jämförelser.** Högst 6–8 nyckeltal på översikten. Varje tal jämförs med något: mål, föregående period, samma period förra året eller riket. Ett tal utan jämförelse säger lite.
4. **Status bärs aldrig av färg ensam.** Symbol och text ("✓ Når målet", "! Nära målet", "✕ Når inte målet") kompletterar färgen. Mått utan riktning eller mål får neutral status.
5. **Ärlig datakvalitet.** Definitioner, eftersläpning, tidsseriebrott, små tal och osäkerhet står i dashboarden, inte i ett separat dokument. Månadsdata ur verksamhetssystem är ofta preliminära (sena registreringar, periodiseringar, rättelser): märk de senaste periodernas värden som preliminära, ange när de blir slutliga och vem som äger respektive datakälla.
6. **Säg vad som är gjort.** En dashboard som inte har öppnats och kontrollerats i en webbläsare är inte granskad.
7. **Motstridiga värden utreds innan något av dem används.** Skiljer sig samma mått mellan två källor (till exempel egen fil och Kolada): välj inte ett av dem. Jämför nyckeltalets id och definition, år (mätår eller publiceringsår), kön (totalt, kvinnor, män), uppdatering eller revidering och hämtdatum, avrundning och om det är samma mätning. Visa måttet som ".." med en not om att värdet utreds tills skillnaden är förklarad, och ange källa och hämtdatum för det värde som till slut används.

## Arbetsgång

**Svara alltid med text först.** Skriv din bedömning till användaren innan du kör något. Kör skriptet bara om du har ett kodverktyg i den här sessionen – att användaren säger att hen har kodkörning räcker inte. Hittar du inte skriptet efter ett försök: sluta leta och arbeta enligt **Utan kodkörning** nedan.

Skala efter uppgiften. **Snabb:** råd om layout och mått. **Standard:** alla steg med skriptet. **Fördjupad:** dashboardplan med användartest och plan för förvaltning.

1. **Syfte och målgrupp.** Fyll i `templates/dashboardplan.md` tillsammans med användaren: frågor, användare, beslut, uppdateringsrytm, ägare. Se `references/metodik.md`.
2. **Välj nyckeltal.** Utgå från verksamhetens mål. Hämta definitioner och jämförelsedata (till exempel från Kolada) med stöd av `nyckeltalsanalys` och `svenska-datakallor`. Ange för varje mått: definition, enhet, riktning (högre eller lägre är bättre, eller ingen), mål med källa, jämförelse och kvalitetsnot.
3. **Kontrollera data.** Långt format (enhet, period, mått, värde). Saknade värden, brott i tidsserier, olika periodicitet och om jämförelseenheten är jämförbar (en summa kan inte jämföras med enskilda enheter).
4. **Skriv specifikationen.** Fälten beskrivs i `references/specifikation.md`.
5. **Bygg och kontrollera.** Kör skriptet med `--kontroll` först och åtgärda varningarna. Bygg sedan HTML-filen.
6. **Granska** mot `references/kvalitetskriterier.md`: öppna i webbläsaren, byt enhet och period, prova tangentbordet och utskriften.
7. **Leverera** dashboard, kort beskrivning av mått, mål och källor, och en plan för uppdatering.

## Layout

- **Översikt före detalj.** Överst en mening som sammanfattar läget ("Hemtjänst Centrum, okt 2026: 1 av 4 mått med mål når målet"), sedan nyckeltalsrutorna, därefter fördjupning och tabell.
- **Läsordning (Z- eller F-mönster).** Viktigast uppe till vänster. Filter i en fast rad överst.
- **Nyckeltalsruta:** namn, aktuellt värde med enhet, status med symbol och text, jämförelser (föregående period, samma period förra året, jämförelseenhet) med riktning i ord ("bättre", "sämre", "högre"), sparkline med mållinje.
- **Fördjupning:** linjediagram över tid med vald enhet markerad, jämförelseenhet streckad och övriga grå; sorterat stapeldiagram mellan enheter med mållinje.
- **Tabell** med samma värden som rutorna och diagrammen – tillgänglig och utskrivbar.
- **Om data och kvalitet:** definition, riktning, mål, kvalitetsnot per mått, källa, hämtdatum och uppdateringsrytm.

## Skriptet

`scripts/bygg_dashboard.py` läser en JSON-specifikation med data inbäddad eller i en separat CSV- eller JSON-fil och skriver en fristående HTML-fil. Den innehåller filter för enhet och period, nyckeltalsrutor med status och jämförelser, sparklines, linje- och stapeldiagram, tabell, avsnitt om data och kvalitet, CSV-export (semikolon, decimalkomma) och utskriftsvy i A4 liggande. Inga externa skript, typsnitt eller CDN. Diagrammen nås med tangentbordet och har textalternativ. Kräver bara Pythons standardbibliotek.

Kontrollen varnar för mått som saknas i data, mål utan riktning, saknade kvalitetsnoter och beskrivningar, fler än 8 nyckeltal, saknad källa eller uppdateringsrytm, jämförelseenhet som inte finns, och redovisar saknade värden och luckor per mått.

::: plattform cli
### I CLI-miljöer

```bash
python scripts/bygg_dashboard.py spec.json --kontroll        # validera data och specifikation
python scripts/bygg_dashboard.py spec.json --out dashboard.html
```

Öppna alltid resultatet och titta på det innan du lämnar över, till exempel med en headless webbläsare:

```bash
chrome --headless=new --hide-scrollbars --window-size=1400,2200 --screenshot=forhandsvisning.png file:///sökväg/dashboard.html
```

Kontrollera att rutorna är läsbara, att etiketter inte krockar, att alla enheter och perioder fungerar i filtren och att utskriften blir hel.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/bygg_dashboard.py` i kodmiljön (bara standardbiblioteket, inget nätverk). Data läses från en uppladdad CSV- eller JSON-fil. HTML-filen laddas ner och öppnas i webbläsaren, eller läggs på intranätet efter granskning.
- **Excel:** följ anvisningarna i `references/excel-och-powerbi.md`. Copilot i Excel kan skapa diagram, pivottabeller, villkorsstyrd formatering och formler och bygga en dashboard i arbetsboken. Utsnitt (slicers) är inte dokumenterade som en Copilot-förmåga – be användaren lägga till dem via Infoga > Utsnitt om Copilot inte gör det.
- **PowerPoint:** en dashboard hör inte hemma i ett bildspel. Visa i stället två–tre nyckeltal med jämförelse per bild och hänvisa till `presentationsdesign`.
:::

**Utan kodkörning** (nivå 2): bygg ingen fil och påstå inte att något är byggt. Leverera en dashboardplan, urval av nyckeltal med definitioner, riktning, mål och jämförelser, en skiss av layouten i text, statusregler, en färdig specifikation och – om användaren har data i konversationen – en tabell med status beräknad för hand (visa räkningen).

## Statusregler

| Riktning | Når målet | Nära målet | Når inte målet |
|---|---|---|---|
| Högre är bättre | värde ≥ mål | inom marginalen under målet | längre under |
| Lägre är bättre | värde ≤ mål | inom marginalen över målet | längre över |
| Ingen riktning | neutral status – visa värde och jämförelser utan värdering |

Standardmarginalen är 5 % av målvärdet (`status_marginal`). Förändringar för andelar anges i procentenheter (p.e.).

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: varje mått har definition, enhet, riktning och kvalitetsnot; mål har källa eller är märkta som exempel; saknade värden visas som saknade; status har symbol och text; jämförelseenheten är jämförbar; källa, hämtdatum och uppdateringsrytm syns; dashboarden fungerar med tangentbord och i utskrift.

## Mänsklig granskning

Frågar användaren om dashboarden kan publiceras: svara att den kan publiceras när alla granskningar nedan är gjorda, och räkna upp dem med roll.

- Verksamhetsansvarig bekräftar mått, mål och vad som räknas som "nära målet".
- Den som äger data bekräftar definitioner, eftersläpning och kända brister.
- En analytiker granskar att jämförelserna är rimliga (liknande kommuner, samma definition, små tal).
- Inför publicering granskar tillgänglighetsansvarig tangentbordsåtkomst, kontrast och tabell (`tillganglighetsgranskning`), och den som publicerar gör röjandekontroll om måtten bygger på få individer (`rojanderiskbedomning`).

## Referensfiler

- `references/metodik.md` – syfte och målgrupp, val av nyckeltal, jämförelser, layout, rutor, sparklines, status, filter, uppdatering, datakvalitet och användartest. Läs vid steg 1–3.
- `references/specifikation.md` – alla fält i specifikationen och dataformatet med exempel. Läs vid steg 4.
- `references/kvalitetskriterier.md` – checklista inför leverans. Läs vid steg 6.
- `references/excel-och-powerbi.md` – dashboards i Excel med Copilot (pivottabeller, diagram, utsnitt, villkorsstyrd formatering) och när Power BI passar bättre. Läs när användaren arbetar i Excel eller Power BI.
- `templates/dashboardplan.md` – mall för syfte, målgrupp, nyckeltal och förvaltning.
- `scripts/bygg_dashboard.py` – bygger dashboarden; `scripts/skillverket_design.py` – gemensamma designuttryck, färger och kontrast.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

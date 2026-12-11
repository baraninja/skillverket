---
name: powerbi-rapportdesign
description: Utformar Power BI-rapporter för kommuner, regioner och myndigheter – sidlayout och informationshierarki, val av visuella element, färgtema, tillgänglighet (alt-text, tabbordning, kontrast, högkontrast, markörer), mått i DAX för andel, förändring, jämförelse med riket och mål, rullande 12 månader och status, datamodell som stjärnschema, radnivåsäkerhet, publicering och prestanda. Skript gör ett Power BI-rapporttema (.json) av ett designuttryck eller en grafisk profil och kontrollerar det mot Microsofts temaschema, ett läsbart måttbibliotek i DAX med dokumentation, en granskningsbar skiss av rapportsidorna och ett experimentellt PBIR-skelett. Används när någon säger "Power BI-rapport", "rapporttema", "DAX-mått", "rullande 12", "jämföra med riket i Power BI", "tillgänglig Power BI", "radnivåsäkerhet" eller "skissa rapporten innan vi bygger". Hittar aldrig på värden, mål eller gränser och bygger inga datakopplingar.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Rapportdesign i Power BI

Produktionsskill för Power BI-rapporter i offentlig verksamhet. Den ger metoden – från fråga och målgrupp till sidor, visuella element, mått, tema och tillgänglighet – och tar fram filer som rapportförfattaren använder i Power BI Desktop: rapporttema, måttbibliotek i DAX, rapportskiss och, experimentellt, ett rapportskelett i PBIR-format.

## När skillen passar – och inte

Passar för:
- **Planera** en ny Power BI-rapport: syfte, målgrupp, frågor per sida, visuella element och mått.
- **Tema:** göra organisationens grafiska profil eller ett designuttryck till ett Power BI-tema med kontrollerad kontrast.
- **DAX-mått** för uppföljning: andel, förändring mot föregående år, rullande 12 månader, hittills i år, jämförelse med riket, avvikelse mot mål, status och dynamisk alt-text.
- **Granska** en befintlig rapport mot tillgänglighet, hierarki och prestanda.
- **Datamodell, radnivåsäkerhet och publicering** på översiktsnivå.

Passar inte, eller bara som komplement:
- **Vilka nyckeltal** som ska följas och hur de tolkas → `nyckeltalsanalys`, `verksamhetsuppfoljning`. Dashboarddesign i allmänhet och HTML-dashboards → `dashboarddesign`. Excel → `excel-rapport`.
- **Grafisk profil** som designsystem → `grafisk-profil` (den här skillen läser profilen).
- **Datakopplingar, gateway, Power Query och drift** – skillen bygger inga anslutningar och kör inget i Power BI-tjänsten.
- **Behörighetsbeslut och informationssäkerhet** – skillen beskriver radnivåsäkerhet men beslutar inte vem som får se vad.
- **Uppföljning av enskilda** (medarbetare, brukare, elever) – avböj och föreslå aggregerade mått.

## Grundregler

1. **Hitta aldrig på siffror, mål eller gränser.** Mål, toleranser och skyddsgränser för små tal kommer från beslutade dokument eller användaren, med källa. Saknas de: lämna dem tomma och fråga. Exempelvärden märks som fiktiva.
2. **Varje sida besvarar en fråga för en målgrupp.** Översikt före detalj. Ett tal utan jämförelse (mål, föregående period, riket) säger lite.
3. **Tillgänglighet är ett krav, inte en finputs.** Rapporter som publiceras av offentliga aktörer omfattas av DOS-lagen. Ta alltid upp alla fem: alt-text på allt som bär information, tabbordning, rubriker på sidor och visuella element, kontrast (4,5:1 för text, 3:1 för grafik) och att rapporten fungerar i högkontrastläge. Status visas med symbol och text – inte bara färg.
4. **Säg vad som är verifierat och var det står.** Temat kontrolleras mot Microsofts schema. PBIR-skelettet är experimentellt och ska öppnas och kontrolleras i Power BI Desktop. Påstå aldrig att något har provats i Power BI om det inte har gjorts. Hänvisa påståenden om vad Power BI kan eller tillåter till Microsoft Learn och, för teman, till Microsofts JSON-schema för rapportteman.
5. **Små tal och personuppgifter.** Radnivåsäkerhet skyddar inte mot röjande av små tal. Redovisa hur små tal skyddas och hänvisa till `rojanderiskbedomning`.
6. **Prestanda och läsbarhet hänger ihop.** En långsam eller svårläst sida har oftast för många visuella element. Föreslå färre element per sida (flytta detaljer till fördjupningssidor och detaljgenomgång), Prestandaanalys i Power BI Desktop för att hitta det som tar tid, snävare filter (till exempel aktuell period som standard eller Top N i stora tabeller) och stjärnschema. Skillverket rekommenderar importläge för uppföljningsdata som uppdateras månadsvis.

## Arbetsgång

Skala efter uppgiften. **Snabb:** ett tema eller några mått. **Standard:** steg 1–7. **Fördjupad:** flera målgrupper, modell- och behörighetsupplägg, granskning av befintlig rapport.

1. **Syfte och målgrupp.** Fråga vem som läser, hur ofta, vilka beslut rapporten stöder och vilka frågor varje sida ska besvara. Fråga efter grafisk profil eller välj designuttryck (`visuell-kommunikationsstrategi` hjälper vid val).
2. **Sidstruktur och visuella element.** Planera sidorna (översikt, fördjupning, detalj, Om data) och välj visuella element efter frågan – se `references/rapportdesign.md`.
3. **Mått.** Skriv en måttspecifikation (`templates/mattspecifikation.json`) med definition, riktning, format och källa för mål. För varje uppföljningsmått: andelar som kvot av summor (aldrig medelvärde av andelar), förändring mot föregående period – i procentenheter för andelar – jämförelse (riket, mål) och status med symbol och text för varje mått som har mål eller riktning. Mönster och fallgropar: `references/dax-monster.md`.
4. **Datamodell och säkerhet.** Kontrollera att modellen är ett stjärnschema med markerad datumtabell, och om radnivåsäkerhet behövs: `references/datamodell-och-publicering.md`.
5. **Tema.** Gör temat från profilen eller uttrycket och gå igenom kontrastvarningarna – `references/tema-och-pbir.md`. Är profilen inte bifogad: be om den, och gör under tiden ett preliminärt tema från närmaste designuttryck med kontrasttabell, märkt som preliminärt. Bara `name` är obligatoriskt i ett tema, och schemat tillåter inga okända fält på toppnivå.
6. **Skiss före bygge.** Gör rapportspecifikationen (`templates/rapportspecifikation.json`) och en skiss med alt-text och tabbordning per sida. Leverera skissen i samma svar som planen när syfte och mått är kända – skjut den inte till senare. Föreslå att målgruppen och en tillgänglighetskunnig granskar skissen innan bygget.
7. **Bygg och granska.** Rapportförfattaren bygger i Power BI Desktop. Gå igenom `references/tillganglighet.md` och `references/kvalitetskriterier.md` före publicering.

::: plattform cli
### Skripten i CLI-miljöer

```bash
python scripts/pbi_tema.py skapa --profil profil.json --ut tema.json --forhandsvisning tema.html
python scripts/pbi_tema.py skapa --uttryck datadriven --ut tema.json --schema reportThemeSchema-2.160.json
python scripts/pbi_tema.py kontrollera befintligt-tema.json
python scripts/dax_bibliotek.py matt.json --ut matt.dax --dok matt.md --html matt.html
python scripts/rapportskiss.py rapport.json --html skiss.html --svg-mapp sidor/
python scripts/pbir_skelett.py rapport.json --tema tema.json --modell ../Modell.SemanticModel --ut projekt/   # experimentellt
```

- `pbi_tema.py` kontrollerar alltid strukturen mot fältlistan i Microsofts temaschema 2.160. Med `--schema` och biblioteket jsonschema valideras temat mot hela schemat (ladda ner det från Microsofts repo, se `references/tema-och-pbir.md`).
- `rapportskiss.py` granskar överlapp, alt-text (högst 250 tecken), rubriker, tabbordning, utsnittens placering och sidan Om data. Den returnerar felkod vid fel.
- **Rendera och titta** på förhandsvisningen och skissen innan du lämnar över, till exempel med Chrome headless (`--screenshot`). Kontrollera att text inte klipps och att status inte bara visas med färg.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/pbi_tema.py`, `scripts/dax_bibliotek.py` och `scripts/rapportskiss.py` i kodmiljön (bara standardbiblioteket). Leverera temat som .json, måtten som .dax och .md och skissen som .html. Skelettet kan packas med `scripts/pbir_skelett.py --zip`. Filerna finns bara under sessionen – be användaren ladda ner dem.
- **Copilot i Power BI** är en annan produkt än Microsoft 365 Copilot och styrs inte av den här skillen. Den kräver Fabric- eller Premiumkapacitet. Vad den är dokumenterad att kunna står i `references/copilot-i-power-bi.md`.
- **Copilot i Excel och PowerPoint** kan inte bygga Power BI-rapporter. I PowerPoint kan skissens innehåll beskrivas som bilder för granskning.
:::

## Utan verktyg

Kör skripten bara om du har ett kodverktyg i den här sessionen – att användaren säger att hen har kodkörning räcker inte. Hittar du inte skripten efter ett försök: sluta leta och arbeta enligt det här avsnittet. Skriv alltid din bedömning i text först.

När skript inte kan köras: leverera allt som text och säg tydligt att inga filer har skapats eller kontrollerats av skript.
- **Rapportplan:** syfte, målgrupp, sidor med fråga, visuella element per sida med mått, dimension, alt-text och tabbordning – i tabellform.
- **Tema:** ett komplett tema i JSON (fälten i `references/tema-och-pbir.md`) och en handräknad kontrasttabell med relativ luminans enligt WCAG.
- **Mått:** DAX-uttrycken skrivna för hand enligt `references/dax-monster.md`, i DEFINE MEASURE-format, med beskrivning, format och riktning.
- **Steg i Power BI Desktop** för att importera temat, lägga in måtten (DAX-frågevyn) och ställa in alt-text och tabbordning.

## Samverkan

- `grafisk-profil` äger profilen; `pbi_tema.py` läser dess JSON-format. Ändra inte profilens färger – föreslå justeringar och låt profilägaren besluta.
- `visuell-kommunikationsstrategi` hjälper att välja designuttryck och visuell ton för målgruppen.
- `nyckeltalsanalys` och `verksamhetsuppfoljning` väljer och tolkar måtten; `dashboarddesign` ger allmän dashboardmetod; `svenska-datakallor` hittar data (till exempel Kolada för jämförelse med riket).
- `rojanderiskbedomning` för små tal, `tillganglighetsgranskning` för granskning av den publicerade rapporten, `visuell-granskning` för en extern granskning av skärmdumpar.
- **Personer:** verksamheten äger mått, mål och toleranser; dataägaren godkänner källor och definitioner; BI-förvaltningen bygger, publicerar och sätter behörigheter; informationssäkerhet och dataskydd granskar radnivåsäkerhet och delning.

## Leverans

- **Rapportplan** med syfte, målgrupp, sidor och frågor.
- **Rapporttema** (.json) med kontrasttabell, varningar och förhandsvisning.
- **Måttbibliotek** (.dax för DAX-frågevyn och dokumentation i .md eller .html) med definition, format, riktning och källa för mål.
- **Rapportskiss** (HTML och SVG per sida) med alt-texter, tabbordning och granskningsresultat.
- **Valfritt, experimentellt:** PBIR-skelett med platshållare, tema, alt-text och tabbordning.
- **Lista över öppna frågor:** mål utan källa, saknade definitioner, behörigheter, skydd av små tal.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: 0 fel i temakontrollen och skissen, alla kontrastvarningar förklarade, varje mått har definition och riktning, mål har källa, saknade värden blir tomma och inte noll, alt-text och tabbordning finns på varje sida, och en sida Om data finns.

## Mänsklig granskning

- Verksamhetsansvarig godkänner måttdefinitioner, mål och statusgränser innan rapporten används i styrning.
- BI-ansvarig kontrollerar måtten mot modellen och öppnar temat och eventuellt PBIR-skelett i Power BI Desktop.
- Tillgänglighetskunnig person provar rapporten med tangentbord och skärmläsare före publicering.
- Informationssäkerhet och dataskyddsombud granskar radnivåsäkerhet, delning och publicering.

## Referensfiler

- `references/rapportdesign.md` – sidstruktur, informationshierarki, val av visuella element, färg, text och interaktion. Läs i steg 2.
- `references/dax-monster.md` – DAX-mönster för uppföljningsmått och vanliga fel. Läs i steg 3.
- `references/datamodell-och-publicering.md` – stjärnschema, datumtabell, radnivåsäkerhet, publicering och prestanda. Läs i steg 4.
- `references/tema-och-pbir.md` – temats fält, hur profilen översätts, import, schemavalidering och PBIR-skelettets status och begränsningar. Läs i steg 5–6.
- `references/tillganglighet.md` – Power BI:s tillgänglighetsfunktioner och checklista. Läs i steg 6–7.
- `references/copilot-i-power-bi.md` – vad Copilot i Power BI är dokumenterat att kunna och vad det kräver. Läs när användaren frågar om Copilot.
- `references/specifikationer.md` – fälten i rapport- och måttspecifikationerna. Läs när du skriver en specifikation.
- `references/kvalitetskriterier.md` – checklista före leverans. Läs i steg 7.
- `templates/rapportspecifikation.json` och `templates/mattspecifikation.json` – mallar.
- `scripts/pbi_tema.py`, `scripts/dax_bibliotek.py`, `scripts/rapportskiss.py`, `scripts/pbir_skelett.py` – skripten. `scripts/skillverket_design.py` – gemensamma designuttryck, kontrast och färgseende.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

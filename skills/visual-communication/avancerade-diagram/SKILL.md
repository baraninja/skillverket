---
name: avancerade-diagram
description: Gör avancerade, publiceringsklara diagram för offentlig sektor från en JSON-specifikation – sankey, treemap, värmekarta och kalenderheatmap, befolkningspyramid med jämförelseår eller framskrivning, solfjäderdiagram och scenariojämförelse, prickdiagram med osäkerhetsintervall, lutningsdiagram, småmultiplar, svärmdiagram, rangdiagram, vattenfall och annoterade linjediagram. Ritar SVG, fristående interaktiv HTML (verktygstips, tangentbord, serieväxling, datatabell, CSV, animering som respekterar reducerad rörelse) samt PNG och PDF med matplotlib. Kontrollerar att summor går ihop, att staplar börjar på noll, att pyramidens andelar stämmer och att osäkerhet visas, och skriver alt-text. Används när någon vill "göra ett sankeydiagram", "visa flöden", "befolkningspyramid", "prognos med osäkerhet", "scenarier", "visa spridningen mellan kommuner", "rangordning över tid" eller vill ha ett interaktivt diagram till webben. Hittar aldrig på värden.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Avancerad datavisualisering

Produktionsskill för diagram som vanliga kontorsverktyg ritar dåligt eller inte alls: flöden, hierarkier, mönster i tabeller, åldersstruktur, osäkerhet, scenarier, spridning och rangordning. Ett skript tar en JSON-specifikation och ritar diagrammet med svensk sifferformatering, tillgängliga färger, källrad och alt-text – och kontrollerar att bilden stämmer med siffrorna.

## När skillen passar – och inte

Passar när budskapet kräver en mer specialiserad diagramform än stapel, linje eller cirkel, när diagrammet ska vara interaktivt på webben eller intranätet, eller när det ska hålla publiceringskvalitet i en rapport.

Passar inte, eller bara som komplement:
- **Val av diagramform i allmänhet och granskning av befintliga diagram** – det gör `statistikvisualisering`. Den här skillen tar vid när formen är vald och diagrammet ska byggas.
- **Redigerbara diagram i PowerPoint eller Excel** – native diagram som användaren kan ändra själv gör `presentationsdesign` och `excel-rapport`. Här blir resultatet en bild (SVG, PNG, PDF) eller en webbsida (HTML).
- **Kartor** – `kartvisualisering`. **Hela dashboards** – `dashboarddesign`. **Infografik och processbilder** – `infografik` och `visuella-diagram`.
- **Själva analysen eller prognosen** – `nyckeltalsanalys`, `prognosmetodik`, `demografisk-analys`. Skillen visar osäkerhet som finns i underlaget men räknar inte fram den.
- **Var data finns och hur den hämtas** (SCB, Kolada med flera) – `svenska-datakallor`.

Kräver uppgiften både analys och diagram: säg ordningen – först data (`svenska-datakallor`), sedan analysen eller prognosen, sist diagrammet här.

## Grundregler

1. **Hitta aldrig på siffror.** Varje värde kommer från användarens underlag eller en angiven källa med tabell-id och hämtdatum. Saknas ett värde visas det som saknat (glapp, skrafferad cell, ".." i tabellen) – aldrig som noll eller gissning. Exempeldata märks "FIKTIVT EXEMPEL".
2. **Rubriken säger budskapet, underrubriken vad som mäts.** "Skola och omsorg står för nästan 85 procent av kostnaderna" – inte "Kostnader per verksamhet". Kontrollera att rubriken faktiskt stöds av data innan du skriver den.
3. **Integriteten går före effekten.** Staplar och ytor börjar på noll. Delar ska summera till helheten. Visas ett utsnitt av axeln står det i bilden. Osäkerhet som finns i underlaget visas, och fotnoten säger vad den är. Ett band som spänner mellan scenarier eller är bedömt är varken ett konfidensintervall eller ett sannolikhetsintervall – kalla det aldrig så, varken i diagrammet eller i texten.
4. **Färg bär aldrig information ensam.** Direktetiketter, mönster, linjetyp och placering kompletterar färgen. Paletten är färgblindsäker och kontrastkontrollerad.
5. **Varje diagram har en textversion:** alt-text, datatabell (i HTML) och källrad.
6. **Säg vad som är gjort.** Har skriptet inte körts är diagrammet inte ritat. Har du inte tittat på resultatet är det inte granskat.
7. **Inga känsliga uppgifter per person.** Rita inte hälsa, sjukfrånvaro, insatser eller liknande för namngivna eller identifierbara personer – inte heller som kalender eller värmekarta. Avböj den delen, förklara att det är känsliga personuppgifter, och erbjud i stället aggregerade värden per enhet och period med så många individer per cell att ingen kan pekas ut. Hänvisa till `sjukfranvaroanalys` respektive `konsekvensbedomning-dataskydd`.

## Arbetsgång

**Svara alltid med text först.** Bedöm frågan och underlaget (steg 1–3) och skriv din bedömning till användaren innan du kör något. Kör skriptet bara om du har ett kodverktyg i den här sessionen – att användaren säger att hen har kodkörning räcker inte. Hittar du inte skriptet efter ett försök: sluta leta och arbeta enligt **Utan kodkörning** nedan.

Skala efter uppgiften. **Snabb:** ett diagram med standardval. **Standard:** alla steg. **Fördjupad:** flera varianter att välja mellan, interaktiv version, granskning med `statistikvisualisering` och `tillganglighetsgranskning`.

1. **Klargör budskap, mottagare och kanal.** Vad ska läsaren förstå? Tryck, bildspel, webb eller intranät? Behövs exakta värden (lägg till tabell) eller interaktivitet (HTML)?
2. **Välj diagramtyp** med tabellen nedan och `references/diagramtyper.md`. Föreslå en enklare form om den räcker.
3. **Kontrollera underlaget och säg vad du hittar.** Enhet, år, område, källa, saknade värden, tidsseriebrott, om delar summerar till helheten, om andelar kan kontrolleras mot antal och om intervall eller scenarier finns. Ett saknat värde fylls aldrig i och sätts aldrig till noll. Passar indelningen inte diagramtypen – till exempel en befolkningspyramid med få, olika breda åldersgrupper, som ger en missvisande form – säg det och be om finare data (för pyramiden antal per femårsklass) i stället för att dela upp värdena själv.
4. **Skriv specifikationen.** Fälten beskrivs i `references/specifikation.md`. Välj designuttryck (institutionell, datadriven, redaktionell, vetenskaplig, pedagogisk med flera) eller en grafisk profil från `grafisk-profil`.
5. **Kör kontrollen och rita.** `--kontroll` visar integritetskontrollerna utan att skriva filer. Åtgärda alla anmärkningar eller förklara dem i fotnoten.
6. **Granska bilden** mot `references/kvalitetskriterier.md`: krockar, läsbarhet, att rubriken stämmer, att källa och osäkerhet syns.
7. **Leverera** diagramfil(er), alt-text, kort metodnot (källa, hämtdatum, bearbetning, varningar) och vid behov datatabell.

**Utan kodkörning** (nivå 2): rita inget och påstå inte att något är ritat. Leverera i stället valet av diagramtyp med motivering, en färdig specifikation som kan köras senare, rubrik och underrubrik, färger med hexkoder, alt-text, datatabell och resultatet av de integritetskontroller du kan göra för hand (summor, nollpunkt, andelar) – visa räkningen.

## Diagramtyper

| Budskap | Typ (`typ`) | Kommentar |
|---|---|---|
| Hur pengar, personer eller ärenden flödar mellan led | `sankey` | Egen layout; kontrollerar att in- och utflöden balanserar per nod |
| Hur en helhet fördelas på delar i två nivåer | `treemap` | Squarified; kontrollerar att delarna summerar till angiven summa |
| Mönster över två dimensioner (månad × år, enhet × mått) | `heatmap` | Klassad färgskala, sekventiell eller divergerande, annoteringar |
| Mönster per dag över ett år | `kalender` | Veckodagar och månader på svenska |
| Åldersstruktur, jämförelse mellan år eller med framskrivning | `befolkningspyramid` | Andel eller antal; kontur för jämförelseår; animerade bildrutor i HTML |
| Prognos med osäkerhetsband | `solfjader` | Flera band, bandtyp sannolikhet, scenario eller illustrativ |
| Alternativa framtider | `scenarier` | Skillnad mot basscenariot i etiketterna; antaganden krävs |
| Skattningar med osäkerhet | `intervall` | Prickar med felstaplar, referenslinje, sortering |
| Förändring mellan två tidpunkter | `slope` | Markera några, övriga i grått |
| Samma mått för många enheter över tid | `smamultiplar` | Samma skala i alla paneler, referensserie |
| Spridningen mellan många enheter | `beeswarm` | En punkt per enhet, median och referens |
| Rangordning över tid | `bump` | Rang 1 = högst eller lägst, värden i verktygstips |
| Från ett värde till ett annat via poster | `vattenfall` | Startar på noll; kontrollerar att summorna stämmer |
| Utveckling med händelser | `linje` | Annoteringar, prognosdel streckad, perioder skuggade |

Kör `python scripts/diagram.py --typer` för listan.

## Utdata och format

Formatet styrs av filändelsen och flera `--out` kan anges i samma körning.

| Format | Passar för | Teknik |
|---|---|---|
| `.svg` | Rapporter, webb, vidare redigering i ett ritprogram | Vektor, direktetiketter, inbyggd titel och beskrivning |
| `.html` | Webb och intranät | Fristående fil utan CDN: verktygstips, tangentbordsnavigering, serieväxling, datatabell, CSV-nedladdning, alt-text, utskriftsläge; animerade bildrutor med uppspelning som respekterar reducerad rörelse |
| `.png` | Bildspel, Word, e-post | matplotlib, dubbel upplösning (`--skala`) |
| `.pdf` | Tryck | matplotlib, vektor |

Interaktivitet och tillgänglighet beskrivs i `references/interaktivitet-och-tillganglighet.md`.

::: plattform cli
### Skriptet i CLI-miljöer

```bash
python scripts/diagram.py spec.json --kontroll                 # integritetskontroller, inga filer
python scripts/diagram.py spec.json --out diagram.svg --out diagram.html
python scripts/diagram.py spec.json --out diagram.png --out diagram.pdf   # kräver matplotlib
python scripts/diagram.py spec.json --alt                      # skriv ut alt-texten
python scripts/diagram.py spec.json --out d.svg --strikt       # felkod om kontrollerna ger anmärkningar
```

SVG och HTML kräver bara Pythons standardbibliotek. Rendera alltid resultatet och titta på det innan du lämnar över, till exempel med en headless webbläsare:

```bash
chrome --headless=new --hide-scrollbars --window-size=1200,900 --screenshot=forhandsvisning.png file:///sökväg/diagram.html
```

Kontrollera att etiketter inte krockar, att verktygstipsen fungerar med tangentbordet (Tabb till diagrammet, piltangenter, Esc) och att datatabellen stämmer.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/diagram.py` i kodmiljön (utan nätverk). PNG och PDF ritas med matplotlib; HTML skrivs med standardbiblioteket och kan laddas ner och öppnas i webbläsaren. Titta på PNG-filen innan du lämnar över. Filerna finns bara under sessionen – be användaren ladda ner dem.
- **PowerPoint, Excel och Word:** se `references/office-och-m365.md`. Copilot i apparna kan inte köra skriptet; användaren infogar den färdiga PNG- eller SVG-bilden med alt-text och källa. Behövs ett redigerbart diagram hänvisar du till `presentationsdesign` eller `excel-rapport`.
:::

## Integritetskontroller

Skriptet kontrollerar automatiskt och skriver ut anmärkningarna:

- **Sankey:** inflöde = utflöde per mellannod (tolerans 0,5 %), inga negativa flöden.
- **Treemap:** delar summerar till angiven summa per grupp och totalt; negativa värden utesluts med varning.
- **Befolkningspyramid:** angivna andelar stämmer med antalen; andel räknas på hela befolkningen.
- **Vattenfall:** angivna delsummor och slutsumma stämmer med stegen; startar på noll.
- **Linje, solfjäder, scenarier:** intervallet innehåller värdet; prognos utan intervall varnas; utsnitt av axeln skrivs i bilden; scenarier utan antaganden varnas.
- **Alla:** källa saknas och färgpar som kan förväxlas vid nedsatt färgseende. Seriefärgerna justeras automatiskt till minst 3:1 kontrast mot bakgrunden.

Anmärkningar ska åtgärdas eller förklaras i fotnoten – inte döljas.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: rubriken stöds av data, källa och hämtdatum finns, enheten står i underrubriken eller axeln, integritetskontrollerna är utan oförklarade anmärkningar, etiketter krockar inte, saknade värden syns, osäkerhet visas när den finns, alt-texten säger budskapet.

## Mänsklig granskning

- Den som äger data bekräftar mått, år, definitioner och bearbetning (till exempel omräkning till andelar eller miljarder).
- En analytiker granskar budskapet och att diagramformen inte överdriver eller döljer skillnader – särskilt rubriker om förändring och rangordning, där små skillnader kan ligga inom felmarginalen.
- Prognoser och scenarier granskas av den som tagit fram dem: vad banden betyder och vilka antaganden som gäller.
- Innan ett diagram går till nämnd, fullmäktige eller publicering: kontrollera att källa, hämtdatum och fotnot om bandtyp eller intervalltyp finns. Frågar användaren om diagrammet kan användas direkt: svara med vilka av granskningarna i den här listan som återstår.
- Inför webbpublicering granskar tillgänglighetsansvarig alt-text, tangentbordsåtkomst och datatabell (`tillganglighetsgranskning`).

## Referensfiler

- `references/diagramtyper.md` – när varje diagramtyp passar, vanliga misstag och bättre alternativ. Läs vid steg 2.
- `references/specifikation.md` – alla fält i specifikationen per diagramtyp med exempel. Läs vid steg 4.
- `references/interaktivitet-och-tillganglighet.md` – HTML-funktioner, tangentbord, animering, färger, alt-text och datatabell. Läs när diagrammet ska till webben.
- `references/kvalitetskriterier.md` – checklista för integritet, design och tillgänglighet. Läs vid steg 6.
::: plattform m365
- `references/office-och-m365.md` – diagram i PowerPoint, Excel och Word och vad Copilot kan och inte kan. Läs när användaren arbetar i en Office-app.
:::
- `scripts/diagram.py` – kommandoradsverktyget; `scripts/dv_core.py`, `scripts/dv_render.py`, `scripts/dv_backends.py` – layout, diagramtyper och utdata; `scripts/skillverket_design.py` – gemensamma designuttryck, färger och kontrast.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

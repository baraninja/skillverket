# DAX-mönster för uppföljningsmått

Fördjupning för steg 3. Mönstren är de som `scripts/dax_bibliotek.py` genererar. Måtten skrivs i formatet för DAX-frågevyn: `DEFINE`, en `///`-beskrivning och `MEASURE 'Mått'[Namn] = …`, följt av en `EVALUATE`-fråga som provkör dem. I Power BI Desktop läggs de in i modellen med **Update model with changes** eller CodeLens ovanför varje mått (Microsoft Learn, DAX-frågevyn).

## Innehåll

1. Förutsättningar i modellen
2. Mönster
3. Status, färg och alt-text
4. Fallgropar
5. Formatsträngar och svenska tal

## 1. Förutsättningar i modellen

- En **måttabell** (i exemplen `Mått`) finns i modellen. Måtten kan också läggas i faktatabellen – ändra `matttabell` i specifikationen.
- En **datumtabell** med en rad per dag, utan luckor, markerad som datumtabell och kopplad till faktatabellernas datumkolumner. Tidsfunktionerna (SAMEPERIODLASTYEAR, DATEADD, DATESINPERIOD, DATESYTD) bygger på den.
- För **jämförelse med riket** finns jämförelsevärdena i modellen, till exempel Koladavärden med området riket (kod 0000) i en tabell kopplad till en områdesdimension.
- **Mål** finns i en måltabell eller anges som fast värde med källa.

## 2. Mönster

| Mönster | Uttryck (förenklat) | Används för |
|---|---|---|
| `summa`, `antal_rader`, `antal_unika`, `medel` | `SUM`, `COUNTROWS`, `DISTINCTCOUNT`, `AVERAGE` | Basmått. Gör alltid explicita mått i stället för att summera kolumner i visualen. |
| `andel` | `DIVIDE ( [Täljare], [Nämnare] )` | Andelar som kvot av summor. DIVIDE ger tomt (BLANK) vid nämnare noll eller tom. |
| `foregaende_ar`, `foregaende_manad` | `CALCULATE ( [Mått], SAMEPERIODLASTYEAR ( 'Datum'[Datum] ) )` respektive `DATEADD ( …, -1, MONTH )` | Jämförelseperiod |
| `forandring` | `VAR Nu … VAR Fore … IF ( båda finns, Nu - Fore )` | Skillnad. För andelar: procentenheter (`skala: 100`). |
| `forandring_procent` | `DIVIDE ( Nu - Fore, Fore )` | Relativ förändring av volymer. Använd inte på andelar. |
| `rullande_12` | `CALCULATE ( [Mått], DATESINPERIOD ( 'Datum'[Datum], MAX ( 'Datum'[Datum] ), -12, MONTH ) )` | Jämnar ut säsong. Summor. |
| `rullande_12_kvot` | `DIVIDE` av täljare och nämnare över samma 12 månader | Rullande andel – rätt sätt, inte medel av månadsandelar. |
| `ackumulerat_ar` | `CALCULATE ( [Mått], DATESYTD ( 'Datum'[Datum] ) )` | Hittills i år. Ange tredje argument till DATESYTD om räkenskapsåret inte är kalenderår. |
| `jamforelse` | `CALCULATE ( [Mått], REMOVEFILTERS ( 'Område' ), 'Område'[Områdeskod] = "0000" )` | Riket, länet eller en jämförelsegrupp oavsett valt område. |
| `skillnad` | `A - B` när båda finns | Skillnad mot riket eller avvikelse mot mål. |
| `mal` | `MAX ( 'Mål'[Målvärde] )` eller fast värde med källa | Mål. Skriptet vägrar fast värde utan `kalla`. |

Mönstren lämnar tomt (BLANK) när ett värde saknas, så att saknade uppgifter inte blir noll och inte räknas in i status.

## 3. Status, färg och alt-text

- **Status (`status`)** returnerar temafärgernas namn `good`, `neutral` eller `bad`. Med villkorsstyrd formatering och formatet **Fältvärde** (Field value) hämtar visualen färgen från temat, så färgerna följer med om temat byts (Microsoft Learn, rapportteman). Riktningen (`hog_ar_bra` eller `lag_ar_bra`) och toleransen ska vara beslutade – skriptet varnar om toleransen saknar källa.
- **Statustext (`statustext`)** ger symbol och ord ("▲ Bättre än målet"), så att status inte bara visas med färg.
- **Alt-text (`alttext`)** sätter ihop text och formaterade värden med `FORMAT ( värde, "0.0 %", "sv-SE" )`. Måttet används som villkorsstyrd alt-text på kortet. Alt-text får vara högst 250 tecken. FORMAT returnerar text och tomt värde ger tom sträng – därför `IF ( ISBLANK ( … ), "uppgift saknas", … )`.

## 4. Fallgropar

- **Medel av kvoter:** `AVERAGE` på en andelskolumn ger fel andel när enheterna är olika stora. Använd kvot av summor. Undantag: färdiga andelar från en extern källa (till exempel en brukarundersökning) med ett värde per område och år – skriv det i beskrivningen.
- **Luckor i datumtabellen** ger fel eller tomma tidsjämförelser.
- **Ofullständiga perioder:** rullande 12 och förändring mot föregående år blir missvisande om innevarande månad inte är komplett. Filtrera bort ofullständig månad eller visa senaste kompletta månad.
- **Bidirektionella relationer** och många-till-många ger oväntade resultat. Håll relationerna enkelriktade från dimension till fakta.
- **Avgränsare:** skriptet skriver kommatecken mellan argument. Om Power BI Desktop är inställt på avgränsare enligt nationella inställningar (semikolon) – ändra inställningen eller ersätt. Microsoft anger att DAX-redigeraren för radnivåsäkerhet alltid använder kommatecken.
- **USERELATIONSHIP** tillsammans med radnivåsäkerhet kan ge fel enligt Microsoft – undvik i modeller med RLS.

## 5. Formatsträngar och svenska tal

Formatsträngen sätts på måttet i modellen (Måttverktyg > Format eller anpassad formatsträng). Specifikationen dokumenterar den (`format`). Exempel: `#,0` (heltal), `0.0 %` (andel), `+0.0;-0.0;0.0` (förändring i procentenheter efter `skala: 100`). Punkt och komma i formatsträngen är platshållare – det tecken som visas styrs av modellens språk. Ställ in modellspråket på svenska för svensk tusentalsavgränsare och decimalkomma. Dynamiska formatsträngar behåller måttet numeriskt, till skillnad från FORMAT.

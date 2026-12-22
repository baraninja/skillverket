# Diagramtyper – när de passar och vanliga misstag

Börja alltid med budskapet. Om ett stapel- eller linjediagram räcker är det oftast bättre – avancerade former kräver mer av läsaren. Allmänt diagramval och granskning finns i skillen `statistikvisualisering`.

## Flöden och helheter

### Sankey (`sankey`)
**Passar:** hur en helhet fördelas i flera led – finansiering → verksamhet → delverksamhet, ärenden genom en process, flyttningar mellan regioner.
**Krav:** flödena är additiva och i samma enhet. Inflöde ska vara lika med utflöde i varje mellannod; annars finns en dold post (till exempel "Övrigt" eller interna poster) som ska redovisas.
**Misstag:** för många noder (över cirka 25) – slå ihop små poster; cykler (A → B → A) – kan inte ritas; att blanda brutto och netto utan förklaring.
**Alternativ:** staplat stapeldiagram eller tabell när det bara finns ett led.

### Treemap (`treemap`)
**Passar:** fördelning av en helhet på många delar i en eller två nivåer – kostnader per verksamhet, anställda per förvaltning.
**Krav:** alla delar positiva och additiva. Negativa poster (till exempel nettointäkter) kan inte visas som yta – redovisa dem i fotnoten.
**Misstag:** att jämföra två treemaps (ytor är svåra att jämföra), för små rutor utan etikett, att låta färgen betyda något annat än grupp.
**Alternativ:** sorterat liggande stapeldiagram när exakta jämförelser behövs.

### Vattenfall (`vattenfall`)
**Passar:** från ett värde till ett annat via poster – budgeterat till faktiskt resultat, befolkningsförändring (födda, döda, in- och utflyttning).
**Krav:** stegen summerar till slutvärdet. Axeln börjar på noll.
**Misstag:** att blanda flöden och nivåer, för många små steg (slå ihop till "Övrigt").

## Mönster i tabeller

### Värmekarta (`heatmap`)
**Passar:** mönster i två dimensioner – månad × år (säsong och trend), enhet × nyckeltal, ålder × år.
**Val:** sekventiell skala för värden med en riktning; divergerande (`skala: divergerande`, `mitt`) runt ett meningsfullt mittvärde (riket, noll, mål). 5–10 klasser. Visa värden i cellerna när de är få.
**Misstag:** regnbågsskalor, för många klasser, att färglägga absoluta tal när enheterna har olika storlek.

### Kalenderheatmap (`kalender`)
**Passar:** dagliga mönster under ett år – ärenden, besök, samtal, sjukfrånvaro. Veckodagsmönster och semesterperioder syns direkt.
**Misstag:** att tolka enstaka dagar – visa hellre veckomedel i en linje om trenden är budskapet.

## Struktur och fördelning

### Befolkningspyramid (`befolkningspyramid`)
**Passar:** åldersstruktur efter kön, jämförelse mellan år eller med en framskrivning (konturen visar jämförelseåret).
**Val:** `matt: andel` när befolkningar av olika storlek eller år jämförs (andel av hela befolkningen, båda könen); `antal` när storleken är budskapet. Lika breda åldersgrupper. Animerade bildrutor (`bildrutor`) visar en utveckling över många år i HTML.
**Misstag:** olika skalor på de två sidorna, andelar beräknade per kön (då ser könen lika stora ut), för smala klasser med små tal (röjanderisk i små områden – se `rojanderiskbedomning`).

### Svärmdiagram (`beeswarm`)
**Passar:** spridningen mellan många enheter (kommuner, skolor, enheter) och var några utvalda ligger. En punkt per enhet; median och referens (riket) markeras.
**Misstag:** att läsa in rangordning i små skillnader; att inte nämna att små enheter har större slumpvariation.

### Prickdiagram med osäkerhetsintervall (`intervall`)
**Passar:** skattningar från urval eller enkäter – nöjdhet, andelar – där osäkerheten avgör om skillnaderna är verkliga.
**Krav:** intervallens typ står i fotnoten (till exempel 95 % konfidensintervall, ± felmarginal).
**Misstag:** att visa skattningar som staplar utan intervall; att rangordna enheter vars intervall överlappar kraftigt.

## Utveckling och prognos

### Annoterat linjediagram (`linje`)
**Passar:** utveckling över tid med händelser som förklarar förloppet. Prognosdelen (`prognos_fran`) ritas streckad och bör ha intervall (`lo`, `hi`).
**Axel:** linjediagram behöver inte börja på noll, men skriptet skriver ut i bilden var axeln börjar när den inte gör det.
**Misstag:** för många annoteringar, annoteringar som tolkar orsak utan stöd.

### Solfjäderdiagram (`solfjader`)
**Passar:** prognoser med osäkerhet som växer över tid (Bank of Englands "fan chart"). Inre band = mer sannolikt, yttre = mindre sannolikt.
**Bandtyp:** `sannolikhet` när banden är beräknade sannolikhetsintervall; `scenario` när de spänner mellan alternativa antaganden (till exempel SCB:s alternativa framskrivningar) – då är de inte sannolikheter; `illustrativ` när de är bedömda. Skriptet skriver en not efter bandtyp.
**Misstag:** att läsa scenariospann som konfidensintervall; att visa en enda prognoslinje utan osäkerhet.

### Scenarier (`scenarier`)
**Passar:** alternativa framtider från olika antaganden – migration, fertilitet, kostnadsutveckling. Etiketterna visar skillnaden mot basscenariot.
**Krav:** antagandena beskrivs (`antaganden`). Scenarier är inte sannolikheter.

### Lutningsdiagram (`slope`)
**Passar:** förändring mellan två tidpunkter för en handfull enheter. Markera de enheter budskapet gäller; övriga blir grå.
**Misstag:** två tidpunkter som döljer svängningar däremellan – använd småmultiplar då.

### Småmultiplar (`smamultiplar`)
**Passar:** samma mått för många enheter över tid. Samma skala i alla paneler; referensserie (riket) i varje panel.
**Misstag:** olika skalor (döljer skillnader), för många paneler (över cirka 16).

### Rangdiagram (`bump`)
**Passar:** hur rangordningen ändras över tid. Ange vad rang 1 betyder (`rang1_betyder`).
**Misstag:** rangordning döljer storleken på skillnaderna – nära värden kan byta plats av slump. Visa värdena i verktygstips eller tabell.

## Animering

Animering passar för att visa en utveckling i HTML (till exempel en befolkningspyramid 2025–2070). Den ersätter aldrig en statisk version: tryck, PDF och PNG visar en bildruta, och HTML har reglage, uppspelningsknapp och datatabell. Animationen spelas bara när användaren startar den och respekterar inställningen för reducerad rörelse.

# Layoutprinciper för dokument

Layouten ska hjälpa läsaren att hitta, förstå och fatta beslut. Den ska inte imponera. Allt nedan gäller när organisationen saknar egen mall. En fastställd mall eller grafisk profil går alltid före.

## Hierarki

- **Tre rubriknivåer räcker** nästan alltid. Behövs en fjärde nivå är dokumentet för stort eller fel indelat.
- Rubriker ska kunna läsas som en sammanfattning: "Kostnaden ökade i fem av sex kommuner" säger mer än "Resultat".
- Numrerade rubriker (1, 1.1) passar i rapporter och underlag som någon hänvisar till. Onumrerade rubriker passar i korta PM och informationsmaterial.
- Avståndet före en rubrik är större än efter. Då hör rubriken ihop med texten den inleder.

## Typografi

- Brödtext 10,5–11,5 punkter, radavstånd 1,15–1,35 och 60–75 tecken per rad. Längre rader blir svårlästa. Det är därför marginalerna är breda.
- **Högst två typsnitt**, ett för rubriker och ett för brödtext. Sans-serif i brödtext läses bra på skärm, och serif i rubriker ger ett mer redaktionellt eller vetenskapligt uttryck.
- Vänsterställd text, aldrig marginaljusterad. Marginaljustering ger ojämna ordmellanrum som försvårar läsningen för personer med dyslexi.
- Kursiv används för enstaka ord och titlar, VERSALER bara i korta etiketter, och understrykning bara för länkar.
- Siffror i tabeller högerställs, med mellanslag som tusentalsavgränsare och decimalkomma: 12 345,6.

## Luft och rytm

- Avstånd skapas med formatmallarnas "avstånd före och efter", aldrig med tomma stycken. Tomma stycken läses upp av skärmläsare och förstör sidbrytningar.
- Rubrik 1 behöver inte börja på ny sida i korta dokument. Använd "Håll ihop med nästa" i stället för manuella sidbrytningar.
- En sida som bara innehåller löptext känns tung. Lägg en faktaruta, en tabell eller ett diagram ungefär var tredje sida där innehållet motiverar det – aldrig för dekorationens skull.

## Rutor

| Ruta | Används för | Inte för |
|---|---|---|
| Faktaruta | Definitioner, metod, "så har underlaget tagits fram", bakgrundsfakta | Slutsatser som läsaren måste se – de hör hemma i texten |
| Beslutsruta | Förslag till beslut, ordagranna att-satser | Bakgrund eller motivering |
| Nyckeltal | Två till fyra tal som bär budskapet, med etikett och källa | Fler än fyra tal (gör en tabell), eller tal utan jämförelse |
| Citat | En röst som belyser ett resultat, med angiven källa | Utfyllnad eller påhittade citat |

En ruta ska kunna läsas fristående. Den får inte bära information som bara finns där, om läsaren kan tänkas hoppa över den.

## Tabeller

- Tabellrubrik ovanför tabellen, källrad under. Rubriken säger vad, var, när och enhet: "Kostnad per hemtjänsttagare 2025, tusen kronor".
- En rubrikrad som upprepas vid sidbrytning. Inga sammanslagna eller delade celler och inga tomma rader eller kolumner för luft.
- Diskreta horisontella linjer eller tonade varannan rad, inte ett fullt rutnät. En summarad markeras med linje och fetstil.
- Saknade värden skrivs "..", och förklaringen står i källraden eller en not. Noll skrivs 0 bara när värdet verkligen är noll.

## Diagram i dokument

- Ett diagram per budskap. Figurtexten säger budskapet eller vad som visas, och källraden står direkt under.
- Diagrammet följer dokumentets typsnitt och färger. Rutnät och axlar är diskreta, och direkta etiketter är bättre än teckenförklaring.
- Lyft fram det som är viktigt med färg – en kategori i accentfärg, resten gråtonat – och säg samma sak i texten.
- Bredd högst textbredden och höjd 5–9 cm. Diagram som tar en hel sida i ett textdokument tappar läsaren.
- Alt-texten säger diagramtyp, budskap och de viktigaste värdena. Ett komplext diagram får dessutom en datatabell (`data_table`).
- Val av diagramtyp och regler för axlar och skalor: se `statistikvisualisering`.

## Visuellt beslutsunderlag

Ett visuellt beslutsunderlag gör det lätt för politiker och chefer att se vad som ska beslutas, varför och till vilket pris. Innehållet – alternativ, konsekvenser och rekommendation – tas fram med `beslutsunderlag`. Dokumentdesign ger det form:

1. **Första sidan:** titel, underrubrik som säger frågan, sammanfattning i tre till fem meningar, nyckeltal (två till tre) och beslutsrutan.
2. **Bakgrund** med ett diagram som visar varför frågan uppstått.
3. **Alternativ** i en jämförelsetabell med samma kriterier för alla alternativ. Rekommendationen markeras i texten, inte bara med färg.
4. **Bedömning, risker och konsekvenser** (barn, jämställdhet, ekonomi, miljö) som korta stycken eller punktlistor.
5. **Faktaruta** om underlaget: källor, datum och vilka som deltagit.

Undvik att visuellt "sälja" ett alternativ: lika stora staplar, samma färgsättning och samma detaljnivå för alla alternativ. Bara markeringen av det rekommenderade alternativet får skilja sig.

## Presentation till dokument

Ett bildspel är byggt för att visas med en talare. Ett dokument ska klara sig själv.

1. Gör varje bildrubrik till en mening som bär budskapet, och samla dem till sammanfattningen.
2. Skriv om punktlistor till stycken med fullständiga meningar. Behåll listor bara för verkliga uppräkningar.
3. Behåll de diagram som bär budskapet och rita om dem i dokumentets stil med figurtext och källrad. Ta bort dekorativa bilder och ikoner.
4. Hämta det talaren sa från anteckningarna, om sådana finns. Saknas de, markera luckorna i stället för att gissa.
5. Lägg till det som bildspelet saknar: källor, definitioner, metod och datum.

## Sidhuvud, sidfot och omslag

- Sidhuvudet anger organisation, dokumenttyp och diarienummer eller datum. Sidfoten anger titel och "Sida X av Y". Viktig information får inte bara stå i sidhuvud eller sidfot, eftersom skärmläsare ofta hoppar över dem.
- Omslaget anger dokumenttyp, titel, underrubrik och en uppgiftstabell (organisation, diarienummer, datum, version, kontakt). Logotyp placeras enligt organisationens profil – skillen lägger aldrig in en logotyp själv.

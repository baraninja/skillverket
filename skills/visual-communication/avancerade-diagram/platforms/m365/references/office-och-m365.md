# Avancerade diagram i Microsoft 365

## Var skriptet fungerar

| Yta | Vad som går | Hur |
|---|---|---|
| Copilot Chat, agenter, Cowork | Skriptet körs i kodmiljön | `python scripts/diagram.py spec.json --out diagram.png` (matplotlib) eller `.pdf`, `.html`. Ingen nätverksåtkomst – data måste finnas i filer eller i konversationen. Filerna ska laddas ner under sessionen |
| PowerPoint | Instruktioner | Copilot i PowerPoint kör inte skriptet. Infoga PNG-bilden, skriv alt-text och källa |
| Excel | Instruktioner | Copilot i Excel kan skapa och redigera vanliga diagram och pivottabeller, men inte sankey, solfjäder, svärm eller rangdiagram som native diagram |
| Word | Instruktioner | Infoga PNG eller SVG, lägg alt-text och källa i bildtexten |

## Diagramtyper i Office jämfört med skriptet

Excel och PowerPoint har inbyggda diagramtyper som delvis täcker samma behov. De är redigerbara av användaren, vilket ibland väger tyngre än det visuella.

| Behov | I Office | Med skriptet |
|---|---|---|
| Vattenfall | Inbyggt vattenfallsdiagram | `vattenfall` med kontroll av summor |
| Treemap | Inbyggt treemapdiagram | `treemap` med kontroll av summor och restpost |
| Värmekarta | Villkorsstyrd formatering (färgskala) i en tabell | `heatmap` med klassad skala och annoteringar |
| Befolkningspyramid | Liggande staplar med negativa värden för ena könet (kräver anpassat talformat) | `befolkningspyramid` med jämförelsekontur och kontroll av andelar |
| Osäkerhetsintervall | Felstaplar med anpassade värden | `intervall` med referens och markering |
| Sankey, svärm, rangdiagram, solfjäder, kalender | Saknas som standarddiagram | Skriptet |

Behöver användaren ett redigerbart diagram i PowerPoint eller Excel: hänvisa till `presentationsdesign` eller `excel-rapport`. Skriptets bild kan inte redigeras i Office.

## Infoga i PowerPoint och Word

1. Rendera PNG med `--skala 2` (skarp på skärm och projektor) eller SVG om mottagaren har en Office-version som hanterar SVG.
2. Infoga bilden i full bredd; låt rubriken i bilden ersätta bildens rubrik eller ta bort den ena.
3. Skriv alt-text: kör `python scripts/diagram.py spec.json --alt` och klistra in.
4. Lägg datatabellen i en bilaga eller i anteckningarna när mottagaren behöver exakta värden.

## Vad Copilot inte gör

- Copilot i PowerPoint, Excel och Word kör inte Python-skript i appen.
- Copilot hittar inte på data till ett diagram om skillen följs – saknas siffror ska användaren tillfrågas.
- Animeringar och interaktivitet finns bara i HTML-filen, inte i Office.

# Demografisk analys i Excel med Copilot

Copilot i Excel kan bygga tabeller, formler och diagram i arbetsboken. Den kör inte skillens Python-skript; det görs i Copilot Chat, en agent med kodtolk eller Cowork. Två arbetssätt:

## A. Skriptens Excelfil som utgångspunkt

1. Kör `scripts/framskrivning.py` (eller `komponenter.py`, `struktur.py`, `behov.py`) i Copilot Chat eller Cowork och ladda ner xlsx-filen.
2. Öppna den i Excel. Bladen Sammanfattning, Antaganden, Komponenter och Kontroller är färdiga tabeller.
3. Be Copilot i Excel om diagram eller sammanställningar av bladen, t.ex. "gör ett linjediagram av Totalt per år och scenario i bladet Åldersgrupper". Kontrollera att utfall och framskrivning hålls isär.

## B. En genomskinlig modell med formler

Be Copilot bygga modellen steg för steg i en ny arbetsbok, med ett blad per del:

| Blad | Innehåll |
|---|---|
| Startbefolkning | Ålder 0–100+ i rader, män och kvinnor i kolumner (från SCB) |
| Antaganden | Per ålder och kön: dödsrisk, utflyttningsrisk, utvandringsrisk, inflyttade per år, invandrade per år; fruktsamhetstal per ålder för kvinnor; andel pojkar |
| Scenario | Faktorer per år för fruktsamhet, dödlighet och flyttningar (1 = oförändrat) |
| Män / Kvinnor | År i kolumner, ålder i rader |
| Kontroll | Folkökning och komponenter per år; skillnaden ska vara 0 |

Formeln för ålder a ≥ 1 i år t (rad a, kolumn t), med kohorten från raden ovanför i föregående kolumn:

    = föregående_år_ålder_a−1 × (1 − dödsrisk(a)×dödlighetsfaktor − utflyttningsrisk(a)×faktor − utvandringsrisk(a)×faktor)
      + inflyttade(a)×faktor + invandrade(a)×faktor

Öppna klassen (100+) tar föregående års 99 och 100+. Födda = SUMPRODUKT(fruktsamhetstal; medelvärde av kvinnor föregående och detta år) × fruktsamhetsfaktor; nyfödda = födda × andel pojkar (respektive flickor) × (1 − risker för ålder 0) + inflyttade och invandrade 0-åringar.

Be Copilot lägga antagandena i namngivna celler, så att scenarier kan prövas genom att ändra en faktor. Kontrollera själv några celler – Copilot kan välja fel referens när formeln fylls ut. Jämför med skriptets resultat om båda finns.

## Vad Copilot i Excel inte ska göra
- Hitta på dödsrisker, fruktsamhetstal eller täckningsgrader – de hämtas från SCB och Kolada.
- Presentera resultatet som kommunens prognos.
- Fylla i saknade värden med noll.

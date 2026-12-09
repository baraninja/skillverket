---
name: demografisk-analys
description: Demografisk analys för kommuner och regioner – befolkningsstruktur och förändring (födda, döda, flyttningar, invandring), komponentuppdelning av folkökningen, demografisk försörjningskvot, åldersgruppernas utveckling, behovsberäkning för förskola, skola och äldreomsorg med täckningsgrader, en enkel och genomskinlig kohortkomponentframskrivning med synliga antaganden om överlevelse, fruktsamhet och flyttningar, scenarier och känslighetsanalys, jämförelse med SCB:s regionala framskrivning och riksframskrivning, samt granskning av andras befolkningsprognoser. Används när någon frågar varför befolkningen ökar eller minskar, hur många barn eller äldre det blir, vad demografin betyder för förskoleplatser, skolor eller äldreboenden, hur försörjningskvoten utvecklas, eller vill göra eller granska en befolkningsprognos. Har skript som skriver Excel, CSV och diagram. Skillens framskrivning är en analysmodell, inte en officiell prognos.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Demografisk analys

Hjälper dig att beskriva och förklara befolkningens utveckling i en kommun eller region, räkna fram vad den betyder för verksamheterna och göra en enkel framskrivning där varje antagande syns och kan ifrågasättas.

## När skillen passar – och inte

Passar:
- "Varför minskar vi?" – komponentuppdelning: födelseöverskott, inrikes och utrikes flyttnetto.
- Åldersstruktur, försörjningskvot, medelålder och åldersgruppernas utveckling över tid.
- Behovsberäkning: barn i förskola, elever, äldre med hemtjänst eller särskilt boende utifrån befolkning × täckningsgrad.
- En egen enkel kohortkomponentframskrivning med scenarier, eller jämförelse med SCB:s framskrivningar.
- Granskning av kommunens eller en konsults befolkningsprognos.

**Inte för:** allmän prognosmetodik för tidsserier, ärenden och kostnader eller utvärdering av träffsäkerhet i sig (`prognosmetodik`), statistiska tester och regressioner (`statistisk-analys`), bred kommunjämförelse över många verksamheter (`kommunanalys`), att hitta datakällor i allmänhet (`svenska-datakallor`), avancerade diagramtyper som befolkningspyramid och solfjäder (`avancerade-diagram`), kartor (`kartvisualisering`), kvalitativa framtidsscenarier (`scenarioanalys`) eller fördjupad äldreomsorgsanalys (`aldreomsorgsanalys`). Uppgifter om enskilda personer hanteras inte – demografi bygger på aggregerad statistik.

## Grundregler

1. **Utfall och framskrivning hålls isär.** Varje tal märks som utfall (registrerad statistik), framskrivning (följer av antaganden) eller prognos (bedömd mest sannolik). Blanda dem aldrig i samma serie utan markering, och ersätt framskrivna år med utfall när utfall finns.
2. **Inga siffror utan beräkning eller källa.** Folkmängd, risker, täckningsgrader och resultat kommer från användarens underlag, SCB, Kolada eller en körning i sessionen – annars skrivs de som platshållare. Gissa aldrig en täckningsgrad.
3. **Antagandena ska synas.** Redovisa dödlighet, fruktsamhet, flyttningar, skattningsår och scenarier i klartext och i en tabell. En framskrivning som inte kan förklaras är en svart låda – leverera den inte.
4. **Skillens modell är ingen officiell prognos.** Skriv det i rubrik, fotnot och tabell. Kommunens egen prognos och SCB:s framskrivningar har andra metoder och antaganden; skillnader ska förklaras, inte justeras bort.
5. **Små tal ger stor slump.** Under ungefär 10 000 invånare: poola flera år, låna åldersmönster från en referens (län eller riket), utjämna över åldrar och redovisa antal snarare än procent för små grupper.
6. **Osäkerhet redovisas alltid** – som namngivna scenarier eller känslighetsanalys – och växer med horisonten och med minskande befolkning.

## Arbetsgång

Skala efter frågan: "hur många 80-åringar blir vi?" kan besvaras med SCB:s framskrivning och ett stycke text; en lokalplan kräver hela kedjan.

1. **Klargör frågan.** Område (kommun, region, delområde), horisont, vilket beslut, vilka verksamheter och om det finns en befintlig prognos att utgå från eller granska.
2. **Hämta och granska data.** Folkmängd 31 december per ålder och kön, födda efter moderns ålder, döda och flyttningar per ålder och kön (SCB). Kontrollera balansekvationen, indelningsändringar, SCB:s röjandeskydd från 2025 och små tal. Tabeller och API-anrop: `references/datakallor.md`.
3. **Beskriv utvecklingen.** Komponentuppdelning per år och period, åldersstruktur, försörjningskvot och index per åldersgrupp. Jämför med riket och liknande kommuner.
4. **Framskriv vid behov.** Använd i första hand en befintlig prognos (kommunens) eller SCB:s regionala framskrivning. Gör en egen när antagandena behöver prövas. Skatta antagandena från flera år, välj metod efter befolkningens storlek och lägg upp scenarier. Metod: `references/metodik.md`.
5. **Räkna behov.** Målgrupp × täckningsgrad per verksamhet, med källa och år för täckningsgraden och minst ett alternativ. Fallgropar: `references/behovsprognos.md`.
6. **Pröva och jämför.** Balanskontroll, rimlighet (födda, döda och flyttnetto jämfört med historiken), jämförelse med SCB:s regionala framskrivning och index mot riksframskrivningen. Gå igenom `references/vanliga-fel.md`.
7. **Redovisa.** Använd `templates/antaganden-och-resultat.md`. Avrunda efter osäkerheten (hundratal för folkmängd, tiotal för behov i mindre kommuner).

## Metodval

| Situation | Metod |
|---|---|
| Förklara förändringen bakåt | Komponentuppdelning per år och period (balansekvationen) |
| Jämföra åldersstruktur mellan år eller kommuner | Andelar, index per åldersgrupp, försörjningskvot, pyramid |
| Kort horisont (1–3 år) för barn | Kohorter som redan är födda åldras; flyttningar avgör – ofta räcker en enkel kohortframflyttning |
| Kommun med 10 000+ invånare, horisont 5–15 år | Kohortkomponentmodell i ettårsklasser; egna flyttrisker, referensens dödlighet med SMR |
| Liten kommun eller delområde | Poola fem år eller fler, referensens dödlighet (SMR) och fruktsamhetsmönster, utjämnade flyttningar, femårsklasser vid behov, breda scenarier |
| Planerat bostadsbyggande | Extra inflyttning som scenario med ålderprofil från inflyttare – stäm av med samhällsbyggnad |
| Behov av platser | Målgrupp × täckningsgrad; alternativ täckningsgrad som känslighetsanalys |
| Granska en extern prognos | Jämför antaganden, startår, komponenter och träffsäkerhet för tidigare års prognoser |

## Skript

Skripten läser en JSON-specifikation och skriver xlsx, csv och png/pdf. Endast standardbiblioteket, openpyxl och matplotlib; inga nätverksanrop. Specifikationer och exempel: `references/skript.md`.

| Skript | Gör |
|---|---|
| `scripts/komponenter.py` | Komponentuppdelning per år och period, tal per 1 000, kontroll av balansekvationen och små tal; vattenfallsspecifikation |
| `scripts/struktur.py` | Åldersgrupper, index, medelålder, försörjningskvot (SCB:s definition), kontroll mot publicerade värden, varning när utfall och framskrivning blandas |
| `scripts/framskrivning.py` | Skattar antaganden ur underlag och framskriver i ett- eller femårsklasser med scenarier; jämförelser, balanskontroll och diagramspecifikationer |
| `scripts/behov.py` | Behov per verksamhet = målgrupp × täckningsgrad, med befolkningsscenarier som band och alternativa täckningsgrader |
| `scripts/demografi_karna.py` | Gemensam modell, skattning, mått och utdata (används av skripten ovan) |

::: plattform cli
### I CLI-miljöer

- Kör skripten från skillens mapp, till exempel `python scripts/framskrivning.py spec.json --out framskrivning.xlsx --out framskrivning.png --diagramspec ut/`.
- Hämta SCB-data med curl eller Python och spara dem i specifikationen med tabell-id och hämtdatum. Skripten själva hämtar inget.
- Titta alltid på diagrammet (läs PNG-filen) och öppna Excelfilen innan du lämnar över. Kontrollera att rubriken stämmer med siffrorna.
- För befolkningspyramid, solfjäder och scenariodiagram i SVG eller interaktiv HTML: kör specifikationerna från `--diagramspec` med `avancerade-diagram` (`python scripts/diagram.py befolkningspyramid.json --out pyramid.svg`).
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör skripten i kodmiljön (utan nätverk). Användaren laddar upp data från SCB:s statistikdatabas som CSV eller Excel; omvandla till specifikationen och kör. Filerna finns bara under sessionen – be användaren ladda ner dem.
- **Excel:** se `references/i-excel.md` för hur Copilot bygger en genomskinlig modell med formler, och hur skriptens xlsx används vidare.
- **PowerPoint och Word:** infoga färdiga diagram (PNG) med alt-text, källrad och markeringen att framskrivningen inte är en officiell prognos.
:::

## Utan verktyg

När skript inte kan köras levererar skillen ändå:
- Komponentuppdelning och försörjningskvot räknade för hand på de tal användaren gett (visa uträkningen), eller formler att klistra in i Excel.
- En komplett antagandetabell och scenarioplan enligt mallen, med de källor och tabeller som behövs.
- Färdig JSON-specifikation till skripten och diagramtexter (rubrik, alt-text, källa).
- Ingen framskriven folkmängd: en kohortkomponentmodell kräver beräkning per ålder och år. Säg det och ge i stället SCB:s regionala framskrivning eller kommunens prognos som utgångspunkt, eller modellen som Excelformler märkta "inte körda".

## Samverkan

- **Med andra skills:** `svenska-datakallor` för att hitta data, `datakvalitetsgranskning` före analys, `prognosmetodik` för träffsäkerhet och prognosdokumentation, `avancerade-diagram` och `statistikvisualisering` för diagram, `kartvisualisering` för kartor per kommun eller område, `aldreomsorgsanalys`, `kommunanalys` och `budgetanalys` för vad behovet betyder i verksamhet och ekonomi, `beslutsunderlag` och `tjansteskrivelse` för nämndunderlaget.
- **Med personer:** samhällsbyggnad (bostadsbyggande, planer), förskole- och skolplanerare (täckningsgrader, kapacitet, fristående huvudmän), äldreomsorgen (biståndsbedömning, utbud), ekonomi (resursfördelning) och kommunens statistiker eller den som gör den officiella befolkningsprognosen.

## Leverans

1. Frågan, området och horisonten – och vilken typ av resultat (beskrivning, framskrivning, prognos).
2. Utvecklingen hittills: komponenter, åldersstruktur, försörjningskvot – med källa och år.
3. Antaganden i en tabell, scenarier med namn och innebörd.
4. Resultat per åldersgrupp och verksamhet, avrundat, med scenarierna som intervall.
5. Jämförelse med SCB:s och kommunens framskrivningar och förklaring av skillnader.
6. Begränsningar, osäkerhet och vad som bör följas upp.
7. Bilagor: Excelfil med antaganden, per ålder, komponenter och kontroller; diagram med alt-text.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: balanskontroll = 0 i modellen, rest i underlaget förklarad, utfall och framskrivning märkta, antagandena skattade på flera år, små tal hanterade, källa och hämtdatum på varje tal, rubrikerna stämmer med siffrorna.

## Mänsklig granskning

- Kommunens statistiker eller demograf granskar antaganden och resultat innan de används i lokalplanering eller budget.
- Samhällsbyggnad stämmer av bostadsbyggande och flyttantaganden; verksamheterna stämmer av täckningsgrader och kapacitet.
- Beslutsfattare informeras om att resultatet är en framskrivning med scenarier, inte ett säkert besked.

## Referensfiler

- `references/metodik.md` – balansekvationen, mått, kohortkomponentmodellen steg för steg, skattning, små tal, scenarier och osäkerhet. Läs vid steg 3–6.
- `references/datakallor.md` – SCB-tabeller, API-anrop, definitioner, röjandeskydd från 2025, SCB:s framskrivningar och Kolada-nyckeltal för täckningsgrader. Läs vid steg 2.
- `references/behovsprognos.md` – målgrupper, täckningsgrader och fallgropar per verksamhet. Läs vid steg 5.
- `references/vanliga-fel.md` – blanda prognos och utfall, små kommuner, ändrade indelningar och andra fel. Läs vid steg 6 och vid granskning.
- `references/skript.md` – specifikationer, kommandon och utdata för skripten. Läs innan skripten körs.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/antaganden-och-resultat.md` – mall för redovisning av antaganden, scenarier och resultat.
- `references/kallor.md` – metodkällor.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

::: plattform m365
- `references/i-excel.md` – modellen med formler i Excel och vad Copilot i Excel kan göra. Läs när användaren arbetar i Excel.
:::

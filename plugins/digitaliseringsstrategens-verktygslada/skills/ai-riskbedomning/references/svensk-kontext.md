# Svensk kontext för AI-riskbedömning

Kontrollerad 2026-12-08. Orientering, inte rättslig bedömning. Kontrollera aktuell lydelse innan något används i ett beslutsunderlag.

## Dataskydd

- **Dataskyddsförordningen (EU) 2016/679 och lagen (2018:218)** gäller vid all behandling av personuppgifter i AI-system – även i prompter, loggar och testdata.
- **Konsekvensbedömning (art. 35):** ny teknik i kombination med t.ex. känsliga uppgifter, sårbara personer eller storskalig behandling kräver ofta DPIA. IMY har en förteckning över när DPIA alltid krävs. Arbetsgång: `konsekvensbedomning-dataskydd`. AI-förordningens FRIA (art. 27) kan bygga vidare på DPIA:n.
- **Automatiserat beslutsfattande (art. 22):** beslut som enbart grundas på automatiserad behandling och har rättsliga följder eller på liknande sätt betydande påverkan kräver särskilt stöd och skyddsåtgärder.
- **IMY** har gett ut *GDPR vid användning av generativ AI* (februari 2025) och löpande vägledning om AI och dataskydd. IMY har en roll i tillsynen över delar av AI-förordningen; den nationella myndighetsstrukturen bör kontrolleras på imy.se och regeringen.se.

## Offentlighet och sekretess

- **Utlämnande till leverantör:** att lämna sekretessbelagda uppgifter till en extern AI-tjänst kräver stöd i offentlighets- och sekretesslagen (2009:400). 10 kap. 2 a § OSL (sedan 1 juli 2023) möjliggör utlämnande till privata tjänsteleverantörer för teknisk bearbetning eller lagring under vissa förutsättningar. Om bestämmelsen räcker för en viss AI-tjänst, och vad som gäller vid tredjelandsöverföring, ska jurist bedöma.
- **Allmänna handlingar:** prompter, svar och loggar kan vara allmänna handlingar och ska hanteras enligt informationshanteringsplan och arkivregler.

## Förvaltningsrätt och kommunalrätt

- **Förvaltningslagen (2017:900):** ett beslut kan fattas automatiserat (28 §); beslut som kan antas påverka någons situation på ett inte obetydligt sätt ska motiveras (32 §); ärenden ska utredas i den omfattning som beskaffenheten kräver (23 §). AI-stöd får inte göra motiveringen obegriplig.
- **Kommunallagen (2017:725):** en nämnd får delegera beslutanderätt till en automatiserad beslutsfunktion (6 kap. 37 §), men inte i vissa ärenden (6 kap. 38 §). Se `automatiseringsanalys` för detaljer.
- **Objektivitet och likabehandling** (1 kap. 9 § regeringsformen) och **diskrimineringslagen (2008:567)** gäller oavsett teknik.

## Svenska vägledningar

| Aktör | Underlag |
|---|---|
| Digg och IMY | *Riktlinjer för generativ AI inom offentlig förvaltning* (januari 2025, icke bindande): styrning, riskbedömning, dataskydd, informationssäkerhet, kompetens, upphandling. Digg och PTS slås samman till Digitaliseringsmyndigheten 2027-01-01 – webbadresser kan ändras |
| IMY | GDPR och AI; GDPR vid användning av generativ AI |
| Upphandlingsmyndigheten | Stöd för upphandling av AI och it |
| eSam | Rättsliga vägledningar om molntjänster och utkontraktering |
| SKR | Stöd till kommuner och regioner om AI |

## Arbetsrätt och arbetsmiljö

Införande av AI som förändrar arbetssätt kräver normalt förhandling enligt 11 § MBL före beslut och en riskbedömning enligt AFS 2023:1 vid ändringar i verksamheten. AI-förordningen kräver dessutom information till arbetstagarrepresentanter före användning av högrisksystem på arbetsplatsen (art. 26.7).

## Upphandling

Riskbedömningen bör göras innan förfrågningsunderlaget är klart, så att kraven kan ställas: dokumentation enligt AI-förordningen, dataanvändning och lokalisering, loggar, testmiljö, information om modellbyten, exit och dataportabilitet. Se `kravspecifikation` och `upphandlingsforberedelse`.

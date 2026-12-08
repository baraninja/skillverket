# Svensk kontext för beslutsunderlag

Lagrum kontrollerade mot riksdagen.se 2026-12-08. Lagar ändras – kontrollera aktuell lydelse innan du hänvisar till en paragraf i ett skarpt underlag.

## Innehåll

1. Kommun och region – kommunallagen (2017:725)
2. Statlig myndighet
3. Saklighet, opartiskhet och god förvaltning
4. Lagkrav som ofta ska belysas i underlaget
5. Offentlighet och dokumentation
6. Begrepp

## 1. Kommun och region – kommunallagen (2017:725)

Kommunallagen gäller både kommuner och regioner. Begreppen är desamma: fullmäktige, styrelse (kommunstyrelse/regionstyrelse), nämnder.

### Beredning
- **5 kap. 26 §:** ett ärende som ska avgöras av fullmäktige ska först ha beretts av en nämnd vars verksamhetsområde ärendet berör, eller av en fullmäktigeberedning.
- **5 kap. 27–28 §§:** berörd nämnd ska få yttra sig om bara en fullmäktigeberedning har berett ärendet; styrelsen ska alltid få yttra sig över ärenden som beretts av någon annan och lämnar förslag till beslut om ingen annan har gjort det.
- **6 kap. 4 §:** nämnderna bereder fullmäktiges ärenden och ser till att besluten verkställs. **6 kap. 13 §:** styrelsen bereder eller yttrar sig i ärenden som ska handläggas av fullmäktige.
- I praktiken bereds ärenden av förvaltningen (tjänstepersoner) som skriver tjänsteskrivelse/tjänsteutlåtande, ofta via ett arbetsutskott eller presidium. Det är **etablerad praxis**, inte en uttrycklig lagregel; utskott kan enligt **6 kap. 41 §** få i uppdrag att bereda ärenden.

### Delegation
- **6 kap. 37 §:** en nämnd får delegera beslutanderätt till presidium, utskott, ledamot eller ersättare, eller till anställd enligt **7 kap. 5–8 §§**.
- **6 kap. 38 §:** vissa ärenden får inte delegeras, bland annat ärenden som avser verksamhetens mål, inriktning, omfattning eller kvalitet, framställningar och yttranden till fullmäktige, yttranden med anledning av att nämndens beslut överklagats, ärenden av principiell beskaffenhet eller annars av större vikt, och vissa ärenden enligt speciallag.
- **6 kap. 39 §:** ordföranden (eller annan utsedd ledamot) får besluta i ärenden som är så brådskande att nämndens avgörande inte kan avvaktas. Sådana beslut anmäls vid nästa sammanträde (6 kap. 40 §).
- **7 kap. 6 §:** förvaltningschef kan vidaredelegera om nämnden har medgett det.
- Konsekvens för underlaget: kontrollera i **delegationsordningen** om ärendet ska beslutas av nämnden eller av en delegat. Ett tjänsteskrivelseformat används för nämndbeslut; delegationsbeslut dokumenteras och anmäls enligt nämndens ordning. Skilj delegationsbeslut från **ren verkställighet** (beslut utan självständigt bedömningsutrymme), som inte är delegation.

### Ekonomi
- **11 kap. 1 §:** kommuner och regioner ska ha en god ekonomisk hushållning. **11 kap. 5 §:** budgeten ska upprättas så att intäkterna överstiger kostnaderna (med undantag).
- Underlaget ska därför alltid visa finansiering: inom ram (vad trängs undan?), omprioritering, begäran om utökad ram hos fullmäktige, statsbidrag (tidsbegränsat?), taxor och avgifter.

### Laglighetsprövning
Beslut kan överklagas genom laglighetsprövning (13 kap.), bland annat om beslutet inte har tillkommit i laga ordning eller om organet har överskridit sina befogenheter. Ett bristfälligt berett ärende är en risk.

### Förvaltningslagen i kommun och region
Förvaltningslagen (2017:900) gäller också kommunala myndigheter, men för beslut som kan överklagas genom laglighetsprövning undantas flera bestämmelser (2 §). Principerna om god förvaltning i **5 §** (legalitet, objektivitet, proportionalitet) gäller generellt.

## 2. Statlig myndighet

- **Myndighetsförordningen (2007:515)**: myndighetens ledning (myndighetschef, styrelse eller nämnd beroende på ledningsform, 2 §) ansvarar inför regeringen för verksamheten (3 §). Frågor av principiell eller större vikt beslutas av ledningen (4 §).
- **20 § myndighetsförordningen:** ärenden avgörs efter **föredragning**, med möjlighet att i arbetsordning undanta ärenden.
- **21 § myndighetsförordningen** och **31 § förvaltningslagen:** för varje beslut ska det finnas en handling som visar datum, innehåll, vem som beslutat, vem som föredragit och vem som deltagit i den slutliga handläggningen utan att besluta.
- **30 § förvaltningslagen:** den som deltar i den slutliga handläggningen utan att besluta har rätt att få avvikande mening antecknad.
- Konsekvens: en statlig **beslutspromemoria** innehåller förslag till beslut, föredragande och bakgrund; beslutet dokumenteras separat. Mall i `templates/beslutspromemoria.md`.
- När underlaget gäller förslag till föreskrifter eller förslag till lag eller förordning gäller förordningen (2024:183) om konsekvensutredningar – se skillen `konsekvensanalys`.

## 3. Saklighet, opartiskhet och god förvaltning

- **1 kap. 9 § regeringsformen:** domstolar, förvaltningsmyndigheter och andra som fullgör offentliga förvaltningsuppgifter ska beakta allas likhet inför lagen samt iaktta saklighet och opartiskhet.
- **5 § förvaltningslagen:** myndigheten ska vara saklig och opartisk i sin verksamhet.
- För tjänstepersoner betyder det att förslaget ska bygga på sakliga skäl, att alternativen redovisas rättvist och att underlaget inte anpassas efter förväntad politisk majoritet. Förtroendevalda gör de politiska avvägningarna.

## 4. Lagkrav som ofta ska belysas i underlaget

| Krav | Källa | När |
|---|---|---|
| Barnets bästa ska beaktas vid alla åtgärder som rör barn | Barnkonventionen (art. 3), lag i Sverige genom lag (2018:1197) sedan 2020-01-01 | När beslutet direkt eller indirekt berör barn. Fördjupning: `barnkonsekvensanalys`. |
| Jämställdhetsintegrering | Regeringens strategi; många kommuner och regioner har egna krav | Om beslutet påverkar kvinnor och män, flickor och pojkar olika. Fördjupning: `jamstalldhetsanalys`. |
| Samverkan och förhandling | Lag (1976:580) om medbestämmande i arbetslivet (MBL), 11 och 19 §§ | Vid viktigare förändringar för arbetstagare – förhandling ska ske innan beslut. |
| Arbetsmiljö vid förändring | AFS 2023:1 (riskbedömning när ändringar planeras) | Vid organisationsförändringar. Fördjupning: `arbetsmiljoanalys`. |
| Dataskydd | GDPR, dataskyddslagen (2018:218) | Vid ny behandling av personuppgifter – DPIA kan krävas, se `konsekvensbedomning-dataskydd`. |
| Klarspråk | 11 § språklagen (2009:600): språket i offentlig verksamhet ska vara vårdat, enkelt och begripligt | Alltid. |
| Finansieringsprincipen | Riksdagsbeslut, tillämpad sedan 1993; inte lagfäst | Vid nya statliga krav på kommuner/regioner – påverkar finansieringsresonemanget. |

## 5. Offentlighet och dokumentation

- Tjänsteskrivelser och promemorior blir allmänna handlingar enligt tryckfrihetsförordningen när de är upprättade (t.ex. expedierade eller när ärendet slutbehandlats). Skriv med det i åtanke.
- Personuppgifter i underlag ska begränsas till det nödvändiga. Sekretessbelagda uppgifter (OSL (2009:400)) läggs i separat bilaga med sekretessmarkering, efter prövning av ansvarig.
- AI-genererade utkast kan också bli allmänna handlingar beroende på hur de hanteras – följ organisationens riktlinjer.

## 6. Begrepp

| Begrepp | Betydelse |
|---|---|
| Tjänsteskrivelse / tjänsteutlåtande | Förvaltningens skriftliga underlag med förslag till beslut. Benämningen varierar mellan organisationer. |
| Beslutssats / att-sats | Den formulering som beslutsorganet tar ställning till. |
| Yrkande | Förtroendevalds förslag på sammanträdet (bifall, avslag, ändring, tillägg). |
| Återremiss | Ärendet skickas tillbaka för ytterligare beredning. |
| Bordläggning | Ärendet skjuts upp till ett senare sammanträde. |
| Omedelbar justering | Paragrafen justeras direkt så att beslutet kan verkställas snabbare. |
| Beslutspromemoria / föredragnings-PM | Statlig motsvarighet till tjänsteskrivelse. |
| Nollalternativ | Jämförelsealternativet: fortsatt utveckling utan det föreslagna beslutet. |

# Svensk kontext: typiska användningsfall, röda flaggor och ramar

Kontrollerad 2026-12-08. Orientering, inte rättslig bedömning.

## Innehåll

1. Typiska användningsfall i offentlig sektor
2. Röda flaggor
3. Rättsliga ramar att pröva
4. Vägledningar och aktörer

## 1. Typiska användningsfall i offentlig sektor

| Användningsfall | Möjlig nytta | Vanliga fallgropar | Preliminär triage |
|---|---|---|---|
| **Registratur:** förslag på ärendetyp, diarieplan och handläggare för inkommande handlingar | Snabbare fördelning, färre felregistreringar | Registrering är rättsligt reglerad (5 kap. OSL om registrering); sekretessmarkering får inte bli fel; handlingar innehåller ofta personuppgifter och sekretess; klassificering ofta möjlig med enklare regler | Förhöjd |
| **Klarspråk:** förslag på omformuleringar av brev, beslut och webbtexter | Begripligare texter (språklagen 11 §), stöd till skribenter | Innehållet kan förändras i sak; juridiska formuleringar kan bli felaktiga; personuppgifter i beslutstexter | Låg om människan granskar och inga personuppgifter matas in; förhöjd annars |
| **Sammanfattning av remissvar** | Snabbare sammanställning, bättre överblick | Minoritetssynpunkter och nyanser försvinner; felaktig tillskrivning av ståndpunkter; remissvar är allmänna handlingar men kan innehålla personuppgifter från privatpersoner | Låg–förhöjd; kräver kontroll mot originalen (se `remissammanstallning`) |
| **Kundtjänst och kontaktcenter:** chattbot eller svarsförslag till handläggare | Kortare väntetid, svar dygnet runt | Felaktiga besked om rättigheter; invånare lämnar personuppgifter i chatten; transparenskrav; tillgänglighet och flerspråkighet; vem bär ansvaret för svaret | Förhöjd; hög om svaren rör enskildas rättigheter |
| **Mötesanteckningar och protokollsutkast** | Mindre administrativ tid | Inspelning av möten, samtycke och sekretess; protokoll är allmänna handlingar | Låg–förhöjd |
| **Beslutsstöd i handläggning** (t.ex. bistånd, tillstånd) | Enhetligare bedömningar | Myndighetsutövning, motivering, automationsbias, möjlig högrisk enligt AI-förordningen | Hög |
| **Kodstöd och it-förvaltning** | Snabbare utveckling | Säkerhetsbrister i genererad kod, licensfrågor | Låg–förhöjd |

## 2. Röda flaggor

Användningsfall med någon av dessa signaler ska inte gå till pilot utan fördjupad bedömning (`ai-riskbedomning`) och juridisk prövning:

- **Myndighetsutövning mot enskild** – beslut om förmåner, skyldigheter, tillstånd, sanktioner, eller underlag som i praktiken styr sådana beslut.
- **Automatiserade beslut** – om systemet i praktiken avgör ärendet. Enligt 28 § förvaltningslagen (2017:900) kan ett beslut fattas automatiserat, men det kräver att beslutet i övrigt uppfyller förvaltningsrättens krav, bl.a. motivering (32 §). För kommuner och regioner gäller dessutom att en nämnd får delegera beslutanderätt till en automatiserad beslutsfunktion (6 kap. 37 § kommunallagen), men inte i vissa ärenden (6 kap. 38 §). Artikel 22 i dataskyddsförordningen ställer krav vid beslut som enbart grundas på automatiserad behandling. Se `automatiseringsanalys`.
- **Känsliga personuppgifter** (hälsa, etnicitet, religion m.fl.), uppgifter om lagöverträdelser eller personnummer i stor skala.
- **Sekretessbelagda uppgifter** som ska lämnas till en extern leverantör.
- **Barn och personer i utsatta situationer.**
- **Rekrytering, bedömning av anställda, utbildningsbedömning, tillgång till förmåner** – områden i bilaga III till AI-förordningen.
- **Ingen kan förklara hur fel upptäcks.**
- **Nyttan bygger enbart på leverantörens påståenden.**

## 3. Rättsliga ramar att pröva

| Fråga | Regelverk | Vem prövar |
|---|---|---|
| Rättslig grund, ändamål, DPIA | Dataskyddsförordningen, lagen (2018:218) | Dataskyddsombud, jurist |
| Utlämnande till leverantör | OSL (2009:400), bl.a. 10 kap. 2 a § | Jurist |
| Automatiserat beslut, motivering | Förvaltningslagen 28 och 32 §§; kommunallagen 6 kap. 37–38 §§ | Jurist |
| Klassning, AI-kunnighet, transparens | AI-förordningen (EU) 2024/1689 ändrad genom (EU) 2026/1744 | Jurist, med `ai-riskbedomning` |
| Upphandling | LOU (2016:1145) | Upphandlare |
| Förändrade arbetssätt | MBL 11 §, AFS 2023:1 | HR, chef, fackliga företrädare |
| Allmänna handlingar, arkiv | TF 2 kap., arkivlagen | Arkivarie, registrator |

## 4. Vägledningar och aktörer

- **Digg och IMY:** *Riktlinjer för generativ AI inom offentlig förvaltning* (januari 2025, icke bindande). Digg och PTS slås samman till Digitaliseringsmyndigheten 2027-01-01; webbadresser kan ändras.
- **Digg:** *Vägledning i nyttorealisering* (version 3.0) för nyttohypoteser och uppföljning.
- **IMY:** vägledning om GDPR och AI, och om generativ AI.
- **UK AI Playbook (2025):** brittiska regeringens principer, bl.a. att förstå vad AI kan och inte kan och att välja rätt verktyg för uppgiften – användbar som internationell jämförelse.
- **SKR, eSam, Upphandlingsmyndigheten:** stöd om AI, molntjänster och upphandling.

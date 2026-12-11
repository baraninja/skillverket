---
name: konsekvensbedomning-dataskydd
description: Stöd för konsekvensbedömning avseende dataskydd (DPIA) enligt artikel 35 i dataskyddsförordningen – bedömer om en konsekvensbedömning krävs (IMY:s förteckning och EDPB:s kriterier), beskriver behandlingen systematiskt, prövar rättslig grund, nödvändighet och proportionalitet, identifierar risker för de registrerades rättigheter och friheter, föreslår åtgärder och förbereder samråd med dataskyddsombud och eventuellt förhandssamråd med IMY. Används när någon ska "göra en DPIA", "konsekvensbedömning enligt GDPR", undrar om en DPIA krävs för ett nytt system, en AI-tjänst, kameraövervakning eller ett utvecklingsprojekt i kommun, region eller myndighet. Stödjer processen – den personuppgiftsansvariga gör bedömningen och fattar beslut.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Konsekvensbedömning avseende dataskydd (DPIA)

Hjälper dig att genomföra och dokumentera en konsekvensbedömning enligt artikel 35 GDPR – strukturerat, spårbart och med offentlig sektors särskilda rättsliga förutsättningar.

## Avgränsning (högriskskill)

Skillen **stödjer processen**. Den **personuppgiftsansvariga** (nämnden, myndigheten) gör bedömningen och fattar beslut om behandlingen ska genomföras; **dataskyddsombudet** ska ge råd (artikel 35.2). Ett AI-utkast är aldrig en färdig konsekvensbedömning. Skriv aldrig att risker är "acceptabla" eller att behandlingen "är laglig" som slutsats – formulera som förslag till bedömning som ska prövas.

## När skillen passar

- Tröskelbedömning: krävs en konsekvensbedömning?
- Genomförande och dokumentation av en DPIA för ett system, en e-tjänst, en AI-tillämpning, kameraövervakning, forskning eller uppföljning med personuppgifter.
- Översyn av en befintlig DPIA när behandlingen ändras.

**Inte för:** generell granskning av efterlevnad (`dataskyddsgranskning`), konsekvensbedömning av grundläggande rättigheter för AI-system enligt AI-förordningen (`ai-konsekvensbedomning`), informationsklassning (`informationsklassning`), sekretessprövning (`offentlighet-sekretess`), kravställning i upphandling (`kravspecifikation`), anmälan av personuppgiftsincidenter eller rättslig rådgivning i enskilda tvister.

## Grundregler

1. **Använd inte verkliga personuppgifter.** Bedömningen handlar om behandlingen, inte om enskilda. Be användaren beskriva kategorier av uppgifter och registrerade – aldrig att klistra in register, ärenden eller personnummer. Om sådana uppgifter ändå finns i underlaget: använd dem inte, påpeka det och föreslå avidentifiering.
2. **Risk för de registrerade, inte för organisationen.** Bedömningen avser risker för fysiska personers rättigheter och friheter – integritet, men också t.ex. diskriminering, ekonomisk skada, förlorad kontroll, hinder att utöva rättigheter. Verksamhetsrisker hör hemma i `riskanalys`.
3. **Rättslig grund i offentlig sektor** är normalt artikel 6.1 c (rättslig förpliktelse) eller 6.1 e (allmänt intresse/myndighetsutövning) med stöd i svensk rätt (2 kap. 1–2 §§ dataskyddslagen). Samtycke passar sällan i myndighetsrelationer. Känsliga uppgifter kräver undantag enligt artikel 9 (se 3 kap. dataskyddslagen och registerlagar).
4. **Skilj rättsliga krav, IMY:s och EDPB:s vägledning och egna förslag.**
5. **Ingen falsk precision.** Bedöm sannolikhet och allvarlighet kvalitativt med motivering; inga poäng som ser exakta ut utan underlag.

## Arbetsgång

Skala: **snabb** – tröskelbedömning med motivering. **Standard** – DPIA enligt mallen för en avgränsad behandling. **Fördjupad** – flera behandlingar, AI, känsliga uppgifter i stor skala, med åtgärdsplan och underlag för förhandssamråd.

### 1. Tröskelbedömning – krävs en DPIA?
Pröva mot (a) artikel 35.3 (systematisk och omfattande bedömning med automatiserat beslutsfattande, behandling i stor omfattning av känsliga uppgifter eller uppgifter om lagöverträdelser, systematisk övervakning av allmän plats i stor omfattning), (b) IMY:s förteckning och (c) EDPB:s nio kriterier, som IMY:s förteckning bygger på:
1. utvärdering eller poängsättning, inklusive profilering
2. automatiserat beslutsfattande med rättslig eller liknande betydande effekt
3. systematisk övervakning
4. känsliga uppgifter eller uppgifter av mycket personlig karaktär
5. behandling i stor omfattning
6. matchning eller sammanförande av datamängder
7. sårbara registrerade (t.ex. barn, patienter, anställda)
8. innovativ användning eller ny teknik
9. behandling som hindrar registrerade att utöva en rättighet eller använda en tjänst.

Huvudregeln är att två eller fler uppfyllda kriterier innebär att en DPIA krävs, men ibland räcker ett. Förteckningen är inte uttömmande. Gå igenom kriterierna ett och ett med motivering, och dokumentera även beslutet att *inte* göra en DPIA. Kan du inte hämta IMY:s aktuella förteckning i sessionen: säg det, beskriv innehållet ovan som din kunskap och visa hur användaren kontrollerar aktuell version på imy.se. Detaljer i `references/metodik.md` avsnitt 1.

### 2. Systematisk beskrivning
Ändamål, rättslig grund, kategorier av registrerade och uppgifter, källor, mottagare (inklusive personuppgiftsbiträden och underbiträden), överföring till tredjeland, lagringstid och gallring, system och informationsflöden, teknik (inklusive AI). Använd `templates/dpia-mall.md`.

### 3. Nödvändighet och proportionalitet
Pröva: tydligt och berättigat ändamål, rättslig grund med svensk rättslig förankring, dataminimering, korrekthet, lagringsminimering, information till de registrerade, hur rättigheterna kan utövas, biträdesavtal, tredjelandsöverföring. Finns mindre integritetskänsliga sätt att nå ändamålet?

### 4. Riskbedömning
Identifiera risker utifrån de registrerades perspektiv: obehörig åtkomst, oavsiktlig förlust, felaktiga uppgifter som leder till felaktiga beslut, ändamålsglidning, profilering och diskriminering, bristande transparens, sekretessbrott, nedkylningseffekter. Bedöm sannolikhet och allvarlighet med motivering. Se `references/metodik.md` avsnitt 3.

### 5. Åtgärder och kvarstående risk
Föreslå tekniska och organisatoriska åtgärder per risk, ansvar och tidpunkt, och bedöm kvarstående risk. Om hög risk kvarstår efter åtgärder ska den personuppgiftsansvariga begära **förhandssamråd med IMY** innan behandlingen påbörjas (artikel 36).

### 6. Samråd och beslut
Dokumentera dataskyddsombudets råd och hur de hanterats; överväg att inhämta synpunkter från de registrerade eller deras företrädare (artikel 35.9). Beslut om behandlingen fattas av den personuppgiftsansvariga. Planera översyn vid förändringar.

## Särskilt om AI

AI-tillämpningar uppfyller ofta kriteriet ny teknik och kan innebära profilering, automatiserade beslut (artikel 22) och svårförklarade resultat. Pröva: vilka personuppgifter som skickas till modellen, om leverantören använder dem för träning, var behandlingen sker, risk för felaktiga eller diskriminerande utfall, mänsklig kontroll, loggning och hur den enskilde informeras. **Samordning med AI-förordningen:** för högrisksystem ska tillhandahållaren (deployer) använda leverantörens information för att fullgöra sin DPIA (artikel 26.9). Offentliga organ som använder vissa högrisksystem ska också göra en konsekvensbedömning avseende grundläggande rättigheter (artikel 27), som kan samordnas med DPIA:n – gemensam faktabas, separata beslut. Ange tidpunkterna efter AI-omnibusen (EU) 2026/1744: högriskkraven för fristående system i bilaga III gäller från den 2 december 2027 och för högrisksystem i produkter (bilaga I) från den 2 augusti 2028 – kontrollera att inget ändrats. Hänvisa till `ai-konsekvensbedomning` för artikel 27-bedömningen. Se `references/svensk-kontext.md`.

## Leverans

Ett utkast till konsekvensbedömning enligt mallen, tydligt märkt **"Utkast – underlag för personuppgiftsansvarigs bedömning"**, med: tröskelbedömning, beskrivning, nödvändighet och proportionalitet, risktabell, åtgärdsplan, kvarstående risk, frågor till dataskyddsombudet och öppna punkter. Vid snabb fråga: kort tröskelbedömning med vilka kriterier som är uppfyllda och varför.

## Kvalitetskontroll

`references/kvalitetskriterier.md`. Minst: ändamål och rättslig grund är konkreta, alla kategorier av känsliga uppgifter är identifierade, risker är formulerade utifrån de registrerade, varje risk har åtgärd och kvarstående bedömning, och beslut lämnas till den personuppgiftsansvariga.

## Mänsklig granskning

- **Dataskyddsombudet** ger råd om bedömningen (obligatoriskt där ombud finns).
- **Verksamhetsansvarig/systemägare** bekräftar beskrivningen av behandlingen.
- **Informationssäkerhet** granskar säkerhetsåtgärder; **jurist** prövar rättslig grund, sekretess och registerlagar.
- **Den personuppgiftsansvariga** (nämnd eller myndighetsledning, enligt delegation) fattar beslut och ansvarar för att förhandssamråd begärs vid behov.

## Referensfiler

- `references/metodik.md` – tröskelbedömning, kriterier, beskrivning, risk- och åtgärdsbedömning. Läs vid steg 1–5.
- `references/svensk-kontext.md` – GDPR, dataskyddslagen, registerlagar, OSL, IMY, AI. Läs vid rättslig grund och känsliga uppgifter.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte ska göra.
- `templates/dpia-mall.md` – mall för konsekvensbedömning.
- `examples/exempel.md` – exempel: AI-stöd för sammanfattning av ärenden i Norrby kommuns socialtjänst.
- `references/kallor.md` och `references/skillverket-principer.md` – källor och gemensamma principer.

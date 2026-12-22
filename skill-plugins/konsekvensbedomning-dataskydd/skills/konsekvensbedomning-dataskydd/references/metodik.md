# Metodik för konsekvensbedömning avseende dataskydd

Innehåll: 1. Tröskelbedömning · 2. Systematisk beskrivning · 3. Riskbedömning · 4. Åtgärder · 5. Förhandssamråd och översyn

## 1. Tröskelbedömning

### Artikel 35.3 GDPR – alltid DPIA
a) systematisk och omfattande bedömning av personliga aspekter som bygger på automatiserad behandling, inklusive profilering, och som ligger till grund för beslut med rättslig verkan eller på liknande sätt betydande påverkan,
b) behandling i stor omfattning av särskilda kategorier av uppgifter (artikel 9) eller uppgifter om fällande domar och lagöverträdelser (artikel 10),
c) systematisk övervakning av allmänt tillgänglig plats i stor omfattning.

### EDPB:s nio kriterier (WP248 rev.01) och IMY:s förteckning
IMY:s förteckning bygger på samma nio kriterier. Huvudregel enligt IMY: om behandlingen uppfyller **minst två** kriterier krävs en DPIA; i vissa fall räcker ett. Förteckningen är inte uttömmande.

| # | Kriterium | Exempel i offentlig sektor |
|---|---|---|
| 1 | Utvärdering eller poängsättning, inklusive profilering | Riskbedömningsverktyg i socialtjänst, prediktion av skolfrånvaro |
| 2 | Automatiserat beslutsfattande med rättslig eller liknande betydande effekt | Automatiserade beslut om bidrag eller avgifter |
| 3 | Systematisk övervakning | Kameraövervakning, loggning av medarbetares användning |
| 4 | Känsliga uppgifter eller uppgifter av mycket personlig karaktär | Hälsa, etnicitet, uppgifter i socialtjänstärenden, skyddade personuppgifter |
| 5 | Behandling i stor omfattning | Kommunövergripande system, alla elever i en region |
| 6 | Matchning eller sammanförande av datamängder | Samkörning av register från olika nämnder |
| 7 | Uppgifter om sårbara registrerade | Barn, äldre, patienter, asylsökande, anställda (maktobalans) |
| 8 | Innovativ användning eller ny teknik | Generativ AI, biometri, sensorer |
| 9 | Behandlingen hindrar registrerade att utöva en rättighet eller använda en tjänst | Spärrlistor, behörighetsprövning till tjänst |

Bedöm "stor omfattning" utifrån antal registrerade, mängd uppgifter, varaktighet och geografisk räckvidd. Dokumentera motiveringen per kriterium.

**Undantag:** en DPIA behövs inte om behandlingen har rättslig grund i lag och en konsekvensbedömning redan gjorts i lagstiftningsarbetet, om inte medlemsstaten föreskriver annat (artikel 35.10). Detta kräver juridisk prövning – anta det inte.

## 2. Systematisk beskrivning

Beskriv minst:
- ändamål (konkret, inte "verksamhetsutveckling"),
- rättslig grund (artikel 6 och vid behov 9/10) med hänvisning till den svenska författning som uppgiften följer av,
- kategorier av registrerade och personuppgifter, inklusive känsliga uppgifter och personnummer,
- källor (den registrerade, andra myndigheter, register),
- mottagare: interna, andra myndigheter (uppgiftsskyldighet), personuppgiftsbiträden och underbiträden,
- tredjelandsöverföring och stöd enligt kapitel V,
- lagring, gallring och arkivering (arkivlagen, gallringsbeslut),
- informationsflöde i steg (insamling → lagring → användning → utlämnande → gallring),
- teknik och leverantörer, inklusive AI-komponenter.

## 3. Riskbedömning

Formulera varje risk som: **händelse → följd för den registrerade**. Exempel: "Obehörig medarbetare läser journalanteckning → kränkning av integritet, risk för social stigmatisering."

Riskkällor att pröva:
- Konfidentialitet: obehörig åtkomst, felsändning, röjande till leverantör eller tredjeland.
- Riktighet: felaktiga eller inaktuella uppgifter, felaktiga AI-utfall → felaktiga beslut.
- Tillgänglighet: uppgifter saknas när de behövs → försenade insatser.
- Ändamålsglidning: uppgifter används för nya ändamål.
- Transparens och rättigheter: den enskilde vet inte, kan inte få registerutdrag eller rättelse.
- Diskriminering och profilering, särskilt vid AI.
- Nedkylningseffekter vid övervakning.

**Skattning (kvalitativ):**

| | Begränsad | Betydande | Allvarlig | Mycket allvarlig |
|---|---|---|---|---|
| **Sannolikhet**: osannolik / möjlig / trolig / mycket trolig | | | | |

Motivera varje bedömning med fakta om behandlingen (antal behöriga, säkerhetsåtgärder, uppgifternas känslighet). Kombinationen av hög allvarlighet och trolig sannolikhet ger hög risk. Använd organisationens egen riskmodell om den finns.

## 4. Åtgärder

| Typ | Exempel |
|---|---|
| Rättsliga/organisatoriska | Tydligt ändamål i beslut, biträdesavtal, rutiner för behörighetstilldelning, utbildning, gallringsbeslut, information till registrerade |
| Tekniska | Behörighetsstyrning, stark autentisering, kryptering, loggning och logguppföljning, pseudonymisering, dataminimering i formulär |
| AI-specifika | Inga personuppgifter i promptar där det går, avstängd träning på kundens data, mänsklig granskning av utfall, test av felfrekvens och bias, information om AI-användning |
| Avstå | Ta bort onödiga uppgifter eller funktioner |

För varje åtgärd: ansvarig, tidpunkt och hur effekten följs upp. Bedöm sedan kvarstående risk.

## 5. Förhandssamråd och översyn

- Kvarstår hög risk efter åtgärder: den personuppgiftsansvariga ska samråda med IMY innan behandlingen påbörjas (artikel 36). Underlaget ska bland annat innehålla ansvarsfördelning, ändamål och medel, åtgärder, dataskyddsombudets kontaktuppgifter och konsekvensbedömningen.
- Konsekvensbedömningen ska ses över när risken förändras – t.ex. nya ändamål, ny leverantör, ny AI-modell, större omfattning.

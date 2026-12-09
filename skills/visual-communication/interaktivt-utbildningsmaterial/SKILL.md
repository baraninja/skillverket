---
name: interaktivt-utbildningsmaterial
description: Bygger fristående, tillgängliga utbildningsmoduler som en enda HTML-fil – avsnitt med lärandemål, kunskapsfrågor med återkoppling per svar, förgrenade scenarier, före/efter-exempel, ordlista, källor, framstegsvisning och utskriftsläge med facit. Modulen fungerar med tangentbord och skärmläsare (WCAG 2.2-inriktad), gör inga nätverksanrop och spårar ingen. Används när någon vill "göra en e-utbildning", "en introduktionsutbildning för nyanställda", "ett självtest med frågor", "en övning med scenarier", "en kort kurs om offentlighet och sekretess" eller "göra om våra riktlinjer till en interaktiv utbildning". Beskriver SCORM och xAPI men bygger inga sådana paket.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.0
  language: sv
---

# Interaktivt utbildningsmaterial

Produktionsskill: från ett underlag (riktlinje, lagrum, rutin) till en kort utbildningsmodul som deltagaren gör på egen hand – i webbläsaren, på intranätet eller som fil – och som också fungerar utskriven.

## När skillen passar – och inte

Passar för korta, avgränsade moduler (5–30 minuter) med tydliga lärandemål: introduktioner, rutiner, regelverk i grunddrag, skrivråd, säkerhetsbeteenden. Underlaget ska finnas – skillen gör om det till lärande, den tar inte fram sakinnehållet.

Arbetsdelning:
- `klarsprak`, `lattlast`, `malgruppsanpassning` – texten. Modulen ska skrivas så, men språkgranskningen sker där.
- `offentlighet-sekretess` och andra ämnesskills – sakinnehållet och den juridiska bedömningen.
- `tillganglighetsgranskning` – en fullständig granskning före publicering.
- `webbpresentation` – presentationer i webbläsaren utan frågor och framsteg.
- `workshopdesign` – lärande i grupp med facilitator.

Passar inte: examination med rättsverkan eller certifiering, spårning av enskilda medarbetares resultat, eller att ersätta en sakkunnig bedömning.

## Grundregler

1. **Underlaget bestämmer innehållet.** Varje sakuppgift ska gå att spåra till en källa i modulen. Hittar du inte stöd i underlaget – fråga, skriv inte.
2. **Utkast tills det är granskat.** Modulen visar en utkastbanderoll tills `granskad` fylls i med namn och datum av en sakkunnig människa.
3. **Frågor för lärande, inte kontroll.** Frågorna ska få deltagaren att tänka och få förklaringar. Återkoppling per alternativ: varför svaret är rätt eller fel.
4. **Ingen spårning.** Inga nätverksanrop, inga analysverktyg, inga resultat som skickas. Framsteg sparas bara lokalt i webbläsaren om det uttryckligen väljs.
5. **Tillgänglig från början.** Tangentbord, skärmläsare, zoom och utskrift ska fungera. Färg bär aldrig information ensam.
6. **Fiktiva exempel.** Scenarier och exempel innehåller inga verkliga personer eller ärenden. Skriptet stoppar personnummer.

## Arbetsgång

Skala efter uppgiften. **Snabb:** ett avsnitt med två frågor. **Standard:** 3–6 avsnitt med frågor, ett scenario, ordlista och källor. **Fördjupad:** flera moduler, pilottest med deltagare och tillgänglighetsgranskning.

1. **Klargör mål och målgrupp.** Vad ska deltagaren kunna göra efteråt? Vem är hen och hur mycket tid finns? Formulera 2–4 lärandemål med verb.
2. **Gå igenom underlaget** och märk varje sakuppgift med källa. Saknas underlag: be om det eller avgränsa modulen.
3. **Strukturera** enligt `references/pedagogik.md`: korta avsnitt, en fråga efter varje viktigt begrepp, ett scenario där deltagaren tillämpar det, sammanfattning.
4. **Skriv specifikationen** enligt `references/specifikation.md`. Skriv återkoppling till varje svarsalternativ och en förklaring till varje fråga.
5. **Bygg, kontrollera och titta.** Kör skriptet, läs kontrollrapporten (struktur, scenariografer, LIX per avsnitt), öppna HTML-filen och gör ett tangentbordstest. Rätta och bygg om.
6. **Granskning och leverans** enligt `references/kvalitetskriterier.md` och `references/tillganglighet.md`.

::: plattform cli
### Skriptet i CLI-miljöer

```bash
python scripts/utbildningsmodul.py --exempel > modul.json
python scripts/utbildningsmodul.py modul.json --html modul.html --md modul.md --rapport kontroll.md
```

Skriptet använder bara standardbiblioteket och `scripts/skillverket_design.py` (färger, typsnitt, kontroll av kontrast). Det kontrollerar att varje scenario går att nå och avsluta, att termer finns i ordlistan och att källor finns, och stoppar vid fel. Öppna resultatet i en webbläsare (eller headless Chrome) och skriv ut till PDF för att kontrollera utskriftsläget.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör `scripts/utbildningsmodul.py` i kodmiljön och be användaren ladda ner HTML-filen och textversionen. Filerna finns bara under sessionen.
- **Publicering:** HTML-filen kan läggas på intranätet eller i ett dokumentbibliotek. SharePoint kan blockera eller ladda ner HTML-filer i stället för att visa dem – kontrollera med intranätets förvaltare. Textversionen (`--md`) kan klistras in på en SharePoint-sida eller i Word.
- **Copilot i Word eller PowerPoint:** skript körs inte i appen. Använd textversionen med frågor och facit som underlag för ett Word-dokument eller en presentation med frågor.
:::

## Utan verktyg

Utan kodkörning: skapa ingen fil och påstå inte att en modul finns. Leverera i stället lärandemål, avsnittstexter, frågor med alternativ, återkoppling och förklaring, scenariot som en numrerad text med val och utfall, ordlista och källor – och den färdiga JSON-specifikationen så att modulen kan byggas senare.

## Samverkan

- **Med andra skills:** hämta sakinnehållet från ämnesskillen (till exempel `offentlighet-sekretess`), granska texten med `klarsprak` eller `lattlast`, och låt `tillganglighetsgranskning` göra en fullständig granskning före publicering.
- **Med personer:** en sakkunnig (jurist, verksamhetsexpert) granskar sakinnehållet och fyller i `granskad`. Någon med ansvar för tillgänglighet testar med tangentbord och skärmläsare. Pilottesta med 2–3 personer ur målgruppen. Om modulen ska ligga i en lärplattform: prata med plattformens förvaltare (se `references/scorm-xapi.md`).

## Leverans

- HTML-modulen (en fil, fungerar utan internet), textversion med facit och kontrollrapport.
- En kort not: vad som är kontrollerat mot källa och när, vad som är fiktivt, vad som återstår att granska.
- Råd om publicering: intranät, dokumentbibliotek eller lärplattform, och att modulen ska ses över när lagar eller rutiner ändras.

## Kvalitetskontroll

- [ ] Varje sakuppgift har källa; inga påhittade siffror, datum eller lagrum.
- [ ] Varje fråga har återkoppling per alternativ och en förklaring.
- [ ] Skriptet utan fel; scenarierna går att nå och avsluta från varje steg.
- [ ] LIX och språk rimliga för målgruppen; begrepp i ordlistan.
- [ ] Tangentbordstest och utskrift gjorda; utkastbanderollen kvar tills granskning skett.
Se `references/kvalitetskriterier.md`.

## Mänsklig granskning

- En sakkunnig granskar fakta och lagrum och kontrollerar att de gäller vid publiceringen. Lagar ändras – ange datum för kontrollen.
- Den som ansvarar för tillgänglighet testar med tangentbord, skärmläsare och 200 % zoom.
- Den som beställer utbildningen godkänner lärandemål och nivå. Används modulen som krav i en anställning: HR bedömer hur genomförandet ska dokumenteras – modulen själv sparar inga resultat.

## Referensfiler

- `references/pedagogik.md` – lärandemål, struktur, frågor som lärande, återkoppling och scenarier. Läs vid steg 1 och 3.
- `references/specifikation.md` – alla fält och blocktyper med exempel. Läs vid steg 4.
- `references/tillganglighet.md` – hur modulen uppfyller WCAG 2.2 och vad som måste testas manuellt. Läs vid steg 5–6.
- `references/scorm-xapi.md` – vad SCORM och xAPI är och varför skillen inte bygger sådana paket. Läs när modulen ska in i en lärplattform.
- `references/kvalitetskriterier.md` – checklista före leverans. Läs vid steg 6.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer, gäller alltid.

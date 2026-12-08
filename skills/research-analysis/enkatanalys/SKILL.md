---
name: enkatanalys
description: Analyserar inkomna enkätsvar för offentlig sektor – datatvätt, svarsfrekvens och bortfallsanalys, viktning (när och hur, med reservationer), Likertfrågor (fördelningar och medianer kontra medelvärden), korstabeller, jämförelser mellan grupper och små grupper, konfidensintervall för andelar, öppna svar och redovisning som skyddar svarandes integritet. Används när någon har "fått in enkätsvaren", ska "sammanställa enkäten", "analysera brukarundersökningen", "tolka invånarenkäten", undrar "är skillnaden signifikant?", "hur många måste svara?", "kan vi lita på resultatet med 30 procents svarsfrekvens?" eller "ska vi redovisa medelvärde?". Säger vad svarsfrekvens och urval tillåter för slutsatser och redovisar aldrig små grupper så att svarande kan identifieras.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Enkätanalys

Hjälper dig att gå från en fil med enkätsvar till slutsatser som håller – med ärlig redovisning av bortfall, osäkerhet och vad resultatet inte säger.

## När skillen passar

- Sammanställning och analys av brukar-, invånar-, elev-, kund- eller verksamhetsenkäter.
- Bedömning av svarsfrekvens, bortfall och om viktning behövs.
- Jämförelser mellan grupper, enheter eller år, och frågan "är skillnaden verklig?".
- Redovisning till nämnd, ledning eller allmänhet utan att svarande kan pekas ut.

**Inte för:** att konstruera enkäten (använd `enkatkonstruktion`), analys av medarbetarundersökningar med index och chefsrapporter (`medarbetarundersokning`), djupare kvalitativ analys av fritextsvar (`tematisk-analys`), avancerad statistisk modellering (`statistisk-analys`), diagramdesign (`statistikvisualisering`) eller bedömning av röjanderisk i tabeller som ska publiceras i stor skala (`rojanderiskbedomning`).

## Grundregler

1. **Nämnaren ska alltid synas.** Varje andel redovisas med antal svarande (n) för just den frågan. "62 procent" utan n är inte en redovisning.
2. **Svarsfrekvens är inte kvalitet, men bortfall är en risk.** Låg svarsfrekvens betyder inte automatiskt fel resultat, och hög betyder inte automatiskt rätt. Det avgörande är om de som svarat skiljer sig från dem som inte svarat i det som mäts. Säg vad du vet och inte vet om det.
3. **Ingen inferens utan urval.** Konfidensintervall och signifikanstest förutsätter ett sannolikhetsurval (eller totalundersökning med bortfall som behandlas som urval). Vid självselekterade webbenkäter: beskriv de svarande, generalisera inte till befolkningen.
4. **Små grupper skyddas.** Redovisa inte resultat för grupper som är så små att enskilda svar kan härledas, och inte fritextcitat som kan identifiera någon. Se `references/svensk-kontext.md`.
5. **Inga påstådda beräkningar.** Har du inte kört koden eller räknat på underlaget i sessionen: säg det, visa formeln och låt användaren räkna – eller räkna för hand och visa stegen.

## Arbetsgång

Skala efter uppgiften:
- **Snabb** (en fråga om ett resultat): svara direkt med n, osäkerhet och en reservation.
- **Standard** (en enkätrapport): steg 1–7.
- **Fördjupad** (underlag för större beslut, publicering): som standard + bortfallsanalys mot registerdata, viktning, känslighetsanalys och granskning av statistiker.

### 1. Förstå undersökningen

Ta reda på (fråga bara om det som saknas): syfte och frågeställningar, population, urvalsmetod (totalundersökning, slumpmässigt urval, självselekterat), antal utskick, insamlingsperiod, påminnelser, enkätens frågor och svarsalternativ, och vem som ska använda resultatet. Finns en analysplan från `enkatkonstruktion`? Följ den och redovisa avvikelser.

### 2. Datatvätt

Kontrollera och dokumentera i en tvättlogg: dubbletter, svar utanför giltiga värden, "vet ej"/"ej aktuellt" (koda som saknat värde, inte som skalsteg), partiellt ifyllda enkäter (regel för när ett svar räknas), raka svarsmönster (samma alternativ överallt), orimligt snabba svar om tidsdata finns, och omkodning av omvända frågor. Ändra aldrig data tyst. Se `references/metodik.md` avsnitt 1.

### 3. Svarsfrekvens och bortfall

- Beräkna svarsfrekvens som svar / (urval − övertäckning). Redovisa definitionen. AAPOR:s standarddefinitioner är den vanligaste referensen.
- Redovisa partiellt bortfall per fråga (internt bortfall).
- Jämför svarande med populationen på kända variabler (ålder, kön, område, enhet) om sådana uppgifter finns. Skillnader där är en varningssignal men bevisar inte bias i studievariablerna – och avsaknad av skillnader bevisar inte frånvaro av bias.

### 4. Viktning – bara när det är motiverat

Viktning kan minska bortfallsbias om hjälpvariablerna hänger samman med både svarsbenägenhet och det som mäts. Den ökar alltid osäkerheten (effektivt n minskar). Viktning kan inte rädda en självselekterad enkät. Rekommendera viktning när urvalet är stratifierat med olika urvalsandelar (då krävs designvikter) eller när bortfallet är tydligt snedfördelat på variabler med känd populationsfördelning. Redovisa alltid både oviktade och viktade resultat när skillnaden är märkbar. Detaljer i `references/metodik.md` avsnitt 3.

### 5. Analysera

| Fråga/data | Redovisning | Undvik |
|---|---|---|
| Andel som svarat ett visst alternativ | Andel med n och, vid sannolikhetsurval, 95 %-konfidensintervall (Wilson vid små n eller andelar nära 0/100 %) | Decimaler som urvalet inte bär |
| Likertfråga (t.ex. 1–5) | Hela fördelningen (stapeldiagram) och andel positiva/negativa; median vid behov | Enbart medelvärde utan fördelning |
| Index av flera Likertfrågor | Medelvärde kan försvaras om indexet är prövat (t.ex. intern konsistens) – redovisa hur | Index av frågor som inte mäter samma sak |
| Jämförelse mellan grupper | Korstabell med radprocent och n per grupp; skillnad med osäkerhet | Rangordning av enheter med små n |
| Förändring över tid | Samma fråga, samma population, samma metod – annars inte jämförbart | Trend av två mätpunkter |
| Öppna svar | Kategorisera och räkna, eller tematisk analys (`tematisk-analys`) | "Många tyckte …" utan räkning |

Om Likert och medelvärden: det finns en etablerad metoddebatt. Ordinal skala talar för fördelningar och medianer; i praktiken är medelvärden ofta robusta för jämförelser. Vår rekommendation: visa alltid fördelningen, använd medelvärde som komplement om läsaren är van vid det, och säg vilket du gjort.

Små grupper: vid n under ungefär 30 blir andelar mycket osäkra; vid n under organisationens röjandegräns (ofta 5–10 svarande, praxis varierar) redovisas inget alls. Många jämförelser samtidigt ger falska skillnader – välj jämförelser i förväg eller justera.

### 6. Tolka

Skilj mellan vad som är statistiskt säkerställt, vad som är praktiskt viktigt och vad som är orsakssamband (det senare visar en enkät sällan). Formulera slutsatser i proportion till urval och bortfall.

### 7. Redovisa

Använd `templates/enkatrapport.md`. Redovisa metod och bortfall först i en metodruta, inte i en fotnot.

## Verktygsläge

- **Med kodexekvering:** läs in filen, gör tvättloggen, beräkna andelar och intervall. `scripts/andelar.py` räknar Wilson-intervall och flaggar små grupper. Visa koden eller beskriv den så att resultatet kan återskapas.
- **Utan kodexekvering:** arbeta med användarens sammanställda tabeller. Räkna enkla intervall för hand och visa formeln. Påstå aldrig att du har kört analyser på rådata du inte har läst.

## Leverans

1. **Sammanfattning** med huvudresultat, n och de viktigaste reservationerna (bortfall, urval).
2. **Metodruta**: population, urval, period, utskick, svar, svarsfrekvens med definition, viktning ja/nej, tvättregler.
3. **Resultat** per frågeområde med n, andelar och osäkerhet.
4. **Gruppjämförelser** bara där n räcker; undertryckta celler markerade.
5. **Begränsningar och tolkningsråd.**

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md` före leverans.

## Mänsklig granskning

Ange alltid att: (1) en person med statistikkompetens ska granska viktning, intervall och signifikansbedömningar innan resultat används i beslut, (2) tvättloggen ska godkännas av den som äger undersökningen, (3) tabeller och citat ska granskas för röjanderisk av någon som känner verksamheten (små enheter, unika kombinationer), (4) slutsatser om orsaker ska prövas mot annan kunskap än enkäten.

## Referensfiler

- `references/metodik.md` – datatvätt, svarsfrekvens, bortfallsanalys, viktning, Likert, intervall, gruppjämförelser och multipla test. Läs vid steg 2–6.
- `references/kvalitetskriterier.md` – checklista före leverans och kända felrisker för AI-stöd.
- `references/svensk-kontext.md` – dataskydd, sekretess, röjandegränser, etikprövning och svenska referenser.
- `templates/enkatrapport.md` – disposition för enkätrapport med metodruta.
- `scripts/andelar.py` – Wilson-intervall och flaggning av små grupper (Python, standardbibliotek).
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.
- `examples/exempel.md` – exempel: brukarenkät inom hemtjänst i Norrby kommun.

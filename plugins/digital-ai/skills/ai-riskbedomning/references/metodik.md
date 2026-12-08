# Metodik för riskbedömning av en AI-användning

## Innehåll

1. Utgångspunkter
2. Riskdimensioner och kontrollfrågor
3. Skadekedjor och bedömningsskala
4. Åtgärder och kvarstående risk
5. Koppling till NIST AI RMF
6. Inventering av flera AI-användningar

## 1. Utgångspunkter

- **Bedöm hela processen, inte bara modellen.** Risken uppstår i samspelet mellan system, människor, data och beslut. En korrekt modell kan ge skada om handläggaren litar blint på den; en svag modell kan vara acceptabel som skrivstöd med kontroll.
- **Jämför med nuläget.** Nuvarande arbetssätt har också fel. Fråga: blir det bättre eller sämre för de berörda, och för vem?
- **Separera regelefterlevnad och risk.** Att ett system inte är högrisk enligt AI-förordningen betyder inte att det är riskfritt för verksamheten eller de enskilda.
- **Proportionalitet.** Ett internt skrivstöd utan personuppgifter behöver en halv sida; ett system som påverkar beslut om enskildas rättigheter behöver en fullständig bedömning.

Metoden är AI-verkstadens rekommendation och bygger på NIST AI RMF 1.0 (frivillig vägledning), AI-förordningens riskbegrepp och etablerad riskhanteringspraxis. Den är inte en standard.

## 2. Riskdimensioner och kontrollfrågor

| Dimension | Kontrollfrågor | Typisk skadekedja |
|---|---|---|
| Träffsäkerhet och påhitt | Hur ofta blir det fel? Finns mätning på svenska och på verkliga ärendetyper? Vad händer när källan saknar svar? | Invånare får felaktigt svar om rätt till förmån → avstår från att ansöka |
| Bias och likabehandling | Kan kvaliteten skilja mellan grupper (språk, ålder, kön, funktionsnedsättning, etnisk tillhörighet)? Är träningsdata representativa för befolkningen? | Ansökningar på lätt svenska bedöms som mer "riskfyllda" → längre handläggningstid för vissa grupper |
| Informationssäkerhet | Promptinjektion via dokument eller e-post? Vilka verktyg och behörigheter har systemet? Läckage mellan användare? | Inklistrad bilaga innehåller dold instruktion → assistenten skickar ut uppgifter |
| Dataskydd | Rättslig grund, ändamål, minimering, lagring, tredjelandsöverföring, används indata för träning? | Personuppgifter i prompter lagras hos leverantör utanför EU utan stöd |
| Offentlighet och sekretess | Lämnas sekretessbelagda uppgifter till leverantör? Är prompter och svar allmänna handlingar? Arkivering och gallring? | Socialtjänstuppgifter skickas till en tjänst utan att 10 kap. 2 a § OSL har prövats |
| Transparens och motivering | Förstår den enskilde att AI används? Kan beslutet motiveras (32 § FL)? Kan handläggaren förklara underlaget? | Avslag motiveras med "systemets bedömning" → brister i motivering och rättssäkerhet |
| Mänsklig kontroll | Har kontrollanten tid, kompetens, mandat och information att avvika? Mäts hur ofta människan ändrar systemets förslag? | Hög arbetsbelastning → handläggare godkänner förslag utan granskning (automationsbias) |
| Leverantörsberoende och inlåsning | Kan data, prompter och konfiguration flyttas? Vad händer vid prishöjning, modellbyte eller nedläggning? Exit-villkor i avtalet? | Leverantören byter modell utan förvarning → beteendet ändras utan att någon testat |
| Driftsäkerhet och kontinuitet | Vad händer vid avbrott? Finns manuell reservrutin? | Tjänsten ligger nere under ansökningsperiod → ärenden blir liggande |
| Arbetsmiljö och kompetens | Förändras arbetsinnehåll, kontroll, kompetenskrav? Avlärning av yrkeskunnande? | Handläggare tappar förmåga att göra bedömningen själva → sårbarhet när systemet fallerar |
| Kostnad och hållbarhet | Löpande kostnader (licenser, tokens), energianvändning, förvaltningsresurser | Kostnaden per ärende ökar med användningen utan att nyttan gör det |

## 3. Skadekedjor och bedömningsskala

Skriv varje risk så här: **[situation] → [vad systemet eller processen gör] → [vem som drabbas] → [konsekvens]**. Ge den ett id (R-01, R-02 …) och återanvänd id:t för åtgärder (Å-01) och tester (T-01).

**Sannolikhet** (tregradig, med motivering):
- *Låg* – kräver ovanliga omständigheter; inget tyder på att det har hänt i liknande system.
- *Medel* – kan inträffa vid normal användning; har förekommit i liknande system.
- *Hög* – förväntas inträffa regelbundet om inget görs; testresultat eller erfarenhet visar det.

**Konsekvens** (bedöm för den som drabbas värst, inte genomsnittet):
- *Begränsad* – irritation, merarbete, lätt att rätta.
- *Betydande* – fel i ärende som påverkar enskildas ekonomi, tid eller tillgång till service; sekretessincident i liten skala; förtroendeskada lokalt.
- *Allvarlig* – påverkar rättigheter, hälsa eller säkerhet; svår att upptäcka eller rätta; systematisk påverkan på en grupp; omfattande sekretess- eller dataskyddsincident.

**Nivå:** kombinera i en enkel matris och motivera. Allvarlig konsekvens ger minst medelnivå oavsett sannolikhet. Riskmatriser har kända svagheter (grov upplösning, inkonsekvent rangordning) – använd dem som stöd för samtal, inte som beräkning. Om organisationen har en egen riskmodell (t.ex. i intern kontroll) – använd den.

## 4. Åtgärder och kvarstående risk

För varje åtgärd anges:
- **Status:** *belagd* (det finns dokumentation eller testresultat), *påstådd* (leverantören eller projektet säger det), *planerad* (ska införas).
- **Var den bryter kedjan:** förhindrar situationen, ändrar systemets beteende, skyddar den drabbade, eller mildrar konsekvensen.
- **Ägare** (roll) och **verifiering** (test, stickprov, logggranskning).

Bedöm kvarstående risk bara utifrån belagda åtgärder. En instruktion i en systemprompt, ett innehållsfilter eller en ruta "jag har granskat" är inte i sig belägg för fungerande kontroll.

Vanliga åtgärder: begränsa ändamålet; ta bort personuppgifter före bearbetning; källhänvisning och "vet inte"-beteende; mänsklig granskning med tid och mandat; mätning av hur ofta människor avviker; testning av gruppskillnader; minsta behörighet för verktyg och bekräftelse före oåterkalleliga handlingar; avtal om dataanvändning, lokalisering, loggar och exit; reservrutin; utbildning (AI-kunnighet); information till berörda.

## 5. Koppling till NIST AI RMF

NIST AI RMF 1.0 (NIST AI 100-1, 2023) är frivillig vägledning från USA:s standardiseringsinstitut. Den organiserar AI-riskhantering i fyra funktioner som kan användas som disposition:

| Funktion | I den här skillen |
|---|---|
| Govern – styrning, roller, policy, kultur | Ägarskap, riskaptit, AI-policy, AI-kunnighet, vem som får besluta |
| Map – sammanhang och risker | Steg 1–4: användning, berörda, klassning, skadekedjor |
| Measure – mätning och uppföljning | Tester och indikatorer, ofta med `ai-agentutvardering` |
| Manage – prioritering och åtgärder | Steg 5–6: åtgärder, kvarstående risk, beslut, uppföljning |

NIST AI 600-1 (profil för generativ AI, 2024) listar risker som är särskilt relevanta för språkmodeller, t.ex. konfabulering, informationssäkerhet, dataskydd och värdekedjans komplexitet. ISO/IEC 42001 (ledningssystem för AI) kan nämnas för organisationer som vill certifiera sitt AI-arbete – återge inte standardens innehåll.

## 6. Inventering av flera AI-användningar

När organisationen vill få överblick: lista varje användning (inte varje verktyg) med ändamål, ägare, roll, preliminär klass, personuppgifter ja/nej, sekretess ja/nej, påverkar beslut om enskilda ja/nej. Prioritera fördjupade bedömningar för användningar som påverkar enskilda eller berör bilaga III. Inventeringen är ofta ett bra första steg för att visa vilka åtgärder för AI-kunnighet som behövs.

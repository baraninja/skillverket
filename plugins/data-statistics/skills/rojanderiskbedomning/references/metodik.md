# Metodik för röjandekontroll

Fördjupning till SKILL.md. Metodkällor: SCB:s *Handbok i statistisk röjandekontroll* (2015) och den europeiska *Handbook on Statistical Disclosure Control*, 2:a uppl. (Hundepool m.fl.). Texten nedan är egen sammanfattning.

Innehåll: 1. Begrepp – 2. Frekvenstabeller – 3. Magnitudtabeller – 4. Differensröjande – 5. Skyddsmetoder – 6. Mikrodata – 7. Fritext och kvalitativa data – 8. Verktyg

## 1. Begrepp

| Begrepp | Betydelse |
|---|---|
| Identitetsröjande | En person eller ett företag kan pekas ut i statistiken. |
| Attributröjande | Man får veta något nytt om en person man redan kan identifiera (t.ex. att grannen får bistånd). |
| Grupp-röjande | Alla (eller ingen) i en identifierbar grupp har en egenskap – röjer något om varje medlem. |
| Primärt känslig cell | Cell som bryter mot en skyddsregel. |
| Sekundär (komplementär) undertryckning | Ytterligare celler som döljs så att primära celler inte kan räknas fram. |
| Kvasiidentifierare | Variabler som tillsammans kan identifiera (ålder, kön, område, yrke). |
| Angripare/scenario | Vem kan tänkas försöka röja och med vilken kunskap (granne, arbetsgivare, journalist, den registrerade själv). |

## 2. Frekvenstabeller

- **Tröskelregel:** celler med färre än *n* enheter skyddas. *n* fastställs av organisationen; vanligt i praxis är 3, 5 eller 10. Högre värde för känsligare uppgifter och mer spridd publicering.
- **Nollceller och fulla celler:** att 0 eller 100 % av en grupp har en känslig egenskap kan vara röjande ("alla 7 barn på avdelningen har insats X"). Pröva om gruppen är identifierbar.
- **Celler med 1–2 i marginalen:** en rad- eller kolumnsumma med få enheter röjer ofta fördelningen.
- **Andelar:** "33 %" i en grupp på 3 personer röjer en person. Visa inte andelar när nämnaren är liten.

## 3. Magnitudtabeller (summor av belopp, kvantiteter)

- **Minsta antal bidragande enheter:** t.ex. minst 3 företag i cellen.
- **(n,k)-dominansregel:** cellen är känslig om de *n* största enheterna står för mer än *k* % av cellens summa (t.ex. n = 1, k = 85 eller n = 2, k = 90 – parametrar är policyval).
- **p %-regeln:** cellen är känslig om den näst största bidragsgivaren kan uppskatta den största enhetens värde med bättre noggrannhet än *p* %. Rekommenderas ofta framför (n,k)-regeln eftersom den direkt modellerar risken.
- Parametrarna ska hållas hemliga om de annars underlättar röjande (gäller främst företagsstatistik).

## 4. Differensröjande

Små tal kan räknas fram genom subtraktion även när varje tabell för sig klarar tröskelregeln:
- **Mellan tabeller:** totalt antal i kommunen minus summan av stadsdelarna.
- **Över tid:** antal 31 december minus antal 30 november.
- **Mellan överlappande geografier:** postnummerområden, DeSO och stadsdelar som inte är kapslade.
- **Mellan delpopulationer:** "alla" minus "exklusive personer födda utomlands".

Kontrollera alla tabeller som publiceras samtidigt **och** tidigare publiceringar. Fasta indelningar och konsekventa regler över tid minskar risken.

## 5. Skyddsmetoder

| Metod | För | Mot |
|---|---|---|
| Omkodning/sammanslagning | Enkelt, inga dolda celler | Grövre indelning |
| Primär och sekundär undertryckning | Övriga värden exakta | Kräver optimering för stora tabeller; svårt att hålla konsekvent över flera tabeller |
| Avrundning (konventionell, slumpmässig, kontrollerad) | Döljer små tal överallt | Summor stämmer inte alltid (utom kontrollerad); konventionell avrundning kan ibland räknas baklänges |
| Cell Key Method (störning) | Konsekvent mellan tabeller, automatiserbar | Kräver uppsättning och förklaring till användare; delar summerar inte exakt |
| Toppkodning | Skyddar extremvärden (höga inkomster) | Förlorar information i svansen |

Markera skyddade värden enhetligt och förklara symbolen i not (t.ex. ".." = uppgift redovisas inte av sekretesskäl). Skilj från "uppgift saknas" och "noll".

## 6. Mikrodata

- **Steg:** ta bort direkta identifierare → pseudonymisera löpnummer → generalisera kvasiidentifierare (födelseår i stället för datum, kommun i stället för adress) → toppkoda → kontrollera unika kombinationer.
- **k-anonymitet:** varje kombination av kvasiidentifierare delas av minst *k* poster. Skyddar inte mot attributröjande om alla i gruppen har samma känsliga värde (då behövs t.ex. l-diversitet).
- **Kontrollerad åtkomst** är ofta bättre än utlämnande: t.ex. SCB:s system för fjärråtkomst till mikrodata (MONA) där resultat granskas före export.
- Pseudonymiserade mikrodata är personuppgifter för den som har nyckeln (se `references/svensk-kontext.md`).

## 7. Fritext och kvalitativa data

Fritextsvar i enkäter, citat i rapporter och ärendebeskrivningar kan innehålla namn, platser, ovanliga händelser, roller ("enda kuratorn"), datum och språkliga särdrag. Åtgärder: ta bort eller generalisera detaljer, sammanfatta i stället för citera, granska manuellt. Automatisk maskering missar ofta indirekta identifierare.

## 8. Verktyg (kapacitetsnivå 3)

- **τ-ARGUS** (tabeller, sekundär undertryckning) och **μ-ARGUS** (mikrodata) – öppna verktyg utvecklade inom europeiskt samarbete.
- **sdcMicro** och **sdcTable** (R) – riskmått och skyddsmetoder.
- Med kodverktyg: räkna celler under tröskel, kontrollera marginaler och differenser programmatiskt – men kör aldrig verkliga känsliga mikrodata i en miljö som inte är godkänd för dem. Använd syntetiska data eller aggregat för att utveckla och testa koden.

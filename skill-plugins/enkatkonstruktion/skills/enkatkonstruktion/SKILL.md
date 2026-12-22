---
name: enkatkonstruktion
description: Konstruerar och granskar enkäter för offentlig sektor – syfte och analysplan först, population och urval, frågeformulering (undvik ledande och dubbla frågor), balanserade svarsskalor, frågeordning, pilottest och kognitiva intervjuer, tillgänglighet och lättläst, GDPR (information, rättslig grund, uppgiftsminimering, känsliga personuppgifter), bortfall samt val mellan webb, papper och blandade metoder. Används när någon ska "göra en enkät", "skriva enkätfrågor", "granska vårt frågeformulär", "brukarundersökning", "medborgarenkät", "medarbetarenkät", "invånarundersökning" eller undrar "är frågorna bra?", "vilken skala ska vi ha?" eller "hur får vi fler att svara?".
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# Enkätkonstruktion

Hjälper dig att ta fram en enkät som mäter det du vill veta, går att analysera och respekterar dem som svarar.

## När skillen passar

- Ny enkät: brukar-, invånar-, medarbetar-, elev- eller verksamhetsenkät.
- Granskning av ett befintligt frågeformulär före utskick.
- Val av urval, svarsskalor, insamlingssätt och åtgärder mot bortfall.
- Information till svarande och dataskyddsfrågor kring enkäten.

**Inte för:** analys av inkomna svar (använd `enkatanalys`), analys av medarbetarundersökningar (`medarbetarundersokning`), öppna intervjuer (`intervjumetodik`), analys av fritextsvar (`tematisk-analys`), statistisk analys i övrigt (`statistisk-analys`) eller fullständig konsekvensbedömning avseende dataskydd (`konsekvensbedomning-dataskydd`).

**Frågor om inkomna svar** (signifikans, skillnader mellan grupper, tolkning av resultat): säg kort att analysen görs med `enkatanalys` eller `statistisk-analys` och hänvisa dit. Påminn om att enkätsvar kan innehålla personuppgifter och att bara det som behövs för analysen ska delas, helst avidentifierat eller aggregerat. Bidra med det som hör till enkätkonstruktionen, till exempel om urval och svarsfrekvens bär en jämförelse. Nämner användaren en fil som inte finns i samtalet: säg det och be om den. Leta inte efter filer på egen hand.

## Grundregler

1. **Analysplanen kommer före frågorna.** Varje fråga ska ha en motivering: vilken utredningsfråga den besvarar och hur svaret ska analyseras. Frågor som "vore intressanta" stryks.
2. **Fråga bara det som behövs** – av metodskäl (kortare enkät, mindre bortfall) och av rättsliga skäl (uppgiftsminimering i dataskyddsförordningen).
3. **Svaranden ska förstå frågan på samma sätt som du.** Det kan bara prövas med test på riktiga personer; ingen formulering är "självklar".
4. **Ingen falsk representativitet.** Säg tydligt vad urval och svarsfrekvens tillåter för slutsatser.
5. **Granska påståenden om metoder och verktyg.** Löften om effekter (högre svarsfrekvens, "behöver inte testas") från leverantörer eller andra med kommersiellt intresse är säljargument tills metod, jämförelse och data har redovisats. Säg uttryckligen att avsändaren har ett egenintresse. Ingen frågebank eller AI-optimering ersätter test med den egna målgruppen.
6. **Skilj krav från råd.** Dataskydd och tillgänglighet har rättsliga krav; frågeformulering bygger på forskning och SCB:s vägledning; mycket annat är praxis.

## Arbetsgång

Skala efter uppgiften: en kort utvärderingsenkät efter ett möte behöver inte urvalsdesign; en invånarundersökning som ska jämföras över tid behöver allt.

### 1. Syfte och analysplan

Ta reda på: vilket beslut eller vilken fråga enkäten ska stödja, vem som ska använda resultatet, om resultatet ska jämföras över tid eller med andra (då kan befintliga frågor behöva återanvändas oförändrade). Gör en analysplan: utredningsfråga → begrepp → indikator/fråga → analys (t.ex. andel, jämförelse mellan grupper, förändring). Mall: `templates/analysplan-och-fragebatteri.md`.

**Behövs en enkät?** Pröva alternativ: befintlig statistik, registerdata, tidigare undersökningar (t.ex. nationella brukarundersökningar), intervjuer eller fokusgrupper. En enkät passar när du behöver jämförbara svar från många.

### 2. Population och urval

- Definiera målpopulationen (vilka vill du uttala dig om?) och urvalsramen (listan du kan nå). Skillnaden mellan dem är täckningsfel.
- Totalundersökning eller urval? Slumpmässigt urval krävs för att generalisera statistiskt. Självrekryterade webbenkäter ("svara här om du vill") kan inte generaliseras till populationen.
- Urvalsstorlek beror på önskad precision, förväntat bortfall och vilka undergrupper som ska redovisas. Räkna med verktyg eller statistiker – gissa inte. Se `references/metodik.md` avsnitt 2.

### 3. Formulera frågorna

Kontrollera varje fråga mot listan i `references/metodik.md` avsnitt 3. De vanligaste felen:

| Fel | Exempel | Bättre |
|---|---|---|
| Dubbel fråga | "Är personalen trevlig och kunnig?" | Två frågor |
| Ledande | "Håller du med om att den nya parken är ett lyft?" | "Vad tycker du om den nya parken?" med balanserad skala |
| Förutsättande | "Hur ofta använder du e-tjänsten?" (alla använder den inte) | Filterfråga först |
| Vaga ord | "Brukar du ofta…?" | Ange tidsperiod och frekvensalternativ |
| Negationer | "Håller du inte med om att…" | Positiv formulering |
| Fackspråk | "Upplever du att insatsen har god kontinuitet?" | Vardagliga ord; förklara begrepp |
| Minnesbelastning | "Hur många gånger besökte du biblioteket 2025?" | Kortare period, ungefärliga intervall |

### 4. Välj svarsalternativ och skalor

- Svarsalternativen ska vara **uttömmande och ömsesidigt uteslutande**.
- Skalor ska vara **balanserade**: lika många positiva som negativa steg, med en tydlig mitt om det är rimligt att vara neutral.
- Märk alla skalsteg med ord när det går – det minskar tolkningsskillnader.
- Ta med "vet inte" eller "ej aktuellt" när frågan inte gäller alla, men inte reflexmässigt.
- Behåll samma skalriktning genom enkäten.
- Se `references/metodik.md` avsnitt 4 för val mellan 4-, 5- och 7-gradiga skalor och vad forskningen säger.

### 5. Ordning och layout

- Börja med enkla, relevanta frågor; lägg känsliga frågor och bakgrundsfrågor sent.
- Var medveten om **ordningseffekter**: en tidig fråga kan påverka svaret på en senare (t.ex. specifik före allmän nöjdhet).
- Gruppera efter tema med korta rubriker.
- Håll enkäten så kort som möjligt. Ange ungefärlig svarstid ärligt.

### 6. Tillgänglighet och lättläst

Webbenkäter från offentliga aktörer omfattas av kraven på digital tillgänglighet (lagen (2018:1937) om tillgänglighet till digital offentlig service, med WCAG som grund). Erbjud alternativ (papper, telefon, uppläsning, andra språk) när målgruppen kräver det. För målgrupper med lässvårigheter: lättläst version, testad med målgruppen. Se `references/svensk-kontext.md`.

### 7. Dataskydd och information

- Klargör om personuppgifter behandlas – det gör de ofta även i "anonyma" webbenkäter (e-post, IP-adresser, kodnycklar, fritext, små grupper).
- Rättslig grund: för offentliga aktörer är det vanligen uppgift av allmänt intresse eller myndighetsutövning, inte samtycke. Frivilligt deltagande är inte samma sak som samtycke som rättslig grund.
- Känsliga personuppgifter (hälsa, etniskt ursprung, religion, sexuell läggning m.fl., art. 9 GDPR) kräver särskilt stöd – fråga bara om det är nödvändigt och stäm av med dataskyddsombudet.
- Information till svarande (art. 13): vem som är ansvarig, syfte, rättslig grund, frivillighet, lagring, rättigheter, kontakt till dataskyddsombud. Mall: `templates/missiv.md`.
- Enkätsvar hos myndigheter kan bli allmänna handlingar; sekretess kan gälla (t.ex. i statistikverksamhet). Lova inte anonymitet som ni inte kan hålla.

### 8. Testa

- **Expertgranskning** mot checklistan.
- **Kognitiva intervjuer** med 5–10 personer ur målgruppen: be dem tänka högt och ställ följdfrågor om hur de tolkade frågan.
- **Pilot** i liten skala: teknik, svarstid, bortfall per fråga, fördelningar.
Revidera och dokumentera ändringarna.

### 9. Planera insamling och bortfall

Välj insamlingssätt (webb, papper, telefon, blandat) efter målgrupp. Planera påminnelser (vanligen två–tre), tydligt missiv och avsändare som målgruppen litar på. Planera analys av bortfallet: vilka har inte svarat, och skiljer de sig från de som svarat? Rapportera svarsfrekvens enligt en uttalad definition. Se `references/metodik.md` avsnitt 6.

## Leverans

- **Ny enkät:** analysplan, frågeformulär med motivering per fråga, svarsskalor, missiv, test- och insamlingsplan, dataskyddsnotering.
- **Granskning:** ge först en tydlig bedömning av om enkäten kan skickas. Vid rättsliga eller integritetsmässiga brister (identifierbara svar, känsliga personuppgifter utan behov, för små grupper för anonymitet): avråd från utskick tills bristerna är åtgärdade och avstämda med rätt funktioner (se Mänsklig granskning). Därefter kommentarer per fråga (problem, varför, förslag), övergripande iakttagelser och prioriterade ändringar.
- **Enkel fråga** (t.ex. "vilken skala?"): kort svar med motivering.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: varje fråga är kopplad till analysplanen; inga dubbla eller ledande frågor; skalor balanserade och uttömmande; dataskydd och information hanterade; testplan finns; slutsatsernas räckvidd är realistisk.

## Mänsklig granskning

- **Dataskyddsombud eller jurist** granskar rättslig grund, information, känsliga uppgifter och lagring före utskick.
- **Statistiker eller metodkunnig** granskar urval, urvalsstorlek och analysplan när resultaten ska generaliseras.
- **Målgruppen** testar frågorna (kognitiva intervjuer, pilot).
- **Medarbetarenkäter:** stäm av med HR. Rör enkäten arbetsmiljö (stress, arbetsbelastning, hälsa, ledarskap) eller förändringar: involvera även skyddsombud och fackliga organisationer. Nämn dem var för sig – skyddsombudet har en egen roll i arbetsmiljöarbetet. Små arbetsgrupper ger risk för identifiering; sätt en lägsta gräns för redovisning.

## Referensfiler

- `references/metodik.md` – analysplan, urval, frågeformulering, skalor, ordningseffekter, test, bortfall, insamlingssätt. Läs vid steg 1–9.
- `references/svensk-kontext.md` – SCB:s vägledning, dataskydd, offentlighet och sekretess, tillgänglighet, lättläst, nationella undersökningar.
- `references/kvalitetskriterier.md` – checklista för fråga för fråga och för hela enkäten.
- `templates/analysplan-och-fragebatteri.md`, `templates/missiv.md` – mallar.
- `examples/exempel.md` – exempel: invånarenkät om kollektivtrafik.
- `references/kallor.md` – metodkällor. `references/skillverket-principer.md` – gemensamma principer.

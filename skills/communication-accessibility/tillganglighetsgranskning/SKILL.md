---
name: tillganglighetsgranskning
description: Granskar dokument (Word, PDF), webbsidor och presentationer mot tillgänglighetskraven i WCAG 2.2 nivå A och AA, EN 301 549 och lagen om tillgänglighet till digital offentlig service (DOS-lagen). Kontrollerar rubrikstruktur, alternativtexter, kontrast, länktexter, tabeller, språkmärkning, formulär och undertexter, och levererar en fyndtabell med kriterium, allvarlighetsgrad, plats och åtgärd. Används när någon vill veta om ett dokument, en webbsida, en PDF eller en presentation är tillgänglig, ska publicera något på webben, behöver underlag till en tillgänglighetsredogörelse eller vill förstå vad DOS-lagen kräver. Säger tydligt vad som kräver mätverktyg eller test med hjälpmedel och människor.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Tillgänglighetsgranskning

Hjälper dig att hitta och åtgärda tillgänglighetsbrister i dokument, webbinnehåll och presentationer – och att vara ärlig om vad en granskning utan verktyg och användartest inte kan visa.

## När skillen passar

- Granska ett Word-dokument, en PDF, en presentation eller en webbsida innan publicering.
- Ta fram en fyndtabell med åtgärder för en webbredaktör eller leverantör.
- Förstå vad DOS-lagen kräver och vad en tillgänglighetsredogörelse ska innehålla.
- Skriva eller granska alternativtexter, länktexter, rubriker och tabellstruktur.
- Ställa krav på tillgänglighet inför en upphandling (tillsammans med `kravspecifikation`).

**Inte för:**
- Språklig begriplighet i sig – använd `klarsprak` (men tillgänglighet omfattar begriplighet, så skillen pekar på språkproblem).
- Lättläst version av innehållet – använd `lattlast`.
- Formell revision som underlag för tillsynsärenden eller avtalsviten. Det kräver en kvalificerad granskare med verktyg och hjälpmedel.
- Fysisk tillgänglighet i lokaler.

## Grundregler

1. **Påstå aldrig att något är testat om det inte är det.** Kontrast kräver mätning. Tangentbordsnavigering kräver att någon navigerar. Skärmläsarstöd kräver test med riktiga hjälpmedel. Har du inte gjort testet med ett verktyg i den här sessionen: skriv "ej kontrollerat – kräver …".
2. **Automatiska kontroller räcker aldrig.** I en känd jämförelse från brittiska Government Digital Service (2017) hittade det bästa automatiska verktyget ungefär 40 procent av 143 avsiktligt inlagda brister. Leverantörer av verktyg anger andra siffror. Slutsatsen är densamma: en stor del av bristerna kräver manuell granskning.
3. **Skilj krav från rekommendation.** Säg om ett fynd bryter mot ett framgångskriterium i WCAG 2.2 nivå A eller AA (krav via EN 301 549 och DOS-lagen), mot nivå AAA (inte krav) eller är god praxis.
4. **Granska det du faktiskt har.** Om du bara har texten från ett dokument kan du inte bedöma taggar, läsordning eller kontrast. Säg vad underlaget räcker till.

## Arbetsgång

### 1. Klargör förutsättningarna

- **Vad granskas?** Dokumenttyp, webbsida (URL, källkod eller skärmdump), presentation, e-tjänst.
- **Vem är avsändaren?** Offentlig aktör som omfattas av DOS-lagen, privat aktör som omfattas av lag (2023:254) om vissa produkters och tjänsters tillgänglighet, eller frivilligt.
- **Vilket underlag finns?** Originalfil, exporterad text, källkod, skärmdumpar, resultat från verktyg.
- **Vilka verktyg finns i sessionen?** Kodexekvering, webbläsare, axe-core eller liknande. Se `references/verktyg.md`.
- **Syfte:** snabbkoll före publicering, underlag till tillgänglighetsredogörelse eller åtgärdslista till leverantör.

### 2. Välj granskningsnivå

| Nivå | När | Vad som ingår |
|---|---|---|
| Snabbkoll | Enstaka dokument eller sida före publicering | De vanligaste bristerna: rubriker, alternativtexter, länktexter, tabeller, språk, kontrast (markerad för mätning) |
| Standard | Webbsida, mall, viktig rapport | Alla relevanta kriterier i WCAG 2.2 A och AA som går att bedöma utifrån underlaget, fyndtabell, lista över ej kontrollerat |
| Fördjupad (verktygsstödd) | Webbplats, e-tjänst, upphandlad leverans | Som standard plus automatisk testning (till exempel axe-core), stickprov enligt W3C:s utvärderingsmetod WCAG-EM 2.0 och en plan för manuell test med hjälpmedel |

### 3. Granska utifrån de fyra principerna

WCAG 2.2 är ordnat efter fyra principer. Gå igenom kriterierna i `references/wcag-22-kriterier.md`, där det också står vad som kan bedömas med och utan verktyg.

| Princip | Kärnfråga | Vanliga brister i offentlig sektor |
|---|---|---|
| Möjlig att uppfatta | Kan alla uppfatta innehållet? | Bilder utan alternativtext, diagram utan beskrivning, låg kontrast, filmer utan undertexter, text i bilder |
| Hanterbar | Kan alla använda gränssnittet? | Saknad fokusmarkering, innehåll som inte nås med tangentbord, otydliga länktexter ("Läs mer"), för små klickytor |
| Begriplig | Går innehållet och gränssnittet att förstå? | Saknad språkmärkning, svåra texter, otydliga felmeddelanden i formulär |
| Robust | Fungerar det med hjälpmedel? | Egenbyggda knappar och menyer utan namn och roll, statusmeddelanden som inte läses upp |

För dokument och presentationer: följ också `references/dokument-och-presentationer.md` (Word, PDF/UA, PowerPoint).

### 4. Bedöm allvarlighetsgrad

| Grad | Betydelse | Exempel |
|---|---|---|
| Kritisk | Hindrar helt någon grupp från att ta del av innehållet eller slutföra en uppgift | Skannad PDF utan text, formulär som inte går att skicka med tangentbord, inloggning som kräver pussel |
| Allvarlig | Gör det mycket svårt eller tar mycket tid | Rubriker som bara är fet text, tabell utan rubrikceller, kontrast långt under 4,5:1 |
| Måttlig | Försvårar men går att komma runt | Länktexter som "Klicka här", saknad språkmärkning för ett engelskt citat |
| Mindre | Påverkar upplevelsen men inte möjligheten | Inkonsekvent rubriknivå i en bilaga |

Allvarlighetsgraden är din bedömning, inte en del av WCAG. Säg det.

### 5. Leverera fyndtabellen

Använd `templates/granskningsrapport.md`. Varje fynd ska ha:

| Kolumn | Innehåll |
|---|---|
| Nr | Löpnummer |
| Kriterium | Nummer och namn, t.ex. "1.1.1 Icke-textinnehåll (A)" – eller "God praxis" |
| Allvarlighet | Kritisk / Allvarlig / Måttlig / Mindre |
| Plats | Sida, bild, avsnitt, element eller URL |
| Beskrivning | Vad som är fel och vem det drabbar |
| Åtgärd | Konkret vad som ska göras, gärna med exempel |
| Status | Bedömt / Ej kontrollerat – kräver mätverktyg / kräver test med hjälpmedel |

Avsluta med en lista över **vad som inte har kontrollerats** och hur det kan kontrolleras.

## Rättslig ram i korthet

- **DOS-lagen** (lag (2018:1937) om tillgänglighet till digital offentlig service) gäller offentliga aktörers webbplatser, appar och dokument på dessa. Den kräver tillgänglighet enligt den harmoniserade standarden EN 301 549 och en **tillgänglighetsredogörelse**.
- **EN 301 549** hänvisar till WCAG för webbinnehåll och dokument. V3.2.1 (2021) bygger på WCAG 2.1 AA. V4.1.1 publicerades hösten 2026 med WCAG 2.2 AA som grund. När V4.1.1 får rättslig verkan i EU-rätten var inte bekräftat 2026-12-08 – kontrollera.
- **Tillsyn:** Myndigheten för digital förvaltning (Digg) till och med 31 december 2026. Från 1 januari 2027 slås Digg och PTS ihop till **Digitaliseringsmyndigheten**, som tar över tillsynen. Webbadresser till vägledningar kan ändras.
- **Lag (2023:254)** om vissa produkters och tjänsters tillgänglighet gäller sedan 28 juni 2025 och genomför EU:s tillgänglighetsdirektiv. Den riktar sig främst till ekonomiska aktörer, men kan beröra offentlig verksamhet, till exempel biljett- och reseinformationstjänster i kollektivtrafiken.

Detaljer, undantag och vad redogörelsen ska innehålla: `references/rattslig-ram.md`.

## Med och utan verktyg

- **Utan verktyg (nivå 2):** bedöm struktur, text, alternativtexter, länktexter, rubriker, tabellogik och språk utifrån underlaget. Markera kontrast, tangentbord, fokus, skärmläsare, zoom och omflödning som *ej kontrollerat*. Ge instruktioner för hur användaren själv kan kontrollera.
- **Med verktyg (nivå 3):** kör automatisk kontroll (till exempel axe-core) och redovisa verktyg, version, datum och vilka regler som kördes. Räkna kontrastförhållanden från faktiska färgvärden. Redovisa att automatiska resultat behöver bekräftas manuellt och att avsaknad av fel inte betyder att innehållet är tillgängligt.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Varje fynd har kriterium, allvarlighet, plats och konkret åtgärd.
- Inget påstås vara testat som inte har testats med verktyg eller av människa.
- Krav (A/AA) är åtskilda från AAA och god praxis.
- Det finns en lista över vad som inte har kontrollerats.

## Mänsklig granskning

Ange alltid att:
1. **Test med hjälpmedel** (skärmläsare, förstoring, tangentbord, röststyrning) ska göras av någon som behärskar dem – helst tillsammans med användare med funktionsnedsättning.
2. **Kontrast** ska mätas med ett kontrastverktyg på de faktiska färgerna.
3. **Tillgänglighetsredogörelsen** ska fastställas av den offentliga aktören. Den kan inte bygga enbart på en AI-granskning.
4. Vid upphandling eller tvist ska bedömningen göras av en kvalificerad tillgänglighetsgranskare.

## Visuell produktion

Den tekniska granskningen av visuellt material, som kontrast i presentationer, alt-text, läsordning och färgblindsäkerhet, kan göras med skripten i `visuell-granskning`.

## Referensfiler

- `references/wcag-22-kriterier.md` – alla framgångskriterier på nivå A och AA i WCAG 2.2 ordnade efter princip, med vad som kan bedömas med och utan verktyg. Läs vid steg 3.
- `references/dokument-och-presentationer.md` – Word, PDF (inklusive PDF/UA) och presentationer. Läs när underlaget är ett dokument.
- `references/rattslig-ram.md` – DOS-lagen, EN 301 549, tillgänglighetsredogörelse, lag (2023:254) och tillsyn. Läs vid frågor om krav och skyldigheter.
- `references/verktyg.md` – automatiska verktyg, kontrastmätning och vad de kan och inte kan visa. Läs vid nivå 3 eller när användaren frågar om verktyg.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet kan och inte kan verifiera.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
- `templates/granskningsrapport.md` – mall för granskningsrapport med fyndtabell.
- `examples/exempel.md` – exempel: granskning av en PDF-rapport om föreningsbidrag.

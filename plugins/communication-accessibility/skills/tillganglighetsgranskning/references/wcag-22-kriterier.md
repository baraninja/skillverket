# WCAG 2.2 – framgångskriterier på nivå A och AA

WCAG 2.2 är en W3C-rekommendation (5 oktober 2023, uppdaterad 12 december 2024). Den har 86 gällande framgångskriterier; 4.1.1 Parsning är borttagen. Nivå A och AA omfattar 55 kriterier: 31 på nivå A och 24 på nivå AA. Det är nivå AA som krävs via EN 301 549 och DOS-lagen.

De svenska namnen nedan är AI-verkstadens egna korta översättningar och sammanfattningar. Läs den fullständiga lydelsen och W3C:s förklaringar ("Understanding WCAG 2.2") på w3.org innan du gör en formell bedömning.

## Innehåll

1. Så läser du tabellerna
2. Möjlig att uppfatta (1.x)
3. Hanterbar (2.x)
4. Begriplig (3.x)
5. Robust (4.x)
6. Nytt i WCAG 2.2 jämfört med 2.1
7. Kriterier som ofta inte gäller för dokument

## 1. Så läser du tabellerna

Kolumnen **Utan verktyg** anger om kriteriet kan bedömas utifrån ett underlag som text, källkod eller skärmdump utan mätverktyg eller hjälpmedel:

- **Ja** – kan oftast bedömas utifrån innehållet (till exempel om en alternativtext beskriver bilden).
- **Delvis** – vissa delar kan bedömas, andra kräver test eller mätning.
- **Nej** – kräver mätning, interaktion eller test med hjälpmedel. Markera som *ej kontrollerat*.

Kolumnen **Kräver** anger vad som behövs för en säker bedömning.

## 2. Möjlig att uppfatta

| Nr | Kriterium (egen översättning) | Nivå | Kärnan i kravet | Utan verktyg | Kräver |
|---|---|---|---|---|---|
| 1.1.1 | Icke-textinnehåll | A | Bilder, diagram och ikoner har textalternativ som fyller samma funktion; dekorativa bilder döljs för hjälpmedel | Delvis | Tillgång till alternativtexterna (källkod eller dokumentets egenskaper) |
| 1.2.1 | Enbart ljud och enbart video (inspelat) | A | Textversion av ljudinspelning; text- eller ljudbeskrivning av video utan ljud | Delvis | Mediefilen |
| 1.2.2 | Undertexter (inspelat) | A | Inspelad video med ljud har undertexter | Delvis | Mediefilen; kvaliteten bedöms av människa |
| 1.2.3 | Syntolkning eller mediealternativ (inspelat) | A | Visuell information i video beskrivs med syntolkning eller fullständigt textalternativ | Delvis | Mediefilen |
| 1.2.4 | Undertexter (direktsänt) | AA | Direktsänd video med ljud har undertexter | Nej | Test vid sändning |
| 1.2.5 | Syntolkning (inspelat) | AA | Inspelad video har syntolkning när bilden innehåller information som inte framgår av ljudet | Delvis | Mediefilen |
| 1.3.1 | Information och relationer | A | Struktur (rubriker, listor, tabeller, formulärfält) är kodad, inte bara visuell | Delvis | Källkod, taggar eller dokumentstruktur |
| 1.3.2 | Meningsfull ordningsföljd | A | Läsordningen i koden ger rätt betydelse | Delvis | Källkod eller PDF-taggar; test med skärmläsare |
| 1.3.3 | Sensoriska kännetecken | A | Instruktioner bygger inte enbart på form, färg, storlek, placering eller ljud ("klicka på den gröna knappen till höger") | Ja | – |
| 1.3.4 | Orientering | AA | Innehållet fungerar i både stående och liggande läge | Nej | Test på enhet |
| 1.3.5 | Identifiera syftet med inmatning | AA | Formulärfält om användaren (namn, e-post, adress) har maskinläsbart syfte så att de kan fyllas i automatiskt | Delvis | Källkod (autocomplete-attribut) |
| 1.4.1 | Användning av färg | A | Färg är inte det enda sättet att förmedla information | Delvis | Skärmdump eller fil |
| 1.4.2 | Ljudkontroll | A | Ljud som startar automatiskt och pågår mer än 3 sekunder går att pausa eller stänga av | Nej | Test |
| 1.4.3 | Kontrast (minimum) | AA | Text har kontrast minst 4,5:1; stor text (minst 18 punkter, eller 14 punkter fet) minst 3:1 | Nej | Mätning av faktiska färgvärden |
| 1.4.4 | Ändra textstorlek | AA | Text kan förstoras till 200 procent utan att innehåll eller funktion går förlorad | Nej | Test i webbläsare |
| 1.4.5 | Bilder av text | AA | Text visas som text, inte som bild (utom logotyper och liknande) | Delvis | Fil eller skärmdump |
| 1.4.10 | Omflödning | AA | Innehållet fungerar i 320 CSS-pixlars bredd utan horisontell rullning (med vissa undantag) | Nej | Test i webbläsare |
| 1.4.11 | Kontrast för icke-text | AA | Gränser för knappar och fält, fokusmarkering och informationsbärande grafik har kontrast minst 3:1 | Nej | Mätning |
| 1.4.12 | Textavstånd | AA | Inget går förlorat när användaren ökar rad-, stycke-, bokstavs- och ordavstånd | Nej | Test med verktyg eller bokmärkesskript |
| 1.4.13 | Innehåll vid hovring eller fokus | AA | Extra innehåll som visas vid hovring eller fokus går att stänga, hovra över och försvinner inte av sig självt | Nej | Interaktivt test |

## 3. Hanterbar

| Nr | Kriterium (egen översättning) | Nivå | Kärnan i kravet | Utan verktyg | Kräver |
|---|---|---|---|---|---|
| 2.1.1 | Tangentbord | A | All funktionalitet kan användas med tangentbord | Nej | Test med tangentbord |
| 2.1.2 | Ingen tangentbordsfälla | A | Fokus kan alltid flyttas bort från en komponent med tangentbordet | Nej | Test med tangentbord |
| 2.1.4 | Kortkommandon med enskilda tecken | A | Kortkommandon med ett enda tecken kan stängas av eller ändras | Nej | Test |
| 2.2.1 | Justerbar tidsgräns | A | Tidsgränser kan stängas av, justeras eller förlängas | Delvis | Test; beskrivning av funktionen |
| 2.2.2 | Pausa, stoppa, dölja | A | Rörligt, blinkande eller automatiskt uppdaterat innehåll kan pausas | Delvis | Test |
| 2.3.1 | Tre blinkningar eller under gränsvärdet | A | Inget blinkar mer än tre gånger per sekund (med gränsvärden) | Nej | Test eller analysverktyg |
| 2.4.1 | Hoppa över block | A | Det finns sätt att hoppa förbi upprepat innehåll, t.ex. en "Till huvudinnehåll"-länk eller rubrikstruktur | Delvis | Källkod; test |
| 2.4.2 | Sidrubrik | A | Webbsidor och dokument har en beskrivande titel | Ja | Titeln (HTML-title eller dokumentets egenskaper) |
| 2.4.3 | Fokusordning | A | Fokus flyttas i en ordning som bevarar betydelse och funktion | Nej | Test med tangentbord |
| 2.4.4 | Länkens syfte (i sammanhang) | A | Länkens syfte framgår av länktexten eller dess omedelbara sammanhang | Ja | – |
| 2.4.5 | Flera sätt | AA | Det finns mer än ett sätt att hitta en sida i en webbplats (t.ex. meny, sök, webbplatskarta) | Delvis | Översikt av webbplatsen |
| 2.4.6 | Rubriker och etiketter | AA | Rubriker och etiketter beskriver ämne eller syfte | Ja | – |
| 2.4.7 | Synligt fokus | AA | Tangentbordsfokus är synligt | Nej | Test med tangentbord |
| 2.4.11 | Fokus inte dolt (minimum) | AA | En komponent med fokus döljs inte helt av annat innehåll, t.ex. fasta sidhuvuden eller kakbanderoller | Nej | Test |
| 2.5.1 | Pekargester | A | Funktioner som kräver flerfingers- eller banbaserade gester kan också göras med en enkel pekare | Nej | Test |
| 2.5.2 | Avbryta pekaråtgärd | A | Åtgärder utlöses inte vid nedtryckning, eller kan avbrytas | Nej | Test |
| 2.5.3 | Etikett i namn | A | Det tillgängliga namnet innehåller den synliga etiketten (viktigt för röststyrning) | Delvis | Källkod |
| 2.5.4 | Rörelseaktivering | A | Funktioner som styrs genom att skaka eller luta enheten kan också styras på annat sätt och stängas av | Nej | Test på enhet |
| 2.5.7 | Dragrörelser | AA | Funktioner som kräver att man drar kan också göras med enkla klick | Nej | Test |
| 2.5.8 | Målstorlek (minimum) | AA | Klickytor är minst 24 × 24 CSS-pixlar eller har tillräckligt avstånd (med undantag) | Nej | Mätning |

## 4. Begriplig

| Nr | Kriterium (egen översättning) | Nivå | Kärnan i kravet | Utan verktyg | Kräver |
|---|---|---|---|---|---|
| 3.1.1 | Sidans språk | A | Huvudspråket är angivet i koden eller dokumentets egenskaper | Delvis | Källkod eller dokumentegenskaper |
| 3.1.2 | Språk för delar | AA | Avsnitt på annat språk (citat, sammanfattning på engelska, samiska) är språkmärkta | Delvis | Källkod eller dokumentstruktur |
| 3.2.1 | Vid fokus | A | Fokus på en komponent orsakar inte oväntade ändringar | Nej | Test |
| 3.2.2 | Vid inmatning | A | Att ändra en inställning orsakar inte oväntade ändringar utan förvarning | Nej | Test |
| 3.2.3 | Konsekvent navigering | AA | Navigering som upprepas ligger i samma ordning på alla sidor | Delvis | Flera sidor |
| 3.2.4 | Konsekvent identifiering | AA | Komponenter med samma funktion benämns likadant | Delvis | Flera sidor |
| 3.2.6 | Konsekvent hjälp | A | Hjälp (kontaktuppgifter, chatt, vanliga frågor) finns på samma relativa plats på sidorna | Delvis | Flera sidor |
| 3.3.1 | Identifiering av fel | A | Inmatningsfel upptäcks och beskrivs i text | Nej | Test av formulär |
| 3.3.2 | Etiketter eller instruktioner | A | Formulärfält har etiketter eller instruktioner | Delvis | Källkod eller skärmdump |
| 3.3.3 | Förslag vid fel | AA | Förslag på rättelse ges när det är möjligt | Nej | Test |
| 3.3.4 | Förhindra fel (juridiska, ekonomiska, data) | AA | Inskick med rättsliga eller ekonomiska följder kan ångras, kontrolleras eller bekräftas | Delvis | Test; beskrivning av flödet |
| 3.3.7 | Överflödig inmatning | A | Uppgifter som användaren redan har lämnat i samma process fylls i automatiskt eller kan väljas | Nej | Test |
| 3.3.8 | Tillgänglig autentisering (minimum) | AA | Inloggning kräver inte kognitiva test (minnas, lösa pussel) utan alternativ eller stöd | Delvis | Test av inloggningen |

Begriplighet i språklig mening (klarspråk) är inte ett eget framgångskriterium på nivå A eller AA. 3.1.5 Läsnivå finns på nivå AAA. Språket ska ändå vara vårdat, enkelt och begripligt enligt 11 § språklagen – se `klarsprak`.

## 5. Robust

| Nr | Kriterium (egen översättning) | Nivå | Kärnan i kravet | Utan verktyg | Kräver |
|---|---|---|---|---|---|
| 4.1.2 | Namn, roll, värde | A | Komponenter (knappar, menyer, flikar, fält) har namn och roll som hjälpmedel kan läsa ut, och statusändringar meddelas | Delvis | Källkod; test med skärmläsare |
| 4.1.3 | Statusmeddelanden | AA | Statusmeddelanden ("Din ansökan är skickad", "3 träffar") läses upp av hjälpmedel utan att fokus flyttas | Nej | Test med skärmläsare |

## 6. Nytt i WCAG 2.2 jämfört med 2.1

| Nr | Nivå | Varför det spelar roll |
|---|---|---|
| 2.4.11 Fokus inte dolt (minimum) | AA | Fasta sidhuvuden och kakbanderoller döljer ofta fokus |
| 2.4.12 Fokus inte dolt (förbättrad) | AAA | Inte krav |
| 2.4.13 Fokusutseende | AAA | Inte krav |
| 2.5.7 Dragrörelser | AA | Kartor, sorterbara listor, reglage |
| 2.5.8 Målstorlek (minimum) | AA | Små ikoner och tätt placerade länkar |
| 3.2.6 Konsekvent hjälp | A | Kontaktvägar på samma plats |
| 3.3.7 Överflödig inmatning | A | E-tjänster i flera steg |
| 3.3.8 Tillgänglig autentisering (minimum) | AA | Inloggning och captcha |
| 3.3.9 Tillgänglig autentisering (förbättrad) | AAA | Inte krav |

4.1.1 Parsning är borttagen i WCAG 2.2. Granska inte mot den, men notera att EN 301 549 V3.2.1 fortfarande innehåller den.

## 7. Kriterier som ofta inte gäller för dokument

EN 301 549 tillämpar WCAG på dokument som inte är webbsidor, med anpassningar. Kriterier som rör en samling sidor gäller normalt inte för ett enskilt dokument: 2.4.1 Hoppa över block (delvis), 2.4.5 Flera sätt, 3.2.3 Konsekvent navigering och 3.2.4 Konsekvent identifiering. Kontrollera den aktuella versionen av EN 301 549 för exakt tillämpning.

# Designprinciper för infografik

## 1. Ett budskap, en läsordning

- Bestäm **ett huvudbudskap** innan du väljer moduler. Skriv det som rubrik: "Var femte invånare är född utomlands", inte "Befolkningsstatistik 2025".
- Läsordningen ska vara uppenbar: rubrik → hjältetal eller huvudbild → stöd (2–4 moduler) → källa. Fler än sex moduler på en A4 blir en rapport, inte en infografik.
- Varje modul svarar på en fråga. Kan du inte säga vilken – stryk den.
- Det viktigaste talet får störst yta. Allt annat är underordnat i storlek, färg eller placering.

## 2. Rutnät och luft

- Skriptet använder 12 kolumner. Vanliga uppdelningar: 12 (helbredd), 6 + 6, 4 + 4 + 4, 8 + 4, 3 × 4. Undvik udda brott som 5 + 7 om inte innehållet kräver det.
- Lika avstånd mellan moduler, generösa marginaler. Tät grafik ser billig ut och är svårare att läsa.
- Linjera på rutnätet – inga moduler "på fri hand" i en institutionell produkt.

## 3. Typografi

- Högst två teckenvikter i brödtext och tre storleksnivåer (rubrik, modulrubrik, text) plus talen.
- Siffror skrivs med svenskt format: mellanslag som tusentalsavgränsare (10 605 529), decimalkomma (20,8 %), minustecken (−52 %). Tal bryts aldrig över två rader.
- Korta etiketter. Infografik är inte platsen för långa meningar; lägg förklaringar i fotnot eller medföljande text.
- Klarspråk: aktiva verb, vardagliga ord, inga förkortningar som läsaren måste slå upp.

## 4. Färg

- En accentfärg för det som ska lyftas fram, gråskala för resten. Fler än tre färger kräver en förklaring.
- Färg får aldrig vara enda bäraren av information (WCAG 1.4.1). Kombinera med text, mönster, position eller ikon.
- Kontrast minst 4,5:1 för text och 3:1 för grafiska objekt som behövs för att förstå bilden (WCAG 1.4.3, 1.4.11). Skriptet kontrollerar temats färger och varnar.
- Använd organisationens grafiska profil när den finns (`grafisk-profil`). Byt annars uttryck snarare än att blanda in egna färger.
- Röd–grön som enda skillnad fungerar inte för omkring 8 % av männen. Uttrycken använder färgblindsäkra paletter (Okabe–Ito-familjen).

## 5. Ikoner och piktogram

- Ikoner förstärker en etikett, de ersätter den inte. Varje ikon har text intill.
- Samma ikon betyder samma sak i hela produkten. Blanda inte ikonstilar.
- Paketets ikoner är egna, geometriska och fria att använda (CC BY 4.0). Hämta inte ikoner från webben utan att kontrollera licensen.
- Piktogram ("3 av 10") passar för andelar som läsaren ska känna igen sig i. Avrunda ärligt och skriv avrundningen i bilden (skriptet gör det). Använd inte piktogram för små skillnader (31 % mot 33 %) – de försvinner i avrundningen.
- En ikon per enhet; skala aldrig ikoner efter värde (ytan växer med kvadraten och överdriver skillnaden).

## 6. Ärliga tal

- Varje tal i bilden finns i underlaget eller är en dokumenterad beräkning (`berakningar` i specifikationen och i fotnoten).
- Staplar börjar på noll. Linjediagram får brytas från noll, men skriptet skriver då en not.
- Jämför bara det som är jämförbart: samma definition, period och område. Säg det i underrubriken.
- Isometriska och tredimensionella former är dekorativa. Använd dem för översikter med få värden och skriv alltid ut värdena – läsaren kan inte bedöma volym exakt.
- Avrunda så att budskapet inte förändras, och redovisa avrundningen.
- Källa med tabell, utgivare och hämtdatum står i bilden, inte bara i medföljande text.

## 7. Uttryck och genre

| Uttryck | Passar för |
|---|---|
| `institutionell` | Beslutsunderlag, årsredovisning, webben – neutral och saklig. |
| `datadriven` | Statistiksammanfattningar med många tal. |
| `pedagogisk` | Förklaringsmodeller, processer, "så fungerar det" för invånare. |
| `redaktionell` | Nyhetsbrev, intranät, artiklar – tydlig rubrik och kontraster. |
| `illustrativ` | Affischer, isometriska översikter, kampanjer. |
| `minimalistisk`, `vetenskaplig` | Forsknings- och expertpublik. |
| `kreativ`, `cinematisk` | Undantagsvis, till exempel konferensaffischer. |

## 8. Format

- **Bild 16:9** – presentationer och skärmar. Högst 3–4 moduler.
- **A4 stående** – utskrift, PDF, intranät. 4–7 moduler.
- **A4/A3 liggande** – affischer, väggar, illustrativa översikter.
- **Kvadrat** – sociala medier. Ett tal, ett budskap.
- **Lång** – webbsidor och nyhetsbrev där höjden får växa.

## 9. Tillgänglighet

- Alt-text som säger budskapet och huvudtalen (skriptet skriver ett förslag; granska det).
- Datatabell som alternativ när bilden publiceras på webben (`--beskrivning`).
- Text som text i PPTX – inte inbränd i bilder – så att skärmläsare och översättning fungerar.
- Lättläst version vid behov (`lattlast`). Infografik ersätter inte en tillgänglig text.

## 10. Redaktionell design

- Rubriken är ett påstående, underrubriken säger vad som mäts och när.
- En tydlig ingång: ett stort tal, en bild eller en fråga.
- Kontrast i storlek skapar rytm: ett stort element, några medelstora, många små.
- Låt luft och linjering göra jobbet i stället för ramar och skuggor.

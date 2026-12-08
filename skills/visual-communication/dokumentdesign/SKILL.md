---
name: dokumentdesign
description: Ger rapporter, visuella beslutsunderlag och andra Word-dokument i offentlig sektor en professionell och tillgänglig layout – formatmallar, rubrikhierarki, omslag, innehållsförteckning, faktarutor, beslutsrutor, nyckeltal, tabeller och diagram med figurnummer, källrader och alt-text, sidhuvud och sidfot. Bygger färdiga .docx-filer från en JSON-specifikation eller ett Markdown-utkast, fungerar med organisationens Word-mall eller grafiska profil, gör om en presentation till ett sammanfattande dokument och granskar befintliga dokument för tillgänglighet och struktur. Används när någon vill "göra rapporten snyggare", "sätta layouten", "göra ett visuellt beslutsunderlag", "skapa en Word-mall", "göra om bildspelet till en rapport" eller "kolla att dokumentet är tillgängligt". Skriver inte själva innehållet – det gör rapportskrivning, beslutsunderlag och tjansteskrivelse – och hittar aldrig på siffror.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Dokumentdesign och rapportlayout i Word

Produktionsskill för dokumentets form: hur en färdig eller nästan färdig text blir ett läsbart, tillgängligt och enhetligt Word-dokument. Skillen bygger dokumentet med formatmallar i stället för direktformatering, så att mottagaren kan fortsätta arbeta i Word, och granskar strukturen innan leverans.

## När skillen passar – och inte

Passar för:
- **Rapportlayout:** omslag, innehållsförteckning, numrerade rubriker, sidhuvud och sidfot, tabeller, figurer och noter.
- **Visuella beslutsunderlag:** förslag till beslut i en beslutsruta, nyckeltal överst, alternativ i en jämförelsetabell, ett eller två diagram och tydliga konsekvenser.
- **Word-mallar:** en mall med formatmallar för en organisation eller en dokumenttyp. Profilen tas från `grafisk-profil`.
- **Presentation till dokument:** ett bildspel blir ett sammanfattande dokument med löptext, tabeller och diagram.
- **Granskning** av befintliga dokument: struktur och tillgänglighet.

Passar inte, eller bara tillsammans med andra skills:
- **Innehållet:** disposition, argumentation och slutsatser i en rapport (`rapportskrivning`), beslutsunderlagets sakinnehåll och alternativanalys (`beslutsunderlag`) och tjänsteskrivelsens formkrav (`tjansteskrivelse`). Dokumentdesign tar deras text och ger den form. Kommunens fastställda mall för tjänsteskrivelser gäller alltid före denna skills layout.
- **Diagrammens innehåll och val av diagramtyp** (`statistikvisualisering`, `avancerade-diagram`) och **presentationer** (`presentationsdesign`).
- **Tillgänglighetsgranskning för publicering** och PDF/UA-kontroll (`tillganglighetsgranskning`). Skriptet här gör en strukturell förkontroll.
- **Klarspråk** i själva texten (`klarsprak`).

## Grundregler

1. **Hitta aldrig på innehåll eller siffror.** Värden i nyckeltal, tabeller och diagram kommer bara från användarens underlag eller en angiven källa. Saknas ett värde, skriv "..", lämna platsen synligt tom eller fråga. Fyll aldrig ut med rimliga tal eller exempeltext. Exempel och demonstrationer märks som fiktiva.
2. **Formatmallar, inte direktformatering.** Rubriker är Rubrik 1–3, brödtext är Normal, och faktarutor, källrader och figurtexter har egna formatmallar. Mottagaren ska kunna byta utseende genom att ändra mallen.
3. **Tillgängligt från början.** Rubrikhierarkin hoppar inte över nivåer. Varje bild och diagram har alt-text, tabeller har upprepad rubrikrad och inga sammanslagna celler, dokumentet har titel och språk (sv-SE), och färg är aldrig enda bäraren av information. Kontrast minst 4,5:1 för text.
4. **Källa vid varje siffra.** Tabeller och diagram har källrad. Hämtade data anges med källa och datum.
5. **Organisationens mall eller profil går före** skillens egna designuttryck. Använd aldrig en annan organisations profil eller logotyp, och antyd inte att någon myndighet eller leverantör står bakom dokumentet.

## Arbetsgång

Skala efter uppgiften. **Snabb:** bygg från ett Markdown-utkast med standarduttrycket. **Standard:** alla steg. **Fördjupad:** egen mall eller profil, flera dokumenttyper och manuell granskning i Word och som PDF.

1. **Klargör dokumenttyp, mottagare och form.** Vad är det för dokument? Vem läser det och hur – på skärm, utskrivet eller som PDF på webben? Finns en mall eller grafisk profil? Krävs innehållsförteckning (oftast från fyra huvudrubriker) och omslag?
2. **Välj designuttryck** om organisationen saknar mall. Se tabellen nedan och `references/layoutprinciper.md`.
3. **Strukturera innehållet i block.** Använd rubriker, stycken, listor, faktaruta, beslutsruta, nyckeltal, tabell, diagram, bild, citat, innehållsförteckning och sidbrytning. Ett visuellt beslutsunderlag börjar med sammanfattning, nyckeltal och förslag till beslut på första sidan. Ett bildspel blir dokument: rubriken på varje bild blir en mening i texten, punktlistor skrivs om till stycken, och bara de diagram som bär budskapet behålls. Se `references/layoutprinciper.md`.
4. **Skriv specifikationen** som JSON eller Markdown. Formatet finns i `references/spec-format.md`. Ange alt-text som säger vad diagrammet visar, inte bara vad det är.
5. **Bygg dokumentet** och läs varningarna.
6. **Granska** med granskningsskriptet och mot `references/kvalitetskriterier.md`. Åtgärda alla FEL.
7. **Leverera** dokumentet, en kort beskrivning av vad som gjorts och vad som återstår manuellt (uppdatera fält, kontrollera sidbrytningar, exportera PDF).

::: plattform cli
### Skripten i CLI-miljöer

```bash
python scripts/bygg_dokument.py underlag.md --ut rapport.docx
python scripts/bygg_dokument.py spec.json --ut beslutsunderlag.docx --uttryck institutionell
python scripts/bygg_dokument.py spec.json --ut rapport.docx --profil profil.json   # profil från grafisk-profil
python scripts/bygg_dokument.py spec.json --ut rapport.docx --mall organisationsmall.dotx
python scripts/bygg_dokument.py --exempel > spec.json                               # startpunkt
python scripts/granska_docx.py rapport.docx            # --json för maskinläsbart resultat
```

Med `--mall` behålls mallens formatmallar, tema, marginaler, sidhuvud och sidfot. Skriptet lägger bara till de formatmallar som saknas, till exempel för faktaruta och källrad. Med `--profil` skrivs profilens färger och typsnitt både till formatmallarna och till dokumentets Office-tema.

Titta på resultatet innan du lämnar över. Om LibreOffice finns kan dokumentet renderas till PDF (`soffice --headless --convert-to pdf`) och sedan till PNG för en visuell kontroll. Annars: kontrollera strukturen med granskningsskriptet och be användaren öppna filen i Word.
:::

::: plattform m365
### I Microsoft 365 Copilot

- **Copilot Chat, agenter och Cowork:** kör skripten i kodmiljön. python-docx och matplotlib behövs. Om python-docx saknas: leverera specifikationen och en disposition med formatmallar som text, och säg att ingen fil har skapats. Filerna finns bara under sessionen – be användaren ladda ner dem.
- **Word:** egna skills har inget dokumenterat stöd i Word. Skillen ger i stället steg och färdiga uppmaningar som användaren klistrar in i Copilot i Word. Se `references/copilot-i-word.md`.
:::

**Utan kodkörning:** bygg ingen fil och påstå inte att en fil finns. Leverera i stället dispositionen med formatmall per rubrik och block, texten till faktarutor och beslutsruta, tabeller i Markdown med källrad, alt-texter, en lista över formatmallar med typsnitt, storlek och färg för valt uttryck, och en färdig specifikation som kan köras senare.

## Designuttryck

| Uttryck | Passar för | Kännetecken |
|---|---|---|
| institutionell | Beslutsunderlag, tjänsteskrivelsebilagor, årsrapporter | Lugn, sans-serif, numrerade rubriker, tydliga rutor |
| redaktionell | Populärversioner, magasinliknande rapporter | Större rubriker, mer luft, serif i rubriker |
| vetenskaplig | Utredningar, metodrapporter, kortrapporter med data | Serif i rubriker, svart text, täta tabeller, noter |
| pedagogisk | Vägledningar, informationsmaterial | Större brödtext, mer radavstånd, gärna faktarutor |
| minimalistisk | Korta PM, strategier | Få element, mycket vitt, återhållen färg |
| datadriven | Uppföljningar, statistikrapporter | Nyckeltal, många tabeller och diagram, smala marginaler |

Rubrikfärgen sänks automatiskt till textfärg om kontrasten understiger 4,5:1.

## Leverans

- **Word-dokument (.docx)** med dokumentegenskaper (titel, författare, nyckelord), språk sv-SE, formatmallar, numrerade rubriker och innehållsförteckning (som fält) när det behövs. Sidhuvud och sidfot har sidnummer "Sida X av Y". Figurer och tabeller har nummer (SEQ-fält), källrad och alt-text, och tabellerna har upprepad rubrikrad.
- **Granskningsrapport** från `scripts/granska_docx.py`: fel, varningar och upplysningar.
- **Kort följebrev:** vad som byggts, vad som är fiktivt eller saknas, och manuella steg. Fälten uppdateras när dokumentet öppnas i Word (bekräfta frågan, eller tryck F9). Kontrollera sidbrytningar och exportera PDF med "Dokumentstrukturtaggar för tillgänglighet".

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst:
- 0 fel i granskningsskriptet;
- rubrikhierarkin utan hopp;
- alt-text på alla bilder och diagram;
- källrad vid varje tabell och diagram;
- inga påhittade värden;
- titel och språk satta;
- inga tomma stycken som avstånd;
- beslutsrutan innehåller exakt de att-satser som användaren gett.

## Mänsklig granskning

- Handläggaren eller författaren kontrollerar att alla siffror, att-satser och citat stämmer mot underlaget. Skillen ändrar inte innehållet, men layouten kan framhäva fel saker.
- Kommunikatören kontrollerar mot organisationens grafiska profil och mall.
- Inför webbpublicering görs en tillgänglighetskontroll av den färdiga PDF:en (`tillganglighetsgranskning`). Lagen om tillgänglighet till digital offentlig service gäller dokument som publiceras på webben.

## Referensfiler

- `references/layoutprinciper.md` – typografi, hierarki, luft, rutor, tabeller och diagram i dokument, visuella beslutsunderlag och presentation till dokument. Läs vid steg 2–3.
- `references/spec-format.md` – alla fält och blocktyper i JSON och Markdown med exempel. Läs vid steg 4.
- `references/kvalitetskriterier.md` – checklista för struktur, tillgänglighet, källor och utskrift. Läs vid steg 6.
::: plattform m365
- `references/copilot-i-word.md` – vad Copilot i Word kan göra, färdiga uppmaningar och manuella steg för formatmallar, figurtexter och innehållsförteckning.
:::
- `scripts/bygg_dokument.py` och `scripts/granska_docx.py` – skripten (python-docx; matplotlib för diagram). `scripts/aiv_design.py` – gemensamma designtokens och kontrastberäkning.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer, gäller alltid.

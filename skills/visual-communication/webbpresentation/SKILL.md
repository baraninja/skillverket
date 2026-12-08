---
name: webbpresentation
description: Bygger presentationer och datadrivna berättelser som en enda fristående HTML-fil – helskärmsbildspel med tangentbords- och pekstyrning, förloppsindikator, stegvis visning, avsnittsöversikt, talarvy med anteckningar och timer, räknande nyckeltal, SVG-diagram från data och utskrift till PDF, eller scrollytelling där en klistrad grafik byter tillstånd medan läsaren rullar. Inga CDN, externa typsnitt eller nätverksanrop; följer prefers-reduced-motion och WCAG 2.2. Används när någon vill ha "en presentation i webbläsaren", "HTML-presentation", "keynote som webbsida", "scrollytelling", "datastory", "interaktiv rapportsammanfattning" eller "något snyggare än PowerPoint till konferensen". Hittar aldrig på siffror.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Webbpresentationer och scrollytelling

Produktionsskill för presentationer och berättelser som visas i webbläsaren: en fil som går att mejla, lägga på intranätet eller visa från en dator utan internet.

## När skillen passar – och inte

Passar för:
- **Bildspel i webbläsaren** – konferens-keynotes, rapportlanseringar och presentationer som ska kunna delas som länk eller fil och fungera på alla enheter.
- **Scrollytelling** – datadrivna berättelser där läsaren rullar i egen takt och ett diagram förändras steg för steg: rapportsammanfattningar, statistiknyheter, årsredovisningens höjdpunkter.

Passar inte, eller bara som komplement:
- Presentationer som ska redigeras av andra i PowerPoint eller följa organisationens PowerPoint-mall – använd `presentationsdesign`.
- Avancerade interaktiva diagram, dashboards och kartor – `statistikvisualisering`, `dashboarddesign`, `kartvisualisering`.
- Publicering på en offentlig webbplats utan granskning: sidan behöver tillgänglighetsgranskas (`tillganglighetsgranskning`) och följa webbplatsens publiceringsregler.

## Grundregler

1. **Hitta aldrig på fakta.** Varje siffra kommer från användarens underlag eller en angiven källa och har källrad. Saknas data: säg det och lämna en markerad lucka.
2. **En fil, inga beroenden.** Allt – CSS, skript, diagram, bilder – ligger i filen. Inga CDN, inga externa typsnitt, ingen spårning, inga nätverksanrop. Filen ska fungera offline.
3. **Innehållet fungerar utan rörelse.** Animationer och räknare är förstärkning. Med `prefers-reduced-motion`, med JavaScript avstängt eller utskrivet ska allt innehåll gå att läsa.
4. **Tillgängligt från början.** Semantiska rubriker, synlig fokusmarkering, tangentbordsstyrning, skärmläsarmeddelanden vid bildbyte, datatabell bakom varje diagram och kontrast enligt WCAG 2.2.
5. **Budskap före effekt.** Samma berättarregler som för presentationer: budskapsrubriker, en idé per bild eller steg, källor synliga.

## Arbetsgång

Skala efter uppgiften. **Snabb:** bildspel från en befintlig bildplan. **Standard:** storyline, specifikation, byggd fil, granskning. **Fördjupad:** scrollytelling med flera grafiska sekvenser, egen profil, test med skärmläsare och på mobil.

1. **Klargör uppdraget.** Ska det visas av en talare (bildspel) eller läsas i egen takt (scrollytelling)? Var visas det (konferensskärm, intranät, mejl, mobil)? Mottagare, tid, underlag, grafisk profil.
2. **Skriv storylinen.** Budskapsrubriker och bildplan som i `presentationsdesign`. För scrollytelling: dela berättelsen i sekvenser där en grafik förändras i 3–6 steg – se `references/scrollytelling.md`.
3. **Välj uttryck och rörelse.** `cinematisk` för keynotes, `redaktionell` för datastories, `minimalistisk` eller `institutionell` för sakligt material. Rörelse `ingen`, `subtil` eller `uttrycksfull` (se `references/design-och-rorelse.md`).
4. **Skriv specifikationen** enligt `references/specifikation.md` – med data, källor och talaranteckningar.
5. **Bygg** (se plattformsavsnitten).
6. **Granska** mot `references/kvalitetskriterier.md`: innehåll, källor, tangentbord, skärmläsare, reducerad rörelse, mobil och utskrift.

::: plattform cli
### Bygga i CLI-miljöer

```bash
python scripts/bygg_webbpresentation.py spec.json --out presentation.html
python scripts/bygg_webbpresentation.py artikel.json --out artikel.html          # "lage": "scrollytelling"
python scripts/bygg_webbpresentation.py spec.json --out sakligt.html --uttryck institutionell --motion ingen
python scripts/bygg_webbpresentation.py spec.json --out profil.html --profil var-profil.json
python scripts/bygg_webbpresentation.py --layouter
```

Granska alltid resultatet visuellt. Rendera med headless Chrome (`--headless=new --screenshot --window-size=1600,900`). I bildspelsläget visar adressen `fil.html?alla#5` bild 5 med alla steg synliga och utan rörelse – praktiskt för skärmbilder. Scrollytelling kräver en webbläsare som kan rulla (t.ex. Chrome DevTools-protokollet eller manuell granskning); kontrollera varje steg och en smal skärm (cirka 400 px). Testa tangentbordet (pilar, O, S, F, Esc) och utskrift till PDF.
:::

::: plattform m365
### I Microsoft 365 Copilot

**Copilot Chat, agenter och Cowork** – kör `scripts/bygg_webbpresentation.py` i kodmiljön (bara Pythons standardbibliotek, inget nätverk). HTML-filen finns bara under sessionen – be användaren ladda ner den och öppna den i webbläsaren. Granska innehållet genom att läsa specifikationen och skriptets utskrift (kontrast, externa resurser, varningar); be användaren titta på resultatet.

**PowerPoint, Word och Excel** – stöds inte. Behövs en presentation i PowerPoint: använd `presentationsdesign`.
:::

**Utan kodkörning** (nivå 2): leverera storyline, bildplan eller scrollsekvenser med text per steg, diagramdata med källor och en färdig specifikation som kan byggas senare. Säg att ingen fil har skapats.

## Lägen och innehåll

| Läge | Innehåll | Styrning |
|---|---|---|
| `bildspel` | 13 layouter: titel, avsnitt, punkter, stort-tal, nyckeltal, diagram (stapel, liggande, linje), citat, jämförelse, tidslinje, process, bild, sammanfattning, avslutning | Pilar, mellanslag, svep, klick; O översikt; S talarvy med timer; F helskärm; ? hjälp; utskrift en bild per sida |
| `scrollytelling` | Inledning, textavsnitt, stora tal, helbilder och scrollsekvenser där ett diagram visar fler år, markerar kategorier eller får noteringar steg för steg | Rullning; förloppsindikator; skärmläsarmeddelande när grafiken byter tillstånd |

## Leverans

- HTML-filen och en kort följetext: storyline, källor, designval, hur man styr presentationen och vad som bör granskas.
- Specifikationen (JSON) så att filen kan byggas om när data uppdateras.
- Vid publicering: påminnelse om tillgänglighetsgranskning och webbplatsens regler.

## Mänsklig granskning

- Den som äger data kontrollerar siffror, källor och formuleringar.
- Inför publicering på webben: tillgänglighetsgranskning med tangentbord och skärmläsare och kontroll på mobil (`tillganglighetsgranskning`). Lagen om tillgänglighet till digital offentlig service gäller för offentliga webbplatser.
- Talaranteckningar finns i filen och kan läsas av den som öppnar den – skriv inget där som inte tål att spridas.

## Referensfiler

- `references/scrollytelling.md` – när scrollytelling passar, sekvenser och steg, diagramtillstånd, text i steg, mobil och tillgänglighet. Läs vid steg 2.
- `references/design-och-rorelse.md` – uttryck, typografi och färg för webben, rörelse och `prefers-reduced-motion`, räknare, fragment och övergångar. Läs vid steg 3.
- `references/specifikation.md` – JSON-specifikationen för båda lägena med alla layouter och fält. Läs vid steg 4.
- `references/kvalitetskriterier.md` – checklista för innehåll, tillgänglighet, rörelse, teknik och publicering. Läs vid steg 6.
- `scripts/bygg_webbpresentation.py` – skriptet (Pythons standardbibliotek och `scripts/aiv_design.py`).
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer, gäller alltid.

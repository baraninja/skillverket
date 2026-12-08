---
name: projektplanering
description: Tar fram projektdirektiv och projektplan för offentlig verksamhet – syfte, effektmål och projektmål, avgränsning, leveranser, arbetsnedbrytning (WBS), tidplan och milstolpar, resurser, budget, projektorganisation med beställare, styrgrupp och projektledare, risker, kommunikation, kvalitet och överlämning till linjen. Används när någon ska starta, planera eller omplanera ett projekt, skriva ett projektdirektiv eller en projektplan, sätta mål för ett utvecklingsarbete eller förbereda ett styrgruppsmöte. Tar hänsyn till politiska beslut, upphandlingens ledtider, MBL, dataskydd och tillgänglighet.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.1
  language: sv
---

# Projektplanering

Hjälper dig att planera ett projekt så att det har ett tydligt syfte, realistiska ramar och en mottagare i linjen – med rätt detaljnivå för projektets storlek.

## När skillen passar

- Projektdirektiv (beställarens uppdrag) eller projektplan (projektledarens svar) ska tas fram eller granskas.
- Ett projekt behöver mål, avgränsning, tidplan, budget eller organisation.
- Omplanering efter förseningar eller ändrade förutsättningar.
- Förberedelse av beslutspunkter (start, fortsättning, avslut) och styrgruppsunderlag.

**Inte för:** nyttoanalys och nyttorealisering i detalj (`nyttorealisering`), prioritering mellan flera projekt (`prioriteringsmatris`, `portfoljstyrning`), riskanalys i djupet (`riskanalys`), kommunikationsplan (`kommunikationsplanering`), upphandlingsdokument (`upphandlingsforberedelse`, `kravspecifikation`), utvärdering av avslutade projekt (`projektutvardering`), förändringsarbete med människor i fokus (`forandringsledning`), bemanningsplanering i linjen (`resursplanering`).

## Grundregler

1. **Syftet före planen.** Ett projekt utan förankrat syfte och beställare ska inte detaljplaneras. Fråga efter beslutet som ligger till grund (politiskt beslut, uppdrag i verksamhetsplan, regleringsbrev) och vem som äger effekten.
2. **Effektmål ägs av linjen.** Skilj effektmål (den nytta verksamheten ska uppnå, ofta efter projektets slut) från projektmål (det projektet levererar inom tid, kostnad och kvalitet). Projektledaren kan inte ansvara för effektmål.
3. **Realism före optimism.** Ange antaganden bakom tider och kostnader, och bygg in ledtider som projektet inte styr: politiska beslut, upphandling, MBL-förhandling, dataskyddsbedömning, IT-säkerhetsgranskning.
4. **Hitta inte på siffror.** Budget, timpriser och tider ska komma från användaren eller tydligt markeras som exempel eller antaganden.

## Arbetsgång

### 1. Skala planen

| Projekt | Leverans |
|---|---|
| Litet (några veckor, en enhet) | Enkel projektplan på 1–2 sidor: syfte, mål, leveranser, tidplan, ansvar, risker. |
| Medelstort (månader, flera enheter) | Direktiv + projektplan enligt `templates/projektplan.md`, styrgrupp, beslutspunkter. |
| Stort eller politiskt beslutat (år, upphandling, flera organisationer) | Fullständig plan med delprojekt, nyttorealiseringsplan, riskregister, kommunikationsplan, kvalitetsplan, överlämningsplan. Hänvisa till organisationens projektmodell. |

Fråga om organisationen har en egen projektmodell (t.ex. PROPS, PM3, PRINCE2 eller en lokal modell). Följ den i så fall – skillen ersätter den inte. Ramverken nämns som exempel, inte som rekommendation.

### 2. Bakgrund, syfte och mål

- **Bakgrund:** problemet eller möjligheten, och beslutet som ger uppdraget.
- **Syfte:** varför projektet finns – vilken nytta.
- **Effektmål:** förändring i verksamheten eller för invånarna. Mätbar med indikator, nuläge (baslinje) och tidpunkt. Ägare i linjen.
- **Projektmål:** vad som ska levereras, när och till vilken kostnad och kvalitet.

Pröva målen: Är de mätbara? Finns baslinje? Är de rimliga givet resurserna? Hänger projektmålen logiskt ihop med effektmålen? Se `references/metodik.md` avsnitt 1.

### 3. Avgränsning och leveranser

Ange vad som ingår och uttryckligen inte ingår, beroenden till andra projekt och system, och leveranser med acceptanskriterier och mottagare.

### 4. Arbetsnedbrytning och tidplan

- Bryt ned leveranserna i arbetspaket (WBS) – leveransorienterat, inte aktivitetslistor. Varje paket har ansvarig och tydligt resultat.
- Sätt milstolpar och beslutspunkter (t.ex. start, efter förstudie, före upphandling, före driftsättning, avslut).
- Lägg in externa ledtider (se `references/svensk-kontext.md`) och identifiera kritisk linje på en övergripande nivå.
- Ge intervall eller ange osäkerhet när underlaget är tunt – inte exakta datum som ser säkrare ut än de är.

### 5. Resurser och budget

Resurser per roll och period, vem som lånar ut dem (linjechefers åtagande), interna och externa kostnader, investering kontra drift, och förvaltningskostnader efter projektet. Ange osäkerhet och reserv. Räkna bara med siffror från underlaget; markera antaganden.

### 6. Organisation

Beställare/projektägare (äger syfte och effektmål), styrgrupp (beslutar vid beslutspunkter och avvikelser), projektledare (leder genomförandet inom ramarna), projektgrupp, referensgrupp (råd, inte beslut), mottagare i linjen och förvaltning. Ange beslutsmandat och toleranser – vad projektledaren får besluta själv. Se `references/metodik.md` avsnitt 3.

### 7. Risker, kommunikation och kvalitet

- Risker: de 5–10 viktigaste, med sannolikhet och konsekvens i grov skala, åtgärd och ägare. Fördjupning: `riskanalys`.
- Kommunikation: målgrupper, budskap, kanaler och ansvar på övergripande nivå. Fördjupning: `kommunikationsplanering`.
- Kvalitet: hur leveranser granskas och godkänns, inklusive tillgänglighet, dataskydd och informationssäkerhet.

### 8. Avslut och överlämning

Planera överlämningen från start: vem tar emot, vilka förvaltningsresurser behövs, hur effekthemtagningen följs upp efter projektet, slutrapport och erfarenhetsåterföring.

## Visuell produktion

Tidplaner som Gantt-schema eller roadmap kan ritas med `visuella-diagram`. Uppföljningsark kan byggas med `excel-rapport`.

## Leverans

Använd `templates/projektplan.md` eller `templates/projektdirektiv.md`. Leverera ett utkast med markerade luckor ("[uppgift saknas – ange ...]") i stället för påhittade uppgifter. Avsluta med en kort lista över de viktigaste öppna frågorna till beställaren.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst: effektmål och projektmål är åtskilda; varje effektmål har ägare i linjen; externa ledtider finns med; budget och tider bygger på underlag eller är märkta som antaganden; överlämning till linjen är planerad.

## Mänsklig granskning

Ange att: (1) beställaren ska bekräfta syfte, mål och avgränsning, (2) ekonomi eller controller bör granska budgeten, (3) upphandlare, dataskyddsombud, informationssäkerhet och HR (MBL) ska tillfrågas om projektet berör deras områden, (4) styrgruppen eller den som har mandat fattar beslut om start.

## Referensfiler

- `references/metodik.md` – mål, WBS, tidplan, projektorganisation, beslutspunkter, vanliga fel.
- `references/svensk-kontext.md` – politiska beslut, upphandling, MBL, GDPR, tillgänglighet, arkiv och offentlighet.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/projektdirektiv.md` och `templates/projektplan.md` – mallar.
- `examples/exempel.md` – exempel: digital ansökan om parkeringstillstånd.
- `references/kallor.md` och `references/ai-verkstaden-principer.md`.

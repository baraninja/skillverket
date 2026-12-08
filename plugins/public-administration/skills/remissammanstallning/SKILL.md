---
name: remissammanstallning
description: Sammanställer och analyserar inkomna remissvar – från remissregister och kodning av varje instans ställning per förslag (tillstyrker, delvis, avstyrker, ej yttrat) till tematisk analys av argument, ordagranna citat med spårbarhet och en sammanfattning av remissutfallet för departement, förvaltning eller nämnd. Används när någon säger "sammanställ remissvaren", "remissammanställning", "vad tyckte remissinstanserna", "remissutfall", "hur många stödde förslaget" eller har fått många yttranden på en översiktsplan, ett program eller ett lagförslag. Varnar för att antal svar inte är vikt och hittar aldrig på instansers ståndpunkter.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Remissammanställning och remissanalys

Gör många remissvar överblickbara utan att förvränga dem: vem som tyckte vad om vilket förslag, med vilka argument – spårbart till varje svar.

## När skillen passar

- En utredning, ett departement, en myndighet eller en kommun har fått in remissvar och behöver en sammanställning eller en remissammanfattning.
- Någon vill veta hur remissutfallet ser ut för ett visst förslag ("vilka var kritiska till finansieringen?").
- En sammanställning ska föras in i en proposition, ett beslutsunderlag eller en tjänsteskrivelse.
- Granskning av en befintlig sammanställning (stämmer kodningen, saknas instanser, är citaten korrekta?).

**Inte för:** att skriva den egna organisationens remissvar (`remissvar`), allmän tematisk analys av intervjuer eller fritextsvar utanför remissförfarandet (`tematisk-analys`), enkätanalys (`enkatanalys`) eller att bedöma om förslaget är bra (det är beredningens uppgift, se `beslutsunderlag`).

## Grundregler

1. **Hitta aldrig på en instans ståndpunkt.** Varje kodning ska gå att belägga med ett ställe i svaret (sida eller avsnitt). Om svaret är otydligt: koda "oklart" och citera, i stället för att gissa.
2. **Ett tomt svar är inte ett avstyrkande.** Skilj "har inga synpunkter", "yttrar sig inte om förslaget", "inget svar inkommit" och "svar saknas i underlaget".
3. **Antal är inte vikt.** Redovisa fördelningar, men påpeka alltid att instanserna representerar olika intressen, storlek och sakkunskap. Låt aldrig en "majoritet" ersätta en saklig analys.
4. **Citat är ordagranna.** Citera bara text som finns i svaren, markera utelämningar med […] och ange källa (instans, sida).
5. **Redovisa vad du inte har läst.** Om du bara fått ett urval eller om text saknas (inskannade PDF:er), säg det och begränsa slutsatserna.

## Arbetsgång

### 1. Klargör syfte och ambitionsnivå

Fråga efter (eller anta och säg): vem sammanställningen är till för, hur många svar som finns, vilka förslag som ska kodas, och om det finns en mall (t.ex. propositionens avsnitt om remissinstansernas synpunkter).

| Omfattning | Upplägg |
|---|---|
| Fåtal svar (<15) | Läs alla, en tabell instans × förslag, kort sammanfattning per förslag. |
| Medel (15–100) | Remissregister, kodschema per förslag, tematisk analys av argument, kvalitetskontroll av ett stickprov. |
| Många (>100) eller allmänhetens synpunkter | Som ovan, plus stegvis temaarbete med människor som fastställer teman (jfr i.AI:s Consult), dubbelkodning av stickprov och tydlig redovisning av osäkerhet. Kräver normalt verktyg för dokumenthantering. |

### 2. Bygg remissregistret

En rad per remissinstans: id, namn, instanstyp (statlig myndighet, kommun, region, domstol, intresseorganisation, fackförbund, näringsliv, forskning, enskild), på remisslistan ja/nej, svar inkommit ja/nej, datum, "inga synpunkter" ja/nej, källa (fil/URL, sidantal). Mall i `templates/remissregister.md`. Remisslistan är nämnaren – instanser som inte svarat ska synas.

### 3. Gör kodschemat

Lista förslagen enligt remissunderlagets disposition (avsnitt + kort benämning). För varje förslag och instans koda:

| Kod | Betydelse |
|---|---|
| Tillstyrker | Uttryckligt stöd ("tillstyrker", "ställer sig bakom", "välkomnar") |
| Tillstyrker med invändningar | Stöd med villkor eller ändringskrav |
| Avstyrker | Uttryckligt motstånd |
| Tveksam/oklart | Kritik eller tvekan utan tydligt ställningstagande, eller tvetydig text |
| Inga synpunkter | Instansen anger uttryckligen att den saknar synpunkter (på detta förslag eller helt) |
| Ej yttrat | Instansen kommenterar inte förslaget |

Spara alltid sidhänvisning och ett kort ordagrant belägg per kodning. Kodregler och gränsfall: `references/metodik.md` avsnitt 2.

### 4. Analysera argumenten tematiskt

Per förslag: samla skälen för och emot och gruppera dem i teman (t.ex. kostnader, genomförbarhet, rättssäkerhet, självstyrelse, målgruppseffekter). Ange vilka instanser och instanstyper som bär varje tema. Lyft särskilt:
- argument från instanser med särskild sakkunskap eller ansvar för frågan (t.ex. tillsynsmyndigheten, domstolar om rättssäkerhet),
- nya fakta eller konsekvenser som utredningen inte tog upp,
- alternativa förslag.
Metod och koppling till tematisk analys: `references/metodik.md` avsnitt 3.

### 5. Skriv sammanfattningen

Per förslag: utfall i ord ("En majoritet av de kommuner som yttrat sig tillstyrker; flera myndigheter med tillsynsansvar avstyrker"), de viktigaste argumenten och vilka som framför dem, samt särskilda synpunkter. Använd neutralt språk och samma referatform för för- och motargument. Undvik procent när antalet är litet. Mall: `templates/sammanfattning.md`.

### 6. Kvalitetskontroll och spårbarhet

Gör en spårbarhetstabell (påstående i sammanfattningen → instanser → sida). Kontrollera ett stickprov av kodningarna mot originalsvaren och redovisa avvikelser. Checklista: `references/kvalitetskriterier.md`.

## Verktyg

- **Med dokumentläsning eller kodexekvering:** läs alla svar, bygg registret som tabell (CSV/kalkylblad), redovisa vilka filer som inte gick att läsa.
- **Med tillgång till en remissdatabas (t.ex. en MCP-tjänst för regeringen.se/remisser):** hämta remisslista och svar, men redovisa täckningen. "Inget publicerat remissvar" betyder inte att instansen inte svarade.
- **Utan verktyg:** arbeta bara med de svar användaren klistrar in, och säg uttryckligen att sammanställningen gäller dessa. Leverera annars mallar och kodschema.
- Påstå aldrig att alla svar har lästs om du inte har gjort det.

## Leverans

1. Kort sammanfattning av remissutfallet (fristående, högst en sida).
2. Remissregister med svarsfrekvens per instanstyp.
3. Kodningstabell instans × förslag med belägg.
4. Tematisk redovisning per förslag med representativa citat.
5. Spårbarhetstabell och metodbeskrivning (kodregler, vem som kodat, stickprov, begränsningar).

## Mänsklig granskning

1. **Handläggare med sakkunskap** kontrollerar kodningen mot originalsvaren – minst ett stickprov, och alla avstyrkanden och oklara fall.
2. **Ansvarig för beredningen** bedömer hur synpunkterna ska vägas; AI-sammanställningen gör ingen sådan viktning.
3. **Citatkontroll** mot original före publicering eller före användning i en proposition eller ett beslutsunderlag.
4. Vid känsliga ärenden: **jurist eller registrator** bedömer om svar från enskilda innehåller personuppgifter som inte bör återges.

## Referensfiler

- `references/metodik.md` – remissregister, kodregler och gränsfall, tematisk analys, viktning, AI-stöd i stor skala. Läs vid steg 2–5.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan, kända felrisker, informationssäkerhet.
- `templates/remissregister.md` – mall för register och kodningstabell.
- `templates/sammanfattning.md` – mall för sammanfattning per förslag och spårbarhetstabell.
- `examples/exempel.md` – exempel: sammanställning av 24 remissvar på ett regionalt trafikförsörjningsprogram.
- `references/kallor.md` – källor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

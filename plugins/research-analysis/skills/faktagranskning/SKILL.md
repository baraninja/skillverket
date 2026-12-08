---
name: faktagranskning
description: Faktagranskar påståenden i texter – rapporter, pressmeddelanden, tal, debattartiklar, nämndunderlag och AI-genererad text. Plockar ut kontrollerbara påståenden, prioriterar vad som är värt att granska, spårar varje påstående till förstahandskällan, kontrollerar siffror och statistik (bas, period, definition), citat och lagrum, och ger ett utlåtande per påstående på en fast skala (stämmer, stämmer delvis, saknar stöd, felaktigt, går inte att kontrollera) med dokumentation. Används när någon vill "faktakolla", "kontrollera siffrorna", "stämmer det här?", "granska innan publicering", "verifiera källorna i rapporten" eller "kolla vad AI:n har skrivit". Fungerar med och utan webbsökning och påstår aldrig att en kontroll är gjord när den inte är det.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Faktagranskning

Kontrollerar om påståenden i en text håller – ett påstående i taget, med spårbar dokumentation och ett utlåtande som inte är starkare än underlaget.

## När skillen passar

- Granskning före publicering eller beslut: rapport, pressmeddelande, webbtext, tal, tjänsteskrivelse.
- Kontroll av siffror och statistik i en text ("ökade med 40 procent", "var tredje elev").
- Kontroll av citat, lagrum, årtal, organisationsnamn och hänvisningar.
- Granskning av AI-genererad text där fakta och källor kan vara påhittade.

**Inte för:** bedömning av en källas trovärdighet i allmänhet (använd `kallkritik`), sammanställning av forskningsläget (`forskningsoversikt`), granskning av referenslistor i stor skala (`referensgranskning`), rättslig bedömning av ett ärende (`rattsutredning` eller jurist), datakvalitet i ett helt dataset (`datakvalitetsgranskning`) eller egen statistisk analys (`statistisk-analys`).

## Grundregler

1. **Ett utlåtande kräver en kontroll.** Sätt "stämmer" eller "felaktigt" bara när du har jämfört påståendet med en källa – i användarens underlag eller hämtad med verktyg i den här sessionen. Annars är utlåtandet "går inte att kontrollera (här)" med en beskrivning av hur kontrollen görs.
2. **Förstahandskällan går före.** Gå till ursprunget: statistikdatabasen, lagtexten, originalrapporten, den inspelade talet. En nyhetsartikel som återger en siffra är inte belägg för siffran.
3. **Din egen kunskap är inte en källa.** Allmän kunskap får användas för att *misstänka* fel och peka på var kontrollen ska göras, inte för att fälla eller fria ett påstående. Märk sådana iakttagelser "att kontrollera".
4. **Granska påståendet, inte avsändaren.** Samma krav oavsett vem som har sagt det. Tillskriv inte avsikter ("vilseleder medvetet").

## Arbetsgång

### 1. Klargör uppdraget och välj nivå

Fråga (bara om det saknas): vad ska texten användas till, vilken del ska granskas, finns tillgång till underliggande källor, och när ska det vara klart?

| Nivå | När | Omfattning |
|---|---|---|
| Snabb | Kort text, ett fåtal påståenden, tidspress | Granska de 3–5 mest betydelsefulla påståendena |
| Standard | Rapport eller pressmeddelande före publicering | Alla kontrollerbara påståenden med hög eller medel prioritet |
| Fördjupad | Underlag inför viktigt beslut, känslig publicering | Alla påståenden, dubbelkontroll av siffror, granskningslogg |

### 2. Plocka ut påståenden

Bryt ner texten i enskilda, kontrollerbara påståenden. Skilj på:
- **Faktapåståenden** (kontrollerbara): siffror, händelser, citat, lagrum, jämförelser, orsakssamband.
- **Värderingar och åsikter** (inte kontrollerbara som fakta): "en viktig satsning". Märk dem men granska dem inte, utom om de vilar på ett dolt faktapåstående.
- **Prognoser**: kan inte vara sanna eller falska i dag, men antagandena och källan kan granskas.

Skriv om varje påstående så att det blir entydigt (vem, vad, när, var, mått). Se `references/metodik.md` avsnitt 1.

### 3. Prioritera

Bedöm varje påstående på tre frågor: Är det centralt för textens slutsats? Skulle ett fel få konsekvenser (beslut, förtroende, enskilda)? Finns det tecken på att det kan vara fel (rund siffra, stor förändring, ingen källa, "enligt forskningen")? Granska i prioritetsordning och säg vilka som inte granskades.

### 4. Spåra och kontrollera

För varje påstående:
1. Identifiera vilken typ av källa som kan avgöra det (se metodtabellen nedan).
2. Hitta förstahandskällan. Med webbverktyg: sök, öppna och läs själva källan, notera URL och datum. Utan verktyg: ange exakt var kontrollen görs (databas, tabell, dokument, paragraf).
3. Jämför påståendet med källan punkt för punkt: värde, enhet, period, population, definition, sammanhang.
4. Notera avvikelser, även små, och om avvikelsen ändrar innebörden.

### 5. Sätt utlåtande

Använd skalan i `references/metodik.md` avsnitt 4 – definitionerna är fasta:

| Utlåtande | Kort definition |
|---|---|
| Stämmer | Överensstämmer med förstahandskälla i allt väsentligt |
| Stämmer delvis | Kärnan stämmer men något väsentligt saknas, är förenklat eller tas ur sitt sammanhang |
| Saknar stöd | Ingen källa bekräftar påståendet, men det har inte heller visats vara fel |
| Felaktigt | Förstahandskälla visar att påståendet är fel |
| Går inte att kontrollera | Kan inte avgöras med tillgängliga källor eller verktyg (ange varför) |

Ge alltid en motivering på en till tre meningar och, vid fel, en föreslagen korrekt formulering med källa.

## Metodval

| Påståendetyp | Kontrollera mot | Vanliga fallgropar |
|---|---|---|
| Statistik, nyckeltal | Statistikmyndighetens databas (SCB, Kolada, Socialstyrelsen m.fl.), originaltabell | Bas och nämnare, period, definition, procent kontra procentenheter, revideringar |
| Lagrum, regler | Gällande lydelse i SFS (riksdagen.se) eller EUR-Lex | Upphävd eller ändrad lydelse, fel paragraf, föreskrift förväxlad med lag |
| Citat | Original (inspelning, protokoll, skrift) | Förkortat, översatt, ur sitt sammanhang, felaktigt tillskrivet |
| Forskningsresultat | Originalstudien eller systematisk översikt | Enstaka studie framställd som konsensus, relativ effekt framställd som absolut |
| Organisationer, namn, datum | Officiell webbplats, register | Namnbyten och sammanslagningar (t.ex. MSB → MCF 2026) |
| Bild, video | Ursprunglig publicering, omvänd bildsökning | Gammalt material i nytt sammanhang, manipulerat material – se `kallkritik` |
| Orsakssamband | Studiedesign i källan | Samvariation framställd som orsak |

Siffergranskning har en egen checklista i `references/metodik.md` avsnitt 3.

## Med och utan verktyg

- **Med webbsökning eller MCP-verktyg** (t.ex. statistik- eller författningsdatabaser): redovisa för varje kontroll vad du sökte, vilken källa du öppnade, datum och vad källan säger. Ett tomt sökresultat ger "går inte att kontrollera" eller "saknar stöd", aldrig "felaktigt".
- **Utan verktyg:** granska mot användarens underlag och textens inre logik (räknefel, motsägelser, orimliga storleksordningar). Leverera en kontrollplan: per påstående exakt källa att kontrollera mot. Säg tydligt i början att inga externa kontroller har gjorts.
- Fråga innan du skickar opublicerade eller känsliga formuleringar till en extern söktjänst.

## Leverans

1. **Sammanfattning:** antal granskade påståenden per utlåtande, de allvarligaste felen, vad som inte granskades och varför.
2. **Granskningstabell** (mall: `templates/granskningsprotokoll.md`): nr, påstående (ordagrant), typ, prioritet, källa som kontrollerats (med URL/datum eller "ej kontrollerad"), utlåtande, motivering, förslag till rättelse.
3. **Kontrollplan** för det som inte kunde kontrolleras.
4. **Metodnotis:** nivå, verktyg som användes eller saknades, granskningsdatum.

För enkla frågor ("stämmer det att …?") räcker ett kort svar med utlåtande, motivering och källa eller kontrollväg.

## Kvalitetskontroll

Gå igenom `references/kvalitetskriterier.md`. Minst: varje utlåtande har en motivering och en angiven källa eller kontrollväg; inget "stämmer" eller "felaktigt" utan genomförd kontroll; siffror är kontrollerade för bas, period och definition; åsikter är inte granskade som fakta.

## Mänsklig granskning

Ange alltid att:
- en ansvarig person (författaren, kommunikatör eller handläggare) ska gå igenom varje "felaktigt" och "stämmer delvis" och själv öppna källan innan texten ändras eller publiceras,
- statistikuppgifter av betydelse bör stämmas av med en statistiker eller dataansvarig,
- rättsliga hänvisningar bör kontrolleras av jurist när de bär ett beslut,
- granskningen gäller det datum den gjordes – källor revideras.

## Referensfiler

- `references/metodik.md` – påståendeextraktion, prioritering, siffergranskning, utlåtandeskala med definitioner, citat. Läs vid steg 2–5.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/svensk-kontext.md` – svenska förstahandskällor för statistik, lag och offentliga handlingar.
- `references/begransningar.md` – vad AI-stödd faktagranskning inte klarar, särskilt AI-genererad text.
- `templates/granskningsprotokoll.md` – protokoll per påstående.
- `examples/exempel.md` – exempel: pressmeddelande om hemtjänst i Norrby kommun.
- `references/kallor.md` – metodkällor. `references/ai-verkstaden-principer.md` – gemensamma principer.

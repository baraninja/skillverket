# Källor för Remissammanställning och remissanalys

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Tryckfrihetsförordningen (1949:105) – 2 kap. om allmänna handlingars offentlighet**, SFS 1949:105 i senaste lydelse. Riksdagen (SFS 1949:105) (1949) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/
  - Stöder: Var och en har rätt att ta del av allmänna handlingar (2 kap. 1 § TF)
  - Stöder: En handling är allmän om den förvaras hos myndighet och är inkommen eller upprättad (2 kap. 4 § TF)
  - Stöder: AI-genererade utkast och promptloggar kan bli allmänna handlingar
  - Begränsning: Bedömningen av när AI-utkast blir allmänna handlingar saknar etablerad praxis – påståendet är en tolkning.
- **Offentlighets- och sekretesslag (2009:400)**, SFS 2009:400 i senaste lydelse. Riksdagen (SFS 2009:400) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/offentlighets-och-sekretesslag-2009400_sfs-2009-400/
  - Stöder: Sekretess hindrar inte att uppgifter lämnas till en leverantör som endast tekniskt bearbetar eller lagrar dem för myndighetens räkning, under förutsättningar i 10 kap. 2 a § OSL – relevant vid bedömning av externa AI-tjänster
  - Stöder: Statistiksekretess gäller enligt 24 kap. 8 §
  - Begränsning: Ändrades 2026 (prop. 2025/26:191) bl.a. för enskilda huvudmän i skolväsendet.
- **Förordning (EU) 2016/679 – allmän dataskyddsförordning (GDPR)**, Tillämplig sedan 2018-05-25. Europaparlamentet och rådet (2016-04-27) – https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - Stöder: Personuppgifter ska behandlas lagligt, korrekt och öppet, för särskilda ändamål och inte i större omfattning än nödvändigt (artikel 5)
  - Stöder: En konsekvensbedömning krävs när behandling sannolikt leder till hög risk för fysiska personers rättigheter (artikel 35)
  - Stöder: Enskilda har rätt att inte bli föremål för enbart automatiserade beslut med rättsliga följder (artikel 22)
  - Begränsning: Kommissionens digitala omnibus (förslag 2025) kan ändra GDPR – lagstiftningsprocessen pågick 2026-12-08.

## Officiella rekommendationer och vägledningar

- **Svara på remiss – om remisser av betänkanden och andra förslag från Regeringskansliet (SB PM 2021:1, rev. 2026)**, SB PM 2021:1 (rev. februari 2026). PDF – https://www.regeringen.se/contentassets/ee59c69b63014c19a08b0e8ca47334b2/svara-pa-remiss-pm2021_1-rev-2026.pdf. Statsrådsberedningen, Regeringskansliet (2026-02) – https://www.regeringen.se/rapporter/2021/09/svara-pa-remiss/
  - Stöder: Myndigheter under regeringen är skyldiga att svara på remisser men avgör själva om de har synpunkter; för kommuner, organisationer och företag är remissen en inbjudan (avsnitt 2.1–2.2)
  - Stöder: Saknas synpunkter räcker ett besked med en kort motivering till varför (avsnitt 2.1)
  - Stöder: Remissvar bör gärna börja med en sammanfattning, innehålla tydliga ställningstaganden med skäl, gärna uttryckta som tillstyrker eller avstyrker, och följa remissunderlagets disposition (avsnitt 3.1–3.3)
  - Begränsning: Gäller remisser från Regeringskansliet. Kommuners och myndigheters egna remisser kan ha andra instruktioner i missivet. Ersätter SB PM 2003:2 (rev. 2009) och den ursprungliga lydelsen av SB PM 2021:1.

## Forskningsbaserad metodik

- **Using thematic analysis in psychology**. Braun V, Clarke V; Qualitative Research in Psychology 2006;3(2):77–101 (2006) – https://doi.org/10.1191/1478088706qp063oa
  - Stöder: Tematisk analys är en metod för att identifiera, analysera och rapportera mönster (teman) i kvalitativa data
  - Stöder: Analysen beskrivs i sex faser från datafamiliarisering till rapportskrivning
  - Begränsning: Författarna har senare preciserat metoden som 'reflexiv tematisk analys' och tagit avstånd från vissa tolkningar av 2006-artikeln (t.ex. att teman 'uppstår' ur data).

## Etablerad praxis

- **Remisser – regeringen.se (remissunderlag, remisslistor och publicerade remissvar)**, Löpande. Regeringskansliet (2026) – https://www.regeringen.se/remisser/
  - Stöder: Regeringskansliet publicerar remissunderlag, remisslistor och inkomna remissvar på regeringen.se
  - Begränsning: Äldre material omdirigeras till arkiv.regeringen.se. Att ett remissvar saknas på webbplatsen betyder inte att instansen inte svarade.
- **ThemeFinder och Consult – LLM-stödd temaanalys av konsultationssvar med mänsklig granskning**, themefinder v0.8.2 (commit 09918eb); consult 2.1.0 (commit e3e9e00, https://github.com/i-dot-ai/consult). i.AI (Incubator for Artificial Intelligence), brittiska regeringen (2026) – https://github.com/i-dot-ai/themefinder
  - Stöder: ThemeFinder analyserar fråga–svar-data i steg - sentiment och position, temagenerering, kondensering, förfining och kartläggning av svar till teman (flera teman per svar)
  - Stöder: Consult låter människor granska, redigera och fastställa teman innan AI kopplar dem till enskilda svar
  - Stöder: Båda projekten anges av utvecklaren som inkubationsprojekt som inte rekommenderas för kritiska användningsfall
  - Begränsning: Tekniskt referensverktyg för engelskspråkiga konsultationer; inte utvärderat för svenska remissvar. Kräver extern språkmodell – bedöm informationssäkerhet före användning.

Gäller version 0.1.0 (2026-12-08).

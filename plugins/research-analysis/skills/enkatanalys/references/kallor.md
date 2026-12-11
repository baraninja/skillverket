# Källor för Analys av enkätsvar

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Förordning (EU) 2016/679 – allmän dataskyddsförordning (GDPR)**, Tillämplig sedan 2018-05-25. Europaparlamentet och rådet (2016-04-27) – https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - Stöder: Personuppgifter ska behandlas lagligt, korrekt och öppet, för särskilda ändamål och inte i större omfattning än nödvändigt (artikel 5)
  - Stöder: En konsekvensbedömning krävs när behandling sannolikt leder till hög risk för fysiska personers rättigheter (artikel 35)
  - Stöder: Enskilda har rätt att inte bli föremål för enbart automatiserade beslut med rättsliga följder (artikel 22)
  - Begränsning: Kommissionens digitala omnibus (förslag 2025) kan ändra GDPR – lagstiftningsprocessen pågick 2026-12-08.
- **Lag (2018:218) med kompletterande bestämmelser till EU:s dataskyddsförordning**, SFS 2018:218 i senaste lydelse. Riksdagen (SFS 2018:218) (2018-05-25) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-2018218-med-kompletterande-bestammelser_sfs-2018-218/
  - Stöder: Personuppgifter får behandlas om det är nödvändigt för att utföra en uppgift av allmänt intresse som följer av lag eller annan författning (2 kap. 2 §)
- **Offentlighets- och sekretesslag (2009:400)**, SFS 2009:400 i senaste lydelse. Riksdagen (SFS 2009:400) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/offentlighets-och-sekretesslag-2009400_sfs-2009-400/
  - Stöder: Sekretess hindrar inte att uppgifter lämnas till en leverantör som endast tekniskt bearbetar eller lagrar dem för myndighetens räkning, under förutsättningar i 10 kap. 2 a § OSL – relevant vid bedömning av externa AI-tjänster
  - Stöder: Statistiksekretess gäller enligt 24 kap. 8 §
  - Begränsning: Ändrades 2026 (prop. 2025/26:191) bl.a. för enskilda huvudmän i skolväsendet.
- **Lag (2003:460) om etikprövning av forskning som avser människor**, Konsoliderad lydelse kontrollerad 2026-12-08. Sveriges riksdag (2003) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-2003460-om-etikprovning-av-forskning-som_sfs-2003-460/
  - Stöder: Forskning som innebär behandling av känsliga personuppgifter eller uppgifter om lagöverträdelser ska etikprövas; prövningen görs av Etikprövningsmyndigheten
  - Begränsning: Om en utvärdering räknas som forskning i lagens mening, eller som uppföljning inom verksamheten, kräver bedömning från fall till fall.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

## Officiella rekommendationer och vägledningar

- **The ASA Statement on p-Values: Context, Process, and Purpose**. Wasserstein RL, Lazar NA; American Statistical Association; The American Statistician 2016;70(2):129–133 (2016-03-07) – https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf
  - Stöder: Ett p-värde mäter inte sannolikheten att hypotesen är sann
  - Stöder: Vetenskapliga slutsatser och beslut bör inte enbart baseras på om p-värdet passerar en tröskel
  - Stöder: Statistisk signifikans säger inget om effektens storlek eller betydelse
  - Begränsning: Uttalandet är ett ASA-styrelseuttalande; ASA-presidentens arbetsgrupp 2021 betonade att det inte innebär förbud mot signifikanstest.
- **Handbok i statistisk röjandekontroll**, 2015. SCB – Statistiska centralbyrån (arbetsgrupp under Rådet för den officiella statistiken) (2015) – https://www.scb.se/contentassets/0cd92207266d40eb8829244d51d90b94/handbok-i-statistisk-rojandekontroll.pdf
  - Stöder: Statistik som redovisas i tabeller kan röja uppgifter om enskilda, särskilt vid små celler, dominanta uppgiftslämnare och länkade tabeller.
  - Stöder: Skyddsmetoder omfattar bland annat undertryckning av celler, sammanslagning av kategorier och störningsmetoder.
  - Stöder: SCB använder Cell Key Method (CKM) för viss registerbaserad statistik, vilket innebär att små slumpmässiga avvikelser läggs till och att summor inte alltid stämmer med delarna (scb.se/FAQ-CKM, kontrollerad 2026-12-08).
  - Begränsning: Handboken är från 2015; SCB:s arbete med CKM är senare och beskrivs på scb.se. Ger inga fasta gränsvärden som gäller alla statistikområden.
- **Frågor och svar – om frågekonstruktion i enkät- och intervjuundersökningar**, 2016 (ersätter Att fråga, 1990-talet). SCB – Statistiska centralbyrån (2016-12-16) – https://www.scb.se/hitta-statistik/statistik-efter-amne/ovrigt/ovrigt/ovriga-publikationer-ej-statistik/pong/publikationer/fragor-och-svar--om-fragekonstruktion-i-enkat--och-intervjuundersokningar/
  - Stöder: SCB ger ut en svensk handbok om frågekonstruktion i enkät- och intervjuundersökningar
  - Stöder: SCB listar handböcker om frågekonstruktion och test av frågeformulär bland sina metoddokument (Current Best Methods)
  - Begränsning: Innehållet i PDF:en kunde inte läsas automatiskt 2026-12-08; titel, år och utgivare är kontrollerade på SCB:s webbsida. Kontrollera kapitelinnehåll innan detaljerade hänvisningar görs.

## Forskningsbaserad metodik

- **Interval Estimation for a Binomial Proportion**. Brown LD, Cai TT, DasGupta A (Statistical Science 16(2):101–133) (2001) – https://doi.org/10.1214/ss/1009213286
  - Stöder: Det vanliga Wald-intervallet för andelar har oregelbunden täckning; Wilson- eller Jeffreys-intervall rekommenderas för små urval och Agresti–Coull för större.
  - Begränsning: Förutsätter sannolikhetsurval; säger inget om bortfallsfel.
- **Likert scales, levels of measurement and the 'laws' of statistics**. Norman G (Advances in Health Sciences Education 15(5):625–632) (2010) – https://doi.org/10.1007/s10459-010-9222-y
  - Stöder: Parametriska metoder på Likertdata är ofta robusta i praktiken, men frågan om ordinalskala är omdiskuterad; jämför med Jamieson (2004) som förordar ordinala metoder.
  - Begränsning: Inlägg i en metoddebatt, inte en konsensusrekommendation.
- **Construction of Weights in Surveys: A Review**. Haziza D, Beaumont J-F (Statistical Science 32(2)) (2017) – https://projecteuclid.org/euclid.ss/1494489812
  - Stöder: Vikter i urvalsundersökningar byggs i steg: designvikter, justering för bortfall och kalibrering mot kända totaler; vikterna minskar bias bara om hjälpvariablerna hänger samman med både svarsbenägenhet och studievariabler.
  - Begränsning: Metadata kontrollerad via sökträff och citeringar, fulltext inte läst i dag.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing**. Benjamini Y, Hochberg Y; Journal of the Royal Statistical Society Series B 1995;57(1):289–300 (1995) – https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
  - Stöder: Vid många samtidiga test ökar risken för falska fynd; kontroll av false discovery rate (Benjamini–Hochberg) är ett alternativ till Bonferroni-korrigering.
- **Flexible Imputation of Missing Data (2nd edition)**, 2:a upplagan. van Buuren S; Chapman & Hall/CRC (2018) – https://stefvanbuuren.name/fimd/
  - Stöder: Bortfallsmekanismer klassificeras som MCAR, MAR och MNAR (efter Rubin), och mekanismen avgör vilka analyser som ger väntevärdesriktiga resultat.
  - Stöder: Analys av enbart fullständiga fall (listwise deletion) kan ge snedvridna resultat om bortfallet inte är MCAR.
  - Stöder: Multipel imputation är en etablerad metod vid MAR men kräver modellantaganden som ska redovisas.
  - Begränsning: Metodbok; skillen använder den för begrepp och principer, inte för att genomföra imputation.
- **Handbook on Statistical Disclosure Control (2nd edition)**, 2:a upplagan (onlineutgåva, sidan daterad juni 2026; upphovsrätt 2024). Hundepool, Domingo-Ferrer, Franconi, Giessing, Lenz, Naylor, Schulte Nordholt, Seri, De Wolf, Tent, Młodak, Gussenbauer, Wilak (ESSnet/STACE-projektet, samfinansierat av EU) (2024) – https://sdctools.github.io/HandbookSDC
  - Stöder: Europeisk standardhandbok för statistisk röjandekontroll med kapitel om mikrodata, magnitudtabeller, frekvenstabeller och fjärråtkomst
  - Stöder: Skyddsmetoder för tabeller omfattar bland annat primär och sekundär cellundertryckning samt Cell Key Method och riktad record swapping
  - Begränsning: Metodhandbok, inte rättsligt bindande i Sverige. Exakta tröskelvärden för känslighetsregler är parametrar som varje statistikproducent själv fastställer.

## Etablerad praxis

- **Standard Definitions: Final Dispositions of Case Codes and Outcome Rates for Surveys**, 10:e utgåvan (2023). American Association for Public Opinion Research (AAPOR) (2023) – https://aapor.org/standards-and-ethics/standard-definitions/
  - Stöder: AAPOR:s Standard Definitions anger hur utfall per urvalsenhet ska kodas och hur svarsfrekvens beräknas, bland annat för webbenkäter och postenkäter
  - Begränsning: Amerikansk branschstandard, inte svensk officiell rekommendation. AAPOR publicerade kompletterande rapporter 2025.

Gäller version 0.1.0 (2026-12-11).

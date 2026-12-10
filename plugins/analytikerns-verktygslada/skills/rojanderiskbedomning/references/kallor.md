# Källor för Röjandekontroll av statistik

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Offentlighets- och sekretesslag (2009:400)**, SFS 2009:400 i senaste lydelse. Riksdagen (SFS 2009:400) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/offentlighets-och-sekretesslag-2009400_sfs-2009-400/
  - Stöder: Sekretess hindrar inte att uppgifter lämnas till en leverantör som endast tekniskt bearbetar eller lagrar dem för myndighetens räkning, under förutsättningar i 10 kap. 2 a § OSL – relevant vid bedömning av externa AI-tjänster
  - Stöder: Statistiksekretess gäller enligt 24 kap. 8 §
  - Begränsning: Ändrades 2026 (prop. 2025/26:191) bl.a. för enskilda huvudmän i skolväsendet.
- **Lag (2001:99) om den officiella statistiken**, SFS 2001:99 i senaste lydelse. Riksdagen (SFS 2001:99) (2001) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-200199-om-den-officiella-statistiken_sfs-2001-99/
  - Stöder: Officiell statistik ska vara objektiv och allmänt tillgänglig och framställas av statistikansvariga myndigheter
  - Stöder: Uppgifter som lämnats för statistik omfattas av statistiksekretess (24 kap. 8 § OSL)
  - Begränsning: Gäller endast officiell statistik.
- **Förordning (EU) 2016/679 – allmän dataskyddsförordning (GDPR)**, Tillämplig sedan 2018-05-25. Europaparlamentet och rådet (2016-04-27) – https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - Stöder: Personuppgifter ska behandlas lagligt, korrekt och öppet, för särskilda ändamål och inte i större omfattning än nödvändigt (artikel 5)
  - Stöder: En konsekvensbedömning krävs när behandling sannolikt leder till hög risk för fysiska personers rättigheter (artikel 35)
  - Stöder: Enskilda har rätt att inte bli föremål för enbart automatiserade beslut med rättsliga följder (artikel 22)
  - Begränsning: Kommissionens digitala omnibus (förslag 2025) kan ändra GDPR – lagstiftningsprocessen pågick 2026-12-08.
- **Dom i mål C-413/23 P, EDPS mot SRB (pseudonymiserade uppgifter)**, Dom 2025-09-04. EU-domstolen (2025-09-04) – https://eur-lex.europa.eu/case/EN/C_413_23_P
  - Stöder: Om pseudonymiserade uppgifter är personuppgifter kan bero på vem som innehar dem och vilka medel för identifiering den aktören rimligen har; för den personuppgiftsansvarige som har nyckeln förblir de personuppgifter
  - Begränsning: Domen har inte lästs i fulltext; innehållet bygger på EUR-Lex-metadata och flera oberoende sammanfattningar. Tolkningen är omdiskuterad – kontrollera med dataskyddsombud eller jurist.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

## Officiella rekommendationer och vägledningar

- **Handbok i statistisk röjandekontroll**, 2015. SCB – Statistiska centralbyrån (arbetsgrupp under Rådet för den officiella statistiken) (2015) – https://www.scb.se/contentassets/0cd92207266d40eb8829244d51d90b94/handbok-i-statistisk-rojandekontroll.pdf
  - Stöder: Statistik som redovisas i tabeller kan röja uppgifter om enskilda, särskilt vid små celler, dominanta uppgiftslämnare och länkade tabeller.
  - Stöder: Skyddsmetoder omfattar bland annat undertryckning av celler, sammanslagning av kategorier och störningsmetoder.
  - Stöder: SCB använder Cell Key Method (CKM) för viss registerbaserad statistik, vilket innebär att små slumpmässiga avvikelser läggs till och att summor inte alltid stämmer med delarna (scb.se/FAQ-CKM, kontrollerad 2026-12-08).
  - Begränsning: Handboken är från 2015; SCB:s arbete med CKM är senare och beskrivs på scb.se. Ger inga fasta gränsvärden som gäller alla statistikområden.
- **Opinion 05/2014 on Anonymisation Techniques (WP216)**, 0829/14/EN WP216. Artikel 29-arbetsgruppen för dataskydd (2014-04-10) – https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf
  - Stöder: Anonymiseringstekniker delas in i randomisering och generalisering, och varje teknik har kvarstående risker för återidentifiering
  - Stöder: Risker för återidentifiering bedöms utifrån utpekande (singling out), länkbarhet och slutledning (inference)
  - Stöder: Pseudonymisering är inte en anonymiseringsmetod
  - Begränsning: Antagen under dataskyddsdirektivet (före GDPR). Fortfarande allmänt citerad, men EDPB omprövar området efter C-413/23 P.
- **Guidelines 01/2025 on Pseudonymisation**, Version för offentligt samråd (samråd t.o.m. 2025-03-14). Europeiska dataskyddsstyrelsen (EDPB) (2025-01-17) – https://www.edpb.europa.eu/our-work-tools/documents/public-consultations/2025/guidelines-012025-pseudonymisation_en
  - Stöder: Pseudonymiserade uppgifter är fortfarande personuppgifter för den som kan koppla dem till individen med tilläggsinformation
  - Stöder: Pseudonymisering är en skyddsåtgärd som minskar risker men gör inte uppgifterna anonyma
  - Begränsning: Ingen slutlig version kunde bekräftas 2026-12-08. EDPB har meddelat att arbetet med pseudonymisering och anonymisering omprövas efter EU-domstolens dom i C-413/23 P (EDPS mot SRB).
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Socialstyrelsens statistikdatabas**, Löpande (års- och månadsuppdateringar). Socialstyrelsen (2026) – https://socialstyrelsen.se/statistik-och-data/statistik/statistikdatabasen/
  - Stöder: Statistikdatabasen omfattar bland annat hälso- och sjukvård, tandvård, socialtjänst och dödsorsaker, med tabeller, diagram och kartor
  - Stöder: Uppgifterna i Socialstyrelsens hälsodataregister omfattas av statistiksekretess enligt 24 kap. 8 § OSL
  - Begränsning: Själva databasen (sdb.socialstyrelsen.se) blockerade automatisk hämtning; uppgifterna bygger på Socialstyrelsens informationssidor. Regler för maskering av små tal har inte kontrollerats.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.

## Forskningsbaserad metodik

- **Handbook on Statistical Disclosure Control (2nd edition)**, 2:a upplagan (onlineutgåva, sidan daterad juni 2026; upphovsrätt 2024). Hundepool, Domingo-Ferrer, Franconi, Giessing, Lenz, Naylor, Schulte Nordholt, Seri, De Wolf, Tent, Młodak, Gussenbauer, Wilak (ESSnet/STACE-projektet, samfinansierat av EU) (2024) – https://sdctools.github.io/HandbookSDC
  - Stöder: Europeisk standardhandbok för statistisk röjandekontroll med kapitel om mikrodata, magnitudtabeller, frekvenstabeller och fjärråtkomst
  - Stöder: Skyddsmetoder för tabeller omfattar bland annat primär och sekundär cellundertryckning samt Cell Key Method och riktad record swapping
  - Begränsning: Metodhandbok, inte rättsligt bindande i Sverige. Exakta tröskelvärden för känslighetsregler är parametrar som varje statistikproducent själv fastställer.

Gäller version 0.1.0 (2026-12-08).

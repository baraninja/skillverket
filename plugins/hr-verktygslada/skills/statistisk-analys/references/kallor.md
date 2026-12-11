# Källor för Statistisk analys

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Lag (2001:99) om den officiella statistiken**, SFS 2001:99 i senaste lydelse. Riksdagen (SFS 2001:99) (2001) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-200199-om-den-officiella-statistiken_sfs-2001-99/
  - Stöder: Officiell statistik ska vara objektiv och allmänt tillgänglig och framställas av statistikansvariga myndigheter
  - Stöder: Uppgifter som lämnats för statistik omfattas av statistiksekretess (24 kap. 8 § OSL)
  - Begränsning: Gäller endast officiell statistik.
- **Förordning (2001:100) om den officiella statistiken**, SFS 2001:100 i senaste lydelse. Regeringen (SFS 2001:100) (2001) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/forordning-2001100-om-den-officiella_sfs-2001-100/
  - Stöder: Förordningen anger vilka myndigheter som är statistikansvariga och för vilka områden
  - Stöder: Individbaserad officiell statistik ska vara uppdelad efter kön om det inte finns särskilda skäl (14 §)
  - Begränsning: Bilagan med statistikansvar ändras ofta – kontrollera aktuell lydelse.

## Officiella rekommendationer och vägledningar

- **The ASA Statement on p-Values: Context, Process, and Purpose**. Wasserstein RL, Lazar NA; American Statistical Association; The American Statistician 2016;70(2):129–133 (2016-03-07) – https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf
  - Stöder: Ett p-värde mäter inte sannolikheten att hypotesen är sann
  - Stöder: Vetenskapliga slutsatser och beslut bör inte enbart baseras på om p-värdet passerar en tröskel
  - Stöder: Statistisk signifikans säger inget om effektens storlek eller betydelse
  - Begränsning: Uttalandet är ett ASA-styrelseuttalande; ASA-presidentens arbetsgrupp 2021 betonade att det inte innebär förbud mot signifikanstest.
- **Revision of the European Standard Population – Report of Eurostat's task force – 2013 edition**, 2013 edition (ESP 2013). Eurostat (KS-RA-13-028) (2013) – https://ec.europa.eu/eurostat/documents/3859598/5926869/KS-RA-13-028-EN.PDF
  - Stöder: Direkt åldersstandardisering använder en standardbefolkning; Eurostats reviderade europeiska standardbefolkning (ESP 2013) ersatte 1976 års standard.
  - Stöder: Åldersstandardiserade tal är jämförelsetal och beror på vald standardbefolkning; de ska inte tolkas som faktiska nivåer.
  - Begränsning: Svenska producenter kan använda andra standardbefolkningar (t.ex. Sveriges befolkning ett visst år); kontrollera vilken som använts.
- **Kvalitet för den officiella statistiken – en handbok**, Senaste utgåva enligt SCB (årtal ej kontrollerat). SCB – Statistiska centralbyrån (för Rådet för den officiella statistiken) (2018) – https://www.scb.se/hitta-statistik/statistik-efter-amne/ovrigt/ovrigt/ovriga-publikationer-ej-statistik/pong/publikationer/kvalitet-for-den-officiella-statistiken---en-handbok/
  - Stöder: Kvalitetsbegreppet för officiell statistik beskriver kvalitetskomponenter och felkällor (t.ex. täckning, mätning, bortfall, bearbetning, modellantaganden)
  - Begränsning: Utgåvans årtal kunde inte bekräftas – kontrollera på sidan.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Handbok i statistisk röjandekontroll**, 2015. SCB – Statistiska centralbyrån (arbetsgrupp under Rådet för den officiella statistiken) (2015) – https://www.scb.se/contentassets/0cd92207266d40eb8829244d51d90b94/handbok-i-statistisk-rojandekontroll.pdf
  - Stöder: Statistik som redovisas i tabeller kan röja uppgifter om enskilda, särskilt vid små celler, dominanta uppgiftslämnare och länkade tabeller.
  - Stöder: Skyddsmetoder omfattar bland annat undertryckning av celler, sammanslagning av kategorier och störningsmetoder.
  - Stöder: SCB använder Cell Key Method (CKM) för viss registerbaserad statistik, vilket innebär att små slumpmässiga avvikelser läggs till och att summor inte alltid stämmer med delarna (scb.se/FAQ-CKM, kontrollerad 2026-12-08).
  - Begränsning: Handboken är från 2015; SCB:s arbete med CKM är senare och beskrivs på scb.se. Ger inga fasta gränsvärden som gäller alla statistikområden.

## Forskningsbaserad metodik

- **Moving to a World Beyond 'p < 0.05'**. Wasserstein RL, Schirm AL, Lazar NA; The American Statistician 2019;73(sup1):1–19 (2019) – https://doi.org/10.1080/00031305.2019.1583913
  - Stöder: Rapportera effektstorlekar och osäkerhetsintervall i stället för dikotoma signifikansbedömningar
  - Begränsning: Ledare, inte officiellt ASA-uttalande.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing**. Benjamini Y, Hochberg Y; Journal of the Royal Statistical Society Series B 1995;57(1):289–300 (1995) – https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
  - Stöder: Vid många samtidiga test ökar risken för falska fynd; kontroll av false discovery rate (Benjamini–Hochberg) är ett alternativ till Bonferroni-korrigering.
- **Regression and Other Stories**, 1:a upplagan. Gelman A, Hill J, Vehtari A; Cambridge University Press (2020) – https://avehtari.github.io/ROS-Examples/
  - Stöder: Regressionsanalys kräver att antaganden, osäkerhet och kausala tolkningar redovisas explicit
  - Stöder: Kausala slutsatser från observationsdata kräver explicita identifieringsantaganden
  - Begränsning: Standardtext bland flera; välj lärobok efter målgrupp.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Flexible Imputation of Missing Data (2nd edition)**, 2:a upplagan. van Buuren S; Chapman & Hall/CRC (2018) – https://stefvanbuuren.name/fimd/
  - Stöder: Bortfallsmekanismer klassificeras som MCAR, MAR och MNAR (efter Rubin), och mekanismen avgör vilka analyser som ger väntevärdesriktiga resultat.
  - Stöder: Analys av enbart fullständiga fall (listwise deletion) kan ge snedvridna resultat om bortfallet inte är MCAR.
  - Stöder: Multipel imputation är en etablerad metod vid MAR men kräver modellantaganden som ska redovisas.
  - Begränsning: Metodbok; skillen använder den för begrepp och principer, inte för att genomföra imputation.

## Etablerad praxis

- **Kolada – databas med nyckeltal för kommuner och regioner**, Löpande (öppet API v2/v3). RKA – Rådet för främjande av kommunala analyser (2026) – https://www.kolada.se/
  - Stöder: Kolada innehåller jämförbara nyckeltal för Sveriges kommuner och regioner
  - Stöder: Saknade värden i Kolada betyder inte noll – de kan bero på sekretess eller bortfall
  - Begränsning: Nyckeltalsdefinitioner ändras mellan år; kontrollera metadata per nyckeltal.
- **statsmodels – statistical models, hypothesis tests and data exploration in Python**, stable (aktuell dokumentation). statsmodels-utvecklarna (öppen källkod, BSD-licens) – https://www.statsmodels.org/stable/index.html
  - Stöder: statsmodels tillhandahåller linjär och logistisk regression (OLS, GLM, Logit), robusta standardfel, diagnostik och korrektion för multipla test.
  - Begränsning: Programvarudokumentation; säger inget om när en metod är lämplig.
- **SciPy – Statistical functions (scipy.stats)**, stable (aktuell dokumentation). SciPy-utvecklarna (öppen källkod, BSD-licens) – https://docs.scipy.org/doc/scipy/reference/stats.html
  - Stöder: scipy.stats innehåller vanliga test (t-test, Mann–Whitney, chi-två, Fishers exakta test, korrelationer) och sannolikhetsfördelningar.
  - Begränsning: Programvarudokumentation; säger inget om när en metod är lämplig.
- **pandas – Python Data Analysis Library**, 3.x (skriptet testat med 3.1.2). pandas-utvecklarna (öppen källkod, BSD-licens, NumFOCUS) – https://pandas.pydata.org/docs/
  - Stöder: pandas läser CSV- och Excelfiler och kan beräkna saknade värden, dubbletter och deskriptiv statistik per kolumn.
  - Begränsning: Excel-läsning kräver openpyxl. Från version 3 lagras text som datatypen str i stället för object.

Gäller version 0.1.1 (2026-12-11).

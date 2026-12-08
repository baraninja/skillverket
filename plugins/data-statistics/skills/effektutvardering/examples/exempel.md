# Exempel: Arbetsmarknadsinsats för unga i Norrby kommun

*Syntetiskt exempel. Kommunen, insatsen och alla siffror är påhittade. Exemplet visar arbetsgången, inte verkliga resultat.*

## Uppdraget

> Norrby kommun startade i september 2024 insatsen "Steget vidare" för unga 18–24 år med försörjningsstöd: individuell coachning, praktik och studievägledning. Arbetsmarknadsenheten erbjöd insatsen till unga i två av kommunens fyra stadsdelar (Östra och Södra) eftersom det fanns lokaler och personal där. I årsrapporten står att "andelen deltagare med försörjningsstöd minskade från 100 % till 58 % på ett år". Arbetsmarknadsnämnden ska besluta om insatsen ska utvidgas till hela kommunen och vill veta om den har effekt.

## Hur skillen hanterar det

**1. Granskning av påståendet.** "Från 100 % till 58 %" är en före–efter-jämförelse bland deltagare som valdes ut just för att de hade försörjningsstöd. En stor del av minskningen kan bero på naturligt utflöde (många unga lämnar försörjningsstöd inom ett år även utan insats), regression mot medelvärdet och konjunkturen. Siffran visar inte effekten.

**2. Förändringsteori (förkortad).**
Coachning och praktik (aktiviteter) → deltagare genomför praktik och studieplan (prestationer) → ökad arbetslivserfarenhet och motivation (kortsiktigt) → arbete eller studier och minskat försörjningsstöd (långsiktigt). Antaganden: deltagarna fullföljer, det finns praktikplatser, arbetsmarknaden kan ta emot. Yttre faktorer: konjunktur, Arbetsförmedlingens insatser, ändrade regler för försörjningsstöd.

**3. Utvärderingsfrågor.**
1. Genomfördes insatsen som planerat och nådde den målgruppen? *(process)*
2. Minskade insatsen andelen unga med försörjningsstöd efter 12 och 24 månader, jämfört med vad som annars skulle ha hänt? *(effekt)*
3. Skiljer sig effekten mellan unga med och utan fullständig gymnasieutbildning? *(effekt, förutbestämd undergrupp)*

**4. Design (beslutsträdet).** Insatsen är redan fördelad (gren 4). Ingen gräns i en mätbar variabel. Däremot finns **data före och efter** för unga med försörjningsstöd i alla fyra stadsdelar → **difference-in-differences**: jämför förändringen i Östra/Södra med förändringen i Norra/Västra. Fördelningen efter lokaler och personal – inte efter de ungas förutsättningar – gör designen rimlig, men stadsdelarna kan skilja sig i sammansättning och trender.

**5. Prövning av antaganden.**
- Plotta andelen med försörjningsstöd per månad i båda grupperna 2021–2024. Om trenderna var parallella före starten stärks antagandet.
- Händelsestudie med skattningar före starten (ska ligga nära noll).
- Kontrollera samtidiga händelser: öppnade Arbetsförmedlingen ett nytt kontor i Östra 2024? Ändrades handläggningsrutinerna i någon stadsdel?
- Spridning: fick unga i Norra/Västra delar av insatsen ändå?
- Med bara fyra stadsdelar blir inferensen osäker (få kluster). Redovisa det och komplettera med individnivåanalys och känslighetsanalyser.

**6. Styrka.** Ungefär 300 unga per år i insatsstadsdelarna. Planen ska innehålla en uppskattning av minsta upptäckbara effekt – görs med verktyg eller av statistiker, inte gissas.

**7. Data och etik.** Utfall från kommunens system för försörjningsstöd (månadsvis) och eventuellt SCB-registerdata om sysselsättning och studier. Personuppgifter i socialtjänsten omfattas av sekretess; rättslig grund, sekretess och behov av etikprövning ska bedömas av kommunjurist och dataskyddsombud innan uttag. Analysen görs på pseudonymiserade data i godkänd miljö.

## Utdrag ur rapportens slutsats (formuleringsexempel)

> Bland unga med försörjningsstöd minskade andelen med fortsatt försörjningsstöd efter 12 månader med [x] procentenheter mer i stadsdelarna med insatsen än i övriga stadsdelar (95 % KI [a–b]). Resultatet förutsätter att utvecklingen hade varit parallell utan insatsen. Trenderna före starten stöder antagandet, men med fyra stadsdelar är osäkerheten större än intervallet antyder. Processutvärderingen visar att [andel] av de unga fullföljde praktiken. Om resultatet gäller hela kommunen beror bland annat på om det finns praktikplatser i samma omfattning.
>
> *Utvärderingen är ett underlag. Arbetsmarknadsnämnden beslutar om utvidgning.*

(Hakparenteserna fylls endast i med resultat från en faktiskt genomförd analys.)

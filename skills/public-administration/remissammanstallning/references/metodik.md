# Metodik för remissammanställning

## Innehåll
1. Remissregistret
2. Kodregler och gränsfall
3. Tematisk analys av argument
4. Viktning – varför antal inte räcker
5. AI-stöd i stor skala
6. Regeringskansliets bruk

## 1. Remissregistret

Registret är grunden för spårbarhet. Remisslistan är nämnaren: redovisa svarsfrekvens totalt och per instanstyp. Instanser som svarat utan att stå på listan redovisas separat (vem som helst får yttra sig enligt SB PM 2021:1, rev. 2026).

Rekommenderade fält (AI-verkstadens rekommendation): id, instans, instanstyp, på remisslistan, svar inkommit, datum, inga synpunkter (helt), antal sidor, filnamn/URL, läst av, kommentar (t.ex. "inskannad – text ej maskinläsbar").

Normalisera namn (t.ex. "Region Norrland" och "Regionstyrelsen i Region Norrland" är samma instans) men behåll originalnamnet i en kolumn.

## 2. Kodregler och gränsfall

Grundprincip: koda det instansen **skriver**, inte vad du tror att den menar.

| Situation | Kod | Kommentar |
|---|---|---|
| "Tillstyrker", "ställer sig bakom", "välkomnar förslaget" | Tillstyrker | |
| "Tillstyrker under förutsättning att …" | Tillstyrker med invändningar | Notera villkoret |
| "Avstyrker", "motsätter sig", "kan inte ställa sig bakom" | Avstyrker | |
| Bara kritik, inget ställningstagande | Tveksam/oklart | Citera kritiken; koda inte avstyrker |
| "Instämmer i utredningens bedömning" (bedömning, inte förslag) | Tillstyrker (bedömning) | Håll isär förslag och bedömningar i schemat |
| Stöd för syftet men avstyrker utformningen | Avstyrker + tema "stöd för syftet" | Viktigt att fånga i analysen |
| Hänvisar till ett annat svar ("instämmer i SKR:s yttrande") | Koda enligt det refererade svaret om det finns i underlaget; annars "oklart – hänvisar till X" | Redovisa hänvisningen |
| Kommenterar bara delar av förslaget | Koda det som kommenteras; övrigt "ej yttrat" | |
| Svaret är ett gemensamt yttrande från flera instanser | En rad per instans med samma kodning, markera gemensamt yttrande | Undvik dubbelräkning i sammanfattningen |
| Reservationer eller särskilda yttranden i en kommuns beslut | Koda kommunens beslutade svar; redovisa reservationer separat | Reservationer är inte instansens ställning |

Dubbelkoda ett stickprov (t.ex. 10–20 % eller minst fem svar) när sammanställningen ska användas i beslut; diskutera avvikelser och justera reglerna. Att räkna överensstämmelse är frivilligt; det viktiga är att reglerna blir tydliga.

## 3. Tematisk analys av argument

Remissvar är argumenterande texter, så en kodboksnära tematisk analys passar oftast bättre än en reflexiv: teman knyts till förslagen och ska kunna återanvändas av flera kodare. Se `tematisk-analys` för metod (Braun & Clarke).

Arbetsgång:
1. Läs svaren per förslag och notera argument med belägg.
2. Gruppera argument till teman; namnge teman som påståenden ("Tidsplanen är för kort") snarare än ämnen ("Tid").
3. Slå ihop överlappande teman och definiera varje tema i en mening.
4. Koppla varje svar till ett eller flera teman.
5. Ange per tema: vilka instanstyper, ungefärligt antal, representativa citat, och om temat är för eller emot.

Lyft minoritetsargument som tillför nya fakta – en enda tillsynsmyndighet kan peka på ett rättsligt problem som avgör frågan.

## 4. Viktning – varför antal inte räcker

- Instanserna har olika roll: en myndighet med ansvar för området, en kommun som ska genomföra, en intresseorganisation som företräder medlemmar.
- Vissa grupper är överrepresenterade på remisslistor; allmänheten och barn är ofta underrepresenterade.
- En organisation kan företräda många (paraplyorganisationer), och samordnade svar kan ge skenbar bredd.
- Därför: redovisa fördelningen per instanstyp, beskriv vilka som bär argumenten, och lämna viktningen till beredningen. Gör ingen egen poängsättning av instansers betydelse.

## 5. AI-stöd i stor skala

Brittiska regeringens i.AI har utvecklat ThemeFinder och Consult (MIT-licens) för konsultationssvar. Metoden är en användbar teknisk referens:
- stegvis pipeline: position/sentiment per svar → temagenerering i omgångar → sammanslagning av liknande teman → förfining av temabeskrivningar → kartläggning av varje svar till ett eller flera teman;
- människor granskar, redigerar och fastställer teman innan AI kopplar dem till alla svar (Consult);
- utvecklaren beskriver projekten som inkubationsprojekt som inte rekommenderas för kritiska användningsfall.

Överför principen, inte verktyget: låt människor fastställa kodschema och teman, låt AI föreslå och koppla, kontrollera stickprov. Verktygen är inte utvärderade för svenska remissvar och kräver extern språkmodell – gör en informationssäkerhetsbedömning först.

## 6. Regeringskansliets bruk

Inom Regeringskansliet sammanfattas remissvaren normalt per förslag; ibland görs även en sammanställning som underlag (SB PM 2021:1, rev. 2026, avsnitt 5). I propositioner återges remissutfallet i ett avsnitt per förslag ("Remissinstanserna"), ofta med formuleringar som "En majoritet av remissinstanserna tillstyrker eller har inga invändningar mot förslaget" följt av de viktigaste invändningarna med instansnamn. Att efterlikna den formen gör sammanställningen lätt att använda.

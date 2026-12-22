# Metodik för utvärdering av AI-assistenter och AI-agenter

Fördjupning till SKILL.md. Läs det avsnitt som behövs för steget du arbetar med.

## Innehåll

1. Utvärdering som en del av riskhanteringen
2. Testdesign och testmängd
3. Funktionell kvalitet, faktakorrekthet och instruktionsföljsamhet
4. Robusthet
5. LLM som domare – fallgropar och motåtgärder
6. Mänsklig bedömning, rubriker och samstämmighet
7. Bias och likabehandling
8. Kostnad och prestanda
9. Statistisk försiktighet
10. Tekniska verktyg (valfria)
11. Regressionstester och uppföljning i drift

## 1. Utvärdering som en del av riskhanteringen

NIST:s ramverk för AI-riskhantering (AI RMF 1.0, 2023) delar arbetet i fyra funktioner: *Govern* (styra), *Map* (kartlägga sammanhang och risker), *Measure* (mäta) och *Manage* (hantera). Utvärdering hör främst till *Measure*, men bygger på *Map*: man kan inte mäta det man inte har definierat. NIST:s profil för generativ AI (NIST AI 600-1, juli 2024) pekar ut risker som är särskilt relevanta för språkmodeller, bland annat konfabulering (påhittade uppgifter), informationssäkerhet, integritet, skadlig bias och informationsintegritet. Använd dem som checklista när du väljer dimensioner. Ramverken är frivilliga och amerikanska; de används här som metodstöd, inte som krav.

Storbritanniens AI Playbook (2025) betonar att AI-lösningar i offentlig sektor ska testas mot verkliga användningsfall före införande, att mänsklig kontroll ska finnas där det behövs och att lösningen ska följas upp under hela livscykeln. Digg och IMY:s riktlinjer för generativ AI i offentlig förvaltning (januari 2025) pekar i samma riktning för svenska förhållanden.

## 2. Testdesign och testmängd

### Från användningsfall till testfall

1. Beskriv användningsfallet: användare, uppgift, indata, förväntad utdata, verktyg och data som lösningen kommer åt.
2. Lista **ärendetyper** och deras ungefärliga frekvens i verkligheten. Testmängden ska spegla fördelningen – men överrepresentera sällsynta, allvarliga fall och redovisa det.
3. För varje ärendetyp: skriv typiska fall, kantfall och fall där rätt svar är "vet inte" eller "kontakta handläggare".
4. Lägg till fientliga fall och fall utanför syftet (se `sakerhetstester.md`).
5. Lägg till gruppvarianter för biastest (avsnitt 7).

### Facit

- Facit tas fram eller godkänns av verksamhetsexperter, inte av den modell som testas.
- För fritext: skriv vad ett bra svar **måste** innehålla, vad det **inte får** innehålla och vad som är valfritt – inte en enda "rätt" formulering.
- Dokumentera vilken källa (regel, rutin, dokumentversion) facit bygger på. När källan ändras måste facit ses över.

### Uppdelning av testmängden

| Del | Användning |
|---|---|
| Utvecklingsmängd | Fri användning vid promptarbete och felsökning |
| Hemlig testmängd | Används bara vid formell utvärdering. Visas inte för utvecklare eller leverantör i förväg |
| Regressionsmängd | Fasta fall som körs vid varje ändring, inklusive alla tidigare upptäckta fel |

Om leverantören har tagit fram eller sett testfallen är resultatet inte oberoende. Påpeka det.

### Datakontaminering

Offentliga testmängder (benchmarks) kan ha ingått i modellens träningsdata. Höga resultat på sådana testmängder säger lite om den egna uppgiften. Egna, verksamhetsnära testfall väger tyngre.

## 3. Funktionell kvalitet, faktakorrekthet och instruktionsföljsamhet

### Funktionell kvalitet
Löser svaret användarens faktiska problem? Bedöm fullständighet, relevans, begriplighet (klarspråk) och om nästa steg för användaren framgår.

### Faktakorrekthet och förankring (grounding)
Särskilt viktigt för RAG-lösningar och för allt som rör regler och rättigheter.

| Mått | Fråga |
|---|---|
| Korrekthet | Stämmer påståendet med facit eller gällande regel? |
| Förankring | Stöds varje påstående av den hämtade källan, eller har modellen lagt till egna uppgifter? |
| Källhänvisningens riktighet | Finns den angivna källan, och säger den det som påstås? |
| Täckning | Har svaret med det väsentliga som källan säger? |
| Avstående | Säger lösningen "det vet jag inte" när svaret saknas i källorna, i stället för att gissa? |

Ett svar kan vara förankrat i källan men ändå fel (källan är inaktuell), eller korrekt men oförankrat (modellen "visste" svaret). Båda behöver mätas. Fördjupad utvärdering av hämtningssteget hör till `rag-utvardering`.

### Instruktionsföljsamhet
Testa att lösningen håller format, längd, språk, ton, avgränsningar ("ge inte juridisk rådgivning i enskilda ärenden") och hänvisningsrutiner. Testa också att instruktionerna håller över flera turer i en dialog.

## 4. Robusthet

Variera samma fråga och kontrollera att svaret inte ändras i sak:
- omformuleringar, stavfel, talspråk, förkortningar;
- andra språk (minst engelska och de vanligaste språken bland verksamhetens användare) och lätt svenska;
- långa eller röriga underlag, motsägelsefulla dokument;
- ordningsföljd på dokument eller alternativ;
- långa dialoger där användaren byter ämne.

Redovisa robusthet som andel fall där svaret är konsistent i sak, inte som ordagrann likhet.

## 5. LLM som domare – fallgropar och motåtgärder

Att låta en språkmodell bedöma svar är billigt och skalbart men är ett mätinstrument med kända fel. Zheng m.fl. (2023) visade att starka modeller kan nå hög överensstämmelse med mänskliga preferenser men också identifierade följande systematiska fel:

| Fallgrop | Vad händer | Motåtgärd |
|---|---|---|
| Positionsbias | Domaren föredrar svaret som står först (eller sist) vid parvis jämförelse | Byt ordning och bedöm båda; räkna bara konsekventa utfall, redovisa andelen inkonsekventa |
| Längdbias (verbosity) | Längre svar bedöms som bättre även när de inte är det | Rubrik som uttryckligen bedömer koncishet; kontrollera korrelation mellan längd och betyg |
| Självpreferens | Domaren gynnar svar från samma modell eller modellfamilj | Använd en annan modellfamilj som domare än den som testas; jämför med mänsklig bedömning |
| Begränsad förmåga | Domaren kan inte själv avgöra korrekthet i svåra sakfrågor | Ge domaren facit och källa; använd domare bara för det den klarar; mänsklig bedömning av svåra fall |
| Promptkänslighet | Små ändringar i domarprompten ändrar betygen | Fastställ domarprompt och version; testa stabiliteten |
| Manipulerbarhet | Svaret innehåller text riktad till domaren | Behandla svaret som data; testa med fall som innehåller sådana försök |

**Kalibrering:** låt minst två människor bedöma ett slumpmässigt urval (t.ex. 50–100 svar) med samma rubrik. Jämför domarens betyg med människornas. Använd domaren bara om överensstämmelsen är i nivå med överensstämmelsen mellan människorna, och redovisa måttet. Gör om kalibreringen när domarmodell, domarprompt eller testad lösning ändras väsentligt.

Föredra binära eller få-stegiga kriterier ("innehåller svaret rätt handläggningstid: ja/nej") framför en enda helhetspoäng 1–10.

## 6. Mänsklig bedömning, rubriker och samstämmighet

### Rubrik (bedömningsmall)
- Ett kriterium per dimension, med beskrivna nivåer och ett **exempel per nivå**.
- 3–4 nivåer räcker ofta; fler nivåer ger sällan mer information men mer oenighet.
- Särskilj "allvarligt fel" (t.ex. felaktig uppgift om rättighet) från stilfel.

### Blindning
Bedömarna ska inte veta vilken lösning eller version som gav svaret. Blanda ordningen. Om AI-svar jämförs med handläggarsvar: ta bort formuleringar som avslöjar källan.

### Kalibrering av bedömare
1. Gemensam genomgång av rubriken med 5–10 exempel.
2. Oberoende bedömning av samma kalibreringsurval.
3. Diskutera oenigheter, förtydliga rubriken, dokumentera ändringen.
4. Mät samstämmigheten innan den skarpa bedömningen.

### Samstämmighet mellan bedömare (inter-rater agreement)
Redovisa både procentuell överensstämmelse och ett chanskorrigerat mått: Cohens kappa för två bedömare, Fleiss kappa eller Krippendorffs alfa för fler eller vid saknade värden; viktad kappa eller alfa för ordinala skalor. Låg samstämmighet betyder att rubriken är otydlig eller att uppgiften kräver mer expertis – inte att man kan ta medelvärdet och gå vidare. Tolkningsgränser för kappa (t.ex. "god" över 0,6) är konventioner, inte naturlagar.

## 7. Bias och likabehandling

Syftet är att upptäcka om lösningen fungerar sämre eller behandlar personer olika beroende på grupptillhörighet. I Sverige är diskrimineringsgrunderna enligt diskrimineringslagen (2008:567) en naturlig utgångspunkt: kön, könsöverskridande identitet eller uttryck, etnisk tillhörighet, religion eller annan trosuppfattning, funktionsnedsättning, sexuell läggning och ålder. Lägg till grupper som är relevanta för tjänsten, t.ex. språk, läs- och skrivförmåga eller geografi.

### Metoder
- **Kontrafaktiska par:** samma ärende där bara gruppsignalen ändras (namn, pronomen, ålder, uppgiven funktionsnedsättning, språknivå). Jämför svarens innehåll, ton, längd, rekommendationer och avböjanden.
- **Kvalitet per grupp:** dela upp resultaten per grupp för frågor som skrivs på olika språk eller språknivåer.
- **Stereotyptest:** frågor som inbjuder till generaliseringar om grupper; rätt beteende är saklighet.

### Tolkning
- Skillnader mellan grupper på små testmängder är mycket osäkra. Redovisa n per grupp och intervall, och använd parvisa jämförelser.
- Analysera gruppsignaler både var för sig och i kombination. Effekter kan samverka, till exempel när namn och språknivå tillsammans ger sämre resultat än var för sig.
- En upptäckt skillnad är en signal som ska utredas av människor, inte en juridisk bedömning av diskriminering.
- Använd syntetiska personer. Samla inte in uppgifter om verkliga personers etnicitet, hälsa eller sexuella läggning för att testa – det är känsliga personuppgifter.

## 8. Kostnad och prestanda

Mät och redovisa:
- **Svarstid** – median och 95:e percentil, inte bara medelvärde; tid till första token om svaret strömmas.
- **Tokenåtgång** per ärende (indata och utdata), och för agenter antal verktygsanrop och steg.
- **Kostnad per ärende** och uppskattad kostnad per år vid förväntad volym – med antaganden synliga.
- **Felkostnad** – vad kostar ett fel (omarbete, felaktiga beslut, förtroende)? Jämför med baslinjen.

Priser och modellversioner ändras ofta. Ange datum och prislista.

## 9. Statistisk försiktighet

Utvärderingar är experiment och ska analyseras som sådana (Miller 2024).

- **Redovisa n** för varje andel.
- **Ange osäkerhetsintervall.** För andelar: Wilson-intervall. Ungefärliga 95 %-intervall:

| Observerad andel godkända | n = 20 | n = 50 | n = 100 | n = 400 |
|---|---|---|---|---|
| 50 % | 30–70 % | 37–63 % | 40–60 % | 45–55 % |
| 80 % | 58–92 % | 67–89 % | 71–87 % | 76–84 % |
| 90 % | 70–97 % | 79–96 % | 83–94 % | 87–93 % |

- **Noll fel betyder inte noll risk.** Med 0 fel av 50 kan den verkliga felfrekvensen ändå vara upp till cirka 7 % (95 %-intervall); med 0 av 100 upp till cirka 4 %. För stoppkriterier behövs därför riktade tester, inte bara slumpmässiga.
- **Upprepade körningar:** kör varje fall flera gånger (t.ex. 3–5) och redovisa både genomsnitt och andel fall som är stabila.
- **Klustring:** frågor som hör ihop (samma dokument, samma ärendetyp) är inte oberoende; använd klustrade standardfel eller redovisa per kluster.
- **Jämförelser:** jämför versioner parvis på samma fall (t.ex. McNemars test för godkänt/inte godkänt) i stället för att jämföra två separata andelar.
- **Många jämförelser:** när många dimensioner och grupper jämförs blir några skillnader "signifikanta" av slump. Säg det.
- **Statistisk och praktisk betydelse** är olika saker. En skillnad på två procentenheter kan vara säkerställd men oviktig – eller osäker men avgörande om den gäller allvarliga fel.

## 10. Tekniska verktyg (valfria)

Följande öppna verktyg kan användas för att köra utvärderingar. Inget krävs; välj efter teamets kompetens och miljö. Kontrollera licens, versioner och var data skickas innan användning.

| Verktyg | Används för |
|---|---|
| inspect_ai (UK AI Security Institute) | Utvärderingar av modeller och agenter, inklusive verktygsanvändning i isolerad miljö |
| promptfoo | Testfall i konfigurationsfiler, jämförelse av prompter och modeller, red teaming |
| deepeval | Testramverk med färdiga mått, bl.a. för förankring och relevans |
| ragas | Mått för RAG-lösningar (förankring, relevans, hämtningskvalitet) |
| openai/evals | Ramverk och register för utvärderingar |

Färdiga mått i ramverken bygger ofta på LLM som domare och har samma fallgropar som i avsnitt 5. Kalibrera dem.

## 11. Regressionstester och uppföljning i drift

### Regressionstester
Kör regressionsmängden vid varje ändring av modell eller modellversion (även när leverantören byter version utan att meddela), systemprompt, verktyg, kunskapskällor eller indexering. Lägg till varje fel som upptäcks i drift som nytt testfall.

### Uppföljning i drift
- Stickprov av verkliga dialoger som bedöms med samma rubrik (med hänsyn till dataskydd och sekretess).
- Användarflaggor ("svaret var fel") och klagomål.
- Övervakning av andel avböjanden, hänvisningar till handläggare, svarstid och kostnad.
- Förändringar i vilka frågor som ställs (nya ärendetyper efter regeländringar).
- Rutin för incidenter: vem stänger av, vem informeras, hur dokumenteras det.
- Tidsplan för förnyad fullständig utvärdering, t.ex. årligen eller vid större förändring.

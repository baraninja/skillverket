# Rapportdesign: sidor, hierarki och visuella element

Fördjupning för steg 2. Råden är AI-verkstadens rekommendationer om inget annat anges. Microsofts egna råd om tillgänglighet och prestanda finns i `tillganglighet.md` och `datamodell-och-publicering.md`.

## Innehåll

1. Från fråga till sida
2. Sidtyper
3. Informationshierarki på sidan
4. Val av visuellt element
5. Färg, text och siffror
6. Utsnitt, interaktion och navigering
7. Vanliga fel

## 1. Från fråga till sida

Skriv ner frågorna innan något ritas. En rapport för en nämnd kan till exempel ha tre frågor:

| Fråga | Målgrupp | Sida | Jämförelse |
|---|---|---|---|
| Når vi målen den senaste perioden? | Nämnd | Översikt | Mål, föregående år |
| Hur utvecklas måtten över tid, och skiljer sig enheterna åt? | Chefer | Fördjupning | Riket, andra enheter |
| Vilka enheter avviker och varför? | Chefer, controller | Detalj | Mål, tolerans |

Om en sida inte kan knytas till en fråga är den sannolikt inte nödvändig.

## 2. Sidtyper

- **Översikt:** 3–6 nyckeltal med jämförelse och status, en utvecklingskurva och en uppdelning per enhet. Läsaren ska förstå läget på några sekunder.
- **Fördjupning:** ett tema per sida (till exempel kontinuitet), utveckling över tid och jämförelser.
- **Detalj:** tabeller och matriser med filter för den som behöver gå ner på enhetsnivå. Använd detaljgenomgång (drillthrough) i stället för att trycka in allt på översikten.
- **Om data:** källor, definitioner (gärna en tabell över mått), uppdateringsrytm, senaste uppdatering, kända brister, hur små tal skyddas och kontaktperson. Den här sidan behövs i varje rapport.

## 3. Informationshierarki på sidan

- **Läsordning:** överst till vänster det viktigaste. Rubrik och utsnitt i översta raden, nyckeltal under, därefter diagram och sist tabeller. Tabbordningen ska följa samma ordning.
- **Rutnät:** använd ett fast rutnät (skripten använder 12 kolumner på sidstorleken 1280 × 720) och samma marginaler på alla sidor. Lika breda nyckeltalskort i en rad.
- **Rubriker som säger något:** "Andel utförd tid, rullande 12 månader, och mål" i stället för "Diagram 1". Undvik förkortningar.
- **Luft:** färre element med mer luft läses snabbare än en full sida. Om en sida behöver mer än cirka tio diagram: dela upp den (tumregel från AI-verkstaden; Microsoft anger ingen siffra men rekommenderar att begränsa antalet).
- **Källrad:** varje sida har en kort källrad längst ner, med hänvisning till sidan Om data.

## 4. Val av visuellt element

| Fråga | Visuellt element i Power BI | Tänk på |
|---|---|---|
| Ett tal och hur det står sig | Kort, KPI-visual eller nyckeltalskort | Jämförelse och status med symbol och ord |
| Utveckling över tid | Linjediagram | Markörer på, högst 3–4 serier, mål som referenslinje |
| Jämföra enheter | Liggande stapeldiagram, sorterat | Direktetiketter, gemensam nollpunkt |
| Andel av en helhet, få delar | Staplat stapeldiagram (100 %) | Ringdiagram bara för 2–3 delar |
| Jämföra med riket eller liknande kommuner | Stapel eller punkt med referenslinje | Ange källa och år för jämförelsen |
| Två mått mot varandra | Punktdiagram | Förklara axlarna i rubriken |
| Exakta värden | Tabell eller matris | Bakgrundsfärg bara som komplement till talet |
| Geografi | Fyllda kartor eller formkarta | Kartor kräver ofta tjänsteinställningar; se `kartvisualisering` för statiska kartor |
| Förklaring i text | Textruta eller sammanfattningsvisual (Copilot) | Text som tolkar data ska granskas av en människa |

Undvik mätare (gauge), 3D-effekter, dubbla y-axlar utan tydlig förklaring och färgskalor som bara skiljer i rött och grönt.

## 5. Färg, text och siffror

- **En accentfärg** för det berättelsen handlar om, dämpad grå för sammanhang. Temats `dataColors` används i ordning – första färgen för huvudserien.
- **Status** med temafärgerna good, neutral och bad, alltid tillsammans med symbol (▲ ● ▼) och ord. Statusfärgerna kan förväxlas vid nedsatt färgseende.
- **Siffror:** svenska format (mellanslag som tusentalsavgränsare, decimalkomma). Ställ in modellens språk på svenska och sätt formatsträngar på måtten. Ange enhet i rubrik eller etikett ("procent", "antal", "kronor per invånare").
- **Procent och procentenheter:** förändring av en andel anges i procentenheter. Skriv det i måttets namn.
- **Typsnitt:** använd temats typsnitt. Typsnitt som inte finns hos läsaren ersätts.

## 6. Utsnitt, interaktion och navigering

- Få utsnitt, överst på sidan, på **samma plats på alla sidor** och synkroniserade mellan sidor.
- Viktig information ska synas utan klick. Knappbeskrivningar (tooltips) får bara innehålla kompletterande information – skärmläsare läser inte rapportens knappbeskrivningssidor.
- Sidnavigering med knappar eller sidflikar. Bokmärken för navigering ska provas med tangentbord.
- Mobil layout: gör en egen mobilvy för översikten om rapporten läses i telefon.

## 7. Vanliga fel

- Många nyckeltal utan jämförelse eller utan riktning (är högt bra?).
- Medelvärde av andelar i stället för kvot av summor.
- Saknade värden visas som noll.
- Rubriker med interna förkortningar.
- Utsnitt som flyttar mellan sidor.
- Status bara som bakgrundsfärg.
- Ingen information om källa, uppdatering eller definitioner.

# ADR-0009: Metodbiblioteket – metod som egen källa, skill som genomförande

Status: beslutad 2026-12-13

## Sammanhang

Skillverket ska få en ny huvudingång, Metodbiblioteket (*Method Library*), med etablerade metoder, teorier och tankemodeller. Biblioteket ska ha ett eget kunskapsvärde även för den som inte använder AI, vara internationellt användbart och samtidigt återanvända Skillverkets arkitektur, kvalitetssystem och plattformsstöd. Det får inte bli ett separat repo, varumärke, marketplace eller förvaltningssystem.

Tre förhållanden styr utformningen:

1. **Metod och skill är inte samma sak.** En metod (till exempel BATNA eller fem varför) är kunskap som ska kunna förklaras pedagogiskt. En skill är en AI-implementation. Flera närliggande metoder genomförs bäst av samma skill (BATNA, ZOPA och intressekartläggning ingår alla i förberedelsen av en principfast förhandling), och flera metoder genomförs redan av befintliga skills (fem varför, fiskben och felträd i `rotorsaksanalys`).
2. **Metodområden är en annan axel än kategorierna.** Kategorierna beskriver verksamhetsområden. Metodområdena (beslutsfattande, framtidsanalys …) korsar dem.
3. **Språk.** Skillinstruktionerna ska vara på engelska och gemensamma, medan katalogtexter och webbinnehåll ska finnas på svenska och engelska.

## Beslut

1. **En metodpost per metod** i `methods/<id>.yaml` (schema: `schemas/method.schema.json`), på samma sätt som källregistret (ADR-0005). Metodposten är den gemensamma källan för metodsidan på svenska och engelska, registret `methods.json`, den genererade katalogen `docs/metodbibliotek.md` och verktygslådorna per metodområde. Den innehåller metodens beskrivning, teoretiska grund, ursprung, användning, steg, exempel (med offentlig sektor), kunskapsgrund, begränsningar, vanliga feltolkningar, källor, kompletterande metoder och vilka skills som genomför den.
2. **Skills genomför metoder.** Fältet `skills` i metodposten pekar ut en eller flera skills. Nya metodskills ligger i kategorin `method-library` (`skills/method-library/<id>/`) med Skillverkets vanliga metadata-, test-, risk- och statuskontrakt. Befintliga skills i andra kategorier kan genomföra metoder utan att flyttas eller kopieras. En skill i `method-library` måste genomföra minst en metod (valideras).
3. **Metodområdena** definieras i `registry/taxonomy.yaml` (`method_areas`). Varje område blir en verktygslåda, `<område>-toolbox`, som **genereras** ur metodposterna (`core.method_area_collections()`). Därmed får områdena plugins, zip-paket och M365-paket via den befintliga exporten utan en parallell förteckning.
4. **Kunskapsgrund** klassas med `method_evidence_types` i taxonomin: empiriskt underbyggd, formell metod, teoretiskt ramverk, beprövad praxis, praktisk heuristik och populärmodell. Klassen och en motivering visas på varje metodsida.
5. **Språk.** Skills i Metodbiblioteket skrivs på engelska (`metadata.language: en`, valideras). Bygget injicerar då `references/skillverket-principles.md` (engelsk motsvarighet till de gemensamma principerna, med regler som alla metodskills delar) och `references/sources.md` i stället för de svenska filerna. Skillerna svarar på användarens språk. Inga parallella språkversioner av instruktionerna skapas. Metodposternas webbtexter finns på svenska och engelska.
6. **Webbplats.** Metodbiblioteket blir första punkten i huvudmenyn och får sidor på svenska (`metodbibliotek/`) och engelska (`en/method-library/`) med hreflang-länkar mellan språkversionerna. Metodsidan länkar till skillens sida, zip-paket och områdets verktygslåda.
7. **Kvalitet.** Metodskills testas med samma verktyg (`skillverket eval`), men bedömaren använder dimensionerna metodföljsamhet, praktiskt mervärde, begränsningar, komplementaritet och osäkerhet i stället för svensk kontext (`METHOD_JUDGE_PROMPT`). Statusnivåerna och kraven på belägg är oförändrade.

## Konsekvenser

- En metod kan beskrivas och publiceras även när den genomförs av en befintlig svensk skill. Det ger återanvändning i stället för dubbletter.
- Metodposterna är långa (tvåspråkig text). Det är priset för att webbinnehållet har en enda källa. Texten skrivs för människor; instruktionerna till modellen står i skillen.
- Engelska skills avviker från Skillverkets svenska huvudspråk. Avvikelsen är avgränsad till kategorin `method-library` och kontrolleras av valideringen.
- Metodsidorna är framtagna med AI-stöd. De märks som ej granskade av ämnesexpert tills `review.human_review` är ifyllt, på samma sätt som skills.

## Tillägg 2026-12-13: överlapp med roadmapen

Två planerade svenska skills förverkligas helt av Metodbiblioteket och har tagits bort ur `registry/roadmap.yaml`: `kanslighetsanalys` (nu `sensitivity-analysis`) och `forskningsdesign` (nu `research-design-review` tillsammans med `hypothesis-design`). Hänvisningar i befintliga skills pekar om till de nya id:na. `indikatorutveckling` och `pedagogisk-granskning` ligger kvar: de är bredare arbetsuppgifter som metodskillsen `measurement-validity` respektive `cognitive-load-reviewer` och `bloom-learning-designer` bara täcker delvis.

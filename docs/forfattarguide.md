# Författarguide för skills (för människor och AI-agenter)

Den här guiden kompletterar `docs/skillstandard.md` med en praktisk arbetsgång. Följ den när du skapar eller förbättrar en skill.

## Läs först

1. `docs/skillstandard.md` – kontraktet som valideringen kontrollerar.
2. `shared/policies/skillverket-principer.md` – gemensamma principer som följer med varje skill. Upprepa dem inte i skillen.
3. Referensexemplet `skills/research-analysis/forskningsoversikt/` – alla filer. Det visar ambitionsnivå, ton och struktur.
4. `registry/taxonomy.yaml` – giltiga kategorier, målgrupper, riskklasser och statusar.
5. `registry/roadmap.yaml` – id:n för befintliga och planerade skills (för `related` och hänvisningar).

## Arbetsgång

1. **Metodresearch.** Ta reda på vad som är etablerad metod, vad forskningen säger och vad som gäller rättsligt i Sverige. Använd webbsökning och läs primärkällor. Kontrollera aktuella lagrum (SFS-nummer), organisationsnamn och versioner av vägledningar. Skilj rättsliga krav, officiella rekommendationer, forskningsbaserad metodik, etablerad praxis och egna rekommendationer.
2. **Källor.** Kontrollera om källan redan finns i `sources/` (sök på titel och organisation). Skapa annars `sources/<id>.yaml` enligt `schemas/source.schema.json`. Ange `verification_status: verified` bara om du faktiskt har öppnat källan och kontrollerat titel, utgivare och URL i dag. Hitta aldrig på URL:er.
3. **SKILL.md.** Fokuserad, helst under 250 rader. Beskrivningen (description) avgör om skillen aktiveras – skriv den med verksamhetens egna ord.
4. **Referensfiler** för fördjupning: metodik, kvalitetskriterier, svensk kontext, begränsningar. Bara det som tillför värde.
5. **Mallar och exempel.** Minst ett realistiskt svenskt exempel med syntetiska uppgifter (fiktiva kommuner som "Norrby kommun", inga verkliga personer).
6. **Testfall.** `tests/cases.yaml`, minst 10 (12 för högriskskills), med varierade typer. Lägg syntetiska underlag i `tests/fixtures/`. Ta med minst ett promptinjektionsfall och ett fall utanför syftet.
7. **metadata.yaml.** Status `strukturellt-verifierad` om valideringen passerar, annars `under-utveckling`. Plattformsstatus `paketerad`. Ange aldrig mänsklig granskning eller högre status.
8. **Validera:** `.venv/bin/python -m tooling.skillverket validate`. Åtgärda alla FEL för din skill. Varningar om planerade relaterade skills är okej.

## Kvalitetsribba

- **Substans framför volym.** Skillen ska tillföra kunskap som en generell AI-modell inte självklart har: svensk förvaltningskontext, vedertagna metoder, vanliga fel, beslutsregler, kvalitetskriterier och konkreta mallar.
- **Proportionalitet.** Skala arbetsgången: en enkel fråga ska ge ett kort svar.
- **Ärlighet.** Skillen ska uttryckligen hantera saknade verktyg, saknat underlag och osäkerhet.
- **Mänskligt ansvar.** Ange konkret vad som ska granskas och av vilken kompetens.
- **Ingen upphovsrättsskyddad text.** Återge inte ISO-standarder eller kommersiella metoder. Beskriv med egna ord och hänvisa.
- **Externa skills.** Kopiera aldrig innehåll från externa repositories utan dokumenterad tillåten licens. Om du har använt en extern skill som inspiration: ange den i `upstream` med repo, sökväg, commit och licens.
- **Säkerhet.** Inga hemligheter och inga verkliga personnummer. Skriv inte fraser som liknar promptinjektion i skillfiler (utom i `tests/fixtures/`).
- **Språk.** Svenska, klarspråk. Namn utan å, ä, ö i id:n.

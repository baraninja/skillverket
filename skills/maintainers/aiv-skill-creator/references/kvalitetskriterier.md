# Kvalitetskriterier för en ny skill

## Struktur (kontrolleras av validate)
- [ ] `name` = mappnamn = `id`; inga å, ä, ö; max 64 tecken.
- [ ] description 120–1 024 tecken, utan vinkelparenteser, med användarens egna ord och tydligt "när".
- [ ] `version` lika i SKILL.md och metadata.yaml; `license` lika.
- [ ] Alla backtick-hänvisningar till `references/`, `templates/`, `examples/` finns; alla referensfiler nämns i SKILL.md.
- [ ] Alla `sources` finns i `sources/`; `category` = föräldermapp; målgrupper finns i taxonomin.
- [ ] ≥10 testfall (≥12 vid risk hög), unika id, fixtures finns.
- [ ] `validate` och `scan` ger inga FEL för skillen.

## Substans (kontrolleras av människor)
- [ ] Tillför kunskap en generell modell inte självklart har: svensk kontext, beslutsregler, vanliga fel, kvalitetskriterier.
- [ ] Skalar: enkel fråga ger kort svar.
- [ ] "När skillen inte passar" pekar på befintliga eller planerade id:n.
- [ ] Hanterar saknade verktyg ärligt och förbjuder låtsade sökningar och beräkningar.
- [ ] Skiljer rättsliga krav, officiella rekommendationer, forskning, praxis och egen rekommendation.
- [ ] Organisationsnamn och lagrum stämmer med `docs/research/metodkallor.md`.
- [ ] Konkreta instruktioner för mänsklig granskning (vad, av vem).
- [ ] Exempel är fiktiva och syntetiska; inga personnummer, inga verkliga personer.

## Ärlighet i metadata
- [ ] Status är högst `strukturellt-verifierad`.
- [ ] `review.ai_method_review` och `review.human_review` är `null`.
- [ ] Plattformar är `paketerad`, inte högre.
- [ ] Nya källor märkta `verified` är faktiskt öppnade i dag.

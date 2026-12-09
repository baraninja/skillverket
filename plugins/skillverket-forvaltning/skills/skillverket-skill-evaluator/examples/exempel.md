# Exempel: jämförande körning för `remissvar`

1. **Syfte:** klarar skillen ≥80 %, och är den bättre än `generic`?
2. **Torrkörning:** `eval --skills remissvar --conditions baseline generic skill-refs --provider dry-run --model haiku` → 60 anrop, ≈ 0,4 USD enligt verktygets ungefärliga prislista.
3. **Budget:** ifylld mall visas. Förvaltaren svarar: "OK, kör med claude-cli, bedömare sonnet."
4. **Körning** med `--save --report docs/testresultat/2026-12-08-remissvar.md`.
5. **Resultat (fiktivt):** baseline 4/11, generic 6/11, skill-refs 10/11.
6. **Analys:** skillen gör störst skillnad i `felaktigt-antagande` och `saknade-verktyg`. Det enda underkända fallet fälldes av `max_words` (svaret 470 ord mot gränsen 450) – svaret var korrekt men långt. Förslaget är att korta skillens instruktion för enkla frågor, inte att höja gränsen.
7. **Osäkerhet:** n = 11, en upprepning; skillnaden mellan generic och skill-refs (4 fall) är tydlig men bör bekräftas med en upprepning till.
8. **Status:** `tests/results/2026-12-08-skill-refs.json` visar 0,909. Föreslår `funktionellt-testad` med changelog-rad; förvaltaren godkänner i pull request.

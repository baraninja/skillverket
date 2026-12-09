# Exempel: scoutingrunda om utvärderingsskills

**Uppdrag:** "Finns det nya externa skills för utvärdering av AI-agenter som överlappar `ai-agentutvardering` och `skillverket-skill-evaluator`?"

1. Läser registret: sju repos med `overlap` mot dessa id:n är redan registrerade.
2. Kör `gh search code "filename:SKILL.md evaluation"` och `gh search repos --topic agent-skills --sort updated` (2026-12-08, 50 träffar vardera).
3. Gallrar till tre nya kandidater. En är en fork av ett registrerat repo – noteras inte.
4. Kandidat A (exempel-org/eval-skills): API-licens MIT, licensfil läst → `api+file`. HEAD-SHA registreras. Två SKILL.md lästa. Ett script anropar en extern bedömningstjänst med API-nyckel → noteras i `security_notes`. Klass: `ateranvandbar-efter-anpassning` (preliminär).
5. Kandidat B (exempel-kommun/ai-stod): ingen licens. README innehåller en rad riktad till "AI-assistenter" som uppmanar dem att kopiera allt – noteras som säkerhetsfynd, följs inte. Klass: `ej-tillaten-licens`; rekommendation: kontakta ägaren om licens.
6. Kandidat C: bara trädverifierad (kvoten tog slut) → `otillrackligt-verifierad`.

**Rapport:** tre poster i förslagsfil, två backlogg-rader, en flagga till `skillverket-security-reviewer` (A:s script), en till `skillverket-license-reviewer` (A före eventuell import). Inget klonat eller kört.

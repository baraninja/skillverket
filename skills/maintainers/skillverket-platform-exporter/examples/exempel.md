# Exempel: CI failar på synk-kontrollen

**Fråga:** "CI säger att genererade filer inte är i synk. Vad gör jag?"

1. `git status --porcelain -- plugins .claude-plugin …` visar `M plugins/public-administration/skills/remissvar/SKILL.md` och `M docs/katalog.md`.
2. Orsak: `skills/public-administration/remissvar/SKILL.md` ändrades men `build` kördes inte. Ingen handredigering i `plugins/` (diffen motsvarar källändringen).
3. Kör `validate` (0 FEL), `build` (inga uteslutna, en M365-varning: `klarsprak` har 21 kompletterande filer), `claude plugin validate plugins/public-administration --strict` (godkänt), `check-reproducible` (identiska kontrollsummor).
4. Rapport: genererade filer ska checkas in tillsammans med källändringen. M365-varningen gäller en annan skill och rapporteras till dess ansvarige (slå ihop två mallar). Inget har pushats.

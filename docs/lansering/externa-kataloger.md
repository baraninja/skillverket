# Externa kataloger, listor och communities

Research 2026-12-09 (publika sidor, inget inskickat). Krav ändras – kontrollera igen före anmälan. **Inget skickas in utan ägarens godkännande.**

## Indexeras automatiskt

| Katalog | Krav | Läge för Skillverket |
|---|---|---|
| Gemini CLI extension-galleri | GitHub-topic, `gemini-extension.json` i repots rot eller extensionmappar, taggad release | Pluginmapparna har `gemini-extension.json`. Kräver taggad release och publikt repo. |
| SkillsMP och liknande index | Publikt repo med `SKILL.md`-filer | Sker när repot är publikt |
| skills.sh | Räknar installationer via `npx skills add` | Sker vid användning |
| EU OSS Catalogue | Giltig `publiccode.yml` | Kräver att `publiccode.yml` skrivs (fortsatt utveckling) |

## Anmälan eller inskickning

| Katalog | Krav | Bedömning |
|---|---|---|
| AI-Lab-for-Cities-at-Harvard/civic-skill-exchange | PR till egen namnrymd eller formulär; SPDX-licens per skill och fält för datakänslighet, mänsklig granskning och användning | Bäst tematiskt. Börja med 2–3 generella skills. Skills skickas som kopior: kontrollera att CC BY 4.0-attributionen följer med. |
| github/awesome-copilot | Issue-formulär för externa plugins; granskning med risknivåer | Copilot CLI läser `.claude-plugin/marketplace.json` enligt dokumentationen – testa innan anmälan. |
| Anthropics plugin directory (claude.ai/directory) | Kräver inloggning; kraven kunde inte läsas | Kontrollera kraven i inloggat läge. |
| microsoft/cat-agent-skills | Bidrag ges under MIT | Endast om MIT-licensiering av den inskickade kopian accepteras (innehållet är CC BY 4.0) – ägarbeslut. |

## Kräver stjärnor eller visad användning

| Lista | Krav (ungefär) |
|---|---|
| travisvn/awesome-claude-skills | Minst 10 stjärnor |
| heilcheng/awesome-agent-skills | Minst 20 stjärnor, repo minst 14 dagar, enskilda skills |
| hesreallyhim/awesome-claude-code | 14 dagars aktivitet eller minst 100 stjärnor, via issue-formulär |
| VoltAgent/awesome-agent-skills | Visad användning |

## Offentlig sektor

| Katalog eller nätverk | Krav | Bedömning |
|---|---|---|
| offentligkod.se | En offentlig organisation använder projektet; OSI-godkänd licens | Apache-2.0 för kod uppfyller licenskravet, CC BY 4.0 för innehåll är inte OSI-licens. Vänta tills en organisation använder Skillverket. |
| Nosad | Nätverk för öppen källkod i offentlig sektor, inte katalog | Bra forum för att presentera projektet och hitta sakgranskare |
| Digital Public Goods Registry | Nio indikatorer, årlig förnyelse | Senare, när användning och styrning är etablerad |

## GitHub-topics

Satta på repot (20): `agent-skills`, `skill-md`, `claude-code`, `claude-skills`, `claude-code-plugin`, `codex`, `gemini-cli`, `github-copilot`, `copilot-studio`, `public-sector`, `govtech`, `civic-tech`, `government`, `local-government`, `open-government`, `digital-public-goods`, `sweden`, `swedish`, `plain-language`, `ai-agents`. Svenska topics som `offentlig-sektor` används inte i ekosystemet. Kombinationen `agent-skills` + `sweden` har bara ett fåtal repon, så nischen är i praktiken tom.

## Föreslagen ordning

1. **Vid lansering:** publikt repo, taggad release, topics (klart).
2. **Första veckorna:** civic-skill-exchange, awesome-copilot (efter test av Copilot CLI) och Anthropics katalog.
3. **När kraven på stjärnor är uppfyllda:** awesome-listorna.
4. **När en offentlig organisation använder Skillverket:** offentligkod.se och DPG.

Källa: [docs/research/skillbibliotek-2026-12.md](../research/skillbibliotek-2026-12.md).

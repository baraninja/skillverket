# Distribuera Skillverket i Microsoft 365

Guide för IT-administratörer.

Alla paket byggs automatiskt från samma källa som övriga plattformar (ADR-0002 och ADR-0008). Underlaget är Microsofts dokumentation, sammanställd i `docs/research/plattformar.md` och `docs/research/office-copilot.md` (december 2026).

> **Status:** Paketen är strukturellt verifierade. Manifesten valideras mot Microsofts JSON-scheman. Inget paket har provats i en verklig Microsoft 365-tenant. Prova först i en testmiljö eller med en pilotgrupp, och dokumentera resultatet med testprotokollet i `docs/plattformstester/m365-copilot.md`.

## Paket som byggs

| Paket | Sökväg i `dist/stable/packages/` | Används för | Installeras av |
|---|---|---|---|
| Personlig skill | `m365/<skill>-<version>.zip` | Copilot Chat (Ladda upp skill), Copilot i PowerPoint (+ → Välj skills → Lägg till) och Excel | Användaren |
| Agent Builder | `m365-agent-builder/<paket>-agent-builder.zip` | En zip med en skill-zip per skill (högst 8), färdiga agentinstruktioner och en guide | Användaren eller agentägaren |
| Deklarativ agent | `m365-app/<paket>-agent.zip` | App-paket med `manifest.json`, `declarativeAgent.json` (v1.9, `agent_skills`), ikoner och skills. Högst 8 skills | Administratören, eller användaren via sidladdning om policyn tillåter |
| Plugin-app-paket | `m365-plugin/<paket>-plugin.zip` | App-paket med `agentSkills` (manifest 1.28). Når Copilot Chat, Cowork, PowerPoint och Excel | Administratören |

Paketen bygger på verktygslådorna (`registry/collections.yaml`) och kategorierna. Det finns också ett **Office-paket** med de skills som har funktionsnivå för PowerPoint, Excel eller Word. En förteckning finns i `dist/stable/registry/m365-packages.json`.

## Filtyper och gränser

Copilot Chat och agenter accepterar inte `.svg`. PowerPoint accepterar inte `.png` eller `.pdf`. M365-utgåvan av varje skill innehåller därför bara filtyper som alla ytor accepterar: `.md .txt .csv .json .xml .html .py .js`. Övriga filer utesluts vid exporten. Skillens text för M365 hänvisar aldrig till en utesluten fil, vilket kontrolleras i valideringen.

Varje skill håller sig också inom de strängaste gränserna: högst 20 kompletterande filer, katalogdjup 3 och SKILL.md under 20 000 tecken. Agentinstruktionerna är under 8 000 tecken.

## Steg: central distribution

1. **Välj paket.** Välj plugin-app-paketet för det område ni vill erbjuda, till exempel `office-paketet-plugin.zip` eller en verktygslåda.
2. **Anpassa manifestet** om ni sprider paketet vidare: ändra `developer.privacyUrl` och `developer.termsOfUseUrl` till organisationens egna sidor och höj `version`. Behåll `id` om ni vill kunna uppdatera samma app.
3. **Ladda upp.** Microsoft 365 administrationscenter → **Agenter → Verktyg → Register → Ladda upp**. Menyvägen varierar mellan Microsofts sidor ("All agents → Add agent" och "Upload custom app"), men samma zip fungerar.
4. **Välj omfattning.** Alla användare, eller utvalda användare och grupper. Behörighet styrs per paket, inte per skill.
5. **Kontrollera åtkomst.** Under **Agenter → Inställningar → Agent and plugin access** ska kategorin "your organization" vara tillåten.
6. **Verifiera med en testanvändare:**
   - PowerPoint: + → Välj skills
   - Excel: @skillnamn
   - Copilot Chat
   - Cowork: Plugins → Discover

   Fyll i testprotokollet.

## Licenser, kostnader och begränsningar

- **Licenser:**
  - Personliga skills i Copilot Chat, PowerPoint och Excel kräver en Microsoft 365 Copilot-licens.
  - Agent Builder fungerar med Copilot Chat utan tilläggslicens. Kunskap från SharePoint och inbäddade filer kräver licens eller betalning per användning.
- **Cowork** är en förhandsversion. Den kräver licens och debiteras dessutom användningsbaserat enligt Microsofts FAQ. Inom EU Data Boundary används bara GPT-modeller.
- **Information Barriers.** Tenanter med Purview Information Barriers saknar skills i Chat.
- **Skript** körs i Microsofts sandlåda utan nätverk. Det är inte dokumenterat att skript körs i PowerPoint-appen. Office-skills fungerar därför med enbart instruktioner i apparna, och skriptdelen används i Chat, agenter och Cowork.
- **Word** saknar dokumenterat stöd för egna skills. Word-relaterade skills ger vägledning som användaren använder i Copilot i Word.

## Validera själv

```bash
.venv/bin/python -m tooling.skillverket build
# Hämta Microsofts scheman (teams-1.28.json och da-1.9.json) till en mapp och validera:
SKILLVERKET_MS_SCHEMAS=/sökväg/till/scheman .venv/bin/python -m tooling.skillverket m365-check
```

Microsofts verktyg `wiqd plugin validate` beskrivs som offline-kapabelt och kan användas som komplement. Det är inte provat av projektet.

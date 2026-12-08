# Microsoft 365 Copilot

Sedan november 2026 kan Microsoft 365 Copilot använda skills i Agent Skills-format. AI-verkstaden tillhandahåller en zip-fil per skill med `SKILL.md` i roten, som Copilot kräver.

## Vem kan använda skills?

| Funktion | Licens | Kommentar |
|---|---|---|
| Personliga skills i Copilot Chat | Microsoft 365 Copilot (tilläggslicens) | Inte tillgängligt i den kostnadsfria Copilot Chat |
| Skills i agenter (Agent Builder) | Agent Builder kan användas utan tilläggslicens | Vissa kunskapskällor kräver licens eller betalning per användning |
| Hela organisationen | Administratör | App-paket via administrationscentret, delvis förhandsversion |
| Copilot Studio | Copilot Credits | Behövs inte för AI-verkstadens skills |

Administratören kan ha stängt av skills, och de saknas i organisationer med informationsbarriärer (Purview Information Barriers).

## Ladda upp en personlig skill

1. Ladda ner skillens zip-fil för Microsoft 365. Den finns på skillens sida under *Installera → Microsoft 365 Copilot*.
2. Öppna Copilot Chat och välj **Agenter → Fler agenter → Lägg till → Ladda upp skill**.
3. Välj zip-filen.
4. Ställ en fråga som passar skillen. Copilot använder den automatiskt, eller när du ber om det.

## Dela med kollegor via Agent Builder

1. Skapa en ny agent i Agent Builder.
2. Ladda upp upp till åtta skill-zippar under **Konfigurera → Skills**, till exempel en hel verktygslåda.
3. Ge agenten en kort instruktion: *"Använd AI-verkstadens skills när de är relevanta och följ deras principer om källor, osäkerhet och mänsklig granskning."*
4. Dela agenten med dina kollegor.

## I PowerPoint och Excel

Copilot i PowerPoint och Excel kan också använda skills. Lägg skillen i mappen *Skills* i din OneDrive, eller ladda upp den i Copilot Chat.

- **PowerPoint:** välj skillen under **+ → Välj skills**.
- **Excel:** skriv `@` och skillens namn.

AI-verkstadens visuella skills har avsnitt för varje app. Där styr de Copilots egna funktioner, som struktur, diagram, formatering och granskning. Skripten, till exempel för en redigerbar presentation med native-diagram, körs i Copilot Chat eller i en agent. Det är inte dokumenterat att de kan köras inne i apparna. Word laddar inga egna skills. `dokumentdesign` ger i stället färdiga uppmaningar för Copilot i Word.

Funktionsnivån per app visas på varje skills sida under *Funktionsnivå per miljö*.

## Hela organisationen

AI-verkstaden bygger färdiga paket för varje verktygslåda, kategori och Office-paketet:

- **Agent Builder-paket** med upp till åtta skill-zippar och en agentinstruktion att klistra in.
- **Deklarativ agent** (app-paket, `declarativeAgent.json` v1.9) som IT sidladdar eller publicerar.
- **Plugin-app-paket** (manifest 1.28 med `agentSkills`) som en administratör laddar upp i administrationscentret. Det når Copilot Chat, Cowork, PowerPoint och Excel.

Paketen kontrolleras mot Microsofts JSON-scheman vid varje bygge. De är ännu inte provade i någon organisation. Se sidan *För IT*.

## Begränsningar

- Skillens instruktioner bör vara under 20 000 tecken. AI-verkstadens export kontrollerar det.
- Bara vissa filtyper tillåts. Exporten utesluter till exempel SVG.
- Scripts körs i en sandbox utan nätverk.
- Skill-filer lagras i organisationens SharePoint Embedded-miljö och känslighetsetiketter behålls.

## Status

Formatet följer Microsoft Learn (2026-11-19). AI-verkstaden har ännu inte testat paketen i en Microsoft 365-tenant. Plattformsstatus är därför *paketerad*. Ett manuellt testprotokoll finns i repositoryt (`docs/plattformstester/m365-copilot.md`).

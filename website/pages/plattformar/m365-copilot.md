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

## Hela organisationen

IT kan bygga ett app-paket (`manifest.json` med `agentSkills`) från AI-verkstadens plugin-mappar, till exempel med Microsoft 365 Agents Toolkit. Paketet laddas upp i administrationscentret. Verktygen för detta är delvis i förhandsversion.

## Begränsningar

- Skillens instruktioner bör vara under 20 000 tecken. AI-verkstadens export kontrollerar det.
- Bara vissa filtyper tillåts. Exporten utesluter till exempel SVG.
- Scripts körs i en sandbox utan nätverk.
- Skill-filer lagras i organisationens SharePoint Embedded-miljö och känslighetsetiketter behålls.

## Status

Formatet följer Microsoft Learn (2026-11-19). AI-verkstaden har ännu inte testat paketen i en Microsoft 365-tenant. Plattformsstatus är därför *paketerad*. Ett manuellt testprotokoll finns i repositoryt (`docs/plattformstester/m365-copilot.md`).

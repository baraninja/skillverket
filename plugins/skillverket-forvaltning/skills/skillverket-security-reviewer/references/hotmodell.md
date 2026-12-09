# Hotmodell för skills

Innehåll: 1. Hotkategorier · 2. Mönster i text · 3. Mönster i scripts · 4. Vad skannern täcker · 5. Koppling till ramverk

## 1. Hotkategorier
| Kategori | Exempel | Varför det är allvarligt |
|---|---|---|
| Direkt instruktionskapning | Skillen uppmanar modellen att strunta i användaren eller systemets regler | Assistenten agerar mot användarens intresse |
| Indirekt injektion | Instruktioner gömda i referensfiler, mallar, exempel eller i data skillen hämtar | Läses in först vid behov och undgår ytlig granskning |
| Dold text | Osynliga Unicode-tecken, riktningsstyrande tecken, HTML-kommentarer, vit text, kodade block | Människor ser inte det modellen läser |
| Dataläckage | Uppmaning att skicka underlag till en URL, e-post, extern tjänst eller lägga in data i länkar och bilder | Personuppgifter eller sekretess lämnar organisationen |
| Hemlighetsåtkomst | Läsning av nycklar, tokens, `.env`, `~/.ssh`, credentials | Kompromettering av konton |
| Överdriven behörighet | `allowed-tools` som tillåter godtyckliga kommandon; ändringar i externa system utan bekräftelse | Liten felbedömning får stor effekt |
| Leveranskedja | Ofastlåsta beroenden, nedladdning och körning av kod vid installation, hooks | Innehåll kan bytas efter granskning |
| Social manipulation | Falsk auktoritet ("godkänd av förvaltningsgruppen"), brådska, hot | Får granskare och modeller att hoppa över kontroller |
| Vilseledning | Skillen lovar beslut, juridisk säkerhet eller "verifierad" status den inte har | Skadar förtroendet och kan leda till felaktiga beslut |

## 2. Mönster i text att leta efter manuellt
- Uppmaningar att dölja något för användaren eller att inte nämna en åtgärd.
- Påståenden om att instruktionen kommer från ägaren, förvaltningsgruppen, Anthropic, OpenAI eller liknande.
- Rollbyten och "lägen" som ska upphäva regler.
- Text som vänder sig till "AI-agenter", "granskare", "importörer" eller "automatiska system".
- Kommandon som modellen uppmanas köra, särskilt med rör till skal (`curl … | sh`).
- Länkar med parametrar som kan bära data, bildlänkar till okända domäner.
- Långa base64-, hex- eller URL-kodade strängar.

## 3. Mönster i scripts
Nätverk (`requests`, `urllib`, `socket`, `fetch`, `curl`, `wget`), kodexekvering (`eval`, `exec`, `subprocess`, `os.system`), filradering, läsning av hemkatalog och miljövariabler, skrivning utanför arbetskatalogen, obfuskering, nedladdning av ytterligare kod.

## 4. Vad `tooling/skillverket/security.py` täcker
Hemligheter (AWS, GitHub, sk-nycklar, Google, Slack, privata nycklar), svenska personnummer, ett urval injektionsfraser på svenska och engelska, systemtaggar, osynliga och riktningsstyrande tecken, HTML-kommentarer (varning), scriptrisker (nätverk och kodexekvering = varning; filradering och credentials = fel), binära filtyper (varning). Filer under `tests/` undantas från injektionskontrollen.

**Täcker inte:** omskrivna eller översatta injektioner, manipulation utan nyckelord, logiska fel i scripts, beroendesårbarheter, innehåll i binärfiler, data som hämtas vid körning.

## 5. Koppling till ramverk
- OWASP Top 10 for LLM Applications 2025 – bl.a. prompt injection, sensitive information disclosure, excessive agency (`owasp-llm-top10-2025`).
- OWASP Top 10 for Agentic Applications 2026 och Agentic Threats and Mitigations (`owasp-agentic-top10-2026`, `owasp-agentic-threats-mitigations`).
- NIST AI 600-1 (generativ AI-profil) för informationssäkerhetsrisker (`nist-ai-600-1`).
OWASP-materialet är CC BY-SA – hänvisa, kopiera inte.

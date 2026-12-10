# Källor för Promptdesign

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Förordning (EU) 2024/1689 om harmoniserade regler för artificiell intelligens (AI-förordningen)**, Ändrad genom förordning (EU) 2026/1744 (AI-omnibus). Europaparlamentet och rådet (2024-07-12) – https://eur-lex.europa.eu/eli/reg/2024/1689/oj
  - Stöder: AI-förordningen trädde i kraft den 1 augusti 2024
  - Stöder: Förbjudna AI-praktiker och kravet på AI-kunnighet gäller från 2 februari 2025
  - Stöder: Skyldigheter för AI-modeller för allmänna ändamål gäller från 2 augusti 2025
  - Begränsning: Datumen ändrades genom omnibusen 2026 – ange alltid källa och kontrollera konsoliderad version. Konsoliderad text saknar rättslig verkan; endast EUT gäller.
- **Förordning (EU) 2026/1744 om ändring av AI-förordningen (Digital Omnibus on AI)**, Offentliggjord i EUT 2026-07-24, i kraft 2026-07-27. Europaparlamentet och rådet (2026-07-24) – https://eur-lex.europa.eu/eli/reg/2026/1744/oj
  - Stöder: AI-omnibusen sköt upp tillämpningen av högriskkraven i AI-förordningen till december 2027 respektive augusti 2028
  - Stöder: Omnibusen justerade också kravet på AI-kunnighet och införde nya förbud mot vissa skadliga generativa AI-praktiker
  - Begränsning: Innehåll bekräftat via sekundärkällor (advokatbyråer); läs EUT-texten innan detaljer citeras.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Offentlighets- och sekretesslag (2009:400)**, SFS 2009:400 i senaste lydelse. Riksdagen (SFS 2009:400) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/offentlighets-och-sekretesslag-2009400_sfs-2009-400/
  - Stöder: Sekretess hindrar inte att uppgifter lämnas till en leverantör som endast tekniskt bearbetar eller lagrar dem för myndighetens räkning, under förutsättningar i 10 kap. 2 a § OSL – relevant vid bedömning av externa AI-tjänster
  - Stöder: Statistiksekretess gäller enligt 24 kap. 8 §
  - Begränsning: Ändrades 2026 (prop. 2025/26:191) bl.a. för enskilda huvudmän i skolväsendet.
- **Språklag (2009:600)**, SFS 2009:600. Riksdagen (SFS 2009:600) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/spraklag-2009600_sfs-2009-600/
  - Stöder: Språket i offentlig verksamhet ska vara vårdat, enkelt och begripligt (11 §)
  - Stöder: Svenska är huvudspråk i Sverige (4 §)

## Officiella rekommendationer och vägledningar

- **Riktlinjer för generativ AI inom offentlig förvaltning**, 2025 (regeringsuppdrag Fi2024/01535). Myndigheten för digital förvaltning (Digg) och Integritetsskyddsmyndigheten (IMY) (2025-01-20) – https://www.digg.se/ai-for-offentlig-forvaltning/riktlinjer-for-generativ-ai
  - Stöder: Digg och IMY tog i januari 2025 fram nationella, icke bindande riktlinjer för generativ AI i offentlig förvaltning
  - Stöder: Myndigheter bör bl.a. bedöma om automatiserat beslutsfattande och överföring till tredjeland förekommer
  - Begränsning: Ingen uppdaterad version hittad. Digg uppgår i Digitaliseringsmyndigheten 2027-01-01 – URL kan ändras.
- **GDPR vid användning av generativ AI**, 2025. Integritetsskyddsmyndigheten (IMY) (2025-02-05) – https://www.imy.se/publikationer/gdpr-vid-anvandning-av-generativ-ai/
  - Stöder: Användning av generativ AI med personuppgifter kräver rättslig grund, ändamålsbegränsning och ofta en konsekvensbedömning

## Etablerad praxis

- **Prompt engineering overview och Prompting best practices (Claude-dokumentationen)**, Löpande uppdaterad webbdokumentation (kontrollerad 2026-12-08). Anthropic – https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
  - Stöder: Promptarbete förutsätter tydliga framgångskriterier och ett sätt att testa mot dem
  - Stöder: Tekniker som tydlighet, exempel, strukturerande taggar, rollangivelse och uppdelning i steg beskrivs som vedertagna
  - Begränsning: Leverantörsspecifik teknisk referens, inte oberoende forskning. Adressen flyttades från docs.anthropic.com till platform.claude.com; kan ändras igen.
- **Prompt engineering (OpenAI API-dokumentation)**, Löpande uppdaterad webbdokumentation (kontrollerad 2026-12-08). OpenAI – https://developers.openai.com/api/docs/guides/prompt-engineering
  - Stöder: Meddelanderoller, tydlig formatering med Markdown eller XML, exempel (few-shot) och relevant kontext är vedertagna tekniker
  - Stöder: Prompter bör versionshanteras och testas när modellen byts
  - Begränsning: Leverantörsspecifik teknisk referens. Adressen flyttades från platform.openai.com till developers.openai.com.
- **Prompt design strategies (Gemini-dokumentationen)**, Löpande uppdaterad webbdokumentation (kontrollerad 2026-12-08). Google – https://aistudio.google.com/docs/prompting-strategies
  - Stöder: Tydliga instruktioner, exempel, kontext, uppdelning i komponenter och iteration är vedertagna tekniker för promptdesign
  - Begränsning: Leverantörsspecifik teknisk referens. Adressen flyttades från ai.google.dev till aistudio.google.com.
- **Prompt engineering techniques (Microsoft Foundry, Microsoft Learn)**, Sidan daterad 2026-05-13. Microsoft (2026-05-13) – https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering
  - Stöder: Sidan beskriver instruktioner, primärt innehåll, exempel, tydlig syntax, uppdelning av uppgiften och förankring i källmaterial
  - Stöder: Microsoft anger att en välfungerande prompt i ett scenario inte säkert generaliserar och att svaren ändå måste valideras
  - Stöder: Att ge modellen en utväg (t.ex. svara "hittades inte") kan minska påhittade svar
  - Begränsning: Leverantörsspecifik teknisk referens; Microsoft anger själv att teknikerna inte rekommenderas oförändrade för resonerande modeller.
- **OWASP Top 10 for LLM Applications 2025**, 2025. OWASP GenAI Security Project (2024-11-18) – https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
  - Stöder: Prompt injection är den främsta säkerhetsrisken för LLM-applikationer (LLM01:2025)
  - Stöder: 2025-listan lade till bl.a. system prompt leakage och vector/embedding weaknesses
  - Begränsning: Uppdateras årligen; kontrollera ny version.

Gäller version 0.1.0 (2026-12-08).

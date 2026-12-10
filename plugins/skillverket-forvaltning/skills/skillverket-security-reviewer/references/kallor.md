# Källor för Säkerhetsgranskning (förvaltning)

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Rättsliga krav

- **Offentlighets- och sekretesslag (2009:400)**, SFS 2009:400 i senaste lydelse. Riksdagen (SFS 2009:400) (2009) – https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/offentlighets-och-sekretesslag-2009400_sfs-2009-400/
  - Stöder: Sekretess hindrar inte att uppgifter lämnas till en leverantör som endast tekniskt bearbetar eller lagrar dem för myndighetens räkning, under förutsättningar i 10 kap. 2 a § OSL – relevant vid bedömning av externa AI-tjänster
  - Stöder: Statistiksekretess gäller enligt 24 kap. 8 §
  - Begränsning: Ändrades 2026 (prop. 2025/26:191) bl.a. för enskilda huvudmän i skolväsendet.
- **Förordning (EU) 2016/679 – allmän dataskyddsförordning (GDPR)**, Tillämplig sedan 2018-05-25. Europaparlamentet och rådet (2016-04-27) – https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - Stöder: Personuppgifter ska behandlas lagligt, korrekt och öppet, för särskilda ändamål och inte i större omfattning än nödvändigt (artikel 5)
  - Stöder: En konsekvensbedömning krävs när behandling sannolikt leder till hög risk för fysiska personers rättigheter (artikel 35)
  - Stöder: Enskilda har rätt att inte bli föremål för enbart automatiserade beslut med rättsliga följder (artikel 22)
  - Begränsning: Kommissionens digitala omnibus (förslag 2025) kan ändra GDPR – lagstiftningsprocessen pågick 2026-12-08.

## Etablerad praxis

- **OWASP Top 10 for LLM Applications 2025**, 2025. OWASP GenAI Security Project (2024-11-18) – https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
  - Stöder: Prompt injection är den främsta säkerhetsrisken för LLM-applikationer (LLM01:2025)
  - Stöder: 2025-listan lade till bl.a. system prompt leakage och vector/embedding weaknesses
  - Begränsning: Uppdateras årligen; kontrollera ny version.
- **OWASP Top 10 for Agentic Applications for 2026**, 2026 (ASI01–ASI10). OWASP GenAI Security Project (Agentic Security Initiative) (2025-12-09) – https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
  - Stöder: De främsta riskerna för AI-agenter inkluderar kapning av agentens mål (ASI01), missbruk av verktyg (ASI02) och identitets- och behörighetsmissbruk (ASI03)
  - Begränsning: Fullständig lista ska läsas på källan; ny version kan komma 2027.
- **Agentic AI – Threats and Mitigations**, 1.0. OWASP GenAI Security Project (Agentic Security Initiative) (2025-02) – https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/
  - Stöder: Agentiska system har särskilda hot som minnesförgiftning, verktygsmissbruk och privilegieeskalering
  - Begränsning: Publiceringsdatum bör bekräftas på sidan.
  - Verifieringsstatus: partially-verified – kontrollera uppgiften.
- **Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)**, NIST AI 600-1. National Institute of Standards and Technology (NIST) (2024-07-26) – https://doi.org/10.6028/NIST.AI.600-1
  - Stöder: Generativ AI medför särskilda risker som konfabulering, informationsintegritet, informationssäkerhet och skadligt innehåll
  - Stöder: Generativa AI-system bör testas med red teaming och förhandsutvärdering före driftsättning
  - Begränsning: Frivillig profil; amerikansk politisk kontext kan påverka framtida revisioner.

Gäller version 0.1.1 (2026-12-09).

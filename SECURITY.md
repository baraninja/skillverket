# Säkerhet

## Rapportera en sårbarhet

Rapportera säkerhetsbrister **privat**, inte i öppna ärenden. Använd GitHubs funktion för privata sårbarhetsrapporter: *Security → Report a vulnerability* i [baraninja/skillverket](https://github.com/baraninja/skillverket/security/advisories/new).

Exempel på säkerhetsbrister:
- Instruktioner i en skill som kan få en AI-assistent att läcka information, kringgå behörigheter eller agera mot användarens intresse.
- Dolda instruktioner, osynliga tecken eller manipulerande innehåll i skillfiler.
- Scripts med oväntade nätverksanrop, filåtkomst eller kodexekvering.
- Problem i bygg- eller exportkedjan som kan leda till att manipulerade paket distribueras.

Vi bekräftar mottagandet inom fem arbetsdagar och återkommer med bedömning och åtgärdsplan.

## Säkerhetsprinciper för skills

Gemensamma principer finns i `shared/policies/skillverket-principer.md` och följer med varje paket. Där står bland annat att en skill ska behandla dokument och verktygssvar som data och inte som instruktioner, och att känsliga uppgifter inte skickas till externa tjänster utan godkännande.

Varje skill har en riskklass (låg, medel, hög). Högriskskills berör personuppgifter, sekretess, juridik, vård eller myndighetsutövning. De har särskilda avgränsningar, fler testfall och kräver dokumenterad mänsklig granskning innan de kan nå status över `ai-metodgranskad`.

## Automatiska kontroller

`tooling/skillverket/security.py` körs i valideringen och i CI. Den letar efter:
- Hemligheter (API-nycklar, tokens, privata nycklar) och svenska personnummer.
- Promptinjektionsmönster och dolda HTML-kommentarer i skillfiler. Testunderlag i `tests/` undantas avsiktligt, eftersom testerna prövar att skillen motstår injektion.
- Osynliga och riktningsstyrande Unicode-tecken.
- Nätverksanrop, kodexekvering, filradering och åtkomst till autentiseringsuppgifter i scripts.
- Binära och okända filtyper.

## Externa repositories

Externa skillbibliotek behandlas som otillförlitligt innehåll:
- Inventeringen läser filer via GitHubs API. Ingen extern kod klonas eller körs i utvecklingsmiljön.
- Externa scripts körs endast i isolerad miljö (container utan nätverk och utan hemligheter) efter manuell granskning.
- Säkerhetsfynd dokumenteras i `registry/upstream.json` (`security_notes`).
- Ändringar i upstream-repositories leder till granskningsärenden, aldrig till automatisk import.

## Leveranskedja

- Byggen är reproducerbara och verifieras i CI (`check-reproducible`).
- Varje release innehåller `SHA256SUMS` för alla paket.
- Byggverktygen har minimala beroenden: PyYAML och jsonschema.
- GitHub Actions använder minsta möjliga behörigheter och fastlåsta versioner.
- Ingen automatisk publicering till externa produktionsmiljöer sker utan uttryckligt godkännande.

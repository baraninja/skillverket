# Drift på Cloudflare

Skillverkets webbplats är statisk och driftsätts med **Cloudflare Workers Static Assets** på gratisnivån. Ingen Worker-kod körs för webbplatsen, så förfrågningar räknas inte mot gratisnivåns gräns för anrop.

| Miljö | Adress | Worker | Skydd | Driftsätts |
|---|---|---|---|---|
| Utveckling | https://dev.skillverket.se | `skillverket-dev` | Cloudflare Access (endast namngivna konton), `noindex` | Automatiskt vid push till `main` |
| Produktion | https://skillverket.se | `skillverket` | Publik, indexeras | Manuellt, via GitHub-miljön `production` (godkännare: ägaren) |
| Omdirigering | https://www.skillverket.se | `skillverket-www` | – | Manuellt med wrangler (se nedan); 301 till skillverket.se med sökväg och query |

**Zoninställningar:** minsta TLS-version är 1.2 och "Always Use HTTPS" är påslaget (satt 2026-12-09).

**Status (2026-12-10):** Skillverket är publikt lanserat. skillverket.se serverar v0.1.0 (driftsatt via workflowet med `environment: production` och `index`), www.skillverket.se omdirigerar med 301, och dev.skillverket.se är fortfarande skyddad av Cloudflare Access. Repot `baraninja/skillverket` är publikt.

**Cloudflares hanterade robots.txt** är påslagen för zonen. Cloudflare lägger då sina egna regler före Skillverkets: sökmotorer tillåts (`Content-Signal: search=yes`), men träningscrawlare för AI (bland andra GPTBot, ClaudeBot, Google-Extended och CCBot) blockeras och `ai-train=no` anges. Det är en zoninställning i Cloudflare (*AI Crawl Control / Managed robots.txt*), inte en del av bygget. Samma inställning gör att dev.skillverket.se/robots.txt svarar utan inloggning; övriga sökvägar på dev kräver Access.

## Flöde

```
python -m tooling.skillverket build                        # miljöoberoende, reproducerbart
python -m tooling.skillverket deploy-prepare --env dev     # _headers, robots.txt, exponerings- och länkkontroll
wrangler deploy --env dev                                   # eller: wrangler deploy (produktion)
```

`deploy-prepare` stoppar driftsättningen om webbplatsen innehåller:
- otillåtna filer, som `.git`, `.env`, nycklar, `__pycache__`, wrangler-konfiguration, eval-körningar eller loggar,
- strängar som ser ut som hemligheter, till exempel Cloudflare-, GitHub-, Anthropic- eller AWS-nycklar och privata nycklar,
- lokala sökvägar,
- filer över gratisnivåns gräns på 25 MiB, eller fler än 20 000 filer,
- trasiga interna länkar.

## Säkerhetsheaders och cache

Headers och cache sätts i den genererade filen `_headers` (se `tooling/skillverket/deploy.py`). Cloudflare läser filen men serverar den inte.

**Headers på alla sidor**
- HSTS: ett år, gäller även underdomäner.
- `X-Content-Type-Options: nosniff`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy`, som stänger av kamera, mikrofon, position, betalning och USB.
- `Cross-Origin-Opener-Policy: same-origin`
- `X-Frame-Options: SAMEORIGIN`

**Content-Security-Policy**
- Webbplatsen tillåter bara egna resurser och inga inbäddade skript.
- Galleriets fristående demonstrationer får ha inbäddade skript, men inga externa resurser.

**Cache**

| Innehåll | Cachetid |
|---|---|
| HTML | Revalideras vid varje besök (Cloudflares standard, med ETag) |
| `/assets/` | 1 dygn |
| `/registry/` | 5 minuter, med CORS öppet för maskinläsning |
| Paket | 1 timme |

## Behörigheter och hemligheter

| Var | Namn | Innehåll |
|---|---|---|
| GitHub Secret | `CLOUDFLARE_API_TOKEN` | Minimal token för driftsättning av Workers |
| GitHub Variable | `CLOUDFLARE_ACCOUNT_ID` | Konto-id, som inte är hemligt |

Workflowet `.github/workflows/deploy.yml` startas aldrig av pull requests och använder inte `pull_request_target`. Kod från forkar kommer därför aldrig åt hemligheterna. Wrangler är låst till en exakt version.

## Publik lansering (genomförd 2026-12-10)

Stegen nedan är genomförda och står kvar som referens, till exempel vid flytt till en annan zon eller ett annat konto.


1. Lägg till `"routes": [{ "pattern": "skillverket.se", "custom_domain": true }]` på toppnivån i `wrangler.jsonc`.
2. Kör workflowet med `environment: production`. Från lanseringen kryssas `index` alltid i vid driftsättning till produktion. Kryssa i `index` först när sökmotorer ska få indexera webbplatsen; då körs `deploy-prepare --env production --index`. Utan krysset blir `robots.txt` `Disallow: /`.
3. Driftsätt omdirigeringen: `wrangler deploy -c deploy/cloudflare/www-redirect/wrangler.jsonc`. Befintliga A-, AAAA- och CNAME-poster för skillverket.se och www måste tas bort först, annars vägrar Cloudflare koppla domänen ("already has externally managed DNS records").
4. Lägg till godkännare för GitHub-miljön `production` (genomfört: ägaren).
5. Verifiera DNS, certifikat, headers, omdirigering, sitemap och nedladdningar mot produktionsadressen.

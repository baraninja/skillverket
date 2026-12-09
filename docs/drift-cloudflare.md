# Drift på Cloudflare

Skillverkets webbplats är statisk och driftsätts med **Cloudflare Workers Static Assets** på gratisnivån. Ingen Worker-kod körs för webbplatsen, så förfrågningar räknas inte mot gratisnivåns gräns för anrop.

| Miljö | Adress | Worker | Skydd | Driftsätts |
|---|---|---|---|---|
| Utveckling | https://dev.skillverket.se | `skillverket-dev` | Cloudflare Access (endast namngivna konton), `noindex` | Automatiskt vid push till `main` |
| Produktion | https://skillverket.se | `skillverket` | Publik | Manuellt, via GitHub-miljön `production` |
| Omdirigering | https://www.skillverket.se | `skillverket-www` | – | Vid publik lansering |

**Zoninställningar:** minsta TLS-version är 1.2 och "Always Use HTTPS" är påslaget (satt 2026-12-09).

**Status (2026-12-09):** utvecklingsmiljön är driftsatt och skyddad av Access. Produktionen är förberedd men domänen är inte kopplad och www-omdirigeringen är inte driftsatt. Den publika lanseringen kräver ägarens godkännande.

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

## Publik lansering (kräver godkännande)

1. Lägg till `"routes": [{ "pattern": "skillverket.se", "custom_domain": true }]` på toppnivån i `wrangler.jsonc`.
2. Kör workflowet med `environment: production`. Kör `deploy-prepare --env production --index` först när sökmotorer ska få indexera webbplatsen.
3. Driftsätt omdirigeringen: `wrangler deploy -c deploy/cloudflare/www-redirect/wrangler.jsonc`.
4. Ta bort texten "Förhandsversion" i sidhuvudet (`tooling/skillverket/website.py`).
5. När repot är publikt: lägg till godkännare för GitHub-miljön `production`. I privata repon kräver det GitHub Enterprise.
6. Verifiera DNS, certifikat, headers, omdirigering, sitemap och nedladdningar mot produktionsadressen.

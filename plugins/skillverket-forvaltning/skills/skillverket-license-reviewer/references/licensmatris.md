# Licensmatris för Skillverket

Utgångspunkt: projektets innehåll är CC BY 4.0 och verktyg/kod Apache-2.0 (licensmodell A, beslutad 2026-12-09, `docs/licensmodell.md`).

| SPDX | Bearbeta in i CC BY 4.0-skill? | Villkor att uppfylla |
|---|---|---|
| CC0-1.0 | Ja | Inga krav; ange ändå i `upstream` för spårbarhet |
| MIT | Ja | Behåll upphovsrätts- och licensnotis (attribution i LICENSE.txt genereras) |
| BSD-2-Clause / BSD-3-Clause | Ja | Som MIT; BSD-3 förbjuder användning av namn för marknadsföring |
| Apache-2.0 | Ja | Licenskopia, märk ändrade filer, behåll notiser, ta med NOTICE-innehåll (avsnitt 4); patentvillkor |
| CC-BY-4.0 | Ja | Upphovsperson, notiser, länk, ange ändringar (avsnitt 3(a)) |
| CC-BY-SA-4.0 | Nej (copyleft) | Bearbetning måste licensieras BY-SA; kräver förvaltningsbeslut om skillens licens |
| GPL-2.0/3.0, AGPL-3.0 | Nej | Copyleft; inte för skills eller tooling utan särskilt beslut |
| CC-BY-NC-*, CC-BY-ND-* | Nej | NC begränsar kommersiell användning; ND förbjuder bearbetning |
| NOASSERTION / ingen | Nej | Ingen rätt att kopiera eller bearbeta |
| Egen/okänd text ("free to use") | Oklart | Lyft till jurist; behandla som nej tills vidare |

## Särskilda fall
- **Licensfil saknas i skillmappen men finns i roten:** rotlicensen gäller om inget annat anges; notera.
- **Flera licenser i samma mapp:** varje fil bedöms för sig.
- **Licens ändrad efter läst commit:** den commit du pinnar avgör; dokumentera.
- **Svenska författningar och myndighetsbeslut:** fria (1 kap. 9 § upphovsrättslagen). Myndigheters vägledningar och handböcker kan vara skyddade; citera med egna ord och källhänvisning.
- **Standarder (ISO, SIS):** återge aldrig text; beskriv och hänvisa.
- **OWASP-material:** ofta CC BY-SA – hänvisa, kopiera inte in.
- **Varumärken:** licenser ger ingen rätt till namn och logotyper.

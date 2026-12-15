# ADR-0010: Insikter – redaktionell kunskapsdel i den statiska webbplatsen

Status: beslutad 2026-12-14

## Sammanhang

Skillverket får en tredje huvuddel vid sidan av katalogen och testerna: **Insikter** (*Insights*), med analyser, forskningsöversikter, experimentrapporter, perspektiv och utvecklingsloggar. Katalogen visar vad man kan göra, testerna vad som fungerar, och Insikter diskuterar varför och vad det betyder.

Krav: artiklar i Markdown med strukturerad metadata, svensk och engelsk version, kategorier och ämnen, serier, författare, källor med granskningsstatus, versionshistorik, permanenta adresser, RSS, sitemap och schema.org, och validering av metadata, interna länkar och språkversioner. Inget externt CMS och inga nya beroenden.

## Beslut

1. **Innehållet ligger i `insights/`**: `taxonomy.yaml` (typer, ämnen, källtyper), `authors.yaml`, `series.yaml` och en mapp per artikel, `articles/<id>/` med `meta.yaml`, `sv.md` och `en.md`. Artikelns id är stabilt; sökvägen styrs av `slug` i respektive språkfil.
2. **Generatorn är `tooling/skillverket/insights.py`** och anropas från `website.build_site` på samma sätt som Metodbiblioteket (ADR-0009). Den använder sidmallen `page()`, som fått parametrar för extra head-innehåll (JSON-LD), robots-tagg och Open Graph-typ.
3. **Markdown utökas sparsamt**: källhänvisningar `[@id]` numreras i ordning; markerade rutor `> [!resultat|tolkning|hypotes|notera]` skiljer belagda resultat från tolkningar och hypoteser; `{{figur:id}}` bäddar in självgenererade SVG-figurer ur `insights_figures.py`; interna länkar `insikt:`, `skill:`, `metod:` och `testresultat:` kontrolleras vid validering.
4. **Källtyp visas vid varje källa** (sakkunniggranskad, preprint, officiell, standard, bok, övrig, Skillverket) så att läsaren kan skilja forskning från preprints och egna resultat.
5. **Utkast** (`status: draft`) byggs bara när `SKILLVERKET_DRAFTS=1`, vilket deploy-arbetsflödet sätter enbart för dev-miljön. Utkast får `noindex`, en synlig utkastbanner och `data-draft="1"`, och utesluts ur RSS och sitemap. `deploy-prepare --env production` stoppar driftsättningen om någon sida har `data-draft="1"`. En publicerad artikel får inte länka till ett utkast.
6. **Oberoende och AI-medverkan redovisas på varje artikel**: fältet `ai_assistance` är obligatoriskt, och varje artikel och författarsida anger att Skillverket är ett oberoende projekt och att texten inte representerar någon arbetsgivare.

## Konsekvenser

- Artiklar granskas och publiceras genom pull requests, med samma CI som resten av repot.
- Nya ämnen, typer och författare kräver en ändring i YAML-filerna, vilket gör taxonomin granskningsbar.
- Figurer skrivs som kod. Det håller dem tillgängliga (textbeskrivning, ljust och mörkt läge) men kräver Python för nya figurer.
- Engelska ämnessidor använder ämnets svenska id i adressen (`en/insights/topics/<id>/`) för att adresserna ska vara stabila.

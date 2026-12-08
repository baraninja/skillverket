# ADR-0002: En källa, genererade exporter

**Status:** Beslutad 2026-12-08

## Beslut
Metodinnehåll förvaltas bara i `skills/`. Bygget injicerar gemensamma principer (`shared/policies/`), genererar `references/kallor.md` från källregistret och lägger till licensfil. Plattformspaket, register, katalogdokument och webbplats genereras. Ingenting underhålls manuellt på flera ställen.

## Konsekvenser
+ En ändring i en princip eller en källa slår igenom i alla paket vid nästa bygge.
+ Paketen är självbärande: varje paket innehåller allt modellen behöver.
− Källträdet innehåller hänvisningar till filer som först finns i paketet. Valideringen har en vitlista för dessa.

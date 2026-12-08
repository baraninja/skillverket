# ADR-0004: metadata.yaml vid sidan av SKILL.md

**Status:** Beslutad 2026-12-08

## Beslut
Katalogmetadata, det vill säga svenskt och engelskt namn, målgrupper, kategori, kapacitetsnivå, risk, status per plattform, källor, upstream, testresultat och ändringshistorik, ligger i `metadata.yaml` och valideras mot `schemas/skill-metadata.schema.json`. `SKILL.md` innehåller bara det modellen behöver. Version och licens finns i båda och valideras för överensstämmelse.

## Konsekvenser
+ SKILL.md förblir kort och portabel, och metadata kan utökas utan att påverka modellens kontext.
+ Metadata exkluderas från paketen och används för register och webbplats.

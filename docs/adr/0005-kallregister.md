# ADR-0005: Källregister som en fil per källa

**Status:** Beslutad 2026-12-08

## Beslut
Varje metodkälla är `sources/<id>.yaml` med typ, normativ status, verifieringsstatus, senaste och nästa kontroll, samt vilka skills och påståenden den stöder. Skills refererar till källor med id. `registry/sources.json` i distributionen genereras.

## Konsekvenser
+ Skalar till hundratals källor och ger granskningsbara diffar. Parallellt arbete orsakar inga konflikter.
+ Samma källa återanvänds av många skills. När en källa uppdateras flaggas alla beroende skills.

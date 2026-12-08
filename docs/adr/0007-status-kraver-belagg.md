# ADR-0007: Status kräver belägg

**Status:** Beslutad 2026-12-08

## Beslut
Valideringen underkänner en skill vars status saknar belägg:
- `funktionellt-testad` kräver ett testresultat med minst 80 % godkända fall
- `ai-metodgranskad` kräver dokumenterad AI-granskning
- `manskligt-metodgranskad` och högre kräver granskare, datum och ett protokoll
- plattformsstatus `installationstestad` och högre kräver ett testprotokoll

## Konsekvenser
+ Användare kan lita på att statusen speglar faktiskt utförd kvalitetssäkring.
− Status höjs långsammare, vilket är avsiktligt.

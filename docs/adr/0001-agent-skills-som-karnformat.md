# ADR-0001: Agent Skills som kärnformat

**Status:** Beslutad 2026-12-08

## Sammanhang
AI-verkstaden ska fungera i Claude Code, Codex, Gemini CLI och Microsoft 365 Copilot. Researchen (`docs/research/plattformar.md`) visar att alla fyra i december 2026 läser mappformatet med `SKILL.md` från agentskills.io. Manifest- och marketplace-lagren skiljer sig åt.

## Beslut
Varje skill skrivs som en Agent Skills-mapp. Frontmattern i källfilen begränsas till specifikationens fält: `name`, `description`, `license`, `compatibility`, `metadata` och `allowed-tools`. `name` följer `^[a-z0-9]+(-[a-z0-9]+)*$`, högst 64 tecken och utan å, ä, ö. `description` är högst 1 024 tecken.

## Konsekvenser
+ Samma fil fungerar på alla plattformar och klarar strikta validerare.
− Plattformsspecifika fält, till exempel Claudes `when_to_use`, kan inte användas i källan. Om de behövs läggs de till vid export.

# ADR-0011: Enskilda skills som egna plugins

**Status:** Beslutad 2026-12-22

## Sammanhang
Marketplace erbjuder kategorier och verktygslådor. Den som bara behöver en skill, till exempel `enkatanalys`, måste installera en kategori med 14 skills eller kopiera filer för hand. Då går uppdateringar via klienten förlorade.

## Beslut
Bygget genererar en plugin per publik skill i `skill-plugins/<id>/`, i samma format som `plugins/` ([ADR-0003](0003-genererade-plugins-i-repot.md)). Pluginerna läggs till i Claude Codes och Codex marketplace-manifest, efter kategorier och verktygslådor. Namnet är skillens id och versionen är skillens version. Förvaltningsskills får ingen egen plugin. CI kontrollerar att mappen är i synk.

## Alternativ som förkastades
- Marketplace-post som pekar direkt på skillmappen (`strict: false`, `skills: ["./"]`): ingen extra kopia, men mönstret är odokumenterat, ger valideringsvarningar i Claude Code och ett tomt manifest i Codex.
- Marketplace-post som väljer ut en skill ur en befintlig plugin: avvisas av Claude Code när pluginen har ett eget `plugin.json`.
- Separat marketplace: kortare lista, men kräver egen publicering och dubbel versionslåsning.

## Konsekvenser
+ Samma installationskommando för en skill som för en verktygslåda, i både Claude Code och Codex.
+ Befintliga plugins och installationer påverkas inte.
− Marketplace-listan växer med en post per skill (kategorin `skill` i Claude Code).
− Fler genererade filer i repot. Git lagrar identiska filer en gång, så historiken växer betydligt mindre än utcheckningen.
− Den som installerar både en skill och en kategori som innehåller den får skillen två gånger.
− Ändras bara de gemensamma principerna i `shared/` når ändringen installerade enskilda skills först när skillens version höjs.

# Ditt första bidrag

1. **Titta runt.** Läs [README](../../README.md), bläddra i [katalogen](../katalog.md) och läs en skill du kan något om, till exempel `skills/research-analysis/forskningsoversikt/SKILL.md`.
2. **Välj ett litet bidrag.** Bra första bidrag:
   - rapportera något som blev fel när du använde en skill (mallen *Felrapport*),
   - föreslå en källa som saknas (mallen *Ny källa*),
   - lägg till ett testfall i en skills `tests/cases.yaml`,
   - rätta ett stavfel eller en otydlig formulering.
3. **Öppna ett ärende** under *Issues → New issue* och välj mall. Det räcker för de flesta bidrag; förvaltarna hjälper till med resten.
4. **Vill du ändra filer själv?** Forka repositoryt, gör ändringen på en gren och öppna en pull request. Signera dina commits med `git commit -s` ([DCO](https://developercertificate.org/)). Ändrar du en skill: höj versionen i `metadata.yaml` och lägg till en rad i `changelog`.
5. **CI kör automatiskt** validering, säkerhetsskanning och tester. Är något rött står det i loggen vad som behöver åtgärdas – fråga gärna i pull requesten.

Klistra aldrig in personuppgifter, sekretessbelagd information eller interna dokument i ärenden, testfall eller exempel. Använd syntetiska uppgifter (till exempel "Norrby kommun").

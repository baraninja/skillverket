# Vår är/är inte-analys: avbrott i kassasystemet på biblioteken (fiktivt exempel)

**Avvikelse:** Kassaterminalerna på Norra biblioteket tappar uppkopplingen flera gånger per dag sedan 3 november.

| Dimension | Är | Är inte | Status |
|---|---|---|---|
| Vad | Kassaterminalerna | Personaldatorerna och utlåningsautomaterna på samma bibliotek | Kontrollerat i loggar |
| Var | Norra biblioteket | Södra och Centrala biblioteket, samma terminalmodell | Kontrollerat |
| När | Sedan 3 november, främst 10–12 | Före 3 november; kvällar och helger | Kontrollerat i loggar |
| Omfattning | 4–6 avbrott per dag, några minuter vardera | Inga längre avbrott | Kontrollerat |

**Särdrag:** Norra biblioteket fick en ny trådlös accesspunkt 2 november. Kassaterminalerna är de enda enheterna där som går på trådlöst nät; övriga är trådbundna.

**Prövade orsaker:**
- Fel i terminalernas programvara – förklarar inte varför samma modell fungerar på de andra biblioteken. Avförd.
- Den nya accesspunkten är överbelastad när många besökare är uppkopplade (förmiddagarnas skolbesök) – förklarar alla är och är inte. Mest sannolik.

**Verifiering:** IT ansluter en terminal med kabel under en vecka och jämför med de trådlösa. Vi rör inte konfigurationen förrän testet är klart.

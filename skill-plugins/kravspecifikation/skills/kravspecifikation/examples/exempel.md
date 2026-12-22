# Exempel: Granskning av krav för ett e-tjänstesystem i Åsby kommun

*Syntetiskt exempel.*

## Uppdraget

> Åsby kommun ska upphandla en plattform för e-tjänster (ansökningar om bygglov, försörjningsstöd m.m.). Utredaren klistrar in sex krav och ber om granskning.

## Granskning (utdrag)

| Krav | Problem | Risk | Förslag |
|---|---|---|---|
| "Plattformen ska vara byggd i .NET och integreras med Platina." | Teknik- och varumärkeskrav utan motivering (9 kap. 6 § LOU). | Överprövning, få anbud. | "Plattformen ska kunna överföra ärenden och handlingar till kommunens ärendehanteringssystem via dokumenterat API eller standardformat [ange]. Nuvarande system anges som information om miljön." |
| "Systemet ska vara tillgängligt." | Otydligt – tillgänglighet som driftstid eller som tillgänglighet för personer med funktionsnedsättning? | Går inte att verifiera. | Dela i två krav: (a) e-tjänsterna ska uppfylla tillämpliga krav i EN 301 549 V3.2.1 (eller den version som gäller vid annonsering); verifieras med tillgänglighetsrapport och stickprov. (b) Driftstid minst 99,5 % per månad, mätt enligt bilaga. |
| "Data ska lagras säkert." | Omätbart. | Svag uppföljning. | Hänvisa till säkerhetsbilaga som utgår från informationsklassningen (försörjningsstöd: konfidentialitet hög). |
| "Leverantören ska vara personuppgiftsbiträde." | Rollen följer av hur behandlingen faktiskt sker, inte av avtalet. | Felaktig rollfördelning. | "Leverantören ska ingå personuppgiftsbiträdesavtal enligt bilaga (artikel 28 GDPR) och redovisa samtliga underbiträden och var behandling sker, inklusive support." |
| "AI-chattbot ska ingå." | Oklart syfte, roller och data. | Skyldigheter enligt AI-förordningen och dataskydd oklara. | Beskriv behovet (vägledning till invånare), kräv dokumentation enligt AI-förordningen, att invånare informeras om att de interagerar med AI, att kommunens data inte används för träning utan medgivande, och loggning. Flagga för dataskyddsombud. |
| "Minst 10 års erfarenhet av kommunala e-tjänster." | Troligen oproportionerligt kvalificeringskrav. | Utestänger nya aktörer. | "Minst två genomförda uppdrag av liknande art under de senaste tre åren." |

**Behöver granskas av:** dataskyddsombud (biträdesavtal, tredjeland, chattbot), informationssäkerhet (säkerhetsbilaga), upphandlingsjurist (integrationskravet och kvalificeringskravet), tillgänglighetskompetens (verifiering).

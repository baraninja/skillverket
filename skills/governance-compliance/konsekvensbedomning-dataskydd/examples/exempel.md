# Exempel: AI-stöd för sammanfattning av ärenden i Norrby kommuns socialtjänst

*Syntetiskt exempel. Inga verkliga personuppgifter.*

## Uppdraget

> Socialförvaltningen i Norrby kommun vill testa en generativ AI-tjänst som sammanfattar journalanteckningar inför överlämning mellan handläggare. Tjänsten köps som molntjänst. Digitaliseringsstrategen ber om stöd för en DPIA.

## Tröskelbedömning (förslag)

Uppfyllda kriterier: 4 (känsliga uppgifter – hälsa, missbruk, uppgifter om barn), 5 (stor omfattning – alla aktuella ärenden), 7 (sårbara registrerade – barn och personer i utsatta situationer), 8 (ny teknik – generativ AI). Möjligen 1 om sammanfattningen påverkar bedömningar. **Fyra eller fler kriterier → en DPIA krävs enligt IMY:s huvudregel.**

## Utdrag ur beskrivningen

- **Ändamål:** effektivare överlämning mellan handläggare. *Öppen fråga:* får sammanfattningar användas som underlag för beslut? Det ändrar riskbilden.
- **Rättslig grund (förslag att pröva):** artikel 6.1 e och 9.2 g/h, med stöd i socialtjänstlagstiftningen och registerlagen för socialtjänsten. *Jurist prövar.*
- **Mottagare:** molnleverantör (biträde), AI-modellens leverantör (underbiträde), eventuell support i tredjeland – *uppgift saknas*.
- **Sekretess:** 26 kap. 1 § OSL; utlämnande till leverantören prövas mot 10 kap. 2 a § OSL.

## Utdrag ur risktabellen

| Id | Händelse → följd | Sannolikhet | Allvarlighet | Motivering |
|---|---|---|---|---|
| R1 | Sammanfattningen utelämnar eller förvränger uppgift om våld → felaktig bedömning av barns skyddsbehov | Möjlig | Mycket allvarlig | Generativa modeller kan utelämna detaljer; hög konsekvens för barn |
| R2 | Journaltext används för träning av leverantörens modell → ändamålsglidning, röjande | Möjlig (villkor oklara) | Allvarlig | Avtalsvillkor ej granskade |
| R3 | Behandling i tredjeland via support → förlorad kontroll, sekretessrisk | Okänd | Allvarlig | Uppgift saknas om var support sker |

## Åtgärdsförslag (utdrag)

R1: sammanfattning får aldrig ersätta läsning av akten vid bedömning av skyddsbehov; obligatorisk granskning; test med syntetiska ärenden före drift. R2: avtalsvillkor om att data inte används för träning; verifiera. R3: krav på behandling inom EU/EES eller dokumenterat stöd enligt kapitel V.

**Kvarstående risk:** R1 bedöms kunna förbli hög om sammanfattningar används i bedömningar → *frågan om förhandssamråd med IMY ska prövas av personuppgiftsansvarig med dataskyddsombudet.*

**Frågor till dataskyddsombudet:** rättslig grund för AI-bearbetning, behov av förhandssamråd, avgränsning av pilot.

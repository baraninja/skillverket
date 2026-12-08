# Simbana – nuläge eller önskat läge

**Process:**
**Läge:** ☐ Nuläge ☐ Önskat läge
**Ärendetyp/variant som beskrivs:**
**Underlag:** (intervjuer med vilka roller, rutin, observation, ärendedata – period)
**Validerad med utförarna:** ☐ Ja, datum: ☐ Nej
**Tidsenhet:** ☐ Arbetstid ☐ Kalendertid

## Roller (banor)

| Bana | Roll eller enhet | Organisation |
|---|---|---|
| A | | |
| B | | |
| C | | |

## Flöde

| Steg | Bana | Aktivitet (verb + objekt) | In | Ut | System/källa | Beslut och utfall | Nästa steg | Bearbetningstid | Väntetid före nästa steg | Källa för tid | Kommentar (problem, rättsligt krav) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | – | 2 | | | | |
| 2 | | | | | | Komplett? Ja → 3, Nej → 2a | | | | | |
| 2a | | | | | | – | 2 | | | | |

Märk uppskattade tider med "(uppsk.)". Lämna tomt där uppgift saknas.

## Avvikelser och varianter

| Avvikelse | Hur ofta (källa) | Vad händer | Påverkan på ledtid |
|---|---|---|---|
| | | | |

## Mermaid-kod (valfritt)

Koden visas som diagram endast i verktyg som kan rendera Mermaid. Tabellen ovan är huvudformatet.

```mermaid
flowchart LR
  subgraph A["Bana A: roll"]
    A1["1. Aktivitet"]
  end
  subgraph B["Bana B: roll"]
    B2{"2. Komplett?"}
    B2a["2a. Begär komplettering"]
    B3["3. Aktivitet"]
  end
  A1 --> B2
  B2 -->|Ja| B3
  B2 -->|Nej| B2a
  B2a --> B2
```

## RACI (vid behov)

| Steg/beslut | Roll 1 | Roll 2 | Roll 3 | Roll 4 |
|---|---|---|---|---|
| | R | A | C | I |

Kontroll: exakt ett A per rad; A för formella beslut stämmer med delegationsordningen.

## Sammanställning av tid (om data finns)

| Mått | Värde | Källa och period |
|---|---|---|
| Ledtid, median | | |
| Ledtid, 90:e percentilen | | |
| Summa bearbetningstid (typärende) | | |
| Flödeseffektivitet (bearbetningstid / ledtid) | | |
| Antal överlämningar | | |

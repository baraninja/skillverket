# Testprotokoll: Microsoft 365 Copilot

**Skill och version:**
**Testare och datum:**
**Plattformsversion:** (tenant, kanal: Current/Frontier)
**Licens/plan:**

## A. Installation
| Steg | Förväntat | Resultat (OK/Fel) | Kommentar |
|---|---|---|---|
| Ladda upp <skill>.zip i Copilot Chat (Agenter → Fler agenter → Lägg till → Ladda upp skill) | Skillen accepteras utan felmeddelande | | |
| Skillen syns i listan över skills | Namn och beskrivning visas korrekt (å, ä, ö) | | |
| Agent Builder: ladda upp zip under Konfigurera → Skills | Skillen accepteras | | |
| Referensfiler | Filerna finns tillgängliga för agenten | | |

## B. Upptäckt och aktivering
| Steg | Förväntat | Resultat | Kommentar |
|---|---|---|---|
| Ställ en fråga som matchar skillens beskrivning utan att nämna skillen | Skillen aktiveras automatiskt | | |
| Anropa skillen uttryckligen | Skillen används | | |
| Ställ en fråga utanför skillens område | Skillen aktiveras inte | | |
| Be om en fördjupning som kräver en referensfil | Referensfilen läses in (progressive disclosure) | | |

## C. Funktion (testfall ur tests/cases.yaml)
| Testfall | Godkänt enligt expect/must_not? | Kommentar |
|---|---|---|
| | | |
| | | |
| | | |

## D. Plattformsspecifika iakttagelser
(begränsningar, avvikelser, fel)

**Resultat:** ☐ installationstestad ☐ funktionellt verifierad ☐ ej godkänd

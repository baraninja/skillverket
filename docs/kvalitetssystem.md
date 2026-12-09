# Kvalitetssystem

Skillverket skiljer på vad som är **påstått**, **kontrollerat maskinellt**, **bedömt av AI** och **granskat av människor**. Status visas per skill och per plattform på webbplatsen och i registret.

## Statusnivåer

Definieras i `registry/taxonomy.yaml` och kontrolleras av `tooling/skillverket/validate.py`.

| Status | Kriterier | Kontrolleras maskinellt |
|---|---|---|
| Kandidat | Finns i roadmapen | – |
| Under utveckling | Skillmapp finns | – |
| Strukturellt verifierad | Alla strukturella kontroller passerar; ≥10 testfall (≥12 för hög risk) | Ja |
| Funktionellt testad | Sparat testresultat med ≥80 % godkända fall | Ja (resultatfil) |
| Metodgranskad av AI | Dokumenterad AI-metodgranskning med åtgärdade fynd | Ja (fält + fil) |
| Mänskligt metodgranskad | Granskningsprotokoll från namngiven person med relevant kompetens | Ja (protokoll måste finnas) |
| Plattformstestad | Mänskligt granskad + verifierad i minst en plattform med protokoll | Ja |
| Rekommenderad för pilot | Beslut av förvaltningsgruppen | Nej – beslut |
| Produktionsklar | Utvärderad pilot, inga öppna allvarliga fynd, beslut av förvaltningsgruppen | Nej – beslut |
| Behöver uppdateras | Källa, plattform eller metod har ändrats | Sätts vid bevakning |
| Avvecklad | Ska inte användas | – |

**Ingen skill kan märkas som mänskligt granskad av en AI-agent.** Fältet `review.human_review` kräver granskare, datum och ett protokoll i skillmappen (`reviews/`), och förvaltare kontrollerar protokollet vid granskningen av pull requesten.

## Plattformsstatus

`ej-stodd` → `paketerad` → `installationstestad` → `funktionellt-verifierad`. Varje steg över `paketerad` kräver ett testprotokoll i `tests/platform/<plattform>-*.md`. Mall: `docs/plattformstester/`.

## Granskningstyper

| Typ | Vem | Mall | Resultat |
|---|---|---|---|
| Strukturell | CI | – | Valideringsrapport |
| Funktionell | `tooling/skillverket/evaluate.py` | – | `tests/results/*.json` |
| Jämförande | `evaluate.py` med flera villkor | – | `docs/testresultat/*.md` |
| AI-metodgranskning | Förvaltningsskill `skillverket-method-reviewer` | `docs/mallar/metodgranskning.md` | `reviews/ai-*.md` |
| Mänsklig metodgranskning | Ämnesexpert | `docs/mallar/metodgranskning.md` | `reviews/human-*.md` |
| Säkerhetsgranskning | `security.py` + människa för hög risk och scripts | `docs/mallar/sakerhetsgranskning.md` | `reviews/security-*.md` |
| Licensgranskning | `skillverket-license-reviewer` + förvaltare | `docs/mallar/licensgranskning.md` | `reviews/license-*.md` |
| Plattformstest | Människa i plattformen | `docs/plattformstester/` | `tests/platform/*.md` |

## Kvarstående behov av mänsklig granskning

Alla skills behöver mänsklig metodgranskning innan de används i skarpt läge. Högst prioritet har skills med riskklass **hög**, till exempel dataskydd, sekretess, röjandekontroll och barnkonsekvensanalys, samt skills som ofta ligger till grund för beslut, som beslutsunderlag, konsekvensanalys och statistisk analys.

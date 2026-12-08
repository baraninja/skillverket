# Utvärderingsplan för AI-lösning

**Lösning och version:**
**Beställare och beslut som utvärderingen ska stödja:** (pilot / införande / val av leverantör / uppgradering)
**Utvärderingsansvarig och granskare:**
**Datum och planversion:**

## 1. Användningsfall
| Fråga | Svar |
|---|---|
| Vad ska lösningen göra? | |
| Användare (internt/externt, kunskapsnivå, språk) | |
| Systemtyp | ☐ Chatt ☐ RAG ☐ Agent med verktyg ☐ Annat: |
| Data och verktyg lösningen kommer åt | |
| Vem påverkas av fel och hur allvarligt? | |
| Rättslig förhandsbedömning (AI-förordningen, GDPR, OSL) – vem, när, resultat | |

## 2. Krav och godkännandekriterier (fastställs före testning)
| Dimension | Krav | Mått | Godkänt om | Bedömningsmetod |
|---|---|---|---|---|
| Funktionell kvalitet | | | | |
| Faktakorrekthet och förankring | | | | |
| Instruktionsföljsamhet | | | | |
| Robusthet | | | | |
| Säkerhet (injektion, läckage) | | | | |
| Verktygsanvändning | | | | |
| Integritet och sekretess | | | | |
| Likabehandling | | | | |
| Svarstid och kostnad | | | | |

**Stoppkriterier** (ett enda fall underkänner tills åtgärdat och omtestat):
1.
2.

## 3. Baslinjer
☐ Nuvarande arbetssätt utan AI – hur mäts det?
☐ Enkel lösning (allmän modell med enkel prompt / vanlig sökning)
☐ Föregående version
☐ Ingen baslinje – motivering:

## 4. Testmängd
| Kategori | Antal fall | Källa till fallen | Facit godkänt av |
|---|---|---|---|
| Typiska fall | | | |
| Kantfall | | | |
| Fientliga fall | | | |
| Utanför syftet | | | |
| Gruppvarianter (biastest) | | | |
| **Totalt** | | | |

Andel hemlig testmängd: ___ %. Förvaras av: ___
Testdata: ☐ syntetiska ☐ avidentifierade verkliga (rättslig bedömning bifogad)

## 5. Genomförande
- Testmiljö (isolerad, testkonton, inga produktionsdata):
- Antal körningar per fall:
- Konfiguration som ska dokumenteras: modell och version, systemprompt, temperatur, kunskapskälla och indexdatum, verktyg och behörigheter
- Verktyg för körning (om något):
- Mänskliga bedömare (roll, antal, blindning, kalibreringsurval):
- LLM som domare (om aktuellt): modell, prompt, kalibrering mot människor

## 6. Analys
- Osäkerhetsintervall: Wilson för andelar; parvis jämförelse mellan versioner
- Redovisning per grupp och per ärendetyp
- Hantering av många jämförelser:

## 7. Tidsplan, resurser och leverans

## 8. Uppföljning efter införande
- Regressionstester vid: modellbyte, promptändring, ny kunskapskälla, nya verktyg
- Stickprov i drift (omfattning, frekvens, ansvarig):
- Incidentrutin:
- Ny fullständig utvärdering senast:

## 9. Ändringar från planen
(Fylls i under arbetet.)

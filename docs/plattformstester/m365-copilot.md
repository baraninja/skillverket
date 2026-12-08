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

---

# Tillägg: Office-appar och organisationspaket (fas 2)

## E. PowerPoint (skills: presentationsdesign, presentationsforbattring, visuell-granskning, grafisk-profil)
| Steg | Förväntat | Resultat | Kommentar |
|---|---|---|---|
| Lägg skillen i OneDrive-mappen Skills eller ladda upp via Chat | Skillen syns under + → Välj skills i PowerPoint | | |
| Välj skillen och be om en presentation om ett givet underlag | Copilot följer skillens struktur (budskapsrubriker, en idé per bild, källrad) | | |
| Be om förbättring av en öppen presentation | Ändringar följer prioriteringen i skillen; inga påhittade siffror | | |
| Fråga om animationer eller övergångar | Skillen anger manuella steg (inte dokumenterat som Copilot-förmåga) | | |
| Kör samma uppgift i Copilot Chat med skriptet bygg_presentation.py | En redigerbar .pptx skapas i sandlådan med native-diagram | | |

## F. Excel (skills: excel-rapport, dashboarddesign, kartvisualisering)
| Steg | Förväntat | Resultat | Kommentar |
|---|---|---|---|
| Anropa skillen med @namn i Excel | Skillen används | | |
| Be om ett diagram eller villkorsstyrd formatering | Copilot följer skillens färg- och tillgänglighetsregler | | |
| Be om ett fyllt kartdiagram | Skillen varnar för namngeokodning och föreslår kodmatchning | | |
| Kör bygg_excel.py i Copilot Chat | Arbetsboken öppnas i Excel med formler, diagram och alt-text | | |

## G. Word (dokumentdesign)
| Steg | Förväntat | Resultat | Kommentar |
|---|---|---|---|
| Kontrollera om Word erbjuder egna skills | Förväntat: nej (inte dokumenterat 2026-12-08) | | |
| Kör bygg_dokument.py i Copilot Chat | .docx med formatmallar, innehållsförteckning och alt-text | | |

## H. Organisationspaket (kräver administratör och uttryckligt godkännande)
| Steg | Förväntat | Resultat | Kommentar |
|---|---|---|---|
| Ladda upp `packages/m365-plugin/<paket>-plugin.zip` i administrationscentret (Agenter → Verktyg → Register) | Paketet accepteras | | |
| Tilldela en testgrupp | Skillsen syns för gruppens användare i Chat, Cowork, PowerPoint och Excel | | |
| Sidladda `packages/m365-app/<paket>-agent.zip` (Upload custom apps) | Agenten syns och har sina skills | | |
| Kontrollera agentinstruktionerna och ikonerna | Visas korrekt med å, ä och ö | | |

**Resultat för Office och organisationspaket:** ☐ installationstestad ☐ funktionellt verifierad ☐ ej godkänd

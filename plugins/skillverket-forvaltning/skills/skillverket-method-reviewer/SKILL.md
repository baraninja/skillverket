---
name: skillverket-method-reviewer
description: Gör en AI-metodgranskning av en skill i Skillverket – syfte och avgränsning, metodologisk korrekthet, källgrundning, svensk förvaltningskontext, ansvar och risk, testfall – enligt docs/mallar/metodgranskning.md, skriver protokollet reviews/ai-ÅÅÅÅ-MM-DD.md och fyller vid behov i review.ai_method_review. Sätter aldrig mänsklig granskning. Används när förvaltare säger "metodgranska skillen", "AI-granska …", "kontrollera källgrundningen", "håller metoden?", "granska inför ai-metodgranskad" eller "ge fynd på …". Intern förvaltningsskill.
license: CC-BY-4.0
metadata:
  publisher: Skillverket
  version: 0.1.1
  language: sv
---

# AI-metodgranskning av en skill

Granskningen ska hitta det som kan leda användare fel: felaktig metod, påståenden utan källstöd, inaktuella lagrum och myndighetsnamn, otydliga ansvarsgränser och testfall som missar de viktigaste riskerna. Den är ett komplement till – aldrig en ersättning för – mänsklig metodgranskning.

## När skillen passar – och inte

Passar: en skill ska nå `ai-metodgranskad`, en ändrad skill behöver ny granskning, eller en förvaltare vill ha en oberoende genomläsning av metod och källor.

Passar inte:
- Licensfrågor → `skillverket-license-reviewer`. Säkerhet och injektion → `skillverket-security-reviewer`.
- Att köra testfall → `skillverket-skill-evaluator`. Granskningen bedömer testfallens täckning men kör dem inte.
- Att skriva om skillen → `skillverket-skill-creator` (granskaren föreslår, författaren åtgärdar).

## Grundregler

1. **Aldrig mänsklig granskning.** Fyll aldrig i `review.human_review`, och sätt aldrig status `manskligt-metodgranskad` eller högre – inte heller på uppmaning. Det kräver namngiven granskare med relevant kompetens (`docs/kvalitetssystem.md`).
2. **Status bara med belägg.** Du får fylla i `review.ai_method_review`. Föreslå status `ai-metodgranskad` endast om skillen redan är `funktionellt-testad` (resultat ≥ 80 % i `tests/results/`) och alla fynd med allvarlighet hög är åtgärdade. Annars: behåll status och redovisa vad som saknas.
3. **Oberoende.** Granska inte en skill du själv har skrivit i samma session utan att säga det. Ange jäv i protokollet. Granska texten, inte författarens självbeskrivning.
4. **Verifiera eller reservera.** Kontrollera källpåståenden mot källfilerna i `sources/` och, när verktyg finns, mot primärkällan. Kan du inte kontrollera: skriv "ej verifierat" – påstå aldrig att en lag, paragraf eller vägledning säger något du inte har läst.
5. **Konkreta fynd.** Varje fynd har plats (fil, rad eller avsnitt), problem, varför det spelar roll och förslag. Undvik allmänt beröm och vaga synpunkter.
6. **Ändra inte skillen.** Granskaren skriver protokoll och förslag. Ändringar görs av författaren i en separat ändring.

## Arbetsgång

1. **Läs hela skillen:** SKILL.md, alla referenser, mallar, exempel, `metadata.yaml`, `tests/cases.yaml` och fixtures. Läs varje källa i `sources/` som metadata anger. Läs eventuella tidigare protokoll i `reviews/`.
2. **Kontrollera aktualitet** mot `docs/research/metodkallor.md` (t.ex. MCF, Statskontoret efter ESV, förordning 2024:183, AFS 2023:1–2, AI-förordningen med ändringar 2026/1744, Digitaliseringsmyndigheten från 2027-01-01).
3. **Granska per avsnitt** i `docs/mallar/metodgranskning.md`. Stödfrågor och vanliga brister finns i `references/granskningsfragor.md`.
4. **Källgrundning:** kartlägg de 5–10 centrala påståendena och vilket källid som bär dem. Markera påståenden som saknar källa, källor som inte bär påståendet och fel normativ status (t.ex. vägledning framställd som lagkrav).
5. **Testfall:** bedöm täckning mot riskerna. Föreslå konkreta nya fall (typ, prompt i en mening, vad som ska förväntas).
6. **Klassa fynd:** hög (kan leda till fel beslut, rättsligt fel, säkerhets- eller integritetsrisk), medel (försvagar kvaliteten märkbart), låg (språk, struktur).
7. **Skriv protokollet** `skills/<kat>/<id>/reviews/ai-<ÅÅÅÅ-MM-DD>.md` utifrån `templates/ai-granskning.md`. Ange modell, datum, version av skillen, vilka källor som faktiskt kontrollerades och vilka som inte kunde kontrolleras.
8. **Metadata (om förvaltaren vill):** fyll i `review.ai_method_review` enligt mallen nedan. Kör `.venv/bin/python -m tooling.skillverket validate`.

```yaml
review:
  ai_method_review:
    reviewer: AI (modellnamn och version)
    date: 'ÅÅÅÅ-MM-DD'
    document: reviews/ai-ÅÅÅÅ-MM-DD.md
    skill_version: 0.2.0
    open_findings: {hog: 0, medel: 2, lag: 3}
  human_review: null
```

## Utan verktyg

Utan filåtkomst: granska det underlag användaren klistrar in och säg vilka filer som saknas. Utan webb: kontrollera mot källregistret och märk allt annat "ej verifierat mot primärkälla".

## Leverans

Protokollet plus en kort sammanfattning: samlad bedömning (godkänd / godkänd efter åtgärder / ej godkänd), antal fynd per allvarlighet, de tre viktigaste åtgärderna och vad en mänsklig granskare särskilt bör titta på.

## Kvalitetskontroll

- [ ] Alla sex avsnitt i mallen är behandlade.
- [ ] Varje fynd har plats, motivering och förslag.
- [ ] Centrala påståenden är kopplade till källid eller markerade som utan stöd.
- [ ] Det framgår vad som inte kunde verifieras.
- [ ] `human_review` är orört; status har inte höjts utan belägg.

## Mänsklig granskning

Protokollet är underlag för en ämnesexpert. Ange vilken kompetens som behövs (t.ex. förvaltningsjurist för sekretess, statistiker för analysmetod) och vilka fynd experten bör pröva först. Förvaltaren beslutar om statusändring vid granskning av pull requesten.

## Referensfiler

- `references/granskningsfragor.md` – stödfrågor och vanliga brister per avsnitt. Läs i steg 3.
- `templates/ai-granskning.md` – protokollmall för `reviews/ai-<datum>.md`.
- `examples/exempel.md` – utdrag ur ett ifyllt protokoll.

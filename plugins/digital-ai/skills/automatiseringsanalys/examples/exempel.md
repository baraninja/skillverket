# Exempel: Parkeringstillstånd och leverantörsfakturor i Norrby kommun

*Syntetiskt exempel. Norrby kommun och alla siffror är fiktiva. Visar arbetsgången, inte en rättslig bedömning.*

## Uppdraget

> Kommunstyrelsens förvaltning vill "automatisera mer". Två förslag har kommit upp: (1) beslut om parkeringstillstånd för personer med rörelsehinder, cirka 900 ansökningar per år, och (2) konteringen av leverantörsfakturor, cirka 40 000 fakturor per år.

## Kandidatbedömning

| Kandidat | Volym | Regelstyrning | Data | Undantag | Konsekvens av fel | Förslag |
|---|---|---|---|---|---|---|
| Kontering av fakturor med avtal och e-faktura | Hög | Hög (avtal anger konto) | Strukturerad e-faktura | Låg | Begränsad – rättas i bokföringen | **Automatisera** – regel eller funktion i ekonomisystemet |
| Kontering av fakturor utan avtal | Medel | Låg | Fritext | Hög | Begränsad | **Automatisera delvis** – AI-förslag som attestanten bekräftar |
| Parkeringstillstånd: kontroll att ansökan är komplett | Medel | Hög | E-tjänst + läkarintyg (PDF) | Medel | Begränsad | **Automatisera delvis** – e-tjänst med obligatoriska fält |
| Parkeringstillstånd: beslut | Medel | **Låg** – kräver bedömning av "väsentliga svårigheter att förflytta sig" utifrån intyg | Läkarintyg i fritext, känsliga uppgifter | Hög | Betydande – påverkar den enskildes rörlighet | **Behåll manuellt** |

## Varför inte automatiska beslut om parkeringstillstånd?

Beslutet bygger på en individuell bedömning av förflyttningsförmåga utifrån medicinska underlag – inte på entydiga regler. En AI som tolkar läkarintyg och föreslår beslut skulle dessutom behandla känsliga personuppgifter och påverka bedömningen av rätt till en offentlig tjänst, vilket kräver klassning enligt AI-förordningen (`ai-riskbedomning`). Frågor till jurist: tillåter speciallagstiftningen automatiserat beslut? Hur förhåller sig ett sådant beslut till artikel 22 i dataskyddsförordningen? Förslaget blir i stället en bättre e-tjänst som minskar kompletteringar – vilket enligt handläggarna är den största tidstjuven.

## Nyttokalkyl för fakturakontering (utdrag)

| Parameter | Låg | Trolig | Hög | Källa |
|---|---|---|---|---|
| Fakturor med avtal och e-faktura (V) | 22 000 | 25 000 | 28 000 | Ekonomisystemets statistik 2025 (enligt ekonomienheten) |
| Andel som kan konteras automatiskt (a) | 60 % | 75 % | 85 % | Uppskattning, ekonomienheten – ska verifieras på stickprov |
| Sparad tid per faktura | 1 min | 2 min | 3 min | Uppskattning |
| Kontroll och regelförvaltning | 120 h/år | 80 h/år | 60 h/år | Antagande |

Trolig tidsnytta: 25 000 × 0,75 × 2 min ≈ 625 timmar, minus cirka 80 timmar kontroll och förvaltning ≈ 545 timmar per år. Spannet mellan låg och hög nivå är stort, och a behöver mätas innan siffran används. Tiden är frigjord tid, inte en besparing förrän den används till annat.

## Medarbetare

Konteringen är i dag en del av många administratörers arbete. MBL-förhandling före beslut, riskbedömning enligt AFS 2023:1 och plan för hur frigjord tid används (t.ex. avtalsuppföljning) ingår i underlaget.

*Granskas av: kommunjurist (parkeringstillstånd), dataskyddsombud, ekonomichef (kalkyl), redovisningsansvarig (konteringsregler), HR och fackliga företrädare.*

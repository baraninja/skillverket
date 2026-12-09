# Tillgänglighet – vad modulen gör och vad som måste testas

Läs vid steg 5–6. Offentliga aktörers digitala service ska uppfylla lagen (2018:1937) om tillgänglighet till digital offentlig service. Kraven preciseras av DIGG och bygger på standarden EN 301 549, som i sin tur bygger på WCAG. WCAG 2.2 är den senaste versionen av riktlinjerna och används som mål här. Skriptet gör mycket, men ingen automatisk kontroll ersätter test med människor och hjälpmedel.

## Inbyggt i mallen

| Område | Lösning |
|---|---|
| Struktur | Landmärken (header, nav, main, footer), en h1, h2 per avsnitt, h3 för scenarier |
| Hoppa förbi | Länken "Hoppa till innehållet" syns vid fokus |
| Tangentbord | Alla funktioner är vanliga länkar, knappar och formulärfält; synlig fokusmarkering med dubbel kontur |
| Frågor | `fieldset` och `legend`; alternativen är riktiga radioknappar eller kryssrutor med `label` |
| Återkoppling | Skrivs i ett område med `role="status"` och `aria-live="polite"` så att skärmläsare läser upp den; rätt och fel anges med text, inte bara färg |
| Scenarier | Fokus flyttas till nästa steg efter ett val; tidigare val listas; utfall anges i text |
| Navigering | Fokus flyttas till avsnittets rubrik vid byte; aktuellt avsnitt markeras med `aria-current` |
| Utan JavaScript | Alla avsnitt visas i följd; scenarier finns i textform i utskriften |
| Zoom och små skärmar | Flytande layout, en kolumn under cirka 830 px; testad i 320 px bredd |
| Rörelse | Mjuk rullning bara om användaren inte valt minskad rörelse |
| Kontrast | Temats färger kontrolleras mot 4,5:1; länkfärgen mörkas vid behov |
| Språk | `lang` på html-elementet |
| Utskrift | Alla avsnitt, scenarier som text och facit; navigering och knappar döljs |

## Testa manuellt före publicering

1. **Tangentbord:** Tab genom hela modulen, svara på en fråga med piltangenter och mellanslag, gå igenom ett scenario och byt avsnitt – utan mus.
2. **Skärmläsare:** NVDA (Windows) eller VoiceOver (macOS, iOS). Kontrollera rubriknavigering, att frågor läses som grupper och att återkopplingen läses upp.
3. **Zoom 200 % och 400 %:** inget innehåll försvinner, ingen horisontell rullning vid 320 px bredd.
4. **Utskrift:** skriv ut till PDF och kontrollera att alla avsnitt och facit kommer med.
5. **Innehåll:** rubriker beskriver avsnitten, länktexter är begripliga, bilder (om sådana läggs till) har alternativtext.

## Kända begränsningar

- Mallen har inga bilder eller filmer. Läggs sådana till måste de ha alternativtext respektive textning och syntolkning eller textalternativ.
- Tillgänglighetsredogörelse krävs för offentliga webbplatser; modulen ska omfattas av den webbplats där den publiceras.
- Fullständig granskning görs med `tillganglighetsgranskning`.

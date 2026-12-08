# Checklista: dokument och rapporter

Gäller Word-dokument, rapporter, nämndunderlag och PDF. Prioritet: K = kritiskt, V = viktigt, F = förbättring. Formell tillgänglighetsgranskning (WCAG 2.2, PDF/UA, tillgänglighetsredogörelse): `tillganglighetsgranskning`.

## Struktur
- [ ] Rubriker är formaterade med rubrikformat (Rubrik 1, 2, 3) i logisk ordning utan hopp. (V) WCAG 2.2 1.3.1.
- [ ] Sammanfattning först; innehållsförteckning i längre dokument genererad från rubrikerna. (F)
- [ ] Dokumentets titel och språk är satta i egenskaperna. (V) WCAG 2.2 2.4.2, 3.1.1.
- [ ] Listor är riktiga listor, inte manuella streck. (F)

## Layout och typografi
- [ ] Konsekventa format (formatmallar) i stället för direktformatering. (F)
- [ ] Brödtext 11–12 pt i tryck, radlängd 60–80 tecken, radavstånd minst 1,15. (F) AI-verkstadens rekommendation.
- [ ] Högst två typsnitt; inga stycken i versaler; understrykning bara för länkar. (F)
- [ ] Marginaler, sidhuvud/sidfot, sidnummer och datum/diarienummer enligt mall. (F)
- [ ] Inga tomma stycken som avstånd; sidbrytningar med sidbrytning, inte radbrytningar. (F)

## Figurer och tabeller
- [ ] Varje figur och tabell har nummer, rubrik med budskap och källa. (V)
- [ ] Figurer följer `references/checklista-diagram.md`. (K/V)
- [ ] Bilder och diagram har alt-text; dekorativa bilder är markerade. (V) WCAG 2.2 1.1.1.
- [ ] Bilder ligger "i nivå med texten" så att läsordningen blir rätt. (V)
- [ ] Tabeller har rubrikrad som upprepas vid sidbrytning; inga sammanslagna celler i dataområdet; inte layouttabeller. (V)

## Färg och kontrast
- [ ] Text minst 4,5:1 mot bakgrunden, även i faktarutor och tabellhuvuden. (K/V) WCAG 2.2 1.4.3.
- [ ] Information inte enbart med färg (t.ex. rött/grönt i tabeller utan symbol eller text). (V) 1.4.1.
- [ ] Fungerar i svartvit utskrift. (F)

## Innehåll och siffror
- [ ] Siffror i text, tabeller och figurer är samma och stämmer mot källan (`siffror.py --kalla`). (K)
- [ ] Svensk sifferformatering, enheter och perioder anges; procent och procentenheter används rätt. (V)
- [ ] Länktexter beskriver målet ("Kolada: nyckeltal N00945"), inte "klicka här". (F) 2.4.4.
- [ ] Klarspråk enligt Myndigheternas skrivregler. (F)

## PDF
- [ ] PDF:en är taggad (exporterad med "Dokumentstruktur för tillgänglighet"), har titel och språk. (V) Källa: `pdf-ua-iso-14289`.
- [ ] Läsordning och bokmärken fungerar; text är markerbar (inte inskannad bild). (V)

## Källor
- `wcag-2-2`, `en-301-549`, `dos-lagen-2018-1937`, `pdf-ua-iso-14289`, `myndigheternas-skrivregler`, `digg-digital-tillganglighet`.

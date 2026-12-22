# Kvalitetskriterier för Excel-rapporter

Kör `scripts/granska_xlsx.py` först. **[S]** betyder att skriptet kontrollerar punkten, **[M]** att den kräver manuell kontroll.

## Data

- [M] Data kommer från användaren eller en angiven källa. Inga värden är påhittade, och exempeldata är märkta som fiktiva.
- [M] Data är i långt format, koder lagras som text, och enheter och perioder är kontrollerade.
- [S] Data ligger i en Excel-tabell.
- [M] Dubbletter, saknade värden, sekretessmarkerade värden och avvikande värden är kontrollerade. Avvikelser är noterade som kvalitetsnoter utan gissade orsaker.
- [M] Tidsseriebrott och definitionsändringar är noterade.

## Formler

- [S] Inga brutna referenser (#REF!) i formler, namngivna områden eller beräknade värden.
- [S] Inga inskrivna tal mitt bland formler i en kolumn (överskrivna formler).
- [S] Formlerna är konsekventa i varje kolumn.
- [S] Antaganden ligger i egna celler, inte som tal inne i formler. Positionsargument i INDEX, AGGREGATE och liknande räknas inte.
- [M] Stickprov: tre beräknade värden stämmer mot data, varav minst ett för den valda enheten på dashboarden.
- [M] Aggregeringen är rätt: medel eller summa, och vägt eller ovägt, är förklarat.
- [M] Saknade värden visas som #N/A eller "..", aldrig som 0.

## Presentation

- [S] Alla diagram har rubriker.
- [M] Diagrammen har axeltitlar med enhet, rätt diagramtyp för frågan och referensserien markerad som referens.
- [M] Villkorsstyrd formatering är förklarad i en not, och värdet står alltid i cellen.
- [M] Listvalet fungerar: byt val och kontrollera att nyckeltal och diagram följer med.
- [M] Talformat har rätt antal decimaler och enhet. Procent och procentenheter hålls isär.
- [M] Utskrift: liggande, anpassad till sidbredd, rubrikrader upprepas.

## Dokumentation

- [S] Det finns ett blad med källa och definitioner (Om data), och minst en cell anger källan.
- [M] Om data anger källa, webbadress, hämtdatum, villkor, definitioner, kvalitetsnoter och hur rapporten uppdateras.
- [M] Rapportbladen har källrad.
- [M] Pivottabeller, utsnitt och kartdiagram påstås inte finnas om de inte gör det. Stegen för att skapa dem finns i Om data eller i följebrevet.

## Tillgänglighet och publicering

- [M] Bladen har beskrivande namn, och det finns inga tomma blad.
- [M] Diagrammens alt-text är kompletterad med budskapet i Excel. Skriptet sätter bara rubriken.
- [M] Granska > Kontrollera hjälpmedel ger inga fel.
- [M] Inför publicering: data publiceras också som CSV eller tillgänglig tabell.

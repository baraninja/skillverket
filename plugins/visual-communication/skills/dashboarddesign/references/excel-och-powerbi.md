# Dashboards i Excel och Power BI

Samma principer gäller oavsett verktyg: få mått, tydliga jämförelser, status som inte bara bygger på färg, och ärlig datakvalitet. Den här filen beskriver verktygsspecifika val. Arbetsböcker med formler, tabeller och diagram byggs med skillen `excel-rapport`.

## Välja verktyg

| Situation | Verktyg |
|---|---|
| Fristående fil att mejla eller lägga på intranätet, fungerar offline, ingen licens krävs | HTML från `scripts/bygg_dashboard.py` |
| Användarna arbetar i Excel och vill räkna vidare, data uppdateras manuellt | Excel-dashboard |
| Många användare, automatisk uppdatering från databaser, behörighetsstyrning per enhet | Power BI eller annat BI-verktyg som organisationen redan har |

Skillen bygger inga Power BI-filer. Dashboardplanen och specifikationen (mått, definitioner, riktning, mål, statusregler, layout) kan användas som kravunderlag för den som bygger i Power BI.

## Excel-dashboard – struktur

1. **Blad "Data":** en Excel-tabell (Infoga > Tabell) i långt format: enhet, period, mått, värde. Saknade värden lämnas tomma, inte noll.
2. **Blad "Mått":** id, namn, enhet, riktning, mål, källa för målet, beskrivning, kvalitetsnot.
3. **Blad "Dashboard":** pivottabeller och pivotdiagram baserade på datatabellen, nyckeltal i celler med jämförelser, utsnitt för enhet och period.
4. **Blad "Om data":** källa, hämtdatum, uppdateringsrytm, definitioner, kända brister.

Formatering:
- Status med villkorsstyrd formatering **och** en textkolumn ("Når målet", "Nära målet", "Når inte målet") – eller ikonuppsättningar med form, inte bara färg.
- Minigrafer (Infoga > Minigrafer) fungerar som sparklines.
- Talformat med mellanslag som tusentalsavgränsare och decimalkomma (svenska nationella inställningar).
- Staplar börjar på noll. Inga 3D-diagram eller mätare.
- Frys rubrikraden och ge bladen beskrivande namn; skriv alternativtext på diagrammen.

## Copilot i Excel

Enligt Microsofts dokumentation (kontrollerad 2026-12-08) kan Copilot i Excel skapa och redigera diagram, pivottabeller och former med länkar till källdata, lägga villkorsstyrd formatering och datavalidering, skriva formler över flera blad och bygga dashboards från grunden. Redigeringsläget kräver att beräkningsalternativet är satt till **Automatiskt**. Utsnitt (slicers) nämns inte som en dokumenterad Copilot-förmåga.

Instruktion till Copilot när användaren arbetar i Excel:

1. Kontrollera att data finns som en tabell i långt format med enhet, period, mått och värde. Fråga användaren om något saknas – hitta inte på värden eller mål.
2. Skapa bladet "Mått" med riktning, mål och kvalitetsnot för varje mått, och be användaren bekräfta målen och deras källa.
3. Skapa en pivottabell per fördjupning (mått per enhet och period) och pivotdiagram: linjediagram över tid och liggande stapeldiagram mellan enheter, sorterat.
4. Skapa nyckeltalsceller för vald enhet och period med jämförelse mot mål, föregående period och jämförelseenheten. Andelar jämförs i procentenheter.
5. Lägg villkorsstyrd formatering för status och en kolumn med statustext, så att färgen aldrig står ensam.
6. Lägg till utsnitt för enhet och period kopplade till pivottabellerna. Om Copilot inte kan göra det: be användaren välja en pivottabell och använda Infoga > Utsnitt, och sedan koppla utsnittet till alla pivottabeller (Rapportanslutningar).
7. Skapa bladet "Om data" med källa, hämtdatum, uppdateringsrytm och kvalitetsnoter.
8. Sammanfatta vad som gjorts och vad användaren behöver kontrollera: mål, definitioner, saknade värden och att utsnitten styr alla pivottabeller.

Copilot i Excel kör inte Python-skript. Behövs den interaktiva HTML-dashboarden används Copilot Chat, en agent eller Cowork med kodkörning.

## Power BI – korta designråd

- Samma layout: sammanfattning och rutor (kort/KPI-visualiseringar) överst, fördjupning under, tabell och "Om data" på egen sida.
- Status med ikon och text, inte bara bakgrundsfärg.
- Få utsnitt, placerade överst; synkronisera dem mellan sidor.
- Definitioner i verktygstips och på en informationssida; visa senaste uppdatering.
- Behörighet per enhet (radnivåsäkerhet) och röjandekontroll av små tal innan rapporten delas.

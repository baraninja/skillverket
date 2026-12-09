# Datakällor och licenser

Kontrollerade 2026-12-08. Skripten hämtar inget själva; användaren laddar ned data och anger källa och licens i specifikationen.

| Data | Källa | Licens | Hämtning | Anmärkning |
|---|---|---|---|---|
| Befolkning per km-ruta (totalt, kön, femårsklasser), 2015–2025 | SCB, Statistik på rutor | CC0 | WFS `https://geodata.scb.se/geoserver/stat/wfs`, lager `stat:befolkning_1km_<år>`, eller GeoPackage från SCB:s sida | SWEREF 99 TM; skyddsmetod gör att summor kan avvika |
| DeSO/RegSO-gränser och tabeller | SCB | CC0 | Se `deso-regso-kartor` | Gränser omfattar även vatten |
| Förskolor (geokodade arbetsställen, SNI 85100) | SCB, öppna geodata | CC0 | `forskolor_<år>_sweref.zip` från SCB:s sida Förskolor | Kan ange huvudkontorets adress; bortfall |
| Tätorter, småorter | SCB, öppna geodata | CC0 | WFS `stat:Tatorter_2025` m.fl. | Bra som mask för var befolkningen bor |
| Hållplatser och tidtabeller | Trafiklab, GTFS Sverige 2 | CC0 1.0 | API-nyckel från Trafiklab | `stops.txt` (stop_lat, stop_lon) kan läsas direkt som servicepunkter |
| Topografiska data, vägar, hydrografi | Lantmäteriet, öppna geodata | CC0 | Lantmäteriets sida för öppna data / Geotorget | Kontrollera vilka produkter som är öppna |
| Vägar och gångvägar | OpenStreetMap | ODbL 1.0 | Exporttjänster eller egen nedladdning | Kräver erkännande "© OpenStreetMap-bidragsgivare"; bearbetade databaser får bara spridas under ODbL |
| Kommunens egna register (skolor, vårdcentraler, bibliotek) | Kommunen/regionen | Enligt egen informationsklassning | Eget uttag | Ofta bäst kvalitet; kontrollera öppettider och kategori |

## Licenskrav i praktiken

- **CC0:** ingen skyldighet att ange källa, men gör det ändå i kartan för spårbarhet ("Källa: SCB").
- **ODbL:** ange "© OpenStreetMap-bidragsgivare" i kartan. Om ett bearbetat vägnät (databas) sprids, ska det ske under ODbL. Lägg inte OSM-data i material som ska licensieras under annan licens utan att reda ut detta. Skillen buntar därför inga OSM-data.
- **Oklara villkor:** använd inte data från webbsidor, appar eller kartplattformar utan uttrycklig licens, och skrapa inte kartplattformar.

## Personuppgifter

Adresser till enskilda brukare, elever eller patienter är personuppgifter och kan vara sekretessbelagda. Aggregera till rutor eller områden i det egna systemet innan analys, och pröva små tal mot röjanderegeln.

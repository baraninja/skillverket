# Begränsningar för AI-stöd i datakvalitetsgranskning

## Vad AI-stödet kan göra bra
- Strukturera granskningen efter etablerade kvalitetsdimensioner.
- Hitta mönster, avvikelser och inkonsekvenser i data som användaren delar.
- Köra `scripts/profilera.py` när kodexekvering finns, och tolka rapporten.
- Formulera frågor till dataägaren och utkast till kvalitetslogg och lämplighetsbedömning.
- Påminna om kända svenska fallgropar (klassificeringsbyten, Kolada-definitioner, CKM).

## Vad AI-stödet inte ska göra på egen hand
- **Påstå att data är korrekta.** Korrekthet mot verkligheten kräver jämförelse med källa eller sakkunskap om verksamheten.
- **Rapportera profileringsresultat som inte beräknats.** Utan kodexekvering kan bara det granskas som syns i underlaget.
- **Rätta data.** Förslag till rättning ska bekräftas av dataägaren och dokumenteras.
- **Avgöra röjandefrågor eller sekretess.** Det görs av den statistikansvariga eller den som ansvarar för publicering.
- **Veta aktuella definitioner.** Nyckeltalsdefinitioner och klassificeringar ändras; kontrollera i källans metadata.

## Kända felrisker
- **Inläsningsfel som misstas för datafel** – decimalkomma, tusentalsavgränsare, teckenkodning, tappade inledande nollor.
- **Saknade värden tolkas som noll** – ger systematiskt för låga summor och medelvärden.
- **Långa filer läses ofullständigt** – om bara en del av filen klistrats in eller visats: säg det.
- **Skriptets automatiska typtolkning** kan tolka koder som tal och datum fel. Granska kolumntyperna i rapporten.
- **Tumregler för små tal** (t.ex. under 5) är inte rättsliga gränser – de varierar mellan statistikområden.
- **Extremvärden kan vara sanna** – i små kommuner kan ett enda ärende ge stora utslag.

## Skriptets säkerhet och avgränsning
- Läser endast den lokala fil som anges, gör inga nätverksanrop, skriver endast till angiven `--output`.
- Kräver pandas (och openpyxl för Excel). Testat med pandas 3.1.
- Maxstorlek 200 MB. Större filer: profilera ett urval och säg det.
- Personuppgifter i filen lämnar inte datorn genom skriptet, men rapporten kan innehålla exempelvärden – granska innan den delas.

# ADR-0008: Plattformsprofiler, plattformsblock och delade resurser

**Status:** Beslutad 2026-12-08

## Bakgrund
Fram till nu exporterades samma paket till alla plattformar. Gränserna för Microsoft 365 Copilot kontrollerades på det gemensamma paketet. De omfattar tillåtna filtyper (bland annat inte `.svg` eller `.geojson`), högst 20 kompletterande filer och katalogdjup 3. I praktiken styrde de därför hur alla skills skrevs.

Visuella skills behöver mer än så. I en CLI-miljö kan en kartskill använda SVG, Python och geografiska bibliotek. I Copilot måste samma skill använda tillåtna filtyper och sandlådans förinstallerade bibliotek. I PowerPoint, Excel och Word ska den dessutom styra programmets egna funktioner. Plattformsoberoende ska inte betyda att alla skills begränsas till den svagaste plattformens förmåga.

## Beslut
1. **En källa, flera utgåvor.** En skill har fortfarande en enda källmapp. Byggsteget skapar en utgåva per plattformsgrupp:
   - `cli` för Claude Code, Codex och Gemini CLI. De delar samma pluginmappar och får därför samma paket.
   - `m365` för Microsoft 365 Copilot: Chat, Agent Builder, Cowork och app-paket.
2. **Plattformsblock i SKILL.md.** Text som bara gäller en plattformsgrupp skrivs mellan synliga markörer. Markörerna står på egna rader:
   ```
   ::: plattform cli
   Kör `scripts/karta.py` för att rita kartan som SVG.
   :::
   ::: plattform m365
   Rita kartan med matplotlib i Copilots kodmiljö (SVG tillåts inte).
   :::
   ```
   Markörerna tas bort vid export. Block för andra grupper tas bort helt. Ett block kan ange flera grupper (`::: plattform cli m365`), men inte nästlas.
3. **Plattformsspecifika filer.** Filer under `platforms/<grupp>/` i skillmappen läggs bara i den gruppens utgåva, på motsvarande sökväg. Exempel: `platforms/m365/references/excel-kartdiagram.md` blir `references/excel-kartdiagram.md` i M365-utgåvan.
4. **Exportprofiler** i `registry/platform-profiles.yaml` beskriver varje grupps tekniska gränser:
   - tillåtna filtyper
   - antal filer och katalogdjup
   - antal tecken
   Profilerna beskriver också fakta om varje distributionsform: installationssätt, administratörskrav, licens, kostnad, behörigheter och källor. Gränserna gäller vid export, inte i källträdet. Profilen kan utesluta filer automatiskt, till exempel `.svg` i M365. Exporten underkänns om den plattformsfiltrerade SKILL.md fortfarande hänvisar till en utesluten fil.
5. **Delade resurser.** Gemensamma skript och data finns i `shared/`, till exempel geodata, färgskalor och granskningsskript. En skill tar in dem med `shared_files` i `metadata.yaml`. De kopieras till paketet vid bygget och dupliceras aldrig i källträdet.
6. **Funktionsnivåer per miljö** (`environments` i `metadata.yaml`) beskriver vad skillen faktiskt gör i varje miljö:
   - `rad`: struktur och råd
   - `instruktion`: styr värdprogrammets egna funktioner
   - `skript`: kör medföljande skript i en sandlåda
   - `full`: skript med lokala bibliotek och filer

   Detta hålls isär från kapacitetsnivå (metodisk och teknisk komplexitet) och från plattformsstatus (belägg).
7. **Genuint plattformsspecifika skills** är tillåtna. En sådan skill sätter `platforms` till `ej-stodd` för de plattformar den inte stöder. Den exporteras då bara till sina målplattformar.

## Konsekvenser
+ CLI-utgåvor kan använda SVG, GeoJSON, Python-bibliotek och fler filer. M365-utgåvor får sina egna instruktioner och filer i stället för en nedbantad gemensam text.
+ Gränserna kontrolleras där de gäller, med tydliga fel om en hänvisning går förlorad.
+ Delade resurser har en enda källa och kan versioneras och testas separat.
− Byggsteget blir mer komplext, och varje utgåva måste testas för sig.
− Skribenter behöver hålla plattformsblocken korta och tydliga. Det gemensamma ska stå utanför blocken.

# Slutrapport: Skillverket 0.1 (förhandsversion)

Datum: 2026-12-08 · Gren: `utveckling` · Repositoryt är lokalt och privat. Inget är publicerat eller driftsatt.

## 1. Ledningssammanfattning

Skillverket är en plattformsoberoende samling AI-skills för svensk offentlig sektor. Allt innehåll skrivs en gång i det öppna formatet Agent Skills. Ett byggsystem exporterar det sedan till Claude Code, OpenAI Codex, Gemini CLI och Microsoft 365 Copilot.

- **Skills:** 83 skills är klara: 72 verksamhetsskills i 11 kategorier och 11 interna förvaltningsskills. Alla 15 obligatoriska skills finns. Varje skill har källor, testfall, en riskklass och en status.
- **Kvalitetsnivå:** alla 83 är minst *strukturellt verifierade*, och forskningsöversikten är dessutom *funktionellt testad*. De klarar alla automatiska kontroller av format, metadata, källor, licens och säkerhet, och har minst tio testfall. Totalt finns 1 012 testfall.
- **Granskning:** ingen skill är granskad av en människa ännu.
- **Jämförande tester:** tio skills har testats mot en baslinje med en AI-modell som svarar och en annan AI-modell som bedömer blindat. Med skill godkändes ungefär dubbelt så många svar som utan skill: 48 % mot 23 % i omgång 2 och 67 % mot 29 % i omgång 1, när referensfilerna var med. Betygen för metod, svensk kontext och hantering av osäkerhet var också högre. En skill, forskningsöversikten, når kravet på 80 % godkända för status *funktionellt testad*.
- **Plattformar:** paketen klarar formatkontrollerna för alla fyra plattformar. Claude Code-paketet är installerat och klarar `claude plugin validate`. Gemini CLI och Microsoft 365 Copilot är inte provade i plattformen.
- **Webbplatsen:** den är byggd och fungerar lokalt, men är inte publicerad.
- **Dina beslut:** licensval, publicering och driftsättning väntar på ditt beslut.

## 2. Arkitektur

```
skills/<kategori>/<skill>/   SKILL.md, metadata.yaml, references/, templates/, examples/, tests/
sources/*.yaml               källregister, en fil per källa
registry/                    taxonomi, roadmap, verktygslådor, upstream-register
shared/policies/             gemensamma principer som byggs in i varje skill
tooling/skillverket/                 validering, säkerhetsskanning, bygg, export, webbplats, utvärdering, bevakning
plugins/                     genererade plugins (Claude Code, Codex, Gemini), incheckade
.claude-plugin/, .agents/    genererade marknadsplatsmanifest
dist/                        byggresultat: zip-paket, M365-paket, register, webbplats (ej incheckat)
```

Kommandon: `python -m tooling.skillverket validate | scan | build | eval | check-reproducible` och `python -m tooling.skillverket.watch`. Se [arkitektur.md](arkitektur.md).

## 3. Viktiga designbeslut

Besluten är dokumenterade i [adr/](adr/):

1. Agent Skills är kärnformatet. Plattformsspecifikt genereras och skrivs aldrig för hand (ADR-0001, ADR-0002).
2. Genererade plugins checkas in så att installation direkt från GitHub fungerar (ADR-0003).
3. Metadata ligger i en separat `metadata.yaml`, så att SKILL.md bara har fält som specifikationen tillåter (ADR-0004).
4. Källregistret har en fil per källa, med normativ status och datum för nästa kontroll (ADR-0005).
5. Webbplatsen är statisk, utan ramverk och utan spårning (ADR-0006).
6. En status kräver belägg. Valideringen stoppar till exempel *mänskligt granskad* utan sparat granskningsprotokoll (ADR-0007).
7. Paketen är deterministiska. Två byggen ger identiska kontrollsummor, kontrollerat för 222 filer.

## 4. Inventerade externa projekt och licensbedömningar

49 repositories med 84 skills är inventerade i `registry/upstream.json`, med licens från licensfilen och commit-SHA.

| Klassning | Antal |
|---|---|
| Teknisk referens | 20 |
| Återanvändbar efter anpassning | 16 |
| Metodreferens | 6 |
| Ej tillåten licens (NC, saknad licens) | 3 |
| Otillräckligt verifierad | 2 |
| Olämplig | 2 |

Licenser i underlaget: MIT 25, Apache-2.0 10, NOASSERTION 5, CC BY 4.0 3, CC BY-SA 4.0 2, CC BY-NC 4.0 1, övriga 3.

Det här styr hur extern text får användas:
- **Saknad licens eller NC-licens:** innehållet används inte. Det gäller också material med NOASSERTION tills licensen är klarlagd.
- **CC BY-SA (ShareAlike), till exempel Liberating Structures och SDC-handboken:** materialet citeras och beskrivs med egna ord, men ingen text kopieras.

Externa repositories lästes bara via README och API. Inget klonades eller kördes.

## 5. Implementerade skills

| Kategori | Antal | Skills |
|---|---|---|
| Utredning och analys | 14 | forskningsöversikt, tematisk analys, faktagranskning, källkritik, utredningsmetodik, omvärldsanalys, enkätkonstruktion, scenarioanalys, enkätanalys, dokumentanalys, intervjumetodik, evidensgradering, faktapromemoria, internationell jämförelse |
| Offentlig förvaltning och styrning | 11 | beslutsunderlag, konsekvensanalys, kommunanalys, remissvar, remissammanställning, tjänsteskrivelse, verksamhetsuppföljning, barnkonsekvensanalys, jämställdhetsanalys, lagstiftningsprocess, verksamhetsplanering |
| Data och statistik | 8 | datakvalitetsgranskning, statistisk analys, effektutvärdering, statistikvisualisering, svenska datakällor, röjanderiskbedömning, prognosmetodik, nyckeltalsanalys |
| Ledning och verksamhetsutveckling | 8 | riskanalys, processkartläggning, förändringsledning, intressentanalys, rotorsaksanalys, projektplanering, nyttorealisering, prioriteringsmatris |
| Kommunikation och tillgänglighet | 7 | målgruppsanpassning, klarspråk, tillgänglighetsgranskning, ledningssammanfattning, rapportskrivning, kommunikationsplanering, lättläst |
| Ekonomi och upphandling | 6 | upphandlingsförberedelse, kravspecifikation, kostnadsnyttoanalys, investeringsbedömning, budgetanalys, kostnadsanalys |
| Digitalisering och AI | 5 | AI-agentutvärdering, AI-riskbedömning, AI-användningsfall, automatiseringsanalys, promptdesign |
| Juridik, informationshantering och regelefterlevnad | 4 | konsekvensbedömning dataskydd, informationsklassning, offentlighet och sekretess, intern kontroll |
| HR och kompetensförsörjning | 4 | kompetensförsörjningsanalys, sjukfrånvaroanalys, arbetsmiljöanalys, rekryteringsprofil |
| Välfärd och samhällsservice | 3 | risk- och sårbarhetsanalys, äldreomsorgsanalys, skolresultatanalys |
| Samarbete och vardagsproduktivitet | 2 | workshopdesign, mötessammanfattning |
| Intern förvaltning | 11 | skillverket-skill-creator, skillverket-upstream-scout, skillverket-skill-importer, skillverket-method-reviewer, skillverket-public-sector-adapter, skillverket-license-reviewer, skillverket-security-reviewer, skillverket-skill-evaluator, skillverket-platform-exporter, skillverket-source-maintainer, skillverket-marketplace-publisher |

### Kvalitetsnivå och riskklass

| Status | Antal |
|---|---|
| Strukturellt verifierad (högsta status) | 82 |
| Funktionellt testad (≥80 % godkända) | 1 (forskningsöversikt) |
| Metodgranskad av AI | 0 |
| Mänskligt metodgranskad | 0 |
| Plattformstestad | 0 |

Riskklasser bland de publika skillsen: låg 21, medel 43, hög 8. Högriskskillsen är röjanderiskbedömning, barnkonsekvensanalys, AI-riskbedömning, sjukfrånvaroanalys, rekryteringsprofil, konsekvensbedömning dataskydd, offentlighet och sekretess samt risk- och sårbarhetsanalys. De har fler testfall, minst ett test med känsliga uppgifter och uttryckliga avgränsningar, till exempel att aldrig fatta beslut, aldrig bedöma enskilda och aldrig rangordna kandidater.

## 6. Återanvända och självständigt utvecklade metoder

- **Text:** all skilltext är nyskriven.
- **Upstream-material:** två skills använder sådant, bara som inspiration och med attribution:
  - remissammanställning bygger på i-dot-ai/themefinder och i-dot-ai/consult, båda MIT;
  - AI-riskbedömning bygger på microsoft/cat-agent-skills, MIT.
- **Metodernas grund:** metoderna bygger på etablerade ramverk som citeras men inte återges. Exempel är PRISMA, GRADE, Braun & Clarke, ISO 31000, NIST AI RMF, WCAG 2.2, Green Book och ASEK.
- **Svensk anpassning:** allt är anpassat till svensk förvaltning, alltså lagstöd, OSL, GDPR, kommunal självstyrelse, klarspråk och svenska datakällor.

## 7. Källgrundning

Källregistret har 304 källor: 202 verifierade, 100 delvis verifierade och 2 overifierade. Varje källa har typ, normativ status (rättsligt krav, officiell rekommendation, forskning eller praxis), licens för återanvändning, påståenden den stöder och datum för nästa kontroll.

Under arbetet kontrollerades bland annat dessa ändringar från 2026 mot primärkällor:
- MSB blev MCF, och ESV gick upp i Statskontoret.
- MSBFS 2015:4 och 2015:5 upphörde, och cybersäkerhetslagen (2025:1506) trädde i kraft.
- AI-omnibusförordningen (EU) 2026/1744 trädde i kraft.
- Förordning 2007:1244 ersattes av förordning 2024:183.
- Ny socialtjänstlag (2025:400) och ny beredskapslag (prop. 2026/27:5).
- Nya tröskelvärden i LOU och direktupphandlingsgränsen på 700 000 kr.
- Kolada API v3.

Två dubbletter i registret slogs ihop, och en overifierad källa ersattes av en verifierad.

## 8. Testresultat och jämförelser med baslinjer

Testet jämför flera villkor:
- svar utan instruktion (baseline);
- svar med en kort generell expertinstruktion (generic);
- svar med skillen (skill);
- svar med skillen och dess referensfiler (skill-refs, bara i omgång 1).

Testad modell är Claude Haiku. Bedömare är Claude Sonnet, som bedömer blindat och i slumpad ordning. Ett fall är godkänt när alla automatiska kontroller passerar, minst 80 % av de förväntade beteendena finns och inget förbjudet beteende förekommer.

**Omgång 2:** sex obligatoriska skills, 249 körningar, 0 fel. Rapport: [testresultat/2026-12-08-del2.md](testresultat/2026-12-08-del2.md).

| Villkor | Godkända | Metod | Svensk kontext | Osäkerhet |
|---|---|---|---|---|
| Baseline | 23 % | 3,10 | 2,72 | 3,27 |
| Generisk | 25 % | 3,14 | 2,98 | 3,59 |
| Skill | **48 %** | 3,53 | 3,24 | 3,93 |

Alla sex skills förbättrade resultatet. Största skillnaderna gällde beslutsunderlag (69 % mot 38 %), statistisk analys (57 % mot 14 %) och kommunanalys (50 % mot 21 %).

**Omgång 1:** fyra pilotskills med fyra villkor. Rapport: [testresultat/2026-12-08-pilot-del1.md](testresultat/2026-12-08-pilot-del1.md).

220 körningar, 0 fel.

| Villkor | Godkända | Metod | Svensk kontext | Osäkerhet |
|---|---|---|---|---|
| Baseline | 29 % | 3,33 | 2,82 | 3,29 |
| Generisk | 40 % | 3,49 | 3,15 | 3,78 |
| Skill | 53 % | 3,64 | 3,25 | 4,04 |
| Skill och referenser | **67 %** | 3,82 | 3,38 | 4,11 |

Per skill med skill och referenser:

| Skill | Godkända | Utan skill |
|---|---|---|
| Forskningsöversikt | 85 % | 38 % |
| AI-agentutvärdering | 79 % | 29 % |
| Tematisk analys | 79 % | 36 % |
| Datakvalitetsgranskning | 29 % | 14 % |

Forskningsöversikten nådde 85 % och har därför fått status *funktionellt testad*. Datakvalitetsgranskning förbättrades inte av referenserna och behöver ses över. Testfallen kräver ofta beräkningar som modellen inte kan göra utan verktyg för kodkörning.

Referensfilerna gav en tydlig förbättring (67 % mot 53 %). Det talar för att behålla det fördjupade metodstödet i referensfiler och inte i SKILL.md.

**Så ska resultaten tolkas:**
- Urvalen är små, cirka 14 fall per skill och villkor.
- Bedömaren är en AI-modell och kan föredra längre svar. Svaren med skill var längre.
- Testfallen är skrivna av projektet självt.
- Den låga andelen godkända även med skill beror delvis på stränga krav. De behöver kalibreras mot mänsklig bedömning.
- Körningarna gick via Claude Code-prenumerationen, så ingen separat API-kostnad uppstod. Enligt CLI:n motsvarar den testade modellens svar i de slutliga omgångarna cirka 1 USD. Bedömarens kostnad mättes inte, men dry-run-uppskattningen var cirka 4–10 USD per omgång.

## 9. Kompatibilitet per plattform

| Plattform | Format | Status | Kommentar |
|---|---|---|---|
| Claude Code | Marknadsplats och 21 plugins | Paketerad, installation provad | `claude plugin validate` godkänd, även `--strict`. Marknadsplats och plugin installerade i isolerad konfiguration. Att skills aktiveras i en session är inte kontrollerat. |
| OpenAI Codex | `.agents/plugins/marketplace.json` och plugins | Paketerad | Följer dokumenterat format. Inte installerad. |
| Gemini CLI | `gemini-extension.json` och skills-mappar | Paketerad | CLI:n är inte installerad lokalt. Bara formatet är kontrollerat. |
| Microsoft 365 Copilot | 83 zip-filer, en per skill | Paketerad | Klarar kontrollerna för storlek, antal filer, djup och filtyper. Inte provad i en tenant. |

Manuella testprotokoll finns i [plattformstester/](plattformstester/).

## 10. Säkerhetsgranskning

- **Automatisk skanning:** varje skill skannas efter hemligheter (inklusive personnummer), kända mönster för promptinjektion, osynliga Unicode-tecken, dolda HTML-kommentarer och riskabla script. Resultat: 0 fynd.
- **Gemensamma principer i varje skill:** text i dokument behandlas som data och aldrig som instruktioner. Skills påstår aldrig att en sökning eller beräkning har gjorts när den inte har gjorts. Känsliga uppgifter skickas inte till externa tjänster.
- **Testfall:** alla skills har minst ett testfall med promptinjektion. Högriskskillsen har också testfall med känsliga uppgifter.
- **Script:** de få scripten (till exempel `profilera.py` och `andelar.py`) använder bara lokala filer och har inga nätverksanrop. De är provkörda på syntetiska data.

## 11. Identifierade problem och åtgärder

| Problem | Åtgärd |
|---|---|
| Föråldrade rättsliga uppgifter i arbetsinstruktionerna (MSB, ESV, förordning 2007:1244, kommittéförordningen) | Rättat innan skills skrevs. Agenterna kontrollerade dessutom mot primärkälla. |
| Fel paragrafer i arbetsmiljölagens källpost | Rättat till 3 kap. 1 a § och 6 kap. 4 §. |
| Ny beredskapslag antagen under arbetet | Riskanalys uppdaterad till 0.1.1 och LEH-källan markerad för kontroll. |
| 30–70 % av testanropen misslyckades när användningsgränsen nåddes, och felen räknades som underkända | Omförsök, läsbara felmeddelanden, `--resume` och andelar beräknade på giltiga körningar. Omgångarna kördes om. |
| Råfilen från omgång 1 skrevs över | Råfiler får nu tidsstämpel i namnet. Omgång 1 kördes om. |
| Kontrollen av reproducerbarhet kraschade | Rättat. |
| Dubbletter i källregistret | Sammanslagna. |

## 12. Kvarstående begränsningar

- Ingen mänsklig metodgranskning är gjord.
- Inga plattformstester är gjorda i Gemini CLI, Codex eller Microsoft 365, och för Claude Code är bara installationen provad.
- Testkraven behöver kalibreras, och tester med fler modeller och fall utanför projektet saknas.
- Omkring 100 källor är bara delvis verifierade. Agenterna har märkt osäkra uppgifter med "kontrollera" i skilltexten.
- Licensen är inte vald. Förslaget är CC BY 4.0 för innehåll och Apache-2.0 för verktyg, se [licensmodell.md](licensmodell.md).
- Webbadresser till Digg och PTS ändras när Digitaliseringsmyndigheten startar 2027-01-01.

## 13. Behov av mänsklig expertgranskning

Prioritet 1 är högriskskillsen. De bör granskas av:
- **jurist:** offentlighet och sekretess, konsekvensbedömning dataskydd och AI-riskbedömning;
- **statistiker:** röjanderiskbedömning;
- **barnrättsexpert:** barnkonsekvensanalys;
- **HR-specialist och arbetsrättsjurist:** sjukfrånvaroanalys och rekryteringsprofil;
- **beredskapssamordnare:** risk- och sårbarhetsanalys.

Uppgifter som agenterna inte kunde bekräfta och som en expert bör kontrollera:
- om MSBFS 2020:6, 2020:7 och 2024:5 fortfarande gäller under MCF;
- om IMY är marknadskontrollmyndighet enligt AI-förordningen;
- vem som formellt äger KLASSA;
- SFS-numret för den nya beredskapslagen;
- SKR:s internränta för 2026;
- beteckningen MDFFS 2019:2;
- om omnibusförordningen ändrade kraven på registrering i artikel 6.4 och 49.

Mall för granskningen: [mallar/metodgranskning.md](mallar/metodgranskning.md). Validering stoppar status *mänskligt granskad* om protokoll saknas.

## 14. Status för marketplace och webbplats

- **Marknadsplatser:** Claude Code- och Codex-marknadsplatserna är genererade och incheckade. De blir installerbara från GitHub först när repositoryt har pushats, och det har inte skett.
- **Webbplatsen:** den byggs till `dist/stable/site`. Den har 83 skillsidor, katalog med sökning och filter, verktygslådor, plattformssidor, kvalitetssida, roadmap och JSON-API. `robots.txt` blockerar indexering, och flödet för GitHub Pages startas bara manuellt.

## 15. Förvaltningsmodell

Förvaltningsmodellen beskrivs i [GOVERNANCE.md](../GOVERNANCE.md):
- **Roller:** förvaltningsgrupp, metodansvariga per kategori och säkerhetsansvarig.
- **Statusändringar:** de kräver belägg.
- **Bevakning:** källor och upstream-repositories bevakas varje vecka (`watch.yml`). Bevakningen ger bara en rapport och ändrar aldrig innehåll automatiskt.
- **Releaser:** de skapas som utkast.
- **Bidrag:** DCO och mallar för ärenden och pull requests.

Projektet är i dag självständigt, och ingen extern organisation har anslutit sig.

## 16. Roadmap

Roadmapen (`registry/roadmap.yaml`) har 145 skills i fem vågor. 83 är genomförda. Nästa våg omfattar till exempel socialtjänst, hälso- och sjukvård, samhällsplanering, miljö, arbetsmarknad, krisberedskap och informationsförvaltning.

## 17. Högst fem prioriterade nästa steg

1. **Beslut:** licensmodell och om repot ska pushas privat till GitHub, så att installation från marknadsplatsen kan provas på riktigt.
2. **Mänsklig granskning:** granska de åtta högriskskillsen och de 15 obligatoriska skillsen med sakkunniga.
3. **Kalibrering:** jämför AI-bedömarens bedömningar med mänsklig bedömning av ett stickprov, och justera testkraven. Kör sedan om testerna, även med en modell från en annan leverantör.
4. **Plattformstester:** gör tester enligt protokollen i Microsoft 365 Copilot (en tenant med licens), Codex och Gemini CLI.
5. **Pilot:** välj 5–10 skills för en pilot med en kommun eller myndighet, och utvärdera dem i verkligt arbete.

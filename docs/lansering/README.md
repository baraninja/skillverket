# Lanseringsstrategi

Underlag för den första publika lanseringen av Skillverket. Inget i den här mappen är publicerat. Repot görs publikt, webbplatsen öppnas och externa inlägg eller anmälningar skickas först efter ägarens godkännande.

| Dokument | Innehåll |
|---|---|
| [releasebeskrivning.md](releasebeskrivning.md) | Utkast till beskrivning av första publika release |
| [presentation.md](presentation.md) | Projektpresentation på svenska och engelska, kort introduktion till Agent Skills och utvalda skills |
| [linkedin.md](linkedin.md) | Förslag på lanseringsinlägg |
| [externa-kataloger.md](externa-kataloger.md) | Kataloger, listor och communities med krav och föreslagen ordning |

## Budskap

Skillverket är en öppen, leverantörsoberoende samling AI-färdigheter för offentlig sektor – exempel och referensimplementationer att använda, granska, anpassa och bygga vidare på tillsammans.

Styrkor att lyfta:

1. **Offentlig sektor som målgrupp.** Svensk förvaltningskontext, svenska källor och svensk rätt, inte generella promptmallar.
2. **Leverantörsoberoende.** Samma skill paketeras för Claude Code, Codex, Gemini CLI och Microsoft 365 Copilot.
3. **Transparens om kvalitet.** Mognadsnivå per skill, öppna testresultat och en statusmodell som inte tillåter påståenden utan belägg.
4. **Öppen metodik.** Källregister, testfall, kvalitetssystem och byggverktyg är öppna.
5. **Lokal anpassning.** Öppna licenser (CC BY 4.0 och Apache-2.0) som tillåter vidareutveckling, även kommersiell.
6. **Bredd.** Både analysarbete och kreativ och visuell kommunikation: kartor, presentationer, infografik och rapportdesign.
7. **Gemensam utveckling.** Bidrag från sakkunniga, utvecklare och organisationer, även utan programmering.

Undvik:
- att antyda att SKR, någon myndighet, kommun eller AI-leverantör står bakom eller deltar,
- att kalla biblioteket kvalitetssäkrat, certifierat eller produktionsklart,
- att lova att skills ger korrekta resultat.

## Plan för communitybyggande

**Första månaden**
- Svara på ärenden inom en vecka.
- Märk lämpliga ärenden med `good first issue`.
- Bjud in några sakkunniga att metodgranska högriskskills (sekretess, tjänsteskrivelse, dataskydd).
- Publicera en första taggad release, så att Gemini-galleriet och `gh skill install --pin` fungerar.

**Första kvartalet**
- Slå på GitHub Discussions med kategorierna *Frågor*, *Idéer*, *Visa vad du gjort* och *Granskning*.
- Samla plattformstester via ärendemallen och redovisa dem i `docs/plattformar.md`.
- Anmäl projektet till de kataloger som inte kräver stjärnor (se [externa-kataloger.md](externa-kataloger.md)).
- Håll ett öppet digitalt möte för intresserade organisationer.

**Löpande**
- Releaser ungefär varje månad, med ändringslogg.
- En kort månatlig sammanfattning: nya skills, nya granskningar, testresultat.
- Lyft bidragsgivare i releasebeskrivningen.
- När en offentlig organisation använder Skillverket: utred offentligkod.se och DPG-registret.

**Bidrag via webbplatsen (senare)**
Webbplatsen kan få länkar på varje skillsida som öppnar ett förifyllt ärende på GitHub ("Rapportera fel", "Rapportera plattformstest", "Granska metodiken"). Det kräver ingen server och återanvänder befintliga ärendemallar och granskningsprocesser. Ett eget formulär utan GitHub-konto skulle kräva hantering av personuppgifter och skräppost, och bör vänta tills behovet är tydligt.

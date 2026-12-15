# Insikter – så skapas, granskas, uppdateras och publiceras artiklar

Insikter (*Insights*) är Skillverkets redaktionella del. Beslutet och tekniken beskrivs i [ADR-0010](adr/0010-insikter.md).

## Redaktionella principer

- Skilj på **belagda resultat**, **tolkningar** och **hypoteser**. Använd rutorna `> [!resultat]`, `> [!tolkning]`, `> [!hypotes]` och `> [!notera]`.
- Använd primärkällor och kontrollera uppgifterna mot originalet. Skriv i källans `note` om bara sammanfattningen har kunnat läsas.
- Källregistret visas på båda språken. Ange `note` som `{sv: ..., en: ...}`. `citation` får vara en sträng bara om den är språkneutral, till exempel en vanlig engelsk referens; innehåller den svensk text ("m.fl.", "läst", svenska månadsnamn, svenska titlar) anges den som `{sv: ..., en: ...}`. Svenska rapporter får på engelska titeln översatt med tillägget "(in Swedish)". Valideringen fäller källor som bryter mot detta.
- Ange rätt källtyp. En preprint är inte sakkunniggranskad, även om den citeras mycket.
- Redovisa begränsningar, negativa resultat och motstridiga fynd.
- Länka till testresultat, rådata och implementationer (`testresultat:`, `skill:`, `metod:`).
- Inget marknadsföringsspråk. Skriv sakligt och precist.
- Redovisa AI-medverkan i `ai_assistance`.
- Beskriv Skillverket som ett oberoende projekt, inte som ett officiellt initiativ från någon arbetsgivare eller offentlig organisation. Skilj på vad som är byggt och vad som är ambitioner.

## Författarröst

Artiklarna har namngivna författare, inte en redaktion eller forskargrupp. Rösten ska spegla det.

- Hänvisa till **Skillverket** när det gäller projektets tester, resultat och utveckling: "I Skillverkets tester", "Skillverkets tidigare pilot", "Skillverkets egna data". Skriv inte "våra tester" eller "vi mätte".
- Använd **neutrala formuleringar** där det känns naturligt: "Testerna kördes utan verktyg", "Omförsök har inte testats", "Någon dokumentation om … har inte gått att hitta".
- Använd **"jag"** sparsamt och bara för författarens egna analytiska resonemang, hypoteser och textens uppbyggnad ("som jag återkommer till"). Tillskriv inte författaren åsikter, erfarenheter eller iakttagelser som författaren inte själv har uttryckt.
- Undvik **"vi"**, "våra" och "oss" som antyder ett kollektiv bakom texten. Citat och etablerade uttryck, som Polanyis "vi vet mer än vi kan säga", är undantagna.
- Samma principer gäller den engelska versionen: "Skillverket's tests", neutral form eller passiv, sparsamt "I", inte "we" eller "our".
- Om en artikel har flera namngivna författare får "vi" användas för deras gemensamma resonemang, men projektets tester beskrivs fortfarande som Skillverkets.

## Artikeltyper

| Typ | Används för |
|---|---|
| Analys | Resonemang grundade i dokumenterade resultat |
| Forskningsöversikt | Sammanställning och kritisk analys av extern forskning |
| Experimentrapport | Egna tester med metod, resultat och begränsningar |
| Perspektiv | Välgrundade resonemang och hypoteser |
| Utvecklingslogg | Erfarenheter från utvecklingen av Skillverket |

## Skapa en artikel

1. Skapa en gren och mappen `insights/articles/<id>/`. Id:t ändras aldrig efter publicering.
2. Skriv `meta.yaml` (se en befintlig artikel): `status: draft`, datum, `authors`, `type`, `topics`, eventuellt `series`, `related`, `sources`, `ai_assistance` på båda språken och `changelog`.
3. Skriv `sv.md` och `en.md` med front matter `title`, `slug` och `summary`. Den engelska versionen ska vara idiomatisk, inte en ordagrann översättning.
4. Hänvisa till källor med `[@id]`. Figurer: `{{figur:id}}` med bildtexten på nästa rad. Nya figurer läggs i `tooling/skillverket/insights_figures.py`.
5. Kör `python -m tooling.skillverket validate` och bygg med utkast: `SKILLVERKET_DRAFTS=1 python -m tooling.skillverket build --only website`. Granska sidan i ljust och mörkt läge och på mobil.

## Granska

- **Faktagranskning:** varje påstående om Skillverket kontrolleras mot källkoden, registren och `docs/testresultat/`. Varje extern uppgift kontrolleras mot källan.
- **Redaktionell granskning:** görs i pull requesten av någon annan än författaren när det är möjligt. Granskaren kontrollerar att resultat, tolkningar och hypoteser hålls isär och att begränsningarna är redovisade.
- Utkast syns på dev-miljön (skyddad av Cloudflare Access) och aldrig i produktion.

## Publicera

1. Sätt `status: published` och `published` till publiceringsdagen.
2. Kontrollera att artikeln inte länkar till utkast (valideringen stoppar det).
3. Merga pull requesten. Artikeln kommer med i nästa produktionsdriftsättning, som kräver ett eget godkännande.

## Uppdatera

- Ändra texten, sätt `updated` och lägg till en rad i `changelog` på båda språken. Sakliga rättelser beskrivs uttryckligen ("Rättade andelen godkända från … till …").
- Byt aldrig `slug` efter publicering. Om det ändå krävs, lägg en omdirigering i `deploy/`.
- Hela versionshistoriken finns i git och länkas från varje artikel.

## Författare

Lägg till författaren i `insights/authors.yaml` med namn, roll och kort presentation på båda språken, länkar och valfritt porträtt (kvadratiskt, högst 480 px, webp, i `insights/authors/`). Utan porträtt visas initialer. Gästskribenter läggs till på samma sätt.

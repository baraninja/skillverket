# Anpassa en befintlig skill

**Förbättra skillen för alla.** Gör ändringen i `skills/<kategori>/<id>/`, höj versionen i `metadata.yaml` (semver: rättelse = patch, nytt innehåll = minor) och lägg till en rad i `changelog`. Ändrad metodik kräver metodgranskning; ändrade testfall ska motiveras i pull requesten. Ett bättre sätt att genomföra själva arbetet, till exempel en bättre analys av fördelningseffekter, gör mest nytta här, eftersom förbättringen då kommer fler organisationer till del.

**Anpassa utan att kopiera.** Många anpassningar kräver ingen egen variant av skillen. Lägg dem i stället i en separat byggsten som kombineras med Skillverkets skill:

- **Grafisk profil och mallar.** Gör organisationens grafiska manual till en profil med skillen [`grafisk-profil`](../../skills/visual-communication/grafisk-profil/SKILL.md). De visuella skillsen läser profilen, så färger, typsnitt, logotypregler och mallar behöver inte skrivas in i metodskillen. Kopiera och ändra alltså inte en metodskill bara för att resultatet ska följa er grafiska profil.
- **Lokal kunskap.** Lokala styrdokument, reglementen och data kan förvaltas som ett kunskapspaket, se artikeln [Vad gäller nu? Från dokument till AI-anpassad verksamhetskunskap](https://skillverket.se/insikter/fran-dokument-till-ai-anpassad-verksamhetskunskap/).

Då kan ni fortsätta använda Skillverkets version av metoden och få dess förbättringar, medan det som är ert eget förvaltas av dem som äger det. Testa ändå kombinationen i er AI-miljö, eftersom stödet för att använda flera skills samtidigt skiljer sig mellan miljöer. Bakgrunden beskrivs i artikeln [En skill behöver inte veta vilken färg din kommun har](https://skillverket.se/insikter/en-skill-behover-inte-veta-vilken-farg-din-kommun-har/).

**Göra en lokal variant för din organisation.** När anpassningen gäller själva arbetssättet och inte passar som gemensam förbättring kan en egen variant vara rätt. Licenserna (CC BY 4.0 för innehåll, Apache-2.0 för kod) tillåter att du kopierar, ändrar och sprider skills, även kommersiellt, så länge du anger Skillverket som källa. Vanliga skäl:

- lokala arbetssätt, terminologi och rutiner som metoden behöver följa,
- avgränsningar för vilka uppgifter som får behandlas i er AI-miljö.

Ge varianten ett eget namn och id, behåll `LICENSE.txt` och ange i README eller metadata att den bygger på Skillverkets skill och vilken version. Använd inte namnet Skillverket så att varianten ser ut att vara Skillverkets (se [varumärkespolicyn](../varumarkespolicy.md)).

**Anpassning till andra länder.** Skills som bygger på svensk lag ska inte skrivas om i sig. En lokalisering till ett annat land görs som en separat skill med egna källor, och kan föreslås som bidrag när det finns ett konkret behov.

Förvaltningsskillen `skillverket-public-sector-adapter` beskriver hur generella skills anpassas till offentlig sektor.

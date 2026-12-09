# Anpassa en befintlig skill

**Förbättra skillen för alla.** Gör ändringen i `skills/<kategori>/<id>/`, höj versionen i `metadata.yaml` (semver: rättelse = patch, nytt innehåll = minor) och lägg till en rad i `changelog`. Ändrad metodik kräver metodgranskning; ändrade testfall ska motiveras i pull requesten.

**Göra en lokal variant för din organisation.** Licenserna (CC BY 4.0 för innehåll, Apache-2.0 för kod) tillåter att du kopierar, ändrar och sprider skills, även kommersiellt, så länge du anger Skillverket som källa. Vanliga anpassningar:

- egna mallar, grafisk profil och terminologi,
- hänvisningar till lokala styrdokument och rutiner,
- avgränsningar för vilka uppgifter som får behandlas i er AI-miljö.

Ge varianten ett eget namn och id, behåll `LICENSE.txt` och ange i README eller metadata att den bygger på Skillverkets skill och vilken version. Använd inte namnet Skillverket så att varianten ser ut att vara Skillverkets (se [varumärkespolicyn](../varumarkespolicy.md)).

**Anpassning till andra länder.** Skills som bygger på svensk lag ska inte skrivas om i sig. En lokalisering till ett annat land görs som en separat skill med egna källor, och kan föreslås som bidrag när det finns ett konkret behov.

Förvaltningsskillen `skillverket-public-sector-adapter` beskriver hur generella skills anpassas till offentlig sektor.

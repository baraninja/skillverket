# Copilot i Power BI – vad som är dokumenterat

Läs när användaren frågar om Copilot. Uppgifterna kommer från Microsoft Learn, "Copilot for Power BI overview" (kontrollerad 2026-12-08). Förmågorna ändras ofta – kontrollera sidan innan du lovar något. Beskriv bara det som står här eller på Microsofts sida.

## Krav

- Betald Fabric-kapacitet (F2 eller högre) eller Power BI Premium (P1 eller högre). **Pro eller Premium per användare räcker inte**, och testkapacitet stöds inte.
- Administratören har slagit på inställningen för Copilot och Azure OpenAI i klientorganisationen. Kapaciteten ska ligga i en region som stöds; utanför EU:s och USA:s datagränser kan data behöva bearbetas i en annan region, vilket administratören måste tillåta.
- Organisationen beslutar om Copilot får användas på data med personuppgifter eller sekretess.

## Vad Copilot i Power BI kan enligt Microsoft

- **Copilot-fönstret i rapporter** (allmänt tillgängligt): ställa frågor om rapporten och sammanfatta den.
- **För rapportförfattare:** föreslå och skapa rapportsidor, redigera sidor, skapa ett sammanfattande visuellt element (narrative visual), skriva och förklara DAX-frågor i DAX-frågevyn och föreslå beskrivningar av mått.
- **Förbereda modellen för AI:** Microsoft rekommenderar beskrivande namn, beskrivningar, synonymer och AI-instruktioner i den semantiska modellen.
- Den fristående Copilot-upplevelsen och Copilot i appar avvecklas enligt Microsoft.

## Råd från AI-verkstaden

- Copilot ersätter inte metoden: frågor per sida, mått med definition och riktning, tillgänglighet och granskning behövs ändå.
- **Granska allt Copilot skriver.** Sammanfattningar och DAX kan vara fel. Text som tolkar data i en publicerad rapport ska granskas av verksamheten – och märkas om den är AI-genererad enligt organisationens riktlinjer.
- Måttbeskrivningarna från `dax_bibliotek.py` (`///`-kommentarer) och tydliga namn gör modellen lättare för Copilot att förstå.
- Microsoft 365 Copilot (chatt, agenter) och Copilot i Power BI är olika produkter. Den här skillens skript körs i Microsoft 365 Copilots kodmiljö, inte i Power BI.

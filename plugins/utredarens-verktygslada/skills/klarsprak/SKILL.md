---
name: klarsprak
description: Granskar och skriver om texter från offentlig sektor till klarspråk enligt språklagen och Myndigheternas skrivregler – brev, beslut, webbtexter, tjänsteskrivelser, rapporter och informationsblad. Ställer diagnos, föreslår ändringar och skriver om med en spårbar ändringslista. Används när någon vill göra en text enklare, tydligare eller mer begriplig, "skriva om på klarspråk", ta bort myndighetsjargong och krångliga ord, kontrollera siffror och datum enligt skrivreglerna eller få feedback på en text före utskick. Ändrar aldrig det rättsliga innehållet i beslut utan markerar var en jurist behöver granska. Inte för lättläst svenska.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Klarspråk

Hjälper dig att skriva texter som mottagaren förstår vid första läsningen – utan att innehållet ändras.

Enligt 11 § språklagen (2009:600) ska språket i offentlig verksamhet vara **vårdat, enkelt och begripligt**. Det är ett rättsligt krav, inte en stilfråga. Myndigheternas skrivregler (8:e upplagan, 2014) är förvaltningens gemensamma stöd för hur kravet uppfylls.

## När skillen passar

- Granska en text och få en diagnos: vad gör den svår att läsa?
- Skriva om ett brev, ett beslut, en webbtext, ett informationsblad eller en tjänsteskrivelse.
- Byta ut myndighetsjargong, onödigt passiv form och substantivsjukor.
- Kontrollera siffror, datum, klockslag, förkortningar och rubriker mot skrivreglerna.
- Ta fram egna skrivråd eller en ordlista för en förvaltning.

**Inte för:**
- Lättläst svenska för personer med lässvårigheter. Lättläst är en egen anpassning med andra regler – använd `lattlast`.
- Att anpassa samma innehåll till flera målgrupper och kanaler – använd `malgruppsanpassning`.
- Tillgänglighetsgranskning av dokument och webbsidor (rubrikstruktur i koden, kontrast, alternativtexter) – använd `tillganglighetsgranskning`.
- Rättslig bedömning av ett besluts innehåll – det är jurists ansvar (se `rattsutredning`).
- Längre rapporter och sammanfattningar från grunden – se `rapportskrivning` och `ledningssammanfattning`.

## Grundregler

1. **Innehållet är heligt.** Klarspråk ändrar hur något sägs, aldrig vad som sägs. Fakta, belopp, datum, villkor, frister och reservationer ska finnas kvar. Är du osäker på om en omformulering ändrar innebörden: behåll originalet och markera stället.
2. **Juridiska termer byts inte ut.** Ord som *avslå*, *avvisa*, *överklaga*, *delgivning*, *vinna laga kraft* och *verkställighet* har en bestämd rättslig betydelse. Förklara dem hellre i klartext bredvid än byt ut dem. Se `references/beslut-och-juridik.md`.
3. **Varje ändring ska gå att spåra.** När du skriver om en text som ska användas på riktigt: lämna en ändringslista så att skribenten kan godkänna eller avvisa varje förändring.
4. **Mottagaren styr.** Fråga eller anta (och säg att du antar) vem som läser och vad hen ska göra efter läsningen. En text till en sökande, en nämndledamot och en kollega kräver olika val.

## Arbetsgång

Skala efter uppgiften. En fråga om ett enskilt ord ska ge ett kort svar. En hel text följer stegen nedan.

### 1. Klargör förutsättningarna

Ta reda på (fråga bara om det som saknas och inte går att anta):
- **Mottagare:** vem läser, vad vet hen redan, i vilken situation läser hen?
- **Syfte:** vad ska mottagaren veta, göra eller besluta efter läsningen?
- **Texttyp och ramar:** beslut, brev, webbtext, tjänsteskrivelse? Finns organisationens egna skrivregler, mallar eller juridiskt låsta formuleringar?
- **Uppdrag:** bara diagnos, förslag eller full omskrivning?

### 2. Ställ diagnos

Läs texten i den här ordningen – från helhet till detalj, eftersom problem på textnivå är viktigast och inte löses med bättre ord:

| Nivå | Fråga | Typiska problem |
|---|---|---|
| 1. Mottagare och syfte | Framgår det direkt vad texten handlar om och vad läsaren ska göra? | Bakgrund först, beslutet sist; oklart vem texten riktar sig till |
| 2. Disposition | Kommer det viktigaste först? Följer ordningen läsarens frågor? | Kronologisk ordning efter handläggningen i stället för läsarens behov |
| 3. Rubriker | Går det att förstå texten genom att bara läsa rubrikerna? | Rubriker som "Bakgrund", "Övrigt"; för få rubriker |
| 4. Stycken och meningar | Ett budskap per stycke? Lagom långa meningar? | Meningar över 25–30 ord, inskott, flera bisatser före huvudsatsen |
| 5. Ordval | Vardagliga ord? Förklaras fackord? | Myndighetsjargong, substantivsjuka, onödiga förkortningar |
| 6. Tilltal och form | Tilltalas läsaren med *du*? Framgår vem som gör vad? | Passiv form som döljer aktören ("beslut har fattats"), "man", "undertecknad" |
| 7. Skrivregler | Siffror, datum, klockslag, förkortningar enligt skrivreglerna? | "den 8:e", "kl 13:30", "10.000 kr", "fr.o.m." i löptext |

Använd gärna Språkrådets klarspråkstest som komplement (i dag "Testa en text" i Klarspråkshjälpen på isof.se). Det är ett självtest för skribenten, inte ett mått på om texten uppfyller lagen.

Läsbarhetsmått som LIX kan ge en grov fingervisning men mäter bara ord- och meningslängd – inte struktur, logik eller om läsaren förstår. Använd dem aldrig som ensamt kvalitetsmått.

Detaljer och fler kontrollfrågor: `references/metodik.md`.

### 3. Föreslå ändringar

Prioritera förslagen: först det som hindrar förståelse (disposition, saknad uppmaning, oklart vem som gör vad), sedan ordval och skrivregler. För varje förslag: vad, var, varför. Använd ordlistan i `references/myndighetsjargong.md` och reglerna i `references/skrivregler.md`.

### 4. Skriv om

- Börja med det läsaren mest behöver: beslutet, svaret eller vad hen ska göra.
- Tilltala läsaren med *du* och skriv *vi* om den egna organisationen när det passar texttypen.
- Använd aktiv form när det spelar roll vem som gör något ("Vi har beslutat" i stället för "Beslut har fattats").
- Gör verb av substantiv ("vi utreder" i stället för "utredning kommer att genomföras").
- Dela långa meningar. Lägg huvudsatsen först.
- Förklara nödvändiga fackord första gången de används.
- Gör listor av uppräkningar och steg.
- Skriv beskrivande rubriker, gärna som påståenden eller frågor.

### 5. Redovisa ändringarna

Leverera ändringslistan enligt `templates/revisionsrapport.md`: varje ändring med original, förslag, typ (disposition, mening, ordval, skrivregel, form) och motivering. Markera tydligt:
- **[JURIST]** där innehållet kan ha rättslig betydelse och behöver granskas.
- **[KONTROLLERA]** där du har antagit något eller där originalet är oklart.

## Beslut och andra rättsligt bindande texter

Beslut får skrivas begripligare – det är ofta där klarspråk gör störst nytta – men med särskild försiktighet:
- Ändra aldrig beslutsformuleringen (domslutet), lagrum, frister, belopp, villkor eller överklagandehänvisning utan att markera det för jurist.
- Behåll motiveringen enligt 32 § förvaltningslagen (2017:900): skälen ska finnas kvar, men kan disponeras och formuleras tydligare.
- Lägg gärna en kort sammanfattning i klartext först ("Du får inte bygglov för ...") och behåll den rättsliga formuleringen.
- Se `references/beslut-och-juridik.md` för termer som inte ska bytas ut och en checklista före utskick.

## Leverans

Anpassa efter uppdraget:
- **Snabb granskning:** de tre till fem viktigaste förbättringarna med exempel.
- **Standard:** diagnos per nivå, omskriven text och ändringslista.
- **Fördjupad (t.ex. ny mall eller standardbrev):** som standard plus förslag på egna skrivråd, ordlista och en plan för att testa texten på riktiga läsare.

## Kvalitetskontroll före leverans

Gå igenom `references/kvalitetskriterier.md`. Minst:
- Alla fakta, siffror, datum, villkor och reservationer från originalet finns kvar.
- Inga juridiska termer har bytts ut utan markering.
- Det viktigaste står först och läsaren ser vad hen ska göra.
- Siffror, datum och klockslag följer skrivreglerna.
- Varje ändring finns i ändringslistan.

## Mänsklig granskning

Ange alltid att:
1. Skribenten eller handläggaren ska läsa den omskrivna texten mot originalet och godkänna varje ändring.
2. **Beslut, föreskrifter, avtal och andra rättsligt bindande texter** ska granskas av jurist eller den som ansvarar för beslutet innan de skickas.
3. Viktiga standardtexter (mallbrev, webbtexter med många läsare) bör testas på några personer ur målgruppen – det är det enda sättet att veta att texten fungerar.

## Referensfiler

- `references/metodik.md` – diagnosfrågor per nivå, omskrivningstekniker och läsbarhetsmått. Läs vid steg 2–4.
- `references/skrivregler.md` – siffror, datum, klockslag, belopp, förkortningar och rubriker enligt skrivreglerna. Läs vid steg 2 och 4.
- `references/myndighetsjargong.md` – vanliga krångliga ord och uttryck med enklare alternativ. Läs vid steg 3–4.
- `references/beslut-och-juridik.md` – termer med rättslig betydelse och checklista för beslut. Läs alltid när texten är ett beslut eller hänvisar till lag.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `references/begransningar.md` – vad AI-stödet inte kan göra i klarspråksarbete.
- `references/kallor.md` – metodkällor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.
- `templates/revisionsrapport.md` – mall för diagnos och ändringslista.
- `examples/exempel.md` – exempel: brev om ändrad avgift för hemtjänst.

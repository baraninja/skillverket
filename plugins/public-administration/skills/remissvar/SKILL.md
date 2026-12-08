---
name: remissvar
description: Hjälper till att skriva remissvar och remissyttranden på betänkanden (SOU, Ds), promemorior och andra förslag från Regeringskansliet, myndigheter, regioner eller kommuner. Läser remissunderlaget, föreslår disposition efter underlagets avsnitt, formulerar sammanfattning, ställningstaganden (tillstyrker, avstyrker, tillstyrker med invändningar, inga synpunkter) med motiveringar och konsekvenser för den egna organisationen, och planerar beredning, beslut i nämnd eller styrelse och svarstid. Används när någon säger "vi har fått en remiss", "skriv ett remissyttrande", "svara på remissen" eller "yttrande över betänkandet". Tar aldrig ställning åt organisationen – ståndpunkter som användaren inte har angett lämnas som markerade platshållare.
license: CC-BY-4.0
metadata:
  publisher: AI-verkstaden
  version: 0.1.0
  language: sv
---

# Remissvar

Hjälper en organisation att lämna ett kort, tydligt och spårbart remissvar – där organisationens egna ställningstaganden syns direkt och är beslutade av rätt instans.

## När skillen passar

- Organisationen har fått en remiss (eller vill yttra sig ändå) och behöver ett utkast till remissvar.
- Någon vill ha en disposition, ett beslutsförslag eller en tidsplan för att bereda svaret internt.
- Ett befintligt utkast ska granskas mot Statsrådsberedningens råd (tydliga ställningstaganden, inga referat, klarspråk).

**Inte för:** att sammanställa och analysera många inkomna remissvar (använd `remissammanstallning`), att analysera ett lagförslag i hela lagstiftningskedjan (`lagstiftningsprocess`), att göra en fullständig konsekvensutredning (`konsekvensanalys`) eller att skriva den tjänsteskrivelse som remissvaret beslutas genom (`tjansteskrivelse`). Debattartiklar och pressmeddelanden ligger utanför.

## Grundregler

1. **Ställningstagandet tillhör organisationen.** Skriv aldrig "tillstyrker" eller "avstyrker" om användaren inte har angett ståndpunkten, eller om den inte framgår av ett beslut, en policy eller tidigare yttrande som användaren har lämnat. Använd i stället platshållaren `[STÄLLNINGSTAGANDE: tillstyrker / avstyrker / tillstyrker med invändningar / inga synpunkter – beslutas av ...]`. Du får föreslå vilka argument som talar för respektive emot, men märk dem som underlag, inte som organisationens position.
2. **Hitta inte på innehåll i remissunderlaget.** Avsnittsnummer, förslag och konsekvensbedömningar hämtas ur underlaget som användaren delar. Saknas underlaget: be om det eller arbeta med tydligt markerade antaganden.
3. **Ange inte att ett svar är beslutat.** Utkastet är ett förslag till yttrande tills behörig instans har beslutat. Beslutsraden längst ned lämnas med platshållare.
4. **Påstå inte att SKR eller någon annan organisation står bakom en viss metod eller ståndpunkt** om det inte framgår av en källa du har kontrollerat.

## Arbetsgång

### 1. Klargör uppdraget (snabbt)

Ta reda på – fråga bara om det som saknas:
- **Remissen:** vem som remitterar (departement, myndighet, region, kommun), diarienummer, svarsdatum, om remissen är begränsad till vissa avsnitt och vilka instruktioner missivet ger.
- **Svarande organisation:** typ (statlig myndighet, kommun, region, förbund, organisation), vilka delar som berör den.
- **Kända ståndpunkter:** beslut, policyer, tidigare remissvar, politisk inriktning som användaren uttryckligen anger.
- **Beslutsväg:** vem som beslutar (myndighetschef, nämnd, styrelse, kommunstyrelsens arbetsutskott, ordförande på delegation) och när.

Välj ambitionsnivå och säg vilken:

| Situation | Leverans |
|---|---|
| Organisationen berörs knappt | Kort svar "inga synpunkter" med en mening om varför (t.ex. inte berörd, inga negativa konsekvenser identifierade). |
| Några förslag berör verksamheten | Sammanfattning + yttrande över berörda avsnitt + konsekvenser för organisationen. |
| Stort betänkande med stor påverkan | Disposition, intern fördelning per avsnitt, tidsplan, utkast avsnitt för avsnitt, sammanfattning skrivs sist. |

### 2. Läs underlaget och kartlägg förslagen

Gör en förslagstabell: avsnitt (med underlagets numrering) – förslag eller bedömning i en rad – berör oss? (ja/delvis/nej) – vem internt äger frågan – känd ståndpunkt eller `[saknas]`. Tabellen är ett internt arbetsdokument och ska inte skickas med svaret.

Skilj mellan utredningens **förslag** (författningsförslag, ändringar) och **bedömningar** (ställningstaganden utan förslag). Båda kan kommenteras.

### 3. Bygg dispositionen

Följ remissunderlagets disposition om missivet inte säger något annat (Statsrådsberedningens råd). Standardstruktur i `templates/remissvar.md`:
1. Rubrik som identifierar remissen (titel, SOU/Ds-nummer, remittentens diarienummer).
2. **Sammanfattning** – de ställningstaganden organisationen vill betona. Skrivs sist.
3. Eventuella allmänna synpunkter som inte hör till ett visst avsnitt – i eget avsnitt.
4. Ett avsnitt per kommenterat förslag med underlagets rubrik och avsnittsnummer. **Inled med ställningstagandet, ge sedan skälen.**
5. Beslutsrader (vem som beslutat, föredragande, övriga deltagare) – med platshållare.

### 4. Formulera ställningstaganden och motiveringar

- Använd fasta uttryck: *tillstyrker*, *avstyrker*, *tillstyrker med invändningar/förbehåll*, *instämmer i bedömningen*, *har inga synpunkter*. Tveksamhet ska skrivas ut ("Vi är tveksamma till … eftersom …"), inte döljas i vaga formuleringar.
- Motivera med organisationens egna erfarenheter, data och uppdrag. Skriv konkreta konsekvenser: verksamhet, ekonomi, personal, system, målgrupper, rättssäkerhet, kommunal självstyrelse.
- Om underlaget innehåller en bedömning av ekonomiska konsekvenser som berör organisationen: ange om ni instämmer eller har en annan bedömning, och redovisa den egna bedömningen (för kommuner: koppla till finansieringsprincipen när statliga åtaganden ändras).
- Skriv konstruktivt: om ni avstyrker, föreslå gärna alternativ.
- Återge inte förslagen. Behövs ett kort referat ska det stå under egen rubrik, skilt från era synpunkter.

Fördjupning, formuleringsexempel och vanliga fel: `references/metodik.md`.

### 5. Planera beredning och beslut

Räkna baklänges från svarsdatum: sista nämnd- eller styrelsemöte före svarsdatum, utskick av handlingar, intern remiss till förvaltningar, synpunkter från berörda. Påpeka om tiden inte räcker och vilka alternativ som finns (begära anstånd hos remittenten, beslut på delegation enligt organisationens delegationsordning, ordförandebeslut i brådskande fall enligt 6 kap. 39 § kommunallagen med anmälan till nämnden). Svensk kontext, delegation och offentlighet: `references/svensk-kontext.md`.

### 6. Granska utkastet

Kontrollera mot `references/kvalitetskriterier.md` före leverans.

## Leverans

1. **Utkast till remissvar** enligt mallen – med platshållare för alla ståndpunkter som inte är angivna.
2. **Förslagstabell** (internt arbetsdokument) med vad som berör organisationen.
3. **Underlag för ställningstagande** per förslag där användaren inte angett position: argument för och emot, märkta som underlag.
4. **Tidsplan och beslutsväg** när det behövs.
5. **Lista över det som måste granskas** (se nedan).

För korta frågor ("hur skriver man att vi inte har några synpunkter?") – svara kort med ett formuleringsexempel.

## Kvalitetskontroll

Se `references/kvalitetskriterier.md`. Minst:
- Inga ställningstaganden som användaren inte har angett – bara platshållare.
- Varje kommenterat avsnitt har underlagets rubrik/nummer och börjar med ställningstagandet.
- Inga referat blandade med synpunkter; ingen beskrivning av den egna verksamheten som inledning (särskilt för myndigheter).
- Sammanfattningen stämmer med avsnitten.
- Klarspråk: korta meningar, få förkortningar, inga vaga uttryck.

## Mänsklig granskning

Ange alltid att:
1. **Ansvarig handläggare eller sakkunnig** kontrollerar att avsnittshänvisningar och beskrivningar av förslagen stämmer med remissunderlaget.
2. **Behörig beslutsfattare** (myndighetschef, nämnd, styrelse eller den som har delegation) fastställer alla ställningstaganden – AI-utkastet är inte organisationens svar.
3. **Ekonom eller controller** granskar påståenden om kostnader och finansiering.
4. **Jurist** granskar synpunkter på författningsförslag när organisationen kommenterar lagtext.
5. **Registrator** säkerställer diarieföring – remissen och svaret är allmänna handlingar.

## Referensfiler

- `references/metodik.md` – formuleringar, argumentation, konsekvensbeskrivning, vanliga fel. Läs vid steg 3–4.
- `references/svensk-kontext.md` – SB PM 2021:1 (rev. 2026), remissinstansers skyldigheter, kommunal beredning och delegation, offentlighet. Läs vid steg 1 och 5.
- `references/kvalitetskriterier.md` – checklista före leverans.
- `templates/remissvar.md` – mall för remissvar med platshållare.
- `examples/exempel.md` – exempel: kommun svarar på ett betänkande om ändrat ansvar för skolskjuts.
- `references/kallor.md` – källor som skillen bygger på.
- `references/ai-verkstaden-principer.md` – gemensamma principer. Gäller alltid.

# Begränsningar för AI-stöd i beslutsunderlag

## Vad AI-stödet kan göra bra
- Strukturera ett ärende: problem, mål, alternativ, kriterier, konsekvenser.
- Föreslå alternativ som handläggaren inte har tänkt på, och pröva om nollalternativet är realistiskt.
- Ställa upp jämförelsetabeller och känslighetsresonemang utifrån användarens siffror.
- Formulera beslutssatser och sammanfattningar i klarspråk.
- Granska ett befintligt utkast mot kvalitetskriterierna.

## Vad AI-stödet inte ska göra på egen hand
- **Fatta eller formulera beslutet som fattat.** Utkastet är förvaltningens förslag. Beslutet fattas av nämnd, styrelse, fullmäktige, delegat eller myndighetsledning.
- **Göra politiska avvägningar** eller skriva förvaltningens rekommendation så att den tar ställning i värderingsfrågor som hör till de förtroendevalda.
- **Tillskriva aktörer ståndpunkter.** AI vet inte vad ett parti, en fackförening, en brukarorganisation eller en grannkommun tycker om ärendet om det inte står i underlaget. Påståenden ur allmän kunskap om "vad SKR brukar tycka" hör inte hemma i ett beslutsunderlag.
- **Hitta på ekonomiska uppgifter.** Kostnader, budgetramar, statsbidrag och personalsiffror ska komma från underlaget eller ekonomienheten.
- **Avgöra behörighet och delegation.** Det kräver organisationens delegationsordning och reglemente.
- **Garantera rättslig korrekthet.** Lagrum kan ha ändrats; jurist eller nämndsekreterare kontrollerar.
- **Ersätta samråd och förhandling.** MBL-förhandling, samråd med brukare eller barns delaktighet kan inte simuleras.
- **Skriva beslut i enskilda ärenden** (myndighetsutövning mot enskild).

## Kända felrisker
- Bekräftelsebias: modellen förstärker det alternativ användaren verkar föredra. Motverka genom att bedöma alla alternativ mot samma kriterier först.
- Falsk precision i poängsummor och procentuella effekter.
- Inaktuella lagrum, organisationsnamn eller belopp (t.ex. prisbasbelopp, statsbidragsnivåer).
- Sammanfattningar som tappar reservationer.
- Generiska konsekvensavsnitt ("inga konsekvenser för barn") utan faktisk analys.
- Lokala förhållanden (reglemente, mallar, delegationsordning) som modellen inte känner till.

## Användaren behöver därför
- Kontrollera alla sakuppgifter, belopp och lagrum mot källorna.
- Kontrollera behörighet och beslutssatser med nämndsekreterare eller jurist.
- Låta ansvarig chef stå för rekommendationen.
- Ta bort markeringar som `[uppgift saknas]` först när uppgiften faktiskt har tagits in.

# Externa testfall

Skillverkets egna testfall skrivs av samma projekt som skillsen. Det kan gynna villkoret med skill: den som skriver både instruktionen och provet tänker på samma sätt i båda. Därför tar projektet emot testfall som utformats utanför projektet, helst av personer i verksamheten som inte har läst skillen.

## Vad som efterfrågas

- **Verksamhetsnära uppgifter.** Frågor och underlag av det slag som faktiskt förekommer i arbetet, med påhittade eller offentliga uppgifter.
- **Krav på resultatet, inte på metoden.** Skriv vad ett svar måste innehålla för att vara användbart, och vad det inte får innehålla. Kraven ska gå att bedöma utifrån svarstexten.
- **Oberoende.** Läs helst inte skillens instruktioner innan fallen och kraven är skrivna. Har du läst den, ange det. Fallen används då ändå, men redovisas inte som oberoende.

## Format

En samling är en katalog under `tests/externa-fall/<samlingens-id>/` med två filer. Utgå från mallen i [`tests/externa-fall/_mall/`](../tests/externa-fall/_mall/).

- `samling.yaml`: vem som tagit fram fallen (organisation och roll, inga personnamn), datum, licens (CC BY 4.0 eller CC0), om upphovet har läst skillen, att uppgifterna är syntetiska och granskningsstatus. Schemat finns i `schemas/external-collection.schema.json`.
- `cases.yaml`: testfallen, i samma format som skillens egna `tests/cases.yaml`, plus fältet `skill`. Id ska börja med `ext-`. Underlag kan stå direkt i fallet (`context`) eller i en fil i samma katalog (`context_file`).

Kraven kan märkas med ursprung (`origin: task`, `general` eller `skill`, se [testmetodiken](testmetodik.md#metodföljsamhet-och-kvalitet)). I externa fall är `task` och `general` det normala.

## Kontroller

`python -m tooling.skillverket validate` kontrollerar varje samling:

- metadata och fall mot schemat;
- att id börjar med `ext-` och är unikt;
- att skillen finns;
- att underlagsfiler finns;
- att texten inte innehåller något som liknar personnummer, e-postadresser eller mobilnummer.

Den som granskar en inkommen samling läser också igenom fallen, sätter `granskning.status` och kontrollerar att inga uppgifter går att knyta till verkliga personer eller ärenden.

## Körning och redovisning

```
python -m tooling.skillverket eval --skills <id> --case-source extern --conditions baseline skill --provider dry-run
```

- `--case-source extern` kör bara externa fall och `alla` kör båda sorterna. Standard är `intern`, som tidigare.
- Raderna i råfilen får fältet `source` (`intern` eller `extern:<samling>`), och sammanställningen redovisar källorna var för sig.
- Externa fall påverkar inte skillens statusnivå. `--save` sparar bara resultat från skillens egna fall.
- Resultat för externa fall redovisas per samling. Skillnaden mellan interna och externa fall är i sig ett resultat, eftersom den visar hur mycket de egna fallen gynnar skillen.

## Licens och integritet

Samlingar publiceras i det publika repot under den licens som anges (CC BY 4.0 eller CC0). Skicka inga uppgifter om verkliga personer, ärenden eller interna förhållanden som inte är offentliga.

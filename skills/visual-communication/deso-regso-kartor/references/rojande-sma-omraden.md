# Röjanderisk i små områden

DeSO är små – i de flesta fall 700–3 000 invånare – och en delpopulation i ett DeSO (barn i en årskull, personer med hemtjänst, elever med ett visst betyg) kan bestå av en handfull personer. En karta är en tabell med geografi: samma regler gäller.

## När värden ska undertryckas

| Underlag | Bedömning |
|---|---|
| SCB:s publicerade tabeller per DeSO/RegSO | Redan skyddade av SCB (sekretessmarkering ".." eller, från referensår 2025, slumpmässigt brus med CKM). Visa ".." som skyddat, aldrig som noll. Ingen ytterligare undertryckning behövs, men skriv en CKM-not. |
| Kommunens egna verksamhetsdata aggregerade till område | Pröva mot organisationens röjanderegel innan kartan sprids, även internt om mottagarkretsen är bred. |
| Känsliga uppgifter (socialtjänst, hälsa, ekonomiskt bistånd, skolresultat för få elever) | Börja på RegSO-nivå eller med flera år sammanslagna; DeSO bara om regeln klaras med marginal. |
| Andelar nära 0 eller 100 procent i små grupper | Gruppröjande: "alla i området har insatsen". Pröva även resten (nämnare − täljare). |

Tröskelvärdet är ett **policyval**, inte en naturkonstant. Fråga efter organisationens regel. Saknas den: hänvisa till `rojanderiskbedomning`, föreslå en regel med motivering och märk den som förslag.

## Regeln i specifikationen

```json
"bas": {"0380C1010": 412, "0380C1020": 38},
"taljare": {"0380C1010": 61, "0380C1020": 3},
"rojandeskydd": {"min_bas": 50, "min_antal": 5,
                 "beskrivning": "kommunens regel: minst 50 i nämnaren och minst 5 i täljare och rest",
                 "total_publiceras": true},
"egna_data": true
```

`scripts/deso_karta.py` undertrycker då områden där

- nämnaren (`bas`) är mindre än `min_bas`,
- täljaren är mindre än `min_antal`, eller
- nämnaren minus täljaren är mindre än `min_antal` (nästan alla har egenskapen).

Undertryckta områden ritas skrafferade med posten "Undertryckt (röjanderegel)" och räknas i teckenförklaringen. Med `egna_data: true` men utan regel varnar granskningen.

## Differensröjande

Om kommunens total publiceras och bara ett område är undertryckt kan värdet räknas fram som total minus övriga. Skriptet varnar i det läget. Åtgärder: undertryck ytterligare ett område (sekundär undertryckning), slå ihop med grannområdet (RegSO) eller publicera inte totalen. Samma risk finns mellan DeSO och RegSO (RegSO = summan av sina DeSO) och mellan år.

## Dokumentera

Skriv i metodnoten vilken regel som använts, hur många områden som undertrycktes, och vem som godkände regeln. En fullständig röjandekontroll inför publicering görs med `rojanderiskbedomning`.

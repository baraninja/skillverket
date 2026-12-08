# Metodik för kostnadsnyttoanalys

## Innehåll
1. Metodval: CBA, kostnadseffektivitet, MCA
2. Identifiera effekter
3. Diskontering och beslutsmått
4. Känslighets- och osäkerhetsanalys
5. Fördelningsanalys
6. Multikriterieanalys
7. Vanliga fel

## 1. Metodval

| Metod | Fråga | Resultat | Styrka | Svaghet |
|---|---|---|---|---|
| Kostnadsnyttoanalys (CBA) | Är nyttan större än kostnaden för samhället? | Nettonuvärde (NNV), nyttokostnadskvot (NNK) | Jämför olika slags effekter i samma enhet | Kräver värdering i kronor; känsligt för kalkylvärden |
| Kostnadseffektivitetsanalys (CEA) | Vilket alternativ når målet billigast? | Kronor per effektenhet (t.ex. per undvikt fall) | Ingen värdering av nyttan behövs | Svarar inte på om målet är värt kostnaden; fungerar för ett huvudutfall |
| Multikriterieanalys (MCA) | Vilket alternativ presterar bäst på flera mål? | Viktad poäng eller rangordning | Hanterar icke-prissatta mål öppet | Vikter är värderingar; risk för skenbar objektivitet |

Kombinationer är vanliga: CBA för prissatta effekter plus kvalitativ redovisning eller MCA för resten.

## 2. Identifiera effekter

Effektmatris per alternativ (skillnad mot nollalternativet):

| Effekt | Berörd aktör | När | Kvantifierbar? | Prissättbar? | Källa |
|---|---|---|---|---|---|
| Investeringskostnad | Kommunen | År 0–1 | Ja | Ja | Kalkyl |
| Driftkostnad | Kommunen | År 1–n | Ja | Ja | Budget |
| Minskade vårdkostnader | Regionen | År 2–n | Ja | Ja (osäkert) | Studie X |
| Ökad livskvalitet | Invånare | År 1–n | Delvis (QALY) | Omdiskuterat | – |

Kontrollfrågor:
- **Transfereringar:** avgifter, bidrag och skatter flyttar pengar mellan aktörer – nettoeffekt noll för samhället (men fördelningseffekt).
- **Dubbelräkning:** samma nytta får bara räknas en gång (t.ex. inte både restidsvinst och ökat markvärde av samma åtgärd).
- **Undanträngning och additionalitet:** hade effekten uppstått ändå? Tränger insatsen undan annan verksamhet?
- **Restvärde:** värdet av tillgångar efter kalkylperiodens slut.
- **Finansieringskostnad:** vissa vägledningar lägger på en skattefaktor för offentligt finansierade utgifter – följ den vägledning du använder och ange det.
- **Sjunkna kostnader** (redan gjorda och oåterkalleliga) ingår inte.

## 3. Diskontering och beslutsmått

Nuvärde av ett belopp *B* år *t* med real diskonteringsränta *r*:

```text
NV = B / (1 + r)^t
```

Nettonuvärde:

```text
NNV = Σ_t (Nytta_t − Kostnad_t) / (1 + r)^t
```

Nettonuvärdeskvot (en av flera definitioner – ange vilken):

```text
NNK = NNV / Nuvärde av investeringskostnaden (eller av offentliga medel)
```

- Räkna i **fasta priser** och använd **real** ränta. Blanda inte nominella belopp med real ränta.
- Hämta diskonteringsränta och kalkylperiod ur den vägledning som gäller (ASEK för transport; Green Book anger en fallande social diskonteringsränta för långa perioder och uppdaterade diskonteringen 2026). Kalkylräntan har stor betydelse för långsiktiga åtgärder – visa resultat för minst två räntor.
- Annuitet (för att jämföra alternativ med olika livslängd): `Annuitet = NV × r / (1 − (1 + r)^−n)`.

**Räkneexempel (syntetiskt):** investering 1 000 år 0, nytta 150 per år år 1–10, r = 3,5 %. Nuvärdesfaktor för 10 år ≈ 8,32 → nuvärde av nyttan ≈ 1 250. NNV ≈ +250, NNK ≈ 0,25. Med r = 5 % blir faktorn ≈ 7,72, nyttan ≈ 1 160 och NNV ≈ +160. *Siffrorna är avrundade och endast illustrativa.*

## 4. Känslighets- och osäkerhetsanalys

1. **Envägs känslighet:** ändra ett antagande i taget (t.ex. ±20–50 %) och visa effekten på NNV (tornadodiagram).
2. **Brytpunkt (switching value):** hur mycket måste ett antagande ändras för att NNV ska bli noll?
3. **Scenarier:** kombinera antaganden till pessimistiskt, bas och optimistiskt.
4. **Optimismbias:** pröva kostnadspåslag och förseningar av nyttor; investeringskostnader underskattas systematiskt i stora projekt.
5. **Monte Carlo-simulering** bara med kodexekvering och motiverade fördelningar – annars inte.

## 5. Fördelningsanalys

Redovisa nyttor och kostnader per grupp: kommun/region/stat/invånare/företag; socioekonomiska grupper; kvinnor och män; barn; geografiska områden. Vissa vägledningar (t.ex. Green Book) diskuterar fördelningsvikter – använd dem bara om beställaren uttryckligen valt det, och redovisa resultat både med och utan vikter.

## 6. Multikriterieanalys

1. Definiera mål och kriterier (oberoende, mätbara, inga dubbletter).
2. Bedöm varje alternativ per kriterium på en tydlig skala med motivering.
3. Sätt vikter öppet tillsammans med beslutsfattare – och redovisa vem som satt dem.
4. Gör känslighetsanalys på vikterna: ändras rangordningen?
5. Redovisa resultat per kriterium, inte bara totalpoäng.

## 7. Vanliga fel

- Inget eller orimligt nollalternativ.
- Transfereringar räknade som nyttor (t.ex. statsbidrag som "nytta" för samhället).
- Bruttonyttor utan avdrag för det som hade hänt ändå.
- Kalkylvärden från gamla versioner eller andra länder utan justering.
- Nominella belopp diskonterade med real ränta.
- Icke-prissatta effekter som försvinner ur slutsatsen.
- Resultat med fler värdesiffror än underlaget bär.

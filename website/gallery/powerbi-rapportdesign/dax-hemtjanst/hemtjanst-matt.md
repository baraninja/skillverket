# Hemtjänstuppföljning – måttbibliotek (Exempelkommun)

> Fiktivt exempel (Exempelkommun). Tabell- och kolumnnamn, mål och toleranser är påhittade för demonstration.

Mått för månadsuppföljning av hemtjänst: volymer, andel utförd tid, kontinuitet, förändring mot föregående år, rullande 12 månader, jämförelse med riket och status mot mål. Modellen är ett stjärnschema med faktatabellerna Hemtjänst, Kontinuitet och Brukarundersökning och dimensionerna Datum, Enhet, Område och Mål.

Måtten ligger i tabellen `Mått`. Datumtabell: `Datum`.

| Mått | Mönster | Beskrivning | Format | Riktning | Källa/kommentar |
|---|---|---|---|---|---|
| Beviljad tid (h) | summa | Summa beviljade timmar hemtjänst i vald period. | `#,0` | Ingen riktning |  |
| Utförd tid (h) | summa | Summa utförda timmar hemtjänst i vald period. | `#,0` | Ingen riktning |  |
| Antal brukare | antal_unika | Antal unika brukare med utförd tid. Brukarnyckeln är pseudonymiserad i källsystemet. | `#,0` | Ingen riktning |  |
| Andel utförd tid | andel | Utförda timmar i förhållande till beviljade timmar (kvot av summor). | `0.0 %` | Högt är bra |  |
| Personalkontinuitet | medel | Genomsnittligt antal personal som en brukare möter under 14 dagar. | `0.0` | Lågt är bra |  |
| Utförd tid (h), föregående år | foregaende_ar | Samma period föregående år | `#,0` | Ingen riktning |  |
| Utförd tid, förändring mot fg år (%) | forandring_procent | Relativ förändring av utförda timmar mot samma period föregående år. Tom om något av åren saknar värde. | `+0.0 %;-0.0 %;0.0 %` | Ingen riktning |  |
| Andel utförd tid, förändring (procentenheter) | forandring | Skillnad i andel utförd tid mot samma period föregående år, i procentenheter (multiplicerad med 100). | `+0.0;-0.0;0.0` | Ingen riktning |  |
| Utförd tid (h), rullande 12 mån | rullande_12 | Utförda timmar de senaste 12 månaderna till och med periodens sista datum. | `#,0` | Ingen riktning |  |
| Andel utförd tid, rullande 12 mån | rullande_12_kvot | Andel utförd tid beräknad på summor för de senaste 12 månaderna – jämnar ut säsongsvariation. | `0.0 %` | Högt är bra |  |
| Utförd tid (h), hittills i år | ackumulerat_ar | Ackumulerat hittills i år | `#,0` | Ingen riktning |  |
| Nöjdhet | medel | Andel brukare som är nöjda med hemtjänsten i stort, ur den nationella brukarundersökningen (ett värde per område och år). | `0 %` | Högt är bra |  |
| Nöjdhet, riket | jamforelse | Nöjdhet för riket oavsett vilket område som är valt i rapporten. | `0 %` | Ingen riktning |  |
| Nöjdhet, skillnad mot riket | skillnad | Skillnad i procentenheter mellan valt område och riket (multiplicerad med 100). | `+0;-0;0` | Högt är bra |  |
| Mål andel utförd tid | mal | Målvärde | `0 %` | Ingen riktning | Nämndens verksamhetsplan (fiktiv) – målvärdet läses från tabellen Mål. |
| Andel utförd tid, avvikelse mot mål (procentenheter) | skillnad | Avvikelse från målet i procentenheter (multiplicerad med 100). | `+0.0;-0.0;0.0` | Ingen riktning |  |
| Status andel utförd tid | status | Returnerar temafärgens namn good, neutral eller bad för villkorsstyrd formatering (Fältvärde). Tom när värde eller mål saknas. | `` | Högt är bra | Fiktiv tolerans på 2 procentenheter för exemplet – ska beslutas av verksamheten. |
| Statustext andel utförd tid | statustext | Status som symbol och ord, så att status inte bara visas med färg. | `` | Ingen riktning |  |
| Alt-text andel utförd tid | alttext | Dynamisk alt-text för nyckeltalskortet (villkorsstyrd alt-text). Högst 250 tecken. | `` | Ingen riktning |  |

## Definitioner

### Beviljad tid (h)

Summa beviljade timmar hemtjänst i vald period.

```dax
Beviljad tid (h) = SUM ( 'Hemtjänst'[Beviljade timmar] )
```

### Utförd tid (h)

Summa utförda timmar hemtjänst i vald period.

```dax
Utförd tid (h) = SUM ( 'Hemtjänst'[Utförda timmar] )
```

### Antal brukare

Antal unika brukare med utförd tid. Brukarnyckeln är pseudonymiserad i källsystemet.

```dax
Antal brukare = DISTINCTCOUNT ( 'Hemtjänst'[Brukarnyckel] )
```

### Andel utförd tid

Utförda timmar i förhållande till beviljade timmar (kvot av summor).

```dax
Andel utförd tid = DIVIDE ( [Utförd tid (h)], [Beviljad tid (h)] )
```

### Personalkontinuitet

Genomsnittligt antal personal som en brukare möter under 14 dagar.

```dax
Personalkontinuitet = AVERAGE ( 'Kontinuitet'[Antal personal 14 dagar] )
```

### Utförd tid (h), föregående år

Samma period föregående år

```dax
Utförd tid (h), föregående år = CALCULATE ( [Utförd tid (h)], SAMEPERIODLASTYEAR ( 'Datum'[Datum] ) )
```

### Utförd tid, förändring mot fg år (%)

Relativ förändring av utförda timmar mot samma period föregående år. Tom om något av åren saknar värde.

```dax
Utförd tid, förändring mot fg år (%) =
        VAR Nu = [Utförd tid (h)]
        VAR Fore = CALCULATE ( [Utförd tid (h)], SAMEPERIODLASTYEAR ( 'Datum'[Datum] ) )
        RETURN
            IF ( NOT ISBLANK ( Nu ) && NOT ISBLANK ( Fore ), DIVIDE ( Nu - Fore, Fore ) )
```

### Andel utförd tid, förändring (procentenheter)

Skillnad i andel utförd tid mot samma period föregående år, i procentenheter (multiplicerad med 100).

```dax
Andel utförd tid, förändring (procentenheter) =
        VAR Nu = [Andel utförd tid]
        VAR Fore = CALCULATE ( [Andel utförd tid], SAMEPERIODLASTYEAR ( 'Datum'[Datum] ) )
        RETURN
            IF ( NOT ISBLANK ( Nu ) && NOT ISBLANK ( Fore ), ( Nu - Fore ) * 100 )
```

### Utförd tid (h), rullande 12 mån

Utförda timmar de senaste 12 månaderna till och med periodens sista datum.

```dax
Utförd tid (h), rullande 12 mån =
        CALCULATE (
            [Utförd tid (h)],
            DATESINPERIOD ( 'Datum'[Datum], MAX ( 'Datum'[Datum] ), -12, MONTH )
        )
```

### Andel utförd tid, rullande 12 mån

Andel utförd tid beräknad på summor för de senaste 12 månaderna – jämnar ut säsongsvariation.

```dax
Andel utförd tid, rullande 12 mån =
        VAR Period = DATESINPERIOD ( 'Datum'[Datum], MAX ( 'Datum'[Datum] ), -12, MONTH )
        RETURN
            DIVIDE (
                CALCULATE ( [Utförd tid (h)], Period ),
                CALCULATE ( [Beviljad tid (h)], Period )
            )
```

### Utförd tid (h), hittills i år

Ackumulerat hittills i år

```dax
Utförd tid (h), hittills i år = CALCULATE ( [Utförd tid (h)], DATESYTD ( 'Datum'[Datum] ) )
```

### Nöjdhet

Andel brukare som är nöjda med hemtjänsten i stort, ur den nationella brukarundersökningen (ett värde per område och år).

```dax
Nöjdhet = AVERAGE ( 'Brukarundersökning'[Andel nöjda] )
```

### Nöjdhet, riket

Nöjdhet för riket oavsett vilket område som är valt i rapporten.

```dax
Nöjdhet, riket =
        CALCULATE (
            [Nöjdhet],
            REMOVEFILTERS ( 'Område' ),
            'Område'[Områdeskod] = "0000"
        )
```

### Nöjdhet, skillnad mot riket

Skillnad i procentenheter mellan valt område och riket (multiplicerad med 100).

```dax
Nöjdhet, skillnad mot riket =
        VAR A = [Nöjdhet]
        VAR B = [Nöjdhet, riket]
        RETURN
            IF ( NOT ISBLANK ( A ) && NOT ISBLANK ( B ), ( A - B ) * 100 )
```

### Mål andel utförd tid

Målvärde

```dax
Mål andel utförd tid = MAX ( 'Mål'[Målvärde andel utförd tid] )
```

### Andel utförd tid, avvikelse mot mål (procentenheter)

Avvikelse från målet i procentenheter (multiplicerad med 100).

```dax
Andel utförd tid, avvikelse mot mål (procentenheter) =
        VAR A = [Andel utförd tid]
        VAR B = [Mål andel utförd tid]
        RETURN
            IF ( NOT ISBLANK ( A ) && NOT ISBLANK ( B ), ( A - B ) * 100 )
```

### Status andel utförd tid

Returnerar temafärgens namn good, neutral eller bad för villkorsstyrd formatering (Fältvärde). Tom när värde eller mål saknas.

```dax
Status andel utförd tid =
        VAR Varde = [Andel utförd tid]
        VAR Mal = [Mål andel utförd tid]
        RETURN
            SWITCH (
                TRUE (),
                ISBLANK ( Varde ) || ISBLANK ( Mal ), BLANK (),
                Varde >= Mal, "good",
                ABS ( Varde - Mal ) <= 0.02, "neutral",
                "bad"
            )
```

### Statustext andel utförd tid

Status som symbol och ord, så att status inte bara visas med färg.

```dax
Statustext andel utförd tid =
        SWITCH (
            [Status andel utförd tid],
            "good", "▲ Bättre än målet",
            "neutral", "● Nära målet",
            "bad", "▼ Sämre än målet",
            "Uppgift saknas"
        )
```

### Alt-text andel utförd tid

Dynamisk alt-text för nyckeltalskortet (villkorsstyrd alt-text). Högst 250 tecken.

```dax
Alt-text andel utförd tid =
        "Andel utförd tid är "
            & IF ( ISBLANK ( [Andel utförd tid] ), "uppgift saknas", FORMAT ( [Andel utförd tid], "0.0 %", "sv-SE" ) )
            & " mot målet "
            & IF ( ISBLANK ( [Mål andel utförd tid] ), "uppgift saknas", FORMAT ( [Mål andel utförd tid], "0 %", "sv-SE" ) )
            & ". Rullande tolv månader: "
            & IF ( ISBLANK ( [Andel utförd tid, rullande 12 mån] ), "uppgift saknas", FORMAT ( [Andel utförd tid, rullande 12 mån], "0.0 %", "sv-SE" ) )
            & "."
```

## Att kontrollera

- Att tabell- och kolumnnamn stämmer med modellen och att datumtabellen är markerad som datumtabell.
- Att mål och toleranser är beslutade och har angiven källa.
- Att kvoter (andelar) räknas som kvot av summor, inte medel av kvoter.
- Att saknade värden blir tomma (BLANK) och inte noll.
- Att små tal skyddas enligt organisationens regler för röjandekontroll innan rapporten publiceras.

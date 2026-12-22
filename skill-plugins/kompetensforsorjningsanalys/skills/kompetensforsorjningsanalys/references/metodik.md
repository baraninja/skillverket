# Metodik för kompetensförsörjningsanalys

## 1. Nyckeltal och definitioner

Bestäm definitionerna innan du räknar – och använd samma definitioner som tidigare år så att tidsserien håller.

| Nyckeltal | Definition (rekommenderad) | Fallgrop |
|---|---|---|
| Antal anställda | Personer med anställning ett visst datum (t.ex. 1 november, som i SKR:s personalstatistik) | Blanda inte med årsarbetare |
| Årsarbetare | Summa sysselsättningsgrad (eller arbetad tid / heltidsmått) | Frånvaro räknas olika i olika system |
| Personalomsättning (extern) | Antal tillsvidareanställda som lämnat organisationen under året / genomsnittligt antal tillsvidareanställda | Ta inte med interna byten eller pensionsavgångar om de redovisas separat; ange vilket |
| Pensionsavgångar | Antal som avslutat anställning med pension under året | Ålder ≠ avgång |
| Andel heltid | Andel tillsvidareanställda med 100 % sysselsättningsgrad | Skilj avtalad och faktisk tid |
| Vakanstid/rekryteringstid | Dagar från annonsering till tillträde | Liten mängd data – redovisa median |
| Andel behöriga/legitimerade | T.ex. lärare med legitimation, undersköterskor med yrkestitel | Kräver uppgift om behörighet |

## 2. Projicera utbudet

Enkel kohortmodell per yrkesgrupp och år *t*:

```text
Utbud(t+1) = Utbud(t) − Pensionsavgångar(t) − Övriga avgångar(t)
Pensionsavgångar(t) ≈ Σ över åldersår a: Antal(a, t) × p(a)
Övriga avgångar(t) ≈ (Utbud(t) − Pensionsavgångar(t)) × omsättningsgrad
```

- *p(a)* är sannolikheten att gå i pension vid ålder *a*. Skatta från organisationens egna avgångar de senaste 3–5 åren om de finns, annars använd scenarier (t.ex. låg: medelavgång 66 år; bas: 65; hög: 64). Ange alltid att det är antaganden.
- Åldra kohorten ett år per år.
- Redovisa resultatet som intervall mellan scenarierna, avrundat (t.ex. till närmaste 5 eller 10 personer).

Utan kodexekvering: visa formeln och räkna ett överskådligt exempel för hand, eller ge en kalkylbladsstruktur.

## 3. Projicera behovet

```text
Behov(t) = Behov(bas) × (Målgrupp(t) / Målgrupp(bas)) × Effekt av förändrade arbetssätt × Effekt av förändrad ambitionsnivå
```

- Målgrupp: t.ex. antal 80+ för hemtjänst, antal barn 1–5 år för förskola.
- Personaltäthet hålls konstant i grundscenariot ("allt annat lika") – säg det.
- Effekter av digitalisering eller nya arbetssätt anges som separata antaganden med källa eller tydlig märkning som egen bedömning.

## 4. Gapanalys

| Typ av gap | Exempel | Hur det mäts |
|---|---|---|
| Kvantitativt | 40–60 färre undersköterskor än behovet 2030 | Behov − utbud per år |
| Kvalitativt | Ökat behov av demensvårdskompetens, digital kompetens | Kompetensprofiler, chefsbedömning (aggregerad) |
| Strukturellt | Hög andel deltid, ojämn åldersfördelning | Nyckeltal |
| Geografiskt | Svårt att rekrytera till ytterområden | Vakanstid per område (om tillräckligt stora grupper) |

Bedöm sedan rekryteringsläget utanför organisationen: Arbetsförmedlingens yrkesbarometer (jobbmöjligheter och rekryteringssituation nu och om fem år), regionala kompetensprognoser och utbildningsplatser.

## 5. Strategier – koppla till orsaker

| Orsak till gap | Strategier som brukar passa |
|---|---|
| Många pensionsavgångar | Förlängt arbetsliv, kunskapsöverföring, mentorskap, planerad generationsväxling |
| Hög omsättning tidigt i anställningen | Introduktion, chefsstöd, arbetsmiljö, schemaläggning |
| Deltid och delade turer | Heltidsarbete som norm, schemautveckling |
| Bristyrke på arbetsmarknaden | Bredda rekryteringen, validering, kombinationstjänster, egen utbildning (t.ex. vård- och omsorgscollege), uppgiftsväxling |
| Ändrat kompetensbehov | Kompetensutveckling, omställning, nya yrkesroller |
| Minskande behov | Naturliga avgångar, omplacering, omställning – kräver arbetsrättslig hantering |

Varje strategi ska ha ett uppföljningsmått kopplat till gapet (t.ex. andel heltid, avgångar första året, genomsnittlig avgångsålder).

## 6. Scenarier

Välj de två mest osäkra och mest betydelsefulla drivkrafterna och bygg ett 2×2-schema, eller använd låg–bas–hög. Redovisa vad som måste vara sant för varje scenario och vilka tidiga signaler som visar åt vilket håll det går. Undvik sannolikheter med decimaler.

## 7. Små tal

Redovisa inte grupper med färre än 5–10 personer i tabeller som sprids (risk för röjande). Slå ihop åldersintervall eller yrkesgrupper. Uppgifter om enskildas pensionsplaner eller hälsa hör inte hemma i analysen.

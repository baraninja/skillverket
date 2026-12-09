## Vad ändras?

## Typ av ändring
- [ ] Ny skill
- [ ] Ändrad metodik i befintlig skill
- [ ] Språk, struktur eller rättelser
- [ ] Testfall
- [ ] Källor
- [ ] Verktyg, export eller webbplats
- [ ] Dokumentation eller styrning

## Kontroller
- [ ] `python -m tooling.skillverket validate` utan fel
- [ ] `python -m tooling.skillverket build` körd och genererade filer incheckade
- [ ] Versionen höjd och `changelog` uppdaterad för ändrade skills
- [ ] Inga personuppgifter, hemligheter eller sekretessbelagda uppgifter
- [ ] Alla commits är signerade enligt DCO (`git commit -s`)
- [ ] Nya kodfiler har SPDX-huvudet `Apache-2.0`
- [ ] Externt material: licensen granskad och `upstream` ifyllt
- [ ] Källor: nya källor i `sources/` med verifieringsstatus

## Granskning som behövs
- [ ] Metodgranskning
- [ ] Säkerhetsgranskning (scripts, externa beroenden, hög risk)
- [ ] Licensgranskning

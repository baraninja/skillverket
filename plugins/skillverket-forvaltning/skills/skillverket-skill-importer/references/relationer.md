# Upstream-relationer

| Relation | Betyder | Får text kopieras? | Krav |
|---|---|---|---|
| `adapted` | Text, struktur eller filer har bearbetats in | Ja, om licensen tillåter (MIT, Apache-2.0, BSD, CC BY 4.0, CC0) | Licens ≠ NOASSERTION/none (valideringen stoppar), märkning av ändrade filer, NOTICE vid Apache, attribution genereras vid build |
| `inspiration` | Idé, upplägg eller arbetsgång har inspirerat egen text | Nej | Ange i `upstream` för spårbarhet; skriv självständigt |
| `method-reference` | Metodval eller kvalitetskriterier har jämförts | Nej | Som ovan |
| `technical-reference` | Format, plattformsfält eller verktyg har studerats | Nej (korta tekniska fakta är inte skyddade) | Som ovan |

## Licenser i korthet (se `docs/licensmodell.md`)
- **Kan bearbetas in:** MIT, Apache-2.0, BSD, CC BY 4.0, CC0 – med attribution.
- **Kan inte bearbetas in i CC BY 4.0-skills:** CC BY-SA, GPL/AGPL (copyleft) – skillens licens skulle behöva ändras, vilket är ett förvaltningsbeslut.
- **Kan inte användas alls som text:** CC BY-NC, ingen licens, okänd licens.

## Gränsfall
- Licens på repo men annan licens i skillmappen: skillmappens licens gäller för skillen.
- Licens tillagd efter den commit du läste: använd en commit där licensen finns, och pinna den.
- Upstream byter licens senare: tidigare commit behåller sin licens; `watch` flaggar ändringen.

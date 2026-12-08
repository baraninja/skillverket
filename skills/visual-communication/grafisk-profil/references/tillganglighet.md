# Tillgänglighet i en grafisk profil

En grafisk profil som inte klarar tillgänglighetskraven ger otillgängligt material varje gång den används. Därför kontrolleras profilen innan mallar exporteras. Lagen om tillgänglighet till digital offentlig service (DOS-lagen) hänvisar till EN 301 549, som i sin tur bygger på WCAG.

## Kontrast (WCAG 2.2)

| Krav | Gräns | Gäller |
|---|---|---|
| 1.4.3 Kontrast (minimum), nivå AA | 4,5:1 | Brödtext och små etiketter |
| 1.4.3, stor text | 3:1 | Text från 18 punkter, eller 14 punkter i fetstil |
| 1.4.11 Kontrast för icke-text, nivå AA | 3:1 | Diagramobjekt, ikoner, ramar, fokusmarkeringar |
| 1.4.6 Förstärkt kontrast, nivå AAA | 7:1 | Rekommenderas för långa texter |

Kontrasten räknas på relativ luminans: (L1 + 0,05) / (L2 + 0,05), där L1 är den ljusare färgen. Skriptet räknar alla färger mot bakgrunden och redovisar resultatet i en tabell.

**Vanliga problem i kommunala profiler**
- **Gul, orange eller ljusgrön accentfärg** klarar sällan 3:1 mot vitt. Använd den på mörk bakgrund, som yta bakom mörk text eller med en mörk kontur. Lägg till en mörkare nyans för text.
- **Mellangrå för dämpad text** (#999999 och ljusare) klarar inte 4,5:1. #595959 eller mörkare klarar det mot vitt.
- **Vit text på en mellanmörk primärfärg** klarar ofta bara 3:1. Kontrollera `--color-on-primary`.

## Färgseende

Ungefär var tolfte man och var tvåhundrade kvinna har nedsatt färgseende, oftast för rött och grönt (deuteranopi och protanopi). Skriptet simulerar dessa och varnar när två färger i paletten blir svåra att skilja åt.

- Rött och grönt som motsatspar (dåligt och bra) fungerar inte. Använd blått och orange, eller lägg till symboler och text.
- Färg får aldrig vara enda bäraren av information. Diagram behöver direkta etiketter, mönster eller olika linjetyper.
- Okabe och Itos palett (Color Universal Design) är ett beprövat alternativ när profilen saknar en tillgänglig diagrampalett.

## Palett för diagram

- **4–8 färger.** Fler kategorier går inte att skilja åt med färg. Gruppera hellre eller använd små multiplar.
- Ordningen spelar roll. De två första färgerna används oftast och ska ha bäst kontrast och skillnad.
- En gråton för sammanhangsserier (`charts.context_series`) gör att markeringar syns.
- Sekventiella skalor går från ljust till mörkt i en nyans. Divergerande skalor har en neutral mitt.

## Typsnitt

- Välj typsnitt som finns hos mottagarna, eller ange reservtypsnitt. Ett typsnitt som saknas byts ut tyst och kan ändra radbrytningar.
- Brödtext i Office minst 10,5 punkter i dokument och 18 punkter i presentationer.
- Undvik tunna vikter (Light, Thin) i brödtext och text i versaler i längre stycken.

## Föreslå justeringar

När profilen inte klarar kraven:
1. Redovisa problemet med siffror, till exempel: "Accentfärgen #E3A72F har 2,14:1 mot vitt och räcker inte för diagramobjekt (3:1)."
2. Föreslå den minsta ändringen: en mörkare nyans för text, en annan användning (som yta i stället för text), en kontur, eller att färgen flyttas längre bak i paletten.
3. Märk förslaget som förslag och låt profilägaren besluta. Ändra inte organisationens färger utan att säga det.
4. Föreslå att det beslutade förs in i profilens `do` och `dont`, till exempel "Använd inte accentfärgen för text på vit bakgrund".

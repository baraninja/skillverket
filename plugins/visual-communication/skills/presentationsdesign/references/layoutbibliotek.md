# Layoutbibliotek

Välj layout efter vad bilden ska göra. Namnen motsvarar `layout` i specifikationen (`references/specifikation.md`).

| Bilden ska … | Layout | Kommentar |
|---|---|---|
| Öppna | `titel` | Rubriken kan vara huvudbudskapet. Datum och avsändare. |
| Visa vägen | `agenda` | 3–5 punkter, länkade till avsnittsbilderna. Hoppa över under 8 bilder. |
| Byta avsnitt | `avsnitt` | Stort nummer och kort ingress; länk tillbaka till dagordningen. |
| Förklara några punkter | `punkter` | Högst 6 punkter, en nivå. Valfri slutsats i sidopanel. |
| Få ett tal att landa | `stort-tal` | Ett tal, en etikett, kontext. Kraftfullt i keynotes. |
| Ge en överblick i tal | `nyckeltal` | 2–4 kort med värde, etikett och förändring. |
| Ställa alternativ mot varandra | `jamforelse` | Två kolumner + slutsats. Före/efter, alternativ A/B. |
| Visa förlopp i tid | `tidslinje` | 3–6 hållpunkter. |
| Visa ett arbetssätt | `process` | 3–5 steg som pilar. |
| Låta någon annan tala | `citat` | Kort citat, källa och sammanhang. Bara verkliga citat. |
| Visa en bild med förklaring | `bild-text` | Bilden beskärs till rutan; alt-text krävs. |
| Belägga med data | `diagram` | Budskapsrubrik + inbyggt diagram + slutsats + källa. |
| Visa exakta värden | `tabell` | Högst cirka 6 × 6. Annars: diagram eller bilaga. |
| Visa teman eller principer | `kort` | 2–4 kort med ikon, rubrik och text. |
| Sammanfatta | `sammanfattning` | 2–4 numrerade budskap – gärna samma som avsnitten. |
| Begära beslut | `beslut` | Att-satserna ordagrant från tjänsteskrivelsen. |
| Avsluta | `avslutning` | Budskap eller uppmaning + kontakt. |

## Grid och mått (16:9, 13,33 × 7,5 tum)

- Marginal 0,6–0,9 tum beroende på uttryck, 12 kolumner med mellanrum 0,2–0,3 tum.
- Rubrikzon överst (cirka 1,0–1,75 tum från kanten), innehållszon därunder, sidfotszon de sista 0,5 tum (källa vänster, sidfot mitten/höger, bildnummer längst till höger).
- Linjera allt mot gridet – samma vänsterkant för rubrik, text och diagram.
- Luft är en del av designen: hellre en bild till än en trång bild.

## Bildmönster för data

- **Ett diagram, en poäng:** markera den kategori eller serie rubriken handlar om; övriga i kontextfärg (`markera`).
- **Diagram + slutsats:** diagrammet till vänster (8 kolumner), slutsatsen till höger (4 kolumner).
- **Liggande staplar** för långa kategorinamn och rangordningar; **linje** för tid; **ring/cirkel** bara för andelar av en helhet med högst 5 delar.
- **Stort tal** i stället för ett diagram med en enda stapel.
- Tabeller bara när exakta värden ska läsas; högerjustera tal, svensk sifferformatering (mellanslag som tusentalsavgränsare, decimalkomma).

## Bildmönster för jämförelse och process

- Före/efter, nuläge/förslag och alternativ: `jamforelse` med slutsatsrad.
- Fler än två alternativ: `tabell` med alternativen som kolumner och bedömningskriterier som rader.
- Arbetssätt eller beslutsgång: `process`. Tidsplan: `tidslinje`.

## Ikoner

Ikonerna byggs av PowerPoints former (redigerbara, skalbara, tar temafärgen). De är stöd för igenkänning, inte bärare av information – texten ska fungera utan ikonen. Lista: `python scripts/bygg_presentation.py --layouter`.

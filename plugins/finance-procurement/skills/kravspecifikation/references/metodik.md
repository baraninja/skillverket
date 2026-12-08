# Metodik för kravspecifikation

Innehåll: 1. Kravtyper · 2. Formulera krav · 3. Verifiering · 4. IT, säkerhet, dataskydd och AI · 5. Tilldelningskriterier

## 1. Kravtyper

| Typ | Exempel | Rättslig ram |
|---|---|---|
| Uteslutningsgrunder | Brott, obetalda skatter | 13 kap. LOU (obligatoriska och frivilliga) |
| Kvalificeringskrav | Omsättning, referensuppdrag, certifiering | 14 kap. LOU – ska vara proportionerliga och relaterade till kontraktet |
| Tekniska specifikationer (ska-krav) | "Systemet ska kunna…" | 9 kap. LOU |
| Tilldelningskriterier | Kvalitet i förhållande till pris | 16 kap. LOU |
| Särskilda kontraktsvillkor | Arbetsrättsliga villkor, rapportering, vite | 17 kap. LOU |

**Funktionskrav** beskriver vad som ska uppnås ("Brukaren ska kunna larma och få talkontakt inom 60 sekunder"). **Tekniska krav** beskriver hur ("Larmet ska använda protokoll X"). Funktionskrav ger konkurrens och innovation; tekniska krav ger förutsägbarhet och interoperabilitet. Kombinera vid behov (9 kap. 5 §).

## 2. Formulera krav

Regler (etablerad praxis):
1. **Ett krav – en sak.** Dela upp sammansatta krav.
2. **"Ska"** för obligatoriska krav. Undvik "bör", "i möjligaste mån", "god", "modern", "användarvänlig" i ska-krav – de går inte att verifiera.
3. **Mätbart:** ange nivå, enhet och mätmetod ("svarstid under 2 sekunder för 95 procent av anropen mätt per månad").
4. **Verifierbart i anbudet** och **uppföljningsbart under avtalet**.
5. **Neutralt:** inga varumärken, egna format eller leverantörsspecifika termer. Standarder följs av "eller likvärdig".
6. **Kopplat till behovet:** ange krav-id och behovs-id.
7. **Konsekvent terminologi:** definiera begrepp i början.

| Svagt | Bättre |
|---|---|
| Systemet ska vara användarvänligt. | Ska-krav: Användargränssnittet ska uppfylla tillämpliga krav i EN 301 549. Tilldelning: användbarhetstest med fem representativa användare enligt bifogat testscenario. |
| Leverantören ska ha god erfarenhet. | Leverantören ska ha genomfört minst två uppdrag av liknande art och omfattning under de senaste tre åren; redovisas med referenser enligt bilaga. |
| Ska vara kompatibelt med Microsoft Teams. | Ska kunna integreras med organisationens samarbetsplattform via dokumenterat öppet API; [plattform] anges som exempel, eller likvärdigt. (Motivera om hänvisningen är nödvändig.) |
| Hög säkerhet. | Ska uppfylla säkerhetskraven i bilaga X som utgår från informationsklassningen (konfidentialitet nivå 3). |

## 3. Verifiering

| Metod | Passar för | Observera |
|---|---|---|
| Egen försäkran/bekräftelse i anbudet | Enkla krav | Svag; kombinera med uppföljning och vite |
| Dokumentation (beskrivning, intyg, certifikat) | Processer, säkerhet | Godta likvärdiga bevis |
| Demonstration/test | Användbarhet, funktion | Lika villkor för alla, protokoll |
| Referenser | Erfarenhet | Tydliga frågor, samma för alla |
| Uppföljning under avtalet | Leveranskvalitet | Rapportering, revisionsrätt, nyckeltal |

## 4. IT, säkerhet, dataskydd och AI

### Informationssäkerhet
Utgå från klassningen av den information som ska behandlas. Krav kan avse åtkomstkontroll och stark autentisering, kryptering, loggning och spårbarhet, säkerhetskopiering och återställningstid, incidenthantering och rapportering, sårbarhetshantering, revisionsrätt och säkerhetsskydd (säkerhetsskyddsavtal vid säkerhetskänslig verksamhet enligt säkerhetsskyddslagen). Ställ inte högre krav än klassningen motiverar.

### Dataskydd
- **Roller:** om leverantören behandlar personuppgifter för myndighetens räkning är leverantören personuppgiftsbiträde → personuppgiftsbiträdesavtal med innehåll enligt artikel 28.3 GDPR (instruktioner, sekretess, säkerhet, underbiträden, bistånd, radering/återlämnande, revision).
- **Plats och tredjeland:** krav på var data behandlas och lagras, inklusive support och underbiträden. Överföring till tredjeland kräver stöd i kapitel V GDPR (adekvansbeslut, standardavtalsklausuler med kompletterande åtgärder m.m.). Bedömningen görs av personuppgiftsansvarig med stöd av dataskyddsombud.
- **Röjande och sekretess:** utlämnande till en tjänsteleverantör kan innebära röjande av sekretessbelagda uppgifter; 10 kap. 2 a § OSL kan ge stöd för teknisk bearbetning eller lagring under vissa förutsättningar. eSam har publicerat rättsliga uttalanden om molntjänster.
- **Konsekvensbedömning:** om behandlingen kan innebära hög risk ska en konsekvensbedömning (DPIA) göras – helst före kravställningen, så att åtgärderna blir krav.
- **Inbyggt dataskydd:** dataminimering, gallringsfunktioner, behörighetsstyrning, export för registerutdrag.

### AI-system
Klargör först rollerna enligt AI-förordningen (EU) 2024/1689 i dess ändrade lydelse:
- **Leverantör** (provider): den som utvecklar AI-systemet och släpper ut det på marknaden. Bär huvudansvaret för högrisksystem (riskhantering, data, dokumentation, CE-märkning, registrering).
- **Tillhandahållare** (deployer, i svensk språkversion "tillhandahållare"): den som använder AI-systemet under sitt ansvar – oftast den upphandlande myndigheten. Har egna skyldigheter, bl.a. att använda systemet enligt bruksanvisningen, mänsklig tillsyn, loggbevarande, information till berörda och – för offentliga organ och vissa högrisksystem – en konsekvensbedömning avseende grundläggande rättigheter (artikel 27).
- En tillhandahållare kan bli leverantör om den t.ex. väsentligt ändrar systemet eller sätter sitt namn på det (artikel 25).

Krav att överväga:
- Leverantören ska ange om systemet är ett högrisksystem eller ett AI-system med transparenskrav och lämna den dokumentation och bruksanvisning som tillhandahållaren behöver för att fullgöra sina skyldigheter.
- Information om tränings- och indata som rör myndighetens data: används myndighetens data för att träna leverantörens modeller? (Ofta ett ska-krav att det inte sker utan uttryckligt medgivande.)
- Loggning, spårbarhet och möjlighet till mänsklig tillsyn och överprövning.
- Kvalitetsmått (t.ex. felfrekvens på ett representativt testset som myndigheten tillhandahåller), testning före driftsättning och vid modellbyten.
- Transparens mot enskilda när de interagerar med AI.
- Ändringshantering vid byte av underliggande modell.

Datum: förbud och krav på AI-kunnighet gäller sedan 2025-02-02, regler om AI-modeller för allmänna ändamål sedan 2025-08-02. Efter AI-omnibusen (EU) 2026/1744 gäller högriskkraven för system i bilaga III från 2027-12-02 och för bilaga I från 2028-08-02. Avtal som löper över dessa datum bör ställa krav redan nu.

## 5. Tilldelningskriterier (kort)

Bör-krav ska kunna värderas på ett förutsägbart sätt: ange vad som ger mervärde, hur det poängsätts eller prissätts och på vilket underlag. Fördjupning: `anbudsutvardering`.

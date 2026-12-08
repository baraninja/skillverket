# Exempel: Digitalt trygghetslarm i Norrby kommun

*Syntetiskt exempel. Kommunen använder en fyrgradig skala (1–4).*

| Informationsmängd | K | R | T | Motivering (kortfattat) |
|---|---|---|---|---|
| Brukarregister (namn, adress, nyckelinformation, portkod) | 4 | 3 | 3 | K: portkod och nyckelinformation kan leda till inbrott hos sårbara personer; adressuppgifter kan omfattas av skyddade personuppgifter. R: fel adress fördröjer hjälp. T: behövs vid varje larm. |
| Larmhändelser och samtalsloggar | 3 | 4 | 4 | K: uppgifter om hälsa och personliga förhållanden (sekretess enligt 26 kap. 1 § OSL inom socialtjänsten). R: felaktig larmhändelse kan leda till att hjälp uteblir – fara för liv. T: avbrott på minuter kan få allvarliga följder. |
| Insatsplaner för hemtjänst | 3 | 3 | 3 | Personliga förhållanden; fel plan ger fel insats. |
| Teknisk driftstatistik (anonymiserad) | 1 | 2 | 2 | Ingen personinformation; behövs för uppföljning. |

**Aggregering:** brukarregister + larmloggar i samma system ger en samlad bild av sårbara personers vanor och frånvaro → systemet hanteras som K4/R4/T4.

**Skillnad mot sekretess:** att larmloggarna klassas K3 avgör inte vad som får lämnas ut vid en begäran – det prövas mot OSL i det enskilda fallet.

**Skyddsåtgärder (förslag):** stark autentisering och behörighet efter behov; kryptering; logguppföljning; redundant larmmottagning med avtalad återställningstid; krav om behandling inom EU/EES; reservrutin vid avbrott. Förs vidare till `kravspecifikation` och riskanalysen.

**Öppna frågor:** Omfattas kommunen av cybersäkerhetslagen för denna verksamhet och vilken nivåmodell har fastställts? Vem är informationsägare – äldreomsorgschef eller nämnd enligt delegation?

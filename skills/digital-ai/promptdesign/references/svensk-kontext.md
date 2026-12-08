# Svensk kontext för promptdesign

Kontrollerad 2026-12-08. Orientering, inte rättslig bedömning.

## Vad får skrivas i en prompt?

Det avgörs av organisationens beslut om den aktuella AI-tjänsten – inte av prompten. Utgångspunkter:

- **Personuppgifter:** dataskyddsförordningen gäller också för text i prompter. Använd platshållare och påhittade exempel. Känsliga personuppgifter (hälsa, etnicitet, religion m.fl.) och personnummer ska inte förekomma i allmänna AI-tjänster.
- **Sekretess:** att lämna sekretessbelagda uppgifter till en extern tjänst kräver stöd i offentlighets- och sekretesslagen (2009:400), t.ex. 10 kap. 2 a § om teknisk bearbetning eller lagring. Om det stödet finns för en viss tjänst avgör jurist och informationssäkerhet.
- **Informationsklassning:** många organisationer har en klassning som anger vilka uppgifter som får användas i vilka tjänster. Följ den.
- **Allmänna handlingar:** prompter, svar och chatthistorik kan bli allmänna handlingar. Skriv som om texten kan begäras ut.

## Riktlinjer och krav

- **Digg och IMY:** *Riktlinjer för generativ AI inom offentlig förvaltning* (januari 2025, icke bindande) tar upp bl.a. informationssäkerhet, dataskydd och kompetens. Digg och PTS slås samman till Digitaliseringsmyndigheten 2027-01-01 – adresser kan ändras.
- **IMY:** *GDPR vid användning av generativ AI* (februari 2025).
- **AI-kunnighet:** enligt artikel 4 i AI-förordningen, i lydelse efter ändringsförordningen (EU) 2026/1744, ska organisationer som använder AI-system vidta åtgärder för att främja AI-kunnighet hos personalen. Promptutbildning och promptmallar kan vara en del av detta.
- **Transparens:** assistenter som möter invånare ska tala om att de är AI (artikel 50). AI-genererad text som publiceras för att informera allmänheten om frågor av allmänt intresse ska märkas, om den inte har granskats och någon bär det redaktionella ansvaret.
- **Klarspråk:** språket i myndigheters verksamhet ska vara vårdat, enkelt och begripligt (11 § språklagen). Be AI:n om klarspråk – och granska resultatet (`klarsprak`).

## Leverantörernas promptguider (tekniska referenser)

Följande guider beskriver tekniker för respektive leverantörs modeller. De är användbara för fördjupning men är inte normerande och kan ändras utan förvarning. Lär ut principerna; undvik att bygga in leverantörsspecifika knep i mallar som ska fungera i flera tjänster.

| Leverantör | Dokument |
|---|---|
| Anthropic | Prompt engineering overview och Prompting best practices (platform.claude.com) |
| OpenAI | Prompt engineering (developers.openai.com) |
| Google | Prompt design strategies (aistudio.google.com) |
| Microsoft | Prompt engineering techniques (Microsoft Learn, Foundry) |

Adresserna kontrollerades 2026-12-08; flera hade flyttats under 2025–2026.

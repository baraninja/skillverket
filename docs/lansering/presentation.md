# Projektpresentation

## Svenska

**Skillverket är en öppen och leverantörsoberoende samling AI-färdigheter för offentlig sektor.** Här hittar du exempel, metodstöd och återanvändbara skills som kan inspirera, användas och vidareutvecklas i olika AI-miljöer.

AI-assistenter är bra på mycket, men de kan inte svensk förvaltning av sig själva. De vet inte hur en tjänsteskrivelse ska vara uppbyggd, vad som skiljer en intern kontrollplan från en riskanalys, eller att en karta över kommunens områden ska bygga på SCB:s gränser och inte på gissningar. Skillverket samlar sådan kunskap i *skills*: mappar med instruktioner, metodstöd, mallar, exempel och testfall som assistenten läser in när uppgiften kräver det.

Biblioteket omfattar i dag 92 verksamhetsskills – från forskningsöversikter, beslutsunderlag och datakvalitetsgranskning till klarspråk, upphandling, intern kontroll och visuell kommunikation med kartor, presentationer och infografik. Samma skill paketeras för Claude Code, Codex, Gemini CLI och Microsoft 365 Copilot.

Skillverket är öppet på riktigt: skills, källregister, testfall, kvalitetssystem och byggverktyg ligger öppet under CC BY 4.0 och Apache-2.0. Varje skill visar sin mognadsnivå. De flesta är ännu exempel – användbara, testade mot automatiska kontroller, men inte granskade av människa. Därför är sakkunniga i kommuner, regioner och myndigheter de viktigaste bidragsgivarna.

Skills är stöd för människor, inte beslut. Skillverket är ett självständigt initiativ och inte en produkt från SKR, någon myndighet eller AI-leverantör.

## English

**Skillverket is an open, vendor-independent collection of AI skills for the public sector.** It provides practical examples, reusable reference implementations and methodological guidance that can be used, adapted and extended across AI platforms.

AI assistants are capable, but they do not know public administration by themselves. Skillverket captures that knowledge in *skills* – folders of instructions, method guidance, templates, examples and test cases that an assistant loads when a task calls for them. The library currently holds 92 skills for Swedish municipalities, regions and agencies, covering research synthesis, decision memos, data quality, plain language, procurement, internal control and visual communication. Each skill is packaged for Claude Code, Codex, Gemini CLI and Microsoft 365 Copilot.

Content is in Swedish and grounded in Swedish law and practice, but the structure, quality system, build tooling and many methods are reusable anywhere. Everything is open under CC BY 4.0 (content) and Apache-2.0 (code). Every skill shows its maturity level; most are currently examples that have not yet been reviewed by human experts.

Skillverket is an independent initiative, not a government agency, and not a product of or endorsed by SKR, any agency or any AI vendor.

## Kort om Agent Skills

[Agent Skills](https://agentskills.io) är en öppen specifikation för att ge AI-agenter nya förmågor. En skill är en mapp med filen `SKILL.md` – ett namn, en beskrivning av när skillen ska användas och instruktioner – plus valfria referensfiler, mallar och skript. Agenten läser först bara namn och beskrivning, och läser in resten när en uppgift matchar (*progressive disclosure*). Det gör att många skills kan finnas tillgängliga utan att fylla assistentens arbetsminne.

Formatet stöds av bland annat Claude Code, OpenAI Codex, Gemini CLI och Microsoft 365 Copilot. Skillverket använder specifikationen som den är och lägger till en egen `metadata.yaml` för katalog, kvalitet och licens, som inte påverkar plattformarna.

## Utvalda skills

| Skill | Vad den gör | Varför den är intressant |
|---|---|---|
| Forskningsöversikt (`forskningsoversikt`) | Planerar och genomför narrativa, kartläggande och systematiska översikter med spårbar sökning | Referensexemplet för hela biblioteket: källkritik, sökprotokoll och ärlighet om vad som faktiskt sökts |
| Beslutsunderlag (`beslutsunderlag`) | Tjänsteskrivelser, beslutspromemorior och ledningssammanfattningar | Svensk förvaltningsstruktur: bakgrund, alternativ, konsekvenser och förslag till beslut |
| Datakvalitetsgranskning (`datakvalitetsgranskning`) | Bedömer om data duger för en analysfråga | Stoppar slutsatser som data inte bär |
| Intern styrning och kontroll (`intern-kontroll`) | Riskanalys, intern kontrollplan och uppföljning | Bygger på kommunallagen och förordningen (2007:603) om intern styrning och kontroll |
| Klarspråk (`klarsprak`) och Lättläst (`lattlast`) | Skriver om texter enligt språklagen, Myndigheternas skrivregler och MTM:s råd | Vardagsnytta för alla i offentlig sektor |
| Remissammanställning (`remissammanstallning`) | Sammanställer många remissvar med kodning per förslag | Tidskrävande arbete som AI kan stödja med spårbarhet |
| Kartor på DeSO och RegSO (`deso-regso-kartor`) | Områdeskartor inom en kommun på SCB:s indelningar | Bygger på verifierade geodata, aldrig på påhittade gränser |
| Förbättring av presentationer (`presentationsforbattring`) | Analyserar en PowerPoint bild för bild och föreslår förbättringar | Visar bredden: även visuell kommunikation |
| Visuellt workshopmaterial (`visuellt-workshopmaterial`) | Arbetsblad och canvas i A3/A4 | Färdigt material för möten och workshops |
| Offentlighet och sekretess (`offentlighet-sekretess`) | Preliminär, strukturerad analys inför prövning av begäran om allmän handling | Exempel på en högriskskill med tydliga begränsningar: stöd inför prövning, aldrig beslut |

Exempel på resultat finns i galleriet på webbplatsen.

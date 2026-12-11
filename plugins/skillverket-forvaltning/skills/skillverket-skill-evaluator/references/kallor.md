# Källor för Utvärdera skill (förvaltning)

Genererad från Skillverkets källregister. Källorna är grupperade efter normativ status så att du kan skilja rättsliga krav från rekommendationer och praxis.
Kontrollera alltid aktuell version hos utgivaren innan du hänvisar till en källa i ett beslutsunderlag.

## Forskningsbaserad metodik

- **Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena**, arXiv v4 (december 2023). Zheng, L. m.fl. (UC Berkeley m.fl.), NeurIPS 2023 Datasets and Benchmarks Track (2023) – https://arxiv.org/abs/2306.05685
  - Stöder: Språkmodeller som domare kan nå hög överensstämmelse med mänskliga preferenser men har systematiska fel – positionsbias, längdbias (verbosity) och självpreferens (self-enhancement) – samt begränsad förmåga att bedöma svåra sakfrågor
  - Begränsning: Studerade engelska, allmänna dialogfrågor och dåtidens modeller; resultaten om överensstämmelse kan inte överföras direkt till svenska förvaltningsfrågor.
- **Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations**, arXiv:2411.00640. Miller, E. (Anthropic) (2024-11-01) – https://arxiv.org/abs/2411.00640
  - Stöder: Utvärderingar av språkmodeller är experiment och bör redovisas med standardfel eller osäkerhetsintervall
  - Stöder: Klustrade standardfel behövs när frågor hänger ihop, och versioner bör jämföras parvis på samma frågor
  - Stöder: Styrkeberäkning (power analysis) bör användas för att planera testmängdens storlek
  - Begränsning: Förtryck (preprint), inte sakkunniggranskad vid kontrolltillfället.

## Etablerad praxis

- **Inspect – ramverk för utvärdering av stora språkmodeller och agenter**, Löpande (öppen källkod). UK AI Security Institute (2024) – https://inspect.aisi.org.uk/
  - Stöder: Inspect kan användas för reproducerbara utvärderingar av LLM-agenter med uppgifter, lösare och bedömare (scorers)
  - Begränsning: Verktyg, inte metodstandard.
- **promptfoo – testning och red teaming av LLM-applikationer**, Löpande (öppen källkod). Promptfoo (2025) – https://www.promptfoo.dev/docs/intro/
  - Stöder: promptfoo kan köra deklarativa testfall och automatiserad red teaming mot LLM-applikationer
  - Begränsning: Verktyg; kommersiella tillägg finns. Ägarförhållanden och licens bör kontrolleras inför upphandling.
- **Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1**, 1.0. National Institute of Standards and Technology (NIST) (2023-01-26) – https://doi.org/10.6028/NIST.AI.100-1
  - Stöder: NIST AI RMF organiserar AI-riskhantering i fyra funktioner: Govern, Map, Measure och Manage
  - Stöder: Pålitlig AI kännetecknas bl.a. av validitet, säkerhet, transparens, förklarbarhet, integritetsskydd och rättvisa
  - Begränsning: Frivilligt amerikanskt ramverk; ingen rättslig verkan i Sverige.

Gäller version 0.2.2 (2026-12-11).

# Sources for Causal Reasoning Reviewer

Generated from Skillverket's source register. Sources are grouped by normative status so that research-based methodology can be told apart from established practice and Skillverket's own recommendations.
Cite a source only for what it is listed as supporting, and check the original before relying on it.

## Research-based methodology

- **The Environment and Disease: Association or Causation?**. Austin Bradford Hill, Proceedings of the Royal Society of Medicine 58(5):295–300 (1965) – https://pmc.ncbi.nlm.nih.gov/articles/PMC1898525/
  - Supports: Hill proposed nine "viewpoints" (strength, consistency, specificity, temporality, biological gradient, plausibility, coherence, experiment, analogy) for judging whether an association is causal
  - Supports: Hill stated that none of the nine viewpoints can bring indisputable evidence for or against causation and none is a sine qua non – they are aids to judgement, not a checklist
  - Limitation: A lecture on occupational and environmental medicine; the viewpoints were not designed as a scoring system. Wording of the "sine qua non" sentence checked via Wakeford (2015), which quotes it; the original PDF could not be retrieved in this session.
  - Verification status: partially-verified – check the claim.
- **Association and causation in epidemiology – half a century since the publication of Bradford Hill's interpretational guidance**. Richard Wakeford, Journal of the Royal Society of Medicine 108(1):4–6 (2015) – https://pmc.ncbi.nlm.nih.gov/articles/PMC4291331/
  - Supports: Hill's viewpoints are guidance for judgement, not criteria; quotes Hill that none of the nine viewpoints can bring indisputable evidence and none can be required as a sine qua non
  - Limitation: Commentary; reflects one author's reading of the reception of Hill's paper.
  - Verification status: partially-verified – check the claim.
- **Causal Inference: What If**, Online edition, revised 2024. Miguel A. Hernán & James M. Robins, Chapman & Hall/CRC (2020) – https://miguelhernan.org/whatifbook
  - Supports: Causal effects defined as contrasts of counterfactual (potential) outcomes under different interventions
  - Supports: Confounding, selection bias and measurement bias distinguished by their causal structure in directed acyclic graphs (DAGs)
  - Supports: Observational analyses can be framed as attempts to emulate a target trial
  - Limitation: Technical textbook for epidemiology and statistics; the authors revise the online text, so cite the version used.
- **Causality: Models, Reasoning, and Inference (2nd ed.)**. Judea Pearl, Cambridge University Press (2009) – https://doi.org/10.1017/CBO9780511803161
  - Supports: Formal framework of structural causal models and causal diagrams; d-separation and the back-door criterion for deciding which variables to adjust for
  - Limitation: Formal and mathematical; the conclusions hold given the assumed causal graph, which must itself be justified by subject-matter knowledge.
  - Verification status: partially-verified – check the claim.
- **Causal diagrams for epidemiologic research**. Sander Greenland, Judea Pearl & James M. Robins, Epidemiology 10(1):37–48 (1999) – https://pubmed.ncbi.nlm.nih.gov/9888278/
  - Supports: Causal diagrams help decide which variables must be measured and controlled to obtain unconfounded effect estimates, and show that adjusting for some variables can introduce bias
  - Limitation: Methodological paper for epidemiologists; assumes the diagram is correctly specified.
- **A structural approach to selection bias**. Miguel A. Hernán, Sonia Hernández-Díaz & James M. Robins, Epidemiology 15(5):615–625 (2004) – https://doi.org/10.1097/01.ede.0000135174.63482.43
  - Supports: Many forms of selection bias share one structure – conditioning on a common effect (collider) of exposure (or its causes) and outcome (or its causes) – which distinguishes them from confounding (common causes)
  - Limitation: Written for epidemiology; the structural classification is general but the examples are medical.
- **Endogenous Selection Bias: The Problem of Conditioning on a Collider Variable**. Felix Elwert & Christopher Winship, Annual Review of Sociology 40:31–53 (2014) – https://doi.org/10.1146/annurev-soc-071913-043455
  - Supports: Conditioning on a variable caused by two other variables (a collider) – by adjustment, stratification or sample selection – can create a spurious association between its causes; examples from social science
  - Limitation: Review aimed at sociologists; relies on DAG assumptions.
- **Regression to the mean: what it is and how to deal with it**. Adrian G. Barnett, Jolieke C. van der Pols & Annette J. Dobson, International Journal of Epidemiology 34(1):215–220 (2005) – https://doi.org/10.1093/ije/dyh299
  - Supports: Units selected because of extreme first measurements tend to have values closer to the average when remeasured, which can be mistaken for an effect of an intervention; a control group and repeated baseline measurements help
  - Limitation: A correction (2015, doi 10.1093/ije/dyv161) fixes a formula; do not reuse the formula without the correction.
- **The impact of residual and unmeasured confounding in epidemiologic studies: a simulation study**. Zoe Fewell, George Davey Smith & Jonathan A. C. Sterne, American Journal of Epidemiology 166(6):646–655 (2007) – https://doi.org/10.1093/aje/kwm165
  - Supports: Simulations show that residual confounding (from imperfectly measured confounders) and unmeasured confounding alone can produce associations of the size often reported in observational studies
  - Limitation: Simulation study; the size of bias in a real study depends on its specific confounders and measurement.
- **Sensitivity Analysis in Observational Research: Introducing the E-Value**. Tyler J. VanderWeele & Peng Ding, Annals of Internal Medicine 167(4):268–274 (2017) – https://doi.org/10.7326/M16-2607
  - Supports: The E-value expresses how strongly an unmeasured confounder would have to be associated with both exposure and outcome to explain away an observed association
  - Limitation: One of several sensitivity-analysis approaches; it does not show that such a confounder exists or does not exist, and its interpretation has been debated.
- **The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients**. Daniel Westreich & Sander Greenland, American Journal of Epidemiology 177(4):292–298 (2013) – https://doi.org/10.1093/aje/kws412
  - Supports: Coefficients for the covariates in a model adjusted for one exposure usually cannot be read as causal effects of those covariates
  - Limitation: Methodological commentary; examples from epidemiology.
- **The C-Word: Scientific Euphemisms Do Not Improve Causal Inference From Observational Data**. Miguel A. Hernán, American Journal of Public Health 108(5):616–619 (2018) – https://doi.org/10.2105/AJPH.2018.304337
  - Supports: Observational studies often have causal goals; stating the causal question explicitly (rather than speaking only of "associations") reduces ambiguity and analysis errors
  - Limitation: Commentary with published responses; some commentators stressed the risks of over-claiming.
- **Statistics and Causal Inference**. Paul W. Holland, Journal of the American Statistical Association 81(396):945–960 (1986) – https://doi.org/10.1080/01621459.1986.10478354
  - Supports: The "fundamental problem of causal inference": the outcome of the same unit under both treatment and non-treatment cannot be observed, so causal effects are inferred from comparisons of groups under assumptions
  - Limitation: Statistical exposition of the potential-outcomes model (Rubin); philosophical debates about causation are outside its scope.
  - Verification status: partially-verified – check the claim.

Applies to version 0.1.0 (2026-12-13).

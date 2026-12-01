# -*- coding: utf-8 -*-
"""Module 2: the biologics chain - TAMARISK platform, VLT-301, CANDLEWICK image
analysis, expression/cell-line engineering, high-concentration subcutaneous
formulation and developability prediction."""

from vel_mod1 import (BLURB, STAGE, DETAIL, PEOPLE, FIELD, FERRIER, KINV, MARCH,
                      ASTB, OKWU, VELL, DESH)

RAVE = "Dr Esme Ravensworth, Head of Biologics Discovery, TAMARISK (competent professional)"
LINDS = "Dr Freya Lindstrand, Principal Scientist, cell-line and expression engineering (competent professional)"
LINDQ = "Dr Tobias Lindqvist, Head of Bioprocess Sciences (competent professional)"
HALL = "Dr Wren Halloway, Principal Scientist, machine learning for molecular design (competent professional)"
NANDS = "Dr Priya Nandakumar, SVP Translational Medicine (competent professional)"

# ============================================================ VEL-2018-001
BLURB["VEL-2018-001"] = ("TAMARISK platform engineering: a bispecific antibody format that pairs correctly at "
 "manufacturing scale while retaining the pharmacokinetics of a conventional antibody.")
PEOPLE["VEL-2018-001"] = [RAVE, LINDS, LINDQ, KINV]
FIELD["VEL-2018-001"] = ("Biology and chemistry: protein engineering - chain-pairing fidelity and pharmacokinetics "
 "in bispecific antibody formats")

STAGE[("VEL-2018-001", 2018)] = ("The platform's founding year. Published bispecific formats either paired "
 "reliably with poor pharmacokinetics or kept antibody-like pharmacokinetics with 10 to 30% mispairing. Four "
 "candidate formats were designed and expressed; the best gave 18% mispaired species at bench scale with a "
 "half-life of 9 days.")
DETAIL[("VEL-2018-001", 2018)] = dict(
 dates="Project opened February 2018 on board approval of the TAMARISK programme; continuing at year end.",
 baseline_facts=[
  "Bispecific formats described in the literature by 2018 fell into two groups: linker-based or fragment-based constructs that pair reliably but have serum half-lives of 1 to 4 days, and full-length formats with antibody-like half-lives that mispair in 10 to 30% of product.",
  "No published purification route separated the mispaired species of a full-length format economically: reported approaches lost 40 to 70% of yield.",
  "Knob-into-hole and charge-pair interface engineering were published, with reported mispairing reduced to about 5 to 10% at small scale, but results at production-scale culture had not been reported.",
  "Veltrane had no bispecific capability at the start of 2018: the biologics group's experience was with conventional antibodies expressed at 2 to 3 grams per litre.",
  "Analytical separation of correctly paired from mispaired species required a method that did not exist in-house and was reported in the literature to be the main obstacle to quantifying the problem.",
  "Pharmacokinetic behaviour of engineered interfaces was unpredictable: published examples showed half-life changes from negligible to threefold shortening with no structural rule.",
 ],
 advance_facts=[
  "Target: a format with under 2% mispaired species in production-scale culture, roughly fivefold better than published full-length formats.",
  "Target: serum half-life within a factor of two of a conventional antibody, which the reliably pairing published formats do not achieve.",
  "Target: an analytical method quantifying mispaired species down to 0.5% of product, without which no development claim can be made.",
  "The advance is in the field: reconciling pairing fidelity with antibody pharmacokinetics at manufacturing scale was an acknowledged open problem in protein engineering in 2018.",
 ],
 uncertainties=[
  {"uncertainty": "Whether interface engineering can reach under 2% mispairing, or whether the published 5 to 10% floor reflects a thermodynamic limit of chain assembly.",
   "why_not_readily_deducible": "Assembly occurs inside the cell under conditions that cannot be modelled from in vitro interface energetics; published structure-based predictions had not been validated below 5%."},
  {"uncertainty": "Whether interface engineering changes pharmacokinetics, and through what mechanism.",
   "why_not_readily_deducible": "Published examples were inconsistent, and the receptor-mediated recycling that determines half-life is sensitive to conformational changes that cannot be predicted."},
  {"uncertainty": "Whether mispaired species can be quantified reliably at the 0.5% level in a complex product.",
   "why_not_readily_deducible": "Correctly and incorrectly paired species differ by a few kilodaltons in a 150 kilodalton molecule; no published method resolved them at that level."},
  {"uncertainty": "Whether pairing fidelity measured in transient expression predicts stable-pool and production behaviour.",
   "why_not_readily_deducible": "Chain expression ratios differ between transient and stable systems, and the dependence of mispairing on that ratio was unquantified."},
 ],
 work_chronology=[
  {"date": "March 2018", "activity": "Designed four candidate formats combining interface mutations with chain-specific modifications; 11 constructs.", "result": "All four expressed; titres 0.3 to 1.1 grams per litre in transient culture."},
  {"date": "May 2018", "activity": "Developed a mispairing analytical method combining ion-exchange separation with native mass spectrometry.", "result": "Quantification limit 0.6% of product with 8% relative error, close to the 0.5% target and better than any published method known to the team."},
  {"date": "June 2018", "activity": "Measured mispairing across the four formats in transient expression.", "result": "Mispairing 18 to 41%; the best format used a charge-pair plus steric combination. Published knob-into-hole alone gave 34% in Veltrane's hands, worse than the literature's 5 to 10%."},
  {"date": "August 2018", "activity": "Investigated the discrepancy with published mispairing values, testing chain expression ratio as the cause.", "result": "Mispairing fell from 34% to 12% when the chain ratio was deliberately imbalanced, showing published values depended on an expression ratio that is not controllable in a production process - an important finding."},
  {"date": "October 2018", "activity": "Pharmacokinetic study of the best two formats in rodent.", "result": "Half-lives 9.1 and 6.4 days against 11 to 14 days for a conventional antibody control: within the factor-of-two target for the better format."},
  {"date": "November 2018", "activity": "Stable pool generation for the best format to test whether transient results transfer.", "result": "Mispairing 22% in stable pools against 18% transient, confirming that transient data understate the problem."},
  {"date": "December 2018", "activity": "Year-end review and 2019 design strategy.", "result": "Best position: 18% mispairing transient, 22% stable, half-life 9.1 days. A second-generation interface design set was defined for 2019."},
 ],
 outcome_and_boundary=[
  "Resolved: the analytical problem (0.6% quantification limit), the dependence of published mispairing results on chain expression ratio, and pharmacokinetic feasibility of the best format (9.1 days).",
  "Not resolved: the mispairing target (18% transient, 22% stable, against under 2%).",
  "Carried into FY2019: second-generation interface engineering.",
  "Excluded: the Brackenholt laboratory expansion as a capital item, and recruitment and training of the new biologics group.",
 ],
)

STAGE[("VEL-2018-001", 2019)] = ("Second-generation interface engineering cut mispairing from 22% to 6% in stable "
 "pools, a large step towards the target. Expression collapsed in the best-pairing constructs, from 1.1 to 0.2 "
 "grams per litre, which became the new limiting problem and drew in the cell-line engineering project.")
DETAIL[("VEL-2018-001", 2019)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2019: best format 18% mispairing in transient expression and 22% in stable pools, half-life 9.1 days, titre 1.1 grams per litre.",
  "Published mispairing figures of 5 to 10% had been shown in August 2018 to depend on chain expression ratios that cannot be controlled in a production process.",
  "The analytical method quantified mispaired species to 0.6% with 8% relative error.",
  "Transient expression was shown to understate mispairing relative to stable pools by about 4 percentage points.",
  "No published full-length bispecific format achieved under 5% mispairing in stable production-relevant expression.",
  "Veltrane's conventional antibody platform reached 2 to 3 grams per litre, so any titre below about 1 gram per litre would be a development obstacle.",
 ],
 advance_facts=[
  "Target: under 5% mispairing in stable pools as an interim milestone towards 2%.",
  "Target: maintain titre above 1 gram per litre at that pairing fidelity, since fidelity achieved at unusable titre is not an advance.",
  "Target: understand the mechanism linking interface engineering to expression loss, so the two can be optimised together rather than traded.",
 ],
 uncertainties=[
  {"uncertainty": "Whether pairing fidelity and expression can be improved together, or whether the interface mutations that enforce pairing necessarily destabilise the molecule and trigger degradation.",
   "why_not_readily_deducible": "Intracellular quality control responses to engineered interfaces were not characterised in the literature for this class; the mechanism could be folding, assembly or secretion limited."},
  {"uncertainty": "Whether the expression loss is a property of the construct or of the host cell's processing capacity.",
   "why_not_readily_deducible": "Separating them required host engineering that had not been attempted for this construct class."},
  {"uncertainty": "Whether further interface engineering gives diminishing returns, approaching the thermodynamic floor.",
   "why_not_readily_deducible": "The floor's position could not be calculated; it had to be approached experimentally."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Second-generation interface library: 28 variants combining three mutation classes.", "result": "Mispairing in stable pools fell to 6.2% for the best variant, from 22%."},
  {"date": "April 2019", "activity": "Titre measurement across the library.", "result": "Strong inverse relationship between pairing fidelity and titre (R-squared 0.71); the best-pairing variants gave 0.18 to 0.31 grams per litre."},
  {"date": "June 2019", "activity": "Mechanism investigation: intracellular assembly intermediates quantified by pulse-chase, plus stress-response marker measurement.", "result": "Unassembled heavy chain accumulated intracellularly and triggered a degradative response; the limitation was assembly, not folding or secretion. Mechanism identified."},
  {"date": "August 2019", "activity": "Tested whether the assembly bottleneck could be relieved by altering chain expression timing rather than the interface, 9 constructs.", "result": "A staged expression design gave 7.1% mispairing at 0.74 grams per litre - a better trade than any interface-only variant."},
  {"date": "October 2019", "activity": "Joint work with the cell-line engineering project to test host capacity.", "result": "In an engineered host, the same construct gave 6.4% mispairing at 1.2 grams per litre: host capacity was shown to be part of the limitation, breaking the apparent trade-off."},
  {"date": "December 2019", "activity": "Year-end characterisation of the best combination, including pharmacokinetics.", "result": "6.4% mispairing, 1.2 grams per litre, half-life 9.8 days. Interim milestone met; the route to 2% was now expected to need both interface and host work."},
 ],
 outcome_and_boundary=[
  "Resolved: the interim 5 to 6% mispairing milestone (6.4% in stable pools) at acceptable titre (1.2 grams per litre), and the mechanism of expression loss (intracellular assembly bottleneck triggering degradation).",
  "Not resolved: the 2% mispairing target.",
  "Carried into FY2020: combined interface and host engineering to approach 2%, and whether fidelity holds at larger scale.",
  "Excluded: production of material for toxicology studies, and the analytical method's transfer to quality control.",
 ],
)

STAGE[("VEL-2018-001", 2020)] = ("Combined interface and host engineering reached 4.1% mispairing at 200 litre "
 "scale with titre recovered to 2.8 grams per litre. Pandemic reprioritisation slowed the programme in the second "
 "and third quarters, and the scale question was left open.")
DETAIL[("VEL-2018-001", 2020)] = dict(
 dates="Continuing, full year; reduced staffing from April to September as staff were redeployed to the vaccine programme.",
 baseline_facts=[
  "Position entering FY2020: 6.4% mispairing in stable pools at 1.2 grams per litre with a half-life of 9.8 days, achieved by combining staged chain expression with an engineered host.",
  "The expression limitation had been shown in June 2019 to be an intracellular assembly bottleneck triggering degradation of unassembled heavy chain.",
  "Host engineering had been shown to relieve part of the limitation, raising titre from 0.74 to 1.2 grams per litre at similar fidelity.",
  "No published full-length bispecific achieved under 5% mispairing at production scale; a 2019 paper reported 3% at 5 litre scale with no larger-scale data.",
  "Scale dependence of mispairing had not been tested by anyone: the mechanism suggested it would depend on culture conditions that change with scale.",
  "Veltrane's conventional antibody platform routinely reached 2 to 3 grams per litre, which set the expectation for the bispecific.",
 ],
 advance_facts=[
  "Target: under 4% mispairing at 200 litre scale, which no published work had demonstrated.",
  "Target: titre above 2.5 grams per litre, matching the conventional antibody platform.",
  "Target: establish whether mispairing is scale dependent and, if so, which culture variable drives it.",
 ],
 uncertainties=[
  {"uncertainty": "Whether mispairing changes with culture scale, and through which variable (dissolved oxygen, shear, feed strategy or specific productivity).",
   "why_not_readily_deducible": "The assembly bottleneck's sensitivity to culture environment had not been characterised, and the candidate variables covary at scale."},
  {"uncertainty": "Whether host engineering gains hold in a fed-batch process at scale rather than in shake flasks.",
   "why_not_readily_deducible": "Engineered host phenotypes were known sometimes to revert or to behave differently under process conditions."},
  {"uncertainty": "Whether further fidelity gains require interface changes that would again cost pharmacokinetics.",
   "why_not_readily_deducible": "The relationship between the remaining candidate mutations and recycling behaviour was unknown."},
 ],
 work_chronology=[
  {"date": "February 2020", "activity": "Third-generation interface variants on the engineered host, 17 constructs.", "result": "Best 4.8% mispairing at 1.9 grams per litre in shake flask."},
  {"date": "April 2020", "activity": "Programme reduced as staff moved to the vaccine effort; work narrowed to two constructs.", "result": "Throughput fell by about 60% for five months; the planned 2020 scale campaign was deferred from June to September."},
  {"date": "June 2020", "activity": "Specific productivity and feed strategy study at 2 litre scale on the two constructs.", "result": "Mispairing rose with specific productivity (from 4.8% to 7.9% across a twofold productivity range), identifying the driving variable."},
  {"date": "September 2020", "activity": "200 litre campaign with a feed strategy designed to cap specific productivity.", "result": "Mispairing 4.1% at 2.8 grams per litre: both targets met, and scale dependence shown to be manageable through feed control rather than construct change."},
  {"date": "November 2020", "activity": "Pharmacokinetic confirmation of the third-generation construct.", "result": "Half-life 10.2 days, within the factor-of-two target and better than earlier generations."},
  {"date": "December 2020", "activity": "Year-end review; the 2% target was retained with a new hypothesis based on assembly kinetics.", "result": "Best position 4.1% mispairing at 200 litres, 2.8 grams per litre, 10.2-day half-life."},
 ],
 outcome_and_boundary=[
  "Resolved: the scale question in part. Mispairing is driven by specific productivity and can be controlled by feed strategy; 4.1% at 200 litres with 2.8 grams per litre and a 10.2-day half-life.",
  "Not resolved: the 2% target, and whether the feed-based control holds at 2,000 litres.",
  "Carried into FY2021: assembly kinetics as a route to 2%, and 2,000 litre behaviour.",
  "Excluded: vaccine-programme work carried out by redeployed staff, which is claimed under the vaccine projects; and material supply for the VLT-301 toxicology package.",
 ],
)

STAGE[("VEL-2018-001", 2021)] = ("An assembly-kinetics approach reached 1.8% mispairing at 200 litres, meeting the "
 "platform's founding target. At 2,000 litres the same construct and feed strategy gave 5.2%, so scale dependence "
 "re-emerged as the live problem.")
DETAIL[("VEL-2018-001", 2021)] = dict(
 dates="Continuing, full year. 2,000 litre campaign in October 2021.",
 baseline_facts=[
  "Position entering FY2021: 4.1% mispairing at 200 litre scale, titre 2.8 grams per litre, half-life 10.2 days, with specific productivity identified as the driver and controlled by feed strategy.",
  "The assembly bottleneck mechanism (accumulation of unassembled heavy chain triggering degradation) had been established in 2019.",
  "Published bispecific work by the end of 2020 reported 3% mispairing at 5 litre scale as the best available result, with no production-scale data.",
  "No 2,000 litre data existed for any Veltrane bispecific; the company's conventional antibody processes ran at that scale routinely.",
  "The remaining interface mutation options were expected to risk pharmacokinetics, since the easily tolerated positions had been used.",
  "Assembly kinetics had not been measured directly; the 2020 hypothesis was that controlling the relative rate of chain synthesis and assembly would reduce mispairing without further interface change.",
 ],
 advance_facts=[
  "Target: under 2% mispairing - the platform's founding objective, roughly fivefold better than any published full-length format.",
  "Target: hold that fidelity at 2,000 litre manufacturing scale.",
  "Target: achieve it without pharmacokinetic loss, keeping half-life above 9 days.",
 ],
 uncertainties=[
  {"uncertainty": "Whether assembly kinetics can be manipulated to suppress mispairing, and whether the required control is achievable in a production cell line.",
   "why_not_readily_deducible": "Intracellular assembly rates had never been measured in this system; whether they could be tuned independently of synthesis rate was unknown."},
  {"uncertainty": "Whether the feed-based control of specific productivity translates to 2,000 litres, where mixing and gradient behaviour differ.",
   "why_not_readily_deducible": "Gradients at that scale create a distribution of local productivities rather than a single value, and the effect on mispairing could not be predicted."},
  {"uncertainty": "Whether very low mispairing is stable across a production campaign and cell age.",
   "why_not_readily_deducible": "Cell-age effects on assembly had not been characterised."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Developed a pulse-chase method to measure intracellular assembly rate constants.", "result": "Assembly rate measured for the first time; mispairing correlated with the ratio of synthesis to assembly rate at R-squared 0.83, supporting the hypothesis."},
  {"date": "April 2021", "activity": "Constructs with modified chain synthesis timing to reduce that ratio, 12 variants.", "result": "Best variant 2.3% mispairing at 1.9 grams per litre in 2 litre culture."},
  {"date": "June 2021", "activity": "Combined with a host modification increasing assembly capacity.", "result": "1.8% mispairing at 2.6 grams per litre at 200 litre scale: founding target met. Half-life 10.0 days."},
  {"date": "August 2021", "activity": "Cell-age study across 70 generations.", "result": "Mispairing drifted from 1.8% to 2.6% at generation 70; a cell-age limit was defined for the process."},
  {"date": "October 2021", "activity": "2,000 litre campaign using the 200 litre feed strategy.", "result": "Mispairing 5.2%, far above the 1.8% achieved at 200 litres. Dissolved oxygen gradients were implicated by the offline measurement but not proven."},
  {"date": "December 2021", "activity": "Diagnostic work on the 2,000 litre result: scale-down model built with imposed oxygen gradients.", "result": "Imposed gradients reproduced 4.6% mispairing at 2 litre scale, confirming the mechanism and giving a usable scale-down model for 2022."},
 ],
 outcome_and_boundary=[
  "Resolved: the platform's founding fidelity target at 200 litres (1.8% mispairing, 2.6 grams per litre, 10.0-day half-life) and the assembly-kinetics mechanism (R-squared 0.83).",
  "Newly identified and not resolved: a scale dependence at 2,000 litres (5.2%) attributable to dissolved oxygen gradients, reproduced in a scale-down model.",
  "Carried into FY2022: the gradient problem at manufacturing scale.",
  "Excluded: the 2,000 litre campaign's commercial material value, and engineering modifications to the Brackenholt vessel.",
 ],
)

STAGE[("VEL-2018-001", 2022)] = ("The scale dependence was resolved: a gradient-tolerant construct plus a revised "
 "oxygen control strategy gave 1.9% mispairing at 2,000 litres. With the platform's core problem solved, the "
 "project's question moved to whether the format tolerates different binding domains, where two of five new pairs "
 "mispaired badly.")
DETAIL[("VEL-2018-001", 2022)] = dict(
 dates="Continuing, full year. Manufacturing-scale resolution in May 2022; domain-tolerance work from June.",
 baseline_facts=[
  "Position entering FY2022: 1.8% mispairing at 200 litres but 5.2% at 2,000 litres, attributed to dissolved oxygen gradients and reproduced at 4.6% in a scale-down model with imposed gradients.",
  "Assembly kinetics were measurable and mispairing correlated with the synthesis-to-assembly rate ratio at R-squared 0.83.",
  "A cell-age limit had been established, with mispairing drifting from 1.8% to 2.6% by generation 70.",
  "All platform results to date were for a single pair of binding domains; whether the format tolerates other domains was untested.",
  "Published bispecific work by the end of 2021 still reported no production-scale fidelity below about 3%.",
  "Half-life was 10.0 days, within the factor-of-two target against conventional antibodies.",
 ],
 advance_facts=[
  "Target: under 2% mispairing at 2,000 litre manufacturing scale, which would complete the platform's founding advance at commercial scale.",
  "Target: establish whether the format is domain-agnostic, tested across at least five binding domain pairs, since a format that works for one pair is not a platform.",
  "Target: predict, from sequence and biophysical data, which domain pairs will mispair - otherwise each new programme requires a full empirical campaign.",
 ],
 uncertainties=[
  {"uncertainty": "Whether gradient sensitivity can be engineered out of the construct, or must be controlled by process alone - which would constrain every future manufacturing site.",
   "why_not_readily_deducible": "The link between local oxygen availability and assembly rate was not understood mechanistically, so neither route could be assumed to work."},
  {"uncertainty": "Why some binding domain pairs mispair far more than others.",
   "why_not_readily_deducible": "Domain-level contributions to chain assembly were not described in the literature; the interface engineering was expected to dominate, and did not."},
  {"uncertainty": "Whether mispairing propensity is predictable from sequence or biophysical measurement.",
   "why_not_readily_deducible": "No dataset linking domain properties to mispairing existed anywhere, so a predictive model had to be built from scratch."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Scale-down experiments relating imposed oxygen gradients to assembly rate constants.", "result": "Assembly rate fell 2.9-fold under gradient conditions while synthesis was unchanged, explaining the mispairing rise mechanistically."},
  {"date": "March 2022", "activity": "Two mitigation routes tested in parallel: a construct variant with faster intrinsic assembly, and a revised oxygen control strategy with modified sparging.", "result": "Construct variant 3.1% under imposed gradients; process change 2.4%; combination 1.7%."},
  {"date": "May 2022", "activity": "2,000 litre confirmation campaign with the combined approach, 3 batches.", "result": "Mispairing 1.9%, 1.8% and 2.1%: the founding target met at manufacturing scale. Titre 2.9 grams per litre."},
  {"date": "July 2022", "activity": "Domain tolerance study: the format built with five additional binding domain pairs.", "result": "Three pairs gave 1.6 to 2.4% mispairing; two gave 9.8% and 14%, revealing a domain-dependent failure mode not predicted by the platform's design rules."},
  {"date": "September 2022", "activity": "Biophysical characterisation of the failing pairs: thermal stability, self-association and intermediate accumulation.", "result": "Both failing pairs showed low domain thermal stability (below 58 degrees Celsius) and accumulated an assembly intermediate; a mechanistic hypothesis linking domain stability to assembly fidelity was formed."},
  {"date": "November 2022", "activity": "Preliminary predictive model on 7 domain pairs using stability and self-association descriptors.", "result": "Model separated failing from passing pairs in 6 of 7 cases but the dataset was too small for confidence; a larger campaign was defined for 2023."},
 ],
 outcome_and_boundary=[
  "Resolved: the manufacturing-scale fidelity problem (1.9% mispairing at 2,000 litres across three batches, 2.9 grams per litre) and the gradient mechanism (assembly rate down 2.9-fold).",
  "Newly identified: a domain-dependent failure mode, with two of five new domain pairs mispairing at 9.8 and 14%, linked provisionally to domain thermal stability below 58 degrees Celsius.",
  "Carried into FY2023: the domain-tolerance question and a predictive model built on a larger dataset.",
  "Excluded: commercial-scale material produced in the May campaign that was retained for clinical supply, and the Brackenholt sparger installation as a capital item.",
 ],
)

STAGE[("VEL-2018-001", 2023)] = ("The platform's work in the restructuring year focused on the domain-tolerance "
 "problem. A larger campaign across 19 domain pairs established a stability threshold and a usable predictive "
 "rule, and a stabilisation route rescued two of three failing pairs.")
DETAIL[("VEL-2018-001", 2023)] = dict(
 dates="Continuing, full year; reduced budget from June following the restructuring.",
 baseline_facts=[
  "Position entering FY2023: 1.9% mispairing at 2,000 litre scale for the original domain pair; two of five new domain pairs failed at 9.8% and 14%.",
  "A provisional mechanistic link had been made in September 2022 between domain thermal stability below 58 degrees Celsius, accumulation of an assembly intermediate, and mispairing.",
  "A preliminary predictive model on seven domain pairs separated failing from passing in six cases, but the dataset was too small to rely on.",
  "Published bispecific literature in 2022-23 had begun to report domain-dependent assembly effects qualitatively, with no quantitative rule.",
  "Assembly rate constants could be measured by pulse-chase and correlated with mispairing at R-squared 0.83 for the original pair.",
  "The programme's budget was reduced from June 2023, limiting the campaign to 19 domain pairs rather than the 30 planned.",
 ],
 advance_facts=[
  "Target: a quantitative, prospectively validated rule predicting mispairing propensity from domain properties, which would make the format a genuine platform.",
  "Target: a stabilisation route that rescues failing domain pairs without changing their binding properties.",
  "Target: establish the stability threshold within 2 degrees Celsius, so that candidate domains can be triaged before any construct is made.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a stability threshold exists as a sharp boundary or a gradual relationship, which determines whether triage is possible at all.",
   "why_not_readily_deducible": "The seven-pair dataset could not distinguish the two shapes, and no published data existed."},
  {"uncertainty": "Whether domain stabilisation can be achieved without altering binding affinity or specificity.",
   "why_not_readily_deducible": "Stabilising mutations commonly affect binding surfaces; whether non-binding positions suffice for these domains was unknown."},
  {"uncertainty": "Whether assembly intermediate accumulation is cause or consequence of mispairing.",
   "why_not_readily_deducible": "The two are kinetically coupled; separating them required time-resolved measurement under perturbation."},
 ],
 work_chronology=[
  {"date": "February 2023", "activity": "Constructed and characterised the format with 19 domain pairs spanning thermal stability from 51 to 74 degrees Celsius.", "result": "Mispairing ranged from 1.4% to 17%; the relationship with stability was sigmoidal with a midpoint at 59.5 degrees Celsius and a narrow transition of about 3 degrees."},
  {"date": "April 2023", "activity": "Time-resolved perturbation study to separate cause from consequence.", "result": "Blocking the degradative response raised intermediate levels without raising mispairing, showing intermediate accumulation is a consequence, not a cause."},
  {"date": "June 2023", "activity": "Stabilisation campaign on three failing domain pairs using non-binding-surface mutations, 22 variants.", "result": "Two pairs stabilised above 62 degrees Celsius with binding affinity retained within twofold; mispairing fell to 2.1% and 2.6%. The third could not be stabilised without affinity loss."},
  {"date": "August 2023", "activity": "Prospective test of the predictive rule on 6 new domain pairs not used in fitting.", "result": "Correct prediction in 6 of 6 (pass or fail), with predicted mispairing within 1.9 percentage points in 5 of 6."},
  {"date": "October 2023", "activity": "Codification of the triage rule and its limits for internal use.", "result": "Rule adopted: domains below 57 degrees Celsius require stabilisation before construct work; 57 to 62 degrees Celsius requires empirical testing; above 62 proceeds directly."},
  {"date": "November 2023", "activity": "Handover of the rule to the developability prediction project and the engager format project.", "result": "Both adopted the rule; the engager project immediately applied it to triage 11 candidate domains."},
 ],
 outcome_and_boundary=[
  "Resolved: the domain-tolerance question. A sigmoidal stability relationship with a 59.5 degrees Celsius midpoint, a prospectively validated triage rule (6 of 6 correct), and a stabilisation route that rescued two of three failing pairs.",
  "Resolved: intermediate accumulation shown to be a consequence rather than a cause of mispairing.",
  "Open: whether the rule holds for domain classes outside those tested, which later programmes will answer as they arise.",
  "Excluded: production of material for the engager programme, and the commercial licensing of two stabilising mutations.",
 ],
)

STAGE[("VEL-2018-001", 2024)] = ("With fidelity and domain tolerance solved, the platform turned to multi-specific "
 "constructs: three binding domains in one molecule, where the pairing problem recurs with far more possible "
 "wrong products. The best tri-specific design reached 6.8% total mispaired species against a 3% target.")
DETAIL[("VEL-2018-001", 2024)] = dict(
 dates="Continuing, full year; new objective set in January 2024 following the completion of the bispecific work.",
 baseline_facts=[
  "Position entering FY2024: the bispecific format achieves 1.9% mispairing at 2,000 litre scale and is domain-agnostic above 62 degrees Celsius of domain stability, with a validated triage rule.",
  "Assembly kinetics are measurable and mispairing is governed by the synthesis-to-assembly rate ratio (R-squared 0.83) and local oxygen availability.",
  "A tri-specific construct has substantially more possible incorrect assemblies than a bispecific, and no published tri-specific achieved under about 15% total mispaired species at any scale.",
  "Published tri-specific formats in 2023-24 relied on fragment-based designs with half-lives of 2 to 5 days.",
  "Veltrane's interface engineering toolkit comprised three orthogonal mutation classes, but whether three orthogonal interfaces can coexist was untested.",
  "Analytical separation of the tri-specific product's possible species was beyond the existing method, which resolved two-chain combinations only.",
 ],
 advance_facts=[
  "Target: a full-length tri-specific with under 3% total mispaired species, roughly fivefold better than published tri-specific formats.",
  "Target: half-life above 9 days, which no published tri-specific approaches.",
  "Target: an analytical method resolving the full species distribution of a tri-specific product to 1%.",
 ],
 uncertainties=[
  {"uncertainty": "Whether three orthogonal interfaces can be engineered into one molecule without cross-talk between them.",
   "why_not_readily_deducible": "Orthogonality was demonstrated pairwise; whether the mutation classes interfere when combined could not be predicted from pairwise data."},
  {"uncertainty": "Whether the assembly-kinetics control that works for two chains extends to three, where assembly is sequential.",
   "why_not_readily_deducible": "Sequential assembly introduces intermediate species whose kinetics had never been measured."},
  {"uncertainty": "Whether the species distribution can be resolved analytically at all.",
   "why_not_readily_deducible": "Mass differences between some species are below the resolution of the existing native mass spectrometry method."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Analytical development: multi-dimensional separation coupled to high-resolution native mass spectrometry.", "result": "Method resolved 11 of the 13 possible species to 1.2%; two species remained unresolved and were reported as a combined figure."},
  {"date": "April 2024", "activity": "First tri-specific designs combining the three interface classes, 14 constructs.", "result": "Total mispaired species 19 to 44%; the three interface classes interfered, with cross-talk confirmed by comparing single and combined designs."},
  {"date": "June 2024", "activity": "Interface redesign to remove cross-talk, informed by structural modelling of the combined interfaces.", "result": "Cross-talk reduced; best construct 11% total mispaired species."},
  {"date": "August 2024", "activity": "Sequential assembly kinetics measured by pulse-chase for the best construct.", "result": "The rate-limiting step was the second assembly event, not the third; this redirected the design strategy from the third interface to the second."},
  {"date": "October 2024", "activity": "Staged expression design targeting the second assembly step, 9 constructs.", "result": "Best construct 6.8% total mispaired species at 1.4 grams per litre - a large improvement but short of the 3% target."},
  {"date": "November 2024", "activity": "Pharmacokinetic study of the best tri-specific.", "result": "Half-life 9.4 days, meeting the target and far better than published fragment-based tri-specifics."},
  {"date": "December 2024", "activity": "Year-end review; the 2025 strategy set around the second assembly step and host capacity.", "result": "Best position 6.8% mispaired species, 1.4 grams per litre, 9.4-day half-life."},
 ],
 outcome_and_boundary=[
  "Resolved: the analytical problem (11 of 13 species resolved to 1.2%), the interface cross-talk problem, and identification of the second assembly event as rate limiting.",
  "Resolved: tri-specific pharmacokinetics (9.4-day half-life), which no published tri-specific had demonstrated.",
  "Not resolved: the 3% total mispaired species target (6.8% achieved).",
  "Carried into FY2025: the second assembly step and host capacity for tri-specific assembly.",
  "Excluded: material supply for the engager and conjugate programmes, and the purchase of the high-resolution mass spectrometer as capital.",
 ],
)

STAGE[("VEL-2018-001", 2025)] = ("The platform's final year in this dataset. Host engineering for sequential "
 "assembly brought the tri-specific to 2.6% total mispaired species at 500 litre scale, meeting the objective, and "
 "the platform's design rules were codified across bispecific and tri-specific formats.")
DETAIL[("VEL-2018-001", 2025)] = dict(
 dates="Continuing; the tri-specific objective was met in September 2025 and the platform project closed in December 2025 with its rules codified.",
 baseline_facts=[
  "Position entering FY2025: tri-specific at 6.8% total mispaired species, 1.4 grams per litre, 9.4-day half-life; the second assembly event identified as rate limiting.",
  "The bispecific format is settled at 1.9% mispairing at 2,000 litre scale with a validated domain triage rule (midpoint 59.5 degrees Celsius).",
  "Analytical capability resolves 11 of 13 tri-specific species to 1.2%.",
  "Host engineering had previously raised bispecific titre from 0.74 to 1.2 grams per litre at constant fidelity by increasing assembly capacity, but had not been directed at sequential assembly.",
  "Published tri-specific formats by the end of 2024 still reported about 15% mispaired species or relied on fragment designs with short half-lives.",
  "No scale data above 50 litres existed for any tri-specific construct, in-house or published.",
 ],
 advance_facts=[
  "Target: under 3% total mispaired species for a full-length tri-specific at 500 litre scale, with half-life above 9 days - a combination no published format achieves.",
  "Target: establish whether the bispecific feed and oxygen control strategy transfers to tri-specific assembly.",
  "Target: codify design rules covering both formats, with their validated limits, as the platform's deliverable.",
 ],
 uncertainties=[
  {"uncertainty": "Whether host assembly capacity can be increased specifically for the rate-limiting second assembly step rather than generally.",
   "why_not_readily_deducible": "The cellular machinery responsible for that step had not been identified; general capacity increases had already been exhausted."},
  {"uncertainty": "Whether tri-specific fidelity shows the same oxygen-gradient sensitivity as the bispecific, or a different one.",
   "why_not_readily_deducible": "Sequential assembly has more steps that could be gradient sensitive, and which one dominates could not be predicted."},
  {"uncertainty": "Whether the platform rules are general enough to state, or whether each format needs its own empirical campaign.",
   "why_not_readily_deducible": "Required prospective testing of the rules on constructs not used in deriving them."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Identified candidate cellular factors for the second assembly step by proteomic analysis of assembly intermediates, then tested 6 host modifications.", "result": "Two modifications reduced mispaired species: best 4.2% at 1.8 grams per litre in 2 litre culture."},
  {"date": "April 2025", "activity": "Combined host modification with staged expression and interface refinement.", "result": "3.1% total mispaired species at 2.1 grams per litre."},
  {"date": "June 2025", "activity": "Gradient sensitivity testing in the scale-down model with imposed oxygen gradients.", "result": "Tri-specific fidelity was more gradient sensitive than bispecific (rising to 7.4% against 4.6% for the bispecific under the same conditions), requiring a tighter control strategy."},
  {"date": "August 2025", "activity": "Revised oxygen and feed control strategy, tested at 50 and 200 litre scale.", "result": "2.8% at 50 litres and 2.9% at 200 litres: the strategy held across a fourfold scale change."},
  {"date": "September 2025", "activity": "500 litre confirmation campaign, 2 batches.", "result": "2.6% and 2.7% total mispaired species at 2.0 grams per litre, half-life 9.8 days: the objective met."},
  {"date": "November 2025", "activity": "Prospective test of the codified design rules on 4 constructs not used in deriving them (2 bispecific, 2 tri-specific).", "result": "Mispairing predicted within 1.4 percentage points for 3 of 4; the fourth failed, traced to an unusual domain self-association behaviour that the rules do not cover and which is documented as a limit."},
  {"date": "December 2025", "activity": "Platform project closure; design rules, their validation and their stated limits codified.", "result": "Platform work complete for both formats; future format-specific work will be claimed under the programmes that need it."},
 ],
 outcome_and_boundary=[
  "Resolved: the tri-specific objective (2.6% total mispaired species at 500 litres, 2.0 grams per litre, 9.8-day half-life), gradient sensitivity characterised and controlled, and the design rules prospectively validated with one documented failure mode.",
  "R&D on the platform ended with the December 2025 codification; the knowledge is now in usable form.",
  "Excluded: clinical and toxicology material supply, technology-transfer documentation to manufacturing, and the commercial assessment of the tri-specific format.",
  "Overseas and contracted-out note: all platform work was performed by Veltrane staff at Brackenholt and Carrow Vale; no overseas subcontracting is included in this project.",
 ],
)

# ============================================================ VEL-2018-002
BLURB["VEL-2018-002"] = ("VLT-301: discovery, humanisation, developability and clinical development of Veltrane's "
 "first in-house antibody therapeutic.")
PEOPLE["VEL-2018-002"] = [RAVE, MARCH, ASTB, VELL, LINDS]
FIELD["VEL-2018-002"] = ("Biology: protein engineering and immunology - affinity and developability optimisation of "
 "a therapeutic antibody and its clinical pharmacology")

STAGE[("VEL-2018-002", 2018)] = ("Discovery of VLT-301 began with a campaign against an epitope that published "
 "antibodies had failed to address functionally. Of 340 binders, only 11 blocked the relevant interaction, and the "
 "best had an affinity of 14 nM with poor developability.")
DETAIL[("VEL-2018-002", 2018)] = dict(
 dates="Project opened March 2018; continuing at year end.",
 baseline_facts=[
  "Published antibodies against the target bound with affinities of 2 to 50 nM but did not block the functional interaction, because the relevant epitope is partly occluded in the native conformation.",
  "The functional epitope had been mapped in a 2017 academic paper but no antibody engaging it had been reported.",
  "Veltrane's immunisation and display capability in 2018 could generate several hundred binders per campaign; functional screening throughput was the bottleneck at about 40 antibodies a week.",
  "Developability liabilities of antibodies against occluded epitopes were unknown; the company had no prior in-house antibody to compare with.",
  "A functional blocking assay for this interaction did not exist and had to be built; published assays measured binding only.",
  "Veltrane's conventional antibody expression platform reached 2 to 3 grams per litre, so expression was not expected to limit this programme.",
 ],
 advance_facts=[
  "Target: an antibody that blocks the functional interaction by more than 90% at 10 nM, which no published antibody achieves because of epitope occlusion.",
  "Target: affinity below 1 nM with developability adequate for a high-concentration subcutaneous presentation.",
  "Target: a functional blocking assay with throughput above 300 antibodies a week, since the functional hit rate was expected to be low.",
 ],
 uncertainties=[
  {"uncertainty": "Whether an antibody can engage the occluded epitope with useful functional blocking at all.",
   "why_not_readily_deducible": "Occlusion means binding and blocking are decoupled; whether a conformational state exists that permits both could not be determined without trying."},
  {"uncertainty": "Whether functional blocking requires a specific angle of approach that conventional selection cannot enrich for.",
   "why_not_readily_deducible": "Selection enriches affinity, not geometry; whether functional variants are present in a library at all was unknown."},
  {"uncertainty": "Whether antibodies engaging this epitope carry systematic developability liabilities.",
   "why_not_readily_deducible": "No such antibody existed anywhere, so there was no precedent."},
 ],
 work_chronology=[
  {"date": "April 2018", "activity": "Built a functional blocking assay using a proximity-based readout.", "result": "Throughput 320 antibodies a week with a Z-prime of 0.61, meeting the target."},
  {"date": "June 2018", "activity": "First selection campaign: immunisation plus display, 340 binders characterised.", "result": "11 blocked above 50% at 100 nM; only 2 blocked above 90% at 100 nM. Functional hit rate 0.6%, confirming that selection does not enrich for function."},
  {"date": "August 2018", "activity": "Epitope mapping of the 11 functional binders by competition and structural modelling.", "result": "All 11 engaged a narrow patch at the edge of the occluded epitope; a defined angle of approach was required, explaining the low hit rate."},
  {"date": "September 2018", "activity": "Targeted second campaign using a conformationally constrained antigen designed to present the patch.", "result": "Functional hit rate rose from 0.6% to 7.4%; 26 functional binders obtained from 350 characterised."},
  {"date": "October 2018", "activity": "Affinity maturation of the best three, 2 rounds.", "result": "Best affinity 14 nM with 94% blocking at 100 nM; affinity improvement stalled, suggesting a geometric constraint on the interface."},
  {"date": "November 2018", "activity": "Developability assessment of the best 6: thermal stability, self-association, aggregation on stress.", "result": "All 6 showed self-association above the acceptable threshold and 4 aggregated on freeze-thaw; a systematic liability consistent with the required interface chemistry."},
  {"date": "December 2018", "activity": "Year-end review; strategy set to decouple affinity from the liability-bearing interface residues.", "result": "Best position: 14 nM affinity, 94% blocking, developability inadequate."},
 ],
 outcome_and_boundary=[
  "Resolved: functional blocking of the occluded epitope is achievable (94% at 100 nM); the required angle of approach identified; a constrained antigen raised the functional hit rate more than tenfold; a high-throughput functional assay built.",
  "Not resolved: the 1 nM affinity target (14 nM) and developability, where the liability appears systematic.",
  "Carried into FY2019: separating affinity from the developability liability.",
  "Excluded: antibody production for external collaborators and the licensing assessment of the 2017 academic epitope work.",
 ],
)

STAGE[("VEL-2018-002", 2019)] = ("Computational and experimental work separated the affinity-driving residues from "
 "those causing self-association, giving a candidate at 0.7 nM affinity with acceptable developability. Humanisation "
 "then cost 6-fold affinity, which was recovered only partly by the end of the year.")
DETAIL[("VEL-2018-002", 2019)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2019: best antibody 14 nM affinity with 94% functional blocking, but with self-association above the acceptable threshold in all six leads and freeze-thaw aggregation in four.",
  "The functional epitope requires a specific angle of approach, established by mapping in August 2018.",
  "A constrained antigen had raised the functional hit rate from 0.6% to 7.4%.",
  "Affinity maturation had stalled at 14 nM, suggesting a geometric constraint rather than a chemical one.",
  "Published developability prediction methods in 2019 (sequence-based self-association and aggregation predictors) were reported to have accuracy around 60 to 70% and had not been tested on antibodies engaging occluded epitopes.",
  "Veltrane had no prior experience of humanisation and relied on published framework-grafting approaches, whose affinity cost is reported as highly variable.",
 ],
 advance_facts=[
  "Target: affinity below 1 nM with functional blocking above 95%, while bringing self-association within the threshold for a high-concentration presentation.",
  "Target: establish whether the affinity-driving and liability-driving residues can be separated, which is a general question for this epitope class.",
  "Target: a humanised molecule retaining affinity within twofold of the parent.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the residues that drive affinity are the same ones that drive self-association, in which case the liability cannot be removed.",
   "why_not_readily_deducible": "Both depend on surface charge and hydrophobicity in the same region; separating them required systematic mutagenesis and biophysical measurement, not prediction."},
  {"uncertainty": "Whether the geometric constraint on affinity can be overcome by changing the complementarity-determining region length rather than its composition.",
   "why_not_readily_deducible": "Loop-length effects on angle of approach could not be modelled reliably with 2019 methods."},
  {"uncertainty": "How much affinity humanisation will cost for an antibody with this unusual interface.",
   "why_not_readily_deducible": "Published humanisation outcomes vary from negligible to 50-fold loss and the determinants were not understood."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Systematic mutagenesis of 23 surface positions with paired affinity and self-association measurement.", "result": "Nine positions affected self-association with no affinity cost; the properties were separable, answering the key question favourably."},
  {"date": "April 2019", "activity": "Combinatorial variants using the nine permissive positions, 31 variants.", "result": "Self-association brought within threshold; affinity retained at 11 nM; freeze-thaw aggregation eliminated in all tested variants."},
  {"date": "June 2019", "activity": "Complementarity-determining region length variation to address the geometric constraint, 18 variants.", "result": "A one-residue extension in a single loop improved affinity to 0.7 nM with 97% functional blocking - both targets met."},
  {"date": "August 2019", "activity": "Humanisation by framework grafting onto three human frameworks.", "result": "Affinity fell 6-fold to 4.2 nM on the best framework; the others were worse. The cost was at the high end of expectation."},
  {"date": "October 2019", "activity": "Back-mutation analysis to recover affinity: 14 variants with individual and combined framework reversions.", "result": "Affinity recovered to 1.4 nM with four back-mutations; a residual twofold gap remained and the back-mutations raised predicted immunogenicity risk."},
  {"date": "December 2019", "activity": "Developability re-characterisation of the humanised, back-mutated candidate.", "result": "Self-association within threshold; thermal stability 68 degrees Celsius; viscosity at 150 milligrams per millilitre acceptable but unmeasured above that."},
 ],
 outcome_and_boundary=[
  "Resolved: separability of affinity from self-association (nine permissive positions), the geometric constraint on affinity (resolved by a one-residue loop extension, giving 0.7 nM and 97% blocking), and elimination of freeze-thaw aggregation.",
  "Not resolved: the affinity cost of humanisation, leaving 1.4 nM against the 0.7 nM parent, with an immunogenicity risk trade-off from back-mutation.",
  "Carried into FY2020: resolving the humanisation trade-off and characterising behaviour at high concentration.",
  "Excluded: material production for the toxicology package and the intellectual property filing programme.",
 ],
)

STAGE[("VEL-2018-002", 2020)] = ("The humanisation trade-off was resolved by a framework-engineering route that "
 "avoided back-mutation, giving 0.9 nM affinity at low immunogenicity risk. First-in-human dosing was delayed to "
 "the fourth quarter by pandemic constraints.")
DETAIL[("VEL-2018-002", 2020)] = dict(
 dates="Continuing, full year. Candidate confirmed May 2020; first subject dosed November 2020 after a two-quarter delay.",
 baseline_facts=[
  "Position entering FY2020: humanised candidate at 1.4 nM affinity with four back-mutations carrying raised predicted immunogenicity risk; parent affinity 0.7 nM with 97% functional blocking.",
  "Self-association was within threshold and freeze-thaw aggregation eliminated; thermal stability 68 degrees Celsius; viscosity acceptable at 150 milligrams per millilitre but uncharacterised above that.",
  "Nine surface positions were known to affect self-association without affinity cost.",
  "Published immunogenicity prediction in 2020 relied on T-cell epitope prediction with reported accuracy of about 70%, and in vitro T-cell assays with poor quantitative agreement.",
  "No clinical data existed for any antibody engaging this epitope class.",
  "Clinical trial start was dependent on site availability, which became constrained from March 2020.",
 ],
 advance_facts=[
  "Target: affinity below 1 nM in a humanised molecule with predicted immunogenicity risk at or below that of standard humanised antibodies, avoiding the back-mutation trade-off.",
  "Target: characterise viscosity and stability up to 200 milligrams per millilitre, to establish whether a subcutaneous presentation is feasible.",
  "Target: establish the clinical pharmacokinetics and target engagement relationship, since no antibody of this class had been dosed.",
 ],
 uncertainties=[
  {"uncertainty": "Whether affinity can be recovered by framework engineering outside the back-mutated positions.",
   "why_not_readily_deducible": "The structural contribution of framework residues to this unusual angle of approach was not predictable with available methods."},
  {"uncertainty": "Whether in vitro immunogenicity assays can discriminate the variants well enough to choose between them.",
   "why_not_readily_deducible": "Published assay agreement with clinical immunogenicity was weak, so assay results needed careful interpretation."},
  {"uncertainty": "Whether high functional blocking in vitro translates to target engagement in patients at achievable exposures.",
   "why_not_readily_deducible": "Target turnover in humans was unknown for this target; occluded-epitope engagement might behave differently in vivo."},
 ],
 work_chronology=[
  {"date": "February 2020", "activity": "Framework engineering campaign at 11 non-back-mutated positions, 24 variants.", "result": "Best variant 0.9 nM affinity with zero back-mutations; functional blocking 96%."},
  {"date": "March 2020", "activity": "In vitro immunogenicity assessment comparing the framework-engineered variant with the back-mutated candidate.", "result": "T-cell response rate 4% against 17% of donors; the framework route was clearly preferable."},
  {"date": "May 2020", "activity": "Candidate confirmation and high-concentration characterisation to 220 milligrams per millilitre, with the formulation project.", "result": "Viscosity acceptable to 170 milligrams per millilitre; above that it exceeded the injectability limit, defining the formulation problem handed to the subcutaneous project."},
  {"date": "July 2020", "activity": "Pharmacokinetic and target engagement study in a non-clinical species with a translational model built.", "result": "Half-life 16 days; target-mediated clearance evident below 2 milligrams per kilogram, giving a non-linear dose-exposure relationship that complicated dose selection."},
  {"date": "September 2020", "activity": "Dose selection modelling for first-in-human incorporating target-mediated clearance.", "result": "Starting dose projected with a predicted engagement of 35% at the lowest dose; the model's assumptions on target turnover were flagged as the main uncertainty."},
  {"date": "November 2020", "activity": "First subject dosed after a two-quarter delay caused by site restrictions.", "result": "Cohort 1 completed in December; exposure within 1.8-fold of projection, acceptable for a first-in-class target-mediated system."},
  {"date": "December 2020", "activity": "Interim pharmacokinetic analysis.", "result": "Target-mediated clearance confirmed in humans; estimated target turnover faster than assumed, requiring a model update for the next cohorts."},
 ],
 outcome_and_boundary=[
  "Resolved: the humanisation trade-off (0.9 nM affinity with no back-mutations and a 4% in vitro T-cell response rate), high-concentration limits characterised (acceptable to 170 milligrams per millilitre), and human pharmacokinetics shown to be target mediated.",
  "Not resolved: the dose-engagement relationship in patients and whether a subcutaneous presentation above 170 milligrams per millilitre is achievable, which passes to the formulation project.",
  "Carried into FY2021: clinical dose and engagement science.",
  "Excluded: clinical supply manufacture, site payments for standard care, and the pandemic-related protocol amendment administration.",
 ],
)

STAGE[("VEL-2018-002", 2021)] = ("Dose escalation established the human engagement relationship and showed that "
 "target turnover was faster than preclinical models predicted, requiring a dosing interval change. A dose "
 "expansion opened in two indications and the molecule's non-linear pharmacology was characterised.")
DETAIL[("VEL-2018-002", 2021)] = dict(
 dates="Continuing, full year. Escalation completed July 2021; expansion opened September 2021.",
 baseline_facts=[
  "Position entering FY2021: humanised candidate at 0.9 nM affinity and 96% functional blocking; human pharmacokinetics confirmed as target mediated with target turnover faster than preclinical assumption; exposure within 1.8-fold of projection in cohort 1.",
  "Viscosity limited high-concentration presentation to about 170 milligrams per millilitre.",
  "Non-linear dose-exposure behaviour below 2 milligrams per kilogram had been demonstrated preclinically and confirmed in humans.",
  "No published clinical data existed for antibodies engaging this epitope class, so the engagement-response relationship had no external reference.",
  "Soluble target measurement in plasma was available but its relationship to tissue target occupancy was unknown.",
  "The standard dosing interval assumption for antibodies of this half-life (every 3 weeks) was inconsistent with the faster observed turnover.",
 ],
 advance_facts=[
  "Target: establish the human exposure-engagement relationship and the dosing interval needed to maintain engagement above 85%, which cannot be deduced from the preclinical model.",
  "Target: determine whether soluble target measurement is a usable surrogate for tissue occupancy, which would avoid repeated biopsy.",
  "Target: characterise the non-linear pharmacology well enough to support a fixed-dose rather than weight-based regimen.",
 ],
 uncertainties=[
  {"uncertainty": "What the human target turnover rate is, and whether it varies between patients enough to prevent a single dosing interval.",
   "why_not_readily_deducible": "Turnover cannot be measured directly; it had to be inferred from the interaction of dose, exposure and soluble target dynamics."},
  {"uncertainty": "Whether soluble target accumulation reflects tissue engagement or merely drug-target complex clearance.",
   "why_not_readily_deducible": "The two produce similar plasma profiles; separating them needed paired tissue sampling in a subset."},
  {"uncertainty": "Whether fixed dosing is adequate given target-mediated clearance, which makes exposure depend on target burden rather than body weight.",
   "why_not_readily_deducible": "Required population modelling on data that did not exist at the start of the year."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Cohorts 2 to 4 with intensive pharmacokinetic and soluble target sampling, 21 patients.", "result": "Target turnover estimated at 2.6 times the preclinical assumption; engagement fell below 85% by day 14 at the planned 3-week interval."},
  {"date": "April 2021", "activity": "Paired tissue and plasma sampling in 9 patients to test the soluble target surrogate.", "result": "Soluble target accumulation correlated with tissue occupancy at R-squared 0.81, establishing a usable surrogate and avoiding routine biopsy."},
  {"date": "June 2021", "activity": "Dosing interval exploration: 2-week and 10-day intervals in 2 cohorts.", "result": "Two-week dosing maintained engagement above 85% in 14 of 16 patients; 10-day dosing added little and increased exposure."},
  {"date": "July 2021", "activity": "Escalation completion and recommended regimen selection.", "result": "Recommended dose and 2-week interval selected on engagement rather than tolerability; no dose-limiting toxicity reached."},
  {"date": "September 2021", "activity": "Dose expansion opened in two indications; population pharmacokinetic model built on 58 patients.", "result": "Body weight explained only 9% of clearance variance against 41% for baseline target burden, supporting fixed dosing."},
  {"date": "November 2021", "activity": "Fixed-dose simulation and confirmation in the first expansion patients.", "result": "Fixed dosing gave engagement above 85% in 91% of simulated patients; observed engagement in the first 12 expansion patients was consistent."},
 ],
 outcome_and_boundary=[
  "Resolved: human target turnover (2.6 times preclinical), the dosing interval question (2-week dosing maintains engagement above 85%), the soluble target surrogate (R-squared 0.81), and the basis for fixed dosing (target burden explains 41% of clearance variance against 9% for weight).",
  "Open and carried into FY2022: the engagement-response relationship, which requires accumulated efficacy data.",
  "Excluded: expansion study conduct costs, drug supply, and the regulatory interactions on the fixed-dose justification.",
 ],
)

STAGE[("VEL-2018-002", 2022)] = ("The second-largest project in the FY2022 claim. The engagement-response "
 "relationship was established, showing a threshold at 80% occupancy, and a subgroup with poor response was "
 "explained by a soluble-target sink effect, which changed the patient selection strategy.")
DETAIL[("VEL-2018-002", 2022)] = dict(
 dates="Continuing, full year. Expansion through the year; registrational study design finalised in the fourth quarter.",
 baseline_facts=[
  "Position entering FY2022: recommended fixed dose with 2-week interval maintaining engagement above 85%; soluble target surrogate validated at R-squared 0.81; target burden explains 41% of clearance variance.",
  "The engagement-response relationship was unknown; expansion data were accumulating in two indications.",
  "A subgroup of patients in expansion showed low response despite adequate measured engagement, with no explanation at the start of the year.",
  "Published clinical experience with this epitope class remained absent, so comparisons had to be internal.",
  "The humanised candidate's affinity is 0.9 nM with 96% functional blocking; viscosity limits presentation to about 170 milligrams per millilitre.",
  "Soluble target levels at baseline varied 40-fold across patients, which had been treated as a clearance covariate but not as a pharmacological factor.",
 ],
 advance_facts=[
  "Target: establish the engagement threshold for response, within 5 percentage points, to support dose justification.",
  "Target: explain the poor-response subgroup mechanistically, since without an explanation patient selection cannot be designed.",
  "Target: determine whether a selection assay based on soluble target can identify likely responders prospectively.",
 ],
 uncertainties=[
  {"uncertainty": "Why some patients with adequate measured engagement do not respond.",
   "why_not_readily_deducible": "Measured engagement is of the accessible compartment; whether a sink effect, a resistance mechanism or an inadequate measurement explained it could not be distinguished without targeted work."},
  {"uncertainty": "Whether high baseline soluble target acts as a pharmacological sink, reducing effective tissue exposure beyond what the clearance model captures.",
   "why_not_readily_deducible": "The clearance model and the sink hypothesis predict similar exposure but different tissue engagement, requiring paired tissue data in high-soluble-target patients."},
  {"uncertainty": "Whether the engagement threshold is the same in both indications.",
   "why_not_readily_deducible": "Target biology differs between the indications in ways that could shift the threshold; it had to be estimated separately."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Engagement-response modelling on 94 expansion patients with paired soluble target and imaging.", "result": "Response probability rose steeply above 80% occupancy (threshold estimated at 80%, 90% interval 76 to 85) in indication A; indication B showed a similar threshold at 82%."},
  {"date": "April 2022", "activity": "Paired tissue sampling in 11 high-baseline-soluble-target patients.", "result": "Tissue occupancy was 18 to 34 percentage points lower than plasma-based estimates in these patients: the sink hypothesis confirmed and the surrogate's limits defined."},
  {"date": "June 2022", "activity": "Model revision to include a soluble target sink compartment, refitted on 112 patients.", "result": "Revised model explained 67% of response variance against 38% for the previous model; poor responders were now predicted correctly in 19 of 23 cases."},
  {"date": "August 2022", "activity": "Dose intensification sub-study in high-soluble-target patients, 2 dose levels.", "result": "A 1.6-fold dose increase restored tissue occupancy above 80% in 9 of 11 patients, with no additional toxicity."},
  {"date": "October 2022", "activity": "Selection assay development: a baseline soluble target cut-off defined and tested retrospectively.", "result": "Cut-off identified 21% of patients as requiring the higher dose; retrospective application would have reclassified 17 of 23 poor responders."},
  {"date": "December 2022", "activity": "Registrational design finalisation using the stratified dosing strategy.", "result": "Design incorporates baseline soluble target stratification; the scientific question for the registrational study is confirmatory rather than exploratory."},
 ],
 outcome_and_boundary=[
  "Resolved: the engagement threshold for response (80% occupancy, 82% in the second indication), the mechanism of poor response (soluble target sink reducing tissue occupancy by 18 to 34 percentage points), and a stratified dosing strategy restoring occupancy in 9 of 11 patients.",
  "Resolved: the limits of the plasma-based surrogate are now characterised, which was a prerequisite for its use in registration.",
  "Open: long-term durability, which is a confirmatory question for the registrational study rather than an unresolved technological uncertainty.",
  "Excluded: registrational study set-up and conduct, drug supply, regulatory submissions, and health-economic modelling started in the autumn.",
 ],
)

STAGE[("VEL-2018-002", 2023)] = ("The project's final year. The remaining scientific question - whether the "
 "stratified dosing strategy works prospectively - was answered in the second quarter, and the project closed in "
 "September 2023, with the registrational programme continuing outside the claim.")
DETAIL[("VEL-2018-002", 2023)] = dict(
 dates="Continuing to closure on 22 September 2023. Final year.",
 baseline_facts=[
  "Position entering FY2023: engagement threshold for response established at 80 to 82% occupancy; soluble target sink mechanism characterised; stratified dosing restored occupancy in 9 of 11 high-soluble-target patients retrospectively.",
  "A baseline soluble target cut-off had been defined, identifying about 21% of patients as needing the higher dose.",
  "The revised model explained 67% of response variance; it had not been tested prospectively.",
  "The registrational study design incorporating stratification was finalised in December 2022.",
  "The plasma surrogate's limits were characterised: it understates tissue occupancy by 18 to 34 percentage points in high-soluble-target patients.",
  "No published antibody of this epitope class had reached registrational study, so the stratification approach had no external precedent.",
 ],
 advance_facts=[
  "Target: prospective confirmation that stratified dosing brings tissue occupancy above the response threshold in the identified subgroup.",
  "Target: establish whether the cut-off is robust to assay variability across sites, since a selection strategy depends on a transferable assay.",
  "Target: codify the engagement-response and sink model so that it can be reused for other antibodies against sink-bearing targets.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the retrospectively derived cut-off performs prospectively, or is an artefact of the development dataset.",
   "why_not_readily_deducible": "Retrospective cut-offs commonly fail prospectively; only a prospective test answers it."},
  {"uncertainty": "Whether the soluble target assay transfers across sites with enough precision to support a dosing decision.",
   "why_not_readily_deducible": "Inter-laboratory variability for this assay had not been measured, and the cut-off's margin was narrow."},
  {"uncertainty": "Whether the sink model generalises beyond this target.",
   "why_not_readily_deducible": "Generalisation depends on whether sink kinetics are target specific, which required comparison against a second target."},
 ],
 work_chronology=[
  {"date": "February 2023", "activity": "Prospective stratified dosing cohort, 34 patients enrolled by assay-defined stratum.", "result": "Tissue occupancy above the 80% threshold in 29 of 34 (85%) against 64% in the historical unstratified comparison."},
  {"date": "March 2023", "activity": "Inter-laboratory assay transfer study across 6 sites with shared samples.", "result": "Inter-site coefficient of variation 14%; at the defined cut-off this gave a misclassification rate of 8%, which was judged acceptable with a confirmatory repeat rule."},
  {"date": "May 2023", "activity": "Analysis of the 5 patients who remained below threshold despite stratified dosing.", "result": "All 5 had an additional clearance mechanism identified as anti-drug antibody formation, at a rate of 6% overall - consistent with the 4% in vitro T-cell prediction from 2020."},
  {"date": "June 2023", "activity": "Sink model generalisation test against a second internal target with a soluble form.", "result": "Model structure transferred; sink parameters differed by a factor of 4, so the structure generalises but parameters must be fitted per target. Documented as such."},
  {"date": "August 2023", "activity": "Codification of the engagement-response and sink modelling approach for internal reuse.", "result": "Approach documented with its assumptions and the parameter-fitting requirement; adopted by the conjugate and engager programmes."},
  {"date": "September 2023", "activity": "Project closure review, 22 September 2023.", "result": "All scientific questions resolved; the registrational programme continues as a confirmatory study with no unresolved technological uncertainty."},
 ],
 outcome_and_boundary=[
  "Resolved: prospective confirmation of stratified dosing (occupancy above threshold in 29 of 34), assay transferability (8% misclassification with a repeat rule), the residual non-responders explained by anti-drug antibody formation at 6%, and generalisation of the sink model structure.",
  "R&D on this project ended at the September 2023 closure review, when the knowledge was codified.",
  "Explicitly excluded from FY2023 and all later years: registrational study conduct, regulatory submission and approval activity, launch preparation, commercial manufacturing, and post-approval commitments. No cost is claimed on this project after FY2023.",
 ],
)

# ============================================================ VEL-2018-003
BLURB["VEL-2018-003"] = ("CANDLEWICK quantitative tissue image analysis: algorithms that score tissue images "
 "reproducibly across scanners and staining protocols, where inter-pathologist agreement set the limit on trial "
 "endpoints.")
PEOPLE["VEL-2018-003"] = [MARCH, HALL, DESH, NANDS]
FIELD["VEL-2018-003"] = ("Computer science and biology: image analysis and computational pathology - reproducible "
 "automated scoring of tissue biomarkers across scanners and stains")

STAGE[("VEL-2018-003", 2022)] = ("With single-marker scoring solved in 2021, the project moved to multi-marker "
 "spatial relationships, which single-marker scoring cannot represent. A spatial feature set predicted response "
 "better than marker intensity alone, raising the concordance index from 0.61 to 0.71.")
DETAIL[("VEL-2018-003", 2022)] = dict(
 dates="Continuing, full year. Spatial analysis as the year's question.",
 baseline_facts=[
  "Position entering FY2022: automated single-marker scoring achieved agreement with a consensus pathologist panel of kappa 0.86 across three scanner types and two stains (2021 result), against an inter-pathologist baseline of kappa 0.6.",
  "Single-marker intensity scoring predicted response with a concordance index of 0.61 in the company's own trial datasets - better than chance but weak.",
  "Published computational pathology in 2021-22 was moving from intensity scoring to spatial statistics, but reported spatial features were mostly descriptive, with no validated predictive use in trials.",
  "Multiplexed staining was available in-house for up to five markers but registration between serial sections introduced errors of 8 to 20 micrometres, comparable to cell dimensions.",
  "Convolutional models were established for segmentation by 2022; attention-based architectures were available but their benefit on tissue images was unproven.",
  "No reference standard existed for spatial features, because pathologists do not score them manually.",
 ],
 advance_facts=[
  "Target: a spatial feature set that predicts response with a concordance index above 0.70, materially better than intensity scoring.",
  "Target: section registration error below 5 micrometres, without which cell-level spatial features are not meaningful.",
  "Target: establish reproducibility of spatial features across scanners and stain batches, since no manual reference standard can be used to validate them.",
 ],
 uncertainties=[
  {"uncertainty": "Whether spatial relationships between markers carry predictive information beyond marker abundance.",
   "why_not_readily_deducible": "Spatial features correlate with abundance; separating their contribution required careful statistical design on datasets that had to be assembled."},
  {"uncertainty": "Whether section registration can be made accurate enough for cell-level features.",
   "why_not_readily_deducible": "Tissue deformation between sections is non-rigid and its magnitude for these tissue types was unmeasured."},
  {"uncertainty": "How to validate features that have no manual reference standard.",
   "why_not_readily_deducible": "This is a methodological problem with no published solution: conventional validation against pathologist scores is impossible."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Non-rigid registration method developed with landmark-based validation on 120 section pairs.", "result": "Registration error reduced from 14 to 4.1 micrometres median, meeting the target; 7% of section pairs failed and were excluded by an automated quality rule."},
  {"date": "April 2022", "activity": "Spatial feature extraction (neighbourhood composition, clustering statistics, distance distributions) on 318 cases with known outcome.", "result": "41 features computed; 9 survived stability filtering across scanners."},
  {"date": "June 2022", "activity": "Predictive modelling with abundance features included as covariates, to isolate the spatial contribution.", "result": "Concordance index 0.71 with spatial features against 0.61 for abundance alone; the improvement held when abundance was forced into the model first."},
  {"date": "August 2022", "activity": "Reproducibility assessment using a synthetic-tissue phantom and replicate staining, as a substitute for a manual reference standard.", "result": "Phantom approach gave feature-level coefficients of variation of 6 to 22%; the three most predictive features were all below 10%, which justified their use."},
  {"date": "October 2022", "activity": "Attention-based architecture compared with the convolutional baseline on the same data.", "result": "Concordance index 0.72 against 0.71: no meaningful benefit, and the result was recorded as a negative finding to avoid repeating the work."},
  {"date": "December 2022", "activity": "Prospective lock of the feature set and model for use in the FY2023 biomarker panel work.", "result": "Model locked with documented stability limits; the next question identified as whether the features transfer to a different tissue type."},
 ],
 outcome_and_boundary=[
  "Resolved: registration accuracy (4.1 micrometres median), the predictive value of spatial features (concordance index 0.71 against 0.61), and a phantom-based validation approach for features with no manual reference standard.",
  "Recorded negative result: attention-based architectures gave no benefit over the convolutional baseline on this data.",
  "Open and carried into FY2023: transfer of the spatial feature set to other tissue types.",
  "Excluded: routine image analysis services for ongoing trials, scanner purchase and maintenance, and the slide-scanning operation itself.",
 ],
)

STAGE[("VEL-2018-003", 2023)] = ("Spatial feature transfer to a second tissue type failed initially, which exposed "
 "a stain-dependence not seen in single-marker work; a normalisation method restored most of the performance. The "
 "project also began the work needed for the oncology biomarker panel.")
DETAIL[("VEL-2018-003", 2023)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2023: spatial feature set predicting response at a concordance index of 0.71 in one tissue type, with registration error of 4.1 micrometres and phantom-based reproducibility of 6 to 22% by feature.",
  "Single-marker scoring transfers across scanners and stains at kappa 0.86, so stain dependence had not been expected to be a problem for spatial features.",
  "Attention-based architectures had been shown in October 2022 to give no benefit on this data.",
  "The oncology biomarker panel project, starting in 2023, required spatial features as one of its inputs.",
  "Published computational pathology work in 2023 reported transfer failures between cohorts but rarely diagnosed their cause.",
  "Multiplexed staining batch variation had been characterised for intensity but not for spatial statistics.",
 ],
 advance_facts=[
  "Target: spatial feature transfer to a second tissue type with a concordance index above 0.65, which would establish the approach as general rather than cohort specific.",
  "Target: diagnose and correct the cause of any transfer failure, rather than refitting the model, since refitting gives no transferable knowledge.",
  "Target: a stain normalisation method validated for spatial as well as intensity features.",
 ],
 uncertainties=[
  {"uncertainty": "Whether spatial features are intrinsically tissue specific or whether transfer failure reflects technical variation.",
   "why_not_readily_deducible": "The two explanations predict the same failure; distinguishing them required controlled staining experiments across tissue types."},
  {"uncertainty": "Whether intensity-based stain normalisation is adequate for spatial features, which depend on segmentation boundaries rather than mean intensity.",
   "why_not_readily_deducible": "Segmentation sensitivity to stain variation had not been quantified."},
  {"uncertainty": "Whether the phantom validation approach developed in 2022 is sensitive to stain-driven failures.",
   "why_not_readily_deducible": "The phantom was designed for scanner variation, and its coverage of staining chemistry was unknown."},
 ],
 work_chronology=[
  {"date": "February 2023", "activity": "Applied the locked feature set to a second tissue type, 146 cases.", "result": "Concordance index 0.54, barely better than chance: transfer failed."},
  {"date": "March 2023", "activity": "Diagnostic experiment: the same tissue stained in three batches and scanned on three scanners, with feature stability measured.", "result": "Stain batch accounted for 71% of feature variance in the new tissue type against 19% in the original: stain dependence identified as the cause, not tissue biology."},
  {"date": "May 2023", "activity": "Segmentation sensitivity analysis to stain variation.", "result": "Segmentation boundary position shifted by up to 1.9 micrometres with stain batch, which propagated into neighbourhood features - the mechanism identified."},
  {"date": "July 2023", "activity": "Developed a segmentation-level stain normalisation method and validated it on the three-batch dataset.", "result": "Stain-driven feature variance fell from 71% to 23%; boundary shift reduced to 0.6 micrometres."},
  {"date": "September 2023", "activity": "Re-tested transfer to the second tissue type with normalisation applied.", "result": "Concordance index 0.68, meeting the target and establishing that the approach is general once stain effects are controlled."},
  {"date": "November 2023", "activity": "Extended the phantom to cover staining chemistry, then re-validated the feature set.", "result": "Phantom now detects stain-driven failures; two of the nine retained features were found unstable and were dropped."},
 ],
 outcome_and_boundary=[
  "Resolved: the transfer failure was diagnosed (stain batch driving 71% of feature variance through segmentation boundary shifts) and corrected by a segmentation-level normalisation method, giving a concordance index of 0.68 in a second tissue type.",
  "Resolved: the validation phantom extended to staining chemistry, which removed two unstable features.",
  "Open and carried into FY2024: whether the method supports prospective patient selection, which the biomarker panel project takes forward.",
  "Excluded: routine trial image analysis, slide preparation and scanning operations, and the external staining service used for the batch experiments beyond the experimental runs.",
 ],
)

STAGE[("VEL-2018-003", 2024)] = ("The project's question became prospective selection: whether the spatial model "
 "can assign patients to treatment in real time, which requires turnaround within 72 hours and calibrated "
 "uncertainty. Turnaround was achieved at 41 hours, but calibration was poor in one tissue type.")
DETAIL[("VEL-2018-003", 2024)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2024: spatial feature model with a concordance index of 0.71 and 0.68 in two tissue types after segmentation-level stain normalisation; registration error 4.1 micrometres; seven stable features retained.",
  "Prospective selection requires a decision within 72 hours of biopsy, against the research pipeline's then-current turnaround of 9 days.",
  "Model outputs were point predictions; no uncertainty estimate was produced, which is inadequate for assigning individual patients.",
  "Published computational pathology selection assays in 2024 reported turnaround of 5 to 14 days, and uncertainty calibration was rarely addressed.",
  "The 2023 normalisation method requires a reference stain panel to be run alongside each batch, which adds laboratory time.",
  "The biomarker panel project needed the image model's output as one input to its multi-analyte score.",
 ],
 advance_facts=[
  "Target: a pipeline giving a calibrated selection decision within 72 hours of biopsy receipt, well inside published turnaround.",
  "Target: predictive intervals whose stated 80% coverage contains the observed outcome at least 75% of the time, so that borderline cases can be identified rather than forced.",
  "Target: establish whether the normalisation reference panel can be reduced without losing stain control, since it is the main time cost.",
 ],
 uncertainties=[
  {"uncertainty": "Whether model uncertainty can be calibrated for a feature-based spatial model, where the dominant error source is segmentation rather than classification.",
   "why_not_readily_deducible": "Standard calibration methods assume classification noise; propagating segmentation uncertainty through spatial features had no published treatment."},
  {"uncertainty": "Whether turnaround can be compressed without reducing stain control.",
   "why_not_readily_deducible": "The trade-off between reference panel size and normalisation quality was unquantified."},
  {"uncertainty": "Whether calibration transfers between tissue types, given that the 2023 work showed features behave differently.",
   "why_not_readily_deducible": "Calibration depends on the error structure, which differed between the tissue types for reasons not yet understood."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Segmentation uncertainty propagation method developed: boundary uncertainty sampled and pushed through the feature computation.", "result": "Produced predictive intervals; initial 80% intervals had 58% coverage, badly over-confident."},
  {"date": "April 2024", "activity": "Calibration work using a held-out set and a recalibration step applied to the propagated intervals.", "result": "Coverage improved to 79% in the first tissue type; 63% in the second, where it remained over-confident."},
  {"date": "June 2024", "activity": "Investigation of the second tissue type's calibration failure.", "result": "A subset of cases with low cellularity dominated the error; excluding them by a quality rule raised coverage to 77% at the cost of 11% of cases being returned as uninformative."},
  {"date": "August 2024", "activity": "Turnaround compression: reference panel reduced from 8 to 3 slides and the pipeline parallelised.", "result": "Turnaround 41 hours; stain-driven feature variance rose from 23% to 29%, which was within the tolerance established by the phantom."},
  {"date": "October 2024", "activity": "End-to-end prospective pilot on 58 cases with decisions issued within the time window.", "result": "54 of 58 decisions within 72 hours; 6 returned as uninformative under the quality rule; agreement with the retrospective model 94%."},
  {"date": "December 2024", "activity": "Documentation and handover of the pipeline to the biomarker panel project.", "result": "Calibration limits and the uninformative-case rate documented as part of the deliverable."},
 ],
 outcome_and_boundary=[
  "Resolved: turnaround (41 hours against a 72-hour requirement), uncertainty propagation and calibration in the first tissue type (79% coverage), and the low-cellularity failure mode in the second (77% coverage with 11% of cases returned uninformative).",
  "Open and carried into FY2025: reducing the uninformative-case rate, which depends on sample quality rather than algorithm design.",
  "Excluded: routine prospective analysis for trials once the pipeline is in service, scanner and laboratory operations, and the information-technology infrastructure costs of the pipeline.",
 ],
)

STAGE[("VEL-2018-003", 2025)] = ("The project's final year in this dataset addressed the uninformative-case rate "
 "and whether the model's spatial features can be learned directly from images rather than hand-engineered. The "
 "learned representation matched the engineered features but did not beat them, which is recorded as a negative "
 "result, and the project closed in November 2025.")
DETAIL[("VEL-2018-003", 2025)] = dict(
 dates="Continuing to closure in November 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: prospective pipeline with 41-hour turnaround, calibrated intervals at 79% and 77% coverage in two tissue types, and 11% of cases returned as uninformative on a cellularity quality rule.",
  "The seven retained spatial features are hand-engineered; whether a learned representation would do better was untested in this setting.",
  "Published work in 2024-25 reported learned representations outperforming engineered features on large public cohorts, but those cohorts are far larger than Veltrane's 464 annotated cases.",
  "The uninformative-case rate is driven by sample cellularity, which is a tissue-acquisition property rather than an algorithmic one.",
  "Stain-driven feature variance is 29% with the reduced three-slide reference panel, within the phantom's tolerance.",
  "Concordance indices are 0.71 and 0.68 in the two tissue types.",
 ],
 advance_facts=[
  "Target: reduce the uninformative-case rate below 6% without loss of calibration, by extracting information from low-cellularity samples rather than rejecting them.",
  "Target: establish whether a learned representation trained on the available data size outperforms the engineered features, which determines the method's future direction.",
  "Target: codify the complete method, including its calibration behaviour and failure modes, as the project's deliverable.",
 ],
 uncertainties=[
  {"uncertainty": "Whether low-cellularity samples contain enough spatial information to support a calibrated decision at all.",
   "why_not_readily_deducible": "Information content at low cell counts had not been quantified; it is a statistical question about the specific features."},
  {"uncertainty": "Whether a learned representation can be trained usefully on 464 annotated cases, when published successes used tens of thousands.",
   "why_not_readily_deducible": "Sample-size requirements for this task were unknown; transfer from public cohorts might or might not compensate."},
  {"uncertainty": "Whether calibration survives if the representation is learned, since the error structure changes.",
   "why_not_readily_deducible": "Uncertainty propagation methods developed for the engineered pipeline do not apply directly to a learned one."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Information-content analysis of low-cellularity samples: features recomputed on down-sampled high-cellularity cases to simulate low counts.", "result": "Three of seven features remained stable below the cellularity threshold; four did not, which explained the failure and suggested a reduced-feature decision rule."},
  {"date": "April 2025", "activity": "Reduced-feature decision rule for low-cellularity cases, calibrated separately.", "result": "Uninformative rate fell from 11% to 5.2% with 76% interval coverage in the reduced-feature subgroup, meeting the target."},
  {"date": "June 2025", "activity": "Learned representation trained on 464 annotated cases with transfer from a public cohort, compared against the engineered features on a held-out set.", "result": "Concordance index 0.70 against 0.71 for engineered features: no improvement. Training without transfer gave 0.62."},
  {"date": "August 2025", "activity": "Investigated whether the learned representation captures different information, by combining both.", "result": "Combination gave 0.72, within the confidence interval of the engineered features alone; no meaningful complementarity. Recorded as a negative result."},
  {"date": "September 2025", "activity": "Calibration of the learned model for completeness.", "result": "80% interval coverage 68%; worse than the engineered pipeline, confirming the engineered route as the better choice at this data scale."},
  {"date": "November 2025", "activity": "Project closure and codification of the full method, including calibration behaviour, failure modes and the negative result on learned representations.", "result": "Method documented; routine use passes to the biomarker panel and the trial analysis function."},
 ],
 outcome_and_boundary=[
  "Resolved: the uninformative-case rate (5.2% with a reduced-feature rule at 76% coverage) and the question of learned versus engineered representations, answered negatively at this data scale (0.70 against 0.71, calibration worse).",
  "R&D ended with the November 2025 codification. Routine prospective analysis for trials from that point is service work and is excluded.",
  "Excluded: all routine image analysis for ongoing studies, scanning operations, infrastructure and the public-cohort data licence.",
  "Era note for the writer: in 2025, learned representations and foundation models for pathology are a live research topic; the honest finding here is that they did not beat engineered features on a 464-case dataset, and the brief must not be written as a success.",
 ],
)

# ============================================================ VEL-2018-004
BLURB["VEL-2018-004"] = ("Expression host and cell-line engineering to raise titre and product quality for "
 "difficult-to-express formats, particularly the bispecific and conjugate molecules.")
PEOPLE["VEL-2018-004"] = [LINDS, LINDQ, RAVE, KINV]
FIELD["VEL-2018-004"] = ("Biology and engineering: cell biology and bioprocess engineering - host-cell and "
 "cell-line engineering for difficult-to-express protein formats")

STAGE[("VEL-2018-004", 2018)] = ("The project began by characterising why the bispecific constructs expressed at "
 "under 1 gram per litre when conventional antibodies reach 2 to 3. Secretion capacity was ruled out and the "
 "limitation localised to assembly, with titre reaching 1.1 grams per litre by year end.")
DETAIL[("VEL-2018-004", 2018)] = dict(
 dates="Project opened April 2018; continuing at year end.",
 baseline_facts=[
  "Veltrane's conventional antibody platform reached 2 to 3 grams per litre in fed-batch culture in 2018.",
  "The bispecific constructs then in development expressed at 0.3 to 1.1 grams per litre, and the cause was unknown.",
  "Published host engineering of the period targeted secretion capacity, folding chaperones and apoptosis resistance, with reported titre gains of 20 to 80% for conventional products.",
  "No published host engineering addressed multi-chain assembly specifically, because the problem is particular to engineered formats.",
  "In-house capability for host modification existed but had been used only for selection-marker and productivity purposes, not for pathway engineering.",
  "Clone-to-clone titre variation in-house was about threefold, which masked modest engineering effects and required larger clone panels than were customary.",
 ],
 advance_facts=[
  "Target: establish which cellular capacity limits difficult-format expression, distinguishing folding, assembly, secretion and degradation.",
  "Target: titre above 1.5 grams per litre for a bispecific construct, approaching the conventional platform.",
  "Target: reduce clone-to-clone variation below twofold, so that engineering effects can be measured at all.",
 ],
 uncertainties=[
  {"uncertainty": "Which cellular capacity limits expression of multi-chain engineered formats.",
   "why_not_readily_deducible": "The candidate limitations produce similar titre outcomes; separating them required pulse-chase and intermediate quantification methods that had to be established for these constructs."},
  {"uncertainty": "Whether clone-to-clone variation reflects integration site, copy number or a cellular phenotype.",
   "why_not_readily_deducible": "All three vary together in a standard clone panel and had never been separated in-house."},
  {"uncertainty": "Whether published host engineering targets help for assembly-limited products.",
   "why_not_readily_deducible": "Published gains were for secretion-limited conventional products; whether the limitation is shared could not be assumed."},
 ],
 work_chronology=[
  {"date": "May 2018", "activity": "Established pulse-chase and intracellular intermediate quantification for the bispecific constructs.", "result": "Methods working with 12% precision; unassembled heavy chain detected intracellularly at 3 to 8% of total product-related protein."},
  {"date": "July 2018", "activity": "Capacity discrimination experiment: folding chaperone, secretion and degradation markers measured across 6 constructs spanning the titre range.", "result": "Degradative response markers correlated with low titre (R-squared 0.74); secretion capacity markers did not (R-squared 0.11). Secretion ruled out."},
  {"date": "August 2018", "activity": "Clone variation decomposition: 48 clones characterised for copy number, integration site and phenotype.", "result": "Copy number explained 31% of titre variance, integration site 22%, and a cellular phenotype 29%; the phenotype component had not been expected and was traced to differences in degradative response."},
  {"date": "October 2018", "activity": "Tested three published host engineering targets (two chaperones and an apoptosis-resistance modification) on a bispecific construct.", "result": "Chaperone modifications gave 8 and 11% titre gains, far below the published 20 to 80% for conventional products; apoptosis resistance gave 4%. Consistent with an assembly rather than folding or survival limitation."},
  {"date": "November 2018", "activity": "Targeted modification of the degradative response pathway, 4 variants.", "result": "Best variant raised titre from 0.74 to 1.1 grams per litre, a 49% gain, with no change in product quality attributes measured."},
  {"date": "December 2018", "activity": "Clone selection protocol revised to screen on the degradative phenotype as well as titre.", "result": "Clone-to-clone variation in the new panel 1.9-fold against 3.1-fold previously, meeting the target."},
 ],
 outcome_and_boundary=[
  "Resolved: the limitation is assembly-linked degradation, not secretion or folding (degradative markers R-squared 0.74 against 0.11 for secretion); clone variation decomposed and reduced to 1.9-fold; titre raised 49% to 1.1 grams per litre.",
  "Not resolved: the 1.5 grams per litre target.",
  "Carried into FY2019: further pathway engineering and whether gains hold in fed-batch at scale.",
  "Excluded: routine cell-line generation for development programmes, which is claimed in those programmes or excluded as a service, and the cell-banking facility costs.",
 ],
)

STAGE[("VEL-2018-004", 2019)] = ("Pathway engineering raised bispecific titre to 1.2 grams per litre at constant "
 "pairing fidelity and, in combination with the platform project's staged expression, broke the apparent trade-off "
 "between fidelity and titre. Fed-batch behaviour at 200 litres was characterised for the first time.")
DETAIL[("VEL-2018-004", 2019)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2019: assembly-linked degradation identified as the limitation; best engineered host raising bispecific titre from 0.74 to 1.1 grams per litre; clone-to-clone variation 1.9-fold.",
  "Published host engineering targets gave only 4 to 11% in this system, against 20 to 80% reported for conventional products.",
  "The platform project's second-generation interface variants expressed at 0.18 to 0.31 grams per litre, with a strong inverse relationship between pairing fidelity and titre (R-squared 0.71).",
  "All host engineering results to date were from shake-flask culture; fed-batch and scale behaviour were unknown.",
  "Degradative response markers correlated with low titre at R-squared 0.74 and were used as a selection criterion from December 2018.",
  "Product quality attributes had been unaffected by host modification so far, but only a limited attribute panel had been measured.",
 ],
 advance_facts=[
  "Target: titre above 1.5 grams per litre for a high-fidelity bispecific construct, which would break the fidelity-titre trade-off.",
  "Target: demonstrate that host engineering gains hold in fed-batch culture at 200 litre scale.",
  "Target: establish that the modifications do not shift product quality attributes, across a full attribute panel.",
 ],
 uncertainties=[
  {"uncertainty": "Whether relieving assembly-linked degradation allows high-fidelity constructs to express, or whether their low titre has a different cause.",
   "why_not_readily_deducible": "High-fidelity constructs had not been tested in the engineered host; the causes could differ because the interface mutations change assembly thermodynamics."},
  {"uncertainty": "Whether host modifications that work in shake flask persist under fed-batch nutrient and metabolite conditions.",
   "why_not_readily_deducible": "Engineered phenotypes are known sometimes to be condition dependent, and this pathway's behaviour under fed-batch stress was unknown."},
  {"uncertainty": "Whether increased assembly throughput changes product quality attributes such as glycosylation or charge variants.",
   "why_not_readily_deducible": "Faster assembly could change residence time in processing compartments, with unpredictable quality consequences."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Second-round pathway engineering: 7 additional modifications tested singly and in combination.", "result": "Best combination raised titre to 1.4 grams per litre on the standard construct; two modifications were antagonistic, which was unexpected and documented."},
  {"date": "April 2019", "activity": "Tested the engineered host with the platform's high-fidelity constructs.", "result": "A construct giving 0.22 grams per litre in the parental host gave 0.91 in the engineered host, a fourfold gain - far larger than for the standard construct, indicating the limitation was indeed shared."},
  {"date": "June 2019", "activity": "Fed-batch characterisation at 2 litre scale with metabolite profiling.", "result": "Gains persisted in fed-batch; titre 1.6 grams per litre on the standard construct, above target. One modification lost effect at high lactate, which was controlled by feed strategy."},
  {"date": "August 2019", "activity": "Full product quality attribute panel on material from the engineered and parental hosts.", "result": "Glycosylation profile shifted slightly (afucosylation 4.1% against 3.2%); charge variants and aggregation unchanged. The shift was characterised and judged acceptable, with the mechanism attributed to faster transit."},
  {"date": "October 2019", "activity": "Joint 200 litre campaign with the platform project using the best host and staged expression.", "result": "1.2 grams per litre at 6.4% mispairing: the trade-off broken, and both the fidelity and titre needed for development achieved simultaneously for the first time."},
  {"date": "December 2019", "activity": "Stability of the engineered phenotype over 80 generations.", "result": "Titre stable to generation 62, then declining by 14% by generation 80; a cell-age limit defined for development use."},
 ],
 outcome_and_boundary=[
  "Resolved: the fidelity-titre trade-off was broken (1.2 grams per litre at 6.4% mispairing at 200 litres); fed-batch persistence demonstrated with a feed-strategy caveat at high lactate; quality attribute impact characterised (afucosylation 4.1% against 3.2%); a cell-age limit established at generation 62.",
  "Not resolved: titre for the highest-fidelity constructs remains below the conventional platform.",
  "Carried into FY2020: host capacity for the next generation of constructs, and the glycosylation shift's consequences.",
  "Excluded: routine cell-line development for programmes, master cell bank manufacture, and the 200 litre campaign's material value.",
 ],
)

STAGE[("VEL-2018-004", 2020)] = ("The host engineering effort was redirected in part to the vaccine programme, "
 "where expression of the immunogen construct was limiting. For the biologics work, a glycosylation control "
 "modification resolved the 2019 afucosylation shift and titre reached 2.8 grams per litre at 200 litres.")
DETAIL[("VEL-2018-004", 2020)] = dict(
 dates="Continuing, full year; roughly a third of the group's effort redirected to the vaccine immunogen from April to October 2020.",
 baseline_facts=[
  "Position entering FY2020: engineered host giving 1.2 grams per litre at 6.4% mispairing at 200 litres; afucosylation shifted from 3.2% to 4.1% by the modifications; cell-age limit at generation 62.",
  "One host modification lost effect at high lactate, controlled by feed strategy.",
  "The vaccine immunogen construct expressed at 0.4 grams per litre in the parental host in March 2020, which was insufficient for the programme's timelines.",
  "Published host engineering for glycosylation control existed for afucosylation enhancement, not suppression, so the required direction was the opposite of the literature.",
  "Antibody charge variant and aggregation behaviour were unchanged by the modifications as of 2019.",
  "No data existed on whether the engineered host supports the structurally different vaccine immunogen.",
 ],
 advance_facts=[
  "Target: restore afucosylation to the parental range (within 0.5 percentage points) without losing titre, which the published literature does not address in this direction.",
  "Target: titre above 2.5 grams per litre for the platform's third-generation bispecific construct.",
  "Target: establish whether the assembly-focused host engineering transfers to a structurally unrelated multimeric immunogen.",
 ],
 uncertainties=[
  {"uncertainty": "Whether afucosylation can be suppressed without reducing the assembly throughput that the titre gains depend on.",
   "why_not_readily_deducible": "The mechanism linking faster transit to afucosylation was inferred, not established, so the intervention point was unclear."},
  {"uncertainty": "Whether an assembly-limited phenotype helps a multimeric immunogen whose assembly chemistry is entirely different.",
   "why_not_readily_deducible": "The immunogen assembles through a different mechanism; whether the same cellular capacity is limiting could not be assumed."},
  {"uncertainty": "Whether gains hold with the feed strategies required at 200 litres for a high-density process.",
   "why_not_readily_deducible": "The lactate sensitivity identified in 2019 might recur under different feed regimes."},
 ],
 work_chronology=[
  {"date": "February 2020", "activity": "Mechanism work on the afucosylation shift: transit-time measurement and enzyme-level quantification.", "result": "Enzyme substrate availability, not transit time, was responsible; the 2019 interpretation was wrong, and the correct target was identified."},
  {"date": "April 2020", "activity": "Substrate-availability modification tested, 5 variants; group partly redirected to the vaccine immunogen.", "result": "Afucosylation restored to 3.4% with titre unchanged: the quality shift resolved."},
  {"date": "June 2020", "activity": "Vaccine immunogen expression in the engineered host.", "result": "Titre 1.1 grams per litre against 0.4 in the parental host, a 175% gain - the assembly-capacity engineering transferred to a structurally unrelated multimeric product, which was not expected."},
  {"date": "August 2020", "activity": "Mechanism check on the immunogen: intermediate accumulation and degradative markers.", "result": "Same degradative pathway implicated, explaining the transfer and generalising the finding beyond antibody formats."},
  {"date": "September 2020", "activity": "High-density fed-batch development for the third-generation bispecific at 200 litres.", "result": "Titre 2.8 grams per litre at 4.1% mispairing; lactate sensitivity did not recur under the revised feed."},
  {"date": "December 2020", "activity": "Year-end review and stability check of the combined modifications.", "result": "Phenotype stable to generation 58, slightly worse than the previous host; a tighter cell-age limit was set."},
 ],
 outcome_and_boundary=[
  "Resolved: the afucosylation shift (restored to 3.4%, with the mechanism corrected to substrate availability), titre target met (2.8 grams per litre at 200 litres), and transfer of the engineering to a structurally unrelated immunogen (175% gain), with the shared mechanism demonstrated.",
  "Not resolved: the cell-age limit tightened to generation 58, which constrains campaign length.",
  "Carried into FY2021: cell-age stability and host capacity for the conjugate programme's constructs.",
  "Excluded: vaccine drug-substance process development and manufacture, which is claimed under the vaccine process project; master cell bank manufacture; and routine cell-line generation.",
 ],
)

STAGE[("VEL-2018-004", 2021)] = ("Cell-age stability was traced to a silencing mechanism and extended to "
 "generation 96. Host capacity for conjugate-bearing antibodies was characterised, where an unexpected sensitivity "
 "to the conjugation-handle mutation appeared.")
DETAIL[("VEL-2018-004", 2021)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2021: engineered host giving 2.8 grams per litre at 4.1% mispairing at 200 litres with afucosylation at 3.4%; phenotype stable only to generation 58.",
  "The assembly-capacity engineering had been shown to transfer to a structurally unrelated multimeric immunogen (175% titre gain) through the same degradative pathway.",
  "The conjugate programme's antibodies carry a site-specific conjugation handle introduced by mutation, whose effect on expression was unknown.",
  "Published cell-line stability work attributed titre decline variously to silencing, copy-number loss and clonal drift, with no general diagnostic method.",
  "Campaign length requirements for commercial manufacture imply stability to about generation 90.",
  "Clone-to-clone variation was 1.9-fold under the revised selection protocol.",
 ],
 advance_facts=[
  "Target: phenotype and titre stability to generation 90, which the commercial campaign requires and the current host does not provide.",
  "Target: establish whether the engineered host supports conjugation-handle-bearing antibodies at development titres.",
  "Target: a diagnostic method distinguishing silencing from copy-number loss, which the published literature lacks.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the titre decline with cell age is silencing, copy-number loss or clonal drift.",
   "why_not_readily_deducible": "All three produce the same titre trajectory; no published diagnostic separated them, so one had to be developed."},
  {"uncertainty": "Whether the conjugation handle interferes with assembly or with secretion.",
   "why_not_readily_deducible": "The handle mutation sits near the assembly interface in some designs and not others, and the structural consequence was not predictable."},
  {"uncertainty": "Whether stabilising the phenotype compromises the titre gains, since the two might depend on the same regulatory flexibility.",
   "why_not_readily_deducible": "The regulatory mechanism maintaining the engineered phenotype was not characterised."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Developed a diagnostic combining methylation profiling of the integration locus with digital copy-number measurement.", "result": "Methylation at the engineered locus rose from 7% to 46% by generation 80 while copy number was unchanged: silencing confirmed as the mechanism."},
  {"date": "April 2021", "activity": "Tested three insulator and locus-selection strategies to resist silencing, 24 clones.", "result": "Best strategy held methylation below 12% to generation 96; titre decline 3% against 14% previously."},
  {"date": "June 2021", "activity": "Conjugation-handle antibodies expressed in the engineered host, 6 constructs with handles at different positions.", "result": "Four expressed at 1.9 to 2.6 grams per litre; two at 0.4 and 0.6, both with handles within 8 angstroms of the assembly interface - a structural rule emerged."},
  {"date": "August 2021", "activity": "Verified the structural rule by designing two new handle positions predicted to be tolerated.", "result": "Both expressed above 2.2 grams per litre, confirming the rule prospectively and giving the conjugate programme a design constraint."},
  {"date": "October 2021", "activity": "Confirmed stability and titre of the insulated host at 200 litres across a simulated full campaign.", "result": "Titre 2.7 grams per litre at generation 92 against 2.8 at generation 20: stability target met."},
  {"date": "December 2021", "activity": "Checked that the insulation strategy did not alter product quality attributes.", "result": "All attributes within the ranges established in 2020; no change detected."},
 ],
 outcome_and_boundary=[
  "Resolved: the cell-age mechanism (silencing, diagnosed by a new methylation plus copy-number method) and its mitigation to generation 96; conjugation-handle tolerance reduced to a prospective structural rule (handles within 8 angstroms of the assembly interface fail).",
  "Open: host capacity for the tri-specific constructs, which do not yet exist.",
  "Excluded: master and working cell bank manufacture, routine cell-line development for programmes, and the conjugate programme's own chemistry work.",
 ],
)

STAGE[("VEL-2018-004", 2023)] = ("In the restructuring year the project's question was product quality rather than "
 "titre: whether charge-variant and glycosylation profiles could be held within a tighter range than the installed "
 "process allowed, which the site consolidation made urgent. Charge-variant spread was cut by 40% through host "
 "engineering rather than process control.")
DETAIL[("VEL-2018-004", 2023)] = dict(
 dates="Continuing, full year; budget reduced from June 2023.",
 baseline_facts=[
  "Position entering FY2023: engineered, insulated host giving 2.7 to 2.8 grams per litre stable to generation 92, with afucosylation at 3.4% and a prospective rule for conjugation-handle placement.",
  "Charge-variant spread in the installed process was 9 to 14% acidic species, wider than the 6 to 9% range the transferred processes needed to meet after site consolidation.",
  "Charge variants were conventionally controlled by downstream processing and culture conditions; host-level control was not described in the published literature for this attribute.",
  "The Harbury Lea closure and consolidation of processes onto remaining sites meant some processes would run on equipment with different mass-transfer behaviour, which was known to shift charge variants.",
  "Published work in 2022-23 attributed acidic species variously to glycation, deamidation and sialylation, with the dominant route differing by product.",
  "Quality attribute measurement precision in-house was 0.8 percentage points on acidic species.",
 ],
 advance_facts=[
  "Target: hold acidic charge-variant species within a 6 to 9% range through host-level control, independent of the process equipment, which no published work achieves.",
  "Target: identify which chemical route dominates acidic species formation for Veltrane's antibody formats, rather than assuming.",
  "Target: demonstrate that the host-level control holds across two different equipment configurations.",
 ],
 uncertainties=[
  {"uncertainty": "Which chemical route dominates acidic species formation in these products.",
   "why_not_readily_deducible": "The routes produce species with overlapping analytical behaviour; distinguishing them required method development on the specific products."},
  {"uncertainty": "Whether host-level engineering can control an attribute conventionally governed by process conditions.",
   "why_not_readily_deducible": "The intracellular contribution to acidic species formation had not been quantified; it might be small relative to the extracellular contribution."},
  {"uncertainty": "Whether host-level control is robust to the equipment differences that the site consolidation imposes.",
   "why_not_readily_deducible": "Equipment effects act through dissolved gas and shear, whose interaction with the intracellular route was unknown."},
 ],
 work_chronology=[
  {"date": "February 2023", "activity": "Developed a route-attribution method combining enzymatic treatment with high-resolution mass spectrometry on 4 products.", "result": "Glycation accounted for 54 to 68% of acidic species across the products, far more than expected; deamidation 18 to 31%."},
  {"date": "April 2023", "activity": "Tested whether intracellular versus extracellular glycation dominates, using controlled glucose exposure experiments.", "result": "61% of glycation occurred extracellularly in the culture, which limited how much host engineering could achieve and reframed the problem."},
  {"date": "June 2023", "activity": "Combined approach: host modification reducing intracellular glycation plus a glucose control strategy, 8 conditions.", "result": "Acidic species spread reduced from 9 to 14% down to 7 to 10%: a 40% reduction in spread, meeting most of the target."},
  {"date": "August 2023", "activity": "Robustness test across two equipment configurations representing the consolidated sites.", "result": "Spread 7 to 10% on one configuration and 8 to 11% on the other: the control was largely but not entirely equipment independent."},
  {"date": "October 2023", "activity": "Investigated the residual equipment difference.", "result": "Attributed to dissolved carbon dioxide affecting culture pH and so glycation rate; a pH control adjustment removed most of the difference, giving 7 to 10% on both."},
  {"date": "November 2023", "activity": "Confirmation runs and handover to the comparability work supporting the site consolidation.", "result": "Target range achieved on both configurations; the knowledge fed directly into the transfer comparability project."},
 ],
 outcome_and_boundary=[
  "Resolved: the dominant route for acidic species (glycation, 54 to 68%, of which 61% extracellular), a combined host and glucose control strategy cutting the spread by 40% to 7 to 10%, and the residual equipment difference attributed to dissolved carbon dioxide and corrected.",
  "Open and carried into FY2024: tighter charge-variant control in downstream processing, which the purification project takes up.",
  "Excluded: the site consolidation's engineering and qualification work, process validation batches, and the regulatory comparability submissions.",
 ],
)

STAGE[("VEL-2018-004", 2024)] = ("The project supported the conjugate and tri-specific programmes, characterising "
 "host capacity for tri-specific sequential assembly and finding that the modifications that help bispecific "
 "assembly give little benefit for three chains, which redirected the platform's 2025 strategy.")
DETAIL[("VEL-2018-004", 2024)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2024: insulated engineered host giving 2.7 to 2.8 grams per litre stable to generation 92, with charge-variant spread controlled to 7 to 10% and afucosylation at 3.4%.",
  "The platform project's tri-specific constructs expressed at 1.4 grams per litre with 6.8% total mispaired species, and the second assembly event had been identified as rate limiting.",
  "The existing host modifications target general assembly-linked degradation and were developed for two-chain assembly.",
  "No published host engineering addresses sequential multi-chain assembly, which is specific to tri-specific and higher-order formats.",
  "The conjugate programme's second payload class required a different handle position, whose expression behaviour was unknown.",
  "Proteomic capability for identifying assembly-pathway factors had been established in-house during 2023.",
 ],
 advance_facts=[
  "Target: establish whether existing host modifications help tri-specific assembly, and if not, identify the factors specific to sequential assembly.",
  "Target: titre above 2 grams per litre for a tri-specific construct, against 1.4 currently.",
  "Target: extend the conjugation-handle structural rule to the second payload class's handle requirements.",
 ],
 uncertainties=[
  {"uncertainty": "Whether sequential assembly is limited by the same cellular capacity as two-chain assembly.",
   "why_not_readily_deducible": "The rate-limiting step is different (the second assembly event), and whether the same factors act there was unknown."},
  {"uncertainty": "Which cellular factors mediate the second assembly event.",
   "why_not_readily_deducible": "The machinery for multi-chain assembly beyond conventional chaperones is not described in the literature; it had to be identified experimentally."},
  {"uncertainty": "Whether the handle rule derived for one payload class transfers to a chemically different handle.",
   "why_not_readily_deducible": "The second handle has different steric and electronic properties, so the 8 angstrom rule's basis might not apply."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Tri-specific expression in the engineered and parental hosts, 4 constructs.", "result": "Titre gain only 18% against 175% for the multimeric immunogen and 49% for bispecifics: the existing modifications give little benefit, answering the first question negatively."},
  {"date": "April 2024", "activity": "Proteomic analysis of tri-specific assembly intermediates to identify associated factors.", "result": "Six candidate factors enriched on the intermediate; three had no previously described role in protein assembly."},
  {"date": "June 2024", "activity": "Knockdown and overexpression screening of the six candidates.", "result": "Two factors raised titre by 31 and 44% individually; combined 52%, giving 2.1 grams per litre - the target met."},
  {"date": "August 2024", "activity": "Checked whether the new modifications affect mispairing as well as titre.", "result": "Mispaired species fell from 6.8% to 5.9%: a modest but real fidelity benefit, which informed the platform's 2025 approach."},
  {"date": "October 2024", "activity": "Second payload class handle positions tested, 7 constructs.", "result": "The 8 angstrom rule held for 5 of 7; two exceptions were traced to a charge interaction specific to the new handle, and the rule was refined to include a charge term."},
  {"date": "December 2024", "activity": "Stability and quality attribute check on the new tri-specific host.", "result": "Stable to generation 84, slightly below the 92 achieved for the bispecific host; charge variants and glycosylation within established ranges."},
 ],
 outcome_and_boundary=[
  "Resolved: existing modifications do not help sequential assembly (18% gain); two new assembly-associated factors identified and engineered, giving 2.1 grams per litre and a fidelity benefit (6.8% to 5.9% mispaired species); the handle rule refined with a charge term.",
  "Open and carried into FY2025: cell-age stability of the tri-specific host (generation 84 against a 90 requirement).",
  "Excluded: routine cell-line development, cell bank manufacture, and the conjugate programme's chemistry.",
 ],
)

STAGE[("VEL-2018-004", 2025)] = ("The project's final year resolved tri-specific host stability to generation 94 "
 "and consolidated the host engineering knowledge into a documented set of host variants with stated capabilities. "
 "It closed in October 2025.")
DETAIL[("VEL-2018-004", 2025)] = dict(
 dates="Continuing to closure in October 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: tri-specific host giving 2.1 grams per litre with 5.9% mispaired species, stable only to generation 84 against a 90 requirement.",
  "Two assembly-associated factors specific to sequential assembly had been identified and engineered in 2024, including three factors with no previously described assembly role (two of which did not work).",
  "The bispecific host is stable to generation 96 using an insulator and locus-selection strategy, with silencing diagnosed by methylation profiling.",
  "Charge-variant spread is controlled to 7 to 10% through combined host and glucose control.",
  "The conjugation-handle rule includes a charge term after the 2024 refinement.",
  "Published host engineering still does not address sequential multi-chain assembly.",
 ],
 advance_facts=[
  "Target: tri-specific host stability to generation 94, matching commercial campaign requirements.",
  "Target: establish whether the insulator strategy that worked for the bispecific host transfers to the additional modifications, or whether each locus needs its own solution.",
  "Target: a documented set of host variants with stated capabilities and limits, as the project's closing deliverable.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the new assembly-factor modifications are silenced by the same mechanism as the earlier ones.",
   "why_not_readily_deducible": "Silencing is locus dependent and the new modifications sit at different loci; the methylation diagnostic had to be applied afresh."},
  {"uncertainty": "Whether multiple insulated loci interact, which could destabilise the combination.",
   "why_not_readily_deducible": "Multi-locus insulation had not been attempted in-house or described for this cell type."},
  {"uncertainty": "Whether the host variants' stated capabilities hold for formats not yet designed.",
   "why_not_readily_deducible": "Only prospective testing on new formats answers this, which is why the limits are documented rather than claimed as general."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Methylation diagnostic applied across the new loci over 90 generations.", "result": "One of the two new modifications was silenced (methylation 38% by generation 80); the other was stable, so only one locus needed insulation."},
  {"date": "April 2025", "activity": "Insulation applied to the affected locus, 18 clones, with multi-locus interaction assessed.", "result": "Methylation held below 14% to generation 94; no interaction with the existing insulated locus detected."},
  {"date": "June 2025", "activity": "Full campaign simulation at 200 litres with the stabilised tri-specific host.", "result": "Titre 2.0 grams per litre at generation 91 against 2.1 at generation 18; stability target met."},
  {"date": "August 2025", "activity": "Quality attribute and fidelity confirmation across the campaign.", "result": "Mispaired species 5.7 to 6.1% throughout; charge variants and glycosylation within range."},
  {"date": "September 2025", "activity": "Prospective capability test: three formats not used in development expressed in the documented host variants.", "result": "Two performed as predicted; one, a construct with an unusually long linker, gave only 0.9 grams per litre, which is documented as outside the stated capability."},
  {"date": "October 2025", "activity": "Project closure; host variants, their capabilities and their limits codified.", "result": "Four host variants documented with stated capability ranges; routine cell-line development for programmes continues as a service outside this project."},
 ],
 outcome_and_boundary=[
  "Resolved: tri-specific host stability (generation 94 after insulating one of two new loci, with no multi-locus interaction), and a prospectively tested set of documented host variants with one documented failure (long-linker construct at 0.9 grams per litre).",
  "R&D ended with the October 2025 codification.",
  "Excluded: all routine cell-line development and cell banking, which continue as service activities, and the 200 litre campaign material.",
  "Merged-scheme note for FY2025: all work was performed by Veltrane staff at Brackenholt; no overseas or contracted-out expenditure is included.",
 ],
)

# ============================================================ VEL-2019-002
BLURB["VEL-2019-002"] = ("Holding viscosity and aggregation within injectable limits at antibody concentrations "
 "above the range where standard excipient systems work, to enable subcutaneous presentation.")
PEOPLE["VEL-2019-002"] = [FERRIER, KINV, RAVE]
FIELD["VEL-2019-002"] = ("Chemistry: pharmaceutics and protein physical chemistry - viscosity and aggregation "
 "control in high-concentration antibody formulations")

STAGE[("VEL-2019-002", 2019)] = ("The project's founding year established that standard excipient systems hold "
 "viscosity injectable to about 150 milligrams per millilitre and characterised why: self-association rather than "
 "crowding dominates. A charge-screening approach reached 180 milligrams per millilitre by year end.")
DETAIL[("VEL-2019-002", 2019)] = dict(
 dates="Project opened March 2019; continuing at year end.",
 baseline_facts=[
  "Standard excipient systems described in the literature by 2019 held antibody formulations injectable (viscosity under 20 centipoise) to about 150 milligrams per millilitre, with higher concentrations requiring either large injection volumes or infusion.",
  "The relative contribution of molecular crowding and specific self-association to viscosity at high concentration was disputed in the published literature.",
  "Veltrane's own antibody VLT-301 showed acceptable viscosity to 170 milligrams per millilitre in the May 2020 characterisation, but at the start of this project the company had no high-concentration experience at all.",
  "Published viscosity prediction from sequence had reported correlations of about 0.6 to 0.7 and had not been tested on engineered formats.",
  "Aggregation on shipping stress at high concentration was reported to be worse than at low concentration, but the mechanism was not established.",
  "In-house rheology capability was limited to 500 microlitre sample volumes, which restricted screening throughput for scarce antibody material.",
 ],
 advance_facts=[
  "Target: injectable viscosity (under 20 centipoise at 25 degrees Celsius) at 220 milligrams per millilitre, roughly 50% above the standard limit.",
  "Target: acceptable aggregation (under 2% monomer loss) after a defined shipping stress at that concentration.",
  "Target: establish whether crowding or self-association dominates, since the two call for different excipient strategies.",
  "Target: a low-volume rheology method using 50 microlitres or less, to allow screening on research-scale material.",
 ],
 uncertainties=[
  {"uncertainty": "Whether crowding or specific self-association dominates viscosity at 200 milligrams per millilitre and above.",
   "why_not_readily_deducible": "Both scale steeply with concentration; separating them required measurements across ionic strength and with engineered variants, and the published literature disagreed."},
  {"uncertainty": "Whether charge screening can reduce viscosity without promoting aggregation, since the same electrostatics stabilise against association.",
   "why_not_readily_deducible": "The two effects oppose each other and the balance point for any given antibody was not predictable."},
  {"uncertainty": "Whether sequence-based viscosity prediction works for engineered formats.",
   "why_not_readily_deducible": "Published models were trained on conventional antibodies; engineered interfaces change surface properties in ways outside the training distribution."},
 ],
 work_chronology=[
  {"date": "April 2019", "activity": "Developed a 40 microlitre rheology method using a microfluidic approach, validated against the conventional method.", "result": "Agreement within 8% up to 60 centipoise; throughput rose from 6 to 40 samples a week."},
  {"date": "June 2019", "activity": "Mechanism separation: viscosity measured across ionic strength for 7 antibodies, plus charge-variant comparisons.", "result": "Viscosity fell 3 to 11-fold with increasing ionic strength for 5 of 7 antibodies: self-association dominates for most, crowding for the other two. The dispute resolved for these molecules."},
  {"date": "August 2019", "activity": "Charge-screening excipient screen, 34 formulations across 3 antibodies.", "result": "Viscosity at 200 milligrams per millilitre reduced from 42 to 23 centipoise for the best formulation; aggregation on stress rose from 1.1% to 3.4% monomer loss."},
  {"date": "October 2019", "activity": "Investigated the aggregation increase, hypothesising reduced colloidal stability.", "result": "Confirmed: the second virial coefficient became more negative with charge screening, quantifying the trade-off for the first time."},
  {"date": "November 2019", "activity": "Trialled combining charge screening with a surface-active stabiliser to recover colloidal stability, 16 formulations.", "result": "Best: 180 milligrams per millilitre at 19 centipoise with 1.6% monomer loss; the target concentration was not reached but the trade-off was partly broken."},
  {"date": "December 2019", "activity": "Tested published sequence-based viscosity prediction on the 7 antibodies.", "result": "Correlation 0.42, much worse than the published 0.6 to 0.7, and worst for the engineered formats - confirming the models do not extend to them."},
 ],
 outcome_and_boundary=[
  "Resolved: self-association dominates viscosity for 5 of 7 antibodies tested; the charge-screening and colloidal-stability trade-off quantified through the second virial coefficient; a 40 microlitre rheology method established.",
  "Not resolved: the 220 milligrams per millilitre target (180 achieved at 19 centipoise with 1.6% monomer loss) and viscosity prediction for engineered formats (correlation 0.42).",
  "Carried into FY2020: reaching 220 milligrams per millilitre and prediction for engineered formats.",
  "Excluded: device and syringe selection, primary container sourcing, and clinical supply formulation manufacture.",
 ],
)

STAGE[("VEL-2019-002", 2023)] = ("By 2023 the platform held 220 milligrams per millilitre for conventional "
 "antibodies. The year's question was bispecific and conjugate formats, where self-association behaves differently; "
 "a format-specific excipient strategy reached 205 milligrams per millilitre for a bispecific.")
DETAIL[("VEL-2019-002", 2023)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2023: the platform achieves injectable viscosity at 220 milligrams per millilitre for conventional antibodies with monomer loss under 2% on shipping stress (achieved 2021 and generalised across formats in 2022).",
  "Self-association, not crowding, dominates viscosity for most antibodies tested; the charge-screening trade-off is quantified through the second virial coefficient.",
  "Published sequence-based viscosity prediction correlates at only 0.42 on Veltrane's molecules and worst on engineered formats.",
  "Bispecific formats have an engineered interface that changes surface charge distribution, and their self-association behaviour had not been characterised at high concentration.",
  "Conjugated antibodies carry hydrophobic payloads that were expected, but not shown, to promote association.",
  "The 40 microlitre rheology method remains the screening workhorse, with 8% agreement to the conventional method.",
 ],
 advance_facts=[
  "Target: injectable viscosity at 200 milligrams per millilitre or above for a bispecific format, and establish the achievable limit for conjugated antibodies.",
  "Target: determine whether the engineered interface or the altered charge distribution drives any difference in self-association behaviour.",
  "Target: a format-aware viscosity prediction method outperforming the published sequence models on engineered formats.",
 ],
 uncertainties=[
  {"uncertainty": "Whether bispecific self-association is driven by the engineered interface itself or by the altered overall charge distribution.",
   "why_not_readily_deducible": "The two are introduced by the same mutations; separating them required variants that change charge without changing the interface, which had to be designed."},
  {"uncertainty": "Whether conjugated antibodies can reach high concentration at all, given payload hydrophobicity.",
   "why_not_readily_deducible": "Payload exposure at high concentration had not been measured; it could be buried or surface exposed."},
  {"uncertainty": "Whether excipient strategies that work for conventional antibodies transfer.",
   "why_not_readily_deducible": "They act on self-association hotspots whose location differs in engineered formats."},
 ],
 work_chronology=[
  {"date": "February 2023", "activity": "High-concentration characterisation of 4 bispecific and 3 conjugated antibodies.", "result": "Bispecifics: viscosity 31 to 58 centipoise at 180 milligrams per millilitre, worse than conventional antibodies. Conjugates: 2 of 3 gelled above 140 milligrams per millilitre."},
  {"date": "April 2023", "activity": "Charge-matched variants designed to separate interface from charge effects, 9 variants.", "result": "Charge distribution accounted for most of the difference (viscosity within 12% of conventional when charge matched); the interface itself contributed little - a useful and non-obvious result."},
  {"date": "June 2023", "activity": "Excipient strategy designed for the bispecific charge distribution, 22 formulations.", "result": "Best: 205 milligrams per millilitre at 18 centipoise with 1.8% monomer loss, meeting the bispecific target."},
  {"date": "August 2023", "activity": "Payload exposure measurement on the conjugates by hydrophobic probe binding and nuclear magnetic resonance.", "result": "Payload was surface exposed in the two gelling conjugates and partly buried in the third, explaining the difference and giving the conjugate programme a design criterion."},
  {"date": "October 2023", "activity": "Conjugate formulation attempts using hydrophobic-interaction-disrupting excipients, 14 formulations.", "result": "Best: 165 milligrams per millilitre at 19 centipoise; gelation avoided but the conventional limit was not reached."},
  {"date": "November 2023", "activity": "Format-aware prediction model built on 23 molecules including charge distribution and payload exposure descriptors.", "result": "Correlation 0.78 against 0.42 for the published sequence models, meeting the target."},
 ],
 outcome_and_boundary=[
  "Resolved: the bispecific target (205 milligrams per millilitre at 18 centipoise), attribution of the difference to charge distribution rather than the engineered interface, the mechanism of conjugate gelation (surface-exposed payload), and a format-aware prediction model at 0.78 correlation.",
  "Not resolved: conjugate concentration (165 milligrams per millilitre against 220 for conventional antibodies), which depends on payload design.",
  "Carried into FY2024: conjugate concentration and the payload design criterion.",
  "Excluded: primary container and device selection, clinical supply manufacture, and the stability storage programme for registration.",
 ],
)

STAGE[("VEL-2019-002", 2024)] = ("Work with the conjugate programme on payload burial raised conjugate "
 "concentration to 195 milligrams per millilitre, and the platform's prediction model was validated prospectively "
 "on nine molecules, becoming a design tool rather than a screening aid.")
DETAIL[("VEL-2019-002", 2024)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2024: 220 milligrams per millilitre for conventional antibodies, 205 for bispecifics, 165 for conjugates; format-aware prediction model at 0.78 correlation on 23 molecules, not yet tested prospectively.",
  "Conjugate gelation was attributed in August 2023 to surface-exposed payload, measured by hydrophobic probe binding and nuclear magnetic resonance.",
  "Charge distribution rather than the engineered interface accounts for bispecific behaviour.",
  "Published high-concentration conjugate formulation work remained scarce, with most conjugates presented as infusions.",
  "The conjugate programme's second payload class, started in 2024, has different hydrophobicity and its exposure behaviour was unknown.",
  "The 40 microlitre rheology method and the second virial coefficient measurement are the platform's standard tools.",
 ],
 advance_facts=[
  "Target: injectable viscosity at 190 milligrams per millilitre or above for a conjugated antibody, which no published work demonstrates.",
  "Target: prospective validation of the format-aware prediction model at correlation above 0.75 on molecules not used in fitting.",
  "Target: a design criterion for payload and linker placement that formulation can state to the chemistry programme in advance.",
 ],
 uncertainties=[
  {"uncertainty": "Whether payload burial can be engineered by linker design without changing payload release behaviour.",
   "why_not_readily_deducible": "Burial and release depend on the same local environment; whether they can be separated was a genuinely open question for the chemistry."},
  {"uncertainty": "Whether the prediction model's descriptors are available early enough to be useful in design.",
   "why_not_readily_deducible": "Payload exposure measurement requires material; whether it can be predicted from structure was untested."},
  {"uncertainty": "Whether the second payload class behaves like the first.",
   "why_not_readily_deducible": "Hydrophobicity differs substantially and the relationship between hydrophobicity and exposure was not linear in the 2023 data."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Linker variants designed with the conjugate programme to bury the payload, 11 conjugates.", "result": "Payload exposure reduced by up to 70% in four variants; viscosity at 180 milligrams per millilitre fell from 44 to 21 centipoise."},
  {"date": "April 2024", "activity": "Checked whether burial affected payload release in the conjugate programme's assays.", "result": "Two of four buried variants showed slower intracellular release (down 35 and 52%); two were unaffected, showing the properties can be separated."},
  {"date": "June 2024", "activity": "Formulation optimisation on the best unaffected variant, 18 formulations.", "result": "195 milligrams per millilitre at 18 centipoise with 1.7% monomer loss: target met for a conjugated antibody."},
  {"date": "August 2024", "activity": "Prospective validation of the prediction model on 9 molecules (3 conventional, 3 bispecific, 3 conjugate) not used in fitting.", "result": "Correlation 0.81; the largest error was on a conjugate of the second payload class, where exposure had been predicted from structure rather than measured."},
  {"date": "October 2024", "activity": "Second payload class exposure characterisation, 6 conjugates.", "result": "Exposure did not track hydrophobicity as assumed; a charge-hydrophobicity interaction was identified, and the model was updated."},
  {"date": "November 2024", "activity": "Codified a design criterion for the chemistry programme: target exposure below a stated threshold, with linker placement guidance.", "result": "Criterion adopted by the conjugate programme for its 2025 designs."},
 ],
 outcome_and_boundary=[
  "Resolved: conjugate concentration target (195 milligrams per millilitre at 18 centipoise), separability of payload burial from release (2 of 4 variants unaffected), prospective model validation at 0.81 correlation, and a stated design criterion for chemistry.",
  "Open: whether the updated model holds for payload classes beyond the two characterised, which later work will test.",
  "Excluded: device and container selection, clinical and commercial supply formulation manufacture, and registration stability storage.",
 ],
)

# ============================================================ VEL-2022-001
BLURB["VEL-2022-001"] = ("Predicting aggregation and immunogenicity liabilities from sequence and early biophysical "
 "data, so that developability failures are caught before late-stage investment.")
PEOPLE["VEL-2022-001"] = [RAVE, HALL, KINV, FERRIER]
FIELD["VEL-2022-001"] = ("Biology and computer science: protein biophysics and statistical modelling - prediction "
 "of antibody aggregation and immunogenicity liabilities from sequence and early biophysical data")

STAGE[("VEL-2022-001", 2024)] = ("The project's third year. With aggregation prediction established at 0.82 "
 "prospective correlation, the question moved to immunogenicity, where published methods reach about 70% accuracy. "
 "A combined sequence and in vitro assay model reached 81% balanced accuracy on a 96-molecule internal set.")
DETAIL[("VEL-2022-001", 2024)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2024: the project's aggregation prediction model reached prospective correlation 0.82 on 31 molecules during 2023, against published sequence methods at 0.55 to 0.65 on the same set.",
  "Immunogenicity prediction in the published literature in 2023-24 combined T-cell epitope prediction with in vitro assays, with reported balanced accuracy around 65 to 72% against clinical outcomes.",
  "Veltrane's internal dataset comprised 96 molecules with in vitro T-cell assay results, of which 23 had clinical anti-drug antibody data.",
  "VLT-301's clinical anti-drug antibody rate was 6%, consistent with its 4% in vitro T-cell response rate, giving one calibration point.",
  "The TAMARISK domain stability triage rule (midpoint 59.5 degrees Celsius) was available and had been shown to govern assembly fidelity, which is a different question from immunogenicity.",
  "Engineered formats present non-natural junctions, which published epitope prediction methods do not handle well because their training data are conventional sequences.",
 ],
 advance_facts=[
  "Target: balanced accuracy above 80% for immunogenicity risk classification on the internal set, exceeding published methods.",
  "Target: specific handling of non-natural junctions in engineered formats, which published methods do not provide.",
  "Target: calibrated risk categories rather than a score, so that development decisions can be made with a stated error rate.",
 ],
 uncertainties=[
  {"uncertainty": "Whether in vitro T-cell assay results and sequence-based epitope predictions carry complementary information or largely the same information.",
   "why_not_readily_deducible": "Their correlation on Veltrane's set was moderate, which is consistent with both complementarity and shared noise; a designed analysis was needed."},
  {"uncertainty": "Whether non-natural junctions create epitopes that prediction methods systematically miss.",
   "why_not_readily_deducible": "No training data exist for such junctions; the question required generating peptide-level data in-house."},
  {"uncertainty": "Whether a model trained largely on in vitro outcomes can be calibrated to clinical risk with only 23 clinical data points.",
   "why_not_readily_deducible": "This is a statistical question about transfer and sample size with no established answer for this domain."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Information-content analysis of in vitro assay and sequence prediction on the 96-molecule set.", "result": "Each contributed independently; a combined model gave balanced accuracy 76% against 68% for the assay alone and 64% for prediction alone."},
  {"date": "April 2024", "activity": "Peptide-level characterisation of non-natural junctions: 34 junction peptides tested in T-cell assays.", "result": "9 of 34 were immunogenic in vitro, against 4 of 34 predicted by published methods: a systematic miss rate confirmed."},
  {"date": "June 2024", "activity": "Junction-aware feature added to the model, with the peptide data as training input.", "result": "Balanced accuracy 81% on cross-validation, meeting the target; the junction feature carried 14% of the model's weight."},
  {"date": "August 2024", "activity": "Calibration against the 23 clinical data points using a transfer approach with explicit uncertainty.", "result": "Three risk categories defined with stated error rates: low (predicted under 5% anti-drug antibody rate, 1 of 9 misclassified), medium and high. The low category was reliable; the high category was based on only 4 molecules and is stated as provisional."},
  {"date": "October 2024", "activity": "Prospective application to 12 molecules in current programmes.", "result": "Two molecules reclassified as high risk; one was redesigned at the junction and reclassified as low, which demonstrated the model's use in design rather than only triage."},
  {"date": "December 2024", "activity": "Documentation of the model, its categories and their evidential basis.", "result": "Adopted for development decisions, with the provisional status of the high-risk category recorded."},
 ],
 outcome_and_boundary=[
  "Resolved: immunogenicity classification at 81% balanced accuracy (against 65 to 72% published), the systematic miss of non-natural junction epitopes (9 of 34 immunogenic against 4 predicted), and calibrated risk categories with stated error rates.",
  "Open: the high-risk category rests on only 4 clinical examples and is provisional; this is stated rather than hidden.",
  "Carried into FY2025: aggregation and immunogenicity prediction for tri-specific and conjugate formats.",
  "Excluded: routine developability screening of programme molecules, which is claimed in those programmes or treated as a service, and the external peptide synthesis beyond the experimental set.",
 ],
)

STAGE[("VEL-2022-001", 2025)] = ("The project's final year extended prediction to tri-specific and conjugate "
 "formats and tested whether the models hold prospectively across all three liability classes. Tri-specific "
 "aggregation prediction worked; conjugate immunogenicity prediction failed, which is reported as a limit.")
DETAIL[("VEL-2022-001", 2025)] = dict(
 dates="Continuing to closure in November 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: aggregation prediction at prospective correlation 0.82; immunogenicity classification at 81% balanced accuracy with calibrated categories, the high-risk category provisional on 4 clinical examples.",
  "Non-natural junction epitopes are systematically missed by published methods (9 of 34 immunogenic against 4 predicted) and are handled by a junction-aware feature carrying 14% of model weight.",
  "Tri-specific constructs have more junctions and a different assembly pathway; their developability behaviour was uncharacterised.",
  "Conjugated antibodies carry payloads whose immunological behaviour is not addressed by any published prediction method.",
  "The formulation project's format-aware viscosity model reached prospective correlation 0.81 and is a separate but related tool.",
  "Veltrane's internal immunogenicity dataset had grown to 118 molecules with in vitro data and 29 with clinical data by the start of 2025.",
 ],
 advance_facts=[
  "Target: aggregation prediction for tri-specific formats at prospective correlation above 0.75.",
  "Target: establish whether immunogenicity prediction extends to conjugated antibodies, where payload-driven effects may dominate.",
  "Target: a single documented developability assessment combining aggregation, immunogenicity and viscosity, with stated accuracy per format.",
 ],
 uncertainties=[
  {"uncertainty": "Whether tri-specific aggregation is governed by the same descriptors as bispecific, given the additional junctions and the different assembly pathway.",
   "why_not_readily_deducible": "The extra junctions could introduce new aggregation hotspots; whether the existing descriptors capture them was untested."},
  {"uncertainty": "Whether payload-driven immunogenicity is predictable from the protein sequence at all.",
   "why_not_readily_deducible": "Payload immunological effects operate through mechanisms the sequence models do not represent, so failure was a real possibility."},
  {"uncertainty": "Whether combining three models compounds or offsets their errors.",
   "why_not_readily_deducible": "The models' errors could be correlated through shared biophysical inputs; this had to be measured."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Aggregation characterisation of 17 tri-specific constructs with prediction from the existing descriptors.", "result": "Prospective correlation 0.77, meeting the target; two outliers both had adjacent junctions, which a new proximity descriptor subsequently handled."},
  {"date": "April 2025", "activity": "Immunogenicity assessment of 14 conjugated antibodies: in vitro T-cell assays plus model prediction.", "result": "Model balanced accuracy 54%, no better than chance: prediction from protein sequence fails for conjugates."},
  {"date": "June 2025", "activity": "Investigated the failure: payload-only and linker-only controls in the T-cell assays.", "result": "Payload-dependent responses accounted for the discrepancy in 9 of 14; the limitation is mechanistic, not a modelling deficiency. Recorded as a limit, not a target for further modelling."},
  {"date": "August 2025", "activity": "Combined developability assessment built across the three models, with error correlation measured on 41 molecules.", "result": "Errors were weakly correlated (0.21), so the combination's accuracy was close to the product of the individual accuracies; combined assessment accuracy 74% across formats."},
  {"date": "September 2025", "activity": "Prospective test of the combined assessment on 8 molecules entering development.", "result": "Correct on 6 of 8; both errors were conjugates, consistent with the documented immunogenicity limitation."},
  {"date": "November 2025", "activity": "Project closure; the combined assessment, its accuracy per format and its documented limits codified.", "result": "Adopted with an explicit statement that conjugate immunogenicity must be assessed experimentally, not predicted."},
 ],
 outcome_and_boundary=[
  "Resolved: tri-specific aggregation prediction (0.77 prospective, improved by a junction-proximity descriptor), error correlation between the three models (0.21), and a combined assessment at 74% accuracy.",
  "Resolved negatively and reported as a limit: conjugate immunogenicity cannot be predicted from protein sequence (54% balanced accuracy), because payload-dependent responses dominate in 9 of 14 cases.",
  "R&D ended with the November 2025 codification.",
  "Excluded: routine developability screening for programmes, external peptide synthesis and assay services beyond the experimental sets, and the data platform's running costs.",
 ],
)

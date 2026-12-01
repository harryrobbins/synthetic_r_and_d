# -*- coding: utf-8 -*-
"""Module 5: blurbs and per-year stage notes for the projects that appear in the
spec top 20 but not in the top 10 (so they need an overview, not a detailed
brief), plus overview-only years of projects that are detailed in other years."""

from vel_mod1 import BLURB, STAGE, PEOPLE, FIELD

def B(pid, text): BLURB[pid] = text
def S(pid, fy, text): STAGE[(pid, fy)] = text

# ---------------------------------------------------------------- long-running small platforms
B("VEL-2016-009", "Separation and detection science for trace impurities and degradants at the limits of available "
  "instrumentation, and the control strategies built on it.")
S("VEL-2016-009", 2016, "The year's question was detection of a degradant class present below the 0.05% reporting "
  "threshold that co-eluted with the main peak in every published method. A two-dimensional separation was built, "
  "reaching a limit of quantification of 0.02% with 7% relative error, but peak identity remained unconfirmed.")
S("VEL-2016-009", 2017, "Building on the 0.02% limit achieved in 2016, the work turned to identifying the "
  "co-eluting degradants: high-resolution mass spectrometry confirmed three structures and showed a fourth was an "
  "artefact of the sample preparation, which changed the control strategy for two products.")
S("VEL-2016-009", 2018, "With the degradant structures known, the question became their formation kinetics. "
  "Accelerated studies gave an activation energy of 78 kilojoules per mole for the dominant route, allowing "
  "shelf-life prediction within 2 months rather than the 6-month uncertainty of the previous approach.")
S("VEL-2016-009", 2019, "Extended the analytical control strategy to biologics, where the equivalent problem is "
  "charge and size heterogeneity rather than small-molecule degradants. Method precision reached 0.8 percentage "
  "points on acidic species, against 2.1 for the previous platform method.")
S("VEL-2016-009", 2020, "Supported the vaccine programme with an adjuvant-compatible assay suite: adjuvant "
  "interference defeated the standard protein assays, and a digestion-based method was developed giving 5% "
  "accuracy where the standard method gave 31%.")
S("VEL-2016-009", 2021, "The question was quantifying the immunogen's conformational attribute as a release test "
  "rather than a research measurement. A simplified orthogonal method correlated with the research assay at "
  "R-squared 0.91 and ran in 4 hours against 3 days.")
S("VEL-2016-009", 2022, "Work moved to conjugate analytics: quantifying conjugate, total antibody and free payload "
  "independently in one sample, where published methods required three separate preparations. A single-injection "
  "method achieved 8% accuracy on all three species.")
S("VEL-2016-009", 2023, "The year addressed analytical comparability for the site transfers following the Harbury "
  "Lea closure: whether methods transferred between laboratories give differences attributable to the method or to "
  "the product. An inter-laboratory design separated them, with method contribution quantified at 41% of the "
  "observed difference.")
S("VEL-2016-009", 2024, "Characterisation of charge variants at a resolution the installed methods could not "
  "reach, in support of the downstream control work. A high-resolution separation resolved two previously merged "
  "species and showed one of them, not the total, tracked the process change of interest.")
S("VEL-2016-009", 2025, "The project's final year tackled subvisible particle measurement in the size range where "
  "orthogonal methods disagree by up to threefold. The disagreement was attributed to refractive index assumptions, "
  "and a corrected approach brought three methods to within 20% of one another before the project closed.")

B("VEL-2016-013", "Freeze-drying and aseptic filling process science: cycle design for heat-labile products and "
  "the engineering controls that keep a cycle reproducible across scales and dryer geometries.")
S("VEL-2016-013", 2016, "The year's question was why lyophilisation cycles that work in one dryer fail in another. "
  "Heat transfer coefficients were measured across three dryer geometries and varied by 2.4-fold, which no "
  "published scaling rule predicted; a vial-level measurement method was established.")
S("VEL-2016-013", 2017, "Using the 2016 heat-transfer measurements, a predictive cycle model was built and tested "
  "on two products, predicting primary drying time within 18%. Edge-vial behaviour remained unexplained and limited "
  "the model's use for setting cycle margins.")
S("VEL-2016-013", 2018, "The edge-vial problem was traced to radiative heat input from the chamber wall, which a "
  "shielding change reduced by 61%. Cycle time prediction improved to within 9%, and the model was adopted for "
  "development cycle design.")
S("VEL-2016-013", 2019, "Work turned to collapse-temperature determination for formulations where the standard "
  "freeze-drying microscopy gives ambiguous results. An impedance-based method agreed with microscopy where "
  "microscopy was clear and resolved three previously ambiguous formulations.")
S("VEL-2016-013", 2020, "Scaled sharply to support the vaccine programme: cycle design for the adjuvanted "
  "presentation, where the adjuvant's thermal behaviour differs from the protein's. A two-stage cycle protected "
  "adjuvant particle size, which a conventional cycle shifted by 29%.")
S("VEL-2016-013", 2021, "The question was cycle transfer across the dryer geometries now in use for commercial "
  "supply, at far larger batch sizes than the model had been validated for. Predictions held within 11% at "
  "commercial scale after a loading-pattern correction derived during the year.")
S("VEL-2016-013", 2022, "Work addressed the effect of repeated temperature excursions during distribution on "
  "lyophilised product quality, which the existing kinetic models did not represent. A cumulative-damage model "
  "predicted reconstitution behaviour after multiple excursions within 14%.")
S("VEL-2016-013", 2023, "Reduced in scope with the restructuring. The year's work supported transfer of sterile "
  "processes out of Harbury Lea, establishing that the receiving dryers' different radiative environment required a "
  "cycle adjustment that the 2018 shielding work made predictable.")
S("VEL-2016-013", 2024, "The question became aseptic filling of high-concentration and conjugate products, where "
  "viscosity and shear sensitivity change filling accuracy. Fill accuracy at 190 milligrams per millilitre was "
  "brought within 1.4% by a needle and pump change, from 4.8% with the standard configuration.")
S("VEL-2016-013", 2025, "The project's final year characterised shear-induced particle formation during filling "
  "for conjugate products, where payload exposure raises the risk. A low-shear filling configuration reduced "
  "subvisible particle counts by 72% before the project closed.")

B("VEL-2016-014", "Physics-based modelling of binding conformations and calculated property models used to triage "
  "synthesis, including deliberate validation of where the calculations fail.")
S("VEL-2016-014", 2016, "The year's work tested whether free-energy calculations could rank the macrocyclic "
  "oncology series. Predictions correlated with measured affinity at R-squared 0.41, too poor to design with, and "
  "the failure was traced to inadequate sampling of the macrocyclic conformational space.")
S("VEL-2016-014", 2017, "An enhanced sampling protocol raised the correlation from 0.41 to 0.68 on the same "
  "series, at eight times the computational cost. The question of whether the remaining error was sampling or force "
  "field was left open.")
S("VEL-2016-014", 2018, "Force-field terms for the macrocyclic linker were refitted against in-house measurements, "
  "which raised the correlation to 0.79 and showed the residual error was force field rather than sampling. The "
  "protocol was validated on 38 compounds and adopted for triage.")
S("VEL-2016-014", 2019, "Work extended to the allosteric induced-fit problem left behind by the abandoned "
  "ARDENT-2 series, as a methodological exercise: induced-fit scoring reached an area under the curve of 0.78 "
  "against 0.71 in 2016, but remained inadequate for prospective design.")
S("VEL-2016-014", 2020, "The year applied the modelling to the vaccine immunogen's stabilisation designs, "
  "predicting conformational preference for 11 variants. Nine of 11 predictions were correct in rank, which "
  "accelerated the design cycle, and the two failures were both at positions with unusual local flexibility.")
S("VEL-2016-014", 2021, "Attention turned to predicting protein-protein interface stability for the bispecific "
  "platform. Calculated interface stabilities correlated with measured mispairing at R-squared 0.52 - better than "
  "chance but not predictive, which is why the platform relied on measurement.")
S("VEL-2016-014", 2022, "The year built the laboratory data architecture needed to make twenty years of assay "
  "results comparable enough to fit models on, and tested whether calculated properties added information beyond "
  "measured ones. They did for solubility and not for permeability.")
S("VEL-2016-014", 2023, "The project's final year tested whether calculated protein stability predictions were "
  "accurate enough to replace a screening tier. They were not: predictions were within 2 degrees Celsius for 61% of "
  "molecules against the 85% required, and the project closed with the group reformed as KINGFISHER.")

B("VEL-2016-012", "Synthesis and physical characterisation of adjuvant systems, and the colloidal science of "
  "holding an immunogen and an adjuvant stable in a single presentation.")
S("VEL-2016-012", 2016, "The year's question was why single-vial adjuvanted presentations destabilise. "
  "Zeta-potential and particle-size measurements across 14 formulations showed instability tracked the difference "
  "in surface charge between immunogen and adjuvant, with stability reaching 4 months at best.")
S("VEL-2016-012", 2017, "Using the surface-charge mechanism, excipient systems were designed to narrow the charge "
  "difference, extending single-vial stability from 4 to 7 months. The remaining failure mode was adjuvant particle "
  "aggregation rather than immunogen adsorption.")
S("VEL-2016-012", 2018, "A steric stabilisation approach addressed adjuvant aggregation, reaching 9 months' "
  "stability. Immunological performance of the stabilised presentation was confirmed equivalent to the two-vial "
  "control, which had been the main risk of the approach.")
S("VEL-2016-012", 2019, "The project's final year established the kinetic model linking surface charge, steric "
  "stabilisation and storage temperature, allowing stability projection from 3-month data within 1 month. The group "
  "and its knowledge transferred into the pandemic programme in 2020.")

B("VEL-2016-015", "Replacing a batch crystallisation on a committed active ingredient step with a continuous "
  "process, while holding particle size distribution and polymorphic form within specification.")
S("VEL-2016-015", 2016, "The year established why the batch step gives variable particle size: nucleation was "
  "shown to be dominated by secondary nucleation on vessel surfaces rather than by primary nucleation, which no "
  "published model for this compound predicted. A continuous crystalliser was commissioned at laboratory scale.")
S("VEL-2016-015", 2017, "Continuous operation held the particle size distribution within specification for 40 "
  "hours before fouling forced a stop, against a target of 200 hours. Fouling was attributed to the same secondary "
  "nucleation mechanism identified in 2016.")
S("VEL-2016-015", 2018, "The project's final year resolved fouling through a surface treatment and a periodic "
  "dissolution cycle, reaching 240 hours of continuous operation with polymorphic form and particle size in "
  "specification. The step was handed to engineering for implementation and the project closed.")

B("VEL-2016-008", "In vitro systems that predict organ-level toxicity earlier than the standard preclinical "
  "package, so that candidate attrition moves earlier.")
S("VEL-2016-008", 2017, "Using the three readouts shown in 2016 to carry most predictive weight, sensitivity "
  "against the 60-compound reference set rose from 68% to 79% at 83% specificity, and metabolic competence was "
  "extended from 10 to 13 days. Decision-grade performance was not yet reached.")
S("VEL-2016-008", 2018, "Sensitivity reached 86% at 82% specificity, meeting the decision-grade criterion, after a "
  "co-culture change that improved metabolic competence to 14 days. The system was adopted for candidate triage in "
  "two programmes.")
S("VEL-2016-008", 2019, "The question became whether the system predicts a second organ's toxicity, which would "
  "make it a platform. It did not: sensitivity was 61% for the second organ, and the failure was traced to the "
  "absence of a resident immune cell population.")
S("VEL-2016-008", 2020, "Adding the missing cell population raised second-organ sensitivity to 74%, still short of "
  "decision grade. The year also qualified the system for the antiviral programme's chemotype, where the standard "
  "assays had given false positives.")
S("VEL-2016-008", 2021, "The project's final year closed the second-organ question at 81% sensitivity and "
  "codified both systems with their performance characteristics. Routine screening continues as a service outside "
  "the project, which closed in December 2021.")

B("VEL-2016-007", "Miniaturising and automating the discovery screening cascade so that low-expression and "
  "otherwise marginal targets can be screened reproducibly at scale.")
S("VEL-2016-007", 2018, "With the cascade qualified in 2017, the year addressed new target classes whose assays "
  "would not miniaturise: membrane-protein targets lost signal below 15 microlitres. A supported-membrane format "
  "recovered the signal and extended the cascade to two previously inaccessible target classes.")
S("VEL-2016-007", 2019, "The project's final year addressed compound integrity in automated storage, where "
  "freeze-thaw cycling had been shown to degrade a subset of compounds. A storage and handling change cut "
  "degradation from 11% to 2% of the collection per year, and the project closed.")

B("VEL-2016-011", "Preclinical respiratory models and physiological endpoints able to discriminate local from "
  "systemic drug effect.")
S("VEL-2016-011", 2018, "With the discrimination model qualified in 2017, the year extended it to a second disease "
  "context where the endpoint biology differs. Discrimination held at a ratio of 11.2, and a new endpoint was "
  "qualified against the established readout at R-squared 0.84.")
S("VEL-2016-011", 2019, "The project's final year extended the model to assess inhaled particle persistence, the "
  "mechanism implicated in the anti-inflammatory programme's tolerability finding. The extended model reproduced "
  "the finding and confirmed it was persistence-driven, after which the project closed.")

B("VEL-2016-010", "Quantitative models linking exposure, target engagement and tumour response, used to set "
  "first-in-human doses and schedules where allometric scaling fails.")
S("VEL-2016-010", 2018, "The year's work extended the model to the clinical setting, where human target engagement "
  "measurement carried 29% error against 13% preclinically. Error was reduced to 18% through a multi-core biopsy "
  "protocol, and the engagement threshold was estimated in patients for the first time.")
S("VEL-2016-010", 2020, "The project's final year closed out the model documentation after the resistance-aware "
  "model was handed to the clinical programme in December 2019. Work was limited to codifying the model's "
  "assumptions and limitations, and the project closed.")

B("VEL-2016-006", "A platform to hold high-energy amorphous forms of poorly soluble candidates physically stable "
  "at shelf conditions while keeping their dissolution advantage.")
S("VEL-2016-006", 2019, "The platform's final year applied the completed approach to two further candidates and "
  "closed out the real-time storage dataset, which confirmed the accelerated projection at 30 months. The "
  "thermodynamic limit above 35% drug load, established in 2018, was documented for portfolio planning.")

B("VEL-2016-003", "Development of a fixed-dose inhaled dual bronchodilator (CAL-204), covering dose-ratio "
  "science, blend and device interaction, and clinical pharmacology.")
S("VEL-2016-003", 2020, "The project's closing year. Following the December 2019 decision to pursue the paediatric "
  "presentation by a different route, work was limited to closing out the low-resistance dataset and documenting "
  "the acceleration findings, and the project closed with the respiratory programme.")

B("VEL-2016-005", "Dry-powder aerosolisation and device science: how carrier morphology, blend processing and "
  "device airflow geometry determine the fine-particle dose delivered at low inspiratory effort.")
S("VEL-2016-005", 2020, "The platform's question for 2020 was moisture ingress over shelf life, after two stability "
  "observations in late 2019. Moisture transport through the device body was shown to raise powder cohesion, cutting "
  "fine-particle fraction by 18% over 12 months; a barrier change recovered most of it.")
S("VEL-2016-005", 2021, "Building on the 2020 moisture work, the year established the kinetics of cohesion change "
  "and a predictive shelf-life model, accurate to 2.3 percentage points of fine-particle fraction at 12 months. "
  "Low-humidity assembly was shown to be unnecessary, which simplified the process.")
S("VEL-2016-005", 2022, "The platform supported the propellant transition: the replacement propellant's different "
  "density and vapour pressure changed the aerosol plume, and the year quantified how much of the delivered-dose "
  "change came from the propellant rather than the formulation, at 71%.")
S("VEL-2016-005", 2023, "Work addressed the bridging science for the reformulated inhaled product, establishing "
  "which in vitro measures correspond to the clinical delivered dose for the new propellant. Two of five measures "
  "corresponded; three did not, which redirected the bridging strategy.")
S("VEL-2016-005", 2024, "The year's question was dose counting at tighter tolerances for the reformulated device, "
  "where the new propellant's behaviour defeated the existing mechanism. A redesigned sensing approach held "
  "counting accuracy within 1 dose in 200 against 1 in 60 previously.")
S("VEL-2016-005", 2025, "The platform's final year in this dataset characterised plume geometry for the "
  "reformulated product under realistic breath profiles, closing the last open question from the propellant "
  "transition, and the design rules were consolidated into the company's internal formulation guidance.")

# ---------------------------------------------------------------- 2017 one-offs
B("VEL-2017-001", "Degradation kinetics of biological reference materials and the accelerated-stability models "
  "used to predict their real-time behaviour.")
S("VEL-2017-001", 2017, "The project began because reference standards were drifting faster than the Arrhenius "
  "projection predicted. Degradation was shown to be dominated by a non-Arrhenius aggregation route below minus 20 "
  "degrees Celsius, which explained the drift and invalidated the existing projection.")
S("VEL-2017-001", 2018, "A revised kinetic model including the aggregation route predicted real-time drift within "
  "9% against 38% for the Arrhenius model. The storage temperature for two reference materials was changed as a "
  "result.")
S("VEL-2017-001", 2019, "The year extended the model to lyophilised reference materials, where residual moisture "
  "interacts with the aggregation route. A moisture-dependent term brought prediction within 12%.")
S("VEL-2017-001", 2020, "The project's final year applied the models to the vaccine programme's reference "
  "materials, where stability underpinned the serological harmonisation work, and closed once the projections were "
  "validated against 12-month real-time data.")

B("VEL-2017-002", "Mechanical and sensing engineering to count delivered doses reliably at the tolerances of a "
  "high-volume moulded inhaler device.")
S("VEL-2017-002", 2017, "The year established why the existing counter miscounts: actuation force varies with "
  "patient technique and the mechanism's threshold sits within that variation. Counting accuracy was 1 dose in 60 "
  "at the start of the year.")
S("VEL-2017-002", 2018, "A redesigned mechanism decoupled counting from actuation force, improving accuracy to 1 "
  "dose in 180. Moulding tolerance sensitivity was characterised and found to be the limiting factor.")
S("VEL-2017-002", 2019, "The project's final year held accuracy at 1 dose in 150 across production-representative "
  "tolerance extremes, which met the requirement, and the design was handed to device engineering before the "
  "project closed.")

B("VEL-2017-004", "Linking granule microstructure to tablet performance for a dose too high for direct "
  "compression.")
S("VEL-2017-004", 2017, "The year's question was why nominally identical granulations give tablets differing in "
  "dissolution by up to 22%. Granule internal porosity, measured by a method developed during the year, explained "
  "68% of the variation where particle size explained 14%.")

B("VEL-2017-005", "Identifying the metabolites implicated in an unexplained preclinical finding, and screening "
  "for reactive metabolite formation across the portfolio's chemotypes.")
S("VEL-2017-005", 2017, "The finding was traced to a reactive metabolite formed by a minor pathway that standard "
  "screening missed because it required a cofactor absent from the usual incubation. A revised screen detected it "
  "and three other compounds in the collection.")

# ---------------------------------------------------------------- 2016 one-offs
B("VEL-2016-016", "Taste-masked paediatric oral suspension science, where the masking approach alters dissolution.")
S("VEL-2016-016", 2016, "The year's question was whether a coating thick enough to mask taste could still release "
  "within the dissolution specification. Coating thickness and release were shown to be reconcilable only with a "
  "pore-forming additive, which gave acceptable masking at 82% release in 30 minutes.")

B("VEL-2016-017", "Feasibility of an immunohistochemistry-based patient-selection assay for the oncology series.")
S("VEL-2016-017", 2016, "Feasibility work established that the available antibodies do not distinguish the target "
  "isoform from its closest relative, which is the whole point of the selection. Two of 14 candidate antibodies "
  "showed partial discrimination, and the assay was deferred pending better reagents.")

B("VEL-2016-019", "Re-examining shelved chemotypes against a revised metabolic-stability hypothesis.")
S("VEL-2016-019", 2016, "Thirty-one shelved series were re-tested against the hypothesis that their failure was "
  "driven by a single metabolic route now understood. Four series were rescued to usable stability, and the "
  "hypothesis was shown to apply to about one series in eight.")

B("VEL-2016-020", "Polymorph screening and the kinetics of form conversion under processing stress.")
S("VEL-2016-020", 2016, "The year screened 11 compounds for polymorphic forms and measured conversion kinetics "
  "under milling and compression stress. Two compounds converted under normal processing, and the conversion rate "
  "was shown to depend on surface defect density rather than on bulk thermodynamics.")

B("VEL-2016-022", "How moisture transport through a device body changes powder cohesion over shelf life, and the "
  "barrier engineering needed to prevent it.")
S("VEL-2016-022", 2016, "The year quantified moisture ingress through three device body materials and related it "
  "to powder cohesion change. Ingress varied fourfold between materials, and the resulting fine-particle loss over "
  "12 months ranged from 4% to 21%, which set the specification for later barrier work.")

# ---------------------------------------------------------------- 2018-2019 one-offs and platforms
B("VEL-2018-005", "Protein-surface interaction at container and closure interfaces, including aggregation induced "
  "by silicone oil and by air-liquid interfaces.")
S("VEL-2018-005", 2018, "The year established that silicone-oil-induced aggregation in the company's antibody "
  "formulations is driven by interfacial shear rather than by oil contact alone, which changed the mitigation from "
  "oil removal to interface protection and cut subvisible particle counts by 64%.")

B("VEL-2018-006", "Detecting and identifying trace host-cell proteins below the range of standard immunoassays.")
S("VEL-2018-006", 2018, "The year's question was whether individual host-cell proteins could be quantified below "
  "the 10 parts per million that the standard immunoassay reaches. A mass-spectrometry method reached 0.8 parts per "
  "million for 140 identified proteins and found two that the immunoassay did not detect at all.")

B("VEL-2019-004", "In-line spectroscopy and models able to predict product quality attributes in real time, as a "
  "basis for real-time release.")
S("VEL-2019-004", 2019, "The year established which attributes are predictable in line. Two of five were "
  "predictable within specification tolerance; the three that were not failed because the spectroscopic signal "
  "responds to a correlate of the attribute rather than to the attribute itself, which was shown experimentally.")

B("VEL-2019-005", "Anti-drug antibody assays with drug tolerance high enough for the planned dose range.")
S("VEL-2019-005", 2019, "The year's question was achieving drug tolerance two orders of magnitude above the "
  "standard assay format, which the planned exposures required. An acid-dissociation and bead-extraction approach "
  "reached the required tolerance but lost sensitivity for low-affinity antibodies, which was documented as a limit.")

B("VEL-2019-001", "Statistical methodology for adaptive, multi-arm trials and the data infrastructure that makes "
  "interim decisions auditable and reproducible.")
S("VEL-2019-001", 2019, "The founding year framed the methodology for the company's endpoint structure, where "
  "published simulation approaches did not handle the correlated interim decisions required. Operating "
  "characteristics were established for two arms; three or more remained unsolved.")
S("VEL-2019-001", 2020, "Work was redirected to decentralised conduct under access restrictions, which raised a "
  "measurement-science question: whether endpoints collected outside clinic visits are equivalent. Two of three "
  "endpoints were shown equivalent within 9%; the third was not and was suspended.")
S("VEL-2019-001", 2021, "The year resolved the multi-arm correlated-interim problem by simulation for up to five "
  "arms, with family-wise error controlled within 0.4 percentage points of nominal, and derived dose-optimisation "
  "methodology based on exposure-response rather than maximum tolerance.")
S("VEL-2019-001", 2022, "The question became model-informed paediatric extrapolation where no paediatric exposure "
  "data exist. The extrapolation's sensitivity to its maturation assumptions was quantified, showing predictions "
  "span 2.1-fold across plausible assumptions - a finding that constrained how the method may be used.")
S("VEL-2019-001", 2023, "The year tested whether exacerbations could be predicted from routinely collected "
  "signals. They could not, to a useful standard: the best model reached an area under the curve of 0.63 against "
  "the 0.75 required, and the negative result was documented to prevent repetition.")
S("VEL-2019-001", 2024, "Work turned to anomaly detection across heterogeneous trial data sources, where the "
  "statistical difficulty is distinguishing site practice from data error. A hierarchical approach separated them, "
  "detecting 84% of seeded errors at a false-positive rate of 3%.")
S("VEL-2019-001", 2025, "The project's final year in this dataset developed simulation methodology for adaptive "
  "oncology designs whose operating characteristics have no closed form, validating it against three completed "
  "studies and establishing where the simulation's assumptions dominate the result.")

B("VEL-2019-002", "Holding viscosity and aggregation within injectable limits at antibody concentrations above the "
  "range where standard excipient systems work.")
S("VEL-2019-002", 2020, "Building on 180 milligrams per millilitre at 19 centipoise achieved in 2019, the year "
  "tested whether a second stabiliser class could break the remaining viscosity and colloidal-stability trade-off. "
  "It reached 200 milligrams per millilitre at 20 centipoise with monomer loss of 1.9%.")
S("VEL-2019-002", 2021, "The 220 milligrams per millilitre target was met in September 2021 at 18 centipoise with "
  "1.5% monomer loss, roughly 50% above the published limit for injectable antibody formulations. Whether the "
  "approach generalises across molecules became the next question.")
S("VEL-2019-002", 2022, "The year tested generality across seven conventional antibodies: five reached 220 "
  "milligrams per millilitre and two did not, with the failures traced to a self-association mode that the "
  "excipient system does not address. A descriptor for that mode was derived.")
S("VEL-2019-002", 2025, "The project's final year addressed tri-specific formats, whose additional junctions "
  "change the self-association surface. Two of three reached 190 milligrams per millilitre; the third's behaviour "
  "was explained by the junction-proximity descriptor developed in the developability project, and the project "
  "closed.")

B("VEL-2019-003", "Moving antibody manufacture from fed-batch to perfusion culture at commercial scale, where "
  "cell-retention fouling and steady-state control were unresolved.")
S("VEL-2019-003", 2021, "Having reached 60 days at 50 litres in 2020, the year scaled to 500 litres, where a "
  "48-day run was achieved after a retention-device sizing change. Behaviour at 2,000 litres remained untested and "
  "became the 2022 question.")

# ---------------------------------------------------------------- 2020-2021 one-offs
B("VEL-2020-005", "Assay chemistry and reader science for a rapid antigen test at the sensitivity limit of "
  "lateral-flow formats.")
S("VEL-2020-005", 2020, "The year's question was whether a lateral-flow format could reach the sensitivity needed "
  "to detect early infection, roughly tenfold below the published limit for the format. A signal-amplification "
  "chemistry achieved sixfold improvement, short of the target, and the limiting factor was shown to be "
  "non-specific binding rather than signal.")

B("VEL-2020-006", "Methods and instrumentation for collecting trial endpoints outside clinic visits with "
  "demonstrated equivalence to site-collected data.")
S("VEL-2020-006", 2020, "The founding year established equivalence for two endpoint classes and failure for a "
  "third, with the failure traced to sample handling time rather than to the remote setting. Instrumentation "
  "precision rather than participant compliance was the limiting factor.")
S("VEL-2020-006", 2021, "The project's final year addressed the instrumentation precision limit, reaching "
  "within-participant agreement of 7% against 16% at the start, and codified which endpoint classes can be "
  "collected remotely and which cannot, before closing.")

B("VEL-2020-007", "Characterising how single-use consumable variation affects process performance, so a process "
  "can be transferred between differing material sets.")
S("VEL-2020-007", 2021, "The project's final year extended the 2 litre predictive test to a second process type, "
  "cell culture rather than purification, where the mechanism proved to be leachable rather than surface driven. "
  "Two tests were therefore needed, which was documented before the project closed.")

B("VEL-2021-003", "A vaccine presentation stable outside cold chain, where excipient systems that protect in the "
  "freeze-dried state fail on reconstitution.")
S("VEL-2021-003", 2021, "The founding year established that the excipients which protect the immunogen during "
  "drying promote aggregation on reconstitution, with 14 of 19 formulations failing one or the other test. The "
  "mechanism was attributed to local concentration effects during rehydration.")
S("VEL-2021-003", 2022, "The project's final year resolved the conflict with a dual-excipient approach giving 6 "
  "months at 40 degrees Celsius with acceptable reconstitution, and closed as demand for the presentation "
  "disappeared.")

# ---------------------------------------------------------------- 2022-2025 one-offs and platforms
B("VEL-2022-001", "Predicting aggregation and immunogenicity liabilities from sequence and early biophysical data, "
  "so developability failures are caught before late-stage investment.")
S("VEL-2022-001", 2022, "The founding year built an aggregation prediction model after two candidates failed late "
  "on aggregation. Published sequence methods correlated at 0.55 to 0.65 on the company's molecules; adding early "
  "biophysical measurements raised this to 0.74 in cross-validation.")
S("VEL-2022-001", 2023, "Prospective validation on 31 molecules gave a correlation of 0.82, establishing the "
  "aggregation model as a decision tool, and the TAMARISK domain stability rule was incorporated. Immunogenicity "
  "prediction became the next question.")

B("VEL-2022-002", "Chromatographic and filtration science for engineered formats that co-purify with their own "
  "mispaired and aggregated species.")
S("VEL-2022-002", 2022, "The founding year established that mispaired bispecific species co-elute with product on "
  "every available resin chemistry, and that the difference exploitable for separation is conformational rather "
  "than chemical. A mixed-mode approach achieved 61% removal at 88% yield.")
S("VEL-2022-002", 2023, "Removal improved to 84% at 86% yield through a gradient and ligand-density change, and "
  "the mechanism was confirmed as differential conformational accessibility. Whether the approach transfers to "
  "conjugates was left open.")
S("VEL-2022-002", 2024, "The year addressed conjugate purification, where the payload changes the surface "
  "properties the separation depends on. Removal of under-conjugated species reached 79%, and a payload-dependent "
  "ligand selection rule was derived.")
S("VEL-2022-002", 2025, "The project's final year addressed tri-specific purification, where more species must be "
  "resolved, achieving 76% removal of the dominant mispaired species at 83% yield before the project closed with "
  "the purification knowledge codified.")

B("VEL-2022-004", "Device re-engineering to hold delivered dose constant with a replacement low-global-warming "
  "propellant whose physical properties differ materially.")
S("VEL-2022-004", 2022, "The founding year quantified how much of the delivered-dose change came from the "
  "propellant's different vapour pressure and density: 71% propellant, 29% formulation. A metering-chamber redesign "
  "recovered two-thirds of the delivered-dose shortfall.")

B("VEL-2023-002", "A multi-analyte oncology biomarker panel and its analytical validation, where single-marker "
  "selection had failed to predict response.")
S("VEL-2023-002", 2023, "The founding year established that no single marker predicted response above a "
  "concordance index of 0.62, and that a four-analyte combination including a spatial image feature reached 0.74 in "
  "cross-validation. Analytical validation of the combination was the open question.")
S("VEL-2023-002", 2024, "The year addressed analytical validation of a combination score, where the published "
  "frameworks address single analytes. Error propagation through the score was characterised, and the score's "
  "precision was shown to be dominated by one of the four analytes, which was then improved.")

B("VEL-2023-003", "Conjugation at scale, where mixing and mass-transfer behaviour change the drug-to-antibody "
  "distribution.")
S("VEL-2023-003", 2023, "The year established that the drug-to-antibody distribution broadens at scale because "
  "local reagent concentration gradients persist longer than the conjugation reaction takes. A feed and mixing "
  "strategy held the distribution within one unit for 80% of material at 200 litre scale.")

B("VEL-2023-005", "Whether calculated protein stability predictions are accurate enough to replace a screening "
  "tier in the biologics cascade.")
S("VEL-2023-005", 2023, "The year tested predictions against 94 measured variants. Predictions were within 2 "
  "degrees Celsius for 61% of variants against the 85% needed to replace measurement, and the errors were "
  "systematic for charged substitutions, which was documented as the method's limit.")

B("VEL-2023-006", "Demonstrating comparability of transferred processes where the receiving site's equipment "
  "differs in ways known to shift product quality.")
S("VEL-2023-006", 2023, "The year's question was which equipment differences actually move which quality "
  "attributes, rather than assuming all do. Of 14 identified differences, three affected attributes measurably, and "
  "a screening approach was developed that predicted their effect within specification tolerance.")

B("VEL-2024-004", "Chemistry for a second conjugate payload class, where the conjugation chemistry that worked "
  "for the first is unstable.")
S("VEL-2024-004", 2024, "The year established why the established linker chemistry degrades with the new payload: "
  "an intramolecular reaction between payload and linker, identified by nuclear magnetic resonance. Two alternative "
  "linkers were stable, one of which retained intracellular release.")

B("VEL-2024-005", "Controlling antibody charge heterogeneity in downstream processing to a tighter range than the "
  "installed process can hold.")
S("VEL-2024-005", 2024, "Following the host-level control achieved in 2023, the year addressed the downstream "
  "contribution. A displacement chromatography approach narrowed the acidic species range from 7 to 10% down to 7 "
  "to 8.5%, at a yield cost of 4 percentage points that was characterised and accepted.")

B("VEL-2024-007", "Mass-spectrometry methods to identify presented peptides at abundances below previous detection "
  "limits, for target discovery.")
S("VEL-2024-007", 2024, "The year's question was detection below about 50 copies per cell, where published "
  "immunopeptidomics loses coverage. An enrichment and acquisition change reached an estimated 12 copies per cell, "
  "identifying 340 peptides not detected by the standard workflow, of which 11 were tumour restricted.")

B("VEL-2024-008", "Automating biophysical characterisation to the throughput the design-make-test cycle requires.")
S("VEL-2024-008", 2024, "The year raised biophysical characterisation throughput from 24 to 180 molecules a week "
  "at sample volumes of 30 microlitres, which required solving an evaporation problem at low volume, and showed "
  "that two of six measurements lose fidelity at that scale and must stay manual.")

B("VEL-2025-001", "Testing design changes intended to decouple efficacy from the cytokine release that limited "
  "earlier engager formats.")
S("VEL-2025-001", 2025, "The year tested five design changes intended to separate efficacy from cytokine release. "
  "Two reduced cytokine release by more than half with efficacy retained in vitro, and the mechanism was attributed "
  "to the kinetics of target binding rather than to affinity.")

B("VEL-2025-002", "Whether an alternative payload-release mechanism improves delivery where tumour tissue "
  "penetration limits effect.")
S("VEL-2025-002", 2025, "The year's question was whether payload release can be made less dependent on tissue "
  "penetration. An extracellular-release mechanism gave 2.3-fold higher payload concentration in the "
  "poorly penetrated region but raised systemic exposure, and the trade-off was quantified.")

B("VEL-2025-003", "Integrating continuous capture and polishing steps whose coupled dynamics are not "
  "characterised.")
S("VEL-2025-003", 2025, "The year established that coupling the two continuous steps introduces an oscillation "
  "that neither step shows alone, traced to interaction between the capture cycle and the polishing step's "
  "residence-time distribution. A control change suppressed it and held product quality within specification.")

B("VEL-2025-004", "Predicting manufacturing process behaviour from sequence, tested against the company's own "
  "manufacturing record.")
S("VEL-2025-004", 2025, "The year tested whether titre and aggregation behaviour in manufacture can be predicted "
  "from sequence using the company's twenty-year record. Titre was predictable within twofold for 71% of molecules; "
  "aggregation was not predictable at all, and the asymmetry was traced to process-dependent factors absent from "
  "the sequence.")

# ---------------------------------------------------------------- CANDLEWICK early years, overview only
S("VEL-2018-003", 2018, "The group's founding year. Inter-pathologist agreement on the relevant tissue marker was "
  "about kappa 0.6, which set the noise floor on trial endpoints, and published automated scoring did not "
  "generalise across scanners or stains. Feature-engineered scoring reached kappa 0.68, with scanner sensitivity "
  "dominating the residual error.")
S("VEL-2018-003", 2019, "Convolutional models with stain normalisation raised agreement from kappa 0.68 to 0.79 "
  "against a consensus panel. Cross-scanner generalisation remained unresolved, with performance differing by up to "
  "0.09 kappa between scanner types.")
S("VEL-2018-003", 2020, "Agreement reached kappa 0.84 on two scanner types but failed on the third, which was "
  "traced during the year to focus-depth differences rather than to colour or resolution - a diagnosis that made "
  "the problem tractable.")
S("VEL-2018-003", 2021, "A focus-aware preprocessing step brought agreement to kappa 0.86 across all three scanner "
  "types and two stains, meeting the project's founding target against an inter-pathologist baseline of 0.6. The "
  "next question became multi-marker spatial relationships, which single-marker scoring cannot represent.")

S("VEL-2018-004", 2022, "The year's work supported the bispecific platform's gradient problem: a host and "
  "construct combination with faster intrinsic assembly was engineered, giving 3.1% mispairing under imposed oxygen "
  "gradients against 4.6% for the existing host, which contributed half of the eventual manufacturing-scale "
  "solution. Charge-variant control became the next question.")

# -*- coding: utf-8 -*-
"""Module 4: COPPICE conjugates, the next-generation engager format, the oncology
biomarker panel's 2025 year, and the KINGFISHER computational projects."""

from vel_mod1 import (BLURB, STAGE, DETAIL, PEOPLE, FIELD, FERRIER, KINV, MARCH,
                      ASTB, DESH, VELL)

SANK = "Dr Olumide Sankofa, Principal Scientist, ADC chemistry, COPPICE (competent professional)"
RAVE = "Dr Esme Ravensworth, SVP Biologics, TAMARISK (competent professional)"
LINDQ = "Dr Tobias Lindqvist, Head of Bioprocess Sciences, OSPREYLINE (competent professional)"
HALL = "Dr Wren Halloway, Principal Scientist, machine learning for molecular design (competent professional)"
DESHK = "Dr Rohan Deshmukh, Head of KINGFISHER (competent professional)"
VARGA2 = "Dr Anselm Varga, Chief Scientific Officer (competent professional)"
NANDS = "Dr Priya Nandakumar, SVP Translational Medicine (competent professional)"
LINDS = "Dr Freya Lindstrand, Principal Scientist, cell-line and expression engineering (competent professional)"

# ============================================================ VEL-2021-001
BLURB["VEL-2021-001"] = ("COPPICE linker and payload chemistry with a conjugation process giving a narrow "
 "drug-to-antibody distribution, plasma stability and demonstrated intracellular release.")
PEOPLE["VEL-2021-001"] = [SANK, RAVE, LINDQ, MARCH, KINV]
FIELD["VEL-2021-001"] = ("Chemistry and biology: bioconjugate chemistry and cancer pharmacology - site-selective "
 "linker and payload chemistry for antibody-drug conjugates")

STAGE[("VEL-2021-001", 2021)] = ("The programme's founding year. Published conjugation methods give "
 "drug-to-antibody distributions with substantial populations at zero and at eight or more, and the linkers stable "
 "in plasma release payload poorly inside the target cell. Site-selective chemistry gave a narrow distribution at "
 "milligram scale, but plasma stability was inadequate at 2.1 days against a 7-day requirement.")
DETAIL[("VEL-2021-001", 2021)] = dict(
 dates="Project opened April 2021; continuing at year end.",
 baseline_facts=[
  "Conjugation methods described in the literature by 2021 (lysine and interchain cysteine chemistries) gave drug-to-antibody distributions spanning 0 to 8 or more, with typically 20 to 35% of material outside one unit of the mean.",
  "Published site-selective approaches using engineered cysteines or enzymatic tagging narrowed the distribution but were reported at research scale only, with yields of 40 to 70%.",
  "Linkers reported as stable in plasma (non-cleavable or disulphide-hindered) were also reported to release payload poorly in the target cell, and the two properties were treated in the literature as a trade-off.",
  "Veltrane had no conjugate experience before 2021: the capability was assembled from the TAMARISK antibody platform, the OSPREYLINE process group and Dr Sankofa's recruitment in March 2021.",
  "The cell-line project had established in June 2021 that conjugation handles within 8 angstroms of the assembly interface destroy expression, which constrained where handles could be placed.",
  "Analytical methods for drug-to-antibody distribution in-house measured the mean but not the full distribution to better than 15% at the start of the year.",
 ],
 advance_facts=[
  "Target: a drug-to-antibody distribution with at least 80% of material within one unit of the target value, well beyond published non-site-selective chemistry.",
  "Target: plasma stability over 7 days with under 10% payload loss, while retaining demonstrated intracellular release.",
  "Target: an analytical method resolving the full distribution to better than 5%.",
  "The advance is in the field: reconciling plasma stability with efficient intracellular release for this payload class was an acknowledged open problem.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a linker can be stable in plasma yet released efficiently inside the cell for this payload class, or whether the published trade-off is intrinsic.",
   "why_not_readily_deducible": "Both properties depend on the same bond chemistry; the difference between the two environments is modest and whether it can be exploited for this payload was unknown."},
  {"uncertainty": "Whether site-selective conjugation gives a narrow distribution at the available handle positions, given the 8 angstrom expression constraint.",
   "why_not_readily_deducible": "Local environment governs conjugation efficiency, and the permitted positions had never been used for conjugation."},
  {"uncertainty": "Whether the distribution can be measured accurately enough to design against.",
   "why_not_readily_deducible": "Species differing by one payload are close in mass and hydrophobicity; existing methods could not resolve them reliably."},
 ],
 work_chronology=[
  {"date": "May 2021", "activity": "Analytical development: hydrophobic interaction chromatography coupled to native mass spectrometry for the full distribution.", "result": "Distribution resolved to 3.8% per species, meeting the analytical target and enabling the rest of the programme."},
  {"date": "June 2021", "activity": "Site-selective conjugation at the four permitted handle positions, 12 conjugates.", "result": "Two positions gave 84 and 87% of material within one unit of target; two gave below 60%, with the difference attributable to local steric environment."},
  {"date": "August 2021", "activity": "Linker panel: 9 linkers spanning cleavable, hindered-disulphide and non-cleavable chemistries, plasma stability measured.", "result": "Plasma stability ranged from 0.6 to 11 days; intracellular release measured in parallel showed the expected inverse relationship, with no linker achieving both."},
  {"date": "October 2021", "activity": "Mechanism work on the trade-off: the chemical environment of the linker in plasma and in the endosomal compartment compared, including pH, reductant concentration and enzyme activity.", "result": "Reductant concentration difference was smaller than assumed and enzyme activity larger, which pointed to enzymatic rather than reductive triggering as the route to break the trade-off."},
  {"date": "November 2021", "activity": "First enzymatically triggered linker designs, 7 conjugates.", "result": "Best: plasma stability 2.1 days with efficient intracellular release - the release problem solved, the stability problem not."},
  {"date": "December 2021", "activity": "Year-end review; strategy set to improve plasma stability of the enzymatic linker by masking the trigger.", "result": "Best position: 87% within one unit of target, plasma stability 2.1 days against 7 required, intracellular release demonstrated."},
 ],
 outcome_and_boundary=[
  "Resolved: an analytical method resolving the distribution to 3.8%; site-selective conjugation at 87% within one unit of target; the mechanistic basis of the stability-release trade-off, shown to be enzymatic rather than reductive.",
  "Not resolved: plasma stability (2.1 days against 7) at the release efficiency achieved.",
  "Carried into FY2022: masking the enzymatic trigger to gain plasma stability without losing release.",
  "Excluded: antibody supply from the biologics platform, which is claimed in those projects, and the payload licence fee.",
 ],
)

STAGE[("VEL-2021-001", 2022)] = ("Masking the enzymatic trigger raised plasma stability from 2.1 to 8.4 days with "
 "intracellular release retained, breaking the published trade-off. Bioanalysis then became the limiting problem: "
 "quantifying conjugate, total antibody and free payload independently in one sample.")
DETAIL[("VEL-2021-001", 2022)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2022: 87% of material within one unit of the target drug-to-antibody value; plasma stability 2.1 days against a 7-day requirement; intracellular release demonstrated with an enzymatically triggered linker.",
  "The stability-release trade-off had been shown in October 2021 to turn on enzymatic rather than reductive triggering, which identified trigger masking as the route to stability.",
  "The distribution analytical method resolves species to 3.8%.",
  "Published conjugate work through 2021 continued to treat plasma stability and intracellular release as a trade-off, with no reported linker achieving both for this payload class.",
  "In vivo evaluation requires simultaneous measurement of conjugate, total antibody and free payload, which in-house methods could only do in three separate preparations with 20 to 30% error.",
  "Two permitted handle positions were unusable because of local steric environment, leaving two viable positions.",
 ],
 advance_facts=[
  "Target: plasma stability of 7 days or more with under 10% payload loss, retaining the demonstrated intracellular release - which would break the published trade-off.",
  "Target: a single-preparation bioanalytical method quantifying conjugate, total antibody and free payload with under 10% error each.",
  "Target: in vivo demonstration that the stabilised linker gives higher intratumoural payload than a non-cleavable comparator.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the enzymatic trigger can be masked in plasma without preventing its recognition inside the cell.",
   "why_not_readily_deducible": "Masking relies on a difference in accessibility between the two environments whose magnitude was unknown; too much masking would block release entirely."},
  {"uncertainty": "Whether conjugate, total antibody and free payload can be separated in one preparation, given that the conjugate is a mixture of species.",
   "why_not_readily_deducible": "The analytes overlap chemically; whether a single extraction can preserve all three without cross-conversion had not been shown."},
  {"uncertainty": "Whether in vivo payload delivery follows from in vitro release.",
   "why_not_readily_deducible": "Tissue penetration and target expression heterogeneity intervene, and the relationship had not been quantified for this chemistry."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Trigger-masking designs: 14 conjugates with steric and electronic masking of the enzymatic trigger.", "result": "Plasma stability 3.2 to 9.1 days; three designs retained intracellular release, with the best at 8.4 days and release within 20% of the unmasked linker."},
  {"date": "April 2022", "activity": "Confirmed the masking mechanism by measuring trigger accessibility in plasma and in endosomal-mimetic conditions.", "result": "Accessibility differed 11-fold between conditions, which explained the result and gave a design parameter for future linkers."},
  {"date": "June 2022", "activity": "Bioanalytical development: a single-extraction method with orthogonal detection for the three analytes.", "result": "Errors 7, 6 and 9% for conjugate, total antibody and free payload; cross-conversion below 2%. Target met."},
  {"date": "August 2022", "activity": "In vivo study comparing the stabilised enzymatic linker with a non-cleavable comparator at matched exposure, 4 models.", "result": "Intratumoural payload 3.1 to 4.8-fold higher with the stabilised linker; plasma free payload was 2.2-fold higher as well, which was an unwanted finding."},
  {"date": "October 2022", "activity": "Investigated the raised plasma free payload: whether from conjugate instability or from payload recirculation after tumour release.", "result": "Recirculation accounted for most of it (the finding scaled with tumour burden), which was reassuring but had to be shown rather than assumed."},
  {"date": "November 2022", "activity": "Distribution optimisation at the two viable handle positions, 11 conjugates.", "result": "Best 91% within one unit of target, at a conjugation yield of 78%."},
 ],
 outcome_and_boundary=[
  "Resolved: plasma stability of 8.4 days with intracellular release retained, breaking the published trade-off, with the masking mechanism quantified (11-fold accessibility difference); a single-preparation bioanalytical method at 6 to 9% error; in vivo payload delivery 3.1 to 4.8-fold above a non-cleavable comparator.",
  "Resolved: the raised plasma free payload attributed to recirculation rather than conjugate instability.",
  "Carried into FY2023: a second-generation linker with lower recirculation, and the scale-up questions, which are handled in the separate conjugation process project.",
  "Excluded: antibody supply, payload licence fees, and the toxicology package.",
 ],
)

STAGE[("VEL-2021-001", 2023)] = ("Second-generation linker chemistry reduced payload recirculation by two-thirds "
 "and the programme established which payload-release kinetics give the widest therapeutic window. The scale-up "
 "questions were taken by the separate conjugation process project.")
DETAIL[("VEL-2021-001", 2023)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2023: 91% of material within one unit of the target drug-to-antibody value at 78% conjugation yield; plasma stability 8.4 days with intracellular release retained; intratumoural payload 3.1 to 4.8-fold above a non-cleavable comparator; plasma free payload 2.2-fold higher, attributed to recirculation.",
  "Trigger accessibility differs 11-fold between plasma and endosomal-mimetic conditions, which is the design parameter for masking.",
  "A single-preparation bioanalytical method quantifies conjugate, total antibody and free payload at 6 to 9% error.",
  "Published conjugate work in 2022-23 began to report enzymatically triggered linkers, but none reported plasma stability above about 5 days with retained release for this payload class.",
  "The relationship between release kinetics and therapeutic window had not been quantified: faster release gives more payload but also more systemic exposure.",
  "Scale-up of the conjugation step is handled in a separate project from 2023, so this project's work is chemistry and pharmacology.",
 ],
 advance_facts=[
  "Target: reduce plasma free payload by at least half, without losing intratumoural delivery.",
  "Target: establish the release-kinetics window that maximises the ratio of intratumoural to systemic payload, which no published work quantifies.",
  "Target: maintain 90% or more of material within one unit of the target distribution with the new chemistry.",
 ],
 uncertainties=[
  {"uncertainty": "Whether payload recirculation can be reduced by chemistry, given that it follows release rather than instability.",
   "why_not_readily_deducible": "Recirculation depends on the released payload's own disposition; whether a chemical modification can alter that without reducing potency was unknown."},
  {"uncertainty": "Where the optimum release rate lies, since faster release raises both intratumoural and systemic payload.",
   "why_not_readily_deducible": "The two scale differently with release rate but the relationship had never been measured; it required a series of conjugates differing only in release rate."},
  {"uncertainty": "Whether modified payloads retain cell-killing potency at the achieved intracellular concentrations.",
   "why_not_readily_deducible": "Modifications near the pharmacophore risk potency, and the tolerance of this payload class was uncharacterised."},
 ],
 work_chronology=[
  {"date": "February 2023", "activity": "Payload modifications intended to reduce recirculation after release, 13 conjugates.", "result": "Two modifications reduced plasma free payload by 61 and 68%; one lost 8-fold potency and was dropped, the other retained potency within twofold."},
  {"date": "April 2023", "activity": "Release-rate series: 8 conjugates differing only in linker release rate, with intratumoural and systemic payload measured.", "result": "The intratumoural-to-systemic ratio peaked at an intermediate release half-life of about 9 hours, falling at both faster and slower rates - the window quantified for the first time."},
  {"date": "June 2023", "activity": "Mechanistic explanation of the optimum: tissue penetration modelling against measured payload gradients.", "result": "Slow release wastes conjugate that leaves the tumour before releasing; fast release loses payload before the conjugate penetrates. The model reproduced the observed optimum within 2 hours."},
  {"date": "August 2023", "activity": "Combined best payload modification with the 9-hour release linker, 6 conjugates.", "result": "Intratumoural payload maintained at 4.1-fold above the non-cleavable comparator with plasma free payload down 64%; distribution 92% within one unit of target."},
  {"date": "October 2023", "activity": "Tolerability assessment of the combined conjugate against the first-generation chemistry at matched intratumoural exposure.", "result": "The dose giving equal intratumoural payload was tolerated at 2.3-fold higher level, confirming a widened window."},
  {"date": "November 2023", "activity": "Confirmed the chemistry on a second antibody to test generality.", "result": "Distribution 89% within one unit and release kinetics within 15% of the first antibody, so the chemistry is antibody-independent at these handle positions."},
 ],
 outcome_and_boundary=[
  "Resolved: plasma free payload reduced 64% with intratumoural delivery maintained; the release-kinetics optimum quantified at about a 9-hour half-life and explained mechanistically by a penetration model accurate to 2 hours; a 2.3-fold widened tolerability window; chemistry shown antibody-independent.",
  "Carried into FY2024: a second payload class, for which this chemistry is unstable.",
  "Excluded: conjugation scale-up, which is claimed under the separate conjugation process project; antibody supply; payload licence fees; and the toxicology package.",
 ],
)

STAGE[("VEL-2021-001", 2024)] = ("The largest project in the FY2024 claim. Work extended the chemistry to a second "
 "payload class, where the established linker proved unstable, and established a design rule relating payload "
 "structure to linker stability. Two of three new handle positions were made viable.")
DETAIL[("VEL-2021-001", 2024)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2024: first payload class settled, with 92% of material within one unit of target, plasma stability 8.4 days, a 9-hour release optimum, plasma free payload reduced 64% and a 2.3-fold widened tolerability window.",
  "The chemistry is antibody-independent at the two established handle positions (distribution within 3 percentage points across two antibodies).",
  "The cell-line project refined the handle-placement rule in 2024 to include a charge term as well as the 8 angstrom distance criterion.",
  "The second payload class has different hydrophobicity and a reactive centre closer to the linker attachment, and the established linker chemistry degrades with it, as identified in the payload diversification project.",
  "The formulation project showed in 2023-24 that surface-exposed payload causes gelation above about 140 milligrams per millilitre, and issued a design criterion for payload burial.",
  "Published conjugate chemistry by 2024 reported enzymatically triggered linkers for several payload classes but no general rule relating payload structure to linker stability.",
 ],
 advance_facts=[
  "Target: a linker chemistry stable for 7 days or more in plasma with the second payload class, retaining the 9-hour release optimum.",
  "Target: a design rule relating payload structure to linker stability, so that future payload classes do not require a full campaign.",
  "Target: meet the formulation project's payload-burial criterion without losing intracellular release.",
 ],
 uncertainties=[
  {"uncertainty": "Why the established linker degrades with the second payload, and whether the cause is intrinsic to the payload's reactive centre.",
   "why_not_readily_deducible": "Degradation could be intramolecular reaction, altered enzymatic accessibility or hydrolysis; the three have different remedies and could not be distinguished without mechanistic work."},
  {"uncertainty": "Whether payload burial, required for formulation, is compatible with enzymatic trigger accessibility.",
   "why_not_readily_deducible": "Both depend on the local environment around the attachment point, and whether the enzyme and the solvent see it differently was unknown."},
  {"uncertainty": "Whether a design rule can be expressed in measurable payload descriptors rather than case by case.",
   "why_not_readily_deducible": "Requires a dataset spanning payload structures, which did not exist and had to be generated."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Mechanistic investigation of the degradation with the second payload, using nuclear magnetic resonance and forced-degradation studies.", "result": "An intramolecular reaction between the payload's reactive centre and the linker's trigger was identified; hydrolysis and accessibility were excluded."},
  {"date": "April 2024", "activity": "Linker redesign placing a conformational break between payload and trigger, 17 conjugates.", "result": "Plasma stability 7.6 days achieved for the second payload class with release half-life 11 hours, close to the optimum."},
  {"date": "June 2024", "activity": "Payload-burial variants to meet the formulation criterion, 9 conjugates, with trigger accessibility measured.", "result": "Burial reduced trigger accessibility by only 1.4-fold against the 11-fold plasma-to-endosomal difference, so burial and triggering proved compatible - a result that was not obvious in advance."},
  {"date": "August 2024", "activity": "Payload-structure dataset assembled across 21 payload-linker combinations spanning three payload classes; stability regressed on measured descriptors.", "result": "Two descriptors (reactive-centre electrophilicity and attachment-point steric bulk) explained 81% of stability variance, giving a usable design rule."},
  {"date": "October 2024", "activity": "Prospective test of the rule on two payload-linker combinations not used in fitting.", "result": "Stability predicted within 1.3 days for both, confirming the rule."},
  {"date": "November 2024", "activity": "Handle position extension: three new positions tested against the refined placement rule, with conjugation and expression measured.", "result": "Two of three were viable at 88 and 90% within one unit of target; the third failed on expression as the charge term predicted."},
 ],
 outcome_and_boundary=[
  "Resolved: the degradation mechanism with the second payload (intramolecular reaction with the trigger) and a redesign giving 7.6-day plasma stability at an 11-hour release half-life; compatibility of payload burial with enzymatic triggering; a prospectively validated design rule explaining 81% of stability variance.",
  "Carried into FY2025: payload release in poorly penetrated tumour regions, which the separate release-mechanism project takes up.",
  "Excluded: conjugation scale-up and process work, antibody supply, payload licence fees, and clinical and toxicology material supply.",
 ],
)

STAGE[("VEL-2021-001", 2025)] = ("The project's final year consolidated the conjugate chemistry: a third payload "
 "class was brought in using the design rule alone, without a discovery campaign, which was the test of whether "
 "the knowledge was general. The project closed in October 2025 with the chemistry and its rules codified.")
DETAIL[("VEL-2021-001", 2025)] = dict(
 dates="Continuing to closure in October 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: linker chemistries established for two payload classes, with plasma stability of 8.4 and 7.6 days, release half-lives of 9 and 11 hours and distributions of 89 to 92% within one unit of target.",
  "A design rule relating payload structure to linker stability explains 81% of variance from two measured descriptors and predicted two held-out combinations within 1.3 days.",
  "Payload burial, required to reach 195 milligrams per millilitre in formulation, is compatible with enzymatic triggering (accessibility reduced only 1.4-fold).",
  "Four handle positions are now viable, with placement governed by the refined 8 angstrom and charge rule from the cell-line project.",
  "Published conjugate chemistry by the end of 2024 still offered no general rule relating payload structure to linker stability.",
  "A third payload class, structurally distinct from both existing classes, was selected in late 2024 for the next programme.",
 ],
 advance_facts=[
  "Target: bring the third payload class to 7 days or more plasma stability and a release half-life within 3 hours of the optimum, using the design rule alone rather than a discovery campaign.",
  "Target: establish whether the two descriptors suffice for a payload class outside the range used to fit them.",
  "Target: codify the conjugate chemistry, the design rule and its limits as the project's closing deliverable.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the design rule extrapolates to a payload class outside the descriptor range it was fitted on.",
   "why_not_readily_deducible": "Extrapolation behaviour of an empirical two-descriptor rule could not be assumed, particularly as the third class sits beyond the fitted electrophilicity range."},
  {"uncertainty": "Whether the release optimum of about 9 hours holds for a payload with different tissue disposition.",
   "why_not_readily_deducible": "The optimum arises from the interaction of penetration and release; a payload with different diffusion behaviour could shift it."},
  {"uncertainty": "Whether a design-rule-only approach produces a conjugate good enough for development, or whether some empirical optimisation remains necessary.",
   "why_not_readily_deducible": "This is the test of the rule's practical sufficiency and could only be answered by trying it."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Linker designed for the third payload class from the design rule alone, 4 conjugates made.", "result": "Plasma stability 5.1 to 6.4 days against the 7-day target: the rule's prediction was 7.2 days, so it over-predicted by about 1 day at the edge of its range."},
  {"date": "April 2025", "activity": "Diagnosed the shortfall: a third degradation route specific to the new payload's attachment chemistry identified by forced degradation.", "result": "A third descriptor (attachment-bond polarity) was added to the rule, which then fitted all 25 combinations at 86% of variance."},
  {"date": "June 2025", "activity": "Second design iteration using the three-descriptor rule, 5 conjugates.", "result": "Plasma stability 7.9 days with release half-life 10 hours; distribution 90% within one unit of target. Target met with one iteration rather than a campaign."},
  {"date": "August 2025", "activity": "Release-optimum check for the third payload using a four-point release series and the penetration model.", "result": "Optimum at about 12 hours rather than 9, consistent with the payload's lower tissue diffusivity; the penetration model predicted the shift within 2 hours."},
  {"date": "September 2025", "activity": "In vivo confirmation of the third-class conjugate against a non-cleavable comparator.", "result": "Intratumoural payload 3.6-fold higher with plasma free payload comparable to the second-generation first-class conjugate."},
  {"date": "October 2025", "activity": "Project closure; conjugate chemistry, the three-descriptor design rule, the release-optimum model and the handle-placement constraints codified with their validated ranges.", "result": "Project closed. The rule's over-prediction at the edge of its range is documented as a limit, and one design iteration is stated as the realistic expectation for a new payload class."},
 ],
 outcome_and_boundary=[
  "Resolved: the third payload class brought to 7.9 days' plasma stability and a 10-hour release half-life with one design iteration; a third degradation route identified and added to the rule, which now explains 86% of variance across 25 combinations; the release optimum's dependence on tissue diffusivity confirmed and predicted within 2 hours.",
  "R&D ended with the October 2025 codification; later conjugate work will be claimed in the programmes that need it.",
  "Excluded: conjugation scale-up and process work, antibody supply, payload licence fees, clinical and toxicology material supply.",
  "Merged-scheme note for FY2025: all chemistry was performed by Veltrane staff at Carrow Vale and Brackenholt; no overseas or contracted-out expenditure is included in this project.",
 ],
)

# ============================================================ VEL-2023-001
BLURB["VEL-2023-001"] = ("TAMARISK next-generation T-cell engager format: a redesigned format intended to widen "
 "the therapeutic window that first-generation formats could not separate from on-target toxicity.")
PEOPLE["VEL-2023-001"] = [RAVE, MARCH, NANDS, LINDS, ASTB]
FIELD["VEL-2023-001"] = ("Biology: protein engineering and immunology - therapeutic-window engineering in "
 "T-cell-engaging bispecific antibody formats")

STAGE[("VEL-2023-001", 2023)] = ("The format's founding year. Published engager formats achieve potent target cell "
 "killing but their efficacious and cytokine-release-limited exposures lie within about threefold of each other. "
 "Eleven candidate domains were triaged with the platform's stability rule, and three redesigned formats were "
 "built, the best separating killing from cytokine release by 9-fold in vitro.")
DETAIL[("VEL-2023-001", 2023)] = dict(
 dates="Project opened February 2023; continuing at year end.",
 baseline_facts=[
  "Published T-cell engager formats in 2022-23 reported efficacious exposures within about threefold of the exposure at which cytokine release becomes dose limiting, which forces step-up dosing and hospital administration.",
  "The literature attributed the narrow window variously to affinity, valency and the geometry of the engagement, without a quantitative separation of their contributions.",
  "Veltrane's TAMARISK platform provides a format with 1.9% mispairing at 2,000 litre scale and a validated domain stability triage rule with a 59.5 degrees Celsius midpoint.",
  "The company had no prior engager experience; the capability came from the bispecific platform and the translational group.",
  "In vitro assays relating target cell killing to cytokine release were not available in-house at the start of the year and had to be built, with no reference engager to calibrate against other than published chemotypes remade in house.",
  "Published attempts to widen the window by reducing affinity were reported to lose efficacy proportionally, so affinity reduction alone was not expected to work.",
 ],
 advance_facts=[
  "Target: separate target cell killing from cytokine release by at least 10-fold in vitro, against the roughly threefold separation reported for published formats.",
  "Target: quantify the independent contributions of affinity, valency and engagement geometry to the window, which the literature does not.",
  "Target: achieve this in a format that retains the platform's manufacturability, so the solution is developable rather than a laboratory curiosity.",
 ],
 uncertainties=[
  {"uncertainty": "Whether killing and cytokine release can be separated at all, or whether both follow the same engagement event.",
   "why_not_readily_deducible": "Both depend on T-cell activation; whether the two outputs have different thresholds or kinetics was not established for any format."},
  {"uncertainty": "Which design variable - affinity, valency or geometry - carries the separation.",
   "why_not_readily_deducible": "They covary in every published format; separating them required a designed matrix of constructs that had to be made."},
  {"uncertainty": "Whether in vitro separation predicts anything in vivo.",
   "why_not_readily_deducible": "In vitro cytokine release assays were known to correlate poorly with clinical cytokine release syndrome; the relationship had to be treated as unvalidated."},
 ],
 work_chronology=[
  {"date": "March 2023", "activity": "Built killing and cytokine-release assays, calibrated against three published engager chemotypes remade in house.", "result": "Assays reproduced the published roughly threefold separation for all three chemotypes, which validated the measurement."},
  {"date": "April 2023", "activity": "Domain triage using the platform's stability rule across 11 candidate binding domains.", "result": "Six passed directly, three required stabilisation and two were rejected; the rule saved an estimated three months of construct work."},
  {"date": "June 2023", "activity": "Design matrix: 18 constructs varying affinity, valency and inter-domain geometry independently.", "result": "Geometry carried most of the separation (up to 6-fold), valency some (2.1-fold) and affinity almost none once geometry was fixed - the central finding of the year."},
  {"date": "August 2023", "activity": "Three redesigned formats built from the geometry finding and characterised.", "result": "Best format separated killing from cytokine release by 9.2-fold in vitro, close to the target."},
  {"date": "October 2023", "activity": "Kinetic investigation of the mechanism: binding and signalling kinetics measured for the best and worst geometries.", "result": "Separation tracked the dwell time of the engagement complex rather than its affinity, which explained why affinity reduction fails and was a non-obvious result."},
  {"date": "November 2023", "activity": "Manufacturability check of the best format in the platform process at 200 litre scale.", "result": "Mispairing 2.4%, slightly above the platform's 1.9% but acceptable; titre 1.8 grams per litre."},
 ],
 outcome_and_boundary=[
  "Resolved: the design variable carrying the separation (engagement geometry, up to 6-fold, against 2.1-fold for valency and negligible for affinity) and the mechanism (complex dwell time rather than affinity); a format with 9.2-fold in vitro separation; manufacturability confirmed at 200 litre scale.",
  "Not resolved: the 10-fold target, and whether in vitro separation translates in vivo.",
  "Carried into FY2024: in vivo demonstration of the window.",
  "Excluded: material supply for toxicology, and the external donor cell material beyond the experimental sets.",
 ],
)

STAGE[("VEL-2023-001", 2024)] = ("In vivo work demonstrated the widened window in two models, but cytokine release "
 "behaviour in vivo was not explained by the in vitro dwell-time model, which became the central open question for "
 "2025.")
DETAIL[("VEL-2023-001", 2024)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2024: best format separating killing from cytokine release by 9.2-fold in vitro, with the separation attributed to engagement complex dwell time rather than affinity; manufacturable at 2.4% mispairing and 1.8 grams per litre at 200 litre scale.",
  "Published engager formats continued to report roughly threefold separation, and in vitro to in vivo correlation for cytokine release remained acknowledged as poor.",
  "Geometry carries up to 6-fold of the separation, valency 2.1-fold and affinity almost none once geometry is fixed.",
  "No in vivo data existed for any Veltrane engager format.",
  "Available in vivo models reconstitute human immune cells imperfectly, and the published literature warns that cytokine release in such models under-reports the clinical phenomenon.",
  "The developability project's immunogenicity work had flagged non-natural junction epitopes as a systematic risk for engineered formats, with 9 of 34 junction peptides immunogenic in vitro.",
 ],
 advance_facts=[
  "Target: demonstrate in vivo that the redesigned geometry gives at least a 5-fold separation between efficacious and cytokine-limited exposures, which no published format achieves.",
  "Target: establish whether the dwell-time model predicts in vivo behaviour, which would make it a design tool rather than an in vitro observation.",
  "Target: reach 10-fold in vitro separation with a second-generation geometry.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the in vitro dwell-time relationship predicts in vivo cytokine release, given that the in vivo system involves trafficking and tissue context absent in vitro.",
   "why_not_readily_deducible": "The additional variables could dominate; the published poor correlation for other formats made failure a real possibility."},
  {"uncertainty": "Whether the models' imperfect immune reconstitution under-reports cytokine release in a way that invalidates the comparison.",
   "why_not_readily_deducible": "Required internal comparison across models with differing reconstitution, which had not been done for engagers."},
  {"uncertainty": "Whether further geometry change can add separation, or whether dwell time has been optimised.",
   "why_not_readily_deducible": "The relationship between geometry and dwell time was empirical, with no theory giving the achievable limit."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Second-generation geometry series, 14 constructs informed by the dwell-time model.", "result": "Best in vitro separation 12.4-fold, exceeding the 10-fold target; dwell time correlated with separation at R-squared 0.79 across the series."},
  {"date": "April 2024", "activity": "In vivo efficacy and cytokine measurement in the first model, 4 constructs spanning the separation range.", "result": "Efficacious exposures as predicted; cytokine release did not rank as in vitro, with two constructs reversing order."},
  {"date": "June 2024", "activity": "Investigated the reversal: immune reconstitution quantified and trafficking measured in both available models.", "result": "Reconstitution differences accounted for part of it; the reversed constructs both had longer tissue residence, which in vitro assays cannot represent - a mechanistic explanation and a model limitation."},
  {"date": "August 2024", "activity": "Second model with better reconstitution, same 4 constructs.", "result": "Separation between efficacious and cytokine-limited exposures 5.8 and 6.4-fold for the two best constructs, meeting the in vivo target; ranking still imperfect against in vitro."},
  {"date": "October 2024", "activity": "Extended the dwell-time model with a tissue-residence term, refitted on the combined in vitro and in vivo dataset.", "result": "The extended model explained 71% of in vivo separation variance against 34% for dwell time alone, making it usable for design with stated limits."},
  {"date": "November 2024", "activity": "Junction immunogenicity assessment of the best two constructs with the developability project.", "result": "One construct's junction was immunogenic in vitro and was redesigned; the redesign retained separation within 10%."},
 ],
 outcome_and_boundary=[
  "Resolved: in vivo demonstration of a 5.8 to 6.4-fold separation between efficacious and cytokine-limited exposures, against roughly threefold for published formats; the in vitro to in vivo ranking discrepancy explained by tissue residence and model reconstitution; an extended model explaining 71% of in vivo variance; a junction immunogenicity liability found and designed out.",
  "Not resolved: whether the in vivo separation translates to patients, which no preclinical model can answer.",
  "Carried into FY2025: cytokine-release mitigation design, which the separate mitigation project takes up, and candidate selection.",
  "Excluded: toxicology and clinical material supply, external donor cell material beyond the experimental sets, and the regulatory strategy work begun in the autumn.",
 ],
)

STAGE[("VEL-2023-001", 2025)] = ("The format's final year in this dataset reached candidate selection in September "
 "2025 on a profile of 6.9-fold in vivo separation with manufacturability at 2,000 litre scale, and the format "
 "design rules were codified before the project closed.")
DETAIL[("VEL-2023-001", 2025)] = dict(
 dates="Continuing to candidate selection in September 2025 and project closure in November 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: in vivo separation between efficacious and cytokine-limited exposures of 5.8 to 6.4-fold; an extended dwell-time plus tissue-residence model explaining 71% of in vivo separation variance; one junction immunogenicity liability designed out.",
  "In vitro separation reaches 12.4-fold but ranks in vivo behaviour imperfectly, which the tissue-residence term partly corrects.",
  "The format is manufacturable at 2.4% mispairing and 1.8 grams per litre at 200 litre scale; 2,000 litre behaviour was untested for this format.",
  "The separate cytokine-release mitigation project is testing five design changes intended to decouple efficacy from cytokine release, of which two reduced release by more than half in vitro.",
  "Published engager formats by the end of 2024 continued to report roughly threefold separation and to require step-up dosing.",
  "The platform project's tri-specific work suggests engager formats could in principle carry a third domain, but that is outside this project.",
 ],
 advance_facts=[
  "Target: a development candidate with at least 6-fold in vivo separation, manufacturable at 2,000 litre scale with mispairing under 3%.",
  "Target: incorporate the mitigation project's best design change and confirm it does not cost efficacy in vivo.",
  "Target: codify format design rules relating geometry, dwell time and tissue residence to the window, as the project's deliverable.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the mitigation design changes, selected on in vitro cytokine release, improve the in vivo window or merely the in vitro measure.",
   "why_not_readily_deducible": "The in vitro to in vivo discrepancy had already been demonstrated for geometry; the same risk applies to mitigation designs."},
  {"uncertainty": "Whether the format holds its pairing fidelity at 2,000 litre scale, given that fidelity at scale was a hard problem for the bispecific platform.",
   "why_not_readily_deducible": "The engager's geometry differs from the platform's standard construct, and gradient sensitivity is construct dependent."},
  {"uncertainty": "Whether the design rules are general enough to state, given that they rest on one domain pair and two models.",
   "why_not_readily_deducible": "Only prospective testing on a different domain pair answers this, which is why the rules are documented with limits."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Best two mitigation design changes incorporated into the lead format, 6 constructs, characterised in vitro and in the better in vivo model.", "result": "One change raised in vivo separation from 6.4 to 6.9-fold; the other improved in vitro release by half but did nothing in vivo, confirming the earlier discrepancy."},
  {"date": "April 2025", "activity": "Mechanistic check on why the second change failed in vivo.", "result": "Its effect depended on a cell population poorly represented in the model; documented as a limitation of the preclinical system rather than of the design."},
  {"date": "June 2025", "activity": "2,000 litre campaign for the lead format using the platform's gradient control strategy.", "result": "Mispairing 2.6% and titre 1.9 grams per litre: manufacturability confirmed at commercial scale."},
  {"date": "August 2025", "activity": "Full characterisation of the lead and backup: developability assessment, immunogenicity classification and formulation behaviour at high concentration.", "result": "Lead classified low immunogenicity risk; injectable to 185 milligrams per millilitre; no aggregation liability detected."},
  {"date": "September 2025", "activity": "Candidate selection review, 18 September 2025.", "result": "Candidate selected on 6.9-fold in vivo separation, 2.6% mispairing at 2,000 litres and a complete developability profile. The project's founding objective - a window wider than the published threefold - was achieved."},
  {"date": "November 2025", "activity": "Project closure; format design rules codified, relating engagement geometry to dwell time, tissue residence and the observed window, with the preclinical model's limitations stated.", "result": "Rules documented and prospectively untested on a second domain pair, which is stated explicitly as their principal limit."},
 ],
 outcome_and_boundary=[
  "Resolved: a development candidate with 6.9-fold in vivo separation, against roughly threefold for published formats, manufacturable at 2,000 litre scale (2.6% mispairing, 1.9 grams per litre) with a complete developability profile.",
  "Resolved: the in vitro to in vivo discrepancy attributed, for the failed mitigation change, to a cell population poorly represented in the preclinical model.",
  "R&D on the format ended at the November 2025 codification; subsequent clinical development is outside this project.",
  "Excluded: clinical and toxicology material supply, regulatory strategy and submission work, external donor cell material beyond the experimental sets.",
  "Merged-scheme note for FY2025: all work was performed by Veltrane staff at Brackenholt and Carrow Vale; no overseas or contracted-out expenditure is included.",
 ],
)

# ============================================================ VEL-2023-002 (2025 detail)
BLURB["VEL-2023-002"] = ("A multi-analyte oncology biomarker panel and its analytical validation, where "
 "single-marker patient selection had failed to predict response.")
PEOPLE["VEL-2023-002"] = [MARCH, NANDS, KINV, HALL]
FIELD["VEL-2023-002"] = ("Biology and mathematics: molecular pathology and biostatistics - analytical validation "
 "of a multi-analyte biomarker score for patient selection")

STAGE[("VEL-2023-002", 2025)] = ("The panel's final year moved from analytical validation to prospective clinical "
 "use: whether the four-analyte score assigns patients correctly in real time, and whether its stated uncertainty "
 "is honest. Prospective concordance was 0.71 with calibrated intervals, and the panel was locked in October 2025.")
DETAIL[("VEL-2023-002", 2025)] = dict(
 dates="Continuing to the panel lock in October 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: a four-analyte score, including a spatial image feature from the pathology project, reaching a concordance index of 0.74 in cross-validation against 0.62 for the best single marker.",
  "Analytical validation in 2024 characterised error propagation through the score and showed its precision was dominated by one analyte, which was then improved.",
  "The pathology pipeline delivers a calibrated spatial feature within 41 hours, with about 5% of cases returned as uninformative under a reduced-feature rule.",
  "Published multi-analyte selection scores in 2024-25 were commonly reported without error propagation or calibrated uncertainty, which is the gap this work addresses.",
  "Cross-validated performance is known to overstate prospective performance, typically by 0.03 to 0.08 of concordance index in the company's own experience.",
  "No prospective dataset existed for the score at the start of the year.",
 ],
 advance_facts=[
  "Target: prospective concordance index above 0.68, with the shortfall from cross-validation no worse than 0.06.",
  "Target: calibrated predictive intervals whose stated 80% coverage holds at 75% or better in prospective use.",
  "Target: establish which analyte can be dropped without material loss, since a three-analyte panel is substantially cheaper to run and faster to deliver.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the score's cross-validated performance survives prospectively, given the known optimism of cross-validation and the number of analytes.",
   "why_not_readily_deducible": "The size of the optimism depends on the correlation structure of the analytes, which had not been characterised prospectively."},
  {"uncertainty": "Whether uncertainty propagated from four analytes with different error structures can be calibrated.",
   "why_not_readily_deducible": "Error propagation through a non-linear score with correlated inputs has no closed form here, and the correlations were only partly known."},
  {"uncertainty": "Whether an analyte can be dropped without loss, which depends on how much unique information it carries rather than on its univariate performance.",
   "why_not_readily_deducible": "Requires a prospective dataset, since retrospective redundancy estimates were unstable."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Prospective cohort opened with the score computed and locked before outcome, 148 patients.", "result": "Enrolment completed in June; all four analytes available for 139 patients, with 9 incomplete because of the pathology pipeline's uninformative rule."},
  {"date": "April 2025", "activity": "Error propagation and calibration work using a resampling approach that respects the measured analyte correlations.", "result": "Initial 80% intervals had 71% coverage; a correlation-aware recalibration raised this to 78%."},
  {"date": "July 2025", "activity": "Prospective performance analysis at the first outcome read.", "result": "Concordance index 0.71 against 0.74 cross-validated, a shortfall of 0.03, within expectation and meeting the target."},
  {"date": "August 2025", "activity": "Analyte-dropping analysis on the prospective data, each analyte removed in turn.", "result": "Dropping one analyte cost 0.01 of concordance; dropping any other cost 0.05 to 0.09. A three-analyte panel was therefore viable, which halves turnaround."},
  {"date": "September 2025", "activity": "Confirmation of the three-analyte score's calibration and precision.", "result": "Concordance index 0.70 with 80% interval coverage of 77%; precision improved because the dropped analyte was the second-largest error contributor."},
  {"date": "October 2025", "activity": "Panel locked at three analytes with its calibration, intervals and uninformative-case rule documented.", "result": "Panel and its performance characteristics codified; routine running of the panel for studies from this point is service work."},
 ],
 outcome_and_boundary=[
  "Resolved: prospective performance (concordance index 0.71 for four analytes, 0.70 for three, against 0.74 cross-validated), correlation-aware calibration giving 77 to 78% coverage for stated 80% intervals, and the redundancy question, allowing a three-analyte panel that halves turnaround.",
  "R&D ended at the October 2025 panel lock, when the score, its calibration and its limits were codified.",
  "Excluded: routine panel running for studies, slide preparation and scanning, the pathology pipeline's infrastructure costs, and the external reagent supply beyond the experimental sets.",
 ],
)

# ============================================================ VEL-2024-001
BLURB["VEL-2024-001"] = ("KINGFISHER generative sequence design: training and evaluating generative models on "
 "Veltrane's own antibody assay corpus to propose sequences with specified binding and developability properties, "
 "and measuring where the models fail.")
PEOPLE["VEL-2024-001"] = [DESHK, HALL, RAVE, VARGA2]
FIELD["VEL-2024-001"] = ("Computer science and biology: machine learning - generative sequence models for antibody "
 "design with experimentally measured hit rates")

STAGE[("VEL-2024-001", 2024)] = ("KINGFISHER's founding project. Published generative antibody design reports "
 "experimental hit rates in the low single-digit percentages on binding and developability jointly. Two design "
 "campaigns were run with measured outcomes: the joint hit rate reached 9%, against a 15% target, and the failures "
 "were characterised rather than discarded.")
DETAIL[("VEL-2024-001", 2024)] = dict(
 dates="Project opened January 2024 on the formation of KINGFISHER; continuing at year end. Two design-and-test campaigns completed.",
 baseline_facts=[
  "Published generative sequence models by late 2023 proposed antibody variants with plausible structure, but reported experimental hit rates on binding and developability jointly were in the low single-digit percentages, typically 2 to 5%.",
  "Published work rarely reported the denominator or the developability criterion, so the comparison baseline had to be reconstructed carefully from the papers that did.",
  "Veltrane's own assay corpus covers about twenty years, but the 2022 data architecture work established that only 61% of historical records are comparable enough to train on after harmonisation.",
  "The company's conventional discovery route gives a joint hit rate of about 7% from a display campaign plus developability triage, which is the internal benchmark any model must beat to be useful.",
  "The developability project provides prospectively validated aggregation prediction at 0.82 correlation and immunogenicity classification at 81% balanced accuracy, which define the developability criterion.",
  "The TAMARISK domain stability triage rule (59.5 degrees Celsius midpoint) constrains which designed sequences are usable in engineered formats.",
 ],
 advance_facts=[
  "Target: a design-and-selection loop with an experimentally verified joint hit rate above 15% on binding and developability, roughly three times published rates and twice the internal benchmark.",
  "Target: establish which model failures are data-limited and which are architecture-limited, which determines where further effort should go.",
  "Target: a comparison against the company's conventional route run on the same target under the same criteria, which published work does not provide.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a generative model trained on the company's harmonised corpus can propose sequences that satisfy binding and developability jointly at a useful rate.",
   "why_not_readily_deducible": "Published hit rates are low and inconsistently defined, and the corpus size is far smaller than public sequence databases; whether the domain-specific assay data compensate was unknown."},
  {"uncertainty": "Whether failures arise from the model's sequence proposals or from the property filters applied to them.",
   "why_not_readily_deducible": "Both produce the same observed hit rate; separating them required testing unfiltered proposals, which costs experimental capacity."},
  {"uncertainty": "Whether the model generalises across target classes or learns target-specific patterns.",
   "why_not_readily_deducible": "Required a second campaign on an unrelated target class, which was run deliberately for this purpose."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Corpus harmonisation and training-set construction from the 2022 data architecture, with explicit record-comparability rules.", "result": "41,200 usable sequence-assay records from 67,500 total; held-out test sets defined by target family to avoid leakage."},
  {"date": "April 2024", "activity": "First campaign: 96 designed sequences for target class A expressed and tested for binding, with developability measured on binders.", "result": "Joint hit rate 11% (11 of 96); binding hit rate 27%; most losses were on developability, chiefly self-association."},
  {"date": "June 2024", "activity": "Unfiltered-proposal experiment: 48 sequences taken without the property filters, to separate model from filter failures.", "result": "Joint hit rate 4% unfiltered against 11% filtered: the filters add value, so the limitation is the model's proposals rather than the filtering."},
  {"date": "August 2024", "activity": "Second campaign on an unrelated target class B, 96 sequences.", "result": "Joint hit rate 7% (7 of 96): lower than class A, with the difference traced to sparser training data for that class - evidence of a data limitation rather than an architecture limitation."},
  {"date": "September 2024", "activity": "Head-to-head comparison with the conventional display-plus-triage route on target class A under identical criteria.", "result": "Conventional route 8% joint hit rate from 120 molecules; the model route 11% - better, but within the uncertainty of the comparison, which was stated rather than glossed."},
  {"date": "October 2024", "activity": "Data-scaling study: models retrained on 25, 50 and 100% of the corpus.", "result": "Joint hit rate scaled roughly logarithmically with data volume, projecting about 14% at twice the current corpus - which set the 2025 strategy towards data generation rather than architecture change."},
  {"date": "December 2024", "activity": "Year-end review combining both campaigns.", "result": "Joint hit rate 9% across 192 designed sequences, against a 15% target; failure modes characterised and documented, with self-association the dominant developability failure."},
 ],
 outcome_and_boundary=[
  "Resolved: a measured joint hit rate of 9% across 192 experimentally tested designs, against published rates of 2 to 5% and an internal benchmark of 7 to 8%; the limitation attributed to model proposals rather than property filters (4% unfiltered against 11% filtered); the data dependence established by a scaling study.",
  "Not resolved: the 15% joint hit rate target.",
  "Carried into FY2025: data generation to exploit the observed scaling, and the self-association failure mode.",
  "Excluded: the laboratory data platform's running costs, vendor model licences and hosted inference for non-experimental purposes; data and cloud costs are claimed only for the training and evaluation runs described here.",
 ],
)

STAGE[("VEL-2024-001", 2025)] = ("The project's final year. Purpose-generated training data and a recalibrated "
 "selection step raised the joint hit rate to 17% on one target class but only 6% on another, which is itself the "
 "year's finding, and the project closed with the honest asymmetry documented.")
DETAIL[("VEL-2024-001", 2025)] = dict(
 dates="Continuing to closure in November 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: joint hit rate 9% across 192 experimentally tested designs; the limitation attributed to model proposals rather than property filters; hit rate scaling roughly logarithmically with corpus size, projecting about 14% at twice the data.",
  "Self-association was the dominant developability failure mode in the 2024 campaigns.",
  "The corpus comprised 41,200 usable records after harmonisation, with target class B markedly sparser than class A.",
  "The property-prediction project's calibration work was running in parallel, since over-confident property predictions were known to waste experimental capacity.",
  "Published generative antibody design in 2024-25 reported improving hit rates, with the best-documented campaigns in the 5 to 10% range on comparable joint criteria.",
  "The automation project's closed-loop capability became available during the year, which changed how quickly designed sequences could be tested.",
 ],
 advance_facts=[
  "Target: joint hit rate above 15% on at least one target class, verified experimentally, which would exceed both published rates and the internal conventional benchmark by a clear margin.",
  "Target: establish whether purpose-generated training data give the improvement the scaling study predicted, which tests the data-limitation hypothesis directly.",
  "Target: reduce the self-association failure mode specifically, since it accounted for most developability losses.",
 ],
 uncertainties=[
  {"uncertainty": "Whether purpose-generated data improve the hit rate as the scaling study projected, or whether the scaling reflected data diversity rather than volume.",
   "why_not_readily_deducible": "The scaling study varied volume by subsampling existing data, which confounds volume with diversity; only new data of chosen composition separates them."},
  {"uncertainty": "Whether the self-association failure can be addressed in the generative step rather than by filtering, which would raise the proposal quality rather than discarding more proposals.",
   "why_not_readily_deducible": "Self-association depends on surface property combinations that the model represents only implicitly, and whether conditioning on it works was untested."},
  {"uncertainty": "Whether improvements transfer across target classes, given the 2024 asymmetry.",
   "why_not_readily_deducible": "The asymmetry's cause was attributed to data sparsity, but a target-class-specific effect could not be excluded."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Purpose-generated training data: 2,100 sequence-assay records produced with composition chosen to fill identified gaps, using the closed-loop automation.", "result": "Corpus raised to 43,300 records with substantially better coverage of the sparse regions for both target classes."},
  {"date": "April 2025", "activity": "Retrained models and a third design campaign on target class A, 120 sequences, with calibrated property predictions from the parallel project.", "result": "Joint hit rate 17% (20 of 120), exceeding the target and the 14% projection."},
  {"date": "June 2025", "activity": "Fourth campaign on target class B, 120 sequences.", "result": "Joint hit rate 6% (7 of 120): the improvement did not transfer, and the data-sparsity explanation therefore does not account for the asymmetry."},
  {"date": "July 2025", "activity": "Investigated the asymmetry: the two classes' assay data compared for label noise, dynamic range and the relationship between measured and designed properties.", "result": "Class B's binding assay has a narrower dynamic range, so the training labels carry less information per record; the limitation is measurement, not model or data volume - a genuinely useful negative finding."},
  {"date": "September 2025", "activity": "Self-association conditioning: the generative step conditioned on a surface-property descriptor rather than filtering on it, 60 sequences for class A.", "result": "Developability failure rate from self-association fell from 44% to 19% of binders; overall joint hit rate for that subset 21%."},
  {"date": "October 2025", "activity": "Comparison of the full 2025 loop against the conventional route on class A under identical criteria.", "result": "Model route 17 to 21% against 8% conventional: a clear and measured advantage for this target class, with the class B result stated alongside it."},
  {"date": "November 2025", "activity": "Project closure; the loop, its measured hit rates by target class, the assay dynamic-range limitation and the self-association conditioning method codified.", "result": "Closed with the asymmetry documented as a measurement problem for the assay group rather than a modelling target."},
 ],
 outcome_and_boundary=[
  "Resolved: a joint hit rate of 17%, rising to 21% with self-association conditioning, on one target class, verified across 180 experimentally tested designs and compared head to head with the conventional route at 8%.",
  "Resolved as a negative finding: the improvement does not transfer to the second target class (6%), and the cause is the narrower dynamic range of that class's binding assay rather than data volume or model architecture.",
  "R&D ended with the November 2025 codification.",
  "Excluded: the laboratory data platform's running costs, vendor model licences, hosted inference for routine use, and all production or non-experimental compute. Data and cloud costs are claimed only for the training and evaluation runs described.",
  "Merged-scheme note for FY2025: all work was performed by Veltrane staff at Carrow Vale; no overseas or contracted-out expenditure is included.",
 ],
)

# ============================================================ VEL-2024-002
BLURB["VEL-2024-002"] = ("KINGFISHER property-prediction models whose stated uncertainty is calibrated well enough "
 "to make go or no-go synthesis decisions.")
PEOPLE["VEL-2024-002"] = [DESHK, HALL, KINV, VARGA2]
FIELD["VEL-2024-002"] = ("Computer science and chemistry: machine learning - uncertainty calibration in molecular "
 "and protein property prediction models")

STAGE[("VEL-2024-002", 2024)] = ("The project's founding year. Published property-prediction models report "
 "accuracy but rarely calibrated uncertainty, and the company's own models proved badly over-confident: stated 80% "
 "predictive intervals contained the measured value only 62% of the time, against a 75% requirement.")
DETAIL[("VEL-2024-002", 2024)] = dict(
 dates="Project opened January 2024 on the formation of KINGFISHER; continuing at year end.",
 baseline_facts=[
  "Published molecular and protein property-prediction models in 2023-24 reported point accuracy, commonly as correlation or mean absolute error, and rarely reported calibrated predictive intervals.",
  "Decisions in discovery are go or no-go on individual molecules, so an uncalibrated model wastes synthesis capacity in proportion to its over-confidence, which had not been quantified in-house.",
  "Veltrane's existing in-house property models (solubility, permeability, metabolic stability and self-association) had correlations of 0.61 to 0.83 but no uncertainty estimates.",
  "The company's harmonised assay corpus provides 41,200 usable records, with measurement error itself varying by assay and by era, which had not been accounted for in any model.",
  "Standard calibration approaches of the period - ensembling, conformal prediction and Gaussian-process variance - were available but their performance on this data had not been tested.",
  "The generative design project depends on these predictions for its property filters, so over-confidence propagates directly into wasted experimental capacity.",
 ],
 advance_facts=[
  "Target: predictive intervals whose stated 80% coverage holds at 75% or better across four property models, on prospective data.",
  "Target: separate the model's own uncertainty from the measurement error in the training labels, since the latter sets a floor on achievable interval width.",
  "Target: quantify the experimental capacity wasted by over-confidence, so the value of calibration is measured rather than asserted.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the available calibration methods work on this data, where training labels come from assays of differing and partly unknown precision.",
   "why_not_readily_deducible": "Published calibration methods assume homoscedastic or at least characterised label noise; here the noise structure was unknown and varied by era."},
  {"uncertainty": "Whether the irreducible measurement error leaves intervals narrow enough to be decision-useful.",
   "why_not_readily_deducible": "Required estimating assay error retrospectively from replicate records, which had never been done across the corpus."},
  {"uncertainty": "Whether calibration transfers to molecules outside the training distribution, which is exactly where predictions are used.",
   "why_not_readily_deducible": "Out-of-distribution calibration is an open problem; the extent of the failure for these models was unknown."},
 ],
 work_chronology=[
  {"date": "February 2024", "activity": "Baseline calibration assessment of the four existing models against held-out data.", "result": "Stated 80% intervals (constructed naively from ensemble spread) contained the measured value 54 to 68% of the time, averaging 62%: badly over-confident."},
  {"date": "March 2024", "activity": "Assay error estimation from replicate and repeat records across the corpus, by assay and by era.", "result": "Replicate error ranged from 0.12 log units for solubility to 0.41 for metabolic stability, and was 1.6 times worse in pre-2014 records - the noise floor quantified for the first time."},
  {"date": "May 2024", "activity": "Three calibration approaches compared: ensembling, conformal prediction and a noise-aware heteroscedastic model.", "result": "Conformal prediction gave the most reliable coverage in distribution (79%); the noise-aware model gave the narrowest intervals at acceptable coverage."},
  {"date": "July 2024", "activity": "Out-of-distribution test using a scaffold-split held-out set.", "result": "Coverage fell to 61% for conformal prediction and 58% for the noise-aware model: calibration did not transfer, which is the finding that mattered most."},
  {"date": "September 2024", "activity": "Distance-aware calibration: interval width scaled by a measured distance-to-training-set metric, fitted on the scaffold split.", "result": "Out-of-distribution coverage 74%, in-distribution 81%; a single mechanism handled both, at the cost of wide intervals far from the training set."},
  {"date": "October 2024", "activity": "Capacity-waste quantification: the 2024 generative campaigns re-analysed to count syntheses that a calibrated filter would have avoided.", "result": "An estimated 31% of synthesised molecules would not have been made under calibrated filtering, which measured the value of the work."},
  {"date": "December 2024", "activity": "Year-end assessment across the four models with distance-aware calibration.", "result": "Mean 80% interval coverage 73%, just short of the 75% target, with metabolic stability the worst at 68%."},
 ],
 outcome_and_boundary=[
  "Resolved: the noise floor quantified by assay and era (0.12 to 0.41 log units, 1.6 times worse pre-2014); calibration method selection; the failure of standard calibration out of distribution (coverage 58 to 61%) and a distance-aware remedy reaching 74% out of distribution; the capacity waste from over-confidence measured at 31% of syntheses.",
  "Not resolved: the 75% coverage target across all four models (73% mean, 68% for the worst).",
  "Carried into FY2025: closing the remaining calibration gap, particularly for metabolic stability.",
  "Excluded: the laboratory data platform's running costs, vendor model licences and all routine or production inference; data and cloud costs are claimed only for the training and evaluation runs described.",
 ],
)

STAGE[("VEL-2024-002", 2025)] = ("The project's final year closed the calibration gap to 78% mean coverage, "
 "including a redesign of the metabolic stability model after its error structure was shown to be "
 "assay-protocol-dependent rather than chemical, and the method was codified in October 2025.")
DETAIL[("VEL-2024-002", 2025)] = dict(
 dates="Continuing to closure in October 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: distance-aware calibration giving 81% in-distribution and 74% out-of-distribution coverage for stated 80% intervals, with a mean of 73% across four property models and metabolic stability worst at 68%.",
  "Assay noise floors are quantified at 0.12 to 0.41 log units, with pre-2014 records 1.6 times worse.",
  "Over-confidence was measured to have caused about 31% unnecessary syntheses in the 2024 generative campaigns.",
  "The generative design project's 2025 campaigns depend on these calibrated predictions for their filters.",
  "Published work in 2024-25 increasingly reported calibration for molecular property models, but out-of-distribution calibration remained an acknowledged open problem.",
  "The metabolic stability data span three assay protocols introduced over twenty years, which had been treated as one dataset.",
 ],
 advance_facts=[
  "Target: mean 80% interval coverage of at least 78% across the four models, with no model below 74%.",
  "Target: diagnose the metabolic stability model's poor calibration, distinguishing chemical heterogeneity from assay-protocol heterogeneity.",
  "Target: demonstrate the value of calibration prospectively, by measuring the synthesis capacity saved in the 2025 campaigns.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the metabolic stability model's poor calibration is caused by chemical diversity or by the three assay protocols in its training data.",
   "why_not_readily_deducible": "The protocols were used in different eras on different chemistry, so protocol and chemistry are confounded in the historical record; separating them required new measurements."},
  {"uncertainty": "Whether distance-aware calibration can be improved without making intervals so wide that they stop informing decisions.",
   "why_not_readily_deducible": "The trade-off between coverage and interval width depends on the true error structure, which was only partly known."},
  {"uncertainty": "Whether the prospective capacity saving matches the retrospective estimate of 31%.",
   "why_not_readily_deducible": "The retrospective estimate assumed designs would not change in response to the filter, which they do."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Protocol-confounding experiment: 240 compounds spanning the chemical range measured under all three metabolic stability protocols.", "result": "Protocol accounted for 0.29 log units of systematic offset, larger than the within-protocol replicate error; the confound was real and was the dominant problem."},
  {"date": "April 2025", "activity": "Metabolic stability model redesigned with protocol as an explicit term and the historical data re-labelled accordingly.", "result": "Point accuracy improved from 0.61 to 0.74 correlation and 80% interval coverage from 68% to 77%."},
  {"date": "June 2025", "activity": "Distance-aware calibration refitted across all four models with the improved noise model.", "result": "Mean 80% interval coverage 78%, with no model below 75%: target met."},
  {"date": "August 2025", "activity": "Prospective capacity measurement in the 2025 generative campaigns.", "result": "Calibrated filtering avoided an estimated 24% of syntheses relative to uncalibrated filtering - less than the 31% retrospective estimate, because designs adapted, and the discrepancy was explained rather than ignored."},
  {"date": "September 2025", "activity": "Out-of-distribution stress test on a deliberately distant chemical set, 80 compounds.", "result": "Coverage 72%, below the in-distribution 81%, so the limitation persists far from the training set and is documented as the method's boundary."},
  {"date": "October 2025", "activity": "Project closure; the calibration method, the protocol-aware labelling, the measured coverage by model and the out-of-distribution boundary codified.", "result": "Method adopted across the discovery models, with its boundary stated explicitly."},
 ],
 outcome_and_boundary=[
  "Resolved: the metabolic stability calibration problem, diagnosed as assay-protocol confounding worth 0.29 log units and corrected by explicit protocol terms (coverage 68% to 77%); mean 80% interval coverage of 78% across four models with none below 75%; prospective capacity saving measured at 24%.",
  "Documented limit: coverage falls to 72% on a deliberately distant chemical set, so the method's usefulness degrades with distance from the training data.",
  "R&D ended with the October 2025 codification.",
  "Excluded: the laboratory data platform's running costs, vendor model licences, routine and production inference; data and cloud costs are claimed only for the training and evaluation runs described.",
 ],
)

# ============================================================ VEL-2024-003
BLURB["VEL-2024-003"] = ("KINGFISHER closed-loop design, make and test automation: coupling automated synthesis "
 "and assay equipment to a model-driven selection step so that experimental batches are chosen without a human in "
 "the loop.")
PEOPLE["VEL-2024-003"] = [DESHK, HALL, KINV, LINDS]
FIELD["VEL-2024-003"] = ("Computer science and engineering: laboratory automation and machine learning - "
 "model-driven batch selection in a closed-loop design, make and test cycle")

STAGE[("VEL-2024-003", 2024)] = ("The project's founding year built the closed loop and found that it worked "
 "mechanically but selected redundant batches: the model-driven selection chose molecules that were informative "
 "individually and nearly duplicative as a set, wasting about a third of the loop's capacity.")
DETAIL[("VEL-2024-003", 2024)] = dict(
 dates="Project opened February 2024; continuing at year end. First autonomous cycles from August 2024.",
 baseline_facts=[
  "Automated synthesis and assay equipment existed in-house but was operated as separate stations with human scheduling, giving a design-to-result cycle of 18 to 24 days.",
  "Published closed-loop or self-driving laboratory work in 2023-24 reported cycle times of days rather than weeks but almost always on a single, narrow chemistry or assay, and rarely reported the selection step's statistical behaviour.",
  "Batch selection in the literature was commonly treated as a bandit or Bayesian optimisation problem with per-molecule acquisition scores, which does not account for redundancy within a batch.",
  "The property-prediction project's models were over-confident at the start of the year (80% intervals covering 62%), which directly affects any model-driven selection.",
  "Veltrane's assay stations have differing throughput and failure modes, and the integration points had not been characterised.",
  "The conventional route's capacity is about 90 molecules a month for this chemistry class.",
 ],
 advance_facts=[
  "Target: a closed loop with a design-to-result cycle under 5 days and at least 80% of planned cycles completing without human intervention.",
  "Target: a batch-selection method accounting for within-batch redundancy, which the published per-molecule acquisition approaches do not.",
  "Target: demonstrate information gain per molecule tested at least 1.5 times the conventional route's, measured on model improvement rather than on hit count.",
 ],
 uncertainties=[
  {"uncertainty": "Whether per-molecule acquisition scores produce useful batches, or whether batch-level redundancy dominates.",
   "why_not_readily_deducible": "Redundancy depends on the correlation structure of the model's uncertainty across candidate molecules, which had not been measured for these models."},
  {"uncertainty": "Whether the loop can run without human intervention given the stations' differing failure modes.",
   "why_not_readily_deducible": "Failure modes had not been catalogued, and whether they could be detected automatically was unknown."},
  {"uncertainty": "How to measure information gain in a way that is not simply hit rate, since the loop's purpose is model improvement as well as molecules.",
   "why_not_readily_deducible": "This is a methodological question with no settled answer in the published closed-loop work."},
 ],
 work_chronology=[
  {"date": "March 2024", "activity": "Integration and failure-mode cataloguing across synthesis and three assay stations, 140 deliberate fault injections.", "result": "61 distinct failure modes catalogued; 48 were automatically detectable from station telemetry, and 13 required human inspection."},
  {"date": "May 2024", "activity": "Loop control software built with automatic recovery for the 48 detectable modes.", "result": "Cycle time 4.1 days achieved in dry runs; unattended completion 71% of cycles, limited by the 13 undetectable modes."},
  {"date": "July 2024", "activity": "Information-gain metric defined as the reduction in predictive interval width on a fixed evaluation set, and validated by simulation.", "result": "Metric behaved sensibly under simulation and distinguished informative from uninformative batches, which hit rate did not."},
  {"date": "August 2024", "activity": "First autonomous campaign: 6 cycles, 192 molecules selected by per-molecule acquisition score.", "result": "Information gain per molecule 0.9 times the conventional route's: worse, not better. Analysis showed selected batches had mean pairwise similarity of 0.71, so they were nearly duplicative."},
  {"date": "October 2024", "activity": "Diagnosed the redundancy: the models' uncertainty was strongly correlated across similar molecules, so per-molecule scores pick clusters.", "result": "Correlation length in uncertainty space measured, which is the quantity a batch method must account for."},
  {"date": "November 2024", "activity": "First batch-diversity method trialled: a determinantal selection using the measured uncertainty correlation, 2 cycles, 64 molecules.", "result": "Mean pairwise similarity fell to 0.44 and information gain per molecule rose to 1.3 times the conventional route - an improvement, short of the 1.5 target."},
 ],
 outcome_and_boundary=[
  "Resolved: the loop built and running at a 4.1-day cycle with 71% unattended completion; 61 failure modes catalogued with 48 automatically detectable; an information-gain metric defined and validated; the redundancy problem diagnosed and quantified (uncertainty correlation across similar molecules).",
  "Not resolved: the information-gain target (1.3 against 1.5 times the conventional route) and unattended completion (71% against 80%).",
  "Carried into FY2025: batch diversity and the 13 undetectable failure modes.",
  "Excluded: the automation hardware as capital, routine synthesis and assay operations run outside the experimental campaigns, and the laboratory information system's running costs.",
 ],
)

STAGE[("VEL-2024-003", 2025)] = ("The project's final year raised information gain to 1.9 times the conventional "
 "route and unattended completion to 86%, and the loop's purpose-generated data were used by the generative design "
 "project. It closed in October 2025 with the batch-selection method codified.")
DETAIL[("VEL-2024-003", 2025)] = dict(
 dates="Continuing to closure in October 2025. Final year.",
 baseline_facts=[
  "Position entering FY2025: closed loop at a 4.1-day cycle with 71% unattended completion; determinantal batch selection giving information gain of 1.3 times the conventional route at mean pairwise similarity of 0.44.",
  "Thirteen of 61 catalogued failure modes are not automatically detectable from station telemetry and require human inspection.",
  "The property-prediction project's calibration improved materially during 2025, which changes the behaviour of any uncertainty-driven selection.",
  "The generative design project needs purpose-generated data of chosen composition to exploit the hit-rate scaling it observed, which this loop can supply.",
  "Published closed-loop work by 2025 reported batch methods but rarely measured information gain against a conventional comparator.",
  "The conventional route's capacity remains about 90 molecules a month for this chemistry class.",
 ],
 advance_facts=[
  "Target: information gain per molecule of at least 1.8 times the conventional route, which would justify the loop's capital and operating cost on scientific grounds.",
  "Target: unattended completion above 85%, by making more failure modes detectable.",
  "Target: demonstrate that the loop can generate data of specified composition to order, which is what the generative design project requires.",
 ],
 uncertainties=[
  {"uncertainty": "Whether better-calibrated uncertainty improves batch selection, or whether the batch-diversity mechanism already dominates.",
   "why_not_readily_deducible": "Calibration and diversity interact: better calibration changes which molecules look informative, with an unpredictable net effect on batch composition."},
  {"uncertainty": "Whether the 13 undetectable failure modes can be made detectable by additional instrumentation, or whether they are intrinsically silent.",
   "why_not_readily_deducible": "Required instrumenting and provoking each mode, with no guarantee that a telemetry signature exists."},
  {"uncertainty": "Whether data generated to a specified composition actually improve a downstream model as intended.",
   "why_not_readily_deducible": "Depends on whether the model's deficiency is where the composition analysis says it is, which is a hypothesis about the model."},
 ],
 work_chronology=[
  {"date": "February 2025", "activity": "Selection rerun with the calibrated property models, 4 cycles, 128 molecules.", "result": "Information gain 1.6 times conventional, up from 1.3: calibration contributed, and the two mechanisms proved complementary rather than redundant."},
  {"date": "April 2025", "activity": "Instrumentation campaign on the 13 undetectable failure modes: additional sensing and provoked-failure testing.", "result": "9 of 13 acquired a detectable signature; 4 remained silent, two of which were made harmless by a hardware interlock instead."},
  {"date": "May 2025", "activity": "Loop run at the improved detection coverage across 11 cycles.", "result": "Unattended completion 86%, meeting the target; cycle time 3.8 days."},
  {"date": "June 2025", "activity": "Composition-to-order campaign for the generative design project: 2,100 records generated with composition chosen to fill identified training gaps.", "result": "Coverage of the sparse regions improved as specified; the downstream hit-rate improvement in that project confirmed the data were useful for class A but not class B."},
  {"date": "August 2025", "activity": "Batch-selection refinement combining diversity with an explicit cost term for synthetic accessibility, 3 cycles.", "result": "Information gain 1.9 times conventional at 12% lower synthesis cost per molecule, exceeding the target."},
  {"date": "September 2025", "activity": "Assessment of where the loop does not help: chemistry classes and assays outside its automated repertoire.", "result": "Of the company's active chemistry classes, the loop covers 4 of 11; the limits are synthetic rather than computational, and were documented."},
  {"date": "October 2025", "activity": "Project closure; the loop's architecture, the batch-selection method, the failure-mode catalogue and the coverage limits codified.", "result": "Closed with the loop in routine use for the covered chemistry classes, which is service operation and is excluded from the claim from this point."},
 ],
 outcome_and_boundary=[
  "Resolved: information gain of 1.9 times the conventional route at 12% lower synthesis cost per molecule, against a 1.8 target; unattended completion 86% after making 9 of 13 silent failure modes detectable; demonstration that data can be generated to a specified composition, with the downstream benefit measured honestly as class-specific.",
  "Documented limit: the loop covers 4 of 11 active chemistry classes, and the constraint is synthetic rather than computational.",
  "R&D ended with the October 2025 codification; routine operation of the loop from that point is service work and is excluded.",
  "Excluded: automation hardware as capital, routine synthesis and assay operations, laboratory information system running costs, and vendor software licences.",
 ],
)

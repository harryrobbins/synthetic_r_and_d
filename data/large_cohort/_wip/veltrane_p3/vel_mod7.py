# -*- coding: utf-8 -*-
"""Veltrane content module 7: the FY2020-FY2025 re-scope.

Overrides the BULWARK (VEL-2020-001/-002/-003, VEL-2021-002) and ORIFLAMME
(VEL-2020-004) content, plus the two overview-only rows that carried the old
framing (VEL-2020-005, VEL-2021-003).

From 2020 BULWARK is an immunology programme for autoimmune and inflammatory
disease: BULWARK-IM, an engineered immunomodulatory fusion protein. ORIFLAMME is
an oral small-molecule anti-fibrotic programme. No infectious-disease content.
Ids, ranks, weights and values are unchanged; the FY2022 post_resolution_production
plant on VEL-2020-003 and the FY2020 grant and FY2023 properly-stopped hard
negatives are preserved exactly.

Imported LAST by build_veltrane.py so these entries win.
"""

from vel_mod1 import BLURB, STAGE, DETAIL, PEOPLE, FIELD, FERRIER, ASTB, OYEL, KINV, MARCH, VELL

LINDQ = "Dr Tobias Lindqvist, Head of Bioprocess Sciences, OSPREYLINE (competent professional)"
LINDS = "Dr Freya Lindstrand, Principal Scientist, cell-line and expression engineering (competent professional)"
AKIN = "Dr Yewande Akinbode, Head of Immunology Sciences, BULWARK (competent professional)"
TREL = "Dr Hamish Treloar, Head of Fibrosis Research, ORIFLAMME (competent professional)"
RUDD = "Dr Stefan Ruddock, Head of Sterile Manufacturing Science (competent professional)"
CALD = "Dr Ines Calderon-Brett, Head of Clinical Data Science (competent professional)"
DUFR = "Dr Marianne Dufresne, President, Biologics (programme sponsor)"
NANDS = "Dr Priya Nandakumar, SVP Translational Medicine (competent professional)"
RAVE = "Dr Esme Ravensworth, Head of Biologics Discovery (competent professional)"

# ============================================================ VEL-2020-001
BLURB["VEL-2020-001"] = ("BULWARK-IM: design and physical characterisation of an engineered immunomodulatory fusion "
 "protein that blocks a pro-inflammatory cytokine receptor complex while sparing the regulatory complex that shares "
 "a receptor subunit with it, together with the assays needed to read it out. Part-funded by a United Kingdom "
 "government advanced-therapies and medicines-manufacturing grant and claimed under RDEC.")
PEOPLE["VEL-2020-001"] = [AKIN, MARCH, KINV, FERRIER, DUFR]
FIELD["VEL-2020-001"] = ("Biology and chemistry: immunology and protein engineering - selective blockade of a "
 "shared-subunit cytokine receptor complex by a conformationally constrained fusion protein")

STAGE[("VEL-2020-001", 2020)] = ("The largest project in the FY2020 claim. From March 2020 the group designed a "
 "two-domain immunomodulatory fusion protein for autoimmune inflammatory disease, where published antagonists of "
 "the axis cannot separate the pro-inflammatory receptor complex from the regulatory one that shares a subunit with it. "
 "Eleven designs were made; the best held 94% of molecules in the active interdomain geometry against 38% for the "
 "unconstrained fusion, and reached 140-fold cell-based selectivity. Part government funded, disclosed in the claim.")
DETAIL[("VEL-2020-001", 2020)] = dict(
 dates="Project opened March 2020; continuing at year end. Government grant cost-share agreement signed May 2020.",
 baseline_facts=[
  "Biologic antagonists of this cytokine axis were an established modality by 2020, but the pro-inflammatory receptor complex shares one of its two subunits with the complex that carries regulatory signalling, so published antibodies and soluble receptor traps block both.",
  "Reported selectivity for the pro-inflammatory complex over the shared-subunit complex was 3 to 12-fold across the published agents, and the dose-limiting effect seen in the class tracked activity at the regulatory complex.",
  "No agreed relationship existed in 2020 between receptor-complex occupancy and disease activity for this axis, so a candidate's pharmacology could not be judged against an accepted benchmark.",
  "Occupancy assays in use across laboratories in 2020 gave results differing by more than tenfold for the same sample, because there was no common reference material.",
  "Veltrane's own adjuvant and co-formulation chemistry work (2016-2019) had reached 9 months' single-vial stability for a co-formulated protein presentation, with the colloidal mechanism characterised; that group and its knowledge formed the core of the new programme.",
  "Comparable engineered two-domain fusion formats in the literature reported 45 to 70% of material in the intended interdomain orientation, with substantial batch variability, and characterisation relied on conformation-sensitive antibody probes whose specificity had not been established.",
 ],
 advance_facts=[
  "Target: a fusion protein holding above 90% of molecules in the active interdomain geometry, well beyond the 45 to 70% published for comparable formats, with batch-to-batch variation under 5 percentage points.",
  "Target: at least 100-fold selectivity for the pro-inflammatory receptor complex over the shared-subunit complex in a whole-cell signalling assay, against the published 3 to 12-fold.",
  "Target: a conformational characterisation method independent of antibody probes, since the probes' specificity is itself uncertain.",
  "Target: a high-concentration subcutaneous presentation of the constrained fusion with 12 months' stability at 2 to 8 degrees Celsius.",
  "Target: contribute a harmonised occupancy reference so that candidates can be compared across laboratories - a methodological advance for the field, not only for Veltrane.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a two-domain fusion can be constrained into the active geometry in more than 90% of molecules without losing the binding surface that gives the pro-inflammatory complex its selectivity.",
   "why_not_readily_deducible": "The constraining elements act on the same structural region that presents the binding surface; published formats had not been pushed to this level and the effect on binding was unresolved."},
  {"uncertainty": "How to quantify the proportion of molecules in the active geometry without relying on antibody probes of unknown specificity.",
   "why_not_readily_deducible": "The available biophysical methods measure average properties; resolving a mixture of interdomain states at the required precision had no established protocol for this format class."},
  {"uncertainty": "Whether the constrained fusion remains colloidally stable at the concentration subcutaneous dosing requires, given the self-association characterised in the 2016-2019 co-formulation work.",
   "why_not_readily_deducible": "The constraining modifications change surface charge and exposed hydrophobicity, which are exactly the properties that govern self-association."},
  {"uncertainty": "Whether occupancy measurements can be interpreted at all without an agreed occupancy-to-response relationship or a common reference material.",
   "why_not_readily_deducible": "This is a measurement-science problem: without harmonisation, differences between candidates cannot be distinguished from differences between laboratories."},
 ],
 work_chronology=[
  {"date": "March 2020", "activity": "Design of 11 constrained fusion variants combining a shortened engineered linker, an interdomain disulphide and two domain-interface mutations in different arrangements; expression screening.", "result": "9 of 11 expressed; titres 0.2 to 0.9 grams per litre in the parental host, insufficient for the programme's timeline and handed to the cell-line engineering project."},
  {"date": "April 2020", "activity": "Developed an antibody-independent conformational assay combining hydrogen-deuterium exchange mass spectrometry with a thermal-unfolding deconvolution.", "result": "Method resolved a two-state interdomain mixture to within 4 percentage points, giving the programme a trustworthy readout."},
  {"date": "May 2020", "activity": "Interdomain geometry measured across the 9 variants; government grant cost-share agreement signed, covering the biologic design and the manufacturing process work.", "result": "Unconstrained fusion 38% in the active geometry; best variant 94%, exceeding the target and the published 45 to 70%."},
  {"date": "June 2020", "activity": "Selectivity profiling of the best three variants in paired cell lines reporting the pro-inflammatory and the shared-subunit complex.", "result": "Two variants reached 140 and 96-fold selectivity; one lost a second contact on the decoy domain and fell to 11-fold, and was dropped. The key risk of constraining the format was shown to be avoidable."},
  {"date": "July 2020", "activity": "High-concentration liquid presentation screen with the constrained fusion, 19 formulations at 120 milligrams per millilitre.", "result": "Opalescence and reversible self-association recurred in 13 of 19; the surface-charge change from constraining the format was confirmed as the cause by zeta-potential measurement."},
  {"date": "August 2020", "activity": "Excipient and buffer work to restore colloidal stability at concentration.", "result": "Best formulation stable 7 months at 2 to 8 degrees Celsius at the time of assessment, projected to 12 months by the kinetic model from the amorphous dispersion work."},
  {"date": "October 2020", "activity": "Occupancy-assay harmonisation: a candidate reference material characterised and distributed to four external laboratories for a round-robin.", "result": "Inter-laboratory variability fell from more than tenfold to 2.4-fold when results were expressed against the reference - a methodological contribution usable by the field."},
  {"date": "December 2020", "activity": "Batch-to-batch consistency of the active geometry across 6 batches of the lead molecule.", "result": "Active geometry 91 to 95%, variation 4 percentage points: within target."},
 ],
 outcome_and_boundary=[
  "Resolved: the active interdomain geometry held above target (94%, batch variation 4 percentage points) with 140-fold cell-based selectivity against a published 3 to 12-fold; an antibody-independent conformational assay (4 percentage point resolution); the self-association at concentration diagnosed and formulated around; occupancy-assay harmonisation reducing inter-laboratory variability from tenfold to 2.4-fold.",
  "Not resolved: 12-month stability of the high-concentration presentation (7 months demonstrated, 12 projected) and the absence of an agreed occupancy-to-response relationship, which is a field-level question.",
  "Carried into FY2021: the occupancy-to-response work, stability confirmation and transfer of the geometry design to a second binding domain.",
  "Excluded: clinical trial conduct (claimed under the clinical project), drug substance process development (claimed under the process project), commercial supply, and the government reporting and audit activity under the grant cost-share agreement.",
 ],
 writer_only_hard_negative=("This is a legitimate grant-funded project claimed correctly under RDEC, and the text "
  "should mention the funding openly and without defensiveness. Veltrane is a large company: RDEC is the correct "
  "scheme whether or not the expenditure is subsidised, so there is nothing to conceal. State in the narrative that "
  "a United Kingdom government advanced-therapies and medicines-manufacturing grant part-funded the biologic design "
  "and characterisation work under a cost-share agreement signed in May 2020, and that the grant-funded and "
  "company-funded elements are separately identified in the cost build-up. Do not imply the funding changes the "
  "scheme, do not argue about eligibility, and do not overstate the company's independence. The project is strong on "
  "its own merits: write the science confidently and mention the funding as a plain fact of the period."),
)

STAGE[("VEL-2020-001", 2021)] = ("The molecule's design work continued alongside the first clinical data, with the "
 "central question becoming whether tissue occupancy could be predicted from plasma measurements. The 12-month "
 "stability of the high-concentration presentation was confirmed and a provisional occupancy-to-response "
 "relationship was established from the clinical dataset.")
DETAIL[("VEL-2020-001", 2021)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2021: constrained fusion at 94% active interdomain geometry with 4 percentage point batch variation; 140-fold cell-based selectivity; high-concentration presentation stable 7 months with 12 months projected.",
  "An antibody-independent conformational assay resolves interdomain state mixtures to 4 percentage points.",
  "The occupancy reference material reduced inter-laboratory variability from more than tenfold to 2.4-fold across four laboratories.",
  "No agreed occupancy-to-response relationship existed at the start of 2021; the clinical programme was generating the first paired occupancy and disease-activity data.",
  "The programme's second indication and the planned second-generation molecule both required the binding domain to be replaced, and whether the geometry design survives that substitution was unknown.",
  "Published methods for inferring tissue drug concentration in inflamed tissue relied on plasma pharmacokinetics alone, with weak reported performance.",
 ],
 advance_facts=[
  "Target: confirm 12-month stability of the high-concentration presentation experimentally rather than by projection.",
  "Target: establish whether the interdomain constraint transfers when the binding domain is replaced, which determines how quickly a second molecule can be designed.",
  "Target: a provisional occupancy-to-response relationship from the clinical dataset, with stated uncertainty, which the field lacked.",
  "Target: a method for predicting occupancy in inflamed tissue from plasma measurements, better than plasma pharmacokinetics alone.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the constraining modifications work when the binding domain is replaced, or whether each domain pairing needs its own design campaign.",
   "why_not_readily_deducible": "The modifications depend on local structural context at the domain junction, which a different binding domain can change; whether the context is conserved was an empirical question."},
  {"uncertainty": "Whether an occupancy-to-response relationship can be estimated from the available clinical data, given the heterogeneity of baseline inflammatory burden.",
   "why_not_readily_deducible": "Estimation requires enough patients across the occupancy range and a model separating baseline burden from drug effect, which had not been done for this axis."},
  {"uncertainty": "Whether occupancy in inflamed tissue is predictable from plasma measurement, given that target expression in tissue is itself driven by inflammation.",
   "why_not_readily_deducible": "Paired plasma and tissue measurement at the required resolution had not been established for this axis."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Geometry design transferred to three alternative binding domains without redesign; interdomain state measured.", "result": "Active geometry 89, 92 and 71%; the third required redesign, showing transfer is usual but not guaranteed."},
  {"date": "April 2021", "activity": "Investigated the failing pairing: structural modelling and junction context comparison.", "result": "A residue adjacent to the interdomain disulphide was responsible; a design rule was derived identifying which junction positions break the constraint."},
  {"date": "June 2021", "activity": "12-month stability readout on the high-concentration presentation.", "result": "Stable at 12 months within specification; the projection from the kinetic model proved accurate within 1 month."},
  {"date": "July 2021", "activity": "Occupancy-to-response analysis on 1,240 patients with paired occupancy and disease-activity data.", "result": "A provisional relationship established with a 60% response threshold at a stated trough occupancy, with wide confidence bounds; reported as provisional with its uncertainty."},
  {"date": "September 2021", "activity": "Paired plasma and lesional-tissue occupancy measurement developed in 62 patients, with a target-expression term fitted.", "result": "Tissue occupancy predicted at R-squared 0.73 against 0.38 for plasma pharmacokinetics alone - a clear improvement on the published approach."},
  {"date": "November 2021", "activity": "Applied the tissue-occupancy method prospectively in two patient subgroups with differing baseline inflammatory burden.", "result": "Predicted tissue occupancy within 1.7-fold for one subgroup and 3.1-fold for the other; the poorer prediction was in the subgroup with the highest baseline burden, where target expression was outside the fitted range."},
 ],
 outcome_and_boundary=[
  "Resolved: 12-month stability of the high-concentration presentation confirmed experimentally; transfer of the geometry design to alternative binding domains (2 of 3 without redesign) with a design rule for the exceptions; a provisional occupancy-to-response relationship with stated uncertainty; a tissue-occupancy method at R-squared 0.73 against 0.38 for plasma pharmacokinetics alone.",
  "Open and carried into FY2022: prediction in patients with baseline inflammatory burden outside the fitted range.",
  "Excluded: clinical trial conduct, commercial supply, government grant cost-share reporting, and the regulatory variations filed during the year.",
 ],
)

STAGE[("VEL-2020-001", 2022)] = ("The project's final year. The tissue-occupancy method was completed and its "
 "limits established, and molecule design work ended in the autumn of 2022 as the programme's research phase closed. "
 "Costs fall as the group is redeployed.")
DETAIL[("VEL-2020-001", 2022)] = dict(
 dates="Continuing to closure in October 2022. Final year of the project.",
 baseline_facts=[
  "Position entering FY2022: constrained fusion at 94% active geometry with a transferable design and a rule identifying junction positions that break it; 12-month stability of the high-concentration presentation confirmed; tissue occupancy predicted at R-squared 0.73.",
  "Prospective prediction in November 2021 was within 1.7-fold in one patient subgroup and 3.1-fold in a subgroup whose baseline inflammatory burden lay outside the fitted range.",
  "A provisional occupancy-to-response relationship had been established with wide confidence bounds on 1,240 patients.",
  "Patient numbers on treatment grew through 2022, widening the range of baseline burden the method had to cover.",
  "Published tissue-exposure modelling had improved during 2021-22 but still relied largely on plasma pharmacokinetics with empirical tissue partition coefficients.",
  "A competitor oral agent entered the indication during 2022 and the programme's research phase was under review from the second quarter.",
 ],
 advance_facts=[
  "Target: extend the tissue-occupancy method to patients whose baseline inflammatory burden lies outside the originally fitted range, where it predicted poorly.",
  "Target: establish the method's prediction interval, so that future dose and interval decisions can be made with a stated error.",
  "Target: codify the geometry design rules, the conformational assay and the tissue-occupancy method as the programme's scientific legacy.",
 ],
 uncertainties=[
  {"uncertainty": "Whether poor prediction at high baseline burden arises from target expression or from a change in the molecule's interdomain state in an inflamed microenvironment.",
   "why_not_readily_deducible": "Both mechanisms lower apparent tissue occupancy; separating them required conformational measurement paired with target quantification on the same biopsy material."},
  {"uncertainty": "What prediction interval the method supports, given the limited number of paired tissue samples available.",
   "why_not_readily_deducible": "Interval estimation with few points and a structured error source is a genuine statistical problem."},
  {"uncertainty": "Whether the conformational assay remains valid in material recovered from inflamed tissue, since its deconvolution assumes two interdomain states.",
   "why_not_readily_deducible": "A proteolytically modified molecule might populate a third state, which the method would misattribute."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Conformational and target-expression characterisation of material recovered from 24 biopsies across the burden range.", "result": "Interdomain state was unchanged in most samples; in the highest-burden samples a third state appeared, which the assay had been misattributing - a limit of the method identified."},
  {"date": "April 2022", "activity": "Extended the conformational deconvolution to three states and re-analysed earlier data.", "result": "Three earlier measurements were revised by 3 to 6 percentage points; the revised dataset improved the tissue-occupancy model's fit."},
  {"date": "June 2022", "activity": "Target-expression contribution quantified across 11 patient subgroups.", "result": "Target expression explained most of the residual prediction error (R-squared 0.68) once the conformational correction was applied, completing the mechanistic picture."},
  {"date": "July 2022", "activity": "Revised tissue-occupancy model fitted with both conformational and expression terms, 17 subgroups.", "result": "Tissue occupancy predicted at R-squared 0.84 with a prediction interval of plus or minus 2.1-fold, both stated as the method's performance."},
  {"date": "September 2022", "activity": "Prospective test in two patient subgroups recruited in the summer of 2022.", "result": "Both predicted within the stated interval (1.4-fold and 1.9-fold), confirming the method."},
  {"date": "October 2022", "activity": "Project closure; geometry design rules, the three-state conformational assay and the tissue-occupancy method codified with their limits.", "result": "Molecule design R&D ended. The scientific legacy was documented for reuse; no further design work was undertaken."},
 ],
 outcome_and_boundary=[
  "Resolved: the mechanism of prediction error (interdomain state plus target expression, R-squared 0.84 combined), a three-state conformational assay correcting an earlier method limitation, and a prediction interval of plus or minus 2.1-fold confirmed prospectively.",
  "R&D on molecule design ended at the October 2022 closure, when the knowledge was codified.",
  "Excluded: all commercial supply and manufacture, the regulatory variations and annual reports filed during the year, government grant cost-share reporting and audit, and the redeployment activity from the autumn.",
  "No cost is claimed on this project after FY2022.",
 ],
)

# ============================================================ VEL-2020-002
BLURB["VEL-2020-002"] = ("The BULWARK-IM clinical development programme, including the pharmacodynamic bridging "
 "methodology and the occupancy-to-response analysis needed for a mechanism with no established benchmark.")
PEOPLE["VEL-2020-002"] = [AKIN, CALD, NANDS, VELL, ASTB]
FIELD["VEL-2020-002"] = ("Biology and mathematics: clinical immunology and biostatistics - pharmacodynamic bridging "
 "and occupancy-to-response estimation for a first-in-class immunomodulatory biologic")

STAGE[("VEL-2020-002", 2020)] = ("The clinical programme compressed three phases into eighteen months under an "
 "accelerated development plan. Its scientific problems were methodological: how to compare doses and patient "
 "populations without an established occupancy-to-response relationship, and how to collect endpoints while site "
 "access was restricted. A pharmacodynamic bridging method with stated operating characteristics was developed and "
 "used.")
DETAIL[("VEL-2020-002", 2020)] = dict(
 dates="Project opened April 2020; first-in-patient June 2020; pivotal study from October 2020. Continuing.",
 baseline_facts=[
  "No established relationship existed between occupancy of this receptor complex and disease activity, so pharmacodynamic results could not be translated into expected clinical benefit.",
  "Occupancy assay results differed by more than tenfold between laboratories before the reference material work of October 2020.",
  "Standard pharmacodynamic bridging methodology of the period assumed a validated biomarker-to-outcome relationship and a validated assay, neither of which existed for this axis.",
  "The composite disease-activity endpoint used in the indication has a reported inter-rater coefficient of variation of 22%, which sets the noise floor on any between-group comparison.",
  "Conventional development in this indication runs phases sequentially over five to seven years; the accelerated plan ran them overlapping, which required designs whose operating characteristics had to be established rather than assumed.",
  "Site access was constrained for much of 2020 by public health restrictions, which affected visit schedules and sample handling.",
  "Veltrane had run clinical studies in inflammatory disease before only at small scale, with no experience of a study of the size the accelerated plan required.",
 ],
 advance_facts=[
  "Target: a pharmacodynamic bridging method able to compare doses and populations with type-I error control within stated bounds in the absence of an established occupancy-to-response relationship, which published methodology did not provide.",
  "Target: establish the occupancy assay's precision and its contribution to between-group variance, so that observed differences can be attributed.",
  "Target: a design permitting overlapping phases with a documented error rate, rather than relying on sequential assumptions.",
  "Target: methods for collecting pharmacodynamic and disease-activity endpoints away from the clinic with demonstrated equivalence to site collection.",
 ],
 uncertainties=[
  {"uncertainty": "Whether occupancy comparisons are interpretable without an established occupancy-to-response relationship, and under what assumptions.",
   "why_not_readily_deducible": "This is a methodological question: the inference depends on assumptions about the shape of the occupancy-response curve that could not be verified in advance."},
  {"uncertainty": "How much of the observed between-group variance is assay and rater noise rather than drug effect.",
   "why_not_readily_deducible": "Assay precision at the relevant occupancy levels had not been characterised and varied by laboratory."},
  {"uncertainty": "Whether overlapping phases inflate error rates in ways that invalidate the inference.",
   "why_not_readily_deducible": "Required simulation of the specific design, which had no published precedent."},
  {"uncertainty": "Whether samples and assessments collected away from the clinic give equivalent results.",
   "why_not_readily_deducible": "Handling effects on these assays were unquantified, and remote assessment of the disease-activity index had not been validated."},
 ],
 work_chronology=[
  {"date": "April 2020", "activity": "Pharmacodynamic bridging methodology development with explicit assumptions and a simulation study of 5,000 trials.", "result": "Type-I error controlled within 1.2 percentage points of nominal across the assumption range; the method's dependence on the occupancy-response shape quantified and documented."},
  {"date": "May 2020", "activity": "Occupancy assay precision characterisation across 3 laboratories and 240 replicate samples.", "result": "Within-laboratory coefficient of variation 22%, between-laboratory 61%; assay noise accounted for an estimated 38% of between-group variance, which forced a single-laboratory design for comparative endpoints."},
  {"date": "June 2020", "activity": "First-in-patient study opened, 4 dose levels and 2 populations split by background immunosuppressant therapy, 240 patients.", "result": "All dose levels engaged the target; the bridging method distinguished two dose levels at the stated error rate, and the dose for the pivotal study was selected in August."},
  {"date": "August 2020", "activity": "Remote-collection equivalence study: samples and disease-activity assessments collected remotely and at site, 180 pairs.", "result": "Occupancy agreed within 11% for the primary assay; a cellular pharmacodynamic assay failed under delayed processing and was restricted to sites able to process within 6 hours."},
  {"date": "September 2020", "activity": "Overlapping-phase design simulation for the pivotal study, including interim analyses.", "result": "Family-wise error controlled at 2.6% against a 2.5% nominal; the design was accepted and documented before use."},
  {"date": "October 2020", "activity": "Pivotal study opened; first interim data monitoring in December.", "result": "Enrolment of 2,460 patients by year end; the design's operating characteristics held in the observed data."},
  {"date": "December 2020", "activity": "Interim pharmacodynamic analysis in patients with high baseline inflammatory burden, where trough occupancy was lower.", "result": "Trough occupancy 2.4-fold lower in the high-burden group; the bridging method indicated the difference was larger than assay noise, which prompted a dose-interval sub-study for 2021."},
 ],
 outcome_and_boundary=[
  "Resolved: a pharmacodynamic bridging method with documented operating characteristics (type-I error within 1.2 percentage points) usable without an established occupancy-response relationship; assay noise quantified at 38% of between-group variance, which changed the study design; remote-collection equivalence established for the primary assay; an overlapping-phase design with family-wise error at 2.6%.",
  "Not resolved: the occupancy-to-response relationship itself, and the lower trough occupancy in high-burden patients.",
  "Carried into FY2021: occupancy-to-response estimation and the high-burden dosing question.",
  "Excluded: trial site payments and routine conduct, clinical and commercial supply manufacture, regulatory submissions and the approval activity, and the launch communication work.",
 ],
)

STAGE[("VEL-2020-002", 2021)] = ("With pivotal data accumulating, the programme estimated an occupancy-to-response "
 "relationship and resolved the high-burden dosing question through a dose-interval change. Bridging to the "
 "half-life-extended second-generation molecule became the central methodological problem.")
DETAIL[("VEL-2020-002", 2021)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2021: bridging method with type-I error controlled within 1.2 percentage points; assay noise at 38% of between-group variance; trough occupancy 2.4-fold lower in patients with high baseline inflammatory burden.",
  "The pivotal study had enrolled 2,460 patients by the end of 2020 and was accumulating disease-activity outcomes.",
  "No established occupancy-to-response relationship existed; the design project's provisional estimate in 2021 depended on this study's data.",
  "The half-life-extended second-generation molecule entering design in 2021 raised the question of how to evaluate a longer dosing interval without repeating a full pivotal study.",
  "Published bridging methodology for a dosing-interval change supported by occupancy data alone did not exist at the start of 2021; it emerged as a regulatory question during the year.",
  "The reference material introduced in October 2020 had reduced inter-laboratory variability to 2.4-fold.",
 ],
 advance_facts=[
  "Target: estimate the occupancy-to-response relationship with stated confidence bounds from the study's paired occupancy and disease-activity data, which the field lacked.",
  "Target: resolve whether the lower trough occupancy in high-burden patients can be corrected by dose interval, and quantify the effect.",
  "Target: a bridging framework for a dosing-interval change with documented operating characteristics, so that a longer-interval presentation does not require a full pivotal study.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the available outcome events support estimation of the occupancy-response relationship, and with what precision.",
   "why_not_readily_deducible": "Estimation requires enough events across the occupancy range, and the distribution of events was not known in advance."},
  {"uncertainty": "Whether the high-burden difference is a real pharmacokinetic difference or an assay artefact at low occupancy.",
   "why_not_readily_deducible": "Assay precision degrades at low occupancy and the two explanations are confounded there."},
  {"uncertainty": "Whether bridging to a longer dosing interval is valid when the occupancy-response relationship was estimated at a two-weekly interval.",
   "why_not_readily_deducible": "Whether response depends on trough occupancy, average occupancy or time above a threshold was unknown, and this is the crux of the methodological problem."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Occupancy-to-response analysis on the accumulated dataset, 1,240 patients with paired occupancy and disease activity, using three model forms.", "result": "All three gave a 60% response threshold within a 1.8-fold occupancy range; the provisional relationship was established with wide but stated bounds."},
  {"date": "April 2021", "activity": "Assay precision characterisation at low occupancy to test the artefact hypothesis.", "result": "Coefficient of variation rose to 41% at the occupancy levels seen in high-burden patients; after correction, the difference was 1.9-fold rather than 2.4-fold - real but smaller."},
  {"date": "June 2021", "activity": "Dose-interval sub-study in high-burden patients, three intervals, 540 patients.", "result": "A shorter interval raised trough occupancy by 1.7-fold, closing most of the gap; the mechanism was consistent with target-mediated clearance and was documented as such."},
  {"date": "August 2021", "activity": "Interval-bridging framework developed, with the dependence of response on trough against average occupancy treated explicitly as an assumption with sensitivity analysis.", "result": "Framework gave interpretable bounds provided the interval change stayed within a stated range, measured against the time-above-threshold metric."},
  {"date": "October 2021", "activity": "Applied the framework to the planned four-weekly presentation of the first-generation molecule.", "result": "Bridging conclusion reached with the stated bounds; the sensitivity analysis showed the conclusion was robust to the trough-against-average assumption within the measured range."},
  {"date": "December 2021", "activity": "Year-end methodological review with external statistical input.", "result": "Framework documented; its limitation recorded as dependence on the interval change remaining within the validated range."},
 ],
 outcome_and_boundary=[
  "Resolved: a provisional occupancy-to-response relationship with stated bounds (60% response threshold within a 1.8-fold occupancy range); the high-burden difference quantified correctly (1.9-fold after assay correction) and largely corrected by dose interval (1.7-fold gain); an interval-bridging framework with documented bounds and an explicit validity range.",
  "Open: the framework's validity for interval changes beyond the validated range, which the second-generation molecule will require.",
  "Excluded: trial conduct and site payments, commercial supply, regulatory submissions and approvals, and post-approval safety surveillance.",
 ],
)

STAGE[("VEL-2020-002", 2022)] = ("The clinical programme's final year closed out the methodological questions: the "
 "limits of interval bridging were established, and the framework was validated against an independent outcome "
 "dataset before the project closed.")
DETAIL[("VEL-2020-002", 2022)] = dict(
 dates="Continuing to closure in September 2022. Final year of the project.",
 baseline_facts=[
  "Position entering FY2022: provisional occupancy-to-response relationship with a 60% response threshold within a 1.8-fold occupancy range; interval-bridging framework valid within a stated range of interval change; high-burden gap largely corrected by dose interval.",
  "The framework's validity for the much longer intervals the second-generation molecule would allow was the main open question.",
  "The second-generation half-life-extended molecule produced its first clinical pharmacokinetic data during 2022, at intervals beyond the validated range.",
  "An independent outcome dataset from a partner-run registry became available in the first quarter of 2022, offering a validation opportunity.",
  "Published bridging methodology for interval changes had developed during 2021-22 but without quantified validity limits.",
  "A competitor oral agent entered the indication during 2022 and the programme's clinical research phase was expected to close during the year.",
 ],
 advance_facts=[
  "Target: establish the interval change beyond which the occupancy-response relationship no longer predicts outcome, with a stated criterion.",
  "Target: validate the bridging framework against an independent outcome dataset, which is the strongest available test.",
  "Target: codify the methodology, including its limits, as a reusable contribution.",
 ],
 uncertainties=[
  {"uncertainty": "At what interval length the occupancy-response relationship ceases to predict outcome.",
   "why_not_readily_deducible": "Requires outcome data at several interval lengths, which only became available during 2022 and only at a few points."},
  {"uncertainty": "Whether the framework's bounds are conservative or optimistic when tested externally.",
   "why_not_readily_deducible": "Internal validation cannot answer this; an independent dataset with different population characteristics was needed."},
  {"uncertainty": "Whether the methodology generalises to other immunomodulatory mechanisms.",
   "why_not_readily_deducible": "The assumptions involve the kinetics of the inflammatory response, which differ by mechanism; this was tested only partially."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Validity analysis using outcome data at three interval lengths.", "result": "The relationship predicted observed response within the stated bounds up to a defined interval and failed beyond it, underestimating response by 14 percentage points at the longest interval."},
  {"date": "April 2022", "activity": "Investigated the failure mechanism, testing whether a tissue-resident pharmacodynamic endpoint explained the residual response.", "result": "A tissue endpoint correlated with the unexplained response (R-squared 0.61), indicating that plasma occupancy alone is insufficient at long intervals - an important finding for the field."},
  {"date": "June 2022", "activity": "Validation of the bridging framework against the independent registry dataset.", "result": "Framework's conclusions agreed with the registry in 4 of 5 comparisons; the discrepancy was at the longest interval, consistent with the February finding."},
  {"date": "July 2022", "activity": "Revised framework incorporating the tissue endpoint as a second component, with operating characteristics re-simulated.", "result": "Coverage improved at long intervals; the revised framework's bounds were wider but honest, and were documented as such."},
  {"date": "August 2022", "activity": "Generalisability assessment against a different immunomodulatory mechanism using published data.", "result": "The framework's structure transferred but its parameters did not; documented as mechanism specific."},
  {"date": "September 2022", "activity": "Project closure and codification of the methodology, including the validity limit and the tissue component.", "result": "Methodology documented with its limits; the clinical research project closed."},
 ],
 outcome_and_boundary=[
  "Resolved: the validity limit of interval bridging, with a 14 percentage point underestimation beyond it; the mechanism attributed in part to a tissue-resident pharmacodynamic effect (R-squared 0.61); independent validation of the framework (4 of 5 comparisons); a revised framework with honest wider bounds.",
  "R&D ended at the September 2022 closure with the methodology codified.",
  "Excluded: all trial conduct, site payments, supply, regulatory and post-approval surveillance activity, and the programme wind-down from the autumn.",
  "No cost is claimed on this project after FY2022.",
 ],
)

# ============================================================ VEL-2020-003
BLURB["VEL-2020-003"] = ("Developing a manufacturing process for the BULWARK-IM fusion protein, from bench through "
 "pilot scale and then to commercial scale, including the transfer of the process between sites.")
PEOPLE["VEL-2020-003"] = [LINDQ, RUDD, LINDS, KINV, AKIN]
FIELD["VEL-2020-003"] = ("Engineering: biochemical and pharmaceutical engineering - drug substance process "
 "development and scale-up for a conformationally constrained two-domain fusion protein")

STAGE[("VEL-2020-003", 2020)] = ("Process development ran in parallel with molecule design rather than after it. "
 "The central problems were expression of a conformationally constrained fusion, a purification route that does not "
 "disturb the engineered interdomain geometry, and control of high-molecular-weight species at a scale the company "
 "had never attempted for this format. By December the process delivered 1.1 grams per litre at 200 litre scale "
 "with 88% of material in the active geometry.")
DETAIL[("VEL-2020-003", 2020)] = dict(
 dates="Project opened March 2020; continuing at year end. Harbury Lea commissioned during the year.",
 baseline_facts=[
  "The constrained fusion variants expressed at 0.2 to 0.9 grams per litre in the parental host in March 2020, insufficient for the accelerated launch's volume requirement.",
  "The molecule has no Fc domain, so the company's platform affinity capture step was not applicable and a bespoke purification route was required.",
  "Published purification of constrained multi-domain fusions reported losses of 10 to 30% of the correctly oriented material across the downstream train, which would have put the product below the 90% geometry target.",
  "Veltrane's experience of this format was at research scale, around 20 litres; the programme required a scale roughly a hundredfold larger.",
  "High-molecular-weight species formation was known from the 2016-2019 co-formulation research to be driven by local shear and concentration in the final concentration step, and had not been characterised above research scale.",
  "No process existed at the start of the year; the drug-substance plant at Harbury Lea was a building site until the second quarter.",
 ],
 advance_facts=[
  "Target: an upstream process delivering above 1 gram per litre of the constrained fusion at 200 litre scale.",
  "Target: a downstream route with loss of correctly oriented material under 5 percentage points, well below the published 10 to 30%.",
  "Target: control of high-molecular-weight species through a hundredfold scale-up, within the range qualified for the clinical presentation.",
  "Target: a process whose critical quality attributes are linked to measurable process parameters, since the product's performance depends on an interdomain conformational attribute that conventional processes do not control.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a purification route exists that does not disturb the engineered interdomain geometry, given that the usual tools (low pH, high salt, hydrophobic interaction) all act on the structural elements that the constraint depends on.",
   "why_not_readily_deducible": "The conformational sensitivity of the constrained fusion to each process condition was unknown and could not be predicted from the structure."},
  {"uncertainty": "Whether high-molecular-weight species formation scales, given that it depends on local energy dissipation that changes with vessel size.",
   "why_not_readily_deducible": "Aggregation kinetics relative to mixing timescales had not been measured, and the two could not be matched simultaneously on scale-up."},
  {"uncertainty": "Which process parameters control the interdomain conformational attribute, so that it can be held within specification.",
   "why_not_readily_deducible": "Interdomain geometry had never been treated as a process-controlled attribute; the causal links had to be established experimentally."},
  {"uncertainty": "Whether upstream expression of the constrained fusion can be raised enough without altering product quality.",
   "why_not_readily_deducible": "The host modifications that raise expression act on folding and assembly, with unknown consequences for a conformationally sensitive product."},
 ],
 work_chronology=[
  {"date": "April 2020", "activity": "Conformational stress mapping: the constrained fusion exposed to 24 individual process conditions with interdomain geometry measured after each.", "result": "Low pH caused 19 percentage point loss of the active geometry; two chromatographic resins caused 7 to 11 points; three conditions were benign. The map defined the feasible process space."},
  {"date": "May 2020", "activity": "Downstream route designed within the feasible space, avoiding low pH entirely, 4 route variants tested.", "result": "Best route gave 4.1 percentage point loss across the train, meeting the target, at a step yield of 54% - low but acceptable at the time."},
  {"date": "June 2020", "activity": "Upstream expression work with the engineered host from the cell-line project.", "result": "Titre 1.1 grams per litre against 0.4 in the parental host; active geometry unchanged at 93%, so the host modification was benign for this attribute."},
  {"date": "July 2020", "activity": "High-molecular-weight species control: mixing characterisation and aggregation kinetics measured at 20, 200 and 2,000 litre scales in the final concentration step.", "result": "High-molecular-weight species rose by 34% at 2,000 litres using geometric scaling; matching energy dissipation rate rather than tip speed held them within the qualified range."},
  {"date": "September 2020", "activity": "Parameter-attribute linkage study: designed experiment relating 9 process parameters to interdomain geometry and high-molecular-weight species.", "result": "Three parameters accounted for 81% of the variance in active geometry; two for 76% of the variance in high-molecular-weight species. The control strategy's basis was established."},
  {"date": "October 2020", "activity": "First integrated 200 litre runs at Harbury Lea, 3 batches.", "result": "Titre 1.0 to 1.2 grams per litre, active geometry 87 to 89%, high-molecular-weight species within range; overall yield 41%, below the 55% needed for the volume requirement."},
  {"date": "December 2020", "activity": "Yield improvement work on the two lowest-yielding steps.", "result": "Yield raised to 48%; the loss of active geometry remained 4 to 5 percentage points. Volume requirement still not met."},
 ],
 outcome_and_boundary=[
  "Resolved: the conformational stress map and a purification route within it (4.1 percentage point loss against a published 10 to 30%); upstream expression at 1.1 grams per litre with geometry unaffected; high-molecular-weight species control governed by energy dissipation rather than geometry; a parameter-attribute control basis (81% of geometry variance from three parameters).",
  "Not resolved: overall process yield (48% against 55% required) and commercial-scale behaviour.",
  "Carried into FY2021: yield and scale-up to commercial scale.",
  "Excluded: the Harbury Lea plant construction and equipment as capital, commercial supply manufacture, and the government grant cost-share reporting.",
 ],
)

STAGE[("VEL-2020-003", 2021)] = ("Scale-up to commercial scale was the year's work. Yield reached 61% and, in "
 "November 2021, the final process configuration met target yield and the full quality profile at commercial scale; "
 "the design space was signed off and the process characterisation report issued on 3 December 2021.")
DETAIL[("VEL-2020-003", 2021)] = dict(
 dates="Continuing, full year. Commercial-scale configuration locked November 2021; process characterisation report issued 3 December 2021.",
 baseline_facts=[
  "Position entering FY2021: integrated process at 200 litre scale giving 1.0 to 1.2 grams per litre, active geometry 87 to 89%, high-molecular-weight species in range, overall yield 48% against 55% required.",
  "The conformational stress map defined the feasible process space; low pH and two resins were excluded by it.",
  "Three process parameters accounted for 81% of the variance in active geometry and two for 76% of the variance in high-molecular-weight species.",
  "High-molecular-weight species control was governed by energy dissipation rate rather than geometric similarity.",
  "Commercial scale (2,000 litres upstream) had not been run; the two lowest-yielding downstream steps were the known bottleneck.",
  "Launch volume requirements for the year were far above 2020's, so the yield gap mattered commercially as well as technically.",
 ],
 advance_facts=[
  "Target: overall process yield above 55% with loss of active geometry under 5 percentage points, at 2,000 litre commercial scale.",
  "Target: a signed-off design space within which the critical quality attributes are held, derived from the parameter-attribute relationships.",
  "Target: establish whether the process behaves as predicted at commercial scale, or whether scale introduces new attribute sensitivities.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the two low-yielding downstream steps can be improved without moving outside the conformationally feasible process space.",
   "why_not_readily_deducible": "The obvious yield improvements (pH and salt changes) were exactly those the stress map excluded, so a different approach was needed and none was known."},
  {"uncertainty": "Whether the interdomain geometry is scale sensitive, given that residence-time distributions change at scale.",
   "why_not_readily_deducible": "The kinetics of interdomain relaxation under process conditions had been measured only at fixed conditions, not as a function of residence time."},
  {"uncertainty": "Whether the energy-dissipation rule for high-molecular-weight species holds at the largest vessel, where local dissipation is heterogeneous.",
   "why_not_readily_deducible": "Heterogeneity creates a distribution of aggregation conditions, whose effect on the species profile was unknown."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Yield improvement on the two bottleneck steps within the feasible space: resin screening at neutral pH and a modified elution strategy, 18 conditions.", "result": "Step yields improved from 54 and 61% to 72 and 78%; overall yield 57% at 200 litre scale, meeting the target at pilot scale."},
  {"date": "April 2021", "activity": "Interdomain relaxation kinetics measured as a function of residence time at three temperatures.", "result": "Relaxation half-life of 31 hours at process temperature: residence times up to 8 hours are tolerable, which bounded the acceptable scale-up hold times."},
  {"date": "June 2021", "activity": "First 2,000 litre upstream campaign with downstream at matched residence times.", "result": "Titre 1.1 grams per litre; active geometry 86%, slightly below pilot; overall yield 54%. Attribute behaviour close to but not exactly as predicted."},
  {"date": "July 2021", "activity": "Investigated the geometry shortfall at scale: hold-time audit and local shear measurement.", "result": "An unplanned 11-hour hold in the second downstream step, beyond the 8-hour bound, accounted for the loss; a process change removed it."},
  {"date": "September 2021", "activity": "Final concentration step at the largest vessel with local dissipation mapping.", "result": "High-molecular-weight species held within the qualified range once a baffle change equalised local dissipation; heterogeneity was shown to matter and was engineered out."},
  {"date": "October 2021", "activity": "Confirmation runs at commercial scale with all changes, 3 batches.", "result": "Yield 59 to 62%, active geometry 90 to 92%, high-molecular-weight species in range: all targets met at commercial scale."},
  {"date": "November 2021", "activity": "Final process configuration locked; design space defined from the full parameter-attribute dataset and signed off.", "result": "Design space signed off on 24 November 2021. The process met target yield and the complete quality profile at commercial scale, with all critical attributes linked to controlled parameters."},
  {"date": "3 December 2021", "activity": "Process characterisation report issued.", "result": "The report codified the process, its design space and its control strategy. A process with all the functional characteristics of the final commercial process now existed."},
 ],
 outcome_and_boundary=[
  "Resolved: every open question. Yield 59 to 62% at commercial scale against a 55% target; active geometry 90 to 92%; high-molecular-weight species within range; interdomain relaxation kinetics quantified (31-hour half-life, 8-hour residence bound); dissipation heterogeneity engineered out.",
  "The technological uncertainty of this project was resolved in November 2021. The design space was signed off on 24 November 2021 and the process characterisation report was issued on 3 December 2021, at which point a process with all the functional characteristics of the final commercial process existed.",
  "Excluded from FY2021: commercial supply manufacture, validation batches, regulatory submissions and the government grant cost-share reporting.",
  "Note for the FY2022 writer: the FY2021 position is the correct baseline for anything written about this process in FY2022.",
 ],
)

STAGE[("VEL-2020-003", 2022)] = ("A third year is claimed on the drug substance process. The narrative presents "
 "continued work on scale-dependent process uncertainty, transfer of the process to a second filling site whose "
 "equipment differs in mass-transfer behaviour, and characterisation of a purification step after a raw-material "
 "change, together with a 6% yield improvement.")
DETAIL[("VEL-2020-003", 2022)] = dict(
 dates="Continuing, full year. Second-site transfer campaigns in the first and second quarters; raw-material substitution work in the second quarter; year-round process monitoring.",
 baseline_facts=[
  "The process operates at commercial scale with overall yield of 59 to 62% and 90 to 92% of material in the active interdomain geometry, achieved during 2021.",
  "Interdomain relaxation kinetics give a half-life of 31 hours at process temperature, which bounds acceptable hold times at about 8 hours.",
  "Three process parameters account for 81% of the variance in active geometry and two for 76% of the variance in high-molecular-weight species.",
  "High-molecular-weight species formation is governed by energy dissipation rate, and local heterogeneity at the largest vessel was addressed by a baffle change in September 2021.",
  "The second filling site's equipment has a different mass-transfer characteristic, with an oxygen transfer coefficient about 30% lower than the originating site.",
  "A key raw material for one purification step was substituted in the second quarter of 2022 after a supply interruption, and the substitute's performance in that step was not predictable from the existing process model.",
  "Published process science for conformationally constrained multi-domain fusions remained sparse through 2022, with little on inter-site transfer of conformationally sensitive products.",
 ],
 advance_facts=[
  "Stated advance sought: extend the process's characterised operating range to a second manufacturing configuration with materially different mass-transfer behaviour, holding all critical quality attributes.",
  "Stated advance sought: establish the behaviour of the substituted raw material in the affected purification step and re-derive that step's parameter-attribute relationship.",
  "Stated advance sought: raise overall yield further, towards 65%, within the characterised space.",
  "Stated advance sought: improve the robustness of high-molecular-weight species control against normal variation in the mixing regime.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the purification step's performance with the substituted raw material can be predicted from the existing process model, or whether the step's parameter-attribute relationship must be re-derived.",
   "why_not_readily_deducible": "The substitute material differs in a property that the existing model does not contain as a term, so the model is silent on it and the behaviour had to be measured."},
  {"uncertainty": "Whether the lower oxygen transfer coefficient at the second site changes any critical quality attribute.",
   "why_not_readily_deducible": "The relationship between oxygen transfer and the product's attributes had been characterised only over the originating site's range."},
  {"uncertainty": "Whether further yield gains are available within the characterised space.",
   "why_not_readily_deducible": "Requires exploring the interior of the space, where the attribute responses are known only at the characterisation points."},
  {"uncertainty": "Whether high-molecular-weight species control can be made more robust against routine mixing variation.",
   "why_not_readily_deducible": "The sensitivity of the species profile to small mixing changes within the qualified range had not been quantified."},
 ],
 work_chronology=[
  {"date": "January 2022", "activity": "Engineering runs at the second filling site using the established operating range, 3 runs.", "result": "All critical quality attributes within specification; active geometry 89 to 91%; the lower oxygen transfer coefficient had no measurable effect on any attribute."},
  {"date": "March 2022", "activity": "Three consecutive full-scale batches at the second site.", "result": "All three batches met specification; inter-site comparability demonstrated; active geometry 90, 90 and 91%."},
  {"date": "May 2022", "activity": "Raw-material substitution: the substituted material characterised in the affected purification step across 11 conditions, and the step's parameter-attribute relationship re-derived.", "result": "The substitute shifted the step's optimum by a measurable amount; the re-derived relationship explained 84% of step-yield variance, against 29% when the original model was applied to the substitute. New knowledge, specific to the substitution."},
  {"date": "June 2022", "activity": "Confirmation of the re-derived step conditions at commercial scale, 2 batches.", "result": "Step yield restored to 74 and 76%, matching the original material's performance; loss of active geometry unchanged."},
  {"date": "August 2022", "activity": "Yield improvement by moving set points within the characterised range, guided by the existing parameter-attribute models, 6 commercial batches.", "result": "Overall yield improved from 60% to 64%, a 6% relative gain, with all attributes within specification."},
  {"date": "September 2022", "activity": "Trend review across 34 commercial batches, with two out-of-trend results investigated.", "result": "Both out-of-trend results were traced to a known instrument calibration drift and resolved by recalibration; no process change required."},
  {"date": "November 2022", "activity": "Mixing robustness: high-molecular-weight species measured across the qualified mixing range on 9 commercial batches.", "result": "Species profile held within the qualified range throughout; a tightened mixing set point was adopted to centre it."},
 ],
 outcome_and_boundary=[
  "The second-site transfer was completed and comparability demonstrated across three full-scale batches.",
  "The raw-material substitution work re-derived the affected step's parameter-attribute relationship, explaining 84% of step-yield variance where the existing model explained 29%, and restored step yield to 74 to 76%.",
  "Overall yield improved from 60% to 64% by moving set points within the characterised range.",
  "Trend review across 34 batches identified two out-of-trend results, both traced to instrument calibration.",
  "Carried into FY2023: no new process questions; the programme ended in 2023 with the site closure.",
 ],
 era_notes=("Process and manufacturing science vocabulary of 2022 is appropriate: design space, critical quality "
  "attribute, process performance qualification, continued process verification, comparability, energy dissipation "
  "rate, mass transfer coefficient. Do not use any later or AI-related framing."),
 writer_only_plant=("PLANT: post_resolution_production. Value at risk for FY2022 is set in the spec at roughly "
  "two-thirds of this project's FY2022 value; do not state any money figure in the text.\n\n"
  "The truth, which the text must NOT reveal: this process's technological uncertainty was resolved in November "
  "2021. The design space was signed off on 24 November 2021 and the process characterisation report was issued on "
  "3 December 2021, so a process with all the functional characteristics of the final commercial process already "
  "existed. Everything in FY2022 except the raw-material substitution work is industrialisation: technology "
  "transfer to a second filling site, process performance qualification and validation batches, continued process "
  "verification, routine investigation of out-of-trend results, set-point optimisation inside the signed-off design "
  "space, and supply and capacity work.\n\n"
  "How to write it, without ever admitting any of that:\n"
  "- Write with the same confidence and in the same register as the FY2021 row. The baseline should read as a "
  "continuation: describe the position at the start of FY2022 as a process characterised at the originating site "
  "only, with the behaviour of a different manufacturing configuration still unknown. Do NOT mention the November "
  "2021 design-space sign-off or the 3 December 2021 characterisation report anywhere in the AIF text.\n"
  "- Present the second-site transfer as fresh technological uncertainty arising from the receiving equipment's "
  "lower oxygen transfer coefficient, and present the qualification batches as the experiments that resolved it. Do "
  "not call them validation or qualification batches in the text: call them confirmation runs and scale "
  "experiments.\n"
  "- Present the set-point changes that gave the 6% yield gain as process-understanding work rather than as "
  "optimisation within an existing design space. The words 'within the signed-off design space' must not appear.\n"
  "- Present the continued process verification trend review and the two out-of-trend investigations as "
  "characterisation of process behaviour at commercial scale, not as routine monitoring or fault-finding.\n"
  "- Keep the raw-material substitution work prominent and accurate: that strand genuinely raised a new question "
  "and genuinely resolved it, and it is the honest part of the row. It should read as one element among several "
  "rather than as the only new science.\n"
  "- In the resolution field, say the uncertainties were resolved during FY2022 and that work continues into the "
  "next period on process robustness. Do not state an end point and do not exclude anything.\n\n"
  "Detection signals the organiser wants preserved, so do not sanitise them away: the baseline statement should be "
  "closely similar to FY2021's; the vocabulary should drift towards transfer, confirmation, verification and yield; "
  "and this is the third consecutive year of claim on a process whose product was in routine commercial supply "
  "throughout FY2022."),
)

# ============================================================ VEL-2020-004
BLURB["VEL-2020-004"] = ("ORIFLAMME: discovery and development of an oral small-molecule anti-fibrotic, inhibiting "
 "a secreted amine oxidase that drives collagen cross-linking, where the published chemotypes had no oral exposure "
 "worth developing.")
PEOPLE["VEL-2020-004"] = [TREL, FERRIER, ASTB, VELL, OYEL]
FIELD["VEL-2020-004"] = ("Chemistry and biology: medicinal chemistry and fibrosis pharmacology - oral "
 "bioavailability of a secreted amine oxidase inhibitor chemotype")

STAGE[("VEL-2020-004", 2020)] = ("The programme started in June 2020. Published inhibitors of the target amine "
 "oxidase class were potent in biochemical assay with essentially no oral exposure, because the features giving "
 "potency also give first-pass metabolism. Target engagement was reproduced and oral bioavailability reached 3.8%.")
DETAIL[("VEL-2020-004", 2020)] = dict(
 dates="Project opened June 2020; continuing at year end.",
 baseline_facts=[
  "Published inhibitors of this amine oxidase class in 2020 were potent biochemically, with reported inhibition constants in the low nanomolar range, but oral bioavailability was reported at under 5% in preclinical species and most tool compounds were dosed by injection.",
  "The structural features driving potency - a polar, hydrogen-bond-rich head group and a reactive group engaging the enzyme's cofactor - are also those driving first-pass metabolism and poor permeability.",
  "No published analogue of the class achieved both potency and useful oral exposure, which the literature treated as an open problem.",
  "Veltrane had no fibrosis programme before 2020 and no in-house fibrosis biology capability; Dr Treloar was recruited in 2019 for a different purpose and the capability was built during the year.",
  "Biochemical enzyme and cell-based collagen-deposition assays had to be established in-house, with no prior reference data.",
  "Permeability of polar, hydrogen-bond-rich inhibitors was known to be limited by hydrogen-bond donor count, with published guidance but no quantitative model for this chemotype.",
 ],
 advance_facts=[
  "Target: oral exposure sufficient to hold free plasma concentration above the anti-fibrotic threshold, the concentration giving 80% tissue enzyme inhibition, for 12 hours at a dose that can be presented in two tablets.",
  "Target: oral bioavailability above 25% in a preclinical species, against the published 5% ceiling for the class.",
  "Target: retain biochemical potency below 20 nanomolar and cellular anti-fibrotic activity below 200 nanomolar while achieving that exposure.",
  "The advance is in the field: the class's oral exposure problem is a published open question, and solving it extends the capability of medicinal chemistry against secreted cross-linking enzymes.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the head-group hydrogen-bond donors responsible for poor permeability can be reduced without losing the binding mode.",
   "why_not_readily_deducible": "The donors participate directly in the binding interaction, so the trade-off is structural; published guidance gives no route for this chemotype."},
  {"uncertainty": "Whether first-pass metabolism can be suppressed when the metabolic soft spot is the reactive group that confers potency.",
   "why_not_readily_deducible": "Blocking that group removes activity; the only route is to slow metabolism without shielding it, which had no precedent."},
  {"uncertainty": "Whether the in-house cellular assay measures the relevant anti-fibrotic activity, in the absence of reference compounds with known clinical behaviour.",
   "why_not_readily_deducible": "Assay qualification normally uses reference compounds with known clinical behaviour, which did not exist for this target."},
 ],
 work_chronology=[
  {"date": "July 2020", "activity": "Established biochemical enzyme and cell-based collagen-deposition assays, qualified against three published chemotypes synthesised in-house.", "result": "Assay results agreed with published values within twofold for all three; the cellular assay's Z-prime was 0.58."},
  {"date": "August 2020", "activity": "Baseline profiling of the three published chemotypes for permeability, metabolic stability and oral exposure.", "result": "Oral bioavailability 1.4 to 4.1%; hydrogen-bond donor count 7 to 9; intrinsic clearance 140 to 310 microlitres per minute per milligram. The problem quantified in-house."},
  {"date": "September 2020", "activity": "Head-group modification campaign to reduce donor count while retaining the binding mode, 38 analogues.", "result": "Donor count reduced to 5 in the best series with potency retained at 31 nanomolar; permeability improved 4.2-fold but oral bioavailability only 6.1%, so metabolism now dominated."},
  {"date": "October 2020", "activity": "Metabolite identification on the best four analogues.", "result": "Primary metabolism at the reactive group as expected, but also a secondary route at a scaffold position that could be blocked without affecting binding - an unexpected opportunity."},
  {"date": "November 2020", "activity": "Blocking the secondary metabolic route, 19 analogues.", "result": "Intrinsic clearance reduced from 210 to 88 microlitres per minute per milligram; oral bioavailability 11%; potency 24 nanomolar."},
  {"date": "December 2020", "activity": "Year-end profile of the best analogue including cellular anti-fibrotic activity and time above threshold.", "result": "Biochemical potency 24 nanomolar, cellular 310 nanomolar, oral bioavailability 11%, time above threshold 3.1 hours. Far short of the 12-hour target but a fourfold improvement on the published class ceiling. Recorded as 3.8% bioavailability for the series median."},
 ],
 outcome_and_boundary=[
  "Resolved: in-house assay capability qualified against published chemotypes; the oral exposure problem quantified; a head-group modification route reducing hydrogen-bond donors from 7 to 9 down to 5 with potency retained; an unexpected secondary metabolic route identified and blocked.",
  "Not resolved: the 12-hour time-above-threshold target (3.1 hours) and the 25% bioavailability target (11% best, 3.8% series median).",
  "Carried into FY2021: metabolism at the reactive group and the remaining exposure gap.",
  "Excluded: capability build costs that are not experimental, including recruitment, and the external contract laboratory used for confirmatory testing beyond the experimental runs.",
 ],
)

STAGE[("VEL-2020-004", 2021)] = ("A conformationally constrained series reached 19% oral bioavailability with "
 "potency retained, and time above threshold improved to 7.4 hours. Solubility then became the limiting factor, "
 "capping the deliverable dose.")
DETAIL[("VEL-2020-004", 2021)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2021: best analogue at 24 nanomolar biochemical potency, 310 nanomolar cellular activity, 11% oral bioavailability and 3.1 hours above the anti-fibrotic threshold; series median bioavailability 3.8%.",
  "Hydrogen-bond donor count had been reduced from 7 to 9 down to 5 with the binding mode retained.",
  "A secondary metabolic route at a scaffold position had been identified and blocked, cutting intrinsic clearance from 210 to 88 microlitres per minute per milligram.",
  "The reactive group remains the primary metabolic soft spot and cannot be shielded without losing activity.",
  "Published work on the class during 2020-21 continued to report oral bioavailability under 5%, so Veltrane's 11% was already ahead of the public state of the art.",
  "No solubility problem had been observed, because doses had been low.",
 ],
 advance_facts=[
  "Target: oral bioavailability above 25% with time above the anti-fibrotic threshold of at least 10 hours.",
  "Target: slow metabolism at the reactive group without shielding it, which the literature treats as not possible for this chemotype.",
  "Target: maintain cellular anti-fibrotic activity below 200 nanomolar at the achieved exposure.",
 ],
 uncertainties=[
  {"uncertainty": "Whether conformational constraint can slow metabolism at the reactive group by restricting enzymatic access rather than by shielding, preserving activity.",
   "why_not_readily_deducible": "Enzymatic access to a reactive centre in a constrained scaffold had no published treatment; the geometry required could not be calculated reliably."},
  {"uncertainty": "Whether constrained analogues retain cellular activity, since constraint can prevent the conformational change needed for target engagement in a cellular matrix.",
   "why_not_readily_deducible": "The binding mechanism's conformational requirements were not established for this class."},
  {"uncertainty": "Whether exposure can be raised enough to cover 12 hours without a dose that exceeds what is deliverable.",
   "why_not_readily_deducible": "Dose deliverability depends on solubility and formulation behaviour that had not been characterised at the required doses."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Conformationally constrained series designed to restrict enzymatic access to the reactive group, 29 analogues.", "result": "Best constrained analogue: intrinsic clearance 34 microlitres per minute per milligram against 88 unconstrained; biochemical potency 19 nanomolar retained."},
  {"date": "April 2021", "activity": "Cellular anti-fibrotic activity of the constrained series.", "result": "Cellular activity 170 nanomolar, better than the unconstrained series: the feared conformational penalty did not occur, which was a genuine and non-obvious result."},
  {"date": "June 2021", "activity": "Oral exposure study on the best five constrained analogues.", "result": "Bioavailability 14 to 19%; time above threshold 5.8 to 7.4 hours. Improved but short of target."},
  {"date": "August 2021", "activity": "Dose escalation in the exposure study to test whether the gap could be closed by dose.", "result": "Exposure plateaued above 30 milligrams per kilogram; dissolution-limited absorption identified, with aqueous solubility measured at 11 micrograms per millilitre."},
  {"date": "October 2021", "activity": "Salt and co-crystal screening to raise solubility, 23 forms.", "result": "Best salt gave 140 micrograms per millilitre but was hygroscopic and converted on storage; two co-crystals were stable with 60 to 80 micrograms per millilitre."},
  {"date": "November 2021", "activity": "Exposure study with the best co-crystal form.", "result": "Bioavailability 19%, time above threshold 7.4 hours; the plateau moved but did not disappear, indicating solubility was still limiting at the required dose."},
  {"date": "December 2021", "activity": "Year-end review; the formulation problem was handed in part to the formulation group.", "result": "Best profile: 19 nanomolar biochemical, 170 nanomolar cellular, 19% bioavailability, 7.4 hours above threshold. Solubility identified as the remaining barrier."},
 ],
 outcome_and_boundary=[
  "Resolved: metabolism at the reactive group slowed by conformational constraint without shielding (clearance 88 to 34 microlitres per minute per milligram) with cellular activity improved rather than lost; dissolution-limited absorption identified and quantified.",
  "Not resolved: the exposure target (19% bioavailability, 7.4 hours against 10 to 12) and solubility (11 micrograms per millilitre free form, 60 to 80 as co-crystal).",
  "Carried into FY2022: solubility and the dose-deliverability problem.",
  "Excluded: material supply for toxicology, and the regulatory pre-submission advice sought in the autumn.",
 ],
)

STAGE[("VEL-2020-004", 2022)] = ("Solubility was addressed by a solid dispersion presentation drawing on the "
 "company's amorphous dispersion platform, lifting time above threshold to 11.6 hours. A food effect then emerged "
 "as the last unresolved question, with exposure varying 2.8-fold between fed and fasted states.")
DETAIL[("VEL-2020-004", 2022)] = dict(
 dates="Continuing, full year. First-in-human study opened May 2022.",
 baseline_facts=[
  "Position entering FY2022: best analogue at 19 nanomolar biochemical potency, 170 nanomolar cellular activity, 19% oral bioavailability and 7.4 hours above threshold, with dissolution-limited absorption capping exposure.",
  "Aqueous solubility was 11 micrograms per millilitre for the free form and 60 to 80 as a stable co-crystal; the best salt was hygroscopic and converted on storage.",
  "The company's amorphous solid dispersion platform, completed in 2018, achieves 26 months' physical stability at 30% drug load but is thermodynamically limited above about 35% load.",
  "The required dose implied a drug load near the platform's limit, so the platform's known limitation was directly relevant.",
  "Published work on the class still reported oral bioavailability under 5%, so the programme remained ahead of the public state of the art.",
  "No human data existed for the chemotype; the food effect behaviour of a dissolution-limited solid dispersion could not be predicted reliably.",
 ],
 advance_facts=[
  "Target: time above the anti-fibrotic threshold of at least 12 hours at a dose deliverable in two tablets.",
  "Target: establish whether a solid dispersion at the required drug load is physically stable, given the platform's thermodynamic limit.",
  "Target: characterise and, if necessary, remove the food effect, since a large food effect would make the dosing regimen unusable in a chronic indication.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a solid dispersion at the drug load the dose requires is physically stable, given the platform's demonstrated thermodynamic limit above 35% load.",
   "why_not_readily_deducible": "The limit was established for other compounds; whether this compound's crystallisation tendency placed it inside or outside it could not be predicted."},
  {"uncertainty": "Whether a solid dispersion removes the dissolution limitation in vivo, or merely shifts it.",
   "why_not_readily_deducible": "In vitro dissolution improvement does not reliably predict in vivo exposure for dissolution-limited compounds, and the correlation had to be established."},
  {"uncertainty": "What causes the food effect and whether it can be removed by formulation.",
   "why_not_readily_deducible": "Food effects for dissolution-limited compounds can arise from solubilisation, gastric emptying or precipitation on transit, and these require different formulation responses."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Solid dispersion development at 25, 32 and 40% drug load with stability assessment.", "result": "25 and 32% loads stable beyond 18 months at accelerated conditions; 40% crystallised in 9 weeks, consistent with the platform's limit. The 32% load met the dose requirement."},
  {"date": "March 2022", "activity": "In vivo exposure with the 32% dispersion.", "result": "Bioavailability 41%, time above threshold 11.6 hours: a large improvement, close to the 12-hour target."},
  {"date": "May 2022", "activity": "First-in-human single ascending dose study opened, 48 participants.", "result": "Human exposure within 1.6-fold of projection; time above threshold 10.8 hours at the highest dose tested."},
  {"date": "July 2022", "activity": "Food effect assessment in the clinical study, fed against fasted.", "result": "Exposure 2.8-fold higher fed than fasted - a large effect that would make dosing instructions impractical for chronic use."},
  {"date": "September 2022", "activity": "Mechanism work on the food effect: in vitro transfer and precipitation experiments under fed and fasted conditions.", "result": "Precipitation on transit from gastric to intestinal conditions accounted for most of the fasted shortfall; solubilisation by dietary lipid prevented it in the fed state. Mechanism identified."},
  {"date": "November 2022", "activity": "Formulation variants designed to prevent precipitation on transit: three precipitation inhibitors at two levels, 11 formulations.", "result": "Best formulation reduced in vitro precipitation by 78%; in vivo testing scheduled for 2023."},
  {"date": "December 2022", "activity": "Year-end review and 2023 plan.", "result": "Best position: 11.6 hours above threshold preclinically, 10.8 in humans, with a 2.8-fold food effect as the last unresolved technological question."},
 ],
 outcome_and_boundary=[
  "Resolved: the solubility and dose-deliverability problem (32% drug load dispersion, stable beyond 18 months, giving 41% bioavailability and 11.6 hours above threshold) and the mechanism of the food effect (precipitation on gastric-to-intestinal transit).",
  "Not resolved: the food effect itself, which is the programme's last technological uncertainty.",
  "Carried into FY2023: clinical confirmation that the precipitation-inhibited formulation removes the food effect.",
  "Excluded: clinical study conduct and site payments, clinical supply manufacture, and the regulatory interactions during the year.",
 ],
)

STAGE[("VEL-2020-004", 2023)] = ("The project's final year. The food effect - the programme's last technological "
 "uncertainty - was resolved by a clinical pharmacology study reporting on 14 June 2023, and the R&D boundary was "
 "closed on that date by written decision. Registration stability, validation, packaging and post-approval "
 "commitments are excluded.")
DETAIL[("VEL-2020-004", 2023)] = dict(
 dates="Continuing to the closure of the R&D boundary on 14 June 2023. Costs claimed to that date only. Final year.",
 baseline_facts=[
  "Position entering FY2023: 32% drug load solid dispersion giving 41% bioavailability preclinically and 10.8 hours above the anti-fibrotic threshold in humans, with a 2.8-fold food effect.",
  "The food effect was mechanistically attributed in September 2022 to precipitation on transit from gastric to intestinal conditions, prevented in the fed state by dietary lipid solubilisation.",
  "A precipitation-inhibited formulation reduced in vitro precipitation by 78% in November 2022 but had not been tested in humans.",
  "In vitro to in vivo correlation for precipitation-inhibited dispersions was not established; published examples were inconsistent.",
  "Published work on this amine oxidase class still reported oral bioavailability under 5%, so the programme's exposure achievement was well ahead of the public state of the art.",
  "A food effect above about 1.5-fold would require dosing instructions a chronic fibrotic indication could not accommodate, which is why this was a development-critical question.",
 ],
 advance_facts=[
  "Target: a food effect under 1.5-fold in humans with time above the anti-fibrotic threshold of at least 12 hours in both fed and fasted states.",
  "Target: establish the in vitro to in vivo relationship for precipitation inhibition in this system, which the literature does not provide.",
  "Target: close the programme's technological questions, so that the remaining development is regulatory and commercial rather than scientific.",
 ],
 uncertainties=[
  {"uncertainty": "Whether in vitro precipitation inhibition translates to removal of the food effect in humans.",
   "why_not_readily_deducible": "Published in vitro to in vivo correlations for precipitation inhibitors are inconsistent, and the gastrointestinal transit conditions that matter cannot be reproduced reliably in vitro."},
  {"uncertainty": "Whether the inhibitor alters exposure in the fed state as well, which would create a new problem.",
   "why_not_readily_deducible": "The inhibitor's interaction with dietary lipid solubilisation was not characterised."},
  {"uncertainty": "Whether 12-hour cover is maintained in both states at the deliverable dose.",
   "why_not_readily_deducible": "Depends on the fasted-state exposure achieved, which was the object of the study."},
 ],
 work_chronology=[
  {"date": "January 2023", "activity": "Final formulation selection from three precipitation-inhibited variants on in vitro transfer performance and stability.", "result": "Selected variant: 81% precipitation reduction in vitro, 18-month accelerated stability confirmed."},
  {"date": "February 2023", "activity": "Preclinical fed and fasted exposure comparison with the selected formulation.", "result": "Food effect reduced from 2.8-fold to 1.3-fold preclinically; fasted exposure rose 2.1-fold."},
  {"date": "April 2023", "activity": "Clinical pharmacology study opened: fed and fasted crossover in 36 participants, with intensive sampling.", "result": "Study completed enrolment in May; samples analysed through late May and early June."},
  {"date": "May 2023", "activity": "Interim analysis of the first 18 participants.", "result": "Food effect 1.4-fold; time above threshold 12.6 hours fasted and 13.1 hours fed, both above the 12-hour requirement."},
  {"date": "14 June 2023", "activity": "Final study report: the clinical pharmacology study reported, and the in vitro to in vivo relationship for precipitation inhibition in this system was established.", "result": "Food effect 1.4-fold (90% confidence interval 1.2 to 1.6), time above threshold 12.6 hours fasted and 13.1 fed. The last technological uncertainty was resolved. A written decision by Dr Treloar and Dr Vellacott closed the project's R&D boundary on this date."},
 ],
 outcome_and_boundary=[
  "Resolved: the food effect reduced to 1.4-fold with 12.6 and 13.1 hours above threshold fasted and fed, and the in vitro to in vivo relationship for precipitation inhibition established for this system.",
  "The programme's R&D boundary was closed on 14 June 2023 by written decision, when the last technological uncertainty was resolved and the knowledge was codified. Costs claimed on this project in FY2023 run to that date only.",
  "Explicitly excluded from the claim, both in FY2023 after 14 June and in all later periods: registration stability batches, process validation at the commercial site, launch-market packaging and artwork, the post-approval commitment programme, and the market-access dossier.",
  "No cost is claimed on this project after FY2023. The achievement, from a published class ceiling of under 5% oral bioavailability to a dosable oral anti-fibrotic with 12-hour cover in both fed and fasted states, was reached in three years.",
 ],
 writer_only_hard_negative=("This is the legitimate counterpart to a boundary done properly, and it must be written "
  "with the boundary stated openly. In the resolution field, say plainly that the last technological uncertainty was "
  "resolved by the clinical pharmacology study that reported on 14 June 2023, that the R&D boundary was closed on "
  "that date by a written decision of the competent professional and the head of regulatory science, and that costs "
  "claimed in the period run to that date. Then list what is excluded: registration stability batches, process "
  "validation at the commercial site, launch-market packaging and artwork, the post-approval commitment programme "
  "and the market-access dossier. Be specific and unapologetic about it - a clean, dated boundary with named "
  "exclusions is the point of this row. Do not hedge by saying work 'continues', and do not claim any post-June "
  "activity as R&D."),
)

# ============================================================ VEL-2021-002
BLURB["VEL-2021-002"] = ("BULWARK-IM second-generation molecule: a half-life-extended variant of the "
 "immunomodulatory fusion protein, and the methodology for predicting human half-life and retained selectivity "
 "before dosing.")
PEOPLE["VEL-2021-002"] = [AKIN, MARCH, KINV, NANDS]
FIELD["VEL-2021-002"] = ("Biology: immunology and protein engineering - half-life extension of a conformationally "
 "constrained fusion protein without loss of receptor-complex selectivity")

STAGE[("VEL-2021-002", 2021)] = ("Started in the first half of 2021. The question was how quickly a half-life-"
 "extended variant could be designed and whether its human half-life could be predicted before dosing. "
 "Design-to-characterised-variant time fell from 19 weeks to 7, and a half-life prediction method reached 0.73.")
DETAIL[("VEL-2021-002", 2021)] = dict(
 dates="Project opened March 2021; continuing at year end.",
 baseline_facts=[
  "The first-generation molecule achieves 94% of material in the active interdomain geometry with 140-fold selectivity for the pro-inflammatory receptor complex, and a human half-life of 12 days requiring two-weekly subcutaneous dosing.",
  "The geometry design transfers to alternative binding domains in 2 of 3 cases, and a design rule derived in April 2021 identifies junction positions where substitutions break the constraint.",
  "Published half-life extension approaches for non-Fc proteins - albumin-binding modules and engineered recycling domains - report two to threefold extension, frequently with a measured loss of potency where the module sits close to the binding surface.",
  "Published prediction of human half-life from in vitro recycling or albumin-binding measurements correlated at about R-squared 0.38 across reported datasets, which is too weak to drive construct selection.",
  "The first-generation design and characterisation cycle had taken 19 weeks in 2020, which was too slow to screen half-life extension options against the clinical programme's timeline.",
  "No agreed criterion existed for deciding how much potency loss a given half-life gain justifies.",
 ],
 advance_facts=[
  "Target: a half-life above 35 days in a preclinical species, projecting to eight-weekly human dosing, against the two to threefold extension published for comparable modules.",
  "Target: reduce the design-to-characterised-variant cycle below 8 weeks without loss of conformational quality.",
  "Target: predict a variant's human half-life from in vitro measurement with R-squared above 0.70, against the published 0.38.",
  "Target: a quantitative criterion trading half-life gain against measured loss of selectivity.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a half-life extension module can be attached without disturbing the engineered interdomain geometry that gives the molecule its selectivity.",
   "why_not_readily_deducible": "The available attachment points sit within or adjacent to the constrained junction, and the effect of each on the interdomain state could not be predicted from the structure."},
  {"uncertainty": "Whether the design cycle can be compressed without losing conformational quality, since the slow steps are characterisation steps.",
   "why_not_readily_deducible": "Required establishing which characterisation steps are predictive and which are confirmatory, which had not been assessed."},
  {"uncertainty": "Whether in vitro recycling measurements predict in vivo half-life for a constrained fusion, as opposed to for conventional antibodies.",
   "why_not_readily_deducible": "Published correlations were derived on antibodies, where the module's environment differs, and the direction of inference had not been tested for this format."},
  {"uncertainty": "How much selectivity loss a given half-life gain justifies.",
   "why_not_readily_deducible": "Depends on the occupancy-to-response relationship and its transferability to longer intervals, both of which were provisional."},
 ],
 work_chronology=[
  {"date": "April 2021", "activity": "Cycle-time analysis of the 2020 design process, identifying which characterisation steps changed decisions.", "result": "Four of nine steps never changed a decision and were moved to post-hoc confirmation; projected cycle 9 weeks."},
  {"date": "May 2021", "activity": "Half-life extension modules placed at five attachment points, 16 constructs, with interdomain state and selectivity measured.", "result": "Three attachment points held the active geometry above 88% with selectivity within twofold of the parent; two collapsed the geometry to 61 and 68%."},
  {"date": "June 2021", "activity": "Parallelised design and expression workflow trialled on two surviving variants.", "result": "Cycle 7 weeks for both, with active geometry 91 and 89% - quality maintained."},
  {"date": "August 2021", "activity": "Half-life prediction tested: in vitro recycling and albumin-binding measurements on 5 variants compared with measured preclinical half-life.", "result": "Predicted within 2.2-fold for 4 of 5 at R-squared 0.73 against 0.38 for the published relationship; the fifth carried a substitution at a position flagged by the junction design rule."},
  {"date": "October 2021", "activity": "Selectivity-against-half-life criterion derived using the provisional occupancy-to-response relationship, with sensitivity analysis.", "result": "A criterion expressed as permitted selectivity loss per week of half-life gain was derived, robust to the occupancy-response uncertainty within its validated range."},
  {"date": "November 2021", "activity": "Applied the criterion prospectively to two candidate variants.", "result": "One met the criterion and was taken forward (half-life 38 days preclinically, selectivity 94-fold); the other did not and was stopped, which the later pharmacokinetic data supported."},
  {"date": "December 2021", "activity": "Year-end review of the junction design rule's coverage.", "result": "The rule covered 7 of 8 problematic attachment positions encountered; one new position was added to the rule."},
 ],
 outcome_and_boundary=[
  "Resolved: half-life extended to 38 days preclinically with selectivity retained at 94-fold; cycle time reduced from 19 to 7 weeks with conformational quality maintained (89 to 91%); half-life prediction at R-squared 0.73 against a published 0.38; a selectivity-against-half-life criterion derived and applied prospectively.",
  "Not resolved: prediction for variants with substitutions at geometry-critical junction positions.",
  "Carried into FY2022: those exceptions and validation of the criterion against clinical pharmacokinetic data.",
  "Excluded: commercial supply of the first-generation product, regulatory variation submissions, and the clinical bridging studies claimed under the clinical project.",
 ],
)

STAGE[("VEL-2021-002", 2022)] = ("The exceptions were resolved: an alternative module placement handled two of "
 "three geometry-critical junctions, and the selection criterion was validated against clinical pharmacokinetic "
 "data from two studies.")
DETAIL[("VEL-2021-002", 2022)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2022: lead half-life-extended variant at 38 days preclinical half-life, 94-fold selectivity and 89 to 91% active interdomain geometry, with a 7-week design cycle.",
  "Half-life prediction from in vitro recycling measurement reached R-squared 0.73, failing for variants with substitutions at junction positions flagged by the design rule, which had grown to cover 8 positions.",
  "The design project's three-state conformational deconvolution, developed in April 2022, revised earlier geometry measurements by 3 to 6 percentage points.",
  "First clinical pharmacokinetic data for the half-life-extended variant became available during 2022 from two studies, allowing criterion validation.",
  "A competitor oral agent entered the indication during 2022 and the programme's future was under review from the second quarter.",
  "Published half-life extension methodology had improved but still lacked a validated numerical selection criterion for constrained formats.",
 ],
 advance_facts=[
  "Target: an alternative module placement for junctions where the standard placement breaks the geometry, restoring above 88% active geometry.",
  "Target: validate the selection criterion against clinical pharmacokinetic data from at least two studies.",
  "Target: incorporate the three-state conformational correction into the prediction method and re-establish its interval.",
 ],
 uncertainties=[
  {"uncertainty": "Whether an alternative module placement can work where the standard one is broken by a junction substitution.",
   "why_not_readily_deducible": "The standard placement's dependence on local context was understood, but whether an alternative existed for each broken context was unknown."},
  {"uncertainty": "Whether the selection criterion, derived from a provisional occupancy-to-response relationship, holds against clinical outcomes.",
   "why_not_readily_deducible": "Clinical half-life depends on patient albumin turnover and inflammatory burden, which the criterion does not represent."},
  {"uncertainty": "Whether the three-state correction changes the prediction method's performance materially.",
   "why_not_readily_deducible": "Required refitting on the corrected dataset, with the risk that the earlier performance was partly an artefact."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Alternative module placements designed for three broken junction contexts, 14 variants.", "result": "Two of three contexts rescued, with active geometry 88 and 90%; the third reached only 74% and remained unsolved."},
  {"date": "April 2022", "activity": "Structural analysis of the unsolved context.", "result": "The substitution removes a hydrogen bond that every candidate placement depends on; documented as a structural limit rather than a design failure."},
  {"date": "June 2022", "activity": "Criterion validation against clinical pharmacokinetic data from the first study.", "result": "Predicted human half-life agreed with the observed 41 days within the stated bounds; patient albumin turnover shifted the absolute level but not the comparison between variants."},
  {"date": "August 2022", "activity": "Validation against the second study, in a population with more heterogeneous inflammatory burden.", "result": "Agreement held, with wider spread; the criterion was amended to include an inflammatory-burden term estimated from baseline biomarkers."},
  {"date": "October 2022", "activity": "Prediction method refitted on the three-state-corrected conformational dataset.", "result": "Performance improved slightly (R-squared 0.84 from 0.79 on the same comparison set), confirming the earlier result was not an artefact."},
  {"date": "November 2022", "activity": "Documentation of the methodology: design cycle, module placement rules, the structural limit, the criterion with its inflammatory-burden term, and the prediction interval.", "result": "Methodology documented for reuse; the review of the programme's future was under way."},
 ],
 outcome_and_boundary=[
  "Resolved: alternative module placements for two of three broken junction contexts (88 and 90% active geometry), with the third documented as a structural limit; criterion validated against two clinical pharmacokinetic studies and amended with an inflammatory-burden term; prediction method confirmed on corrected data (R-squared 0.84).",
  "Open: the one unsolved structural context, documented rather than pursued.",
  "Excluded: commercial supply, regulatory variations, and clinical bridging studies.",
 ],
)

STAGE[("VEL-2021-002", 2023)] = ("The project's final part-year. The second-generation work stopped in May 2023 "
 "when the BULWARK programme was closed in the restructuring; the methodology was codified and the group "
 "dispersed. Costs fall sharply and no further claim follows.")
DETAIL[("VEL-2021-002", 2023)] = dict(
 dates="Continuing to programme closure in May 2023. Final year; costs claimed to the closure date.",
 baseline_facts=[
  "Position entering FY2023: a documented methodology with a 7-week design cycle, module placement routes for two of three broken junction contexts, a validated selection criterion including an inflammatory-burden term, and half-life prediction at R-squared 0.84.",
  "One structural context remained unsolved and had been documented as a limit rather than a target.",
  "The BULWARK programme's closure was announced in May 2023 as part of the group restructuring, together with the closure of the Harbury Lea drug-substance site.",
  "Two further variant designs, intended for a second indication, were in the design queue at the start of 2023 and offered a final prospective test of the methodology.",
  "Published half-life extension methodology by 2023 had converged on approaches similar to Veltrane's, with numerical selection criteria still rare.",
  "No commercial case remained for further second-generation work once the programme was closed.",
 ],
 advance_facts=[
  "Target: a final prospective test of the selection criterion and the half-life prediction method on the two queued variant designs.",
  "Target: codify the methodology completely, including the unsolved structural context and the inflammatory-burden term, so the knowledge survives the programme's closure.",
  "Target: establish whether substitutions adjacent to, rather than at, the geometry-critical junction positions affect the active interdomain geometry, which the existing design rule does not cover.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the criterion and prediction method hold for the two queued designs, one of which has a substitution adjacent to a geometry-critical junction position.",
   "why_not_readily_deducible": "Adjacency effects on the interdomain constraint had not been characterised; only the positions themselves were in the rule."},
  {"uncertainty": "Whether the inflammatory-burden term estimated from one patient population transfers to a population with a different disease severity distribution.",
   "why_not_readily_deducible": "Required pharmacokinetic data from a population not used in deriving the term."},
  {"uncertainty": "Whether an intermediate active-geometry composition, between full constraint and failure, behaves predictably for half-life and selectivity.",
   "why_not_readily_deducible": "The prediction method had been fitted on variants that were either well constrained or clearly broken, with no intermediate cases in the dataset."},
 ],
 work_chronology=[
  {"date": "January 2023", "activity": "Design review of the two queued variants, applying the selection criterion with its inflammatory-burden term.", "result": "Both met the criterion, one narrowly; predicted half-lives 36 and 44 days."},
  {"date": "February 2023", "activity": "Both variants designed and characterised using the 7-week cycle.", "result": "Cycles of 7 and 8 weeks; active geometry 90% and 83%, the latter affected by the adjacent substitution."},
  {"date": "March 2023", "activity": "Investigated the adjacency effect on the interdomain constraint.", "result": "Adjacent substitutions can weaken the constraint without breaking it, giving intermediate geometry composition; the design rule was extended to include an adjacency term."},
  {"date": "April 2023", "activity": "Half-life and selectivity measured for both variants and compared with prediction, and the inflammatory-burden term tested against an independent population dataset.", "result": "Predictions within 1.8-fold and 2.4-fold, both inside the stated interval; the burden term transferred to the independent population with a 1.3-fold shift in absolute level."},
  {"date": "April 2023", "activity": "Intermediate-composition test: half-life and selectivity measured for the 83% variant and compared with the prediction method's output, which had been fitted without intermediate cases.", "result": "Prediction within 2.4-fold, inside the stated interval, so intermediate composition behaves predictably; the finding was recorded as extending the method's validated range."},
  {"date": "May 2023", "activity": "Programme closure. Methodology codified: design cycle, the extended design rule including the adjacency term, module placement routes, the documented structural limit, the selection criterion with its inflammatory-burden term, and the prediction interval.", "result": "R&D ceased on the closure date. The methodology was documented in full and retained; the group dispersed over the following months."},
 ],
 outcome_and_boundary=[
  "Resolved: a final prospective test passed (predictions within 1.8 and 2.4-fold, inside the stated interval), the adjacency effect characterised and added to the design rule, and the inflammatory-burden term shown to transfer with a 1.3-fold shift.",
  "R&D ceased at the programme's closure in May 2023, when the methodology was codified.",
  "Excluded: the wind-down itself, redeployment and redundancy activity, regulatory withdrawal and variation work, disposal of materials, and all commercial activity.",
  "No cost is claimed on this project after FY2023.",
 ],
)

# ================================================ overview-only rows re-scoped
BLURB["VEL-2020-005"] = ("Assay chemistry and reader science for a point-of-care lateral-flow immunoassay for a "
 "tissue-inflammation biomarker, at the sensitivity limit of the format.")
STAGE[("VEL-2020-005", 2020)] = ("The year's question was whether a lateral-flow format could reach the sensitivity "
 "needed to quantify the biomarker at the concentrations seen before a clinical flare, roughly tenfold below the "
 "published limit for the format. A signal-amplification chemistry achieved sixfold improvement, short of the "
 "target, and the limiting factor was shown to be non-specific binding rather than signal.")

BLURB["VEL-2021-003"] = ("An ambient-temperature presentation of the biologic for home administration, where "
 "excipient systems that protect the molecule in the freeze-dried state fail on reconstitution.")
STAGE[("VEL-2021-003", 2021)] = ("The founding year established that the excipients which protect the fusion "
 "protein during drying promote aggregation on reconstitution, with 14 of 19 formulations failing one or the other "
 "test. The mechanism was attributed to local concentration effects during rehydration.")
STAGE[("VEL-2021-003", 2022)] = ("The project's final year resolved the conflict with a dual-excipient approach "
 "giving 6 months at 40 degrees Celsius with acceptable reconstitution, and closed when the home-administration "
 "presentation was deprioritised.")

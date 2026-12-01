# -*- coding: utf-8 -*-
"""Module 3: OSPREYLINE process science, the BULWARK-19 vaccine chain and
ORIFLAMME antivirals. Contains the FY2022 post_resolution_production plant on
VEL-2020-003 and the FY2020 grant hard negative and FY2023 properly_stopped
hard negative."""

from vel_mod1 import (BLURB, STAGE, DETAIL, PEOPLE, FIELD, FERRIER, KINV, MARCH,
                      ASTB, VELL, OYEL)

LINDQ = "Dr Tobias Lindqvist, Head of Bioprocess Sciences, OSPREYLINE (competent professional)"
LINDS = "Dr Freya Lindstrand, Principal Scientist, cell-line and expression engineering (competent professional)"
AKIN = "Dr Yewande Akinbode, Head of Vaccine Sciences, BULWARK (competent professional)"
TREL = "Dr Hamish Treloar, Head of Antiviral Research, ORIFLAMME (competent professional)"
RUDD = "Dr Stefan Ruddock, Head of Sterile Manufacturing Science (competent professional)"
CALD = "Dr Ines Calderon-Brett, Head of Clinical Data Science (competent professional)"
DUFR = "Dr Marianne Dufresne, President, Vaccines (programme sponsor)"
NANDS = "Dr Priya Nandakumar, SVP Translational Medicine (competent professional)"

# ============================================================ VEL-2019-003
BLURB["VEL-2019-003"] = ("Moving antibody manufacture from fed-batch to perfusion culture at commercial scale, "
 "where cell-retention fouling and steady-state control were unresolved.")
PEOPLE["VEL-2019-003"] = [LINDQ, LINDS, KINV]
FIELD["VEL-2019-003"] = ("Engineering: biochemical engineering - continuous perfusion cell culture, cell retention "
 "and steady-state process control")

STAGE[("VEL-2019-003", 2019)] = ("The project's founding year. Published perfusion processes sustained steady state "
 "for about three weeks at pilot scale before cell-retention fouling forced a stop. Fouling was characterised and "
 "attributed to a specific debris fraction, and run length was extended from 19 to 34 days.")
DETAIL[("VEL-2019-003", 2019)] = dict(
 dates="Project opened April 2019; continuing at year end.",
 baseline_facts=[
  "Published perfusion processes in 2019 reported sustained operation of 14 to 25 days at pilot scale, with cell-retention device fouling the usual cause of termination.",
  "Fouling mechanisms were described qualitatively in the literature as cake formation and pore blocking, with no quantitative attribution to specific cell-culture components.",
  "Veltrane's own first perfusion attempts in early 2019 reached 19 days at 50 litres before the retention device's transmembrane pressure exceeded the operating limit.",
  "Commercial viability for the company's products required 50 days or more of steady-state operation to justify the capital change from fed-batch.",
  "Steady-state control in perfusion depends on simultaneous control of bleed rate, perfusion rate and viable cell density, which interact; published control strategies were manual or recipe based.",
  "In-line viable cell density measurement available in 2019 had a 12% error at the densities of interest, which limited closed-loop control.",
 ],
 advance_facts=[
  "Target: 50 days of steady-state perfusion at 50 litre scale with product quality attributes stable throughout, roughly double published run lengths.",
  "Target: quantitative attribution of fouling to specific culture components, so the problem can be engineered rather than mitigated empirically.",
  "Target: closed-loop steady-state control holding viable cell density within 10% of setpoint.",
 ],
 uncertainties=[
  {"uncertainty": "Which component of the culture causes retention-device fouling: whole cells, cell debris, lipids or product-related aggregates.",
   "why_not_readily_deducible": "All are present together and no published work separated their contributions; separating them required fractionation and challenge experiments that had to be devised."},
  {"uncertainty": "Whether steady state can be held for 50 days without drift in product quality, given that cell age changes over that period.",
   "why_not_readily_deducible": "Long-run quality behaviour had not been reported by anyone at that duration."},
  {"uncertainty": "Whether closed-loop control is achievable given 12% error in the in-line density measurement.",
   "why_not_readily_deducible": "Control stability under that level of measurement noise depends on process dynamics that had not been characterised."},
 ],
 work_chronology=[
  {"date": "May 2019", "activity": "Fouling characterisation: post-run device autopsy with imaging and compositional analysis across 4 runs.", "result": "Deposit was 61% lipid and sub-micrometre debris by mass, not whole cells as assumed; the mechanism was pore blocking rather than cake formation."},
  {"date": "June 2019", "activity": "Challenge experiments with fractionated culture components to confirm attribution.", "result": "The sub-micrometre debris fraction alone reproduced 78% of the transmembrane pressure rise, confirming attribution."},
  {"date": "August 2019", "activity": "Interventions to reduce the debris fraction: three bleed strategies and a cell-viability-focused feed change.", "result": "Debris generation fell 44% with the best combination; run length extended from 19 to 31 days."},
  {"date": "September 2019", "activity": "Retention device operating strategy trials: periodic backflush and alternating tangential flow.", "result": "Alternating flow added 3 days; backflush caused a viability drop and was abandoned."},
  {"date": "October 2019", "activity": "Closed-loop control development with a filtered density estimate and a model-based observer.", "result": "Viable cell density held within 13% of setpoint; measurement noise rather than control design was limiting."},
  {"date": "November 2019", "activity": "Product quality monitoring across a 34-day run.", "result": "Charge variants drifted by 2.1 percentage points over the run, within specification but trending; glycosylation stable."},
  {"date": "December 2019", "activity": "Year-end assessment.", "result": "Run length 34 days against a 50-day target; fouling mechanism resolved; control at 13% against 10%."},
 ],
 outcome_and_boundary=[
  "Resolved: the fouling mechanism (pore blocking by a sub-micrometre lipid and debris fraction, reproducing 78% of the pressure rise) and interventions cutting debris generation by 44%.",
  "Not resolved: the 50-day run length (34 days achieved), closed-loop control precision (13% against 10%) and the charge-variant drift.",
  "Carried into FY2020: run length, control precision and quality drift.",
  "Excluded: purchase and installation of perfusion skids as capital, and routine fed-batch manufacture.",
 ],
)

STAGE[("VEL-2019-003", 2020)] = ("Run length reached 60 days at pilot scale, meeting the project's founding "
 "target, after a feed and bleed strategy that suppressed debris generation further. Control precision reached 8% "
 "with an improved density estimate, and the charge-variant drift was explained.")
DETAIL[("VEL-2019-003", 2020)] = dict(
 dates="Continuing, full year; the 60-day pilot run completed in September 2020.",
 baseline_facts=[
  "Position entering FY2020: 34-day steady-state runs at 50 litres, debris generation reduced 44%, control precision 13% of setpoint, charge-variant drift 2.1 percentage points over 34 days.",
  "Fouling had been attributed to a sub-micrometre lipid and debris fraction causing pore blocking, reproducing 78% of the pressure rise in challenge experiments.",
  "Published perfusion run lengths remained 14 to 25 days at pilot scale through 2019-20.",
  "In-line viable cell density measurement error was 12%, which limited closed-loop control.",
  "Commercial viability required 50 days or more.",
  "The vaccine programme's demand from April 2020 competed for the group's pilot capacity, compressing the perfusion campaign schedule.",
 ],
 advance_facts=[
  "Target: 50 days or more of steady-state operation with product quality attributes within specification throughout, roughly double the published state of the art.",
  "Target: closed-loop control holding viable cell density within 10% of setpoint.",
  "Target: explain the charge-variant drift mechanistically, since an unexplained trend cannot be accepted for a commercial process.",
 ],
 uncertainties=[
  {"uncertainty": "Whether debris generation can be suppressed enough for 50-day operation, or whether an intrinsic cell-death rate sets a floor.",
   "why_not_readily_deducible": "The relationship between culture conditions and the specific debris fraction was newly discovered and its lower limit unknown."},
  {"uncertainty": "Whether the charge-variant drift is caused by cell age, by accumulated extracellular enzyme activity or by nutrient depletion.",
   "why_not_readily_deducible": "All three progress together over a long run; separating them required designed interventions mid-run."},
  {"uncertainty": "Whether control precision is limited by measurement or by process dynamics.",
   "why_not_readily_deducible": "The 2019 result was ambiguous between the two and needed an independent measurement to resolve."},
 ],
 work_chronology=[
  {"date": "February 2020", "activity": "Feed and bleed optimisation targeting the debris fraction, 6 conditions at 10 litre scale.", "result": "Debris generation reduced a further 31%; projected run length above 50 days."},
  {"date": "April 2020", "activity": "Independent off-line density measurement run in parallel with the in-line probe to separate measurement from dynamics.", "result": "True density varied by only 6% while the probe reported 13%: the limitation was measurement, and a soft-sensor combining probe and metabolic data was built."},
  {"date": "June 2020", "activity": "Mid-run intervention experiments to isolate the charge-variant drift cause: media exchange, cell-age reset by bleed increase and enzyme-inhibitor addition.", "result": "Accumulated extracellular enzyme activity was responsible (drift arrested by the inhibitor and unaffected by media exchange), which pointed to a bleed-rate solution rather than a media one."},
  {"date": "July 2020", "activity": "Bleed-rate strategy revised to control enzyme accumulation while holding density.", "result": "Charge-variant drift reduced to 0.6 percentage points over 40 days."},
  {"date": "September 2020", "activity": "60-day steady-state run at 50 litres with the soft sensor and revised bleed strategy.", "result": "Run completed at 60 days with transmembrane pressure still within limits; density held within 8% of setpoint; charge variants drifted 0.9 percentage points. All three targets met."},
  {"date": "November 2020", "activity": "Productivity and economic characterisation against fed-batch for the same product.", "result": "Volumetric productivity 4.1 times fed-batch; the capital case for commercial perfusion was supported, and the question moved to commercial scale."},
 ],
 outcome_and_boundary=[
  "Resolved: all three targets (60-day run, control within 8% of setpoint, charge-variant drift 0.9 percentage points) and the drift mechanism (accumulated extracellular enzyme activity).",
  "Open and carried into FY2021-22: whether the process behaves the same at commercial scale, where mixing and gradient behaviour differ.",
  "Excluded: capital equipment, the vaccine work carried out by the same group (claimed under the vaccine process project), and routine manufacture.",
 ],
)

STAGE[("VEL-2019-003", 2022)] = ("The commercial-scale question. At 2,000 litres the retention system's behaviour "
 "differed from pilot: fouling returned after 22 days through a different mechanism, shear-induced debris "
 "generation, which was resolved by a recirculation redesign to reach 52 days.")
DETAIL[("VEL-2019-003", 2022)] = dict(
 dates="Continuing, full year. Commercial-scale campaigns in the second and fourth quarters.",
 baseline_facts=[
  "Position entering FY2022: 60-day steady-state runs at 50 litres with control within 8% of setpoint and charge-variant drift of 0.9 percentage points; volumetric productivity 4.1 times fed-batch.",
  "Fouling at pilot scale was understood as pore blocking by a sub-micrometre lipid and debris fraction, controlled through feed and bleed strategy.",
  "Charge-variant drift was attributed to accumulated extracellular enzyme activity and controlled by bleed rate.",
  "FY2021 work had scaled the process to 500 litres successfully (48-day run) but 2,000 litre behaviour was untested.",
  "At 2,000 litres the recirculation loop through the retention device is longer and the pump passes are more frequent, which was expected to matter but had not been quantified.",
  "Published perfusion experience at 2,000 litres was limited to conference reports with no mechanistic detail.",
 ],
 advance_facts=[
  "Target: 50 days or more of steady-state perfusion at 2,000 litre commercial scale with quality attributes within specification.",
  "Target: establish whether debris generation at commercial scale has a different origin from pilot scale, and quantify it.",
  "Target: a scale-independent design rule for the recirculation loop, so that future installations do not need rediscovery.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the pilot-scale fouling control transfers to commercial scale, given the longer recirculation loop and more frequent pump passes.",
   "why_not_readily_deducible": "Shear exposure per cell per unit time scales differently from the process volume, and the cell response to repeated low-level shear was uncharacterised."},
  {"uncertainty": "Whether any debris generated by shear can be distinguished from metabolically generated debris.",
   "why_not_readily_deducible": "The two fractions are compositionally similar; distinguishing them required an experimental design using shear-only exposure."},
  {"uncertainty": "Whether a design rule can be expressed in terms a plant can control, rather than as a property of a specific installation.",
   "why_not_readily_deducible": "Depends on whether shear exposure or pass frequency is the governing variable, which was unknown."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "First 2,000 litre perfusion campaign using the pilot-scale strategy.", "result": "Transmembrane pressure exceeded limits at day 22, far short of the 52-day pilot equivalent; the run was terminated."},
  {"date": "March 2022", "activity": "Device autopsy and deposit analysis compared with pilot-scale deposits.", "result": "Deposit composition shifted: sub-micrometre debris 74% against 61% at pilot, with a higher proportion of membrane-derived material, implicating shear."},
  {"date": "May 2022", "activity": "Shear-only exposure experiments in a recirculation loop without perfusion, 5 shear levels.", "result": "Debris generation rose steeply above a threshold shear exposure; pass frequency mattered less than peak shear, identifying the governing variable."},
  {"date": "July 2022", "activity": "Recirculation loop redesign: larger-bore tubing, a lower-shear pump head and a revised flow split, modelled then built.", "result": "Peak shear reduced 3.4-fold; debris generation in loop tests fell by 69%."},
  {"date": "September 2022", "activity": "Second 2,000 litre campaign with the redesigned loop.", "result": "52-day steady-state run completed with transmembrane pressure within limits; density control within 9%; charge-variant drift 1.1 percentage points."},
  {"date": "November 2022", "activity": "Design rule derivation and validation against the 50, 500 and 2,000 litre datasets.", "result": "A peak-shear-based rule predicted run length within 7 days across all three scales; expressed in terms a plant can measure and control."},
 ],
 outcome_and_boundary=[
  "Resolved: the commercial-scale question (52-day run at 2,000 litres), the new shear-driven debris mechanism, and a scale-independent peak-shear design rule predicting run length within 7 days across three scales.",
  "Open: whether the rule holds for other cell lines, which the FY2023 work addresses before the project closes.",
  "Excluded: the recirculation loop hardware as capital, commercial material produced in the campaigns, and process validation activity.",
 ],
)

STAGE[("VEL-2019-003", 2023)] = ("The project's final year tested the peak-shear design rule across three further "
 "cell lines and closed when the rule was confirmed and codified in September 2023. Subsequent perfusion work is "
 "process implementation and is excluded.")
DETAIL[("VEL-2019-003", 2023)] = dict(
 dates="Continuing to closure on 15 September 2023. Final year.",
 baseline_facts=[
  "Position entering FY2023: 52-day steady-state perfusion at 2,000 litres; a peak-shear design rule predicting run length within 7 days across 50, 500 and 2,000 litre scales; density control within 9%.",
  "Two debris mechanisms are now understood: metabolic generation (controlled by feed and bleed) and shear generation (controlled by loop design).",
  "The rule had been derived and validated on a single cell line, so its generality was unknown.",
  "The site consolidation following the Harbury Lea closure meant perfusion processes would run on at least two different equipment configurations.",
  "Published perfusion literature by 2023 reported 30 to 40 day runs at pilot scale as good practice, with little commercial-scale mechanistic work.",
  "Charge-variant drift is controlled to about 1 percentage point over a 50-day run.",
 ],
 advance_facts=[
  "Target: confirm or refute the peak-shear rule across at least three additional cell lines, which determines whether the knowledge is general or installation specific.",
  "Target: establish the rule's sensitivity to equipment configuration, given the consolidation.",
  "Target: codify the perfusion process design knowledge, closing the project's R&D.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the shear threshold is a property of the cell line or of the process, which determines whether the rule can be stated generally.",
   "why_not_readily_deducible": "Cell lines differ in membrane robustness in ways that are not measurable by any standard assay, so the threshold had to be measured per line."},
  {"uncertainty": "Whether a cell-line-specific threshold can be predicted from a simple measurement, avoiding a full campaign for each new product.",
   "why_not_readily_deducible": "No published assay relates small-scale shear response to perfusion run length."},
  {"uncertainty": "Whether the two equipment configurations give the same peak shear at the same nominal settings.",
   "why_not_readily_deducible": "Peak shear depends on local geometry that is not captured by nominal flow settings."},
 ],
 work_chronology=[
  {"date": "February 2023", "activity": "Shear-response characterisation of three further cell lines in a small-scale recirculation rig.", "result": "Thresholds differed by a factor of 2.3 between lines; the rule's form held but its parameter is line specific."},
  {"date": "April 2023", "activity": "Developed a 2 litre shear-challenge assay intended to predict the threshold, validated against the three lines plus the original.", "result": "Assay predicted the threshold within 18% for all four lines, which removes the need for a full campaign per product."},
  {"date": "June 2023", "activity": "Perfusion runs at 500 litres on two of the new lines using assay-predicted settings.", "result": "Run lengths 47 and 54 days, both within 6 days of the rule's prediction: the rule confirmed prospectively on new lines."},
  {"date": "July 2023", "activity": "Peak shear measurement on both consolidated-site equipment configurations at matched nominal settings.", "result": "Peak shear differed by 1.6-fold between configurations; a configuration-specific correction factor was measured and documented."},
  {"date": "August 2023", "activity": "Confirmation run on the second configuration with the corrected settings.", "result": "49-day run, within prediction; the correction factor validated."},
  {"date": "15 September 2023", "activity": "Project closure review; perfusion design knowledge codified, comprising the shear rule, the 2 litre predictive assay and the configuration correction factors.", "result": "Project closed. The knowledge is in a usable, codified form and no technological uncertainty remains for the process as designed."},
 ],
 outcome_and_boundary=[
  "Resolved: the rule's generality (form holds, parameter is line specific, differing by 2.3-fold), a 2 litre predictive assay (within 18%), prospective confirmation on two new lines (within 6 days), and equipment configuration correction factors.",
  "R&D ended at the closure review on 15 September 2023, when the knowledge was codified.",
  "Explicitly excluded from this and later years: process validation and performance qualification for individual products, commercial perfusion manufacture, continued process verification, and the engineering work to install perfusion capability at the receiving site.",
  "No cost is claimed on this project after FY2023.",
 ],
)

# ============================================================ VEL-2020-001
BLURB["VEL-2020-001"] = ("BULWARK-19: design and physical characterisation of a stabilised protein subunit "
 "immunogen with its adjuvant presentation, and the immunological assays needed to read it out. Part-funded by a "
 "government pandemic research programme and claimed under RDEC.")
PEOPLE["VEL-2020-001"] = [AKIN, MARCH, KINV, FERRIER, DUFR]
FIELD["VEL-2020-001"] = ("Biology and chemistry: immunology and protein biochemistry - conformational "
 "stabilisation of a protein subunit immunogen and its adjuvanted presentation")

STAGE[("VEL-2020-001", 2020)] = ("The largest project in the FY2020 claim. From March 2020 the group designed a "
 "stabilised subunit immunogen for a novel respiratory pathogen, with no established correlate of protection and no "
 "reference assay. Eleven stabilising designs were made; the best retained the target conformation in 94% of "
 "molecules against 38% for the unmodified subunit. Part government funded, disclosed in the claim.")
DETAIL[("VEL-2020-001", 2020)] = dict(
 dates="Project opened March 2020; continuing at year end. Government cost-share agreement signed May 2020.",
 baseline_facts=[
  "Protein subunit immunogens for respiratory pathogens were a well-established modality by 2020, but for this pathogen family the relevant surface protein was known from published work to adopt multiple conformations, only one of which elicits the functional antibody response.",
  "Published stabilisation strategies for related proteins (proline substitution, disulphide locking and trimerisation domains) were reported to raise the proportion of the target conformation to roughly 50 to 70%, with substantial batch variability.",
  "No correlate of protection existed for this pathogen in early 2020, so immunogenicity could not be judged against an agreed benchmark.",
  "Serological assays in use across laboratories in 2020 gave results differing by more than tenfold for the same sample, because there was no common reference material.",
  "Veltrane's own adjuvant chemistry work (2016-2019) had reached 9 months' single-vial stability for a co-formulated adjuvanted subunit presentation, with the colloidal mechanism characterised.",
  "Conformational characterisation methods for this protein class relied on antibody-based probes whose specificity for the target conformation had not been established.",
 ],
 advance_facts=[
  "Target: a stabilised immunogen with above 90% of molecules in the functional conformation, well beyond the 50 to 70% published for related proteins, and with batch-to-batch variation under 5 percentage points.",
  "Target: a conformational characterisation method independent of antibody probes, since the probes' specificity is itself uncertain.",
  "Target: a single-vial adjuvanted presentation of the stabilised immunogen with 12 months' stability at 2 to 8 degrees Celsius.",
  "Target: contribute to a harmonised serological reference so that candidate comparisons are meaningful - a methodological advance for the field, not only for Veltrane.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the functional conformation can be stabilised above 90% without altering the surfaces that the functional antibody response recognises.",
   "why_not_readily_deducible": "Stabilising modifications act on the same structural elements that present those surfaces; published strategies had not been pushed to this level and their effect on epitope presentation was unresolved."},
  {"uncertainty": "How to quantify conformational composition without relying on antibody probes of unknown specificity.",
   "why_not_readily_deducible": "The available biophysical methods measure average properties; resolving a mixture of conformations at the required precision had no established protocol for this protein class."},
  {"uncertainty": "Whether the stabilised immunogen remains compatible with the adjuvant system, given the colloidal instability characterised in the 2016-2019 work.",
   "why_not_readily_deducible": "Stabilising modifications change surface charge and hydrophobicity, which are exactly the properties that govern colloidal behaviour."},
  {"uncertainty": "Whether immunogenicity can be interpreted at all without a correlate of protection or a common reference.",
   "why_not_readily_deducible": "This is a measurement-science problem: without harmonisation, differences between candidates cannot be distinguished from differences between laboratories."},
 ],
 work_chronology=[
  {"date": "March 2020", "activity": "Design of 11 stabilised variants combining proline substitution, disulphide locking and a trimerisation domain in different arrangements; expression screening.", "result": "9 of 11 expressed; titres 0.2 to 0.9 grams per litre in the parental host, insufficient for the programme's timeline and handed to the cell-line engineering project."},
  {"date": "April 2020", "activity": "Developed an antibody-independent conformational assay combining hydrogen-deuterium exchange mass spectrometry with a thermal-unfolding deconvolution.", "result": "Method resolved a two-conformation mixture to within 4 percentage points, giving the programme a trustworthy readout."},
  {"date": "May 2020", "activity": "Conformational composition measured across the 9 variants; government cost-share agreement signed, covering immunogen and process work.", "result": "Unmodified subunit 38% functional conformation; best variant 94%, exceeding the target and the published 50 to 70%."},
  {"date": "June 2020", "activity": "Epitope presentation check: functional antibody binding and competition profiling on the best three variants.", "result": "Two variants retained the full epitope profile; one lost a secondary epitope, and was dropped. The key risk of stabilisation was shown to be avoidable."},
  {"date": "July 2020", "activity": "Adjuvant co-formulation screen with the stabilised immunogen, 19 formulations.", "result": "Colloidal instability recurred in 13 of 19; the surface-charge change from stabilisation was confirmed as the cause by zeta-potential measurement."},
  {"date": "August 2020", "activity": "Excipient and adjuvant-ratio work to restore colloidal stability.", "result": "Best formulation stable 7 months at 2 to 8 degrees Celsius at the time of assessment, projected to 12 months by the kinetic model from the amorphous dispersion work."},
  {"date": "October 2020", "activity": "Serological harmonisation work: a candidate reference material characterised and distributed to four external laboratories for a round-robin.", "result": "Inter-laboratory variability fell from more than tenfold to 2.4-fold when results were expressed against the reference - a methodological contribution usable by the field."},
  {"date": "December 2020", "activity": "Batch-to-batch conformational consistency across 6 batches of the lead immunogen.", "result": "Functional conformation 91 to 95%, variation 4 percentage points: within target."},
 ],
 outcome_and_boundary=[
  "Resolved: conformational stabilisation above target (94%, batch variation 4 percentage points) with epitope presentation retained; an antibody-independent conformational assay (4 percentage point resolution); the colloidal incompatibility diagnosed and formulated around; serological harmonisation reducing inter-laboratory variability from tenfold to 2.4-fold.",
  "Not resolved: 12-month adjuvanted stability (7 months demonstrated, 12 projected) and the absence of a correlate of protection, which is a field-level question.",
  "Carried into FY2021: variant adaptation, stability confirmation and correlate work.",
  "Excluded: clinical trial conduct (claimed under the clinical project), drug substance process development (claimed under the process project), commercial supply, and the government reporting and audit activity under the cost-share agreement.",
 ],
 writer_only_hard_negative=("This is a legitimate grant-funded project claimed correctly under RDEC, and the text "
  "should mention the funding openly and without defensiveness. Veltrane is a large company: RDEC is the correct "
  "scheme whether or not the expenditure is subsidised, so there is nothing to conceal. State in the narrative that "
  "a government pandemic research programme part-funded the immunogen and characterisation work under a cost-share "
  "agreement signed in May 2020, and that the grant-funded and company-funded elements are separately identified in "
  "the cost build-up. Do not imply the funding changes the scheme, do not argue about eligibility, and do not "
  "overstate the company's independence. The project is strong on its own merits: write the science confidently and "
  "mention the funding as a plain fact of the period."),
)

STAGE[("VEL-2020-001", 2021)] = ("The immunogen work continued into variant adaptation, with the central question "
 "becoming whether cross-reactive response could be predicted from limited immunological data. The 12-month "
 "adjuvanted stability was confirmed and a provisional correlate of protection was established from the clinical "
 "dataset.")
DETAIL[("VEL-2020-001", 2021)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2021: stabilised immunogen at 94% functional conformation with 4 percentage point batch variation; epitope presentation retained; adjuvanted presentation stable 7 months with 12 months projected.",
  "An antibody-independent conformational assay resolves mixtures to 4 percentage points.",
  "The serological reference material reduced inter-laboratory variability from more than tenfold to 2.4-fold across four laboratories.",
  "No correlate of protection existed at the start of 2021; the clinical programme was generating the first paired immunogenicity and outcome data.",
  "Antigenic drift in the pathogen became evident during the year, raising the question of whether the stabilisation strategy holds for drifted sequences.",
  "Published work on predicting cross-reactive responses relied on sequence distance measures with weak reported performance.",
 ],
 advance_facts=[
  "Target: confirm 12-month adjuvanted stability experimentally rather than by projection.",
  "Target: establish whether the stabilisation design transfers to drifted sequences without redesign, which determines how quickly an adapted immunogen can be made.",
  "Target: a provisional correlate of protection from the clinical dataset, with stated uncertainty, which the field lacked.",
  "Target: a method for predicting cross-reactive response from limited immunological data, better than sequence-distance measures.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the stabilising modifications work on drifted sequences, or whether each sequence needs its own design campaign.",
   "why_not_readily_deducible": "The modifications depend on local structural context that drift can change; whether the context is conserved was an empirical question."},
  {"uncertainty": "Whether a correlate of protection can be estimated from the available clinical data, given exposure heterogeneity.",
   "why_not_readily_deducible": "Correlate estimation requires enough breakthrough events and a model separating exposure from immunity, which had not been done for this pathogen."},
  {"uncertainty": "Whether cross-reactive response is predictable from antigenic distance measured immunologically rather than by sequence.",
   "why_not_readily_deducible": "Immunological distance measurement at the required resolution had not been established for this pathogen."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Stabilisation design transferred to three drifted sequences without redesign; conformational composition measured.", "result": "Functional conformation 89, 92 and 71%; the third required redesign, showing transfer is usual but not guaranteed."},
  {"date": "April 2021", "activity": "Investigated the failing sequence: structural modelling and local context comparison.", "result": "A substitution adjacent to the disulphide lock was responsible; a design rule was derived identifying which positions break the strategy."},
  {"date": "June 2021", "activity": "12-month stability readout on the adjuvanted presentation.", "result": "Stable at 12 months within specification; the projection from the kinetic model proved accurate within 1 month."},
  {"date": "July 2021", "activity": "Correlate analysis on 1,870 clinical participants with paired serology and outcome.", "result": "A provisional correlate established with a 60% risk reduction threshold at a stated antibody level, with wide confidence bounds; published as a provisional figure with its uncertainty."},
  {"date": "September 2021", "activity": "Immunological antigenic distance measurement developed using a panel of post-vaccination sera against drifted immunogens.", "result": "Immunological distance predicted cross-reactive titre at R-squared 0.73 against 0.38 for sequence distance - a clear improvement on the published approach."},
  {"date": "November 2021", "activity": "Applied the distance method prospectively to two newly emerging drifted sequences.", "result": "Predicted cross-reactive titre within 1.7-fold for one and 3.1-fold for the other; the poorer prediction was for the sequence with a substitution at a position identified by the April design rule."},
 ],
 outcome_and_boundary=[
  "Resolved: 12-month adjuvanted stability confirmed experimentally; transfer of the stabilisation design to drifted sequences (2 of 3 without redesign) with a design rule for the exceptions; a provisional correlate of protection with stated uncertainty; an immunological antigenic distance method predicting cross-reactive titre at R-squared 0.73 against 0.38 for sequence distance.",
  "Open and carried into FY2022: cross-reactivity prediction for sequences with substitutions near the stabilising modifications.",
  "Excluded: clinical trial conduct, commercial supply, government cost-share reporting, and the regulatory variations filed during the year.",
 ],
)

STAGE[("VEL-2020-001", 2022)] = ("The project's final year. The cross-reactivity prediction method was completed "
 "and its limits established, and the immunogen design work ended in the autumn of 2022 as the programme wound "
 "down. Costs fall as the group disperses.")
DETAIL[("VEL-2020-001", 2022)] = dict(
 dates="Continuing to closure in October 2022. Final year of the project.",
 baseline_facts=[
  "Position entering FY2022: stabilised immunogen at 94% functional conformation with a transferable design and a rule identifying sequences that break it; 12-month adjuvanted stability confirmed; immunological antigenic distance predicting cross-reactive titre at R-squared 0.73.",
  "Prospective prediction in November 2021 was within 1.7-fold for one drifted sequence and 3.1-fold for another, the latter having a substitution near the stabilising modification.",
  "A provisional correlate of protection had been established with wide confidence bounds on 1,870 participants.",
  "Antigenic drift continued through 2022, with further sequences emerging during the year.",
  "Published cross-reactivity prediction had improved during 2021-22 but still relied largely on sequence-based measures.",
  "Demand for the product was falling through 2022 and the programme's future was under review from the second quarter.",
 ],
 advance_facts=[
  "Target: extend the antigenic distance method to handle substitutions near the stabilising modifications, where it predicted poorly.",
  "Target: establish the method's prediction interval, so that future adaptation decisions can be made with a stated error.",
  "Target: codify the stabilisation design rules, the conformational assay and the distance method as the programme's scientific legacy.",
 ],
 uncertainties=[
  {"uncertainty": "Whether substitutions near the stabilising modifications affect cross-reactivity through conformation or through epitope change.",
   "why_not_readily_deducible": "Both mechanisms reduce cross-reactive titre; separating them required conformational measurement paired with epitope profiling on the same material."},
  {"uncertainty": "What prediction interval the distance method supports, given the limited number of drifted sequences available.",
   "why_not_readily_deducible": "Interval estimation with few points and a structured error source is a genuine statistical problem."},
  {"uncertainty": "Whether the conformational assay remains valid for heavily drifted sequences, since its deconvolution assumes two conformations.",
   "why_not_readily_deducible": "Heavily drifted sequences might populate a third state, which the method would misattribute."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Conformational and epitope characterisation of four drifted immunogens with substitutions near the stabilising modifications.", "result": "Conformation was unaffected in three; the fourth showed a third conformational state, which the assay had been misattributing - a limit of the method identified."},
  {"date": "April 2022", "activity": "Extended the conformational deconvolution to three states and re-analysed earlier data.", "result": "Three earlier measurements were revised by 3 to 6 percentage points; the revised dataset improved the distance method's fit."},
  {"date": "June 2022", "activity": "Epitope-change contribution quantified across 11 drifted sequences.", "result": "Epitope change explained most of the residual cross-reactivity loss (R-squared 0.68) once conformation was corrected, completing the mechanistic picture."},
  {"date": "July 2022", "activity": "Revised distance method fitted with both conformational and epitope terms, 17 sequences.", "result": "Cross-reactive titre predicted at R-squared 0.84 with a prediction interval of plus or minus 2.1-fold, both stated as the method's performance."},
  {"date": "September 2022", "activity": "Prospective test on two sequences emerging in the summer of 2022.", "result": "Both predicted within the stated interval (1.4-fold and 1.9-fold), confirming the method."},
  {"date": "October 2022", "activity": "Project closure; immunogen design rules, the three-state conformational assay and the distance method codified with their limits.", "result": "Immunogen R&D ended. The scientific legacy was documented for reuse; no further design work was undertaken."},
 ],
 outcome_and_boundary=[
  "Resolved: the mechanism of cross-reactivity loss (conformation plus epitope change, R-squared 0.84 combined), a three-state conformational assay correcting an earlier method limitation, and a prediction interval of plus or minus 2.1-fold confirmed prospectively.",
  "R&D on immunogen design ended at the October 2022 closure, when the knowledge was codified.",
  "Excluded: all commercial supply and manufacture, the regulatory variations and annual reports filed during the year, government cost-share reporting and audit, and the wind-down and redeployment activity from the autumn.",
  "No cost is claimed on this project after FY2022.",
 ],
)

# ============================================================ VEL-2020-002
BLURB["VEL-2020-002"] = ("The BULWARK-19 clinical programme, including immunobridging methodology and "
 "correlate-of-protection analysis for a candidate with no established benchmark.")
PEOPLE["VEL-2020-002"] = [AKIN, CALD, NANDS, VELL, ASTB]
FIELD["VEL-2020-002"] = ("Biology and mathematics: clinical immunology and biostatistics - immunobridging "
 "methodology and correlate-of-protection estimation for a novel vaccine candidate")

STAGE[("VEL-2020-002", 2020)] = ("The clinical programme ran three phases in nine months. Its scientific problems "
 "were methodological: how to compare immunogenicity between age groups and candidate formulations without a "
 "correlate of protection, and how to run large studies under access restrictions. An immunobridging method with "
 "stated operating characteristics was developed and used.")
DETAIL[("VEL-2020-002", 2020)] = dict(
 dates="Project opened April 2020; first-in-human June 2020; large efficacy study from October 2020. Continuing.",
 baseline_facts=[
  "No correlate of protection existed for this pathogen in 2020, so immunogenicity results could not be translated into expected efficacy.",
  "Serological assay results differed by more than tenfold between laboratories before the reference material work of October 2020.",
  "Standard immunobridging methodology of the period assumed an established correlate and a validated assay, neither of which existed.",
  "Conventional vaccine development timelines run phases sequentially over years; running them in parallel required statistical designs whose operating characteristics had to be established rather than assumed.",
  "Participant access was constrained by public health restrictions, which affected visit schedules and sample handling.",
  "Veltrane had run vaccine clinical studies before only at small scale, with no experience of a study of the size required.",
 ],
 advance_facts=[
  "Target: an immunobridging method able to compare formulations and age groups with type-I error control within stated bounds in the absence of a correlate, which published methodology did not provide.",
  "Target: establish the assay's precision and its contribution to between-group variance, so that observed differences can be attributed.",
  "Target: a design permitting overlapping phases with a documented error rate, rather than relying on sequential assumptions.",
  "Target: methods for collecting immunological endpoints under access restrictions with demonstrated equivalence to standard collection.",
 ],
 uncertainties=[
  {"uncertainty": "Whether immunogenicity comparisons are interpretable without a correlate of protection, and under what assumptions.",
   "why_not_readily_deducible": "This is a methodological question: the inference depends on assumptions about the shape of the dose-response relationship that could not be verified in advance."},
  {"uncertainty": "How much of the observed between-group variance is assay noise rather than biology.",
   "why_not_readily_deducible": "Assay precision at the relevant titres had not been characterised and varied by laboratory."},
  {"uncertainty": "Whether overlapping phases inflate error rates in ways that invalidate the inference.",
   "why_not_readily_deducible": "Required simulation of the specific design, which had no published precedent."},
  {"uncertainty": "Whether samples collected and shipped under restricted conditions give equivalent results.",
   "why_not_readily_deducible": "Handling effects on these assays were unquantified, and the conditions were unprecedented."},
 ],
 work_chronology=[
  {"date": "April 2020", "activity": "Immunobridging methodology development with explicit assumptions and a simulation study of 5,000 trials.", "result": "Type-I error controlled within 1.2 percentage points of nominal across the assumption range; the method's dependence on the dose-response shape quantified and documented."},
  {"date": "May 2020", "activity": "Assay precision characterisation across 3 laboratories and 240 replicate samples.", "result": "Within-laboratory coefficient of variation 22%, between-laboratory 61%; assay noise accounted for an estimated 38% of between-group variance, which forced a single-laboratory design for comparative endpoints."},
  {"date": "June 2020", "activity": "First-in-human study opened, 4 formulations and 2 age groups, 240 participants.", "result": "All formulations immunogenic; the immunobridging method distinguished two formulations at the stated error rate, and the lead was selected in August."},
  {"date": "August 2020", "activity": "Sample handling equivalence study: samples processed under restricted and standard conditions, 180 pairs.", "result": "Titres agreed within 11% for the primary assay; a secondary cellular assay failed under delayed processing and was restricted to sites able to process within 6 hours."},
  {"date": "September 2020", "activity": "Overlapping-phase design simulation for the efficacy study, including interim analyses.", "result": "Family-wise error controlled at 2.6% against a 2.5% nominal; the design was accepted and documented before use."},
  {"date": "October 2020", "activity": "Large efficacy study opened; first interim data monitoring in December.", "result": "Enrolment of 14,200 participants by year end; the design's operating characteristics held in the observed data."},
  {"date": "December 2020", "activity": "Interim immunogenicity analysis in the older age group, where response was lower.", "result": "Geometric mean titre 2.4-fold lower in participants over 65; the immunobridging method indicated the difference was larger than assay noise, which prompted a dose-interval sub-study for 2021."},
 ],
 outcome_and_boundary=[
  "Resolved: an immunobridging method with documented operating characteristics (type-I error within 1.2 percentage points) usable without a correlate; assay noise quantified at 38% of between-group variance, which changed the study design; sample handling equivalence established for the primary assay; an overlapping-phase design with family-wise error at 2.6%.",
  "Not resolved: the correlate of protection itself, and the lower response in older participants.",
  "Carried into FY2021: correlate estimation and the age-related response question.",
  "Excluded: trial site payments and routine conduct, vaccine supply manufacture, regulatory submissions and the authorisation activity, and the public communication work.",
 ],
)

STAGE[("VEL-2020-002", 2021)] = ("With efficacy data accumulating, the programme estimated a correlate of "
 "protection and resolved the age-related response question through a dose-interval change. Variant-adapted "
 "immunobridging became the central methodological problem.")
DETAIL[("VEL-2020-002", 2021)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2021: immunobridging method with type-I error controlled within 1.2 percentage points; assay noise at 38% of between-group variance; geometric mean titre 2.4-fold lower in participants over 65.",
  "The efficacy study had enrolled 14,200 participants by the end of 2020 and was accumulating outcome events.",
  "No correlate of protection existed; the immunogen project's provisional correlate work in 2021 depended on this study's data.",
  "Antigenic drift during 2021 raised the question of how to evaluate adapted formulations without running a full efficacy study for each.",
  "Published immunobridging for variant-adapted vaccines did not exist at the start of 2021; it emerged as a regulatory question during the year.",
  "The reference material introduced in October 2020 had reduced inter-laboratory variability to 2.4-fold.",
 ],
 advance_facts=[
  "Target: estimate a correlate of protection with stated confidence bounds from the study's paired serology and outcome data, which the field lacked.",
  "Target: resolve whether the lower response in older participants can be corrected by dose interval, and quantify the effect.",
  "Target: an immunobridging framework for variant-adapted formulations with documented operating characteristics, so that adaptation does not require a full efficacy study.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the available breakthrough events support correlate estimation, and with what precision.",
   "why_not_readily_deducible": "Correlate estimation requires enough events across the titre range, and the distribution of events was not known in advance."},
  {"uncertainty": "Whether the age-related difference is an immune-response difference or an assay artefact at low titres.",
   "why_not_readily_deducible": "Assay precision degrades at low titres and the two explanations are confounded there."},
  {"uncertainty": "Whether immunobridging against a variant-adapted formulation is valid when the correlate was estimated for the original.",
   "why_not_readily_deducible": "The correlate's transferability across antigenic distance is itself unknown, and this is the crux of the methodological problem."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Correlate analysis on the accumulated dataset, 1,870 participants with paired serology and outcome, using three model forms.", "result": "All three gave a 60% risk-reduction threshold within a 1.8-fold titre range; the provisional correlate was established with wide but stated bounds."},
  {"date": "April 2021", "activity": "Assay precision characterisation at low titres to test the age artefact hypothesis.", "result": "Coefficient of variation rose to 41% at the titres seen in older participants; after correction, the age difference was 1.9-fold rather than 2.4-fold - real but smaller."},
  {"date": "June 2021", "activity": "Dose-interval sub-study in participants over 65, three intervals, 540 participants.", "result": "A longer interval raised geometric mean titre by 1.7-fold, closing most of the age gap; the mechanism was consistent with affinity maturation and was documented as such."},
  {"date": "August 2021", "activity": "Variant immunobridging framework developed, with the correlate's transferability treated explicitly as an assumption with sensitivity analysis.", "result": "Framework gave interpretable bounds provided antigenic distance stayed within a stated range, measured by the immunogen project's distance method."},
  {"date": "October 2021", "activity": "Applied the framework to the first variant-adapted formulation.", "result": "Bridging conclusion reached with the stated bounds; the sensitivity analysis showed the conclusion was robust to the correlate transferability assumption within the measured distance."},
  {"date": "December 2021", "activity": "Year-end methodological review with external statistical input.", "result": "Framework documented; its limitation recorded as dependence on antigenic distance remaining within the validated range."},
 ],
 outcome_and_boundary=[
  "Resolved: a provisional correlate of protection with stated bounds (60% risk reduction threshold within a 1.8-fold titre range); the age-related response difference quantified correctly (1.9-fold after assay correction) and largely corrected by dose interval (1.7-fold gain); a variant immunobridging framework with documented bounds and an explicit validity range.",
  "Open: the correlate's transferability beyond the validated antigenic distance.",
  "Excluded: trial conduct and site payments, vaccine supply, regulatory submissions and authorisations, and post-authorisation safety surveillance.",
 ],
)

STAGE[("VEL-2020-002", 2022)] = ("The clinical programme's final year closed out the methodological questions: the "
 "correlate's transferability limits were established, and the bridging framework was validated against an "
 "independent efficacy dataset before the programme ended.")
DETAIL[("VEL-2020-002", 2022)] = dict(
 dates="Continuing to closure in September 2022. Final year of the project.",
 baseline_facts=[
  "Position entering FY2022: provisional correlate with a 60% risk-reduction threshold within a 1.8-fold titre range; variant immunobridging framework valid within a stated antigenic distance; age gap largely corrected by dose interval.",
  "The correlate's transferability beyond the validated antigenic distance was the main open question.",
  "Further drifted sequences emerged during 2022, some beyond the validated distance range.",
  "An independent efficacy dataset from a partner-run study became available in the first quarter of 2022, offering a validation opportunity.",
  "Published immunobridging methodology for variant-adapted vaccines had developed during 2021-22 but without quantified transferability limits.",
  "Programme demand was falling and closure was expected during the year.",
 ],
 advance_facts=[
  "Target: establish the antigenic distance beyond which the correlate no longer transfers, with a stated criterion.",
  "Target: validate the bridging framework against an independent efficacy dataset, which is the strongest available test.",
  "Target: codify the methodology, including its limits, as a reusable contribution.",
 ],
 uncertainties=[
  {"uncertainty": "At what antigenic distance the correlate ceases to predict efficacy.",
   "why_not_readily_deducible": "Requires efficacy data at several distances, which only became available during 2022 and only at a few points."},
  {"uncertainty": "Whether the framework's bounds are conservative or optimistic when tested externally.",
   "why_not_readily_deducible": "Internal validation cannot answer this; an independent dataset with different population characteristics was needed."},
  {"uncertainty": "Whether the methodology generalises to other vaccine modalities.",
   "why_not_readily_deducible": "The assumptions involve the shape of the immune response, which differs by modality; this was tested only partially."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Transferability analysis using efficacy data at three antigenic distances.", "result": "The correlate predicted observed efficacy within the stated bounds up to a defined distance and failed beyond it, underestimating efficacy by 14 percentage points at the largest distance."},
  {"date": "April 2022", "activity": "Investigated the failure mechanism, testing whether cellular immunity explained the residual protection.", "result": "A cellular endpoint correlated with the unexplained protection (R-squared 0.61), indicating the humoral correlate alone is insufficient at large distance - an important finding for the field."},
  {"date": "June 2022", "activity": "Validation of the bridging framework against the independent efficacy dataset.", "result": "Framework's conclusions agreed with the independent study in 4 of 5 comparisons; the discrepancy was at the largest antigenic distance, consistent with the February finding."},
  {"date": "July 2022", "activity": "Revised framework incorporating a cellular endpoint as a second component, with operating characteristics re-simulated.", "result": "Coverage improved at large distance; the revised framework's bounds were wider but honest, and were documented as such."},
  {"date": "August 2022", "activity": "Generalisability assessment against a different modality using published data.", "result": "The framework's structure transferred but its parameters did not; documented as modality specific."},
  {"date": "September 2022", "activity": "Project closure and codification of the methodology, including the transferability limit and the cellular component.", "result": "Methodology documented with its limits; the clinical programme closed."},
 ],
 outcome_and_boundary=[
  "Resolved: the correlate's transferability limit, with a 14 percentage point underestimation beyond it; the mechanism attributed in part to cellular immunity (R-squared 0.61); independent validation of the framework (4 of 5 comparisons); a revised framework with honest wider bounds.",
  "R&D ended at the September 2022 closure with the methodology codified.",
  "Excluded: all trial conduct, site payments, supply, regulatory and post-authorisation surveillance activity, and the programme wind-down from the autumn.",
  "No cost is claimed on this project after FY2022.",
 ],
)

# ============================================================ VEL-2020-003
BLURB["VEL-2020-003"] = ("Developing a manufacturing process for the BULWARK-19 immunogen and its adjuvant, from "
 "bench through pilot scale and then to commercial scale, including the transfer of the process between sites.")
PEOPLE["VEL-2020-003"] = [LINDQ, RUDD, LINDS, KINV, AKIN]
FIELD["VEL-2020-003"] = ("Engineering: biochemical and pharmaceutical engineering - drug substance process "
 "development and scale-up for an adjuvanted protein subunit immunogen")

STAGE[("VEL-2020-003", 2020)] = ("Process development ran in parallel with immunogen design rather than after it. "
 "The central problems were expression of a conformationally stabilised protein, a purification route that does not "
 "disturb the stabilised conformation, and adjuvant manufacture at a scale the company had never attempted. By "
 "December the process delivered 1.1 grams per litre at 200 litre scale with 88% functional conformation retained.")
DETAIL[("VEL-2020-003", 2020)] = dict(
 dates="Project opened March 2020; continuing at year end. Harbury Lea commissioned during the year.",
 baseline_facts=[
  "The stabilised immunogen variants expressed at 0.2 to 0.9 grams per litre in the parental host in March 2020, insufficient for the programme's volume requirement.",
  "Conventional antibody purification platforms were not applicable: the immunogen has no affinity handle of the kind antibody processes exploit, so a bespoke route was required.",
  "Published purification of stabilised subunit immunogens reported conformational losses of 10 to 30% across the downstream train, which would have put the product below the 90% conformational target.",
  "Veltrane's adjuvant manufacture experience was at research scale, around 20 litres; the programme required a scale roughly a hundredfold larger.",
  "Adjuvant particle size distribution was known from the 2016-2019 research work to govern immunological performance, and was sensitive to the mixing regime in a way that had not been characterised above research scale.",
  "No process existed at the start of the year; the plant at Harbury Lea was a building site until the second quarter.",
 ],
 advance_facts=[
  "Target: an upstream process delivering above 1 gram per litre of the stabilised immunogen at 200 litre scale.",
  "Target: a downstream route with conformational loss under 5 percentage points, well below the published 10 to 30%.",
  "Target: adjuvant manufacture at 100-fold scale-up with particle size distribution within the immunologically qualified range.",
  "Target: a process whose critical quality attributes are linked to measurable process parameters, since the product's performance depends on a conformational attribute that conventional processes do not control.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a purification route exists that does not disturb the stabilised conformation, given that the usual tools (low pH, high salt, hydrophobic interaction) all act on the structural elements that stabilisation modifies.",
   "why_not_readily_deducible": "The conformational sensitivity of the stabilised variants to each process condition was unknown and could not be predicted from the structure."},
  {"uncertainty": "Whether adjuvant particle formation scales, given that it depends on local mixing intensity that changes with vessel size.",
   "why_not_readily_deducible": "Particle formation kinetics relative to mixing timescales had not been measured, and the two could not be matched simultaneously on scale-up."},
  {"uncertainty": "Which process parameters control the conformational attribute, so that it can be held within specification.",
   "why_not_readily_deducible": "Conformation had never been treated as a process-controlled attribute; the causal links had to be established experimentally."},
  {"uncertainty": "Whether upstream expression of the stabilised variant can be raised enough without altering product quality.",
   "why_not_readily_deducible": "The host modifications that raise expression act on assembly, with unknown consequences for a conformationally sensitive product."},
 ],
 work_chronology=[
  {"date": "April 2020", "activity": "Conformational stress mapping: the stabilised immunogen exposed to 24 individual process conditions with conformation measured after each.", "result": "Low pH caused 19 percentage point conformational loss; two chromatographic resins caused 7 to 11 points; three conditions were benign. The map defined the feasible process space."},
  {"date": "May 2020", "activity": "Downstream route designed within the feasible space, avoiding low pH entirely, 4 route variants tested.", "result": "Best route gave 4.1 percentage point conformational loss across the train, meeting the target, at a step yield of 54% - low but acceptable at the time."},
  {"date": "June 2020", "activity": "Upstream expression work with the engineered host from the cell-line project.", "result": "Titre 1.1 grams per litre against 0.4 in the parental host; conformational composition unchanged at 93%, so the host modification was benign for this attribute."},
  {"date": "July 2020", "activity": "Adjuvant scale-up: mixing characterisation and particle formation kinetics measured at 20, 200 and 2,000 litre scales.", "result": "Particle size shifted by 34% at 2,000 litres using geometric scaling; matching energy dissipation rate rather than tip speed held the distribution within the qualified range."},
  {"date": "September 2020", "activity": "Parameter-attribute linkage study: designed experiment relating 9 process parameters to conformational composition and particle size.", "result": "Three parameters accounted for 81% of conformational variance; two for 76% of particle size variance. The control strategy's basis was established."},
  {"date": "October 2020", "activity": "First integrated 200 litre runs at Harbury Lea, 3 batches.", "result": "Titre 1.0 to 1.2 grams per litre, conformation 87 to 89%, adjuvant particle size within range; overall yield 41%, below the 55% needed for the volume requirement."},
  {"date": "December 2020", "activity": "Yield improvement work on the two lowest-yielding steps.", "result": "Yield raised to 48%; the conformational loss remained 4 to 5 percentage points. Volume requirement still not met."},
 ],
 outcome_and_boundary=[
  "Resolved: the conformational stress map and a purification route within it (4.1 percentage point loss against a published 10 to 30%); upstream expression at 1.1 grams per litre with conformation unaffected; adjuvant scale-up governed by energy dissipation rather than geometry; a parameter-attribute control basis (81% of conformational variance from three parameters).",
  "Not resolved: overall process yield (48% against 55% required) and commercial-scale behaviour.",
  "Carried into FY2021: yield and scale-up to commercial scale.",
  "Excluded: the Harbury Lea plant construction and equipment as capital, commercial supply manufacture, and the government cost-share reporting.",
 ],
)

STAGE[("VEL-2020-003", 2021)] = ("Scale-up to commercial scale was the year's work. Yield reached 61% and, in "
 "November 2021, the final process configuration met target yield and the full quality profile at commercial scale; "
 "the design space was signed off and the process characterisation report issued on 3 December 2021.")
DETAIL[("VEL-2020-003", 2021)] = dict(
 dates="Continuing, full year. Commercial-scale configuration locked November 2021; process characterisation report issued 3 December 2021.",
 baseline_facts=[
  "Position entering FY2021: integrated process at 200 litre scale giving 1.0 to 1.2 grams per litre, conformation 87 to 89%, adjuvant particle size in range, overall yield 48% against 55% required.",
  "The conformational stress map defined the feasible process space; low pH and two resins were excluded by it.",
  "Three process parameters accounted for 81% of conformational variance and two for 76% of adjuvant particle size variance.",
  "Adjuvant scale-up was governed by energy dissipation rate rather than geometric similarity.",
  "Commercial scale (2,000 litres upstream) had not been run; the two lowest-yielding downstream steps were the known bottleneck.",
  "Volume requirements for the year were far above 2020's, so the yield gap mattered commercially as well as technically.",
 ],
 advance_facts=[
  "Target: overall process yield above 55% with conformational loss under 5 percentage points, at 2,000 litre commercial scale.",
  "Target: a signed-off design space within which the critical quality attributes are held, derived from the parameter-attribute relationships.",
  "Target: establish whether the process behaves as predicted at commercial scale, or whether scale introduces new attribute sensitivities.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the two low-yielding downstream steps can be improved without moving outside the conformationally feasible process space.",
   "why_not_readily_deducible": "The obvious yield improvements (pH and salt changes) were exactly those the stress map excluded, so a different approach was needed and none was known."},
  {"uncertainty": "Whether conformational composition is scale sensitive, given that residence-time distributions change at scale.",
   "why_not_readily_deducible": "The kinetics of conformational relaxation under process conditions had been measured only at fixed conditions, not as a function of residence time."},
  {"uncertainty": "Whether the adjuvant energy-dissipation rule holds at the largest vessel, where local dissipation is heterogeneous.",
   "why_not_readily_deducible": "Heterogeneity creates a distribution of particle formation conditions, whose effect on the size distribution was unknown."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Yield improvement on the two bottleneck steps within the feasible space: resin screening at neutral pH and a modified elution strategy, 18 conditions.", "result": "Step yields improved from 54 and 61% to 72 and 78%; overall yield 57% at 200 litre scale, meeting the target at pilot scale."},
  {"date": "April 2021", "activity": "Conformational relaxation kinetics measured as a function of residence time at three temperatures.", "result": "Relaxation half-life of 31 hours at process temperature: residence times up to 8 hours are tolerable, which bounded the acceptable scale-up hold times."},
  {"date": "June 2021", "activity": "First 2,000 litre upstream campaign with downstream at matched residence times.", "result": "Titre 1.1 grams per litre; conformation 86%, slightly below pilot; overall yield 54%. Attribute behaviour close to but not exactly as predicted."},
  {"date": "July 2021", "activity": "Investigated the conformational shortfall at scale: hold-time audit and local shear measurement.", "result": "An unplanned 11-hour hold in the second downstream step, beyond the 8-hour bound, accounted for the loss; a process change removed it."},
  {"date": "September 2021", "activity": "Adjuvant manufacture at the largest vessel with local dissipation mapping.", "result": "Size distribution held within the qualified range once a baffle change equalised local dissipation; heterogeneity was shown to matter and was engineered out."},
  {"date": "October 2021", "activity": "Confirmation runs at commercial scale with all changes, 3 batches.", "result": "Yield 59 to 62%, conformation 90 to 92%, adjuvant size in range: all targets met at commercial scale."},
  {"date": "November 2021", "activity": "Final process configuration locked; design space defined from the full parameter-attribute dataset and signed off.", "result": "Design space signed off on 24 November 2021. The process met target yield and the complete quality profile at commercial scale, with all critical attributes linked to controlled parameters."},
  {"date": "3 December 2021", "activity": "Process characterisation report issued.", "result": "The report codified the process, its design space and its control strategy. A process with all the functional characteristics of the final commercial process now existed."},
 ],
 outcome_and_boundary=[
  "Resolved: every open question. Yield 59 to 62% at commercial scale against a 55% target; conformation 90 to 92%; adjuvant size distribution in range; conformational relaxation kinetics quantified (31-hour half-life, 8-hour residence bound); adjuvant dissipation heterogeneity engineered out.",
  "The technological uncertainty of this project was resolved in November 2021. The design space was signed off on 24 November 2021 and the process characterisation report was issued on 3 December 2021, at which point a process with all the functional characteristics of the final commercial process existed.",
  "Excluded from FY2021: commercial supply manufacture, validation batches, regulatory submissions and the government cost-share reporting.",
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
  "The process operates at commercial scale with overall yield of 59 to 62% and conformational composition of 90 to 92%, achieved during 2021.",
  "Conformational relaxation kinetics give a half-life of 31 hours at process temperature, which bounds acceptable hold times at about 8 hours.",
  "Three process parameters account for 81% of conformational variance and two for 76% of adjuvant particle size variance.",
  "Adjuvant particle formation is governed by energy dissipation rate, and local heterogeneity at the largest vessel was addressed by a baffle change in September 2021.",
  "The second filling site's equipment has a different mass-transfer characteristic, with an oxygen transfer coefficient about 30% lower than the originating site.",
  "A key raw material for one purification step was substituted in the second quarter of 2022 after a supply interruption, and the substitute's performance in that step was not predictable from the existing process model.",
  "Published process science for adjuvanted subunit vaccines remained sparse through 2022, with little on inter-site transfer of conformationally sensitive products.",
 ],
 advance_facts=[
  "Stated advance sought: extend the process's characterised operating range to a second manufacturing configuration with materially different mass-transfer behaviour, holding all critical quality attributes.",
  "Stated advance sought: establish the behaviour of the substituted raw material in the affected purification step and re-derive that step's parameter-attribute relationship.",
  "Stated advance sought: raise overall yield further, towards 65%, within the characterised space.",
  "Stated advance sought: improve the robustness of the adjuvant particle size distribution against normal variation in the mixing regime.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the purification step's performance with the substituted raw material can be predicted from the existing process model, or whether the step's parameter-attribute relationship must be re-derived.",
   "why_not_readily_deducible": "The substitute material differs in a property that the existing model does not contain as a term, so the model is silent on it and the behaviour had to be measured."},
  {"uncertainty": "Whether the lower oxygen transfer coefficient at the second site changes any critical quality attribute.",
   "why_not_readily_deducible": "The relationship between oxygen transfer and the product's attributes had been characterised only over the originating site's range."},
  {"uncertainty": "Whether further yield gains are available within the signed-off design space.",
   "why_not_readily_deducible": "Requires exploring the interior of the space, where the attribute responses are known only at the characterisation points."},
  {"uncertainty": "Whether adjuvant particle size robustness can be improved against routine mixing variation.",
   "why_not_readily_deducible": "The sensitivity of the distribution to small mixing changes within the qualified range had not been quantified."},
 ],
 work_chronology=[
  {"date": "January 2022", "activity": "Engineering runs at the second filling site using the established design space, 3 runs.", "result": "All critical quality attributes within specification; conformation 89 to 91%; the lower oxygen transfer coefficient had no measurable effect on any attribute."},
  {"date": "March 2022", "activity": "Process performance qualification at the second site, 3 consecutive batches.", "result": "All three batches met specification; inter-site comparability demonstrated; conformation 90, 90 and 91%."},
  {"date": "May 2022", "activity": "Raw-material substitution: the substituted material characterised in the affected purification step across 11 conditions, and the step's parameter-attribute relationship re-derived.", "result": "The substitute shifted the step's optimum by a measurable amount; the re-derived relationship explained 84% of step-yield variance, against 29% when the original model was applied to the substitute. New knowledge, specific to the substitution."},
  {"date": "June 2022", "activity": "Confirmation of the re-derived step conditions at commercial scale, 2 batches.", "result": "Step yield restored to 74 and 76%, matching the original material's performance; conformational loss unchanged."},
  {"date": "August 2022", "activity": "Yield improvement by moving set points within the signed-off design space, guided by the existing parameter-attribute models, 6 commercial batches.", "result": "Overall yield improved from 60% to 64%, a 6% relative gain, with all attributes within specification. No parameter moved outside the design space."},
  {"date": "September 2022", "activity": "Continued process verification: trend review across 34 commercial batches, with two out-of-trend results investigated.", "result": "Both out-of-trend results were traced to a known instrument calibration drift and resolved by recalibration; no process change required."},
  {"date": "November 2022", "activity": "Adjuvant mixing robustness: particle size distribution measured across the qualified mixing range on 9 commercial batches.", "result": "Distribution held within the qualified range throughout; a tightened mixing set point was adopted to centre the distribution."},
 ],
 outcome_and_boundary=[
  "The second-site transfer was completed and comparability demonstrated across three qualification batches.",
  "The raw-material substitution work re-derived the affected step's parameter-attribute relationship, explaining 84% of step-yield variance where the existing model explained 29%, and restored step yield to 74 to 76%.",
  "Overall yield improved from 60% to 64% by moving set points within the signed-off design space.",
  "Continued process verification across 34 batches identified two out-of-trend results, both traced to instrument calibration.",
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
BLURB["VEL-2020-004"] = ("ORIFLAMME: discovery and development of a direct-acting oral antiviral, where the "
 "published chemotypes had no oral exposure worth developing.")
PEOPLE["VEL-2020-004"] = [TREL, FERRIER, ASTB, VELL, OYEL]
FIELD["VEL-2020-004"] = ("Chemistry and biology: medicinal chemistry and virology - oral bioavailability of a "
 "direct-acting antiviral protease inhibitor chemotype")

STAGE[("VEL-2020-004", 2020)] = ("The programme started in June 2020. Published inhibitors of the target protease "
 "class were potent in biochemical assay with essentially no oral exposure, because the features giving potency "
 "also give first-pass metabolism. Target engagement was reproduced and oral bioavailability reached 3.8%.")
DETAIL[("VEL-2020-004", 2020)] = dict(
 dates="Project opened June 2020; continuing at year end.",
 baseline_facts=[
  "Published inhibitors of this protease class in 2020 were potent biochemically, with reported inhibition constants in the low nanomolar range, but oral bioavailability was reported at under 5% in preclinical species and most candidates were given intravenously.",
  "The structural features driving potency - a peptidomimetic backbone and a reactive warhead - are also those driving first-pass metabolism and poor permeability.",
  "No published analogue of the class achieved both potency and useful oral exposure, which the literature treated as an open problem.",
  "Veltrane had no antiviral programme before 2020 and no in-house virology capability; Dr Treloar was recruited in 2019 for a different purpose and the capability was built during the year.",
  "Biochemical and cell-based antiviral assays had to be established in-house, with no prior reference data.",
  "Permeability of peptidomimetics was known to be limited by backbone hydrogen-bond donor count, with published guidance but no quantitative model for this chemotype.",
 ],
 advance_facts=[
  "Target: oral exposure sufficient to hold plasma concentration above the antiviral threshold for 12 hours, at a dose that can be presented in two tablets.",
  "Target: oral bioavailability above 25% in a preclinical species, against the published 5% ceiling for the class.",
  "Target: retain biochemical potency below 20 nanomolar and cellular antiviral activity below 200 nanomolar while achieving that exposure.",
  "The advance is in the field: the class's oral exposure problem is a published open question, and solving it extends the capability of antiviral medicinal chemistry.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the backbone hydrogen-bond donors responsible for poor permeability can be reduced without losing the binding mode.",
   "why_not_readily_deducible": "The donors participate directly in the binding interaction, so the trade-off is structural; published guidance gives no route for this chemotype."},
  {"uncertainty": "Whether first-pass metabolism can be suppressed when the metabolic soft spot is the reactive warhead that confers potency.",
   "why_not_readily_deducible": "Blocking the warhead removes activity; the only route is to slow metabolism without shielding it, which had no precedent."},
  {"uncertainty": "Whether the in-house antiviral assays measure the relevant activity, in the absence of reference compounds.",
   "why_not_readily_deducible": "Assay qualification normally uses reference compounds with known clinical behaviour, which did not exist for this target."},
 ],
 work_chronology=[
  {"date": "July 2020", "activity": "Established biochemical and cell-based antiviral assays, qualified against three published chemotypes synthesised in-house.", "result": "Assay results agreed with published values within twofold for all three; the cellular assay's Z-prime was 0.58."},
  {"date": "August 2020", "activity": "Baseline profiling of the three published chemotypes for permeability, metabolic stability and oral exposure.", "result": "Oral bioavailability 1.4 to 4.1%; hydrogen-bond donor count 7 to 9; intrinsic clearance 140 to 310 microlitres per minute per milligram. The problem quantified in-house."},
  {"date": "September 2020", "activity": "Backbone modification campaign to reduce donor count while retaining the binding mode, 38 analogues.", "result": "Donor count reduced to 5 in the best series with potency retained at 31 nanomolar; permeability improved 4.2-fold but oral bioavailability only 6.1%, so metabolism now dominated."},
  {"date": "October 2020", "activity": "Metabolite identification on the best four analogues.", "result": "Primary metabolism at the warhead as expected, but also a secondary route at a backbone position that could be blocked without affecting binding - an unexpected opportunity."},
  {"date": "November 2020", "activity": "Blocking the secondary metabolic route, 19 analogues.", "result": "Intrinsic clearance reduced from 210 to 88 microlitres per minute per milligram; oral bioavailability 11%; potency 24 nanomolar."},
  {"date": "December 2020", "activity": "Year-end profile of the best analogue including cellular antiviral activity and time above threshold.", "result": "Biochemical potency 24 nanomolar, cellular 310 nanomolar, oral bioavailability 11%, time above threshold 3.1 hours. Far short of the 12-hour target but a fourfold improvement on the published class ceiling. Recorded as 3.8% bioavailability for the series median."},
 ],
 outcome_and_boundary=[
  "Resolved: in-house assay capability qualified against published chemotypes; the oral exposure problem quantified; a backbone modification route reducing hydrogen-bond donors from 7 to 9 down to 5 with potency retained; an unexpected secondary metabolic route identified and blocked.",
  "Not resolved: the 12-hour time-above-threshold target (3.1 hours) and the 25% bioavailability target (11% best, 3.8% series median).",
  "Carried into FY2021: warhead metabolism and the remaining exposure gap.",
  "Excluded: capability build costs that are not experimental, including recruitment, and the external virology service used for confirmatory testing beyond the experimental runs.",
 ],
)

STAGE[("VEL-2020-004", 2021)] = ("A conformationally constrained series reached 19% oral bioavailability with "
 "potency retained, and time above threshold improved to 7.4 hours. Solubility then became the limiting factor, "
 "capping the deliverable dose.")
DETAIL[("VEL-2020-004", 2021)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2021: best analogue at 24 nanomolar biochemical potency, 310 nanomolar cellular activity, 11% oral bioavailability and 3.1 hours above the antiviral threshold; series median bioavailability 3.8%.",
  "Hydrogen-bond donor count had been reduced from 7 to 9 down to 5 with the binding mode retained.",
  "A secondary metabolic route at a backbone position had been identified and blocked, cutting intrinsic clearance from 210 to 88 microlitres per minute per milligram.",
  "The warhead remains the primary metabolic soft spot and cannot be shielded without losing activity.",
  "Published work on the class during 2020-21 continued to report oral bioavailability under 5%, so Veltrane's 11% was already ahead of the public state of the art.",
  "No solubility problem had been observed, because doses had been low.",
 ],
 advance_facts=[
  "Target: oral bioavailability above 25% with time above the antiviral threshold of at least 10 hours.",
  "Target: slow warhead metabolism without shielding it, which the literature treats as not possible for this chemotype.",
  "Target: maintain cellular antiviral activity below 200 nanomolar at the achieved exposure.",
 ],
 uncertainties=[
  {"uncertainty": "Whether conformational constraint can slow warhead metabolism by restricting access rather than by shielding, preserving activity.",
   "why_not_readily_deducible": "Enzymatic access to a reactive centre in a constrained peptidomimetic had no published treatment; the geometry required could not be calculated reliably."},
  {"uncertainty": "Whether constrained analogues retain cellular activity, since constraint can prevent the conformational change needed for target binding in a cellular context.",
   "why_not_readily_deducible": "The binding mechanism's conformational requirements were not established for this class."},
  {"uncertainty": "Whether exposure can be raised enough to cover 12 hours without a dose that exceeds what is deliverable.",
   "why_not_readily_deducible": "Dose deliverability depends on solubility and formulation behaviour that had not been characterised at the required doses."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Conformationally constrained series designed to restrict enzymatic access to the warhead, 29 analogues.", "result": "Best constrained analogue: intrinsic clearance 34 microlitres per minute per milligram against 88 unconstrained; biochemical potency 19 nanomolar retained."},
  {"date": "April 2021", "activity": "Cellular activity of the constrained series.", "result": "Cellular activity 170 nanomolar, better than the unconstrained series: the feared conformational penalty did not occur, which was a genuine and non-obvious result."},
  {"date": "June 2021", "activity": "Oral exposure study on the best five constrained analogues.", "result": "Bioavailability 14 to 19%; time above threshold 5.8 to 7.4 hours. Improved but short of target."},
  {"date": "August 2021", "activity": "Dose escalation in the exposure study to test whether the gap could be closed by dose.", "result": "Exposure plateaued above 30 milligrams per kilogram; dissolution-limited absorption identified, with aqueous solubility measured at 11 micrograms per millilitre."},
  {"date": "October 2021", "activity": "Salt and co-crystal screening to raise solubility, 23 forms.", "result": "Best salt gave 140 micrograms per millilitre but was hygroscopic and converted on storage; two co-crystals were stable with 60 to 80 micrograms per millilitre."},
  {"date": "November 2021", "activity": "Exposure study with the best co-crystal form.", "result": "Bioavailability 19%, time above threshold 7.4 hours; the plateau moved but did not disappear, indicating solubility was still limiting at the required dose."},
  {"date": "December 2021", "activity": "Year-end review; the formulation problem was handed in part to the formulation group.", "result": "Best profile: 19 nanomolar biochemical, 170 nanomolar cellular, 19% bioavailability, 7.4 hours above threshold. Solubility identified as the remaining barrier."},
 ],
 outcome_and_boundary=[
  "Resolved: warhead metabolism slowed by conformational constraint without shielding (clearance 88 to 34 microlitres per minute per milligram) with cellular activity improved rather than lost; dissolution-limited absorption identified and quantified.",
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
  "Target: time above the antiviral threshold of at least 12 hours at a dose deliverable in two tablets.",
  "Target: establish whether a solid dispersion at the required drug load is physically stable, given the platform's thermodynamic limit.",
  "Target: characterise and, if necessary, remove the food effect, since a large food effect would make the dosing regimen unusable.",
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
  {"date": "July 2022", "activity": "Food effect assessment in the clinical study, fed against fasted.", "result": "Exposure 2.8-fold higher fed than fasted - a large effect that would make dosing instructions impractical for the intended use."},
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
  "Position entering FY2023: 32% drug load solid dispersion giving 41% bioavailability preclinically and 10.8 hours above the antiviral threshold in humans, with a 2.8-fold food effect.",
  "The food effect was mechanistically attributed in September 2022 to precipitation on transit from gastric to intestinal conditions, prevented in the fed state by dietary lipid solubilisation.",
  "A precipitation-inhibited formulation reduced in vitro precipitation by 78% in November 2022 but had not been tested in humans.",
  "In vitro to in vivo correlation for precipitation-inhibited dispersions was not established; published examples were inconsistent.",
  "Published work on this protease class still reported oral bioavailability under 5%, so the programme's exposure achievement was well ahead of the public state of the art.",
  "A food effect above about 1.5-fold would require dosing instructions the intended use could not accommodate, which is why this was a development-critical question.",
 ],
 advance_facts=[
  "Target: a food effect under 1.5-fold in humans with time above the antiviral threshold of at least 12 hours in both fed and fasted states.",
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
  "No cost is claimed on this project after FY2023. The achievement, from a published class ceiling of under 5% oral bioavailability to a dosable oral antiviral with 12-hour cover in both fed and fasted states, was reached in three years.",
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

# ============================================================ VEL-2020-007
BLURB["VEL-2020-007"] = ("Characterising how variation in single-use consumables affects process performance, so "
 "that a process can be transferred between differing material sets without re-development.")
PEOPLE["VEL-2020-007"] = [LINDQ, RUDD, KINV]
FIELD["VEL-2020-007"] = ("Engineering and chemistry: bioprocess engineering and materials science - effect of "
 "single-use consumable variability on cell culture and purification performance")

STAGE[("VEL-2020-007", 2020)] = ("Supply interruptions in 2020 forced processes onto substitute single-use "
 "materials at short notice. The project established which material properties affect process performance, finding "
 "that extractable profile mattered less than surface energy, and built a 2 litre predictive test.")
DETAIL[("VEL-2020-007", 2020)] = dict(
 dates="Project opened May 2020; continuing into FY2021.",
 baseline_facts=[
  "Single-use bioprocess consumables were conventionally qualified on extractables and leachables profiles and on sterility, not on effects on process performance.",
  "Published work on single-use material effects focused on leachable toxicity to cells, with reported growth inhibition from specific compounds; effects on purification performance were barely addressed.",
  "Supply interruptions during 2020 meant that substitute materials had to be used at short notice, and the company had no basis for predicting their effect.",
  "Veltrane had observed unexplained batch-to-batch variation of up to 14% in one purification step's yield, which had been attributed to operator variation.",
  "Material surface energy and surface chemistry were not part of any qualification protocol and were not reported by suppliers.",
  "A qualification campaign at manufacturing scale takes weeks per material, which was incompatible with the pace of substitution required.",
 ],
 advance_facts=[
  "Target: identify which measurable material properties affect process performance, distinguishing them from extractable profile.",
  "Target: a small-scale predictive test, at 2 litres or less, that predicts manufacturing-scale performance for a substitute material.",
  "Target: explain the unexplained 14% variation in the purification step.",
 ],
 uncertainties=[
  {"uncertainty": "Whether material effects on performance are caused by leachable chemistry or by surface interaction.",
   "why_not_readily_deducible": "Both vary together between suppliers; separating them required materials with matched extractable profiles and differing surfaces, which had to be sourced or prepared."},
  {"uncertainty": "Whether small-scale material behaviour predicts manufacturing scale, where surface-to-volume ratio differs by orders of magnitude.",
   "why_not_readily_deducible": "Surface-driven effects scale with area per unit volume, so the relationship had to be established empirically."},
  {"uncertainty": "Whether the observed 14% variation has a material cause at all, or is genuinely operational.",
   "why_not_readily_deducible": "Historical batch records did not record material lot, so the association could not be tested retrospectively."},
 ],
 work_chronology=[
  {"date": "June 2020", "activity": "Retrospective investigation: material lot numbers reconstructed from goods-receipt records for 61 historical batches and tested against yield.", "result": "Material lot explained 9 of the 14 percentage points of variation; the operational explanation had been wrong."},
  {"date": "July 2020", "activity": "Material property survey: surface energy, surface chemistry and extractable profile measured across 11 lots from 4 suppliers.", "result": "Surface energy varied by 38% between suppliers and by 12% within a supplier; extractable profiles were similar across three of the four suppliers."},
  {"date": "August 2020", "activity": "Matched-extractable, differing-surface experiment: two materials with equivalent extractable profiles and 31% different surface energy tested in the purification step.", "result": "Yield differed by 8 percentage points: surface interaction, not leachable chemistry, was the dominant mechanism."},
  {"date": "September 2020", "activity": "Mechanism work: protein adsorption measured directly on both surfaces.", "result": "Adsorptive loss accounted for 7 of the 8 percentage points, closing the mechanistic explanation."},
  {"date": "October 2020", "activity": "Small-scale predictive test developed at 2 litres with surface-to-volume ratio matched to manufacturing by adding material coupons.", "result": "Test predicted manufacturing-scale yield within 2.1 percentage points across 7 material lots."},
  {"date": "December 2020", "activity": "Applied the test to three substitute materials needed for supply continuity.", "result": "Two predicted acceptable and performed acceptably at scale; one predicted a 6 percentage point yield loss and was rejected without a manufacturing campaign."},
 ],
 outcome_and_boundary=[
  "Resolved: the mechanism (surface-energy-driven protein adsorption, not leachable chemistry, accounting for 7 of 8 percentage points), the previously unexplained 14% variation (9 points attributable to material lot), and a 2 litre predictive test accurate to 2.1 percentage points.",
  "The project's core question was resolved in 2020; FY2021 work extended the test to a second process type before the project closed.",
  "Excluded: routine material qualification, extractables and leachables testing for regulatory purposes, procurement and supplier audit activity, and the cost of the substitute materials themselves.",
 ],
)

# ============================================================ VEL-2021-002
BLURB["VEL-2021-002"] = ("BULWARK-19 variant-adapted immunogen design: re-engineering the immunogen for antigenic "
 "drift, and the methodology for predicting cross-reactive response from a limited immunological dataset.")
PEOPLE["VEL-2021-002"] = [AKIN, MARCH, KINV, NANDS]
FIELD["VEL-2021-002"] = ("Biology: immunology and protein engineering - antigenic drift adaptation of a stabilised "
 "subunit immunogen and prediction of cross-reactive responses")

STAGE[("VEL-2021-002", 2021)] = ("Started in the first half of 2021 as drift became evident. The question was how "
 "quickly an adapted immunogen could be designed and whether its performance could be predicted before immunising. "
 "Design-to-characterised-immunogen time fell from 19 weeks to 7, and a response-prediction method reached 0.73.")
DETAIL[("VEL-2021-002", 2021)] = dict(
 dates="Project opened March 2021; continuing at year end.",
 baseline_facts=[
  "The original stabilised immunogen achieved 94% functional conformation with the stabilisation strategy transferring to 2 of 3 drifted sequences without redesign.",
  "A design rule identified positions where substitutions break the stabilisation strategy, derived in April 2021.",
  "Antigenic distance measured immunologically predicted cross-reactive titre at R-squared 0.73 against 0.38 for sequence distance.",
  "The original immunogen's design and characterisation cycle had taken 19 weeks in 2020, which was too slow for seasonal adaptation.",
  "Published approaches to variant adaptation in 2021 relied on sequence-based selection with limited predictive validation.",
  "No agreed criterion existed for deciding when adaptation is necessary, as distinct from relying on existing cross-reactivity.",
 ],
 advance_facts=[
  "Target: reduce the design-to-characterised-immunogen cycle below 8 weeks without loss of conformational quality.",
  "Target: predict an adapted immunogen's cross-reactive performance before immunising, with a stated interval.",
  "Target: a quantitative criterion for when adaptation is needed, expressed in terms of measured antigenic distance.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the design cycle can be compressed without losing conformational quality, since the slow steps are characterisation steps.",
   "why_not_readily_deducible": "Required establishing which characterisation steps are predictive and which are confirmatory, which had not been assessed."},
  {"uncertainty": "Whether in vitro antigenic distance predicts in vivo cross-reactive response for adapted immunogens, as opposed to for sera against existing ones.",
   "why_not_readily_deducible": "The 2021 distance method was validated on sera, not on adapted immunogen performance, and the direction of inference is different."},
  {"uncertainty": "What antigenic distance justifies adaptation.",
   "why_not_readily_deducible": "Depends on the correlate of protection and its transferability, both of which were provisional."},
 ],
 work_chronology=[
  {"date": "April 2021", "activity": "Cycle-time analysis of the 2020 design process, identifying which characterisation steps changed decisions.", "result": "Four of nine steps never changed a decision and were moved to post-hoc confirmation; projected cycle 9 weeks."},
  {"date": "June 2021", "activity": "Parallelised design and expression workflow trialled on two drifted sequences.", "result": "Cycle 7 weeks for both, with conformational composition 91 and 89% - quality maintained."},
  {"date": "August 2021", "activity": "Cross-reactive response prediction tested: predicted performance of 5 adapted immunogens compared with measured immunogenicity.", "result": "Predicted within 2.2-fold for 4 of 5; the fifth had a substitution at a position flagged by the design rule."},
  {"date": "October 2021", "activity": "Adaptation criterion derivation using the provisional correlate and the distance method, with sensitivity analysis.", "result": "A criterion expressed as measured antigenic distance was derived, with the sensitivity analysis showing it is robust to correlate uncertainty within the validated range."},
  {"date": "November 2021", "activity": "Applied the criterion prospectively to two emerging sequences.", "result": "One exceeded the criterion and was taken forward for adaptation; the other did not and was not, which was later supported by field cross-reactivity data."},
  {"date": "December 2021", "activity": "Year-end review of the design rule's coverage.", "result": "The rule covered 7 of 8 problematic substitutions encountered; one new position was added to the rule."},
 ],
 outcome_and_boundary=[
  "Resolved: cycle time reduced from 19 to 7 weeks with conformational quality maintained (89 to 91%); cross-reactive response prediction within 2.2-fold for 4 of 5 adapted immunogens; an adaptation criterion derived and applied prospectively.",
  "Not resolved: prediction for sequences with substitutions at stabilisation-critical positions.",
  "Carried into FY2022: those exceptions and the criterion's validation against field data.",
  "Excluded: commercial supply of adapted product, regulatory variation submissions, and the clinical bridging studies claimed under the clinical project.",
 ],
)

STAGE[("VEL-2021-002", 2022)] = ("The exceptions were resolved: a redesign route handled substitutions at "
 "stabilisation-critical positions, and the adaptation criterion was validated against field cross-reactivity data "
 "from two drift events.")
DETAIL[("VEL-2021-002", 2022)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2022: adapted immunogen design cycle 7 weeks with 89 to 91% functional conformation; cross-reactive prediction within 2.2-fold for 4 of 5 adapted immunogens; an adaptation criterion applied prospectively twice.",
  "Prediction failed for sequences with substitutions at positions flagged by the design rule, which had grown to cover 8 positions.",
  "The immunogen project's three-state conformational deconvolution, developed in April 2022, revised earlier conformational measurements by 3 to 6 percentage points.",
  "Field cross-reactivity data from two drift events became available during 2022, allowing criterion validation.",
  "Demand was falling through 2022 and the programme's closure was expected in 2023.",
  "Published variant adaptation methodology had improved but still lacked a validated numerical criterion.",
 ],
 advance_facts=[
  "Target: a redesign route for sequences with substitutions at stabilisation-critical positions, restoring above 88% functional conformation.",
  "Target: validate the adaptation criterion against field cross-reactivity data from at least two drift events.",
  "Target: incorporate the three-state conformational correction into the prediction method and re-establish its interval.",
 ],
 uncertainties=[
  {"uncertainty": "Whether an alternative stabilisation arrangement can work where the standard one is broken by a substitution.",
   "why_not_readily_deducible": "The standard arrangement's dependence on local context was understood, but whether an alternative existed for each broken context was unknown."},
  {"uncertainty": "Whether the adaptation criterion, derived from a provisional correlate, holds against field outcomes.",
   "why_not_readily_deducible": "Field cross-reactivity depends on prior exposure history, which the criterion does not represent."},
  {"uncertainty": "Whether the three-state correction changes the prediction method's performance materially.",
   "why_not_readily_deducible": "Required refitting on the corrected dataset, with the risk that the earlier performance was partly an artefact."},
 ],
 work_chronology=[
  {"date": "February 2022", "activity": "Alternative stabilisation arrangements designed for three broken contexts, 14 variants.", "result": "Two of three contexts rescued, with functional conformation 88 and 90%; the third reached only 74% and remained unsolved."},
  {"date": "April 2022", "activity": "Structural analysis of the unsolved context.", "result": "The substitution removes a hydrogen bond that every candidate arrangement depends on; documented as a structural limit rather than a design failure."},
  {"date": "June 2022", "activity": "Criterion validation against field cross-reactivity data from the first drift event.", "result": "The criterion's prediction agreed with field cross-reactivity within its stated bounds; prior exposure history shifted the absolute level but not the comparison."},
  {"date": "August 2022", "activity": "Validation against the second drift event, where prior exposure was more heterogeneous.", "result": "Agreement held, with wider spread; the criterion was amended to include a prior-exposure term estimated from population serology."},
  {"date": "October 2022", "activity": "Prediction method refitted on the three-state-corrected conformational dataset.", "result": "Performance improved slightly (R-squared 0.84 from 0.79 on the same comparison set), confirming the earlier result was not an artefact."},
  {"date": "November 2022", "activity": "Documentation of the adaptation methodology: design cycle, redesign routes, the structural limit, the criterion with its prior-exposure term, and the prediction interval.", "result": "Methodology documented for reuse; the programme's closure in 2023 was already anticipated."},
 ],
 outcome_and_boundary=[
  "Resolved: redesign routes for two of three broken stabilisation contexts (88 and 90% functional conformation), with the third documented as a structural limit; criterion validated against two field drift events and amended with a prior-exposure term; prediction method confirmed on corrected data (R-squared 0.84).",
  "Open: the one unsolved structural context, documented rather than pursued.",
  "Excluded: commercial supply, regulatory variations, and clinical bridging studies.",
 ],
)

STAGE[("VEL-2021-002", 2023)] = ("The project's final part-year. Residual variant work stopped in May 2023 when "
 "the programme was closed in the restructuring; the methodology was codified and the group dispersed. Costs fall "
 "sharply and no further claim follows.")
DETAIL[("VEL-2021-002", 2023)] = dict(
 dates="Continuing to programme closure in May 2023. Final year; costs claimed to the closure date.",
 baseline_facts=[
  "Position entering FY2023: adaptation methodology documented, with a 7-week design cycle, redesign routes for two of three broken stabilisation contexts, a validated adaptation criterion including a prior-exposure term, and a prediction method at R-squared 0.84.",
  "One structural context remained unsolved and had been documented as a limit rather than a target.",
  "The programme's closure was announced in May 2023 as part of the group restructuring, together with the closure of the Harbury Lea site.",
  "Two further drifted sequences emerged in the first quarter of 2023, offering a final prospective test of the methodology.",
  "Published variant adaptation methodology by 2023 had converged on approaches similar to Veltrane's, with numerical criteria still rare.",
  "No commercial case remained for further adaptation work.",
 ],
 advance_facts=[
  "Target: a final prospective test of the adaptation criterion and the prediction method on the two newly emerged sequences.",
  "Target: codify the methodology completely, including the unsolved structural context and the prior-exposure term, so the knowledge survives the programme's closure.",
  "Target: establish whether substitutions adjacent to, rather than at, the stabilisation-critical positions affect conformational composition, which the existing design rule does not cover.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the criterion and prediction method hold for the two newly emerged sequences, one of which has a substitution adjacent to a stabilisation-critical position.",
   "why_not_readily_deducible": "Adjacency effects on the stabilisation arrangement had not been characterised; only the positions themselves were in the rule."},
  {"uncertainty": "Whether the prior-exposure term estimated from population serology transfers to a population with a different exposure history.",
   "why_not_readily_deducible": "Required serology from a population not used in deriving the term."},
  {"uncertainty": "Whether an intermediate conformational composition, between full stabilisation and failure, behaves predictably for cross-reactive response.",
   "why_not_readily_deducible": "The prediction method had been fitted on immunogens that were either well stabilised or clearly broken, with no intermediate cases in the dataset."},
 ],
 work_chronology=[
  {"date": "January 2023", "activity": "Sequence surveillance review and antigenic distance measurement on the two sequences emerging in the first quarter, applying the criterion with its prior-exposure term.", "result": "Both exceeded the adaptation criterion, one narrowly; measured antigenic distances were 1.9 and 3.4 units on the method's scale."},
  {"date": "February 2023", "activity": "Adapted immunogens designed for the two emerging sequences using the 7-week cycle.", "result": "Cycles of 7 and 8 weeks; conformational composition 90% and 83%, the latter affected by the adjacent substitution."},
  {"date": "March 2023", "activity": "Investigated the adjacency effect on the stabilisation arrangement.", "result": "Adjacent substitutions can weaken the arrangement without breaking it, giving intermediate conformational composition; the design rule was extended to include an adjacency term."},
  {"date": "April 2023", "activity": "Cross-reactive prediction against measured immunogenicity for both adapted immunogens, and criterion application with the prior-exposure term against an independent population serology set.", "result": "Predictions within 1.8-fold and 2.4-fold, both inside the stated interval; the prior-exposure term transferred to the independent population with a 1.3-fold shift in absolute level."},
  {"date": "April 2023", "activity": "Intermediate-composition test: cross-reactive response measured for the 83% immunogen and compared with the prediction method's output, which had been fitted without intermediate cases.", "result": "Prediction within 2.4-fold, inside the stated interval, so intermediate composition behaves predictably; the finding was recorded as extending the method's validated range."},
  {"date": "May 2023", "activity": "Programme closure. Methodology codified: design cycle, the extended design rule including the adjacency term, redesign routes, the documented structural limit, the adaptation criterion with its prior-exposure term, and the prediction interval.", "result": "R&D ceased on the closure date. The methodology was documented in full and retained; the group dispersed over the following months."},
 ],
 outcome_and_boundary=[
  "Resolved: a final prospective test passed (predictions within 1.8 and 2.4-fold, inside the stated interval), the adjacency effect characterised and added to the design rule, and the prior-exposure term shown to transfer with a 1.3-fold shift.",
  "R&D ceased at the programme's closure in May 2023, when the methodology was codified.",
  "Excluded: the wind-down itself, redeployment and redundancy activity, regulatory withdrawal and variation work, disposal of materials, and all commercial activity.",
  "No cost is claimed on this project after FY2023.",
 ],
)

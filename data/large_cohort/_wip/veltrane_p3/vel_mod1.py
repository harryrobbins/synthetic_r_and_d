# -*- coding: utf-8 -*-
"""Veltrane content module 1: small-molecule oncology, respiratory and the
2016-2019 cross-cutting projects. Structure:

BLURB[pid] = standing 1-2 sentence description (aim + technology)
STAGE[(pid, fy)] = 2-4 sentences on this year's stage (used for overviews)
DETAIL[(pid, fy)] = dict of detailed AIF brief fields
PEOPLE[pid] = list of "Name, role (competent professional)"
FIELD[pid] = field_science_technology string (<=35 words), may be overridden per year
"""

BLURB = {}
STAGE = {}
DETAIL = {}
PEOPLE = {}
FIELD = {}

VARGA = "Dr Anselm Varga, Head of Small-Molecule Discovery (competent professional)"
NAND = "Dr Priya Nandakumar, Head of Respiratory Research (competent professional)"
FERRIER = "Dr Callum Ferrier, Head of Formulation and Drug Delivery (competent professional)"
BARR = "Dr Nikhil Barrantes, Principal Engineer, inhalation device and aerosol science (competent professional)"
ASTB = "Dr Gwilym Astbury, Head of Clinical Pharmacology and PK/PD modelling (competent professional)"
OYEL = "Dr Beatrix Oyelaran, Principal Scientist, predictive toxicology (competent professional)"
DESH = "Dr Rohan Deshmukh, Head of Computational Chemistry (competent professional)"
KINV = "Dr Saoirse Kinvara, Head of Analytical Sciences (competent professional)"
MARCH = "Dr Lucia Marchetti, Head of Translational Biomarkers (competent professional)"
OKWU = "Dr Marguerite Okwuosa, Chief Scientific Officer"
VELL = "Dr Carys Vellacott, Head of Regulatory Science"

# ---------------------------------------------------------------- VEL-2016-001
BLURB["VEL-2016-001"] = ("Discovery chemistry and in vitro pharmacology aimed at an orally dosed FGFR inhibitor "
 "that is selective for one receptor isoform over the other three, which no published chemotype achieved.")
PEOPLE["VEL-2016-001"] = [VARGA, DESH, OYEL, ASTB]
FIELD["VEL-2016-001"] = ("Chemistry and biology: medicinal chemistry and enzymology - isoform-selective inhibition "
 "of a receptor tyrosine kinase family")

STAGE[("VEL-2016-001", 2016)] = ("The year's work explored three scaffold families and built the paired "
 "enzyme and whole-cell selectivity assays needed to measure isoform discrimination reliably. Selectivity reached "
 "about 40-fold in isolated enzyme assays but collapsed to 3-6 fold in cells, which became the central problem. "
 "Eighty-one analogues were made; none held selectivity in a cellular setting.")
DETAIL[("VEL-2016-001", 2016)] = dict(
 dates="Project opened January 2016; continued at year end. Scaffold triage Q1-Q2, selectivity assay build Q2, analogue cycles Q3-Q4.",
 baseline_facts=[
  "Published FGFR inhibitors in 2015 (literature and granted patent disclosures) inhibited all four FGFR isoforms within approximately 0.5 log units of each other; reported isoform ratios rarely exceeded 10-fold.",
  "The dose-limiting class effect in the clinic tracked activity at the non-target isoforms, so the achievable exposure was set by selectivity rather than by potency.",
  "Structural biology available in 2016 showed the ATP sites of the four isoforms differing at only two residues in the hinge region, and no published medicinal chemistry had exploited that difference.",
  "Veltrane's own 2015 legacy series (from the Ardentia collection) reached 8-fold enzyme selectivity and no measurable cell selectivity.",
  "Standard enzyme assay formats of the period used ATP concentrations well below cellular levels, so enzyme ratios were known to overstate cellular selectivity, but no validated cellular counter-screen existed in-house.",
  "Allosteric or covalent approaches to the family were not described in the public literature at the start of 2016.",
  "No company or academic group had reported an FGFR inhibitor with a therapeutic window set by on-target pharmacology alone.",
 ],
 advance_facts=[
  "Target: at least 200-fold selectivity for the chosen isoform over each of the other three, measured in a whole-cell target-engagement assay rather than isolated enzyme.",
  "Target: oral exposure in rat sufficient to hold free concentration above the cellular IC90 for 12 hours at a dose of 10 mg/kg or less.",
  "The advance is in the field, not only for Veltrane: no published chemotype of any origin separated the isoforms in cells, so achieving it extends the capability of medicinal chemistry against this receptor family.",
  "A secondary advance sought was a cellular selectivity assay able to resolve 100-fold ratios with a coefficient of variation under 15%, which published formats could not do.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a two-residue hinge difference is sufficient to build 200-fold selectivity into a small molecule at all, or whether the site is too conserved.",
   "why_not_readily_deducible": "No published structure-activity data addressed the hinge residues; crystallography showed the difference but gave no information about whether a ligand could exploit it without losing affinity."},
  {"uncertainty": "Why enzyme selectivity was lost in cells, and whether the cause was assay artefact, differential expression or an intracellular binding-mode change.",
   "why_not_readily_deducible": "The three explanations predict identical enzyme data and could only be separated by experiments that did not exist in a validated form at the time."},
  {"uncertainty": "Whether the chemical features that drive selectivity are compatible with oral exposure, since in all three scaffolds the candidate selectivity feature was a polar substituent.",
   "why_not_readily_deducible": "Property prediction for this chemotype class had no training data; the relationship between the substituent and permeability had to be measured."},
  {"uncertainty": "Whether a cellular target-engagement readout could be made quantitative enough to rank analogues at all.",
   "why_not_readily_deducible": "Published cellular assays of the period reported fold-changes without error bounds, and the within-plate variability at the required resolution was unknown."},
 ],
 work_chronology=[
  {"date": "January 2016", "activity": "Scaffold triage from the legacy collection plus two literature-inspired series; computational docking against the hinge region.", "result": "Three scaffolds (S1 pyrazolopyrimidine, S2 aminoquinazoline, S3 macrocyclic) progressed; 11 of 14 docked poses predicted no hinge contact and were dropped."},
  {"date": "March 2016", "activity": "Built the paired enzyme and whole-cell selectivity assay at cellular ATP concentration.", "result": "Assay coefficient of variation 11% at 100-fold ratio; established that the legacy series' 8-fold enzyme ratio was 1.4-fold in cells."},
  {"date": "May 2016", "activity": "First analogue cycle on S1 targeting the hinge residues.", "result": "Enzyme selectivity 22-fold; cell selectivity 3-fold; potency lost 6-fold against the target isoform."},
  {"date": "July 2016", "activity": "S2 series with a polar hinge-directed substituent; 31 analogues.", "result": "Enzyme selectivity 40-fold achieved, the best reported anywhere to the team's knowledge; cell selectivity only 6-fold. Permeability fell below 2 x 10^-6 cm/s in all 31."},
  {"date": "September 2016", "activity": "Experiments to discriminate the three explanations for the enzyme-to-cell gap: ATP titration, isoform expression quantification, and a washout binding-mode study.", "result": "Differential expression excluded (isoform ratio within 1.3-fold across the cell panel); evidence favoured an intracellular binding-mode change."},
  {"date": "November 2016", "activity": "S3 macrocyclic series synthesised to constrain the binding conformation.", "result": "Only 7 of 19 target macrocycles were obtainable; of these, two retained potency, with cell selectivity 9-fold - the best cellular result of the year but far short of target."},
  {"date": "December 2016", "activity": "Year-end review with the computational group; selectivity hypothesis revised to require conformational constraint plus a non-polar hinge contact.", "result": "81 analogues made in total; target not met; the revised hypothesis defined the 2017 programme."},
 ],
 outcome_and_boundary=[
  "Not resolved at year end: the 200-fold cellular selectivity target was not met, with the best result 9-fold.",
  "Resolved: the cellular selectivity assay was established and qualified (CV 11%), and two of the three candidate explanations for the enzyme-to-cell gap were eliminated.",
  "Carried into FY2017: the conformational-constraint plus non-polar hinge contact hypothesis.",
  "Excluded from the claim: compound-collection curation for non-project purposes, and the external patent landscape review commissioned in October 2016.",
 ],
)

STAGE[("VEL-2016-001", 2017)] = ("Building on 2016's 9-fold cellular selectivity, the team tested the "
 "conformational-constraint hypothesis. A hinge-binding modification found in June 2017 held selectivity in cells "
 "for the first time, reaching 180-fold by October, but the successful analogues showed high metabolic clearance, "
 "which became the new limiting problem.")
DETAIL[("VEL-2016-001", 2017)] = dict(
 dates="Continuing project, full year. Hypothesis testing Q1-Q2, breakthrough analogue June 2017, clearance characterisation Q3-Q4.",
 baseline_facts=[
  "Veltrane's position entering FY2017, which is the relevant starting point: best cellular isoform selectivity 9-fold (macrocyclic series, November 2016), best enzyme selectivity 40-fold with permeability below 2 x 10^-6 cm/s.",
  "Published work during 2016 still reported no FGFR chemotype with cellular isoform selectivity above approximately 10-fold; two 2016 papers described enzyme-selective compounds and did not report cellular ratios.",
  "The 2016 experiments had eliminated differential expression as the cause of the enzyme-to-cell gap and pointed to an intracellular binding-mode change.",
  "Macrocyclic synthesis of the constrained scaffold was low-yielding: only 7 of 19 designed macrocycles were obtainable in 2016, so the chemistry route itself limited the design space.",
  "No published method existed for predicting whether conformational constraint would preserve hinge contact in this receptor family; physics-based calculations available in-house had not been validated against any selective example.",
  "Metabolic clearance data for the constrained series did not exist at the start of the year, since only two compounds had been made.",
 ],
 advance_facts=[
  "Target unchanged: 200-fold cellular isoform selectivity, which no published chemotype had approached.",
  "New target added for the year: intrinsic clearance in human liver microsomes below 15 microlitres per minute per milligram, at the selectivity achieved.",
  "A route advance was sought in its own right: a macrocyclisation route with yield above 30% across the series, since the 2016 route made the structure-activity work impossible to complete.",
 ],
 uncertainties=[
  {"uncertainty": "Whether conformational constraint could hold the selective binding mode inside a cell, given that 2016 showed the unconstrained series lost selectivity on entering cells.",
   "why_not_readily_deducible": "The intracellular binding-mode hypothesis could not be tested computationally with any validated method; it required synthesis of constrained analogues that the existing route could not reliably deliver."},
  {"uncertainty": "Whether the ring size and linker chemistry that preserve potency are compatible with metabolic stability, since every constrained analogue made in 2016 carried an oxidisable linker.",
   "why_not_readily_deducible": "Site-of-metabolism prediction for macrocycles was unreliable in 2017 and the published models had no macrocyclic training set."},
  {"uncertainty": "Whether the macrocyclisation step could be made general, or whether yields were substrate-specific.",
   "why_not_readily_deducible": "The 2016 failures showed no pattern explicable by known macrocyclisation literature; the cause was unidentified."},
  {"uncertainty": "Whether high cellular selectivity would translate into a wider tolerability margin in vivo, or whether an unrelated off-target would then dominate.",
   "why_not_readily_deducible": "Required in vivo work on compounds that did not exist until mid-year."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Route development on the macrocyclisation step: eight conditions screened, including a change of cyclisation order.", "result": "Yield improved from a mean of 9% to 34% across six substrates; the design space opened to 40-plus analogues."},
  {"date": "April 2017", "activity": "First constrained series with varied ring size (14-, 16- and 18-membered).", "result": "16-membered ring best: cellular selectivity 28-fold, a threefold improvement on the 2016 result; clearance high at 71 microlitres per minute per milligram."},
  {"date": "June 2017", "activity": "Addition of a non-polar hinge-directed methyl-cyclopropyl group to the 16-membered series, testing the revised 2016 hypothesis directly.", "result": "Cellular selectivity 96-fold; the hypothesis confirmed. Permeability recovered to 11 x 10^-6 cm/s."},
  {"date": "August 2017", "activity": "Structure-activity expansion around the hinge group; 46 analogues.", "result": "Best cellular selectivity 180-fold against the nearest isoform and above 400-fold against the other two; target nearly met. Clearance remained 48-88 microlitres per minute per milligram in all active analogues."},
  {"date": "September 2017", "activity": "Metabolite identification on three representative analogues to locate the metabolic soft spot.", "result": "Primary oxidation localised to the macrocyclic linker at the position adjacent to the hinge group - the same region that drives selectivity, so the two requirements were in direct conflict."},
  {"date": "October 2017", "activity": "Four blocking strategies trialled: fluorination, gem-dimethyl substitution, ring contraction and heteroatom replacement.", "result": "Fluorination lost 12-fold selectivity; gem-dimethyl lost potency 20-fold; ring contraction failed synthetically; heteroatom replacement cut clearance to 29 microlitres per minute per milligram with selectivity retained at 140-fold - a partial success."},
  {"date": "December 2017", "activity": "In vivo exposure study on the two best heteroatom-replacement analogues in rat.", "result": "Oral exposure held free concentration above cellular IC90 for 7 and 9 hours respectively, against a 12-hour target; no off-target toxicology signal at 10 mg/kg over 7 days."},
 ],
 outcome_and_boundary=[
  "Resolved in FY2017: the binding-mode uncertainty. Cellular isoform selectivity moved from 9-fold to 180-fold and the mechanism of the enzyme-to-cell gap is now understood.",
  "Resolved: the macrocyclisation route (mean yield 9% to 34%).",
  "Not resolved: the conflict between the selectivity-driving region and metabolic stability. Best combined profile 140-fold selectivity at 29 microlitres per minute per milligram, with 9-hour cover against a 12-hour target.",
  "Carried into FY2018: metabolic stability at retained selectivity, and the duration shortfall.",
  "Excluded: scale-up of the improved route for compound supply beyond research quantities.",
 ],
)

STAGE[("VEL-2016-001", 2018)] = ("The final discovery year. A metabolically blocked analogue series closed the "
 "stability gap, giving 230-fold cellular selectivity with 12-hour cover, and a development candidate was selected "
 "in July 2018. The project closed at candidate selection; subsequent work moved to the clinical project.")
DETAIL[("VEL-2016-001", 2018)] = dict(
 dates="Continuing to candidate selection on 19 July 2018, when the project closed. Final status: completed.",
 baseline_facts=[
  "Position entering FY2018: best compound 140-fold cellular isoform selectivity, intrinsic clearance 29 microlitres per minute per milligram, oral cover 9 hours against a 12-hour target (December 2017 rat study).",
  "The metabolic soft spot was known to sit in the macrocyclic linker adjacent to the hinge group, and four blocking strategies had been tried in 2017: three failed, one partly worked.",
  "Published FGFR chemistry during 2017 reported enzyme-selective compounds; the team was aware of no published compound with cellular isoform selectivity above 20-fold.",
  "Veltrane's in-house physics-based conformational modelling had, by the end of 2017, been validated against 38 compounds of the constrained series and predicted selectivity within 0.4 log units.",
  "Human-relevant clearance prediction from rat data for macrocycles was known to be poor: the in-house correlation across 22 earlier compounds had an R-squared of 0.31.",
  "No in vivo tolerability data existed above 7 days' dosing for the series.",
 ],
 advance_facts=[
  "Target: a candidate with at least 200-fold cellular isoform selectivity, intrinsic clearance below 15 microlitres per minute per milligram, and 12-hour cover at a projected human dose deliverable in two tablets.",
  "Target: demonstrate that the selectivity achieved translates into a tolerability margin of at least 10-fold over the efficacious exposure in a 28-day study.",
  "The field advance is the demonstration, for the first time to the team's knowledge, that this receptor family can be addressed isoform-selectively in vivo.",
 ],
 uncertainties=[
  {"uncertainty": "Whether metabolic stability could be reached without losing the selectivity gained in 2017, given that three of four blocking strategies had already failed on exactly that trade-off.",
   "why_not_readily_deducible": "The conflict was structural: the oxidation site and the selectivity-determining contact were adjacent, and no published chemistry resolved an equivalent conflict in a macrocycle."},
  {"uncertainty": "Whether rat exposure would predict human-relevant cover, given the in-house correlation of R-squared 0.31 for macrocycles.",
   "why_not_readily_deducible": "Allometric scaling is known to fail for macrocycles; the required work was a mechanistic clearance study in human-derived systems, the interpretation of which was itself uncertain."},
  {"uncertainty": "Whether the tolerability margin would be set by on-target pharmacology once the non-target isoforms were spared, or whether a second liability would emerge.",
   "why_not_readily_deducible": "Could only be answered by a 28-day in vivo study on a compound that did not exist at the start of the year."},
 ],
 work_chronology=[
  {"date": "January 2018", "activity": "Fifth blocking strategy: deuteration at the oxidation site, combined with the 2017 heteroatom replacement.", "result": "Clearance 19 microlitres per minute per milligram, selectivity 150-fold; an improvement but short of the 15 target."},
  {"date": "March 2018", "activity": "Conformational modelling campaign to find a linker that moves the oxidation site away from the hinge contact without changing the bound conformation; 14 designs synthesised.", "result": "Two designs retained the predicted conformation; one gave clearance 11 microlitres per minute per milligram and cellular selectivity 230-fold - both targets met for the first time."},
  {"date": "April 2018", "activity": "Mechanistic clearance study in human hepatocytes and recombinant enzyme systems on the lead and two backups.", "result": "Clearance pathway identified as a single enzyme route; projected human half-life 14-19 hours, giving 12-hour cover with margin."},
  {"date": "May 2018", "activity": "28-day in vivo tolerability study at three exposures.", "result": "No adverse finding at 14-fold over projected efficacious exposure; the class effect associated with the non-target isoforms was absent, confirming the selectivity hypothesis in vivo."},
  {"date": "June 2018", "activity": "Backup selection and solid-state assessment with the formulation group.", "result": "Lead showed two polymorphs; the stable form had adequate solubility, so no solid dispersion was required."},
  {"date": "July 2018", "activity": "Candidate selection review, 19 July 2018.", "result": "ARDENT-1 development candidate selected on a profile of 230-fold cellular selectivity, 11 microlitres per minute per milligram clearance, 14-fold tolerability margin. Discovery project closed."},
 ],
 outcome_and_boundary=[
  "Resolved: all three uncertainties. Selectivity and metabolic stability were reconciled, clearance was mechanistically understood, and the tolerability margin was shown to be set by on-target pharmacology.",
  "The project's R&D ended at candidate selection on 19 July 2018, when the knowledge was codified in the candidate dossier.",
  "Excluded from this project after that date: process chemistry for supply, GMP manufacture, regulatory toxicology packages and all clinical work, which is claimed separately under the first-in-human project where it qualifies.",
  "No further cost is claimed on this project in later years.",
 ],
)

# ---------------------------------------------------------------- VEL-2016-002
BLURB["VEL-2016-002"] = ("An allosteric inhibitor series aimed at a downstream signalling node that direct "
 "ATP-site inhibitors could not address without intolerable off-target activity.")
PEOPLE["VEL-2016-002"] = [VARGA, DESH, OYEL]
FIELD["VEL-2016-002"] = ("Chemistry and biology: medicinal chemistry - allosteric inhibition of a protein kinase "
 "signalling node")

STAGE[("VEL-2016-002", 2016)] = ("The series' first full year. An allosteric pocket identified in 2015 was "
 "confirmed to be druggable, with the first analogues reaching 310 nM in a biochemical assay and showing the "
 "pathway-selective profile sought. Cellular potency lagged by 30-fold and metabolic clearance was already high.")
DETAIL[("VEL-2016-002", 2016)] = dict(
 dates="Project opened January 2016 (following a 2015 feasibility study); continuing at year end.",
 baseline_facts=[
  "Direct ATP-site inhibitors of this node were well described by 2015 and all reported compounds inhibited at least four related kinases within tenfold, which produced the known class toxicity.",
  "An allosteric pocket adjacent to the activation loop had been described crystallographically in 2014 by an academic group, but no ligand with cellular activity had been reported for it.",
  "Veltrane's 2015 feasibility work produced two fragment hits binding the pocket at 40 and 90 micromolar, with no cellular activity.",
  "Allosteric inhibitors of kinases generally were a small and poorly understood class in 2016: published examples numbered fewer than ten across all kinases, and no general design rules existed.",
  "Whether the pocket is present in the cellular, activated conformation of the enzyme was unknown: the published structure was of an inactive construct.",
  "Veltrane's computational group had no validated method for scoring allosteric binding, and physics-based free-energy methods of the period were not reliable for induced-fit pockets.",
 ],
 advance_facts=[
  "Target: biochemical potency below 50 nM at the allosteric site with no measurable activity at the ATP site of the four related kinases.",
  "Target: cellular pathway inhibition at under 500 nM, demonstrating that the pocket exists and is accessible in the activated enzyme.",
  "The advance sought is in the field: a demonstration that this node can be inhibited allosterically at all would extend the capability of kinase medicinal chemistry beyond the ATP site.",
  "A methodological advance was also sought: a design and scoring approach for induced-fit allosteric pockets that the published free-energy methods could not handle.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the allosteric pocket exists in the activated conformation present in cells, or only in the inactive construct used for the published structure.",
   "why_not_readily_deducible": "No experimental method in 2016 could image the activated conformation in a cellular context; the question had to be answered indirectly through ligand behaviour."},
  {"uncertainty": "Whether an allosteric ligand of the required size could reach cellular potency, given the pocket's solvent exposure.",
   "why_not_readily_deducible": "Solvent-exposed pockets were generally considered undruggable, but the exceptions in the literature gave no rule for predicting which case applied."},
  {"uncertainty": "Whether the chemical features needed for allosteric potency are compatible with metabolic stability in this chemotype.",
   "why_not_readily_deducible": "The chemotype was new; no metabolism data existed for it anywhere."},
  {"uncertainty": "How to rank designs computationally when the pocket is induced-fit.",
   "why_not_readily_deducible": "Free-energy methods of the period assumed a fixed receptor conformation; the error on induced-fit systems was unquantified."},
 ],
 work_chronology=[
  {"date": "February 2016", "activity": "Fragment growing from the 40 micromolar 2015 hit; 24 analogues.", "result": "Potency improved to 2.1 micromolar; crystallography confirmed the expected binding mode in 3 of 4 structures solved."},
  {"date": "April 2016", "activity": "Biochemical selectivity panel against the four related kinases and a 92-kinase screen.", "result": "No activity at the ATP sites of the related kinases up to 30 micromolar; the pathway-selective profile sought was demonstrated biochemically."},
  {"date": "June 2016", "activity": "Second growth vector explored; 38 analogues.", "result": "Best potency 310 nM biochemically; the first cellular activity appeared at 9.4 micromolar - a 30-fold gap to biochemical potency."},
  {"date": "August 2016", "activity": "Experiments to explain the biochemical-to-cellular gap: permeability, intracellular availability and a conformation-dependent binding study using a constitutively active mutant.", "result": "Permeability adequate; the active-mutant study showed a 14-fold potency loss against the activated form, indicating the pocket is partly occluded in the cellular conformation - the key finding of the year."},
  {"date": "October 2016", "activity": "Designs intended to tolerate the occluded conformation, guided by an induced-fit docking protocol developed in-house; 29 analogues.", "result": "Protocol ranked actives above inactives with an area under the curve of 0.71; best cellular potency 3.8 micromolar."},
  {"date": "November 2016", "activity": "Metabolic stability survey across the series (41 compounds).", "result": "Mean intrinsic clearance 112 microlitres per minute per milligram; the two most potent compounds were the least stable, suggesting the same structural feature drove both."},
  {"date": "December 2016", "activity": "Year-end review; go decision on the basis that the conformational penalty was quantified and might be designed around.", "result": "Biochemical target nearly met (310 nM against 50 nM); cellular target missed by nearly eightfold; stability unresolved."},
 ],
 outcome_and_boundary=[
  "Resolved: the pocket is druggable biochemically and gives the pathway selectivity sought; the biochemical-to-cellular gap was explained quantitatively as a conformational penalty of about 14-fold.",
  "Not resolved: cellular potency (3.8 micromolar against a 500 nM target) or metabolic stability (mean 112 microlitres per minute per milligram).",
  "Carried into FY2017: designs that tolerate the activated conformation, and the potency-stability conflict.",
  "Excluded: the academic collaboration's structural work funded by grant, which is accounted for separately, and compound-collection expansion not directed at this series.",
 ],
)

STAGE[("VEL-2016-002", 2017)] = ("The series' second year pushed cellular potency from 3.8 micromolar to 240 nM "
 "through designs tolerating the activated conformation, meeting the cellular target. But every potent analogue "
 "remained metabolically unstable, and the three blocking strategies tried in the autumn each cost potency.")
DETAIL[("VEL-2016-002", 2017)] = dict(
 dates="Continuing, full year. Potency campaign Q1-Q3; metabolic blocking attempts Q3-Q4.",
 baseline_facts=[
  "Position entering FY2017: best cellular potency 3.8 micromolar, best biochemical potency 310 nM, mean intrinsic clearance 112 microlitres per minute per milligram across 41 compounds.",
  "The conformational penalty against the activated enzyme had been quantified at about 14-fold in August 2016 and was the accepted explanation for the cellular gap.",
  "The in-house induced-fit docking protocol ranked actives with an area under the curve of 0.71, better than chance but not predictive enough to design with confidence.",
  "Published allosteric kinase chemistry remained sparse through 2016-17; the team was aware of no published allosteric inhibitor of this node with cellular activity.",
  "The potency-stability correlation observed in 2016 (the most potent compounds were the least stable) had no mechanistic explanation at the start of the year.",
  "Veltrane had no in vivo data for the series: no compound had been stable enough to dose.",
 ],
 advance_facts=[
  "Target: cellular pathway inhibition below 500 nM while retaining no measurable ATP-site activity - the first allosteric inhibitor of this node with useful cellular potency.",
  "Target: intrinsic clearance below 20 microlitres per minute per milligram at that potency, the threshold for a dosable oral compound.",
  "Target: a mechanistic explanation of the potency-stability correlation, so that the two could be separated by design.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a ligand can bind the partly occluded activated conformation with high affinity, or whether the 14-fold penalty is a hard floor set by the protein.",
   "why_not_readily_deducible": "Nothing in the structural biology of the period predicted the energetic cost of opening this pocket in the activated state."},
  {"uncertainty": "Why the most potent analogues were the least metabolically stable, and whether the two properties share a structural cause.",
   "why_not_readily_deducible": "The correlation had no precedent in the allosteric literature and could only be tested by metabolite identification on a new chemotype."},
  {"uncertainty": "Whether metabolic blocking can be applied to a solvent-exposed binding element without losing affinity.",
   "why_not_readily_deducible": "Blocking strategies rely on steric or electronic shielding, which in a solvent-exposed pocket had no established behaviour."},
  {"uncertainty": "Whether the series would show the pathway-selective in vivo profile that motivated the whole programme.",
   "why_not_readily_deducible": "Required a compound stable enough to dose, which did not exist."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Conformation-tolerant designs: a flexible linker and three rigid alternatives; 34 analogues.", "result": "The flexible linker cut the conformational penalty from 14-fold to 4-fold; cellular potency 1.1 micromolar."},
  {"date": "April 2017", "activity": "Growth into a second subpocket revealed by a new co-crystal structure solved in March.", "result": "Cellular potency 420 nM - the cellular target met for the first time; biochemical potency 38 nM."},
  {"date": "June 2017", "activity": "Metabolite identification across six representative compounds to explain the potency-stability correlation.", "result": "Oxidation localised to the flexible linker and to the subpocket-binding aryl group: both of the features responsible for potency. The correlation was now mechanistically explained, and the conflict was structural."},
  {"date": "July 2017", "activity": "Structure-activity expansion; 52 analogues, best-in-series profiling.", "result": "Cellular potency 240 nM at clearance 96 microlitres per minute per milligram; no analogue in the series was below 60 microlitres per minute per milligram at useful potency."},
  {"date": "September 2017", "activity": "Blocking strategy 1: fluorination and deuteration of the linker oxidation site; 18 analogues.", "result": "Clearance improved to 44 microlitres per minute per milligram; cellular potency lost 9-fold to 2.2 micromolar."},
  {"date": "October 2017", "activity": "Blocking strategy 2: aryl replacement with metabolically robust heteroaryls; 22 analogues.", "result": "Clearance 38 microlitres per minute per milligram; potency lost 14-fold; the subpocket contact was lost, confirmed by crystallography."},
  {"date": "November 2017", "activity": "Blocking strategy 3: linker rigidification to remove the oxidisable methylene while preserving flexibility by ring design; 16 analogues.", "result": "Clearance 31 microlitres per minute per milligram with potency 690 nM - the best combined profile of the year but still short of both targets simultaneously."},
  {"date": "December 2017", "activity": "Portfolio review; the series was continued for one further year with a defined stop criterion.", "result": "Decision recorded: if no analogue reached 500 nM cellular potency at under 20 microlitres per minute per milligram by Q3 2018, the series would close."},
 ],
 outcome_and_boundary=[
  "Resolved: cellular potency (240 nM, from 3.8 micromolar) and the mechanism of the potency-stability correlation.",
  "Not resolved: the central conflict. No analogue achieved useful potency with dosable stability; best combined profile 690 nM at 31 microlitres per minute per milligram.",
  "Carried into FY2018 with an explicit stop criterion set in December 2017.",
  "Excluded: work on the related node that was reassigned to the legacy scaffold rescue project in October 2017.",
 ],
)

# detail for 2018 (failed project, hard negative) is in vel_mod1b via DETAIL below
STAGE[("VEL-2016-002", 2018)] = ("The series' final year. Two further blocking approaches and a scaffold hop were "
 "tried against the stop criterion set in December 2017. None reconciled potency with metabolic stability, and the "
 "series was closed on 11 September 2018 after 1,418 analogues in total. The work is claimed as an abandoned project.")
DETAIL[("VEL-2016-002", 2018)] = dict(
 dates="Continuing to closure on 11 September 2018. Final status: abandoned without resolving the uncertainty.",
 baseline_facts=[
  "Position entering FY2018: best combined profile 690 nM cellular potency at intrinsic clearance 31 microlitres per minute per milligram (November 2017); best potency in series 240 nM at 96 microlitres per minute per milligram.",
  "The metabolic soft spots were mechanistically identified in June 2017 as the flexible linker and the subpocket-binding aryl group, both of which carry the potency.",
  "Three blocking strategies had already been tried and each cost between 9-fold and 14-fold potency.",
  "Published allosteric chemistry for this node remained absent; a 2017 paper described a biochemical allosteric ligand with no cellular activity, consistent with Veltrane's own earlier results.",
  "The conformational penalty against the activated enzyme had been reduced from 14-fold to 4-fold by the flexible linker, but the linker was itself the main metabolic liability.",
  "No compound in the series had ever been dosed in vivo, so the pathway-selective in vivo hypothesis that motivated the programme remained untested.",
  "A stop criterion had been set and recorded in December 2017: 500 nM cellular potency at under 20 microlitres per minute per milligram by Q3 2018, or closure.",
 ],
 advance_facts=[
  "Target unchanged: the first allosteric inhibitor of this node with cellular potency below 500 nM and intrinsic clearance below 20 microlitres per minute per milligram.",
  "Target: an in vivo demonstration that allosteric inhibition gives a pathway-selective profile without the class toxicity of ATP-site inhibitors.",
  "A scaffold hop to an unrelated core was attempted as an alternative route to the same advance, which would also have established whether the conflict was chemotype-specific or intrinsic to the pocket.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the potency-stability conflict was specific to this chemotype or intrinsic to the pocket's solvent-exposed geometry.",
   "why_not_readily_deducible": "Answering it required a genuinely different scaffold binding the same pocket, which had never been reported; no computational method of the period could predict it."},
  {"uncertainty": "Whether a prodrug approach could deliver adequate exposure despite high intrinsic clearance.",
   "why_not_readily_deducible": "Prodrug behaviour for this chemotype was unknown and first-pass extraction could not be predicted from the in vitro data available."},
  {"uncertainty": "Whether the pathway-selective in vivo hypothesis was correct at all, which the programme never got to test.",
   "why_not_readily_deducible": "Required a dosable compound; none was ever made."},
 ],
 work_chronology=[
  {"date": "January 2018", "activity": "Blocking strategy 4: bioisosteric replacement of the oxidisable methylene with an oxetane and a cyclopropyl, 21 analogues.", "result": "Clearance 24 microlitres per minute per milligram at best; potency 1.6 micromolar. The 4-fold conformational tolerance was lost, confirmed by two co-crystal structures."},
  {"date": "March 2018", "activity": "Blocking strategy 5: metabolic shielding by a distal substituent, informed by the modelling group's revised induced-fit protocol, 27 analogues.", "result": "No improvement: clearance 58-104 microlitres per minute per milligram across the set; the hypothesis that a distal group could shield the linker was disproved."},
  {"date": "April 2018", "activity": "Prodrug feasibility on the best 2017 compound: three ester and one phosphate prodrug.", "result": "All four were cleaved presystemically in the rat; parent exposure remained below the cellular IC50 for the whole profile. Approach abandoned."},
  {"date": "June 2018", "activity": "Scaffold hop: a virtual screen of 1.1 million compounds against the induced-fit model, 340 purchased or synthesised, 19 progressed.", "result": "Three new cores bound the pocket (best 4.8 micromolar biochemically) but all three showed the same potency-stability relationship once optimised, with clearance rising as potency improved."},
  {"date": "August 2018", "activity": "Final assessment of the scaffold-hop series and a formal review of the stop criterion.", "result": "Best compound across all series at the review: 690 nM at 31 microlitres per minute per milligram, unchanged from November 2017. Stop criterion not met."},
  {"date": "11 September 2018", "activity": "Programme review with the Chief Scientific Officer; decision to abandon the series.", "result": "Series closed after 1,418 analogues across three years. Conclusion recorded: the conflict is a property of the pocket, not of the chemotype, since three unrelated cores reproduced it. The advance was not achieved and the uncertainty was not resolved."},
 ],
 outcome_and_boundary=[
  "The uncertainty was not resolved and the advance was not achieved. The project was abandoned on 11 September 2018.",
  "What was learned, and recorded: the potency-stability conflict is a property of the pocket's solvent-exposed geometry rather than of the chemotype, demonstrated across three unrelated cores; prodrug delivery is not viable for the series.",
  "R&D ceased on the decision date. No further cost is claimed on this project in FY2019 or later.",
  "Excluded from the claim even within FY2018: the post-closure patent-abandonment work and the redeployment of staff to other projects after 11 September 2018.",
 ],
 writer_only_hard_negative=("This is a legitimate failed project and should be written as one, openly. Say plainly "
  "that the advance was not achieved, that the series was abandoned on 11 September 2018 after 1,418 analogues, and "
  "why. Give the hypotheses tried and the data that killed each one (blocking strategies 4 and 5, the prodrug "
  "failure, the scaffold hop reproducing the same conflict). State that costs stop at the decision date and that "
  "post-closure activity is excluded. Do not hedge, do not imply the work continued, and do not claim a partial "
  "success: the value of this record is that a failure is described honestly and still qualifies."),
)

# ---------------------------------------------------------------- VEL-2016-003
BLURB["VEL-2016-003"] = ("Development of a fixed-dose inhaled dual bronchodilator (CAL-204), covering dose-ratio "
 "science, the interaction between powder blend and device, and clinical pharmacology.")
PEOPLE["VEL-2016-003"] = [NAND, FERRIER, BARR, ASTB, KINV]
FIELD["VEL-2016-003"] = ("Chemistry and engineering: pharmaceutics and aerosol science - delivered-dose control in "
 "fixed-dose combination dry-powder inhalation")

STAGE[("VEL-2016-003", 2016)] = ("The largest project in the FY2016 claim. Work characterised how the delivered "
 "dose ratio of the two actives varies with inspiratory flow, which published blend-and-device models predicted only "
 "to within about 25%. By December the ratio variation was mapped across the flow range and a carrier-morphology "
 "hypothesis had been formed, but the ratio still moved by 31% across the range.")
DETAIL[("VEL-2016-003", 2016)] = dict(
 dates="Project opened January 2016 (following 2015 feasibility); continuing at year end. Flow-dependence mapping Q1-Q3; carrier hypothesis Q4.",
 baseline_facts=[
  "For fixed-dose inhaled combinations in 2016, published blend-and-device models predicted the delivered dose ratio of two actives to within about plus or minus 25% across the inspiratory flow range, which is too wide to set a clinical dose ratio from in vitro data.",
  "Regulatory expectation of the period was for dose-ratio consistency across the patient flow range, but no published in vitro method was accepted as predictive of it.",
  "Veltrane's existing marketed single-active inhaler had a characterised fine-particle fraction but the company had never developed a two-active blend.",
  "Compendial impactor methods of the period measured aerodynamic particle size distribution at a single fixed flow, typically 60 litres per minute, and so could not resolve flow-dependent ratio behaviour at all.",
  "The two actives in CAL-204 differ in true density by 18% and in cohesive behaviour, which was expected but not quantified to cause differential detachment from the carrier.",
  "Severely obstructed patients were documented in the clinical literature to generate peak inspiratory flows as low as 20 litres per minute, roughly a third of the compendial test condition.",
  "No in-house method existed to measure delivered dose of two actives simultaneously at low flow with acceptable precision.",
 ],
 advance_facts=[
  "Target: a combination whose delivered dose ratio holds within plus or minus 10% across inspiratory flows from 20 to 90 litres per minute, well beyond what published models could predict or formulations achieve.",
  "Target: an in vitro method able to measure the two actives' delivered dose simultaneously at 20 litres per minute with a relative standard deviation under 8%.",
  "The advance is in the field: a quantitative, predictive relationship between carrier morphology, blend process and flow-dependent ratio would be new capability in inhalation science, not merely a new product.",
  "A secondary target was to predict the ratio behaviour of a given blend from measurable powder properties, rather than by trial and error.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the delivered dose ratio of two cohesively different actives can be held within plus or minus 10% across a fourfold flow range at all.",
   "why_not_readily_deducible": "Published formulations of the period did not achieve it and the models did not predict it; whether it was physically possible for this pair of actives was unknown."},
  {"uncertainty": "Which powder property governs differential detachment: carrier surface rugosity, fines content, or the actives' own cohesion.",
   "why_not_readily_deducible": "The three are confounded in any real blend and no published experimental design separated them; separating them required building blends that varied one property at a time, which the available carrier materials did not permit."},
  {"uncertainty": "Whether the measurement itself could be made precise enough at 20 litres per minute to detect a 10% ratio change.",
   "why_not_readily_deducible": "At low flow, deposition in the induction port dominates and the published methods' precision at that condition was not reported by anyone."},
  {"uncertainty": "Whether blend behaviour measured at laboratory scale would survive the shear history of a production blender.",
   "why_not_readily_deducible": "Scale-dependent de-agglomeration behaviour in cohesive blends was known to be poorly predicted, with no validated scaling rule."},
 ],
 work_chronology=[
  {"date": "February 2016", "activity": "Built a variable-flow delivered-dose apparatus and a simultaneous two-active assay.", "result": "Relative standard deviation 6.8% at 20 litres per minute, meeting the method target and better than any precision reported in the literature for this condition."},
  {"date": "April 2016", "activity": "Mapped delivered dose ratio across 20, 30, 45, 60 and 90 litres per minute for the baseline blend.", "result": "Ratio moved by 31% across the range, with the more cohesive active under-delivered at low flow - the problem quantified for the first time."},
  {"date": "June 2016", "activity": "Factorial study on carrier fines content (0.5 to 6% w/w) at five flow rates, 18 blends.", "result": "Fines content changed the ratio span from 31% to 19% at 4% w/w but reduced total fine-particle dose by 22%, an unacceptable trade."},
  {"date": "August 2016", "activity": "Carrier surface characterisation by laser profilometry and gas adsorption on nine carrier lots, correlated with ratio span.", "result": "Surface rugosity correlated with ratio span (R-squared 0.68) more strongly than fines content did (R-squared 0.41), generating the carrier-morphology hypothesis."},
  {"date": "September 2016", "activity": "Attempted to separate rugosity from fines content by sieving and air-classifying a single carrier lot.", "result": "Failed: classification changed both properties together. A supplier-specific surface-treated carrier was commissioned instead for 2017."},
  {"date": "November 2016", "activity": "Pilot-scale blend trial (12 kg) to test whether laboratory behaviour transferred.", "result": "Ratio span 27% at pilot scale against 19% at laboratory scale for the same formula, confirming a scale effect and adding a new uncertainty."},
  {"date": "December 2016", "activity": "Year-end modelling: regression of ratio span on measured powder properties.", "result": "Model explained 61% of variance; not yet predictive enough to design with. Best blend of the year: 19% ratio span against a 10% target."},
 ],
 outcome_and_boundary=[
  "Resolved: the measurement problem (6.8% relative standard deviation at 20 litres per minute) and the quantification of the flow-dependent ratio problem (31% span in the baseline blend).",
  "Partly resolved: carrier surface rugosity identified as the dominant property, with the confound against fines content not yet broken.",
  "Not resolved: the 10% ratio-span target (best 19% at laboratory scale, 27% at pilot scale), and the newly identified scale effect.",
  "Carried into FY2017: surface-treated carriers to break the confound, and the scale-up discrepancy.",
  "Excluded: commercial device tooling design, the stability programme on the marketed single-active product, and market-research work on inhaler preference.",
 ],
)

STAGE[("VEL-2016-003", 2017)] = ("Surface-treated carriers broke the 2016 confound and identified a blend-process "
 "window that held the delivered dose ratio to a 14% span, down from 19%. The product was filed in two markets in "
 "the autumn. Scale transfer remained imperfect, with pilot-scale span running 4 percentage points above laboratory.")
DETAIL[("VEL-2016-003", 2017)] = dict(
 dates="Continuing, full year. Carrier work Q1-Q2; blend-process window Q2-Q3; regulatory filing Q4 (filing activity itself excluded).",
 baseline_facts=[
  "Position entering FY2017: best ratio span 19% at laboratory scale and 27% at pilot scale, against a 10% target; measurement method precise to 6.8% relative standard deviation at 20 litres per minute.",
  "Carrier surface rugosity had been identified in August 2016 as correlating with ratio span (R-squared 0.68), but could not be separated from fines content using available carrier lots.",
  "A regression model of ratio span on powder properties explained 61% of variance at the end of 2016 - informative but not predictive.",
  "A scale effect had been demonstrated in November 2016: 27% span at 12 kg pilot scale against 19% at 200 g laboratory scale for an identical formula.",
  "Published inhalation science during 2016-17 still offered no validated method for predicting flow-dependent ratio behaviour; two conference papers described the phenomenon qualitatively.",
  "Four surface-treated carrier variants, commissioned in September 2016 to vary rugosity at constant fines content, became available in January 2017.",
 ],
 advance_facts=[
  "Target unchanged: plus or minus 10% delivered dose ratio span from 20 to 90 litres per minute.",
  "Target: a blend-process design space (shear energy and time) within which the ratio span is insensitive to normal process variation, which is a capability no published work provided.",
  "Target: a predictive model explaining at least 85% of ratio-span variance from measurable powder properties, usable prospectively.",
  "Target: close the laboratory-to-pilot scale gap to under 2 percentage points of span.",
 ],
 uncertainties=[
  {"uncertainty": "Whether rugosity is genuinely causal for ratio span, or a correlate of something else, which the 2016 data could not establish.",
   "why_not_readily_deducible": "Required carrier materials that did not exist commercially and had to be specially produced; the result could not be deduced from the correlation alone."},
  {"uncertainty": "Whether a blend-process window exists in which the ratio is robust, or whether the system is inherently sensitive to shear history.",
   "why_not_readily_deducible": "Cohesive blend behaviour under shear had no predictive theory in 2017; outcomes had to be measured across a designed space."},
  {"uncertainty": "What causes the scale effect, and whether it is shear-energy related or geometry related.",
   "why_not_readily_deducible": "The two mechanisms predict the same direction of effect and could be separated only by instrumenting both blenders, which required method development."},
  {"uncertainty": "Whether in vitro ratio span at low flow corresponds to clinical dose ratio in obstructed patients.",
   "why_not_readily_deducible": "No published correspondence existed between the in vitro measure and clinical pharmacokinetic ratio; the in vivo study design itself was novel."},
 ],
 work_chronology=[
  {"date": "January 2017", "activity": "Ratio-span measurement across the four surface-treated carrier variants at constant fines content, 5 flow rates.", "result": "Span varied from 24% to 13% with rugosity alone: rugosity confirmed as causal, closing the 2016 confound."},
  {"date": "March 2017", "activity": "Designed experiment on blend shear energy and time (3 x 3 plus centre points) using the best carrier.", "result": "A window identified at intermediate shear giving 14% span; outside it, span rose to 22-29%. High shear de-agglomerated the cohesive active but also damaged carrier surfaces."},
  {"date": "May 2017", "activity": "Instrumented both laboratory and pilot blenders for specific energy input, to test the scale-effect mechanisms.", "result": "Matching specific energy rather than tip speed reduced the scale gap from 8 to 3 percentage points: the shear-energy mechanism was the dominant one."},
  {"date": "June 2017", "activity": "Revised predictive model on 46 blends incorporating rugosity, fines, specific energy and the actives' cohesion.", "result": "Model explained 87% of variance and predicted five held-out blends within 2.4 percentage points, meeting the modelling target."},
  {"date": "August 2017", "activity": "Clinical pharmacokinetic study comparing delivered dose ratio in 24 obstructed patients at their own inspiratory profiles against the in vitro prediction.", "result": "In vivo ratio within 11% of in vitro prediction; the correspondence was established, though the spread across patients was wider than expected at 18%."},
  {"date": "October 2017", "activity": "Confirmation batches at pilot scale within the design space (3 batches).", "result": "Ratio span 14%, 15% and 14%: reproducible, but still above the 10% target."},
  {"date": "December 2017", "activity": "Year-end assessment of the residual gap; hypothesis formed that device airflow geometry, not the powder, sets the remaining 4 percentage points.", "result": "Target not met; the 2018 work programme redirected from formulation to device airflow."},
 ],
 outcome_and_boundary=[
  "Resolved: rugosity shown to be causal; a robust blend-process design space defined; the scale effect attributed to specific energy input and reduced from 8 to 3 percentage points; a predictive model at 87% of variance explained; in vitro to in vivo correspondence established within 11%.",
  "Not resolved: the plus or minus 10% target, with the best reproducible result a 14% span.",
  "Carried into FY2018: the hypothesis that device airflow geometry sets the residual gap.",
  "Excluded from the claim: preparation and submission of the regulatory dossiers filed in two markets in the fourth quarter, stability storage for registration purposes, and commercial launch planning.",
 ],
)

STAGE[("VEL-2016-003", 2018)] = ("A device airflow change delivered the 10% ratio-span target in June 2018, "
 "completing the project's original advance. The remainder of the year characterised the new geometry's robustness "
 "and began the lifecycle work on paediatric and lower-resistance variants, which raised fresh questions.")
DETAIL[("VEL-2016-003", 2018)] = dict(
 dates="Continuing, full year. Device airflow campaign Q1-Q2 with the target met in June 2018; robustness and lifecycle variants Q3-Q4.",
 baseline_facts=[
  "Position entering FY2018: best reproducible ratio span 14% at pilot scale (October 2017 confirmation batches) against the plus or minus 10% target; predictive powder model explaining 87% of variance; in vitro to in vivo correspondence within 11%.",
  "The residual gap had been attributed at the end of 2017 to device airflow geometry rather than powder properties, but this was a hypothesis supported only by elimination.",
  "The existing device's airflow path was inherited from the marketed single-active product and had never been designed for a two-active blend; its internal pressure drop was characterised only at 60 litres per minute.",
  "Computational fluid dynamics of dry-powder inhalers in 2018 could predict bulk flow but not particle de-agglomeration, with published validation errors on fine-particle fraction of 20 to 40%.",
  "Device tooling tolerances achievable in high-volume moulding were plus or minus 0.05 mm on the critical dimensions, which constrained any geometry change.",
  "Patient inspiratory profiles for the obstructed population had been measured in the August 2017 study on 24 patients, giving a usable distribution of flow and acceleration.",
 ],
 advance_facts=[
  "Target: plus or minus 10% delivered dose ratio span from 20 to 90 litres per minute, achieved through device geometry at manufacturable tolerances.",
  "Target: ratio span insensitive to plus or minus 0.05 mm variation on the critical device dimensions, so the result survives production moulding.",
  "Target: extend the predictive model to include device geometry terms, giving a combined formulation-and-device design capability that no published work offered.",
  "Target for the lifecycle strand: establish whether the same ratio control can be achieved at a lower device resistance suitable for paediatric use.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a manufacturable geometry change can equalise de-agglomeration of two cohesively different actives across a fourfold flow range.",
   "why_not_readily_deducible": "Computational fluid dynamics could not predict de-agglomeration to better than 20 to 40%, so the outcome of any geometry could only be measured."},
  {"uncertainty": "Whether the geometry that works at nominal dimensions remains within specification at moulding tolerance.",
   "why_not_readily_deducible": "Sensitivity of the aerosol performance to sub-0.1 mm geometry changes was not characterised anywhere, and small dimensions were known sometimes to dominate."},
  {"uncertainty": "Whether lowering device resistance for paediatric use preserves ratio control, given that resistance is part of the de-agglomeration mechanism.",
   "why_not_readily_deducible": "The mechanism couples resistance to de-agglomeration energy; whether they could be decoupled was unknown."},
  {"uncertainty": "Whether the combined formulation-and-device model would remain predictive once geometry varied.",
   "why_not_readily_deducible": "The 2017 model's terms were powder-only and its extrapolation behaviour was untested."},
 ],
 work_chronology=[
  {"date": "January 2018", "activity": "Computational fluid dynamics screen of 22 airflow geometries, with 6 selected for rapid-prototype manufacture.", "result": "Predicted de-agglomeration energy varied 2.4-fold across the set; as expected, the predictions proved unreliable in rank order (only 3 of 6 ranked correctly on test)."},
  {"date": "March 2018", "activity": "Prototype testing of the 6 geometries across 5 flow rates.", "result": "Best geometry (a bypass channel with a modified grid) gave 11% ratio span; worst gave 26%. The bypass mechanism had not been predicted by the modelling."},
  {"date": "May 2018", "activity": "Refinement of the bypass geometry: 9 variants on channel cross-section and grid pitch.", "result": "Ratio span 9.4% achieved at laboratory scale; the project's original target met in principle."},
  {"date": "June 2018", "activity": "Confirmation at pilot scale with production-intent tooling inserts, 3 batches.", "result": "Ratio span 9.1%, 9.8% and 10.2%: target met, with one batch marginally outside. Mean 9.7%."},
  {"date": "August 2018", "activity": "Tolerance sensitivity study: geometry deliberately varied by plus or minus 0.05 and plus or minus 0.10 mm on three critical dimensions.", "result": "At plus or minus 0.05 mm, span stayed within 8.9 to 11.1%; at plus or minus 0.10 mm it reached 14%. Manufacturable tolerance confirmed adequate, with no margin to spare."},
  {"date": "October 2018", "activity": "Extended the predictive model with geometry terms (bypass ratio, grid pitch) on 71 combined datasets.", "result": "Model explained 84% of variance including geometry; prospective prediction on 6 held-out combinations within 2.9 percentage points."},
  {"date": "November 2018", "activity": "Lifecycle strand: low-resistance paediatric variant, 4 prototypes.", "result": "At 40% lower resistance, ratio span rose to 19%; the resistance and de-agglomeration mechanisms did not decouple. A new uncertainty for the lifecycle programme."},
 ],
 outcome_and_boundary=[
  "Resolved: the project's central advance. Delivered dose ratio span of 9.7% across 20 to 90 litres per minute at manufacturable tolerances, from a 31% baseline in early 2016, with a predictive combined formulation-and-device model at 84% of variance explained.",
  "The R&D boundary for the main CAL-204 ratio-control question closed with the August 2018 tolerance study, which confirmed the solution survives production variation.",
  "Open and carried forward as a distinct lifecycle question: ratio control at lower device resistance (19% span at 40% lower resistance), which is where FY2019 work is directed.",
  "Excluded: production tooling qualification, commercial scale validation batches, launch-market packaging, and the market-extension regulatory submissions prepared during the year.",
 ],
)

STAGE[("VEL-2016-003", 2019)] = ("The project's final substantial year, focused on the lifecycle questions left open "
 "in 2018: ratio control at lower device resistance and the paediatric presentation. The low-resistance span was "
 "brought from 19% to 12% but never to target, and the paediatric variant was reframed around a different "
 "formulation approach before the project was closed down to a maintenance level.")
DETAIL[("VEL-2016-003", 2019)] = dict(
 dates="Continuing, full year; project reduced to maintenance at the end of 2019 and closed in FY2020.",
 baseline_facts=[
  "Position entering FY2019: the main ratio-control advance was complete, with a 9.7% span at nominal resistance and a validated tolerance window of plus or minus 0.05 mm (August 2018).",
  "The open question was ratio control at reduced device resistance: a 40% reduction gave a 19% span in November 2018, showing resistance and de-agglomeration energy did not decouple.",
  "The combined formulation-and-device model explained 84% of variance but had been built only at nominal resistance, so its extrapolation to low resistance was untested and in fact proved poor.",
  "Published inhalation literature in 2018-19 offered no low-resistance device achieving two-active ratio control; paediatric inhaled combinations of the period used separate inhalers.",
  "Paediatric inspiratory profiles were available from the literature but Veltrane had no in-house measurements for the relevant age range at the start of the year.",
  "Carrier supply for the surface-treated grade had been qualified from a single source in 2018, which limited the formulation options available for a low-resistance redesign.",
 ],
 advance_facts=[
  "Target: plus or minus 12% ratio span at 40% reduced device resistance across 15 to 60 litres per minute, the range relevant to paediatric and severely obstructed use.",
  "Target: establish whether the de-agglomeration energy lost to lower resistance can be recovered from the formulation side, through carrier or fines engineering, rather than from the device.",
  "Target: extend the predictive model across the resistance range, which would make it a general design tool rather than one calibrated to a single device.",
 ],
 uncertainties=[
  {"uncertainty": "Whether de-agglomeration energy lost by lowering device resistance can be recovered from powder engineering without losing the ratio control achieved in 2018.",
   "why_not_readily_deducible": "The two sources of energy act on different length scales; whether they are additive, substitutable or interfering was not established by any published work."},
  {"uncertainty": "Whether the 2018 model extrapolates across device resistance.",
   "why_not_readily_deducible": "The model's geometry terms were fitted at a single resistance; extrapolation behaviour of such empirical models was unpredictable."},
  {"uncertainty": "Whether paediatric inspiratory profiles, which have lower peak flow but different acceleration, change the ratio behaviour independently of peak flow.",
   "why_not_readily_deducible": "Acceleration effects on de-agglomeration had not been separated from peak-flow effects in any published study."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Measured ratio span against device resistance in five steps from nominal to minus 50%, using the production formulation.", "result": "Span rose monotonically from 9.7% to 23%; the model predicted 14% at minus 50%, so extrapolation failed by 9 percentage points."},
  {"date": "April 2019", "activity": "Formulation-side energy recovery: fines content, fines species and a ternary agent, 21 blends at minus 40% resistance.", "result": "A ternary agent at 1.5% w/w reduced span from 19% to 14% but cut total fine-particle dose by 11%; fines engineering alone gave 17%."},
  {"date": "June 2019", "activity": "Acceleration study using profile-controlled breath simulation at matched peak flows but three acceleration rates.", "result": "Acceleration changed span by up to 5 percentage points independently of peak flow - a mechanism not previously separated, and a genuine finding for the field."},
  {"date": "August 2019", "activity": "Combined low-resistance design: ternary agent plus a revised bypass ratio informed by the acceleration finding, 7 prototypes.", "result": "Best combination 12.3% span at minus 40% resistance across 15 to 60 litres per minute - at the edge of the year's target."},
  {"date": "September 2019", "activity": "Paediatric profile measurement in 18 children aged 6 to 11 at an investigator site.", "result": "Peak flows 18 to 52 litres per minute with accelerations higher than adult obstructed profiles; the measured distribution shifted the relevant test conditions."},
  {"date": "October 2019", "activity": "Re-test of the best combination against the measured paediatric profiles.", "result": "Span 15.8%, worse than the 12.3% achieved against the assumed profiles, because of the higher accelerations. The target was not met against real profiles."},
  {"date": "December 2019", "activity": "Portfolio review in the context of the respiratory franchise wind-down.", "result": "Decision recorded: the paediatric presentation would be pursued through a different formulation route under the oral suspension and formulation projects, and this project reduced to a maintenance level. Model extended across resistance to 79% of variance explained."},
 ],
 outcome_and_boundary=[
  "Resolved: the acceleration mechanism, separated from peak flow for the first time (up to 5 percentage points of span), and the energy-recovery question answered in part, with formulation able to recover roughly half of what the device gives up.",
  "Not resolved: the low-resistance ratio-control target against real paediatric profiles (15.8% against a 12% target).",
  "The project's R&D boundary effectively closed with the December 2019 review; FY2020 carries only a residual closing-out of the low-resistance dataset and no new experimental programme.",
  "Excluded: all commercial lifecycle activity, including market-extension filings, the second-source carrier qualification undertaken for supply-security reasons, and label-variation work.",
 ],
)

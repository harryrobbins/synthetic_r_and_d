# -*- coding: utf-8 -*-
"""Module 1b: remaining 2016-2019 small-molecule, respiratory and cross-cutting
detailed projects, plus the ARDENT-1 clinical chain 2017-2021."""

from vel_mod1 import (BLURB, STAGE, DETAIL, PEOPLE, FIELD, VARGA, NAND, FERRIER,
                      BARR, ASTB, OYEL, DESH, KINV, MARCH, OKWU, VELL)

TREL = "Dr Hamish Treloar, Head of Antiviral Research (competent professional)"
CALD = "Dr Ines Calderon-Brett, Head of Clinical Data Science (competent professional)"
LIND = "Dr Tobias Lindqvist, Head of Bioprocess Sciences (competent professional)"

# ---------------------------------------------------------------- VEL-2016-004
BLURB["VEL-2016-004"] = ("Discovery of a locally acting inhaled anti-inflammatory (CALDER-X) with high lung "
 "retention and minimal systemic exposure, to follow the bronchodilator franchise.")
PEOPLE["VEL-2016-004"] = [NAND, VARGA, FERRIER, OYEL, ASTB]
FIELD["VEL-2016-004"] = ("Chemistry and biology: medicinal chemistry and respiratory pharmacology - lung-retained "
 "inhaled anti-inflammatory agents")

STAGE[("VEL-2016-004", 2016)] = ("First full discovery year. The target product profile required lung retention "
 "beyond 12 hours with systemic exposure below 2% of the delivered dose, which no published inhaled "
 "anti-inflammatory achieved. Three chemotypes were profiled; the best gave 4.5 hours' retention with 9% systemic "
 "exposure, so both halves of the profile were missed.")
DETAIL[("VEL-2016-004", 2016)] = dict(
 dates="Opened January 2016; continuing at year end.",
 baseline_facts=[
  "Inhaled anti-inflammatory agents available or published in 2015-16 showed lung residence times of 2 to 6 hours and systemic exposure of 8 to 30% of delivered dose, so once-daily local action was not achievable with them.",
  "Lung retention in the published literature was engineered mainly by basicity and lipophilicity, which also drive systemic absorption: the two requirements were known to oppose each other.",
  "No validated in vitro model predicted lung retention; published correlations between physicochemical properties and retention had R-squared values of about 0.3 to 0.5.",
  "Veltrane's 2015 screening cascade identified three chemotypes with the required primary pharmacology but no retention data existed for any of them.",
  "In vivo lung retention measurement in-house required terminal sampling, limiting throughput to about 8 compounds a quarter.",
  "Systemic exposure of inhaled drugs was known to be dominated by the swallowed fraction in some cases and by pulmonary absorption in others, and which dominated for these chemotypes was unknown.",
 ],
 advance_facts=[
  "Target: lung residence above 12 hours with systemic exposure below 2% of delivered dose, beyond anything published for the class.",
  "Target: an in vitro or ex vivo retention model predicting in vivo retention with R-squared above 0.8, enabling design rather than trial and error.",
  "The advance is in the field: separating lung retention from systemic absorption for this pharmacology would be new capability, not a reformulation of a known agent.",
 ],
 uncertainties=[
  {"uncertainty": "Whether lung retention and systemic exposure can be separated at all for this pharmacology, given that both are driven by basicity and lipophilicity.",
   "why_not_readily_deducible": "The published correlations treat the two as coupled; whether a different retention mechanism exists was unknown."},
  {"uncertainty": "Which retention mechanism operates for these chemotypes: tissue binding, lysosomal trapping or dissolution-limited residence.",
   "why_not_readily_deducible": "The three mechanisms predict similar whole-lung profiles and had to be separated by specialised experiments that did not exist in validated form."},
  {"uncertainty": "Whether a tractable in vitro surrogate for retention exists.",
   "why_not_readily_deducible": "Published surrogates explained under half the variance; the failure mode was not understood."},
 ],
 work_chronology=[
  {"date": "March 2016", "activity": "Profiled the three chemotypes for primary potency, basicity and lipophilicity; 34 compounds.", "result": "All three chemotypes gave potency under 20 nM; measured lipophilicity spanned 2.1 to 4.8 log units."},
  {"date": "May 2016", "activity": "First in vivo lung retention study, 6 compounds.", "result": "Retention 1.1 to 4.5 hours; systemic exposure 9 to 24%. Best compound 4.5 hours at 9%, far from both targets."},
  {"date": "July 2016", "activity": "Mechanism separation: lysosomal trapping assay, isolated perfused lung and a dissolution-rate measurement on micronised material.", "result": "Dissolution-limited residence accounted for most of the retention in chemotype B (correlation 0.81) but not in A or C, so the mechanisms differ by chemotype - the key finding."},
  {"date": "September 2016", "activity": "Chemotype B optimisation towards slower dissolution via salt and crystal-form selection, 19 compounds.", "result": "Retention improved to 8.2 hours but systemic exposure rose to 14%, as the slowly dissolving material was cleared by mucociliary transport and swallowed."},
  {"date": "October 2016", "activity": "Quantified the swallowed fraction using a charcoal-block study.", "result": "Swallowed fraction accounted for 71% of systemic exposure in the chemotype B series: the dominant route identified, redirecting design to first-pass metabolism rather than permeability."},
  {"date": "December 2016", "activity": "In vitro surrogate build: a dissolution-plus-binding composite model regressed on 23 in vivo results.", "result": "R-squared 0.62, short of the 0.8 target but usable for triage. Year end: best profile 8.2 hours at 14%."},
 ],
 outcome_and_boundary=[
  "Resolved: the retention mechanisms were separated by chemotype, and the swallowed fraction identified as 71% of systemic exposure - which redirected the design strategy.",
  "Not resolved: the 12-hour and 2% targets (best 8.2 hours at 14%), and the in vitro surrogate (R-squared 0.62 against 0.8).",
  "Carried into FY2017: designing high first-pass metabolism into the chemotype B series to suppress the swallowed contribution.",
  "Excluded: general screening-cascade maintenance (claimed under the screening project) and the external competitor-landscape review.",
 ],
)

STAGE[("VEL-2016-004", 2017)] = ("Designing high first-pass metabolism into the chemotype B series cut systemic "
 "exposure from 14% to 4.1% while retention improved to 11 hours. The in vitro surrogate reached an R-squared of "
 "0.78. The remaining problem was a metabolite with its own pharmacological activity.")
DETAIL[("VEL-2016-004", 2017)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2017: best profile 8.2 hours lung retention with 14% systemic exposure, of which 71% was shown to come from the swallowed fraction (October 2016).",
  "Retention in chemotype B was shown to be dissolution-limited (correlation 0.81), unlike chemotypes A and C.",
  "The in vitro composite surrogate explained 62% of in vivo retention variance at the end of 2016.",
  "The design strategy entering the year - deliberately engineering high hepatic first-pass extraction to suppress the swallowed contribution - had no published precedent for inhaled anti-inflammatories of this class.",
  "In-house metabolite identification capability had been extended in 2016 and could resolve metabolites down to about 2% of parent.",
  "No information existed on whether first-pass metabolites of the series would themselves be pharmacologically active.",
 ],
 advance_facts=[
  "Target: systemic exposure below 2% of delivered dose with retention above 12 hours, through designed first-pass extraction - a design strategy not described for the class.",
  "Target: in vitro surrogate at R-squared above 0.8 on prospective prediction.",
  "Target: demonstrate that metabolites formed on first pass are pharmacologically inactive, so that suppressing parent exposure genuinely removes systemic activity.",
 ],
 uncertainties=[
  {"uncertainty": "Whether high first-pass extraction can be engineered without compromising stability of the drug in lung tissue, where the same enzymes are present at lower levels.",
   "why_not_readily_deducible": "Lung enzymatic activity for the relevant pathway had not been quantified for these substrates and could not be inferred from hepatic data."},
  {"uncertainty": "Whether the first-pass metabolites retain pharmacological activity, which would defeat the whole strategy.",
   "why_not_readily_deducible": "The metabolites had not been made or tested; their structures were unknown until identified."},
  {"uncertainty": "Whether dissolution-limited retention remains predictable once crystal form is manipulated for metabolic reasons.",
   "why_not_readily_deducible": "Crystal form, dissolution and metabolism had never been varied together; interaction effects were unknown."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Introduced ester and amide handles designed for rapid hepatic cleavage, 28 compounds.", "result": "First-pass extraction rose from 42% to 88% in the best subset; systemic parent exposure fell to 5.6%."},
  {"date": "April 2017", "activity": "Lung tissue stability of the same compounds, using lung homogenate and precision-cut slices.", "result": "Three of 28 were cleaved in lung tissue (losing retention); the remaining 25 were stable, showing the hepatic and pulmonary pathways could be separated."},
  {"date": "June 2017", "activity": "Metabolite identification and synthesis of the three major first-pass metabolites; pharmacological testing.", "result": "Two were inactive; one retained 14% of parent potency with a long plasma half-life - a new liability discovered."},
  {"date": "August 2017", "activity": "Redesign to avoid the active-metabolite pathway, 23 compounds.", "result": "Best compound: retention 11 hours, systemic parent exposure 4.1%, active metabolite below the limit of quantification."},
  {"date": "September 2017", "activity": "Prospective test of the in vitro surrogate on 12 new compounds.", "result": "R-squared 0.78 prospectively; the surrogate was adopted for triage, narrowly missing the 0.8 target."},
  {"date": "November 2017", "activity": "Crystal-form and dissolution interaction study on the three best compounds, 4 forms each.", "result": "Form changed retention by up to 3.4 hours independently of molecular structure; the interaction was real and had to be controlled by form selection."},
  {"date": "December 2017", "activity": "Year-end review and candidate-criteria setting.", "result": "Best profile 11 hours at 4.1%; both targets approached but not met. Candidate criteria fixed for 2018 at 12 hours and 2.5%."},
 ],
 outcome_and_boundary=[
  "Resolved: hepatic and pulmonary metabolic stability shown to be separable; the active-metabolite liability identified and designed out; the crystal-form interaction quantified.",
  "Not resolved: the systemic exposure target (4.1% against 2 to 2.5%).",
  "Carried into FY2018: closing the systemic exposure gap and selecting a candidate.",
  "Excluded: process chemistry scale-up for toxicology supply, which is claimed under the chemical development projects.",
 ],
)

STAGE[("VEL-2016-004", 2018)] = ("The series reached the candidate criteria in October 2018 - 13 hours' retention "
 "at 2.3% systemic exposure - but a 14-day inhaled toxicology study showed a local tolerability finding at the top "
 "dose that could not be attributed to the primary pharmacology, leaving candidate selection unresolved at year end.")
DETAIL[("VEL-2016-004", 2018)] = dict(
 dates="Continuing, full year; candidate decision deferred at the December 2018 review.",
 baseline_facts=[
  "Position entering FY2018: best profile 11 hours lung retention, 4.1% systemic parent exposure, active metabolite below quantification (November 2017).",
  "Candidate criteria fixed in December 2017: retention above 12 hours and systemic exposure below 2.5%.",
  "The in vitro retention surrogate predicted prospectively at R-squared 0.78 and was in routine triage use.",
  "Crystal form was known to change retention by up to 3.4 hours independently of structure, so form had to be fixed before any in vivo comparison.",
  "No inhaled toxicology data existed for the series beyond single-dose tolerance; the 14-day study was the first repeat-dose exposure.",
  "Published inhaled anti-inflammatory agents of the period still reported retention under 8 hours, so the series was ahead of the public state of the art on retention.",
 ],
 advance_facts=[
  "Target: meet the candidate criteria (above 12 hours, below 2.5%) in a form-controlled comparison, which no published agent of the class achieves.",
  "Target: establish that local tolerability at the lung surface is driven by exposure to the primary pharmacology rather than by the retention mechanism itself.",
  "Target: extend the in vitro surrogate to predict the duration of pharmacological effect, not only drug residence.",
 ],
 uncertainties=[
  {"uncertainty": "Whether very high lung retention produces local tissue effects unrelated to the intended pharmacology.",
   "why_not_readily_deducible": "No agent of the class had achieved this residence, so there was no precedent; the mechanism of any finding would have to be established from scratch."},
  {"uncertainty": "Whether pharmacological effect duration tracks drug residence, or saturates earlier.",
   "why_not_readily_deducible": "Required a pharmacodynamic model that did not exist for this target in the lung."},
  {"uncertainty": "Whether the form-controlled comparison would reproduce the retention gains seen with mixed forms.",
   "why_not_readily_deducible": "Form effects of up to 3.4 hours meant earlier rankings were potentially artefacts."},
 ],
 work_chronology=[
  {"date": "February 2018", "activity": "Form-controlled in vivo comparison of the six best compounds in a single selected crystal form.", "result": "Ranking changed from the 2017 order: two compounds previously ranked third and fifth were now first and second, confirming earlier rankings had been confounded by form."},
  {"date": "April 2018", "activity": "Final optimisation round, 17 compounds, targeting the systemic exposure gap.", "result": "Best compound: retention 12.6 hours, systemic exposure 2.8%."},
  {"date": "June 2018", "activity": "Pharmacodynamic duration study using a local challenge model.", "result": "Effect duration 16 hours, longer than drug residence predicted - evidence of a durable target effect, extending the surrogate's usefulness."},
  {"date": "August 2018", "activity": "Two further analogues with an additional metabolic handle.", "result": "Retention 13.1 hours, systemic exposure 2.3%: candidate criteria met in October after confirmation."},
  {"date": "October 2018", "activity": "14-day inhaled repeat-dose toxicology study at three exposures.", "result": "Local tolerability finding (an inflammatory cell infiltrate) at the top exposure, roughly 40-fold over the projected clinical exposure. Not seen at lower doses; cause unidentified."},
  {"date": "November 2018", "activity": "Mechanistic follow-up: excipient control, vehicle control and a structurally unrelated comparator at matched lung exposure.", "result": "Finding reproduced with the structurally unrelated comparator at matched exposure, suggesting a retention-related rather than chemotype-related mechanism - a significant and unwelcome result."},
  {"date": "December 2018", "activity": "Candidate review.", "result": "Candidate decision deferred pending mechanistic work; the criteria were met on the pharmacokinetic profile but the tolerability mechanism was unresolved."},
 ],
 outcome_and_boundary=[
  "Resolved: the candidate pharmacokinetic criteria (13.1 hours retention at 2.3% systemic exposure), form confounding, and effect-duration behaviour.",
  "Not resolved: the mechanism of the local tolerability finding, which the November study suggested is linked to high lung retention as such rather than to the chemotype.",
  "Carried into FY2019: the retention-related tolerability mechanism and candidate selection.",
  "Excluded: toxicology study report preparation for regulatory purposes and the supply campaign for the planned clinical batches.",
 ],
)

STAGE[("VEL-2016-004", 2019)] = ("The project's final year. Mechanistic work in the spring attributed the local "
 "finding to particle persistence rather than to the pharmacology, and a lower-dose, faster-dissolving design met "
 "both the efficacy and tolerability requirements, allowing candidate selection in September 2019. The candidate "
 "was then not funded onward in the respiratory wind-down, and the project closed.")
DETAIL[("VEL-2016-004", 2019)] = dict(
 dates="Continuing to candidate selection September 2019 and project closure December 2019. Final year.",
 baseline_facts=[
  "Position entering FY2019: candidate pharmacokinetic criteria met (13.1 hours, 2.3%), but a local inflammatory finding at 40-fold exposure was reproduced with a structurally unrelated comparator at matched lung exposure (November 2018).",
  "That reproduction pointed to a mechanism related to high retention itself, not to the chemotype, which if true would limit the entire design strategy.",
  "The in vitro surrogate predicted retention at R-squared 0.78 and effect duration had been shown to outlast drug residence (16 hours against 13).",
  "No published work addressed local tolerability of inhaled agents with residence above 12 hours, because no such agent existed.",
  "Dissolution rate, crystal form and retention were known to interact, with form alone worth up to 3.4 hours.",
  "The respiratory franchise was under portfolio review from the first quarter of 2019, with a decision expected in the second half.",
 ],
 advance_facts=[
  "Target: establish the mechanism of the local finding and whether it can be separated from the retention that the programme depends on.",
  "Target: a design that holds effect duration above 12 hours while removing the persistence-related finding, which would resolve the strategy-level question for the class.",
  "Target: a candidate selected on a complete profile including 28-day tolerability.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the local finding is caused by persistent undissolved particles or by prolonged tissue exposure to dissolved drug.",
   "why_not_readily_deducible": "Both rise together in a dissolution-limited system; separating them required designing material with fast dissolution but long effect, which the team did not know to be possible."},
  {"uncertainty": "Whether effect duration can be maintained if dissolution is accelerated, given that retention was dissolution-limited by design.",
   "why_not_readily_deducible": "Depended on whether the durable effect seen in June 2018 was target-driven or exposure-driven, which was unresolved."},
  {"uncertainty": "Whether the finding would appear in a longer study at clinically relevant exposure.",
   "why_not_readily_deducible": "28-day behaviour could not be extrapolated from 14-day data for a persistence mechanism."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Mechanism separation: matched-exposure comparison of a fast-dissolving solution formulation against the micronised suspension.", "result": "The solution formulation produced no inflammatory finding at matched total exposure; the finding was attributed to particle persistence, not dissolved-drug exposure. The strategy-level question was answered favourably."},
  {"date": "April 2019", "activity": "Designed faster-dissolving material with a target effect duration above 12 hours, exploiting the durable target effect; 11 formulations.", "result": "Two formulations gave effect duration 13 to 14 hours with drug residence only 6 hours, decoupling effect from residence."},
  {"date": "June 2019", "activity": "28-day inhaled toxicology on the best fast-dissolving formulation.", "result": "No local finding at any exposure up to 55-fold over projected clinical exposure; the liability was removed."},
  {"date": "July 2019", "activity": "Confirmatory pharmacology and exposure characterisation.", "result": "Systemic exposure 1.9%, below the original 2% ambition; effect duration 13.6 hours."},
  {"date": "September 2019", "activity": "Candidate selection review, 12 September 2019.", "result": "CALDER-X candidate selected. The programme's scientific objective - 12-hour local action with systemic exposure below 2% - was achieved, having been shown impossible for the class in 2016."},
  {"date": "November 2019", "activity": "Knowledge codification: design rules for decoupling effect duration from particle persistence written up for internal use.", "result": "Rules validated retrospectively against 61 in vivo datasets, predicting effect duration within 2.1 hours."},
  {"date": "December 2019", "activity": "Portfolio decision in the respiratory review.", "result": "The candidate was not funded into development; the project closed. The design rules were retained and later reused in the thermostable and paediatric formulation work."},
 ],
 outcome_and_boundary=[
  "Resolved: all remaining uncertainties. The local finding was attributed to particle persistence and designed out; effect duration was decoupled from drug residence; the candidate criteria were exceeded (1.9% systemic exposure, 13.6 hours effect).",
  "R&D ended with the codification of the design rules in November 2019; the project closed at the December 2019 portfolio review.",
  "Excluded: the regulatory gap analysis prepared for the deferred development plan and the commercial assessment that informed the portfolio decision.",
  "No further cost is claimed on this project after FY2019.",
 ],
)

# ---------------------------------------------------------------- VEL-2016-005
BLURB["VEL-2016-005"] = ("Dry-powder aerosolisation and device science: the relationship between carrier particle "
 "morphology, blend processing and device airflow geometry and the fine-particle dose delivered at low inspiratory "
 "effort. A long-running platform project whose question changes as each is answered.")
PEOPLE["VEL-2016-005"] = [FERRIER, BARR, KINV]
FIELD["VEL-2016-005"] = ("Engineering and chemistry: aerosol science and powder technology - carrier-based "
 "dry-powder aerosolisation at low inspiratory effort")

STAGE[("VEL-2016-005", 2016)] = ("The platform's 2016 question was how carrier particle morphology sets the "
 "fine-particle fraction at low inspiratory effort. Rugosity and fines content were systematically varied; the "
 "fine-particle fraction at 30 litres per minute rose from 18% to 26%, with a predictive model explaining 58% of "
 "variance.")
DETAIL[("VEL-2016-005", 2016)] = dict(
 dates="Platform project, full year; question for 2016: carrier morphology and fine-particle fraction at low flow.",
 baseline_facts=[
  "Published carrier-based dry-powder formulations in 2016 delivered fine-particle fractions of 15 to 25% at compendial flow (60 litres per minute) and typically under 18% at 30 litres per minute.",
  "Carrier morphology was described qualitatively in the literature; quantitative relationships to fine-particle fraction had R-squared values below 0.4.",
  "Veltrane's marketed inhaler delivered 17.5% fine-particle fraction at 30 litres per minute, measured in-house in 2015.",
  "Available characterisation methods measured rugosity and specific surface area but not the length scale of surface features, which was suspected to matter.",
  "Published de-agglomeration theory treated the carrier surface as uniform, which contradicted microscopy of real carrier lots.",
  "No carrier supplier offered material with controlled rugosity at constant particle size distribution in 2016.",
 ],
 advance_facts=[
  "Target: fine-particle fraction above 25% at 30 litres per minute, beyond the published range for carrier-based systems.",
  "Target: a quantitative model relating measurable carrier surface descriptors to fine-particle fraction, explaining more than 75% of variance, which would be a new design capability.",
  "Target: a characterisation method resolving surface feature length scale, since existing descriptors demonstrably failed.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the length scale of carrier surface features, rather than overall rugosity, governs drug detachment.",
   "why_not_readily_deducible": "No method existed to measure the length scale on real carriers, so the hypothesis could not be tested without first developing the measurement."},
  {"uncertainty": "Whether high fine-particle fraction at low flow is achievable without making the blend unstable to handling and transport.",
   "why_not_readily_deducible": "The trade-off between weak adhesion and blend robustness had no quantitative description in the literature."},
  {"uncertainty": "Whether the processes that generate favourable surfaces can be controlled reproducibly at all.",
   "why_not_readily_deducible": "Surface modification of carrier materials was an immature art with no published process windows."},
 ],
 work_chronology=[
  {"date": "February 2016", "activity": "Developed a profilometry and image-analysis method giving a surface feature length-scale distribution.", "result": "Method resolved features from 0.3 to 40 micrometres with repeatability of 7%; nine commercial carrier lots characterised and found to differ by a factor of 4 in the 1 to 5 micrometre band."},
  {"date": "April 2016", "activity": "Correlated fine-particle fraction at 30 litres per minute with both overall rugosity and the length-scale bands across the nine lots.", "result": "The 1 to 5 micrometre band correlated at R-squared 0.66, overall rugosity only 0.33, supporting the length-scale hypothesis."},
  {"date": "June 2016", "activity": "Blend robustness testing: vibration and drop testing of six blends spanning the fine-particle range.", "result": "The two highest fine-particle blends lost 19 and 23% of their fine-particle dose after transport simulation; the trade-off was quantified for the first time."},
  {"date": "August 2016", "activity": "Trialled three surface-modification processes (mechanofusion, controlled sieving, solvent conditioning) on one carrier lot.", "result": "Mechanofusion increased the 1 to 5 micrometre band by 60% and raised fine-particle fraction to 26% at 30 litres per minute; process reproducibility across five runs was 11% relative standard deviation, too variable for development."},
  {"date": "October 2016", "activity": "Blend robustness of the mechanofused material.", "result": "Loss of 8% after transport simulation - better than the untreated high-fine-particle blends, resolving part of the trade-off."},
  {"date": "December 2016", "activity": "Model build on 27 blend-carrier combinations.", "result": "Model explained 58% of variance, short of the 75% target; the unexplained variance tracked blend process energy, which was not in the model."},
 ],
 outcome_and_boundary=[
  "Resolved: the length-scale hypothesis was supported (R-squared 0.66 against 0.33 for rugosity); the robustness trade-off was quantified; 26% fine-particle fraction at 30 litres per minute was achieved, above the published range.",
  "Not resolved: process reproducibility of surface modification (11% relative standard deviation) and the predictive model (58% against 75%).",
  "Carried into FY2017: blend process energy as a model term, and reproducible surface modification.",
  "Excluded: routine quality-control testing of marketed product batches, and carrier supplier audits.",
 ],
)

STAGE[("VEL-2016-005", 2017)] = ("The platform's question moved to blend process scale-up, after 2016 showed "
 "unexplained variance tracking process energy. Specific energy input was established as the governing variable, "
 "the model reached 81% of variance explained, and surface-modification reproducibility was brought to 4%.")
DETAIL[("VEL-2016-005", 2017)] = dict(
 dates="Platform project, full year; question for 2017: blend process energy and scale-up of surface modification.",
 baseline_facts=[
  "Position entering FY2017: 26% fine-particle fraction at 30 litres per minute achieved with mechanofused carrier; model explaining 58% of variance with residuals tracking blend process energy; surface modification reproducible only to 11% relative standard deviation.",
  "The 1 to 5 micrometre surface feature band had been shown to govern detachment (R-squared 0.66) using the in-house profilometry method developed in February 2016.",
  "Published blend scale-up guidance of the period relied on geometric similarity and tip-speed matching, which the company's own 2016 data for the bronchodilator had already shown to fail.",
  "No published work related specific energy input to fine-particle fraction quantitatively.",
  "Mechanofusion equipment at pilot scale differed in geometry from the laboratory unit, with an unknown effect on surface features.",
  "Blend robustness after transport simulation had been improved to 8% fine-particle loss with mechanofused carrier.",
 ],
 advance_facts=[
  "Target: a model including process energy terms explaining more than 80% of fine-particle fraction variance, valid across two blender scales.",
  "Target: surface modification reproducible to under 5% relative standard deviation on the 1 to 5 micrometre band, which the published art did not approach.",
  "Target: hold 26% fine-particle fraction at 30 litres per minute at 10 kg scale.",
 ],
 uncertainties=[
  {"uncertainty": "Whether specific energy input is the governing variable across blender geometries, or whether shear distribution matters independently.",
   "why_not_readily_deducible": "Measuring shear distribution inside a powder blender was not possible with available instrumentation; the question had to be approached by designed experiment."},
  {"uncertainty": "Whether mechanofusion surface features scale with equipment geometry.",
   "why_not_readily_deducible": "The mechanism of surface feature creation was not understood even qualitatively, so scaling could not be predicted."},
  {"uncertainty": "Whether the transport robustness gains survive at larger blend mass, where consolidation stresses are higher.",
   "why_not_readily_deducible": "Consolidation effects on weakly adhered drug were undocumented."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Instrumented both blenders for torque and specific energy; replicated six blends at matched specific energy and at matched tip speed.", "result": "Matched specific energy reproduced fine-particle fraction within 1.3 percentage points; matched tip speed differed by 4.8. Specific energy established as the governing variable."},
  {"date": "April 2017", "activity": "Designed experiment varying specific energy over a fivefold range at three carrier rugosity levels, 24 blends.", "result": "Interaction between energy and rugosity confirmed: optimal energy fell as rugosity rose. Fine-particle fraction peaked at 28%."},
  {"date": "June 2017", "activity": "Mechanofusion scale-up trials at 2 and 10 kg with process mapping.", "result": "Feature creation scaled with tip speed and residence time together; a process window gave 4.2% relative standard deviation on the 1 to 5 micrometre band across six runs, meeting the reproducibility target."},
  {"date": "August 2017", "activity": "10 kg blend confirmation using the scaled mechanofused carrier.", "result": "Fine-particle fraction 26.8% at 30 litres per minute, holding the laboratory result at scale."},
  {"date": "October 2017", "activity": "Consolidation study: blends stored under 4 kg of head load for 8 weeks, then transport simulated.", "result": "Fine-particle loss 13% against 8% unconsolidated: consolidation partly undid the robustness gain, a new problem for larger containers."},
  {"date": "December 2017", "activity": "Model rebuild with energy, rugosity and interaction terms on 63 datasets.", "result": "Model explained 81% of variance and predicted eight held-out blends within 1.9 percentage points, meeting the target."},
 ],
 outcome_and_boundary=[
  "Resolved: specific energy input established as the governing scale-up variable; surface modification reproducible to 4.2%; model at 81% of variance; 26.8% fine-particle fraction held at 10 kg scale.",
  "Not resolved and newly identified: consolidation under head load erodes blend robustness (13% fine-particle loss against 8%).",
  "Carried into FY2018: consolidation behaviour and its mitigation.",
  "Excluded: routine blend release testing and the engineering installation of the pilot mechanofusion unit.",
 ],
)

STAGE[("VEL-2016-005", 2018)] = ("With scale-up resolved, the platform turned to consolidation behaviour under head "
 "load, which had eroded blend robustness in 2017. A ternary-agent approach cut consolidated fine-particle loss from "
 "13% to 5%, and the mechanism was shown to be drug redistribution rather than compaction.")
DETAIL[("VEL-2016-005", 2018)] = dict(
 dates="Platform project, full year; question for 2018: consolidation and blend robustness.",
 baseline_facts=[
  "Position entering FY2018: fine-particle fraction 26.8% at 30 litres per minute at 10 kg scale; model explaining 81% of variance; consolidated blends lost 13% of fine-particle dose after transport simulation against 8% unconsolidated (October 2017).",
  "Specific energy input had been established as the governing scale-up variable and surface modification was reproducible to 4.2% relative standard deviation.",
  "Published literature treated blend segregation and fine-particle loss as a single phenomenon; the distinction between compaction and drug redistribution was not made.",
  "Available measurement of drug distribution on carrier surfaces was destructive and low throughput, about 12 samples a week.",
  "Ternary agents were described in the published literature as fine-particle enhancers, with no reported effect on consolidation robustness.",
  "Commercial container sizes under consideration implied head loads up to 6 kg, above the 4 kg tested in 2017.",
 ],
 advance_facts=[
  "Target: consolidated fine-particle loss below 6% at 6 kg head load over 12 weeks, which no published formulation demonstrated.",
  "Target: establish whether consolidation loss is caused by compaction of agglomerates or by redistribution of drug into carrier surface features, since the two require opposite formulation responses.",
  "Target: a non-destructive or higher-throughput method for drug distribution on carriers.",
 ],
 uncertainties=[
  {"uncertainty": "Whether consolidation loss arises from compaction or from drug migrating into surface features over time.",
   "why_not_readily_deducible": "Both produce the same measured fine-particle loss; distinguishing them required spatially resolved measurement that did not exist at usable throughput."},
  {"uncertainty": "Whether a ternary agent can block redistribution without reducing initial fine-particle fraction.",
   "why_not_readily_deducible": "Ternary agents act by occupying the same high-energy sites that drive detachment, so a loss of initial performance was expected but its size was unknown."},
  {"uncertainty": "Whether 12-week behaviour can be predicted from accelerated consolidation.",
   "why_not_readily_deducible": "No kinetic model existed for surface redistribution in powder blends."},
 ],
 work_chronology=[
  {"date": "February 2018", "activity": "Developed a higher-throughput drug distribution method using automated Raman mapping.", "result": "Throughput rose from 12 to 60 samples a week with spatial resolution of 2 micrometres; validated against the destructive method with 0.91 correlation."},
  {"date": "April 2018", "activity": "Time-resolved mapping of consolidated blends at 0, 2, 4, 8 and 12 weeks.", "result": "Drug occupancy of the 1 to 5 micrometre features rose from 31% to 58% over 12 weeks while agglomerate size was unchanged: redistribution confirmed, compaction excluded."},
  {"date": "June 2018", "activity": "Ternary agent screen: five agents at three levels, 18 blends, consolidated and unconsolidated.", "result": "Best agent cut 12-week consolidated loss from 13% to 7% with an initial fine-particle fraction penalty of 1.4 percentage points."},
  {"date": "August 2018", "activity": "Optimisation of the best agent's particle size and level, 14 blends.", "result": "Consolidated loss 5.1% at 6 kg head load with an initial fine-particle penalty of 0.8 percentage points: target met."},
  {"date": "October 2018", "activity": "Kinetic study of redistribution at three temperatures to build a predictive model.", "result": "Redistribution followed a diffusion-like law with an activation energy of 42 kilojoules per mole; 12-week behaviour predictable from 3-week accelerated data within 1.2 percentage points."},
  {"date": "December 2018", "activity": "Year-end platform review; model updated to include consolidation terms.", "result": "Combined model explaining 83% of variance across initial and consolidated performance; the 2019 question set as low-resistance device behaviour, following the bronchodilator project's finding."},
 ],
 outcome_and_boundary=[
  "Resolved: the mechanism of consolidation loss (drug redistribution, not compaction), a mitigation meeting the 6% target at 6 kg head load, a predictive kinetic model, and a 5-fold throughput gain in distribution measurement.",
  "Not resolved, and the subject of FY2019: aerosolisation at substantially lower device resistance.",
  "Excluded: container and closure component sourcing, commercial packaging line trials, and stability storage for registration.",
 ],
)

STAGE[("VEL-2016-005", 2019)] = ("Following the bronchodilator project's finding that inspiratory acceleration "
 "matters independently of peak flow, the platform characterised aerosolisation under realistic breath profiles "
 "rather than square-wave flows. Acceleration was shown to change fine-particle fraction by up to 6 percentage "
 "points, and a profile-aware model reached 80% of variance explained.")
DETAIL[("VEL-2016-005", 2019)] = dict(
 dates="Platform project, full year; question for 2019: breath profile realism and low-resistance behaviour.",
 baseline_facts=[
  "Position entering FY2019: combined model explaining 83% of variance for square-wave flow conditions; consolidated fine-particle loss controlled to 5.1% at 6 kg head load; fine-particle fraction 26.8% at 30 litres per minute.",
  "The bronchodilator project had shown in June 2019 that inspiratory acceleration changes delivered dose ratio by up to 5 percentage points independently of peak flow - a finding that implied all square-wave characterisation was incomplete.",
  "Compendial and published methods of the period used square-wave flow; profile-controlled breath simulators existed but were not used for formulation ranking anywhere in the published literature.",
  "Low-resistance device behaviour was poorly characterised: a 40% resistance reduction had raised ratio span to 19% in the bronchodilator project in late 2018.",
  "Paediatric and severely obstructed inspiratory profiles measured in-house in September 2019 showed higher accelerations than adult obstructed profiles.",
  "The platform's model had no term for acceleration or for the time course of flow.",
 ],
 advance_facts=[
  "Target: a profile-aware model of fine-particle delivery explaining more than 78% of variance under realistic breath profiles, which no published model attempted.",
  "Target: quantify the independent contribution of inspiratory acceleration to fine-particle fraction.",
  "Target: identify a formulation or device route to recover fine-particle fraction at 40% reduced resistance.",
 ],
 uncertainties=[
  {"uncertainty": "Whether acceleration affects de-agglomeration independently of peak flow, and by how much.",
   "why_not_readily_deducible": "The two covary in real breaths; separating them required profile-controlled simulation with matched peaks, which no published study had done for fine-particle fraction."},
  {"uncertainty": "Whether de-agglomeration energy lost at low resistance can be recovered from the formulation side.",
   "why_not_readily_deducible": "Whether device and formulation energy contributions are additive or substitutable was unknown."},
  {"uncertainty": "Whether a model fitted to square-wave data can be extended rather than rebuilt.",
   "why_not_readily_deducible": "Depended on whether the flow-time history enters the mechanism as an integral or through a threshold, which had not been established."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Commissioned and qualified profile-controlled breath simulation with 40 recorded patient profiles.", "result": "Simulator reproduced recorded profiles within 4% on peak flow and 7% on acceleration; qualification complete."},
  {"date": "April 2019", "activity": "Matched-peak, varied-acceleration experiments on four formulations.", "result": "Fine-particle fraction varied by up to 6.1 percentage points at constant peak flow, confirming the independent acceleration effect and extending the bronchodilator project's finding to fine-particle dose."},
  {"date": "June 2019", "activity": "Tested whether flow-time history acts as an integral or a threshold, using two-stage profiles.", "result": "A threshold model fitted better (Akaike criterion difference of 11), indicating de-agglomeration is dominated by the early high-acceleration phase."},
  {"date": "August 2019", "activity": "Low-resistance recovery trials: ternary agent level, carrier rugosity and a pre-metering change, 19 blends at minus 40% resistance.", "result": "Fine-particle fraction recovered from 18.9% to 23.4% against 26.8% at nominal resistance: about two-thirds of the loss recovered from the formulation side."},
  {"date": "October 2019", "activity": "Profile-aware model build on 88 datasets including the threshold term.", "result": "Model explained 80% of variance under realistic profiles, meeting the target; square-wave-only model explained only 54% of the same data."},
  {"date": "December 2019", "activity": "Platform review; the 2020 question set as moisture ingress and shelf-life behaviour, following two stability observations in the autumn.", "result": "Design rules updated; the threshold finding was adopted in the company's internal formulation guidance."},
 ],
 outcome_and_boundary=[
  "Resolved: the independent acceleration effect quantified (up to 6.1 percentage points) and mechanistically framed as a threshold phenomenon; a profile-aware model at 80% of variance; two-thirds of low-resistance loss recovered from the formulation side.",
  "Not resolved: full recovery of fine-particle fraction at reduced resistance (23.4% against 26.8%).",
  "Carried into FY2020: moisture ingress and its effect on blend performance over shelf life.",
  "Excluded: the purchase and installation of the breath simulation equipment as a capital item, and routine stability testing of marketed products.",
 ],
)

# ---------------------------------------------------------------- VEL-2016-006
BLURB["VEL-2016-006"] = ("A platform to hold high-energy amorphous forms of poorly soluble candidates physically "
 "stable at shelf conditions while keeping their dissolution advantage.")
PEOPLE["VEL-2016-006"] = [FERRIER, KINV, DESH]
FIELD["VEL-2016-006"] = ("Chemistry: pharmaceutics and solid-state physical chemistry - physical stabilisation of "
 "amorphous drug dispersions")

STAGE[("VEL-2016-006", 2016)] = ("The platform's first year quantified how fast amorphous dispersions of three "
 "model compounds recrystallised at 40 degrees Celsius and 75% relative humidity, and tested whether polymer "
 "selection could be predicted from miscibility parameters. Prediction failed, and an experimental screen gave "
 "6-month stability at best against a 24-month target.")
DETAIL[("VEL-2016-006", 2016)] = dict(
 dates="Opened January 2016; continuing at year end.",
 baseline_facts=[
  "Amorphous solid dispersions published by 2016 typically demonstrated 6 to 12 months' physical stability at accelerated conditions, with polymer selection largely empirical.",
  "Published miscibility-based selection methods (Flory-Huggins and solubility-parameter approaches) were reported to predict polymer compatibility with roughly 60% success and had not been tested on high-dose, high-crystallisation-tendency compounds.",
  "Veltrane had three candidates in portfolio with aqueous solubility below 5 micrograms per millilitre for which no conventional formulation gave adequate exposure.",
  "In-house capability for amorphous characterisation was limited to differential scanning calorimetry and X-ray diffraction, with no method sensitive below about 5% crystallinity.",
  "The relationship between molecular mobility and crystallisation onset was described in the literature but with no quantitative predictive model for pharmaceutical dispersions.",
  "Spray-drying was the only amorphisation process available in-house in 2016.",
 ],
 advance_facts=[
  "Target: 24 months' physical stability at 40 degrees Celsius and 75% relative humidity with no detectable crystallinity, at drug loads above 30% by weight.",
  "Target: a predictive polymer-selection method with better than 85% success, replacing empirical screening.",
  "Target: a crystallinity detection method sensitive below 1%, since stability claims cannot be made with a 5% detection limit.",
 ],
 uncertainties=[
  {"uncertainty": "Whether 24-month stability at high drug load is physically achievable for compounds with high crystallisation tendency.",
   "why_not_readily_deducible": "Published examples at high load all failed earlier; whether the limit was intrinsic or a matter of polymer choice was unknown."},
  {"uncertainty": "Whether miscibility parameters predict long-term stability or only initial homogeneity.",
   "why_not_readily_deducible": "The literature conflated the two; long-term datasets at high load did not exist."},
  {"uncertainty": "What governs crystallisation onset: molecular mobility, moisture uptake or phase separation.",
   "why_not_readily_deducible": "All three change together under accelerated conditions and had not been separated experimentally."},
 ],
 work_chronology=[
  {"date": "February 2016", "activity": "Developed a low-level crystallinity method combining synchrotron-free powder diffraction with a modulated calorimetry protocol.", "result": "Detection limit 0.8% crystallinity, meeting the target and enabling the rest of the programme."},
  {"date": "April 2016", "activity": "Miscibility-based polymer prediction for three compounds against a 9-polymer panel, followed by experimental verification.", "result": "Prediction agreed with experiment for 11 of 27 combinations (41%), substantially worse than the published 60% and refuting the approach for these compounds."},
  {"date": "June 2016", "activity": "Full experimental screen: 27 dispersions at 20, 30 and 40% drug load, stability at accelerated conditions.", "result": "Best combination stable 6 months at 30% load; all 40% load dispersions crystallised within 8 weeks."},
  {"date": "August 2016", "activity": "Mechanism separation: dry-stored versus humidity-exposed samples, and mobility measurement by dielectric spectroscopy.", "result": "Moisture uptake accounted for most of the difference (crystallisation onset shifted from 6 months to 14 months when moisture was excluded), identifying moisture rather than intrinsic mobility as the dominant driver."},
  {"date": "October 2016", "activity": "Tested whether a secondary polymer or a moisture scavenger could suppress uptake, 12 formulations.", "result": "A secondary hydrophobic polymer extended onset to 9 months at 30% load; the scavenger approach failed, causing phase separation within 4 weeks."},
  {"date": "December 2016", "activity": "Year-end assessment and 2017 hypothesis.", "result": "Best stability 9 months at 30% load against a 24-month, 30%-plus target. Hypothesis for 2017: control moisture at the particle surface rather than in the bulk."},
 ],
 outcome_and_boundary=[
  "Resolved: a 0.8% crystallinity detection method; the dominant role of moisture uptake, separated from intrinsic molecular mobility; refutation of miscibility-based prediction for these compounds (41% success).",
  "Not resolved: the 24-month stability target (best 9 months at 30% load) and polymer prediction.",
  "Carried into FY2017: surface-level moisture control.",
  "Excluded: analytical method transfer to quality control, and material supply for toxicology batches.",
 ],
)

STAGE[("VEL-2016-006", 2017)] = ("Surface-level moisture control, through a particle-engineering route rather than "
 "a bulk excipient, extended stability from 9 to 19 months at 30% drug load. A mobility-plus-moisture model began "
 "to predict onset, reaching 0.84 correlation on retrospective data.")
DETAIL[("VEL-2016-006", 2017)] = dict(
 dates="Continuing, full year.",
 baseline_facts=[
  "Position entering FY2017: best stability 9 months at 30% drug load (secondary hydrophobic polymer); all 40% load dispersions crystallised within 8 weeks.",
  "Moisture uptake had been shown in August 2016 to be the dominant driver, shifting crystallisation onset from 6 to 14 months when excluded.",
  "Miscibility-based polymer prediction had been refuted for these compounds, succeeding in only 41% of 27 combinations.",
  "Crystallinity could be detected to 0.8%, allowing genuine stability conclusions.",
  "A moisture-scavenger approach had failed in October 2016 through phase separation within 4 weeks.",
  "Published particle-engineering approaches to amorphous dispersions existed for inhalation but not for high-dose oral products, where particle size is set by other constraints.",
 ],
 advance_facts=[
  "Target: 24 months' stability at 30% drug load and 12 months at 40%, through surface-level moisture control.",
  "Target: a predictive onset model combining molecular mobility and moisture transport with correlation above 0.85, which the literature did not offer.",
  "Target: establish whether surface engineering is compatible with the compaction behaviour a tablet requires.",
 ],
 uncertainties=[
  {"uncertainty": "Whether a surface-level moisture barrier can be created on spray-dried dispersion particles without a separate coating step.",
   "why_not_readily_deducible": "Required control of component segregation during drying, which was not predictable from the known thermodynamics."},
  {"uncertainty": "Whether such a barrier survives compaction into a tablet.",
   "why_not_readily_deducible": "Compaction stresses on engineered particles had no published characterisation for amorphous dispersions."},
  {"uncertainty": "Whether onset can be predicted quantitatively once two mechanisms interact.",
   "why_not_readily_deducible": "Mobility and moisture transport had never been combined in a single model for these systems."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Spray-drying process variants designed to segregate a hydrophobic component to the particle surface; 16 runs with surface composition measured by X-ray photoelectron spectroscopy.", "result": "Surface enrichment of up to 4.2-fold achieved; enrichment correlated with drying rate rather than feed composition, an unexpected finding."},
  {"date": "April 2017", "activity": "Accelerated stability on the eight best-enriched materials at 30 and 40% drug load.", "result": "Onset extended to 16 months at 30% load; 40% load reached 5 months, up from 8 weeks."},
  {"date": "June 2017", "activity": "Moisture transport measurement by dynamic vapour sorption with kinetic modelling.", "result": "Surface enrichment cut the effective diffusion coefficient by a factor of 7, confirming the mechanism."},
  {"date": "August 2017", "activity": "Compaction study: tablets at three compression pressures, then stability.", "result": "At the highest pressure, onset fell from 16 to 9 months, showing the barrier was damaged; at moderate pressure the loss was 2 months. Tablet hardness at moderate pressure was marginal."},
  {"date": "October 2017", "activity": "Formulation work to recover tablet hardness without high compression, using a plastically deforming filler; 11 formulations.", "result": "Adequate hardness at moderate pressure achieved; stability onset 19 months at 30% load."},
  {"date": "December 2017", "activity": "Onset model combining mobility and moisture transport, fitted on 44 datasets.", "result": "Correlation 0.84, just short of the 0.85 target; prospective test deferred to 2018."},
 ],
 outcome_and_boundary=[
  "Resolved: surface enrichment achieved and its mechanism confirmed (diffusion coefficient down sevenfold); the compaction conflict identified and mitigated; stability extended to 19 months at 30% load.",
  "Not resolved: the 24-month target, 40% drug load (5 months), and prospective validation of the onset model.",
  "Carried into FY2018: reaching 24 months and testing the model prospectively.",
  "Excluded: tablet tooling design and the commercial filler supplier qualification.",
 ],
)

STAGE[("VEL-2016-006", 2018)] = ("The platform reached 26 months' stability at 30% drug load in July 2018, meeting "
 "its objective, and the onset model predicted prospectively at 0.88 correlation. High drug load remained out of "
 "reach at 9 months, and the platform was handed to development use with that limitation recorded.")
DETAIL[("VEL-2016-006", 2018)] = dict(
 dates="Continuing, full year; platform objective met July 2018, with high-load work continuing at reduced scale into FY2019.",
 baseline_facts=[
  "Position entering FY2018: 19 months' stability at 30% drug load with a surface-enriched spray-dried dispersion in a moderate-compression tablet; 5 months at 40% load.",
  "The onset model combining mobility and moisture transport fitted retrospective data at 0.84 correlation but had not been tested prospectively.",
  "Surface enrichment was known to follow drying rate rather than feed composition, with up to 4.2-fold enrichment achieved.",
  "High compaction pressure damaged the surface barrier, costing 7 months of stability; moderate pressure cost 2 months.",
  "Published amorphous dispersion stability at 30% load and accelerated conditions remained in the 6 to 12 month range through 2017.",
  "The company had two portfolio candidates needing above 35% drug load, for which the platform was still inadequate.",
 ],
 advance_facts=[
  "Target: 24 months at 30% drug load, which would exceed the published state of the art by roughly a factor of two.",
  "Target: prospective predictive correlation above 0.85 for crystallisation onset, making the platform a design tool.",
  "Target: establish whether above-35% drug load is achievable or intrinsically limited, so the portfolio can plan accordingly.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the remaining 5-month gap to 24 months is accessible by further surface engineering or limited by bulk mobility.",
   "why_not_readily_deducible": "The two mechanisms were now entangled; the model could not yet resolve their relative contribution at long times."},
  {"uncertainty": "Whether the onset model extrapolates to real-time storage, since all data were accelerated.",
   "why_not_readily_deducible": "Accelerated-to-real-time extrapolation for a two-mechanism system had no established basis."},
  {"uncertainty": "Whether high drug load fails for thermodynamic reasons or because of processing limits.",
   "why_not_readily_deducible": "Distinguishing them required amorphisation by a different process, which the company did not have."},
 ],
 work_chronology=[
  {"date": "February 2018", "activity": "Second-generation surface engineering: two-stage drying to increase enrichment, 13 runs.", "result": "Enrichment 6.8-fold; stability onset 23 months at 30% load."},
  {"date": "April 2018", "activity": "Prospective model test on 9 new dispersions not used in fitting.", "result": "Correlation 0.88, meeting the target; the two largest errors were both at above 35% drug load, where the model was weakest."},
  {"date": "June 2018", "activity": "Real-time storage interim at 18 months on the 2017 materials, compared with model prediction.", "result": "Real-time crystallinity below the 0.8% detection limit at 18 months, consistent with prediction; extrapolation supported."},
  {"date": "July 2018", "activity": "Confirmation of the second-generation material at 30% load in tablets, 3 batches.", "result": "Onset 26, 25 and 27 months: platform objective met at above twice the published state of the art."},
  {"date": "September 2018", "activity": "High drug load investigation using externally contracted hot-melt extrusion as an alternative amorphisation route.", "result": "Extruded material at 45% load crystallised in 11 weeks, similar to spray-dried: evidence that the limit is thermodynamic rather than process-related."},
  {"date": "November 2018", "activity": "Final high-load attempt with a ternary polymer system, 8 formulations.", "result": "Best 9 months at 40% load; the thermodynamic interpretation held. The limitation was documented for portfolio planning."},
 ],
 outcome_and_boundary=[
  "Resolved: the platform's objective (26 months' stability at 30% drug load, against 6 to 12 months published) and the prospective model (0.88 correlation), with real-time data at 18 months supporting the extrapolation.",
  "Resolved negatively, which is itself the answer: above-35% drug load is thermodynamically limited, shown by an independent amorphisation route reproducing the failure.",
  "R&D on the core platform question ended in July 2018; the remaining FY2018 work was the high-load question, which closed in November 2018.",
  "FY2019 carries only application of the platform to specific candidates, which is claimed within those candidates' projects, and a short closing-out of the real-time storage dataset.",
  "Excluded: the external extrusion trials' tooling costs beyond the experimental runs, and technology-transfer documentation for development use.",
 ],
)

# ---------------------------------------------------------------- VEL-2016-007
BLURB["VEL-2016-007"] = ("Miniaturising and automating the discovery screening cascade so that low-expression and "
 "otherwise marginal targets can be screened reproducibly at scale.")
PEOPLE["VEL-2016-007"] = [VARGA, OYEL, KINV]
FIELD["VEL-2016-007"] = ("Biology and engineering: assay technology and laboratory automation - miniaturised "
 "biochemical and cellular screening at low target expression")

STAGE[("VEL-2016-007", 2016)] = ("Assay volumes were reduced from 50 to 8 microlitres while holding data quality, "
 "which required solving an evaporation and edge-effect problem that defeated the standard approach. Reproducibility "
 "at low target expression remained the open question, with a Z-prime of 0.41 against a 0.5 requirement.")
DETAIL[("VEL-2016-007", 2016)] = dict(
 dates="Opened January 2016; continuing at year end.",
 baseline_facts=[
  "Standard high-throughput screening formats in 2016 operated at 25 to 50 microlitres per well in 384-well plates, with 1536-well formats available but reported to suffer from evaporation and edge effects at incubation times above 2 hours.",
  "Published Z-prime values for miniaturised cellular assays at long incubation were typically 0.3 to 0.5, below the 0.5 generally required for screening decisions.",
  "Veltrane's cascade used 50 microlitre assays and could not screen targets expressed below about 2,000 copies per cell because signal fell into the noise.",
  "Reagent cost and availability limited several oncology targets to under 400,000 wells a year at the existing volume.",
  "Commercial low-volume dispensing equipment of the period had a stated accuracy of 5% at 2 microlitres, which had not been verified for the viscous assay buffers in use.",
  "Evaporation control by plate sealing was incompatible with the dispensing sequence needed for the cellular assays.",
 ],
 advance_facts=[
  "Target: 8 microlitre assay volume with Z-prime above 0.5 at 6-hour incubation, which published 1536-well cellular work did not achieve.",
  "Target: screen targets expressed at 500 copies per cell, a fourfold reduction in the detection threshold.",
  "Target: automation of the full cascade with a cycle time under 36 hours from compound to tiered result.",
 ],
 uncertainties=[
  {"uncertainty": "Whether evaporation and edge effects at 8 microlitres over 6 hours can be controlled without sealing the plate.",
   "why_not_readily_deducible": "Published approaches all relied on sealing or on short incubations; the behaviour of an open low-volume plate under controlled humidity had not been characterised."},
  {"uncertainty": "Whether signal at low target expression is limited by detection physics or by biological variability.",
   "why_not_readily_deducible": "The two are confounded at low signal; separating them required a target titration system that had to be built."},
  {"uncertainty": "Whether dispensing accuracy holds for viscous buffers at low volume.",
   "why_not_readily_deducible": "Manufacturer specifications were for aqueous standards; non-Newtonian behaviour at these volumes was undocumented."},
 ],
 work_chronology=[
  {"date": "March 2016", "activity": "Characterised evaporation and edge effects in open 1536-well plates under five humidity and airflow conditions.", "result": "At 85% relative humidity with laminar downflow, evaporation fell from 14% to 1.8% over 6 hours; edge-well bias fell from 22% to 4%."},
  {"date": "May 2016", "activity": "Dispensing verification for six assay buffers at 2 and 4 microlitres.", "result": "Two buffers exceeded 9% error; reformulating one buffer with a lower-viscosity additive brought all within 4%."},
  {"date": "July 2016", "activity": "Built a target-expression titration cell system to separate detection from biology.", "result": "Detection was shown to limit below 1,200 copies per cell; biological variability dominated above that. The confound was broken."},
  {"date": "September 2016", "activity": "Detection improvement: three alternative readout chemistries trialled at low expression.", "result": "A time-resolved readout extended usable detection to 700 copies per cell; Z-prime at 6 hours was 0.41."},
  {"date": "November 2016", "activity": "Cascade automation build and first end-to-end runs.", "result": "Cycle time 52 hours against a 36-hour target; two liquid-handling steps were the bottleneck."},
  {"date": "December 2016", "activity": "Year-end assessment.", "result": "Volume target met (8 microlitres); Z-prime 0.41 against 0.5; expression threshold 700 against 500 copies; cycle time 52 against 36 hours."},
 ],
 outcome_and_boundary=[
  "Resolved: evaporation and edge effects at 8 microlitres without sealing (1.8% evaporation, 4% edge bias), buffer dispensing accuracy, and the detection-versus-biology confound.",
  "Not resolved: Z-prime at long incubation (0.41), the 500-copy expression threshold (700 achieved) and cycle time (52 hours).",
  "Carried into FY2017: readout sensitivity and automation throughput.",
  "Excluded: purchase of the automation platform as capital, and routine screening of compounds for projects, which is claimed within those projects.",
 ],
)

STAGE[("VEL-2016-007", 2017)] = ("A new readout chemistry and a redesigned liquid-handling sequence brought Z-prime "
 "to 0.58 and cycle time to 31 hours, meeting the cascade's targets. The expression threshold reached 480 copies per "
 "cell, which opened three previously unscreenable targets.")
DETAIL[("VEL-2016-007", 2017)] = dict(
 dates="Continuing, full year; principal objectives met by October 2017.",
 baseline_facts=[
  "Position entering FY2017: 8 microlitre assays with evaporation controlled to 1.8%, Z-prime 0.41 at 6 hours, detection limited to 700 copies per cell, cascade cycle time 52 hours.",
  "Detection had been shown to be the limiting factor below 1,200 copies per cell, with biological variability dominating above.",
  "Two liquid-handling steps were identified as the automation bottleneck in November 2016.",
  "Published miniaturised cellular screening still reported Z-prime of 0.3 to 0.5 at long incubations through 2017.",
  "Three oncology targets in the portfolio were expressed below 600 copies per cell and could not be screened at all.",
  "Time-resolved readout reagents were available commercially but had not been characterised at 8 microlitres with long incubation.",
 ],
 advance_facts=[
  "Target: Z-prime above 0.5 at 6-hour incubation in 8 microlitres, which would exceed published performance for miniaturised cellular assays.",
  "Target: usable detection at 500 copies per cell, enabling three portfolio targets.",
  "Target: cascade cycle time under 36 hours end to end.",
 ],
 uncertainties=[
  {"uncertainty": "Whether readout sensitivity can be improved enough at low volume without increasing variability.",
   "why_not_readily_deducible": "Sensitivity gains in the published chemistries came with longer reads, which at low volume interact with evaporation; the net effect was unpredictable."},
  {"uncertainty": "Whether the liquid-handling bottleneck is a scheduling problem or a physical limit of the dispensing step.",
   "why_not_readily_deducible": "Required instrumenting the sequence, which had not been done."},
  {"uncertainty": "Whether assays validated at high expression remain pharmacologically faithful at 500 copies per cell.",
   "why_not_readily_deducible": "Low-expression pharmacology could differ mechanistically; no comparison dataset existed."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Evaluated four readout chemistries at 8 microlitres and 6 hours, with evaporation monitored.", "result": "Best chemistry gave a 3.1-fold signal-to-background improvement with no increase in coefficient of variation; Z-prime 0.52."},
  {"date": "April 2017", "activity": "Low-expression pharmacology comparison: 24 reference compounds at 480 and 2,400 copies per cell.", "result": "Potency values agreed within 2.2-fold for 22 of 24 compounds; two outliers were mechanistically explained by target-mediated depletion, so the assay was judged faithful with a documented caveat."},
  {"date": "June 2017", "activity": "Instrumented the liquid-handling sequence and tested three alternative schedules.", "result": "The bottleneck was scheduling, not dispensing physics; reordering cut cycle time to 37 hours."},
  {"date": "August 2017", "activity": "Further automation changes including a parallel incubation stage.", "result": "Cycle time 31 hours, meeting the target; Z-prime maintained at 0.55 to 0.58 across 14 validation plates."},
  {"date": "October 2017", "activity": "Qualification runs on the three previously unscreenable targets.", "result": "All three screened successfully at 480 to 560 copies per cell; hit rates of 0.11 to 0.34%, consistent with historical rates at higher expression."},
  {"date": "December 2017", "activity": "Cascade handover to routine use; remaining question for 2018 identified as compound integrity in automated storage.", "result": "All three principal objectives met. Freeze-thaw degradation observed in stored plates prompted a separate project."},
 ],
 outcome_and_boundary=[
  "Resolved: all three objectives (Z-prime 0.58, detection at 480 copies per cell, cycle time 31 hours) and the fidelity of low-expression pharmacology.",
  "The project's R&D boundary closed with the October 2017 qualification runs, which codified the cascade for routine use.",
  "FY2018 and FY2019 costs on this project relate to the distinct new question of assay performance for new target classes, with routine screening operations excluded.",
  "Excluded: routine compound screening for individual discovery projects, automation maintenance, and the capital cost of the parallel incubation hardware.",
 ],
)

# ---------------------------------------------------------------- VEL-2016-008
BLURB["VEL-2016-008"] = ("Building and qualifying in vitro systems that predict organ-level toxicity earlier than "
 "the standard preclinical package, so that candidate attrition moves earlier.")
PEOPLE["VEL-2016-008"] = [OYEL, MARCH, ASTB]
FIELD["VEL-2016-008"] = ("Biology: toxicology and cell biology - in vitro prediction of organ-level drug toxicity")

STAGE[("VEL-2016-008", 2016)] = ("A reference set of 60 compounds with known in vivo outcomes was assembled and "
 "three organ-relevant in vitro systems were tested against it. Sensitivity for the target organ reached 68% at 81% "
 "specificity, better than the single-cell-type standard but short of the 85% required to make decisions.")
DETAIL[("VEL-2016-008", 2016)] = dict(
 dates="Opened January 2016; continuing at year end.",
 baseline_facts=[
  "Standard in vitro toxicity screening in 2016 used single cell types and reported sensitivity for organ-level outcomes of about 50 to 65%, with specificity around 75 to 85%.",
  "Published multicellular and co-culture systems existed but had been validated on small compound sets, typically fewer than 30, and their reported performance varied widely.",
  "Veltrane's historic attrition data showed that 38% of candidates failing in preclinical toxicology failed for the target organ in question, at a stage after substantial investment.",
  "No in-house reference compound set with matched in vivo outcomes existed; data were scattered across study reports.",
  "Metabolic competence of available cell systems declined over 72 hours, limiting the exposure durations that could be modelled.",
  "Mechanistic readouts such as mitochondrial function and stress-pathway activation were available but their relative predictive weight was unknown.",
 ],
 advance_facts=[
  "Target: in vitro sensitivity above 85% at specificity above 80% for the target organ, against a curated reference set of at least 60 compounds, which would exceed published performance.",
  "Target: maintain metabolic competence for 14 days, enabling repeat-exposure modelling that no published system offered.",
  "Target: identify which mechanistic readouts carry predictive weight, rather than measuring all of them.",
 ],
 uncertainties=[
  {"uncertainty": "Whether in vitro systems can reach decision-grade sensitivity for organ-level toxicity at all, or whether the limit is intrinsic to the absence of systemic context.",
   "why_not_readily_deducible": "Published results were too varied and too small to answer it; a large matched reference set was needed and did not exist."},
  {"uncertainty": "Whether metabolic competence can be sustained for 14 days without the system drifting away from in vivo phenotype.",
   "why_not_readily_deducible": "Long-term culture changes phenotype in ways that were described qualitatively but not quantified against in vivo reference."},
  {"uncertainty": "Which mechanistic readouts predict, and whether they are additive.",
   "why_not_readily_deducible": "Requires a large matched dataset and multivariate analysis that had not been done for this organ."},
 ],
 work_chronology=[
  {"date": "March 2016", "activity": "Curated a reference set from 14 years of in-house study reports plus public data.", "result": "60 compounds with matched in vivo outcomes (26 positive, 34 negative) and exposure data; 9 candidate compounds were excluded for inadequate exposure records."},
  {"date": "May 2016", "activity": "Benchmarked the existing single-cell-type assay against the reference set.", "result": "Sensitivity 54%, specificity 79%, confirming the in-house starting point and matching published performance."},
  {"date": "July 2016", "activity": "Tested three multicellular systems (two co-cultures and one perfused format) on 60 compounds.", "result": "Best system: sensitivity 68%, specificity 81%. The perfused format failed on 11 compounds through non-specific binding."},
  {"date": "September 2016", "activity": "Metabolic competence characterisation over 14 days in the best system.", "result": "Competence fell to 31% of day-1 activity by day 7; phenotype drift confirmed by expression profiling."},
  {"date": "October 2016", "activity": "Media and matrix interventions to sustain competence, 9 conditions.", "result": "Best condition held competence at 72% of day-1 activity to day 10; day 14 remained out of reach at 44%."},
  {"date": "December 2016", "activity": "Multivariate analysis of readout contribution on the 60-compound dataset.", "result": "Three of eleven readouts carried 84% of the predictive weight; mitochondrial and stress-pathway readouts were largely redundant with each other."},
 ],
 outcome_and_boundary=[
  "Resolved: a curated 60-compound reference set; benchmarking of the existing assay (54% sensitivity); identification of the three readouts carrying most predictive weight.",
  "Not resolved: decision-grade sensitivity (68% against 85%) and 14-day metabolic competence (10 days achieved).",
  "Carried into FY2017: improving sensitivity using the weighted readouts and extending competence.",
  "Excluded: routine regulatory toxicology studies, and the in vivo studies in the reference set, which were historical and not re-run.",
 ],
)

# ---------------------------------------------------------------- VEL-2016-010
BLURB["VEL-2016-010"] = ("Quantitative models linking drug exposure, target engagement and tumour response, used to "
 "set first-in-human doses and schedules where allometric scaling was known to fail.")
PEOPLE["VEL-2016-010"] = [ASTB, VARGA, MARCH, DESH]
FIELD["VEL-2016-010"] = ("Mathematics and biology: pharmacokinetic and pharmacodynamic modelling - exposure, target "
 "engagement and tumour growth dynamics")

STAGE[("VEL-2016-010", 2016)] = ("The project built a target-engagement-driven tumour growth model for the ARDENT "
 "chemotypes, since allometric scaling had failed on the company's two previous oncology candidates. Model "
 "predictions of efficacious exposure were within 2.4-fold of observation across 9 xenograft studies against a "
 "1.5-fold target.")
DETAIL[("VEL-2016-010", 2016)] = dict(
 dates="Opened January 2016; continuing at year end.",
 baseline_facts=[
  "Allometric scaling of clearance had failed for Veltrane's two previous oncology candidates, over-predicting human exposure by 3.1-fold and 4.7-fold respectively.",
  "Published tumour growth inhibition models of the period related exposure to effect empirically and did not incorporate measured target engagement.",
  "Target engagement measurement in tumour tissue required terminal sampling and had a measurement error of about 25% in-house.",
  "Published model-based dose predictions for kinase inhibitors were reported to fall within 2 to 5-fold of observation, which is too wide to set a first-in-human dose confidently.",
  "The relationship between engagement duration and anti-tumour effect was unknown for the ARDENT mechanism: whether sustained or intermittent engagement mattered more had not been tested.",
  "Nine xenograft studies on ARDENT chemotypes were available or planned for 2016, with exposure and engagement data.",
 ],
 advance_facts=[
  "Target: predict the efficacious exposure in a new model system within 1.5-fold, which would be substantially better than the published 2 to 5-fold range.",
  "Target: determine quantitatively whether the mechanism requires sustained or intermittent target engagement, which no published work for this target family had established.",
  "Target: reduce target engagement measurement error below 15%, since prediction cannot be better than its input.",
 ],
 uncertainties=[
  {"uncertainty": "Whether anti-tumour effect is driven by average engagement, peak engagement or time above an engagement threshold.",
   "why_not_readily_deducible": "The three hypotheses fit the same data from standard continuous-dosing studies; separating them required deliberately mismatched schedules."},
  {"uncertainty": "Whether measured target engagement in tumour tissue reflects the pharmacologically relevant compartment.",
   "why_not_readily_deducible": "Tissue sampling averages over heterogeneous tumour regions, and the relationship to effect had not been quantified."},
  {"uncertainty": "Whether a mechanistic model trained on one chemotype transfers to another with different kinetics.",
   "why_not_readily_deducible": "Transfer depends on whether the mechanism parameters are compound-independent, which was unknown."},
 ],
 work_chronology=[
  {"date": "February 2016", "activity": "Improved the target engagement assay: a ratiometric method with internal normalisation.", "result": "Measurement error fell from 25% to 13%, meeting the input requirement."},
  {"date": "April 2016", "activity": "Schedule-mismatch study: three schedules delivering matched average exposure but different peak and time-above-threshold profiles.", "result": "Effect tracked time above a 70% engagement threshold (R-squared 0.89) rather than average (0.44) or peak (0.31). The key mechanistic question answered."},
  {"date": "June 2016", "activity": "Built the engagement-driven tumour growth model and fitted it to five studies.", "result": "Model reproduced growth curves with a mean absolute error of 11%; estimated threshold duration requirement of 14 hours a day."},
  {"date": "August 2016", "activity": "Prospective prediction test on four held-out xenograft studies.", "result": "Efficacious exposure predicted within 2.4-fold; two of four were within 1.6-fold, two were poor, both in a tumour model with heterogeneous target expression."},
  {"date": "October 2016", "activity": "Investigated the heterogeneity problem using spatially resolved engagement measurement with the biomarker group.", "result": "Engagement varied threefold between tumour regions; region-weighted engagement improved the two poor predictions to 1.9-fold."},
  {"date": "December 2016", "activity": "Model transfer test to a second chemotype.", "result": "Mechanism parameters transferred within 30%; compound-specific parameters had to be refitted. Transfer partially established."},
 ],
 outcome_and_boundary=[
  "Resolved: the mechanistic driver (time above a 70% engagement threshold, R-squared 0.89), engagement measurement error reduced to 13%, and the heterogeneity contribution quantified.",
  "Not resolved: the 1.5-fold prediction target (2.4-fold overall, 1.9-fold with region weighting) and full model transferability.",
  "Carried into FY2017: spatial heterogeneity in the model structure and human translation.",
  "Excluded: the xenograft studies' animal costs where those studies were run for efficacy claims rather than for model building, which are claimed in the discovery projects.",
 ],
)

STAGE[("VEL-2016-010", 2017)] = ("Adding spatial heterogeneity to the model brought prospective prediction to "
 "1.6-fold and the first human translation step was taken: the model predicted the ARDENT-1 first-in-human starting "
 "dose, which the early clinical data then supported within 1.4-fold.")
DETAIL[("VEL-2016-010", 2017)] = dict(
 dates="Continuing, full year; first clinical validation in the fourth quarter.",
 baseline_facts=[
  "Position entering FY2017: engagement-driven model predicting efficacious exposure within 2.4-fold prospectively (1.9-fold with region weighting); mechanism driven by time above 70% engagement for about 14 hours a day.",
  "Target engagement measurement error was 13% after the February 2016 method improvement.",
  "Regional engagement variation of threefold within tumours had been demonstrated in October 2016.",
  "Mechanism parameters transferred between chemotypes within 30%; compound-specific parameters required refitting.",
  "Allometric scaling had previously failed by 3.1 to 4.7-fold for the company's oncology candidates, so human translation could not rely on it.",
  "ARDENT-1 entered first-in-human dosing in the third quarter of 2017, giving the first human data against which the model could be tested.",
 ],
 advance_facts=[
  "Target: prospective prediction of efficacious exposure within 1.5-fold in preclinical models.",
  "Target: a human translation method that does not rely on allometric scaling, validated against observed clinical exposure within 2-fold.",
  "Target: incorporate spatial heterogeneity as a model structure rather than a post-hoc weighting, which no published tumour growth model did.",
 ],
 uncertainties=[
  {"uncertainty": "Whether spatial heterogeneity can be represented in a tractable model structure without more parameters than the data support.",
   "why_not_readily_deducible": "Identifiability of a spatially structured model against standard efficacy data was unknown and had to be tested."},
  {"uncertainty": "Whether the engagement threshold found in animals applies in human tumours.",
   "why_not_readily_deducible": "Human engagement data did not exist until the clinical study produced it, and the species comparison had no precedent for this target."},
  {"uncertainty": "Whether mechanistic clearance prediction can replace allometry for this chemotype.",
   "why_not_readily_deducible": "In vitro to in vivo extrapolation for macrocycles had an in-house R-squared of 0.31, so the method itself was in question."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Developed a two-compartment spatially structured model and tested identifiability by simulation.", "result": "The structure was identifiable with 11 datasets; with fewer than 7 it was not, which set a data requirement."},
  {"date": "April 2017", "activity": "Refitted to all 13 available studies and tested prospectively on 5 new ones.", "result": "Prediction within 1.6-fold, close to the 1.5-fold target; the previously poor heterogeneous model now predicted within 1.5-fold."},
  {"date": "June 2017", "activity": "Mechanistic clearance prediction using hepatocyte and recombinant enzyme data for 9 ARDENT compounds with known in vivo clearance.", "result": "R-squared 0.74, far better than the historic 0.31 allometric correlation, after correcting for a transporter contribution identified during the work."},
  {"date": "August 2017", "activity": "Human dose projection for ARDENT-1 using the mechanistic clearance estimate and the engagement threshold.", "result": "Projected starting dose and the exposure needed for 14 hours above threshold; the projection was documented before the clinical data arrived."},
  {"date": "October 2017", "activity": "Comparison with observed human pharmacokinetics from the first two dose cohorts.", "result": "Observed exposure within 1.4-fold of projection, validating the mechanistic approach for this chemotype."},
  {"date": "December 2017", "activity": "Human target engagement measurement feasibility in paired biopsies, method development.", "result": "Method feasible but with 29% error in human samples, worse than the 13% achieved preclinically; a new problem for 2018."},
 ],
 outcome_and_boundary=[
  "Resolved: spatially structured model identifiable and predicting within 1.6-fold; mechanistic clearance prediction at R-squared 0.74 replacing failed allometry; human exposure projection validated within 1.4-fold.",
  "Not resolved: the 1.5-fold preclinical target (1.6-fold achieved) and human engagement measurement error (29%).",
  "Carried into FY2018 and beyond: human engagement measurement and the schedule question in patients, which moves into the clinical project.",
  "Excluded: routine pharmacokinetic sample analysis for the clinical study, which is claimed under the clinical project or excluded as a routine service.",
 ],
)

STAGE[("VEL-2016-010", 2019)] = ("With ARDENT-1 in registrational study, the modelling project turned to the next "
 "generation: predicting resistance emergence and the exposure needed to suppress it. A resistance-aware model "
 "reproduced observed progression timing within 23% and was used to design the intermittent schedules tested in "
 "FY2020.")
DETAIL[("VEL-2016-010", 2019)] = dict(
 dates="Continuing, full year; final substantial year, with the project closing in FY2020.",
 baseline_facts=[
  "Position entering FY2019: spatially structured engagement-driven model predicting preclinical efficacious exposure within 1.6-fold; human exposure projection validated within 1.4-fold; human engagement measurement error improved during 2018 from 29% to 18%.",
  "Clinical data from dose expansion (2018) showed that responses were durable in some patients and short-lived in others, with no exposure explanation found by standard analyses.",
  "Resistance biology work in the discovery programme had identified two mechanisms by mid-2018: target-site mutation and pathway bypass.",
  "Published tumour growth models of the period did not represent resistant subpopulations with measured engagement; resistance models in the literature were descriptive.",
  "Circulating tumour DNA measurement was available by 2019 and could track mutant allele fraction with a detection limit of about 0.1%.",
  "No quantitative relationship existed between engagement duration and the rate of resistant clone expansion.",
 ],
 advance_facts=[
  "Target: a model including resistant subpopulations that reproduces observed progression timing within 30%, giving a quantitative basis for schedule design.",
  "Target: determine whether higher engagement duration suppresses or accelerates resistant clone expansion, which is a genuinely open question in the field.",
  "Target: design schedules predicted to extend time to progression by at least 40% in preclinical models, and test them.",
 ],
 uncertainties=[
  {"uncertainty": "Whether sustained maximal target engagement suppresses resistance or selects for it more strongly than intermittent engagement.",
   "why_not_readily_deducible": "Both directions are argued in the evolutionary dynamics literature, and the answer depends on fitness parameters that had never been measured for this mechanism."},
  {"uncertainty": "Whether circulating tumour DNA dynamics reflect the resistant population in the tumour closely enough to fit a model.",
   "why_not_readily_deducible": "Shedding rates vary between patients and lesions; the relationship to tumour burden had not been quantified for this disease setting."},
  {"uncertainty": "Whether resistant clone fitness can be estimated from clinical data at all, given identifiability limits.",
   "why_not_readily_deducible": "Simulation work was required to establish what the available data could support."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Extended the model with a resistant subpopulation and tested identifiability against the available clinical dataset by simulation.", "result": "Fitness and initial fraction were jointly identifiable only when circulating tumour DNA data were included; without it, the model was unidentifiable."},
  {"date": "April 2019", "activity": "Retrospective fit to 48 patients with serial circulating tumour DNA and imaging.", "result": "Progression timing reproduced within 23%, meeting the target; estimated resistant fraction at baseline of 0.02 to 1.4% across patients."},
  {"date": "June 2019", "activity": "Preclinical experiment to measure resistant clone fitness under continuous and intermittent engagement, four schedules.", "result": "Intermittent engagement slowed resistant expansion by 44% relative to continuous at matched average exposure - answering the mechanistic question in the direction that favoured intermittent dosing."},
  {"date": "August 2019", "activity": "Shedding-rate characterisation in paired tissue and plasma samples from 22 preclinical subjects.", "result": "Shedding varied 5-fold between models but was stable within a model, which justified fitting shedding as a model-specific parameter."},
  {"date": "October 2019", "activity": "Schedule design and preclinical test: two intermittent schedules predicted to extend time to progression by 40 to 60%.", "result": "Observed extension 51% and 38%: one schedule met the target, the other did not, and the discrepancy was traced to tolerability-driven dose reduction."},
  {"date": "December 2019", "activity": "Documentation of the model and transfer of the schedule hypothesis to the clinical programme for FY2020 testing.", "result": "Model and its limitations codified; the clinical schedule question moved to the clinical project."},
 ],
 outcome_and_boundary=[
  "Resolved: the mechanistic question of continuous versus intermittent engagement (intermittent slowed resistant expansion by 44%); a resistance-aware model reproducing progression within 23%; shedding-rate behaviour characterised.",
  "The project's R&D ended with the December 2019 codification; the clinical test of the resulting schedule hypothesis is claimed under the clinical project in FY2020.",
  "FY2020 carries only a short closing-out of the model documentation, after which no cost is claimed.",
  "Excluded: routine bioanalysis and imaging read services for the clinical studies, and the circulating tumour DNA assay's commercial licensing costs.",
 ],
)

# ---------------------------------------------------------------- VEL-2016-011
BLURB["VEL-2016-011"] = ("Preclinical respiratory models and physiological endpoints able to discriminate local "
 "from systemic drug effect, which the standard models of the period could not do.")
PEOPLE["VEL-2016-011"] = [NAND, OYEL, ASTB]
FIELD["VEL-2016-011"] = ("Biology: respiratory physiology and pharmacology - endpoints discriminating local from "
 "systemic drug action in the lung")

STAGE[("VEL-2016-011", 2016)] = ("Standard preclinical respiratory models could not separate local from systemic "
 "drug effect, which made the inhaled anti-inflammatory programme's central claim untestable. A segmental challenge "
 "model with contralateral control was developed and reached a discrimination ratio of 4.2 against a target of 10.")
DETAIL[("VEL-2016-011", 2016)] = dict(
 dates="Opened January 2016; continuing at year end.",
 baseline_facts=[
  "Standard preclinical respiratory challenge models of the period measured whole-lung responses and could not attribute effect to local or systemic drug action.",
  "Published attempts at discrimination relied on comparing inhaled with intravenous dosing at matched systemic exposure, which confounds route with distribution.",
  "Veltrane's inhaled anti-inflammatory programme required evidence that effect was local, since its entire design strategy rested on it.",
  "Measurement of regional lung function in small animals was limited by the available instrumentation, with a coefficient of variation of about 18% on regional airway resistance.",
  "The company had no in-house segmental or regional challenge capability in 2016.",
  "Endpoint variability in the existing whole-lung model required 12 to 16 animals per group to detect a 30% effect.",
 ],
 advance_facts=[
  "Target: a model with a local-to-systemic discrimination ratio above 10, meaning a local effect ten times larger than the systemic effect at matched exposure.",
  "Target: regional measurement with a coefficient of variation below 10%, enabling group sizes of 8 or fewer.",
  "Target: an endpoint that responds within 6 hours, so that effect duration can be mapped against drug residence.",
 ],
 uncertainties=[
  {"uncertainty": "Whether local and systemic effect can be separated within a single subject at all, given recirculation.",
   "why_not_readily_deducible": "Required a contralateral-control design whose validity depended on the absence of cross-lung effects, which was unknown."},
  {"uncertainty": "Whether regional measurement precision can be improved enough for small group sizes.",
   "why_not_readily_deducible": "The dominant error source had not been identified; it could be instrumental or physiological."},
  {"uncertainty": "Whether a fast endpoint reflects the same biology as the established slower readouts.",
   "why_not_readily_deducible": "The temporal relationship between early and late markers for this pharmacology had not been established."},
 ],
 work_chronology=[
  {"date": "March 2016", "activity": "Developed a segmental challenge technique with contralateral control and quantified cross-lung effects using a tracer.", "result": "Cross-lung transfer of 7% measured, low enough for the contralateral design to be valid - the key enabling result."},
  {"date": "May 2016", "activity": "Error decomposition of regional airway resistance measurement across 36 subjects.", "result": "62% of variance was instrumental (catheter placement), not physiological; a placement guide reduced coefficient of variation from 18% to 9%."},
  {"date": "July 2016", "activity": "First discrimination experiment with a reference inhaled compound and a systemically dosed control.", "result": "Discrimination ratio 4.2: the local effect was clearly larger but the systemic contribution was higher than expected."},
  {"date": "September 2016", "activity": "Investigated the systemic contribution, hypothesising redistribution from the dosed segment.", "result": "Regional sampling showed 23% of the dose had redistributed to the contralateral lung within 2 hours, explaining the limited ratio."},
  {"date": "November 2016", "activity": "Dosing technique modified to reduce redistribution, three variants.", "result": "Redistribution cut to 9%; discrimination ratio 6.8 - improved but short of 10."},
  {"date": "December 2016", "activity": "Fast endpoint comparison against established late markers in 18 subjects.", "result": "A 4-hour cellular marker correlated with the 24-hour established readout at R-squared 0.76, acceptable for screening but not for definitive conclusions."},
 ],
 outcome_and_boundary=[
  "Resolved: the validity of contralateral control (7% cross-lung transfer); regional measurement precision (coefficient of variation 9%); the redistribution mechanism limiting discrimination.",
  "Not resolved: the discrimination ratio target (6.8 against 10) and the fidelity of the fast endpoint (R-squared 0.76).",
  "Carried into FY2017: further reduction of redistribution and endpoint qualification.",
  "Excluded: routine model running for the inhaled programme's compound testing, which is claimed within that project.",
 ],
)

STAGE[("VEL-2016-011", 2017)] = ("Refinements to dosing and a repositioned endpoint brought the discrimination "
 "ratio to 13, meeting the model's objective and allowing the inhaled programme's local-action claim to be tested "
 "properly. Group sizes fell from 14 to 7.")
DETAIL[("VEL-2016-011", 2017)] = dict(
 dates="Continuing, full year; model objective met in September 2017.",
 baseline_facts=[
  "Position entering FY2017: discrimination ratio 6.8, regional measurement coefficient of variation 9%, redistribution reduced to 9% of dose, fast endpoint correlating with the established readout at R-squared 0.76.",
  "Contralateral control had been validated with cross-lung transfer of 7%.",
  "Instrumental error from catheter placement had been identified as 62% of measurement variance and largely eliminated.",
  "The inhaled anti-inflammatory programme's design strategy depended on demonstrating local action, and in 2016 the company could not test it to better than a 7-fold ratio.",
  "Published respiratory models through 2017 still reported whole-lung endpoints with no local-systemic discrimination.",
  "Existing group sizes of 12 to 16 subjects limited how many formulations could be compared per study.",
 ],
 advance_facts=[
  "Target: discrimination ratio above 10 at matched systemic exposure.",
  "Target: group size of 8 or fewer for a 30% effect at 80% power.",
  "Target: an endpoint qualified against the established readout at R-squared above 0.85, so that screening decisions can be made on it.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the residual 9% redistribution can be reduced further, or is set by anatomy.",
   "why_not_readily_deducible": "The redistribution pathway had been inferred but not visualised; whether it was airway or lymphatic was unknown."},
  {"uncertainty": "Whether the fast endpoint's imperfect correlation reflects biology or measurement noise.",
   "why_not_readily_deducible": "Required repeated measurement in the same subjects, which the technique did not initially allow."},
  {"uncertainty": "Whether small group sizes remain valid when effect sizes are small, as they are for the weaker formulations of interest.",
   "why_not_readily_deducible": "Depends on variance structure at low effect, which had not been characterised."},
 ],
 work_chronology=[
  {"date": "February 2017", "activity": "Imaging study to identify the redistribution pathway.", "result": "Redistribution was airway-mediated during the dosing manoeuvre, not lymphatic; a slower dosing profile was indicated."},
  {"date": "April 2017", "activity": "Slower dosing profile trialled, three rates.", "result": "Redistribution fell to 3.1%; discrimination ratio 11.4, meeting the target for the first time."},
  {"date": "June 2017", "activity": "Repeated-measures version of the fast endpoint developed, allowing within-subject comparison.", "result": "Correlation with the established readout rose to R-squared 0.88 once within-subject variance was separated: the apparent biological discrepancy had been measurement noise."},
  {"date": "August 2017", "activity": "Variance characterisation at low effect sizes across 44 subjects.", "result": "Variance was effect-independent, so group size calculations held; 7 subjects sufficed for a 30% effect at 80% power."},
  {"date": "September 2017", "activity": "Qualification study: three formulations with known local and systemic profiles compared blind.", "result": "Discrimination ratio 13.0; the model ranked all three correctly. Model objective met and documented."},
  {"date": "November 2017", "activity": "Applied the model to the inhaled anti-inflammatory series' active-metabolite question.", "result": "Confirmed that the active metabolite contributed less than 5% of local effect, supporting the FY2017 design decisions in that programme."},
 ],
 outcome_and_boundary=[
  "Resolved: all three objectives (discrimination ratio 13.0, group size 7, endpoint correlation R-squared 0.88) and the redistribution mechanism.",
  "R&D on the model ended with the September 2017 qualification study, which codified the method.",
  "Later costs on this project (FY2018 to FY2019) relate to extending the model to new endpoints and disease contexts, not to running it; routine model running for compound testing is claimed in the relevant discovery projects or excluded.",
  "Excluded: routine study conduct for formulation ranking, animal facility overheads, and the external imaging service used in February 2017 beyond the experimental runs themselves.",
 ],
)

# ---------------------------------------------------------------- VEL-2017-003
BLURB["VEL-2017-003"] = ("The ARDENT-1 clinical programme: clinical pharmacology, dose and schedule science, and "
 "the dose-expansion and registrational studies, including the work needed to separate on-target pharmacology from "
 "a class toxicity.")
PEOPLE["VEL-2017-003"] = [ASTB, VARGA, MARCH, VELL, CALD]
FIELD["VEL-2017-003"] = ("Biology and mathematics: clinical pharmacology - dose and schedule determination for an "
 "isoform-selective kinase inhibitor")

STAGE[("VEL-2017-003", 2017)] = ("First-in-human dosing started in September 2017. The project's scientific "
 "question was whether the selectivity engineered in discovery would translate into a human therapeutic window, "
 "and how to measure target engagement in patients. Observed exposure matched the model projection within 1.4-fold; "
 "the human engagement assay carried 29% error.")
DETAIL[("VEL-2017-003", 2017)] = dict(
 dates="Project opened April 2017 (clinical pharmacology planning and assay development); first subject dosed September 2017; continuing.",
 baseline_facts=[
  "ARDENT-1 was selected as a development candidate in July 2018 - but clinical pharmacology work on the series began in 2017 on the backup compound profile, with the candidate's own dossier showing 230-fold cellular isoform selectivity, 11 microlitres per minute per milligram clearance and a 14-fold preclinical tolerability margin.",
  "The engagement-driven model projected the exposure needed for 14 hours a day above a 70% engagement threshold, documented in August 2017 before any human data existed.",
  "Published clinical experience with the inhibitor class showed dose-limiting toxicity attributable to the non-target isoforms at exposures well below those needed for sustained target engagement.",
  "No validated method existed for measuring target engagement in patient tumour tissue for this target; preclinical methods used terminal sampling.",
  "Allometric scaling had failed for the company's earlier oncology candidates by 3.1 to 4.7-fold, so the mechanistic projection was the only basis for dose selection.",
  "Standard dose-escalation designs of the period determined a maximum tolerated dose rather than an engagement-guided dose, and would not answer the programme's question.",
 ],
 advance_facts=[
  "Target: establish whether isoform selectivity translates into a human window, measured as the ratio of the exposure causing the class toxicity to the exposure giving 14 hours above the engagement threshold - a question with no published answer for this family.",
  "Target: a paired-biopsy target engagement method in patients with error below 20%.",
  "Target: validate the mechanistic human exposure projection within 2-fold, establishing a method that can replace failed allometry for this chemotype class.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the preclinical engagement threshold of 70% for 14 hours applies in human tumours.",
   "why_not_readily_deducible": "Species differences in target turnover and tumour microenvironment meant the threshold could not be assumed; it required paired human measurement that had never been made for this target."},
  {"uncertainty": "Whether target engagement can be measured in patient biopsies with acceptable error, given tissue heterogeneity and handling delays.",
   "why_not_readily_deducible": "Preclinical methods relied on immediate processing; the effect of clinical handling times on the readout was unknown."},
  {"uncertainty": "Whether the class toxicity is genuinely absent at engaging exposures, or merely delayed.",
   "why_not_readily_deducible": "Preclinical studies ran 28 days; the human time course of the class effect was reported in the literature to emerge over 2 to 3 cycles."},
 ],
 work_chronology=[
  {"date": "April 2017", "activity": "Clinical engagement assay development: antibody selection, fixation tolerance and handling-time studies on surgical specimens.", "result": "Signal fell 31% with a 60-minute handling delay; a stabilisation step was developed, cutting the loss to 8%."},
  {"date": "June 2017", "activity": "Dose-escalation design work: an engagement-guided design with pharmacokinetic and pharmacodynamic stopping rules.", "result": "Design simulated over 2,000 trials; it identified the engaging dose in 83% of simulations against 51% for a standard design."},
  {"date": "September 2017", "activity": "First subject dosed; cohorts 1 and 2 completed by November.", "result": "Observed exposure within 1.4-fold of the August 2017 mechanistic projection, validating the projection method for this chemotype."},
  {"date": "October 2017", "activity": "First paired biopsies in cohort 2, 6 patients.", "result": "Engagement measured at 41 to 68% at the cohort 2 exposure; assay error 29%, above the 20% target, driven by tumour heterogeneity rather than handling."},
  {"date": "November 2017", "activity": "Analysis of the heterogeneity contribution using the spatial modelling approach from the PK/PD project.", "result": "Region-weighted engagement reduced effective error to 21%; a multi-core biopsy protocol was designed for 2018."},
  {"date": "December 2017", "activity": "Safety review after two cohorts.", "result": "No class-associated toxicity at exposures giving up to 68% engagement; too early to conclude, with cohorts continuing."},
 ],
 outcome_and_boundary=[
  "Resolved: the mechanistic exposure projection validated within 1.4-fold; the handling-delay problem in the engagement assay solved (8% loss); an engagement-guided escalation design built and simulated.",
  "Not resolved: the human engagement threshold, the assay error target (21% region-weighted against 20%), and the central window question.",
  "Carried into FY2018: completing escalation, establishing the human threshold, and the multi-core biopsy protocol.",
  "Excluded: trial site payments for routine care procedures, drug supply manufacture, and regulatory submission preparation.",
 ],
)

STAGE[("VEL-2017-003", 2018)] = ("Dose escalation completed and the central question was answered: at exposures "
 "giving 80% engagement for 15 hours a day, the class toxicity associated with the non-target isoforms did not "
 "appear, demonstrating that the engineered selectivity translated into a human window. The human engagement "
 "threshold was established at 75%.")
DETAIL[("VEL-2017-003", 2018)] = dict(
 dates="Continuing, full year. Escalation completed June 2018; dose expansion started September 2018.",
 baseline_facts=[
  "Position entering FY2018: two cohorts dosed, exposure matching projection within 1.4-fold, engagement measured at 41 to 68%, region-weighted assay error 21%, no class toxicity observed but too few patients and cycles to conclude.",
  "The preclinical engagement requirement was 70% for 14 hours a day; the human threshold was unknown.",
  "Published experience with the class placed dose-limiting toxicity at exposures below those needed for sustained engagement, which was the problem the programme existed to solve.",
  "A multi-core biopsy protocol had been designed in December 2017 to reduce heterogeneity-driven assay error.",
  "The engagement-guided escalation design identified the engaging dose in 83% of simulations.",
  "The class effect was reported in the literature to emerge over 2 to 3 treatment cycles, so conclusions required patients with sustained exposure.",
 ],
 advance_facts=[
  "Target: demonstrate a human therapeutic window, with the class toxicity absent at exposures giving at least 14 hours a day above the engagement threshold.",
  "Target: establish the human engagement threshold for anti-tumour effect, within 10 percentage points.",
  "Target: reduce engagement assay error below 20% using the multi-core protocol.",
  "Target: determine whether intermittent or continuous schedules give better sustained engagement with tolerability, in patients.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the class toxicity remains absent over 3 or more cycles at engaging exposures.",
   "why_not_readily_deducible": "The literature time course meant short exposure could not answer it; only accumulated patient-cycles could."},
  {"uncertainty": "What the human engagement threshold for effect is, given that response data accumulate slowly and are confounded by tumour type.",
   "why_not_readily_deducible": "Required pairing engagement measurements with response across enough patients, with a model structure capable of separating tumour type from exposure."},
  {"uncertainty": "Whether multi-core biopsy reduces error enough to support decisions, or whether tumour heterogeneity sets a floor.",
   "why_not_readily_deducible": "The spatial correlation length of engagement in human tumours was unknown."},
 ],
 work_chronology=[
  {"date": "February 2018", "activity": "Cohorts 3 to 5 with multi-core biopsies, 19 patients.", "result": "Engagement 72 to 89%; assay error 16% with three cores, meeting the target. Spatial correlation length estimated at 1.8 mm."},
  {"date": "April 2018", "activity": "Safety analysis at 3 or more cycles across 24 patients at engaging exposures.", "result": "No class-associated toxicity; two unrelated dose reductions. The central hypothesis was supported for the first time with adequate exposure."},
  {"date": "June 2018", "activity": "Escalation completion and recommended dose determination using the engagement-guided rules.", "result": "Recommended dose gave 80% engagement for 15 hours a day, above the preclinical requirement, with no dose-limiting toxicity reached - an outcome not available to any published compound in the class."},
  {"date": "August 2018", "activity": "Engagement-response modelling on 31 patients with paired measurement and imaging.", "result": "Human threshold estimated at 75% (90% interval 68 to 83), close to the preclinical 70% and within the 10-point target."},
  {"date": "September 2018", "activity": "Dose expansion opened in two tumour types; schedule sub-study comparing continuous with a 5-days-on, 2-days-off schedule.", "result": "First 14 patients enrolled; engagement at trough differed by 22 percentage points between schedules."},
  {"date": "November 2018", "activity": "Interim pharmacodynamic analysis of the schedule sub-study.", "result": "Continuous dosing maintained engagement above threshold for 15 hours a day; the intermittent schedule fell below threshold on off-days, which the resistance work in FY2019 would later show to matter."},
 ],
 outcome_and_boundary=[
  "Resolved: the programme's central clinical question. A human therapeutic window was demonstrated, with the class toxicity absent at exposures giving 80% engagement for 15 hours a day, and the human engagement threshold established at 75%.",
  "Resolved: engagement assay error reduced to 16% with a three-core protocol; spatial correlation length 1.8 mm.",
  "Open and carried forward: the schedule question, which the FY2018 data framed but did not settle, and response durability.",
  "Excluded: routine trial conduct costs including site payments for standard-of-care procedures, drug supply, and the regulatory and medical-writing work for the escalation study report.",
 ],
)

STAGE[("VEL-2017-003", 2019)] = ("The largest project in the FY2019 claim. Dose expansion showed durable responses "
 "in some patients and early progression in others with no exposure explanation, which became the year's scientific "
 "problem; serial circulating tumour DNA work identified resistance mechanisms and set up the schedule hypothesis "
 "tested in 2020.")
DETAIL[("VEL-2017-003", 2019)] = dict(
 dates="Continuing, full year. Expansion through the year; registrational study opened October 2019.",
 baseline_facts=[
  "Position entering FY2019: human window demonstrated at 80% engagement for 15 hours a day, human engagement threshold 75% (90% interval 68 to 83), engagement assay error 16%.",
  "Dose expansion in two tumour types had shown heterogeneous response durability, with no explanation from exposure or baseline engagement.",
  "The discovery resistance work had identified two mechanisms by mid-2018: target-site mutation and pathway bypass, but their clinical frequency was unknown.",
  "Circulating tumour DNA methods in 2019 could detect mutant allele fractions to about 0.1%, but had not been applied to this target's resistance mutations.",
  "The intermittent schedule tested in 2018 fell below the engagement threshold on off-days, with unknown consequences.",
  "Published work on resistance to this inhibitor class was limited to case reports, with no prospective series.",
 ],
 advance_facts=[
  "Target: establish the clinical resistance mechanisms and their frequency prospectively, which no published series had done for this target.",
  "Target: determine whether early progression is explained by pre-existing resistant subclones, measurable at baseline below 1% allele fraction.",
  "Target: a quantitative relationship between engagement duration and resistant clone expansion, to guide schedule design.",
 ],
 uncertainties=[
  {"uncertainty": "Whether early progression reflects pre-existing resistance or acquired resistance, which have opposite implications for schedule and combination strategy.",
   "why_not_readily_deducible": "Distinguishing them required baseline detection below 1% allele fraction, at the edge of assay capability, plus serial sampling."},
  {"uncertainty": "Whether sustained engagement suppresses or selects for resistant clones in patients.",
   "why_not_readily_deducible": "Both are theoretically possible and the preclinical answer was not yet available; it emerged only in June 2019 from the modelling project."},
  {"uncertainty": "Whether circulating tumour DNA dynamics track tumour resistance closely enough to support schedule decisions.",
   "why_not_readily_deducible": "Shedding variability between patients had not been characterised in this setting."},
 ],
 work_chronology=[
  {"date": "February 2019", "activity": "Developed and validated a targeted circulating tumour DNA panel for the target's resistance mutations and bypass pathway alterations.", "result": "Detection limit 0.07% allele fraction; specificity verified on 40 healthy donor samples."},
  {"date": "April 2019", "activity": "Baseline and serial sampling in 61 expansion patients.", "result": "Pre-existing resistant subclones detected at baseline in 9 of 61 patients (0.08 to 1.1% allele fraction); 7 of those 9 progressed within 4 months."},
  {"date": "June 2019", "activity": "Serial analysis of acquired resistance in progressing patients, 34 patients.", "result": "Target-site mutation in 19, bypass activation in 9, neither identified in 6; frequencies established prospectively for the first time."},
  {"date": "August 2019", "activity": "Engagement-duration analysis against resistant clone expansion rates, using the resistance-aware model from the PK/PD project.", "result": "Clone expansion was slower in patients with higher trough engagement, consistent with the preclinical finding that intermittent exposure slows expansion only when the off-period is short."},
  {"date": "September 2019", "activity": "Schedule hypothesis formed and a sub-study designed for FY2020: a short-interruption schedule maintaining trough engagement above 60%.", "result": "Design simulated; predicted a 30 to 45% extension of time to progression."},
  {"date": "October 2019", "activity": "Registrational study opened at the recommended dose and continuous schedule.", "result": "First patients enrolled; the study itself follows the established dose and does not carry the open scientific question."},
  {"date": "December 2019", "activity": "Year-end analysis of durability predictors.", "result": "Baseline subclone detection plus trough engagement explained 58% of variance in time to progression, up from 11% for exposure alone."},
 ],
 outcome_and_boundary=[
  "Resolved: the clinical resistance mechanisms and their prospective frequency; the role of pre-existing subclones (9 of 61 patients, 7 of whom progressed early); a durability model explaining 58% of variance.",
  "Not resolved: whether the designed short-interruption schedule extends time to progression, which is the FY2020 question.",
  "Boundary: the registrational study opened in October 2019 at an established dose and schedule and does not itself address an unresolved scientific question; its conduct costs are excluded from this project, which claims only the resistance and schedule science.",
  "Excluded: registrational study conduct, site payments, drug supply, regulatory submissions, and the health-economic work begun in the autumn.",
 ],
)

STAGE[("VEL-2017-003", 2020)] = ("The schedule sub-study designed in 2019 was run, showing that a short-interruption "
 "schedule maintaining trough engagement above 60% extended time to progression by 34%. Work on a combination to "
 "address bypass resistance began, and the project's remaining question narrowed to one mechanism.")
DETAIL[("VEL-2017-003", 2020)] = dict(
 dates="Continuing, full year; disrupted in the second quarter by pandemic-related trial conduct constraints.",
 baseline_facts=[
  "Position entering FY2020: resistance mechanisms established prospectively (target-site mutation 19 of 34, bypass 9 of 34); baseline subclones predicted early progression; durability model explaining 58% of variance.",
  "The preclinical finding from June 2019 was that intermittent engagement slowed resistant expansion by 44% relative to continuous at matched average exposure, provided off-periods were short.",
  "A short-interruption schedule maintaining trough engagement above 60% had been designed and simulated to extend time to progression by 30 to 45%.",
  "The approved dose and continuous schedule were in registrational study, so any schedule change had to be evidenced independently.",
  "Trial conduct from March 2020 was constrained by pandemic restrictions, forcing remote assessment for some endpoints.",
  "No published study had tested an engagement-guided intermittent schedule for this inhibitor class.",
 ],
 advance_facts=[
  "Target: demonstrate that an engagement-guided short-interruption schedule extends time to progression by at least 30%, which would be a new result for the class.",
  "Target: establish whether bypass-pathway resistance can be suppressed by combination, and at what exposure.",
  "Target: validate remote and decentralised assessment of the pharmacodynamic endpoints to a standard adequate for inference, given the access constraints.",
 ],
 uncertainties=[
  {"uncertainty": "Whether the preclinical schedule finding translates to patients, where tumour burden and clone diversity are far greater.",
   "why_not_readily_deducible": "Clone diversity changes the evolutionary dynamics in ways the preclinical model could not represent."},
  {"uncertainty": "Whether bypass resistance is suppressible at tolerable combined exposures.",
   "why_not_readily_deducible": "The interaction of the two pharmacologies on normal tissue had not been characterised in humans."},
  {"uncertainty": "Whether remotely collected endpoints retain enough precision to detect a 30% difference.",
   "why_not_readily_deducible": "Measurement equivalence for these endpoints had not been established and was itself a methodological question."},
 ],
 work_chronology=[
  {"date": "January 2020", "activity": "Schedule sub-study opened, 2 arms, engagement-guided interruption versus continuous.", "result": "Enrolment of 48 patients by June, slower than planned because of site restrictions from March."},
  {"date": "March 2020", "activity": "Remote assessment methodology developed with the clinical data science group for the pharmacodynamic endpoints.", "result": "Remote and site-collected measures agreed within 9% for two of three endpoints; the third could not be collected remotely and was suspended."},
  {"date": "June 2020", "activity": "Interim pharmacodynamic analysis of the schedule sub-study.", "result": "Trough engagement 64% in the interruption arm against 81% continuous; both above the 60% design floor."},
  {"date": "August 2020", "activity": "Bypass combination dose-finding, 3 dose levels in 18 patients.", "result": "Combination tolerable at the second level; bypass marker suppression of 71% achieved, with one unexpected interaction requiring a dose stagger."},
  {"date": "October 2020", "activity": "Primary analysis of the schedule sub-study at 12 months.", "result": "Time to progression extended by 34% in the interruption arm (hazard ratio 0.68), meeting the design target and confirming the preclinical hypothesis in patients."},
  {"date": "December 2020", "activity": "Year-end review; the schedule result was transferred to the regulatory and lifecycle teams.", "result": "Remaining scientific question narrowed to bypass resistance and its combination strategy."},
 ],
 outcome_and_boundary=[
  "Resolved: the schedule question. An engagement-guided short-interruption schedule extended time to progression by 34% in patients, confirming the preclinical finding.",
  "Resolved in part: bypass combination tolerability and target suppression (71%), with a dose-stagger requirement identified.",
  "Open and carried into FY2021: whether bypass suppression translates into extended progression-free survival.",
  "Excluded: regulatory strategy and submission work arising from the schedule result, registrational study conduct, and commercial launch preparation.",
 ],
)

STAGE[("VEL-2017-003", 2021)] = ("The project's final year. The bypass combination question was answered in "
 "September 2021, approval for the lead indication was granted during the year, and the clinical science programme "
 "closed with its remaining lifecycle questions handed to the biologics and conjugate programmes.")
DETAIL[("VEL-2017-003", 2021)] = dict(
 dates="Continuing to closure in December 2021. Final year of the project.",
 baseline_facts=[
  "Position entering FY2021: schedule question resolved (34% extension of time to progression with engagement-guided interruption); bypass combination tolerable with 71% marker suppression and a required dose stagger.",
  "The remaining open question was whether bypass-pathway suppression translates into clinical benefit, which marker suppression alone does not establish.",
  "Target-site mutation resistance accounted for 19 of 34 progressions and bypass activation for 9, so the combination addressed only part of the resistance landscape.",
  "Approval for the lead indication was expected during 2021, after which the programme's R&D questions would be lifecycle rather than foundational.",
  "Engagement measurement in patients was established with 16% error using a three-core protocol.",
  "No published combination data existed for this target and bypass pathway.",
 ],
 advance_facts=[
  "Target: establish whether bypass suppression extends progression-free survival in patients with bypass-driven resistance, a question with no published answer.",
  "Target: determine whether the combination's benefit is confined to bypass-positive patients, which has implications for patient selection science.",
  "Target: codify the engagement-guided dose and schedule methodology so it can be reused by the conjugate and engager programmes.",
 ],
 uncertainties=[
  {"uncertainty": "Whether marker suppression of 71% is sufficient for clinical benefit, or whether a higher degree is required.",
   "why_not_readily_deducible": "The relationship between bypass marker suppression and tumour control had never been quantified for this pathway."},
  {"uncertainty": "Whether benefit is restricted to bypass-positive patients, which requires a selection assay with adequate sensitivity.",
   "why_not_readily_deducible": "Bypass activation measurement in circulating DNA had a detection floor that might miss clinically relevant activation."},
  {"uncertainty": "Whether the engagement-guided methodology generalises to other modalities, particularly conjugates where engagement and payload delivery differ.",
   "why_not_readily_deducible": "Required explicit comparison, which is partly why the methodology was handed on rather than assumed transferable."},
 ],
 work_chronology=[
  {"date": "February 2021", "activity": "Expanded the combination cohort to 44 patients, stratified by bypass status.", "result": "Enrolment completed in July; bypass-positive 26, bypass-negative 18."},
  {"date": "April 2021", "activity": "Marker-suppression optimisation using the dose stagger, 3 variants.", "result": "Suppression improved from 71% to 84% without additional toxicity."},
  {"date": "June 2021", "activity": "Analysis of the relationship between suppression and tumour control across the cohort.", "result": "Control required suppression above 75%; below that, no benefit was seen - the quantitative relationship established."},
  {"date": "September 2021", "activity": "Primary analysis of progression-free survival by bypass status.", "result": "Median progression-free survival extended in bypass-positive patients (hazard ratio 0.57) and unchanged in bypass-negative (hazard ratio 0.96): benefit confined to the selected population, answering the central question."},
  {"date": "October 2021", "activity": "Selection assay sensitivity assessment against the clinical outcome.", "result": "The circulating DNA assay missed bypass activation in 4 of 26 cases confirmed on tissue; a tissue-plus-plasma algorithm was defined."},
  {"date": "December 2021", "activity": "Project closure and knowledge codification; the engagement-guided dose and schedule methodology written up with its limitations and handed to the conjugate and engager programmes.", "result": "All open scientific questions resolved or transferred; the clinical science project closed."},
 ],
 outcome_and_boundary=[
  "Resolved: the bypass combination question. Benefit was shown to be confined to bypass-positive patients (hazard ratio 0.57 against 0.96), with a suppression threshold of 75% established.",
  "Resolved: selection assay limitations characterised and a combined tissue-plus-plasma algorithm defined.",
  "R&D ended with the December 2021 codification of the engagement-guided methodology; the project closed and no cost is claimed after FY2021.",
  "Excluded throughout: registrational and post-approval study conduct, regulatory submissions and approvals activity during 2021, launch preparation, and post-marketing commitments.",
 ],
)

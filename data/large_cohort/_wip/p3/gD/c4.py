from lib import *
ERA_AI = "Use 2023-25 terms: 'probabilistic forecasting', 'hierarchical reconciliation', 'CRPS', 'weighted quantile loss', 'interval coverage', 'conformal prediction', 'gradient-boosted trees', 'hybrid physics-ML model', 'convolutional neural network', 'anomaly detection'. Transformer-based time-series models and the time-series foundation models released in 2024 may be named only as baselines. Avoid: 'LLM', 'generative AI', 'agentic', 'ChatGPT-style', 'AI-powered' marketing language. Do not describe production deployment, dashboards or planner tools as part of the R&D."
EXCL = "Excluded and not claimed: integration with the vendor planning system, planner dashboards, the MLOps deployment pipeline and production scoring, which run in a separate production cloud account; only R&D training compute in the dedicated R&D cloud account is claimed."
FC_PEOPLE = ["Dr Priya Natarajan, Head of Data Science & AI (competent professional)",
             "Dr Marta Kowalczyk, Principal Machine Learning Scientist, forecasting lead (competent professional)"]
FC_NAME = "Probabilistic hierarchical demand forecasting"

write(2024, "FCB-2024-003",
 "FORESIGHT's largest project. Ferngrove plans production and stock from forecasts for about 40,000 SKU-customer-week series, organised in a hierarchy from total business to individual SKU at individual customer. Demand is heavily promoted, intermittent at low levels, and constantly churned by reformulated and new SKUs. Published reconciliation methods give coherent forecasts across a hierarchy but assume roughly Gaussian errors and a stable hierarchy, and the FY2023 feasibility study showed their 80% intervals covered only 58% of outcomes in promoted weeks. In FY2024 the team developed promotion-aware base models with cannibalisation features and a sample-based reconciliation that does not assume Gaussian errors. In back-tests, promoted-week weighted MAPE fell from 61% to 44% and interval coverage rose to 76%, but for new SKUs with under 26 weeks of history coverage was only 49%. Work continues into FY2025. Vendor integration, dashboards and production deployment are excluded.",
 {"project_name": FC_NAME,
  "programme": FORE + "machine-learning method development for demand and process, started July 2023 after a FY2023 feasibility study",
  "field_science_technology": "Mathematics and computer science: statistical machine learning - probabilistic forecasting and non-Gaussian reconciliation across large, changing hierarchies of intermittent, promoted time series",
  "dates": "Project start July 2023; FY2024 phase July 2023 to June 2024; continues into FY2025",
  "people": FC_PEOPLE,
  "baseline_facts": [
   "Ferngrove forecasts about 40,000 SKU-customer-week series in a seven-level hierarchy (total, division, brand, category, SKU, customer, SKU-customer); 38% of SKU-customer series have zero demand in more than half of weeks.",
   "The FY2023 feasibility study measured the existing planning system's statistical forecast at 38% weighted MAPE overall and 61% in promoted weeks at SKU-customer-week level.",
   "Published trace-minimisation (MinT-style) reconciliation, established since 2019, produces coherent point forecasts and Gaussian intervals; on Ferngrove data its 80% intervals covered 58% of outcomes in promoted weeks.",
   "Gradient-boosted tree models, which led a major public retail forecasting competition in 2020, and deep models such as DeepAR-style and transformer-based architectures give good point forecasts but are not coherent across a hierarchy and are poorly calibrated for intermittent series.",
   "Time-series foundation models released in late 2023 and 2024 offered zero-shot forecasts; in feasibility tests they did not use promotion plans and gave 52% promoted-week weighted MAPE.",
   "No published method handled promotion cannibalisation between sibling SKUs within a reconciled probabilistic framework, or a hierarchy whose leaves change through reformulation."],
  "advance_facts": [
   "Coherent probabilistic forecasts across the full hierarchy with 80% intervals covering 78-82% of outcomes for established SKUs, including promoted weeks.",
   "Promoted-week weighted MAPE below 45% at SKU-customer-week level.",
   "A reconciliation method that works on forecast samples from non-Gaussian, intermittent base models and preserves coherence for every sample.",
   "A representation of cannibalisation between sibling SKUs that improves both promoted and non-promoted sibling forecasts; this goes beyond published reconciliation and competition methods."],
  "uncertainties": [
   U("Whether sample-based reconciliation could keep calibration at the bottom level while enforcing coherence for 40,000 series.", "Published reconciliation theory gives guarantees for Gaussian errors; behaviour for intermittent, skewed distributions was unknown, and the computational load at this scale was untested."),
   U("How to model cannibalisation so that a promotion lowers sibling forecasts by the right amount.", "Cannibalisation varies by brand, pack and depth of discount; whether it could be learned from the data available without overfitting was not known."),
   U("Whether base models trained on established SKUs could forecast reformulated SKUs that replace them.", "The relationship between a replaced SKU's history and its successor's demand had not been modelled in a reconciled setting."),
   U("Whether gains in back-tests would be stable across seasons and the 2022-23 inflation period.", "Demand patterns shifted with price increases; stability under such shifts could only be found by rolling-origin testing.")],
  "work_chronology": [
   C("July to August 2023", "Built a rolling-origin back-test over 104 weeks of history and reproduced the published reconciliation baseline.", "Baseline confirmed: 61% promoted-week weighted MAPE, 58% interval coverage in promoted weeks."),
   C("September to November 2023", "Developed gradient-boosted quantile base models with promotion depth, display and sibling-promotion features.", "Promoted-week weighted MAPE 49%; sibling-promotion features improved non-promoted siblings by 4 points."),
   C("December 2023 to January 2024", "Developed sample-based reconciliation using a copula over base-model quantiles and projected each sample onto the coherent subspace.", "Coherence exact for all samples; CRPS improved 21% over Gaussian reconciliation; run time 3.2 hours for the full hierarchy."),
   C("February 2024", "Tested time-series foundation models as base models within the reconciliation.", "No gain over gradient-boosted base models on promoted weeks; retained as a comparison only."),
   C("March to April 2024", "Tuned cannibalisation through a learned sibling-interaction term and re-ran the back-test.", "Promoted-week weighted MAPE 44%; 80% coverage 76% for established SKUs."),
   C("May to June 2024", "Evaluated new SKUs with under 26 weeks of history (412 SKUs).", "Coverage 49% and weighted MAPE 72%: cold-start remains the main gap.")],
  "outcome_and_boundary": [
   "Resolved: coherent, non-Gaussian probabilistic reconciliation at full scale, and promoted-week accuracy (44%) within target for established SKUs.",
   "Unresolved: calibration for new and reformulated SKUs (49% coverage); this is the FY2025 work.",
   EXCL,
   "Model outputs were not used to drive production planning during the R&D phase."],
  "era_notes": ERA_AI})

write(2025, "FCB-2024-003",
 "Second year of FORESIGHT's probabilistic hierarchical demand forecasting. FY2024 delivered coherent probabilistic forecasts across 40,000 series with promoted-week weighted MAPE of 44% and 76% interval coverage for established SKUs, but new and reformulated SKUs with under 26 weeks of history were badly calibrated (49% coverage, 72% weighted MAPE). In FY2025 the team developed attribute-based priors, which let a new SKU borrow strength from SKUs with similar brand, pack, recipe class and price tier, and a conformal calibration step adapted to keep intervals coherent across the hierarchy. Cold-start coverage rose to 77% and weighted MAPE fell to 51%. Calibration still slips when prices change sharply, as after the 2024 cocoa-driven price increases. Work continues. Vendor integration, dashboards and production deployment remain excluded.",
 {"project_name": FC_NAME,
  "programme": FORE + "machine-learning method development for demand and process; largest FORESIGHT project in FY2025",
  "field_science_technology": "Mathematics and computer science: statistical machine learning - cold-start priors and coherent conformal calibration for hierarchical probabilistic demand forecasts",
  "dates": "Project running since July 2023; FY2025 phase July 2024 to June 2025; continues into FY2026",
  "people": FC_PEOPLE,
  "baseline_facts": [
   "At the end of FY2024 Ferngrove's sample-based reconciliation gave exact coherence across about 40,000 series, CRPS 21% better than Gaussian reconciliation, and run time of 3.2 hours.",
   "For established SKUs, promoted-week weighted MAPE was 44% and 80% interval coverage 76%.",
   "For 412 new or reformulated SKUs with under 26 weeks of history, coverage was 49% and weighted MAPE 72%.",
   "Published conformal prediction gives distribution-free coverage for single series under exchangeability, but promotions and price changes break exchangeability, and standard conformal intervals are not coherent across a hierarchy.",
   "Published cold-start approaches used global models or analogue SKUs chosen by planners; neither had been combined with reconciled probabilistic forecasts.",
   "Time-series foundation models tested in FY2024 gave no gain on promoted weeks and do not use product attributes."],
  "advance_facts": [
   "80% interval coverage of at least 75% for cold-start SKUs, while keeping exact coherence.",
   "Cold-start weighted MAPE below 55%.",
   "A conformal calibration method that preserves coherence across a reconciled hierarchy, which was not available in the published literature.",
   "Calibration that holds through price changes of more than 10%."],
  "uncertainties": [
   U("Whether product attributes carry enough information to set useful priors for new SKUs.", "How much of a new SKU's demand is explained by brand, pack, recipe class and price tier was unknown and could only be found by testing."),
   U("How to apply conformal calibration without breaking coherence across the hierarchy.", "Conformal methods adjust each series independently; a coherent version had not been published."),
   U("Whether calibration would hold when exchangeability is broken by promotions and price changes.", "Conformal guarantees rely on exchangeability; the size of the loss under these breaks had to be measured."),
   U("Whether the combined system would still run within a weekly planning cycle.", "Adding priors and calibration increased computation; the total at full scale was unknown.")],
  "work_chronology": [
   C("July to September 2024", "Built hierarchical Bayesian attribute embeddings from 2,100 historical SKU launches.", "Cold-start weighted MAPE 72% to 58%; coverage 49% to 63%."),
   C("October to November 2024", "Developed coherent conformal calibration by calibrating at the bottom level and re-projecting with residual reallocation.", "Coherence exact; cold-start coverage 77%; established-SKU coverage 79%."),
   C("December 2024", "Added promotion-conditioned calibration windows.", "Promoted-week coverage for established SKUs 80%."),
   C("January to March 2025", "Rolling-origin back-test over 52 weeks including the 2024 price increases on chocolate lines.", "Cold-start weighted MAPE 51%; coverage fell to 66% in the 6 weeks after price rises of over 10%."),
   C("April to May 2025", "Tested weighted conformal methods that down-weight pre-price-change residuals.", "Post-price-change coverage 66% to 71%, short of 75%."),
   C("June 2025", "Measured full-scale run time.", "4.1 hours, within the weekly cycle.")],
  "outcome_and_boundary": [
   "Resolved: cold-start calibration (77% coverage) and coherent conformal calibration at full scale.",
   "Unresolved: calibration after sharp price changes (71%); continues into FY2026.",
   EXCL,
   "Planner use of model outputs in a shadow trial was business evaluation and is excluded."],
  "era_notes": ERA_AI})

HY_PEOPLE = ["Dr Priya Natarajan, Head of Data Science & AI (competent professional)",
             "Dr Chidi Okafor, Principal Process Engineer, Thermal Systems (competent professional)",
             "Dr Kieran Doyle, Head of Process Engineering (competent professional)"]
HY_NAME = "Hybrid physics-ML control of fryers and spray dryers"
write(2024, "FCB-2024-004",
 "A FORESIGHT project to build process models that are reliable enough to control Kestle continuous fryers and, later, the Stanmoor seasoning spray dryer. Purely data-driven models of crisp oil content fit well within their training data but fail when potato variety, storage age or PEF dose moves outside it. Physics models of heat and mass transfer in frying generalise better but miss oil uptake during cooling. In FY2024 the team built a hybrid model: a heat and mass transfer model of the slice whose uncertain parameters, such as effective moisture diffusivity, are learned from tuber and process data, plus a learned correction term. On held-out conditions it predicted oil content with an error of 0.6 percentage points against 1.9 for a gradient-boosted model. A six-week closed-loop trial on a pilot fryer cut the spread of oil content from 1.4 to 0.8 points. Work continues into FY2025 on the dryer.",
 {"project_name": HY_NAME,
  "programme": FORE + "machine-learning method development for demand and process; process strand",
  "field_science_technology": "Engineering and computer science: hybrid physics-informed machine learning of heat and mass transfer in frying, for model-based process control",
  "dates": "Project start July 2023; FY2024 phase July 2023 to June 2024; continues into FY2025",
  "people": HY_PEOPLE,
  "baseline_facts": [
   "Kestle crisps average about 30.8% oil after the FY2020 PEF work, with a run-to-run standard deviation of 1.4 percentage points under operator control.",
   "A gradient-boosted model built in the FY2023 feasibility study predicted oil content with 0.5 points error in its training range but 1.9 points on held-out varieties and PEF doses.",
   "Published physics models of crisp frying describe moisture loss and crust formation well but treat oil uptake during cooling empirically, with errors of 2-3 points on Ferngrove data.",
   "Physics-informed and hybrid neural models were active research areas in 2023, mostly on simulated or laboratory systems; applications to continuous industrial frying with variable raw material had not been reported.",
   "Ferngrove's FY2021-22 spray-dryer model (CFD plus drying, codified April 2022) predicts steady-state outlet moisture within 0.3% but is too slow for control and does not handle dynamic stickiness."],
  "advance_facts": [
   "A hybrid fryer model with oil-content error below 0.7 points on conditions outside the training data.",
   "Closed-loop control that cuts oil-content standard deviation by at least 40%.",
   "A method for learning physically meaningful parameters (such as effective diffusivity) from routine process data, rather than black-box corrections."],
  "uncertainties": [
   U("Whether learned parameters would stay physically meaningful or absorb model errors.", "Hybrid models can trade error between physics and learned parts; whether identifiability holds with routine data was unknown."),
   U("Whether the hybrid model would generalise to varieties and PEF doses not seen in training.", "Generalisation of hybrid models on industrial data had little published evidence."),
   U("Whether the model could run fast enough for control.", "The physics component needed simplifying without losing accuracy; the trade-off had to be found experimentally."),
   U("Whether closed-loop control would stay stable with delayed laboratory oil measurements.", "Oil content is measured with a 20-minute lag; controller stability with model-based estimation was untested.")],
  "work_chronology": [
   C("July to September 2023", "Assembled 18 months of fryer data with tuber, PEF and laboratory oil measurements (3,400 batches).", "Baseline confirmed: gradient-boosted error 1.9 points on held-out conditions."),
   C("October to December 2023", "Built a reduced-order heat and mass transfer model with learned diffusivity and cooling oil-uptake terms.", "Error 0.9 points on held-out data; diffusivity estimates within literature range."),
   C("January 2024", "Added a constrained learned residual.", "Error 0.6 points; residual contributed under 15% of prediction."),
   C("February 2024", "Tested speed for control use.", "Prediction in 40 ms per step."),
   C("March to May 2024", "Ran a six-week closed-loop trial on the pilot continuous fryer.", "Oil-content standard deviation 1.4 to 0.8 points; no instability."),
   C("June 2024", "Tested the same approach on spray-dryer data.", "Outlet moisture error 0.45% versus 0.3% target; stickiness events not captured.")],
  "outcome_and_boundary": [
   "Resolved: hybrid fryer model and closed-loop control meet targets on the pilot fryer.",
   "Unresolved: extension to the spray dryer, the FY2025 work.",
   "Excluded: installing the controller on production fryers and production monitoring.",
   "Pilot fryer output was trial material and not sold."],
  "era_notes": ERA_AI})

write(2025, "FCB-2024-004",
 "Second year of FORESIGHT's hybrid physics-ML process models. In FY2024 the fryer model reached 0.6 percentage points error on unseen conditions and cut oil-content variation by 43% in a pilot closed-loop trial, but the same approach on the Stanmoor seasoning spray dryer gave 0.45% outlet moisture error and missed stickiness events, when powder reaches its sticky point and deposits on the chamber wall. In FY2025 the team added a learned model of each recipe's sticky-point temperature from composition and humidity, linked to the codified FY2022 dryer model. Outlet moisture error fell to 0.18% and the model gave 10-minute warning of 83% of stickiness events. Closed-loop control of wall deposits is not yet stable. Work continues.",
 {"project_name": HY_NAME,
  "programme": FORE + "machine-learning method development for demand and process; process strand",
  "field_science_technology": "Engineering and computer science: hybrid physics-informed machine learning of spray drying with glass-transition stickiness prediction for model-based control",
  "dates": "Project running since July 2023; FY2025 phase July 2024 to June 2025; continues into FY2026",
  "people": HY_PEOPLE,
  "baseline_facts": [
   "FY2024 hybrid fryer model: 0.6 points oil-content error on held-out conditions; closed-loop pilot trial cut standard deviation from 1.4 to 0.8 points.",
   "The same approach applied to the spray dryer in June 2024 gave 0.45% outlet moisture error against a 0.3% target and did not capture stickiness events.",
   "Ferngrove's codified FY2022 dryer model ranks wall-deposition risk for 12 of 14 recipes at steady state, using glass transition temperature measured by calorimetry, but cannot predict when deposition starts during operation.",
   "Published stickiness criteria (sticky point about 10-20 C above glass transition) are steady-state rules; dynamic prediction during changing inlet humidity and recipe changes was not reported.",
   "Measuring glass transition for every new recipe by calorimetry takes days, too slow for reformulation."],
  "advance_facts": [
   "Outlet moisture error below 0.25% across recipes.",
   "At least 80% of stickiness events predicted with 10 minutes' warning at under 1 false alarm per shift.",
   "A learned sticky-point model from recipe composition, replacing calorimetry for screening.",
   "Stable closed-loop control of dryer conditions to avoid deposits."],
  "uncertainties": [
   U("Whether sticky-point temperature can be predicted from composition and humidity accurately enough for control.", "Glass transition of multi-component seasoning powders depends on interactions not captured by published mixing rules."),
   U("Whether dynamic stickiness could be predicted from the hybrid model's particle temperature and moisture states.", "The model's internal states had not been validated against deposition onset."),
   U("Whether control actions to avoid stickiness would conflict with moisture targets.", "Lowering outlet temperature reduces stickiness but raises moisture; the feasible region was unknown.")],
  "work_chronology": [
   C("July to September 2024", "Measured glass transition for 46 recipes at 4 humidities.", "Learned composition model predicted sticky point within 3.1 C."),
   C("October to November 2024", "Linked the sticky-point model to the hybrid dryer model states.", "Outlet moisture error 0.18%."),
   C("December 2024 to February 2025", "Tested stickiness-event prediction on 9 months of dryer logs with 142 logged deposit events.", "83% predicted at 10-minute horizon, 0.6 false alarms per shift."),
   C("March to May 2025", "Ran a closed-loop trial adjusting inlet temperature and feed rate on the pilot dryer.", "Deposits cut 40% but moisture oscillated plus or minus 0.4%: controller unstable at recipe changes."),
   C("June 2025", "Reviewed controller design.", "Move to constrained model-predictive control agreed for FY2026.")],
  "outcome_and_boundary": [
   "Resolved: sticky-point prediction and dynamic stickiness warnings meet targets.",
   "Unresolved: stable closed-loop control at recipe changes.",
   "Excluded: production installation of warnings on the Stanmoor dryer, which is routine engineering.",
   "Pilot output not sold."],
  "era_notes": ERA_AI})

SV_PEOPLE = ["Dr Priya Natarajan, Head of Data Science & AI (competent professional)",
             "Tom Haverley, Principal Polymer Engineer, sealing (competent professional)",
             "Dr Helena Varga, Head of Packaging Technology (competent professional)"]
SV_NAME = "Machine-vision seal inspection for mono-material packs"
write(2024, "FCB-2024-005",
 "A FORESIGHT project, run with CIRCLE, to inspect the seals of recyclable mono-material packs at line speed. Ferngrove's move from metallised laminates to all-PE and mono-PP films removed the contrast that existing vision systems relied on: mono-PE seals are translucent, and channel leaks of 50-200 micrometres are almost invisible. Existing backlit inspection found 61% of channel leaks on the new films. In FY2024 the team tested polarised-light imaging, which shows the stress pattern in oriented PE where a seal has flowed properly, combined with a convolutional anomaly-detection model trained mostly on good seals, since defects are rare. On 3,200 seeded and 41,000 production-like packs it found 89% of channel leaks at a 3.5% false-reject rate, short of the 98% and 0.5% targets. Work continues into FY2025.",
 {"project_name": SV_NAME,
  "programme": FORE + "machine-learning method development; vision strand supporting the CIRCLE recyclable packaging programme",
  "field_science_technology": "Computer science: computer vision - polarised-light imaging and anomaly detection for low-contrast seal defects in oriented polyethylene films",
  "dates": "Project start September 2023; FY2024 phase September 2023 to June 2024; continues into FY2025",
  "people": SV_PEOPLE,
  "baseline_facts": [
   "CIRCLE's all-PE MDO laminate reached full line speed in January 2024; seal window work (FCB-2023-011) widened the window to 14 C, but residual channel leaks of 50-200 micrometres still occur at about 0.3% of packs.",
   "Backlit vision systems in use for metallised laminates detected over 95% of seal contamination; on translucent mono-PE seals Ferngrove measured 61% recall for channel leaks.",
   "Convolutional neural network classifiers were mature by 2023 but need many defect examples; Ferngrove had fewer than 300 genuine leak images.",
   "Published unsupervised anomaly-detection methods for industrial inspection (trained on good samples) performed well on benchmark textures but had not been shown on translucent film seals.",
   "Polarised-light stress imaging was used in laboratory analysis of polymer films but not for in-line seal inspection.",
   "Leak testing by vacuum decay is destructive and samples only 1 in 500 packs."],
  "advance_facts": [
   "In-line detection of at least 98% of channel leaks of 50 micrometres or more at 150 packs per minute, with false rejects at or below 0.5%.",
   "A seal-imaging method that makes seal flow visible in oriented PE films, which existing vision systems cannot do.",
   "An anomaly-detection approach that reaches this performance with few defect examples."],
  "uncertainties": [
   U("Whether polarised light shows seal defects in MDO-PE reliably across film batches.", "Orientation varies between film batches, changing the stress pattern; whether defects stand out from this variation was unknown."),
   U("Whether anomaly detection trained on good seals could reach 98% recall at low false-reject rates.", "Published results on industrial benchmarks did not include translucent seals; achievable performance had to be measured."),
   U("Whether imaging and inference could run within the 400 ms per pack available at 150 packs per minute.", "Polarised imaging needs multiple exposures; total time was unknown."),
   U("How to get enough defect examples to validate recall at 98%.", "Natural leaks are rare; seeded defects might not resemble real ones.")],
  "work_chronology": [
   C("September to October 2023", "Measured baseline backlit inspection on 12,000 packs with 180 seeded leaks.", "Recall 61%, false reject 1.2%."),
   C("November 2023", "Built a polarised-light imaging rig with four polariser angles on the packaging hall form-fill-seal rig.", "Seal flow patterns visible; defects visible to inspectors in 93% of seeded cases."),
   C("December 2023 to February 2024", "Trained a convolutional anomaly-detection model on 38,000 good-seal images.", "Recall 82% at 3.5% false reject."),
   C("March to April 2024", "Added film-batch normalisation using reference images from each reel.", "Recall 89% at 3.5% false reject; batch-to-batch variation halved."),
   C("May 2024", "Measured timing at 150 packs per minute.", "Imaging plus inference 310 ms per pack on an edge processor."),
   C("June 2024", "Validated on 3,200 seeded and 41,000 production-like packs.", "Recall 89%, false reject 3.5%; most misses were short leaks at seal ends.")],
  "outcome_and_boundary": [
   "Resolved: polarised imaging makes seal flow visible, and timing fits line speed.",
   "Unresolved: recall (89%) and false rejects (3.5%) are short of targets.",
   "Next year: a second sensing mode and synthetic defect generation.",
   "Excluded: any production line installation."],
  "era_notes": ERA_AI})

write(2025, "FCB-2024-005",
 "Final year of FORESIGHT's seal inspection for recyclable mono-material packs. FY2024's polarised-light imaging with anomaly detection found 89% of channel leaks at a 3.5% false-reject rate; most misses were short leaks at the ends of seals. In FY2025 the team added thermal imaging just after the sealing jaws, which shows leaks as cool channels in the cooling seal, fused the two images in one model, and generated synthetic defect images to train and test it. Across three film structures at 150 packs per minute, the system found 98.4% of channel leaks with 0.4% false rejects. The method was codified in January 2025 and the R&D ended. Installing the system on production lines is excluded.",
 {"project_name": SV_NAME,
  "programme": FORE + "machine-learning method development; vision strand supporting the CIRCLE recyclable packaging programme; final year",
  "field_science_technology": "Computer science: computer vision - fusion of polarised-light and thermal imaging with anomaly detection for low-contrast seal defects in mono-material films",
  "dates": "Project running since September 2023; FY2025 phase July 2024 to January 2025 (R&D ended at codification, 31 January 2025)",
  "people": SV_PEOPLE,
  "baseline_facts": [
   "At the end of FY2024 polarised-light imaging with a convolutional anomaly-detection model found 89% of channel leaks at 3.5% false rejects, against targets of 98% and 0.5%.",
   "Most misses were short leaks (under 3 mm long) at seal ends, where polarised stress patterns are naturally irregular.",
   "Imaging plus inference took 310 ms per pack, within the 400 ms available at 150 packs per minute.",
   "Thermal imaging of seals had been reported in research for detecting contamination in opaque laminates, but not for channel leaks in translucent PE or in combination with polarised imaging.",
   "Ferngrove had fewer than 300 genuine leak images; FY2024 validation relied on 3,200 seeded defects."],
  "advance_facts": [
   "At least 98% recall at or below 0.5% false rejects across all three CIRCLE film structures at 150 packs per minute.",
   "A fused polarised and thermal imaging method for translucent seals, not previously demonstrated.",
   "A synthetic defect method validated as representative of real leaks."],
  "uncertainties": [
   U("Whether thermal imaging after the jaws shows short end-of-seal leaks that polarised imaging misses.", "The thermal signature of leaks in thin PE seals cooling in seconds was not characterised."),
   U("Whether fusing two imaging modes would keep within the 400 ms timing budget.", "Adding a second camera and model increases latency; achievable time was unknown."),
   U("Whether synthetic defect images would match real ones well enough for training and validation.", "Synthetic defects can teach models artefacts; their validity had to be tested against real leaks.")],
  "work_chronology": [
   C("July 2024", "Added a thermal camera 120 mm after the sealing jaws.", "Short end-of-seal leaks visible as 2-4 C cool channels."),
   C("August to September 2024", "Built synthetic defect generation from 280 real leak images.", "Model trained on synthetic plus real defects matched real-only recall within 1 point on held-out real leaks."),
   C("September to November 2024", "Developed a fused two-channel anomaly model.", "Recall 97.1% at 0.6% false rejects."),
   C("November 2024", "Optimised the model for the edge processor.", "Total latency 18 ms inference, 340 ms with imaging."),
   C("December 2024 to January 2025", "Validated on three film structures, 61,000 packs, 2,400 seeded and 87 natural leaks.", "Recall 98.4%, false rejects 0.4%."),
   C("January 2025", "Issued close-out report and specification.", "Codified 31 January 2025.")],
  "outcome_and_boundary": [
   "Resolved: all targets met on all three film structures.",
   "R&D ended on 31 January 2025, when the method was codified.",
   "Excluded: buying and installing the system on production lines, and operator training.",
   "Test packs were not sold."],
  "era_notes": ERA_AI})

write(2024, "FCB-2024-006",
 "A FORESIGHT project to grade crisping potatoes at intake using hyperspectral imaging, which records hundreds of wavelength bands for every pixel. Kestle needs to know about internal defects (bruising, hollow heart) and reducing sugars before frying, because sugars drive colour and acrylamide. Laboratory checks sample a few tubers per load. In FY2024 the team built a hyperspectral imaging rig on the Stanmoor intake belt, collected images of 9,600 tubers with destructive reference tests, and trained models to classify defects and predict reducing sugars. Defect detection reached 91% recall at 4% false positives. Sugar prediction was weaker (error 0.07% fresh weight), and the spectral signal for sugar shifted with storage temperature. Work continues into FY2025.")

write(2025, "FCB-2024-006",
 "Second year of FORESIGHT's hyperspectral grading of crisping potatoes. FY2024 reached 91% recall for internal defects, but reducing-sugar prediction (error 0.07% fresh weight) was not good enough to steer acrylamide control because the sugar signal shifts with tuber storage temperature. In FY2025 the team built storage-temperature-aware models using store logs and a domain-adaptation step that aligns spectra between stores. Across the 2024 crop, sugar prediction error fell to 0.04% fresh weight for tubers stored at 8-10 C, but tubers reconditioned after cold storage still gave errors of 0.06%. Defect detection was codified at 93% recall. The sugar work continues into FY2026. Using the defect model at intake is routine and excluded.")

write(2025, "FCB-2025-006",
 "A new FORESIGHT project to detect developing faults in filler valves on the Larchfield drinks lines from vibration and flow signals, processed on small devices at the line. Faulty valves give under-filled or over-filled bottles and are found today only after they fail. Genuine failures are rare, so there are few labelled examples to learn from. In FY2025 the team instrumented 48 valves on one filler, collected seven months of data, and compared unsupervised anomaly-detection models that learn normal valve behaviour. A model using flow-profile features found 7 of 9 valve faults with a median of 3 days' warning, at 1.4 false alarms per week. Running the model within the memory limits of the edge devices required cutting it to a fifth of its size, which lost one detection. Work continues into FY2026.")

SC_PEOPLE = ["Dr Priya Natarajan, Head of Data Science & AI (competent professional)",
             "Dr Marta Kowalczyk, Principal Machine Learning Scientist (competent professional)",
             "Dr Kieran Doyle, Head of Process Engineering, changeover physics (competent professional)"]
write(2025, "FCB-2025-001",
 "A new FORESIGHT project on production scheduling. Ferngrove's biscuit and snack lines run hundreds of SKU runs a fortnight, and the time and yield lost at each changeover depends on which recipe follows which. Schedulers use fixed changeover tables, but after a decade of reformulation those tables are wrong by up to 40%. The project trains models that predict changeover time and yield loss from recipe and line data, then embeds those models inside the scheduling optimiser. Embedding a neural network made the optimisation intractable: over 6 hours for two lines. Embedding a tree ensemble with a decomposition by line solved each line-week in 22 minutes, and back-tests showed 9% less changeover yield loss. Coupling lines that share mixers is still unsolved. Work continues. Integration with the planning and ERP systems is excluded.",
 {"project_name": "Production scheduling with learned changeover surrogates",
  "programme": FORE + "machine-learning method development; new optimisation strand in FY2025",
  "field_science_technology": "Mathematics: operational research - mixed-integer optimisation with embedded machine-learned surrogate constraints for sequence-dependent production scheduling",
  "dates": "Project start July 2024; FY2025 phase July 2024 to June 2025; continues into FY2026",
  "people": SC_PEOPLE,
  "baseline_facts": [
   "Ferngrove schedules 14 biscuit and snack lines over a two-week horizon, about 600 SKU runs, using fixed sequence-dependent changeover tables.",
   "Measured against 18 months of line logs, the tables were wrong by a mean of 34 minutes per changeover and up to 40% for reformulated recipes.",
   "Published 'optimisation with constraint learning' methods (2020-23) embed trained decision trees or ReLU neural networks as mixed-integer constraints, but had been shown on small problems with tens of decisions.",
   "Standard scheduling solvers handle sequence-dependent setups only from fixed matrices; they cannot use predictions that depend on recipe features and line state.",
   "Yield loss at changeover (product off-spec during transitions) was not modelled at all in the existing schedule."],
  "advance_facts": [
   "Learned surrogates predicting changeover time with mean error under 15 minutes and yield loss within 10%.",
   "Embedding those surrogates in a scheduling optimiser that solves a full line-week within 30 minutes.",
   "At least 8% lower changeover yield loss in back-tests against the current schedules.",
   "A tractable method for surrogate-embedded scheduling at industrial scale, beyond the published small-problem results."],
  "uncertainties": [
   U("Whether changeover time and yield loss can be learned accurately from recipe features and line logs.", "Changeover depends on cleaning, temperature and dough transitions; how much is predictable from available data was unknown."),
   U("Whether surrogate models could be embedded in a mixed-integer scheduling problem of this size and still solve in time.", "Published results were on small problems; solver behaviour at about 600 runs was unknown."),
   U("Whether schedules optimised against surrogates would hold up when surrogates are wrong for new recipes.", "Optimisers exploit model errors; robustness had to be tested."),
   U("How to handle coupling between lines that share mixers.", "Shared resources link the per-line problems, breaking the decomposition.")],
  "work_chronology": [
   C("July to August 2024", "Extracted 11,800 changeovers from 18 months of line logs.", "Table error confirmed: mean 34 minutes."),
   C("September to October 2024", "Trained gradient-boosted and neural surrogates for changeover time and yield loss.", "Changeover mean error 11 minutes; yield loss within 9%."),
   C("November to December 2024", "Embedded a ReLU network surrogate in the mixed-integer model for two lines.", "No solution within 6 hours: intractable."),
   C("January to February 2025", "Embedded a tree-ensemble surrogate with decomposition by line.", "Each line-week solved in 22 minutes."),
   C("March to April 2025", "Back-tested 26 weeks of schedules.", "Changeover yield loss down 9%; total changeover time down 12%."),
   C("May 2025", "Tested robustness by adding uncertainty bounds for new recipes.", "Schedules within 2% of nominal performance when surrogates were 20% wrong."),
   C("June 2025", "Tried coordinating lines sharing mixers.", "Solve time over 4 hours: coupling unresolved.")],
  "outcome_and_boundary": [
   "Resolved: accurate surrogates and tractable per-line scheduling with embedded surrogates.",
   "Unresolved: coupled lines sharing mixers.",
   "Excluded: integration with the planning and ERP systems, planner user interface, and use of schedules in production.",
   "Cloud compute for training and solving was in the R&D account only."],
  "era_notes": ERA_AI})

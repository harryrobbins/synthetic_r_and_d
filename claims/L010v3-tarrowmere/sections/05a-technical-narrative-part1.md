## 5. Technical Narrative

### 5.1 Introduction and structure of this report

This report covers the technical work done by Tarrowmere Biologics Ltd ("the Company") between 1 April 2024 and 31 March 2025 on project TBL-P1 "AMBIENT-HS". It sets out the baseline, the advance in science or technology that was sought, the uncertainties encountered, the method used to resolve them, a dated work log, the outcome and the boundaries of the project. The report has been prepared with reference to the Department for Science, Innovation and Technology Guidelines on the meaning of research and development for tax purposes. The work was carried out in the United Kingdom, in the Company's Penmarsh laboratory, by staff under the direction of Dr Ingrid Valtonen, Principal Scientist, the competent professional for the claim. Square-bracketed references refer to the evidence index in section 07.

### 5.2 Project summary

The Company makes a nanobody-alkaline phosphatase conjugate, TBL-C3, which is the detection reagent in a quantitative, high-sensitivity point-of-care cardiac troponin I assay. As supplied today, the reagent is a lyophilised cake that must be kept at 2–8°C. Project TBL-P1 aimed to produce a formulation and freeze-drying process that would let the reagent sit at 25°C and 60% relative humidity for twelve months with no more than 10% loss of signal. The reagent would come in a single-vial format, so the assay could be stored and shipped with no cold chain.

The project started on 1 April 2024, after the Company's earlier work on the conjugate and the assay, which was finished in the previous financial year and is not claimed. It continues beyond the period end, because the twelve-month real-time stability study begun in December 2024 will not complete until December 2025.

### 5.3 Technology background and baseline

The project sits within protein formulation and lyophilisation for in-vitro diagnostics. The field's techniques include freeze-drying, spray-drying and vacuum foam drying. Its ingredients include glass-forming sugars (sucrose, trehalose, raffinose), polyols (mannitol, sorbitol), polymers (dextran, polyvinylpyrrolidone, hydroxyethyl starch), amino acids (arginine, glycine, histidine), non-ionic surfactants (polysorbate 20 and 80, poloxamer 188) and buffers (phosphate, Tris, histidine, citrate). Its analytical tools include differential scanning calorimetry, freeze-drying microscopy, Karl Fischer titration, size-exclusion chromatography and dynamic light scattering.

The state of the art for lyophilised immunoassay reagents is a sucrose or trehalose glass with a crystalline bulking agent, buffered near neutral pH and stored at 2–8°C. Published work and commercial products show that room-temperature storage over several months is achievable for full-length antibodies and for certain individual enzymes. Storage at 40°C has long been used as a standard predictor of long-term stability, usually analysed with an Arrhenius model.

Nothing was known about how to stabilise a covalently linked nanobody-alkaline phosphatase conjugate at 25°C for twelve months. The Company searched published, commercial and competitor sources for any formulation able to do this. It reviewed the scientific literature, patent databases, the product literature of leading diagnostic reagent suppliers, and the stability claims in publicly available instructions for use of comparable assays. It found no formulation reported to do so for a conjugate of this architecture. The conjugate is linked through a succinimidyl-cyclohexane maleimide (SMCC-type) bridge, which creates a hydrophobic patch at the nanobody-enzyme junction, and conjugates of this type are known to be prone to aggregation on drying. Standard industry formulations did not meet the target when applied to TBL-C3, as the Company's own baseline work demonstrated.

The existing formulation, TBL-F1 (5% sucrose, 2% mannitol, 20 mM phosphate, pH 7.4), was tested at the start of the project. After six weeks at 40°C and 75% relative humidity it kept 64% of its starting signal in the reference assay, a loss of 36%. Size-exclusion chromatography showed 11.2% of the conjugate as high-molecular-weight species at six weeks, up from 1.4% at time zero, and residual moisture in the cake was 2.9%. These results are in notebook pages TBL-LB-0101 to TBL-LB-0108 and form the starting point against which the advance is assessed.

### 5.4 The advance sought

The advance sought was a lyophilised nanobody-enzyme conjugate reagent that met each of the acceptance criteria below. Dr Valtonen set them and the Technical Director approved them on 28 March 2024. They are recorded in the project protocol [TBL-DOC-P1-001].

| Criterion | Target |
|---|---|
| Retained specific signal after 12 months at 25°C / 60% RH | at least 90% of initial |
| Retained signal after 12 weeks at 40°C / 75% RH | at least 85% of initial |
| High-molecular-weight species by SEC after storage | no more than 3% |
| Residual moisture of the cake | no more than 1.5% |
| Vial-to-vial coefficient of variation of signal | below 8% |
| Reconstitution time | under 60 seconds |
| Total freeze-drying cycle time | under 72 hours |

Meeting these criteria would advance overall knowledge in protein formulation: it would show how to stabilise a covalent nanobody-enzyme conjugate with a hydrophobic bridge in a dried glass at ambient temperature. The advance goes beyond the Company's own products, because the formulation principles and cycle design required are not in the public domain and could not readily be deduced.

### 5.5 Technological uncertainties

Four technological uncertainties existed at the start of the project. A competent professional in the field could not have known the answers, or worked them out readily.

**Uncertainty 1: aggregation of the conjugate during drying.** It was not known whether any combination of glass-forming sugars, polymers, amino acids and surfactants could prevent TBL-C3 from aggregating during freezing and during primary and secondary drying, given the hydrophobic SMCC bridge. Preferential exclusion theory holds that sugars protect proteins by replacing water, but the behaviour of a chemically modified, two-domain conjugate with an exposed hydrophobic patch is not predicted by the models built for single proteins.

**Uncertainty 2: the cycle window.** It was not known whether a freeze-drying cycle could be designed that stayed below the collapse temperature of the concentrate while producing a cake with residual moisture below 1.5% in under 72 hours. The collapse temperature of any candidate was unknown until it had been measured, and adding more glass-forming material to protect the conjugate was expected to lower it.

**Uncertainty 3: vial-to-vial variability.** It was not known whether the large spread between vials expected from random ice nucleation could be reduced below an 8% coefficient of variation in a way that suited both the cycle and a practical production process.

**Uncertainty 4: predictive value of accelerated stability.** It was not known whether stability at 40°C would predict stability at 25°C for a conjugate whose degradation depends on the moisture in the cake as well as on temperature. If accelerated data could not be extrapolated reliably, the Company would have no way of establishing a twelve-month result within the project's timescale.

### 5.6 Methodology

The project followed a systematic method with four stages. The stages were planned in the project protocol and used throughout. Stage 1 was baseline measurement of the existing formulation, followed by a screening designed experiment across excipient classes, using a fractional factorial design analysed in the Company's statistical design software. Stage 2 measured the glass transition of the maximally freeze-concentrated solution (Tg') and the collapse temperature of the leading candidates, and then designed cycles with shelf temperature and chamber pressure set from those values. Stage 3, applied whenever a candidate failed, characterised the failure, wrote down a hypothesis and designed the next formulation to test it, including by molecular dynamics simulation of the conjugate and excipients. Stage 4 was a three-lot study at three storage conditions, with predefined time points and statistical analysis of degradation kinetics.

Every experiment was logged in a numbered laboratory notebook with a hypothesis, a predefined acceptance criterion and a result. Negative results were recorded in the same way as positive ones. The Technical Director reviewed progress at monthly project reviews, with minutes held as TBL-MIN-2024-04 to TBL-MIN-2025-03.

The main analytical readout was the specific signal of the reconstituted conjugate in the Company's reference sandwich assay at a defined troponin I concentration, expressed as a percentage of the time-zero value for the same lot. Aggregation was measured by size-exclusion chromatography and dynamic light scattering, and residual moisture by coulometric Karl Fischer titration. Cake appearance and reconstitution time were recorded visually and with a stopwatch.

### 5.7 Work log: first formulation iteration (April to June 2024)

**1 to 12 April 2024: baseline characterisation.** Dr Callum Rhydderch measured the existing formulation TBL-F1 and recorded the results above [TBL-LB-0101 to 0108]. The existing approach was well short of the target, and the loss of signal came with aggregation, not just loss of enzymatic activity.

**15 April to 24 May 2024: screening designed experiment.** A 48-run fractional factorial tested three glass formers (sucrose, trehalose, raffinose), three bulking agents (none, mannitol, glycine), two buffers (phosphate, histidine) and two surfactant levels. The design and analysis are in file TBL-DOE-0001, with notebook pages TBL-LB-0112 to 0149. Candidates TBL-F2, TBL-F3 and TBL-F4 were carried forward. After four weeks at 40°C they retained between 41% and 71% of signal. The best, TBL-F4 (6% trehalose, 1% glycine, 20 mM histidine, 0.01% polysorbate 20), retained 71% but with 8.9% high-molecular-weight species. The crystalline bulking agents gave the worst results. The Company had not predicted this, since mannitol and glycine are the usual choice for cake elegance in this field.

**3 to 14 June 2024: thermal characterisation.** Samples of TBL-F2, F3 and F4 went to the University of Penmarsh pharmaceutical characterisation unit for differential scanning calorimetry and freeze-drying microscopy [invoice UW-2024-118, report UW-R-0457]. The measured Tg' values were between −35°C and −32°C. TBL-F4 collapsed at −31°C, which is lower than the Company's earlier assumption of about −27°C for similar concentrates. The result ruled out the cycle used in the first screening runs, where the shelf temperature in primary drying had set a product temperature above the collapse point. It also explained the partial collapse seen in some vials during those runs.

**Outcome of iteration 1.** The first iteration showed that aggregation on drying was the dominant failure mode, that crystalline bulking agents harmed the conjugate, and that the collapse temperature was lower than assumed. No candidate came close to the 85% target at 40°C. A different approach was needed to tackle the aggregation, and the Technical Director approved a second iteration at the monthly review of 28 June 2024 [TBL-MIN-2024-06].

### 5.8 Work log: second formulation iteration and cycle development (July to September 2024)

**1 to 26 July 2024: amorphous-only formulations with aggregation suppressors.** Dr Valtonen's hypothesis, recorded at TBL-LB-0171, was that the hydrophobic SMCC bridge promoted self-association as the unfrozen fraction concentrated. She expected arginine, an amino acid known to suppress protein-protein association in solution, together with a higher surfactant level, to reduce this. Formulations TBL-F5 (5% trehalose, 50 mM arginine glutamate, 20 mM histidine, 0.02% polysorbate 20) and TBL-F6 (the same with sucrose) were prepared with no crystalline component. After four weeks at 40°C, TBL-F5 retained 82% of signal with 4.7% high-molecular-weight species, and TBL-F6 retained 78%. This was a significant gain on iteration 1 but still short of the 85% target. Arginine seemed to depress the collapse temperature further, to −34°C for TBL-F5.

**5 August to 20 September 2024: freeze-drying cycle development.** Twelve lyophilisation runs were made on the benchtop freeze-dryer using TBL-F5 and TBL-F6. Shelf temperature, chamber pressure, ramp rate and the use of an annealing step were all varied [TBL-LB-0186 to 0231]. Three of the twelve gave collapsed cakes and were discarded. A conservative primary drying at a shelf temperature of −32°C and a pressure of 8 Pa gave elegant cakes, but primary drying took 61 hours and residual moisture was 2.4%, outside the target. An annealing hold at −20°C for three hours before primary drying, plus a secondary drying ramp to 30°C, cut residual moisture to 1.6% but stretched the total cycle to 78 hours, missing the 72-hour target. Raising the shelf temperature to shorten the cycle brought back partial collapse at the shelf edges.

From these runs the Company concluded that arginine-based formulations could not be dried quickly enough without a higher collapse temperature. It needed another way of raising the glass transition of the dried matrix that did not rely on a crystalline component.

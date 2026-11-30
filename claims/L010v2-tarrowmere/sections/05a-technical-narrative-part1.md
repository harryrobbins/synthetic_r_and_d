## 5. Technical Narrative

### 5.1 Introduction and structure of this report

This section describes the technical work Tarrowmere Biologics Ltd ("the Company") carried out between 1 April 2024 and 31 March 2025 on project TBL-P1 "AMBIENT-HS". It covers the baseline the work was measured against, the advance in science or technology that was sought, the technical uncertainties met along the way, the method used to resolve them, a dated work log, the outcome and the limits of the project. The report follows the Department for Science, Innovation and Technology Guidelines on the meaning of research and development for tax purposes.

The work took place in the United Kingdom, in the Company's Penmarsh laboratory, by staff under the direction of Dr Ingrid Valtonen, Principal Scientist, who is the competent professional for the claim. Square-bracketed references point to the evidence index in section 07.

### 5.2 Project summary

The Company makes a nanobody-alkaline phosphatase conjugate, designated TBL-C3, which serves as the detection reagent in a quantitative, high-sensitivity point-of-care cardiac troponin I assay. As things stand, the reagent ships as a lyophilised cake that has to be kept at 2–8°C. Project TBL-P1 set out to devise a formulation and freeze-drying process that would let the reagent be stored at 25°C and 60% relative humidity for twelve months, losing no more than 10% of its signal, in a single-vial format, so the assay could be stored and shipped without a cold chain.

The project started on 1 April 2024. It came after the Company's earlier work on the conjugate and the assay, which finished in the previous financial year and is not claimed here. The project runs past the end of the period: the twelve-month real-time stability study begun in December 2024 will not finish until December 2025.

### 5.3 Technology background and baseline

**Field.** The project sits within protein formulation and lyophilisation for in-vitro diagnostics. Techniques in the field include freeze-drying, spray-drying, vacuum foam drying, glass-forming sugars (sucrose, trehalose, raffinose), polyols (mannitol, sorbitol), polymers (dextran, polyvinylpyrrolidone, hydroxyethyl starch), amino acids (arginine, glycine, histidine), non-ionic surfactants (polysorbate 20 and 80, poloxamer 188), buffers (phosphate, Tris, histidine, citrate), differential scanning calorimetry, freeze-drying microscopy, Karl Fischer titration, size-exclusion chromatography and dynamic light scattering.

**State of the art.** The standard for lyophilised immunoassay reagents is a sucrose or trehalose glass with a crystalline bulking agent, buffered near neutral pH and kept at 2–8°C. Published work and commercial products show that room-temperature storage for several months can be achieved for full-length antibodies and for some individual enzymes. The industry has also long used storage at 40°C as a quick predictor of long-term stability, usually analysed with an Arrhenius model.

**What was not known.** The Company looked for any published, commercial or competitor formulation able to keep a covalently linked nanobody-alkaline phosphatase conjugate stable at 25°C for twelve months. It reviewed the scientific literature, patent databases, the product literature of the main diagnostic reagent suppliers and the stability claims in publicly available instructions for use of comparable assays. It found no formulation reported to do this for a conjugate of the same design. The conjugate is joined by a succinimidyl-cyclohexane maleimide (SMCC-type) bridge, which puts a hydrophobic patch at the junction between nanobody and enzyme. Conjugates of this kind are known to aggregate on drying. The standard formulations, tried on TBL-C3, missed the target, as the Company's own baseline work showed.

**The Company's baseline measurement.** The existing formulation, TBL-F1 (5% sucrose, 2% mannitol, 20 mM phosphate, pH 7.4), was tested at the start of the project. After six weeks at 40°C and 75% relative humidity it kept 64% of its starting signal in the Company's reference assay, a 36% loss. Size-exclusion chromatography found 11.2% of the conjugate as high-molecular-weight species at six weeks, against 1.4% at time zero. Residual moisture in the cake was 2.9%. These measurements, logged in notebook pages TBL-LB-0101 to TBL-LB-0108, are the reference point against which the advance is judged.

### 5.4 The advance sought

The advance sought was a lyophilised nanobody-enzyme conjugate reagent meeting every one of the acceptance criteria below. Dr Valtonen set them and the Technical Director approved them on 28 March 2024, and they are recorded in the project protocol [TBL-DOC-P1-001].

| Criterion | Target |
|---|---|
| Retained specific signal after 12 months at 25°C / 60% RH | at least 90% of initial |
| Retained signal after 12 weeks at 40°C / 75% RH | at least 85% of initial |
| High-molecular-weight species by SEC after storage | no more than 3% |
| Residual moisture of the cake | no more than 1.5% |
| Vial-to-vial coefficient of variation of signal | below 8% |
| Reconstitution time | under 60 seconds |
| Total freeze-drying cycle time | under 72 hours |

Reaching this would advance overall knowledge or capability in protein formulation, namely how to stabilise a covalent nanobody-enzyme conjugate with a hydrophobic bridge in a dried glass at ambient temperature. It is not just an advance for the Company's own products, since the formulation principles and cycle design needed are not in the public domain and could not easily be worked out.

### 5.5 Technological uncertainties

These technological uncertainties were present at the start of the project. A competent professional working in the field could not have known the answers, or easily worked them out.

**Uncertainty 1: aggregation of the conjugate during drying.** Nobody knew whether any mix of glass-forming sugars, polymers, amino acids and surfactants could stop TBL-C3 aggregating during freezing and during primary and secondary drying, given the hydrophobic SMCC bridge. Preferential exclusion theory says sugars protect a protein by replacing water, but the behaviour of a chemically modified, two-domain conjugate with an exposed hydrophobic patch is not predicted by models built for single proteins.

**Uncertainty 2: the cycle window.** Nobody knew whether a freeze-drying cycle could be designed that stayed below the collapse temperature of the concentrate while still producing a cake with residual moisture under 1.5% in less than 72 hours. The collapse temperature of any candidate was unknown until measured, and adding more glass-forming material to protect the conjugate was expected to lower it.

**Uncertainty 3: vial-to-vial variability.** Nobody knew whether the large vial-to-vial spread expected from random ice nucleation could be brought below an 8% coefficient of variation while staying compatible with the cycle and a practical production process.

**Uncertainty 4: predictive value of accelerated stability.** Nobody knew whether stability at 40°C would predict stability at 25°C for a conjugate whose degradation depends on moisture in the cake as well as temperature. If accelerated data could not be reliably extrapolated, the Company would have no way of establishing a twelve-month result within the project's timescale.

### 5.6 Methodology

The Company used a systematic four-stage method, set out in the project protocol and followed throughout.

1. **Baseline and screening.** Measurement of the existing formulation, then a screening designed experiment across excipient classes, using a fractional factorial design analysed in the Company's statistical design software.
2. **Thermal characterisation and cycle design.** Measurement of the glass transition of the maximally freeze-concentrated solution (Tg') and of the collapse temperature of the leading candidates, then design of cycles with shelf temperature and chamber pressure set from those measurements.
3. **Mechanistic investigation and redesign.** Where a candidate failed, the failure was characterised, a hypothesis written down, and the next formulation designed to test it, including by molecular dynamics simulation of the conjugate and excipients.
4. **Stability confirmation.** A three-lot study at three storage conditions, with predefined time points and statistical analysis of the degradation kinetics.

Each experiment went into a numbered laboratory notebook with a recorded hypothesis, a predefined acceptance criterion and a result. Negative results were logged the same way as positive ones. The Technical Director reviewed progress at monthly project reviews, and the minutes are held as TBL-MIN-2024-04 to TBL-MIN-2025-03.

The main analytical readout was the specific signal of the reconstituted conjugate in the Company's reference sandwich assay at a set troponin I concentration, expressed as a percentage of the time-zero value for the same lot. Aggregation was measured by size-exclusion chromatography and dynamic light scattering. Residual moisture was measured by coulometric Karl Fischer titration. Cake appearance and reconstitution time were recorded by eye and with a stopwatch.

### 5.7 Work log: first formulation iteration (April to June 2024)

**1 to 12 April 2024: baseline characterisation.** Dr Callum Rhydderch measured the existing formulation TBL-F1 and logged the results above [TBL-LB-0101 to 0108]. The outcome confirmed the existing approach was well short of the target and that aggregation, not just loss of enzyme activity, went along with the signal loss.

**15 April to 24 May 2024: screening designed experiment.** A 48-run fractional factorial experiment tested three glass formers (sucrose, trehalose, raffinose), three bulking agents (none, mannitol, glycine), two buffers (phosphate, histidine) and two surfactant levels. The design and analysis are in file TBL-DOE-0001, with notebook pages TBL-LB-0112 to 0149. Candidates TBL-F2, TBL-F3 and TBL-F4 were taken forward. After four weeks at 40°C they kept between 41% and 71% of signal. The best, TBL-F4 (6% trehalose, 1% glycine, 20 mM histidine, 0.01% polysorbate 20), kept 71% but showed 8.9% high-molecular-weight species. Crystalline bulking agents gave the worst results, which the Company had not expected, since mannitol and glycine are the usual choice for cake elegance in this field.

**3 to 14 June 2024: thermal characterisation.** The Company sent samples of TBL-F2, F3 and F4 to the University of Penmarsh pharmaceutical characterisation unit for differential scanning calorimetry and freeze-drying microscopy [invoice UW-2024-118, report UW-R-0457]. The measured Tg' values fell between −35°C and −32°C. The collapse temperature of TBL-F4 was −31°C, lower than the roughly −27°C the Company had assumed for similar concentrates. That ruled out the cycle used in the first screening runs, since primary drying had been set at a product temperature above the collapse point, and it explained the partial collapse in some vials seen in those runs.

**Outcome of iteration 1.** The first iteration showed that aggregation on drying was the main failure mode, that crystalline bulking agents damaged the conjugate, and that the collapse temperature was lower than assumed. None of the candidates came close to the 85% target at 40°C. The aggregation problem needed a change of approach, and the Technical Director approved a second iteration at the monthly review of 28 June 2024 [TBL-MIN-2024-06].

### 5.8 Work log: second formulation iteration and cycle development (July to September 2024)

**1 to 26 July 2024: amorphous-only formulations with aggregation suppressors.** Dr Valtonen's hypothesis, logged at TBL-LB-0171, was that the hydrophobic SMCC bridge was driving self-association while the unfrozen fraction concentrated, and that arginine, an amino acid known to suppress protein-protein association in solution, together with a higher surfactant level, would reduce it. TBL-F5 (5% trehalose, 50 mM arginine glutamate, 20 mM histidine, 0.02% polysorbate 20) and TBL-F6 (the same with sucrose) were made with no crystalline component. After four weeks at 40°C, TBL-F5 kept 82% of signal with 4.7% high-molecular-weight species, and TBL-F6 kept 78%. That was a clear improvement on iteration 1 but still short of the 85% target. Arginine seemed to pull the collapse temperature down further, to −34°C for TBL-F5.

**5 August to 20 September 2024: freeze-drying cycle development.** Twelve lyophilisation runs were carried out on the benchtop freeze-dryer using TBL-F5 and TBL-F6, varying shelf temperature, chamber pressure, ramp rate and whether an annealing step was used [TBL-LB-0186 to 0231]. Three of the twelve produced collapsed cakes and were discarded. A cautious primary drying at a shelf temperature of −32°C and 8 Pa gave attractive cakes but a primary drying time of 61 hours and residual moisture of 2.4%, outside the target. Adding an annealing hold at −20°C for three hours before primary drying and a secondary drying ramp to 30°C brought residual moisture down to 1.6% but stretched the total cycle to 78 hours, missing the 72-hour target. Raising the shelf temperature to shorten the cycle brought partial collapse back at the shelf edges.

From these runs the Company concluded that arginine-based formulations could not be dried fast enough without a higher collapse temperature, and that the dried matrix needed a different way of raising its glass transition without a crystalline component.

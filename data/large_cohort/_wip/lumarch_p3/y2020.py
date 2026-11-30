from ppl import P

CONTEXT = (
    "FY2020 runs from 1 July 2019 to 30 June 2020. Lumarch Semiconductor Ltd, the Bristol fabless chip designer and UK "
    "subsidiary of Lumarch Group plc, had about 3,420 staff (about 2,290 in R&D). Nadia Qureshi, previously Chief "
    "Operating Officer, became CEO in January 2020 when co-founder Dr Malcolm Ferrier stepped down. The first half was "
    "strong; from March 2020 COVID-19 lockdowns closed offices, laboratories ran on rotas and engineers improvised "
    "remote silicon bring-up rigs. Wearables and contactless thermometry demand rose while automotive collapsed. R&D "
    "staff were not furloughed. The ORRERY-1 neural processing unit test chip was taped out in spring 2020 despite "
    "lockdown and was the largest project; TARN-32, WREN-3 and the SRAM PUF completed, and the WREN programme closed. "
    "New work started on TARN-64 (a 64-bit RISC-V core with vector extension), ORRERY sparsity and FOXGLOVE, a machine-"
    "learning compiler. Short COVID-related projects covered contactless temperature sensing and BLE contact-tracing "
    "distance estimation. The claim is a large-company RDEC claim at 12% to 31 March 2020 and 13% from 1 April 2020, "
    "prepared by the R&D Tax Manager, Imran Sadiq, under the Head of Tax, Gwen Harcourt, with Thornleigh Tax LLP. A "
    "change of method was agreed in advance and in writing with the Customer Compliance Manager in November 2019: staff "
    "costs are now allocated from the engineering time-recording system introduced in July 2019, replacing the annual "
    "survey; a parallel run showed a 1.1% difference, and the change is disclosed in the claim. R&D ends at gate G3."
)

ERA = ("FY2020 (2019-20): use int8 CNN accelerators, depthwise-separable networks, TinyML (term now in use), pruning "
       "and structured sparsity research, MLIR (announced 2019), RISC-V vector extension drafts (0.8/0.9), Bluetooth 5.1 "
       "direction finding, COVID-19 (from early 2020). Avoid: transformers on edge devices, LLMs, ChatGPT, chiplets/UCIe, "
       "RVV 1.0 as ratified (November 2021), post-quantum standards, 'generative AI'.")

OV = {
"LUM-2019-001": "ORRERY-1 is Lumarch's first digital neural processing unit, targeting 2 TOPS/W at int8 on 22nm FD-SOI with high utilisation on both standard and depthwise convolutions. In FY2019 a weight-stationary array reached 82% utilisation on standard convolutions but only 23% on depthwise layers. This year the Cambridge team, enlarged by former FATHOM engineers, designed a reconfigurable dataflow that switches per layer between weight-stationary and channel-parallel modes, added a line-buffer for depthwise windows, and verified the design on FPGA against twelve reference networks: depthwise utilisation rose to 68% in simulation and projected efficiency to 2.4 TOPS/W. The test chip was taped out in March 2020, the week before UK lockdown, and bring-up rigs were prepared for remote operation. Silicon results are due in FY2021. ORRERY-1 is the largest project in the FY2020 claim.",
"LUM-2019-002": "BASTION-2 develops a secure element resistant to laser and electromagnetic fault injection, including synchronised multi-fault attacks. FY2019 silicon resisted all single-spot attacks, but two-spot attacks aimed at both duplicated computations succeeded in 3% of attempts. This year the Edinburgh team designed distributed glitch detectors embedded in the logic itself, so that any laser spot disturbs at least one detector, and infective computation, which corrupts the output unpredictably when a fault occurs rather than relying on a final comparison. A second test chip was taped out in October 2019 and measured from February 2020, partly under lockdown rotas. Two-spot success fell to 0.05% across 2 million attempts; the remaining successes exploited detector timing windows. Work continues into FY2021.",
"LUM-2018-003": "TARN-32, Lumarch's first in-house RISC-V core, completed this year. It implements RV32IMC with custom DSP instructions and a zero-overhead loop unit, targeting 20% lower energy per instruction than the licensed core used in WREN products at equal CoreMark per MHz. FY2019 gate-level analysis had exposed branch-related power three times the model, and a revised two-stage design predicted a 23% saving. Silicon from the April 2019 tape-out was measured from September 2019 on 80 parts: energy per instruction was 24% lower than the licensed core at 3.0 CoreMark/MHz, DSP kernels ran 2.6 times more efficiently, and the core operated at 0.5 V across temperature. R&D ended in November 2019 at gate G3; product integration and toolchain packaging were excluded.",
"LUM-2020-001": "TARN-64 is Lumarch's second RISC-V core: a 64-bit RV64GC application-class core with a vector processing unit implementing the draft RISC-V V extension (version 0.8, later 0.9). It aims for twice the vector throughput per mm2 of published open-source vector implementations, for signal processing and as a host for the ORRERY NPU. Published open vector designs in 2019 were either large academic machines or small units with poor utilisation, and the vector specification itself was still changing. This year the team defined the microarchitecture (eight lanes, 256-bit vector length, decoupled vector issue), wrote scalar and vector RTL and built a performance model, which predicted 1.8 times the reference efficiency. Detailed design of chaining and masked operations continues into FY2021.",
"LUM-2018-001": "WREN-3 completed this year, and with it the WREN programme. It aimed for MCU deep sleep under 10 nA with 64 KB of SRAM retained and a fast wake-up path, compared with 300 nA or more in published MCUs. First silicon in FY2019 reached 18 nA because of unexpected gate leakage in the retention SRAM and leakage in gate-boosted power switches. The second test chip, with thick-oxide retention latches and stacked high-threshold switches, was measured from October 2019 on 60 parts: 8.5 nA at 25 C with full 64 KB retention, 38 us wake-up and reliable retention across -40 to 85 C. R&D ended in November 2019 at gate G3. The platform then passed to product engineering, which was excluded.",
"LUM-2020-002": "This ORRERY project investigates how to exploit sparsity in neural-network weights, where many weights are zero after pruning, to save energy and time in the ORRERY array. Published sparse accelerators achieved gains only at very high sparsity (70% or more), because unstructured zeros cause load imbalance across MAC units and compressed-index overhead. This year the team built a sparse dataflow simulator, implemented compressed weight storage and zero-skipping in the ORRERY-1 RTL model, and tested pruned versions of the reference networks. At 50% unstructured sparsity, speed-up was 1.4 times with 12% area overhead, below the 1.8 times target. The team then began evaluating structured patterns that are easier for hardware to exploit. Work continues into FY2021.",
"LUM-2020-003": "FOXGLOVE is Lumarch's machine-learning compiler programme, based in Manchester and Bristol. This first project builds a graph compiler and scheduler that maps neural networks onto ORRERY's reconfigurable dataflow, choosing per-layer modes, tiling and operator fusion to reach over 70% average array utilisation. Published compilers in 2019 targeted GPUs and fixed-dataflow accelerators, and Lumarch's hand-written schedules for ORRERY-1 took weeks per network. Building on the MLIR framework announced in 2019, the team defined an ORRERY dialect, implemented a heuristic tiling and mode-selection pass and compiled the twelve reference networks. Average utilisation reached 58%, against 64% for expert hand schedules. Work continues into FY2021 with cost-model-guided search.",
"LUM-2018-002": "This BASTION project, which derives device keys from SRAM start-up values used as a physically unclonable function, completed this year. In FY2019 Lumarch developed a fuzzy extractor with masked helper data that resisted two published attacks, using 880 bytes per 128-bit key, but ten-year ageing behaviour remained to be confirmed. Analysis of 2,000-hour accelerated ageing data on 20 devices, completed in August 2019, projected effective error after ten years at 2.9% for selected cells, giving a key reconstruction failure probability of 4e-10, within the 1e-9 target across -40 to 105 C. R&D ended in August 2019. The design is now available for BASTION secure elements; product integration was excluded.",
"LUM-2019-004": "This project developed Bluetooth 5.1 angle-of-arrival direction finding on Lumarch's low-power receiver. In FY2019 the prototype achieved 7.5 degrees average error in an office, limited by antenna-switch transients and uncalibrated per-antenna phase offsets. This year the team implemented adjustable guard times, an on-chip loop-back calibration tone that measures each antenna path's phase, and a reduced-complexity subspace estimator. Tests at 40 tag positions in two office environments gave 4.2 degrees average error, meeting the 5 degree target, with direction-finding current of 4.6 mA. R&D ended in December 2019. Location-engine software for customers was not R&D and was excluded.",
"LUM-2020-004": "This ORRERY project places simple digital compute (accumulation and activation functions) beside SRAM sub-arrays holding NPU activations, so that partial results do not travel across the chip. In ORRERY-1, activation data movement accounted for about 35% of energy, and published near-memory designs mainly targeted large datacentre memories. The target is to halve activation movement energy with under 10% SRAM area overhead. This year the team designed near-memory units for the 22nm SRAM macros, modelled their energy with post-layout parasitics and integrated them into the ORRERY architecture simulator, predicting a 46% reduction in activation movement energy. A test macro was taped out in May 2020, with silicon measurement due in FY2021.",
"LUM-2019-003": "This TARN project builds a formal verification framework proving that RISC-V cores implement the ISA specification exactly, including custom extensions. In FY2019 RV32IMC was proven in 31 hours, but proofs of the custom DSP instructions did not finish within a week. This year Dr Mei-Lin Zhou's team developed abstraction of the multiplier datapath and case-splitting by instruction class, cutting proof times for most custom instructions to hours. The saturating multiply-accumulate instructions still timed out. The framework was also applied to an early TARN-64 scalar pipeline. Work continues into FY2021.",
"LUM-2020-012": "This ORRERY project develops a digital low-dropout regulator able to handle 200 mA load steps within 5% voltage droop, needed because the NPU switches from idle to full activity within a few nanoseconds. Published digital LDOs responded too slowly to such steps, while analogue LDOs wasted power at light load. Lumarch's approach uses predictive load signalling: the NPU scheduler warns the regulator a few cycles before activity starts. This year the team designed the regulator and the signalling interface and simulated 9% droop without prediction and 4.5% with it. A test chip was taped out in June 2020. The project continues into FY2021.",
"LUM-2019-006": "This project assessed secure ultra-wideband ranging resistant to distance-reduction attacks. In FY2019 the prototype limited distance reduction to 40 cm, against a 10 cm goal, because of leading-edge detection weaknesses. This year the team implemented a revised leading-edge detector with consistency checks across scrambled timestamp sequence segments, aligned with the 802.15.4z draft, and repeated published attacks. Distance reduction was limited to 9 cm across 50,000 attack attempts, meeting the goal. Feasibility was shown and the product decision deferred. The project closed in FY2020.",
"LUM-2020-008": "This BASTION project developed a secure element for EV charging stations and vehicles implementing ISO 15118 Plug and Charge, in which the car authenticates itself to the charger with certificates. The uncertainty was performing certificate-chain validation and key operations within the standard's tight session-setup timing while using BASTION-1's side-channel-protected ECC, which is slower than unprotected code. The team optimised certificate caching and the protected scalar multiplication and met the timing budget with 30% margin. The project completed in FY2020; certification work was excluded.",
"LUM-2020-005": "This short project, started in April 2020 in response to COVID-19, developed a thermopile sensor front end able to measure body temperature to +/-0.2 C at 1 metre, for screening devices. Published low-cost front ends reached about +/-0.5 C because of ambient-temperature drift and low signal levels. The team designed a chopper-stabilised amplifier with an ambient compensation channel, built prototypes and validated them against a calibrated black body and 30 volunteers. The design met +/-0.2 C over 15-35 C ambient. The project completed within five months; customer device integration was excluded.",
"LUM-2020-009": "This project developed always-on detection of audio events such as glass breaking and smoke alarms at about 30 uW, for battery-powered home security sensors. Published approaches ran small networks on DSPs at milliwatts. Lumarch combined its analogue feature-extraction front end with a small recurrent network running on TARN-32 at low duty cycle. Tests on 60 hours of recorded household audio gave 94% detection with under one false alarm per day at 31 uW. The project completed in FY2020.",
"LUM-2020-010": "This project developed fast dynamic switching between Thread and BLE for smart-home devices preparing for the IP-based smart-home connectivity standard announced by industry in December 2019. The uncertainty was commissioning over BLE while maintaining a Thread mesh, which needs tighter timing than the MERLINWAVE-2 design assumed for this use. The team extended the concurrent-radio scheduler with priority-aware slots and tested 50-node networks, achieving commissioning with no mesh dropouts. The project completed in FY2020; stack certification was excluded.",
"LUM-2020-013": "This feasibility project asks whether a low-power 60 GHz radar can detect human presence, including stationary people by their breathing, at under 5 mW average, for smart lighting and occupancy sensing. Published presence radars detected motion well but missed stationary people, or used high power. The team built a prototype using a commercial 60 GHz front end and Lumarch signal-processing firmware, detecting presence at 3 metres but not breathing at the target power. The work continues into FY2021 with coherent integration on ORRERY.",
"LUM-2020-007": "This project used active learning to reduce the number of test points needed to characterise new silicon across voltage, temperature and frequency, a need sharpened when lockdown limited laboratory access. Published characterisation flows swept full grids. The team built a Gaussian-process model that selects the most informative next measurement and tested it on WREN-3 and TARN-32 characterisation, reducing test points four-fold with less than 2% error in derived limits. The project completed in FY2020.",
"LUM-2020-006": "This short project, run in spring 2020, investigated more accurate distance estimation from Bluetooth signal strength for COVID-19 contact-tracing devices. Published RSSI-based estimates had errors of a metre or more because of body shadowing and multipath. The research element was combining antenna diversity on Lumarch's radio with channel statistics across BLE advertising channels. Tests with 20 volunteers in four environments reduced median error at 2 metres from 1.1 m to 0.6 m. Only the estimation research was claimed; app integration was excluded.",
}

def _orrery1():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - int8 digital neural processing unit with reconfigurable dataflow for microcontroller-class devices",
        dates="Started October 2018. FY2020 phase: reconfigurable dataflow design (July-November 2019), FPGA verification (December 2019 to February 2020), test-chip tape-out March 2020, remote bring-up preparation (April-June 2020). Silicon measurement in FY2021.",
        people=[P["ramanathan"], P["ferreira"], P["vanleeuwen"]],
        baseline_facts=[
            "Published MCU-class accelerators in 2019 achieved about 0.5-1.5 TOPS/W at int8 and generally performed poorly on depthwise convolutions.",
            "At the end of FY2019, Lumarch's ORRERY-1 weight-stationary array achieved 82% utilisation on standard convolutions but only 23% on depthwise layers in simulation and on FPGA.",
            "FY2019 analysis predicted that a channel-parallel mode could raise depthwise utilisation to 64% at 9% area cost.",
            "FATHOM's measured results (stopped February 2019) showed analogue in-memory compute could not meet accuracy targets, confirming the digital approach.",
            "Lumarch's person-detection study showed depthwise layers took 41% of cycles on an MCU, so depthwise efficiency dominates real workloads.",
        ],
        advance_facts=[
            "2 TOPS/W at int8 on 22nm FD-SOI, at least twice published MCU-class accelerators.",
            "Over 70% utilisation on depthwise and standard convolutions on the same array.",
            "A per-layer reconfigurable dataflow switching modes without significant reconfiguration overhead.",
        ],
        uncertainties=[
            ("Whether switching dataflow modes per layer could be done without pipeline bubbles that erase the utilisation gain.", "Mode switches require reloading weights and reconfiguring interconnect; the overhead on real networks was unknown."),
            ("Whether a line buffer for depthwise windows could feed the array at full rate within the SRAM bandwidth.", "Depthwise layers have little reuse and stress memory bandwidth."),
            ("Whether the efficiency target would hold after physical design, given wiring energy in the reconfigurable interconnect.", "Interconnect energy is only known after layout."),
        ],
        work_chronology=[
            ("August 2019", "Designed per-layer mode switching with double-buffered weights.", "Mode-switch overhead under 2% of cycles on reference networks."),
            ("October 2019", "Added a depthwise line buffer and channel-parallel datapath.", "Simulated depthwise utilisation 68%."),
            ("December 2019", "FPGA verification on twelve reference networks.", "Results within 2% of simulator; all networks bit-exact with the int8 reference."),
            ("February 2020", "Post-layout power analysis on 22nm FD-SOI.", "Projected 2.4 TOPS/W at 0.6 V with forward bias."),
            ("March 2020", "Test chip taped out.", "Taped out the week before UK lockdown."),
            ("April-June 2020", "Built remotely operable bring-up rigs and test firmware.", "Rigs ready for silicon expected in August 2020."),
        ],
        outcome_and_boundary=[
            "Simulated targets met for efficiency; depthwise utilisation (68%) slightly below the 70% goal in simulation.",
            "Silicon proof is outstanding at year end and is the main FY2021 question.",
            "No product work took place in FY2020.",
        ],
    )

def _b2():
    return dict(
        field="Computer science and electronic engineering: hardware security - resistance of secure elements to multi-spot laser and electromagnetic fault injection",
        dates="Started July 2018. FY2020 phase: countermeasure design (July-September 2019), second test chip taped out October 2019, measured February-June 2020 under lockdown rotas. Continues into FY2021.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "Published countermeasures (duplication and light sensors) were shown in 2017-2019 papers to be bypassed by synchronised two-spot laser attacks.",
            "Lumarch's FY2019 test chip with temporal and spatial duplication and 64 light sensors resisted all single-spot attacks (99.7% detection over 1.2 million injections).",
            "FY2019 two-spot attacks succeeded in 3% of attempts when both spots fell between sensors with aligned timing.",
            "Infective computation had been proposed academically for specific ciphers but not demonstrated in silicon secure elements against multi-fault attacks.",
            "Lumarch's Edinburgh laboratory has dual-spot laser and EM injection benches built in FY2019.",
        ],
        advance_facts=[
            "No successful exploitation of synchronised two-spot attacks in at least 1 million attempts.",
            "Area overhead under 50% and performance overhead under 30%.",
            "False-alarm rate under one per 10^9 operations in normal conditions.",
        ],
        uncertainties=[
            ("Whether glitch detectors embedded within the logic could cover the whole design so that any laser spot disturbs a detector.", "Coverage depends on spot size and detector sensitivity, which interact with placement density."),
            ("Whether infective computation could be applied to AES and ECC without introducing exploitable biases.", "Some published infective schemes were later broken; the security of new variants needed testing."),
            ("Whether dense detectors would raise false alarms under supply noise.", "Detector sensitivity and noise immunity trade off."),
        ],
        work_chronology=[
            ("August 2019", "Designed distributed glitch detectors (delay-line based) placed within logic at 40 um pitch.", "Simulated coverage of 99.9% of the protected area for a 10 um laser spot."),
            ("September 2019", "Designed infective computation for AES and ECC.", "Formal analysis showed no first-order bias in faulty outputs."),
            ("October 2019", "Second test chip taped out.", "Area overhead 46%."),
            ("February 2020", "Single-spot campaigns.", "No successful exploitation in 1.5 million attempts."),
            ("April-May 2020", "Two-spot campaigns under lockdown rotas (2 million attempts).", "Success rate 0.05%; all successes exploited a short timing window when detectors were being reset."),
            ("June 2020", "Analysed false alarms during 10^10 normal operations.", "Two false alarms, within target; detector reset redesign started."),
        ],
        outcome_and_boundary=[
            "Two-spot success reduced from 3% to 0.05%; the target of no success in 1 million attempts not yet met.",
            "The detector reset window is the remaining FY2021 question.",
            "Certification evaluation will be excluded when it takes place.",
        ],
    )

def _tarn32():
    return dict(
        field="Computer science and electronic engineering: processor microarchitecture - energy-efficient RISC-V RV32 core with custom DSP instruction extensions",
        dates="Started January 2018. FY2020 phase: silicon received August 2019, characterised September-November 2019. R&D ended November 2019 at gate G3.",
        people=[P["pennant"], P["zhou"]],
        baseline_facts=[
            "Published open-source RV32IMC cores reached 2.5-3.0 CoreMark/MHz with energy 20-40% above commercial cores.",
            "Lumarch's FY2019 gate-level analysis found the original three-stage design saved only 9% energy because of branch-related power.",
            "The revised two-stage core with a 16-entry predictor and zero-overhead loop unit predicted a 23% saving at 3.0 CoreMark/MHz and 2.6x DSP kernel efficiency.",
            "Timing was closed at 0.5 V with forward bias with 9% margin at the worst corner.",
            "The test chip was taped out in April 2019 on 22nm FD-SOI.",
        ],
        advance_facts=[
            "At least 20% lower energy per instruction than the licensed core at about 3.0 CoreMark/MHz, on silicon.",
            "At least 2x energy efficiency on DSP kernels.",
            "Reliable operation at 0.5 V across -40 to 85 C.",
        ],
        uncertainties=[
            ("Whether silicon energy would match the gate-level estimate after the FY2019 discrepancy.", "Gate-level estimates had already proved unreliable once."),
            ("Whether near-threshold margins would hold across temperature and parts.", "The 9% margin was small relative to near-threshold variation."),
            ("Whether custom instructions would perform as predicted with real compiler output.", "Compiler use of custom instructions affects achieved efficiency."),
        ],
        work_chronology=[
            ("September 2019", "Measured 80 parts running CoreMark and DSP benchmarks.", "24% lower energy per instruction; 3.0 CoreMark/MHz."),
            ("October 2019", "Temperature and voltage shmoo at 0.5 V.", "All parts functional -40 to 85 C; minimum margin 6%."),
            ("October 2019", "DSP benchmark suite with compiler intrinsics.", "2.6x energy efficiency on FIR, FFT and IIR kernels."),
            ("November 2019", "Comparison against the licensed core on identical WREN-2 silicon.", "Results confirmed."),
            ("November 2019", "Gate G3 review.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 24% energy-per-instruction saving and 2.6x DSP efficiency on silicon.",
            "R&D ended in November 2019.",
            "Product integration, SDK and toolchain packaging were excluded.",
        ],
    )

def _tarn64():
    return dict(
        field="Computer science and electronic engineering: processor microarchitecture - RISC-V RV64 application core with an area-efficient vector processing unit",
        dates="Started September 2019 (FY2020, first year). Microarchitecture definition and RTL (September 2019 to June 2020), performance modelling throughout. Continues into FY2021.",
        people=[P["pennant"], P["zhou"], P["ferreira"]],
        baseline_facts=[
            "The RISC-V V (vector) extension was in draft (version 0.8 in 2019, 0.9 in 2020) and changing between releases.",
            "Published open-source vector implementations were either large academic designs or small units reaching under 50% lane utilisation on signal-processing kernels.",
            "Commercial vector cores for embedded markets were not available under RISC-V in 2019.",
            "Lumarch's TARN-32 core (completed November 2019) achieved 24% lower energy per instruction than the licensed core, but is a 32-bit scalar design.",
            "ORRERY NPUs need a host processor able to run pre- and post-processing efficiently.",
        ],
        advance_facts=[
            "Twice the vector throughput per mm2 of published open-source RISC-V vector implementations on DSP and ML pre-processing kernels.",
            "A microarchitecture that tracks a moving draft specification with minimal redesign.",
            "Integration as the host for ORRERY NPUs.",
        ],
        uncertainties=[
            ("Whether a decoupled eight-lane vector unit could keep lanes busy with chained operations.", "Chaining across lanes with a single register file has bandwidth limits not quantified for this configuration."),
            ("How to implement masked and strided operations without stalls.", "Masked operations complicate register-file access; the draft specification changed their semantics."),
            ("Whether the design could absorb specification changes without large rework.", "The direction of the draft specification was uncertain."),
        ],
        work_chronology=[
            ("October 2019", "Defined the microarchitecture: eight 32-bit lanes, 256-bit vector length, decoupled vector issue queue.", "Area estimate 1.4 mm2 at 12nm."),
            ("December 2019", "Built a cycle-level performance model.", "1.8x the reference efficiency on twelve kernels."),
            ("February 2020", "Scalar RV64GC pipeline RTL complete.", "Passed RISC-V compliance tests."),
            ("April 2020", "Vector unit RTL for arithmetic and loads/stores.", "Functional on simulation for 0.8 draft subset."),
            ("June 2020", "Updated to draft 0.9 and analysed chaining behaviour.", "Chaining stalls identified on masked operations; redesign planned."),
        ],
        outcome_and_boundary=[
            "Architecture defined and predicted to reach 1.8x; masked-operation stalls are an open issue.",
            "Detailed design continues into FY2021.",
            "No product work took place.",
        ],
    )

def _wren3():
    return dict(
        field="Electronic engineering: low-power VLSI design - ultra-low-leakage deep-sleep modes with SRAM retention in 22nm FD-SOI microcontrollers",
        dates="Started November 2017. FY2020 phase: second test chip measured October-November 2019. R&D ended November 2019 at gate G3.",
        people=[P["castellane"], P["pryce"]],
        baseline_facts=[
            "Published MCUs drew about 300-800 nA in deep sleep with SRAM retention.",
            "Lumarch's first WREN-3 silicon (FY2019) reached 18 nA, limited by retention SRAM gate leakage and leakage in gate-boost circuitry.",
            "The FY2019 redesign used thick-oxide storage devices in the retention latch and stacked high-threshold switches with staged wake-up, predicting 8.2 nA and 38 us wake-up.",
            "Retention margin was reduced by the thick-oxide devices but simulated positive at -40 C.",
            "The second test chip was taped out in May 2019.",
        ],
        advance_facts=[
            "Deep sleep under 10 nA with 64 KB SRAM retention, about 30x below published MCUs.",
            "Wake-up within 50 us.",
            "Reliable retention across -40 to 85 C.",
        ],
        uncertainties=[
            ("Whether thick-oxide retention latches would retain data at -40 C on silicon.", "Margin was predicted to be small at cold."),
            ("Whether measured leakage would match the corrected models.", "Models had under-predicted leakage in FY2019."),
            ("Whether stacked switches would meet the wake-up time across temperature.", "On-resistance rises at cold."),
        ],
        work_chronology=[
            ("October 2019", "Measured 60 parts at 25 C.", "8.5 nA median with 64 KB retained."),
            ("October 2019", "Retention tests at -40 C with 10,000 sleep cycles per part.", "No retention failures."),
            ("November 2019", "Wake-up timing across -40 to 85 C.", "38 us at 25 C, 46 us at -40 C."),
            ("November 2019", "Leakage at 85 C.", "41 nA, as expected given junction leakage at temperature."),
            ("November 2019", "Gate G3 review; WREN programme closed.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 8.5 nA deep sleep with 64 KB retention and wake-up under 50 us.",
            "R&D ended in November 2019, closing the WREN programme.",
            "Product tape-out and qualification were excluded.",
        ],
    )

def _sparse():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - exploiting weight sparsity and compressed weights in neural processing unit dataflows",
        dates="Started October 2019 (FY2020, first year). Simulator development, RTL modelling and experiments through June 2020. Continues into FY2021.",
        people=[P["ferreira"], P["ramanathan"]],
        baseline_facts=[
            "Pruning can remove 50-90% of weights in many networks with small accuracy loss, as published since 2015.",
            "Published sparse accelerators (2016-2019) gained significantly only above about 70% sparsity because of load imbalance and index overhead.",
            "Structured sparsity patterns were being explored in research but without a settled pattern or hardware support in small accelerators.",
            "Lumarch's ORRERY-1 (taped out March 2020) has no sparsity support; weight memory and MAC energy are roughly half its energy.",
            "Edge networks such as Lumarch's reference set prune to about 50% without significant accuracy loss.",
        ],
        advance_facts=[
            "At least 1.8x speed and energy gain at 50% sparsity in a small NPU.",
            "Area overhead under 10%.",
            "Accuracy loss under 0.5% on the reference networks.",
        ],
        uncertainties=[
            ("Whether unstructured sparsity at 50% could give useful gains in a 16 x 16 array.", "Load imbalance at moderate sparsity in small arrays was not characterised."),
            ("Whether compressed weight formats would cost more in index decoding than they save.", "Index overhead depends on sparsity level and pattern."),
            ("Whether a structured pattern would retain accuracy on edge networks.", "Accuracy of structured pruning on small networks was not well established."),
        ],
        work_chronology=[
            ("November 2019", "Built a sparse dataflow simulator extending the ORRERY-1 model.", "Validated against dense results."),
            ("January 2020", "Implemented compressed storage and zero-skipping in the RTL model.", "Area overhead 12%."),
            ("March 2020", "Pruned reference networks to 50% unstructured sparsity and simulated.", "1.4x speed-up; accuracy loss 0.3%."),
            ("May 2020", "Analysed lost gains.", "Load imbalance 60%, index decoding 40% of the shortfall."),
            ("June 2020", "Started evaluating structured block and N:M patterns.", "Early simulation of 2:4 pattern promising."),
        ],
        outcome_and_boundary=[
            "Unstructured sparsity gave 1.4x, short of the 1.8x target.",
            "Structured sparsity co-designed with training is the FY2021 focus.",
            "No product work took place.",
        ],
    )

def _fox():
    return dict(
        field="Computer science: compilers for machine-learning accelerators - graph compilation, tiling and dataflow scheduling for a reconfigurable neural processing unit",
        dates="Started September 2019 (FY2020, first year). Dialect and pass development through June 2020. Continues into FY2021.",
        people=[P["aldous"], P["ferreira"]],
        baseline_facts=[
            "Published ML compilers (2018-2019) targeted CPUs, GPUs and fixed-dataflow accelerators using template schedules or auto-tuning.",
            "MLIR was announced in 2019 as a multi-level compiler infrastructure, but there were few published accelerator back-ends.",
            "Reconfigurable dataflow, as in ORRERY-1, creates a much larger schedule space (mode, tiling, fusion per layer) than fixed dataflow.",
            "Lumarch's ORRERY-1 schedules were hand-written by experts, taking two to three weeks per network and achieving 64% average utilisation.",
            "Auto-tuning approaches required hardware in the loop, not available before silicon.",
        ],
        advance_facts=[
            "Automatic compilation achieving over 70% average utilisation on ORRERY across reference networks, beating expert hand schedules.",
            "Compilation in minutes rather than weeks.",
            "A schedule search that does not need hardware in the loop.",
        ],
        uncertainties=[
            ("Whether heuristic mode selection and tiling could match expert schedules.", "The interaction between mode switches, tiling and fusion is combinatorial and not captured by published heuristics."),
            ("Whether an analytic cost model could predict ORRERY performance accurately enough to guide search.", "Model accuracy for reconfigurable dataflow was unknown."),
            ("Whether MLIR abstractions could represent ORRERY's mode switches without losing optimisation opportunities.", "MLIR was new and accelerator dialect design was unproven."),
        ],
        work_chronology=[
            ("October 2019", "Defined an ORRERY dialect in MLIR.", "Represents modes, tiles and buffers."),
            ("December 2019", "Implemented lowering from standard network formats.", "All twelve reference networks compile."),
            ("February 2020", "Heuristic tiling and mode-selection pass.", "52% average utilisation."),
            ("April 2020", "Added operator fusion for convolution-activation-pooling chains.", "58% average utilisation."),
            ("June 2020", "Started building an analytic cost model.", "Model within 15% of simulator on early tests."),
        ],
        outcome_and_boundary=[
            "Utilisation 58%, below expert schedules (64%) and target (70%).",
            "Cost-model-guided search is the FY2021 focus.",
            "Customer SDK packaging is not R&D and will be excluded.",
        ],
    )

def _puf():
    return dict(
        field="Computer science and electronic engineering: hardware security - SRAM physically unclonable functions with ageing-robust error correction and attack-resistant helper data",
        dates="Started September 2017. FY2020 phase: final ageing analysis July-August 2019. R&D ended August 2019.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "Published SRAM PUFs needed 1-4 KB per 128-bit key and some helper-data schemes were vulnerable to published attacks.",
            "Lumarch's FY2019 design used a two-temperature bit-selection mask and a masked repetition-plus-BCH fuzzy extractor at 880 bytes per key.",
            "Both published helper-data attacks failed against the FY2019 design after 100,000 queries.",
            "1,000-hour ageing at 125 C (about three years equivalent) had raised effective error by 2 percentage points.",
            "2,000-hour ageing data was being collected at the start of FY2020.",
        ],
        advance_facts=[
            "Key reconstruction failure below 1e-9 across -40 to 105 C and ten years.",
            "Under 1 KB per key.",
            "Attack-resistant helper data.",
        ],
        uncertainties=[
            ("Whether error growth would saturate or continue linearly with ageing.", "Ageing kinetics for selected cells were unknown beyond three years equivalent."),
            ("Whether the code margin would cover the ten-year projection at -40 C.", "Cold-temperature error and ageing combine."),
            ("Whether the extrapolation method was valid.", "Accelerated-ageing extrapolation for PUFs lacked agreed methods."),
        ],
        work_chronology=[
            ("July 2019", "Analysed 2,000-hour data on 20 devices.", "Error growth slowing; log-time fit."),
            ("July 2019", "Projected ten-year effective error at -40 C.", "2.9%."),
            ("August 2019", "Computed key failure probability at projected error.", "4e-10."),
            ("August 2019", "Cross-checked with a second extrapolation model.", "Within a factor of two."),
            ("August 2019", "Final review and documentation.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 4e-10 projected failure with 880 bytes per key.",
            "R&D ended in August 2019.",
            "Product integration into BASTION secure elements was excluded.",
        ],
    )

def _aoa():
    return dict(
        field="Electronic engineering and wireless communications: Bluetooth 5.1 direction finding - angle-of-arrival estimation with a low-power switched-antenna receiver",
        dates="Started February 2019. FY2020 phase: calibration and estimator work (July-November 2019). R&D ended December 2019.",
        people=[P["grabowski"]],
        baseline_facts=[
            "Early Bluetooth 5.1 direction-finding implementations achieved about 5-10 degrees accuracy with dedicated receivers.",
            "Lumarch's FY2019 prototype achieved 2.1 degrees in an anechoic chamber but 7.5 degrees average in an office.",
            "FY2019 analysis attributed 40% of the error to antenna-switch transients and 35% to uncalibrated per-antenna phase offsets.",
            "A guard-time adjustment and on-chip loop-back calibration tone were designed, simulated at about 5 degrees.",
            "Full subspace estimators are too computationally heavy for a low-power MCU.",
        ],
        advance_facts=[
            "5 degrees or better average error in multipath offices.",
            "On-chip per-antenna phase calibration.",
            "Direction-finding current under 5 mA.",
        ],
        uncertainties=[
            ("Whether loop-back calibration would track phase offsets over temperature.", "Offsets drift with temperature."),
            ("Whether a reduced-complexity subspace estimator would handle office multipath.", "Accuracy loss from simplification was not known."),
            ("Whether guard times would cut transients without losing samples needed for accuracy.", "Shorter sampling windows raise noise."),
        ],
        work_chronology=[
            ("August 2019", "Implemented loop-back calibration and adjustable guard times on the prototype.", "Chamber error 1.6 degrees."),
            ("September 2019", "Developed a reduced-complexity subspace estimator.", "Runs in 3 ms on TARN-32."),
            ("October 2019", "Office tests at 40 positions in two environments.", "4.2 degrees average error."),
            ("November 2019", "Temperature tests 0-50 C.", "Calibration tracked; error under 4.8 degrees."),
            ("December 2019", "Final review.", "R&D complete; current 4.6 mA."),
        ],
        outcome_and_boundary=[
            "Resolved: 4.2 degrees average error at 4.6 mA.",
            "R&D ended in December 2019.",
            "Location-engine software and customer kits were excluded.",
        ],
    )

def _nm():
    return dict(
        field="Electronic engineering and computer architecture: near-memory computing in SRAM to reduce activation data movement in neural processing units",
        dates="Started November 2019 (FY2020, first year). Design and modelling through April 2020; test macro taped out May 2020. Measurement in FY2021.",
        people=[P["vanleeuwen"], P["ferreira"]],
        baseline_facts=[
            "Data movement dominates energy in small accelerators; published analyses attribute 30-60% of energy to SRAM access and on-chip transfer.",
            "Published near-memory and processing-in-memory work focused mainly on DRAM and large SRAM arrays in datacentre designs.",
            "In ORRERY-1 simulations activation movement accounted for about 35% of total energy.",
            "Placing logic beside SRAM sub-arrays adds area and can disturb SRAM timing; foundry SRAM macros are not designed for it.",
            "Lumarch's FATHOM work (stopped 2019) had shown that analogue in-memory compute was not viable, but digital near-memory logic had not been tried.",
        ],
        advance_facts=[
            "Halve activation movement energy in the NPU.",
            "SRAM area overhead under 10%.",
            "No loss of SRAM timing or retention margins.",
        ],
        uncertainties=[
            ("Whether digital accumulation and activation units beside sub-arrays would cut movement energy by half once their own energy was included.", "The net saving depends on parasitics only available after layout."),
            ("Whether adding logic would disturb SRAM sense margins.", "Switching noise near sense amplifiers was not characterised."),
            ("Whether the dataflow could be scheduled to use near-memory units efficiently.", "Scheduling constraints were new."),
        ],
        work_chronology=[
            ("December 2019", "Profiled activation traffic in the ORRERY-1 simulator.", "35% of energy; accumulate-and-write-back the main component."),
            ("February 2020", "Designed near-memory accumulate and activation units for 22nm SRAM macros.", "Area overhead 8%."),
            ("March 2020", "Post-layout energy extraction.", "Predicted 46% reduction in activation movement energy."),
            ("April 2020", "Simulated noise coupling into sense amplifiers.", "Margin reduction 4 mV, within limits."),
            ("May 2020", "Test macro taped out.", "Taped out."),
        ],
        outcome_and_boundary=[
            "Predicted saving 46%, close to target; silicon proof outstanding.",
            "Measurement in FY2021 will decide adoption in ORRERY-2.",
            "No product work took place.",
        ],
    )

AIF = {
    "LUM-2019-001": _orrery1(), "LUM-2019-002": _b2(), "LUM-2018-003": _tarn32(), "LUM-2020-001": _tarn64(),
    "LUM-2018-001": _wren3(), "LUM-2020-002": _sparse(), "LUM-2020-003": _fox(), "LUM-2018-002": _puf(),
    "LUM-2019-004": _aoa(), "LUM-2020-004": _nm(),
}

_EXTRA = {
"LUM-2019-004": " The work was led by Dr Pawel Grabowski's RF team in Bristol.",
"LUM-2019-003": " The case-splitting approach treats each class of instruction as a separate proof obligation that shares a common abstraction of the register file and pipeline control.",
"LUM-2019-006": " Tests used a relay-attack bench and an early-detect/late-commit attack implementation reproduced from published work. The remaining open question, product integration and certification, was outside R&D.",
"LUM-2020-008": " The main uncertainty was whether the slower protected arithmetic could meet the standard's session-setup timing at all; certificate caching and a precomputation table for the fixed-base operations removed the risk. Testing used a charger emulator running the standard's message sequences.",
"LUM-2020-005": " Laboratory access during lockdown was arranged on a rota for this project because of its urgency.",
"LUM-2020-009": " The main uncertainty was keeping false alarms low with such a small network. Noise-aware training on mixed household recordings, including television, kitchen and pet sounds, was the key step. The design used the analogue front end from the FY2016 voice-activity work.",
"LUM-2020-010": " The work used the MERLINWAVE-2 concurrent radio as its starting point. The priority-aware scheduler gives BLE commissioning traffic short reserved slots while protecting Thread router duties, and was tested across 200 commissioning runs with background mesh traffic.",
"LUM-2020-013": " Tests used volunteers seated, standing and lying in three rooms, with fans and moving curtains as interferers. The main open question is whether the weak breathing signal can be separated from such interference at low power.",
"LUM-2020-007": " The main uncertainty was whether the model could find sharp failure boundaries, such as minimum operating voltage, without dense sampling near them. An adaptive sampling rule focused on predicted boundary regions solved this. The tool was then used remotely during lockdown with automated test rigs.",
"LUM-2020-006": " The main uncertainty was how much body shadowing could be distinguished from distance using only signal statistics. Results were shared as technical findings, and the work closed in June 2020.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

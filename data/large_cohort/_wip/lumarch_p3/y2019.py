from ppl import P

CONTEXT = (
    "FY2019 runs from 1 July 2018 to 30 June 2019. It was a hard year for Lumarch Semiconductor Ltd, the Bristol fabless "
    "chip designer and UK subsidiary of Lumarch Group plc. An inventory correction in consumer IoT and a delayed "
    "smart-meter tender held revenue flat; headcount was about 3,180 (about 2,040 in R&D). The Cambridge AI Centre opened "
    "in July 2018 under Dr Priya Ramanathan. On 15 February 2019 the board accepted the recommendation to stop FATHOM, "
    "the analogue in-memory computing programme, after test-chip results showed its accuracy and efficiency targets "
    "could not be met; its team of about 60 moved to ORRERY, the digital neural processing unit started in October 2018 "
    "as a hedge. The accounts carry an impairment of FATHOM-related capitalised items, which are not part of the R&D "
    "claim. A design-support centre opened in Bangalore as a separate Indian subsidiary, outside the UK claim. The "
    "co-founder and CEO, Dr Malcolm Ferrier, announced that he would step down at the end of 2019. TARN-32, Lumarch's "
    "first RISC-V core, was the largest project; BASTION-1 and MERLINWAVE-3 completed, and BASTION-2 (fault-injection "
    "resistance) began. The claim is a large-company RDEC claim at 12%, prepared by the R&D Tax Manager, Imran Sadiq, "
    "under the Head of Tax, Gwen Harcourt, with Thornleigh Tax LLP. Staff costs come from the annual manager allocation "
    "survey. R&D ends at gate G3."
)

ERA = ("FY2019 (2018-19): use CNNs in production vision, int8 quantisation, depthwise-separable convolutions, early "
       "TinyML-style MCU inference (the term is emerging in 2019), RISC-V cores, Bluetooth 5.1 direction finding "
       "(January 2019), side-channel and fault-injection attacks, analogue in-memory compute research. Avoid: "
       "transformers on devices, LLMs, chiplets/UCIe, post-quantum standards, 'generative AI', 'edge AI boom'.")

OV = {
"LUM-2018-003": "TARN-32 is Lumarch's first in-house RISC-V core, implementing RV32IMC with custom DSP instructions, aiming for 20% lower energy per instruction than the licensed core used in WREN products. At the end of FY2018 an FPGA prototype ran at 3.1 CoreMark/MHz and an activity model predicted a 22% energy saving. This year gate-level power analysis on the synthesised core showed branch misprediction and pipeline flush power three times the model estimate, leaving only a 9% saving. The team developed a two-stage pipeline variant with a smaller branch predictor and a zero-overhead loop unit for DSP kernels, which restored a predicted 23% saving at 3.0 CoreMark/MHz. Near-threshold timing was closed on 22nm FD-SOI and the core was taped out in April 2019. It is the largest project in the FY2019 claim.",
"LUM-2018-001": "WREN-3 aims to bring MCU deep-sleep current below 10 nA with 64 KB of SRAM retained and a 50 nW wake-up path. The design, taped out in June 2018, combined retention SRAM with temperature-relaxed reverse bias, high-threshold gate-boosted power switches and a minimal always-on timer. First silicon, measured from September 2018 on 60 parts, achieved 18 nA at 25 C, short of target: retention SRAM gate leakage (not the junction leakage reverse bias addresses) was twice the model, and the gate-boosted switches leaked through their boost circuitry. The team redesigned the retention cell with thicker-oxide devices in the storage latch and replaced gate boosting with a stacked switch, and taped out a second chip in May 2019. The project continues into FY2020.",
"LUM-2018-002": "This BASTION project uses SRAM start-up values as a physically unclonable function for key storage, targeting key failure below 1e-9 across -40 to 105 C and ten years of ageing, with leakage-resilient helper data. In FY2018 Lumarch measured raw bit errors of 6% at 25 C and 14% at -40 C and designed a two-temperature bit-selection mask. This year accelerated ageing on 20 devices showed error rates rising by about 2 percentage points over the equivalent of three years, and two published helper-data attacks were reproduced against a first fuzzy-extractor design. The team developed a revised extractor using a concatenated repetition and BCH code with a masked helper-data format, which resisted both attacks in laboratory tests. Final ageing validation continues into early FY2020.",
"LUM-2017-001": "BASTION-1 completed this year. It developed AES-128 and ECC P-256 engines for an IoT secure element resistant to differential power analysis beyond 10 million traces within about twice the unprotected area. FY2017 silicon leaked through glitches at 4 million traces; FY2018 register barriers pushed first-order leakage beyond 10 million, but a weak leak at 12 million traces came through a shared power rail. The third test chip, taped out in August 2018 with separated share power rails and local decoupling, was measured from November 2018 to January 2019: no first-order or second-order leakage was detected at 20 million traces, with 1.9x area. R&D ended in February 2019 at gate G3. Certification evaluation that followed was excluded.",
"LUM-2018-004": "FATHOM tried to perform neural-network multiply-accumulate operations inside multi-level embedded NOR flash cells using analogue currents, aiming for over 20 TOPS/W with under 1% accuracy loss on keyword-spotting and small-vision networks. The test chip, taped out in May 2018, was measured from September 2018. In the full 256 x 256 array, cell conductance spread was about 9% (sigma/mu), worse than the 5.8% seen on small macros, because of program disturb and IR drop; temperature drift was only partly removed by reference columns. Even with noise-aware retraining, accuracy loss was 6-8%, and ADC overhead cut efficiency to 4.1 TOPS/W. The board stopped the project on 15 February 2019. Costs to that date and the technical write-up are claimed; the team and findings moved to ORRERY.",
"LUM-2019-001": "ORRERY-1 started in October 2018 at the new Cambridge AI Centre as the digital alternative to FATHOM. It aims for an int8 neural processing unit on 22nm FD-SOI achieving 2 TOPS/W for convolutional networks within microcontroller memory budgets; published MCU-class accelerators reached about 0.5-1 TOPS/W and handled depthwise convolutions poorly. This year the team designed a 16 x 16 weight-stationary MAC array with local SRAM, built a cycle-accurate simulator and an FPGA prototype, and benchmarked it on twelve reference networks. Standard convolutions reached 82% utilisation, but depthwise layers, now common in efficient mobile networks, reached only 23%. After FATHOM was stopped, its engineers joined and the team began designing a reconfigurable dataflow. The project continues into FY2020.",
"LUM-2019-002": "BASTION-2 develops a secure element resistant to laser and electromagnetic fault-injection attacks, as required for high-assurance certification. Published countermeasures (duplicated computation and light or glitch sensors) protect against single faults but were shown in 2017-2018 papers to be bypassed by precisely timed multiple faults. This year the Edinburgh team built a dual-spot laser fault-injection station and an EM injection bench, designed a test chip combining temporal and spatial duplication with distributed sensors, and measured it from April 2019. It resisted all single-spot laser and EM attacks across 1.2 million injections, but two-spot attacks synchronised to both duplicated computations succeeded in 3% of attempts. The project continues into FY2020.",
"LUM-2017-002": "MERLINWAVE-3 completed this year. It developed a Bluetooth 5 LE Coded PHY receiver targeting -106 dBm sensitivity in S=8 mode at under 4 mA, against published receivers at about -103 dBm and 5-7 mA. FY2017 silicon reached -103 dBm at 4.4 mA; the FY2018 soft-decision, reduced-precision decoder brought current to 3.8 mA and sensitivity to -105 dBm, with DC offset over long coded symbols limiting sensitivity. A DC-offset tracking loop implemented on a metal revision was measured in September and October 2018, giving -105.5 dBm at 3.6 mA. The team judged the remaining 0.5 dB within measurement tolerance of the target, and R&D ended in October 2018. The MERLINWAVE programme then closed.",
"LUM-2019-004": "This project develops Bluetooth 5.1 direction finding, introduced in the January 2019 specification, which estimates the angle of arrival of a signal by sampling its phase on a switched antenna array. Published early implementations achieved about 5-10 degrees accuracy with dedicated receivers and calibrated arrays. Lumarch aims for 5 degrees in realistic multipath using its low-power receiver, which must sample phase precisely while switching antennas every microsecond. Starting in February 2019, the team built an IQ-sampling path, an antenna-switching controller and a four-element test array, and measured 7.5 degrees average error in an office environment, limited by switch transients and per-antenna phase offsets. The project continues into FY2020 with IQ calibration.",
"LUM-2019-007": "This project tested whether a person-detection convolutional network could run on a microcontroller within 256 KB of SRAM at 1 frame per second and under 2 mW, for battery-powered smart cameras. Published person detectors ran on application processors or GPUs. The team trained a small depthwise-separable network on a public person dataset, quantised it to int8 and implemented kernels for TARN-32 (on FPGA) and the licensed core on WREN-2. The network reached 84% accuracy at 96 x 96 resolution and ran at 1 fps at 1.8 mW on WREN-2. The layer-by-layer analysis showed which operations dominated and defined ORRERY-1's requirements. The project closed in FY2019.",
"LUM-2019-003": "This TARN project asks whether full ISA-level formal equivalence of a pipelined RISC-V core with custom extensions can be proven within tractable run-times, replacing much simulation-based verification. Published formal RISC-V verification covered base ISAs on simple cores and often timed out on pipelined designs with complex extensions. This year Dr Mei-Lin Zhou's team built a formal framework linking a machine-readable RISC-V specification to TARN-32 RTL, and proved RV32IMC compliance in 31 hours of solver time. Proofs of the custom DSP instructions did not complete within a week. Work on abstraction and case-splitting continues into FY2020.",
"LUM-2018-005": "This MERLINWAVE project developed an always-on wake-up receiver at under 50 nW with -70 dBm sensitivity. In FY2018 the test chip reached 55 nW and -68 dBm, with flicker noise in the baseband amplifier limiting sensitivity. This year a chopper-stabilised amplifier and a longer wake-up correlation code were implemented on a revised chip, measured in November and December 2018, achieving 42 nW and -71 dBm, both meeting targets and beating published wake-up receivers. R&D ended in December 2018. The design is available for future Lumarch products; product integration was excluded.",
"LUM-2019-006": "This project assesses the feasibility of secure ultra-wideband ranging for digital keys and access control, resistant to distance-reduction attacks in which an attacker makes a device appear closer than it is. The IEEE 802.15.4z amendment adding scrambled timestamp sequences was in draft, and published work had shown distance-reduction attacks against earlier UWB ranging. This year the team built a UWB prototype using FPGA and a discrete RF front end, implemented scrambled timestamp sequences and tested published attack methods. Distance reduction was limited to 40 cm in tests, against a 10 cm goal. The work continues into FY2020.",
"LUM-2017-003": "This EMBERLIGHT project completed this year. It asked whether an MCU running only on harvested energy could guarantee forward progress by checkpointing state to non-volatile memory before power fails. FY2017 software checkpointing corrupted state on 0.8% of power failures, and FY2018 FPGA emulation of a hardware checkpoint controller cut this to 0.02%, limited by voltage-monitor drift. The test chip with an integrated two-point-calibrated monitor was measured from August to November 2018, recording zero corruptions across 1 million forced power failures at -10, 25 and 60 C. R&D ended in November 2018, and the EMBERLIGHT programme closed shortly afterwards.",
"LUM-2018-008": "This WREN project developed analogue blocks that stay accurate while WREN-2's back-bias controller moves the substrate bias. In FY2018 the first test chip showed reference shifts of 1.4% under full bias swings, against a 0.5% goal, because of back-gate coupling into current mirrors. This year the team redesigned the mirrors using devices placed on opposite-polarity wells so that bias effects cancel, and measured a second chip showing shifts under 0.5% across the full bias range and -40 to 85 C. The work completed in FY2019 and the blocks were added to the WF22 analogue library.",
"LUM-2018-010": "This project developed a tyre-pressure monitoring SoC for ten years of coin-cell life at up to 125 C and 2,000 g. In FY2018 high-temperature leakage was found to be eight times the room-temperature value. This year the team added a 125 kHz low-frequency wake-up receiver so that sensors transmit only when the vehicle polls them or pressure changes, plus a temperature-dependent sleep schedule, and measured silicon in a high-g centrifuge and thermal chamber. Projected battery life reached 10.4 years under the industry mission profile. The project closed, and automotive qualification was excluded.",
"LUM-2019-008": "This project developed a compiler generating ultra-low-leakage SRAM macros for 22nm FD-SOI with read and write assist circuits for low-voltage operation. The research element was the assist circuits: published assists (word-line underdrive, negative bit line) added active power or leakage, and their effect at near-threshold with back-bias was unknown. The team designed and measured assist variants on test macros, selecting a bias-aware word-line underdrive that allowed reads at 0.55 V with 3% leakage overhead. Compiler automation itself was routine and excluded. The project completed in FY2019.",
"LUM-2019-005": "This project developed low-power head-tracking sensor fusion for hearables with spatial audio, targeting under 200 uW. Published fusion algorithms ran on application processors at several milliwatts and drifted when the head was still for long periods. The team adapted Lumarch's earlier fixed-point fusion engine with a magnetometer-free drift-correction method based on head-motion statistics, and tested it on 15 subjects. The design achieved 180 uW with heading drift under 3 degrees per minute. The project completed in FY2019; integration into customer hearables was excluded.",
"LUM-2019-011": "This project developed a hearing-aid signal-processing chain with under 1 ms end-to-end latency at about 500 uW, since longer latency causes an audible echo for users with open-fit aids. Published low-power filter banks reached 3-6 ms latency. The team designed a low-delay non-uniform filter bank and an adaptive feedback canceller in fixed point, implemented them on the TARN-32 FPGA prototype with its custom DSP instructions, and measured latency and power. The result was 0.9 ms latency at 520 uW. The project completed in FY2019.",
"LUM-2018-011": "This project developed an internal tool using Bayesian optimisation to size analogue circuits across corners in fewer simulations. In FY2018 the tool reduced simulation count by about three times on LDO and comparator benchmarks but struggled where corner behaviour was discontinuous. This year the team added a classifier that predicts feasibility regions and a multi-fidelity scheme using fast approximate simulations, raising the reduction to five times across six benchmark circuits. The project closed in FY2019 and the tool was handed to Lumarch's analogue design teams. Routine tool deployment was excluded.",
}

def _tarn32():
    return dict(
        field="Computer science and electronic engineering: processor microarchitecture - energy-efficient RISC-V RV32 core with custom DSP instruction extensions",
        dates="Started January 2018. FY2019 phase: gate-level power analysis (July-September 2018), microarchitecture revision (October 2018 to February 2019), near-threshold timing closure and tape-out (April 2019). Silicon results expected in FY2020.",
        people=[P["pennant"], P["zhou"]],
        baseline_facts=[
            "Published open-source RV32IMC cores reached 2.5-3.0 CoreMark/MHz with energy per instruction 20-40% above commercial embedded cores.",
            "At the end of FY2018 Lumarch's TARN-32 three-stage core ran on FPGA at 3.1 CoreMark/MHz, and custom DSP instructions gave a 2.3x speed-up on FIR filters.",
            "Lumarch's FY2018 activity-based energy model, calibrated to WREN-2 silicon, predicted 22% lower energy per instruction than the licensed core.",
            "Energy models built from RTL activity were known to under-estimate glitch and control power, but by how much for small cores was not documented.",
            "Zero-overhead loop hardware was standard in DSPs but had not been published for RISC-V microcontroller cores.",
        ],
        advance_facts=[
            "At least 20% lower energy per instruction than the licensed embedded core at about 3.0 CoreMark/MHz, verified on silicon.",
            "At least 2x energy efficiency on DSP kernels through custom instructions and loop hardware.",
            "Robust near-threshold operation at 0.5 V on 22nm FD-SOI.",
        ],
        uncertainties=[
            ("Why the gate-level energy was so far above the model and which microarchitectural features caused it.", "The discrepancy could come from glitches, clock gating gaps or control logic; the cause had to be isolated by analysis."),
            ("Whether a shorter pipeline with a smaller predictor could recover the energy without losing CoreMark/MHz.", "Shorter pipelines lengthen critical paths and change misprediction cost; the net effect was not predictable."),
            ("Whether a zero-overhead loop unit could be added without raising energy on non-DSP code.", "The unit adds always-active comparison logic."),
            ("Whether the revised core would close timing at near-threshold with acceptable margin.", "Near-threshold variation affects longer paths in the two-stage design disproportionately."),
        ],
        work_chronology=[
            ("August 2018", "Gate-level power analysis on synthesised netlists using benchmark activity.", "Energy saving only 9% versus 22% modelled; branch misprediction and flush power 3x the model."),
            ("October 2018", "Explored pipeline depth and branch prediction options in RTL.", "Two-stage pipeline with a 16-entry predictor gave 21% saving at 2.95 CoreMark/MHz."),
            ("December 2018", "Added a zero-overhead loop unit and operand isolation for DSP units.", "DSP kernel energy improved 2.6x; general-code energy unaffected within 1%."),
            ("February 2019", "Near-threshold timing closure on 22nm FD-SOI with WREN-2 back-bias.", "Closed at 0.5 V with forward bias; margin 9% at worst corner."),
            ("March 2019", "Final gate-level power analysis.", "23% predicted energy-per-instruction saving at 3.0 CoreMark/MHz."),
            ("April 2019", "TARN-32 test chip taped out.", "Taped out; silicon expected September 2019."),
        ],
        outcome_and_boundary=[
            "The energy shortfall was explained and a revised design predicted to meet targets; silicon proof remains for FY2020.",
            "R&D will end at G3 when silicon confirms the energy saving.",
            "Toolchain packaging and software development kits for customers are not R&D and are excluded.",
        ],
    )

def _wren3():
    return dict(
        field="Electronic engineering: low-power VLSI design - ultra-low-leakage deep-sleep modes with SRAM retention in 22nm FD-SOI microcontrollers",
        dates="Started November 2017. FY2019 phase: first-silicon characterisation (September-December 2018), redesign (January-April 2019), second test chip taped out May 2019. Completion expected in FY2020.",
        people=[P["castellane"], P["pryce"]],
        baseline_facts=[
            "Published MCUs drew about 300-800 nA in deep sleep with SRAM retention.",
            "At the end of FY2018 Lumarch's WREN-3 design predicted 7 nA at 25 C using temperature-relaxed reverse-bias retention SRAM and gate-boosted high-threshold switches.",
            "FY2018 measurements showed retention SRAM held data at -1.2 V reverse bias down to -20 C, with 0.01% failures at -40 C.",
            "Lumarch's WREN-2 platform (completed May 2018) runs at 7 uA/MHz at 0.5 V with closed-loop back-bias.",
            "Gate leakage in thin-oxide devices was assumed negligible at retention voltages in foundry models, an assumption not tested at the nanoamp level.",
        ],
        advance_facts=[
            "Deep sleep under 10 nA with 64 KB SRAM retention, about 30x below published MCUs.",
            "A wake-up path under 50 nW restarting the MCU within 50 us.",
            "Reliable retention across -40 to 85 C.",
        ],
        uncertainties=[
            ("Why measured sleep current was more than twice the model, and which mechanism dominated.", "Gate, junction and sub-threshold leakage contribute differently at nanoamp levels and needed separate measurement."),
            ("Whether thicker-oxide devices in the retention latch could cut gate leakage without losing retention stability.", "Thick-oxide devices have higher thresholds that reduce retention margin at low voltage; the balance was unknown."),
            ("Whether replacing gate boosting with stacked switches would slow wake-up beyond 50 us.", "Stacked switches have higher on-resistance during power-up."),
        ],
        work_chronology=[
            ("September 2018", "Measured 60 first-silicon parts at -40, 25 and 85 C.", "18 nA at 25 C; retention at -40 C fully functional."),
            ("October 2018", "Leakage separation using bias and voltage sweeps on test structures.", "Retention SRAM gate leakage 2x model; boost circuitry leakage 4 nA."),
            ("December 2018", "Designed a retention cell with thick-oxide storage devices.", "Simulated 60% gate-leakage reduction; retention margin reduced but positive at -40 C."),
            ("February 2019", "Replaced gate boosting with a stacked high-threshold switch and staged wake-up.", "Simulated wake-up 38 us; switch leakage under 1 nA."),
            ("April 2019", "Full sleep-mode power simulation with updated leakage models.", "Predicted 8.2 nA at 25 C."),
            ("May 2019", "Second test chip taped out.", "Taped out; silicon expected October 2019."),
        ],
        outcome_and_boundary=[
            "First silicon reached 18 nA (about 17x better than published MCUs) but missed the 10 nA target.",
            "Leakage mechanisms identified and corrected in a second design; proof follows in FY2020.",
            "No product work took place.",
        ],
    )

def _puf():
    return dict(
        field="Computer science and electronic engineering: hardware security - SRAM physically unclonable functions with ageing-robust error correction and attack-resistant helper data",
        dates="Started September 2017. FY2019 phase: accelerated ageing (July 2018 to March 2019), fuzzy-extractor design and attack testing (September 2018 to June 2019). Final validation in early FY2020.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "Published SRAM PUFs used repetition and BCH codes needing 1-4 KB of SRAM per 128-bit key.",
            "Papers in 2016-2018 showed helper-data manipulation and leakage attacks against several fuzzy-extractor constructions.",
            "Lumarch's FY2018 measurements on 2.4 million start-ups showed raw bit errors of 6% at 25 C, 14% at -40 C and 9% at 105 C.",
            "Lumarch's two-temperature bit-selection mask reduced effective error to 1.1% at -40 C in simulation; 42% of cells never flipped in 10,000 start-ups at 25 C.",
            "Accelerated ageing had started on 20 devices in June 2018.",
        ],
        advance_facts=[
            "Key reconstruction failure below 1e-9 across -40 to 105 C and ten years of ageing.",
            "Helper data resistant to published manipulation and leakage attacks.",
            "Under 1 KB of SRAM per 128-bit key.",
        ],
        uncertainties=[
            ("How much ageing would raise error rates for cells selected as stable at enrolment.", "Ageing effects on selected cells had not been published for this process."),
            ("Whether a lightweight code could reach 1e-9 failure with ageing margin within 1 KB.", "Code size depends on the aged error distribution, which was unknown."),
            ("Whether masking the helper data would defeat published attacks without enlarging it.", "Security of masked helper-data formats against these attacks had not been analysed."),
        ],
        work_chronology=[
            ("September 2018", "Designed a first fuzzy extractor (repetition plus BCH) sized for 2% effective error.", "640 bytes per 128-bit key."),
            ("November 2018", "Reproduced two published helper-data attacks against the first design in the laboratory.", "One attack recovered 22 key bits after 3,000 manipulated queries."),
            ("January 2019", "Analysed ageing data from 1,000 hours at 125 C (about three years equivalent).", "Effective error rose by 2 percentage points, mostly in cells near the selection threshold."),
            ("March 2019", "Redesigned the extractor with masked helper data and a stricter enrolment threshold.", "Simulated failure 3e-10 at ten-year projected error; 880 bytes per key."),
            ("May 2019", "Repeated both attacks against the revised design.", "No key bits recovered after 100,000 queries."),
            ("June 2019", "Extended ageing to 2,000 hours on 20 devices.", "Data analysis due in August 2019."),
        ],
        outcome_and_boundary=[
            "Attack resistance achieved and code size within budget; ten-year ageing projection still being validated.",
            "Expected completion in August 2019 (FY2020).",
            "No product integration took place.",
        ],
    )

def _b1():
    return dict(
        field="Computer science and electronic engineering: hardware security - side-channel-resistant AES and elliptic-curve cryptographic hardware for IoT secure elements",
        dates="Started July 2016. FY2019 phase: third test chip taped out August 2018, measured November 2018 to January 2019. R&D ended February 2019 at gate G3.",
        people=[P["mackintosh"]],
        baseline_facts=[
            "Published threshold-implementation AES designs leaked within about 1 million traces on silicon or cost 3-4x area.",
            "Lumarch's FY2017 silicon leaked at 4 million traces through glitches; FY2018 register barriers removed glitch leakage at 1.85x area.",
            "FY2018 second silicon showed no first-order leakage to 10 million traces but a weak leak at 12 million traces through a shared power rail.",
            "Lumarch's glitch-aware simulator reproduced silicon leakage within a factor of 1.5 in trace count but did not model power-rail coupling.",
            "The ECC engine had shown no leakage at 10 million traces.",
        ],
        advance_facts=[
            "No detectable first-order leakage at 20 million traces for AES-128 on silicon.",
            "Area under 2x the unprotected engines.",
            "A layout methodology for share separation that can be reused in later BASTION designs.",
        ],
        uncertainties=[
            ("Whether separating share power rails and adding decoupling would remove the residual physical leak.", "Coupling paths may exist through substrate and clock as well as the power rail."),
            ("Whether second-order leakage would appear once first-order leakage was removed.", "Three-share TI protects against first-order attacks; second-order behaviour at 20 million traces was unknown."),
            ("Whether the layout changes would push area above 2x.", "Separate rails and decoupling cost area."),
        ],
        work_chronology=[
            ("August 2018", "Third test chip taped out with separated share rails, decoupling and guard rings.", "Area 1.9x unprotected."),
            ("November 2018", "TVLA with 20 million traces (power and EM).", "No first-order leakage detected."),
            ("December 2018", "Second-order bivariate analysis on 20 million traces.", "No second-order leakage detected."),
            ("January 2019", "Repeated tests across voltage and temperature corners.", "Results unchanged."),
            ("February 2019", "Gate G3 review; layout methodology and design rules codified.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: no leakage at 20 million traces with 1.9x area.",
            "R&D ended in February 2019.",
            "External certification evaluation and product integration were excluded.",
        ],
    )

def _fathom():
    return dict(
        field="Electronic engineering: semiconductor device physics and analogue computing - in-memory multiply-accumulate using multi-level embedded NOR flash for neural-network inference",
        dates="Started October 2017. FY2019 phase: test-chip measurement and calibration experiments (September 2018 to January 2019); project stopped by board decision on 15 February 2019; technical findings written up February-March 2019.",
        people=[P["vanleeuwen"], P["ashdown"], P["ramanathan"]],
        baseline_facts=[
            "Published analogue in-memory computing results (to 2018) were single-array demonstrations with 3-5% accuracy loss, rarely including ADC energy.",
            "Digital MCU-class inference ran at 0.5-1 TOPS/W.",
            "In FY2018 Lumarch developed iterative program-and-verify reaching 5.8% conductance spread (sigma/mu) on small test macros at 25 C, with 0.4%/C level-dependent drift.",
            "Lumarch's FY2018 network-level simulation predicted 2.5% accuracy loss for keyword spotting, reducible to about 1% with noise-aware training.",
            "The 256 x 256 array test chip with 6-bit current-sensing ADCs and reference columns was simulated at 18 TOPS/W and taped out in May 2018.",
        ],
        advance_facts=[
            "Over 20 TOPS/W system-level efficiency including ADCs for keyword-spotting and small-vision CNNs.",
            "Accuracy loss under 1% versus digital int8.",
            "Operation from 0 to 70 C in the foundry's standard embedded flash process.",
        ],
        uncertainties=[
            ("Whether conductance spread in a full array would match small-macro results.", "Array-level effects (program disturb, IR drop on bit lines) do not appear in small macros."),
            ("Whether reference-column calibration could cancel temperature drift across all programmed levels.", "Drift slopes differed by level and cell, and the residual after calibration was unknown."),
            ("Whether noise-aware training could recover accuracy to within 1% with the measured device statistics.", "Recovery depends on the error structure, which could only be known after measurement."),
            ("Whether ADC energy would leave a system-level efficiency gain over digital.", "ADC resolution needs depend on achieved signal accuracy."),
        ],
        work_chronology=[
            ("September 2018", "Characterised the 256 x 256 array on 12 test chips.", "Conductance spread 9.1% sigma/mu in the array versus 5.8% on macros."),
            ("October 2018", "Diagnosed array effects with selective programming patterns.", "Program disturb from neighbouring cells and bit-line IR drop identified; partial mitigation by programming order reduced spread to 8.6%."),
            ("November 2018", "Temperature tests from 0 to 70 C with reference-column calibration.", "Residual error after calibration 3.2%, above the 2% predicted."),
            ("December 2018", "Ran keyword-spotting and small-vision networks with noise-aware retraining using measured statistics.", "Accuracy loss 6.1% (keyword spotting) and 8.3% (vision) versus int8 digital."),
            ("January 2019", "Measured full system power including ADCs and drivers.", "4.1 TOPS/W, against a 20 TOPS/W target; ADCs consumed 58% of energy."),
            ("February 2019", "Gate review of options (more ADC bits, fewer weight levels, per-chip retraining).", "No option was projected to meet both accuracy and efficiency; board stopped the project on 15 February 2019."),
            ("March 2019", "Technical write-up of device statistics, calibration limits and lessons for digital design.", "Report completed; findings transferred to ORRERY."),
        ],
        outcome_and_boundary=[
            "The project failed: the measured spread, drift and ADC overhead meant the accuracy and efficiency targets could not be met with this approach.",
            "Work stopped on 15 February 2019; only the short technical write-up continued into March 2019.",
            "The negative result is itself knowledge: it quantified array-level variability and ADC overhead that published single-array studies had not reported.",
            "No product work existed; capitalised tooling and prepaid wafer slots impaired in the accounts are not part of the claim.",
        ],
        hn=(
            "Hard negative (failed_project, legitimate). Describe the failure honestly and specifically: a genuine attempt at "
            "a stated advance over a dated published baseline, technological uncertainties (cell variability, drift, ADC "
            "overhead), the measured results that disproved the hypothesis, and the board's stop decision on 15 February "
            "2019. State clearly that costs run only to the stop date plus the short technical write-up, and that impaired "
            "capitalised items are not claimed. Do not soften or hide the failure, do not describe any continuation, and "
            "do not use commercial reasons for stopping; the reason is technical infeasibility."
        ),
    )

def _orrery1():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - int8 digital neural processing unit with flexible dataflow for microcontroller-class devices",
        dates="Started October 2018 (FY2019, first year). Architecture, simulator and FPGA prototype October 2018 to June 2019; dataflow redesign from April 2019. Test-chip tape-out planned for FY2020.",
        people=[P["ramanathan"], P["ferreira"], P["vanleeuwen"]],
        baseline_facts=[
            "Published MCU-class neural accelerators and DSP extensions in 2018 achieved about 0.5-1 TOPS/W at int8.",
            "Published datacentre and mobile accelerators (systolic arrays, weight-stationary designs) achieved high utilisation on standard convolutions but poor utilisation on depthwise convolutions, which have little data reuse.",
            "Efficient mobile networks published in 2017-2018 rely heavily on depthwise-separable convolutions.",
            "Lumarch's FY2018 keyword-spotting study reached 1.4 mW on a scalar core and concluded that dedicated hardware was needed.",
            "Lumarch's person-detection study (FY2019) ran at 1.8 mW on WREN-2 and defined the memory and operator requirements.",
            "FATHOM's results (FY2019) showed that analogue in-memory compute could not meet accuracy targets, so a digital approach was required.",
        ],
        advance_facts=[
            "2 TOPS/W at int8 on 22nm FD-SOI, at least twice published MCU-class accelerators.",
            "Over 70% utilisation on depthwise convolutions as well as standard convolutions.",
            "Operation within MCU memory budgets (512 KB or less of on-chip SRAM).",
        ],
        uncertainties=[
            ("Whether a small array could achieve high utilisation on both standard and depthwise convolutions without large area overhead.", "Published designs optimised for one dataflow; the cost of reconfigurability at this scale was unknown."),
            ("Whether data movement between SRAM and the array could be kept low enough for 2 TOPS/W.", "Memory access energy dominates small accelerators and depends on tiling and reuse."),
            ("Whether the design could operate at near-threshold-friendly voltages on FD-SOI with back-bias.", "Timing variation at low voltage affects wide MAC arrays."),
        ],
        work_chronology=[
            ("November 2018", "Defined a 16 x 16 weight-stationary MAC array with 256 KB local SRAM.", "Estimated 1.9 TOPS/W."),
            ("January 2019", "Built a cycle-accurate simulator and benchmarked twelve reference networks.", "Standard convolution utilisation 82%; depthwise 23%."),
            ("March 2019", "FPGA prototype running keyword-spotting and person-detection networks.", "Functional; utilisation confirmed within 3% of simulator."),
            ("April 2019", "FATHOM engineers join; dataflow redesign begins.", "Team doubled to about 120."),
            ("May 2019", "Evaluated row-stationary and channel-parallel modes for depthwise layers.", "Channel-parallel mode predicted 64% depthwise utilisation at 9% area cost."),
            ("June 2019", "Started design of a reconfigurable dataflow switching per layer.", "In progress at year end."),
        ],
        outcome_and_boundary=[
            "Standard-convolution targets met in simulation; depthwise utilisation remains the main open problem.",
            "Reconfigurable dataflow and test-chip tape-out continue in FY2020.",
            "No product work took place.",
        ],
    )

def _b2():
    return dict(
        field="Computer science and electronic engineering: hardware security - resistance of secure elements to laser and electromagnetic fault-injection attacks",
        dates="Started July 2018 (FY2019, first year). Laboratory build July-October 2018; test chip taped out December 2018; measured April-June 2019. Continues into FY2020.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "Fault-injection attacks (laser, EM pulses, voltage and clock glitches) can bypass cryptographic and access checks.",
            "Published countermeasures in 2017-2018 used duplicated computation (in time or space) and light or glitch sensors.",
            "Academic papers in 2017-2018 showed dual-spot laser attacks injecting identical faults into both duplicated computations, defeating duplication.",
            "High-assurance secure-element certification requires resistance to multi-fault attacks.",
            "Lumarch's BASTION-1 (completed February 2019) resisted side-channel analysis but had no fault-injection protection.",
        ],
        advance_facts=[
            "Resistance to single and synchronised two-spot laser attacks and EM injection with no successful fault exploitation in at least 1 million attempts.",
            "Overhead under 50% area and 30% performance compared with an unprotected secure element.",
            "Detection with a false-alarm rate low enough not to disrupt normal operation.",
        ],
        uncertainties=[
            ("Whether combining temporal and spatial duplication with distributed sensors would stop synchronised multi-fault attacks.", "Multi-fault attacks were new and published countermeasures had not been tested against them."),
            ("Whether sensor density sufficient to detect laser spots could be achieved within the area budget.", "Laser spot size and sensor sensitivity in this process were unknown."),
            ("Whether detectors would produce false alarms under normal supply and temperature variation.", "Sensitivity and false alarms trade off."),
        ],
        work_chronology=[
            ("October 2018", "Built a dual-spot laser fault-injection station and an EM injection bench in Edinburgh.", "Reproduced published two-spot attacks against an unprotected reference design."),
            ("November 2018", "Designed a test chip with temporal plus spatial duplication and 64 distributed light sensors.", "Area overhead 38%."),
            ("December 2018", "Test chip taped out.", "Taped out."),
            ("April 2019", "Single-spot laser and EM campaigns (1.2 million injections).", "No successful exploitation; detection rate 99.7%."),
            ("May 2019", "Two-spot synchronised laser campaigns.", "3% of attempts produced undetected matching faults in both computations."),
            ("June 2019", "Analysed successful attacks.", "Both spots fell between sensors and timing aligned; distributed glitch detectors and infective computation identified as next steps."),
        ],
        outcome_and_boundary=[
            "Single-fault resistance achieved; two-spot resistance not achieved (3% success rate).",
            "Work on distributed glitch detectors and infective computation continues in FY2020.",
            "No certification or product work took place.",
        ],
    )

def _mw3():
    return dict(
        field="Electronic engineering: RF CMOS and wireless communications - low-power Bluetooth 5 LE Coded PHY (long-range) receiver",
        dates="Started January 2017. FY2019 phase: metal revision measured September-October 2018. R&D ended October 2018 at gate G3.",
        people=[P["grabowski"]],
        baseline_facts=[
            "Published BLE 5 receivers achieved about -103 dBm in S=8 coded mode at 5-7 mA.",
            "Lumarch's FY2017 silicon reached -103 dBm at 4.4 mA; the FY2018 soft-decision decoder reached -105 dBm at 3.8 mA.",
            "FY2018 diagnosis identified DC offset accumulating over 8-chip coded symbols as the cause of the 1 dB shortfall.",
            "A DC-offset tracking loop was simulated at -105.8 dBm and implemented as a metal revision.",
            "Published DC-offset cancellation methods were designed for continuous modulation, not long coded symbols.",
        ],
        advance_facts=[
            "-106 dBm sensitivity in S=8 coded mode at under 4 mA.",
            "DC-offset tracking compatible with long coded symbols without losing coding gain.",
            "Completion of the MERLINWAVE radio programme's long-range objective.",
        ],
        uncertainties=[
            ("Whether the tracking loop would remove offset without interacting with frequency-offset estimation.", "Both act on low-frequency components of the signal."),
            ("Whether loop power would push current above 4 mA.", "The loop adds digital activity in the receive path."),
            ("Whether results would hold across temperature and parts.", "Offset sources vary with temperature."),
        ],
        work_chronology=[
            ("August 2018", "Metal revision received.", "Parts available."),
            ("September 2018", "Measured 40 parts at 25 C.", "-105.6 dBm median at 3.6 mA."),
            ("September 2018", "Tested interaction with frequency offsets up to +/-150 kHz.", "No measurable interaction after loop bandwidth adjustment via register."),
            ("October 2018", "Temperature characterisation -40 to 85 C.", "Worst case -105.3 dBm; median -105.5 dBm."),
            ("October 2018", "Gate G3 review; remaining 0.5 dB judged within measurement uncertainty.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: -105.5 dBm at 3.6 mA, about 2.5 dB better than published receivers at lower current.",
            "R&D ended in October 2018; the MERLINWAVE programme closed in FY2019.",
            "Bluetooth qualification and product characterisation were excluded.",
        ],
    )

def _aoa():
    return dict(
        field="Electronic engineering and wireless communications: Bluetooth 5.1 direction finding - angle-of-arrival estimation with a low-power switched-antenna receiver",
        dates="Started February 2019 (FY2019, first year), after the Bluetooth 5.1 specification (January 2019). Prototype build and first measurements through June 2019. Continues into FY2020.",
        people=[P["grabowski"]],
        baseline_facts=[
            "Bluetooth 5.1 (January 2019) added a constant tone extension and IQ sampling for angle-of-arrival and angle-of-departure direction finding.",
            "Early published and demonstrated implementations achieved about 5-10 degrees accuracy using dedicated receivers and carefully calibrated antenna arrays.",
            "Antenna switching every 1-2 us creates transients that corrupt IQ samples unless guard times are used.",
            "Indoor multipath causes large angle errors with simple phase-difference estimators; subspace methods (MUSIC-type) are more robust but computationally heavy.",
            "Lumarch's low-power BLE receivers (MERLINWAVE) had no IQ-sampling or antenna-switching capability.",
        ],
        advance_facts=[
            "5 degrees average angle-of-arrival error in a multipath office environment.",
            "Achieved with a low-power receiver drawing under 5 mA during direction finding.",
            "Per-antenna phase calibration done on chip without external equipment.",
        ],
        uncertainties=[
            ("Whether IQ samples could be captured cleanly during fast antenna switching in a low-power receiver.", "Switch transients interact with receiver settling and are specific to the front end."),
            ("Whether per-antenna phase offsets could be calibrated on chip.", "Offsets vary with temperature and board; whether a self-calibration signal could measure them was unknown."),
            ("Whether a low-complexity estimator could handle multipath to 5 degrees.", "Simplified subspace methods lose accuracy in multipath in ways that had to be measured."),
        ],
        work_chronology=[
            ("February 2019", "Added an IQ-sampling path and antenna-switching controller to an FPGA-based MERLINWAVE receiver prototype.", "Functional prototype."),
            ("March 2019", "Built a four-element test array and an anechoic-chamber test.", "2.1 degrees error in chamber."),
            ("April 2019", "Office-environment tests with 20 tag positions.", "7.5 degrees average error."),
            ("May 2019", "Error analysis.", "Switch transients (40%) and uncalibrated phase offsets (35%) dominated; multipath the remainder."),
            ("June 2019", "Designed guard-time adjustment and an on-chip loop-back calibration tone.", "Simulated improvement to about 5 degrees."),
        ],
        outcome_and_boundary=[
            "Feasibility shown; accuracy 7.5 degrees, short of the 5 degree target.",
            "IQ calibration and estimator work continue into FY2020.",
            "Location-engine software for customers is not R&D and will be excluded.",
        ],
    )

def _person():
    return dict(
        field="Computer science: machine learning on embedded hardware - quantised convolutional person detection on microcontrollers",
        dates="Started August 2018 and completed May 2019, all within FY2019.",
        people=[P["ramanathan"], P["pennant"]],
        baseline_facts=[
            "Published person and object detectors in 2018 ran on application processors, mobile GPUs or dedicated accelerators at hundreds of milliwatts or more.",
            "Efficient mobile networks with depthwise-separable convolutions had been published, but their smallest variants still needed several MB of memory.",
            "MCU deployment frameworks were immature; int8 kernels for depthwise layers on MCUs were not widely available.",
            "Lumarch's FY2018 keyword-spotting study ran 92% accurate audio networks at 1.4 mW, showing MCU inference was possible for small audio models.",
            "Vision needs larger activations than audio; whether a useful detector could fit in 256 KB was not established.",
        ],
        advance_facts=[
            "A person-detection network fitting in 256 KB of SRAM with at least 80% accuracy.",
            "1 frame per second at under 2 mW on a microcontroller.",
            "A quantitative profile of operator costs to define the requirements for Lumarch's first NPU.",
        ],
        uncertainties=[
            ("Whether a network small enough for 256 KB could reach 80% person/no-person accuracy at low resolution.", "Accuracy at extreme compression and low resolution was not published."),
            ("Whether peak activation memory could be kept within 256 KB through layer scheduling.", "Peak memory depends on layer order and buffer reuse."),
            ("Whether int8 quantisation would hold accuracy for this network.", "Small depthwise networks were known to be sensitive to quantisation."),
        ],
        work_chronology=[
            ("September 2018", "Trained depthwise-separable networks at 96 x 96 and 128 x 128 on a public person dataset.", "96 x 96 network reached 86% in floating point at 210 KB weights."),
            ("November 2018", "Applied int8 quantisation with per-channel scaling.", "84% accuracy."),
            ("January 2019", "Developed a layer schedule reusing activation buffers.", "Peak SRAM 238 KB."),
            ("March 2019", "Implemented kernels on WREN-2 and on TARN-32 (FPGA).", "1 fps at 1.8 mW on WREN-2."),
            ("May 2019", "Operator-level profiling and requirements write-up for ORRERY-1.", "Depthwise layers 41% of cycles; requirements handed to the ORRERY team."),
        ],
        outcome_and_boundary=[
            "Resolved: 84% accuracy at 1 fps and 1.8 mW within 256 KB.",
            "The project completed in May 2019.",
            "Customer demonstration kits were not R&D and were excluded.",
        ],
    )

AIF = {
    "LUM-2018-003": _tarn32(), "LUM-2018-001": _wren3(), "LUM-2018-002": _puf(), "LUM-2017-001": _b1(),
    "LUM-2018-004": _fathom(), "LUM-2019-001": _orrery1(), "LUM-2019-002": _b2(), "LUM-2017-002": _mw3(),
    "LUM-2019-004": _aoa(), "LUM-2019-007": _person(),
}

_EXTRA = {
"LUM-2019-003": " The framework also found two decoder bugs that simulation had missed.",
"LUM-2018-005": " Measurements covered 40 parts at -20 to 70 C, and the false-wake rate was under one per day in a busy 2.4 GHz office environment.",
"LUM-2019-006": " The residual vulnerability came from leading-edge detection in the receiver.",
"LUM-2017-003": " Checkpoint energy stayed within the 4.1 uJ bound in all tests.",
"LUM-2018-008": " Measurements covered 50 parts from two lots, with bias swept at the maximum rate the WREN-2 loop can produce.",
"LUM-2018-010": " The main uncertainty was keeping the wake-up receiver sensitive at 125 C, solved with a temperature-compensated detector bias.",
"LUM-2019-008": " Measurements used 24 test macros from two lots at -40, 25 and 85 C, with back-bias swept across its full range, and confirmed read stability across all conditions.",
"LUM-2019-005": " The main uncertainty was separating real slow head turns from drift without a magnetometer, which magnetic interference from earbud speakers made unreliable.",
"LUM-2019-011": " The main uncertainty was keeping feedback cancellation stable with such short filters, solved with a constrained adaptation step size.",
"LUM-2018-011": " The benchmark circuits included a bandgap reference, an LDO, a comparator, an oscillator and two amplifiers.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

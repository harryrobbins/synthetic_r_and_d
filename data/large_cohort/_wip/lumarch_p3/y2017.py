from ppl import P

CONTEXT = (
    "FY2017 runs from 1 July 2016 to 30 June 2017. Lumarch Semiconductor Ltd, the Bristol-based fabless chip designer "
    "and UK subsidiary of the listed Lumarch Group plc, grew to about 2,780 staff (about 1,710 in R&D) on strong demand "
    "for low-power microcontrollers and Bluetooth Low Energy radios. Large botnet attacks on poorly secured IoT devices "
    "in autumn 2016 made security a buying criterion, and the CTO, Prof. Graham Ashdown, persuaded the board to fund "
    "BASTION, a hardware security programme in Edinburgh led by Dr Ailsa Mackintosh. The Bluetooth 5 specification "
    "(December 2016) triggered the MERLINWAVE-3 long-range receiver. Dr Rhodri Pennant joined as Chief CPU Architect. "
    "WREN-1 and MERLINWAVE-1 reached their silicon targets; WREN-2 on 22nm FD-SOI was the largest project. Small "
    "experiments began with deep neural networks for keyword spotting on microcontrollers, and an NB-IoT baseband "
    "feasibility study ran. The claim is a large-company RDEC claim prepared by the R&D Tax Manager, Imran Sadiq, "
    "under the Head of Tax, Gwen Harcourt, with Thornleigh Tax LLP writing the technical narrative. Staff costs come "
    "from the annual manager allocation survey. A new project-accounting system introduced task-level codes, so the "
    "claim lists more, smaller projects than last year; the apportionment method and totals are unaffected, and the "
    "Customer Compliance Manager was told. R&D ends at gate G3 (silicon-proven)."
)

ERA = ("FY2017 (2016-17): use near-threshold, 22nm FD-SOI, Bluetooth 5 (from December 2016), 802.15.4/Thread, IoT, "
       "side-channel analysis (DPA, threshold implementations), early deep learning (small CNNs/DNNs). Avoid: RISC-V "
       "products, NPUs or 'edge AI accelerators', transformers, chiplets, post-quantum standards (NIST process only "
       "just announced), 'AI-powered'.")

OV = {
"LUM-2016-002": "WREN-2 moves Lumarch's near-threshold MCU platform onto 22nm FD-SOI and generates adaptive forward and reverse body bias on chip in a closed loop. In FY2016 the architecture, charge pumps and control loop were designed and emulated; the first FD-SOI test chip was taped out in August 2016. This year's silicon proved that the on-chip negative-voltage pumps work and that back-bias delivers the predicted leakage and speed changes, but the control loop oscillated when die temperature changed faster than about 2 C/s, a condition seen when wearables move between environments. The team developed a sensor-fused loop combining process monitors with a fast temperature sensor and feed-forward bias steps, verified it in emulation, and taped out a revised test chip in May 2017. WREN-2 is the largest project in the FY2017 claim.",
"LUM-2016-004": "MERLINWAVE-2 is developing a radio that keeps a Bluetooth Low Energy link and an 802.15.4 mesh link alive simultaneously, switching between them in 1 ms or less. FY2016 simulation showed that 1 ms switching would keep losses under 1% and specified a dual-correlator baseband. This year the baseband was prototyped on an FPGA connected to an existing Lumarch RF front end. Dual-preamble detection worked, but packet loss was 4% on the mesh link because the synthesiser could not settle fast enough when channel hopping coincided with protocol switching. The team integrated the fast-locking PLL developed in a sister project, which achieved 12 us lock on silicon, and designed the full MERLINWAVE-2 test chip for tape-out in August 2017.",
"LUM-2016-001": "WREN-1 completed this year. The project developed a near-threshold 32-bit MCU platform at 40nm ULP targeting 12 uA/MHz. The first test chip (2015) suffered SRAM read failures below 0.62 V at cold; in FY2016 the team traced these to bit-line leakage and taped out a second chip with an 8T segmented SRAM, replica-path timing and bounded instruction replay. Second silicon, measured from September 2016, read reliably at 0.55 V across -40 to 85 C and achieved 13.5 uA/MHz, slightly above the 12 uA/MHz target, with clock-tree power the remaining overhead. A clock-gating refinement brought the figure to 12.9 uA/MHz on a metal-fix revision. R&D ended in March 2017 at gate G3; the WR40 product tape-out and qualification were excluded.",
"LUM-2017-001": "BASTION-1 is the first project of Lumarch's new hardware security programme in Edinburgh. It aims to build AES-128 and elliptic-curve (P-256) engines for an IoT secure element that resist differential power analysis beyond 10 million traces, within an area and power budget suited to microcontrollers. Published masked and threshold-implementation designs either cost three to four times the area of unprotected engines or leaked within 1 million traces on real silicon. The team built a side-channel laboratory, designed a three-share threshold implementation of AES and a randomised ECC scalar multiplication, and taped out a first test chip in February 2017. Measurements in May and June 2017 showed first-order leakage after 4 million traces, traced to glitches in combinational logic. The project continues into FY2018.",
"LUM-2017-002": "MERLINWAVE-3 started in January 2017, after the Bluetooth 5 specification introduced the LE Coded PHY for long range. It seeks a receiver with -106 dBm sensitivity in the S=8 coded mode at under 4 mA, better than any published BLE 5 receiver at that current. The challenge is that forward-error-correction decoding and the longer preamble raise digital power, while sensitivity demands low front-end noise. The team reused the MERLINWAVE-1 front end, designed a coded-PHY demodulator with a hard-decision Viterbi decoder, and measured a test chip in June 2017: sensitivity -103 dBm at 4.4 mA, with the decoder consuming a third of receive power. The project continues into FY2018 with a soft-decision, reduced-precision decoder.",
"LUM-2016-003": "MERLINWAVE-1 completed this year. The project developed a BLE 4.2 transceiver drawing under 3 mA in receive with -96 dBm sensitivity, using a mixer-first front end on the same die as an integrated DC-DC converter. In FY2016 the team traced 6-9 dB desensitisation on some channels to converter harmonics coupling through ground bonds and package, and designed channel-dependent converter clocking and a revised front end. Second silicon, measured in October 2016 to January 2017, achieved -96.5 dBm on all 40 channels at 2.8 mA, meeting the targets. R&D ended in January 2017 at gate G3. Bluetooth qualification and production characterisation that followed were excluded.",
"LUM-2016-005": "This EMBERLIGHT project develops a fully integrated boost converter that cold-starts from thermoelectric harvesters at 150 mV without external transformers. The FY2016 test chip started only at 260 mV, against a simulated 175 mV, and reached 39% efficiency at 10 uW. This year the team traced the gap to leakage in the start-up storage capacitor and gate leakage of the low-threshold switches at cold, revised the capacitor and switch design and measured a second chip in January 2017: cold start fell to 210 mV and efficiency to 41%. A two-stage start-up (a tiny oscillator charging a second, larger one) and an adaptive maximum-power-point loop were then designed and taped out in June 2017. The project continues into FY2018.",
"LUM-2017-006": "This project assessed whether a cellular low-power wide-area modem baseband (LTE-M and NB-IoT, standardised in 3GPP Release 13 in 2016) could be built within Lumarch's power envelope on its 40nm ULP process, so that its MCUs could connect directly to cellular networks. Published and commercial modems drew 50-100 mA in receive. The team modelled the baseband processing load, built an FPGA prototype of the NB-IoT receiver chain and estimated power for a 40nm implementation, finding that power-saving modes could meet customer targets but receive power was about twice the goal because of the synchronisation search. Work continues into FY2018 with a reduced-complexity search algorithm.",
"LUM-2017-011": "This project develops a dual-core lockstep microcontroller for automotive and industrial functional-safety applications, targeting ISO 26262 ASIL-B diagnostic coverage with no more than 15% area overhead. Published lockstep implementations duplicate the full core and compare outputs, costing 40-100% area, while software self-test approaches struggle to reach the required coverage. Lumarch's approach duplicates only the pipeline datapath and uses a delayed-clock comparison plus protection of shared memories. This year the team defined the architecture, built a fault-injection simulation environment and ran 2.1 million injected faults, achieving 97.4% single-point fault coverage at 14% overhead. Coverage gaps in the bus interface remain, and the work continues into FY2018.",
"LUM-2017-004": "This feasibility project asks whether small deep neural networks for keyword spotting can run on WREN-class microcontrollers within 64 KB of SRAM and about 1 mW. Published keyword-spotting CNNs from 2015-2016 needed hundreds of thousands of parameters and floating-point arithmetic on application processors. The team trained small fully connected and convolutional networks on a public speech-commands-style dataset and Lumarch recordings, quantised them to 8-bit fixed point and wrote optimised kernels for the WREN-1 core. A 10-keyword network achieved 88% accuracy at 2.6 mW, too high, with matrix multiply loops dominating. The work continues into FY2018 with layer restructuring and instruction-level optimisation, and the results are being used to decide Lumarch's direction in machine-learning hardware.",
"LUM-2016-011": "This project developed an integrated buck converter keeping high efficiency at 10 uA loads. First silicon in FY2016 reached 84% at 10 uA because the nanoamp comparator responded slowly, causing inductor overshoot; a replica-based delay-compensating comparator was designed. Second silicon, measured in October 2016, achieved 88% at 10 uA and 90% at 10 mA, slightly below the 90% light-load target but a large improvement on the 68% of Lumarch's previous converter and published PFM designs. Controller quiescent current was 52 nA. The project ended in February 2017 when results were codified, with product integration excluded.",
"LUM-2017-003": "This EMBERLIGHT project asks whether a microcontroller powered only by harvested energy can guarantee forward progress by saving its state to non-volatile memory just before power fails. Published intermittent-computing schemes from academic groups worked in simulation or on FRAM-based boards but reported data corruption when power failed during checkpointing. The team implemented a software checkpointing scheme on a WREN-1 development board with external FRAM and a harvester emulator. Over 200,000 forced power failures, 0.8% corrupted state, mostly when a failure interrupted a checkpoint write. The work continues into FY2018 with a hardware-triggered checkpoint controller.",
"LUM-2016-007": "This project designed a 12-bit, 100 kS/s SAR ADC under 1 uW for 40nm ULP. First silicon in FY2016 drew 0.8 uW but reached only 10.4 effective bits because of comparator metastability. Second silicon with a metastability detector, measured in September to November 2016, achieved 11.2 effective bits at 0.9 uW, a figure of merit of about 2.4 fJ/conversion step, better than published designs on comparable processes. The project completed in November 2016, and the design was handed to product teams; product integration was excluded from the claim.",
"LUM-2017-008": "This WREN project investigates whether the foundry's new embedded MRAM option at 22nm can replace embedded flash for code storage in WREN-2 products. eMRAM promises lower write energy and no erase, but published data showed concerns about read disturb (reads flipping bits) and retention at 105 C, and the foundry offered limited characterisation. The team obtained test macros, built a characterisation rig and measured read-disturb rates and retention across temperature on 48 macros. Read disturb at the planned read current was higher than expected at 105 C. The work continues into FY2018 to design a sensing scheme with lower read current.",
"LUM-2016-006": "This WREN project developed an autonomous always-on power domain for sensor processing while the main core sleeps, with a target of 1.5 uA. First silicon in FY2016 drew 2.4 uA because retention flip-flops leaked far more than library models predicted. A revised retention flop with stacked high-threshold devices was taped out on a WREN shuttle and measured in October 2016, bringing total domain current to 1.7 uA, within the agreed tolerance of the target. The project closed in December 2016, and the domain was adopted in WREN products. Step-counting firmware was excluded.",
"LUM-2017-005": "This project investigated event-triggered sub-sampling of a low-resolution image sensor to detect motion at under 100 uW, for battery-powered security sensors. Published approaches captured full frames at low rates and compared them in software, drawing several milliwatts. Lumarch's design read only a sparse grid of pixels and compared them in a small hardware block, waking the full pipeline only when change was detected. The prototype achieved 85 uW with acceptable false triggers under changing light. The project completed in FY2017.",
"LUM-2017-013": "This MERLINWAVE project developed on-chip calibration of the low-noise front end and power amplifier matching networks against process corners, so that radios no longer need factory trimming of RF parameters. The uncertainty was whether built-in power detectors could measure match accurately enough to tune capacitor banks without external equipment. The team designed detectors and a calibration algorithm and validated them on 200 parts from three corner lots. Calibrated parts were within 0.5 dB of the factory-trimmed reference. The project completed in FY2017.",
"LUM-2016-017": "This project developed a fractional-N synthesiser for 2.4 GHz radios that locks to a new channel in under 15 us, about four times faster than published low-power designs. The design used gear-shifted bandwidth with charge-redistribution compensation and two-point modulation. The test chip, measured from August 2016, locked in 12 us with spurs at -44 dBc, within BLE limits, after a calibration tweak to the two-point modulation gain. The project completed in June 2017 and the design was handed to MERLINWAVE-2. Product integration was excluded.",
"LUM-2016-008": "This project investigated an on-chip RC oscillator accurate enough to replace the BLE reference crystal. The first test chip reached +/-0.6% over temperature; a second-order resistor correction was designed in FY2016. Second silicon in October 2016 achieved +/-0.3% over -40 to 85 C across two lots, close to the +/-0.25% target. The team concluded that the accuracy was sufficient for sleep timing and sub-GHz radios but not for BLE, and the crystal was retained for BLE. The project completed in FY2017.",
"LUM-2017-007": "This project investigated snapshot GNSS positioning for asset trackers: capturing a few milliseconds of satellite signal on a low-power device and computing the position later in the cloud, instead of running a full receiver. Published snapshot methods needed 10-20 ms of signal and achieved accuracies of tens of metres. The team built a capture front end and tested reduced capture lengths, achieving acceptable fixes with 4 ms captures in open sky but poor accuracy in urban settings. The project closed in FY2017 because the accuracy gain was limited.",
}

def _wren2():
    return dict(
        field="Electronic engineering: low-power VLSI design - closed-loop adaptive body biasing and on-chip bias generation in 22nm FD-SOI CMOS",
        dates="Started July 2015. FY2017 phase: July 2016 to June 2017, covering first FD-SOI test chip (taped out August 2016, measured November 2016 to February 2017) and design and tape-out of a revised chip (May 2017). Expected to complete in FY2018.",
        people=[P["castellane"], P["pryce"], P["rees"], P["ashdown"]],
        baseline_facts=[
            "Published adaptive back-bias schemes for FD-SOI (up to 2016) used off-chip or fixed on-chip bias and tracked temperature changes of only about 0.5 C/s.",
            "At the end of FY2016 Lumarch had a measured near-threshold body-bias model (72 mV/V threshold sensitivity at 0.5 V, 15% below the PDK value) and an emulated control loop stable to 2.2 C/s but with 12 mV ripple.",
            "Lumarch's 40nm WREN-1 platform, completed March 2017, reached 12.9 uA/MHz at 0.55 V without body bias; WREN-2 aims to go well beyond this using FD-SOI.",
            "The first WREN-2 FD-SOI test chip (taped out August 2016) contained the core, 64 KB SRAM, process monitors, negative and positive charge pumps and test modes.",
            "Measurements from November 2016 showed the charge pumps generating -1.8 V to +0.9 V at 36% efficiency, and back-bias giving a 44% leakage cut and 27% speed gain at 0.5 V under static conditions.",
            "Under temperature steps faster than about 2 C/s (from a thermal-stream head), the control loop oscillated with bias swings of up to 90 mV, causing timing failures in 3 of 25 parts.",
        ],
        advance_facts=[
            "Stable closed-loop back-bias that tracks temperature transients of at least 5 C/s across -40 to 105 C with bias ripple under 10 mV.",
            "Sleep leakage reduced by at least 45% and logic speed at 0.5 V increased by at least 30% compared with zero bias, with pump overhead under 5% of the saving.",
            "A loop design using fused process and temperature sensing that has not been published for near-threshold FD-SOI.",
        ],
        uncertainties=[
            ("Why the loop became unstable at fast temperature changes, and whether this was a property of the loop or of the body network.", "The body network's distributed resistance and capacitance at near-threshold had not been characterised; whether the oscillation came from sensing delay or network dynamics could only be found by experiment."),
            ("Whether adding a fast temperature sensor and feed-forward bias steps could stabilise the loop without adding unacceptable sleep power.", "Feed-forward requires an accurate model of bias versus temperature, which varied part to part in first-silicon data; the achievable accuracy was unknown."),
            ("Whether the charge-pump efficiency (36%) could be raised enough for net sleep savings at the lowest leakage levels.", "At very low leakage, the fixed pump overhead dominates; how far pump efficiency could be improved in this process needed design and measurement."),
        ],
        work_chronology=[
            ("November 2016", "Characterised 25 first-silicon parts under static and dynamic temperature conditions.", "Static targets nearly met (44% leakage cut, 27% speed gain); loop oscillation above 2 C/s with up to 90 mV bias swing."),
            ("December 2016", "Probed body-network voltages with on-chip monitors and fitted a distributed RC model.", "Body network time constant 3x the design estimate; sensing delay plus network lag explained the oscillation."),
            ("January 2017", "Designed a fused sensing scheme combining ring-oscillator process monitors with a fast on-chip temperature sensor (20 us conversion).", "Emulation showed stability to 4.5 C/s."),
            ("February 2017", "Added feed-forward bias steps based on a per-part calibration table measured at test.", "Emulated stability to 6 C/s with 8 mV ripple; calibration adds 120 ms of test time per part."),
            ("March 2017", "Redesigned the negative charge pump with a cross-coupled stage and adaptive clocking.", "Simulated efficiency 47%."),
            ("May 2017", "Revised test chip taped out.", "Taped out; silicon due August 2017."),
        ],
        outcome_and_boundary=[
            "Static body-bias benefits were proven on FD-SOI silicon; dynamic stability was not yet proven on silicon at year end.",
            "The revised loop and pumps will be measured in FY2018, which should decide whether all targets are met.",
            "Product definition and customer sampling activity for the WF22 family were not R&D and are excluded.",
        ],
    )

def _mw2():
    return dict(
        field="Electronic engineering and wireless communications: concurrent multiprotocol 2.4 GHz radio (Bluetooth Low Energy and IEEE 802.15.4) baseband and synthesiser timing",
        dates="Started September 2015. FY2017 phase: FPGA prototyping (July-December 2016), integration of fast-lock PLL results (January-April 2017) and test-chip design (to June 2017); tape-out August 2017.",
        people=[P["grabowski"], P["ashdown"]],
        baseline_facts=[
            "Published multiprotocol radios time-slice at 20 ms or more, giving 10-30% mesh packet loss when a BLE connection is active.",
            "Lumarch's FY2016 system simulation showed that switching within 1 ms keeps losses under 1% on both links.",
            "Lumarch's FY2016 fixed-point design of a dual-correlator baseband detected BLE preambles with 99.2% probability and 802.15.4 preambles with 98.6% probability at sensitivity in simulation, with 0.7 dB sensitivity loss.",
            "The timing budget identified synthesiser lock time as limiting: lock under 15 us was needed when channel hopping and protocol switching coincide, while Lumarch's existing synthesiser took 60 us.",
            "The sister fast-lock PLL project (LUM-2016-017) had a test chip awaiting measurement at the start of FY2017.",
        ],
        advance_facts=[
            "Simultaneous BLE and 802.15.4 operation on one radio with switching at 1 ms or less and under 1% packet loss on both links under realistic traffic.",
            "Dual-preamble detection proven in hardware with real RF impairments, not only in simulation.",
            "Integration of a 12 us-lock synthesiser into a multiprotocol radio, which no published design had achieved.",
        ],
        uncertainties=[
            ("Whether the dual-correlator baseband would keep its detection performance with real RF impairments (frequency offset, AGC transients, interference).", "Simulation used idealised impairments; the interaction of two correlators with real AGC behaviour could only be measured in hardware."),
            ("Whether packet loss could reach under 1% once synthesiser settling, AGC and calibration overheads were combined in real hardware.", "The overheads interact and their sum under traffic could not be predicted reliably."),
            ("Whether the fast-lock PLL's frequency glitch on bandwidth narrowing would corrupt the start of 802.15.4 packets.", "The glitch's effect on O-QPSK demodulation had not been studied."),
        ],
        work_chronology=[
            ("August 2016", "Implemented the dual-correlator baseband on an FPGA connected to a MERLINWAVE-1 RF front end.", "Prototype operational with both protocols."),
            ("October 2016", "Measured detection with an RF channel emulator across frequency offsets and interference.", "BLE detection 98.9%, 802.15.4 detection 97.1%, slightly below simulation because of AGC settling."),
            ("December 2016", "Ran traffic tests with an active BLE connection and a 20-node mesh at 1 ms switching.", "BLE losses 0.6%; mesh packet loss 4%, caused by synthesiser settling when hops coincided with switches."),
            ("January 2017", "Received fast-lock PLL silicon results (12 us lock).", "Integrated a model of the measured PLL into the FPGA prototype timing."),
            ("March 2017", "Measured the effect of the PLL frequency glitch on 802.15.4 preamble detection.", "Glitch caused 0.4% missed preambles; resolved by delaying correlator enable by 3 us."),
            ("May 2017", "Repeated traffic tests with emulated fast-lock timing and AGC pre-setting.", "Mesh packet loss 0.7%, BLE 0.4%: targets met in emulation."),
            ("June 2017", "Completed test-chip design integrating baseband, PLL and RF.", "Design frozen; tape-out August 2017."),
        ],
        outcome_and_boundary=[
            "The concurrent approach was proven in FPGA emulation; integrated silicon proof follows in FY2018.",
            "Protocol stack integration and certification are not R&D and are excluded.",
            "R&D will end once the integrated chip meets the packet-loss targets.",
        ],
    )

def _wren1():
    return dict(
        field="Electronic engineering: low-power VLSI design - near-threshold digital logic and SRAM for microcontrollers at 40nm ULP CMOS",
        dates="Started April 2015. FY2017 phase: second-silicon characterisation (September-December 2016), metal-fix revision (January-March 2017). R&D ended March 2017 at gate G3.",
        people=[P["castellane"], P["ashdown"], P["rees"]],
        baseline_facts=[
            "Published 32-bit MCUs in 2016 still ran at about 25-30 uA/MHz at 0.9-1.2 V.",
            "At the end of FY2016, Lumarch's first WREN-1 silicon ran logic to 0.52 V but 6T SRAM failed reads below 0.62 V at -40 C on 38% of dies, giving 17.8 uA/MHz at 0.65 V.",
            "Failure analysis had attributed the SRAM failures to cold bit-line leakage; an 8T decoupled-read cell with 64-cell bit-line segments was predicted to read at 0.53 V with 18% area penalty.",
            "Replica-path timing (12 replicas) and an error-detecting latch on 40 critical paths with two-cycle replay had been designed, with worst-case interrupt latency of 14 cycles.",
            "The second test chip was taped out in May 2016 with a power model predicting 12.6 uA/MHz at 0.55 V; the clock tree was 22% of active power.",
        ],
        advance_facts=[
            "A complete near-threshold MCU platform working at 0.55 V across -40 to 85 C, which no published product had demonstrated.",
            "Active current near 12 uA/MHz, about 2.3x better than the best published MCUs.",
            "Deterministic interrupt latency with in-situ timing error detection and replay.",
        ],
        uncertainties=[
            ("Whether the 8T segmented SRAM would read reliably at 0.55 V at -40 C across lots.", "The design relied on a leakage model fitted to one lot; lot-to-lot variation at near-threshold was unknown."),
            ("Whether replica timing would track real critical paths on silicon within the 8% budget.", "Correlation between replicas and real paths at near-threshold could only be measured on silicon."),
            ("Whether clock-tree power could be reduced enough to reach about 12 uA/MHz.", "Clock power at near-threshold depends on slew and leakage effects not well captured by tools."),
        ],
        work_chronology=[
            ("September 2016", "Characterised second silicon on 150 dies from two lots at -40, 25 and 85 C.", "SRAM read reliably at 0.55 V on all dies; minimum operating voltage 0.53 V at -40 C."),
            ("October 2016", "Measured replica-path tracking against error-detecting latch statistics.", "Replicas tracked real paths within 5.2%; error rate at the operating point 1 in 10^7 cycles, all recovered by replay."),
            ("November 2016", "Measured active current across benchmarks.", "13.5 uA/MHz at 0.55 V; clock tree 24% of active power."),
            ("December 2016", "Designed a fine-grained clock-gating refinement implementable as a metal-layer change.", "Simulated 5% reduction in active current."),
            ("February 2017", "Measured metal-fix revision.", "12.9 uA/MHz at 0.55 V across temperature."),
            ("March 2017", "Gate G3 review: results codified in design rules, SRAM and timing methodology documents.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "The uncertainties were resolved by March 2017: reliable 0.55 V operation and 12.9 uA/MHz, within 8% of the 12 uA/MHz target.",
            "R&D ended at the G3 review in March 2017.",
            "Product tape-out of the WR40 family, qualification, production test and datasheet work after March 2017 were excluded.",
        ],
    )

def _b1():
    return dict(
        field="Computer science and electronic engineering: hardware security - side-channel-resistant AES and elliptic-curve cryptographic hardware for IoT secure elements",
        dates="Started July 2016 (FY2017, first year). Side-channel laboratory built July-October 2016; first test chip taped out February 2017 and measured May-June 2017. Continues in FY2018.",
        people=[P["mackintosh"], P["ashdown"]],
        baseline_facts=[
            "Differential power analysis (DPA) can extract keys from unprotected AES hardware in a few thousand power traces.",
            "Masking and threshold implementations (TI) were well published by 2016 as provable countermeasures, but silicon results showed leakage within 1 million traces due to glitches and coupling not covered by the theory.",
            "Published TI AES designs that resisted more traces cost three to four times the area of unprotected AES, which is too large for MCU-class secure elements.",
            "Elliptic-curve scalar multiplication is vulnerable to simple and horizontal power analysis; published randomised ladders protected against some attacks but cost 30-50% performance.",
            "Lumarch had no prior side-channel-hardened design and no in-house side-channel laboratory at the start of the year; its products used unprotected crypto accelerators.",
        ],
        advance_facts=[
            "AES-128 and ECC P-256 engines with no detectable first-order leakage at 10 million traces on silicon.",
            "Area overhead below 2x the unprotected engines, about half the published overhead for comparable protection.",
            "ECC protection against simple and horizontal power analysis with under 20% performance loss.",
        ],
        uncertainties=[
            ("Whether a three-share threshold implementation could be built within 2x area and still resist first-order leakage on real silicon.", "TI theory assumes glitch-free behaviour; how much leakage glitches cause in a compact design in this process could only be measured."),
            ("Whether randomising the ECC scalar ladder and point coordinates would defeat horizontal attacks within the performance budget.", "Horizontal attacks were an active research topic, and the residual leakage of combined randomisations was not established."),
            ("Whether physical layout (shared power rails, coupling) would reintroduce leakage despite logical masking.", "Layout-level leakage is process and design dependent and cannot be predicted reliably by available tools."),
        ],
        work_chronology=[
            ("October 2016", "Built the Edinburgh side-channel laboratory: oscilloscopes, EM probes, trace acquisition and test-vector leakage assessment (TVLA) scripts; validated on an unprotected AES.", "Unprotected AES key recovered in 3,800 traces; TVLA flagged leakage within 1,000 traces."),
            ("November 2016", "Designed a three-share TI AES with a compact S-box decomposition.", "Simulated area 1.7x unprotected."),
            ("December 2016", "Designed a randomised Montgomery ladder ECC with projective coordinate randomisation.", "Simulated performance loss 17%."),
            ("February 2017", "First BASTION-1 test chip taped out.", "Taped out."),
            ("May 2017", "TVLA on the TI AES using 10 million traces.", "First-order leakage detected after about 4 million traces."),
            ("June 2017", "Leakage localisation using EM probing and simulation of glitch propagation.", "Leakage traced to glitches propagating across share boundaries in the S-box; ECC showed no horizontal leakage at 1 million traces."),
        ],
        outcome_and_boundary=[
            "The ECC approach met its targets at the trace counts tested; the AES engine did not, leaking at 4 million traces.",
            "Glitch-induced leakage is the main open uncertainty for FY2018.",
            "No product or certification work took place this year.",
        ],
    )

def _mw3():
    return dict(
        field="Electronic engineering: RF CMOS and wireless communications - low-power Bluetooth 5 LE Coded PHY (long-range) receiver",
        dates="Started January 2017 (FY2017, first year), following the Bluetooth 5 specification (December 2016). Test chip taped out March 2017 on a shuttle and measured June 2017. Continues in FY2018.",
        people=[P["grabowski"]],
        baseline_facts=[
            "Bluetooth 5 (December 2016) introduced the LE Coded PHY with convolutional coding (S=2 and S=8) for up to four times the range of BLE 4.2.",
            "The specification requires about -82 dBm sensitivity for S=8; theoretical gain over the 1 Mb/s PHY is about 12 dB.",
            "Early published and announced BLE 5 receivers targeted about -103 dBm in S=8 at 5-7 mA receive current.",
            "Lumarch's MERLINWAVE-1 receiver, completed January 2017, achieved -96.5 dBm at 1 Mb/s and 2.8 mA.",
            "Viterbi decoding of the S=8 code in fixed hardware adds digital power that published low-power designs had not quantified.",
        ],
        advance_facts=[
            "-106 dBm sensitivity in S=8 coded mode, about 3 dB better than published BLE 5 receivers.",
            "Receive current under 4 mA in coded mode.",
            "A decoder architecture with digital power below 0.5 mA.",
        ],
        uncertainties=[
            ("Whether the MERLINWAVE-1 front end, designed for 1 Mb/s, could deliver the extra sensitivity needed in coded mode without redesign.", "Low-frequency noise and DC offset affect long-symbol coded modes differently; the impact on the existing front end was unknown."),
            ("Whether a Viterbi decoder could be implemented at the required sensitivity within the digital power budget.", "Decoder power depends on soft-information precision and trace-back length; the precision needed for -106 dBm was not published."),
            ("Whether coherent preamble detection for the longer coded preamble could be achieved at low SNR without false triggers.", "Detection at very low SNR requires long correlation, which increases power and sensitivity to frequency offset."),
        ],
        work_chronology=[
            ("January 2017", "Link-level simulation of the S=8 coded PHY with the measured MERLINWAVE-1 front-end noise.", "Predicted -104.5 dBm with hard-decision decoding, -106.8 dBm with 3-bit soft decisions."),
            ("February 2017", "Designed a coded-PHY demodulator with hard-decision Viterbi and a long-preamble correlator.", "Simulated digital power 1.3 mA."),
            ("March 2017", "Test chip taped out on a shuttle, reusing the MERLINWAVE-1 front end.", "Taped out."),
            ("June 2017", "Measured 20 samples.", "-103 dBm at 4.4 mA; Viterbi decoder consumed 1.4 mA, about a third of receive current; preamble false-trigger rate acceptable."),
            ("June 2017", "Analysis of decoder power options.", "Soft-decision decoding with reduced-precision path metrics identified as the route to both targets."),
        ],
        outcome_and_boundary=[
            "Feasibility in silicon was shown, but sensitivity (-103 dBm) and current (4.4 mA) both missed targets.",
            "Soft-decision, reduced-precision decoding is the main FY2018 question.",
            "No product work took place.",
        ],
    )

def _mw1():
    return dict(
        field="Electronic engineering: RF CMOS integrated circuit design - low-power 2.4 GHz Bluetooth Low Energy receiver with integrated DC-DC converter",
        dates="Started January 2015. FY2017 phase: second-silicon characterisation October 2016 to January 2017. R&D ended January 2017 at gate G3.",
        people=[P["grabowski"], P["rees"]],
        baseline_facts=[
            "Published BLE 4.x receivers in 2016 drew 4.5-6 mA.",
            "Lumarch's first MERLINWAVE-1 silicon (2015) met 2.9 mA but lost 6-9 dB on 11 of 40 channels when the on-chip DC-DC converter ran.",
            "FY2016 coupling experiments attributed about 70% of spur energy to shared ground bonds and package; a calibrated model predicted affected channels within 1 dB for 37 of 40 channels.",
            "Spread-spectrum DC-DC clocking had been tried and rejected (net 2 dB loss); channel-dependent clocking with three frequencies gave -95.1 dBm worst case with external clocks.",
            "The second test chip (taped out June 2016) integrated channel-dependent clocking, a separate ground return and revised mixer switches with a simulated noise figure of 5.6 dB.",
        ],
        advance_facts=[
            "BLE receive at under 3 mA with -96 dBm sensitivity on all 40 channels while the integrated DC-DC converter runs.",
            "Demonstration that a mixer-first receiver and switching converter can share one die without external filtering.",
            "A validated coupling model usable for future radio floorplans.",
        ],
        uncertainties=[
            ("Whether on-chip channel-dependent clocking would reproduce the bench results with external clocks.", "On-chip clock generation introduces its own spurs and switching transients."),
            ("Whether the separate ground return would remove enough coupling on the worst channels.", "The coupling model was not validated for the new package configuration."),
            ("Whether noise figure would stay under 6 dB with the revised front end.", "Process variation in switch on-resistance affects noise figure."),
        ],
        work_chronology=[
            ("October 2016", "Characterised second silicon on 60 parts across 40 channels with converter running.", "Worst-case sensitivity -95.6 dBm on two channels; all others better than -96 dBm."),
            ("November 2016", "Investigated the two weak channels using the coupling model.", "A third harmonic of the on-chip clock divider identified as the residual spur."),
            ("December 2016", "Revised the clock frequency table in firmware-loaded registers to move the divider harmonic.", "Both channels improved to -96.4 dBm."),
            ("January 2017", "Full characterisation across temperature and 200 parts.", "-96.5 dBm worst case on all channels at 2.8 mA receive; noise figure 5.4 dB."),
            ("January 2017", "Gate G3 review and codification of the coupling model and clocking rules.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "All uncertainties resolved in January 2017: -96.5 dBm on all channels at 2.8 mA.",
            "R&D ended at G3 in January 2017.",
            "Bluetooth qualification, production test and characterisation for the datasheet after January 2017 were excluded.",
        ],
    )

def _ember():
    return dict(
        field="Electronic engineering: power electronics - integrated cold-start DC-DC conversion from ultra-low-voltage thermoelectric energy harvesters",
        dates="Started July 2015. FY2017 phase: failure analysis (July-October 2016), second test chip (measured January 2017), two-stage start-up and MPPT design, third test chip taped out June 2017. Continues in FY2018.",
        people=[P["pryce"], P["rees"]],
        baseline_facts=[
            "Published fully integrated boost converters started from 250-400 mV; lower start-up needed external transformers or mechanical switches.",
            "Lumarch's FY2016 test chip cold-started at 260 mV median (range 240-290 mV) against a simulated 175 mV, with 39% efficiency at 10 uW.",
            "The best published integrated converters achieved 50-60% efficiency at 10 uW input.",
            "Low-threshold devices in 40nm ULP showed usable gain down to about 120 mV at 25 C and 160 mV at -10 C.",
            "The simulation-to-silicon gap had not been explained at the start of FY2017.",
        ],
        advance_facts=[
            "Fully integrated cold start at 150 mV or below without external components.",
            "Efficiency above 65% at 10 uW input once running.",
            "A start-up approach robust to leakage at temperature extremes.",
        ],
        uncertainties=[
            ("What caused the 85 mV gap between simulated and measured cold-start voltage.", "Candidate causes (capacitor leakage, switch gate leakage, oscillator loading) had similar signatures and needed experiments to separate."),
            ("Whether a two-stage start-up could reach 150 mV when the first stage only needs to charge a very small capacitor.", "The minimum energy needed to bootstrap the second stage at 150 mV was not known."),
            ("Whether an adaptive maximum-power-point loop could raise efficiency without consuming the power it saves.", "At 10 uW the loop's own consumption is significant."),
        ],
        work_chronology=[
            ("August 2016", "Test-mode measurements of storage capacitor voltage decay and switch leakage on FY2016 parts.", "Capacitor leakage 4x model at 25 C; switch gate leakage significant at -10 C."),
            ("October 2016", "Replaced MOS storage capacitors with MIM capacitors and resized switches; second test chip taped out.", "Taped out."),
            ("January 2017", "Measured second test chip on 25 samples.", "Cold start 210 mV median; efficiency 41% at 10 uW."),
            ("March 2017", "Designed a two-stage start-up: a 2 pF first-stage oscillator bootstrapping a larger second stage.", "Simulated cold start 135 mV."),
            ("April 2017", "Designed an adaptive MPPT loop sampling the open-circuit voltage every 2 s.", "Simulated efficiency 64% at 10 uW including loop power."),
            ("June 2017", "Third test chip taped out.", "Taped out; silicon expected September 2017."),
        ],
        outcome_and_boundary=[
            "Cold start improved from 260 mV to 210 mV; still above the 150 mV target.",
            "Two-stage start-up and MPPT will be tested on silicon in FY2018.",
            "No product work took place.",
        ],
    )

def _nbiot():
    return dict(
        field="Electronic engineering and wireless communications: low-power cellular IoT (3GPP LTE-M / NB-IoT) baseband processing on ultra-low-power CMOS",
        dates="Started September 2016 (FY2017, first year). Modelling and FPGA prototyping through June 2017. Continues in FY2018.",
        people=[P["grabowski"], P["ashdown"]],
        baseline_facts=[
            "3GPP Release 13 (2016) standardised LTE-M and NB-IoT for low-power wide-area IoT, with power-saving mode (PSM) and extended discontinuous reception.",
            "First-generation commercial NB-IoT modems drew about 50-100 mA in receive and several microamps in PSM, on dedicated modem chips.",
            "NB-IoT cell search with coverage enhancement requires long correlations with many repetitions, which dominates receive energy at the cell edge.",
            "Lumarch had no cellular baseband experience; its radios were short-range 2.4 GHz.",
            "Lumarch's 40nm ULP process and MCU platform drew about 13 uA/MHz but had not been used for heavy signal processing.",
        ],
        advance_facts=[
            "An NB-IoT baseband on 40nm ULP drawing about half the receive power of first-generation modems.",
            "A reduced-complexity synchronisation search for coverage-enhanced operation.",
            "PSM current under 2 uA including baseband retention.",
        ],
        uncertainties=[
            ("Whether the synchronisation search could be reduced in complexity enough to halve receive energy without losing detection at the cell edge.", "Published search algorithms trade complexity and detection probability in ways that had not been quantified at extreme coverage enhancement."),
            ("Whether the baseband processing load could be met at near-threshold-friendly voltages on 40nm ULP.", "The process was optimised for leakage, not speed, and the achievable throughput per watt for this workload was unknown."),
            ("Whether retention of baseband state in PSM could be achieved within 2 uA.", "Baseband state is larger than typical MCU retention domains."),
        ],
        work_chronology=[
            ("October 2016", "Modelled NB-IoT receive processing load across coverage classes.", "Cell search accounted for 61% of receive energy at maximum coverage enhancement."),
            ("December 2016", "Built an FPGA prototype of the NB-IoT receiver chain with a lab base-station emulator.", "Attached and received data in normal coverage."),
            ("February 2017", "Estimated 40nm ULP power by synthesis and activity simulation.", "PSM 1.6 uA predicted; receive power about twice the target."),
            ("April 2017", "Prototyped a hierarchical (coarse then fine) synchronisation search.", "Search energy reduced by 35% with 0.8 dB detection loss."),
            ("June 2017", "Assessed remaining gap to target.", "Receive power about 1.6x target; further algorithm work planned for FY2018."),
        ],
        outcome_and_boundary=[
            "PSM targets appeared achievable; receive power remained well above target.",
            "The project continues into FY2018 to decide technical feasibility.",
            "No product or operator certification work took place.",
        ],
    )

def _lock():
    return dict(
        field="Electronic engineering and computer engineering: functional-safety microcontroller architecture - reduced-overhead dual-core lockstep with fault detection",
        dates="Started August 2016 (FY2017, first year). Architecture and fault-injection campaigns through June 2017. Continues in FY2018.",
        people=[P["castellane"], P["ashdown"]],
        baseline_facts=[
            "ISO 26262 (2011) ASIL-B requires at least 90% single-point fault metric; ASIL-D 99%.",
            "Published and commercial safety MCUs used full dual-core lockstep (duplicating the core and comparing outputs), costing 40-100% core area.",
            "Software-based self-test reached about 85-90% coverage with significant runtime overhead.",
            "Partial duplication schemes had been proposed in academic work but with unclear coverage of shared resources such as bus interfaces and memories.",
            "Lumarch had no safety-certified MCU; WREN-class cores were designed for power, not diagnostics.",
        ],
        advance_facts=[
            "At least 99% single-point fault coverage of the core at no more than 15% area overhead, compared with 40-100% for full lockstep.",
            "A method to protect shared bus and memory interfaces in a partially duplicated design.",
            "Low-power operation compatible with Lumarch's MCU platform.",
        ],
        uncertainties=[
            ("Whether duplicating only the pipeline datapath, with delayed-clock comparison, would achieve 99% coverage.", "Coverage depends on the fault propagation through shared control logic, which can only be established by large fault-injection campaigns."),
            ("How to protect shared bus interfaces without duplicating them.", "No published method gave quantified coverage for partially shared bus logic."),
            ("Whether common-cause faults (clock or supply glitches) would defeat the delayed-clock comparison.", "The delay needed to detect common-cause faults in this process was unknown."),
        ],
        work_chronology=[
            ("September 2016", "Architecture study comparing full lockstep, partial datapath duplication and software self-test.", "Partial duplication selected with an estimated 13% overhead."),
            ("November 2016", "Built a gate-level fault-injection environment on an emulation platform.", "Capable of 100,000 injected faults per day."),
            ("February 2017", "First campaign: 2.1 million stuck-at and transient faults.", "97.4% single-point fault coverage at 14% overhead; undetected faults concentrated in the bus interface (61%)."),
            ("April 2017", "Common-cause fault experiments using a supply glitch model.", "A two-cycle delay detected all simulated common-cause glitches."),
            ("June 2017", "Designed parity and end-to-end protection for the bus interface.", "Predicted coverage 99%+, to be verified in FY2018."),
        ],
        outcome_and_boundary=[
            "Coverage of 97.4% achieved at 14% overhead; the 99% target not yet met.",
            "Bus-interface protection to be verified by fault injection in FY2018.",
            "Safety-case documentation and certification work are not R&D and will be excluded.",
        ],
    )

def _kws():
    return dict(
        field="Computer science and electronic engineering: machine learning on embedded hardware - quantised deep neural networks for keyword spotting on microcontrollers",
        dates="Started October 2016 (FY2017, first year). Model development and MCU implementation through June 2017. Continues in FY2018.",
        people=[P["castellane"], P["ashdown"]],
        baseline_facts=[
            "Published keyword-spotting systems in 2015-2016 used DNNs or small CNNs with roughly 200,000 to 1 million parameters running in floating point on application processors or DSPs.",
            "Published work on fixed-point and 8-bit quantisation showed small accuracy losses for image networks, but little was published on microcontroller-class deployment for audio.",
            "Microcontrollers in 2016 had 32-256 KB of SRAM and no vector or neural acceleration; inference libraries for MCUs were immature.",
            "Lumarch's WREN-1 platform ran at 12.9 uA/MHz but at clock speeds of tens of MHz.",
            "Lumarch's FY2016 analogue voice-activity work had reached 14 uW for detection but could not recognise words.",
        ],
        advance_facts=[
            "Recognition of 10-12 keywords at 90% or better accuracy within 64 KB of SRAM on a WREN-class MCU.",
            "Total power about 1 mW, an order of magnitude below published application-processor implementations.",
            "Determine what hardware support would be needed to go further, informing Lumarch's machine-learning hardware direction.",
        ],
        uncertainties=[
            ("Whether a network small enough for 64 KB could reach 90% accuracy on 10+ keywords.", "Published small networks used several hundred KB; the accuracy at much smaller sizes was unknown."),
            ("Whether 8-bit fixed-point quantisation would hold accuracy for audio features.", "Quantisation behaviour for audio networks at this size had not been studied."),
            ("Whether inference could meet 1 mW at real-time frame rates on a scalar MCU core.", "The compute efficiency of MCU kernels for these layers was not established."),
        ],
        work_chronology=[
            ("November 2016", "Trained fully connected and small convolutional networks on a public speech-commands-style dataset plus 20 hours of Lumarch recordings.", "A 70K-parameter CNN reached 90.5% in floating point."),
            ("January 2017", "Quantised to 8-bit fixed point with per-layer scaling.", "Accuracy fell to 88.1%."),
            ("March 2017", "Wrote optimised fixed-point kernels for the WREN-1 core.", "Real-time inference at 40 MHz."),
            ("May 2017", "Measured power on WREN-1 hardware.", "2.6 mW total; matrix-multiply loops 72% of cycles."),
            ("June 2017", "Analysis of options: network restructuring, instruction extensions and dedicated hardware.", "Restructuring estimated to halve compute; hardware options deferred to an architecture decision."),
        ],
        outcome_and_boundary=[
            "Accuracy 88% and power 2.6 mW, both short of targets at year end.",
            "Layer restructuring and kernel work continue in FY2018.",
            "Customer demonstrations were not R&D and are excluded.",
        ],
    )

AIF = {
    "LUM-2016-002": _wren2(), "LUM-2016-004": _mw2(), "LUM-2016-001": _wren1(), "LUM-2017-001": _b1(),
    "LUM-2017-002": _mw3(), "LUM-2016-003": _mw1(), "LUM-2016-005": _ember(), "LUM-2017-006": _nbiot(),
    "LUM-2017-011": _lock(), "LUM-2017-004": _kws(),
}

_EXTRA = {
"LUM-2016-011": " The converter is now used in all WREN-based products, and its delay-compensation technique was documented for the power team.",
"LUM-2017-003": " The software scheme ran on 40 test boards driven by recorded thermoelectric and indoor-photovoltaic power traces.",
"LUM-2016-007": " Linearity was within 0.8 LSB integral non-linearity across 40 parts from two lots, confirming that the near-minimum unit capacitors were adequate.",
"LUM-2016-006": " Measurements covered 60 parts across -40 to 85 C, and the domain retained state correctly through 100,000 main-core power cycles.",
"LUM-2017-005": " Tests used 30 hours of recorded indoor and outdoor scenes, including slow lighting changes and moving shadows. The main uncertainty was suppressing false triggers from global illumination changes, which was solved by normalising the sparse samples against a running mean. Integration into customer cameras was excluded.",
"LUM-2017-013": " The calibration runs at power-up in under 2 ms. The main uncertainty was detector accuracy at low signal levels, solved with a chopped detector. Removing the RF trim step shortens production test, although production test work itself was not claimed.",
"LUM-2016-017": " Phase noise after narrowing the bandwidth was -112 dBc/Hz at 1 MHz offset, inside the BLE budget. The main uncertainty, spur levels during the wide-bandwidth phase, was resolved by the gain calibration.",
"LUM-2016-008": " The remaining error came from supply sensitivity at the lowest supply voltage. The results were documented in the analogue IP library for future sub-GHz radios.",
"LUM-2017-007": " The capture front end drew 9 mA for 4 ms per fix, so energy per fix was much lower than a full receiver. Urban accuracy was limited by multipath in such short captures.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

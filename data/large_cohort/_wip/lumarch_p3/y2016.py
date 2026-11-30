from ppl import P

CONTEXT = (
    "Lumarch Semiconductor Ltd is a fabless chip designer headquartered in Bristol, with a second design centre in "
    "Edinburgh. It is the UK operating and IP-owning subsidiary of Lumarch Group plc, listed in London since 2011. In "
    "FY2016 (1 July 2015 to 30 June 2016) it employed about 2,450 people, about 1,520 of them in R&D, and sold "
    "ultra-low-power microcontrollers, Bluetooth Low Energy radios and sensor interfaces into smart meters, white goods "
    "and fitness wearables. Trading was strong. The CEO, co-founder Dr Malcolm Ferrier, promised investors 'a decade of "
    "battery life', and the CTO, Prof. Graham Ashdown, ran R&D through a gate process (G0 idea to G3 silicon-proven, "
    "G4 product transfer). R&D focused on three programmes: WREN (near-threshold MCU platforms at 40nm ULP and 22nm "
    "FD-SOI), MERLINWAVE (low-power radios) and EMBERLIGHT (energy harvesting), plus many analogue building blocks. "
    "Wafers come from foundries; R&D costs are mainly engineering staff, test-chip wafers and EDA licences. The claim "
    "is a large-company RDEC claim prepared by the R&D Tax Manager, Imran Sadiq, under the Head of Tax, Gwen Harcourt, "
    "with Thornleigh Tax LLP (partner Dr Lucy Hennessy) writing the technical narrative. Staff costs are apportioned "
    "from an annual manager allocation survey reconciled to payroll. Lumarch is a low-risk Large Business and "
    "discusses the claim with its Customer Compliance Manager each autumn. The internal rule is that R&D ends at G3."
)

ERA = ("FY2016 (2015-16): use terms of the time: near-threshold/sub-threshold operation, 40nm ULP, 22nm FD-SOI, "
       "Bluetooth Low Energy 4.2, 802.15.4/Thread, Internet of Things, energy harvesting, ISSCC/VLSI Symposium test chips. "
       "Avoid anachronisms: no BLE 5 (December 2016), no RISC-V products, no neural processing units, no edge AI, no "
       "chiplets/UCIe, no transformers, no 'AI-powered'.")

OV = {
"LUM-2016-001": "WREN-1 is the first silicon embodiment of Lumarch's near-threshold microcontroller platform at 40nm ULP. It began in FY2015 with the aim of running a 32-bit MCU core, its SRAM and the always-on logic at 0.5-0.6 V, reaching 12 uA/MHz active current against about 30 uA/MHz in the best published MCUs at 0.9 V. Timing variation is handled with in-situ error detection rather than worst-case margins. The first test chip, taped out in September 2015, worked at logic level but its 6T SRAM failed reads below 0.62 V. This year the team characterised the failures across 120 dies and three temperatures, designed an 8T retention array and replica-path timing, and taped out a second test chip in May 2016. It is the largest project in the FY2016 claim.",
"LUM-2016-003": "MERLINWAVE-1 is a 2.4 GHz Bluetooth Low Energy 4.2 transceiver designed to receive at 2.9 mA from a 3 V coin cell with -96 dBm sensitivity; published BLE radios drew 4.5-6 mA. It uses a mixer-first receiver with a passive front end and no LNA, and shares the die with Lumarch's integrated DC-DC converter. Work started in FY2015. In FY2016 the first silicon showed 6-9 dB desensitisation on some channels, traced to harmonics of the DC-DC switching clock coupling into the receiver. The team built a coupling model, trialled spread-spectrum and channel-dependent DC-DC clocking, and prepared a revised front end for a second tape-out in June 2016. The project continues into FY2017.",
"LUM-2016-002": "WREN-2 carries the WREN near-threshold approach onto a 22nm FD-SOI process, where the buried oxide allows the transistor body to be biased to trade speed against leakage. Published adaptive back-bias schemes relied on off-chip charge pumps and slow loops that could not follow temperature transients. WREN-2 seeks on-chip closed-loop generation of forward and reverse back-bias that halves sleep leakage and recovers 30% of logic speed at 0.5 V. FY2016 was the first year: the team modelled the body-bias response from the foundry's early PDK, designed negative-voltage charge pumps and process monitors, and built an FPGA-plus-discrete emulation of the control loop. The first FD-SOI test chip tape-out was scheduled for August 2016.",
"LUM-2016-005": "This EMBERLIGHT project is developing a fully integrated boost converter able to start from cold on the very low voltages produced by small thermoelectric generators, targeting 150 mV without a mechanical switch or external transformer. Published integrated converters needed 250 mV or more, which rules out body-heat harvesting from wearables. FY2016 was the first year. The team evaluated three start-up concepts (ring oscillator on low-threshold devices, a charge-pump bootstrap and a transformer-less LC oscillator) in simulation, then taped out a test chip with the ring-oscillator starter on a shared MPW run in March 2016. Measured cold start was 260 mV, well short of target, which shaped the FY2017 work.",
"LUM-2016-004": "MERLINWAVE-2 asks whether one radio can keep a Bluetooth Low Energy connection and an IEEE 802.15.4 (Thread) mesh link alive at the same time without dropping packets. Published multiprotocol radios time-slice with switching periods of 20 ms or more, which breaks BLE connection intervals and mesh timing. The target is switching within 1 ms and under 1% packet loss. FY2016 was the first year: the team built a system-level simulation of both protocols' timing, defined a dual-correlator baseband that listens for both preambles, and identified synthesiser settling as the likely limiting factor, which led to the separate fast-lock PLL project. FPGA prototyping is planned for FY2017.",
"LUM-2016-011": "This project developed an integrated buck DC-DC converter for Lumarch MCUs that keeps high efficiency at the very light loads seen in sleep and sensor-hub modes. Published pulse-frequency-modulated converters reach 90% at milliamp loads but fall to about 70% at 10 uA, where quiescent current dominates. The target was 90% at 10 uA. In FY2016 the team analysed loss mechanisms, designed an adaptive on-time controller with a nanoamp-biased comparator, and taped out a test chip in January 2016. Silicon reached 84% at 10 uA, with comparator delay causing inductor current overshoot. A revised comparator was designed in spring 2016 and the project continues into FY2017.",
"LUM-2016-007": "This project designs a 12-bit, 100 kS/s successive-approximation ADC drawing under 1 uW for sensor interfaces on Lumarch's 40nm ULP MCUs. Published SAR ADCs on comparable processes reached the target resolution only at several microwatts or used finer processes. The design uses a split-capacitor DAC with unit capacitors near the process minimum and asynchronous internal timing. FY2016 was the first year: the architecture was fixed, the first test chip was taped out in November 2015, and measurement showed 10.4 effective bits at 0.8 uW, limited by comparator metastability at mid-scale codes. A redesigned comparator with metastability detection went into a second test chip in May 2016.",
"LUM-2016-017": "This project develops a fractional-N phase-locked loop for Lumarch's 2.4 GHz radios that can lock to a new channel within 15 us, compared with about 60 us for published low-power BLE synthesisers. Fast lock is the enabling technology for the MERLINWAVE-2 concurrent multiprotocol radio. In FY2016 the team analysed loop dynamics, studied gear-shifted bandwidth and two-point modulation, and simulated a design that met 15 us at the cost of higher reference spurs. A test chip was taped out in April 2016 on a shared run; measurement begins in FY2017. The main open question is keeping spurs and phase noise within BLE limits while the loop bandwidth is switched.",
"LUM-2016-008": "This project investigates an on-chip RC oscillator accurate enough to replace the 32 MHz crystal used for BLE timing, saving a component and board area. Published RC references hold about +/-1% over temperature, while BLE needs about +/-50 ppm for the radio and +/-0.25% for some timing functions. The design uses a temperature-compensated resistor pair and a chopped comparator. In FY2016 the first test chip reached +/-0.6% over -40 to 85 C; the team identified resistor non-linearity as the residual error and trialled a second-order correction. The project continues into FY2017, when a decision on using it for BLE timing is due.",
"LUM-2016-006": "This WREN project develops an autonomous always-on power domain that samples sensors and runs simple threshold and pattern logic while the main core sleeps, so that wearables can count steps or detect events without waking the CPU. The target is 1.5 uA total for the domain including its clock and retention state. The technical problems are retention flip-flop leakage at near-threshold voltage and clock-gating overhead. In FY2016 the team designed the domain, built a power model that predicted 1.3 uA, and measured 2.4 uA on the first test chip, with leakage in the retention flops three times the library model. A revised retention flop was designed in spring 2016.",
"LUM-2016-014": "This short project explored hardware-anchored secure boot and power-fail-safe encrypted firmware updates for IoT microcontrollers within an 8 KB boot ROM budget. Published secure boot schemes for small MCUs either relied on large ROMs or left update images exposed during power loss. The team prototyped a compact verification routine and a two-slot update scheme with an authenticated swap state. Only the investigation of ROM-size and power-fail behaviour was treated as R&D; integration into product SDKs was excluded. The findings fed directly into the decision to create the BASTION hardware security programme in FY2017. The project completed within FY2016.",
"LUM-2016-009": "This WREN project investigated how to cut the read energy of the 40nm ULP embedded flash when the MCU core runs at near-threshold voltage, since flash reads had become the largest active-power contributor once the core was optimised. The target was a 40% reduction. The team trialled a low-swing sense amplifier, a line-buffer prefetch that avoided repeated reads in loops, and wordline voltage changes allowed within the foundry's reliability limits. Measurements on a test macro showed a 33% reduction, short of target, with the sense amplifier's offset limiting further swing reduction. The work closed in April 2016 with the results codified for WREN products.",
"LUM-2016-015": "This project investigated a fixed-point hardware engine to run 9-axis orientation fusion (accelerometer, gyroscope and magnetometer) for wearables at under 50 uW, so the main CPU could stay asleep. Published software fusion on MCUs consumed several hundred microwatts. The team explored reduced-precision quaternion arithmetic and a CORDIC-based datapath and measured drift against a reference motion rig. The engine reached 62 uW with acceptable drift, missing the power target because the gyroscope sampling rate could not be reduced without accuracy loss. The project closed in FY2016 and its datapath learning passed to the WREN always-on domain team.",
"LUM-2016-010": "This project developed a capacitive touch and proximity front end for white-goods control panels that rejects false touches from water films and splashes. Published approaches relied on an additional driven shield electrode, which adds cost and board layout constraints. Lumarch's design measured self- and mutual-capacitance simultaneously and used their ratio to distinguish a finger from a conductive film. The team built test panels with controlled water films and characterised false-touch rates. The final design achieved no false touches under the appliance-industry spray test without a shield electrode. The project completed in FY2016.",
"LUM-2016-021": "This project designed a 24-bit sigma-delta metrology front end for smart electricity meters meeting class 0.2 accuracy at about half the power of existing parts. The challenge was holding gain stability and low-frequency noise over temperature at reduced bias currents. The team used chopper stabilisation and a revised reference buffer and characterised test chips over -40 to 85 C. The design met class 0.2 accuracy with 48% lower power than the previous Lumarch metrology part. The project completed in FY2016 and the design was transferred to product engineering.",
"LUM-2016-013": "This MERLINWAVE project investigated a duty-cycled routing scheme for 802.15.4 Thread mesh networks to reduce the power drawn by always-listening router nodes. The research element was a time-synchronisation algorithm letting routers sleep between agreed listening windows without breaking route discovery. The team simulated networks of up to 200 nodes and tested on a 40-node lab network, reducing router listening time by 70% with a small increase in latency. Only the synchronisation algorithm work was treated as R&D; integrating it into the protocol stack was excluded. The project completed in FY2016.",
"LUM-2016-023": "This project investigated an analogue front end that extracts band-pass energy features from a microphone signal to detect voice activity and wake a voice-capable MCU, at under 10 uW. Published digital voice-activity detectors required continuous ADC sampling and drew tens of microwatts. The team designed a bank of switched-capacitor filters and a simple analogue decision stage and tested against recorded speech in noise. The front end reached 14 uW with acceptable false-wake rates, missing the power target. The project closed in FY2016, and its feature-extraction approach was reused later in keyword-spotting research.",
"LUM-2016-018": "This project investigated a folded antenna integrated in a 4 x 4 mm package for BLE modules, aiming to remove the external antenna and matching network. The uncertainty was achieving useful radiation efficiency in such a small volume close to the die and lead frame. The team simulated several folded geometries and built package prototypes for chamber measurement. The best design reached a gain of -3 dBi, sufficient for short-range wearables. The project completed in FY2016.",
"LUM-2016-019": "This project built an internal tool to predict near-threshold power consumption from RTL simulation activity, before synthesis and layout, within 15% of silicon measurements. Standard RTL power estimators assume nominal voltage and are poorly calibrated at near-threshold, where leakage and variation dominate. The team built a characterisation-driven model and compared predictions against WREN-1 silicon. Accuracy reached 18%, slightly short of target, but enough to guide architectural decisions. The project completed in FY2016.",
"LUM-2016-012": "This project investigated a bipolar-transistor-based on-chip temperature sensor accurate to +/-1 C without per-device trimming, to remove test time from production. Published untrimmed sensors were accurate to about +/-2 C. The team used dynamic element matching and a curvature correction and characterised 300 devices across three wafer lots. Accuracy reached +/-1.4 C untrimmed, short of target, and the project closed in FY2016 with a decision to keep a single-point trim.",
}

def _wren1():
    return dict(
        field="Electronic engineering: low-power VLSI design - near-threshold digital logic and SRAM for microcontrollers at 40nm ULP CMOS",
        dates="Project started April 2015 (FY2015). FY2016 phase: July 2015 to June 2016, covering first test-chip characterisation and second test-chip design and tape-out (May 2016). Expected end on second-silicon validation in FY2017.",
        people=[P["castellane"], P["ashdown"], P["rees"]],
        baseline_facts=[
            "In mid-2015 the lowest-power published 32-bit MCUs ran at about 30 uA/MHz active current at 0.9-1.2 V supply, with logic designed for worst-case process and temperature corners.",
            "Near-threshold operation (0.4-0.6 V) had been demonstrated in academic test chips presented at ISSCC and the VLSI Symposium between 2010 and 2015, showing 3-5x energy gains, but only on small cores without full SRAM and peripherals, and usually at room temperature.",
            "Standard 6T SRAM bit cells in 40nm ULP fail to read reliably below about 0.7 V because of threshold-voltage variation; published low-voltage bit cells (8T, 10T) carry area penalties of 30-60% and had not been characterised across -40 to 85 C in a product context.",
            "Razor-style in-situ timing error detection had been published for high-performance processors but not applied to a microcontroller with real-time interrupt guarantees.",
            "Lumarch's own WREN-1 first test chip (taped out September 2015, measured October-December 2015) ran the core correctly down to 0.52 V but showed SRAM read failures below 0.62 V on 38% of 120 dies at -40 C.",
            "At 0.65 V the first test chip achieved 17.8 uA/MHz, already better than published MCUs but short of the 12 uA/MHz target, because the SRAM forced a higher supply than the logic needed.",
        ],
        advance_facts=[
            "A complete 32-bit MCU platform (core, 128 KB SRAM, always-on logic and interrupts) operating at 0.5-0.6 V across -40 to 85 C, which no published product or test chip had shown.",
            "Active current of 12 uA/MHz, an improvement of about 2.5x on the best published MCUs, without losing real-time interrupt latency guarantees.",
            "An SRAM organisation that reads reliably at 0.55 V with under 20% area penalty over the 6T baseline.",
            "In-situ timing error detection and recovery that keeps worst-case interrupt latency deterministic, extending a technique published only for high-performance pipelines.",
        ],
        uncertainties=[
            ("Whether an 8T bit cell with a decoupled read port could read reliably at 0.55 V across -40 to 85 C in this process, given that variation statistics at that voltage were not in the foundry models.", "The foundry PDK statistical models were characterised only down to 0.8 V; extrapolation was known to be unreliable and the failure mechanism seen on the first chip (bit-line leakage at cold) was not described in published work for this process."),
            ("Whether replica-path timing could track the true critical paths closely enough near threshold, where path delays become highly non-linear in voltage and temperature.", "Published replica-path schemes were validated at nominal voltage; near threshold, delay sensitivity to local variation rises by an order of magnitude and the correlation between replica and real paths had not been measured."),
            ("Whether in-situ error detection and instruction replay could be made compatible with deterministic interrupt latency.", "Replay adds variable delay; no published design reconciled timing speculation with hard real-time constraints, and the interaction with interrupt nesting could only be determined by design and test."),
            ("Whether total active current of 12 uA/MHz was achievable once clock tree, SRAM and always-on logic overheads were included.", "Published near-threshold results excluded memories and clock distribution; system-level energy could not be deduced from component figures."),
        ],
        work_chronology=[
            ("October 2015", "Characterised the first WREN-1 test chip on 120 dies across -40, 25 and 85 C using an automated shmoo rig.", "Logic functional to 0.52 V; SRAM read failures below 0.62 V on 38% of dies at -40 C; 17.8 uA/MHz at 0.65 V."),
            ("December 2015", "Failure analysis of the SRAM using bit-line voltage probes and test-mode margin sweeps.", "Root cause identified as cold-temperature bit-line leakage from unselected cells overwhelming read current near threshold; not predicted by foundry models."),
            ("January 2016", "Evaluated three alternatives in simulation calibrated to the measured data: 8T decoupled-read cell, 6T with negative bit-line assist, and hierarchical short bit lines.", "8T with 64-cell bit-line segments predicted 0.53 V read margin at -40 C with 18% area penalty; negative bit-line assist rejected because of charge-pump power."),
            ("February 2016", "Designed replica-path timing monitors (12 replicas placed near critical paths) and an error-detecting latch for the 40 most critical paths.", "Simulation showed replica tracking within 6% across corners at 0.55 V, against an 8% budget."),
            ("March 2016", "Developed an instruction replay mechanism bounded to two cycles so interrupt latency stays deterministic.", "Worst-case interrupt latency held at 14 cycles in formal timing analysis; one corner case with nested interrupts required an additional stall, accepted."),
            ("April 2016", "Full-platform power model rebuilt using first-silicon measurements.", "Predicted 12.6 uA/MHz at 0.55 V, slightly above target, with clock tree identified as 22% of active power."),
            ("May 2016", "Second WREN-1 test chip taped out with the 8T segmented SRAM, replica timing and a re-balanced clock tree.", "Tape-out completed on schedule; silicon due September 2016."),
        ],
        outcome_and_boundary=[
            "By June 2016 the SRAM failure mechanism was understood and a candidate solution designed, but not yet proven on silicon; the main uncertainty therefore remained open at year end.",
            "Second-silicon characterisation in FY2017 will determine whether 0.55 V operation and about 12 uA/MHz are achieved across temperature.",
            "Work on the commercial WR40 product (package selection, pin-out, datasheet, production test programme) ran in parallel and was excluded from the claim.",
            "R&D for this project will end at gate G3, when second silicon demonstrates all functional targets.",
        ],
    )

def _mw1():
    return dict(
        field="Electronic engineering: RF CMOS integrated circuit design - low-power 2.4 GHz Bluetooth Low Energy receiver and transmitter",
        dates="Project started January 2015 (FY2015). FY2016 phase: July 2015 to June 2016, covering first-silicon characterisation, coupling analysis and second tape-out (June 2016). Expected to conclude in FY2017.",
        people=[P["grabowski"], P["rees"], P["ashdown"]],
        baseline_facts=[
            "In 2015 published BLE 4.x transceivers in 40-65nm CMOS drew 4.5-6 mA in receive and 5-8 mA when transmitting at 0 dBm from a 3 V coin cell via an integrated DC-DC converter.",
            "Mixer-first receivers without an LNA had been shown in academic work (2013-2015) to give good linearity and lower power, but with noise figures of 7-9 dB, and had not been demonstrated with an aggressive on-chip switching converter on the same die.",
            "Integrating a switching DC-DC converter on the radio die was known to create spurs, but published designs mitigated them with large off-chip filtering or by placing the converter on a separate die.",
            "BLE requires -70 dBm sensitivity, but customer coin-cell products were seeking about -96 dBm to extend range at low transmit power.",
            "Lumarch's first MERLINWAVE-1 silicon (measured September-October 2015) met 2.9 mA receive current but showed 6-9 dB sensitivity loss on 11 of 40 BLE channels when the DC-DC converter was running.",
            "With the converter disabled (bench supply) sensitivity was -96.8 dBm, confirming that the receiver core met target and that the problem was coupling.",
        ],
        advance_facts=[
            "A BLE 4.2 receiver drawing 2.9 mA from a 3 V coin cell, about 35-50% below published radios, with -96 dBm sensitivity on all 40 channels.",
            "Coexistence of a mixer-first receiver and a fully integrated switching DC-DC converter on one die without external filtering, which had not been demonstrated.",
            "A coupling model predicting DC-DC spur impact on each channel accurately enough to guide floorplan and clock planning at design time.",
        ],
        uncertainties=[
            ("Which coupling path (substrate, supply, bond wire or package) carried the DC-DC harmonics into the receiver, and in what proportion.", "The paths interact and could not be separated by simulation alone; published models assumed substrate coupling dominated, but initial measurements did not fit that assumption."),
            ("Whether changing the DC-DC clock frequency per channel could keep all harmonics outside the receive band without increasing converter losses.", "The BLE channel plan and the converter's efficient frequency range overlap; whether a valid frequency set existed for all 40 channels could only be determined by analysis and test."),
            ("Whether the passive mixer-first front end could keep its noise figure under 6 dB after the changes needed to reject coupled spurs.", "Adding filtering or isolation at the front end adds loss; the trade-off between spur rejection and noise had not been characterised for this architecture."),
        ],
        work_chronology=[
            ("September 2015", "Characterised first silicon on 60 parts across all 40 channels with the DC-DC converter on and off.", "Receive current 2.9 mA; sensitivity -96.8 dBm with bench supply; 6-9 dB loss on 11 channels with converter running."),
            ("November 2015", "Coupling experiments: modified bond options, separate supply pins on a test board and substrate probe structures.", "About 70% of spur energy traced to the shared ground bond wires and package; substrate coupling smaller than assumed."),
            ("January 2016", "Built a combined package and die coupling model calibrated to the measurements.", "Model predicted affected channels within 1 dB for 37 of 40 channels."),
            ("February 2016", "Trialled spread-spectrum DC-DC clocking on the test board using an external clock.", "Spread-spectrum reduced peak spurs by 7 dB but raised the noise floor across neighbouring channels, giving a net 2 dB loss; rejected."),
            ("March 2016", "Developed a channel-dependent DC-DC clock plan (three switching frequencies selected per channel) and tested with external clocking.", "Worst-case sensitivity improved to -95.1 dBm with under 1% converter efficiency loss."),
            ("May 2016", "Redesigned the front end without an LNA, with a separate ground return and revised mixer switch sizing.", "Simulated noise figure 5.6 dB with improved spur isolation of 12 dB."),
            ("June 2016", "Second MERLINWAVE-1 test chip taped out.", "Tape-out completed; silicon due October 2016."),
        ],
        outcome_and_boundary=[
            "The coupling mechanism was identified and a solution designed by year end; whether it achieves -96 dBm on all channels will be determined on second silicon in FY2017.",
            "The channel-dependent DC-DC clocking approach was proven on the bench with external clocks but not yet integrated on chip.",
            "Bluetooth qualification testing and production test development were not part of the R&D and are excluded.",
            "R&D will end when second silicon meets the sensitivity and current targets across all channels.",
        ],
    )

def _wren2():
    return dict(
        field="Electronic engineering: low-power VLSI design - adaptive body biasing and on-chip bias generation in 22nm FD-SOI CMOS",
        dates="Project started July 2015 (FY2016, first year). FY2016 covered modelling, architecture and circuit design; first FD-SOI test-chip tape-out planned for August 2016.",
        people=[P["castellane"], P["pryce"], P["rees"]],
        baseline_facts=[
            "Fully depleted silicon-on-insulator (FD-SOI) at 28nm and 22nm allows body (back-gate) bias over a wider range than bulk CMOS, shifting threshold voltage by about 80-85 mV per volt of bias.",
            "Published FD-SOI demonstrations up to 2015 applied back-bias from off-chip supplies or from simple on-chip charge pumps set at fixed values; closed-loop adaptive back-bias had been shown only in high-performance processors with large area budgets.",
            "Published adaptive schemes reacted on millisecond timescales and did not track temperature transients faster than about 0.5 C/s, which is insufficient for wearables taken from a pocket into cold air.",
            "The foundry's early 22nm FD-SOI PDK (version 0.5, 2015) gave back-bias models characterised only at nominal supply, not at 0.5 V operation.",
            "Lumarch's WREN-1 work at 40nm ULP had shown near-threshold logic at 0.52 V but with leakage of about 1 uA per 64 KB SRAM at 25 C, which limits sleep current.",
        ],
        advance_facts=[
            "An on-chip closed-loop back-bias generator producing both forward and reverse bias (about -2 V to +1 V) from a single 0.5-1.8 V supply, with no external components.",
            "A control loop that tracks process, supply and temperature changes of at least 2 C/s while keeping logic within timing.",
            "Sleep leakage reduced by 50% and logic speed at 0.5 V increased by 30% relative to zero-bias operation.",
            "Charge-pump power overhead under 5% of the leakage saved, so the technique produces a net energy gain in sleep.",
        ],
        uncertainties=[
            ("Whether negative-voltage charge pumps could be built in this process at the required efficiency without forward-biasing junctions or violating oxide reliability limits.", "Negative on-chip voltages in FD-SOI interact with the buried oxide and well structures in ways that the early PDK did not model; published pumps used different processes."),
            ("Whether a loop sensing process and temperature through on-chip monitors could be stable and fast enough to track rapid temperature changes.", "The body network has large capacitance and the threshold response is non-linear in bias and temperature; loop stability could not be deduced from published designs with fixed or slow bias."),
            ("Whether body-bias behaviour at 0.5 V would follow the nominal-voltage models enough to make the speed and leakage targets achievable.", "No published or foundry data existed for back-bias sensitivity at near-threshold supply in this process."),
        ],
        work_chronology=[
            ("July-August 2015", "Measured foundry test structures at 0.5 V under applied back-bias using a probe station to build Lumarch's own near-threshold body-bias model.", "Threshold sensitivity measured at 72 mV/V at 0.5 V, 15% below the PDK value; model created for design use."),
            ("October 2015", "Architecture study comparing fixed-step bias, open-loop temperature-compensated bias and closed-loop monitor-based bias.", "Closed-loop selected: predicted 48% leakage saving and 31% speed gain versus 30% and 18% for open-loop."),
            ("December 2015", "Designed a negative-voltage charge pump and a positive pump with a shared clock.", "Simulated efficiency 38% at the required current; reliability rule check passed after adding a cascode stage."),
            ("February 2016", "Built an FPGA-plus-discrete emulation of the control loop driving a body-bias network model.", "Loop stable for temperature steps up to 1.5 C/s; oscillated above 1.8 C/s in emulation."),
            ("April 2016", "Added a process monitor (ring oscillators of two device types) and retuned loop gain.", "Emulated stability extended to 2.2 C/s, but with 12 mV ripple on bias."),
            ("June 2016", "Completed test-chip design: core logic, SRAM, monitors, pumps and test modes.", "Design frozen for August 2016 tape-out."),
        ],
        outcome_and_boundary=[
            "By year end the architecture and circuits were defined and emulated, but nothing was yet proven on FD-SOI silicon.",
            "The control-loop stability at fast temperature changes remains the main open uncertainty for FY2017.",
            "Commercial definition of the WF22 product family was not R&D and is excluded.",
        ],
    )

def _ember():
    return dict(
        field="Electronic engineering: power electronics - integrated cold-start DC-DC conversion from ultra-low-voltage thermoelectric energy harvesters",
        dates="Project started July 2015 (FY2016, first year). FY2016 covered concept evaluation and a first test chip (taped out March 2016, measured May-June 2016). Continues in FY2017.",
        people=[P["pryce"], P["rees"]],
        baseline_facts=[
            "Thermoelectric generators on the skin or on warm pipes produce 50-300 mV at microwatt power levels.",
            "Published fully integrated boost converters (2010-2015) needed 250-400 mV to start from cold; lower start-up voltages relied on a mechanical (MEMS) switch, an external transformer or a pre-charged battery.",
            "Commercial harvester PMICs started at about 330 mV without external components, or about 20 mV with an external 1:100 transformer, which is too large for wearables.",
            "The best published integrated converters achieved 50-60% efficiency at 10 uW input once running.",
            "Lumarch had no prior cold-start design; its existing PMIC blocks started from 1.8 V or higher.",
        ],
        advance_facts=[
            "Fully integrated cold start from 150 mV with no external transformer, mechanical switch or stored energy.",
            "Steady-state conversion efficiency above 65% at 10 uW input.",
            "A start-up circuit compatible with standard 40nm ULP devices without special process options.",
        ],
        uncertainties=[
            ("Whether any start-up oscillator built from standard devices could oscillate and pump charge at 150 mV.", "At 150 mV even low-threshold devices operate deep in sub-threshold; published analysis suggested a practical limit around 200-250 mV, and whether this could be beaten was unknown."),
            ("Which start-up concept (ring oscillator, charge-pump bootstrap or LC oscillator) gives the lowest start voltage within the area budget.", "Each has different sensitivities to device leakage and process variation that could only be compared in calibrated simulation and on silicon."),
            ("Whether the start-up circuit could hand over to the efficient main converter without the output collapsing.", "During hand-over the stored energy is tiny; the transition dynamics had not been described for converters starting below 250 mV."),
        ],
        work_chronology=[
            ("August 2015", "Literature and patent review of cold-start techniques and measurement of low-threshold device characteristics at 100-300 mV.", "Low-threshold devices showed usable gain down to about 120 mV at 25 C; at -10 C this rose to 160 mV."),
            ("October 2015", "Simulated three start-up concepts with models calibrated to the device measurements.", "Ring oscillator predicted 190 mV start; charge-pump bootstrap 230 mV; LC oscillator 140 mV but needing an on-chip inductor too large for the budget."),
            ("December 2015", "Optimised the ring oscillator with stacked low-threshold devices and body bias.", "Simulated start-up 175 mV at 25 C."),
            ("March 2016", "Test chip with the ring-oscillator starter and a 10 uW boost converter taped out on a shared MPW run.", "Taped out on schedule."),
            ("May-June 2016", "Measured 25 test-chip samples with a thermoelectric emulator.", "Cold start at 260 mV median (range 240-290 mV), well above the 175 mV simulation; steady-state efficiency 39% at 10 uW."),
        ],
        outcome_and_boundary=[
            "The target was not achieved in FY2016; silicon showed 260 mV cold start against a 150 mV target.",
            "The gap between simulation and silicon pointed to leakage in the charge-storage capacitor, which becomes the main question for FY2017, together with low efficiency.",
            "No product work took place; the project continues as R&D.",
        ],
    )

def _mw2():
    return dict(
        field="Electronic engineering and wireless communications: concurrent multiprotocol 2.4 GHz radio baseband and timing (Bluetooth Low Energy and IEEE 802.15.4)",
        dates="Project started September 2015 (FY2016, first year). FY2016 covered system simulation and baseband architecture. FPGA prototyping planned for FY2017.",
        people=[P["grabowski"], P["ashdown"]],
        baseline_facts=[
            "Smart-home devices increasingly needed both a BLE link (to a phone) and an 802.15.4 mesh link (Thread or Zigbee) at the same time.",
            "Published and commercial multiprotocol radios time-sliced the radio between protocols with switching periods of 20 ms or more, determined by synthesiser settling and baseband reconfiguration.",
            "At 20 ms switching, BLE connections with 7.5-30 ms intervals lose connection events, and published coexistence studies reported 10-30% packet loss on the mesh side.",
            "Both protocols use 2.4 GHz but different modulation (GFSK at 1 Mb/s for BLE, O-QPSK at 250 kb/s for 802.15.4), so a single receiver cannot listen for both preambles with existing basebands.",
            "Lumarch's existing single-protocol radios had a synthesiser settling time of about 60 us and a baseband reconfiguration time of 2 ms.",
        ],
        advance_facts=[
            "Concurrent BLE and 802.15.4 operation with radio switching in 1 ms or less and under 1% packet loss on both links.",
            "A dual-correlator baseband that can detect either protocol's preamble while listening on one channel.",
            "Achieving this on a single low-power radio without a second receiver chain.",
        ],
        uncertainties=[
            ("Whether a single baseband could detect both GFSK and O-QPSK preambles in parallel without unacceptable sensitivity loss or false detections.", "The two preambles have different symbol rates and correlation properties; no published design combined their detection on one receive chain."),
            ("Whether the timing of both protocols could be scheduled so that switching at 1 ms or less keeps both links within specification under realistic traffic.", "Protocol timing interactions depend on traffic patterns and could only be determined by system simulation and test."),
            ("Which part of the radio limits switching time once the baseband is redesigned.", "Synthesiser settling, AGC and calibration times interact; the limiting factor could not be assumed."),
        ],
        work_chronology=[
            ("October 2015", "Built a system-level simulation of BLE connections and an 802.15.4 mesh sharing one radio under traffic models from customer use cases.", "At 20 ms switching, BLE lost 14% of connection events and mesh packet loss was 22%, matching published reports."),
            ("December 2015", "Simulated switching periods from 0.5 to 20 ms.", "Below 1 ms switching, losses fell under 1% for both links, setting the target."),
            ("February 2016", "Designed a dual-correlator baseband in fixed-point simulation.", "Detection probability 99.2% for BLE and 98.6% for 802.15.4 at sensitivity, with 0.7 dB sensitivity loss."),
            ("April 2016", "Identified the limiting factor for 1 ms switching through a timing budget.", "Synthesiser settling at 60 us plus AGC 40 us fit within 1 ms, but channel hopping combined with protocol switching needed lock under 15 us; this led to the separate fast-lock PLL project."),
            ("June 2016", "Defined the FPGA prototype architecture for FY2017.", "Specification complete."),
        ],
        outcome_and_boundary=[
            "System simulation established that 1 ms switching is sufficient and that the dual-correlator approach is viable in simulation.",
            "Hardware feasibility remains unproven; FPGA prototyping and integration with the fast-lock PLL follow in FY2017.",
            "Protocol stack licensing and certification were not R&D and are excluded.",
        ],
    )

def _buck():
    return dict(
        field="Electronic engineering: power electronics - integrated DC-DC buck converter with high efficiency at microamp loads",
        dates="Project started July 2015 (FY2016, first year). First test chip taped out January 2016, measured March-April 2016; revised comparator designed May-June 2016. Continues into FY2017.",
        people=[P["pryce"], P["rees"]],
        baseline_facts=[
            "Published integrated buck converters for MCUs (2013-2015) reached about 90% efficiency at 1-10 mA loads.",
            "At 10 uA load, published pulse-frequency-modulated (PFM) designs fell to 65-75% because controller quiescent current (typically 300-800 nA) becomes comparable to the load.",
            "Reducing controller bias current slows the comparator, which causes inductor current overshoot and output ripple.",
            "Lumarch's existing buck converter achieved 89% at 5 mA but 68% at 10 uA, which limited WREN sleep and sensor-hub modes.",
            "Published adaptive on-time controllers existed for higher-current converters but had not been demonstrated with nanoamp bias.",
        ],
        advance_facts=[
            "90% conversion efficiency at 10 uA load while maintaining at least 88% at 10 mA.",
            "Controller quiescent current under 60 nA.",
            "An adaptive on-time scheme that compensates for slow nanoamp comparators without overshoot.",
        ],
        uncertainties=[
            ("Whether a comparator biased at a few nanoamps could respond fast enough to control inductor current without overshoot.", "Comparator delay grows sharply as bias falls; the delay-overshoot trade-off at nanoamp bias had not been characterised in published work."),
            ("Whether adaptive on-time control could predict and cancel comparator delay across load and temperature.", "The delay depends on temperature and process; whether an adaptive scheme could track it stably could only be established by design and measurement."),
            ("Whether quiescent current could be held under 60 nA across temperature, given leakage at 85 C.", "Leakage at high temperature can exceed the bias budget; this needed measurement."),
        ],
        work_chronology=[
            ("August 2015", "Loss-breakdown analysis of the existing converter at 10 uA using measurements and simulation.", "Controller quiescent current responsible for 21 of 32 percentage points of loss."),
            ("October 2015", "Designed an adaptive on-time controller with a 15 nA comparator.", "Simulated efficiency 91% at 10 uA."),
            ("January 2016", "Test chip taped out.", "Taped out on schedule."),
            ("March-April 2016", "Measured 30 samples across temperature.", "84% at 10 uA, 89% at 10 mA; comparator delay 3x simulation at -40 C causing inductor overshoot."),
            ("May-June 2016", "Redesigned comparator with a delay-compensating replica and temperature-tracking bias.", "Simulated delay error under 10% across corners; second test chip planned for FY2017."),
        ],
        outcome_and_boundary=[
            "The 90% target was not met on first silicon (84%); the cause was found and a solution designed.",
            "Second silicon in FY2017 will decide whether the target is met.",
            "No product integration work is included.",
        ],
    )

def _adc():
    return dict(
        field="Electronic engineering: mixed-signal integrated circuits - ultra-low-power 12-bit successive-approximation analogue-to-digital converter",
        dates="Project started July 2015 (FY2016, first year). First test chip November 2015, second test chip taped out May 2016. Expected to complete early in FY2017.",
        people=[P["rees"], P["castellane"]],
        baseline_facts=[
            "Published 12-bit SAR ADCs at 100 kS/s in 40-65nm CMOS (2012-2015) consumed 2-5 uW, giving Walden figures of merit of about 5-15 fJ/conversion step.",
            "Sub-microwatt 12-bit operation had been shown only on finer processes (28nm and below) with larger capacitor arrays.",
            "Capacitor mismatch in 40nm ULP limits unit capacitor size reduction; split-capacitor DACs reduce total capacitance but introduce a bridge-capacitor gain error.",
            "Asynchronous SAR timing removes a fast internal clock but introduces metastability risk when the comparator input is very small.",
            "Lumarch's existing 12-bit ADC drew 6 uW at 100 kS/s.",
        ],
        advance_facts=[
            "A 12-bit, 100 kS/s SAR ADC drawing under 1 uW on 40nm ULP with at least 11 effective bits.",
            "Figure of merit below 3 fJ/conversion step, better than published designs on comparable processes.",
            "A metastability detection scheme that removes large errors without adding significant power.",
        ],
        uncertainties=[
            ("Whether unit capacitors near the process minimum could achieve 12-bit linearity with a split-capacitor DAC.", "Mismatch data for these small capacitors in 40nm ULP was not available; linearity could only be established on silicon."),
            ("Whether comparator metastability at mid-scale codes could be detected and corrected within the power budget.", "Metastability events are rare and statistical; their rate and the cost of detecting them needed measurement."),
            ("Whether comparator noise at the reduced bias would limit effective resolution below 11 bits.", "Comparator noise at nanoamp bias in this process had not been characterised."),
        ],
        work_chronology=[
            ("August 2015", "Architecture study comparing binary-weighted and split-capacitor DACs.", "Split-capacitor selected, reducing total DAC capacitance by 70%."),
            ("November 2015", "First test chip taped out.", "Taped out on schedule."),
            ("January-February 2016", "Measured 24 samples.", "10.4 ENOB at 0.8 uW; occasional large errors at mid-scale traced to comparator metastability."),
            ("March 2016", "Designed a metastability detector that forces a decision after a timeout and flags the code for digital correction.", "Simulation showed large-error rate reduced from 1 in 10^4 to below 1 in 10^9."),
            ("May 2016", "Second test chip taped out with the revised comparator.", "Taped out; silicon expected September 2016."),
        ],
        outcome_and_boundary=[
            "Power target met on first silicon; resolution target not yet met.",
            "The metastability fix is designed but unproven at year end.",
            "R&D will end once second silicon demonstrates 11+ ENOB; product integration is excluded.",
        ],
    )

def _pll():
    return dict(
        field="Electronic engineering: RF integrated circuits - fast-locking fractional-N frequency synthesiser for low-power 2.4 GHz radios",
        dates="Project started October 2015 (FY2016, first year). Design and test-chip tape-out (April 2016) in FY2016; measurement in FY2017.",
        people=[P["grabowski"]],
        baseline_facts=[
            "Published low-power 2.4 GHz fractional-N synthesisers for BLE (2012-2015) settled within about 40-80 us when changing channel.",
            "Fast-lock techniques (bandwidth switching, gear shifting) were established in cellular synthesisers but at power levels of several milliwatts.",
            "Gear-shifting the loop bandwidth increases reference spurs and can cause frequency glitches at the switching instant.",
            "BLE limits spurs and requires frequency accuracy within about +/-150 kHz during the packet.",
            "Lumarch's existing synthesiser settled in about 60 us and drew 1.4 mA.",
        ],
        advance_facts=[
            "Channel lock within 15 us at under 1.5 mA, about four times faster than published low-power BLE synthesisers.",
            "Spur and phase-noise performance within BLE limits after the switch back to narrow bandwidth.",
            "A design suitable for integration with the MERLINWAVE-2 concurrent multiprotocol radio.",
        ],
        uncertainties=[
            ("Whether gear-shifted bandwidth control could achieve 15 us lock without a frequency glitch when the bandwidth is narrowed.", "The glitch depends on loop filter charge redistribution; published compensation techniques were for different architectures."),
            ("Whether two-point modulation could be combined with gear shifting without calibration drift.", "Two-point modulation relies on matched gain paths that change with the bandwidth mode; this interaction had not been reported."),
            ("Whether reference spurs during the wide-bandwidth phase would breach BLE limits on adjacent channels.", "Spur levels depend on charge-pump mismatch which is process-dependent and needed silicon measurement."),
        ],
        work_chronology=[
            ("November 2015", "Behavioural modelling of loop dynamics for bandwidth ratios of 2x to 8x.", "A 4x ratio predicted 13 us lock with acceptable glitch."),
            ("January 2016", "Designed charge-redistribution compensation for the loop filter.", "Simulated frequency glitch reduced from 400 kHz to 90 kHz."),
            ("February 2016", "Added two-point modulation path with gain calibration per bandwidth mode.", "Simulated modulation error within BLE limits in both modes."),
            ("March 2016", "Transistor-level verification across 45 corners.", "Lock 12-16 us across corners; spurs -42 dBc worst case, marginal."),
            ("April 2016", "Test chip taped out on a shared MPW run.", "Taped out; measurement starts August 2016."),
        ],
        outcome_and_boundary=[
            "Design meets targets in simulation; silicon proof outstanding at year end.",
            "Spur performance is marginal in simulation and is the main open question.",
            "Results will be handed to MERLINWAVE-2; product integration is excluded.",
        ],
    )

def _rc():
    return dict(
        field="Electronic engineering: analogue integrated circuits - temperature-compensated on-chip RC frequency reference",
        dates="Project started August 2015 (FY2016, first year). First test chip measured February-March 2016; correction design April-June 2016. Continues into FY2017.",
        people=[P["rees"], P["grabowski"]],
        baseline_facts=[
            "Published on-chip RC oscillators (2012-2015) achieved about +/-0.5% to +/-1% frequency accuracy over -40 to 85 C after single-point trim.",
            "Crystal oscillators give +/-50 ppm but add a component, board area and start-up time.",
            "Resistor temperature coefficients in 40nm ULP are non-linear; first-order compensation with two resistor types leaves a parabolic residual error.",
            "Comparator offset and delay drift add further temperature error at the frequencies needed.",
            "Lumarch's existing RC oscillator held +/-1.2% over temperature.",
        ],
        advance_facts=[
            "An on-chip RC reference with +/-0.25% accuracy from -40 to 85 C with a single-point trim.",
            "Comparator delay and offset errors cancelled by chopping, removing their temperature dependence.",
            "Second-order resistor compensation that does not require multi-point trimming.",
        ],
        uncertainties=[
            ("Whether second-order resistor non-linearity could be compensated without a multi-temperature trim.", "The curvature varies with process; whether a fixed correction could hold across lots was unknown."),
            ("Whether chopping the comparator would remove delay drift without introducing frequency jitter that disturbs timing.", "Chopping creates periodic disturbances whose effect on timing accuracy had to be measured."),
            ("Whether +/-0.25% could be held over supply variation as well as temperature.", "Supply sensitivity interacts with the compensation network."),
        ],
        work_chronology=[
            ("September 2015", "Characterised resistor types across temperature on test structures.", "Residual parabolic error of +/-0.45% after first-order compensation."),
            ("December 2015", "First test chip taped out with chopped comparator and first-order compensation.", "Taped out."),
            ("February-March 2016", "Measured 40 samples from two lots.", "+/-0.6% over temperature; comparator delay drift removed, resistor curvature dominant."),
            ("April 2016", "Designed a second-order correction using a PTAT-weighted third resistor branch.", "Simulated residual error +/-0.2%."),
            ("June 2016", "Lot-to-lot sensitivity analysis of the correction.", "Predicted +/-0.28% worst case across lots, marginal against target."),
        ],
        outcome_and_boundary=[
            "Accuracy improved from +/-1.2% to +/-0.6% on silicon; target not yet met.",
            "Second-order correction to be proven on a second test chip in FY2017.",
            "A decision on whether the reference can replace the BLE crystal depends on that result; product integration is excluded.",
        ],
    )

def _hub():
    return dict(
        field="Electronic engineering: low-power VLSI design - autonomous always-on sensor-processing power domain at near-threshold voltage",
        dates="Project started July 2015 (FY2016, first year). Design and first test chip in FY2016 (measured March 2016); revised retention flop designed April-June 2016. Expected to complete in FY2017.",
        people=[P["castellane"]],
        baseline_facts=[
            "In 2015 published wearable MCUs woke the main CPU to process sensor data, giving average currents of 10-50 uA for continuous step counting.",
            "Some published sensor hubs used separate always-on MCUs at 5-10 uA.",
            "Retention flip-flops in 40nm ULP standard-cell libraries were characterised at nominal voltage; their leakage near threshold was not specified.",
            "Clock gating overhead becomes a significant share of power in very small domains running at kHz rates.",
            "Lumarch's WREN-1 work had shown near-threshold logic operating at 0.52 V.",
        ],
        advance_facts=[
            "An always-on domain (sampling, threshold and pattern logic, retention state, clock) consuming 1.5 uA total.",
            "Operation near threshold with retention of the domain's state through main-core power cycling.",
            "About an order of magnitude below published approaches for equivalent continuous sensing.",
        ],
        uncertainties=[
            ("Whether retention flip-flops could hold state near threshold with leakage low enough for a 1.5 uA budget.", "Library data did not cover near-threshold leakage and the cell's behaviour at this voltage could only be measured."),
            ("Whether clock-gating and clock generation overhead could be kept under 20% of domain power at kHz rates.", "Overheads at these very low frequencies are dominated by leakage and were not reported."),
            ("Whether the domain could interface to the main core across voltage domains without level-shifter leakage dominating.", "Level shifters operating from near-threshold inputs had poor published characterisation."),
        ],
        work_chronology=[
            ("August 2015", "Architecture and power budget for the domain.", "Budget allocated 0.6 uA logic, 0.4 uA retention, 0.3 uA clock, 0.2 uA interfaces."),
            ("November 2015", "Power model built from library data with near-threshold extrapolation.", "Predicted 1.3 uA."),
            ("December 2015", "Test chip taped out as part of a WREN-1 shuttle.", "Taped out."),
            ("March 2016", "Measured 30 samples.", "2.4 uA; retention flops leaked three times the extrapolated library value."),
            ("May 2016", "Designed a revised retention flop with stacked high-threshold devices in the retention latch.", "Simulated leakage reduced by 70% with 12% area increase."),
        ],
        outcome_and_boundary=[
            "First silicon missed the target (2.4 uA versus 1.5 uA); the cause was identified.",
            "The revised retention flop will be proven on silicon early in FY2017.",
            "Product firmware for step counting was not R&D and is excluded.",
        ],
    )

AIF = {
    "LUM-2016-001": _wren1(),
    "LUM-2016-003": _mw1(),
    "LUM-2016-002": _wren2(),
    "LUM-2016-005": _ember(),
    "LUM-2016-004": _mw2(),
    "LUM-2016-011": _buck(),
    "LUM-2016-007": _adc(),
    "LUM-2016-017": _pll(),
    "LUM-2016-008": _rc(),
    "LUM-2016-006": _hub(),
}

_EXTRA = {
"LUM-2016-014": " The work was led from Bristol by the firmware architecture group with review from the Edinburgh analogue team.",
"LUM-2016-015": " Twelve test subjects wore prototype bands for the drift trials, and results were compared with an optical motion-capture reference.",
"LUM-2016-010": " The approach also reduced sensitivity to panel thickness variation, which simplified customer panel design. Product integration was excluded.",
"LUM-2016-021": " Production test development and the meter-standard type approval testing that followed were not R&D and were excluded from the claim.",
"LUM-2016-013": " The work was carried out by a small team within the MERLINWAVE programme and closed when the 70% saving was demonstrated on the lab network.",
"LUM-2016-023": " Tests used a library of 40 hours of recorded speech in office, street and car noise to measure detection and false-wake rates.",
"LUM-2016-018": " Radiation efficiency was limited by losses in the mould compound and the proximity of the lead frame, which were the main technical questions. The work involved three package prototype iterations measured in an anechoic chamber. Module design for customers was excluded.",
"LUM-2016-019": " The model was calibrated using ring-oscillator and SRAM leakage measurements at four voltages and three temperatures. The residual error came mainly from glitch power in arithmetic blocks, which the activity-based approach did not capture well. The tool was adopted by the WREN team for architecture exploration.",
"LUM-2016-012": " Residual error came mainly from lot-to-lot variation in the bipolar saturation current, which dynamic element matching cannot remove. The results were documented for future sensor designs, and the single-point trim was retained in production.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

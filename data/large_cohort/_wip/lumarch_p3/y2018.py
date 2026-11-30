from ppl import P

CONTEXT = (
    "FY2018 runs from 1 July 2017 to 30 June 2018. Lumarch Semiconductor Ltd, the Bristol fabless chip designer and UK "
    "subsidiary of the listed Lumarch Group plc, grew to about 3,050 staff (about 1,900 in R&D) with record results. At "
    "a board strategy day in November 2017 the company committed to two long-term bets: in-house RISC-V processor "
    "cores (the TARN programme under Dr Rhodri Pennant), to cut licence royalties and allow custom instructions, and "
    "machine learning at the edge. For the latter it funded FATHOM, a high-risk analogue in-memory computing project "
    "in Bristol under Dr Saskia van Leeuwen, and recruited Dr Priya Ramanathan in spring 2018 to open a Cambridge AI "
    "Centre in July 2018. WREN-2 (22nm FD-SOI), MERLINWAVE-2 and the EMBERLIGHT cold-start converter reached their "
    "goals; BASTION security work peaked. The NB-IoT baseband study was stopped in March 2018, and a brief look at "
    "secure elements for cryptocurrency hardware wallets was dropped in the crypto downturn. The RDEC rate rose from "
    "11% to 12% on 1 January 2018, so the claim is split pro rata by days. The claim is prepared by the R&D Tax "
    "Manager, Imran Sadiq, under the Head of Tax, Gwen Harcourt, with Thornleigh Tax LLP writing the technical "
    "narrative. After last year's task-level listing, projects are again reported at work-package level. Staff costs "
    "come from the annual manager allocation survey. R&D ends at gate G3 (silicon-proven)."
)

ERA = ("FY2018 (2017-18): use 22nm FD-SOI, near-threshold, Bluetooth 5 LE Coded PHY, RISC-V (ISA frozen 2017; early "
       "cores), CNNs for vision and audio, analogue in-memory computing (active research topic), side-channel and PUF "
       "research, GDPR (May 2018). Avoid: NPUs as products, transformers or BERT, chiplets/UCIe, post-quantum "
       "standards, 'edge AI' as a mature market, 'AI-powered'.")

OV = {
"LUM-2016-002": "WREN-2 completed this year. It moved Lumarch's near-threshold MCU platform onto 22nm FD-SOI with on-chip closed-loop generation of forward and reverse body bias. The first FD-SOI silicon (FY2017) proved the charge pumps and static benefits but the control loop oscillated above about 2 C/s. A revised chip with fused process and temperature sensing and feed-forward bias, measured in August to October 2017, was stable to 5.5 C/s but failed timing at 105 C in fast-cooling transitions. A third revision with a dual-rate loop and improved pumps, taped out in December 2017 and measured from March 2018, met every target: stability over -40 to 105 C transients, 7 uA/MHz at 0.5 V, 45% lower sleep leakage and 31% higher speed. R&D ended in May 2018 at gate G3; the WF22 product tape-out was excluded.",
"LUM-2017-001": "BASTION-1 is developing side-channel-hardened AES-128 and ECC P-256 engines for an IoT secure element within twice the area of unprotected engines. In FY2017 the three-share threshold-implementation AES leaked first-order after about 4 million traces because glitches crossed share boundaries, while the randomised ECC ladder showed no leakage at 1 million traces. This year the team added register barriers between S-box stages and a glitch-limiting share ordering, verified them with a new glitch-aware leakage simulator, and measured a second test chip from February 2018. First-order leakage was pushed beyond 10 million traces, but a weak leak appeared at 12 million traces through coupling on a shared power rail. A layout revision was designed for a third chip in FY2019. The project is the second largest in the FY2018 claim.",
"LUM-2017-002": "MERLINWAVE-3 is developing a Bluetooth 5 LE Coded PHY receiver with -106 dBm sensitivity at under 4 mA. FY2017 silicon reached -103 dBm at 4.4 mA, with the hard-decision Viterbi decoder drawing a third of the receive current. This year the team designed a soft-decision decoder with 3-bit inputs and reduced-precision path metrics using approximate arithmetic, plus a lower-noise baseband filter, and taped out a second chip in November 2017. Measured in March 2018, it achieved -105 dBm at 3.8 mA: current met target, sensitivity 1 dB short because of DC offset in the long coded symbols. A DC-offset tracking loop was designed for a metal revision, and the work continues into FY2019.",
"LUM-2016-004": "MERLINWAVE-2 completed this year. The project developed a radio that keeps a Bluetooth Low Energy link and an 802.15.4 mesh link alive at the same time, switching in 1 ms or less. FPGA work in FY2017 proved dual-preamble detection and, with emulated fast-lock synthesiser timing, packet loss under 1%. The integrated test chip, taped out in August 2017 and measured from December 2017, combined the dual-correlator baseband, the 12 us fast-lock PLL and the RF front end. Packet loss was under 0.5% on both links at 1 ms switching after an AGC pre-set fix, meeting the target. R&D ended in March 2018 at gate G3; protocol stack integration and certification were excluded.",
"LUM-2018-004": "FATHOM is Lumarch's high-risk attempt to perform neural-network multiply-accumulate operations inside embedded NOR flash cells using analogue currents, aiming for over 20 TOPS/W with under 1% accuracy loss on keyword-spotting and small-vision CNNs. Published analogue in-memory computing results were single-array demonstrations with 3-5% accuracy loss and no system-level efficiency figures, while digital MCU-class inference ran at 0.5-1 TOPS/W. Starting in October 2017, the team characterised multi-level programming on existing flash test macros, developed an iterative program-and-verify scheme, measured cell conductance spread and temperature drift, and designed a 256 x 256 array with current-sensing ADCs and reference-column calibration. The test chip was taped out in May 2018, with measurements due in FY2019.",
"LUM-2018-003": "TARN-32 is the first in-house RISC-V core in Lumarch's TARN programme. It implements RV32IMC plus custom DSP instructions and aims for 20% lower energy per instruction than the licensed embedded core used in WREN products, at equal CoreMark per MHz. Published open-source RISC-V cores in 2017 were functional but did not match commercial cores for energy, and custom-instruction energy had not been characterised. Since January 2018 the team has defined a three-stage microarchitecture, written RTL, built an FPGA prototype running benchmarks and developed an activity-based energy model calibrated to WREN-2 silicon. Simulation predicted 22% lower energy per instruction and 3.1 CoreMark/MHz. Gate-level power analysis and first silicon follow in FY2019.",
"LUM-2018-002": "This BASTION project uses the random start-up values of SRAM cells as a physically unclonable function (PUF) to derive device keys without storing them in non-volatile memory. Published SRAM PUFs needed heavy error correction because 10-15% of bits flip between power-ups at temperature extremes, and recent papers had shown helper-data schemes could leak key information. The target is key reconstruction failure below one in a billion across -40 to 105 C and ten years of ageing, with leakage-resilient helper data. This year the team measured 2.4 million SRAM start-ups on BASTION test silicon: raw bit error was 6% at 25 C and 14% at -40 C. Work on bit-selection masking and a lightweight fuzzy extractor continues in FY2019.",
"LUM-2018-001": "WREN-3 aims to bring the deep-sleep current of a Lumarch MCU below 10 nA while retaining 64 KB of SRAM and keeping a 50 nW wake-up path, against published MCUs at 300 nA or more with retention. It builds on WREN-2's FD-SOI back-bias results. This year the team analysed sleep-mode leakage on WREN-2 silicon, finding retention SRAM and power switches responsible for 80%. It designed a retention array with reverse body bias, high-threshold power switches with a gate-boosted control, and a minimal always-on timer, and taped out a first test chip in June 2018. Measurement will take place in FY2019. The main uncertainty is retention stability at reverse bias over temperature.",
"LUM-2016-005": "This EMBERLIGHT project completed this year. It developed a fully integrated boost converter that cold-starts from thermoelectric harvesters without external components. The FY2016 test chip started at 260 mV, and FY2017 capacitor and switch changes brought this to 210 mV. The third test chip, with a two-stage start-up and an adaptive maximum-power-point loop, was measured from September 2017 to February 2018. It cold-started at 140 mV median across 40 samples and -10 to 60 C, and reached 68% efficiency at 10 uW input, beating published integrated designs. R&D ended in February 2018 at gate G3. Product integration into Lumarch PMICs was excluded.",
"LUM-2017-003": "This EMBERLIGHT project asks whether an MCU running only on harvested energy can guarantee forward progress by checkpointing its state to non-volatile memory before power fails. In FY2017 a software scheme corrupted state on 0.8% of 200,000 forced power failures. This year the team designed a hardware checkpoint controller triggered by a fast supply-voltage monitor, which freezes the core and writes registers and dirty memory in a fixed order with a commit flag. Emulated on FPGA with discrete monitors, it cut corruption to 0.02% of 500,000 failures; the residual failures came from monitor threshold drift. A test chip with an integrated, calibrated monitor was taped out in April 2018. The project continues into FY2019.",
"LUM-2018-008": "This WREN project develops analogue blocks (bandgap reference, LDO regulator and comparator) that stay accurate while the substrate bias under them is moved dynamically by the WREN-2 back-bias controller. In FD-SOI the back gate shifts analogue device characteristics as well as digital ones, and published FD-SOI analogue designs assumed fixed bias. This year the team measured analogue test structures under changing bias, designed bias-insensitive references using paired devices on opposite bias wells, and taped out a test chip. Early results showed reference shifts of 1.4% under full bias swings, against a 0.5% goal. The project continues into FY2019.",
"LUM-2017-011": "This project developed a dual-core lockstep MCU architecture duplicating only the pipeline datapath, targeting ISO 26262 ASIL-B coverage with under 15% area overhead. In FY2017 fault injection gave 97.4% single-point fault coverage, with gaps in the bus interface. This year bus parity and end-to-end protection were added and a further 3.4 million faults injected, achieving 99.1% coverage at 13% overhead, far below the 40-100% of full lockstep. The project closed in March 2018 at gate G3. The safety case, assessor work and documentation that followed were not R&D and were excluded.",
"LUM-2017-006": "This project assessed whether an NB-IoT and LTE-M baseband could be built on Lumarch's 40nm ULP process at about half the receive power of first-generation modems. FY2017 work found cell search dominating receive energy and achieved a 35% search-energy reduction with a hierarchical algorithm. This year the team refined the algorithm and estimated a full implementation: power-saving mode met target at 1.6 uA, but receive power remained about 1.5 times the target at maximum coverage. The board stopped the project in March 2018, concluding that the remaining gap required architectural changes beyond Lumarch's competence in cellular, and leaving the market to specialist modem vendors.",
"LUM-2018-010": "This project develops a tyre-pressure monitoring sensor SoC that survives centripetal accelerations of 2,000 g and -40 to 125 C while lasting ten years on a coin cell. Published TPMS devices met lifetime by transmitting rarely and relied on low-frequency wake-up from a vehicle base station. The technical challenge is keeping sleep and sensing energy low at high temperature where leakage rises sharply. This year the team designed a high-temperature-tolerant sleep domain and pressure-sensor interface and measured early silicon, finding leakage at 125 C eight times the 25 C value. Work continues into FY2019 on a low-frequency wake-up receiver to cut transmission count.",
"LUM-2018-005": "This MERLINWAVE project develops an always-on wake-up receiver that listens for a specific radio pattern while drawing under 50 nW, with -70 dBm sensitivity, so that devices can sleep fully and still respond to radio commands. Published wake-up receivers achieved either very low power or good sensitivity, but not both. Lumarch's design uses a passive envelope detector, a high-gain baseband amplifier running at very low current and a correlator for a wake-up code. This year the design was simulated and a test chip measured in May 2018, achieving 55 nW and -68 dBm. The project continues into FY2019.",
"LUM-2017-008": "This WREN project investigated whether the foundry's 22nm embedded MRAM could replace flash for code storage in WREN-2 products. In FY2017 measurements on 48 test macros showed read-disturb rates at 105 C that were too high at the planned read current. This year the team designed a sensing scheme with a lower read current and a self-referenced sense amplifier, cutting read disturb by two orders of magnitude while keeping read access within 20 ns. Retention at 105 C met a ten-year target. The project closed with a decision to adopt eMRAM for WF22 code storage; product design-in was excluded.",
"LUM-2017-004": "This feasibility project asked whether keyword-spotting neural networks could run on WREN-class MCUs within 64 KB and about 1 mW. In FY2017 an 8-bit network reached 88% accuracy at 2.6 mW. This year the team restructured the network into depthwise-separable convolutions, retrained with quantisation-aware fine-tuning and optimised kernels, achieving 92% accuracy on 12 keywords at 1.4 mW. The team concluded that a scalar core could not reach 1 mW and that dedicated hardware was needed. These findings directly informed the decision to fund FATHOM and, later, ORRERY. The project closed in FY2018.",
"LUM-2018-006": "This short BASTION study, run during the 2017-18 cryptocurrency boom, examined whether a low-cost secure element for hardware wallets could support the secp256k1 curve used by major cryptocurrencies with side-channel protection reused from BASTION-1. The uncertainty was performing protected secp256k1 operations and secure user confirmation within the cost and power budget of a small secure element. The team prototyped protected scalar multiplication and a secure display path on an FPGA, showing technical feasibility at 180 ms per signature. The study closed in spring 2018 without a product decision after the cryptocurrency market fell.",
"LUM-2018-011": "This project develops an internal tool using Bayesian optimisation to size analogue circuits across process, voltage and temperature corners in far fewer simulations than published methods and manual design. Analogue sizing in 22nm FD-SOI with back-bias needs thousands of corner simulations per block. This year the team built a Gaussian-process model with constraint handling and tested it on LDO and comparator benchmarks, reducing simulation count by about three times against Lumarch's existing scripted sweeps. Problems remain with designs where corner behaviour is discontinuous. The work continues into FY2019.",
"LUM-2018-007": "This MERLINWAVE project reduced the energy cost of provisioning devices into a Bluetooth mesh network and of low-power friend-node polling, which dominated battery drain in small mesh sensors. The research element was a revised polling-schedule algorithm that adapts to traffic while keeping message delivery latency bounded. The team simulated 100-node networks and tested on a 30-node lab network, reducing low-power node energy by 38% with latency within the mesh specification. The project completed in FY2018, with only the scheduling research claimed and stack integration excluded.",
}

def _wren2():
    return dict(
        field="Electronic engineering: low-power VLSI design - closed-loop adaptive body biasing and on-chip bias generation in 22nm FD-SOI CMOS",
        dates="Started July 2015. FY2018 phase: second-silicon measurement (August-October 2017), third revision design and tape-out (December 2017), measurement (March-May 2018). R&D ended May 2018 at gate G3.",
        people=[P["castellane"], P["pryce"], P["rees"]],
        baseline_facts=[
            "Published adaptive back-bias for FD-SOI tracked temperature changes of only about 0.5 C/s.",
            "Lumarch's first FD-SOI silicon (FY2017) delivered 44% leakage reduction and 27% speed gain statically, but the loop oscillated above 2 C/s with up to 90 mV bias swing.",
            "FY2017 analysis found the body-network time constant three times the design estimate; a fused process-plus-temperature sensing loop with feed-forward was emulated as stable to 6 C/s with 8 mV ripple.",
            "A redesigned negative charge pump with simulated 47% efficiency was taped out with the revised loop in May 2017.",
            "Lumarch's 40nm WREN-1 platform completed in March 2017 at 12.9 uA/MHz at 0.55 V.",
        ],
        advance_facts=[
            "Stable closed-loop back-bias tracking at least 5 C/s across -40 to 105 C with ripple under 10 mV.",
            "Active current around 7 uA/MHz at 0.5 V, roughly four times better than published MCUs and 45% better than WREN-1.",
            "At least 45% lower sleep leakage and 30% higher speed versus zero bias, with pump overhead under 5% of the saving.",
        ],
        uncertainties=[
            ("Whether the fused sensing loop would be stable on silicon across the full temperature range, including fast cooling at high temperature.", "Emulation covered 25-85 C; body-network behaviour at 105 C and during fast cooling was not characterised."),
            ("Whether per-part feed-forward calibration would remain valid across ageing and supply variation.", "Calibration was based on a few parts; drift mechanisms in the bias generators were unknown."),
            ("Whether the redesigned charge pump would reach the efficiency needed for net savings at the lowest leakage.", "The pump's cross-coupled stage had not been proven on this process."),
        ],
        work_chronology=[
            ("August 2017", "Measured 30 parts of the revised chip under thermal-stream transients.", "Stable to 5.5 C/s at 25-85 C; ripple 7 mV; pump efficiency 44%."),
            ("October 2017", "Extended tests to 105 C and fast cooling.", "Timing failures in 4 of 30 parts when cooling quickly from 105 C, because the loop over-corrected forward bias."),
            ("November 2017", "Designed a dual-rate loop (fast for cooling, slow for heating) with asymmetric limits.", "Simulation stable from -40 to 105 C at 6 C/s."),
            ("December 2017", "Third test chip taped out with dual-rate loop and a pump with adaptive stage count.", "Taped out."),
            ("March 2018", "Measured third silicon on 60 parts.", "Stable -40 to 105 C at 6 C/s; 7 uA/MHz at 0.5 V; 45% leakage reduction; 31% speed gain; pump efficiency 49%."),
            ("April 2018", "Ageing and supply sweeps (1,000-hour high-temperature operating life on 20 parts).", "Calibration drift under 4 mV; no instability."),
            ("May 2018", "Gate G3 review; design rules and loop methodology codified.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "All targets met by May 2018; the uncertainty was resolved on third silicon.",
            "R&D ended at the G3 review in May 2018.",
            "The WF22 product tape-out, qualification and production test development from May 2018 were excluded.",
        ],
    )

def _b1():
    return dict(
        field="Computer science and electronic engineering: hardware security - side-channel-resistant AES and elliptic-curve cryptographic hardware for IoT secure elements",
        dates="Started July 2016. FY2018 phase: glitch analysis and redesign (July-October 2017), second test chip taped out November 2017 and measured February-May 2018, layout revision designed June 2018. Expected to complete in FY2019.",
        people=[P["mackintosh"], P["ashdown"]],
        baseline_facts=[
            "Published threshold implementations of AES leaked on silicon within about 1 million traces or cost 3-4x area.",
            "Lumarch's first BASTION-1 test chip (FY2017) had a three-share TI AES at 1.7x area which leaked first-order after about 4 million traces.",
            "EM probing and simulation traced the FY2017 leak to glitches propagating across share boundaries in the S-box.",
            "Lumarch's randomised Montgomery-ladder ECC showed no horizontal leakage at 1 million traces with 17% performance loss.",
            "Glitch-aware leakage simulation tools were not commercially available in 2017; academic tools were limited to small circuits.",
        ],
        advance_facts=[
            "No detectable first-order leakage at 10-20 million traces on silicon for AES-128, within 2x unprotected area.",
            "ECC resistance confirmed at 10 million traces.",
            "A glitch-aware leakage simulation method usable on full crypto engines before tape-out.",
        ],
        uncertainties=[
            ("Whether register barriers between S-box stages could stop glitch propagation without exceeding the 2x area budget.", "Each barrier adds area and latency; the minimum set needed had not been established for this S-box decomposition."),
            ("Whether a glitch-aware simulator could predict silicon leakage well enough to be trusted for design decisions.", "No published tool had been validated against silicon at this trace count."),
            ("Whether physical coupling through shared power rails would leak once logical leakage was removed.", "Layout-level leakage only appears at high trace counts and could not be predicted from netlists."),
        ],
        work_chronology=[
            ("August 2017", "Built a glitch-aware leakage simulator using timing-annotated gate-level simulation and statistical testing.", "Reproduced the FY2017 silicon leak in simulation within a factor of 1.5 in trace count."),
            ("September 2017", "Evaluated barrier placements in simulation.", "Barriers after the second and fourth S-box stages removed simulated first-order leakage at 1.85x area."),
            ("November 2017", "Second test chip taped out.", "Taped out."),
            ("February-March 2018", "TVLA on 20 million traces for AES and 10 million for ECC.", "No first-order leakage up to 10 million traces; weak leak at 12 million traces; ECC clean."),
            ("April 2018", "Localisation of the residual leak with EM scans.", "Traced to coupling through a shared power rail between share domains."),
            ("June 2018", "Designed a layout revision with separated share power rails and decoupling.", "Ready for third tape-out in FY2019."),
        ],
        outcome_and_boundary=[
            "Logical glitch leakage resolved; a residual physical leak at 12 million traces remains open.",
            "The third chip in FY2019 will decide the 20-million-trace target.",
            "No certification or product work took place.",
        ],
    )

def _mw3():
    return dict(
        field="Electronic engineering: RF CMOS and wireless communications - low-power Bluetooth 5 LE Coded PHY (long-range) receiver",
        dates="Started January 2017. FY2018 phase: soft-decision decoder design (July-October 2017), second test chip taped out November 2017 and measured March-April 2018, DC-offset loop designed May-June 2018. Continues into FY2019.",
        people=[P["grabowski"]],
        baseline_facts=[
            "Published and announced BLE 5 receivers achieved about -103 dBm in S=8 coded mode at 5-7 mA.",
            "Lumarch's FY2017 test chip achieved -103 dBm at 4.4 mA, with the hard-decision Viterbi decoder drawing 1.4 mA.",
            "FY2017 link simulation predicted -106.8 dBm with 3-bit soft decisions.",
            "Soft-decision Viterbi decoders normally use 6-8 bit path metrics; reduced-precision metrics risk overflow and error-floor effects.",
            "Approximate arithmetic for decoders had been studied academically but not in low-power radio silicon.",
        ],
        advance_facts=[
            "-106 dBm sensitivity in S=8 coded mode at under 4 mA receive current.",
            "A soft-decision decoder with reduced-precision path metrics drawing under 0.5 mA.",
            "DC-offset handling for long coded symbols without sensitivity loss.",
        ],
        uncertainties=[
            ("Whether 3-bit soft inputs with 5-bit path metrics and approximate adders would preserve the coding gain.", "Error behaviour of reduced-precision metrics at very low SNR was not published."),
            ("Whether the lower-noise baseband filter would hold its noise figure at the reduced current.", "Low-frequency noise at reduced bias was uncharacterised."),
            ("Why sensitivity fell short once current targets were met.", "Several mechanisms (DC offset, frequency drift, decoder errors) could explain it and needed separation."),
        ],
        work_chronology=[
            ("August 2017", "Bit-true simulation of decoder precision options.", "3-bit inputs with 5-bit path metrics lost 0.3 dB versus full precision; decoder power estimated at 0.4 mA."),
            ("October 2017", "Designed the decoder with approximate adders and saturating metrics; redesigned the baseband filter.", "Simulated sensitivity -106.2 dBm."),
            ("November 2017", "Second test chip taped out.", "Taped out."),
            ("March 2018", "Measured 30 samples.", "-105 dBm at 3.8 mA; decoder 0.42 mA."),
            ("April 2018", "Diagnosis of the 1 dB shortfall by injecting controlled offsets and frequency drift.", "DC offset accumulating over 8-chip coded symbols identified as the cause."),
            ("June 2018", "Designed a DC-offset tracking loop for a metal revision.", "Simulated -105.8 dBm."),
        ],
        outcome_and_boundary=[
            "Current target met (3.8 mA); sensitivity 1 dB short at year end.",
            "The DC-offset loop on a metal revision will be tested in FY2019.",
            "No product or qualification work took place.",
        ],
    )

def _mw2():
    return dict(
        field="Electronic engineering and wireless communications: concurrent multiprotocol 2.4 GHz radio (Bluetooth Low Energy and IEEE 802.15.4)",
        dates="Started September 2015. FY2018 phase: integrated test chip taped out August 2017, measured December 2017 to March 2018. R&D ended March 2018 at gate G3.",
        people=[P["grabowski"], P["ashdown"]],
        baseline_facts=[
            "Published multiprotocol radios time-slice at 20 ms or more with 10-30% mesh packet loss.",
            "Lumarch's FY2017 FPGA prototype achieved 0.7% mesh and 0.4% BLE packet loss at 1 ms switching using emulated fast-lock timing and AGC pre-setting.",
            "The sister PLL project achieved 12 us lock on silicon with spurs at -44 dBc.",
            "A 3 us correlator enable delay had resolved preamble misses from the PLL frequency glitch in emulation.",
            "No integrated silicon combining these elements existed at the start of the year.",
        ],
        advance_facts=[
            "A single-chip radio running BLE and 802.15.4 concurrently with 1 ms switching and under 1% packet loss.",
            "Proof that emulated timing behaviour holds in integrated silicon with on-chip coupling and supply noise.",
            "Integration of 12 us synthesiser lock into a multiprotocol radio.",
        ],
        uncertainties=[
            ("Whether on-chip supply noise and coupling would degrade dual-preamble detection compared with the FPGA prototype.", "Integration changes the noise environment in ways that cannot be fully simulated."),
            ("Whether AGC pre-setting would work with real on-chip gain steps and temperature drift.", "AGC behaviour depends on analogue gain accuracy, which varies with process and temperature."),
            ("Whether the combined timing would meet 1 ms switching across temperature.", "Synthesiser lock and calibration times vary with temperature."),
        ],
        work_chronology=[
            ("August 2017", "Integrated test chip taped out.", "Taped out."),
            ("December 2017", "Measured 40 samples with a 30-node mesh and active BLE connection.", "BLE loss 0.3%; mesh loss 1.6%, above target."),
            ("January 2018", "Diagnosed mesh losses using on-chip debug traces.", "AGC pre-set values drifted with temperature, causing missed preambles after switches."),
            ("February 2018", "Implemented temperature-indexed AGC pre-set tables via firmware-loaded registers.", "Mesh loss 0.4%, BLE 0.3% at 25 C."),
            ("March 2018", "Characterisation across -40 to 85 C and gate G3 review.", "Under 0.5% loss on both links at all temperatures; G3 passed, R&D complete."),
        ],
        outcome_and_boundary=[
            "All targets met by March 2018; the uncertainty is resolved.",
            "R&D ended at the G3 review in March 2018.",
            "Thread and BLE stack integration, certification and customer sampling were excluded.",
        ],
    )

def _fathom():
    return dict(
        field="Electronic engineering: semiconductor device physics and analogue computing - in-memory multiply-accumulate using multi-level embedded NOR flash for neural-network inference",
        dates="Started October 2017 (FY2018, first year). Cell characterisation October 2017 to February 2018; array and ADC design March-May 2018; test chip taped out May 2018. Measurement planned from September 2018 (FY2019).",
        people=[P["vanleeuwen"], P["ashdown"], P["rees"]],
        baseline_facts=[
            "Published analogue in-memory computing (2016-2017) demonstrated matrix-vector multiplication in resistive memory, PCM and flash arrays, typically on single arrays with 3-5% accuracy loss on small networks.",
            "Published results rarely included the energy of ADCs and peripheral circuits; system-level TOPS/W figures were largely projections.",
            "Digital MCU-class inference ran at about 0.5-1 TOPS/W; Lumarch's own keyword-spotting work reached 92% accuracy at 1.4 mW on a scalar core.",
            "Embedded NOR flash cells can be programmed to intermediate threshold voltages, but foundry processes are qualified only for binary storage, with no data on multi-level stability.",
            "Flash cell current depends strongly on temperature; published analogue work was mostly at room temperature.",
            "Lumarch had no in-memory computing experience; it had flash characterisation experience from WREN.",
        ],
        advance_facts=[
            "Over 20 TOPS/W system-level efficiency (including ADCs) for 8-bit-equivalent keyword-spotting and small-vision CNNs.",
            "Accuracy loss under 1% compared with digital 8-bit inference.",
            "Operation across 0 to 70 C using the foundry's standard embedded flash process.",
            "If successful, the first demonstration of analogue in-memory compute meeting accuracy targets in a qualified commercial flash process.",
        ],
        uncertainties=[
            ("Whether multi-level flash cells could be programmed with conductance spread tight enough (sigma/mu under about 3%) for 4-bit weights.", "The foundry had no multi-level data; program-verify convergence and cell-to-cell spread could only be measured."),
            ("Whether temperature drift of cell currents could be calibrated out using reference columns.", "Drift varies by programmed level and cell; whether a reference could track it was unknown."),
            ("Whether ADC area and power would leave enough efficiency for a system-level gain.", "ADC requirements depend on the achieved signal range and accuracy, which were themselves unknown."),
            ("Whether accuracy loss could be kept under 1% given the combined analogue errors.", "Error accumulation through network layers could only be assessed with measured device statistics."),
        ],
        work_chronology=[
            ("November 2017", "Characterised multi-level programming on 12 existing flash test macros (about 400,000 cells).", "Single-pulse programming gave sigma/mu of 14%."),
            ("January 2018", "Developed an iterative program-and-verify algorithm.", "Sigma/mu reduced to 5.8% at 25 C after six iterations on average."),
            ("February 2018", "Measured temperature drift across 0-70 C.", "Conductance changed 0.4%/C with level-dependent slope; reference-column calibration predicted to cut residual error to about 2%."),
            ("March 2018", "Network-level simulation using measured statistics.", "Predicted accuracy loss 2.5% for keyword spotting; noise-aware training predicted to reduce this to about 1%."),
            ("April 2018", "Designed a 256 x 256 array, current-sensing 6-bit ADCs and reference columns.", "Simulated 18 TOPS/W including ADCs."),
            ("May 2018", "Test chip taped out.", "Taped out; silicon due August 2018."),
        ],
        outcome_and_boundary=[
            "By year end, measured device data suggested the targets were marginal: spread was above the 3% goal and ADC overhead had cut projected efficiency below 20 TOPS/W.",
            "The decisive test is the measurement of the integrated array in FY2019.",
            "No product work took place; FATHOM remained a research programme with a gate review planned after test-chip results.",
        ],
    )

def _tarn32():
    return dict(
        field="Computer science and electronic engineering: processor microarchitecture - energy-efficient RISC-V RV32 core with custom DSP instruction extensions",
        dates="Started January 2018 (FY2018, first year). Microarchitecture, RTL and FPGA prototype January-June 2018. Gate-level power analysis and tape-out planned for FY2019.",
        people=[P["pennant"], P["castellane"]],
        baseline_facts=[
            "The RISC-V ISA base and standard extensions were frozen in 2017; open-source RV32 cores existed from academic groups but had not been optimised for energy.",
            "Published open-source RV32IMC cores achieved about 2.5-3.0 CoreMark/MHz; energy per instruction was rarely reported and, where it was, was 20-40% above commercial embedded cores.",
            "Lumarch's WREN products used a licensed 32-bit embedded core with 3.0 CoreMark/MHz and a known energy per instruction at 0.5 V on WREN-2.",
            "Custom-instruction extensions were allowed by the RISC-V ISA, but the energy cost of decoding and executing them in a small core was not characterised.",
            "Lumarch had no in-house CPU design team before Dr Pennant joined in FY2017.",
        ],
        advance_facts=[
            "A RV32IMC core with custom DSP instructions achieving 20% lower energy per instruction than the licensed core at equal CoreMark/MHz.",
            "Custom DSP instructions (dual 16-bit multiply-accumulate, bit-reverse addressing and saturating arithmetic) giving at least 2x energy efficiency on filter and FFT kernels.",
            "A microarchitecture suitable for near-threshold operation on WREN-2 22nm FD-SOI.",
        ],
        uncertainties=[
            ("Whether a three-stage pipeline could reach 3.0 CoreMark/MHz with lower switching energy than the licensed core.", "Energy depends on detailed activity in the decode, register file and branch logic, which could only be determined by implementing and measuring."),
            ("Whether custom DSP instructions could be added without raising the energy of ordinary instructions.", "Extra decode and datapath logic toggles on all instructions; the net effect was unknown."),
            ("Whether the core would close timing at near-threshold voltage with sufficient margin.", "Near-threshold timing variation for this microarchitecture had not been studied."),
        ],
        work_chronology=[
            ("January 2018", "Defined the microarchitecture and custom instruction set from analysis of customer DSP kernels.", "Three-stage pipeline with static branch prediction chosen."),
            ("March 2018", "Completed RTL and ran the RISC-V compliance tests.", "All compliance tests passed."),
            ("April 2018", "FPGA prototype running benchmarks.", "3.1 CoreMark/MHz; custom instructions gave 2.3x speed-up on FIR filters."),
            ("May 2018", "Built an activity-based energy model calibrated to WREN-2 silicon.", "Predicted 22% lower energy per instruction than the licensed core."),
            ("June 2018", "Started gate-level power analysis and near-threshold timing analysis.", "In progress at year end."),
        ],
        outcome_and_boundary=[
            "Performance and functionality shown on FPGA; energy targets met only in model at year end.",
            "Gate-level power analysis and silicon in FY2019 will decide the energy uncertainty.",
            "Software toolchain packaging for customers is not R&D and will be excluded.",
        ],
    )

def _puf():
    return dict(
        field="Computer science and electronic engineering: hardware security - SRAM physically unclonable functions for key storage with error correction and helper-data security",
        dates="Started September 2017 (FY2018, first year). Data collection and analysis through June 2018. Continues in FY2019.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "SRAM PUFs derive keys from the random power-up state of SRAM cells; published work reported 5-15% raw bit error between power-ups, worse at temperature extremes.",
            "Published key-generation schemes used repetition and BCH codes with helper data, needing 1-4 KB of SRAM per 128-bit key.",
            "Papers in 2016-2017 showed helper-data manipulation and leakage attacks that could reveal key bits in some schemes.",
            "Ageing (NBTI) shifts SRAM start-up preferences over years, increasing error rates in ways that published data covered only for limited conditions.",
            "Lumarch stored keys in fuses or flash in its existing products, which are vulnerable to physical extraction.",
        ],
        advance_facts=[
            "Key reconstruction failure below 1e-9 across -40 to 105 C and ten years of ageing.",
            "Helper data that reveals no exploitable key information under published attack models.",
            "Under 1 KB of SRAM per 128-bit key.",
        ],
        uncertainties=[
            ("What raw bit-error rates Lumarch's SRAM showed at temperature extremes and after ageing.", "Error statistics are process and bit-cell specific and had to be measured."),
            ("Whether bit-selection masking could reduce effective error enough for a lightweight code.", "The proportion of stable cells and their stability under ageing was unknown."),
            ("Whether a lightweight fuzzy extractor could be made resistant to helper-data attacks.", "Security of reduced-redundancy schemes against recent attacks had not been established."),
        ],
        work_chronology=[
            ("October 2017", "Built an automated power-cycling rig with climate chamber.", "Capable of 20,000 start-ups per hour."),
            ("December 2017", "Collected 2.4 million SRAM start-ups from 60 devices at -40, 25 and 105 C.", "Raw bit error 6% at 25 C, 14% at -40 C, 9% at 105 C."),
            ("February 2018", "Analysed cell stability distribution.", "42% of cells never flipped in 10,000 start-ups at 25 C."),
            ("April 2018", "Designed a bit-selection mask based on enrolment at two temperatures.", "Effective error after masking 1.1% at -40 C in simulation."),
            ("June 2018", "Started accelerated ageing on 20 devices.", "Ageing data due in FY2019."),
        ],
        outcome_and_boundary=[
            "Raw error characterised and bit selection shown to work in analysis; error correction and ageing remain open.",
            "Fuzzy extractor design and ageing validation continue in FY2019.",
            "No product work took place.",
        ],
    )

def _wren3():
    return dict(
        field="Electronic engineering: low-power VLSI design - ultra-low-leakage deep-sleep modes with SRAM retention in 22nm FD-SOI microcontrollers",
        dates="Started November 2017 (FY2018, first year). Leakage analysis and design November 2017 to May 2018; first test chip taped out June 2018. Measurement in FY2019.",
        people=[P["castellane"], P["pryce"]],
        baseline_facts=[
            "Published MCUs in 2017 drew about 300-800 nA in deep sleep with SRAM retention and an RTC.",
            "Published academic sleep-mode designs reached tens of nanoamps but without useful retained memory or a fast wake-up path.",
            "Lumarch's WREN-2 platform on 22nm FD-SOI (completed May 2018) had shown 45% leakage reduction with reverse body bias in logic.",
            "Leakage analysis on WREN-2 silicon attributed 80% of sleep current to retention SRAM and power switches.",
            "Reverse body bias reduces SRAM leakage but also reduces retention margins, and data on retention stability at reverse bias was not available.",
        ],
        advance_facts=[
            "Deep sleep under 10 nA with 64 KB SRAM retention, about 30x below published MCUs.",
            "A wake-up path drawing under 50 nW that can restart the MCU within 50 us.",
            "Retention stability at reverse body bias across -40 to 85 C.",
        ],
        uncertainties=[
            ("Whether 64 KB of SRAM could retain data reliably at reverse body bias low enough for the leakage target.", "Retention margin at reverse bias depends on bit-cell variation that had not been characterised."),
            ("Whether high-threshold power switches could cut leakage enough without slowing wake-up.", "Switch leakage and turn-on time trade off, and gate boosting introduced new leakage paths."),
            ("Whether the remaining always-on circuits (timer, wake-up logic) could fit in the budget.", "At the 10 nA level, every always-on block contributes significantly and interacts with bias."),
        ],
        work_chronology=[
            ("November 2017", "Leakage breakdown on WREN-2 silicon using sleep-mode test configurations.", "Retention SRAM 55%, power switches 25%, always-on logic 20%; total 190 nA."),
            ("January 2018", "Measured retention stability of SRAM test arrays at reverse body bias.", "Retention held at -1.2 V bias down to -20 C; failures at -40 C in 0.01% of cells."),
            ("March 2018", "Designed retention array with bias that relaxes at low temperature, and gate-boosted high-threshold switches.", "Simulated 7 nA total at 25 C."),
            ("April 2018", "Designed a minimal always-on timer and wake-up logic.", "Simulated 1.5 nA for timer and logic."),
            ("June 2018", "Test chip taped out.", "Taped out; silicon due September 2018."),
        ],
        outcome_and_boundary=[
            "The design met targets in simulation; no silicon proof at year end.",
            "Retention at low temperature is the main open question for FY2019.",
            "No product work took place.",
        ],
    )

def _ember():
    return dict(
        field="Electronic engineering: power electronics - integrated cold-start DC-DC conversion from ultra-low-voltage thermoelectric energy harvesters",
        dates="Started July 2015. FY2018 phase: third test chip measured September 2017 to February 2018. R&D ended February 2018 at gate G3.",
        people=[P["pryce"], P["rees"]],
        baseline_facts=[
            "Published fully integrated converters started from 250-400 mV with 50-60% efficiency at 10 uW.",
            "Lumarch's FY2016 test chip cold-started at 260 mV; FY2017 MIM capacitors and resized switches brought this to 210 mV with 41% efficiency.",
            "FY2017 design work produced a two-stage start-up (2 pF first-stage oscillator bootstrapping a larger stage) simulated at 135 mV.",
            "An adaptive MPPT loop sampling the open-circuit voltage every 2 s was simulated at 64% efficiency including its own consumption.",
            "Both were taped out on a third test chip in June 2017.",
        ],
        advance_facts=[
            "Cold start at 150 mV or below with no external components.",
            "Efficiency above 65% at 10 uW input.",
            "Robust start-up from -10 to 60 C.",
        ],
        uncertainties=[
            ("Whether the two-stage start-up would bootstrap reliably on silicon at 150 mV.", "The energy hand-over between stages is tiny and sensitive to leakage at temperature."),
            ("Whether MPPT sampling would disturb start-up or cause oscillation at low input power.", "Interactions between the MPPT loop and start-up logic had not been tested."),
            ("Whether results would hold across temperature and lots.", "Leakage at 60 C and low-threshold device behaviour at -10 C were the main risks."),
        ],
        work_chronology=[
            ("September 2017", "Measured 40 samples from two lots with a thermoelectric emulator.", "Median cold start 140 mV at 25 C."),
            ("October 2017", "Temperature sweeps from -10 to 60 C.", "Cold start 128-165 mV; at 60 C first-stage leakage raised start voltage."),
            ("November 2017", "Tested MPPT behaviour from 1 to 100 uW input.", "Efficiency 68% at 10 uW; oscillation at 1 uW resolved by a register-set hysteresis."),
            ("January 2018", "Long-term start-stop cycling (10,000 cold starts).", "No start-up failures."),
            ("February 2018", "Gate G3 review.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 140 mV median cold start and 68% efficiency at 10 uW, beyond published integrated designs.",
            "Start voltage at 60 C (165 mV) slightly exceeded 150 mV, accepted as within the application range.",
            "R&D ended in February 2018; integration into PMIC products was excluded.",
        ],
    )

def _ckpt():
    return dict(
        field="Computer engineering: intermittent computing - hardware-triggered non-volatile checkpointing for batteryless microcontrollers",
        dates="Started February 2017. FY2018 phase: controller design (July-October 2017), FPGA emulation (November 2017 to March 2018), test chip taped out April 2018. Continues into FY2019.",
        people=[P["pryce"], P["castellane"]],
        baseline_facts=[
            "Published intermittent-computing systems (2014-2017) used software checkpointing with compiler support; several papers reported memory inconsistency bugs after power failures.",
            "Lumarch's FY2017 software scheme corrupted state on 0.8% of 200,000 forced power failures, mostly when a failure interrupted a checkpoint write.",
            "Hardware checkpointing had been proposed using FRAM-based processors, but with power monitors that needed large guard bands.",
            "Supply-voltage monitors in Lumarch's process drifted by about 20 mV with temperature.",
            "Lumarch's EMBERLIGHT converter (completed February 2018) delivers start-up from 140 mV, so the MCU may run on very small stored energy.",
        ],
        advance_facts=[
            "Zero state corruption across at least 1 million forced power failures.",
            "Checkpoint energy small enough to complete on the charge in a 10 uF capacitor.",
            "A calibrated on-chip voltage monitor accurate enough to trigger checkpoints with a small guard band.",
        ],
        uncertainties=[
            ("Whether a hardware controller could guarantee atomic checkpoints with a fixed write order and commit flag under all failure timings.", "Corner cases arise from interactions between write timing, monitor delay and capacitor discharge."),
            ("Whether the voltage monitor could be calibrated to under 5 mV error across temperature.", "Monitor drift mechanisms in this process were not characterised."),
            ("Whether checkpoint energy could be bounded given variable amounts of dirty memory.", "Worst-case energy depends on program behaviour."),
        ],
        work_chronology=[
            ("September 2017", "Designed a checkpoint controller that freezes the core and writes registers and dirty lines in a fixed order with a commit flag.", "Formal check of commit protocol passed."),
            ("November 2017", "FPGA emulation with discrete voltage monitors and harvester emulator.", "Running."),
            ("February 2018", "500,000 forced power failures.", "Corruption reduced to 0.02%; all residual failures linked to monitor threshold drift."),
            ("March 2018", "Designed an on-chip monitor with two-point calibration and a dirty-memory cap.", "Simulated error 3 mV; checkpoint energy bounded at 4.1 uJ."),
            ("April 2018", "Test chip taped out.", "Taped out."),
        ],
        outcome_and_boundary=[
            "Corruption cut from 0.8% to 0.02% in emulation; zero corruption not yet shown.",
            "Silicon validation of the integrated monitor in FY2019 will decide the outcome.",
            "No product work took place.",
        ],
    )

AIF = {
    "LUM-2016-002": _wren2(), "LUM-2017-001": _b1(), "LUM-2017-002": _mw3(), "LUM-2016-004": _mw2(),
    "LUM-2018-004": _fathom(), "LUM-2018-003": _tarn32(), "LUM-2018-002": _puf(), "LUM-2018-001": _wren3(),
    "LUM-2016-005": _ember(), "LUM-2017-003": _ckpt(),
}

_EXTRA = {
"LUM-2018-008": " The remaining error came from back-gate coupling in the reference's current mirrors.",
"LUM-2017-011": " Undetected faults were concentrated in rarely used debug logic, which was judged outside the safety scope.",
"LUM-2018-005": " The sensitivity shortfall was traced to flicker noise in the baseband amplifier.",
"LUM-2017-008": " The characterisation covered 96 macros from three lots in total.",
"LUM-2017-004": " Accuracy was measured on 4,000 held-out utterances recorded in quiet and noisy rooms.",
"LUM-2018-006": " Only the protected-arithmetic investigation was claimed as R&D.",
"LUM-2018-011": " The tool also learned which corners were binding, so that later runs could skip redundant simulations, which accounted for much of the saving.",
"LUM-2018-007": " The main uncertainty was keeping delivery latency bounded when friend nodes served many sleeping devices at once.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

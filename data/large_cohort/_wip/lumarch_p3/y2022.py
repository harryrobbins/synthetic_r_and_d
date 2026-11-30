from ppl import P

CONTEXT = (
    "FY2022 runs from 1 July 2021 to 30 June 2022. Lumarch Semiconductor Ltd, the Bristol fabless chip designer and UK "
    "subsidiary of the listed Lumarch Group plc, had its strongest year: edge AI demand and shortage-era pricing gave "
    "record profits, and the share price peaked in January 2022. Headcount reached about 4,720 (about 3,330 in R&D). "
    "In December 2021 the board approved CANTILEVER, a chiplet programme under Dr Chidi Anyanwu, whose die-to-die "
    "interface work started in January 2022 and was aligned with the UCIe 1.0 specification published in March 2022. "
    "From spring 2022 consumer demand softened. The CTO, Prof. Graham Ashdown, announced his retirement for December "
    "2022. ORRERY-2, the mixed-precision edge NPU, was again the largest project; TARN-64 reached silicon; the first "
    "FOXGLOVE compiler and ORRERY sparsity work completed. A feasibility study found that ORRERY-2 could not run "
    "vision transformers efficiently, defining the next NPU generation. The claim is a large-company RDEC claim at 13%, "
    "prepared by the R&D Tax Manager, Imran Sadiq, under the Head of Tax, Gwen Harcourt, with Thornleigh Tax LLP "
    "writing the technical narrative. Staff costs are allocated from the engineering time-recording system as agreed "
    "with the Customer Compliance Manager; the method is unchanged. The claim lists more projects than last year "
    "because of growth in teams. R&D ends at gate G3 (silicon-proven), and product derivatives without new "
    "technological uncertainty are excluded."
)

ERA = ("FY2022 (2021-22): use mixed-precision and 4-bit quantisation, quantisation-aware training, structured sparsity, "
       "vision transformers (published 2020) as an emerging edge workload, RVV 1.0 (ratified November 2021), UCIe 1.0 "
       "(March 2022) and Bunch-of-Wires die-to-die interfaces, CXL 2.0, NIST PQC (selection announced July 2022, at the "
       "very end of the period), chip shortage. Avoid: ChatGPT or LLM assistants (November 2022 onwards), generative AI "
       "products, MX/microscaling formats, FIPS 203/204, hybrid-bonded 3D stacking as product, 'agentic'.")

OV = {
"LUM-2021-001": "ORRERY-2 is Lumarch's mixed-precision edge NPU at 12nm, targeting 8 TOPS/W with per-layer 4/8-bit precision and under 1% mAP loss on object-detection networks. First silicon in FY2021 reached 5.9 TOPS/W, but accumulator overflow in 4-bit layers cut detection accuracy by up to 4% mAP, and clock-tree and control power were higher than projected. This year the team widened accumulators selectively to 22 bits only where channel counts demand it, introduced per-channel shift scaling with overflow-aware quantisation-aware training, and reduced control power by moving layer sequencing into a microcoded controller and rebalancing the clock tree. FPGA emulation with silicon-calibrated power models predicted 8.1 TOPS/W and 0.9% mAP loss. The revised chip was taped out in May 2022, with results due in FY2023. ORRERY-2 is the largest project in the FY2022 claim.",
"LUM-2020-001": "TARN-64 is Lumarch's 64-bit RISC-V application core with an eight-lane vector unit, aiming for twice the vector efficiency per mm2 of published open implementations. The FY2021 redesign with a four-bank register file predicted 2.1 times, and the first test chip was taped out in June 2021. Silicon arrived in September 2021, shortly before the RISC-V vector extension 1.0 was ratified in November 2021. Most kernels ran as predicted, but in December 2021 stress tests exposed a coherence fault: vector loads could read stale data from the L2 cache when a scalar store to the same line was still in flight. A software workaround cost 15% performance, giving 2.0 times efficiency. The team redesigned the load-store ordering and taped out a second chip in June 2022.",
"LUM-2021-002": "BASTION-PQ develops side-channel-protected hardware for lattice-based post-quantum cryptography in a secure element. In FY2021 a shared number-theoretic transform unit met throughput on FPGA but leaked first-order after 50,000 traces through modular reduction and coefficient loading. This year the Edinburgh team implemented two-share arithmetic masking of the polynomial arithmetic and NTT and a masked coefficient loader, at 2.2 times the unprotected area. TVLA on FPGA showed the NTT leakage removed up to 5 million traces, but a new leak appeared at about 1 million traces in the conversion between arithmetic and Boolean masking used by the compression step. In July 2022 NIST announced its selections, fixing the algorithms. Work continues into FY2023.",
"LUM-2022-001": "CANTILEVER's first project develops a die-to-die physical interface (PHY) so that Lumarch can build processors from multiple chiplets in one package. It targets 16 GT/s per lane at under 0.5 pJ/bit on standard organic package substrate; published high-bandwidth die-to-die links of the time needed silicon interposers or bridges, and organic-substrate designs ran at lower speeds or higher energy. Work began in January 2022 on a parallel Bunch-of-Wires-style interface and was realigned in April 2022 to the UCIe 1.0 standard-package specification published in March 2022. The team modelled substrate channels, designed a clock-forwarded transmitter and receiver with per-lane deskew, and taped out a test chip in June 2022. Dr Pawel Grabowski leads the PHY design.",
"LUM-2020-002": "This ORRERY project exploited weight sparsity in the NPU. FY2020 unstructured sparsity gave only 1.4 times at 50%; in FY2021 a 2:4 structured pattern co-designed with training reached 1.9 times in simulation and was built into the ORRERY-2 test chip. This year the team characterised the sparse mode on ORRERY-2 silicon across twelve reference networks: speed-up was 1.85 times at 8-bit and 1.78 times at 4-bit, with average accuracy loss of 0.4% and 6% area overhead. R&D ended in October 2021 at gate G3. Customer training-flow tooling was excluded.",
"LUM-2020-003": "This FOXGLOVE project built the graph compiler that maps neural networks onto ORRERY's reconfigurable dataflow. FY2021 cost-model-guided search reached 68% average utilisation, beating expert hand schedules, but irregular layer shapes were mis-predicted by up to 20%. This year the Manchester team added a learned correction to the analytic cost model, trained on 4,000 measured layers from ORRERY-1 and ORRERY-2 silicon, which brought mis-prediction under 8%, and extended the search to mixed precision and sparsity. Average utilisation reached 74% across 40 reference networks with compile times under ten minutes. R&D ended in February 2022; SDK packaging was excluded.",
"LUM-2022-002": "This FOXGLOVE project develops quantisation-aware training methods so that 4-bit layers in ORRERY-2 keep object-detection accuracy within 1% of int8. Published 4-bit methods in 2021 lost 2-4% mAP on compact detectors, particularly in the first and last layers and in feature-pyramid connections. This year the team implemented learned step-size quantisation with per-channel ranges, added overflow-aware constraints matching ORRERY-2's accumulators, and developed a sensitivity analysis that chooses which layers stay at 8 bits. On three detectors the average loss was 1.6% mAP with 70% of compute at 4 bits. Range calibration for feature pyramids remains the main problem for FY2023.",
"LUM-2022-003": "This ORRERY project develops an always-on camera pipeline that detects people continuously at under 1 mW, so that battery cameras can wake only for relevant events. Published low-power person-detection systems ran at several milliwatts or used very low resolution with poor accuracy. Lumarch's approach combines a low-power sensor readout, a tiny first-stage network and the ORRERY NPU running only on candidate frames. This year the team built the pipeline on an ORRERY-1 derivative, measuring 1.4 mW at 2 frames per second with 91% detection, above the power target. Power in the sensor interface and memory wake-ups dominated. Work continues into FY2023.",
"LUM-2022-005": "This feasibility study asked whether ORRERY-2 could run small vision transformers, a new class of image network published in 2020 that some customers wanted at the edge. Transformers rely on attention, softmax and layer normalisation, which need non-linear functions and wide dynamic range that integer NPUs were not designed for. The team mapped two small vision transformers onto ORRERY-2 with FOXGLOVE: matrix multiplications ran well, but softmax and layer normalisation fell back to the host CPU and took 70% of runtime, giving 9% NPU utilisation. Integer approximations from 2021 papers lost 2-3% accuracy. The study concluded in June 2022 that a new NPU generation was needed, defining ORRERY-3's uncertainties.",
"LUM-2021-003": "This ORRERY project investigated whether a quantised neural denoiser on the NPU can replace image-signal-processor noise stages in low light at equal power. In FY2021 a spatial denoiser on ORRERY-1 improved SNR at 0.1 lux by 1.2 dB, short of the 2 dB target, with banding at 4 bits. This year the team added temporal denoising using a compressed previous-frame buffer and applied quantisation-aware training with a banding penalty. At 0.1 lux the result was a 2.0 dB SNR improvement at equal power with no visible banding in a blind test with 12 viewers. R&D ended in March 2022; camera product tuning was excluded.",
"LUM-2021-004": "This ORRERY project developed an NPU variant for automotive driver-monitoring cameras meeting ISO 26262 ASIL-B through algorithm-based fault tolerance rather than duplication. In FY2021 checksum units reached 94% single-point fault coverage at 9% overhead, with escapes concentrated in activation and pooling units. This year range checks and duplicated activation units were implemented and a further 4 million faults injected, reaching 97% coverage at 11% overhead, against a typical 100% overhead for duplication. R&D ended in December 2021. The safety case and assessor work were excluded.",
"LUM-2022-004": "This CANTILEVER project develops co-simulation of die, package and board for multi-chiplet systems, so that signal and power integrity can be checked with acceptable run-times. Full-wave electromagnetic simulation of a multi-die package takes days per configuration, too slow for design iteration. This year the team built reduced-order models of package channels and power networks, calibrated them against full-wave results for the CANTILEVER PHY test package, and reached accuracy within 8% with run-times under an hour. Accuracy on power-delivery resonances needs improvement. The work continues into FY2023.",
"LUM-2021-009": "This feasibility project asked whether Wi-Fi 6 IoT nodes could average under 1 mA using target wake time and a 20 MHz-only receiver. FY2021 prototypes reached 1.3 mA, with receiver wake-up energy dominating. This year the team developed a fast-wake receiver with stored calibration and a shortened synchronisation sequence, reaching 0.8 mA average on the prototype under the sensor traffic profile. The study closed in FY2022 with a decision to license the technique to a partner rather than build a Wi-Fi product. Only the feasibility research was claimed.",
"LUM-2021-005": "This project made the ORRERY datapath portable between two foundries' 12/16nm processes through an abstraction of SRAM and standard cells, so that one design closes timing on both without per-process redesign. FY2021 work reached a 9% timing penalty against native designs. This year the team refined the SRAM interface constraints and characterised both processes with a common statistical timing model, cutting the penalty to 6%. R&D ended in December 2021. The production port of ORRERY products to the second foundry was routine engineering and excluded.",
"LUM-2022-008": "This exploratory project asks whether memory attached over CXL, an interconnect standard building on PCIe 5.0, could stream neural-network weights to accelerators within latency budgets, potentially relieving on-package memory capacity. Published CXL memory-expansion studies focused on databases and general servers, reporting latencies of 170-250 ns. This year the team built an FPGA prototype of a CXL memory-expansion controller with an accelerator traffic generator, measuring average latency within budget but tail latency spikes over 1 us under mixed traffic. Prefetch hints are being explored. The work continues into FY2023.",
"LUM-2022-007": "This project tested whether reinforcement-learning approaches to macro placement, published in 2021 for large processor floorplans, could improve floorplans of Lumarch's NPU and CPU blocks. The uncertainty was whether such methods transfer to smaller designs with tight analogue and SRAM constraints. The team reimplemented a published approach, trained it on 30 Lumarch floorplans and compared results with human experts on six blocks. RL placements were 4-11% worse in wirelength and timing than human floorplans. The study closed in FY2022 with a negative result, documented for future reference.",
"LUM-2020-013": "This feasibility project asked whether a 60 GHz radar could detect stationary people by breathing at under 5 mW average. By FY2021 breathing detection reached 2 metres at 4.6 mW. This year the team improved the chirp schedule and the classifier's rejection of fans and curtains, extending breathing detection to 2.5 metres at 4.1 mW with 95% accuracy over 600 trials in five rooms. The feasibility study closed in FY2022, and the findings were passed to product planning, which was excluded from the claim.",
"LUM-2022-006": "This project developed statistical timing models for near-threshold operation of a 5nm standard-cell library, which foundries characterised only at nominal voltages. Near threshold, cell delays vary greatly with local variation, so conventional corner-based timing is either unsafe or far too pessimistic. The team characterised 180 cells at four voltages with Monte Carlo simulation calibrated to foundry test-chip data, and built statistical models that reduced timing pessimism by 23% while remaining safe on silicon test structures. The project completed in FY2022.",
"LUM-2021-012": "This BASTION project protected neural-network weights used by edge NPUs by streaming them through a lightweight cipher between flash and the NPU. In FY2021 simulation showed a 7% throughput penalty, against a 5% target. This year the team pipelined the cipher with weight decompression and added a small key-stream buffer, cutting the penalty to 3% on silicon test structures across the reference networks, with keys derived from the BASTION SRAM PUF. R&D ended in December 2021. Product integration was excluded.",
"LUM-2022-009": "This project developed foveated compression for the display link in smart glasses, sending full detail only where the eye is looking, to cut link power. Published foveated rendering reduced GPU load but not link power in low-power glasses, where the link and display driver dominate. The team designed a compression scheme with eye-tracking input and tested it with 15 users, reducing link bandwidth by 62% without perceptible artefacts. The main uncertainty was latency between eye movement and region update. The project completed in FY2022.",
}

def _o2():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - mixed-precision (4/8-bit) neural processing unit for edge vision at 12nm",
        dates="Started July 2020. FY2022 phase: accumulator and control redesign (July-December 2021), FPGA emulation with silicon-calibrated models (January-April 2022), second test chip taped out May 2022. Results expected in FY2023.",
        people=[P["ramanathan"], P["ferreira"], P["abernethy"]],
        baseline_facts=[
            "Published mixed-precision accelerators showed 2-3x gains on selected layers and 1-5% mAP losses on detectors at 4 bits.",
            "Lumarch's first ORRERY-2 silicon (FY2021) reached 5.9 TOPS/W against a projected 7.4 TOPS/W, because of clock-tree and control power.",
            "FY2021 silicon showed accumulator overflow in 4-bit layers with large channel counts, causing up to 4% mAP loss on two of three detectors.",
            "Accumulators were 20 bits throughout the array; widening all of them would cost about 9% area.",
            "Structured sparsity on ORRERY-2 silicon gave 1.85x at 8-bit, and near-memory accumulation saved 42% of activation movement.",
            "Lumarch's FOXGLOVE compiler reached 74% average utilisation on ORRERY targets by February 2022.",
        ],
        advance_facts=[
            "8 TOPS/W on edge vision networks at 12nm.",
            "Under 1% mAP loss on detectors with most compute at 4 bits.",
            "Overflow-free 4-bit operation without widening every accumulator.",
        ],
        uncertainties=[
            ("Whether selective accumulator widening plus per-channel shift scaling would eliminate overflow across real networks.", "Overflow depends on network statistics after training; whether a static widening map would cover all networks was unknown."),
            ("Whether overflow-aware training could keep accuracy when scaling constraints are added.", "Constraints reduce the representable range and may cost accuracy."),
            ("Whether a microcoded controller and rebalanced clock tree would recover the 1.5 TOPS/W lost to control and clock power.", "Control power on silicon had exceeded models once already."),
        ],
        work_chronology=[
            ("August 2021", "Profiled accumulator ranges over 40 networks using silicon saturation counters.", "Overflow risk confined to layers with more than 256 input channels."),
            ("October 2021", "Designed selective 22-bit accumulators for channel-reduction paths plus per-channel shift scaling.", "Area overhead 2.5% versus 9% for full widening."),
            ("November 2021", "Implemented overflow-aware quantisation-aware training with the FOXGLOVE team.", "Detector mAP loss 0.9% in simulation."),
            ("January 2022", "Replaced hard-wired sequencing with a microcoded controller and rebalanced the clock tree.", "Post-layout control and clock power down 38%."),
            ("March 2022", "FPGA emulation with silicon-calibrated power models across ten networks.", "Projected 8.1 TOPS/W."),
            ("May 2022", "Second ORRERY-2 test chip taped out.", "Taped out."),
        ],
        outcome_and_boundary=[
            "The overflow and power problems were understood and addressed in design; silicon proof is outstanding at year end.",
            "Second-silicon results in FY2023 will decide whether the targets are met.",
            "Orrery 2 product planning, customer sampling and production test development are excluded.",
        ],
    )

def _tarn64():
    return dict(
        field="Computer science and electronic engineering: processor microarchitecture - RISC-V RV64 application core with vector unit and coherent memory ordering",
        dates="Started September 2019. FY2022 phase: first-silicon bring-up (September-November 2021), coherence fault diagnosis (December 2021 to February 2022), redesign and second tape-out (June 2022).",
        people=[P["pennant"], P["zhou"]],
        baseline_facts=[
            "The RISC-V vector extension 1.0 was ratified in November 2021.",
            "Published open RISC-V vector implementations reached under 50% lane utilisation on DSP kernels.",
            "Lumarch's FY2021 four-bank register-file design predicted 2.1x the reference efficiency; the first chip was taped out in June 2021.",
            "Published RISC-V memory-model work focused on scalar cores; ordering between vector and scalar accesses was less explored in hardware.",
            "Lumarch's formal framework had proven the scalar pipeline but not the memory system.",
        ],
        advance_facts=[
            "2x vector throughput per mm2 of published open implementations on silicon.",
            "Correct ordering between vector and scalar memory accesses without large performance loss.",
            "RVV 1.0 compliance on silicon.",
        ],
        uncertainties=[
            ("What caused stale vector loads under stress, and whether it was a design or specification issue.", "The interaction of vector load queues, store buffers and L2 is complex and the fault was intermittent."),
            ("Whether load-store ordering could be fixed without serialising vector and scalar accesses.", "Serialisation would erase much of the performance gain."),
            ("Whether the fix could be verified formally before second tape-out.", "Memory-system proofs were new to the framework."),
        ],
        work_chronology=[
            ("September 2021", "Bring-up and benchmark runs.", "Kernels within 5% of model; 2.1x efficiency before stress testing."),
            ("December 2021", "Memory-system stress tests.", "Stale vector loads in 1 of 10^7 operations when a scalar store to the same line was in flight."),
            ("January 2022", "Root-cause analysis with on-chip trace.", "Vector load queue bypassed the store buffer's address check under one L2 replay condition."),
            ("February 2022", "Software workaround with fences.", "15% performance loss; 2.0x efficiency."),
            ("April 2022", "Redesigned ordering logic with targeted address checks and proved it with a bounded memory-model check.", "No ordering violations found; 1% performance cost in simulation."),
            ("June 2022", "Second test chip taped out.", "Taped out."),
        ],
        outcome_and_boundary=[
            "Efficiency target met with a fault; coherent ordering fix not yet proven on silicon.",
            "Second silicon in FY2023 will decide the outcome.",
            "Product integration and software ecosystem work are excluded.",
        ],
    )

def _pq():
    return dict(
        field="Computer science and electronic engineering: hardware security - masked (side-channel-protected) hardware for lattice-based post-quantum cryptography",
        dates="Started September 2020. FY2022 phase: masking design (July-November 2021), FPGA implementation and TVLA (December 2021 to May 2022), analysis of conversion leakage (June 2022). Continues into FY2023.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "NIST's third-round lattice finalists (July 2020) were the leading candidates; final selections were announced in July 2022.",
            "Published masked implementations of lattice schemes (2020-2021) were mainly software, with high overhead; masked hardware results were scarce.",
            "Lumarch's FY2021 shared NTT unit met throughput (key encapsulation in 4.1 ms equivalent) but leaked first-order after 50,000 traces.",
            "FY2021 analysis located leakage in modular reduction and coefficient loading and estimated two-share arithmetic masking at 2.2x area.",
            "Conversion between arithmetic and Boolean masking, needed for compression and rounding steps, was known from 2020-2021 papers to be costly and leakage-prone.",
        ],
        advance_facts=[
            "No first-order leakage at 10 million traces for the full key encapsulation.",
            "Area under 2.5x the unprotected design.",
            "Throughput still within 10 ms per key exchange.",
        ],
        uncertainties=[
            ("Whether arithmetic masking of NTT and reduction would remove leakage in hardware.", "Glitches can break masking in hardware even when it is correct in software."),
            ("How to perform arithmetic-to-Boolean conversion securely and cheaply.", "Published conversions were either slow or had subtle leaks."),
            ("Whether algorithm changes from NIST's selection would affect the design.", "Final parameters were not fixed until July 2022."),
        ],
        work_chronology=[
            ("September 2021", "Designed two-share masked NTT and reduction with register barriers from BASTION-1.", "Area 2.2x."),
            ("November 2021", "Masked coefficient loader.", "Simulated leakage removed."),
            ("February 2022", "TVLA on FPGA (5 million traces).", "No NTT leakage; new leak at about 1 million traces in the compression step."),
            ("April 2022", "Localised leak in arithmetic-to-Boolean conversion.", "Glitch in the carry chain."),
            ("June 2022", "Evaluated table-based and bit-sliced conversion alternatives.", "Bit-sliced option chosen for FY2023."),
        ],
        outcome_and_boundary=[
            "NTT leakage removed; conversion leakage open.",
            "FY2023 work moves to a fixed algorithm set after NIST's selection.",
            "No product work took place.",
        ],
    )

def _phy():
    return dict(
        field="Electronic engineering: high-speed interconnect - energy-efficient die-to-die physical interface for chiplets on organic package substrate",
        dates="Started January 2022 (FY2022, first year). Channel modelling and architecture January-March 2022; realignment to UCIe 1.0 April 2022; circuit design and test-chip tape-out June 2022. Measurement in FY2023.",
        people=[P["anyanwu"], P["grabowski"], P["brandauer"]],
        baseline_facts=[
            "Published high-bandwidth die-to-die links in 2021 used silicon interposers or embedded bridges to reach very dense wiring at 0.3-0.5 pJ/bit.",
            "Parallel interfaces for standard organic substrates (the Bunch-of-Wires proposal and similar) were published at lower data rates, around 4-8 GT/s per lane.",
            "UCIe 1.0 (March 2022) specified standard and advanced package options, with standard-package data rates up to 16 GT/s, but no published silicon yet.",
            "Organic substrates have higher loss and crosstalk than silicon interposers; clock-forwarded receivers need per-lane deskew at high rates.",
            "Lumarch's RF team had built low-power radios and fast synthesisers but no multi-gigabit links.",
        ],
        advance_facts=[
            "16 GT/s per lane on standard organic substrate at under 0.5 pJ/bit, matching interposer-class energy without an interposer.",
            "Bit error rate under 1e-15 without forward error correction.",
            "Compliance with the UCIe 1.0 standard-package specification.",
        ],
        uncertainties=[
            ("Whether crosstalk in dense organic-substrate routing would allow 16 GT/s without equalisation that breaks the energy budget.", "Crosstalk depends on the specific substrate stack-up and routing, which had to be modelled and measured."),
            ("Whether clock-forwarding jitter could be kept low enough at 16 GT/s.", "Forwarded-clock jitter tolerance at this rate on organic substrate was not published."),
            ("Whether per-lane deskew could be calibrated within the UCIe link-training sequence.", "Calibration time budgets are tight."),
        ],
        work_chronology=[
            ("January 2022", "Modelled organic substrate channels with full-wave simulation.", "Crosstalk at -24 dB at 8 GHz between adjacent lanes."),
            ("February 2022", "Bunch-of-Wires-style architecture study.", "12 GT/s feasible within energy budget."),
            ("April 2022", "Realigned to UCIe 1.0 standard package.", "Lane mapping and link training adopted."),
            ("May 2022", "Designed clock-forwarded transmitter, receiver and per-lane deskew.", "Simulated 16 GT/s at 0.48 pJ/bit with marginal eye at worst crosstalk."),
            ("June 2022", "Test chip taped out.", "Taped out."),
        ],
        outcome_and_boundary=[
            "Design complete; the speed target is marginal in simulation.",
            "Silicon measurement in FY2023 will show whether crosstalk and jitter allow 16 GT/s.",
            "No product work took place.",
        ],
    )

def _sparse():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - structured (2:4) weight sparsity co-designed with training for neural processing units",
        dates="Started October 2019. FY2022 phase: silicon characterisation July-October 2021. R&D ended October 2021 at gate G3.",
        people=[P["ferreira"], P["ramanathan"]],
        baseline_facts=[
            "Published sparse accelerators gained significantly only above about 70% unstructured sparsity.",
            "Lumarch's FY2020 unstructured approach gave 1.4x at 50%.",
            "FY2021 2:4 structured sparsity with fine-tuning reached 1.9x in simulation with 0.4% accuracy loss and 6% area.",
            "The sparse datapath was built into the December 2020 ORRERY-2 test chip, and functional checks passed in June 2021.",
            "Interaction with 4-bit mode had been simulated at 1.8x.",
        ],
        advance_facts=[
            "At least 1.8x speed and energy gain at 2:4 sparsity on silicon.",
            "Accuracy loss under 0.5%.",
            "Area overhead under 10%.",
        ],
        uncertainties=[
            ("Whether silicon would show the simulated speed-up with real memory timing.", "Index fetches could stall on silicon."),
            ("Whether energy gains match speed gains.", "Leakage and control power do not scale with sparsity."),
            ("Whether the 4-bit sparse mode works on all networks.", "Corner cases in mixed modes."),
        ],
        work_chronology=[
            ("July 2021", "Characterised sparse mode on 30 ORRERY-2 parts across twelve networks.", "1.85x speed at 8-bit."),
            ("August 2021", "4-bit sparse mode.", "1.78x speed."),
            ("September 2021", "Energy measurements.", "1.7x energy gain at 8-bit."),
            ("October 2021", "Accuracy validation.", "0.4% average loss."),
            ("October 2021", "Gate G3 review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 1.85x speed at 2:4 sparsity with 0.4% loss and 6% area on silicon.",
            "R&D ended in October 2021.",
            "Customer training tooling was excluded.",
        ],
    )

def _fox():
    return dict(
        field="Computer science: compilers for machine-learning accelerators - hybrid analytic and learned cost models for NPU schedule search",
        dates="Started September 2019. FY2022 phase: learned cost-model correction (July-November 2021), mixed-precision and sparsity search (December 2021 to January 2022). R&D ended February 2022.",
        people=[P["aldous"], P["ferreira"]],
        baseline_facts=[
            "Published ML compilers used auto-tuning with hardware in the loop or analytic models for fixed dataflows.",
            "Lumarch's FY2021 analytic-model-guided search reached 68% average utilisation on 40 networks, above expert hand schedules (64%).",
            "The analytic model mis-predicted irregular layers by up to 20%.",
            "ORRERY-1 and ORRERY-2 silicon provided thousands of measured layer timings for model training.",
            "Learned cost models had been published for GPU compilers, not for small reconfigurable NPUs.",
        ],
        advance_facts=[
            "Over 70% average utilisation automatically.",
            "Cost model within 10% across layer types.",
            "Support for mixed precision and sparsity in the search.",
        ],
        uncertainties=[
            ("Whether a learned correction trained on limited silicon data would generalise to new layer shapes.", "Few thousand samples may not cover the space."),
            ("Whether adding precision and sparsity choices would explode search time.", "The space grows multiplicatively."),
            ("Whether the hybrid model would remain stable for ORRERY-2's microcoded controller.", "Controller behaviour changed between generations."),
        ],
        work_chronology=[
            ("August 2021", "Collected 4,000 measured layer timings from ORRERY-1 and ORRERY-2.", "Dataset complete."),
            ("October 2021", "Trained a gradient-boosted correction to the analytic model.", "Mis-prediction under 8% on held-out shapes."),
            ("December 2021", "Extended search to precision and sparsity choices with pruning.", "Compile time under 10 minutes."),
            ("January 2022", "Evaluated on 40 networks.", "74% average utilisation."),
            ("February 2022", "Final review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 74% average utilisation and under 8% model error.",
            "R&D ended in February 2022.",
            "SDK packaging was excluded.",
        ],
    )

def _qat():
    return dict(
        field="Computer science: machine learning - quantisation-aware training for 4-bit object-detection networks on integer accelerators",
        dates="Started September 2021 (FY2022, first year). Method development and evaluation through June 2022. Continues into FY2023.",
        people=[P["aldous"], P["abernethy"]],
        baseline_facts=[
            "Published 4-bit quantisation methods in 2020-2021 (learned step size and similar) achieved near-lossless classification but lost 2-4% mAP on compact object detectors.",
            "Detectors are especially sensitive in the first and last layers and in feature-pyramid connections, where ranges vary widely.",
            "Published methods assumed ideal accumulators, while ORRERY-2 has limited accumulator widths.",
            "Lumarch's ORRERY-2 work had shown overflow-aware training reducing 4-bit losses to 0.9% mAP in simulation for one configuration.",
            "Per-layer precision choice was typically manual in published work.",
        ],
        advance_facts=[
            "Under 1% mAP loss on three detectors with most compute at 4 bits.",
            "Automatic per-layer precision selection.",
            "Training constraints matching hardware accumulators.",
        ],
        uncertainties=[
            ("Whether learned step-size quantisation could be combined with hardware overflow constraints without loss.", "Constraints may conflict with optimal step sizes."),
            ("How to calibrate ranges in feature-pyramid connections.", "Multi-scale features have different ranges that a shared scale cannot fit."),
            ("Whether automatic layer selection could match expert choices.", "Sensitivity metrics may not predict mAP impact."),
        ],
        work_chronology=[
            ("October 2021", "Implemented learned step-size quantisation with per-channel ranges.", "2.8% mAP loss at full 4-bit."),
            ("December 2021", "Added overflow-aware constraints.", "Loss unchanged; overflow removed."),
            ("February 2022", "Developed sensitivity-based layer selection.", "Kept 30% of compute at 8 bits."),
            ("April 2022", "Evaluated on three detectors.", "1.6% average mAP loss."),
            ("June 2022", "Analysed residual loss.", "Feature-pyramid connections responsible for 60%."),
        ],
        outcome_and_boundary=[
            "1.6% loss achieved; 1% target not yet met.",
            "Feature-pyramid range calibration continues in FY2023.",
            "Customer-facing tooling is excluded.",
        ],
    )

def _aov():
    return dict(
        field="Electronic engineering and computer vision: always-on person detection pipeline under 1 mW combining sensor readout and NPU inference",
        dates="Started August 2021 (FY2022, first year). Pipeline design and measurement through June 2022. Continues into FY2023.",
        people=[P["ferreira"], P["vanleeuwen"]],
        baseline_facts=[
            "Published always-on vision systems in 2021 ran at several milliwatts, or under 1 mW only at very low resolution with poor accuracy.",
            "Image sensor readout and memory wake-ups often dominate power in always-on cameras, more than inference.",
            "Lumarch's FY2019 person-detection network reached 84% at 1.8 mW on an MCU; ORRERY-1 runs it far more efficiently.",
            "Lumarch's FY2017 motion-detection work used sparse pixel sampling at 85 uW.",
            "Cascaded detectors (cheap first stage, accurate second stage) were published, but not power-optimised end to end.",
        ],
        advance_facts=[
            "Continuous person detection at under 1 mW total system power.",
            "Detection accuracy at least 90%.",
            "2 frames per second minimum.",
        ],
        uncertainties=[
            ("Whether a tiny first-stage network could reject most frames cheaply without missing people.", "The trade-off between first-stage size and miss rate was unknown."),
            ("Whether sensor readout power could be cut by windowed and binned readout without hurting accuracy.", "Accuracy at reduced readout was not characterised."),
            ("Whether memory wake-up energy could be reduced enough.", "SRAM wake-up costs were not well characterised at these duty cycles."),
        ],
        work_chronology=[
            ("September 2021", "Built the pipeline on an ORRERY-1 derivative board.", "Functional."),
            ("November 2021", "Trained a 6K-parameter first-stage network.", "Rejects 88% of empty frames with 1% misses."),
            ("February 2022", "Measured system power.", "1.4 mW at 2 fps."),
            ("April 2022", "Power breakdown.", "Sensor interface 42%, memory wake-ups 31%, inference 27%."),
            ("June 2022", "Designed binned readout and retained-SRAM scheme.", "Predicted 0.9 mW."),
        ],
        outcome_and_boundary=[
            "1.4 mW achieved at 91% detection; target not yet met.",
            "Readout and memory changes will be tested in FY2023.",
            "Camera product integration is excluded.",
        ],
    )

def _vit():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - feasibility of vision transformers on an integer edge NPU",
        dates="Started November 2021; completed June 2022, all within FY2022.",
        people=[P["ferreira"], P["abernethy"], P["aldous"]],
        baseline_facts=[
            "Vision transformers, published in 2020, match or beat CNNs on many image tasks and smaller variants appeared in 2021.",
            "Transformers need softmax and layer normalisation, which use exponentials, division and wide dynamic range.",
            "Integer-only transformer methods published in 2021 approximated these functions but lost about 2-3% accuracy.",
            "Edge NPUs, including Lumarch's ORRERY-2, were designed for convolutions and simple activation functions.",
            "Lumarch had no data on how transformer workloads would map onto ORRERY.",
        ],
        advance_facts=[
            "Establish whether small vision transformers can run efficiently on ORRERY-2, and if not, why.",
            "Quantify accuracy of integer approximations on Lumarch's reference tasks.",
            "Define the hardware changes needed for transformer support.",
        ],
        uncertainties=[
            ("Whether softmax and layer normalisation could be mapped onto the ORRERY-2 array.", "The array has no exponential or division units; workarounds were untested."),
            ("Whether integer approximations would preserve accuracy on edge tasks.", "Published results were on larger models."),
            ("What utilisation attention would achieve on a convolution-oriented dataflow.", "Attention's memory pattern is different."),
        ],
        work_chronology=[
            ("December 2021", "Compiled two small vision transformers with FOXGLOVE.", "Matrix multiplies mapped at 72% utilisation."),
            ("February 2022", "Profiled runtime.", "Softmax and layer normalisation on host CPU took 70% of runtime; overall NPU utilisation 9%."),
            ("April 2022", "Implemented published integer approximations.", "2.4% accuracy loss."),
            ("May 2022", "Analysed attention memory traffic.", "Activation traffic 3x that of comparable CNNs."),
            ("June 2022", "Wrote requirements for a new NPU generation.", "ORRERY-3 uncertainties defined."),
        ],
        outcome_and_boundary=[
            "Conclusion: ORRERY-2 cannot run vision transformers efficiently; new hardware is required.",
            "The study completed in June 2022 and defined ORRERY-3.",
            "No product work took place.",
        ],
    )

def _isp():
    return dict(
        field="Computer science and electronic engineering: computational imaging - quantised spatio-temporal neural denoising on an edge NPU replacing ISP stages",
        dates="Started September 2020. FY2022 phase: temporal denoising and quantisation-aware training (July 2021 to February 2022). R&D ended March 2022.",
        people=[P["ferreira"], P["ramanathan"]],
        baseline_facts=[
            "Fixed-function ISPs degrade badly below 1 lux; published neural denoisers ran at hundreds of milliwatts.",
            "Lumarch's FY2021 spatial denoiser on ORRERY-1 gave 1.2 dB SNR gain at 0.1 lux at equal power.",
            "FY2021 4-bit quantisation caused banding artefacts.",
            "Temporal denoising needs a previous frame, which costs memory bandwidth.",
            "Lumarch's raw dataset had 12,000 image pairs from three sensors.",
        ],
        advance_facts=[
            "2 dB SNR improvement at 0.1 lux at equal power.",
            "No visible banding at mixed 4/8-bit.",
            "Real-time 1080p at 30 fps.",
        ],
        uncertainties=[
            ("Whether a compressed previous-frame buffer would retain enough detail for temporal denoising.", "Compression artefacts could be amplified."),
            ("Whether a banding penalty in training would remove 4-bit artefacts.", "Untested approach."),
            ("Whether power would stay equal to the ISP stages.", "Temporal processing adds bandwidth."),
        ],
        work_chronology=[
            ("August 2021", "Added temporal denoising with a 4:1 compressed frame buffer.", "Floating-point gain 3.1 dB."),
            ("October 2021", "Quantisation-aware training with banding penalty.", "No banding at mixed precision."),
            ("December 2021", "Measured on ORRERY test system.", "2.0 dB at 0.1 lux at equal power."),
            ("February 2022", "Blind visual test with 12 viewers.", "No visible banding reported."),
            ("March 2022", "Final review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 2.0 dB gain at equal power without banding.",
            "R&D ended in March 2022.",
            "Camera product tuning was excluded.",
        ],
    )

AIF = {
    "LUM-2021-001": _o2(), "LUM-2020-001": _tarn64(), "LUM-2021-002": _pq(), "LUM-2022-001": _phy(),
    "LUM-2020-002": _sparse(), "LUM-2020-003": _fox(), "LUM-2022-002": _qat(), "LUM-2022-003": _aov(),
    "LUM-2022-005": _vit(), "LUM-2021-003": _isp(),
}

_EXTRA = {
"LUM-2020-002": " The main remaining uncertainty at the start of the year was whether index fetches would stall the array on silicon; measurements showed no stalls at either precision.",
"LUM-2020-003": " The learned correction is retrained automatically whenever new silicon data arrives.",
"LUM-2022-002": " The work is led by Dr Benedikt Aldous with Dr Ruth Abernethy.",
"LUM-2021-004": " The main uncertainty this year was protecting non-linear activation and pooling units, which checksums cannot cover, without duplicating the whole datapath. Range checks on outputs covered most cases cheaply.",
"LUM-2022-004": " The models are being used to plan the CANTILEVER PHY's package routing, and the remaining question is whether power-network resonances can be captured with the same reduced-order approach.",
"LUM-2021-009": " The main uncertainty this year was whether the receiver could resynchronise within each wake slot after its calibration was stored rather than repeated.",
"LUM-2021-005": " The main uncertainty this year was whether the common statistical timing model could represent both processes' SRAM timing accurately enough. Measurements on test structures from both foundries confirmed it.",
"LUM-2022-008": " The work runs ahead of the expected datacentre programme and is exploratory. Its findings will inform whether CXL memory has a role in inference systems.",
"LUM-2022-007": " The main uncertainty was whether training on a small set of Lumarch floorplans could generalise, which the results showed it could not at this scale.",
"LUM-2020-013": " The main uncertainty this year was whether the classifier could reject moving fans and curtains while keeping breathing detection at the longer range, which the revised chirp schedule made possible. Accuracy was measured against camera-based ground truth.",
"LUM-2022-006": " The main uncertainty was whether the statistical models would stay safe across process variation on silicon, which was checked against 40 test-structure dies. The models are now used in Lumarch's near-threshold timing sign-off for future 5nm designs.",
"LUM-2021-012": " The main uncertainty this year was hiding the cipher's latency within the weight-fetch pipeline without adding buffering that would erase the area budget. Pipelining with decompression, which already buffers weights, solved this with under 2% extra area.",
"LUM-2022-009": " Eye-to-update latency was kept under 9 ms by predicting saccade end points from tracker data, which was the key step. Users did not notice the reduced periphery in reading and video tests.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

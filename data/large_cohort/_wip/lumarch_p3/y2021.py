from ppl import P

CONTEXT = (
    "FY2021 runs from 1 July 2020 to 30 June 2021. For Lumarch Semiconductor Ltd, the Bristol fabless chip designer and "
    "UK subsidiary of Lumarch Group plc, this was the year of the edge AI demand surge. Smart cameras, driver monitoring "
    "and consumer devices with on-device machine learning drove orders for Orrery chips (based on the ORRERY-1 NPU) far "
    "above plan, and revenue rose by about 30%. The global chip shortage brought allocation and price rises. Headcount "
    "reached about 4,100 (about 2,870 in R&D), with about 580 net R&D hires. A Manchester site opened for verification "
    "and the FOXGLOVE compiler team, Dr Chidi Anyanwu joined to study chiplets, and a second-source foundry programme "
    "began under shortage pressure. ORRERY-2, a mixed-precision NPU led technically by Dr Joaquim Ferreira, became the "
    "largest project; ORRERY-1 and BASTION-2 completed; BASTION-PQ began work on post-quantum cryptography hardware "
    "after NIST's third-round announcement. Many product derivatives were developed, but work on variants with no new "
    "technological uncertainty is excluded at source under the gate G3 rule. The claim is a large-company RDEC claim "
    "at 13%, prepared by the R&D Tax Manager, Imran Sadiq, under the Head of Tax, Gwen Harcourt, with Thornleigh Tax "
    "LLP. Staff costs are allocated from the engineering time-recording system, the method agreed with the Customer "
    "Compliance Manager in November 2019 and unchanged this year. R&D ends at G3."
)

ERA = ("FY2021 (2020-21): use edge AI, TinyML, int8 and mixed-precision (4/8-bit) quantisation, structured sparsity "
       "(N:M patterns), MLIR, RISC-V vector extension (draft 0.10 / 1.0 release candidate), NIST post-quantum round 3 "
       "(July 2020) finalists, ISO 26262 for AI accelerators, chip shortage, COVID-19 remote working. Avoid: LLMs or "
       "ChatGPT, generative AI, chiplets/UCIe products (UCIe is 2022), ratified RVV 1.0 (November 2021), FIPS 203/204, "
       "'agentic'.")

OV = {
"LUM-2021-001": "ORRERY-2 is Lumarch's second-generation edge NPU, designed for camera and automotive vision at 12nm. Building on ORRERY-1, which reached 2.6 TOPS/W at int8 on 22nm FD-SOI, it targets 8 TOPS/W by letting each layer run at 4-bit or 8-bit precision, adopting near-memory accumulation and 2:4 structured sparsity from sister projects. Published mixed-precision accelerators achieved two to three times gains only on selected layers and often lost accuracy on detection networks. Starting in July 2020, the Cambridge team designed a precision-scalable MAC array and per-channel scaling, taped out a test chip in December 2020 and measured it from April 2021. Efficiency reached 5.9 TOPS/W, but 4-bit layers caused accumulator overflow on some object-detection networks, cutting accuracy by up to 4% mAP. The project continues into FY2022 and is the largest in the FY2021 claim.",
"LUM-2019-001": "ORRERY-1, Lumarch's first digital neural processing unit, completed this year. It targeted 2 TOPS/W at int8 on 22nm FD-SOI with over 70% utilisation on both standard and depthwise convolutions, against published MCU-class accelerators at 0.5-1.5 TOPS/W with poor depthwise performance. The reconfigurable-dataflow test chip, taped out in March 2020, arrived in August 2020 and was brought up partly with remotely operated rigs. Measurements on 60 parts showed 2.6 TOPS/W at 0.6 V and 71% average depthwise utilisation across twelve reference networks, bit-exact with the int8 reference. A firmware-loaded scheduling change resolved an early utilisation shortfall on two networks. R&D ended in December 2020 at gate G3. Production of the Orrery chips and customer model enablement were excluded.",
"LUM-2020-001": "TARN-64 is a 64-bit RISC-V application core with an eight-lane vector unit implementing the draft RISC-V V extension, aiming for twice the vector efficiency per mm2 of published open implementations. In FY2020 the performance model predicted 1.8 times, but chaining of dependent vector operations and masked operations stalled the pipeline. This year the team redesigned the vector register file into four banks with per-bank read ports, allowing chained operations to proceed in parallel, and reworked mask handling to match draft 0.10 and the 1.0 release candidate. Updated modelling predicted 2.1 times the reference efficiency. The design was verified with the TARN formal framework for the scalar pipeline and simulation for the vector unit, and taped out in June 2021.",
"LUM-2020-002": "This ORRERY project exploits weight sparsity in the NPU dataflow. In FY2020, unstructured sparsity at 50% gave only a 1.4 times speed-up because of load imbalance and index decoding. This year the team adopted a 2:4 structured pattern (two non-zero weights in every group of four), which keeps work balanced across MAC units and needs only two-bit indices, and co-designed it with training: networks are pruned to the pattern and fine-tuned. In simulation of the ORRERY-2 array, speed-up reached 1.9 times with 0.4% average accuracy loss and 6% area overhead. The sparse datapath was included in the December 2020 ORRERY-2 test chip, and early silicon checks confirmed function; full characterisation follows in FY2022.",
"LUM-2020-003": "This FOXGLOVE project builds a graph compiler that maps neural networks onto ORRERY's reconfigurable dataflow. In FY2020 an MLIR-based heuristic compiler reached 58% average utilisation, below expert hand schedules at 64%. This year the Manchester team built an analytic cost model of ORRERY, validated against ORRERY-1 silicon, and a search over tiling, mode and fusion choices guided by the model. Average utilisation rose to 68% across 40 reference networks, exceeding hand schedules for the first time, with compile times under ten minutes. The cost model still mis-predicted layers with irregular shapes by up to 20%. Work continues into FY2022.",
"LUM-2019-002": "BASTION-2, which developed a secure element resistant to multi-spot laser and EM fault injection, completed this year. FY2019 silicon resisted single-spot attacks but two-spot attacks succeeded in 3% of attempts; FY2020 distributed glitch detectors and infective computation cut this to 0.05%, with remaining successes exploiting a detector reset window. This year the team redesigned detector reset so that detectors are never all resetting at once and implemented it as a metal revision. Measured in October and November 2020, the chip resisted 2.5 million two-spot attempts with no successful exploitation and had a false-alarm rate within target. R&D ended in November 2020; evaluation by an external certification laboratory was excluded.",
"LUM-2021-003": "This ORRERY project investigates whether a small neural network running on the NPU can replace stages of a fixed-function image signal processor (ISP), especially denoising, to improve low-light image quality in smart cameras at the same power. Published neural denoisers ran on GPUs or mobile NPUs at hundreds of milliwatts, while fixed-function ISPs struggle below 1 lux. This year the team trained compact denoising networks on raw sensor data, quantised them to 8 and 4 bits, and mapped them onto an ORRERY-1 test system replacing the ISP's spatial and temporal noise filters. At 0.1 lux the network improved signal-to-noise ratio by 1.2 dB at equal power, against a 2 dB target. Work continues into FY2022.",
"LUM-2021-002": "BASTION-PQ develops hardware for post-quantum cryptography: lattice-based key encapsulation and signatures among the NIST round-3 finalists announced in July 2020, which are expected to replace RSA and elliptic-curve methods threatened by future quantum computers. The aim is to fit these algorithms in a secure element with side-channel protection. Published hardware was either unprotected or very large. This year the Edinburgh team designed a number-theoretic transform (NTT) unit for polynomial multiplication shared by both algorithms, met the throughput target on FPGA, and ran side-channel tests showing first-order leakage after 50,000 traces. Masking of polynomial arithmetic is the FY2022 focus.",
"LUM-2021-004": "This ORRERY project develops an NPU variant for driver-monitoring cameras that meets ISO 26262 ASIL-B without duplicating the whole accelerator. Published safety approaches for AI accelerators used full duplication or lockstep, doubling area and power. Lumarch's approach uses algorithm-based fault tolerance: checksums computed alongside matrix operations detect errors in MAC results, plus protected memories. This year the team implemented checksum units for the ORRERY array, built a fault-injection campaign on emulation, and reached 94% single-point fault coverage at 9% overhead, below the 97% goal, with gaps in activation functions and pooling. Work continues into FY2022.",
"LUM-2020-004": "This ORRERY project placed digital accumulation and activation units beside SRAM sub-arrays so that NPU partial results do not travel across the chip. In FY2020 post-layout simulation predicted a 46% reduction in activation movement energy at 8% area overhead, and a test macro was taped out in May 2020. Measured from September 2020 on 30 macros, the reduction was 42%, with no loss of SRAM read margin or retention across -40 to 105 C. The team judged this sufficient and the technique was adopted in ORRERY-2. R&D ended in December 2020.",
"LUM-2020-013": "This feasibility project asks whether a 60 GHz radar can detect stationary people by their breathing at under 5 mW average. In FY2020 the prototype detected presence at 3 metres but not breathing at the target power. This year the team implemented coherent integration of radar chirps and a small classifier on an ORRERY-1 evaluation board, separating breathing from fan and curtain motion. Breathing detection reached 2 metres at 4.6 mW, close to target, with 93% accuracy over 400 trials. Remaining work on range and false detections continues into FY2022. Customer integration is excluded.",
"LUM-2021-005": "During the chip shortage, Lumarch began qualifying a second foundry for ORRERY-based products. Routine porting is not R&D and is excluded, but one question was technological: whether the ORRERY datapath could be described through a process-portable abstraction of SRAM and standard cells so that one design closes timing on two different 12/16nm processes without per-process redesign. Published portability methods covered digital logic but not the tightly coupled near-memory SRAM. This year the team built the abstraction layer and a dual-process timing flow, reaching 9% timing penalty against native designs. The work continues into FY2022.",
"LUM-2021-009": "This feasibility project asks whether Wi-Fi 6 IoT nodes can reach under 1 mA average current using target wake time and a receiver limited to 20 MHz channels, so that battery devices can join home Wi-Fi directly. Published Wi-Fi IoT chips averaged several milliamps in typical use. This year the team built an FPGA-and-RF prototype implementing target-wake-time scheduling and a reduced-complexity 20 MHz receiver, measuring 1.3 mA average under a typical sensor traffic profile. Work on the receiver's wake-up energy continues into FY2022.",
"LUM-2021-006": "This feasibility project asked whether ORRERY-1 devices could personalise models on the device, for example adapting a keyword spotter to a user's voice from a few examples, without sending data to the cloud. Published on-device learning used phones with far more memory. The team implemented last-layer training with int8 forward passes and a small floating-point update buffer, within 2 MB. Personalisation from five examples per keyword raised accuracy for unusual accents from 81% to 92%. The study closed in FY2021, concluding that last-layer adaptation is feasible but full fine-tuning is not at this scale.",
"LUM-2019-003": "This TARN project built a formal framework proving that RISC-V cores implement the ISA exactly, including custom extensions. FY2020 abstraction and case-splitting brought most custom instructions within hours, but saturating multiply-accumulate instructions still timed out. This year Dr Mei-Lin Zhou's team developed a word-level abstraction of saturation logic, completing the full TARN-32 proof in under 30 hours in October 2020. The framework found three bugs that simulation had missed over the project's life. R&D ended in October 2020, and the framework is now used for TARN-64's scalar pipeline.",
"LUM-2020-012": "This ORRERY project developed a fast-transient digital LDO for NPU load steps of 200 mA, using predictive signals from the NPU scheduler. In FY2020 simulation showed 4.5% droop with prediction, and a test chip was taped out in June 2020. Measured from October 2020 on 40 parts, droop was 4.0% with prediction and 8.7% without, meeting the 5% target, with light-load efficiency better than an analogue LDO. The project completed in December 2020, and the regulator was adopted for ORRERY-2. Product integration was excluded.",
"LUM-2021-012": "This BASTION project develops protection of neural-network weights stored in and used by edge NPUs, since customers regard trained models as valuable intellectual property. Published approaches encrypted models at rest but decrypted them into memory in the clear, or cost large throughput penalties when decrypting on the fly. Lumarch's design streams weights through a lightweight cipher engine between flash and the NPU. This year the team designed the engine and its key handling with BASTION's PUF, and measured a 7% throughput penalty in simulation, against a 5% target. Work continues into FY2022.",
"LUM-2021-010": "This project developed on-chip silicon lifecycle monitoring: small sensors measuring transistor ageing and timing margin in the field so that devices can warn of wear-out before failure, increasingly requested by automotive and industrial customers. Published monitors existed but were large or needed calibration at test. Lumarch designed compact ring-oscillator and critical-path replica monitors with self-calibration and validated them with 3,000-hour accelerated ageing on 30 parts, tracking margin loss within 3 ps. The project completed in FY2021.",
"LUM-2021-007": "This project used a small neural network on an ORRERY-class NPU to adapt active noise cancellation filters to how earbuds fit each user's ear, because poor fit sharply reduces cancellation. Published adaptive ANC used classical algorithms that adapt slowly. The team trained a network to predict filter settings from in-ear microphone signals and tested it with 25 users, improving low-frequency cancellation by 6 dB on poorly fitting earbuds with adaptation within 300 ms. The project completed in FY2021; customer tuning was excluded.",
"LUM-2021-011": "This ORRERY project developed closed-loop dynamic voltage and frequency scaling that keeps NPU junction temperature within limits in small, passively cooled camera enclosures. Published DVFS policies relied on slow package sensors and caused throttling oscillations. The team used fast on-die sensors near the MAC array and a model-predictive controller tested in enclosures at 45 C ambient, keeping temperature within 2 C of the limit while losing only 6% throughput compared with 19% for the baseline policy. The project completed in FY2021.",
}

def _o2():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - mixed-precision (4/8-bit) neural processing unit for edge vision at 12nm",
        dates="Started July 2020 (FY2021, first year). Architecture July-September 2020; test chip taped out December 2020; silicon measured April-June 2021. Continues into FY2022.",
        people=[P["ramanathan"], P["ferreira"], P["vanleeuwen"]],
        baseline_facts=[
            "Published mixed-precision accelerators (2018-2020) supported per-layer bit-widths but showed two to three times gains only on selected layers and accuracy losses of 1-5% on detection networks at 4 bits.",
            "Published edge NPUs in mobile and camera products in 2020 reached about 2-5 TOPS/W at int8.",
            "Lumarch's ORRERY-1 (silicon measured September 2020) achieved 2.6 TOPS/W at int8 on 22nm FD-SOI with 71% depthwise utilisation.",
            "Lumarch's near-memory accumulation (42% activation movement saving) and 2:4 structured sparsity (1.9x in simulation) were available from sister projects.",
            "4-bit quantisation of detection networks was an open research area; published quantisation-aware training mostly evaluated classification, not detection.",
            "Accumulator width in precision-scalable MAC arrays trades area against overflow risk; published designs sized accumulators for worst-case 8-bit operation.",
        ],
        advance_facts=[
            "8 TOPS/W effective efficiency on edge vision networks at 12nm, about three times ORRERY-1.",
            "Per-layer 4/8-bit precision with under 1% mAP loss on object-detection networks versus int8.",
            "Integration of mixed precision with structured sparsity and near-memory compute in one array.",
        ],
        uncertainties=[
            ("Whether a precision-scalable MAC array could deliver near-ideal 4-bit throughput without large area overhead at 8 bits.", "Published designs showed large overheads; the balance depends on array organisation and wiring, which could only be determined by design."),
            ("What accumulator width and scaling scheme were needed to avoid overflow in 4-bit layers while keeping area low.", "Overflow depends on the statistics of real networks after quantisation, which had not been characterised for detection networks."),
            ("Whether 4-bit detection layers could keep accuracy within 1% mAP.", "Published 4-bit results on detection networks were inconsistent and mostly on larger models."),
            ("Whether sparsity and mixed precision would combine without reducing each other's gains.", "Interactions between the two in one datapath had not been studied."),
        ],
        work_chronology=[
            ("August 2020", "Designed a precision-scalable MAC array (one 8x8 or four 4x4 multiplies per unit) with per-channel scaling.", "Area overhead 11% at 8-bit versus a fixed 8-bit array."),
            ("October 2020", "Simulated ten reference networks including three object detectors.", "Projected 7.4 TOPS/W; accumulators sized at 20 bits."),
            ("December 2020", "Test chip taped out at 12nm.", "Taped out."),
            ("April 2021", "Silicon bring-up and efficiency measurements on 40 parts.", "5.9 TOPS/W average, below 7.4 projected because of clock-tree and control power."),
            ("May 2021", "Accuracy tests on detection networks with 4-bit layers.", "mAP loss up to 4% on two of three detectors."),
            ("June 2021", "Diagnosis using on-chip saturation counters.", "Accumulator overflow in 4-bit layers with large channel counts identified as the cause."),
        ],
        outcome_and_boundary=[
            "Efficiency of 5.9 TOPS/W achieved, well above ORRERY-1 but short of 8 TOPS/W; 4-bit accuracy target not met.",
            "Accumulator redesign and per-channel scaling changes are the FY2022 focus.",
            "Product derivatives built on ORRERY-1, and customer model enablement, are excluded.",
        ],
    )

def _o1():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - int8 digital neural processing unit with reconfigurable dataflow for microcontroller-class devices",
        dates="Started October 2018. FY2021 phase: silicon bring-up and characterisation August-December 2020. R&D ended December 2020 at gate G3.",
        people=[P["ramanathan"], P["ferreira"]],
        baseline_facts=[
            "Published MCU-class accelerators in 2020 reached about 0.5-1.5 TOPS/W at int8 with poor depthwise utilisation.",
            "Lumarch's FY2020 design used per-layer mode switching between weight-stationary and channel-parallel dataflows with a depthwise line buffer.",
            "FY2020 simulation predicted 68% depthwise utilisation and post-layout analysis projected 2.4 TOPS/W at 0.6 V.",
            "The test chip was taped out in March 2020 and remote bring-up rigs were built during lockdown.",
            "No published digital MCU-class NPU had demonstrated over 70% depthwise utilisation on silicon.",
        ],
        advance_facts=[
            "2 TOPS/W at int8 on silicon.",
            "Over 70% utilisation on depthwise and standard convolutions.",
            "Bit-exact int8 results on all reference networks.",
        ],
        uncertainties=[
            ("Whether silicon efficiency would match post-layout projections.", "Clock and leakage power at low voltage are often under-estimated."),
            ("Whether depthwise utilisation would exceed 70% with real memory timing.", "SRAM latency on silicon can differ from models."),
            ("Whether operation would be reliable across voltage and temperature with back-bias.", "Wide MAC arrays are sensitive to timing variation."),
        ],
        work_chronology=[
            ("August 2020", "Silicon bring-up using remote rigs.", "All functional blocks working on first power-up."),
            ("September 2020", "Efficiency and utilisation measurements on 60 parts.", "2.6 TOPS/W at 0.6 V; depthwise utilisation 66% average."),
            ("October 2020", "Diagnosed low utilisation on two networks.", "Line-buffer refill stalls on 5x5 kernels; scheduling fixed through firmware-loaded descriptors."),
            ("November 2020", "Repeated measurements and temperature sweeps.", "71% depthwise utilisation; stable -40 to 105 C."),
            ("December 2020", "Gate G3 review.", "G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 2.6 TOPS/W and 71% depthwise utilisation on silicon.",
            "R&D ended in December 2020.",
            "Orrery product tape-outs, production test and customer model enablement were excluded.",
        ],
    )

def _tarn64():
    return dict(
        field="Computer science and electronic engineering: processor microarchitecture - RISC-V RV64 application core with an area-efficient vector processing unit",
        dates="Started September 2019. FY2021 phase: register-file and mask redesign (July 2020 to January 2021), verification (February-May 2021), tape-out June 2021. Silicon in FY2022.",
        people=[P["pennant"], P["zhou"], P["ferreira"]],
        baseline_facts=[
            "Published open RISC-V vector implementations reached under 50% lane utilisation on DSP kernels.",
            "The RISC-V V extension moved to draft 0.10 and a 1.0 release candidate during 2020-21, changing mask and tail-handling semantics.",
            "Lumarch's FY2020 performance model predicted 1.8x the reference efficiency, but chained dependent operations and masked operations stalled the pipeline.",
            "Single-ported register files limit chaining in multi-lane designs; published banked designs were for much larger vector machines.",
            "Lumarch's TARN formal framework had completed the TARN-32 proof in October 2020.",
        ],
        advance_facts=[
            "2x vector throughput per mm2 of published open implementations.",
            "Chaining of dependent vector operations without stalls in common kernels.",
            "Compliance with the RVV 1.0 release candidate.",
        ],
        uncertainties=[
            ("Whether a four-bank register file could support chaining without bank conflicts in typical kernels.", "Bank-conflict rates depend on register allocation by compilers, which was not characterised."),
            ("Whether mask handling could follow the changing specification without performance loss.", "The specification was still moving."),
            ("Whether the redesigned unit would close timing at the target frequency.", "Banked register files add multiplexing depth."),
        ],
        work_chronology=[
            ("August 2020", "Analysed stall sources in the FY2020 model.", "Register-file port conflicts caused 62% of stalls; masked operations 25%."),
            ("October 2020", "Designed a four-bank register file with per-bank read ports.", "Simulated bank-conflict rate 4% on twelve kernels."),
            ("December 2020", "Reworked mask and tail handling for draft 0.10.", "Masked-operation stalls removed in simulation."),
            ("February 2021", "Updated the performance model.", "2.1x reference efficiency predicted."),
            ("April 2021", "Formal proof of the scalar pipeline and simulation of vector unit against the 1.0 release candidate.", "One scalar hazard bug found and fixed."),
            ("June 2021", "Test chip taped out at 12nm.", "Taped out."),
        ],
        outcome_and_boundary=[
            "Stall sources resolved in design; silicon proof outstanding.",
            "First silicon in FY2022 will test performance and memory-system behaviour.",
            "No product work took place.",
        ],
    )

def _sparse():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - structured (2:4) weight sparsity co-designed with training for neural processing units",
        dates="Started October 2019. FY2021 phase: structured-pattern design and training co-design (July-November 2020), inclusion in the ORRERY-2 test chip (December 2020), early silicon checks (May-June 2021). Continues into FY2022.",
        people=[P["ferreira"], P["ramanathan"]],
        baseline_facts=[
            "Published sparse accelerators gained significantly only above about 70% unstructured sparsity.",
            "N:M structured sparsity was emerging in 2020 research as a hardware-friendly pattern, with limited published accuracy data on small edge networks.",
            "Lumarch's FY2020 results: 1.4x speed-up at 50% unstructured sparsity with 12% area overhead; load imbalance caused 60% of the shortfall and index decoding 40%.",
            "Early FY2020 simulation of a 2:4 pattern looked promising.",
            "Lumarch's edge reference networks prune to 50% with small loss when unstructured.",
        ],
        advance_facts=[
            "At least 1.8x speed and energy gain at 2:4 sparsity in the ORRERY-2 array.",
            "Accuracy loss under 0.5% on reference networks.",
            "Area overhead under 10%.",
        ],
        uncertainties=[
            ("Whether 2:4 pruning with fine-tuning would keep accuracy on small edge networks.", "Published N:M results were mainly on large networks with more redundancy."),
            ("Whether the sparse datapath would combine with 4-bit mixed precision without losing gains.", "Both change the MAC unit's data path."),
            ("Whether index handling could be fully hidden in the pipeline.", "Two-bit indices still need routing per weight group."),
        ],
        work_chronology=[
            ("August 2020", "Implemented 2:4 pruning and fine-tuning in the training flow.", "Average accuracy loss 0.4% on twelve networks."),
            ("September 2020", "Designed a 2:4 sparse datapath for ORRERY-2.", "Area overhead 6%."),
            ("November 2020", "Simulated sparse plus mixed-precision operation.", "1.9x speed-up at 8-bit, 1.8x at 4-bit."),
            ("December 2020", "Included in ORRERY-2 test chip.", "Taped out."),
            ("May-June 2021", "Functional checks on silicon.", "Sparse mode functional on all networks; full characterisation pending."),
        ],
        outcome_and_boundary=[
            "Target met in simulation; silicon characterisation in FY2022 will close the project.",
            "Training-flow tooling for customers is not R&D and is excluded.",
            "No product work took place.",
        ],
    )

def _fox():
    return dict(
        field="Computer science: compilers for machine-learning accelerators - cost-model-guided tiling, fusion and dataflow scheduling for a reconfigurable NPU",
        dates="Started September 2019. FY2021 phase: cost model (July-October 2020), search implementation (November 2020 to March 2021), evaluation on 40 networks (April-June 2021). Continues into FY2022.",
        people=[P["aldous"], P["ferreira"]],
        baseline_facts=[
            "Published ML compilers in 2020 used auto-tuning with hardware in the loop or templates for fixed dataflows.",
            "Lumarch's FY2020 MLIR-based compiler reached 58% average ORRERY utilisation versus 64% for expert hand schedules.",
            "Lumarch's early FY2020 analytic cost model was within 15% of the simulator on simple layers.",
            "ORRERY-1 silicon (September 2020) provided real measurements to validate a cost model for the first time.",
            "Searching over tiling, mode and fusion is combinatorial; exhaustive search is impractical for 40+ networks.",
        ],
        advance_facts=[
            "Over 70% average utilisation automatically, exceeding expert hand schedules.",
            "Compile time under 10 minutes per network.",
            "A cost model within 10% of silicon across layer types.",
        ],
        uncertainties=[
            ("Whether an analytic model could predict silicon performance within 10% across layer shapes.", "Memory-bank conflicts and mode-switch costs are hard to model analytically."),
            ("Whether model-guided search would find schedules better than experts within the compile-time budget.", "The search space is large and the model imperfect."),
            ("Whether irregular layers would undermine model accuracy.", "Irregular shapes cause edge effects in tiling."),
        ],
        work_chronology=[
            ("September 2020", "Calibrated the cost model on ORRERY-1 silicon across 600 layer configurations.", "Mean error 7%; worst 24% on irregular shapes."),
            ("December 2020", "Implemented beam search over tiling, mode and fusion.", "Compile time 4-9 minutes."),
            ("February 2021", "Evaluated on twelve reference networks.", "66% average utilisation."),
            ("April 2021", "Added layer-pair fusion search.", "68% average on 40 networks; above hand schedules (64%) for the first time."),
            ("June 2021", "Analysed mis-predictions.", "Irregular layers mis-predicted by up to 20%."),
        ],
        outcome_and_boundary=[
            "Utilisation 68%, short of 70%; model accuracy on irregular layers is the open issue.",
            "Work continues into FY2022.",
            "SDK packaging and customer support are excluded.",
        ],
    )

def _b2():
    return dict(
        field="Computer science and electronic engineering: hardware security - resistance of secure elements to multi-spot laser and electromagnetic fault injection",
        dates="Started July 2018. FY2021 phase: detector reset redesign (July-August 2020), metal revision measured October-November 2020. R&D ended November 2020.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "Published duplication and sensor countermeasures were bypassed by synchronised two-spot laser attacks.",
            "Lumarch's FY2019 chip resisted single-spot attacks; two-spot attacks succeeded 3% of the time.",
            "FY2020 distributed glitch detectors and infective computation cut two-spot success to 0.05% over 2 million attempts.",
            "All FY2020 successes exploited a short window when detectors were being reset simultaneously.",
            "False alarms in FY2020 were two in 10^10 operations, within target.",
        ],
        advance_facts=[
            "No successful two-spot exploitation in at least 1 million attempts.",
            "Area overhead under 50%.",
            "False-alarm rate maintained.",
        ],
        uncertainties=[
            ("Whether staggered detector reset would close the vulnerable window without leaving others.", "New timing windows could appear."),
            ("Whether staggering would raise false alarms.", "Detector states interact with supply noise."),
            ("Whether the fix could be made as a metal revision.", "Limited routing resources."),
        ],
        work_chronology=[
            ("July 2020", "Designed staggered reset in four phases.", "No window with all detectors inactive."),
            ("August 2020", "Metal revision submitted.", "Implemented within available routing."),
            ("October 2020", "Two-spot campaign of 2.5 million attempts.", "No successful exploitation."),
            ("November 2020", "False-alarm tests over 10^10 operations.", "One false alarm."),
            ("November 2020", "Final review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: no successful two-spot exploitation in 2.5 million attempts.",
            "R&D ended in November 2020.",
            "External certification evaluation was excluded.",
        ],
    )

def _isp():
    return dict(
        field="Computer science and electronic engineering: computational imaging - quantised neural denoising on an edge NPU replacing image-signal-processor stages",
        dates="Started September 2020 (FY2021, first year). Network design, quantisation and mapping through June 2021. Continues into FY2022.",
        people=[P["ferreira"], P["ramanathan"]],
        baseline_facts=[
            "Fixed-function ISPs in 2020 used spatial and temporal noise filters that degrade badly below about 1 lux.",
            "Published neural denoisers achieved large gains on raw images but ran on GPUs or mobile NPUs at hundreds of milliwatts.",
            "Published work on quantised denoisers showed quality loss at 8 bits and larger loss at 4 bits.",
            "Lumarch's ORRERY-1 delivers 2.6 TOPS/W at int8, giving a power budget comparable to the ISP stages to be replaced.",
            "Raw-domain processing requires different training data and noise models from processed images.",
        ],
        advance_facts=[
            "2 dB SNR improvement at 0.1 lux over a fixed-function ISP at equal power.",
            "A denoiser quantised to 8/4 bits without visible artefacts.",
            "Real-time operation at 30 fps at 1080p on an edge NPU.",
        ],
        uncertainties=[
            ("Whether a network small enough for the power budget could beat fixed-function denoising at very low light.", "Quality-versus-size behaviour at extreme low light was not established."),
            ("Whether quantisation would introduce visible artefacts in flat regions.", "Denoisers are sensitive to small numeric errors."),
            ("Whether temporal denoising could be handled with the NPU's memory.", "Storing previous frames uses bandwidth."),
        ],
        work_chronology=[
            ("October 2020", "Collected raw low-light data with three sensors and built a noise model.", "12,000 image pairs."),
            ("December 2020", "Trained compact denoisers (40-120 K parameters).", "2.6 dB gain in floating point."),
            ("February 2021", "Quantised to 8-bit and mixed 4/8-bit.", "1.9 dB at 8-bit; 1.1 dB at 4-bit with banding artefacts."),
            ("April 2021", "Mapped onto an ORRERY-1 test system replacing ISP noise stages.", "Real time at 30 fps 1080p."),
            ("June 2021", "Measured at equal power with the ISP stages.", "1.2 dB gain at 0.1 lux."),
        ],
        outcome_and_boundary=[
            "1.2 dB gain achieved; 2 dB target not met.",
            "Temporal denoising and quantisation-aware training continue into FY2022.",
            "Camera product tuning is excluded.",
        ],
    )

def _pq():
    return dict(
        field="Computer science and electronic engineering: hardware security - side-channel-protected hardware for lattice-based post-quantum cryptography",
        dates="Started September 2020 (FY2021, first year). NTT unit design, FPGA implementation and side-channel tests through June 2021. Continues into FY2022.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "NIST announced its post-quantum third-round finalists in July 2020, including lattice-based key encapsulation and signature schemes based on module lattices.",
            "These schemes rely on polynomial multiplication, usually implemented with the number-theoretic transform (NTT).",
            "Published hardware implementations (2018-2020) were either unprotected against side-channel attacks or several times larger than classical crypto engines.",
            "Published side-channel attacks on unprotected lattice implementations recovered keys with a few thousand traces.",
            "Lumarch's BASTION-1 had achieved side-channel protection for AES and ECC at 1.9x area, but lattice arithmetic is different and masking it is less mature.",
        ],
        advance_facts=[
            "A shared NTT-based unit supporting both lattice key encapsulation and signatures within secure-element area.",
            "Side-channel protection with no first-order leakage at 10 million traces.",
            "Performance sufficient for key exchange within 10 ms on a secure element.",
        ],
        uncertainties=[
            ("Whether one NTT unit could serve both schemes' parameter sets efficiently.", "The schemes use different moduli and polynomial sizes."),
            ("How to mask polynomial arithmetic and NTT without very high overhead.", "Arithmetic masking of NTT was an active research problem with few hardware results."),
            ("Whether the algorithms would change during the NIST process.", "Parameter changes could invalidate design choices."),
        ],
        work_chronology=[
            ("October 2020", "Designed a configurable NTT unit for both parameter sets.", "Area 0.12 mm2 at 22nm."),
            ("December 2020", "FPGA implementation and throughput measurements.", "Key encapsulation in 4.1 ms equivalent; target met."),
            ("February 2021", "Side-channel tests (TVLA) on FPGA.", "First-order leakage after 50,000 traces."),
            ("April 2021", "Leakage localisation.", "Leakage in modular reduction and coefficient loading."),
            ("June 2021", "Studied arithmetic masking options.", "Two-share arithmetic masking estimated at 2.2x area."),
        ],
        outcome_and_boundary=[
            "Functional and throughput targets met; side-channel protection not yet achieved.",
            "Masking design is the FY2022 focus.",
            "No product work took place.",
        ],
    )

def _dms():
    return dict(
        field="Computer science and electronic engineering: dependable machine-learning hardware - algorithm-based fault tolerance in an NPU for ISO 26262 ASIL-B driver monitoring",
        dates="Started October 2020 (FY2021, first year). Design and fault-injection campaigns through June 2021. Continues into FY2022.",
        people=[P["ferreira"], P["zhou"]],
        baseline_facts=[
            "ISO 26262 ASIL-B requires at least 90% single-point fault metric; automotive customers asked for 97% margin.",
            "Published approaches to safe AI accelerators in 2020 used full duplication or lockstep, doubling area and power.",
            "Algorithm-based fault tolerance (checksums on matrix operations) was known from high-performance computing but rarely applied to small integer NPUs.",
            "Lumarch's 2017-18 lockstep MCU project reached 99.1% coverage at 13% overhead for a CPU, but NPU datapaths differ.",
            "Lumarch's ORRERY-1 has no safety mechanisms.",
        ],
        advance_facts=[
            "97% single-point fault coverage of the NPU at under 12% overhead.",
            "Detection latency within one inference frame.",
            "No impact on int8 accuracy.",
        ],
        uncertainties=[
            ("Whether checksums could cover integer MAC arrays with saturation and rounding.", "Non-linear steps break checksum identities."),
            ("How to protect activation functions and pooling.", "These are not linear and lack checksum methods."),
            ("Whether overhead could stay under 12%.", "Checksum units add MACs and storage."),
        ],
        work_chronology=[
            ("November 2020", "Designed row and column checksum units for the ORRERY array.", "Overhead 7%."),
            ("January 2021", "Built emulation fault-injection environment.", "300,000 faults per day."),
            ("March 2021", "Campaign of 3 million faults.", "94% coverage at 9% overhead."),
            ("May 2021", "Analysed undetected faults.", "Activation and pooling units 70% of escapes."),
            ("June 2021", "Designed range checks and duplicated activation units.", "Predicted 97% at 11%."),
        ],
        outcome_and_boundary=[
            "94% coverage achieved; 97% goal open.",
            "Work continues into FY2022.",
            "Safety-case documentation is excluded.",
        ],
    )

def _nm():
    return dict(
        field="Electronic engineering and computer architecture: near-memory computing in SRAM to reduce activation data movement in neural processing units",
        dates="Started November 2019. FY2021 phase: test macro measured September-November 2020. R&D ended December 2020.",
        people=[P["vanleeuwen"], P["ferreira"]],
        baseline_facts=[
            "Published near-memory work targeted mainly large datacentre memories.",
            "Activation movement was about 35% of ORRERY-1 energy in simulation.",
            "Lumarch's FY2020 post-layout analysis predicted a 46% reduction at 8% area overhead.",
            "Simulated sense-amplifier margin loss was 4 mV, within limits.",
            "The test macro was taped out in May 2020.",
        ],
        advance_facts=[
            "Halve activation movement energy.",
            "Area overhead under 10%.",
            "No loss of SRAM margins or retention.",
        ],
        uncertainties=[
            ("Whether silicon savings would match post-layout predictions.", "Parasitics and leakage differ on silicon."),
            ("Whether switching noise would reduce read margins on silicon.", "Noise coupling is hard to model."),
            ("Whether retention would hold at 105 C.", "Extra logic raises local temperature and leakage."),
        ],
        work_chronology=[
            ("September 2020", "Measured 30 macros running ORRERY traffic patterns.", "42% movement-energy reduction."),
            ("October 2020", "Read-margin tests.", "No measurable margin loss."),
            ("November 2020", "Retention -40 to 105 C.", "No failures."),
            ("December 2020", "Adoption review for ORRERY-2.", "Adopted."),
            ("December 2020", "Final review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 42% saving with no margin loss; judged sufficient against the 50% aim.",
            "R&D ended in December 2020.",
            "Integration into products was excluded.",
        ],
    )

AIF = {
    "LUM-2021-001": _o2(), "LUM-2019-001": _o1(), "LUM-2020-001": _tarn64(), "LUM-2020-002": _sparse(),
    "LUM-2020-003": _fox(), "LUM-2019-002": _b2(), "LUM-2021-003": _isp(), "LUM-2021-002": _pq(),
    "LUM-2021-004": _dms(), "LUM-2020-004": _nm(),
}

_EXTRA = {
"LUM-2020-003": " The work is led by Dr Benedikt Aldous.",
"LUM-2021-002": " Dr Ailsa Mackintosh leads the project in Edinburgh.",
"LUM-2021-004": " Dr Mei-Lin Zhou's verification team ran the fault-injection campaigns.",
"LUM-2020-004": " The work was led by Dr Saskia van Leeuwen, previously FATHOM's lead, who applied her memory-device experience to the digital design.",
"LUM-2020-013": " The classifier runs at a low duty cycle to stay within the power budget.",
"LUM-2021-005": " The abstraction separates timing-critical SRAM interfaces from the logic, characterising both processes with a common set of constraints.",
"LUM-2021-009": " The main uncertainty is whether the receiver can wake, synchronise and return to sleep quickly enough for each target-wake-time slot. Tests used a lab access point and 20 nodes.",
"LUM-2021-006": " Memory for the update buffer was the binding constraint throughout the study.",
"LUM-2019-003": " The proof covered all RV32IMC instructions, the custom DSP instructions and the zero-overhead loop unit, and ran on Lumarch's in-house compute cluster.",
"LUM-2020-012": " The main uncertainty, whether the scheduler's warning could arrive early enough without stalling the NPU, was resolved by issuing it from the descriptor fetch stage, several cycles before the MAC array starts.",
"LUM-2021-012": " The main uncertainty is keeping the cipher fast enough to match peak weight bandwidth without consuming excessive area.",
"LUM-2021-010": " The main uncertainty was whether the monitors could track real critical-path degradation closely enough without per-part calibration at test. A self-calibration against an on-chip reference at power-up solved this. Results were codified for use in ORRERY-2 and later products.",
"LUM-2021-007": " The main uncertainty was whether the network could adapt fast enough and stay stable during head movement and talking. Constraining the predicted filter changes per update solved this. The network runs at under 1 mW.",
"LUM-2021-011": " The main uncertainty was whether a predictive controller could anticipate the heating from bursts of NPU activity, which arrive faster than the package responds. Using the scheduler's queue of upcoming layers as an input solved this.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

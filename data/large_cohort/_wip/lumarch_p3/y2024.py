from ppl import P

CONTEXT = (
    "FY2024 runs from 1 July 2023 to 30 June 2024, the first full year of Lumarch Semiconductor Ltd under private "
    "ownership by Ardgowan Infrastructure Partners. The Bristol fabless chip designer reorganised into two businesses, "
    "Edge (microcontrollers, secure devices and edge AI) and Datacentre (the CAIRN inference accelerators and CANTILEVER "
    "chiplet technology). Headcount reached about 6,350 (about 4,610 in R&D). Two hyperscale cloud providers signed as "
    "CAIRN design partners. CAIRN-1 was the largest project, and its first compute-chiplet test vehicle was taped out. "
    "The ORRERY-3 edge NPU reached its silicon targets in December 2023 and its R&D ended on 31 January 2024; the Orrery "
    "3 product launched in May 2024. New work started on microscaling low-precision number formats, hardware KV-cache "
    "compression, hybrid-bonded 3D SRAM stacking and confidential computing. Dr Rhodri Pennant left in spring 2024 to "
    "found a start-up. Marcus Lindqvist joined as Group Tax Director in September 2023 and, with the R&D Tax Manager "
    "Imran Sadiq, prepared the claim with Thornleigh Tax LLP. It is a large-company RDEC claim at 20% throughout, filed "
    "with the Additional Information Form. Staff costs are allocated from the time-recording system as agreed with the "
    "Customer Compliance Manager; for presentation, many small CAIRN project codes were consolidated into work packages, "
    "which reduces the project count without changing the apportionment method, and the CCM was told. Cloud compute is "
    "included for R&D-tagged simulation and model studies only. R&D ends at gate G3."
)

ERA = ("FY2024 (2023-24): use LLMs and foundation models, LLM inference at scale, KV cache, long context, "
       "mixture-of-experts models (open MoE models from December 2023), microscaling (MX) FP4/FP6/FP8 formats (OCP "
       "specification September 2023), HBM3/HBM3E, UCIe, hybrid bonding, backside power delivery, CXL, confidential "
       "computing, draft FIPS 203/204 (August 2023), early AI agents. Avoid: final FIPS 203/204 as published (August "
       "2024), UCIe 2.0 or UCIe-3D (August 2024), 'reasoning models' (late 2024), million-token contexts as routine.")

OV = {
"LUM-2023-002": "CAIRN-1 is Lumarch's first datacentre inference accelerator, designed to sustain over 75% of peak HBM bandwidth during autoregressive decoding of large transformer models, where published GPUs and accelerators used under 40% at small batch sizes. In FY2023 simulation reached 68% with up to four compute chiplets. This year the team found that the on-chip network saturated beyond four chiplets because KV-cache and weight traffic converged on the same links; it redesigned the network into separate planes for weight streaming and KV and coherence traffic, raising simulated eight-chiplet efficiency to 71%. The first compute-chiplet test vehicle, taped out in December 2023, was measured from April 2024: a chiplet pair sustained 74% of HBM bandwidth on decode of a 70-billion-parameter model. Dr Helena Strand leads CAIRN, the largest project in the FY2024 claim.",
"LUM-2023-003": "This CANTILEVER project develops a cache-coherent memory fabric spanning up to eight chiplets. In FY2023 the directory protocol reached 1.4 times monolithic latency in simulation, but formal model checking in May 2023 found a deadlock under concurrent snoops and evictions caused by a shared virtual channel. This year the team separated request, snoop and response traffic onto independent virtual channels with credit reservation, reduced snoop fan-out with a sharer-tracking filter, and completed a formal proof of deadlock freedom for up to eight dies in October 2023. An eight-die FPGA emulation achieved 1.3 times monolithic latency running inference traces, and a two-die implementation on the CAIRN-1 test vehicle worked correctly from May 2024. Validation of the full fabric on silicon continues into FY2025.",
"LUM-2024-002": "This CAIRN project develops hardware for microscaling (MX) number formats, published as an industry specification in September 2023: blocks of 32 values share one scale, so each value can be stored in as few as four or six bits. Low-precision weights halve memory traffic compared with FP8, directly raising decode speed in bandwidth-bound inference, but published results were simulations only and accuracy on large language models at FP4 was uncertain. This year Dr Ruth Abernethy's team designed an MX datapath supporting FP4, FP6 and FP8 with shared-scale handling, included it on the CAIRN-1 test vehicle, and ran accuracy studies on three open language models. FP6 weights with FP8 activations stayed within 0.3% of FP16 accuracy; FP4 weights lost 2.1% because of outlier values. Work continues into FY2025.",
"LUM-2023-001": "ORRERY-3, Lumarch's attention-capable edge NPU for small transformer models, completed this year. Its baseline was ORRERY-2, which reached only 9% utilisation on vision transformers, and published integer-only methods that lost 2-3% accuracy. In FY2023 the team designed integer softmax, layer normalisation and an on-chip attention dataflow, simulated at 0.7% loss. This year it refined the softmax lookup table, taped out the test chip in August 2023 and measured silicon in December 2023: small transformers ran entirely on the NPU with 0.4% average accuracy loss and 6.1 TOPS/W. The uncertainty was resolved and R&D ended on 31 January 2024 at gate G3. Production qualification, test development, SDK ports and customer model enablement from February 2024, and the May 2024 product launch, are excluded.",
"LUM-2023-004": "FOXGLOVE-X is the compiler that partitions large transformer models across CAIRN chiplets, choosing tensor and pipeline splits and placing weights and KV cache to minimise die-to-die traffic. In FY2023 its cost model under-predicted die-to-die contention by about 30%, leading to poor splits that over-used tensor parallelism across dies. This year the Manchester team built a contention-aware model representing overlapping flows on each link, calibrated it against the CAIRN cycle-level simulator and then the CAIRN-1 test vehicle, and added lowering for MX low-precision formats. Prediction error fell to 11%, and chosen splits came within 6% of the best found by exhaustive simulation on three open models. Work continues into FY2025 on mixture-of-experts models and long-context KV placement.",
"LUM-2022-001": "CANTILEVER's die-to-die PHY project completed this year. It aimed for 16 GT/s per lane at under 0.5 pJ/bit on standard organic substrate with bit error rate under 1e-15, compliant with UCIe 1.0, where published high-bandwidth links needed interposers. First silicon (FY2022-23) reached only 12 GT/s because of crosstalk and forwarded-clock jitter; the FY2023 redesign added a low-energy crosstalk canceller, duty-cycle-corrected clocking and finer deskew. The second test chip, measured from September to December 2023 on 30 parts, ran at 16 GT/s and 0.46 pJ/bit with no errors in 10^15 bits per lane at worst-case crosstalk. R&D ended in December 2023 at gate G3, and the PHY was adopted for CAIRN chiplets; that product use was excluded.",
"LUM-2024-001": "This CANTILEVER project develops 3D stacking of SRAM dies on CAIRN compute dies using hybrid bonding, where copper pads bond directly at very fine pitch, to give about three times more on-chip memory for KV cache and weights. Published 3D cache stacking in products addressed processors with lower power density, and thermal and power-delivery behaviour under an inference accelerator running at high power was unknown. This year Dr Stefan Brandauer's team designed a stacked SRAM die and bonding interface, modelled thermal behaviour, and built a thermal test vehicle with heaters mimicking CAIRN's power map. Measurements in May 2024 showed hotspots 18 C hotter than modelled beneath the compute array, because the bonded SRAM layer impeded heat flow. Work continues into FY2025.",
"LUM-2021-002": "BASTION-PQ develops side-channel-protected hardware for the NIST-selected lattice-based post-quantum key-encapsulation and signature algorithms. In FY2023 the complete masked design met the no-first-order-leakage target at 10 million traces on FPGA, constant-time rejection sampling was designed, and a test chip was taped out in May 2023. NIST published draft standards for both algorithms in August 2023. This year silicon showed no first-order leakage at 50 million traces and conformed to the draft test vectors. Second-order analysis found leakage at about 20 million traces, and the team began designing a three-share (second-order) masking scheme with reduced area cost. The project continues into FY2025.",
"LUM-2024-003": "This CAIRN project develops hardware that compresses and pages the key-value (KV) cache, which stores context for every token being generated and can exceed HBM capacity for long contexts and large batches. Published methods in 2023 paged the cache in software and quantised it to 8 or 4 bits, losing throughput at high batch and accuracy on long-context tasks. This year Dr Kojo Amankwah's team designed a hardware page table and a 4-bit KV quantisation unit and evaluated them in the CAIRN simulator with three open models. Paging overhead fell to 2%, but 4-bit KV quantisation reduced accuracy on long-context retrieval benchmarks by 6 points at 32,000 tokens. Mixed-precision KV is being explored for FY2025.",
"LUM-2023-005": "This BASTION project develops attestation for multi-chiplet systems, so that chiplets of different origin can verify each other at boot and while running without a single monolithic root of trust. In FY2023 boot attestation completed in 4 ms on a four-FPGA emulation, but runtime re-attestation using public-key operations took 3 ms, far above the 50 us target. This year the Edinburgh team designed lightweight symmetric session keys established at boot and used for runtime challenges over the die-to-die link, and implemented boot attestation on the CAIRN-1 test vehicle. Runtime re-attestation reached 210 us in emulation, limited by the latency of the cryptographic engine. Work continues into FY2025.",
"LUM-2024-005": "This CAIRN project develops hardware support for mixture-of-experts (MoE) models, in which each token is routed to a few of many expert sub-networks; open MoE language models became prominent in December 2023. When experts are spread across chiplets, uneven routing overloads some chiplets and links. Published systems balanced load in software with all-to-all communication on GPUs. This year the team designed a hardware dispatch queue that reorders tokens across chiplets and simulated it with routing traces from two open MoE models, reducing load imbalance from 2.3 times to 1.3 times. Silicon validation is planned for FY2025.",
"LUM-2023-006": "This CAIRN project studied integration of HBM3 stacks beside compute chiplets using organic substrate with silicon bridges instead of a full interposer. In FY2023 the test package showed adequate margins at 5.6 Gb/s but insufficient margin at 6.4 Gb/s on lanes with the longest bridge routes, because of reflections at via transitions. This year the team redesigned via transitions and bridge routing rules, built a second test package and measured 0.21 UI margin at 6.4 Gb/s on all byte lanes across temperature. R&D ended in March 2024 and the routing rules were adopted for CAIRN packaging.",
"LUM-2024-004": "This BASTION project develops memory encryption with integrity protection for CAIRN, so that customers can run proprietary models and data on shared infrastructure without the host or other tenants reading them. Published memory encryption in server processors costs 5-10% of bandwidth and is not designed for accelerators streaming hundreds of GB/s. This year the Edinburgh team designed a counter-mode encryption engine placed in each HBM channel controller and modelled its bandwidth cost in the CAIRN simulator: encryption alone cost 1.5%, but a conventional integrity tree added 7%. Work on a lighter integrity scheme continues into FY2025.",
"LUM-2024-007": "This CAIRN project develops integrated voltage regulators in the package, close to CAIRN compute chiplets, able to handle current steps of hundreds of amps when the chiplet moves from idle to full decode activity in microseconds. Published integrated regulators in processors handled lower current densities. This year Dr Elin Pryce's team designed a multi-phase regulator using package-embedded inductors, built a test vehicle and measured 86% efficiency at full load, but voltage droop of 9% on 500 A steps, against a 5% target. Feed-forward from the CAIRN scheduler, building on Lumarch's earlier predictive LDO work, is being developed for FY2025.",
"LUM-2024-006": "This CAIRN project developed the scheduling algorithm for continuous batching in CAIRN firmware, where new requests join and finished ones leave a running batch, co-designed with the hardware KV-cache paging. Published continuous-batching schedulers in 2023 ran on GPU hosts and assumed software paging. The research question was how to schedule prefill and decode work across chiplets without starving long requests or fragmenting the KV cache. The team simulated mixed traffic traces and developed a scheduler that raised throughput by 18% over a first-come-first-served baseline at equal latency targets. Only the algorithm research was claimed; firmware productisation was excluded.",
"LUM-2024-010": "This CAIRN project develops a lightweight scale-out protocol so that multiple CAIRN cards can serve one large model without RDMA network adapters, which add cost and latency. Published inference clusters used RDMA over Ethernet or proprietary GPU links. Lumarch's design extends the die-to-die transport layer over short-reach board and cable links with simplified congestion control. This year the team implemented the protocol on FPGA cards and demonstrated it at eight cards with 1.8 us added latency. Behaviour at 32 cards under congestion is the main open question for FY2025.",
"LUM-2023-010": "This feasibility study asks whether co-packaged optical I/O could replace electrical links for scaling CAIRN systems. In FY2023 the team showed the optical link budget was achievable, leaving laser reliability at accelerator package temperatures as the main question. This year it ran a 2,000-hour accelerated-ageing test on external and integrated laser samples at temperatures matching a CAIRN thermal profile, and evaluated external laser sources, which move the laser out of the hot package at the cost of fibre handling. Integrated lasers showed output degradation of 14%, above the acceptable limit. Analysis of external laser options continues into FY2025.",
"LUM-2022-008": "This exploratory project examined whether CXL-attached memory could serve inference workloads within latency budgets. In FY2023 accelerator prefetch hints removed most tail-latency spikes for weight streaming, but were less effective for KV-cache access. This year the team tested KV-cache access patterns from CAIRN simulations on the FPGA prototype with learned prefetching, finding that tail latency still exceeded budget at long contexts. The project closed in March 2024 with a conclusion that CXL memory suits weight storage for rarely used experts but not active KV cache, informing the FY2025 study of tiered memory.",
"LUM-2023-008": "This project examined what backside power delivery would mean for Lumarch's physical design of dense accelerator arrays. In FY2023 the team built test layouts of a CAIRN compute tile using early foundry rules. This year it completed IR-drop and routing analysis: backside power reduced IR-drop by 40% and freed 18% of front-side routing tracks, but required new placement rules near backside contacts and changed thermal behaviour. The project closed in February 2024 pending foundry availability of the technology, with design rules documented for future use.",
"LUM-2022-012": "This CANTILEVER project developed a known-good-die test strategy for chiplets, since probing cannot reach fine-pitch die-to-die bumps directly. By FY2023 built-in self-test at reduced speed covered 94% of lane faults, missing at-speed defects. This year the team implemented an at-speed loop-back mode using the PHY's own forwarded clock and measured 99.3% lane-fault coverage at wafer sort on the second PHY test chip, including deliberately weakened bumps. R&D ended in April 2024. The CAIRN production test programme that uses it is excluded.",
}

def _cairn():
    return dict(
        field="Computer science and electronic engineering: computer architecture for AI inference - memory-bandwidth-efficient multi-chiplet accelerator for autoregressive transformer decoding",
        dates="Started January 2023. FY2024 phase: network redesign (July-October 2023), test-vehicle tape-out (December 2023), silicon measurement (April-June 2024). Continues into FY2025.",
        people=[P["strand"], P["anyanwu"], P["amankwah"], P["brandauer"]],
        baseline_facts=[
            "Published GPU and accelerator measurements in 2023 showed under 40% of peak HBM bandwidth used during decode at small batch.",
            "At the end of FY2023 Lumarch's CAIRN-1 simulation achieved 68% sustained bandwidth efficiency with up to four compute chiplets.",
            "FY2023 work included a streaming weight-fetch engine with channel-aware interleaving (74% on one chiplet in the model) and a distributed KV-cache layout cutting die-to-die traffic by 35%.",
            "Simulation of more than four chiplets showed the on-chip network saturating where weight and KV traffic shared links.",
            "Lumarch's CANTILEVER PHY reached 16 GT/s at 0.46 pJ/bit on silicon in December 2023; HBM3 bridge routing reached 6.4 Gb/s in March 2024.",
            "No CAIRN silicon existed at the start of the year; all results were from models.",
        ],
        advance_facts=[
            "Sustain over 75% of peak HBM bandwidth during decode, nearly twice published figures, on silicon.",
            "Keep at least 70% efficiency when scaling to eight chiplets.",
            "Validate the simulator against measured silicon within 5%.",
        ],
        uncertainties=[
            ("How to restructure the on-chip network so that eight chiplets do not saturate it.", "Traffic from weights, KV cache and coherence interacts in ways that only detailed simulation and silicon can show."),
            ("Whether the test vehicle would reproduce the simulated bandwidth efficiency on real HBM3.", "HBM controller behaviour, refresh and thermal throttling were modelled, not measured."),
            ("Whether the simulator would match silicon closely enough to trust eight-chiplet predictions.", "The simulator had never been validated against hardware."),
            ("Whether bandwidth efficiency would hold for long-context decode where KV traffic dominates.", "KV access patterns are less regular than weight streaming."),
        ],
        work_chronology=[
            ("August 2023", "Traced saturation in simulation with five to eight chiplets.", "Weight and KV traffic converged on central links; efficiency fell to 52% at eight chiplets."),
            ("October 2023", "Redesigned the network with separate planes for weight streaming and for KV and coherence traffic.", "Simulated eight-chiplet efficiency 71%."),
            ("December 2023", "Compute-chiplet test vehicle (two compute chiplets, one HBM3 stack) taped out.", "Taped out."),
            ("April 2024", "Silicon bring-up.", "Functional; HBM3 link trained at 6.4 Gb/s."),
            ("May 2024", "Decode measurements on a 70-billion-parameter open model (partitioned to fit).", "74% sustained bandwidth on the chiplet pair."),
            ("June 2024", "Simulator correlation against silicon.", "Within 4% on decode; KV-heavy long-context cases within 9%."),
        ],
        outcome_and_boundary=[
            "Silicon showed 74%, close to the 75% target for a chiplet pair; eight-chiplet scaling is supported by simulation only.",
            "Long-context decode correlation (9%) and multi-chiplet integration with low-precision formats and compressed KV cache remain open for FY2025.",
            "Design-partner engagement and performance demonstrations for customers are not R&D and are excluded.",
        ],
    )

def _coh():
    return dict(
        field="Computer science and electronic engineering: computer architecture - formally verified directory-based cache coherence across multiple chiplets",
        dates="Started October 2022. FY2024 phase: protocol revision and formal proof (July-October 2023), eight-die FPGA emulation (November 2023 to March 2024), two-die silicon test (May-June 2024). Continues into FY2025.",
        people=[P["anyanwu"], P["zhou"], P["strand"]],
        baseline_facts=[
            "Published coherence research assumed uniform networks; commercial multi-die protocols were not published in detail.",
            "Lumarch's FY2023 directory protocol with distributed home nodes reached 1.4x monolithic latency for eight dies in simulation with 7% bandwidth overhead.",
            "Formal model checking in May 2023 found a deadlock under concurrent snoops and evictions caused by a shared virtual channel.",
            "Published remedies (separate virtual channels) increase buffering and link overhead on bandwidth-limited die-to-die links.",
            "The CANTILEVER PHY reached 16 GT/s on silicon in December 2023.",
        ],
        advance_facts=[
            "A proven deadlock-free coherence protocol for up to eight chiplets.",
            "Latency within 1.5x (target 1.3x) of a monolithic design.",
            "Bandwidth overhead under 10%.",
        ],
        uncertainties=[
            ("Whether separating traffic classes onto virtual channels with credit reservation would remove deadlock without excessive buffering.", "Buffer sizing for multi-die protocols is not readily deducible."),
            ("Whether formal proof could scale to eight dies.", "State-space explosion limited earlier checks to four dies."),
            ("Whether a sharer-tracking filter would cut snoop traffic enough.", "Inference sharing patterns were not characterised."),
        ],
        work_chronology=[
            ("August 2023", "Revised protocol with three virtual channels and credit reservation.", "Buffer overhead 14% per link."),
            ("October 2023", "Formal proof with parametrised abstraction to eight dies.", "Deadlock freedom proven."),
            ("December 2023", "Added sharer-tracking snoop filter.", "Snoop traffic down 48%."),
            ("February 2024", "Eight-die FPGA emulation with inference traces.", "1.3x monolithic latency; 6% bandwidth overhead."),
            ("May 2024", "Two-die implementation on CAIRN-1 test vehicle.", "Correct operation over 10^11 transactions."),
        ],
        outcome_and_boundary=[
            "Protocol proven and emulated; eight-die silicon validation outstanding.",
            "Full-fabric silicon tests continue into FY2025.",
            "No product work took place.",
        ],
    )

def _mx():
    return dict(
        field="Computer science and electronic engineering: computer arithmetic - block-scaled microscaling (MX) FP4/FP6/FP8 datapaths for large-language-model inference",
        dates="Started September 2023 (FY2024, first year), after the industry microscaling specification. Datapath design September-November 2023 (included in December 2023 test vehicle); model accuracy studies January-June 2024. Continues into FY2025.",
        people=[P["abernethy"], P["strand"]],
        baseline_facts=[
            "FP8 was the lowest precision in production datacentre inference in 2023.",
            "An industry microscaling (MX) specification published in September 2023 defined block-scaled formats (FP4, FP6, FP8 with a shared 8-bit scale per 32 values).",
            "Published MX results were from software simulation and showed near-FP8 accuracy for some models at FP6, with larger and inconsistent losses at FP4.",
            "Large language models contain activation and weight outliers that block scaling may not handle within a 32-value block.",
            "Lumarch's ORRERY-2 used per-channel integer scaling at 4/8 bits for CNNs, but not floating-point block formats.",
        ],
        advance_facts=[
            "Hardware MX datapath supporting FP4, FP6 and FP8 at full CAIRN throughput.",
            "FP6 weights within 0.5% of FP16 accuracy on open LLMs.",
            "FP4 weights within 1% of FP16 accuracy.",
        ],
        uncertainties=[
            ("Whether shared-scale handling could be built into the datapath without throughput loss.", "Scale alignment adds latency and area per block."),
            ("Whether FP4 weights would keep accuracy on LLMs given outliers.", "Published simulations disagreed."),
            ("Whether hardware rounding would match software simulation.", "Subtle rounding differences matter at 4 bits."),
        ],
        work_chronology=[
            ("October 2023", "Designed MX datapath with block-scale alignment.", "Area 8% over FP8-only."),
            ("December 2023", "Included on the CAIRN-1 test vehicle.", "Taped out."),
            ("February 2024", "Accuracy studies on three open models.", "FP6 weights/FP8 activations within 0.3% of FP16."),
            ("April 2024", "FP4 weight studies.", "2.1% loss; outlier blocks responsible."),
            ("May 2024", "Silicon verification of MX datapath.", "Bit-exact with software model; full throughput."),
            ("June 2024", "Explored per-block outlier handling.", "Promising early results."),
        ],
        outcome_and_boundary=[
            "FP6 target met; FP4 accuracy open.",
            "Outlier handling continues into FY2025.",
            "No product work took place.",
        ],
    )

def _o3():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - integer attention, softmax and layer normalisation in an edge neural processing unit for small transformers",
        dates="Started July 2022. FY2024 phase: final RTL and tape-out (July-August 2023), silicon bring-up (November 2023), characterisation (December 2023 to January 2024). R&D ended 31 January 2024 at gate G3.",
        people=[P["ferreira"], P["abernethy"], P["ramanathan_cto"]],
        baseline_facts=[
            "Published integer-only transformer methods (2021-22) lost 2-3% accuracy and had no efficient edge hardware mapping.",
            "Lumarch's ORRERY-2 (8.3 TOPS/W on CNNs) reached only 9% utilisation on vision transformers because softmax and layer normalisation ran on the host CPU.",
            "At the end of FY2023 Lumarch had designed integer softmax (polynomial plus lookup table, 16-bit internal accumulation), integer layer normalisation and an on-chip attention dataflow.",
            "FY2023 simulation gave 0.7% average accuracy loss on four small transformers and a projected 6.2 TOPS/W.",
            "Attention activation traffic was cut 2.6x versus ORRERY-2 in simulation.",
        ],
        advance_facts=[
            "Small transformers running entirely on the NPU with under 0.5% accuracy loss.",
            "About 6 TOPS/W on transformer workloads on silicon.",
            "An integer attention pipeline with no host CPU fallback.",
        ],
        uncertainties=[
            ("Whether a refined softmax lookup table could bring accuracy loss below 0.5%.", "The remaining error came from rare large-magnitude inputs whose handling was not established."),
            ("Whether silicon accuracy would match simulation for integer approximations.", "Rounding and saturation in hardware differ subtly from models."),
            ("Whether efficiency would reach about 6 TOPS/W with real memory behaviour.", "Attention tiles stress on-chip SRAM differently from CNNs."),
        ],
        work_chronology=[
            ("July 2023", "Refined softmax lookup table with range-dependent segments.", "Simulated loss 0.45%."),
            ("August 2023", "ORRERY-3 test chip taped out.", "Taped out."),
            ("November 2023", "Silicon bring-up.", "Functional."),
            ("December 2023", "Accuracy and efficiency on four small transformers across 40 parts.", "0.4% average loss; 6.1 TOPS/W; no host fallback."),
            ("January 2024", "Temperature and voltage validation; gate G3 review on 31 January 2024.", "Results stable; G3 passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "The uncertainty was resolved on silicon in December 2023: 0.4% loss and 6.1 TOPS/W.",
            "R&D ended on 31 January 2024 at gate G3, when the prototype had all functional characteristics of the product.",
            "Excluded from February 2024: AEC-Q100 and JEDEC qualification, production test development, SDK and compiler ports to customer frameworks, customer model enablement and the May 2024 Orrery 3 launch, involving about 140 engineers.",
            "The ORRERY programme closed with this project.",
        ],
        hn=(
            "Hard negative (properly_stopped, legitimate). Make the R&D boundary explicit and clean: the uncertainty was "
            "resolved by silicon measurements in December 2023, the G3 review on 31 January 2024 marks the end of R&D, and "
            "the claim covers work only to that date. State plainly that the work from February 2024 (qualification, "
            "production test, SDK and compiler ports, customer model enablement and the May 2024 launch, about 140 "
            "engineers) is excluded. Do not describe any post-January activity as R&D, and do not invent new uncertainties "
            "after resolution. The work chronology should end in January 2024."
        ),
    )

def _foxx():
    return dict(
        field="Computer science: compilers and parallel computing - contention-aware partitioning of large transformer models across chiplets with low-precision lowering",
        dates="Started October 2022. FY2024 phase: contention-aware model (July-December 2023), silicon calibration (May-June 2024), MX lowering (January-April 2024). Continues into FY2025.",
        people=[P["aldous"], P["strand"], P["abernethy"]],
        baseline_facts=[
            "Published partitioning tools assumed GPUs with uniform high-bandwidth links.",
            "Lumarch's FY2023 partitioner under-predicted die-to-die contention by about 30% and over-used tensor parallelism across dies.",
            "The CAIRN network redesign in FY2024 changed traffic patterns, with separate planes for weights and for KV and coherence traffic.",
            "MX formats (September 2023) change tensor sizes and alignment, affecting partitioning.",
            "The CAIRN-1 test vehicle produced the first silicon measurements in May 2024.",
        ],
        advance_facts=[
            "Cost model within 10% of measured or simulated performance.",
            "Partitions within 5% of the best split found by exhaustive simulation.",
            "Lowering for MX FP4/FP6/FP8 formats.",
        ],
        uncertainties=[
            ("Whether modelling overlapping flows per link would capture contention accurately.", "Flow interactions are non-linear."),
            ("Whether the model would transfer from simulator to silicon.", "Silicon behaviour differed in other projects."),
            ("Whether MX block alignment would constrain partitions.", "32-value blocks interact with tensor splits."),
        ],
        work_chronology=[
            ("September 2023", "Built a flow-overlap contention model.", "Error 15% against the simulator."),
            ("December 2023", "Calibrated with the redesigned network.", "Error 12%."),
            ("March 2024", "MX lowering with block-aligned splits.", "Functional on three models."),
            ("May 2024", "Calibration on CAIRN-1 test vehicle measurements.", "Error 11%."),
            ("June 2024", "Compared partitions with exhaustive simulation.", "Within 6% of the best."),
        ],
        outcome_and_boundary=[
            "Accuracy improved from 30% to 11% error; 10% and 5% targets narrowly missed.",
            "MoE and long-context KV placement are FY2025 work.",
            "No product work took place.",
        ],
    )

def _phy():
    return dict(
        field="Electronic engineering: high-speed interconnect - die-to-die physical interface with crosstalk cancellation for chiplets on organic package substrate",
        dates="Started January 2022. FY2024 phase: second-silicon measurement September-December 2023. R&D ended December 2023 at gate G3.",
        people=[P["anyanwu"], P["grabowski"]],
        baseline_facts=[
            "Published high-bandwidth die-to-die links needed interposers or bridges for interposer-class energy.",
            "Lumarch's first PHY silicon reached 12 GT/s at 0.44 pJ/bit; crosstalk (about 60%) and clock jitter (about 30%) closed the eye at 16 GT/s.",
            "The FY2023 redesign added a two-tap crosstalk canceller (+0.03 pJ/bit), duty-cycle correction (42% less jitter) and finer deskew.",
            "Simulation calibrated to first silicon predicted 16.5 GT/s at 0.47 pJ/bit.",
            "The second test chip was taped out in April 2023.",
        ],
        advance_facts=[
            "16 GT/s per lane on organic substrate at under 0.5 pJ/bit.",
            "Bit error rate under 1e-15 without FEC.",
            "UCIe 1.0 standard-package compliance.",
        ],
        uncertainties=[
            ("Whether the canceller would track crosstalk across parts.", "Coefficients vary with process."),
            ("Whether jitter reduction would hold on silicon.", "Supply noise differs."),
            ("Whether BER targets would be met at worst-case patterns.", "Rare patterns dominate errors."),
        ],
        work_chronology=[
            ("September 2023", "Measured 30 parts at 12-17 GT/s.", "16 GT/s eye open on all lanes."),
            ("October 2023", "Energy measurement.", "0.46 pJ/bit."),
            ("November 2023", "BER testing with worst-case crosstalk patterns.", "No errors in 10^15 bits per lane."),
            ("December 2023", "UCIe compliance checks and temperature sweeps.", "Passed."),
            ("December 2023", "Gate G3 review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 16 GT/s at 0.46 pJ/bit with BER under 1e-15.",
            "R&D ended in December 2023.",
            "Integration into CAIRN product chiplets was excluded.",
        ],
    )

def _sram3d():
    return dict(
        field="Electronic engineering: 3D integration - hybrid-bonded SRAM stacking on high-power inference compute dies, thermal and power-delivery co-design",
        dates="Started October 2023 (FY2024, first year). Design and modelling October 2023 to March 2024; thermal test vehicle measured April-May 2024. Continues into FY2025.",
        people=[P["brandauer"], P["anyanwu"], P["amankwah"]],
        baseline_facts=[
            "Hybrid bonding (direct copper-to-copper bonding at under 10 um pitch) had been used in products to stack cache on CPUs with power densities well below inference accelerators.",
            "Published thermal studies of 3D stacks assumed lower power densities; stacking over hot compute arrays raises hotspot risk.",
            "CAIRN decode performance depends on on-chip memory capacity for KV cache and weight tiles.",
            "Lumarch's FY2023 thermal models of 2.5D packages reached 3 C accuracy, but not for 3D stacks.",
            "Power must be delivered through the stacked SRAM die to the compute die below, adding resistance.",
        ],
        advance_facts=[
            "Three times on-chip SRAM capacity for CAIRN by stacking.",
            "Hotspot temperatures within 5 C of an unstacked design.",
            "Power-delivery IR-drop through the stack within 3%.",
        ],
        uncertainties=[
            ("How much the bonded SRAM layer impedes heat flow from compute hotspots.", "Interface thermal resistance at hybrid bonds under high flux was not published."),
            ("Whether power could be delivered through the SRAM die without excessive IR-drop.", "TSV density competes with SRAM area."),
            ("Whether thermal models could predict stack behaviour.", "Models lacked measured parameters."),
        ],
        work_chronology=[
            ("November 2023", "Designed stacked SRAM die and bonding interface.", "Three times capacity at 9 um pitch."),
            ("January 2024", "Thermal and power-delivery modelling.", "Predicted hotspots 4 C above unstacked."),
            ("March 2024", "Built thermal test vehicle with CAIRN power map heaters.", "Assembled."),
            ("May 2024", "Thermal measurements.", "Hotspots 18 C above model under compute array."),
            ("June 2024", "Root-cause analysis.", "Bond-interface and SRAM-layer resistance higher than assumed."),
        ],
        outcome_and_boundary=[
            "Thermal behaviour far worse than predicted; the main uncertainty is open.",
            "Thermal TSVs and revised power mesh are FY2025 work.",
            "No product work took place.",
        ],
    )

def _pq():
    return dict(
        field="Computer science and electronic engineering: hardware security - masked, constant-time hardware for NIST lattice-based post-quantum cryptography",
        dates="Started September 2020. FY2024 phase: silicon measurement (August-December 2023), draft-standard conformance (September-October 2023), second-order analysis and three-share design (January-June 2024). Continues into FY2025.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "NIST published draft standards for the selected lattice key-encapsulation and signature schemes in August 2023.",
            "Published masked hardware for these schemes was still scarce; most results were first-order masked software.",
            "Lumarch's FY2023 masked design had no first-order leakage at 10 million traces on FPGA at 2.35x area, with constant-time rejection sampling (18% slower signing).",
            "The test chip was taped out in May 2023.",
            "Second-order attacks combine two leakage points and require three-share masking, usually at large area cost.",
        ],
        advance_facts=[
            "No first-order leakage at 50 million traces on silicon.",
            "Conformance with the draft standards.",
            "Second-order (three-share) protection at no more than 1.7x the area of the unmasked design, well below published three-share designs.",
        ],
        uncertainties=[
            ("Whether silicon leakage would match FPGA results.", "ASIC glitch behaviour differs."),
            ("Whether second-order leakage would appear at higher trace counts.", "Two-share masking is vulnerable in principle."),
            ("Whether three-share masking could be made cheap enough.", "Published three-share designs were very large."),
        ],
        work_chronology=[
            ("September 2023", "Conformance with draft-standard test vectors.", "Passed."),
            ("November 2023", "TVLA on silicon (50 million traces).", "No first-order leakage."),
            ("January 2024", "Second-order bivariate analysis.", "Leakage at about 20 million traces."),
            ("March 2024", "Designed three-share masking with shared randomness.", "Estimated 1.7x area versus unmasked."),
            ("June 2024", "FPGA implementation started.", "In progress."),
        ],
        outcome_and_boundary=[
            "First-order target met on silicon; second-order protection open.",
            "Work continues into FY2025 towards the final standards.",
            "No product work took place.",
        ],
    )

def _kv():
    return dict(
        field="Computer science and electronic engineering: computer architecture for AI inference - hardware KV-cache compression and paging for long-context LLM decoding",
        dates="Started September 2023 (FY2024, first year). Design and simulation through June 2024. Continues into FY2025.",
        people=[P["amankwah"], P["strand"], P["abernethy"]],
        baseline_facts=[
            "The KV cache grows with context length and batch; for a 70B model at 32,000 tokens it can exceed tens of GB.",
            "Published software paging (2023) reduced fragmentation on GPUs but cost throughput at high batch.",
            "Published KV quantisation to 8 bits was near-lossless; 4-bit results were mixed, with losses on long-context retrieval.",
            "Lumarch's CAIRN-1 simulation showed KV traffic dominating decode at long contexts.",
            "No published accelerator implemented KV paging and compression in hardware.",
        ],
        advance_facts=[
            "Hardware KV paging with under 3% overhead.",
            "KV compression to an average of 4 bits with under 1 point accuracy loss on long-context benchmarks.",
            "Support for 128,000-token contexts on CAIRN.",
        ],
        uncertainties=[
            ("Whether hardware page tables could avoid the throughput loss of software paging.", "Lookup latency in the decode path was unknown."),
            ("Whether 4-bit KV quantisation would preserve long-context retrieval.", "Published results disagreed."),
            ("How to choose which tokens need higher precision.", "Importance varies by layer and head."),
        ],
        work_chronology=[
            ("October 2023", "Designed hardware page table in KV fetch path.", "Simulated overhead 2%."),
            ("December 2023", "Designed 4-bit KV quantisation unit.", "Area modest."),
            ("February 2024", "Evaluated on three open models.", "Short-context accuracy within 0.5 points."),
            ("April 2024", "Long-context retrieval benchmarks.", "6-point loss at 32,000 tokens."),
            ("June 2024", "Analysed loss.", "Concentrated in a few attention heads and tokens."),
        ],
        outcome_and_boundary=[
            "Paging target met in simulation; compression accuracy open.",
            "Mixed-precision KV with importance scoring is FY2025 work.",
            "No product work took place.",
        ],
    )

def _att():
    return dict(
        field="Computer science and electronic engineering: hardware security - mutual attestation and runtime root of trust for multi-chiplet systems",
        dates="Started November 2022. FY2024 phase: session-key design (July-October 2023), test-vehicle boot attestation (April-May 2024), runtime emulation (November 2023 to June 2024). Continues into FY2025.",
        people=[P["mackintosh"], P["anyanwu"]],
        baseline_facts=[
            "Published attestation standards addressed boards and servers, not dies in one package.",
            "Lumarch's FY2023 emulation achieved boot attestation in 4 ms; runtime re-attestation took 3 ms using public-key operations, against a 50 us target.",
            "BASTION SRAM PUF keys are available per die.",
            "UCIe 1.0 did not define security; industry security discussions for chiplets were starting.",
            "The CAIRN-1 test vehicle provided real die-to-die links from April 2024.",
        ],
        advance_facts=[
            "Runtime re-attestation within 50 us.",
            "Boot attestation on silicon within 5 ms.",
            "Session keys resistant to die-to-die link probing.",
        ],
        uncertainties=[
            ("Whether symmetric session keys established at boot can give strong runtime assurance.", "Session compromise models were untested."),
            ("Whether runtime challenges could fit within 50 us.", "Crypto engine latency."),
            ("Whether attestation traffic would interfere with link performance.", "Shared links."),
        ],
        work_chronology=[
            ("September 2023", "Designed symmetric session-key runtime scheme.", "Specification complete."),
            ("December 2023", "Emulated runtime re-attestation.", "210 us."),
            ("April 2024", "Boot attestation on CAIRN-1 test vehicle.", "3.6 ms."),
            ("May 2024", "Link interference test.", "Under 0.1% bandwidth."),
            ("June 2024", "Analysed latency.", "Crypto engine latency dominant."),
        ],
        outcome_and_boundary=[
            "Boot target met on silicon; runtime target open.",
            "Work continues into FY2025.",
            "No product work took place.",
        ],
    )

AIF = {
    "LUM-2023-002": _cairn(), "LUM-2023-003": _coh(), "LUM-2024-002": _mx(), "LUM-2023-001": _o3(),
    "LUM-2023-004": _foxx(), "LUM-2022-001": _phy(), "LUM-2024-001": _sram3d(), "LUM-2021-002": _pq(),
    "LUM-2024-003": _kv(), "LUM-2023-005": _att(),
}

_EXTRA = {
"LUM-2024-005": " The routing traces came from public evaluation prompts.",
"LUM-2023-006": " Measurements used 12 packages from two substrate lots.",
"LUM-2024-004": " Dr Ailsa Mackintosh leads the work.",
"LUM-2024-007": " Measurements used a programmable load.",
"LUM-2024-006": " The research ran in Bristol.",
"LUM-2024-010": " The main uncertainty is whether simplified congestion control stays stable as card count grows and traffic becomes bursty during prefill phases.",
"LUM-2023-010": " Tests used 24 laser samples.",
"LUM-2022-008": " Its prototype will be reused in that study.",
"LUM-2023-008": " The main uncertainty this year was the thermal effect of moving power delivery to the wafer backside, which reduces heat spreading. Simulations showed hotspots 3 C higher.",
"LUM-2022-012": " The main uncertainty this year was whether at-speed loop-back could detect marginal bumps without the PHY's own calibration masking them; disabling adaptive calibration during test solved this. The method was validated on 400 dies from four wafers.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

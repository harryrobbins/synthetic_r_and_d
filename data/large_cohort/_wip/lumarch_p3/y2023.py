from ppl import P

CONTEXT = (
    "FY2023 runs from 1 July 2022 to 30 June 2023. Lumarch Semiconductor Ltd, the Bristol fabless chip designer, changed "
    "ownership this year. After ChatGPT-style assistants appeared in late 2022 and demand for inference compute surged, "
    "Ardgowan Infrastructure Partners, an infrastructure fund, made a recommended cash offer for Lumarch Group plc on 14 "
    "November 2022; the scheme became effective on 28 March 2023 and the shares were delisted. Lumarch Semiconductor Ltd "
    "remains the claimant with unchanged identifiers. The fund's thesis was that Lumarch's chiplet, low-precision and "
    "power-efficiency expertise could address datacentre inference: Dr Helena Strand joined from a US GPU vendor in "
    "October 2022 and CAIRN, a datacentre inference accelerator programme, started in January 2023. Dr Priya "
    "Ramanathan became CTO in January 2023 on Prof. Graham Ashdown's retirement; Daniel Ekwueme replaced Catriona Bell "
    "as CFO in May 2023; the Head of Tax, Gwen Harcourt, left in March 2023. An Austin office opened as a US "
    "subsidiary, outside the UK claim. Headcount reached about 5,600 (about 3,980 in R&D). ORRERY-2 and TARN-64 "
    "completed; ORRERY-3, CAIRN-1 and CANTILEVER's coherence fabric started. The claim, filed with the Additional "
    "Information Form, is a large-company RDEC claim at 13% to 31 March 2023 and 20% from 1 April 2023, prepared by "
    "the R&D Tax Manager, Imran Sadiq, with Thornleigh Tax LLP. For April to June 2023 only, cloud compute for R&D "
    "simulation and model studies is included, identified by R&D project tags; production and demo use is excluded."
)

ERA = ("FY2023 (2022-23): use transformers and foundation models, large language models (LLMs), ChatGPT-style "
       "assistants (from November 2022), autoregressive decoding, KV cache, HBM3, chiplets and UCIe 1.0, CXL, NIST PQC "
       "selections (July 2022: lattice-based key encapsulation and signatures), first generative-AI pilots. Avoid: "
       "'agentic AI', MX/microscaling formats (OCP specification September 2023), FIPS 203/204 as published (August "
       "2024), hybrid-bonded SRAM stacking as an established product approach, mixture-of-experts as mainstream.")

OV = {
"LUM-2022-001": "CANTILEVER's die-to-die PHY project develops a link letting Lumarch assemble processors from chiplets on standard organic package substrate, targeting 16 GT/s per lane at under 0.5 pJ/bit and bit error rate under 1e-15, compliant with the UCIe 1.0 standard-package specification. The first test chip, taped out in June 2022 and measured from September 2022, reached only 12 GT/s: crosstalk between adjacent lanes and jitter on the forwarded clock closed the eye at higher rates. This year Dr Pawel Grabowski's team developed a crosstalk-cancelling receiver that subtracts a scaled copy of neighbouring lanes' transitions, a lower-jitter clock distribution with duty-cycle correction, and finer per-lane deskew calibrated during link training. Simulation calibrated to first silicon predicted 16.5 GT/s. A second test chip was taped out in April 2023. It is the largest project in the FY2023 claim.",
"LUM-2021-001": "ORRERY-2, Lumarch's mixed-precision edge NPU at 12nm, completed this year. It targeted 8 TOPS/W with per-layer 4/8-bit precision and under 1% mAP loss on object detectors, against published mixed-precision accelerators losing 1-5% mAP at 4 bits. First silicon (FY2021) reached 5.9 TOPS/W with accumulator overflow in 4-bit layers; the FY2022 redesign introduced selective 22-bit accumulators, per-channel shift scaling, overflow-aware training and a microcoded controller. Second silicon arrived in August 2022 and was characterised in September and October 2022 on 60 parts: 8.3 TOPS/W across ten reference networks and 0.8% average mAP loss on three detectors with 70% of compute at 4 bits. R&D ended in November 2022 at gate G3. Orrery 2 product tape-out and customer enablement were excluded.",
"LUM-2023-002": "CAIRN-1 started in January 2023 as Lumarch's first datacentre inference accelerator. Generating text with large transformer models (autoregressive decoding) is limited by memory bandwidth: every token requires reading all model weights and the growing key-value cache from high-bandwidth memory. Published results for GPUs and accelerators in 2022 showed under 40% of peak HBM bandwidth used during decoding at small batch sizes. CAIRN-1 seeks an architecture sustaining over 75% while scaling across several compute chiplets. In its first six months the team built an analytical and cycle-level model of decode on multi-chiplet systems, designed a streaming weight-fetch engine and a distributed KV-cache layout, and reached 68% sustained bandwidth efficiency in simulation with up to four chiplets. Dr Helena Strand leads the programme.",
"LUM-2023-001": "ORRERY-3 is Lumarch's third edge NPU generation, designed to run small transformer models at edge power budgets. Its starting point is the FY2022 feasibility study, which showed ORRERY-2 reaching only 9% utilisation on vision transformers because softmax and layer normalisation fell back to the host CPU, and that published integer-only approximations lost 2-3% accuracy. This year the Cambridge team, led technically by Dr Joaquim Ferreira, designed integer softmax using a polynomial-plus-lookup-table exponential with int8 inputs and wider internal accumulation, an integer layer normalisation with a fast reciprocal square root, and an attention dataflow that keeps query, key and value tiles on chip. Simulation on four small transformers gave 0.7% average accuracy loss. The test chip is being prepared for tape-out in August 2023.",
"LUM-2020-001": "TARN-64, Lumarch's 64-bit RISC-V application core with an eight-lane vector unit, completed this year, and with it the TARN programme. It aimed for twice the vector efficiency per mm2 of published open implementations. First silicon (FY2022) met efficiency but exposed a coherence fault in which vector loads could read stale data when a scalar store to the same line was in flight; the redesigned ordering logic was formally checked and taped out in June 2022. Second silicon, measured from October 2022, ran 10^10 stress operations without ordering violations and achieved 2.2 times the reference efficiency with RVV 1.0 compliance. R&D ended in December 2022. The vector unit design now feeds ORRERY-3 and CAIRN; product maintenance was excluded.",
"LUM-2023-003": "This CANTILEVER project develops a cache-coherent memory fabric spanning up to eight chiplets connected by CANTILEVER die-to-die links, so that CAIRN compute chiplets can share data with latency close to a single large die. Published multi-die coherence protocols (in server processors) used larger interposer bandwidth and fewer dies, and their designs were not public. Starting in October 2022, the team designed a directory-based protocol with home-node distribution across chiplets, built a cycle-level fabric simulator, and achieved 1.4 times monolithic latency for eight dies in simulation. In May 2023 formal model checking by Dr Mei-Lin Zhou's team found a deadlock under a rare combination of concurrent snoops and evictions. Protocol revision continues into FY2024.",
"LUM-2021-002": "BASTION-PQ develops side-channel-protected hardware for lattice-based post-quantum cryptography. In FY2022, masking removed leakage from the number-theoretic transform, but the conversion between arithmetic and Boolean masking used in compression leaked at about 1 million traces. NIST's July 2022 selection then fixed the key-encapsulation and signature algorithms to implement. This year the Edinburgh team implemented a bit-sliced conversion with register barriers, and the complete masked design met the target of no first-order leakage at 10 million traces on FPGA. Moving towards silicon, they found that the signature algorithm's rejection sampling leaked through timing, since the number of rejected attempts depends on secret values; a constant-time sampling schedule was designed. A test chip was taped out in May 2023.",
"LUM-2023-004": "FOXGLOVE-X is a compiler for running large transformer models across several CAIRN chiplets. It decides how to split models (tensor parallelism within layers, pipeline parallelism across layers) and where to place weights and the key-value cache so as to minimise traffic over die-to-die links. Published partitioning tools of the time assumed GPUs connected by uniform high-bandwidth links, not chiplets with non-uniform, lower-bandwidth links. This year the Manchester team built an MLIR-based partitioner with a cost model of CAIRN's links and compared its decisions with the CAIRN cycle-level simulator on three open transformer models of 7 to 70 billion parameters. The partitioner worked, but its cost model under-predicted die-to-die contention by about 30%, choosing poor splits. Work continues into FY2024.",
"LUM-2022-002": "This FOXGLOVE project developed quantisation-aware training so that 4-bit layers on ORRERY-2 keep detection accuracy within 1% mAP of int8. In FY2022 learned step-size quantisation with overflow constraints and automatic layer selection reached 1.6% loss, with feature-pyramid connections responsible for most of the remainder. This year the team introduced per-scale range calibration for feature-pyramid inputs and a short distillation phase from the int8 model. On three detectors average loss fell to 0.8% mAP with 70% of compute at 4 bits, confirmed on ORRERY-2 second silicon. R&D ended in October 2022, and the method became part of the FOXGLOVE flow. Customer tooling was excluded.",
"LUM-2023-005": "This BASTION project develops attestation for multi-chiplet systems: each chiplet must prove its identity and firmware integrity to the others at boot and while running, even when chiplets come from different sources, without relying on one monolithic root of trust. Published attestation standards addressed boards and servers, not dies in one package, and assumed external buses that attackers can monitor differently. This year the Edinburgh team designed a mutual attestation protocol using per-chiplet PUF-derived keys from earlier BASTION work and session keys over the die-to-die link, and emulated it on a four-FPGA system. Boot attestation completed in 4 ms; runtime re-attestation took 3 ms, too long for the target. Work continues into FY2024.",
"LUM-2023-006": "This CAIRN project studies how to integrate HBM3 memory stacks beside compute chiplets on organic substrate with silicon bridges, rather than on a full silicon interposer, while keeping signal-integrity margins at 6.4 Gb/s per pin. Published HBM integration used full interposers, and HBM3 had only recently reached products. This year the team modelled bridge channels, designed routing rules and built a test package with an HBM3 PHY test chip, measuring margins of 0.18 UI at 5.6 Gb/s and insufficient margin at 6.4 Gb/s on some byte lanes. Work continues into FY2024.",
"LUM-2022-003": "This ORRERY project developed an always-on camera pipeline detecting people at under 1 mW. In FY2022 a cascaded pipeline on an ORRERY-1 derivative reached 1.4 mW at 2 fps with 91% detection, dominated by sensor readout and memory wake-ups. This year the team implemented binned sensor readout with windowing guided by the first-stage network and retained SRAM banks that avoid wake-up energy, and moved the second stage to an ORRERY-2 derivative. Measured power was 0.85 mW at 2 fps with 92% detection over 300 hours of recorded scenes. R&D ended in March 2023. Customer camera integration was excluded.",
"LUM-2023-007": "This short study was Lumarch's first generative-AI pilot: running a 100-million-parameter language model on ORRERY-2, Lumarch's current edge NPU, to see what on-device text generation would need. Published on-device language models in early 2023 ran on phones with large memories and mobile GPUs. The team quantised an open model to 4/8 bits, compiled it with FOXGLOVE and measured generation speed: 2 tokens per second, limited by softmax and layer normalisation on the host CPU and by weight bandwidth from external memory. The study, completed in June 2023, confirmed ORRERY-3's attention support as essential and identified memory bandwidth as the next edge limit.",
"LUM-2022-004": "This CANTILEVER project developed fast co-simulation of die, package and board signal and power integrity for multi-chiplet systems. In FY2022 reduced-order models reached 8% accuracy against full-wave simulation for signal channels but struggled with power-network resonances. This year the team added frequency-dependent power-network macromodels with passivity enforcement and validated them against measurements on the CANTILEVER PHY test package, reaching 5% accuracy on both channels and power-delivery resonances with run-times under an hour. R&D ended in February 2023 and the method was adopted for CAIRN package design.",
"LUM-2022-008": "This exploratory project examines whether CXL-attached memory could stream neural-network weights to accelerators within latency budgets. In FY2022 an FPGA prototype met average latency but showed tail spikes over 1 us under mixed traffic. This year the team added accelerator-generated prefetch hints, letting the controller fetch weight blocks ahead of use, which removed most tail spikes for weight streaming. The rise of large-model inference shifted attention to the KV cache, whose access pattern is less predictable, and early tests showed prefetching less effective there. The work continues into FY2024.",
"LUM-2023-008": "This project examines what backside power delivery, announced by leading foundries for future nodes, would mean for Lumarch's physical design: power is delivered through the back of the wafer, freeing front-side wiring and reducing voltage drop. Published results in 2023 came from foundry test vehicles, and design-flow implications for dense accelerator arrays were unknown. This year Dr Stefan Brandauer's team built test layouts of a CAIRN compute tile using early foundry rules and estimated IR-drop and routing density changes. Work continues into FY2024.",
"LUM-2023-010": "This feasibility study asks whether co-packaged optics, where optical transceivers sit in the same package as the processor, could replace electrical links for scaling inference across many accelerator cards. Published co-packaged optics demonstrations focused on network switches, and laser reliability in hot accelerator packages was a known concern. This year the team built link-budget models and evaluated an optical engine sample with a CAIRN-class thermal profile, finding the link budget achievable with margin. Laser reliability at accelerator package temperatures is the main open question. Work continues into FY2024.",
"LUM-2022-012": "This CANTILEVER project develops a test strategy giving confidence that each chiplet is good before assembly, since a single bad die wastes the whole multi-chiplet package. Wafer probing cannot reach the fine-pitch die-to-die bumps directly. In FY2022 the team defined built-in self-test concepts. This year it implemented built-in self-test for the die-to-die lanes, using loop-back at reduced speed, and measured 94% lane-fault coverage on the PHY test chip; at-speed defects remain partly uncovered. Work continues into FY2024.",
"LUM-2023-009": "This CANTILEVER project developed transient thermal models for 2.5D packages combining compute chiplets and HBM stacks, needed because HBM must stay below about 95 C while sitting next to hot compute dies. Published compact models did not capture heat spreading through bridges and underfill accurately. The team built reduced models calibrated against detailed finite-element simulation and against thermal test-vehicle measurements, reaching accuracy within 3 C. The project completed in FY2023.",
"LUM-2023-012": "This BASTION project developed line-rate MACsec encryption for a zonal gateway in vehicle Ethernet architectures, where one controller links many vehicle domains and must encrypt multi-gigabit traffic with very low latency. Published MACsec engines were designed for network equipment with relaxed power budgets. The team designed a low-latency pipelined engine with key handling in a BASTION secure enclave, achieving 10 Gb/s at under 300 ns added latency within the power budget. The project completed in FY2023; product integration was excluded.",
}

def _phy():
    return dict(
        field="Electronic engineering: high-speed interconnect - die-to-die physical interface with crosstalk cancellation for chiplets on organic package substrate",
        dates="Started January 2022. FY2023 phase: first-silicon measurement (September-November 2022), receiver and clocking redesign (December 2022 to March 2023), second test chip taped out April 2023. Measurement in FY2024.",
        people=[P["anyanwu"], P["grabowski"], P["brandauer"]],
        baseline_facts=[
            "UCIe 1.0 (March 2022) specified standard-package links up to 16 GT/s; few silicon results had been published by 2022-23.",
            "Published high-bandwidth die-to-die links at 0.3-0.5 pJ/bit used silicon interposers or bridges; organic-substrate links ran at lower rates.",
            "Lumarch's first CANTILEVER PHY test chip (taped out June 2022, measured from September 2022) reached 12 GT/s at 0.44 pJ/bit; at 16 GT/s the eye closed.",
            "Measurements attributed about 60% of eye closure to near-end and far-end crosstalk between adjacent lanes and about 30% to forwarded-clock jitter.",
            "Crosstalk cancellation was used in long-reach SerDes with power-hungry equalisers, but not in short-reach, low-energy parallel links.",
            "Lumarch's FY2023 co-simulation method predicts channel behaviour within 5% of full-wave results.",
        ],
        advance_facts=[
            "16 GT/s per lane on standard organic substrate at under 0.5 pJ/bit.",
            "Bit error rate under 1e-15 without forward error correction.",
            "Crosstalk cancellation in a parallel die-to-die link adding under 0.05 pJ/bit.",
        ],
        uncertainties=[
            ("Whether a low-energy crosstalk canceller could remove enough interference to reopen the eye at 16 GT/s.", "Crosstalk coefficients vary with routing and process; whether a simple scaled-subtraction canceller could track them was unknown."),
            ("Whether duty-cycle correction and revised clock distribution could cut forwarded-clock jitter by the required 40%.", "Jitter sources on the forwarded clock had not been separated in published short-reach links."),
            ("Whether finer per-lane deskew could be calibrated within UCIe link-training time.", "Finer steps lengthen calibration."),
            ("Whether all these additions would stay within 0.5 pJ/bit.", "First silicon was already at 0.44 pJ/bit."),
        ],
        work_chronology=[
            ("September 2022", "Measured first silicon on 24 parts across lanes and data rates.", "12 GT/s error-free; eye closed at 16 GT/s; 0.44 pJ/bit."),
            ("November 2022", "Separated eye-closure sources with lane-pattern and clock-isolation tests.", "Crosstalk about 60%, clock jitter about 30%."),
            ("January 2023", "Designed a two-tap crosstalk canceller using neighbouring lanes' transitions.", "Simulated eye opening at 16 GT/s improved by 45%; energy +0.03 pJ/bit."),
            ("February 2023", "Redesigned clock distribution with duty-cycle correction.", "Simulated jitter reduced 42%."),
            ("March 2023", "Finer deskew within link training; full-link simulation calibrated to first silicon.", "16.5 GT/s predicted at 0.47 pJ/bit; training time within UCIe limits."),
            ("April 2023", "Second test chip taped out.", "Taped out; silicon expected September 2023."),
        ],
        outcome_and_boundary=[
            "The causes of the speed shortfall were identified and addressed in design; silicon proof is outstanding.",
            "Measurement in FY2024 will decide whether 16 GT/s at under 0.5 pJ/bit is achieved.",
            "Use of the PHY in CAIRN product chiplets will be product engineering and excluded.",
        ],
    )

def _o2():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - mixed-precision (4/8-bit) neural processing unit for edge vision at 12nm",
        dates="Started July 2020. FY2023 phase: second-silicon characterisation August-October 2022. R&D ended November 2022 at gate G3.",
        people=[P["ramanathan"], P["ferreira"], P["abernethy"]],
        baseline_facts=[
            "Published mixed-precision accelerators lost 1-5% mAP on detectors at 4 bits.",
            "Lumarch's first ORRERY-2 silicon reached 5.9 TOPS/W with up to 4% mAP loss from 4-bit accumulator overflow.",
            "The FY2022 redesign used selective 22-bit accumulators (2.5% area), per-channel shift scaling and overflow-aware training, predicting 0.9% mAP loss.",
            "A microcoded controller and rebalanced clock tree cut control and clock power by 38% post-layout, projecting 8.1 TOPS/W.",
            "The second test chip was taped out in May 2022.",
        ],
        advance_facts=[
            "8 TOPS/W on edge vision networks on silicon.",
            "Under 1% mAP loss on detectors with most compute at 4 bits.",
            "Overflow-free 4-bit operation.",
        ],
        uncertainties=[
            ("Whether the selective accumulator map would cover all reference networks on silicon.", "The map came from 40 networks and might miss rare cases."),
            ("Whether silicon power would match the redesigned models.", "Power had been under-estimated once."),
            ("Whether accuracy would hold across temperature with per-channel scaling.", "No temperature effect expected, but untested."),
        ],
        work_chronology=[
            ("August 2022", "Bring-up of second silicon.", "Functional on first power-up."),
            ("September 2022", "Efficiency on ten networks across 60 parts.", "8.3 TOPS/W average."),
            ("September 2022", "Saturation counters on 40 networks.", "No overflow events."),
            ("October 2022", "Detector accuracy with 70% of compute at 4 bits.", "0.8% average mAP loss."),
            ("November 2022", "Gate G3 review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 8.3 TOPS/W and 0.8% mAP loss on silicon.",
            "R&D ended in November 2022.",
            "Orrery 2 product tape-out, qualification and customer enablement were excluded.",
        ],
    )

def _cairn():
    return dict(
        field="Computer science and electronic engineering: computer architecture for AI inference - memory-bandwidth-efficient accelerator for autoregressive transformer decoding across chiplets",
        dates="Started January 2023 (FY2023, first six months). Workload analysis January-February 2023; architecture and simulator development March-June 2023. Continues into FY2024.",
        people=[P["strand"], P["anyanwu"], P["abernethy"]],
        baseline_facts=[
            "Autoregressive decoding generates one token at a time, so each step must read all model weights and the key-value (KV) cache; at small batch sizes, performance is limited by memory bandwidth, not compute.",
            "Published measurements on GPUs and accelerators in 2022 showed under 40% of peak HBM bandwidth used during decode at batch sizes of 1-8.",
            "HBM3 offers about 800 GB/s per stack, but achieved bandwidth depends on access patterns and controller scheduling.",
            "Published multi-chip inference systems relied on uniform high-bandwidth links between GPUs; chiplet-based designs with non-uniform die-to-die links had little published analysis.",
            "Lumarch's CANTILEVER PHY reached 12 GT/s on first silicon (September 2022), with 16 GT/s targeted on second silicon.",
            "Lumarch's experience was in edge NPUs (ORRERY-2: 8.3 TOPS/W), not datacentre memory systems.",
        ],
        advance_facts=[
            "Sustain over 75% of peak HBM bandwidth during decode at small batch, nearly double published figures.",
            "Maintain that efficiency when scaling across four to eight compute chiplets.",
            "An architecture validated by cycle-level simulation against measured silicon components.",
        ],
        uncertainties=[
            ("Whether a streaming weight-fetch engine could keep HBM channels saturated with decode's access pattern.", "Decode mixes large sequential weight reads with irregular KV-cache reads; scheduling to keep all channels busy was not established."),
            ("How to lay out the KV cache across chiplets to avoid die-to-die traffic hot spots.", "KV-cache size and access depend on sequence length and batch; no published layout addressed chiplets."),
            ("Whether the on-chip network would scale to eight chiplets without saturating.", "Traffic patterns across chiplets were not characterised."),
        ],
        work_chronology=[
            ("January 2023", "Characterised decode workloads for open models of 7-70 billion parameters.", "Weights 70-90% of bytes read at batch 1; KV cache dominates at long sequences."),
            ("February 2023", "Built an analytical model of decode bandwidth on multi-chiplet systems.", "Identified HBM channel idle time from read-write turnarounds as a main loss."),
            ("April 2023", "Designed a streaming weight-fetch engine with channel-aware interleaving.", "Model predicted 74% efficiency on one chiplet."),
            ("May 2023", "Designed a distributed KV-cache layout.", "Die-to-die traffic reduced 35% versus naive placement."),
            ("June 2023", "Cycle-level simulation with up to four chiplets.", "68% sustained bandwidth efficiency."),
        ],
        outcome_and_boundary=[
            "68% bandwidth efficiency in simulation at four chiplets; the 75% target and eight-chiplet scaling remain open.",
            "Work continues into FY2024 with a compute-chiplet test vehicle.",
            "Customer engagement and business development by the Austin office are not R&D and not in this UK claim.",
        ],
    )

def _o3():
    return dict(
        field="Computer science and electronic engineering: machine-learning hardware - integer attention, softmax and layer normalisation in an edge neural processing unit for small transformers",
        dates="Started July 2022 (FY2023, first year). Algorithm and architecture design July 2022 to April 2023; RTL and verification to June 2023. Tape-out planned August 2023 (FY2024).",
        people=[P["ferreira"], P["abernethy"], P["ramanathan_cto"]],
        baseline_facts=[
            "Small transformer models (vision transformers from 2020; small language and speech models) were becoming edge workloads by 2022-23.",
            "Integer-only transformer methods published in 2021-22 approximated softmax and layer normalisation but lost 2-3% accuracy and had no efficient edge hardware mapping.",
            "Lumarch's FY2022 study showed ORRERY-2 at 9% utilisation on vision transformers, with softmax and layer normalisation on the host CPU taking 70% of runtime.",
            "Lumarch's FY2023 pilot ran a 100M-parameter language model on ORRERY-2 at 2 tokens per second for the same reasons.",
            "Attention generated three times the activation traffic of comparable CNNs on ORRERY-2's dataflow.",
            "ORRERY-2 achieved 8.3 TOPS/W on CNNs (November 2022).",
        ],
        advance_facts=[
            "Run small transformers entirely on the NPU with under 0.5% accuracy loss versus floating point.",
            "About 6 TOPS/W on transformer workloads.",
            "An attention dataflow keeping query, key and value tiles on chip.",
        ],
        uncertainties=[
            ("Whether a polynomial-plus-lookup-table exponential with int8 inputs and wider accumulation could make softmax accurate enough.", "Error compounds through normalisation; the required internal precision was unknown."),
            ("Whether integer layer normalisation with a fast reciprocal square root would keep accuracy.", "Variance computation needs wide range; integer methods had lost accuracy."),
            ("Whether attention could be tiled on chip without the memory traffic seen on ORRERY-2.", "Sequence lengths vary and tiles must fit limited SRAM."),
        ],
        work_chronology=[
            ("August 2022", "Error analysis of softmax approximations.", "16-bit internal accumulation needed for under 0.5% loss."),
            ("October 2022", "Designed integer softmax and layer normalisation units.", "Simulated loss 0.9% on four models."),
            ("December 2022", "Designed an on-chip attention dataflow.", "Activation traffic reduced 2.6x versus ORRERY-2."),
            ("February 2023", "Refined lookup table and range scaling.", "Loss 0.7%."),
            ("April 2023", "Power estimate post-synthesis.", "6.2 TOPS/W projected on transformer workloads."),
            ("June 2023", "RTL complete and verification in progress.", "Tape-out scheduled August 2023."),
        ],
        outcome_and_boundary=[
            "Design projected to meet efficiency but accuracy (0.7%) slightly above the 0.5% target in simulation.",
            "Silicon proof in FY2024 will decide the outcome.",
            "No product work took place.",
        ],
    )

def _tarn64():
    return dict(
        field="Computer science and electronic engineering: processor microarchitecture - RISC-V RV64 application core with vector unit and coherent memory ordering",
        dates="Started September 2019. FY2023 phase: second silicon measured October-December 2022. R&D ended December 2022; the TARN programme then closed.",
        people=[P["pennant"], P["zhou"]],
        baseline_facts=[
            "RVV 1.0 was ratified in November 2021.",
            "Published open RISC-V vector implementations reached under 50% lane utilisation.",
            "Lumarch's first TARN-64 silicon achieved 2.1x efficiency but showed stale vector loads in 1 of 10^7 operations.",
            "A software workaround cost 15% (2.0x efficiency).",
            "Redesigned ordering logic passed bounded memory-model checking and was taped out in June 2022.",
        ],
        advance_facts=[
            "2x vector efficiency per mm2 on silicon with correct memory ordering.",
            "RVV 1.0 compliance.",
            "Fix costing under 2% performance.",
        ],
        uncertainties=[
            ("Whether the ordering fix would hold under silicon stress.", "Bounded checking might miss deep cases."),
            ("Whether the fix's performance cost matched simulation.", "Real memory timing differs."),
            ("Whether other ordering issues remained.", "Stress coverage was finite."),
        ],
        work_chronology=[
            ("October 2022", "Stress tests of 10^10 operations.", "No ordering violations."),
            ("November 2022", "Benchmark suite.", "2.2x efficiency."),
            ("November 2022", "RVV 1.0 compliance suite.", "Passed."),
            ("December 2022", "Gate G3 review.", "R&D complete; TARN programme closed."),
            ("December 2022", "Hand-over of vector unit design to ORRERY-3 and CAIRN teams.", "Documented."),
        ],
        outcome_and_boundary=[
            "Resolved: 2.2x efficiency with correct ordering.",
            "R&D ended in December 2022.",
            "Product maintenance of TARN cores is excluded.",
        ],
    )

def _coh():
    return dict(
        field="Computer science and electronic engineering: computer architecture - directory-based cache coherence fabric across multiple chiplets",
        dates="Started October 2022 (FY2023, first year). Protocol design and simulator October 2022 to March 2023; formal checking April-June 2023. Continues into FY2024.",
        people=[P["anyanwu"], P["zhou"], P["strand"]],
        baseline_facts=[
            "Server processors used multi-die coherence with proprietary protocols on interposers or high-bandwidth links; their designs were not published in detail.",
            "Published coherence research assumed uniform networks; chiplets connected by lower-bandwidth die-to-die links create non-uniform latency.",
            "UCIe 1.0 defines physical and adapter layers but leaves coherence protocols to higher layers.",
            "Lumarch's CANTILEVER PHY offered 12 GT/s on first silicon, with 16 GT/s expected.",
            "Lumarch had no coherence protocol design experience beyond TARN-64's single-die L2.",
        ],
        advance_facts=[
            "Coherent sharing across up to eight chiplets with latency within 1.5x of a monolithic design.",
            "A formally verified deadlock-free protocol.",
            "Bandwidth overhead under 10% of die-to-die capacity.",
        ],
        uncertainties=[
            ("Whether distributing directory home nodes across chiplets would keep latency within 1.5x.", "Latency depends on traffic patterns across non-uniform links."),
            ("Whether the protocol would be deadlock-free under all combinations of messages.", "Multi-die protocols have large state spaces; manual reasoning is unreliable."),
            ("Whether coherence traffic would fit within die-to-die bandwidth.", "Snoop traffic grows with die count."),
        ],
        work_chronology=[
            ("November 2022", "Designed a directory protocol with distributed home nodes.", "Specification complete."),
            ("January 2023", "Built a cycle-level fabric simulator.", "Running inference traffic traces."),
            ("March 2023", "Simulated eight dies.", "1.4x monolithic latency; 7% bandwidth overhead."),
            ("May 2023", "Formal model checking.", "Deadlock found under concurrent snoops and evictions."),
            ("June 2023", "Analysed deadlock.", "Cause traced to shared virtual channel; revision started."),
        ],
        outcome_and_boundary=[
            "Latency and bandwidth targets met in simulation; protocol not yet deadlock-free.",
            "Protocol revision and FPGA emulation continue in FY2024.",
            "No product work took place.",
        ],
    )

def _pq():
    return dict(
        field="Computer science and electronic engineering: hardware security - masked, constant-time hardware for NIST-selected lattice-based post-quantum cryptography",
        dates="Started September 2020. FY2023 phase: bit-sliced conversion (July-October 2022), full masked design FPGA validation (November 2022 to February 2023), constant-time rejection sampling (March-April 2023), test chip taped out May 2023.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "NIST selected a module-lattice key-encapsulation scheme and a module-lattice signature scheme in July 2022; draft standards were expected later.",
            "Published masked hardware for these schemes was scarce; software masked implementations were 5-10x slower than unmasked.",
            "Lumarch's FY2022 masked NTT removed leakage to 5 million traces at 2.2x area.",
            "FY2022 tests found leakage at about 1 million traces in arithmetic-to-Boolean conversion in the compression step.",
            "Rejection sampling in the signature scheme takes a variable number of attempts that depends on secret data, a known timing risk.",
        ],
        advance_facts=[
            "No first-order leakage at 10 million traces for both schemes.",
            "Constant-time operation of signature generation.",
            "Area under 2.5x unprotected.",
        ],
        uncertainties=[
            ("Whether a bit-sliced conversion with register barriers would remove conversion leakage.", "Bit-sliced designs have many glitch paths."),
            ("Whether rejection sampling could be made constant-time without excessive slowdown.", "Fixed iteration counts cost performance."),
            ("Whether FPGA results would transfer to silicon.", "Leakage on ASIC differs from FPGA."),
        ],
        work_chronology=[
            ("September 2022", "Implemented bit-sliced conversion with barriers.", "Area 2.35x total."),
            ("December 2022", "TVLA on full design (10 million traces).", "No first-order leakage."),
            ("February 2023", "Timing analysis of signature generation.", "Timing varied with secret-dependent rejection count."),
            ("April 2023", "Designed a constant-time sampling schedule.", "Signing slowed 18%."),
            ("May 2023", "Test chip taped out.", "Taped out."),
        ],
        outcome_and_boundary=[
            "FPGA leakage targets met; silicon validation outstanding.",
            "Silicon tests and second-order analysis continue in FY2024.",
            "No product work took place.",
        ],
    )

def _foxx():
    return dict(
        field="Computer science: compilers and parallel computing - partitioning large transformer models across chiplets with non-uniform die-to-die links",
        dates="Started October 2022 (FY2023, first year). Partitioner design and evaluation through June 2023. Continues into FY2024.",
        people=[P["aldous"], P["strand"]],
        baseline_facts=[
            "Published model-parallel systems (tensor and pipeline parallelism) assumed GPUs connected by uniform high-bandwidth links.",
            "Automatic partitioning tools of 2021-22 optimised for GPU clusters using profiling on hardware.",
            "Chiplet systems have non-uniform, lower-bandwidth die-to-die links, so placement matters more.",
            "Lumarch's FOXGLOVE compiler reached 74% utilisation on ORRERY with hybrid cost models, but for single-die NPUs.",
            "No CAIRN silicon existed; decisions must rely on models and simulation.",
        ],
        advance_facts=[
            "Automatic partitioning of 7-70 billion parameter models across chiplets within 10% of the best split found by exhaustive simulation.",
            "Placement of weights and KV cache to minimise die-to-die traffic.",
            "A cost model within 10% of cycle-level simulation.",
        ],
        uncertainties=[
            ("Whether an analytic model could capture die-to-die contention.", "Contention depends on overlapping traffic flows."),
            ("Whether the search space could be explored within acceptable compile time.", "Model size and chiplet count increase the space."),
            ("How to place a growing KV cache.", "KV cache size changes during generation."),
        ],
        work_chronology=[
            ("November 2022", "MLIR partitioner with tensor and pipeline options.", "Functional on three open models."),
            ("January 2023", "Built a cost model of CAIRN die-to-die links.", "Integrated."),
            ("March 2023", "Compared with CAIRN cycle-level simulator.", "Contention under-predicted by about 30%."),
            ("May 2023", "Analysed poor splits.", "Partitioner favoured tensor parallelism across dies too often."),
            ("June 2023", "Defined a contention-aware model approach.", "For FY2024."),
        ],
        outcome_and_boundary=[
            "Partitioner functional; cost-model accuracy is the open problem.",
            "Work continues into FY2024.",
            "No product work took place.",
        ],
    )

def _qat():
    return dict(
        field="Computer science: machine learning - quantisation-aware training for 4-bit object-detection networks on integer accelerators",
        dates="Started September 2021. FY2023 phase: feature-pyramid calibration and distillation July-September 2022; silicon confirmation October 2022. R&D ended October 2022.",
        people=[P["aldous"], P["abernethy"]],
        baseline_facts=[
            "Published 4-bit methods lost 2-4% mAP on compact detectors.",
            "Lumarch's FY2022 method reached 1.6% loss with 70% of compute at 4 bits.",
            "Feature-pyramid connections caused 60% of the residual loss.",
            "Overflow-aware constraints were already integrated with ORRERY-2 accumulators.",
            "ORRERY-2 second silicon became available in August 2022.",
        ],
        advance_facts=[
            "Under 1% mAP loss with most compute at 4 bits.",
            "Confirmed on silicon.",
            "Integrated into the FOXGLOVE flow.",
        ],
        uncertainties=[
            ("Whether per-scale range calibration would fix feature-pyramid loss.", "Interaction with shared scales was untested."),
            ("Whether distillation would help at 4 bits.", "Results in literature were mixed."),
            ("Whether silicon results would match simulation.", "Rounding behaviour on hardware may differ."),
        ],
        work_chronology=[
            ("July 2022", "Per-scale range calibration.", "1.1% loss."),
            ("August 2022", "Short distillation from int8 model.", "0.8% loss."),
            ("September 2022", "Repeated on three detectors.", "0.8% average."),
            ("October 2022", "Silicon confirmation on ORRERY-2.", "Matched within 0.1%."),
            ("October 2022", "Final review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: 0.8% average mAP loss on silicon.",
            "R&D ended in October 2022.",
            "Customer tooling was excluded.",
        ],
    )

def _att():
    return dict(
        field="Computer science and electronic engineering: hardware security - mutual attestation and root of trust for multi-chiplet systems",
        dates="Started November 2022 (FY2023, first year). Protocol design and four-FPGA emulation through June 2023. Continues into FY2024.",
        people=[P["mackintosh"], P["anyanwu"]],
        baseline_facts=[
            "Published attestation standards for devices and servers (2020-22) assumed board-level buses and a single root of trust.",
            "Multi-chiplet packages may combine dies from different sources, each needing to verify the others.",
            "Die-to-die links are inside the package but can be probed in some attack models.",
            "Lumarch's BASTION SRAM PUF provides per-die keys with 4e-10 failure probability.",
            "UCIe 1.0 did not define security protocols.",
        ],
        advance_facts=[
            "Mutual attestation of up to eight chiplets at boot within 5 ms.",
            "Runtime re-attestation within 50 us.",
            "No single monolithic root of trust.",
        ],
        uncertainties=[
            ("Whether PUF-derived keys could support mutual attestation among chiplets of different origin.", "Key provisioning across suppliers was undefined."),
            ("Whether runtime re-attestation could be made fast enough.", "Full public-key operations take milliseconds."),
            ("Whether session keys over die-to-die links resist link probing.", "Attack models were new."),
        ],
        work_chronology=[
            ("December 2022", "Protocol design with PUF keys and certificates.", "Specification complete."),
            ("February 2023", "Four-FPGA emulation.", "Functional."),
            ("April 2023", "Boot attestation measured.", "4 ms."),
            ("May 2023", "Runtime re-attestation.", "3 ms; too slow."),
            ("June 2023", "Designed symmetric session-key scheme for runtime checks.", "For FY2024."),
        ],
        outcome_and_boundary=[
            "Boot attestation met target; runtime attestation open.",
            "Work continues into FY2024.",
            "No product work took place.",
        ],
    )

AIF = {
    "LUM-2022-001": _phy(), "LUM-2021-001": _o2(), "LUM-2023-002": _cairn(), "LUM-2023-001": _o3(),
    "LUM-2020-001": _tarn64(), "LUM-2023-003": _coh(), "LUM-2021-002": _pq(), "LUM-2023-004": _foxx(),
    "LUM-2022-002": _qat(), "LUM-2023-005": _att(),
}

_EXTRA = {
"LUM-2023-006": " Failing lanes were those with the longest bridge routes, where reflections from via transitions closed the eye.",
"LUM-2022-003": " The work was carried out by the Cambridge AI Centre.",
"LUM-2022-004": " The main uncertainty this year was whether reduced-order power-network models could stay passive and stable across frequency while matching measured resonances.",
"LUM-2022-008": " The FPGA prototype used synthetic traces derived from CAIRN's simulator. The main open question is whether any prefetch strategy suits KV-cache access.",
"LUM-2023-008": " The main uncertainty is whether the dense, regular MAC arrays in CAIRN gain as much from backside power as published logic test vehicles suggest, given different current-density profiles. Early layouts showed promising IR-drop reductions but new constraints on cell placement near backside contacts.",
"LUM-2023-010": " The thermal evaluation used a heater test vehicle mimicking CAIRN power maps. Laser lifetime at the measured temperatures could not be established from vendor data, which is the main open question.",
"LUM-2022-012": " The main uncertainty is detecting at-speed defects such as marginal bumps, which only show at full data rate. An at-speed loop-back mode using the PHY's own clocking is being designed for the next test chip. The results will inform CAIRN's wafer-sort plan.",
"LUM-2023-009": " The main uncertainty was modelling heat flow through bridge dies and underfill, whose properties were poorly specified. Measured material properties from thermal test vehicles solved this. The models now run in seconds rather than hours, so package designers can explore many floorplans. They were adopted for CAIRN package design.",
"LUM-2023-012": " The main uncertainty was keeping latency low while switching keys between many traffic streams. A key cache with precomputed round keys solved this. Testing used 16 simultaneous streams with frequent key rotation.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

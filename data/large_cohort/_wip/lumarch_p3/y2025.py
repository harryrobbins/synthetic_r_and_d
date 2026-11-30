from ppl import P

CONTEXT = (
    "FY2025 runs from 1 July 2024 to 30 June 2025. Lumarch Semiconductor Ltd, the Bristol fabless chip designer owned by "
    "Ardgowan Infrastructure Partners, grew strongly as its Edge business recovered and its first CAIRN-1 engineering "
    "systems shipped to datacentre design partners. Headcount reached about 7,400 (about 5,280 in R&D). The CTO, Dr "
    "Priya Ramanathan, was elected a Fellow of the Royal Academy of Engineering. The CAIRN family dominates R&D: "
    "CAIRN-1 integration, hardware KV-cache compression, the new CAIRN-2 decoding work and studies for long-context "
    "agentic workloads, alongside CANTILEVER 3D-stacked SRAM. Microscaling numerics, the CANTILEVER coherence fabric and "
    "BASTION's post-quantum hardware completed. This is Lumarch's first claim under the merged R&D scheme (its period "
    "began on 1 July 2024), at 20%, prepared by the Group Tax Director, Marcus Lindqvist, and the R&D Tax Manager, "
    "Imran Sadiq, with Thornleigh Tax LLP. Staff in Bangalore and Austin are employed by overseas subsidiaries and were "
    "never in the claim; two externally provided contractors working from Poland through a UK agency on CAIRN "
    "verification were excluded from 1 July 2024 because no exception applied. Thornleigh reviewed customer-funded work "
    "under the merged-scheme contracting rules: a customer-specified customisation of CAIRN-1 for one hyperscaler is "
    "excluded, while Lumarch's own platform R&D, which it decided to undertake independently, is claimed. Cloud compute "
    "is included for R&D-tagged work only. Staff costs come from the agreed time-recording method. R&D ends at gate G3."
)

ERA = ("FY2025 (2024-25): use LLM inference at scale, agentic AI workloads, reasoning models (from late 2024), long "
       "context (hundreds of thousands to a million tokens), speculative decoding and multi-token prediction, "
       "mixture-of-experts, MX FP4/FP6/FP8, HBM3E, UCIe 2.0 including the 3D specification (August 2024), hybrid "
       "bonding, FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA) published August 2024, confidential computing, liquid cooling. "
       "Avoid technologies announced after mid-2025.")

OV = {
"LUM-2023-002": "CAIRN-1 is Lumarch's datacentre inference accelerator, designed to sustain over 75% of peak HBM bandwidth during autoregressive decoding across up to eight compute chiplets, against published figures under 40% at small batch. In FY2024 the redesigned two-plane on-chip network gave 71% for eight chiplets in simulation, and the first test vehicle sustained 74% on a chiplet pair, with simulator correlation within 4% (9% for long-context cases). This year the team built the CAIRN-1 full test system with four compute chiplets, the coherence fabric, MX low-precision datapaths and hardware KV paging, and investigated how these interact. The system sustained 73% of HBM bandwidth on four chiplets, and FP6 weights raised decode throughput 1.9 times over FP8. Long-context correlation improved to 5%. Eight-chiplet validation continues. CAIRN-1 is the largest project in the FY2025 claim.",
"LUM-2024-001": "This CANTILEVER project stacks SRAM dies on CAIRN compute dies by hybrid bonding to triple on-chip memory. In FY2024 a thermal test vehicle showed hotspots 18 C hotter than modelled beneath the compute array, because the bonded SRAM layer and bond interface impeded heat flow more than assumed. This year Dr Stefan Brandauer's team measured bond-interface thermal resistance directly, added thermal through-silicon vias in SRAM regions above compute hotspots, and redesigned the power-delivery mesh through the SRAM die so that power TSVs also conduct heat. A second thermal test vehicle measured in December 2024 showed hotspots 6 C above an unstacked design, against a 5 C target. The first stacked SRAM test chip was taped out in March 2025, and results are due in FY2026.",
"LUM-2024-003": "This CAIRN project compresses and pages the key-value cache in hardware so that long contexts fit in HBM. In FY2024 hardware paging cost only 2%, but uniform 4-bit KV quantisation lost 6 points on long-context retrieval at 32,000 tokens, with the loss concentrated in a few attention heads and tokens. This year Dr Kojo Amankwah's team developed mixed-precision KV storage in which a hardware unit scores each token's importance from attention statistics and keeps important tokens at 8 bits and the rest at 4 or 2 bits. In the CAIRN simulator and on the full test system, the average was 3.6 bits per value with a 1.4-point loss at 32,000 tokens, and 128,000-token contexts fitted on four chiplets. Reducing the loss below 1 point continues into FY2026.",
"LUM-2024-002": "This CAIRN project developed hardware for microscaling (MX) FP4, FP6 and FP8 formats, in which blocks of 32 values share one scale. In FY2024 the datapath was verified on silicon at full throughput and FP6 weights with FP8 activations stayed within 0.3% of FP16 accuracy, but FP4 weights lost 2.1% because of outlier values within blocks. This year Dr Ruth Abernethy's team developed per-block outlier handling: a small number of outlier values per block are stored separately at higher precision with a compact index, which the datapath merges at full rate. On three open language models FP4 weights came within 0.8% of FP16. The uncertainty was resolved in January 2025 and R&D ended at gate G3.",
"LUM-2023-004": "FOXGLOVE-X partitions large transformer models across CAIRN chiplets and places weights and KV cache to minimise die-to-die traffic. In FY2024 its contention-aware cost model came within 11% of measurements and its partitions within 6% of the best found by exhaustive simulation. This year the Manchester team recalibrated the model on the CAIRN-1 full test system, reaching 8% error, and extended the compiler to mixture-of-experts models, deciding which experts to place on which chiplets from routing statistics, and to long-context decoding, placing KV pages across chiplets as context grows. On two open MoE models expert placement cut die-to-die traffic by 31% against round-robin placement. Long-context placement remains under development and continues into FY2026.",
"LUM-2023-003": "This CANTILEVER project developed a cache-coherent memory fabric across up to eight chiplets, with latency close to a single large die. In FY2024 a revised protocol with separate virtual channels was proven deadlock-free for eight dies, achieved 1.3 times monolithic latency in eight-die FPGA emulation, and worked on a two-die silicon test. This year the fabric ran on the four-chiplet CAIRN-1 full test system and on an eight-die configuration using two linked test systems, executing 10^12 coherent transactions without errors and measuring 1.3 times monolithic latency with 6% bandwidth overhead. R&D ended in February 2025 at gate G3. Use of the fabric in CAIRN product chiplets is excluded.",
"LUM-2021-002": "BASTION-PQ, Lumarch's post-quantum cryptography hardware project, completed this year. It developed side-channel-protected hardware for the lattice-based key encapsulation and signature algorithms that NIST published as FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA) in August 2024. By FY2024 the two-share masked design showed no first-order leakage at 50 million traces on silicon, but second-order analysis found leakage at about 20 million traces. This year the Edinburgh team implemented three-share masking with shared randomness and taped out a revised chip; measured from December 2024, it showed no first- or second-order leakage at 100 million traces, at 1.6 times the unmasked area, and passed the final standards' test vectors. R&D ended in March 2025.",
"LUM-2025-001": "CAIRN-2 is the next step in Lumarch's inference silicon: hardware support for speculative and multi-token decoding. In speculative decoding a small draft model proposes several tokens which the large model verifies in one pass, raising tokens per second. Published systems in 2024 did this in software, copying and rolling back the key-value cache with 20-40% overhead, and multi-token prediction heads were only beginning to appear in open models. CAIRN-2 aims to let draft and verify passes share the KV cache in hardware with under 5% overhead. Building on a FY2024 feasibility study, this year the team designed a versioned KV-cache scheme with hardware rollback and a verification scheduler, and modelled them with traces from three open models, measuring 6% overhead in simulation.",
"LUM-2024-004": "This BASTION project develops memory encryption with integrity protection for CAIRN so customers can run proprietary models on shared infrastructure. In FY2024 counter-mode encryption cost only 1.5% of HBM bandwidth, but a conventional integrity tree added 7%. This year the Edinburgh team designed a coarse-grained integrity scheme matched to inference access patterns: weights, which are read-only during serving, are protected with per-tile authentication codes checked when streamed, while KV pages use a shallow tree. In the CAIRN simulator total overhead fell to 2.4%. Security analysis of replay attacks on KV pages found one weakness, which is being addressed. Implementation on silicon is planned for FY2026.",
"LUM-2023-005": "This BASTION project develops attestation for multi-chiplet systems so chiplets of different origin can verify each other at boot and while running. In FY2024 boot attestation took 3.6 ms on the CAIRN-1 test vehicle, but runtime re-attestation took 210 us in emulation, limited by cryptographic engine latency, against a 50 us target. This year the team added a dedicated lightweight authentication engine to each chiplet's security block and pipelined the challenge-response exchange over the die-to-die link, achieving 48 us on the CAIRN-1 full test system in April 2025. Attention has now moved to 3D-stacked dies, such as CANTILEVER's SRAM die, which have no external pins and must be attested only through the bonded interface. Work continues into FY2026.",
"LUM-2025-002": "This CAIRN project develops power delivery and a liquid-cooling interface for CAIRN modules drawing about 1 kW. Published accelerator modules at this power used proprietary designs, and Lumarch's packages had been designed for air cooling at lower power. The uncertainties are delivering more than 1,000 A at sub-1 V with acceptable losses through the package, and achieving low enough thermal resistance from the stacked dies to a cold plate. This year Dr Elin Pryce and Dr Stefan Brandauer's teams designed a vertical power-delivery scheme through the package substrate and a lid with an integrated cold-plate interface, and built a thermal and electrical test module, measuring thermal resistance 15% above target. Work continues into FY2026.",
"LUM-2024-005": "This CAIRN project develops hardware support for mixture-of-experts models, where each token is routed to a few of many expert sub-networks spread across chiplets. In FY2024 a hardware dispatch queue reduced simulated load imbalance from 2.3 times to 1.3 times. This year the team implemented the queue in FPGA emulation of four chiplets and tested it with routing traces from three open MoE models, including one with fine-grained experts released in early 2025. Imbalance was 1.25 times, but dispatch latency at small batch reduced decode speed by 7%. Work on latency hiding continues into FY2026, together with the FOXGLOVE-X expert placement work.",
"LUM-2024-007": "This CAIRN project develops integrated voltage regulators in the package to handle current steps of hundreds of amps on CAIRN compute chiplets. In FY2024 the first test vehicle reached 86% efficiency but 9% droop on 500 A steps, against a 5% target. This year Dr Elin Pryce's team added feed-forward from the CAIRN scheduler, which signals upcoming decode bursts several microseconds ahead, building on Lumarch's 2020 predictive LDO technique, and redesigned phase-shedding control. A second test vehicle measured in May 2025 showed 6% droop at 87% efficiency. Further work on the inductor design continues into FY2026.",
"LUM-2024-010": "This CAIRN project develops a lightweight scale-out protocol so that many CAIRN cards can serve one model without RDMA network adapters. In FY2024 it worked at eight cards with 1.8 us added latency. This year the team extended the FPGA implementation to 32 cards and found congestion collapse under bursty prefill traffic with the simple credit scheme. It developed a rate-based congestion control using delay signals from the die-to-die transport layer, which kept throughput within 10% of ideal at 32 cards in emulation. Validation with CAIRN-1 engineering systems is planned for FY2026.",
"LUM-2025-003": "This CAIRN study addresses agentic workloads, where AI agents keep very long contexts (hundreds of thousands to a million tokens) across many turns of tool use and reasoning. Such KV caches exceed HBM capacity even with compression, and published systems discard or recompute context at large cost. The study examines a tiered memory hierarchy across stacked SRAM, HBM and CXL-attached memory with hardware-managed movement of KV pages between tiers. This year the team collected access traces from open agent benchmarks, built a tier simulator and found that 70-80% of KV pages are rarely revisited, supporting tiering. Movement policies are being developed.",
"LUM-2025-004": "This CAIRN study asks whether splitting inference into separate prefill silicon (processing the prompt, compute-bound) and decode silicon (generating tokens, memory-bound) could improve tokens per joule compared with one chip doing both. Published disaggregated serving in 2024 used identical GPUs assigned to different roles. Lumarch's question is whether different chiplet designs for each phase, combined in one package or system, would pay off despite the cost of moving KV cache between them. This year the team built a simulation model and found a 22-35% improvement in tokens per joule for long prompts, but losses for short prompts. The study continues.",
"LUM-2025-007": "This CANTILEVER project implements the 3D die-to-die specification published in UCIe 2.0 (August 2024) for hybrid-bonded stacks at very fine pitch. At bond pitches under 10 um, links are very short and massively parallel, so the challenge shifts from signal integrity to redundancy, repair and testing of thousands of connections. This year the team designed a 3D link layer with lane repair for the CANTILEVER SRAM stack and included it on the March 2025 stacked test chip. Measurement is due in FY2026.",
"LUM-2025-005": "This CANTILEVER project develops runtime power management across 3D stacks to avoid hotspots. Because stacked SRAM sits above compute, a hotspot below can raise SRAM temperatures and leakage, and published power-capping methods treat dies independently. The team is developing a controller that uses on-die temperature sensors in both layers and schedules work across compute tiles to spread heat. This year a model calibrated on the second thermal test vehicle showed that work shifting could reduce peak temperatures by 7 C with 3% performance loss. Silicon testing will follow the stacked test chip.",
"LUM-2023-010": "This feasibility study asked whether co-packaged optical I/O could replace electrical links for scaling CAIRN systems. In FY2023 the link budget was shown to be achievable; in FY2024 integrated lasers degraded by 14% after 2,000 hours at accelerator package temperatures, too much for the CAIRN lifetime. This year the team evaluated external laser sources supplying light by fibre, which avoid the hot package. Reliability was acceptable but fibre attach, power and cost made optics unattractive at CAIRN's scale-out distances. The study concluded in March 2025 that optical I/O is not viable for the CAIRN-1 timeframe and closed.",
"LUM-2025-006": "This CAIRN study evaluates whether the FP4 microscaling formats validated on standard benchmarks keep accuracy on reasoning models (released from late 2024), which generate long chains of intermediate steps before answering. Errors in early steps can compound, so small numeric differences may change final answers. This year Dr Ruth Abernethy's team ran three open reasoning models on CAIRN numerics in simulation across mathematics and coding benchmarks, finding that FP4 weights with outlier handling lost 1.9% on long-chain mathematics tasks versus 0.8% on standard benchmarks. Analysis of which layers drive the loss continues.",
}

def _cairn():
    return dict(
        field="Computer science and electronic engineering: computer architecture for AI inference - multi-chiplet accelerator integrating low-precision numerics and compressed KV cache for LLM decoding",
        dates="Started January 2023. FY2025 phase: full test system bring-up (July-October 2024), integration experiments with MX numerics and KV paging (November 2024 to April 2025), long-context correlation (May-June 2025). Continues into FY2026.",
        people=[P["strand"], P["amankwah"], P["abernethy"], P["anyanwu"]],
        baseline_facts=[
            "Published GPU and accelerator measurements in 2024 still showed decode bandwidth efficiencies of roughly 40-60% at small batch, improved by software optimisations but limited by memory behaviour.",
            "At the end of FY2024 the CAIRN-1 test vehicle sustained 74% of HBM bandwidth on a chiplet pair; the simulator predicted 71% at eight chiplets.",
            "FY2024 simulator correlation with silicon was within 4% on decode but 9% on long-context cases.",
            "FY2024 sister projects delivered MX FP6 accuracy within 0.3% of FP16 and hardware KV paging with 2% overhead, each tested separately.",
            "The coherence fabric had been proven formally and on a two-die test.",
            "Interactions among low-precision weights, compressed KV and multi-chiplet traffic had not been studied in any published system.",
        ],
        advance_facts=[
            "Over 75% sustained HBM bandwidth across four to eight chiplets with all features enabled.",
            "Decode throughput gain of about 2x from FP6 weights over FP8 without losing bandwidth efficiency.",
            "Simulator correlation within 5% for long-context decode, enabling eight-chiplet design decisions.",
        ],
        uncertainties=[
            ("Whether MX weights and compressed KV would keep bandwidth efficiency high when combined.", "Smaller data changes burst lengths and channel scheduling; the combined effect was not predictable from separate results."),
            ("Whether the coherence fabric and KV paging would interact to create die-to-die hot spots at four chiplets.", "Page placement and coherence traffic share links."),
            ("Why long-context correlation was poor and whether it could be fixed.", "The cause could be HBM refresh, page-table behaviour or KV access irregularity."),
            ("Whether four-chiplet results would extrapolate to eight.", "Network effects grow non-linearly."),
        ],
        work_chronology=[
            ("September 2024", "Brought up the four-chiplet full test system.", "Functional; coherence fabric operating across four dies."),
            ("November 2024", "Measured FP8 decode bandwidth efficiency.", "73% sustained across four chiplets."),
            ("January 2025", "Enabled MX FP6 weights.", "Burst-length mismatch cut efficiency to 66%; fixed with weight-block packing, restoring 73%; throughput 1.9x FP8."),
            ("March 2025", "Enabled hardware KV paging and mixed-precision KV.", "Die-to-die hot spot on one link; page placement policy changed; efficiency 72%."),
            ("May 2025", "Long-context correlation study.", "HBM refresh scheduling was unmodelled; after modelling, correlation within 5%."),
            ("June 2025", "Eight-chiplet prediction with recalibrated simulator.", "72% predicted."),
        ],
        outcome_and_boundary=[
            "Integrated system reached 72-73% on four chiplets, close to but below 75%; FP6 throughput gain achieved.",
            "Simulator correlation target met; eight-chiplet silicon validation continues into FY2026.",
            "The customer-specific CAIRN-1 customisation for one hyperscaler, contracted and specified by that customer, is excluded under the merged-scheme rules; engineering systems shipped to design partners and their support are also excluded.",
        ],
    )

def _sram3d():
    return dict(
        field="Electronic engineering: 3D integration - thermally aware hybrid-bonded SRAM stacking on high-power inference compute dies",
        dates="Started October 2023. FY2025 phase: bond-interface characterisation (July-September 2024), thermal TSV and power mesh redesign (August-October 2024), second thermal test vehicle (measured December 2024), stacked test chip taped out March 2025.",
        people=[P["brandauer"], P["anyanwu"], P["pryce"]],
        baseline_facts=[
            "Published hybrid-bonded cache stacking in products addressed CPUs with lower power densities.",
            "Lumarch's FY2024 thermal test vehicle showed hotspots 18 C above model under the compute array.",
            "FY2024 analysis attributed the gap to bond-interface and SRAM-layer thermal resistance higher than assumed.",
            "Published values for hybrid-bond interface thermal resistance under high heat flux were scarce and inconsistent.",
            "Thermal TSVs were known for 3D stacks but their density competes with SRAM area and power TSVs.",
        ],
        advance_facts=[
            "Three times on-chip SRAM capacity with hotspots within 5 C of an unstacked design.",
            "Power delivery through the SRAM die with under 3% IR-drop.",
            "Combined thermal and power TSVs that do both jobs.",
        ],
        uncertainties=[
            ("What the true bond-interface thermal resistance was.", "It needed direct measurement with dedicated structures."),
            ("Whether thermal TSVs placed only above hotspots would bring temperatures within 5 C without excessive SRAM area loss.", "Placement depends on workload heat maps."),
            ("Whether power TSVs could double as heat paths without IR-drop penalties.", "Shared TSVs see both current and heat."),
        ],
        work_chronology=[
            ("August 2024", "Measured bond-interface thermal resistance with dedicated test structures.", "2.3x the value assumed in FY2024 models."),
            ("September 2024", "Designed thermal TSV arrays above compute hotspots.", "SRAM area loss 6%."),
            ("October 2024", "Redesigned power mesh so power TSVs also conduct heat.", "IR-drop 2.6% in simulation."),
            ("December 2024", "Measured second thermal test vehicle.", "Hotspots 6 C above unstacked design."),
            ("February 2025", "Refined TSV layout with measured data.", "Predicted 4.5 C."),
            ("March 2025", "Stacked SRAM test chip taped out.", "Taped out; results due FY2026."),
        ],
        outcome_and_boundary=[
            "Thermal gap reduced from 18 C to 6 C; 5 C target not yet met on silicon.",
            "The stacked test chip in FY2026 will test the full design.",
            "No product work took place.",
        ],
    )

def _kv():
    return dict(
        field="Computer science and electronic engineering: computer architecture for AI inference - hardware importance-scored mixed-precision KV-cache compression for long-context LLM decoding",
        dates="Started September 2023. FY2025 phase: importance scoring design (July-October 2024), simulation (November 2024 to February 2025), full-test-system validation (March-June 2025). Continues into FY2026.",
        people=[P["amankwah"], P["abernethy"], P["strand"]],
        baseline_facts=[
            "Published KV-cache compression in 2024 included token eviction and mixed-precision methods in software, with losses on long-context retrieval at aggressive compression.",
            "Lumarch's FY2024 hardware paging achieved 2% overhead in simulation.",
            "FY2024 uniform 4-bit KV quantisation lost 6 points on long-context retrieval at 32,000 tokens, concentrated in a few heads and tokens.",
            "Software importance scoring costs extra passes over attention data, which hardware could avoid.",
            "CAIRN-1's full test system became available in September 2024.",
        ],
        advance_facts=[
            "Average under 4 bits per KV value with under 1 point loss at 32,000 tokens.",
            "128,000-token contexts on four chiplets.",
            "Importance scoring in hardware with no extra memory passes.",
        ],
        uncertainties=[
            ("Whether attention statistics available during decode are a reliable importance signal.", "Importance can change as generation proceeds."),
            ("Whether mixed-precision pages could be stored and fetched without fragmentation.", "Variable-size pages complicate paging."),
            ("Whether 2-bit storage of unimportant tokens would cause rare but severe failures.", "Tail behaviour is hard to observe."),
        ],
        work_chronology=[
            ("August 2024", "Designed a hardware unit accumulating attention scores per token.", "Area small; no extra passes."),
            ("October 2024", "Designed 8/4/2-bit page classes.", "Fragmentation under 3%."),
            ("January 2025", "Simulated on three open models.", "3.6 bits average; 1.6-point loss at 32,000 tokens."),
            ("April 2025", "Validated on the full test system.", "1.4-point loss; 128,000-token contexts fit on four chiplets."),
            ("June 2025", "Analysed failures.", "Tokens whose importance rises late are under-protected."),
        ],
        outcome_and_boundary=[
            "Compression and capacity targets met; accuracy loss (1.4 points) above the 1-point target.",
            "Late-rising importance handling continues into FY2026.",
            "No product work took place.",
        ],
    )

def _mx():
    return dict(
        field="Computer science and electronic engineering: computer arithmetic - outlier-aware microscaling FP4 datapaths for large-language-model inference",
        dates="Started September 2023. FY2025 phase: outlier handling design (July-October 2024), model studies and silicon emulation (November 2024 to January 2025). R&D ended January 2025 at gate G3.",
        people=[P["abernethy"], P["strand"]],
        baseline_facts=[
            "Published MX results in 2024 confirmed near-FP8 accuracy at FP6 but reported larger, model-dependent losses at FP4.",
            "Lumarch's FY2024 MX datapath was bit-exact and full-rate on silicon.",
            "FY2024 accuracy studies: FP6 weights within 0.3% of FP16; FP4 weights 2.1% loss caused by outlier values within 32-value blocks.",
            "Published outlier methods (separate high-precision storage) were software techniques with irregular memory access.",
            "CAIRN's bandwidth-bound decode gains most from FP4 weights.",
        ],
        advance_facts=[
            "FP4 weights within 1% of FP16 accuracy on open LLMs.",
            "Outlier handling at full datapath rate.",
            "Storage overhead for outliers under 5%.",
        ],
        uncertainties=[
            ("How many outliers per block must be kept to recover accuracy.", "Outlier distributions vary by layer and model."),
            ("Whether outlier merging could run at full rate.", "Irregular access normally stalls datapaths."),
            ("Whether the method generalised across models.", "Only three models were available initially."),
        ],
        work_chronology=[
            ("August 2024", "Analysed outlier distributions across three models.", "Two outliers per block covered 98% of cases."),
            ("September 2024", "Designed compact outlier index and merge unit.", "Storage overhead 3.1%."),
            ("November 2024", "Emulated merge unit at full rate.", "No stalls."),
            ("December 2024", "Accuracy on three open models.", "FP4 within 0.8% of FP16."),
            ("January 2025", "Gate G3 review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: FP4 within 0.8% at full rate with 3.1% storage overhead.",
            "R&D ended in January 2025.",
            "Integration into CAIRN product chiplets is excluded.",
        ],
    )

def _foxx():
    return dict(
        field="Computer science: compilers and parallel computing - expert and KV-cache placement for mixture-of-experts and long-context models across chiplets",
        dates="Started October 2022. FY2025 phase: model recalibration (July-September 2024), MoE placement (October 2024 to March 2025), long-context KV placement (from February 2025). Continues into FY2026.",
        people=[P["aldous"], P["strand"], P["amankwah"]],
        baseline_facts=[
            "Published MoE serving systems placed experts across GPUs using uniform-link assumptions.",
            "Lumarch's FY2024 contention-aware model came within 11% of measurements and partitions within 6% of the best.",
            "MoE models route tokens dynamically, so traffic depends on routing statistics.",
            "KV cache grows during long-context decoding, so static placement becomes poor.",
            "CAIRN-1's four-chiplet full test system was available from September 2024.",
        ],
        advance_facts=[
            "Cost model within 8% of measurements.",
            "Expert placement cutting die-to-die traffic by at least 25% against naive placement.",
            "Dynamic KV placement as context grows.",
        ],
        uncertainties=[
            ("Whether routing statistics from sample prompts predict production traffic well enough for placement.", "Routing depends on input distribution."),
            ("How to re-place KV pages without stalling decode.", "Moving pages costs bandwidth."),
            ("Whether the cost model holds for MoE traffic.", "Bursty all-to-all patterns."),
        ],
        work_chronology=[
            ("September 2024", "Recalibrated on the full test system.", "8% error."),
            ("December 2024", "Routing-statistics-based expert placement.", "31% traffic reduction on two MoE models."),
            ("February 2025", "Tested robustness to different prompt sets.", "Reduction 24-31%."),
            ("April 2025", "Started dynamic KV placement design.", "Prototype in simulator."),
            ("June 2025", "Early KV placement results.", "Page moves cost 4% throughput; under development."),
        ],
        outcome_and_boundary=[
            "Cost model and MoE placement targets met; long-context placement open.",
            "Work continues into FY2026.",
            "No product work took place.",
        ],
    )

def _coh():
    return dict(
        field="Computer science and electronic engineering: computer architecture - silicon validation of a multi-chiplet cache coherence fabric",
        dates="Started October 2022. FY2025 phase: four-die and eight-die silicon validation September 2024 to February 2025. R&D ended February 2025 at gate G3.",
        people=[P["anyanwu"], P["zhou"]],
        baseline_facts=[
            "Commercial multi-die coherence protocols were not published in detail.",
            "Lumarch's protocol was proven deadlock-free for eight dies in October 2023.",
            "FY2024 eight-die FPGA emulation achieved 1.3x monolithic latency with 6% bandwidth overhead.",
            "A two-die silicon implementation ran 10^11 transactions correctly in May 2024.",
            "Four-die and eight-die silicon configurations became available in FY2025.",
        ],
        advance_facts=[
            "Error-free coherent operation across eight dies on silicon.",
            "Latency within 1.3x of monolithic.",
            "Bandwidth overhead under 10%.",
        ],
        uncertainties=[
            ("Whether silicon timing would reveal issues not present in emulation.", "Real link latencies vary."),
            ("Whether the eight-die configuration over two linked systems would behave as modelled.", "Inter-system links add latency."),
            ("Whether snoop filtering would hold under real inference traffic.", "Traffic differs from traces."),
        ],
        work_chronology=[
            ("September 2024", "Four-die tests on the full test system.", "10^12 transactions, no errors."),
            ("November 2024", "Latency measurements.", "1.3x monolithic."),
            ("December 2024", "Eight-die configuration over two systems.", "Correct; latency 1.3x within each system."),
            ("January 2025", "Bandwidth overhead with inference traffic.", "6%."),
            ("February 2025", "Gate G3 review.", "R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved on silicon: error-free, 1.3x latency, 6% overhead.",
            "R&D ended in February 2025.",
            "Use in CAIRN product chiplets is excluded.",
        ],
    )

def _pq():
    return dict(
        field="Computer science and electronic engineering: hardware security - second-order masked hardware for FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA)",
        dates="Started September 2020. FY2025 phase: three-share design and tape-out (July-September 2024), silicon measurement (December 2024 to February 2025), final conformance (March 2025). R&D ended March 2025.",
        people=[P["mackintosh"], P["zhou"]],
        baseline_facts=[
            "NIST published FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA) in August 2024.",
            "Published second-order masked hardware for these standards was rare and typically several times larger than unmasked.",
            "Lumarch's FY2024 two-share design showed no first-order leakage at 50 million traces but second-order leakage at about 20 million traces.",
            "A three-share scheme with shared randomness was estimated at 1.7x unmasked area.",
            "Lumarch's earlier constant-time rejection sampling slowed signing by 18%.",
        ],
        advance_facts=[
            "No first- or second-order leakage at 100 million traces.",
            "Area at most 1.7x unmasked.",
            "Conformance with the final FIPS 203 and 204.",
        ],
        uncertainties=[
            ("Whether shared randomness across shares would introduce new leakage.", "Randomness reuse is a known risk."),
            ("Whether area would stay within 1.7x.", "Three-share conversions are costly."),
            ("Whether changes from draft to final standards would require redesign.", "Final standards changed some details."),
        ],
        work_chronology=[
            ("August 2024", "Updated to final FIPS 203/204.", "Minor changes in encoding."),
            ("September 2024", "Three-share chip taped out.", "Area 1.6x unmasked."),
            ("December 2024", "First-order and second-order TVLA at 100 million traces.", "No leakage."),
            ("February 2025", "Third-order exploratory analysis.", "Leakage only above 300 million traces, beyond scope."),
            ("March 2025", "Conformance test vectors and final review.", "Passed; R&D complete."),
        ],
        outcome_and_boundary=[
            "Resolved: second-order protection at 1.6x area, conformant with FIPS 203/204.",
            "R&D ended in March 2025.",
            "Certification and product integration are excluded.",
        ],
    )

def _c2():
    return dict(
        field="Computer science and electronic engineering: computer architecture for AI inference - hardware-versioned KV cache for speculative and multi-token decoding",
        dates="Started September 2024 (FY2025, first year). Architecture and simulation through June 2025. Continues into FY2026.",
        people=[P["strand"], P["amankwah"]],
        baseline_facts=[
            "Speculative decoding (draft model proposes tokens; large model verifies several at once) was widely published by 2023-24 and gives 2-3x speed-ups in software.",
            "Published systems copy or roll back the KV cache in software, with 20-40% overhead on accelerators.",
            "Multi-token prediction heads appeared in open models in 2024.",
            "Lumarch's FY2024 feasibility study showed that verification parallelism maps well to CAIRN but that KV management would dominate overhead.",
            "CAIRN-1's hardware KV paging (2% overhead) provides a base for versioning.",
        ],
        advance_facts=[
            "Speculative and multi-token decoding with under 5% KV-management overhead.",
            "No copying of KV data between draft and verify passes.",
            "Hardware rollback of rejected tokens within one decode step.",
        ],
        uncertainties=[
            ("Whether versioned KV pages could support rollback without copying.", "Version tracking adds metadata and lookups."),
            ("How to schedule draft and verify passes across chiplets.", "They have different compute and memory profiles."),
            ("Whether gains hold with MoE and long-context models.", "Acceptance rates vary."),
        ],
        work_chronology=[
            ("October 2024", "Designed versioned KV pages with hardware rollback.", "Specification complete."),
            ("December 2024", "Designed verification scheduler.", "Integrated in simulator."),
            ("February 2025", "Simulated with traces from three open models.", "Overhead 9%."),
            ("April 2025", "Reduced metadata lookups with a version cache.", "Overhead 6%."),
            ("June 2025", "Tested with an MoE model.", "Overhead 7%; acceptance rate lower."),
        ],
        outcome_and_boundary=[
            "Overhead reduced to 6%, above the 5% target.",
            "Work continues into FY2026 towards a CAIRN-2 test chip.",
            "No product work took place.",
        ],
    )

def _cc():
    return dict(
        field="Computer science and electronic engineering: hardware security - low-overhead memory encryption and integrity for confidential AI inference accelerators",
        dates="Started September 2023. FY2025 phase: coarse-grained integrity design (July-December 2024), simulation (January-April 2025), replay analysis (May-June 2025). Continues into FY2026.",
        people=[P["mackintosh"], P["amankwah"]],
        baseline_facts=[
            "Published memory encryption with integrity in server processors costs 5-10% of bandwidth.",
            "Lumarch's FY2024 counter-mode encryption cost 1.5% of HBM bandwidth; a conventional integrity tree added 7%.",
            "Inference weights are read-only during serving, while KV pages are written and read.",
            "Published confidential-computing designs for accelerators in 2024 mostly protected PCIe traffic, not HBM.",
            "Replay attacks substitute old memory contents and must be prevented for writable data.",
        ],
        advance_facts=[
            "Total encryption and integrity overhead under 3% of HBM bandwidth.",
            "Protection against replay for KV pages.",
            "No change to model serving software.",
        ],
        uncertainties=[
            ("Whether per-tile authentication codes for weights give equivalent protection to a tree.", "Weights must not be swappable between tiles or models."),
            ("Whether a shallow tree for KV pages prevents replay.", "Shallow trees have more root state."),
            ("Whether overhead would stay under 3% at long contexts.", "KV traffic grows."),
        ],
        work_chronology=[
            ("August 2024", "Designed per-tile authentication for weights bound to model identity.", "Specification complete."),
            ("November 2024", "Designed shallow tree for KV pages with on-chip roots.", "Root storage 64 KB."),
            ("February 2025", "Simulated overhead.", "2.4% total."),
            ("May 2025", "Replay attack analysis.", "One weakness when pages are reused across sessions."),
            ("June 2025", "Designed session-bound counters.", "Fix under evaluation."),
        ],
        outcome_and_boundary=[
            "Overhead target met in simulation; replay weakness being addressed.",
            "Silicon implementation planned for FY2026.",
            "No product work took place.",
        ],
    )

def _att():
    return dict(
        field="Computer science and electronic engineering: hardware security - runtime attestation for multi-chiplet and 3D-stacked systems",
        dates="Started November 2022. FY2025 phase: authentication engine and pipelined exchange (July 2024 to March 2025), silicon demonstration (April 2025), 3D-stack attestation design (from April 2025). Continues into FY2026.",
        people=[P["mackintosh"], P["brandauer"]],
        baseline_facts=[
            "Industry chiplet security work in 2024 began defining attestation, but no published silicon met runtime latency targets.",
            "Lumarch's FY2024 boot attestation took 3.6 ms on silicon.",
            "FY2024 runtime re-attestation took 210 us in emulation, dominated by cryptographic engine latency.",
            "3D-stacked dies such as CANTILEVER's SRAM die have no external pins and can only communicate through bonds.",
            "UCIe 2.0 (August 2024) added management and 3D specifications but left attestation methods open.",
        ],
        advance_facts=[
            "Runtime re-attestation within 50 us on silicon.",
            "Attestation of 3D-stacked dies through the bonded interface.",
            "No single monolithic root of trust.",
        ],
        uncertainties=[
            ("Whether a dedicated lightweight engine could cut latency fourfold.", "Pipelining across the link was untested."),
            ("How a pinless stacked die can hold and use identity keys.", "PUFs in SRAM dies interact with stacking stress."),
            ("Whether stacking stress changes PUF behaviour.", "No data existed."),
        ],
        work_chronology=[
            ("September 2024", "Designed lightweight authentication engine.", "Latency per operation 6 us."),
            ("December 2024", "Pipelined challenge-response over die-to-die link.", "Emulated 52 us."),
            ("April 2025", "Silicon demonstration on full test system.", "48 us."),
            ("May 2025", "Began 3D-stack attestation design.", "Concept defined."),
            ("June 2025", "Planned PUF stress tests on stacked test chip.", "Pending silicon."),
        ],
        outcome_and_boundary=[
            "Runtime target met on silicon; 3D-stack attestation open.",
            "Work continues into FY2026.",
            "No product work took place.",
        ],
    )

AIF = {
    "LUM-2023-002": _cairn(), "LUM-2024-001": _sram3d(), "LUM-2024-003": _kv(), "LUM-2024-002": _mx(),
    "LUM-2023-004": _foxx(), "LUM-2023-003": _coh(), "LUM-2021-002": _pq(), "LUM-2025-001": _c2(),
    "LUM-2024-004": _cc(), "LUM-2023-005": _att(),
}

_EXTRA = {
"LUM-2024-007": " Measurements covered 20 test modules.",
"LUM-2024-010": " The emulation used 32 FPGA cards with recorded CAIRN traffic.",
"LUM-2025-007": " The main uncertainty is how much spare-lane redundancy is needed, given unknown bond defect rates at this pitch, and how to test thousands of connections at wafer sort without probe access. Bond-yield data from the test chip will settle the redundancy ratio.",
"LUM-2025-005": " Dr Stefan Brandauer's physical design team leads the work.",
"LUM-2023-010": " Its findings were documented for future scale-out designs.",
"LUM-2025-006": " The work informs which CAIRN numeric modes to recommend for each model class.",
}
for _k, _v in _EXTRA.items():
    OV[_k] += _v

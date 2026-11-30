"""Generate data/large_cohort/companies/lumarch/bible.json (Lumarch Semiconductor Ltd, n=6)."""
import json, sys
from collections import defaultdict

OUT = "/var/web/r_and_d/data/large_cohort/companies/lumarch/bible.json"

financials = {
    "2016": (548_000_000, 2450, 1520, 61_000_000),
    "2017": (612_000_000, 2780, 1710, 72_000_000),
    "2018": (689_000_000, 3050, 1900, 84_000_000),
    "2019": (701_000_000, 3180, 2040, 49_000_000),
    "2020": (744_000_000, 3420, 2290, 58_000_000),
    "2021": (968_000_000, 4100, 2870, 131_000_000),
    "2022": (1_212_000_000, 4720, 3330, 186_000_000),
    "2023": (1_305_000_000, 5600, 3980, 97_000_000),
    "2024": (1_448_000_000, 6350, 4610, 64_000_000),
    "2025": (1_890_000_000, 7400, 5280, 141_000_000),
}

people = [
    ("P01", "Dr Malcolm Ferrier", "Co-founder and Chief Executive Officer", "PhD microelectronics (Bristol); CEng FIET", 2016, 2020, True),
    ("P02", "Catriona Bell", "Chief Financial Officer", "BA Economics; ACA", 2016, 2023, False),
    ("P03", "Dr Fiona Castellane", "VP Low-Power Platforms; WREN programme lead", "PhD low-power VLSI; CEng MIET", 2016, 2021, True),
    ("P04", "Dr Tomasz Wierzbicki", "Director of RF and High-Speed Mixed-Signal; KESTREL lead, later MERIDIAN PHY lead", "PhD RF CMOS design; SMIEEE", 2016, 2025, True),
    ("P05", "Dr Elin Pryce", "Principal Power Management Engineer; HALCYON lead, later CAIRN power delivery", "PhD power electronics; CEng MIET", 2016, 2025, True),
    ("P06", "Dr Ailsa Mackintosh", "Director of Hardware Security (Edinburgh); BASTION lead", "PhD applied cryptography and side-channel analysis", 2016, 2025, True),
    ("P07", "Dr Rhodri Pennant", "Chief CPU Architect; TARN lead", "PhD computer architecture", 2017, 2024, True),
    ("P08", "Dr Saskia van Leeuwen", "Principal Device Physicist; FATHOM lead, later NPU memory subsystems", "PhD semiconductor device physics (non-volatile memory)", 2017, 2023, True),
    ("P09", "Dr Priya Ramanathan", "Head of Cambridge AI Centre and ORRERY lead (2018-2022); Chief Technology Officer (from January 2023)", "PhD machine learning hardware; FREng (2024)", 2018, 2025, True),
    ("P10", "Prof. Graham Ashdown", "Chief Technology Officer", "PhD electrical engineering; FREng; visiting professor", 2016, 2023, True),
    ("P11", "Dr Joaquim Ferreira", "Principal NPU Architect; ORRERY-2 and ORRERY-3 technical lead", "PhD computer engineering (dataflow accelerators)", 2019, 2025, True),
    ("P12", "Dr Benedikt Aldous", "Director of ML Compilers; LANTERN lead", "PhD compilers and programming languages", 2019, 2025, True),
    ("P13", "Dr Chidi Anyanwu", "VP Chiplet Architecture; MERIDIAN lead", "PhD interconnect and memory-system architecture", 2021, 2025, True),
    ("P14", "Dr Helena Strand", "VP Datacentre Silicon; CAIRN lead", "PhD computer architecture; 14 years at a US GPU vendor", 2023, 2025, True),
    ("P15", "Nadia Qureshi", "Chief Operating Officer (to Dec 2019); Chief Executive Officer (from Jan 2020)", "MEng electronic engineering; MBA", 2016, 2025, False),
    ("P16", "Daniel Okafor", "Chief Financial Officer", "BSc Mathematics; ACA", 2023, 2025, False),
    ("P17", "Gwen Harcourt", "Head of Tax", "LLB; CTA", 2016, 2023, False),
    ("P18", "Marcus Lindqvist", "Group Tax Director", "ACA; CTA", 2024, 2025, False),
    ("P19", "Imran Sadiq", "R&D Tax Manager (claim owner)", "BSc Accounting; ACA; CTA", 2016, 2025, False),
    ("P20", "Harriet Lyle", "Head of Engineering Finance", "BA Business; CIMA", 2016, 2025, False),
    ("P21", "Dr Owain Rees", "Head of Analogue and Mixed-Signal Design", "PhD data converters; CEng", 2016, 2022, True),
    ("P22", "Dr Mei-Lin Zhou", "Principal Verification Architect (formal methods)", "PhD formal verification", 2018, 2025, True),
    ("P23", "Dr Kofi Mensah", "Principal Memory-Subsystem Architect; CAIRN HBM and KV-cache lead", "PhD memory systems; formerly at a Korean memory maker", 2023, 2025, True),
    ("P24", "Dr Ruth Abernethy", "Lead Numerics Architect (low-precision arithmetic)", "PhD numerical analysis; MSc computer arithmetic", 2021, 2025, True),
    ("P25", "Dr Stefan Brandauer", "Director of Physical Design and 3D Integration", "PhD VLSI physical design; 3D-IC thermal", 2020, 2025, True),
    ("P26", "Dr Lucy Hennessy", "Partner, Thornleigh Tax LLP (external adviser to the claim)", "PhD materials science; CTA", 2016, 2025, False),
]

programmes = [
    ("LUM-P01", "WREN", "Near-threshold and ultra-low-power microcontroller platform (40nm ULP, then 22nm FD-SOI with adaptive back-biasing)", "Electronic engineering: low-power VLSI design", 2016, 2020, "P03",
     "Pushes active and sleep power of a 32-bit microcontroller platform far below the published state of the art by operating logic and SRAM near threshold and using FD-SOI back-biasing to recover speed and leakage across process, voltage and temperature. Ends in FY2020 when WREN-3 sleep and wake-up targets are demonstrated on silicon and the platform passes to product engineering."),
    ("LUM-P02", "KESTREL", "Integrated low-power 2.4 GHz radios: BLE 4.2, concurrent BLE/802.15.4, BLE 5 coded PHY and wake-up receivers", "Electronic engineering: RF CMOS and wireless communications", 2016, 2019, "P04",
     "Develops radio front-ends and digital baseband techniques that cut receive and transmit current while meeting sensitivity, coexistence and long-range targets that published designs reached only at much higher power. Closes in FY2019 when the BLE 5 long-range receiver and 50 nW-class wake-up receiver are proven; the RF team moves to high-speed die-to-die links."),
    ("LUM-P03", "HALCYON", "Energy-harvesting power management and batteryless intermittent computing", "Electronic engineering: power electronics and low-power systems", 2016, 2019, "P05",
     "Seeks cold-start and efficient conversion from sub-300 mV thermoelectric and photovoltaic harvesters, and reliable forward progress for an MCU powered only by harvested energy via non-volatile checkpointing. Ends FY2019 when both are demonstrated; the market for batteryless products proved small."),
    ("LUM-P04", "BASTION", "Hardware security: side-channel and fault-injection-resistant secure elements, PUF key storage, post-quantum cryptography hardware, chiplet attestation and confidential compute", "Computer science and electronic engineering: hardware security and applied cryptography", 2017, 2025, "P06",
     "A long-running programme with a sequence of distinct workstreams, each with its own baseline: DPA-hardened crypto engines (FY2017-19), SRAM PUF key storage (FY2018-20), laser/EM fault-injection resistance (FY2019-21), masked lattice-based post-quantum accelerators (FY2021-25), chiplet attestation (FY2023-) and memory encryption for inference accelerators (FY2024-). Continuing at FY2025."),
    ("LUM-P05", "TARN", "In-house RISC-V processor cores: RV32 low-power core with DSP extensions, formal verification framework, RV64 application core with vector extension", "Computer science and electronic engineering: processor microarchitecture", 2018, 2023, "P07",
     "Replaces licensed embedded cores with in-house RISC-V cores that beat published energy-per-instruction and vector-efficiency figures, verified with a formal framework. Ends in FY2023 when TARN-64 vector silicon meets its targets; the core family then moves to product maintenance and the vector unit design feeds ORRERY-3 and CAIRN."),
    ("LUM-P06", "FATHOM", "Analogue in-memory multiply-accumulate compute in embedded NOR flash", "Electronic engineering: device physics and analogue computing", 2018, 2019, "P08",
     "Attempted analogue in-memory MAC in embedded flash cells to exceed 20 TOPS/W for keyword-spotting and small-vision CNNs. Abandoned in February 2019 when cell conductance variability, temperature drift and ADC overhead made the accuracy and efficiency targets unattainable. Learning fed the digital ORRERY NPU."),
    ("LUM-P07", "ORRERY", "Digital edge neural processing units (NPUs): int8 MCU-class NPU, sparsity and compression, mixed-precision vision NPU, attention-capable NPU for small transformers", "Computer science and electronic engineering: machine-learning hardware", 2019, 2024, "P09",
     "Lumarch's edge AI accelerator line. Each generation raises efficiency and model coverage beyond published edge accelerators: ORRERY-1 int8 CNNs (FY2019-21), sparsity/compression (FY2020-22), ORRERY-2 4/8-bit mixed precision (FY2021-23) and ORRERY-3 attention, softmax and layer normalisation in integer arithmetic (FY2023-24). Ends when ORRERY-3's uncertainty is resolved in January 2024."),
    ("LUM-P08", "LANTERN", "Machine-learning compiler and quantisation toolchain (graph compiler, sub-8-bit quantisation-aware training, multi-chiplet large-model compiler)", "Computer science: compilers and machine learning systems", 2020, 2025, "P12",
     "Compiler and quantisation technology that maps neural networks onto Lumarch accelerators with utilisation and accuracy beyond what published compilers achieve: an MLIR-based scheduler for ORRERY, sub-8-bit QAT, and from FY2023 a compiler partitioning large transformer models across CAIRN chiplets. Continuing at FY2025."),
    ("LUM-P09", "MERIDIAN", "Chiplets and advanced packaging: die-to-die PHY (BoW then UCIe), multi-die coherent memory fabric, 3D hybrid-bonded SRAM stacking", "Electronic engineering: high-speed interconnect, packaging and 3D integration", 2022, 2025, "P13",
     "Builds the die-to-die and 3D integration capability needed to assemble CAIRN from chiplets: a low-energy D2D PHY on organic substrate, a coherent multi-die fabric, and hybrid-bonded SRAM stacked on logic within thermal and power-delivery limits. Continuing at FY2025."),
    ("LUM-P10", "CAIRN", "Datacentre inference silicon for large transformer models: memory-bandwidth-optimised architecture, microscaling FP4/FP6 numerics, hardware KV-cache compression, speculative decoding support", "Computer science and electronic engineering: computer architecture for AI inference", 2023, 2025, "P14",
     "Lumarch's move into datacentre inference after the take-private. Targets tokens-per-joule and tokens-per-second for autoregressive decoding well beyond published GPU and accelerator figures by attacking the memory-bandwidth wall: low-precision numerics, KV-cache compression and paging, and speculative decoding in hardware. Continuing at FY2025."),
]

# streams: id -> (name, programme, {fy: (weight, status, summary)})
S = {}
def st(pid, name, prog, years):
    S[pid] = (name, prog, years)

# ---------------- FY2016 streams ----------------
st("LUM-2016-001", "WREN-1 near-threshold MCU platform (40nm ULP)", "LUM-P01", {
    2016: (9.5, "continuing", "Near-threshold (0.5-0.6 V) operation of a 32-bit MCU core, SRAM and always-on logic at 40nm ULP, started in FY2015. The published state of the art reached about 30 uA/MHz active at 0.9 V; WREN-1 targets 12 uA/MHz with variation-tolerant timing via in-situ error detection. First test chip (taped out Sept 2015) showed SRAM read failures below 0.62 V."),
    2017: (7.0, "final", "Second test chip with an 8T bit-cell retention array and replica-path timing closed the SRAM failures, achieving 13.5 uA/MHz at 0.55 V across -40 to 85 C. Work ended in March 2017 when the functional prototype met all targets; productisation as the WR40 family was excluded."),
})
st("LUM-2016-002", "WREN-2 22nm FD-SOI platform with adaptive back-biasing", "LUM-P01", {
    2016: (7.5, "new", "Moves the WREN approach to 22nm FD-SOI, where body biasing offers a new lever, but published adaptive back-bias schemes needed off-chip charge pumps and did not track fast temperature transients. Aims for on-chip closed-loop back-bias generation that halves leakage in sleep and recovers 30% speed at 0.5 V."),
    2017: (9.0, "continuing", "Building on the FY2016 architecture study, the first FD-SOI test chip validated on-chip negative-bias charge pumps, but the control loop oscillated when temperature changed faster than 2 C/s. Work this year develops a sensor-fused loop with process monitors."),
    2018: (8.5, "final", "Third silicon revision demonstrated stable closed-loop back-bias over -40 to 105 C transients, 7 uA/MHz at 0.5 V and 45% leakage reduction. R&D ended in May 2018 with codified design rules; the WF22 product tape-out was excluded."),
})
st("LUM-2016-003", "KESTREL-1 BLE 4.2 transceiver with sub-3 mA receive", "LUM-P02", {
    2016: (8.5, "continuing", "A 2.4 GHz BLE 4.2 transceiver aiming for 2.9 mA receive and -96 dBm sensitivity from a 3 V coin cell, against published designs at 4.5-6 mA. Uses a mixer-first receiver with a passive front end; first silicon showed blocker-induced desensitisation from the on-chip DC-DC converter."),
    2017: (6.0, "final", "Spur-aware DC-DC clock planning and a revised LNA-less front end recovered sensitivity to -96.5 dBm at 2.8 mA. Uncertainty resolved January 2017; production characterisation excluded."),
})
st("LUM-2016-004", "KESTREL-2 concurrent multiprotocol radio (BLE / 802.15.4)", "LUM-P02", {
    2016: (6.0, "new", "Investigates whether a single radio can maintain BLE connections and an 802.15.4 (Thread) mesh concurrently without dropped packets, which published time-sliced schemes could not do below 20 ms switching."),
    2017: (8.0, "continuing", "Following FY2016's simulation work, a dual-correlator digital baseband was prototyped on FPGA; packet loss fell to 4% but the synthesiser settled too slowly for 1 ms switching. Work moves to a fast-locking fractional-N PLL."),
    2018: (6.5, "final", "The fast-lock PLL (from LUM-2016-017) integrated with the dual baseband achieved under 0.5% packet loss at 1 ms switching on silicon. R&D completed March 2018."),
})
st("LUM-2016-005", "HALCYON cold-start boost converter for sub-300 mV harvesters", "LUM-P03", {
    2016: (6.5, "new", "Seeks a fully integrated boost converter that cold-starts from 150 mV thermoelectric sources without a mechanical switch or external transformer; published integrated designs needed 250 mV or more."),
    2017: (6.0, "continuing", "The FY2016 ring-oscillator starter reached 210 mV cold start; the efficiency at 10 uW input was only 41%. Work this year trials an adaptive maximum-power-point loop and a two-stage start-up."),
    2018: (5.0, "final", "Two-stage start-up achieved 140 mV cold start and 68% efficiency at 10 uW input on silicon in February 2018, at which point R&D ended."),
})
st("LUM-2016-006", "Always-on sensor hub power domain", "LUM-P01", {
    2016: (5.0, "new", "An autonomous low-power domain that samples sensors and runs simple threshold logic while the main core sleeps, with a target of 1.5 uA total. Uncertainty lies in retention-flop leakage and clock gating at near-threshold voltage."),
    2017: (4.0, "final", "Achieved 1.7 uA with a revised retention flop; work closed in December 2016 with the target judged met within tolerance."),
})
st("LUM-2016-007", "12-bit SAR ADC at sub-microwatt power", None, {
    2016: (5.5, "new", "A 12-bit, 100 kS/s SAR ADC drawing under 1 uW using a split-capacitor DAC and asynchronous logic, below published figures-of-merit for the 40nm ULP process."),
    2017: (4.5, "final", "Second silicon fixed comparator metastability and met 11.2 ENOB at 0.9 uW. Completed November 2016."),
})
st("LUM-2016-008", "Crystal-less RC oscillator with +/-0.25% accuracy", None, {
    2016: (4.5, "new", "On-chip RC oscillator to replace the 32 MHz crystal for BLE timing; published RC references held +/-1% across temperature."),
    2017: (3.0, "final", "Temperature-compensated design reached +/-0.3% across -40 to 85 C; work ended with a decision to keep the crystal for BLE and use the oscillator for sub-GHz sleep timing."),
})
st("LUM-2016-009", "Embedded flash read-power reduction at 40nm ULP", "LUM-P01", {
    2016: (4.0, "final", "Investigated sense-amplifier and prefetch changes to cut flash read energy by 40% at near-threshold core voltage. Achieved 33% and closed in April 2016."),
})
st("LUM-2016-010", "Capacitive touch and proximity front end with liquid rejection", None, {
    2016: (3.5, "final", "A self/mutual capacitance AFE that rejects water films on white-goods panels; published approaches used extra shield electrodes. Completed in the year."),
})
st("LUM-2016-011", "High-efficiency DC-DC buck at 10 uA load", "LUM-P01", {
    2016: (5.5, "new", "An integrated buck converter keeping 90% efficiency down to 10 uA load, where pulse-frequency-modulated designs fell to 70%."),
    2017: (4.5, "final", "Adaptive on-time control achieved 88% at 10 uA on silicon; R&D completed February 2017."),
})
st("LUM-2016-012", "Calibration-free on-chip temperature sensor", None, {
    2016: (2.5, "final", "A bipolar-based sensor aiming for +/-1 C without trim, avoiding per-device test time. Reached +/-1.4 C; closed."),
})
st("LUM-2016-013", "Low-power 802.15.4 mesh routing firmware", "LUM-P02", {
    2016: (3.0, "final", "Investigated a duty-cycled routing scheme for Thread networks to cut router-node power. Only the synchronisation algorithm work is claimed; stack integration excluded."),
})
st("LUM-2016-014", "Secure boot and encrypted firmware update for IoT MCUs", None, {
    2016: (3.5, "final", "Explored hardware-anchored secure boot within an 8 KB ROM budget and power-fail-safe encrypted updates. Precursor to BASTION; routine integration work excluded."),
})
st("LUM-2016-015", "Hardware sensor-fusion engine", None, {
    2016: (4.0, "final", "A fixed-point engine to run 9-axis orientation fusion at under 50 uW. Achieved 62 uW; closed with learning passed to WREN."),
})
st("LUM-2016-016", "ESD robustness for 0.9 V I/O", None, {
    2016: (2.0, "final", "ESD protection for low-voltage I/O without leakage penalty. Completed."),
})
st("LUM-2016-017", "Fast-locking fractional-N PLL for 2.4 GHz radios", "LUM-P02", {
    2016: (4.5, "new", "A PLL that locks within 15 us for multiprotocol switching, versus about 60 us in published low-power designs."),
    2017: (3.5, "final", "Achieved 12 us lock with a two-point modulation and gear-shifted loop. Completed June 2017 and handed to KESTREL-2."),
})
st("LUM-2016-018", "Antenna-in-package for BLE modules", None, {
    2016: (3.0, "final", "Investigated a folded antenna in a 4 x 4 mm package with acceptable efficiency. Achieved -3 dBi; closed."),
})
st("LUM-2016-019", "RTL-level power estimation tool", None, {
    2016: (2.5, "final", "Internal tool to predict near-threshold power from RTL activity within 15% of silicon; achieved 18%."),
})
st("LUM-2016-020", "Mixed-signal verification methodology", None, {
    2016: (2.0, "final", "Real-number modelling of analogue blocks for full-chip verification; only the model-accuracy research claimed."),
})
st("LUM-2016-021", "Smart-meter metrology front end", None, {
    2016: (3.5, "final", "A 24-bit sigma-delta metrology AFE meeting class 0.2 accuracy at half the power of existing parts. Completed."),
})
st("LUM-2016-022", "Wireless charging receiver for wearables", None, {
    2016: (2.5, "final", "A 5 W Qi-compatible receiver integrated with the PMU. Uncertainty was thermal; closed with a decision not to productise."),
})
st("LUM-2016-023", "Analogue voice-activity detection front end", None, {
    2016: (3.0, "final", "Analogue band-pass feature extraction to wake a voice MCU at under 10 uW. Achieved 14 uW; learning reused later in keyword spotting."),
})

# ---------------- FY2017 new ----------------
st("LUM-2017-001", "BASTION-1 side-channel-hardened crypto engine for IoT secure element", "LUM-P04", {
    2017: (7.0, "new", "AES-128 and ECC P-256 engines resistant to differential power analysis beyond 10 million traces within an IoT area/power budget; published masked designs either cost 3-4x area or leaked below 1 million traces."),
    2018: (8.5, "continuing", "The FY2017 threshold-implementation AES leaked first-order at 4 million traces because of glitches; work this year adds register barriers and a randomised ECC ladder, tested on the Edinburgh side-channel lab."),
    2019: (7.0, "final", "Third silicon showed no detectable leakage at 20 million traces with 1.9x area. R&D ended February 2019; certification evaluation work excluded."),
})
st("LUM-2017-002", "KESTREL-3 BLE 5 long-range coded PHY receiver", "LUM-P02", {
    2017: (6.5, "new", "Following the BLE 5 specification (Dec 2016), aims for -106 dBm sensitivity in the S=8 coded PHY at under 4 mA, beyond published receivers."),
    2018: (7.0, "continuing", "FY2017 silicon reached -103 dBm; Viterbi decoder energy dominated. Work moves to soft-decision decoding with approximate arithmetic."),
    2019: (5.0, "final", "Achieved -105.5 dBm at 3.6 mA in October 2018; work ended."),
})
st("LUM-2017-003", "HALCYON non-volatile checkpointing for batteryless operation", "LUM-P03", {
    2017: (4.0, "new", "Whether an MCU running on harvested energy can guarantee forward progress via just-in-time checkpointing to non-volatile memory, without the data-corruption problems reported in the literature."),
    2018: (5.0, "continuing", "The FY2017 software scheme corrupted state on 0.8% of power failures; work this year adds a hardware voltage-monitor-triggered checkpoint controller."),
    2019: (4.0, "final", "Hardware controller achieved zero corruption in 1 million power-cycle tests; closed November 2018."),
})
st("LUM-2017-004", "Small deep neural network keyword spotting on microcontrollers", None, {
    2017: (4.5, "new", "Feasibility of running a small convolutional keyword-spotting network within 64 KB SRAM and 1 mW on WREN-class hardware."),
    2018: (3.5, "final", "Achieved 92% accuracy on 12 keywords at 1.4 mW with 8-bit weights; findings led to the FATHOM and ORRERY decisions."),
})
st("LUM-2017-005", "Ultra-low-power image sensor interface and motion detection", None, {
    2017: (3.5, "final", "Event-triggered sub-sampling of a low-resolution image sensor to detect motion at under 100 uW. Completed."),
})
st("LUM-2017-006", "NB-IoT / LTE-M baseband feasibility", None, {
    2017: (5.0, "new", "Whether an LTE-M/NB-IoT modem baseband could fit Lumarch's power envelope at 40nm ULP."),
    2018: (4.5, "final", "Prototype met PSM power but not receive power; programme closed March 2018 and the market left to specialist modem vendors."),
})
st("LUM-2017-007", "Low-power GNSS snapshot positioning", None, {
    2017: (3.0, "final", "Cloud-assisted snapshot GNSS capturing milliseconds of signal to locate asset trackers. Closed after limited accuracy gain."),
})
st("LUM-2017-008", "Embedded MRAM evaluation for code storage at 22nm", "LUM-P01", {
    2017: (4.0, "new", "Investigating whether foundry eMRAM can replace flash in WREN-2 given read disturb and retention at 105 C."),
    2018: (3.5, "final", "Characterised read-disturb margins and designed a sensing scheme; decision taken to adopt eMRAM for WF22 code storage."),
})
st("LUM-2017-009", "Analogue design migration automation", None, {
    2017: (2.5, "final", "Script-driven retargeting of analogue cells from 40nm to 22nm; only the automated sizing research is claimed."),
})
st("LUM-2017-010", "Low-power audio codec for hearables", None, {
    2017: (3.0, "final", "A 96 dB DR audio DAC at 300 uW. Completed."),
})
st("LUM-2017-011", "Dual-core lockstep MCU for functional safety", None, {
    2017: (5.0, "new", "Lockstep cores with delayed-clock comparison meeting ISO 26262 ASIL-B diagnostic coverage within 15% area overhead."),
    2018: (4.5, "final", "Achieved 99.1% single-point fault coverage at 13% overhead; R&D closed and safety-case documentation excluded."),
})
st("LUM-2017-012", "Hardware anomaly detection for sensor streams", None, {
    2017: (2.0, "final", "Feasibility of on-chip statistical anomaly detection for industrial sensors. Closed."),
})
st("LUM-2017-013", "Self-calibrating RF loop for process variation", "LUM-P02", {
    2017: (3.5, "final", "On-chip calibration of LNA and PA matching against process corners to remove factory trim. Completed."),
})

# ---------------- FY2018 new ----------------
st("LUM-2018-001", "WREN-3 sub-10 nA deep sleep with retention and wake-up co-design", "LUM-P01", {
    2018: (5.0, "new", "Building on WREN-2 FD-SOI results, targets deep sleep under 10 nA with 64 KB retention and a 50 nW wake-up path; published MCUs were at 300 nA+ with retention."),
    2019: (6.5, "continuing", "First silicon reached 18 nA, limited by retention SRAM gate leakage; work trials reverse back-bias in retention and a new power switch."),
    2020: (5.5, "final", "Second silicon achieved 8.5 nA with 64 KB retention in November 2019; R&D ended and the WREN programme closed."),
})
st("LUM-2018-002", "BASTION SRAM PUF key storage", "LUM-P04", {
    2018: (6.0, "new", "Using SRAM start-up values as a physically unclonable function for key storage, with bit error rate under 1e-9 after error correction across temperature and ageing, without the helper-data leakage reported in recent papers."),
    2019: (6.5, "continuing", "FY2018 silicon showed 14% raw bit error at -40 C; work develops bit-selection masking and a lightweight fuzzy extractor."),
    2020: (5.0, "final", "Accelerated ageing confirmed key reconstruction failure below 1e-9 over 10 years; completed August 2019."),
})
st("LUM-2018-003", "TARN-32 RV32 low-power core with custom DSP extensions", "LUM-P05", {
    2018: (6.0, "new", "An in-house RV32IMC core with custom DSP instructions aiming for 20% lower energy per instruction than the licensed core used in WREN, at equal CoreMark/MHz."),
    2019: (8.0, "continuing", "The FY2018 microarchitecture met energy targets in simulation but branch misprediction power was 3x estimates; work introduces a two-stage pipeline variant and a zero-overhead loop unit."),
    2020: (6.0, "final", "Silicon in October 2019 demonstrated 24% lower energy per instruction; uncertainty resolved and the core entered product use."),
})
st("LUM-2018-004", "FATHOM analogue in-memory multiply-accumulate array in embedded NOR flash", "LUM-P06", {
    2018: (6.5, "new", "Whether multi-level embedded NOR flash cells can perform analogue multiply-accumulate in situ for keyword spotting and small-vision CNNs at over 20 TOPS/W with under 1% accuracy loss; published analogue IMC results were single-array demonstrations with 3-5% loss."),
    2019: (7.0, "final", "Test chip results: conductance variability (sigma/mu about 9%) and temperature drift caused 6-8% accuracy loss even with calibration, and ADC overhead cut efficiency to 4.1 TOPS/W. Project abandoned 15 February 2019; learning fed ORRERY."),
})
st("LUM-2018-005", "KESTREL 50 nW wake-up receiver", "LUM-P02", {
    2018: (4.0, "new", "An always-on wake-up receiver at under 50 nW with -70 dBm sensitivity, where published designs traded sensitivity for power."),
    2019: (4.5, "final", "Achieved 42 nW and -71 dBm; completed December 2018."),
})
st("LUM-2018-006", "Secure element for cryptocurrency hardware wallets (feasibility)", "LUM-P04", {
    2018: (3.0, "final", "Feasibility of a low-cost secure element for hardware wallets supporting secp256k1 with side-channel protection. Technically feasible; not pursued commercially after the 2018 crypto downturn."),
})
st("LUM-2018-007", "Low-power Bluetooth mesh provisioning", None, {
    2018: (2.5, "final", "Reducing energy of mesh provisioning and friend-node polling. Completed."),
})
st("LUM-2018-008", "22nm FD-SOI analogue IP under back-bias", "LUM-P01", {
    2018: (4.5, "new", "Analogue blocks (bandgap, LDO, comparator) that remain accurate while the substrate bias moves dynamically under WREN-2 control."),
    2019: (3.5, "final", "Achieved bias-insensitive references within 0.5%; completed."),
})
st("LUM-2018-009", "Bistable display driver at microwatt power", None, {
    2018: (2.0, "final", "A low-power e-paper driver with on-chip charge pumps. Completed."),
})
st("LUM-2018-010", "Tyre-pressure monitoring sensor SoC", None, {
    2018: (4.0, "new", "A TPMS SoC surviving 2000 g and -40 to 125 C with 10-year battery life."),
    2019: (3.5, "final", "Met battery-life target with a low-frequency wake-up; closed and automotive qualification excluded."),
})
st("LUM-2018-011", "Machine-learning-assisted analogue sizing", None, {
    2018: (3.0, "new", "Bayesian optimisation to size analogue circuits across corners in fewer simulations than published methods."),
    2019: (2.5, "final", "Reduced simulation count by 5x for LDO and comparator benchmarks; tool handed to design teams."),
})
st("LUM-2018-012", "Sub-1 V bandgap reference", None, {
    2018: (2.5, "final", "A 0.7 V-supply reference with 10 ppm/C. Completed."),
})
st("LUM-2018-013", "Low-power HART modem for 4-20 mA loops", None, {
    2018: (2.5, "final", "A HART FSK modem within the 3.5 mA loop budget. Completed."),
})

# ---------------- FY2019 new ----------------
st("LUM-2019-001", "ORRERY-1 int8 digital NPU for microcontroller-class devices", "LUM-P07", {
    2019: (6.0, "new", "Started October 2018 as the digital alternative to FATHOM. Aims for 2 TOPS/W int8 at 22nm for CNNs within MCU memory budgets; published MCU-class accelerators reached about 0.5-1 TOPS/W with poor utilisation on depthwise convolutions."),
    2020: (9.0, "continuing", "The FY2019 weight-stationary array achieved good utilisation on standard convolutions but only 23% on depthwise layers; work this year develops a reconfigurable dataflow and tape-out of the first test chip."),
    2021: (8.0, "final", "Test chip in September 2020 achieved 2.6 TOPS/W and 71% depthwise utilisation; R&D ended December 2020 when the functional prototype met all targets."),
})
st("LUM-2019-002", "BASTION-2 fault-injection-resistant secure element", "LUM-P04", {
    2019: (5.5, "new", "Resistance to laser and electromagnetic fault injection for a secure element targeting high-assurance certification; published countermeasures (duplication, sensors) left multi-fault attacks open."),
    2020: (7.5, "continuing", "FY2019 silicon resisted single laser faults but two-spot attacks bypassed duplication; work develops distributed glitch detectors and infective computation."),
    2021: (6.0, "final", "Achieved resistance to tested two-spot attacks in November 2020; R&D ended and evaluation by the external lab excluded."),
})
st("LUM-2019-003", "TARN formal verification framework for RISC-V cores", "LUM-P05", {
    2019: (4.5, "new", "Whether full ISA-level formal equivalence of a pipelined RISC-V core with custom extensions can be proven within tractable run-times."),
    2020: (4.0, "continuing", "Proofs completed for RV32IMC but timed out on custom DSP instructions; work develops abstraction and case-splitting."),
    2021: (3.5, "final", "Full proof achieved in under 30 hours for TARN-32; completed October 2020."),
})
st("LUM-2019-004", "Bluetooth 5.1 direction finding (AoA/AoD)", None, {
    2019: (5.0, "new", "Achieving 5-degree angle-of-arrival accuracy with a low-power switched-antenna receiver following the BLE 5.1 specification (Jan 2019)."),
    2020: (4.5, "final", "Achieved 4.2 degrees in multipath test with IQ calibration; completed."),
})
st("LUM-2019-005", "Low-power sensor fusion for hearables", None, {
    2019: (3.0, "final", "Head-tracking fusion at under 200 uW for spatial audio. Completed."),
})
st("LUM-2019-006", "Ultra-wideband secure ranging feasibility", None, {
    2019: (4.0, "new", "Feasibility of secure UWB ranging resistant to distance-reduction attacks in a low-power radio."),
    2020: (4.0, "final", "Built a prototype with scrambled timestamp sequences; feasibility shown and the product decision deferred."),
})
st("LUM-2019-007", "Person detection CNN on microcontroller", None, {
    2019: (4.5, "final", "Fitting a person-detection CNN into 256 KB SRAM at 1 fps under 2 mW using int8 quantisation on TARN-32. Informed ORRERY-1 requirements."),
})
st("LUM-2019-008", "22nm ultra-low-leakage SRAM compiler", None, {
    2019: (3.0, "final", "SRAM compiler generating low-leakage macros with assist circuits. Only the assist-circuit research claimed."),
})
st("LUM-2019-009", "Power-fail-safe A/B firmware update for constrained devices", None, {
    2019: (2.0, "final", "Investigated atomic update with 32 KB flash overhead. Small claim; integration excluded."),
})
st("LUM-2019-010", "Power-intent verification with UPF", None, {
    2019: (2.0, "final", "Automated checking of power-gating correctness. Research element only."),
})
st("LUM-2019-011", "Low-latency hearing-aid DSP", None, {
    2019: (3.0, "final", "Sub-1 ms latency filter bank at 500 uW. Completed."),
})
st("LUM-2019-012", "On-chip FFT for vibration condition monitoring", None, {
    2019: (2.5, "final", "A 1024-point FFT at 20 uW for industrial sensors. Completed."),
})

# ---------------- FY2020 new ----------------
st("LUM-2020-001", "TARN-64 RV64 application core with vector extension", "LUM-P05", {
    2020: (6.5, "new", "An RV64GC core with a vector unit (implementing the draft RISC-V V extension 0.8, later 1.0) aiming for 2x the vector efficiency per mm2 of published open-source vector implementations."),
    2021: (8.0, "continuing", "FY2020 architecture met throughput in simulation but chaining and mask handling stalled the pipeline; work this year redesigns the register file banking and tracks the moving draft spec."),
    2022: (8.5, "continuing", "With RVV 1.0 ratified (Nov 2021), work focuses on the first silicon, which revealed a coherence problem between vector loads and the L2 cache."),
    2023: (6.5, "final", "Second silicon in October 2022 met 2.2x efficiency and resolved the coherence fault; R&D ended and the TARN programme closed."),
})
st("LUM-2020-002", "ORRERY sparsity-aware dataflow and weight compression", "LUM-P07", {
    2020: (5.5, "new", "Exploiting unstructured weight sparsity and compressed weights in the ORRERY array without load imbalance; published sparse accelerators lost most benefits below 70% sparsity."),
    2021: (7.0, "continuing", "FY2020 work showed 1.4x gain at 50% sparsity; work develops a structured 2:4 sparsity scheme co-designed with training."),
    2022: (6.0, "final", "Achieved 1.85x at 2:4 sparsity on silicon with under 0.5% accuracy loss; completed."),
})
st("LUM-2020-003", "LANTERN graph compiler and scheduler for ORRERY", "LUM-P08", {
    2020: (5.0, "new", "A compiler that tiles and schedules networks onto ORRERY's reconfigurable dataflow achieving over 70% utilisation; published compilers targeted GPUs and fixed-dataflow accelerators."),
    2021: (6.5, "continuing", "Built on MLIR, the FY2020 scheduler reached 58%; work develops a cost-model-guided search over tiling and fusion."),
    2022: (5.5, "final", "Reached 74% average utilisation on 40 reference networks; R&D ended February 2022."),
})
st("LUM-2020-004", "Near-memory compute SRAM for NPU activations", "LUM-P07", {
    2020: (4.5, "new", "Digital compute placed at SRAM sub-arrays to cut activation movement energy by half."),
    2021: (4.5, "final", "Achieved 42% reduction; adopted in ORRERY-2. Completed."),
})
st("LUM-2020-005", "Contactless body-temperature sensing front end", None, {
    2020: (3.5, "final", "Thermopile AFE achieving +/-0.2 C at 1 m for screening devices during COVID-19. Completed in five months."),
})
st("LUM-2020-006", "BLE proximity-distance estimation for contact tracing", None, {
    2020: (2.5, "final", "Improving distance estimation from BLE RSSI through on-chip antenna diversity and channel statistics. Only the estimation research claimed."),
})
st("LUM-2020-007", "ML-guided post-silicon characterisation", None, {
    2020: (2.5, "final", "Active learning to reduce characterisation test points by 4x. Completed."),
})
st("LUM-2020-008", "Secure element for EV charging (ISO 15118 Plug and Charge)", "LUM-P04", {
    2020: (3.5, "final", "Certificate handling and key storage within the timing constraints of ISO 15118 session setup. Completed."),
})
st("LUM-2020-009", "Always-on audio event detection", None, {
    2020: (3.0, "final", "Glass-break and alarm detection at 30 uW using a small recurrent network. Completed."),
})
st("LUM-2020-010", "Dynamic Thread/BLE protocol switching for smart home", None, {
    2020: (3.0, "final", "Fast switching for the emerging IP-based smart-home standard. Completed."),
})
st("LUM-2020-011", "Chip-scale package thermal modelling for NPU bursts", None, {
    2020: (2.0, "final", "Transient thermal model for NPU bursts in wafer-level packages. Completed."),
})
st("LUM-2020-012", "Fast-transient digital LDO for NPU load steps", "LUM-P07", {
    2020: (4.0, "new", "A digital LDO handling 200 mA load steps within 5% droop for NPU burst activity."),
    2021: (3.5, "final", "Achieved 4% droop with predictive load signalling from the NPU scheduler. Completed."),
})
st("LUM-2020-013", "60 GHz radar presence detection feasibility", None, {
    2020: (3.0, "new", "Whether a low-power 60 GHz radar can detect breathing-level presence at under 5 mW average."),
    2021: (4.0, "continuing", "FY2020 prototype detected presence at 3 m but not breathing; work adds coherent integration on ORRERY."),
    2022: (3.0, "final", "Breathing detection achieved at 2.5 m and 4.1 mW; feasibility closed."),
})
st("LUM-2020-014", "RISC-V low-power debug and trace", "LUM-P05", {
    2020: (2.0, "final", "Trace compression to keep debug power under 1 mW. Completed."),
})
st("LUM-2020-015", "Battery fuel-gauge estimation in silicon", None, {
    2020: (2.0, "final", "Coulomb counting with on-chip impedance estimation. Completed."),
})

# ---------------- FY2021 new ----------------
st("LUM-2021-001", "ORRERY-2 mixed-precision (4/8-bit) NPU for edge vision", "LUM-P07", {
    2021: (9.5, "new", "Building on ORRERY-1 (2.6 TOPS/W int8), targets 8 TOPS/W with per-layer 4/8-bit mixed precision at 12nm for camera and automotive vision; published mixed-precision accelerators showed 2-3x gains only on selected layers."),
    2022: (10.0, "continuing", "FY2021 silicon reached 5.9 TOPS/W but 4-bit layers suffered accumulator overflow on some detection networks; work this year redesigns accumulators and per-channel scaling."),
    2023: (8.0, "final", "Second silicon in September 2022 reached 8.3 TOPS/W with under 1% mAP loss; R&D ended November 2022."),
})
st("LUM-2021-002", "BASTION-PQ lattice-based post-quantum cryptography accelerator", "LUM-P04", {
    2021: (5.0, "new", "Hardware for lattice-based key encapsulation and signatures (NIST round-3 candidates) within secure-element area, with side-channel protection; published accelerators were unmasked or very large."),
    2022: (6.5, "continuing", "FY2021 NTT unit met throughput but leaked on first-order analysis; work develops arithmetic masking for polynomial multiplication."),
    2023: (6.0, "continuing", "Masked design met leakage targets on FPGA; NIST's 2022 selection fixes the algorithms. Work moves to silicon and rejection-sampling timing leakage."),
    2024: (6.5, "continuing", "Silicon showed no first-order leakage at 50 million traces; remaining uncertainty is second-order masking cost and conformance with the draft FIPS standards."),
    2025: (6.0, "final", "Second-order masked ML-KEM/ML-DSA achieved under 1.6x area of the unmasked design, conformant with FIPS 203/204 (Aug 2024). R&D ended March 2025."),
})
st("LUM-2021-003", "Smart-camera ISP and NPU co-design", "LUM-P07", {
    2021: (5.5, "new", "Whether a neural denoiser on the NPU can replace stages of a fixed-function ISP in low light at equal power."),
    2022: (4.5, "final", "Achieved 2 dB SNR gain at 0.1 lux at equal power; completed."),
})
st("LUM-2021-004", "Driver-monitoring NPU with functional safety", "LUM-P07", {
    2021: (5.0, "new", "An NPU variant with error detection that meets ASIL-B for driver-monitoring networks without full duplication."),
    2022: (4.5, "final", "Algorithm-based fault tolerance achieved 97% coverage at 11% overhead; completed."),
})
st("LUM-2021-005", "Process-portable SRAM and standard-cell abstraction for second-source foundry", None, {
    2021: (4.5, "new", "During the chip shortage, investigating whether ORRERY datapaths can be made portable between two foundries' 12/16nm processes without per-process redesign; routine porting is excluded."),
    2022: (3.5, "final", "Portable timing abstraction achieved within 6% of native; completed. Production porting excluded."),
})
st("LUM-2021-006", "On-device learning for few-shot personalisation", None, {
    2021: (3.5, "final", "Feasibility of last-layer training on ORRERY-1 within 2 MB. Feasible for keyword personalisation; closed."),
})
st("LUM-2021-007", "Active noise cancellation with NPU-assisted adaptation", None, {
    2021: (3.0, "final", "Using a small network to adapt ANC filters to fit. Completed."),
})
st("LUM-2021-008", "Predictive maintenance models on ORRERY-1", None, {
    2021: (2.0, "final", "Compressing vibration-analysis models to fit ORRERY-1. Research element only."),
})
st("LUM-2021-009", "Wi-Fi 6 low-power IoT radio feasibility", None, {
    2021: (4.0, "new", "Whether target wake time and a low-power 20 MHz-only receiver can bring Wi-Fi 6 IoT nodes under 1 mA average."),
    2022: (3.5, "final", "Achieved 0.8 mA average on prototype; closed with a partner licensing decision."),
})
st("LUM-2021-010", "On-chip silicon lifecycle monitoring", None, {
    2021: (3.0, "final", "Ageing and margin sensors for in-field monitoring. Completed."),
})
st("LUM-2021-011", "Thermal-aware DVFS for NPU", "LUM-P07", {
    2021: (2.5, "final", "Closed-loop frequency scaling to keep NPU junction temperature within limits. Completed."),
})
st("LUM-2021-012", "Neural network model protection (weight encryption)", "LUM-P04", {
    2021: (3.0, "new", "Encrypting model weights at rest and in use on edge NPUs with under 5% throughput penalty."),
    2022: (2.5, "final", "Achieved 3% penalty with streaming decryption; completed."),
})
st("LUM-2021-013", "Event-based vision sensor interface", None, {
    2021: (2.5, "final", "Interfacing event cameras to ORRERY without frame conversion. Completed."),
})
st("LUM-2021-014", "Workload-driven constrained-random NPU verification", None, {
    2021: (2.0, "final", "Generating stimuli from real network layers. Research element only."),
})

# ---------------- FY2022 new ----------------
st("LUM-2022-001", "MERIDIAN die-to-die PHY on organic substrate", "LUM-P09", {
    2022: (6.0, "new", "Started January 2022 on a Bunch-of-Wires-style parallel interface, aligned to UCIe 1.0 after its March 2022 release. Targets 16 GT/s at under 0.5 pJ/bit on standard organic substrate, where published results needed silicon interposers."),
    2023: (8.5, "continuing", "FY2022 test chip reached 12 GT/s; crosstalk and clock-forwarding jitter limited speed. Work develops a per-lane deskew and crosstalk-cancelling receiver."),
    2024: (8.0, "final", "Second test chip achieved 16 GT/s at 0.46 pJ/bit with BER under 1e-15 in December 2023; R&D ended."),
})
st("LUM-2022-002", "LANTERN quantisation-aware training toolkit for sub-8-bit", "LUM-P08", {
    2022: (5.0, "new", "QAT methods for 4-bit layers that keep detection accuracy within 1%, where published methods lost 2-4%."),
    2023: (5.0, "final", "Learned step-size with per-channel range calibration achieved 0.8% loss; completed."),
})
st("LUM-2022-003", "Always-on vision at under 1 mW", "LUM-P07", {
    2022: (5.0, "new", "A wake-on-person camera pipeline running continuously under 1 mW."),
    2023: (4.0, "final", "Achieved 0.85 mW at 2 fps on ORRERY-2 derivative; completed."),
})
st("LUM-2022-004", "Advanced-packaging signal and power integrity co-simulation", "LUM-P09", {
    2022: (4.0, "new", "Co-simulation of die, package and board for multi-die systems with acceptable runtime."),
    2023: (3.5, "final", "Reduced-order models within 5% of full-wave results; completed."),
})
st("LUM-2022-005", "Vision transformers on edge NPU (feasibility)", "LUM-P07", {
    2022: (4.5, "final", "Whether ORRERY-2 could run small vision transformers; it could not run softmax and layer normalisation efficiently in integer arithmetic. Defined ORRERY-3's uncertainties."),
})
st("LUM-2022-006", "Near-threshold 5nm standard-cell library characterisation", None, {
    2022: (3.0, "final", "Statistical timing models at near-threshold voltage in 5nm. Completed."),
})
st("LUM-2022-007", "Reinforcement-learning-assisted floorplanning", None, {
    2022: (3.0, "final", "Testing published RL macro-placement approaches on Lumarch designs; results did not beat human floorplans; closed."),
})
st("LUM-2022-008", "PCIe Gen5 / CXL memory-expansion controller exploration", None, {
    2022: (3.5, "new", "Whether CXL-attached memory can serve inference weight streaming within latency budgets."),
    2023: (4.0, "continuing", "Prototype on FPGA showed tail latency problems; work develops prefetch hints."),
    2024: (3.5, "final", "Prefetching achieved acceptable latency for weight streaming but not for KV cache; closed."),
})
st("LUM-2022-009", "Low-power display pipeline for smart glasses", None, {
    2022: (2.5, "final", "Foveated compression for micro-display links. Completed."),
})
st("LUM-2022-010", "Inline ECC for LPDDR5 at the edge", None, {
    2022: (2.0, "final", "Inline ECC with under 3% bandwidth loss. Completed."),
})
st("LUM-2022-011", "Joint keyword spotting and speaker identification", None, {
    2022: (2.0, "final", "Shared network for both tasks at 300 uW. Completed."),
})
st("LUM-2022-012", "Known-good-die test strategy for chiplets", "LUM-P09", {
    2022: (2.5, "new", "Achieving known-good-die confidence before assembly with limited probe access."),
    2023: (3.0, "continuing", "Built-in self-test for D2D lanes developed; at-speed coverage still incomplete."),
    2024: (3.0, "final", "Achieved 99.3% D2D lane coverage at wafer sort; completed."),
})

# ---------------- FY2023 new ----------------
st("LUM-2023-001", "ORRERY-3 attention-capable edge NPU for small transformer models", "LUM-P07", {
    2023: (7.0, "new", "Following the FY2022 feasibility study, adds integer softmax, layer normalisation and attention dataflow to the ORRERY architecture so that small transformers run at edge power; published integer-only transformer methods lost 2-3% accuracy and had no efficient hardware mapping."),
    2024: (7.5, "final", "Test chip in December 2023 ran small transformer models with under 0.5% accuracy loss and 6 TOPS/W. Uncertainty resolved and R&D ended 31 January 2024; production qualification, SDK ports and customer enablement from February 2024 are excluded."),
})
st("LUM-2023-002", "CAIRN-1 memory-bandwidth-optimised LLM inference accelerator architecture", "LUM-P10", {
    2023: (7.0, "new", "Started January 2023. Autoregressive decoding of large transformer models is memory-bandwidth bound; published accelerators and GPUs achieve under 40% of HBM bandwidth in decode at small batch. CAIRN-1 seeks an architecture that sustains over 75% while scaling across chiplets."),
    2024: (10.0, "continuing", "FY2023 architectural simulation reached 68% bandwidth efficiency but the on-chip network saturated with more than four compute chiplets. Work this year redesigns the network, tapes out the first compute chiplet test vehicle and validates against measured silicon."),
    2025: (10.0, "continuing", "The FY2024 test vehicle achieved 74% sustained bandwidth on a single chiplet pair; multi-chiplet scaling and the interaction with low-precision formats and compressed KV cache remain uncertain. Work this year integrates them in the CAIRN-1 full test system."),
})
st("LUM-2023-003", "MERIDIAN multi-die cache coherence and memory fabric", "LUM-P09", {
    2023: (6.0, "new", "A coherent memory fabric spanning up to eight chiplets over the MERIDIAN PHY with latency close to monolithic designs."),
    2024: (8.0, "continuing", "FY2023 directory protocol showed deadlock under certain snoop patterns found by formal checking; work develops a revised protocol and an FPGA emulation of eight dies."),
    2025: (7.0, "final", "Revised protocol proven deadlock-free and demonstrated on silicon with 1.3x monolithic latency; R&D ended February 2025."),
})
st("LUM-2023-004", "LANTERN-X compiler for large-model inference across chiplets", "LUM-P08", {
    2023: (5.5, "new", "Partitioning large transformer models across chiplets with tensor and pipeline parallelism, choosing splits that minimise D2D traffic; published partitioners assumed uniform GPU interconnects."),
    2024: (7.0, "continuing", "FY2023 cost model mis-predicted D2D contention by 30%; work this year builds a contention-aware model and adds MX-format lowering."),
    2025: (7.5, "continuing", "Contention-aware partitioning now within 8% of measured; work extends to mixture-of-experts routing and long-context KV-cache placement."),
})
st("LUM-2023-005", "BASTION chiplet attestation and root of trust", "LUM-P04", {
    2023: (4.0, "new", "Mutual attestation between chiplets from different sources at boot and at runtime without a single monolithic root of trust."),
    2024: (5.0, "continuing", "Boot-time attestation works; runtime re-attestation latency too high. Work develops lightweight session keys over the D2D link."),
    2025: (5.5, "continuing", "Runtime attestation within 50 us; work now addresses attestation of 3D-stacked dies with no external pins."),
})
st("LUM-2023-006", "HBM3 controller and PHY integration study", "LUM-P10", {
    2023: (4.5, "new", "Integrating HBM3 stacks beside compute chiplets on organic-substrate-plus-bridge packaging within signal-integrity margins."),
    2024: (4.5, "final", "Achieved 6.4 Gb/s per pin margins with bridge routing rules; completed."),
})
st("LUM-2023-007", "Small language model inference on ORRERY-2 (feasibility)", "LUM-P07", {
    2023: (3.5, "final", "First generative-AI pilot: running a 100M-parameter language model on ORRERY-2. Ran at 2 tokens/s, confirming the need for ORRERY-3 attention support."),
})
st("LUM-2023-008", "Backside power delivery feasibility", None, {
    2023: (3.0, "new", "Implications of backside power delivery for Lumarch's physical design flow and IR-drop."),
    2024: (3.0, "final", "Test layouts showed 40% IR-drop reduction; closed pending foundry availability."),
})
st("LUM-2023-009", "2.5D interposer thermal modelling", "LUM-P09", {
    2023: (3.0, "final", "Transient thermal models for 2.5D packages with HBM. Completed."),
})
st("LUM-2023-010", "Silicon photonics optical I/O feasibility", None, {
    2023: (3.0, "new", "Whether co-packaged optics can replace electrical scale-out links for inference clusters."),
    2024: (3.5, "continuing", "Link budget achieved; laser reliability uncertain."),
    2025: (3.0, "final", "Concluded that optical I/O is not viable for the CAIRN-1 timeframe; closed."),
})
st("LUM-2023-011", "Formal equivalence for HLS-generated datapaths", None, {
    2023: (2.0, "final", "Proving equivalence between C models and HLS output. Research element only."),
})
st("LUM-2023-012", "Secure gateway for automotive zonal controllers", "LUM-P04", {
    2023: (2.5, "final", "Line-rate MACsec in a zonal gateway. Completed."),
})
st("LUM-2023-013", "On-die power telemetry for datacentre silicon", "LUM-P10", {
    2023: (2.0, "final", "Microsecond-resolution power telemetry. Completed."),
})
st("LUM-2023-014", "Chiplet package thermal test vehicle", "LUM-P09", {
    2023: (2.5, "final", "A heater-and-sensor test vehicle to validate thermal models. Completed."),
})

# ---------------- FY2024 new ----------------
st("LUM-2024-001", "MERIDIAN 3D hybrid-bonded SRAM stacking", "LUM-P09", {
    2024: (6.5, "new", "Stacking SRAM dies on logic via hybrid bonding to give CAIRN 3x on-chip capacity, within thermal and power-delivery constraints that published 3D cache products addressed only at lower power densities."),
    2025: (9.0, "continuing", "FY2024 thermal test vehicle showed hotspots 18 C above model under the compute die; work this year develops thermal through-silicon vias and a new power-delivery mesh and tapes out the first stacked test chip."),
})
st("LUM-2024-002", "CAIRN microscaling FP4/FP6 datapath numerics", "LUM-P10", {
    2024: (7.5, "new", "Hardware for block-scaled FP4/FP6 formats (following the 2023 industry microscaling specification) with accuracy close to FP8 on large language models; published results were simulations only."),
    2025: (8.0, "final", "Silicon and model studies showed FP6 weights/FP8 activations within 0.3% of FP16 accuracy; FP4 weights needed per-block outlier handling, which was resolved in January 2025. R&D ended."),
})
st("LUM-2024-003", "CAIRN hardware KV-cache compression and paging", "LUM-P10", {
    2024: (6.5, "new", "Compressing and paging the KV cache in hardware to support long contexts without HBM capacity limits; published software paging methods lose throughput at high batch."),
    2025: (8.5, "continuing", "FY2024 4-bit KV quantisation lost accuracy on long-context retrieval tasks; work this year develops mixed-precision KV with hardware importance scoring."),
})
st("LUM-2024-004", "Confidential-compute memory encryption for inference accelerators", "LUM-P04", {
    2024: (4.5, "new", "Encrypting HBM traffic at full bandwidth with integrity protection, so customers can run proprietary models; published memory encryption costs 5-10% bandwidth."),
    2025: (6.0, "continuing", "Counter-mode encryption met bandwidth; integrity tree overhead remains 7%. Work develops a coarse-grained integrity scheme."),
})
st("LUM-2024-005", "Hardware support for mixture-of-experts routing", "LUM-P10", {
    2024: (5.0, "new", "Load-balanced expert dispatch across chiplets for sparse mixture-of-experts models."),
    2025: (5.5, "continuing", "Hardware dispatch queue achieved balance in simulation; silicon validation pending."),
})
st("LUM-2024-006", "Inference batching scheduler co-design", "LUM-P10", {
    2024: (3.5, "final", "Firmware scheduler for continuous batching co-designed with CAIRN memory paging. Only the scheduling algorithm research claimed."),
})
st("LUM-2024-007", "Chiplet power delivery with integrated voltage regulators", "LUM-P10", {
    2024: (4.0, "new", "Integrated voltage regulators in package handling 500 A transients for CAIRN compute chiplets."),
    2025: (5.0, "continuing", "First IVR test vehicle met efficiency but not transient response; work adds feed-forward from the scheduler."),
})
st("LUM-2024-008", "Language-model-assisted RTL test generation", None, {
    2024: (3.0, "final", "Testing whether language models can generate coverage-closing stimuli for CAIRN verification. Useful for corner cases but not a substitute for constrained-random; closed. Tooling integration excluded."),
})
st("LUM-2024-009", "Electromigration at 1 kW-class current densities", "LUM-P10", {
    2024: (3.0, "final", "Electromigration models for power grids carrying CAIRN currents. Completed."),
})
st("LUM-2024-010", "Scale-out interconnect for inference clusters", "LUM-P10", {
    2024: (4.0, "new", "A lightweight scale-out protocol for multi-card inference without RDMA network adapters."),
    2025: (5.0, "continuing", "Protocol works at 8 cards; congestion at 32 cards still uncertain."),
})
st("LUM-2024-011", "Speculative decoding hardware feasibility", "LUM-P10", {
    2024: (2.5, "final", "Feasibility study of hardware support for draft-model speculative decoding. Showed that verification parallelism maps well to CAIRN; informed CAIRN-2."),
})

# ---------------- FY2025 new ----------------
st("LUM-2025-001", "CAIRN-2 speculative and multi-token decoding in hardware", "LUM-P10", {
    2025: (6.5, "new", "Hardware support for speculative and multi-token decoding so that draft and verify passes share KV cache without copying; published systems implement this in software with 20-40% overhead."),
})
st("LUM-2025-002", "1 kW-class package power delivery and liquid-cooling interface", "LUM-P10", {
    2025: (5.5, "new", "Package power delivery and cold-plate interface for 1 kW CAIRN modules with acceptable thermal resistance."),
})
st("LUM-2025-003", "Memory hierarchy for million-token contexts in agentic workloads", "LUM-P10", {
    2025: (5.0, "new", "Agentic workloads hold very long contexts across many turns; investigating tiered KV storage across HBM, CXL memory and stacked SRAM."),
})
st("LUM-2025-004", "Disaggregated prefill/decode silicon partitioning study", "LUM-P10", {
    2025: (4.0, "new", "Whether separate prefill and decode chiplets improve tokens per joule. Simulation study."),
})
st("LUM-2025-005", "Thermal-aware runtime power management for chiplets", "LUM-P09", {
    2025: (3.0, "new", "Runtime power capping across 3D stacks to avoid hotspots."),
})
st("LUM-2025-006", "Accuracy of low-precision numerics on reasoning models", "LUM-P10", {
    2025: (3.0, "new", "Evaluating whether FP4 formats keep accuracy on multi-step reasoning tasks, where errors compound across long outputs."),
})
st("LUM-2025-007", "UCIe 3D protocol support for stacked dies", "LUM-P09", {
    2025: (4.0, "new", "Implementing the 3D die-to-die specification for hybrid-bonded stacks at very fine pitch."),
})
st("LUM-2025-008", "Post-quantum secure boot chain for chiplets", "LUM-P04", {
    2025: (2.5, "new", "Extending chiplet attestation with ML-DSA signatures within boot-time limits."),
})
st("LUM-2025-009", "ML-assisted analogue layout", None, {
    2025: (2.0, "final", "Graph-network-guided analogue placement. Research element only."),
})
st("LUM-2025-010", "ORRERY-4 exploration: on-device small-model agents (feasibility)", None, {
    2025: (3.0, "new", "Whether a next-generation edge NPU can run 1B-parameter models for on-device assistants within 2 W."),
})

HARD_NEG = {("LUM-2018-004", 2019): "failed_project", ("LUM-2023-001", 2024): "properly_stopped"}

pby = defaultdict(list)
for pid, (name, prog, years) in S.items():
    for fy, (w, status, summ) in years.items():
        pby[str(fy)].append({
            "project_id": pid, "name": name, "programme_id": prog, "weight": w, "status": status,
            "summary": summ, "plant": None, "hard_negative": HARD_NEG.get((pid, fy)),
        })
for fy in pby:
    pby[fy].sort(key=lambda r: -r["weight"])

bible = {
    "slug": "lumarch",
    "hq": "Bristol, ZZ56 7PX",
    "financials": {fy: {"turnover_gbp": t, "headcount": h, "rd_headcount": r, "profit_before_tax_gbp": p}
                   for fy, (t, h, r, p) in financials.items()},
    "people": [{"id": i, "name": n, "role": ro, "qualifications": q, "from_fy": a, "to_fy": b,
                "competent_professional": c} for i, n, ro, q, a, b, c in people],
    "programmes": [{"id": i, "name": n, "technology": t, "field": f, "start_fy": a, "end_fy": b,
                    "lead_person": l, "summary": s} for i, n, t, f, a, b, l, s in programmes],
    "projects_by_year": {fy: pby[fy] for fy in sorted(pby)},
}

# ---- validation ----
sk = json.load(open("/var/web/r_and_d/data/large_cohort/skeleton.json"))
co = [c for c in sk["companies"] if c["slug"] == "lumarch"][0]
ok = True
pids = {p[0] for p in people}
prog_ids = {p[0] for p in programmes}
for p in programmes:
    assert p[6] in pids
for y in co["years"]:
    fy = str(y["fy"]); rows = bible["projects_by_year"].get(fy, [])
    n = len(rows)
    top10 = sorted(rows, key=lambda r: -r["weight"])[:10]
    print(fy, n, "top10 min w", top10[-1]["weight"])
    if not 22 <= n <= 25: ok = False; print("  COUNT FAIL")
    for iss in y["issues"]:
        if not any(r["plant"] == iss and r["weight"] >= 6 and r in top10 for r in rows): ok = False; print("  ISSUE FAIL", iss)
    for hn in y["hard_negatives"]:
        if not any(r["hard_negative"] == hn and r["weight"] >= 6 and r in top10 for r in rows): ok = False; print("  HN FAIL", hn)
    for r in rows:
        assert r["programme_id"] is None or r["programme_id"] in prog_ids
    # no stray plants
    for r in rows:
        if r["plant"] or (r["hard_negative"] and r["hard_negative"] not in y["hard_negatives"]):
            ok = False; print("  stray", r["project_id"])
# status sanity: first year new/continuing, final is last
for pid, (name, prog, years) in S.items():
    fys = sorted(years)
    for i, fy in enumerate(fys):
        s = years[fy][1]
        if s == "final" and i != len(fys) - 1: ok = False; print("final not last", pid)
        if i > 0 and s == "new": ok = False; print("new later", pid)
        if i > 0 and fy != fys[i-1] + 1: ok = False; print("gap", pid)
    if not pid.endswith(tuple()) and int(pid[4:8]) != fys[0]: ok = False; print("id year mismatch", pid)
    # programme years within programme span
    if prog:
        pr = [p for p in programmes if p[0] == prog][0]
        if fys[0] < pr[4] or fys[-1] > pr[5]: ok = False; print("outside programme span", pid, fys, pr[4], pr[5])
print("OK" if ok else "FAILED")
json.dump(bible, open(OUT, "w"), indent=1, ensure_ascii=False)
print("projects total rows", sum(len(v) for v in pby.values()), "streams", len(S))

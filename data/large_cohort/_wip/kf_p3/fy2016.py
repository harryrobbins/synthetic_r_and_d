CONTEXT = """Kestrelfall Interactive plc is a Guildford-based, London-listed games publisher (founded 2004, listed 2012) whose revenue comes mainly from live operations of two mobile free-to-play titles, Skyhunters and Rookery Kingdoms. FY2016 (April 2015 to March 2016) was a record year for revenue, with about 3,900 staff, of whom some 1,650 engineers and technical staff had time apportioned to R&D. Founder-CEO Malcolm Ashdown committed to a three-year virtual reality investment, opening the Hover studio in Brighton under Dr Marcus Odunsi; Hover: Thermals launched alongside the first consumer headsets in March 2016. R&D is run by the central Technology Group under CTO Dr Elspeth Corrigan and is engine-first: the in-house Talon engine must deliver console-class lighting on mid-range phones, the Eyrie live-ops platform must patch content cheaply over poor mobile networks, and the Roost telemetry platform must scale to a billion events a day. This is the first claim prepared with Varden R&D Solutions LLP (engagement partner Damon Kettering), appointed by Head of Tax Fenella Marsh in mid-2015. Staff costs use the CCM-agreed method: a quarterly timesheet sample of Technology Group engineers extrapolated by team, with studio engineers apportioned by role percentages. The claim covers 428 projects, broadly one per engineering epic."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'world-class engineering team'). Long flowing paragraphs, every project framed as pushing the frontier of real-time interactive technology. The underlying technical facts in this brief are genuine and specific; Varden wraps them in assured prose rather than hedged, methodology-led language. Use UK English and the first person plural ('we', 'Kestrelfall's Technology Group')."""

OVERVIEWS = {
"KFI-2016-001": "The largest project of the year and the flagship of the Talon Engine programme. Talon's mobile path was a forward renderer limited to about eight dynamic lights at 30fps, while published tiled-deferred techniques collapsed below 15fps on phones because a four-target G-buffer saturates DRAM bandwidth. The team, led by Dr Callum Strachan, set out to keep the entire G-buffer inside the on-chip tile memory of tile-based mobile GPUs so that lighting could be resolved without writing to main memory, targeting more than 200 dynamic lights at 30fps on OpenGL ES 3.0 devices. Through the year the team built prototypes for three GPU families. Families A and B, which support framebuffer fetch, reached 200 lights at 30fps by March 2016. Family C, which lacks it, managed only 11fps, and that problem carries into FY2017. Ranked first by value; the work involved about 70 rendering and platform engineers across Guildford.",
"KFI-2016-006": "The first workstream of the Hover VR programme, run from the new Brighton studio by Dr Marcus Odunsi. Consumer VR headsets arrived in March 2016, and motion-to-photon latency above about 20ms is known to cause discomfort; Talon's VR path measured 34ms on developer kits. The project developed late-latching of head pose and an asynchronous rotational reprojection pass inside Talon, re-warping the last rendered frame just before scan-out, at a time when platform SDKs offered no equivalent. Uncertainties included scheduling the reprojection pass to preempt game rendering on consumer PC GPUs and avoiding edge artefacts at the field-of-view boundary. By March 2016 the team achieved 18ms motion-to-photon on first-generation consumer headsets, used in Hover: Thermals at launch. Translational judder remained, and positional reprojection is the FY2017 continuation. Ranked second by value.",
"KFI-2016-007": "Founding project of the Roost data platform, led by Rajiv Menon. Kestrelfall's analytics ran as nightly Hadoop batch jobs with 24-hour latency, too slow for live events that change hourly. The aim was streaming ingestion and sessionisation of about a billion client events a day with sub-minute latency and exactly-once semantics, on a stream-processing stack where exactly-once sessionisation at that scale had not been demonstrated. The team designed an idempotent sink with per-device sequence numbers and session windows keyed on device and title. By year end the pipeline sustained 1.1bn events a day at 45-second p95 latency with exactly-once delivery, but 3.8% of sessions were mis-split because mobile clients upload events late after offline play. That defect is the FY2017 focus. Ranked third by value.",
"KFI-2016-003": "An Eyrie live-ops platform project, led by Ines Carvalho-Reid. Live events in Skyhunters ship new content bundles weekly, and many players are on 2G or 3G networks in growth markets. Generic binary diff tools produce patches of 38-60% of bundle size because asset bundles are already compressed, so small source changes scramble the compressed bytes. The project aimed to produce patches under 5% of bundle size with resumable transfer by diffing at the asset level before compression and reconstructing bundles deterministically on the device. By March 2016 average patch size was 9% of bundle size, with resumable transfer working on networks dropping up to 20% of connections. Compressed texture blocks were the main remaining source of inflation, carried into FY2017. Ranked fourth by value.",
"KFI-2016-002": "The second Talon Engine workstream: dynamic asset streaming (DAS), aimed at open-world titles. Standard distance-based mip and LOD streaming issues requests only when an asset is already needed, so at vehicle speeds players see textures pop in; Talon measured 46 visible pop-in events per 10 minutes of traversal at 70% resident memory. The project sought predictive streaming driven by player movement that could hold resident memory below 60% of a full load with no visible pop-in. In FY2016 the team built a heuristic velocity look-ahead scheduler and a pop-in measurement harness. It halved pop-in to 23 events per 10 minutes but could not lower residency below 70% without pop-in rising again. A learned predictor is the FY2017 plan. Ranked fifth by value.",
"KFI-2016-004": "Eyrie experimentation work. Live-ops configuration (event difficulty, reward schedules) was tuned by fixed-split A/B tests that took weeks and wasted traffic on poor variants. Contextual multi-armed bandits allocate traffic adaptively, but published methods assume immediate rewards, and Kestrelfall's target metric, 7-day retention, arrives a week late and is censored for recent players. The project developed a bandit that imputes delayed rewards from a survival model of early-session signals. Across six live tests in FY2016 it lifted D7 retention by 2.1 points over fixed splits while converging in about half the time. Interference between concurrent experiments on shared social features remained unresolved and moves to FY2017. Ranked sixth by value.",
"KFI-2016-005": "An Eyrie project for asynchronous PvP in Skyhunters, where players attack defensive setups of other players who may be offline, and battles are simulated on intermittently connected phones. The baseline design required the server to arbitrate every turn, which failed when clients dropped connection and produced disputed outcomes. The project designed a reconciliation protocol in which clients simulate battles locally and the server reconciles state afterwards, aiming for outcomes players perceive as fair and that cannot be manipulated. By year end the protocol was live in a test market, with 0.8% of battles producing conflicts resolved unfairly by the reconciliation rules. Deterministic replay verification to detect divergence is the FY2017 continuation. Ranked seventh by value.",
"KFI-2016-008": "A Talon project tackling the shader permutation explosion on Android. Talon generated about 40,000 shader variants per title, and the fragmented Android driver landscape meant that some variants crashed or miscompiled on particular driver versions, with failures on 2.3% of device models. The project built a driver-bug-aware shader compiler: it catalogues known driver faults, transforms shaders to avoid fault-triggering constructs, and merges variants where branches are cheap. The uncertainty lay in which transformations remain correct across undocumented driver compiler behaviour. By March 2016 the variant count was cut from 40,000 to 6,000 and compile crashes fell to 0.4% of device models. Automating detection of new driver-bug signatures from crash telemetry is the FY2017 work. Ranked eighth by value.",
"KFI-2016-009": "A one-year project on texture delivery for mobile. Android devices support different compressed texture formats depending on GPU family, so titles shipped several copies of every texture, inflating downloads, or fell back to uncompressed formats with large memory costs. The project developed install-time transcoding from a single intermediate representation into whichever block format the device supports, with an encoder tuned so that visual quality is matched across formats. The uncertainty was achieving consistent quality and fast transcode times on low-end CPUs during installation. By year end quality was within 0.8dB PSNR across three formats, transcode time was under 40 seconds on a reference low-end phone, and download size fell by 38%. Complete in FY2016. Ranked ninth by value.",
"KFI-2016-016": "A Talon project on frame pacing under thermal throttling. Mobile SoCs reduce clock speeds as they heat up, and in 40-minute sessions frame rates fell from 30fps to the low 20s after about 25 minutes. Existing approaches reacted to throttling after it began. The project built a predictor of impending throttling from temperature sensors and workload, which pre-emptively lowers rendering cost to keep frame times stable. The uncertainty was predicting throttling across devices whose thermal behaviour is undocumented and varies by enclosure. By March 2016 the predictor held 30fps for 40 minutes on 70% of tested device models. Generalising to per-device-family thermal models continues in FY2017. Ranked tenth by value.",
"KFI-2016-013": "Part of the Hover VR programme: low-cost spatial audio for VR. Convincing 3D sound uses head-related transfer functions (HRTFs), but convolution-based HRTF rendering was too expensive for the audio budget on mobile-class VR hardware. The team developed a reduced-order HRTF approximation and a mixing scheme that spatialised up to 32 sources within 0.3ms per frame. Listening tests compared localisation accuracy against full convolution. Generic HRTFs localise poorly for some listeners, and personalising them from simple measurements is the FY2017 continuation. Ranked eleventh by value; not in the detailed AIF. The work was carried out by a small audio technology team in Brighton working alongside the Hover rendering engineers.",
"KFI-2016-014": "A one-year project on fraud in in-app purchases. Forged and replayed purchase receipts were bypassing platform validation and granting premium currency without payment. The team built an anomaly detection model over receipt metadata, purchase timing and account behaviour to flag suspicious receipts in real time, tuned to keep false positives against genuine payers very low. The uncertainty was separating fraudulent patterns from legitimate bursts of spending during live events. By year end the model was flagging the majority of replayed receipts in back-testing, with the approach handed to the live-ops team, which runs it as routine operations from FY2017 onwards. The project was a single-year effort by a small data science group within Roost. Ranked twelfth by value.",
"KFI-2016-010": "A one-year project on memory stability for low-end Android phones with 1GB of RAM, where operating-system out-of-memory kills caused about 30% of Kestrelfall's crashes. The general-purpose allocator fragmented badly over long sessions as live-event content loaded and unloaded. The team designed a fragmentation-resistant allocator using size-segregated arenas and asset-lifetime hints from the engine. The uncertainty was keeping fragmentation low without increasing peak memory use. By year end out-of-memory kills fell substantially on the test fleet, and the allocator became part of Talon's mobile runtime. The work involved Talon platform engineers and the device compatibility lab, testing sessions of up to two hours on 60 low-memory handsets. Ranked thirteenth by value.",
"KFI-2016-012": "A one-year project on character control for touch screens. Touch gestures are imprecise and noisy compared with controller input, and mapping them directly to physics-driven characters produced jitter and unstable movement on slopes and steps. The team developed a controller that filters gesture intent and drives a physically simulated character with stability constraints, tested across a range of devices and touch sampling rates. Playtests measured control errors and player-reported responsiveness. The controller was adopted for Rookery Kingdoms' character-driven events. The work ran for the full year within the Talon gameplay technology team, with physics prototypes evaluated against a library of recorded touch gestures from internal playtests. Ranked fourteenth by value.",
"KFI-2016-019": "A one-year project on server capacity for live events. Skyhunters events produce traffic spikes up to 20 times baseline within minutes of start, and reactive autoscaling on the hosting platform lagged by several minutes, causing failed logins at event start. The team built a predictive autoscaler that forecasts load from event schedules and early telemetry and provisions capacity ahead of demand. The uncertainty was forecasting spikes for new event types with no history. By year end, login failures at event start fell sharply in trials, and the system was handed to operations, after which running it is business as usual. The team combined Eyrie server engineers and Roost data scientists. Ranked fifteenth by value.",
"KFI-2016-022": "A Roost project predicting early churn. Using the new streaming telemetry, the team trained models on first-session behaviour to estimate which new players would leave within a week, so that live-ops could tailor early experiences. The challenge was producing calibrated predictions from very short, noisy sessions across two titles with different play patterns. Gradient-boosted models were benchmarked against simpler rules, and limits in what tree-based models could extract from event sequences led to the FY2017 deep-learning work on lifetime value. The project was a single-year exploratory effort by three data scientists using the new Roost streaming data, with model accuracy measured against held-out cohorts from both titles. Ranked sixteenth by value.",
"KFI-2016-018": "Part of the Hover VR programme: physics for hand-held objects. Tracked motion controllers report pose at 90Hz while Talon's physics stepped at 60Hz, so held objects jittered, tunnelled through surfaces or exploded when pressed against static geometry. The team developed an interpolation and constraint scheme that couples controller pose to physics bodies stably across the rate mismatch. Two-handed manipulation of a single object remained unstable and moves into FY2017. Ranked seventeenth by value. The work was done by four engineers in the Brighton Hover studio with input from Talon's physics specialists, and results were measured with automated stress scenes that pressed held objects against static geometry at varying speeds.",
"KFI-2016-020": "A one-year project on animation memory for mobile. Skinned character animation data occupied a large share of memory in Rookery Kingdoms. The team developed error-bounded curve compression that measures error in world space at the skin surface rather than per joint, allowing aggressive compression of joints that contribute little visible motion. The uncertainty was keeping visible error below perception thresholds on varied rigs. The approach reduced animation memory substantially in tests, with no visible artefacts reported by animators in blind comparisons. The work was carried out by two Talon animation-runtime engineers over the year and completed in FY2016, after which applying the compressor to new content is routine. Ranked eighteenth by value.",
"KFI-2016-015": "A one-year project on cross-device save data. Players switching between phone and tablet, sometimes offline, produced divergent save states, and last-writer-wins resolution lost progress and caused support complaints. The team designed a merge scheme that records progress as operations rather than snapshots, so that divergent histories can be merged without loss. The uncertainty lay in merging operations with game-logic constraints such as finite resources, where naive merging could duplicate currency or items. The team built a test harness replaying thousands of recorded divergent histories to check that merges were correct and could not be exploited. The project was completed in the year. Ranked nineteenth by value.",
"KFI-2016-011": "A one-year project on runtime audio synthesis for mobile. Recorded sound effects made up a large share of download size. The team investigated synthesising impact and ambience sounds procedurally from physical parameters at runtime, comparing listener ratings with recorded samples. The uncertainty was achieving acceptable quality within a small CPU budget on low-end phones. Results were mixed: impacts were acceptable, ambience less so. Impact synthesis was adopted in one title, while ambience synthesis was abandoned in favour of conventional compressed recordings. The project was a small single-year investigation by the Guildford audio technology group, with listening tests run on 60 participants. Ranked twentieth by value.",
}

ERA = "FY2016 (Apr 2015 - Mar 2016). Use: OpenGL ES 3.0/3.1, tile-based mobile GPUs, current-generation consoles with hard disks, first-generation consumer VR headsets (launched March 2016), developer kits, Hadoop/Spark/Kafka-style stream processing, gradient-boosted trees, early deep learning. Avoid: Vulkan in production (only just released Feb 2016), hardware ray tracing, next-generation consoles, SSD streaming, transformers, LLMs, cloud gaming, cross-play, COVID, any real company or product names."

AIF = {
"KFI-2016-001": dict(
 field="Computer science: real-time computer graphics - deferred lighting architectures for tile-based mobile GPUs",
 dates="Started April 2015; FY2016 is year 1 of a planned three-year workstream (continues to FY2018).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead, PhD Real-time Rendering (competent professional)",
         "Dr Elspeth Corrigan, Chief Technology Officer, PhD Computer Graphics (competent professional)"],
 baseline=[
  "Talon's mobile path was a forward renderer: each object is shaded once per light, so cost rises with objects x lights; it held 30fps with only 8 dynamic lights on 2014-era OpenGL ES 3.0 phones.",
  "Deferred shading, standard on PC and console, writes a G-buffer of 4 render targets; at 1080p this is about 32MB of DRAM traffic per frame for writes alone, before lighting reads.",
  "Published tiled-deferred and forward+ results on mobile (conference talks 2013-2014) ran below 15fps with more than 50 lights because of DRAM bandwidth and power limits.",
  "Tile-based mobile GPUs render each screen tile in fast on-chip memory, but vendor documentation gave no method to keep a full multi-target G-buffer on-chip across the geometry and lighting passes.",
  "Mobile GPUs differ: families A and B expose framebuffer fetch (reading the current pixel's on-chip value in a shader); family C does not, and tile-memory sizes vary between 128 and 256 bits per pixel.",
  "Competitor mobile titles shipped with baked lighting and at most a handful of dynamic lights."],
 advance=[
  "A deferred lighting architecture that keeps the entire G-buffer resident in on-chip tile memory, so lighting is resolved without any G-buffer DRAM traffic.",
  "Target: more than 200 dynamic lights at 30fps at native resolution on mid-range OpenGL ES 3.0 phones across all three major GPU families.",
  "Target: total frame DRAM bandwidth below 1.5GB/s, inside the sustainable thermal budget of a phone.",
  "This would appreciably exceed the published state of the art (fewer than 50 lights at under 15fps) and was not achieved by any published mobile renderer."],
 uncertainties=[
  ("Whether a G-buffer rich enough for physically plausible lighting (normals, albedo, roughness, depth, HDR accumulation) can be packed within 128-256 bits per pixel of tile memory without visible quality loss.", "Tile-memory limits and precision trade-offs were undocumented per GPU family; the quality impact of packing could only be determined by building and testing encodings."),
  ("Whether lighting can be computed in the same render pass as geometry on GPUs without framebuffer fetch (family C).", "No vendor or published method existed for family C; it was unknown whether any API-legal technique could avoid flushing the tile to DRAM."),
  ("Whether per-tile light culling on mobile shader cores is cheap enough to scale to 200+ lights.", "Mobile shader cores have different occupancy and branching costs from desktop GPUs; desktop light-culling results did not transfer predictably."),
  ("Whether on-chip operation is stable across driver versions, which silently spill tile memory in some conditions.", "Driver spill behaviour was undocumented and varied by version; it could only be discovered experimentally.")],
 chronology=[
  ("April 2015", "Bandwidth profiling of forward and conventional deferred paths on 12 reference phones", "Conventional deferred measured 3.9GB/s DRAM at 1080p, 2.6x the thermal-safe budget; confirmed G-buffer traffic as the bottleneck"),
  ("June 2015", "Prototype G-buffer encodings (four candidate layouts, 96-160 bits per pixel)", "128-bit layout with 16-bit normals fitted families A and B; 96-bit variant showed visible banding in HDR highlights"),
  ("August 2015", "Single-pass geometry plus lighting using framebuffer fetch on families A and B", "Zero G-buffer DRAM writes confirmed by hardware counters; 140 lights at 30fps"),
  ("October 2015", "Per-tile light culling in fragment shader with screen-space bins", "200 lights at 31fps on family A, 30fps on family B; culling cost 2.1ms"),
  ("December 2015", "Attempted equivalent on family C using pixel local storage emulation via multiple render passes", "Failed: driver flushed tile memory between passes; 11fps with 200 lights"),
  ("February 2016", "Driver-version regression suite across 40 driver builds", "Found 6 driver builds that silently spilled tile memory; workaround reduced to 2"),
  ("March 2016", "Year-end evaluation and design of packed 64-bit encoding for family C", "Families A and B meet target; family C remains at 11fps and is carried to FY2017")],
 outcome=[
  "Resolved for GPU families A and B: 200 dynamic lights at 30fps with no G-buffer DRAM traffic and 1.3GB/s total frame bandwidth.",
  "Unresolved for family C (no framebuffer fetch): 11fps; a compact packed G-buffer is the FY2017 hypothesis.",
  "Integration of the renderer into Skyhunters content, artist lighting work and level art are production activities and are excluded from the R&D.",
  "Knowledge codified in Talon design documents and an internal Perch conference talk (November 2015)."],
 era_notes=ERA),
"KFI-2016-006": dict(
 field="Computer science: real-time computer graphics - latency reduction and image reprojection for stereoscopic head-mounted displays",
 dates="Started May 2015; FY2016 is year 1 of three (continues to FY2018).",
 people=["Dr Marcus Odunsi, Head of VR Research, PhD Visual Perception and Psychophysics (competent professional)",
         "Dr Callum Strachan, Principal Rendering Engineer (competent professional)"],
 baseline=[
  "Research on simulator sickness indicates motion-to-photon latency above about 20ms is perceptible and contributes to discomfort in head-mounted displays.",
  "Talon's VR path measured 34ms motion-to-photon on developer-kit headsets at 75-90Hz, because head pose was sampled at the start of a frame that took two frame intervals to reach the display.",
  "Rotational time-warp had been described publicly by headset makers in 2014-2015, but consumer platform SDKs did not yet provide asynchronous reprojection for third-party engines.",
  "Desktop GPUs of the period offered no reliable way for an application to preempt its own rendering at a fixed time before vertical sync.",
  "A missed frame at 90Hz in Talon produced a full repeated frame, visible as judder and strongly associated with discomfort in playtests."],
 advance=[
  "End-to-end motion-to-photon latency below 20ms on first-generation consumer headsets within a full game engine, not a demo.",
  "Asynchronous rotational reprojection inside Talon that re-warps the last frame within 2ms before scan-out, masking missed frames.",
  "Target: fewer than 1 visible judder event per minute of play at 90Hz on the recommended-specification PC GPU.",
  "Achieving this ahead of platform support extends what was publicly demonstrated in a shipping engine."],
 uncertainties=[
  ("Whether a reprojection pass can be scheduled reliably before vertical sync while the game is still rendering on the same GPU.", "GPU preemption granularity on consumer drivers was undocumented; it was unknown whether a high-priority pass would execute in time."),
  ("Whether late-latching head pose into constant buffers after command submission is safe across drivers.", "Writing to GPU-visible memory after submission relies on timing behaviour that vendors did not specify."),
  ("Whether re-warped frames produce acceptable artefacts at the field-of-view edges and on near objects.", "Artefact visibility depends on human perception at specific latencies; it had to be measured with users rather than deduced."),
  ("Whether the approach holds latency below 20ms when the game's own frame time exceeds 11.1ms.", "Interaction between game load, compositor and display timing could not be modelled from available documentation.")],
 chronology=[
  ("May 2015", "Latency measurement rig with photodiode and high-speed camera on developer kits", "Baseline 34ms motion-to-photon confirmed, 95th percentile 41ms"),
  ("July 2015", "Late-latching of head pose into constant buffers", "Reduced to 24ms; one driver produced torn pose updates in 0.5% of frames"),
  ("September 2015", "Prototype asynchronous reprojection thread using a separate high-priority GPU context", "Pass executed late in 18% of frames due to coarse preemption"),
  ("November 2015", "Re-architected as a split frame with reprojection scheduled at a fixed offset", "Late passes reduced to 1.2% of frames"),
  ("January 2016", "User study (n=40) of edge artefacts and judder perception", "Edge artefacts noticed by 12% at default FOV; mitigated with 6% overscan"),
  ("March 2016", "Validation on first consumer headsets at launch", "18ms motion-to-photon, 0.6 judder events per minute on recommended GPU")],
 outcome=[
  "Target achieved: 18ms motion-to-photon and fewer than 1 judder event per minute for rotational head movement.",
  "Open for FY2017: rotational reprojection does not correct head translation; positional reprojection with depth is the next uncertainty.",
  "Shipping integration of Hover: Thermals, content tuning and platform certification are excluded from the R&D.",
  "Findings recorded in internal technical reports and Talon VR documentation."],
 era_notes=ERA),
"KFI-2016-007": dict(
 field="Computer science: distributed data processing - exactly-once stream sessionisation at billion-event daily scale",
 dates="Started April 2015; FY2016 is year 1 of three (continues to FY2018).",
 people=["Rajiv Menon, Head of Data Platform, MSc Data Science (competent professional)"],
 baseline=[
  "Kestrelfall analytics ran as nightly Hadoop batch jobs; insight into live events arrived about 24 hours late.",
  "Open-source stream processors of 2015 offered at-least-once delivery at scale; exactly-once guarantees were limited to narrow configurations and not demonstrated for sessionisation of mobile events at a billion events a day.",
  "Mobile clients upload events in batches, out of order and sometimes hours late after offline play, which breaks time-window sessionisation.",
  "Kestrel's event volume was growing 60% a year and was forecast at 1bn events a day by early 2016, with peaks of 5x average during live events.",
  "Published sessionisation approaches assumed server-side web logs with near-ordered timestamps."],
 advance=[
  "Streaming sessionisation of at least 1bn mobile events a day with p95 end-to-end latency under 60 seconds.",
  "Exactly-once semantics, so session and revenue counts match batch results within 0.1%.",
  "Correct session reconstruction for out-of-order and late events, with mis-split sessions below 0.5%.",
  "An architecture that sustains 5x peak load without data loss."],
 uncertainties=[
  ("Whether exactly-once output can be achieved with stateful session windows at this throughput on the available stream processors.", "Exactly-once behaviour under failure at this scale was not documented; checkpoint and replay interactions had to be tested."),
  ("How to sessionise events arriving out of order and late without holding unbounded state.", "Trade-offs between window lateness, state size and correctness had no established solution for mobile offline play patterns."),
  ("Whether latency targets hold during 5x live-event peaks.", "Back-pressure behaviour of the chosen stack at peak was unknown and could only be found by load testing."),
  ("Whether a single keying scheme supports both device-level and player-level sessions without hot partitions.", "Skewed key distributions caused by heavy players could not be predicted without real traffic.")],
 chronology=[
  ("April 2015", "Throughput and failure tests of three candidate stream processors", "Selected one; others lost 0.3-1.1% of events under node failure"),
  ("June 2015", "Idempotent sink with per-device sequence numbers", "Duplicates eliminated in failure tests; exactly-once at 200m events/day"),
  ("September 2015", "Session windows keyed by device and title", "Correct on ordered data; 6.2% of sessions mis-split on real traffic due to late events"),
  ("November 2015", "Allowed-lateness buffer of 30 minutes", "Mis-split down to 3.8%; state size grew 4x"),
  ("January 2016", "Load test at 5x peak during a Skyhunters event", "p95 latency 45 seconds at 1.1bn events/day; no data loss"),
  ("March 2016", "Reconciliation against batch jobs", "Revenue counts within 0.07% of batch; session counts within 1.9% because of late events")],
 outcome=[
  "Resolved: exactly-once streaming at 1.1bn events a day with 45-second p95 latency.",
  "Unresolved: 3.8% of sessions mis-split by events arriving hours late; a watermarking approach is the FY2017 hypothesis.",
  "Dashboards, analyst tooling and routine data engineering are excluded from the R&D.",
  "Design and failure-test results documented in the Roost architecture record."],
 era_notes=ERA),
"KFI-2016-003": dict(
 field="Computer science: data compression - differential update of compressed game content over constrained mobile networks",
 dates="Started April 2015; FY2016 is year 1 of two (completes FY2017).",
 people=["Ines Carvalho-Reid, Head of Live Ops Technology, MEng Computer Systems Engineering (competent professional)"],
 baseline=[
  "Live events in Skyhunters ship new content bundles weekly; about 40% of players in growth markets are on 2G or 3G connections.",
  "Generic binary diff tools (bsdiff-style) produced patches of 38-60% of bundle size on Kestrelfall's bundles because they are already compressed.",
  "Platform app stores offered whole-app delta updates, not in-game content updates.",
  "Failed downloads on unstable connections restarted from zero; 14% of event downloads failed at least once.",
  "Published delta-compression research addressed uncompressed files or required both versions on the client in uncompressed form, exceeding device storage limits."],
 advance=[
  "Content patches below 5% of bundle size for typical weekly live-event changes.",
  "Resumable, verifiable transfer that survives connection drops without restarting.",
  "Deterministic reconstruction on the device of byte-identical bundles from a patch and the previous bundle, within 300MB of free storage.",
  "Patching that works within compressed formats, which generic tools could not."],
 uncertainties=[
  ("Whether asset-level diffing before compression can be reconciled with deterministic recompression on many device CPUs.", "Compression output can vary between library versions and CPU architectures; byte-identical reconstruction had to be proven by experiment."),
  ("Whether patch size can reach 5% when changes touch compressed texture data.", "The scattering effect of small changes in block-compressed textures was not characterised."),
  ("Whether reconstruction fits device storage and time limits on low-end phones.", "Memory and I/O behaviour of in-place reconstruction on low-end devices could not be predicted analytically.")],
 chronology=[
  ("April 2015", "Measured generic diff tools on 30 historical live-event bundles", "Patches 38-60% of bundle size"),
  ("June 2015", "Asset-level diff before compression with canonical recompression", "Average 14%; recompression non-deterministic on 2 of 9 CPU types"),
  ("August 2015", "Pinned compression implementation with deterministic settings", "Byte-identical reconstruction on all 9 CPU types"),
  ("October 2015", "Chunked resumable transfer with hash verification", "Failed downloads fell from 14% to 2.5%"),
  ("January 2016", "Field trial in one market (120,000 players)", "Average patch 9% of bundle; texture-heavy updates up to 22%"),
  ("March 2016", "Analysis of residual patch size", "Compressed texture blocks identified as 70% of remaining patch bytes")],
 outcome=[
  "Partially resolved: 9% average patch size and resumable transfer; byte-identical reconstruction proven.",
  "Open for FY2017: diffing inside compressed texture blocks to reach the 5% target.",
  "Content authoring, event design and live deployment operations are excluded.",
  "Results recorded in Eyrie design documents."],
 era_notes=ERA),
"KFI-2016-002": dict(
 field="Computer science: storage and I/O systems - predictive asset streaming for real-time open-world rendering",
 dates="Started June 2015; FY2016 is year 1 (continues FY2017 and FY2018).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)",
         "Dr Elspeth Corrigan, Chief Technology Officer (competent professional)"],
 baseline=[
  "Industry-standard streaming in open-world games uses distance-based mip and LOD requests; at vehicle speeds requests are issued too late and textures visibly 'pop in'.",
  "Talon's measured baseline was 46 visible pop-in events per 10 minutes of vehicle traversal with 70% of a full asset load resident in memory.",
  "Current-generation consoles stream from hard disks with 80-120ms seek times, so a late request cannot be recovered within a frame.",
  "Published talks on open-world streaming focused on request prioritisation and disc layout, not on predicting where the player will be.",
  "Reducing resident memory below 70% in Talon raised pop-in sharply, limiting world density."],
 advance=[
  "Predictive streaming that issues requests based on anticipated player movement, so assets arrive before they are visible.",
  "Target: resident memory at or below 60% of a full load with no visible pop-in (fewer than 3 events per 10 minutes).",
  "An objective pop-in measurement method usable for automated testing.",
  "This would go beyond the publicly documented state of practice, which streams reactively."],
 uncertainties=[
  ("Whether simple kinematic look-ahead predicts required assets early enough at vehicle speeds.", "Player movement in games is not purely kinematic; how far ahead it could be predicted was unknown."),
  ("Whether predictive requests can be scheduled without starving urgent requests on hard-disk storage.", "Interactions between request ordering and seek behaviour on console hard disks were not documented."),
  ("How to measure visible pop-in objectively.", "No established metric existed; perceptual visibility of pop-in had to be calibrated against observers.")],
 chronology=[
  ("June 2015", "Built automated traversal paths and a pop-in detector comparing streamed frames with fully loaded reference frames", "Detector agreed with human observers on 91% of events"),
  ("August 2015", "Baseline measurement on two test worlds", "46 pop-ins per 10 minutes at 70% residency"),
  ("October 2015", "Velocity-based look-ahead of 0.5 seconds", "31 pop-ins per 10 minutes"),
  ("December 2015", "Extended look-ahead to 1.0 seconds with priority tiers", "23 pop-ins per 10 minutes at 70% residency"),
  ("February 2016", "Attempted residency reduction to 60%", "Pop-in rose to 52 per 10 minutes; heuristic fails at lower residency"),
  ("March 2016", "Analysis of failure cases and data collection for a learned predictor", "Turns and route changes caused 78% of residual events")],
 outcome=[
  "Partial: pop-in halved to 23 events per 10 minutes at 70% residency.",
  "Unresolved: residency cannot fall below 70%; heuristics cannot anticipate turns. A learned trajectory predictor is the FY2017 hypothesis.",
  "Level streaming setup by world designers and routine engine maintenance are excluded.",
  "Measurement harness and results documented in Talon design notes."],
 era_notes=ERA),
"KFI-2016-004": dict(
 field="Computer science: statistical machine learning - contextual bandit algorithms with delayed and censored rewards",
 dates="Started May 2015; FY2016 is year 1 of two (completes FY2017).",
 people=["Ines Carvalho-Reid, Head of Live Ops Technology (competent professional)", "Rajiv Menon, Head of Data Platform (competent professional)"],
 baseline=[
  "Live-ops configuration was tuned by fixed-split A/B tests run for 3-4 weeks, wasting traffic on inferior variants.",
  "Published contextual bandit algorithms (e.g. Thompson sampling, LinUCB) assume rewards observed immediately after an action.",
  "Kestrelfall's key metric, 7-day retention, arrives a week after allocation and is censored for players who joined less than 7 days earlier.",
  "Naive bandits using proxy rewards (session length) optimised the proxy and reduced retention in two 2014 trials.",
  "Off-the-shelf experimentation platforms of 2015 offered A/B testing only."],
 advance=[
  "A bandit that handles 7-day delayed and censored rewards with unbiased estimates.",
  "Target: converge to the best variant in under half the time of a fixed split, with no loss of D7 retention against the best fixed variant.",
  "A reward imputation method from early-session signals with quantified bias.",
  "This extends published bandit methods to delayed, censored rewards at game scale."],
 uncertainties=[
  ("Whether early-session signals can impute D7 retention accurately enough to guide allocation.", "The predictive value of early signals for retention under different event configurations was unknown."),
  ("Whether imputation bias causes the bandit to converge on the wrong variant.", "Feedback between allocation and imputation could not be analysed in closed form."),
  ("How censoring of recent players affects estimates during short events.", "Survival-analysis corrections had not been combined with bandit allocation in published work.")],
 chronology=[
  ("May 2015", "Retrospective analysis of 40 historical A/B tests", "Fixed splits spent 46% of traffic on inferior variants"),
  ("July 2015", "Survival model of D7 retention from day-1 features", "Concordance 0.78"),
  ("September 2015", "Simulation of bandit with imputed rewards on historical data", "Correct winner in 9 of 10 replays; one convergence failure due to bias"),
  ("November 2015", "Bias correction by blending imputed and observed rewards as they mature", "Correct winner in 10 of 10 replays"),
  ("January-March 2016", "Six live tests in Skyhunters and Rookery Kingdoms", "D7 retention +2.1 points vs fixed splits; convergence 48% faster"),
  ("March 2016", "Analysis of concurrent experiments", "Interference between experiments on shared social features biased two tests")],
 outcome=[
  "Resolved: delayed-reward bandit with imputation, +2.1 points D7 retention and 48% faster convergence.",
  "Open for FY2017: interference between concurrent experiments.",
  "Choice of which event designs to test, and business interpretation, are excluded.",
  "Method documented for live-ops engineering."],
 era_notes=ERA),
"KFI-2016-005": dict(
 field="Computer science: distributed systems - state reconciliation for intermittently connected mobile clients",
 dates="Started April 2015; FY2016 is year 1 of two (completes FY2017).",
 people=["Ines Carvalho-Reid, Head of Live Ops Technology (competent professional)"],
 baseline=[
  "Skyhunters PvP lets players attack the defences of others who may be offline; battles were arbitrated by the server turn by turn.",
  "Server arbitration failed when clients lost connection mid-battle: 6% of battles ended disputed or abandoned.",
  "Fully server-side simulation was too costly at 30m battles a day.",
  "Published optimistic-replication approaches targeted documents and databases, not game simulations with fairness requirements.",
  "Client-side simulation alone is open to manipulation by modified clients."],
 advance=[
  "A protocol where clients simulate battles locally and the server reconciles afterwards, with disputed outcomes under 0.5%.",
  "Detection of manipulated results without full server re-simulation of every battle.",
  "Server cost below 10% of full server-side simulation."],
 uncertainties=[
  ("Whether reconciliation rules can resolve conflicting outcomes in ways players perceive as fair.", "Perceived fairness depends on player behaviour and could only be assessed in live trials."),
  ("Whether sampled server re-simulation detects manipulation reliably.", "Detection rates against unknown cheating strategies could not be deduced in advance."),
  ("Whether client simulations remain consistent across devices for verification.", "Cross-device numerical consistency of the battle simulation was untested.")],
 chronology=[
  ("April 2015", "Analysis of disputed battles", "6% disputed or abandoned"),
  ("July 2015", "Local simulation with signed action logs", "Server cost 7% of full simulation"),
  ("October 2015", "Reconciliation rules for concurrent attacks on the same base", "Conflicts resolved deterministically in tests"),
  ("December 2015", "Sampled re-simulation at 5%", "Detected 88% of injected manipulations"),
  ("February 2016", "Test-market launch", "0.8% of battles had conflicts resolved unfairly"),
  ("March 2016", "Divergence investigation", "Cross-device simulation divergence found in 0.3% of replays")],
 outcome=[
  "Partially resolved: disputes down from 6% to 0.8%; server cost 7% of full simulation.",
  "Open for FY2017: deterministic replay verification to detect divergence.",
  "Game balance and matchmaking design are excluded."],
 era_notes=ERA),
"KFI-2016-008": dict(
 field="Computer science: compilers - fault-avoiding shader compilation across heterogeneous mobile GPU drivers",
 dates="Started April 2015; FY2016 is year 1 of two (completes FY2017).",
 people=["Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "Talon generated about 40,000 shader variants per title from feature permutations.",
  "Android GPU drivers contain undocumented compiler faults; Kestrelfall's crash telemetry showed shader-related crashes or miscompilation on 2.3% of device models.",
  "Vendors' published guidance covered performance, not fault avoidance.",
  "Variant count drove build time (6 hours) and download size.",
  "Existing cross-compilers translated shaders between languages but had no notion of per-driver faults."],
 advance=[
  "A compiler that rewrites shaders to avoid known driver faults while preserving output.",
  "Target: variant count under 8,000 and shader-related failures on fewer than 0.5% of device models.",
  "A catalogue of driver faults reusable across titles."],
 uncertainties=[
  ("Which shader constructs trigger faults on which drivers.", "Faults were undocumented and had to be found by experiment."),
  ("Whether fault-avoiding transformations preserve correctness and performance.", "Transformations interact with driver optimisers unpredictably."),
  ("Whether variants can be merged with dynamic branching without performance loss on mobile.", "Branch cost on mobile shader cores varied by family and was not documented.")],
 chronology=[
  ("April 2015", "Crash telemetry analysis across 2,100 device models", "2.3% with shader faults"),
  ("July 2015", "Fault reproduction on device rig", "37 distinct fault signatures identified"),
  ("October 2015", "Transformation passes for 30 signatures", "Faults eliminated for 30; 7 unresolved"),
  ("December 2015", "Variant merging with uniform branching", "40,000 to 6,000 variants; 3% GPU time cost on family C"),
  ("March 2016", "Field rollout", "Shader faults on 0.4% of device models")],
 outcome=[
  "Resolved: variants cut to 6,000 and faults to 0.4% of device models.",
  "Open for FY2017: automatic detection of new driver-fault signatures from telemetry.",
  "Routine shader authoring by technical artists is excluded."],
 era_notes=ERA),
"KFI-2016-009": dict(
 field="Computer science: image compression - install-time transcoding between GPU block-compressed texture formats",
 dates="April 2015 to March 2016 (single-year project, complete).",
 people=["Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "Android devices support different compressed texture formats by GPU family; titles shipped up to three copies of textures or fell back to uncompressed data.",
  "Shipping multiple formats increased Skyhunters downloads by about 40%.",
  "Published transcoding between block formats produced quality losses of 2-3dB PSNR.",
  "Encoding high-quality block formats took minutes per texture on desktop CPUs, too slow for phones.",
  "No public tool targeted install-time transcoding on low-end mobile CPUs."],
 advance=[
  "A single intermediate texture representation transcoded on the device at install into any of three block formats.",
  "Target: quality within 1dB PSNR across formats and transcode under 60 seconds for a title on a low-end phone.",
  "Download reduction of at least 30%."],
 uncertainties=[
  ("Whether an intermediate representation can preserve quality for all three formats.", "Formats have different block structures and colour endpoints; joint optimisation was unexplored."),
  ("Whether transcoding can be fast enough on low-end CPUs.", "Achievable speed depended on algorithmic shortcuts whose quality impact was unknown."),
  ("Whether transcoded textures behave correctly with existing mipmap and filtering paths.", "Edge cases in block boundaries could only be found by testing.")],
 chronology=[
  ("April 2015", "Quality survey of existing transcoders", "2.4dB average loss"),
  ("July 2015", "Intermediate format with format-aware endpoint hints", "Loss reduced to 1.1dB"),
  ("October 2015", "Fast endpoint search for mobile CPUs", "Transcode 95s per title on low-end phone"),
  ("December 2015", "Table-driven lookup encoder", "Transcode 38s; loss 0.8dB"),
  ("March 2016", "Field release in Rookery Kingdoms", "Download size -38%")],
 outcome=[
  "Resolved: 0.8dB quality difference, 38-second transcode and 38% smaller downloads.",
  "Project complete; rollout to other titles is routine and excluded.",
  "Knowledge recorded in Talon documentation."],
 era_notes=ERA),
"KFI-2016-016": dict(
 field="Computer science: embedded systems - predictive thermal management for real-time rendering on mobile SoCs",
 dates="Started June 2015; FY2016 is year 1 of two (completes FY2017).",
 people=["Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "Mobile SoCs throttle clock speeds as temperature rises; in Kestrelfall titles frame rates fell from 30fps to 21-24fps after about 25 minutes.",
  "Operating systems exposed temperature sensors inconsistently and gave no warning of throttling.",
  "Existing engine approaches reduced quality only after frame rate had already dropped, causing visible oscillation.",
  "Thermal behaviour varies by enclosure and ambient temperature, and vendors do not publish thermal models.",
  "Published thermal-management research targeted operating-system governors, not application-level rendering control."],
 advance=[
  "A predictor that anticipates throttling at least 60 seconds ahead from sensor and workload data.",
  "Target: stable 30fps across 40-minute sessions on at least 70% of tested device models.",
  "Pre-emptive quality scaling with no visible oscillation."],
 uncertainties=[
  ("Whether throttling can be predicted from the limited sensors exposed to applications.", "Sensor availability and meaning differ across devices; predictive value was unknown."),
  ("Whether a model generalises across devices with different enclosures.", "Thermal dynamics depend on physical design that could not be measured directly."),
  ("Whether pre-emptive scaling avoids feedback oscillation.", "Coupling between rendering load and temperature could only be characterised experimentally.")],
 chronology=[
  ("June 2015", "Thermal logging on 25 devices over 60-minute sessions", "Throttling onset 18-31 minutes"),
  ("August 2015", "Regression model from sensor trends and GPU load", "Onset predicted 70s ahead on 60% of devices"),
  ("November 2015", "Pre-emptive resolution and effects scaling", "Oscillation on 5 devices"),
  ("January 2016", "Hysteresis controller", "Oscillation removed"),
  ("March 2016", "Evaluation on 40 device models", "Stable 30fps for 40 minutes on 70%")],
 outcome=[
  "Partially resolved: 70% of device models hold 30fps for 40 minutes.",
  "Open for FY2017: per-device-family models to cover the remaining 30%.",
  "Per-title quality presets set by artists are excluded."],
 era_notes=ERA),
}

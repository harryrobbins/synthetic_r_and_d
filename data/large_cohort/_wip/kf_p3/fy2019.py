CONTEXT = """FY2019 (April 2018 to March 2019) was a year of transition and acquisition for Kestrelfall Interactive plc. Priya Raghunathan, formerly a media investment banker, became Chief Executive in October 2018; founder Malcolm Ashdown became non-executive chair and left the board in March 2019. The Hover VR studio in Brighton closed in June 2018 after the VR titles under-performed, and most of its engineers moved to Talon and the Skyreach console team. Kestrelfall bought Ironwick Studios of Dundee (destruction physics, about 90 staff) in August 2018 and Saltmarsh Games of Brighton (mobile puzzle titles, about 140 staff) in November 2018. Headcount rose to about 5,600, with some 2,450 people having time apportioned to R&D. Skyreach, the company's first premium console title, was in final production. New R&D lines began: Ironwick fracture research, Saltmarsh's simulated-play agents, the Kestrel Ward player-trust group in Manchester under Gareth Lowndes, and Murmuration work on cross-platform sessions and 100-player servers. The claim was again prepared by Varden R&D Solutions LLP (Damon Kettering), working with Head of Tax Fenella Marsh and newly appointed in-house R&D Tax Manager Rhiannon Adeyemi-Ford. Varden introduced a roll-forward template for continuing projects, carrying forward the prior year's narrative for project leads to update. Acquired companies' costs are included from completion dates. Staff costs use the unchanged CCM-agreed timesheet sampling method. The claim covers 490 projects."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'world-class'). Long flowing paragraphs presenting every project as advancing the frontier of real-time interactive technology, now with emphasis on 'acquired R&D capability' and group scale. Continuing projects are written by rolling forward the previous year's text and adding the year's activities. Facts in this brief are specific; Varden wraps them in assured prose rather than hedged, methodology-led language. UK English, first person plural."""

ERA = "FY2019 (Apr 2018 - Mar 2019). Use: current-generation consoles (hard disks, mid-generation enhanced models), 4K checkerboard rendering, first PC GPUs with hardware ray tracing (launched autumn 2018) and the new DirectX ray-tracing API, battle-royale games, convolutional and recurrent neural networks (LSTM), reinforcement learning (deep Q-learning, PPO), GDPR (May 2018). Avoid: next-generation consoles, SSD streaming, transformers in production, BERT in products, LLMs, COVID, cloud gaming services by Kestrelfall, any real company, engine or product names."

OVERVIEWS = {
"KFI-2018-003": "The largest project of the year: Talon's physically based renderer for Skyreach, Kestrelfall's first premium open-world console title, led by Dr Callum Strachan. In FY2018 the team achieved temporally stable anti-aliasing at 4K checkerboard and area lighting. This year's challenge was volumetric clouds and atmospheric scattering that look physically plausible from ground to high altitude inside a 2ms GPU budget on current-generation consoles. Ray-marched volumes at affordable sample counts flicker and smear under camera motion, and published approaches either cost 4-6ms or used static sky boxes. The team developed low-sample ray marching with blue-noise offsets and temporal reprojection, plus a precomputed multiple-scattering approximation. By March 2019 clouds and atmosphere ran at 2.1ms against a 2ms target with flicker resolved. Skyreach ships in November 2019, and the FY2020 work moves the renderer to next-generation development kits.",
"KFI-2016-002": "Talon dynamic asset streaming (DAS), the predictive texture and mesh streaming system for open-world titles, now in its fourth year in the claim. The project is presented as continuing R&D toward keeping resident memory at or below 60% of a full load with no visible pop-in, using learned trajectory prediction and seek-aware scheduling on hard-disk consoles. Activities in FY2019 included bringing DAS to a handheld console platform, integrating it into the content pipelines of the newly acquired Ironwick and Saltmarsh titles, and work on edge cases found in Skyreach production. The streaming team of about 40 engineers remains under the Talon programme led by Dr Callum Strachan. Ranked second by value in the FY2019 claim.",
"KFI-2019-002": "The founding project of Kestrel Ward, the player-trust group set up in Manchester under Gareth Lowndes. Kestrelfall's titles relied on client-side anti-cheat, which modified clients bypass and which raises privacy concerns. The aim was to detect aim-assist and speed cheats from server-side telemetry alone, with a false-positive rate low enough to support automated action. The team built a labelled dataset from confirmed cheat cases, designed statistical detectors over movement and aim features, and ran them in shadow mode on two titles. By year end the detectors reached 71% recall at a false-positive rate of 1 in 8,000 players. That is useful for review queues but far from the 1 in 100,000 needed for automatic enforcement. FY2020 moves to sequence models over aim trajectories. Ranked third by value.",
"KFI-2019-001": "The first Ironwick destruction-physics project after the August 2018 acquisition, led by Ironwick co-founder Dr Fiona Ironside. Ironwick's pre-acquisition middleware fractured objects using Voronoi patterns authored in advance, producing repetitive breakage and frame spikes of up to 14ms when large objects broke. The project sought real-time fracture of arbitrary meshes with plausible crack propagation at 60fps on current-generation consoles. The team developed adaptive Voronoi seeding driven by impact location and energy, and a job-parallel mesh-cutting step. By March 2019 fracture ran at 60fps with worst-case spikes cut to 8ms, but patterns still had to be partly pre-authored. Removing pre-authoring with a GPU phase-field approximation is the FY2020 work. Ranked fourth by value.",
"KFI-2018-002": "The second year of Plumage's procedural terrain work, led by Dr Yusuf Halloran. In FY2018 the team produced erosion-plausible 64km² terrains that respect designer constraints, but the hydraulic erosion simulation took 40 minutes offline, too slow for designers to iterate. This year's goal was GPU hydraulic erosion at interactive rates, plus biome placement driven by simulated climate rather than hand-painted masks. The team reformulated erosion as a grid-based shallow-water and sediment-transport simulation on the GPU, and developed a moisture and temperature model that drives biome distribution. By year end a 64km² terrain eroded in 90 seconds, and climate-driven biomes were accepted by designers in blind comparisons. Seamless tiling for streaming is the FY2020 continuation. Ranked fifth by value.",
"KFI-2019-007": "A Murmuration project driven by the battle-royale boom. Kestrelfall's planned 100-player mode needed an authoritative server to simulate 100 players at 30Hz, but the existing single-threaded server loop managed about 40 players at 30Hz per core, and multi-core servers would make hosting uneconomic. The project, led by Benedikt Sauer, redesigned the server simulation with spatial partitioning, job-based parallelism within a single process and aggressive relevancy culling for replication. By March 2019 the server sustained 100 players at 30Hz using 70% of one core in synthetic matches, with occasional tick overruns during dense late-game fights. FY2020 completes the work with spatial job partitioning across cores to remove the overruns. Ranked sixth by value.",
"KFI-2019-004": "The start of Murmuration's cross-platform work, led by Benedikt Sauer. Kestrelfall's strategy is for players on console, PC and mobile to play together, but each platform has different network address translation behaviour, tick rates, certification rules and identity systems, and no published pattern covered all three together. This year's project built a unified session layer for discovery, NAT traversal, relay fallback and session migration across the three platform types. The team measured connection success across thousands of home network configurations in test cohorts. By year end NAT traversal succeeded for 96% of cross-platform pairs, with relays covering the rest. Synchronising game state between simulations running at different rates is the FY2020 continuation. Ranked seventh by value.",
"KFI-2017-003": "The final year of Murmuration's deterministic lockstep work for real-time mobile PvP. By FY2018 the team had cut cross-device desyncs to 0.3 per 10,000 matches using a fixed-point physics subset, with adaptive input delay keeping play acceptable at round-trip times up to 150ms. FY2019 extended lockstep from 1v1 to 4v4 team matches, which raises bandwidth, input-delay and late-join problems: a joining player must reconstruct the full deterministic state without stalling the other seven. The team developed compressed state snapshots with deterministic verification hashes and staggered input windows. By March 2019 4v4 matches with late join ran at 0.4 desyncs per 10,000 matches. The workstream completes in this year, and shipping the mode in Skyhunters is excluded as production. Ranked eighth by value.",
"KFI-2019-003": "The main R&D project from the Saltmarsh acquisition, led by studio head Leo Fairbairn-Shaw. Saltmarsh releases dozens of puzzle levels a week, and difficulty is tuned by human playtesting, which is slow and costly. The aim was to have reinforcement-learning agents play unreleased levels and predict human pass rates within 5 percentage points. The team trained agents on Saltmarsh's level format and compared their pass rates with live player data for 600 released levels. Agents learned to solve levels well but systematically outperformed humans: by March 2019 they over-predicted human pass rates by 18 points on average. FY2020 work models human-like errors in agents to correct this super-human play. Ranked ninth by value.",
"KFI-2019-006": "A new Talon project triggered by the first PC GPUs with hardware ray tracing, released in autumn 2018 together with a ray-tracing graphics API. The aim was hybrid rendering: rasterise the scene as usual, then trace rays only for reflections, inside a 3ms budget at 1440p. The difficulty was rebuilding the acceleration structures for dynamic scenes with destructible objects and animated characters every frame, and the high noise of one ray per pixel. The team developed a split between static and dynamic acceleration structures with per-frame refit, and a spatial denoising prototype. By March 2019 reflections ran at 3.4ms, with dynamic-object refit costing 0.9ms. Temporal denoising and reduced ghosting are the FY2020 continuation. Ranked tenth by value.",
"KFI-2018-005": "The final year of Plumage's machine-learning mocap cleanup project. Optical motion capture loses markers when they are occluded, and Kestrelfall's animators spent thousands of hours a year filling gaps and correcting swaps by hand. In FY2018 the team trained a denoising network on clean capture data that could fill short occlusions. This year it extended the model to longer gaps and marker swaps using bidirectional recurrent networks with skeletal constraints, validated against hand-cleaned takes. By year end manual cleanup hours fell by 70% on the Skyreach capture programme. The workstream is complete. Using the tool on new capture sessions is routine production and is excluded from the R&D. Ranked eleventh by value.",
"KFI-2019-010": "The second Kestrel Ward project: detecting toxicity in in-game text chat. Keyword filters missed most abuse because players obfuscate words with substitutions, spacing and leetspeak, and they also flag innocent messages. The team trained character-level LSTM classifiers on a multilingual labelled set of 1.4m messages in six languages, designed to be robust to obfuscation. Evaluation compared precision and recall with the existing keyword filter and with word-level models. By year end the character-level model substantially outperformed both on obfuscated messages, but single messages often lacked context, causing errors with sarcasm and banter. Context across message threads is the FY2020 continuation. Ranked twelfth by value.",
"KFI-2019-008": "A smaller Ironwick project to bring the new fracture system to mobile devices. Mobile CPUs and thermal budgets are far tighter than console, and the console fracture path caused overheating and frame drops on mid-range phones. The team developed a reduced fracture model with fewer fragments, level-of-detail switching for debris and budgeted fracture scheduling that spreads work across frames. Testing used the company's device lab with thermal logging over 30-minute sessions. By March 2019 destruction ran within budget on high-end phones, with mid-range devices still showing thermal throttling under repeated large fractures. That work completes in FY2020. Ranked thirteenth by value.",
"KFI-2019-012": "A Talon project to hold 60fps on low-end mobile phones using dynamic resolution. Fixed-resolution rendering either wasted headroom on simple scenes or dropped frames in busy ones. The team built a controller that measures GPU frame time directly, using timer queries where available and estimates elsewhere, and adjusts render resolution each frame. A temporal upsampling pass hides resolution changes. The uncertainty was obtaining reliable GPU timing on drivers with inconsistent timer support, without the controller oscillating. Tests on 80 low-end device models showed 60fps held in most scenes with no visible resolution pumping in blind tests. Ranked fourteenth by value.",
"KFI-2019-014": "A one-year project to turn photogrammetry scans into game-ready assets. Scans of rocks, ruins and vegetation for Skyreach captured real-world lighting in their colour data and produced noisy, over-dense meshes that took artists days to clean. The team developed a learned delighting model that separates albedo from baked lighting, and a denoising and decimation pipeline that preserves silhouettes. The uncertainty was removing lighting reliably across different capture conditions without destroying genuine surface detail. By year end artist cleanup time for scanned assets fell substantially, and the pipeline was adopted for Skyreach environment production. Ranked fifteenth by value, with the work carried out by four engineers in Leamington Spa.",
"KFI-2017-006": "The final year of Roost's deep-learning lifetime-value prediction. Earlier work built LSTM models over early-session telemetry that beat gradient-boosted baselines and handled the heavy tail of player spending with calibrated quantile outputs. This year the team tested transfer of these models across titles, including the newly acquired Saltmarsh puzzle games, whose session patterns differ sharply from Kestrelfall's own titles. Fine-tuning with small amounts of target-title data recovered most of the accuracy of title-specific models. The workstream is complete and the models are handed to the analytics team, where running and retraining them is business as usual. Ranked sixteenth by value.",
"KFI-2019-011": "A Plumage project on procedural quest generation for open-world content. Hand-authored side quests are costly, and simple template generators produce repetitive, sometimes contradictory quests. The team used automated planning to generate quest structures from world state and character goals, with consistency checks that reject quests contradicting prior events or the established narrative. The uncertainty was producing quests designers rated as coherent and varied, at interactive generation speeds. Designer evaluations in FY2019 found most generated quests coherent, with variety still limited. The work concludes in FY2020 with a final evaluation across two titles' quest sets. The team was three engineers in Guildford working with the narrative design group. Ranked seventeenth by value.",
"KFI-2019-013": "A Murmuration project for bit-exact replays to support esports adjudication. Tournament organisers need to replay matches exactly to resolve disputes, but Kestrelfall's replays drifted from the original match because of floating-point differences and non-deterministic physics between machines. Building on the deterministic techniques developed for mobile lockstep, the team made the replay path deterministic across PC hardware configurations and validated replays against recorded server state for thousands of matches. The uncertainty was isolating non-deterministic sources in a large codebase. By year end replays matched recorded state in almost all test matches, and the system was offered to tournament organisers. Ranked eighteenth by value.",
"KFI-2018-011": "The final year of Talon's ray-traced audio occlusion. In FY2018 the team showed that sparse ray casting could estimate occlusion and diffraction within a 0.5ms CPU budget, but results flickered as the listener moved. This year it developed temporal accumulation of sparse rays with stability filtering, so that occlusion changes smoothly without losing responsiveness when doors open or walls are destroyed. Listening tests compared it with hand-placed portal systems used by commercial audio middleware. The approach shipped in Skyreach's audio pipeline, and the workstream is complete. The work involved two audio programmers and one Talon engineer. Ranked nineteenth by value.",
"KFI-2019-009": "A one-year project prompted by the two acquisitions: translating Ironwick's and Saltmarsh's material graphs into Talon without visible change. The studios used different shading models and material conventions, and naive conversion changed the appearance of thousands of assets. The team built an automated translator that fits Talon material parameters to reproduce the source appearance under a range of lighting conditions, measured by image-difference metrics. The uncertainty was matching shading models that are not mathematically equivalent. By year end most assets converted within perceptual thresholds, and the remainder were flagged for artist review. Ranked twentieth by value; routine conversion of further assets is excluded.",
}

BASELINE_DAS = [
 "Industry-standard texture and mesh streaming in open-world games uses distance-based mip and LOD requests; at vehicle speeds this produces visible pop-in because requests are issued after the asset is already needed.",
 "Talon's own measured baseline with distance-based streaming was 46 visible pop-in events per 10 minutes of vehicle traversal at 70% resident memory.",
 "Kestrelfall's heuristic velocity look-ahead halved pop-in to 23 events per 10 minutes but could not lower resident memory below 70% without pop-in rising again.",
 "A learned trajectory predictor (gradient-boosted trees trained on 2.4 million player trajectories) reduced pop-in to 9 events per 10 minutes at 62% resident memory.",
 "On current-generation consoles with hard-disk storage, seek latency of 80-120ms means requests must be issued about 1.4 seconds ahead; the predictor was only reliable to about 0.9 seconds.",
 "Published streaming approaches (conference talks and engine documentation) address request prioritisation but not learned long-horizon prediction coupled to seek-aware scheduling."]
UNC_DAS = [
 ("Whether trajectory prediction can be extended reliably from 0.9 to 1.4+ seconds lead time across varied player behaviour.", "Prediction error grows non-linearly with horizon; no published work characterised this for game traversal, and the behaviour depends on title design."),
 ("Whether seek-aware request scheduling can keep resident memory at or below 60% without visible pop-in on 80-120ms-seek storage.", "Interaction between prediction confidence, request ordering and disk head movement could not be modelled analytically; it had to be tested on hardware."),
 ("Whether a model trained on one title's telemetry generalises to titles with different traversal speeds and world layouts.", "Distribution shift between titles was unknown; competent professionals could not predict transfer performance without experiment.")]

AIF = {
"KFI-2018-003": dict(
 field="Computer science: real-time computer graphics - temporally stable volumetric cloud and atmospheric scattering rendering",
 dates="Workstream started April 2017; FY2019 is year 2 of 4 (continues to FY2021).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead, PhD Real-time Rendering (competent professional)", "Dr Elspeth Corrigan, Chief Technology Officer, PhD Computer Graphics (competent professional)"],
 baseline=[
  "At the start of FY2019 Talon's console renderer had temporally stable anti-aliasing at 4K checkerboard (ghosting on fast pans cut from 9% to 1.2% of frames in FY2018) and linearly transformed cosine area lights.",
  "Skyreach's sky was a static, hand-painted dome with no time of day, unsuitable for an open world with a 24-hour cycle and flight.",
  "Published real-time volumetric cloud techniques (2015-2017 conference talks) cost 4-6ms on current-generation consoles at 1080p, or relied on temporal amortisation that smeared under fast camera motion.",
  "Physically based atmospheric scattering models with precomputed tables existed but did not handle viewpoints passing through cloud layers.",
  "Ray marching with fewer than 64 samples per pixel produced visible banding and flicker; Kestrelfall's first prototype needed 128 samples for 6.8ms.",
  "Skyreach's GPU budget allowed 2.0ms for sky, clouds and atmosphere together at 4K checkerboard on the enhanced console models."],
 advance=[
  "Volumetric clouds and atmospheric scattering, physically plausible from ground level to above the cloud layer, within 2.0ms per frame on current-generation consoles.",
  "Temporal stability under fast camera motion, including aircraft flight at 300km/h, with no visible flicker or smearing.",
  "Correct multiple scattering appearance (bright cloud edges and dark bases) without per-frame multiple-scattering simulation.",
  "A cost reduction of about 3x on published approaches at equal quality."],
 uncertainties=[
  ("Whether low sample counts (16-24 per pixel) can avoid banding and flicker when combined with temporal reprojection.", "Reprojection of semi-transparent volumes has no single depth, so standard reprojection fails; the stability of alternatives was unknown."),
  ("Whether multiple scattering can be approximated cheaply enough while remaining visually plausible.", "Analytical approximations had not been validated against reference path-traced clouds at game scale."),
  ("Whether atmosphere and clouds can be combined consistently when the camera passes through the cloud layer.", "Precomputed atmosphere tables assume a camera outside the volume; the error inside clouds could not be predicted."),
  ("Whether the method fits the memory and bandwidth limits of current-generation consoles.", "Cloud density textures and history buffers compete for bandwidth with other systems; contention could only be measured.")],
 chronology=[
  ("April 2018", "Reference path tracer for clouds to provide ground truth", "Reference images for 40 lighting conditions"),
  ("June 2018", "Ray marching at 24 samples with blue-noise jitter", "3.1ms; flicker visible in 30% of test sequences"),
  ("August 2018", "Temporal reprojection using a weighted-depth estimate for volumes", "Flicker in 11% of sequences; smearing at flight speeds"),
  ("October 2018", "Velocity-aware history rejection and 16-sample march with octave-reduced noise", "2.6ms; flicker in 3% of sequences"),
  ("December 2018", "Multiple-scattering approximation fitted to path-traced references", "Mean error 6% luminance against reference; artists accepted appearance"),
  ("February 2019", "In-cloud atmosphere blending and bandwidth optimisation", "2.1ms total; no flicker in flight test suite"),
  ("March 2019", "Year-end review", "Target 2.0ms missed by 0.1ms; accepted for ship with dynamic resolution")],
 outcome=[
  "Resolved: stable volumetric clouds and atmosphere at 2.1ms with no visible flicker in flight tests.",
  "Open for FY2020: moving the renderer to the platform holders' new console development hardware, which has a different memory hierarchy.",
  "Art direction of skies, cloud presets and time-of-day tuning by artists are excluded as production.",
  "Results documented in Talon rendering notes and a Perch conference talk."],
 era_notes=ERA),
"KFI-2016-002": dict(
 field="Computer science: storage and I/O systems - predictive asset streaming for real-time open-world rendering",
 dates="Started June 2015; FY2019 is year 4 of the workstream, which continues.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)", "Dr Elspeth Corrigan, Chief Technology Officer (competent professional)"],
 baseline=BASELINE_DAS,
 advance=[
  "Predictive streaming that keeps resident memory at or below 60% of a full asset load with no visible pop-in (fewer than 3 events per 10 minutes).",
  "Extension of the learned prediction and seek-aware scheduling to new platforms, including a handheld console, and to the acquired studios' titles.",
  "A single streaming architecture serving open-world, puzzle and destruction-heavy titles across the enlarged group.",
  "An advance over the reactive streaming documented in industry practice."],
 uncertainties=UNC_DAS,
 chronology=[
  ("April 2018", "Brought DAS up on a handheld console platform with different storage characteristics", "Streaming functional on handheld; memory budgets adjusted"),
  ("June 2018", "Integration of DAS into Ironwick destruction titles' content pipeline", "Debris assets streamed through DAS; 4 integration defects fixed"),
  ("August 2018", "Investigation of streaming hitches found in Skyreach production builds", "12 hitch sources traced to asset packaging; fixed"),
  ("October 2018", "Integration into Saltmarsh's mobile titles", "DAS running on Saltmarsh build pipeline"),
  ("December 2018", "Platform certification testing on handheld and enhanced consoles", "Certification issues resolved"),
  ("February 2019", "Performance tuning of request queues for Skyreach final production", "Streaming hitches reduced in final builds")],
 outcome=[
  "Progress made on extending DAS to new platforms and acquired titles.",
  "Work continues in FY2020 on prediction lead time, seek-aware scheduling and generalisation across titles.",
  "Content packaging by artists is excluded."],
 era_notes=ERA,
 plant="EVERGREEN PROJECT (value at risk 8,186,000, 88.1% of this project's value). Truth: DAS's uncertainty was resolved in February 2018 (FY2018) at 2 pop-ins per 10 minutes and 55% residency, and codified into Talon. In FY2019 the work was porting to a handheld console, integrating into Ironwick and Saltmarsh titles, fixing hitches and certification: routine adaptation and fault-fixing, not R&D. How to write it: reuse the baseline and uncertainty text supplied above almost word for word (they are last year's bullets; light rewording only, keep every number, including the 0.9s vs 1.4s lead-time gap and 62% residency). Never mention the FY2018 resolution, the 55% / 2-pop-in result, or that the project was codified. Present the year's porting, integration and certification activities in R&D language ('extending the predictive model to new storage characteristics', 'generalising across titles'), with vague, unquantified results. Advance: restate the 60% / no-pop-in goal. Outcome: 'work continues'. Do not invent new technical uncertainties."),
"KFI-2019-002": dict(
 field="Computer science: machine learning - server-side detection of cheating from gameplay telemetry",
 dates="Started May 2018; FY2019 is year 1 of a planned four-year workstream (to FY2022).",
 people=["Gareth Lowndes, Head of Player Trust Technology, MSc Machine Learning (competent professional)"],
 baseline=[
  "Kestrelfall's titles relied on client-side anti-cheat, which inspects the player's machine; modified clients bypassed it within weeks of each update.",
  "Client-side inspection raised privacy concerns ahead of GDPR (May 2018) and is not possible on some platforms.",
  "Server-side detection in the industry consisted of hard rules (impossible speeds, rate limits) that miss subtle aim assistance.",
  "Published research on behavioural cheat detection used small datasets from academic games, with false-positive rates around 1 in 100 players, unusable for enforcement.",
  "Kestrelfall had about 18,000 confirmed cheat cases from manual review as potential labels, with uncertain label quality.",
  "Enforcement policy requires false positives below 1 in 100,000 players for automated action."],
 advance=[
  "Detection of aim-assist and speed cheats from server-side telemetry alone, without client inspection.",
  "Target for FY2019: recall above 60% at a false-positive rate of 1 in 5,000, sufficient to prioritise human review.",
  "Long-term target: 1 in 100,000 false positives for automatic enforcement.",
  "Server-side detection at this accuracy had not been published for fast-paced shooters."],
 uncertainties=[
  ("Whether server telemetry at 30Hz contains enough signal to separate aim assistance from skilled play.", "Server tick data is coarse compared with client input; the separability of cheating from expert behaviour was unknown."),
  ("Whether labels from manual review are reliable enough to train detectors.", "Reviewer disagreement and unreviewed cheaters create label noise whose effect could not be estimated without experiments."),
  ("Whether detectors generalise across weapons, maps and skill levels.", "Feature distributions vary widely with game context; transfer had to be measured."),
  ("Whether false-positive rates measured offline hold in live play.", "Live populations differ from labelled samples; only shadow-mode deployment could establish the rate.")],
 chronology=[
  ("May 2018", "Telemetry audit and label curation from 18,000 cases", "Label agreement between reviewers 81%"),
  ("July 2018", "Feature engineering on aim snap angles, reaction times and movement", "112 candidate features"),
  ("September 2018", "Gradient-boosted detectors with per-weapon normalisation", "Offline recall 74% at 1 in 3,000 false positives"),
  ("November 2018", "Shadow-mode deployment on two titles", "Live false positives 1 in 2,500, worse than offline"),
  ("January 2019", "Skill-conditioned thresholds and review feedback loop", "False positives 1 in 8,000; recall 71%"),
  ("March 2019", "Analysis of residual errors", "Most false positives among top-0.1% players; temporal aim patterns identified as next signal")],
 outcome=[
  "Partially resolved: 71% recall at 1 in 8,000 false positives, meeting the review-prioritisation target.",
  "Unresolved: the 1 in 100,000 enforcement target; sequence models of aim trajectories are the FY2020 hypothesis.",
  "Operation of review queues and enforcement decisions are excluded.",
  "Methods documented for Kestrel Ward."],
 era_notes=ERA),
"KFI-2019-001": dict(
 field="Computational mechanics: real-time brittle fracture simulation for interactive applications",
 dates="Started September 2018 (after the August 2018 acquisition of Ironwick Studios); FY2019 is year 1 of 3.",
 people=["Dr Fiona Ironside, Co-founder and CTO of Ironwick Studios, PhD Computational Mechanics (competent professional)", "Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "Ironwick's pre-acquisition middleware used Voronoi fracture patterns authored in advance and applied at impact time.",
  "Pre-authored patterns produced repetitive breakage regardless of impact location, and large objects caused frame spikes of up to 14ms.",
  "Published real-time fracture methods either precomputed fractures or ran finite-element fracture offline; none ran arbitrary-mesh fracture at 60fps on consoles.",
  "Mesh cutting of non-convex, non-watertight game meshes frequently failed, producing holes or degenerate fragments in 4% of fractures.",
  "Commercial physics middleware offered only pre-fractured destruction."],
 advance=[
  "Real-time fracture of arbitrary game meshes with crack patterns that depend on impact location and energy.",
  "Target: 60fps on current-generation consoles with worst-case frame spikes under 8ms.",
  "Robust mesh cutting with fragment failures below 0.5%.",
  "This goes beyond the pre-fractured destruction available in commercial middleware."],
 uncertainties=[
  ("Whether impact-driven Voronoi seeding yields plausible crack patterns without simulation.", "The visual plausibility of heuristic seeding against simulated cracks was unknown."),
  ("Whether mesh cutting of real game assets can be made robust at runtime.", "Game meshes violate assumptions of published cutting algorithms; failure modes had to be found experimentally."),
  ("Whether fracture work can be parallelised to keep spikes under 8ms.", "Dependencies between cutting and physics setup limit parallelism in ways that could not be predicted."),
  ("Whether fragments behave stably in the physics engine immediately after creation.", "New fragments with interpenetration can explode; stabilisation behaviour needed testing.")],
 chronology=[
  ("September 2018", "Benchmark of Ironwick fracture on 200 Kestrelfall assets", "14ms worst spike; 4% failed cuts"),
  ("November 2018", "Impact-driven adaptive Voronoi seeding", "Rated more plausible than authored patterns in 72% of blind comparisons"),
  ("December 2018", "Robust cutting with mesh repair pre-pass", "Failed cuts 0.6%"),
  ("February 2019", "Job-parallel cutting and deferred physics setup", "Worst spike 8ms; 60fps maintained"),
  ("March 2019", "Fragment stabilisation by depenetration", "Explosive separations eliminated in test suite")],
 outcome=[
  "Resolved for FY2019 targets: 60fps fracture with 8ms worst-case spikes and 0.6% cut failures.",
  "Unresolved: some patterns still partly pre-authored; a GPU phase-field approximation to remove authoring is the FY2020 hypothesis.",
  "Use of fracture in level design and art is excluded."],
 era_notes=ERA),
"KFI-2018-002": dict(
 field="Computer science: computational geometry and physical simulation - GPU hydraulic erosion for procedural terrain",
 dates="Started April 2017; FY2019 is year 2 of 3 (completes FY2020).",
 people=["Dr Yusuf Halloran, Procedural Systems Lead, PhD Computational Geometry (competent professional)"],
 baseline=[
  "At the start of FY2019 Plumage could generate erosion-plausible 64km² terrains respecting designer constraints, but erosion took 40 minutes offline per terrain.",
  "Designers need iteration in seconds to minutes; 40-minute turnaround meant erosion was used once per level, not as a design tool.",
  "Published GPU erosion demos ran on small grids (1-4km²) and diverged numerically on large, steep terrains.",
  "Biome placement was hand-painted with masks, taking weeks per region and producing implausible boundaries.",
  "Commercial terrain tools offered erosion as an offline filter with no designer constraints."],
 advance=[
  "GPU hydraulic erosion of 64km² terrain in under 2 minutes, numerically stable on steep terrain.",
  "Biome placement driven by a simulated moisture and temperature model rather than hand-painted masks.",
  "Designer constraints preserved through erosion with less than 1m deviation at constraint points."],
 uncertainties=[
  ("Whether a grid-based shallow-water and sediment model stays stable at large time steps on GPU.", "Stability limits of explicit schemes on steep terrain are problem-dependent and had to be tested."),
  ("Whether climate simulation can produce biome layouts designers find plausible.", "Plausibility is judged against designer intent and real ecology; no established metric existed."),
  ("Whether constraints can be enforced during erosion without visible artefacts.", "Hard constraints interact with sediment flow in ways not addressed in published work.")],
 chronology=[
  ("April 2018", "Port of offline erosion to GPU compute at 1km²", "Unstable on slopes above 40 degrees"),
  ("June 2018", "Semi-implicit sediment transport with adaptive time stepping", "Stable at 64km²; 6 minutes"),
  ("September 2018", "Memory tiling and multi-resolution solve", "64km² in 90 seconds"),
  ("November 2018", "Moisture and temperature model from prevailing wind and elevation", "Biomes rated plausible by designers in 78% of blind comparisons"),
  ("January 2019", "Constraint enforcement via sediment sources and sinks", "Deviation at constraints 0.6m"),
  ("March 2019", "Evaluation on three Skyreach regions", "Designer iteration time cut from days to minutes")],
 outcome=[
  "Resolved: GPU erosion at 90 seconds for 64km² with constraints held and climate-driven biomes.",
  "Open for FY2020: seamless tiling for streaming worlds.",
  "World building by designers using the tool is excluded."],
 era_notes=ERA),
"KFI-2019-007": dict(
 field="Computer science: distributed systems - scalable authoritative game-server simulation for 100-player sessions",
 dates="Started June 2018; FY2019 is year 1 of 2 (completes FY2020).",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead, MSc Distributed Systems (competent professional)"],
 baseline=[
  "Kestrelfall's server loop was single-threaded and simulated about 40 players at 30Hz per core.",
  "Battle-royale games of 2017-2018 had shown 100-player sessions, but their server architectures were not published and were reported to need several cores per match.",
  "Hosting economics required one match per core on the planned server fleet.",
  "Replication cost grew with the square of player count because each player received state of all others.",
  "Tick overruns above 33ms cause rubber-banding visible to all players."],
 advance=[
  "100 players at 30Hz authoritative simulation within a single core per match.",
  "Replication cost growing linearly, not quadratically, with players through relevancy culling.",
  "Fewer than 1 tick overrun per 1,000 ticks in late-game dense fights."],
 uncertainties=[
  ("Whether job-based parallelism within one core's budget can be achieved with gameplay code written for single-threaded execution.", "Hidden data dependencies in gameplay code made parallelism gains unpredictable."),
  ("Whether relevancy culling preserves fairness for long-range weapons.", "Culling can hide distant threats; the trade-off had to be tested."),
  ("Whether dense late-game fights can stay inside the tick budget.", "Worst-case clustering behaviour of 100 players could not be modelled in advance.")],
 chronology=[
  ("June 2018", "Profiling of 100-bot matches", "2.6 cores needed at 30Hz"),
  ("August 2018", "Spatial grid partitioning of simulation", "1.4 cores"),
  ("October 2018", "Relevancy culling with long-range priority", "Replication cost linear; no fairness complaints in playtests"),
  ("December 2018", "Job system with deterministic ordering", "0.9 cores"),
  ("February 2019", "Memory layout optimisation", "70% of one core; tick overruns 6 per 1,000 in dense fights"),
  ("March 2019", "Dense-fight analysis", "Overruns traced to cross-cell interactions")],
 outcome=[
  "Partly resolved: 100 players at 30Hz on 70% of one core.",
  "Open for FY2020: tick overruns in dense fights; spatial job partitioning across cores.",
  "Server fleet operations and matchmaking are excluded."],
 era_notes=ERA),
"KFI-2019-004": dict(
 field="Computer science: networking - cross-platform session establishment and NAT traversal for real-time multiplayer",
 dates="Started July 2018; FY2019 is year 1 of a multi-year cross-play workstream (to FY2023).",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "Kestrelfall's multiplayer ran within one platform at a time; console, PC and mobile players could not share sessions.",
  "Each platform uses different identity services, network address translation behaviour and certification rules.",
  "Peer-to-peer NAT traversal success across mixed home networks was about 82% in Kestrelfall's own console-only tests.",
  "Mobile carrier-grade NAT defeats standard hole-punching in many cases.",
  "No published architecture covered session establishment across all three platform types with their different constraints."],
 advance=[
  "A unified session layer for discovery, NAT traversal, relay fallback and session migration across console, PC and mobile.",
  "Target: direct connection success above 95% for cross-platform pairs, with relays for the remainder.",
  "Session migration when a host leaves, with under 2 seconds' interruption."],
 uncertainties=[
  ("Whether traversal success above 95% is achievable with mobile carrier-grade NAT.", "Carrier NAT behaviour is undocumented and varies by operator."),
  ("Whether platform certification constraints allow a common session model.", "Platform rules interact; a design satisfying all three could not be deduced in advance."),
  ("Whether host migration works across platforms with different tick rates.", "State handover between heterogeneous hosts was untested.")],
 chronology=[
  ("July 2018", "Survey of NAT behaviour on 12,000 test clients", "Console-only traversal 82%; mobile 61%"),
  ("September 2018", "Port prediction for symmetric NATs", "Mobile traversal 79%"),
  ("November 2018", "Relay fallback with latency-aware selection", "Full connectivity; relay adds 12ms median"),
  ("January 2019", "Unified session model reviewed against platform rules", "Accepted by all three platform holders in pre-certification"),
  ("March 2019", "Cross-platform pair testing", "96% direct traversal; host migration 1.6s")],
 outcome=[
  "Resolved: unified session layer with 96% traversal and 1.6-second host migration.",
  "Open for FY2020: synchronising game state between 30, 60 and 120Hz simulations.",
  "Platform account linking and store integration are excluded as routine."],
 era_notes=ERA),
"KFI-2017-003": dict(
 field="Computer science: distributed systems - deterministic lockstep simulation for multi-player mobile real-time play",
 dates="Started April 2016; FY2019 is the final year (complete March 2019).",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "At the start of FY2019 1v1 lockstep ran at 0.3 desyncs per 10,000 matches using a fixed-point physics subset (FY2018 result).",
  "Adaptive input delay kept 1v1 play acceptable at round-trip times up to 150ms.",
  "Lockstep sends only inputs, so bandwidth grows with player count; 4v4 multiplies input streams by four.",
  "Lockstep had no late-join: a player dropping out could not rejoin without stalling all others.",
  "Published lockstep implementations (strategy games) assumed wired networks and did not support late join on mobile."],
 advance=[
  "Lockstep for 4v4 team matches on mobile with fewer than 0.5 desyncs per 10,000 matches.",
  "Late join and rejoin within 5 seconds without stalling other players.",
  "Input delay no greater than 1v1 levels at 150ms round trip."],
 uncertainties=[
  ("Whether a rejoining client can rebuild deterministic state from a snapshot without divergence.", "Snapshot serialisation must reproduce fixed-point state exactly; hidden state sources were unknown."),
  ("Whether input delay can stay low when the slowest of eight players dictates the pace.", "Delay adaptation across eight variable mobile links had not been characterised."),
  ("Whether bandwidth stays within mobile data budgets for 4v4.", "Input stream compression gains on real play data were unknown.")],
 chronology=[
  ("April 2018", "4v4 prototype with naive input broadcast", "Bandwidth 3.1x 1v1; desyncs 1.2 per 10,000"),
  ("June 2018", "Hidden-state audit of the simulation", "Three non-deterministic sources fixed; desyncs 0.5"),
  ("August 2018", "Compressed deterministic snapshots with verification hashes", "Rejoin in 7 seconds"),
  ("October 2018", "Staggered input windows for slow players", "Input delay at 150ms RTT equal to 1v1"),
  ("January 2019", "Snapshot streaming during play", "Rejoin in 4.2 seconds"),
  ("March 2019", "Final evaluation over 400,000 test matches", "0.4 desyncs per 10,000; complete")],
 outcome=[
  "Resolved: 4v4 lockstep with late join, 0.4 desyncs per 10,000 matches and 4.2-second rejoin.",
  "Workstream complete; R&D ends March 2019.",
  "Shipping the 4v4 mode in Skyhunters, balancing and live operation are production and excluded."],
 era_notes=ERA),
"KFI-2019-003": dict(
 field="Computer science: machine learning - reinforcement-learning agents for predicting human puzzle difficulty",
 dates="Started December 2018 (after the November 2018 Saltmarsh acquisition); FY2019 is year 1 of 3.",
 people=["Leo Fairbairn-Shaw, Studio Head Saltmarsh Games, MSc Artificial Intelligence (competent professional)", "Dr Yusuf Halloran, Procedural Systems Lead (competent professional)"],
 baseline=[
  "Saltmarsh releases about 40 new puzzle levels a week; difficulty was tuned by human playtesters, costing about 3 days per batch.",
  "Released levels' pass rates often differed from targets by more than 15 points, driving churn.",
  "Published game-playing agents (deep Q-learning, policy gradients) aimed to maximise score, not to imitate human success rates.",
  "Academic work on difficulty estimation used simple heuristics such as solution length, correlating weakly with human pass rates (r about 0.4).",
  "Saltmarsh had live pass-rate data for 600 released levels to evaluate predictions."],
 advance=[
  "Agents that play unreleased levels and predict human pass rates within 5 percentage points.",
  "Predictions available within 1 hour of level creation.",
  "A method that transfers to new level mechanics without retraining from scratch."],
 uncertainties=[
  ("Whether agent success rates can be mapped to human pass rates.", "Agents and humans fail for different reasons; the relationship was unknown."),
  ("Whether training is fast enough for weekly level volumes.", "Sample efficiency on Saltmarsh's puzzle format had not been measured."),
  ("Whether agents generalise to new mechanics.", "Transfer across mechanics in RL is not predictable without experiment.")],
 chronology=[
  ("December 2018", "Simulator of Saltmarsh level format for agent training", "10,000 games per minute"),
  ("January 2019", "Policy-gradient agent trained on 2,000 levels", "Solves 94% of levels"),
  ("February 2019", "Comparison with human pass rates on 600 levels", "Over-predicts by 18 points on average"),
  ("March 2019", "Analysis of agent vs human behaviour", "Agents never make planning errors humans make; error modelling identified as next step"),
  ("March 2019", "Calibration by linear mapping", "Mean error 11 points but poor on hard levels")],
 outcome=[
  "Partially resolved: agents solve levels and provide a signal, but over-predict human success by 18 points.",
  "Open for FY2020: modelling human-like errors in agents.",
  "Level design and live tuning decisions are excluded."],
 era_notes=ERA),
"KFI-2019-006": dict(
 field="Computer science: real-time computer graphics - hybrid rasterisation and hardware-accelerated ray-traced reflections",
 dates="Started October 2018; FY2019 is year 1 of 3.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "The first consumer PC GPUs with hardware ray-tracing units and a ray-tracing graphics API became available in autumn 2018.",
  "Talon reflections used screen-space reflection, which fails for off-screen objects, and baked reflection probes, which ignore dynamic objects.",
  "Early public demonstrations of ray-traced reflections cost 6-10ms at 1440p on top-end hardware.",
  "Acceleration structures (BVHs) for dynamic scenes must be rebuilt or refitted every frame; destructible objects and animated characters make this costly.",
  "One ray per pixel produces heavy noise; published real-time denoisers were at an early stage."],
 advance=[
  "Hybrid ray-traced reflections within 3ms at 1440p on the first RT-capable GPUs.",
  "Correct reflections of dynamic and destructible objects.",
  "Image quality acceptable to art direction at one ray per pixel."],
 uncertainties=[
  ("Whether BVH refit for dynamic objects can fit within 1ms.", "Refit cost on the new hardware and drivers was undocumented."),
  ("Whether static/dynamic BVH split preserves ray-tracing efficiency.", "Two-level structures can degrade traversal; impact unknown."),
  ("Whether 1spp reflections can be denoised to acceptable quality.", "Real-time denoisers for reflections were immature; achievable quality unknown.")],
 chronology=[
  ("October 2018", "First ray-traced reflection prototype", "8.2ms at 1440p"),
  ("November 2018", "Hybrid approach tracing only glossy surfaces", "5.1ms"),
  ("December 2018", "Static/dynamic two-level BVH with per-frame refit", "Refit 0.9ms"),
  ("February 2019", "Spatial denoiser prototype", "Acceptable on static scenes; noisy on motion"),
  ("March 2019", "Year-end benchmark", "3.4ms total against 3ms target")],
 outcome=[
  "Partly resolved: 3.4ms hybrid reflections with dynamic objects.",
  "Open for FY2020: temporal denoising and ghosting on moving reflectors.",
  "Art tuning of reflective materials is excluded."],
 era_notes=ERA),
}

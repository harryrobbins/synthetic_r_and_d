import runpy, os
_d = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else "/tmp/claude-1000/-var-web-r-and-d/c2054ea8-709a-42d7-928c-2e707f0dbd45/scratchpad/kf_p3", "fy2019.py"))
BASELINE_DAS, UNC_DAS = _d["BASELINE_DAS"], _d["UNC_DAS"]

CONTEXT = """FY2020 (April 2019 to March 2020) was a year of expansion for Kestrelfall Interactive plc under Chief Executive Priya Raghunathan. In July 2019 the group acquired Cinderbox Interactive of Leamington Spa, a 60-person team specialising in learned character animation; its co-founder Dr Bartosz Lewandowicz became Head of ML Animation. Skyreach, the first premium open-world console title, launched in November 2019 to strong sales, and the Talon team began moving its renderer to the platform holders' next-generation console development kits. Raghunathan launched Thermal, Kestrelfall's own cloud game streaming service, recruiting Dr Aisling Brennan from broadcast video coding to lead it. Mobile engagement spiked in February and March 2020, and the first UK lockdown began on 23 March 2020, giving a record final quarter. Headcount reached about 6,300, with some 2,800 staff having time apportioned to R&D. The claim was prepared by Varden R&D Solutions LLP (Damon Kettering) with Head of Tax Fenella Marsh and R&D Tax Manager Rhiannon Adeyemi-Ford. Varden restructured the project list from engineering epics into 190 programme work streams; the staff-cost method (quarterly timesheet sampling extrapolated by team, role percentages for studio engineers) is unchanged, and Marsh briefed the CCM, who treated the change as presentational. Continuing projects were again written by rolling forward the prior year's narrative for leads to update."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'world-class'). Long flowing paragraphs presenting each work stream as a major programme pushing the frontier of interactive technology, now emphasising group scale, acquisitions and next-generation readiness. Continuing work streams are written by rolling forward the previous year's text. Facts in this brief are specific; Varden wraps them in assured prose. UK English, first person plural."""

ERA = "FY2020 (Apr 2019 - Mar 2020). Use: next-generation console development kits (SSD storage, hardware ray tracing; consoles launch Nov 2020), first PC GPUs with hardware ray tracing, cloud game streaming (rival services launched 2019), hardware video encoders, convolutional and recurrent neural networks, reinforcement learning (PPO), early transformer research (BERT 2018) only as research context, Kubernetes. COVID/lockdown only for March 2020. Avoid: LLMs, ChatGPT, diffusion models, generative AI, metaverse, NFTs, any real company, engine or product names."

OVERVIEWS = {
"KFI-2020-001": "The largest project of the year and the founding work stream of Thermal, Kestrelfall's cloud game streaming service, led by Dr Aisling Brennan. Streaming a game means capturing each rendered frame on a datacentre GPU, encoding it and sending it to the player, and every millisecond adds to input latency. General-purpose low-latency encoders took about 15ms from capture to encoded output at 1080p60, and rival services reported total latency of about 100ms or more. The project set out to cut capture-to-encode latency below 8ms by encoding frames in horizontal slices as soon as each slice is rendered and by co-scheduling rendering and encoding on the same GPU. By March 2020 the pipeline reached 7.2ms at 1080p60, with slice-boundary artefacts under control. FY2021 work uses engine motion vectors and depth to cut bitrate. Ranked first by value.",
"KFI-2018-003": "The third year of Talon's physically based console renderer, first built for Skyreach. By FY2019 the team had delivered stable anti-aliasing, area lights and volumetric clouds and atmosphere at 2.1ms on current-generation consoles, and Skyreach shipped in November 2019. This year the work moved the renderer to the next-generation console development kits, which have fast SSD storage, hardware ray tracing, mesh shaders and a different cache and memory hierarchy. The uncertainty was how much of the carefully tuned volumetric and temporal pipeline would survive the new hardware, and how to restructure geometry processing for mesh shaders. By March 2020 volumetrics ran at 1.4ms on the dev kits and 60% of geometry used the mesh-shader path. Launch readiness for November 2020 is the FY2021 work. Ranked second by value; led by Dr Callum Strachan.",
"KFI-2019-001": "The second year of Ironwick's real-time fracture research, led by Dr Fiona Ironside. In FY2019 the team achieved impact-driven fracture at 60fps with worst-case spikes of 8ms, but crack patterns still depended partly on pre-authored Voronoi seeds, so artists had to prepare every destructible object. This year's aim was runtime fracture with no pre-authoring: crack paths computed from material properties and impact, using a simplified phase-field fracture approximation running on the GPU. Phase-field methods are established in computational mechanics but take minutes to hours per simulation, so the challenge was a game-rate approximation that still looks physically plausible. By March 2020 fracture events cost 3.5ms on the GPU with no authoring, rated more plausible than Voronoi in blind tests. Debris memory and lifecycle are the FY2021 work. Ranked third by value.",
"KFI-2016-002": "Talon dynamic asset streaming (DAS) continues in the claim for a fifth year as a Talon work stream. It is presented as R&D toward predictive streaming that keeps resident memory at or below 60% of a full load with no visible pop-in, using learned trajectory prediction and seek-aware scheduling on hard-disk consoles, and extending this across platforms and the acquired studios' titles. In FY2020 the streaming team supported Skyreach's launch and post-launch builds, integrated DAS into Ironwick and Saltmarsh content, and handled platform certification issues. The team of about 40 engineers sits within the Talon programme under Dr Callum Strachan. Ranked fourth by value.",
"KFI-2020-002": "The first Plumage project from the Cinderbox acquisition, led by Dr Bartosz Lewandowicz and Dr Ruth Ellery. Motion matching picks the best next pose for a character from a large database of captured motion each frame, giving fluid animation but needing about 1.2GB of pose data per character in Cinderbox's system, far too much for a game with dozens of characters on screen. The project replaced the database search with a compact neural network that learns the mapping from controls and current pose to the next pose, aiming at a tenfold memory reduction while keeping one-frame response. By March 2020 the learned model cut memory eightfold. On uneven terrain and with jittery input, however, foot-sliding rose to 6cm, which is clearly visible. Stability across terrain and input noise is the FY2021 work. Ranked fifth by value.",
"KFI-2019-004": "The second year of Murmuration's cross-play work under Benedikt Sauer. FY2019 delivered a unified session layer across console, PC and mobile, with 96% direct connection success. This year's problem was synchronising game state between platforms whose simulations run at different rates: 30Hz on mobile, 60Hz on console and up to 120Hz on PC. Standard state replication assumes a common tick rate, and naive resampling caused players on different platforms to see positions disagree by tens of centimetres, enough to decide hits. The team developed a common timeline with sub-tick interpolation and authoritative reconciliation keyed to simulation time rather than tick count. By March 2020 positional divergence between platforms was below 2cm in tests. Fairness between input devices is the FY2021 work. Ranked sixth by value.",
"KFI-2019-003": "The second year of Saltmarsh's simulated-play difficulty estimation, led by Leo Fairbairn-Shaw with Dr Yusuf Halloran. In FY2019 reinforcement-learning agents learned to solve 94% of puzzle levels but over-predicted human pass rates by 18 percentage points, because they never make the planning errors humans make. This year the team modelled human-like error: limiting agent look-ahead, adding noise calibrated against recorded human moves, and training a population of agents with different skill profiles to represent the player base. Predictions were tested against live pass rates for 900 released levels. By March 2020 mean prediction error fell from 18 to 7 points. That is useful for flagging outliers but short of the 5-point target, especially on the hardest levels. The FY2021 work brings it within target and into the level pipeline. Ranked seventh by value.",
"KFI-2019-006": "The second year of Talon's hybrid ray-traced reflections. FY2019's prototype on the first ray-tracing PC GPUs reached 3.4ms at 1440p against a 3ms target, with dynamic acceleration-structure refit costing 0.9ms, but one ray per pixel left heavy noise. This year the team developed a temporal denoiser for reflections that reprojects history along reflected rather than surface motion, which standard temporal filters get wrong, causing ghosting on moving reflectors. It also reduced ray cost by tracing glossy reflections at reduced resolution. By March 2020 reflections ran at 2.6ms with ghosting on moving reflectors cut by 70%. The FY2021 work adapts the technique to next-generation console ray-tracing hardware. Ranked eighth by value; led by Dr Callum Strachan.",
"KFI-2019-002": "The second year of Kestrel Ward's server-side anti-cheat, led by Gareth Lowndes. FY2019 statistical detectors reached 71% recall at a false-positive rate of 1 in 8,000 players, good enough to prioritise human review but far from the 1 in 100,000 needed for automatic enforcement. Most false positives were among elite players. This year the team modelled the temporal structure of aiming: sequence models over aim trajectories capture the characteristic acceleration profiles of software assistance, which differ from human flick-and-correct motions even at elite level. Data came from 30Hz server telemetry, with higher-rate samples during flagged engagements. By March 2020 the models reached 78% recall at 1 in 60,000 false positives in shadow mode. Robustness to cheats that deliberately humanise their motion is the FY2021 problem. Ranked ninth by value.",
"KFI-2018-002": "The final year of Plumage's procedural terrain and biome generation, led by Dr Yusuf Halloran. FY2019 delivered GPU hydraulic erosion of a 64km² terrain in 90 seconds with climate-driven biome placement. Open-world titles, however, stream terrain in tiles, and eroding tiles independently produced visible seams: rivers stopping at tile borders and height steps of several metres. This year's work developed erosion with overlapping halo regions and boundary flux exchange between tiles, so water and sediment flow across borders consistently while tiles can still be generated in parallel. By March 2020 seam height error was below 0.5m and river networks were continuous across tiles in all test worlds. The workstream is complete. Using the tools to build worlds is production work and is excluded. Ranked tenth by value.",
"KFI-2020-004": "A Thermal project on adaptive bitrate (ABR) control for interactive game streams. Video-on-demand ABR algorithms rely on seconds of buffered video to absorb bandwidth changes, but an interactive stream cannot buffer without adding latency. When bandwidth drops, the stream must adapt within a frame or two or the player sees stalls. The team developed a controller that adjusts encoder bitrate per frame from delay-gradient signals, together with frame-level skipping policies. By March 2020 stalls fell by 40% against a VoD-style controller in residential network trials. Predicting congestion before it causes delay, especially on home Wi-Fi, is the FY2021 continuation. Ranked eleventh by value.",
"KFI-2019-007": "The final year of Murmuration's 100-player server scaling. FY2019 achieved 100 players at 30Hz on 70% of one core, but dense late-game fights caused 6 tick overruns per 1,000 ticks, visible as rubber-banding. This year the team developed spatial job partitioning that adapts cell boundaries to player density in real time and resolves cross-cell interactions in a deterministic second pass. Testing used bot-driven matches designed to force extreme clustering. By year end overruns fell below 1 per 1,000 ticks. The work is complete, and running the battle-royale mode in production is excluded. Ranked twelfth by value; led by Benedikt Sauer.",
"KFI-2020-003": "A new Talon project prompted by the next-generation consoles, distinct from the earlier DAS work. The new machines pair fast SSDs with hardware decompression, offering raw read speeds around 5GB/s, an order of magnitude above previous hard disks. Talon's I/O stack, designed around slow seeks, became CPU-bound long before the hardware limit. The project redesigned request batching, decompression scheduling and memory placement to exploit the new storage. The uncertainty was where the bottleneck would move once storage was no longer limiting. By March 2020 throughput on dev kits reached 2.8GB/s sustained, with further gains planned for FY2021. Ranked thirteenth by value; led by Dr Callum Strachan.",
"KFI-2019-010": "The second year of Kestrel Ward's text-chat toxicity detection. FY2019's character-level LSTM classifiers beat keyword filters on obfuscated abuse, but judged each message in isolation, misreading sarcasm, banter between friends and abuse spread over several messages. This year the team built context-aware models that consider the preceding messages in a channel and the relationship between speakers, such as whether they are friends or in the same party. Evaluation used a newly labelled set of 400,000 message threads in six languages. Context reduced false positives on banter substantially while improving recall on multi-message harassment. The work completes in FY2021. Ranked fourteenth by value.",
"KFI-2020-005": "The second Cinderbox project: physically simulated characters controlled by reinforcement learning, for recoveries and hit reactions. Games typically blend canned animations into ragdoll physics, which looks lifeless. Published research had trained simulated characters to imitate motion capture, but needed many hours of training per motion and was not robust to the large, unpredictable impacts of combat games. The team trained controllers that keep balance under impacts and recover naturally, using curricula of increasing perturbation. By March 2020 controllers handled most scripted hits without falling. Robustness to arbitrary impacts and terrain is the FY2021 work. The project is led by Dr Ruth Ellery within the Cinderbox team. Ranked fifteenth by value.",
"KFI-2019-008": "The final year of bringing Ironwick's fracture to mobile. FY2019 work ran destruction within budget on high-end phones, but mid-range devices still throttled under repeated large fractures. This year the team developed thermal-aware fracture budgeting that reduces fragment counts and debris lifetime as the device heats up, reusing Talon's throttling predictor. It also precomputed fracture simplifications for mobile. Testing on 50 mid-range devices over 30-minute sessions showed stable frame rates with acceptable visual quality. The project is complete, and applying the budgets to further titles is routine. The work was done by a small Ironwick team in Dundee with support from Talon's mobile engineers, under Dr Fiona Ironside. Ranked sixteenth by value.",
"KFI-2020-008": "A Talon project on rendering dense foliage for open worlds. Skyreach's successor worlds needed millions of grass, shrub and tree instances, but CPU-driven culling and draw submission could not keep up. The team moved culling, level-of-detail selection and draw generation onto the GPU, with occlusion culling against a hierarchical depth buffer built from the previous frame. The uncertainty was keeping occlusion culling conservative enough to avoid popping while still rejecting most hidden instances. By year end foliage density increased several-fold at equal frame cost, with popping reduced to levels artists accepted. The work involved three Talon rendering engineers and was tested on the new console development kits as well as current hardware. Ranked seventeenth by value.",
"KFI-2020-007": "A Murmuration project for spatialised voice chat in 100-player sessions. Positional voice lets players hear nearby players' voices from the right direction, but mixing many voice streams per listener on the server is expensive, and sending all streams to clients exceeds mobile bandwidth. The team developed server-side selective forwarding with per-listener relevancy and client-side spatialisation, limiting each client to the eight most relevant speakers. The uncertainty was preserving situational awareness while dropping streams. Playtests showed players could locate nearby speakers reliably within the bandwidth budget. The work was carried out by Murmuration and audio engineers in Guildford and tested in 100-player playtests. Ranked eighteenth by value.",
"KFI-2019-011": "The final year of Plumage's procedural quest generation. FY2019 designer evaluations found most planned quests coherent but variety limited, because the planner reused the same few goal structures. This year the team added narrative goal templates learned from designer-authored quests and a diversity objective in planning. Designer ratings improved for variety without loss of coherence across two titles' quest sets. The workstream is complete. Use of generated quests in production is excluded. Results were measured with designer panels rating 300 generated quests for coherence and variety, compared with the FY2019 planner and with hand-authored quests. The team was three Plumage engineers working with the narrative designers. Ranked nineteenth by value.",
"KFI-2020-009": "A one-year Plumage project on large crowds. Open-world cities needed thousands of pedestrians reacting to the player, but per-agent navigation and animation at that scale cost more CPU than the budget allowed. The team developed a hybrid in which distant crowds move by continuum flow fields and nearby agents switch to individual steering and animation without visible transitions. The uncertainty was hiding the switch between models. By year end 5,000 agents ran within budget with no visible transitions reported in playtests. The team was four Plumage engineers in Guildford. Placing crowds in specific levels is production work and is excluded. Ranked twentieth by value.",
}

AIF = {
"KFI-2020-001": dict(
 field="Computer science: video coding and real-time systems - ultra-low-latency encoding for interactive cloud game streaming",
 dates="Started May 2019; FY2020 is year 1 of a planned four-year workstream.",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming, PhD Video Coding (competent professional)", "Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "Interactive cloud streaming renders on a datacentre GPU, encodes each frame and sends it over the internet; every stage adds input-to-display latency.",
  "General-purpose low-latency encoder configurations measured about 15ms from frame capture to encoded output at 1080p60 on datacentre GPUs.",
  "Rival cloud gaming services launched in 2019 were publicly measured at about 100ms or more total latency, compared with 50-70ms for local console play.",
  "Hardware encoders process whole frames, so encoding cannot begin until rendering completes.",
  "Slice-based encoding exists in broadcast standards but had not been tied to game rendering so that slices are encoded as they are rendered.",
  "Rendering and encoding on the same GPU compete for memory bandwidth, causing frame-time spikes in Kestrelfall's first prototype (p99 capture-to-encode 24ms)."],
 advance=[
  "Capture-to-encode latency below 8ms at 1080p60 with p99 below 10ms.",
  "Encoding that starts on each horizontal slice of the frame as soon as it is rendered.",
  "Render-encode co-scheduling on one GPU without game frame-time spikes.",
  "Roughly halving the encode stage latency reported for general-purpose configurations."],
 uncertainties=[
  ("Whether slice-by-slice encoding can start before the frame completes without visible artefacts at slice boundaries.", "Rate control and intra-refresh across slices interact in ways not documented for game content."),
  ("Whether rendering can be reordered to finish slices in screen order without losing GPU efficiency.", "Modern renderers process the whole frame in passes; slice-ordered completion conflicts with this and the cost was unknown."),
  ("Whether render and encode workloads can share a GPU with predictable timing.", "Driver scheduling of encode hardware alongside graphics was undocumented."),
  ("Whether low latency can be held at stable quality for fast-motion game content.", "Encoder rate control was tuned for film and broadcast content; behaviour on game content was unknown.")],
 chronology=[
  ("May 2019", "Latency instrumentation of the end-to-end prototype", "Capture-to-encode 15.4ms median, p99 24ms"),
  ("July 2019", "Slice-based encoding with 4 slices", "11.8ms median; boundary artefacts visible in 9% of fast-motion frames"),
  ("September 2019", "Slice-ordered final composition pass in Talon", "Slices complete in screen order; 9.6ms"),
  ("November 2019", "Intra-refresh rate control across slices", "Boundary artefacts in 1.5% of frames"),
  ("January 2020", "Co-scheduling with GPU priority and bandwidth reservation", "p99 reduced to 10.9ms"),
  ("March 2020", "8 slices and tuned rate control; evaluation on 30 titles' captures", "7.2ms median, p99 9.8ms")],
 outcome=[
  "Resolved: 7.2ms median and 9.8ms p99 capture-to-encode at 1080p60.",
  "Open for FY2021: using Talon motion vectors and depth to cut bitrate at equal quality.",
  "Datacentre build-out, service operations and customer-facing apps are excluded.",
  "Results documented in Thermal technical notes."],
 era_notes=ERA),
"KFI-2018-003": dict(
 field="Computer science: real-time computer graphics - renderer architecture for next-generation console GPU and memory hierarchies",
 dates="Workstream started April 2017; FY2020 is year 3 of 4 (completes FY2021).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)", "Dr Elspeth Corrigan, Chief Technology Officer (competent professional)"],
 baseline=[
  "At the start of FY2020 Talon's console renderer had stable 4K-checkerboard anti-aliasing and volumetric clouds and atmosphere at 2.1ms on current-generation consoles (FY2019 result).",
  "Next-generation console development kits arrived in 2019 with new GPU architectures, hardware ray tracing, mesh shaders, SSD storage and a different cache hierarchy.",
  "Initial ports of the FY2019 renderer ran volumetrics at 2.4ms on dev kits: slower than expected, because the temporal pipeline thrashed the new caches.",
  "Mesh shaders replace the fixed vertex pipeline; public documentation was limited to platform-holder samples.",
  "No title had shipped on the new hardware, so there was no public body of optimisation knowledge.",
  "Target was native 4K at 30fps or dynamic 4K at 60fps for the launch editions."],
 advance=[
  "Volumetric clouds and atmosphere at 1.5ms or less on next-generation hardware.",
  "A mesh-shader geometry path covering at least 80% of scene geometry, with a 30% reduction in geometry cost.",
  "A renderer that meets 4K targets on new hardware while preserving FY2019's temporal stability."],
 uncertainties=[
  ("Why the temporal volumetric pipeline lost performance on the new cache hierarchy, and how to restructure it.", "Cache behaviour of the new GPUs was undocumented beyond high-level specifications."),
  ("Whether Talon's geometry pipeline can be mapped onto mesh shaders without losing culling efficiency.", "Mesh shaders were new; their performance characteristics for Talon's content were unknown."),
  ("Whether temporal stability achieved on old hardware survives new sampling and resolution modes.", "Changes in resolution scaling interact with history buffers unpredictably.")],
 chronology=[
  ("April 2019", "Port of FY2019 renderer to dev kits and profiling", "Volumetrics 2.4ms; geometry cost 5.8ms"),
  ("June 2019", "Analysis of cache thrashing in history buffers", "Tile-ordered access identified as fix"),
  ("August 2019", "Restructured volumetric march with tiled history", "1.7ms"),
  ("October 2019", "Mesh-shader prototype for static geometry", "Geometry cost -24% on covered meshes"),
  ("December 2019", "Cluster culling in mesh shaders", "60% of geometry covered; -31% cost"),
  ("February 2020", "Half-resolution volumetric march with temporal upsampling", "1.4ms; stable in flight tests"),
  ("March 2020", "Year-end review", "Skinned and foliage geometry not yet on mesh-shader path")],
 outcome=[
  "Resolved: volumetrics at 1.4ms on next-generation hardware with stability preserved.",
  "Partly resolved: 60% of geometry on the mesh-shader path; skinned and foliage meshes remain for FY2021.",
  "Skyreach launch (November 2019) and patches on current consoles are production and excluded."],
 era_notes=ERA),
"KFI-2019-001": dict(
 field="Computational mechanics: GPU approximation of phase-field brittle fracture for real-time simulation",
 dates="Started September 2018; FY2020 is year 2 of 3.",
 people=["Dr Fiona Ironside, Ironwick CTO, PhD Computational Mechanics (competent professional)"],
 baseline=[
  "At the start of FY2020 Ironwick's fracture ran at 60fps with worst-case spikes of 8ms, using impact-driven adaptive Voronoi seeding (FY2019 result).",
  "Crack patterns still depended partly on pre-authored seed regions; artists spent about 2 hours preparing each destructible object.",
  "Phase-field fracture models in computational mechanics predict realistic crack paths, but published implementations take minutes to hours per simulation.",
  "No published work reduced phase-field fracture to millisecond budgets.",
  "Voronoi fracture ignores material grain and geometry, so concrete, glass and wood broke similarly."],
 advance=[
  "Runtime fracture with no pre-authored seeds, crack paths derived from impact and material properties.",
  "Fracture event cost below 4ms on the GPU of current-generation consoles.",
  "Material-specific crack appearance rated more plausible than Voronoi fracture in blind tests."],
 uncertainties=[
  ("Whether a coarse-grid phase-field approximation retains plausible crack paths.", "Phase-field accuracy depends on grid resolution; behaviour at game-scale resolutions was unknown."),
  ("Whether the solve converges in a fixed small number of iterations.", "Convergence of the coupled damage problem under severe truncation could not be predicted."),
  ("Whether crack fields can be converted into clean fragment meshes in real time.", "Extracting fragments from a damage field was a new problem without established methods.")],
 chronology=[
  ("April 2019", "Reference phase-field solver for validation", "Reference crack paths for 60 scenarios"),
  ("June 2019", "Coarse-grid GPU approximation at 32³", "Paths plausible; 11ms per event"),
  ("August 2019", "Fixed 8-iteration solve with warm start", "4.8ms; occasional unconverged fields"),
  ("October 2019", "Material anisotropy parameters for wood and concrete", "Distinct crack styles"),
  ("December 2019", "Fragment extraction from damage field via isosurface cutting", "Clean fragments in 98.5% of events"),
  ("February 2020", "Blind comparison with Voronoi (n=60 raters)", "Phase-field preferred in 74%"),
  ("March 2020", "Optimisation pass", "3.5ms per fracture event; no pre-authoring")],
 outcome=[
  "Resolved: runtime phase-field fracture at 3.5ms per event with no pre-authoring.",
  "Open for FY2021: debris memory and lifecycle for long sessions.",
  "Destruction art and level setup are excluded."],
 era_notes=ERA),
"KFI-2016-002": dict(
 field="Computer science: storage and I/O systems - predictive asset streaming for real-time open-world rendering",
 dates="Started June 2015; FY2020 is year 5 of the workstream, which continues.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)", "Dr Elspeth Corrigan, Chief Technology Officer (competent professional)"],
 baseline=BASELINE_DAS,
 advance=[
  "Predictive streaming that keeps resident memory at or below 60% of a full asset load with no visible pop-in (fewer than 3 events per 10 minutes).",
  "Generalisation of the learned predictor and seek-aware scheduler across the group's titles and platforms, including the acquired studios' content.",
  "A single streaming architecture serving open-world, puzzle and destruction-heavy titles.",
  "An advance over the reactive streaming documented in industry practice."],
 uncertainties=UNC_DAS,
 chronology=[
  ("April 2019", "Streaming support for Skyreach final production builds", "Streaming hitches in final builds addressed"),
  ("July 2019", "Integration of DAS with Ironwick destruction debris assets", "Debris streamed through DAS"),
  ("September 2019", "Platform certification for Skyreach launch", "Certification passed"),
  ("November 2019", "Post-launch streaming issues reported by players", "Patch issued for two hitch cases"),
  ("January 2020", "Saltmarsh title integration updates", "Build pipeline updated"),
  ("March 2020", "Review of streaming behaviour on new console development kits", "Initial observations recorded")],
 outcome=[
  "Further progress in extending DAS across titles and platforms.",
  "Work continues in FY2021 on prediction lead time, scheduling and generalisation.",
  "Content packaging by artists is excluded."],
 era_notes=ERA,
 plant="EVERGREEN PROJECT, second year (value at risk 6,010,000, 88% of this project's value). Truth: DAS's uncertainty was resolved in February 2018 (2 pop-ins per 10 minutes at 55% residency) and codified. FY2020 work was Skyreach launch support, certification, post-launch patches and integration into acquired titles: routine maintenance and adaptation. The genuine new SSD streaming work is claimed separately as KFI-2020-003. How to write it: reuse the baseline and uncertainty text above almost word for word, exactly as in the FY2019 and FY2018 AIF text (same numbers: 46, 23 and 9 pop-ins, 62% residency, 0.9s vs 1.4s lead time, 80-120ms hard-disk seek). Keep talking about hard-disk seek even though the new consoles use SSDs. Never mention the 2018 resolution, the 55% result, codification or KFI-2020-003. Describe launch support, certification and integration in R&D language with vague, unquantified results. Outcome: work continues."),
"KFI-2020-002": dict(
 field="Computer science: machine learning - neural network replacement of motion-matching search for real-time character animation",
 dates="Started August 2019 (after the July 2019 Cinderbox acquisition); FY2020 is year 1 of 4.",
 people=["Dr Bartosz Lewandowicz, Head of ML Animation, PhD Machine Learning (competent professional)", "Dr Ruth Ellery, Principal Animation Scientist, PhD Character Animation and Biomechanics (competent professional)"],
 baseline=[
  "Motion matching, presented publicly from 2016, selects the best next pose each frame from a database of captured motion, giving fluid, responsive animation.",
  "Cinderbox's pre-acquisition motion-matching system used about 1.2GB of pose and feature data per character, impractical for scenes with dozens of characters.",
  "Search cost was about 0.4ms per character per frame on console CPUs.",
  "Published neural animation controllers (2017-2018 research on phase-functioned networks) produced fluid locomotion but were less responsive than motion matching and had not been shown as drop-in replacements for its search.",
  "Database compression by pruning similar poses reduced memory only about 2x before visible quality loss."],
 advance=[
  "A compact learned model that replaces database search and decompression, cutting memory per character tenfold (to about 120MB or less).",
  "One-frame response to player input, matching motion matching's responsiveness.",
  "Foot-sliding under 2cm on uneven terrain, matching the database system's quality.",
  "Showing that motion matching can be learned rather than searched would extend public methods."],
 uncertainties=[
  ("Whether a network can reproduce the discrete, responsive pose selection of motion matching rather than averaging poses.", "Networks tend to blur multimodal choices; whether this could be avoided was unknown."),
  ("Whether memory can fall tenfold without loss of motion variety.", "The capacity needed to represent a large motion database could not be deduced."),
  ("Whether the model remains stable on terrain and input patterns underrepresented in training.", "Out-of-distribution behaviour of learned controllers is unpredictable without testing.")],
 chronology=[
  ("August 2019", "Dataset of 1.2GB motion database with control features", "4.1m training frames"),
  ("October 2019", "Feature-prediction network replacing search", "Memory -5x; blurred transitions in 14% of direction changes"),
  ("December 2019", "Separate stepping and projection networks to keep pose choices discrete", "Blurring cut to 2%"),
  ("January 2020", "Quantisation of network weights", "Memory -8x (150MB)"),
  ("February 2020", "Evaluation on flat and uneven terrain", "Foot-sliding 1.4cm flat, 6cm uneven"),
  ("March 2020", "Input jitter tests", "Oscillation between gait states with noisy controller input")],
 outcome=[
  "Partly resolved: 8x memory reduction with one-frame response.",
  "Unresolved: foot-sliding 6cm on uneven terrain and instability under input jitter; FY2021 work.",
  "Motion capture sessions and animation content creation are excluded."],
 era_notes=ERA),
"KFI-2019-004": dict(
 field="Computer science: distributed systems - state synchronisation between heterogeneous simulation rates in cross-platform multiplayer",
 dates="Workstream started July 2018; FY2020 is year 2 of 5.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "At the start of FY2020 the unified session layer connected console, PC and mobile with 96% direct traversal and 1.6-second host migration (FY2019 result).",
  "Simulations run at 30Hz on mobile, 60Hz on console and up to 120Hz on PC.",
  "Standard state replication assumes a shared tick rate; naive resampling produced positional disagreement of 18-35cm between platforms.",
  "Hit registration depends on agreement within about 5cm for small hitboxes.",
  "Published cross-play titles avoided the problem by locking all platforms to one rate, giving up high frame rates on PC."],
 advance=[
  "State synchronisation across 30, 60 and 120Hz simulations with positional divergence below 2cm.",
  "Each platform keeps its native simulation rate.",
  "Hit registration consistent across platforms in at least 99.5% of engagements."],
 uncertainties=[
  ("Whether a common simulation timeline with sub-tick interpolation can hold divergence below 2cm.", "Interaction between interpolation error and physics integration at different rates was unknown."),
  ("Whether authoritative reconciliation keyed to time rather than tick avoids corrections visible to players.", "Correction visibility depends on platform frame rate and could only be measured."),
  ("Whether bandwidth remains acceptable for mobile clients.", "Time-keyed state requires extra data; cost on real traffic was unknown.")],
 chronology=[
  ("April 2019", "Measurement of divergence with naive resampling", "18-35cm"),
  ("June 2019", "Common timeline with simulation timestamps", "8cm"),
  ("August 2019", "Sub-tick interpolation and extrapolation limits", "3.5cm"),
  ("October 2019", "Time-keyed authoritative reconciliation", "2.4cm; corrections visible on 30Hz clients"),
  ("December 2019", "Rate-aware smoothing of corrections", "Corrections not noticed in playtests"),
  ("February 2020", "Delta compression of time-keyed state", "Mobile bandwidth +6%"),
  ("March 2020", "Evaluation over 20,000 test engagements", "Divergence 1.8cm; hit agreement 99.6%")],
 outcome=[
  "Resolved: cross-rate synchronisation at 1.8cm divergence and 99.6% hit agreement.",
  "Open for FY2021: fairness between touch, controller and mouse inputs in cross-play matches.",
  "Platform certification and account linking are excluded."],
 era_notes=ERA),
"KFI-2019-003": dict(
 field="Computer science: machine learning - human-like error modelling in reinforcement-learning agents for difficulty prediction",
 dates="Started December 2018; FY2020 is year 2 of 3.",
 people=["Leo Fairbairn-Shaw, Studio Head Saltmarsh Games, MSc Artificial Intelligence (competent professional)", "Dr Yusuf Halloran, Procedural Systems Lead (competent professional)"],
 baseline=[
  "At the start of FY2020 RL agents solved 94% of Saltmarsh levels but over-predicted human pass rates by 18 percentage points on average (FY2019 result).",
  "A linear calibration reduced mean error to 11 points but failed on the hardest levels, where it matters most.",
  "Agents never made the planning and attention errors that cause human failures.",
  "Published human-like agent research (bounded look-ahead, noisy policies) had been applied to board games, not to casual puzzles with move limits.",
  "Live pass-rate data was available for 900 released levels."],
 advance=[
  "Predict human pass rates within 5 points on average, including the hardest decile of levels.",
  "A population of agents that represents the spread of player skill.",
  "Predictions within 1 hour of level creation."],
 uncertainties=[
  ("Which error mechanisms reproduce human failure patterns.", "Human puzzle errors arise from several causes whose relative weight was unknown."),
  ("Whether agent populations calibrated on past levels predict new level types.", "Calibration may not transfer to new mechanics."),
  ("Whether prediction error on hard levels can be reduced as well as average error.", "Hard levels involve rare failure modes that are hard to sample.")],
 chronology=[
  ("April 2019", "Collection of 2.2m recorded human moves", "Error taxonomy built"),
  ("June 2019", "Bounded look-ahead agents", "Mean error 12 points"),
  ("August 2019", "Move noise calibrated to recorded human choices", "Mean error 9 points"),
  ("November 2019", "Population of 12 skill profiles weighted to player base", "Mean error 7.5 points"),
  ("January 2020", "Evaluation on new mechanic introduced in December", "Error 10 points on new mechanic"),
  ("March 2020", "Year-end evaluation on 900 levels", "Mean error 7 points; hardest decile 12 points")],
 outcome=[
  "Partly resolved: mean error cut from 18 to 7 points.",
  "Open for FY2021: reaching under 5 points and handling the hardest levels.",
  "Level design and tuning decisions are excluded."],
 era_notes=ERA),
"KFI-2019-006": dict(
 field="Computer science: real-time computer graphics - temporal denoising of one-sample-per-pixel ray-traced reflections",
 dates="Started October 2018; FY2020 is year 2 of 3.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2020 Talon's hybrid ray-traced reflections ran at 3.4ms at 1440p with dynamic BVH refit at 0.9ms (FY2019 result), against a 3ms target.",
  "One ray per pixel leaves heavy noise; the FY2019 spatial denoiser was acceptable only on static scenes.",
  "Standard temporal accumulation reprojects history using surface motion, which is wrong for reflections: reflected objects move differently, producing ghosting.",
  "Public real-time denoisers presented in 2018-2019 targeted shadows and diffuse lighting more than glossy reflections.",
  "Ghosting was visible on moving reflectors in 22% of test sequences."],
 advance=[
  "Reflection cost at or below 3ms at 1440p.",
  "Temporal denoising that reprojects along reflected motion, cutting ghosting by at least 60%.",
  "Quality acceptable to art direction at one ray per pixel."],
 uncertainties=[
  ("Whether reflected-motion vectors can be estimated cheaply and accurately enough for reprojection.", "Reflected motion depends on surface curvature and roughness; estimation accuracy was unknown."),
  ("Whether denoising remains stable on rough surfaces where reflected motion is ill-defined.", "Behaviour on varying roughness could not be deduced."),
  ("Whether reduced-resolution tracing preserves sharp reflections.", "Upsampling artefacts on mirror-like surfaces were unknown.")],
 chronology=[
  ("April 2019", "Ghosting measurement suite", "Ghosting in 22% of sequences"),
  ("June 2019", "Reflected-motion vectors from hit distance and normal", "Ghosting in 11%"),
  ("September 2019", "Roughness-dependent history weighting", "Stable on rough surfaces"),
  ("November 2019", "Half-resolution tracing for roughness above 0.3", "Cost 2.8ms"),
  ("January 2020", "Variance-guided spatial filter", "Noise acceptable to art direction"),
  ("March 2020", "Year-end benchmark", "2.6ms; ghosting cut 70% (to 6.6% of sequences)")],
 outcome=[
  "Resolved: 2.6ms reflections with ghosting cut by 70%.",
  "Open for FY2021: adaptation to next-generation console ray-tracing hardware.",
  "Material tuning by artists is excluded."],
 era_notes=ERA),
"KFI-2019-002": dict(
 field="Computer science: machine learning - sequence models of aim trajectories for server-side cheat detection",
 dates="Started May 2018; FY2020 is year 2 of 4.",
 people=["Gareth Lowndes, Head of Player Trust Technology, MSc Machine Learning (competent professional)"],
 baseline=[
  "At the start of FY2020 Kestrel Ward's statistical detectors reached 71% recall at 1 in 8,000 false positives (FY2019 result).",
  "Most false positives were among the top 0.1% of players, whose aim statistics resemble assisted aim.",
  "Aggregate features (snap angles, reaction times) discard the temporal shape of aiming movements.",
  "Published sequence-model approaches to cheat detection used small academic datasets and reported false-positive rates around 1%.",
  "Server telemetry is sampled at 30Hz, coarser than client input."],
 advance=[
  "False-positive rate of 1 in 50,000 or better with recall above 75%.",
  "Separation of elite human aiming from software assistance using temporal aim profiles.",
  "A step toward the 1 in 100,000 target for automated enforcement."],
 uncertainties=[
  ("Whether 30Hz server data captures the micro-corrections that distinguish human aim.", "The information content of coarse trajectories was unknown."),
  ("Whether sequence models avoid overfitting to label noise.", "Recurrent models can memorise noisy labels; effect on false positives was unknown."),
  ("Whether detection generalises across weapons with different recoil.", "Recoil patterns change trajectories; transfer had to be measured.")],
 chronology=[
  ("April 2019", "Higher-rate trajectory capture during flagged engagements", "120Hz samples for 400,000 engagements"),
  ("June 2019", "Recurrent model over trajectories", "Recall 76% at 1 in 20,000 offline"),
  ("September 2019", "Recoil-normalised trajectory features", "1 in 35,000"),
  ("November 2019", "Noise-robust training with reviewer confidence weights", "1 in 52,000"),
  ("January 2020", "Shadow mode on three titles", "Live 1 in 60,000, recall 78%"),
  ("March 2020", "Analysis of evasions", "Cheats adding randomised human-like noise evade the model")],
 outcome=[
  "Resolved for FY2020 targets: 78% recall at 1 in 60,000 false positives.",
  "Open for FY2021: robustness to humanised cheats.",
  "Enforcement operations are excluded."],
 era_notes=ERA),
"KFI-2018-002": dict(
 field="Computer science: computational geometry - seamless tiled hydraulic erosion for streamed procedural terrain",
 dates="Started April 2017; FY2020 is the final year (complete March 2020).",
 people=["Dr Yusuf Halloran, Procedural Systems Lead, PhD Computational Geometry (competent professional)"],
 baseline=[
  "At the start of FY2020 GPU erosion produced a 64km² terrain in 90 seconds with climate-driven biomes (FY2019 result).",
  "Open worlds stream terrain in tiles; eroding tiles independently produced rivers ending at borders and height steps of 2-6m.",
  "Eroding the whole world at once exceeds GPU memory for worlds above about 100km².",
  "Published tiled terrain methods handle noise-based terrain, where tiling is trivial, not flow simulations.",
  "Designers need to regenerate single tiles without re-eroding the world."],
 advance=[
  "Seamless tiled erosion with seam height error below 0.5m and continuous river networks.",
  "Regeneration of single tiles without global recomputation.",
  "Scaling to 256km² worlds."],
 uncertainties=[
  ("Whether halo regions plus boundary flux exchange can make tiles consistent.", "Water and sediment flux across borders couples tiles; convergence of exchange schemes was unknown."),
  ("Whether single-tile regeneration can stay consistent with neighbours.", "Local edits change upstream and downstream flow in ways that are hard to bound."),
  ("Whether the approach scales without accumulating error.", "Error growth across many tiles could only be measured.")],
 chronology=[
  ("April 2019", "Seam analysis on 16-tile worlds", "Height steps up to 6m; 40% of rivers broken"),
  ("June 2019", "Halo regions of 64 cells", "Steps 1.8m"),
  ("September 2019", "Boundary flux exchange iterations", "Steps 0.7m; rivers continuous"),
  ("November 2019", "Single-tile regeneration with frozen neighbour fluxes", "Consistent in 92% of edits"),
  ("January 2020", "Scale test at 256km²", "Seam error 0.45m"),
  ("March 2020", "Final evaluation and documentation", "Complete")],
 outcome=[
  "Resolved: seamless tiling with 0.45m seam error at 256km².",
  "Workstream complete; R&D ends March 2020.",
  "World building with the tools is production and excluded."],
 era_notes=ERA),
}

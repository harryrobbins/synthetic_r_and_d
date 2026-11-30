CONTEXT = """FY2022 (April 2021 to March 2022) saw Kestrelfall Interactive plc come down from its pandemic peak. Turnover eased as lockdown demand faded, but headcount reached its highest level at about 6,900, with some 2,950 people having time apportioned to R&D. Thermal, the group's own cloud game streaming service, launched publicly in October 2021 in the UK and two EU markets; uptake was weaker and costs higher than planned. Ironwick's destruction team was folded into the Talon engine group after networked destruction shipped. Long-serving CTO Dr Elspeth Corrigan retired in December 2021, and Dr Bartosz Lewandowicz, co-founder of the acquired Cinderbox studio, became CTO in January 2022. CFO Hugh Barraclough left in March 2022. Chief Executive Priya Raghunathan's R&D priorities were Thermal quality and cost, 100-player cross-play and rollback, next-generation rendering (ray-traced lighting, virtualised geometry), and machine learning for animation and player trust, including the company's first transformer models. Owain Pritchard joined as Group Tax Director and reviewed Varden R&D Solutions LLP's draft (engagement partner Damon Kettering) with R&D Tax Manager Rhiannon Adeyemi-Ford; after his queries, one long-running Talon streaming work stream was removed from the claim as mature. The claim covers 168 work streams. Staff costs use the unchanged CCM-agreed timesheet sampling method."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'world-class'). Long flowing paragraphs presenting each work stream as a major programme at the frontier of interactive technology, emphasising cloud, cross-play and next-generation rendering. The new Group Tax Director has asked for clearer year-specific results, so this year's text includes more numbers, but the tone remains assured. UK English, first person plural."""

ERA = "FY2022 (Apr 2021 - Mar 2022). Use: next-generation consoles in market, hardware ray tracing, virtualised micro-polygon geometry (publicly shown by a commercial engine in May 2021), cloud game streaming, Kubernetes, transformers for sequence modelling (pre-LLM-product era), self-supervised speech representations, metaverse and NFT hype, post-lockdown demand normalisation. Avoid: ChatGPT, LLM products or assistants, diffusion-model image generation in products, generative AI as a product theme, agentic AI, any real company, engine or product names."

OVERVIEWS = {
"KFI-2020-001": "The third year of Thermal's encode pipeline, led by Dr Aisling Brennan, and again the largest project. FY2021 used Talon's motion vectors and depth to cut bitrate by 21% at equal quality within a 7.3ms capture-to-encode budget at 1080p60. For the October 2021 public launch Thermal needed a premium 4K60 HDR tier, which quadruples pixel count and adds 10-bit colour and HDR tone handling. At first this pushed encode latency above 16ms and bitrate beyond most home connections. The team split frames across two hardware encoder sessions with synchronised rate control, extended engine-assisted encoding to HDR, and developed perceptual bit allocation using HDR luminance. By March 2022 4K60 HDR streamed at 9.5ms capture-to-encode. Bitrate was about 30Mbps at target quality, and the work was codified for the launch. Ranked first by value.",
"KFI-2021-004": "The second year of Talon's ray-traced global illumination, led by Dr Callum Strachan. FY2021's screen-space ray-sampling prototype ran at 5.5ms against a 4ms target and reacted slowly, about 600ms, to destruction. This year the team moved to a world-space irradiance probe cache that is updated by a budgeted number of hardware-traced rays each frame, with priority for probes near recent destruction. Probe caches are cheaper and more stable but leak light through thin geometry, a serious problem when players blow holes in thin walls. By March 2022 GI ran at 4.3ms and light leaks appeared in 12% of test scenes, mostly thin destructible walls. Scaling to large worlds and reducing leaks is the FY2023 work. Ranked second by value.",
"KFI-2021-001": "The second year of Thermal's input-prediction latency hiding. FY2021 predicted the player's next movement and camera inputs correctly 61% of the time, hiding 38ms of network latency on hits, but misses produced visible corrections on 9% of frames. This year the team developed frame rollback for cloud streaming: when the real input arrives and differs from the prediction, Thermal re-renders from a snapshot and blends the corrected frame in over a few frames using image-space warping, rather than jumping. It also improved the predictor with per-player adaptation. By March 2022 perceived latency fell by 31ms on average across sessions, with misprediction artefacts in 4% of frames. Ranked third by value; led by Dr Aisling Brennan with Benedikt Sauer.",
"KFI-2021-002": "The final year of Thermal's GPU multi-tenancy work. FY2021 ran four game sessions on one datacentre GPU, but p99 frame time was 26ms against a 16.7ms target, because one session's spikes still delayed others. This year the team developed deadline-aware preemption that splits long GPU workloads into preemptible chunks, together with per-title cost models that predict each frame's GPU time from scene complexity and admit or throttle sessions accordingly. The uncertainty was whether preemption overhead and prediction error would allow tight isolation. By March 2022 four tenants ran with p99 frame time of 18ms and no perceptible stutter in blind tests. The work is complete and codified, and fleet operations are excluded. Ranked fourth by value.",
"KFI-2019-004": "The fourth year of Murmuration's cross-play programme under Benedikt Sauer. FY2021 narrowed the win-rate gap between input devices from 11 to 3 points. The next goal was letting mobile players join Kestrelfall's 100-player cross-play sessions. Full state for 100 players exceeds mobile bandwidth and CPU budgets, and standard distance-based interest management starves mobile clients of information about distant threats, causing unfair deaths. The team developed bandwidth-adaptive interest management that prioritises entities by gameplay threat as well as distance, with tiered update rates and compact encodings for distant players. By March 2022 mobile clients joined 100-player sessions within a 40kbps budget, with no measurable disadvantage from missing information in controlled tests. Cross-progression consistency is the final FY2023 work. Ranked fifth by value.",
"KFI-2022-003": "A new Talon project on virtualised micro-polygon geometry, led by Dr Callum Strachan. In May 2021 a commercial engine publicly demonstrated rendering scenes with billions of source triangles by streaming and rasterising small clusters chosen per frame, but only parts of the method were published. Talon still used discrete levels of detail authored by artists, which limits detail and costs artist time. This year the team developed a cluster hierarchy builder, a GPU-driven culling and selection pass and a compute rasteriser for tiny triangles, designed for Talon's streaming and destructible worlds. By March 2022 a test scene with 1bn source triangles rendered at 60fps on next-generation consoles, with culling at 2.1ms. Foliage and skinned meshes are the FY2023 work. Ranked sixth by value.",
"KFI-2022-001": "A new Murmuration project to extend rollback netcode to large sessions, led by Benedikt Sauer. Rollback, proven in fighting games with 2-8 players, predicts other players' inputs and re-simulates when predictions are wrong, giving responsive play without input delay. Re-simulation cost, however, grows with player count and simulation complexity, and published rollback implementations stop at small sessions. Kestrelfall wanted rollback for its 100-player modes. This year the team made the full game simulation snapshot-able and re-simulatable at speed, and measured the cost of whole-world rollback. By March 2022 whole-world rollback worked for 24 players at 60Hz. Beyond that, re-simulation exceeded the frame budget, and partial rollback by region is the FY2023 hypothesis. Ranked seventh by value.",
"KFI-2021-003": "The second year of Kestrel Ward's voice-chat toxicity detection, led by Gareth Lowndes. FY2021 reached F1 0.71 in English at 1.8-second latency without full transcription. In party chat, though, several people often speak at once, and detections could not be attributed to the right speaker. Server-side mixing loses per-speaker channels, so a whole party was penalised for one person's abuse. This year the team developed speaker diarisation for crowded, noisy game audio, using per-client voice activity metadata together with learned speaker embeddings. By March 2022 diarisation error was 14% in six-speaker chats, down from 41% with an off-the-shelf diariser. Extending detection beyond English with self-supervised speech representations is the FY2023 work. Ranked eighth by value.",
"KFI-2020-002": "The third year of Cinderbox's learned motion matching, led by Dr Bartosz Lewandowicz (CTO from January 2022) and Dr Ruth Ellery. FY2021 delivered stable single-character locomotion with foot-sliding under 2cm. This year's problem was interaction between two characters: grapples, takedowns, hand-offs and assisted climbs. In these, contact points must line up exactly, and independently learned motions drift apart. The team developed a joint two-character model conditioned on the partner's pose, with contact constraints enforced by a learned correction step and inverse kinematics. By March 2022 contact error in interaction tests averaged 3cm, down from 11cm with independent models. Shipping the interaction system and closing remaining artefacts is the FY2023 work. Ranked ninth by value.",
"KFI-2019-002": "The final year of Kestrel Ward's server-side anti-cheat work stream, led by Gareth Lowndes. By FY2021 the models reached 69% recall on humanised cheats at a false-positive rate of 1 in 110,000. Those models were trained on labelled data from two titles, and labelling a new title takes months of manual review. This year the team developed cross-title transfer: normalising trajectories by weapon and camera dynamics, and adapting models to new titles with unlabelled data. By March 2022 two new titles reached 65% recall at enforcement-grade false-positive rates without new labels. The workstream is complete. Running enforcement is business as usual, and transformer-based models continue separately. Ranked tenth by value.",
"KFI-2022-002": "A new Plumage project on facial animation driven by recorded dialogue audio, across the 12 languages Kestrelfall localises into. Hand-animating lip-sync for every language is too expensive, so localised versions often have poorly matching mouths. Published audio-to-face models were trained mainly on English and degraded on phoneme-dense languages and on stylised characters. The team built a multilingual training set from captured performances and trained a model that maps phoneme-level audio features to facial rig controls. By March 2022 lip-sync error fell by 35% against an English-trained baseline across the 12 languages. Emotion control is the FY2023 work. Ranked eleventh by value; led by Dr Ruth Ellery.",
"KFI-2021-005": "The final year of Ironwick's networked destruction determinism. FY2021 made fracture geometry identical across platforms in most cases, but fragment physics still diverged, so cover differed between players. This year the team removed the remaining non-determinism in fragment physics by using fixed-order constraint solving and consistent floating-point modes across CPU and GPU paths. Destruction now synchronises by sending only impact parameters and seeds, cutting destruction bandwidth by over 90%. The system shipped in cross-play titles, and the Ironwick team was folded into Talon. The workstream is complete, and its later use in new titles is routine. Ranked twelfth by value; led by Dr Fiona Ironside.",
"KFI-2020-004": "The final year of Thermal's adaptive bitrate work. FY2021 delivered congestion prediction 200ms ahead with 82% precision and a further 35% cut in stalls. This year the predictor was codified into the Thermal client and server for the October 2021 public launch, with validation across new markets' network conditions. The uncertainty in the final phase was whether the predictor generalised to home networks in two new EU markets. Precision held at 80% in the new markets. The work is complete, and later tuning by operations is excluded. Ranked thirteenth by value; part of the Thermal programme under Dr Aisling Brennan.",
"KFI-2022-004": "A Thermal project on choosing which edge datacentre serves each session. Routing on latency measured at session start reacted too late to evening congestion on particular ISP paths, so sessions that started well degraded within minutes. The team built per-ISP path models that predict latency over the next 30 minutes from historical patterns and live signals, and route sessions accordingly. The uncertainty was predictability of congestion on paths Kestrelfall does not control. By March 2022 the model was trained and in limited testing, ahead of evaluation in FY2023. The work was carried out by Thermal network engineers using session telemetry from the October 2021 launch. Ranked fourteenth by value.",
"KFI-2020-005": "The final year of Cinderbox's physics-based character animation. FY2021 RL controllers became robust to arbitrary impacts and terrain, but cost too much to run for many characters at once. This year the team distilled the controllers into smaller networks and shared computation across characters, testing that robustness held after distillation. By March 2022 runtime cost per character fell by about 6x with fall rates within 10% of the full controllers. The work is complete. Using the distilled controllers in titles is production work and is excluded. Ranked fifteenth by value; led by Dr Ruth Ellery within the Cinderbox team in Leamington Spa.",
"KFI-2022-007": "A Talon project on shader-compilation stutter on PC. PC graphics APIs compile pipeline states when first used, causing hitches of tens to hundreds of milliseconds. Recorded pipeline caches help only until the next patch or driver update invalidates them. The team developed prediction of the pipeline states a play session will need from level content and player progress, compiling them in the background ahead of use. The uncertainty was predicting state combinations accurately enough without compiling thousands of unnecessary states. By year end hitches fell substantially in test play-throughs, and the work completes in FY2023. Ranked sixteenth by value; led by Dr Callum Strachan.",
"KFI-2022-005": "A new Kestrel Ward project applying transformer sequence models to cheat detection. The recurrent models of earlier years struggled with long input histories and with cheats that act only briefly. Transformers, established in language processing since 2017-2018, model long sequences with attention but had not been applied to raw game input streams at Kestrelfall's scale. The team trained transformer models over input and aim sequences and compared them with the FY2021 recurrent models on the same labelled data. Early results showed better recall on intermittent cheats, at higher inference cost. Self-supervised pre-training across titles is the FY2023 work. Ranked seventeenth by value.",
"KFI-2022-006": "A Plumage project on dungeon layouts that satisfy designers' pacing rules. Grammar-based generators produced layouts that broke constraints, such as unreachable rooms or keys behind their own doors, in about 1 in 8 levels, so designers had to check every output. The team formulated generation as a constraint satisfaction problem solved by an answer-set solver, with pacing and reachability rules as hard constraints. The uncertainty was solve time at interactive speeds for large layouts. By March 2022 most layouts solved within seconds, with large layouts still slow. The work completes in FY2023. Ranked eighteenth by value; led by Dr Yusuf Halloran.",
"KFI-2021-009": "The final year of Murmuration's Kubernetes game-server orchestration. FY2021 delivered a controller that drains nodes only when matches end, with live session handover still under development. This year the team completed live handover: when a node must be drained, a running match is snapshotted and resumed on another node with a pause short enough that players do not notice. Testing used scheduled drains during live matches. By year end handovers completed with a pause under 150ms. The work is complete and running it is operations. The project was led by Benedikt Sauer with the server-infrastructure engineers in Guildford. Ranked nineteenth by value.",
"KFI-2022-009": "A Kestrel Ward accessibility project providing real-time captions of voice chat for deaf and hard-of-hearing players. General speech recognition performed poorly on game audio, with overlapping speakers, game noise and gaming slang, and latency above 2 seconds made captions useless in fast play. The team adapted recognition models to game audio using the diarisation work and a gaming vocabulary, targeting captions within one second. By March 2022 captions appeared within about 1 second, with word error rates acceptable to testers from accessibility groups. The work was led by Gareth Lowndes's Manchester team and reused the FY2022 diarisation results. Ranked twentieth by value.",
}

AIF = {
"KFI-2020-001": dict(
 field="Computer science: video coding - low-latency 4K HDR encoding for interactive cloud game streaming",
 dates="Started May 2019; FY2022 is year 3 of 4.",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming, PhD Video Coding (competent professional)", "Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2022 Thermal encoded 1080p60 at 7.3ms capture-to-encode, with engine-assisted encoding saving 21% bitrate at equal VMAF (FY2021 result).",
  "4K60 has four times the pixels; a single hardware encoder session measured 16.8ms capture-to-encode at 4K60 in initial tests.",
  "HDR adds 10-bit colour and a wide luminance range; standard perceptual metrics and rate control are tuned for SDR.",
  "Rival cloud services offering 4K reported total latencies above 100ms.",
  "Engine-assisted encoding had only been validated on SDR content."],
 advance=[
  "4K60 HDR at under 10ms capture-to-encode.",
  "Bitrate around 30Mbps at target perceptual quality, viable for fibre households.",
  "Engine-assisted encoding extended to HDR.",
  "Low-latency 4K HDR game streaming beyond what was publicly demonstrated."],
 uncertainties=[
  ("Whether a frame can be split across two encoder sessions with synchronised rate control and no visible seam.", "Cross-session rate control is not supported by encoder interfaces; behaviour had to be tested."),
  ("Whether HDR luminance-aware bit allocation preserves perceived quality.", "Perceptual effects of HDR compression on game content were not characterised."),
  ("Whether engine motion hints remain accurate under HDR tone mapping and post-processing.", "Tone mapping alters pixel correspondence in content-dependent ways."),
  ("Whether the datacentre GPU can render and encode 4K simultaneously within frame budget.", "Bandwidth contention at 4K was unknown.")],
 chronology=[
  ("April 2021", "Baseline 4K60 HDR measurement", "16.8ms; 52Mbps for target quality"),
  ("June 2021", "Two-session split encoding", "10.4ms; seam visible in 6% of frames"),
  ("August 2021", "Shared rate-control state across sessions", "Seam in 0.5% of frames"),
  ("September 2021", "HDR-aware perceptual bit allocation", "34Mbps at target quality"),
  ("October 2021", "Public launch on 1080p tier; 4K tier in trial", "Trial 4K users rate quality comparable to local"),
  ("January 2022", "Engine-motion hints under HDR tone mapping", "30Mbps"),
  ("March 2022", "Final evaluation", "9.5ms capture-to-encode at 4K60 HDR")],
 outcome=[
  "Resolved: 4K60 HDR at 9.5ms and about 30Mbps.",
  "Remaining: codification; no further technical uncertainty planned for FY2023.",
  "Public launch operations, marketing and customer support are excluded.",
  "Results documented in Thermal technical notes."],
 era_notes=ERA),
"KFI-2021-004": dict(
 field="Computer science: real-time computer graphics - ray-traced irradiance probe caching for dynamic global illumination in destructible worlds",
 dates="Started June 2020; FY2022 is year 2 of 4.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2022 Talon's screen-space ray-sampled GI ran at 5.5ms against a 4ms target (FY2021 result).",
  "The prototype took about 600ms to react to destruction, leaving rooms wrongly lit after walls were destroyed.",
  "Irradiance probe grids with ray-traced updates had been presented publicly in 2019-2020, but with light-leaking problems through thin walls.",
  "Kestrelfall's destructible walls are often 10-20cm thick, much thinner than probe spacing.",
  "Next-generation console ray throughput limited updates to about 0.25 rays per pixel per frame."],
 advance=[
  "GI at or below 4.5ms on next-generation consoles at dynamic 4K, toward the 4ms target.",
  "Destruction response under 200ms.",
  "Light leaks in under 5% of test scenes."],
 uncertainties=[
  ("Whether probe updates can be prioritised to respond quickly to destruction within a fixed ray budget.", "Allocation strategies for sudden changes were not established."),
  ("Whether visibility-aware probe interpolation can stop leaks through walls thinner than probe spacing.", "Thin dynamic geometry breaks published visibility heuristics."),
  ("Whether the probe cache can be stable without flicker.", "Sparse updates risk temporal noise.")],
 chronology=[
  ("April 2021", "World-space probe grid at 1m spacing", "4.9ms; stable"),
  ("June 2021", "Destruction-prioritised probe updates", "Response 180ms"),
  ("August 2021", "Depth-moment visibility for probes", "Leaks in 21% of scenes"),
  ("October 2021", "Probe relocation away from walls", "Leaks 15%"),
  ("December 2021", "Per-probe ray budget tuning", "4.3ms"),
  ("February 2022", "Thin-wall detection pass", "Leaks 12%"),
  ("March 2022", "Year-end evaluation", "4.3ms; 12% leaks mostly thin destructible walls")],
 outcome=[
  "Partly resolved: 4.3ms and 180ms destruction response.",
  "Unresolved: 12% leak rate; large worlds not yet supported. FY2023 work.",
  "Lighting art is excluded."],
 era_notes=ERA),
"KFI-2021-001": dict(
 field="Computer science: real-time systems - frame rollback and correction for speculative rendering in cloud game streaming",
 dates="Started May 2020; FY2022 is year 2 of 3.",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming (competent professional)", "Benedikt Sauer, Principal Network Engineer (competent professional)"],
 baseline=[
  "At the start of FY2022 input prediction hit 61% of the time, hiding 38ms on hits (FY2021 result).",
  "Misses produced visible corrections on 9% of frames, which beta testers disliked more than latency.",
  "Rollback in fighting games re-simulates quickly because the game state is tiny; a 3D game's render state is not.",
  "No published technique corrected mispredicted streamed frames smoothly.",
  "GPU overhead of speculation was 38%."],
 advance=[
  "Average perceived latency reduction of at least 25ms across all frames.",
  "Visible misprediction artefacts on under 5% of frames.",
  "GPU overhead held below 40%."],
 uncertainties=[
  ("Whether snapshot and re-render can complete within one frame on misprediction.", "Snapshot cost of full game state was unknown."),
  ("Whether image-space blending hides corrections acceptably.", "Perception of blended corrections had to be tested."),
  ("Whether per-player adaptation improves hit rate.", "Player-specific predictability was unknown.")],
 chronology=[
  ("April 2021", "Lightweight game-state snapshots", "Snapshot 1.1ms"),
  ("June 2021", "Re-render on miss", "Misses corrected within one frame"),
  ("August 2021", "Warp-blend of corrected frames over 3 frames", "Visible artefacts 6%"),
  ("October 2021", "Per-player predictor adaptation", "Hit rate 67%"),
  ("December 2021", "Public service A/B", "Perceived latency -28ms"),
  ("March 2022", "Final evaluation", "-31ms average; artefacts 4% of frames")],
 outcome=[
  "Resolved: 31ms average perceived latency reduction with artefacts on 4% of frames.",
  "Open for FY2023: codification and transfer to native netcode.",
  "Service operations are excluded."],
 era_notes=ERA),
"KFI-2021-002": dict(
 field="Computer science: operating systems and GPU virtualisation - deadline-aware preemptive scheduling for multi-tenant real-time rendering",
 dates="Started June 2020; FY2022 is the final year (complete March 2022).",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming (competent professional)"],
 baseline=[
  "At the start of FY2022 four sessions shared one datacentre GPU with p99 frame time of 26ms against 16.7ms (FY2021 result).",
  "GPU time-slicing in available virtualisation was coarse (milliseconds) and unaware of frame deadlines.",
  "Long draw and compute workloads could not be preempted quickly.",
  "Session frame costs varied 3x by scene.",
  "Published GPU scheduling research targeted throughput or ML training, not frame deadlines."],
 advance=[
  "p99 frame time under 20ms with four tenants per GPU.",
  "No perceptible stutter in blind tests.",
  "Admission control predicting per-frame GPU cost within 15%."],
 uncertainties=[
  ("Whether workloads can be chunked for preemption without excessive overhead.", "Chunking cost on real titles was unknown."),
  ("Whether GPU cost per frame can be predicted from scene data.", "Cost depends on many variables."),
  ("Whether isolation holds under bursty multi-tenant load.", "Interaction effects only measurable at scale.")],
 chronology=[
  ("April 2021", "Chunking of long passes", "Overhead 4%"),
  ("June 2021", "Deadline-aware preemption", "p99 21ms"),
  ("August 2021", "Per-title cost models", "Prediction error 12%"),
  ("October 2021", "Admission control at launch", "p99 19ms"),
  ("January 2022", "Burst handling", "p99 18ms"),
  ("March 2022", "Blind stutter tests", "No perceptible difference from single-tenant")],
 outcome=[
  "Resolved: four tenants at p99 18ms.",
  "Workstream complete; R&D ends March 2022.",
  "Fleet operations and capacity planning are excluded."],
 era_notes=ERA),
"KFI-2019-004": dict(
 field="Computer science: distributed systems - threat-prioritised, bandwidth-adaptive interest management for 100-player cross-platform sessions",
 dates="Workstream started July 2018; FY2022 is year 4 of 5.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "At the start of FY2022 cross-play achieved 1.8cm divergence and a 3-point device win-rate gap (FY2020-FY2021 results).",
  "Mobile clients could only join sessions of up to 32 players; full 100-player state needed about 180kbps and too much CPU.",
  "Distance-based interest management dropped distant players, causing deaths from unseen long-range threats.",
  "Published interest-management schemes prioritise by distance and view frustum.",
  "Mobile data budget target was 40kbps."],
 advance=[
  "Mobile clients in 100-player sessions within 40kbps.",
  "No measurable disadvantage from missing information.",
  "Threat-aware prioritisation."],
 uncertainties=[
  ("Whether threat can be estimated cheaply on the server for 100 players.", "Threat depends on line of sight and weapons."),
  ("Whether tiered update rates preserve fairness.", "Effects on outcomes had to be measured."),
  ("Whether compact encodings stay within bandwidth in dense fights.", "Worst-case density unknown.")],
 chronology=[
  ("April 2021", "Bandwidth profile of 100-player sessions", "180kbps full state"),
  ("June 2021", "Threat scoring by line of sight and weapon", "Server cost 0.4ms"),
  ("August 2021", "Tiered update rates", "62kbps"),
  ("October 2021", "Compact quantised encodings", "41kbps"),
  ("December 2021", "Controlled fairness tests", "No significant disadvantage"),
  ("March 2022", "Dense-fight stress test", "Under 40kbps at p95")],
 outcome=[
  "Resolved: mobile in 100-player cross-play within 40kbps.",
  "Open for FY2023: cross-progression consistency under network partitions.",
  "Store and account integration are excluded."],
 era_notes=ERA),
"KFI-2022-003": dict(
 field="Computer science: real-time computer graphics - virtualised micro-polygon geometry with GPU-driven cluster selection",
 dates="Started May 2021; FY2022 is year 1 of 4.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "A commercial engine publicly demonstrated virtualised micro-polygon geometry in May 2021; only parts of its method were published.",
  "Talon used discretely authored LODs; a typical scene held 40m source triangles.",
  "Hardware rasterisers are inefficient for pixel-sized triangles.",
  "Streaming cluster hierarchies interacts with Talon's existing I/O and destruction.",
  "No published method addressed destructible virtualised geometry."],
 advance=[
  "Render 1bn source triangles at 60fps on next-generation consoles.",
  "GPU culling and selection under 2.5ms.",
  "Compatibility with Talon streaming."],
 uncertainties=[
  ("Whether a cluster hierarchy can be built to avoid cracks between detail levels.", "Published details were incomplete."),
  ("Whether a compute rasteriser beats hardware rasterisation for tiny triangles on consoles.", "Console throughput unknown."),
  ("Whether streaming hierarchies fit memory budgets.", "Memory behaviour at scale unknown.")],
 chronology=[
  ("May 2021", "Cluster hierarchy builder", "Cracks in 3% of transitions"),
  ("July 2021", "Locked-boundary simplification", "No cracks"),
  ("September 2021", "GPU culling and selection", "3.4ms"),
  ("November 2021", "Compute rasteriser for small triangles", "2x faster for sub-pixel triangles"),
  ("January 2022", "Streaming integration", "Resident memory 1.8GB"),
  ("March 2022", "1bn-triangle test", "60fps; culling 2.1ms")],
 outcome=[
  "Resolved for static meshes: 1bn triangles at 60fps.",
  "Open for FY2023: foliage and skinned meshes.",
  "Asset conversion by artists is excluded."],
 era_notes=ERA),
"KFI-2022-001": dict(
 field="Computer science: distributed systems - rollback netcode scaled beyond small-session fighting games",
 dates="Started May 2021; FY2022 is year 1 of 4.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "Rollback netcode was established publicly for 2-8 player fighting games, which have tiny states.",
  "Kestrelfall's large-session titles used server-authoritative replication with client interpolation, adding about 100ms of perceived delay to other players' actions.",
  "Re-simulation cost scales with players and simulation complexity.",
  "Talon's game simulation was not designed for fast snapshot and restore.",
  "No published rollback implementation exceeded 16 players."],
 advance=[
  "Whole-world rollback for 24 or more players at 60Hz.",
  "Snapshot and restore under 1ms.",
  "Toward rollback for 100-player sessions."],
 uncertainties=[
  ("Whether the full simulation can be made snapshot-able and deterministic enough to re-simulate.", "Hidden state in a large codebase was unknown."),
  ("How re-simulation cost scales with players.", "Scaling had to be measured."),
  ("Whether rollback corrections remain acceptable at 24+ players.", "Visual correction frequency unknown.")],
 chronology=[
  ("May 2021", "State audit of simulation", "412 stateful systems identified"),
  ("August 2021", "Snapshot and restore", "0.8ms"),
  ("October 2021", "Determinism fixes", "Re-simulation identical in 99.98% of frames"),
  ("December 2021", "8-player rollback", "Stable"),
  ("February 2022", "Scaling tests", "24 players at 60Hz; 32 exceeds budget"),
  ("March 2022", "Analysis", "Re-simulation cost dominated by distant players")],
 outcome=[
  "Resolved: 24-player whole-world rollback at 60Hz.",
  "Open for FY2023: partial rollback by interest region.",
  "Game design of modes is excluded."],
 era_notes=ERA),
"KFI-2021-003": dict(
 field="Computer science: speech processing - speaker diarisation in crowded, noisy multiplayer voice chat",
 dates="Started May 2020; FY2022 is year 2 of 4.",
 people=["Gareth Lowndes, Head of Player Trust Technology (competent professional)"],
 baseline=[
  "At the start of FY2022 voice toxicity detection reached F1 0.71 in English at 1.8 seconds (FY2021 result).",
  "Detections could not be attributed to speakers in party chat; whole parties were penalised.",
  "An off-the-shelf diariser gave 41% diarisation error rate on six-speaker game chat.",
  "Game audio contains overlapping speech, game sounds and low-quality microphones.",
  "Published diarisation benchmarks used meetings and broadcasts."],
 advance=[
  "Diarisation error below 20% in six-speaker game chat.",
  "Per-speaker attribution of toxicity detections.",
  "Latency within the 2-second budget."],
 uncertainties=[
  ("Whether client voice-activity metadata can be combined with acoustic embeddings.", "Combination behaviour unknown."),
  ("Whether speaker embeddings work on low-quality headsets.", "Embedding robustness unknown."),
  ("Whether diarisation fits the latency budget.", "Online diarisation cost unknown.")],
 chronology=[
  ("April 2021", "Benchmark set of 1,200 party-chat sessions", "Off-the-shelf DER 41%"),
  ("July 2021", "Client voice-activity metadata", "DER 27%"),
  ("September 2021", "Game-audio speaker embeddings", "DER 19%"),
  ("November 2021", "Overlap-aware assignment", "DER 15%"),
  ("January 2022", "Streaming implementation", "Latency 1.9s"),
  ("March 2022", "Evaluation", "DER 14%")],
 outcome=[
  "Resolved: 14% diarisation error in six-speaker chat within budget.",
  "Open for FY2023: languages beyond English.",
  "Moderation operations are excluded."],
 era_notes=ERA),
"KFI-2020-002": dict(
 field="Computer science: machine learning - learned two-character interaction animation with contact constraints",
 dates="Started August 2019; FY2022 is year 3 of 4.",
 people=["Dr Bartosz Lewandowicz, Head of ML Animation then CTO (competent professional)", "Dr Ruth Ellery, Principal Animation Scientist (competent professional)"],
 baseline=[
  "At the start of FY2022 learned motion matching gave under 2cm foot-sliding and stable gait selection (FY2021 result).",
  "Interactions between two characters required hand-authored paired animations.",
  "Independently learned characters drifted apart, with 11cm average contact error.",
  "Published learned interaction work covered specific interactions such as dancing.",
  "Contact error above 4cm is visible."],
 advance=[
  "Contact error under 4cm across interaction types.",
  "No hand-authored pairing.",
  "Real-time performance."],
 uncertainties=[
  ("Whether conditioning on partner pose keeps contacts aligned.", "Coupled models can become unstable."),
  ("Whether learned correction plus IK avoids unnatural poses.", "Trade-off unknown."),
  ("Whether the model generalises to unseen body sizes.", "Generalisation unknown.")],
 chronology=[
  ("April 2021", "Paired capture data", "6 interaction types"),
  ("June 2021", "Joint model", "Contact error 6cm"),
  ("September 2021", "Learned correction step", "4.1cm"),
  ("November 2021", "IK constraints", "3.4cm"),
  ("January 2022", "Body-size variation", "Error rises to 5cm"),
  ("March 2022", "Retargeting augmentation", "3cm")],
 outcome=[
  "Resolved: 3cm contact error.",
  "Open for FY2023: ship and close remaining artefacts.",
  "Animation content creation is excluded."],
 era_notes=ERA),
"KFI-2019-002": dict(
 field="Computer science: machine learning - cross-title transfer of behavioural cheat-detection models without new labels",
 dates="Started May 2018; FY2022 is the final year.",
 people=["Gareth Lowndes, Head of Player Trust Technology (competent professional)"],
 baseline=[
  "At the start of FY2022 models reached 69% recall on humanised cheats at 1 in 110,000 false positives (FY2021 result).",
  "Models were trained on two titles; labelling a new title took about 5 months.",
  "Weapon and camera dynamics differ across titles.",
  "Published domain adaptation targeted images.",
  "Direct transfer gave 31% recall on a new title."],
 advance=[
  "At least 60% recall on new titles without new labels.",
  "Enforcement-grade false positives retained.",
  "Adaptation within weeks."],
 uncertainties=[
  ("Whether trajectory normalisation removes title-specific differences.", "Effect unknown."),
  ("Whether unsupervised adaptation preserves false-positive rates.", "Risk of drift."),
  ("Whether humanised-cheat robustness transfers.", "Unknown.")],
 chronology=[
  ("April 2021", "Direct transfer test", "31% recall"),
  ("June 2021", "Weapon and camera normalisation", "48%"),
  ("September 2021", "Unsupervised domain adaptation", "60%"),
  ("November 2021", "False-positive validation", "1 in 105,000"),
  ("February 2022", "Second new title", "65% recall"),
  ("March 2022", "Codification", "Complete")],
 outcome=[
  "Resolved: 65% recall on two new titles without labels.",
  "Workstream complete.",
  "Enforcement operations are excluded."],
 era_notes=ERA),
}

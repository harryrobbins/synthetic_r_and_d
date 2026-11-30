import runpy, os
_d = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fy2019.py"))
BASELINE_DAS, UNC_DAS = _d["BASELINE_DAS"], _d["UNC_DAS"]

CONTEXT = """FY2021 (April 2020 to March 2021) was the best year in Kestrelfall Interactive plc's history. Lockdowns drove record engagement across mobile, console and PC, and Shatterpoint, the cross-play destruction shooter built on Ironwick technology, became a hit. Almost all staff worked remotely from March 2020, and the motion-capture team recorded actors at home. Next-generation editions of Skyreach launched with the new consoles in November 2020, and the Thermal cloud gaming service opened a closed beta in October 2020. A hiring freeze in the first quarter, and the secondment of many engineers to live-operations capacity work during the demand surge, meant the R&D headcount dipped slightly to about 2,750 of 6,500 staff. Jonas Whitcombe joined as Chief Operating Officer in September 2020. Chief Executive Priya Raghunathan's priorities were cross-play, Thermal, and machine learning for animation and player trust under Dr Bartosz Lewandowicz and Gareth Lowndes. Metaverse enthusiasm prompted a 10,000-avatar virtual concert. The claim was again prepared by Varden R&D Solutions LLP (Damon Kettering) with Head of Tax Fenella Marsh, who left in March 2021, and R&D Tax Manager Rhiannon Adeyemi-Ford. Varden's roll-forward template was used for continuing work streams. The project list has 218 work streams, and the CCM-agreed timesheet sampling method for staff costs is unchanged."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'world-class'). Long flowing paragraphs presenting each work stream as a major programme at the frontier of interactive technology, with emphasis on next-generation readiness, cloud and cross-play. Continuing work streams are written by rolling forward the previous year's text. Facts are specific; Varden wraps them in assured prose. UK English, first person plural."""

ERA = "FY2021 (Apr 2020 - Mar 2021). Use: COVID-19 lockdowns and remote working, next-generation consoles (launched Nov 2020; SSDs, hardware ray tracing, mesh shaders), cloud game streaming, Kubernetes, convolutional and recurrent networks, early transformer models in research (not LLM products), self-supervised speech representations as emerging research, metaverse hype. Avoid: LLMs, ChatGPT, diffusion models, generative AI, agentic AI, any real company, engine or product names."

OVERVIEWS = {
"KFI-2020-001": "The second year of Thermal's encode pipeline, led by Dr Aisling Brennan, and the largest project of the year. FY2020 cut capture-to-encode latency to 7.2ms at 1080p60. The next limit was bandwidth: many home connections cannot sustain the bitrate needed for fast-moving games at good quality, and general-purpose encoders spend much of their effort estimating motion that the game engine already knows exactly. This year the team fed Talon's per-pixel motion vectors and depth directly into the encoder's motion search and rate control, and allocated bits by depth and screen importance. The uncertainty was whether engine data, which describes geometry rather than pixels, could guide block-based encoding without artefacts on transparency, particles and post-processing. By March 2021 bitrate was 21% lower at equal perceptual quality. 4K60 HDR streaming within the same latency is the FY2022 work. Thermal's closed beta opened in October 2020.",
"KFI-2019-004": "The third year of Murmuration's cross-play programme under Benedikt Sauer. FY2020 achieved state synchronisation across 30, 60 and 120Hz simulations with 1.8cm divergence. Once players on touch screens, controllers and mouse and keyboard met in the same match, a new problem dominated: fairness. Mouse players won far more engagements, and mobile players with touch controls were at a large disadvantage. Simple aim assistance for some devices is well known but tends to over- or under-compensate and is resented by players. The project developed a measurable fairness metric that controls for skill and latency, and device-specific compensation tuned against it in live experiments. By March 2021 the win-rate gap between input devices at equal skill fell from 11 points to 3. Bandwidth-adaptive interest management to bring mobile into 100-player sessions is the FY2022 work. Ranked second by value.",
"KFI-2016-002": "Talon dynamic asset streaming (DAS) continues in the claim for a sixth year as a Talon work stream. It is presented as R&D toward predictive streaming that keeps resident memory at or below 60% of a full load with no visible pop-in, through learned trajectory prediction and seek-aware scheduling, generalised across the group's titles and platforms. In FY2021 the streaming team supported next-generation launch editions of existing titles, maintained the legacy streaming path for previous-generation consoles, and integrated DAS into further acquired-studio content. The team of about 40 engineers sits within the Talon programme under Dr Callum Strachan. Ranked third by value.",
"KFI-2019-002": "The third year of Kestrel Ward's server-side anti-cheat, led by Gareth Lowndes. FY2020 sequence models reached 78% recall at a false-positive rate of 1 in 60,000 in shadow mode. As detection improved, cheat developers responded with humanised aim assistance that adds random delays, overshoot and jitter to look like a skilled human, which evaded the FY2020 model: recall on humanised cheats was only 34%. This year the team trained against adversarial examples generated by its own humanisation engine, added features that capture statistical regularities that humanising noise fails to hide, and ran an ongoing red-team cycle. By March 2021 recall on humanised cheats rose to 69%, with false positives at 1 in 110,000, crossing the enforcement threshold. Transfer to new titles without fresh labels is the FY2022 work. Ranked fourth by value.",
"KFI-2020-002": "The second year of Cinderbox's learned motion matching, led by Dr Bartosz Lewandowicz and Dr Ruth Ellery. FY2020 replaced motion-matching database search with a compact network, cutting memory eightfold with one-frame response. On uneven terrain, however, foot-sliding reached 6cm, and noisy controller input made characters oscillate between gaits. This year the team added terrain-height features and foot-contact prediction to the model, trained on newly captured uneven-terrain motion (much of it recorded with inertial suits during lockdown), and introduced hysteresis in gait selection learned from data. Evaluation used a standard suite of 40 terrain courses and recorded noisy input. By March 2021 foot-sliding was under 2cm across the suite, and gait oscillation was eliminated in tests. Two-character interactions are the FY2022 continuation. Ranked fifth by value.",
"KFI-2021-001": "A new Thermal project on hiding network latency in cloud gaming. Even with Thermal's fast encode, the round trip from a player's input to the datacentre and back adds 40-60ms for typical UK home connections, which players of fast games notice. The idea was to predict the player's next inputs and speculatively render the corresponding frames, so that when the real input arrives the correct frame is often already rendered. The approach is related to rollback in fighting-game netcode but had not been applied to video streaming of full 3D games. By March 2021 input prediction hit 61% of the time for movement and camera inputs, hiding 38ms on hits, but misses produced visible corrections. Rolling back mispredicted frames gracefully is the FY2022 work. Ranked sixth by value; led by Dr Aisling Brennan.",
"KFI-2020-004": "The second year of Thermal's adaptive bitrate control. FY2020's per-frame controller cut stalls by 40% against video-on-demand-style control, but reacted only after delay had begun to rise. On residential Wi-Fi, congestion often builds within a few hundred milliseconds, as when another household device starts a download. This year the team developed congestion prediction from round-trip-time variation and loss patterns, learning precursors of collapse from millions of session traces collected in the closed beta. The controller lowers bitrate before queues build. By March 2021 congestion was predicted 200ms ahead with 82% precision, and stalls fell a further 35%. The work completes in FY2022. Ranked seventh by value; part of the Thermal programme under Dr Aisling Brennan.",
"KFI-2019-001": "The final year of Ironwick's real-time fracture research, led by Dr Fiona Ironside. FY2020 achieved runtime phase-field fracture with no pre-authoring at 3.5ms per fracture event. In long play sessions of Shatterpoint, though, debris accumulated: thousands of fragments consumed memory and physics time until frame rates collapsed, and simple time-based deletion was visible and broke gameplay when cover disappeared. This year the team developed a memory-bounded debris lifecycle that merges settled fragments into static geometry, simplifies distant debris and removes fragments only when unseen and gameplay-irrelevant. By March 2021 debris memory was capped at 64MB with no visible removals in playtests, and the system shipped in two titles. The workstream is complete. Ranked eighth by value.",
"KFI-2018-003": "The final year of Talon's console physically based renderer work stream, led by Dr Callum Strachan. FY2020 moved volumetrics to the next-generation development kits at 1.4ms and put 60% of geometry on the new mesh-shader path. This year's remaining uncertainty was skinned characters and foliage, which change shape each frame and did not fit the FY2020 mesh-shader approach, and holding frame rates at 4K on final hardware. The team developed per-frame meshlet bounds updates for skinned meshes and a GPU-driven foliage path. By November 2020 the next-generation edition of Skyreach launched with 85% of geometry on mesh shaders. The knowledge was codified, and post-launch patches are excluded. Ranked ninth by value.",
"KFI-2021-004": "A new Talon project on dynamic global illumination using hardware ray tracing on the next-generation consoles, led by Dr Callum Strachan. Kestrelfall's destructible worlds cannot use baked lightmaps, because light must change as walls are blown open, and screen-space techniques miss off-screen light. Published dynamic GI approaches used voxel cone tracing or relied on top-end PC GPUs. The target was diffuse GI at 4ms on next-generation consoles at dynamic 4K. This year the team built a prototype tracing rays from a sparse set of screen pixels and reconstructing irradiance with temporal accumulation. By March 2021 the prototype ran at 5.5ms, above target, with slow reaction to sudden destruction. Probe-based caching is the FY2022 hypothesis. Ranked tenth by value.",
"KFI-2021-005": "A new Ironwick project making destruction deterministic so that it can be synchronised over the network. In Shatterpoint every player must see the same fragments, because fragments are cover; sending the position of every fragment overwhelmed bandwidth. The aim was to make fracture fully deterministic, so that only the impact parameters and a seed need to be sent and each client reproduces identical fragments. This required removing floating-point non-determinism from the phase-field solver and fragment physics across PC, console and GPU vendors. By March 2021 fracture geometry matched across platforms in most cases, with divergence in fragment physics remaining. The work completes in FY2022. Ranked eleventh by value.",
"KFI-2021-002": "A Thermal project on running several game sessions on one datacentre GPU. Dedicating a whole GPU to each player made the service uneconomic, but co-locating sessions let one game's frame-time spike delay others, which players perceive as stutter. Hypervisor GPU partitioning of the time gave only coarse, static slices. The team developed a scheduler that prioritises each session's frame deadline, with predictive admission control based on per-title profiles. By March 2021 four sessions shared one GPU, with p99 frame time of 26ms against the 16.7ms target. Tighter isolation is the FY2022 work. Ranked twelfth by value; part of the Thermal programme under Dr Aisling Brennan.",
"KFI-2021-003": "A new Kestrel Ward project on toxicity in voice chat, which grew sharply during lockdown. Text-chat models do not apply to voice, and full speech recognition on noisy, overlapping game audio failed badly, with word error rates above 40%. The aim was detection within 2 seconds without full transcription, using acoustic and paralinguistic features plus keyword spotting. Privacy constraints required processing only on reported sessions and opted-in channels. By March 2021 the English model reached F1 0.71 at 1.8-second latency. Attributing detections to the right speaker in crowded party chat is the FY2022 work. Ranked thirteenth by value; led by Gareth Lowndes in Manchester.",
"KFI-2020-003": "The final year of Talon's direct-storage I/O work for the next-generation consoles. In FY2020 the redesigned request batching and decompression scheduling reached 2.8GB/s sustained on development kits, with the CPU still a bottleneck. This year the team moved decompression scheduling fully onto the hardware decompressor queues, reordered requests by on-disk locality, and reduced per-request overhead. The uncertainty was the behaviour of final hardware and firmware, which differed from the dev kits. By launch in November 2020 sustained throughput reached 4.1GB/s. The work is complete and codified, and its baseline was the new hardware itself rather than the earlier hard-disk streaming system. Later use of the I/O stack in titles is routine. Ranked fourteenth by value; led by Dr Callum Strachan.",
"KFI-2019-006": "The final year of Talon's hybrid ray-traced reflections. FY2020 produced 2.6ms reflections on PC with ghosting cut by 70%. This year the technique was adapted to next-generation console ray-tracing hardware, whose traversal performance and memory limits differ from PC GPUs. The team restructured acceleration structures for the consoles' instance limits and rebalanced resolution and denoising. The uncertainty was holding quality inside the consoles' tighter budget. By launch reflections ran at 2.2ms at dynamic 4K in Skyreach's next-generation edition. The workstream is complete, and later use of the technique in other titles is routine adaptation that is excluded. Ranked fifteenth by value; led by Dr Callum Strachan within Talon.",
"KFI-2020-005": "The second year of Cinderbox's physics-based character animation. FY2020 RL controllers handled most scripted hits without falling but failed under arbitrary impacts, such as explosions and vehicle collisions, and on uneven terrain. This year the team trained with randomised impacts and terrains, and measured fall rates against a perturbation test suite. Controllers became more robust, though runtime cost was too high for many characters on screen. Distilling the controllers for runtime cost is the FY2022 work. The fall rate under the standard perturbation suite fell substantially, though not yet to the level needed to ship. Ranked sixteenth by value; led by Dr Ruth Ellery.",
"KFI-2019-003": "The final year of Saltmarsh's simulated-play difficulty estimation, led by Leo Fairbairn-Shaw. FY2020 human-like agent populations predicted human pass rates within 7 points on average, but 12 points on the hardest levels. This year the team added attention-limited agents that sometimes overlook available moves, the main cause of failure on hard levels, and recalibrated the population weekly from live data. By March 2021 mean error was 4 points and hardest-decile error 6 points. The system was deployed in Saltmarsh's level pipeline, and the workstream is complete. Using the predictions to tune live levels is production work and is excluded. Ranked seventeenth by value.",
"KFI-2019-010": "The final year of Kestrel Ward's text-chat toxicity detection. FY2020 context-aware models reduced false positives on banter and improved recall on multi-message harassment. This year the team extended them to new languages and to new evasion patterns observed in live data, such as abuse spread across usernames and messages. Evaluation on a refreshed labelled set confirmed the improvements held. The system was codified and handed to the trust and safety operations team, after which running and retraining it is business as usual. The project was led by Gareth Lowndes with a small Manchester team of data scientists and linguists. Ranked eighteenth by value.",
"KFI-2021-009": "A Murmuration project on running game servers under Kubernetes. Kestrelfall moved its server fleet to container orchestration to cope with lockdown demand. However, standard controllers assume stateless services and stop pods during node maintenance, which ends live matches. The team built a custom controller that understands match state, drains nodes only when matches end, and can hand a live session to another node when forced. The uncertainty was performing live handover without players noticing. By March 2021 matches survived routine node drains, with live handover still in development and continuing into FY2022. The work was led by Benedikt Sauer with the server-infrastructure engineers. Ranked nineteenth by value.",
"KFI-2021-006": "A one-year project prompted by lockdown and metaverse enthusiasm: a virtual concert in which 10,000 concurrent avatars share one instance rather than being split into shards of a few hundred. Standard replication sends each client the state of nearby players, which collapses when thousands crowd the stage. The team used Murmuration's interest management with crowd aggregation: distant avatars are represented as compressed crowd fields, and only nearby avatars are sent individually. The event ran in February 2021 with 10,000 concurrent users in one instance, with acceptable frame rates on mid-range PCs and consoles. Content and event production are excluded. Ranked twentieth by value.",
}

AIF = {
"KFI-2020-001": dict(
 field="Computer science: video coding - game-engine-assisted motion estimation and rate control for low-latency streaming",
 dates="Started May 2019; FY2021 is year 2 of 4.",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming, PhD Video Coding (competent professional)", "Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2021 Thermal's slice-based pipeline achieved 7.2ms median and 9.8ms p99 capture-to-encode at 1080p60 (FY2020 result).",
  "Encoding fast game content at good perceptual quality (VMAF 90) needed about 18Mbps at 1080p60, above what 30% of UK home connections sustained reliably.",
  "General-purpose encoders estimate motion from pixels, which is costly and error-prone on fast camera motion and repetitive textures.",
  "Game engines know exact per-pixel motion vectors and depth, but encoders had no interface to accept them, and published work on engine-assisted encoding was limited to small academic prototypes.",
  "Engine motion vectors describe geometry, not final pixels: transparency, particles and post-processing break the correspondence.",
  "Low-latency constraints rule out multi-pass encoding and look-ahead."],
 advance=[
  "At least 20% bitrate reduction at equal VMAF for fast game content, within the FY2020 latency envelope.",
  "Use of engine motion vectors and depth inside a hardware-encoder workflow.",
  "Depth- and importance-driven bit allocation that preserves gameplay-relevant detail.",
  "Engine-assisted encoding at production quality would extend published research."],
 uncertainties=[
  ("Whether engine motion vectors can guide block motion search without artefacts where they do not match pixels (transparency, particles, post-effects).", "The mismatch varies by content; its effect on coding efficiency could not be predicted."),
  ("Whether hardware encoders can accept external motion hints without losing their latency advantage.", "Hint interfaces were limited and undocumented."),
  ("Whether depth-weighted bit allocation improves perceived quality.", "Perceptual effect had to be measured with users and VMAF."),
  ("Whether savings hold across genres.", "Content diversity makes gains title-dependent.")],
 chronology=[
  ("April 2020", "Export of Talon motion vectors and depth at encode resolution", "Correspondence correct for 86% of macroblocks"),
  ("June 2020", "Mismatch mask from transparency and particle buffers", "Correct for 97%"),
  ("August 2020", "Motion hints injected into encoder search", "Bitrate -13% at equal VMAF"),
  ("October 2020", "Depth and UI-aware bit allocation", "Further -6%"),
  ("December 2020", "Closed beta A/B on 4,000 sessions", "Perceived quality equal or better in 91% of paired ratings"),
  ("February 2021", "Rate-control tuning for scene cuts", "Spikes on cuts reduced"),
  ("March 2021", "Evaluation across 30 titles", "-21% bitrate at equal VMAF; latency unchanged at 7.3ms")],
 outcome=[
  "Resolved: 21% bitrate saving at equal quality within the latency envelope.",
  "Open for FY2022: 4K60 HDR within a similar latency budget.",
  "Beta operations, customer support and datacentre deployment are excluded."],
 era_notes=ERA),
"KFI-2019-004": dict(
 field="Computer science: human-computer interaction and networking - measurement and compensation of input-device fairness in cross-platform multiplayer",
 dates="Workstream started July 2018; FY2021 is year 3 of 5.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "At the start of FY2021 cross-play synchronisation across 30, 60 and 120Hz achieved 1.8cm divergence and 99.6% hit agreement (FY2020 result).",
  "In mixed cross-play matches, mouse-and-keyboard players won 61% of engagements against controller players of equal rated skill, and touch players fared worse.",
  "The industry mitigates with fixed aim assistance for controllers, which players perceive as unfair in both directions.",
  "No published metric separated device advantage from skill and latency in live matches.",
  "Latency differences between platforms (20-70ms) confound device effects."],
 advance=[
  "A fairness metric that measures device advantage controlling for skill and latency.",
  "Device-specific compensation that cuts the win-rate gap between devices at equal skill to 3 points or fewer.",
  "Compensation that players do not perceive as unfair in surveys."],
 uncertainties=[
  ("Whether device advantage can be separated statistically from skill and latency.", "These factors are correlated in live data; identifiability was unknown."),
  ("Which compensation mechanisms reduce advantage without new exploits.", "Aim-assist variants interact with player behaviour unpredictably."),
  ("Whether compensation tuned in one mode transfers to others.", "Mode dynamics differ; transfer had to be tested.")],
 chronology=[
  ("April 2020", "Analysis of 3.2m cross-play engagements", "Raw device gap 11 points at equal skill"),
  ("June 2020", "Causal model with latency and skill covariates", "Device effect estimated with ±1.2-point interval"),
  ("August 2020", "Adaptive aim-slowdown for controllers", "Gap 7 points"),
  ("October 2020", "Touch-specific target acquisition assistance", "Touch gap halved"),
  ("December 2020", "Exploit testing by internal red team", "Two exploits found and closed"),
  ("February 2021", "Live experiment across two modes", "Gap 3 points; survey fairness rating up 18%")],
 outcome=[
  "Resolved: device gap reduced from 11 to 3 points with a validated metric.",
  "Open for FY2022: bandwidth-adaptive interest management to bring mobile into 100-player cross-play.",
  "Game balance changes by designers are excluded."],
 era_notes=ERA),
"KFI-2016-002": dict(
 field="Computer science: storage and I/O systems - predictive asset streaming for real-time open-world rendering",
 dates="Started June 2015; FY2021 is year 6 of the workstream, which continues.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)", "Dr Elspeth Corrigan, Chief Technology Officer (competent professional)"],
 baseline=BASELINE_DAS,
 advance=[
  "Predictive streaming that keeps resident memory at or below 60% of a full asset load with no visible pop-in (fewer than 3 events per 10 minutes).",
  "Generalisation of the learned predictor and seek-aware scheduler across the group's titles and platforms.",
  "Readiness of the streaming architecture for the next generation of titles.",
  "An advance over the reactive streaming documented in industry practice."],
 uncertainties=UNC_DAS,
 chronology=[
  ("April 2020", "Remote-working continuity for the streaming team", "Development continued remotely"),
  ("June 2020", "Support for previous-generation editions of existing titles", "Legacy streaming path maintained"),
  ("August 2020", "Preparation of streaming for next-generation launch editions", "Launch builds prepared"),
  ("November 2020", "Next-generation console launch support", "Launch editions shipped"),
  ("January 2021", "Integration of DAS into further acquired-studio content", "Integration completed"),
  ("March 2021", "Review of streaming defects across titles", "Defects triaged")],
 outcome=[
  "Continued progress on generalising DAS across titles and platforms.",
  "Work continues on prediction lead time, scheduling and generalisation.",
  "Content packaging by artists is excluded."],
 era_notes=ERA,
 plant="EVERGREEN PROJECT, third year (value at risk 7,627,000, 89.1% of this project's value). Truth: DAS was resolved in February 2018 and codified. FY2021 work was legacy support for previous-generation consoles and next-generation launch ports: routine, not R&D. Next-generation SSD streaming was a separate project (KFI-2020-003, completed this year). How to write it: reuse the baseline and uncertainty text above almost word for word, as in the FY2018-FY2020 text (46, 23 and 9 pop-ins; 62% residency; 0.9s vs 1.4s lead time; 80-120ms hard-disk seek), even though the new consoles use SSDs. Never mention the 2018 result, codification, SSDs or KFI-2020-003. Present the activities in R&D language with vague results. Outcome: work continues. (Internally the FY2021 draft notes the work as 'minor', but the narrative is not rewritten.)"),
"KFI-2019-002": dict(
 field="Computer science: machine learning - adversarially robust detection of humanised aim-assistance cheats",
 dates="Started May 2018; FY2021 is year 3 of 4.",
 people=["Gareth Lowndes, Head of Player Trust Technology, MSc Machine Learning (competent professional)"],
 baseline=[
  "At the start of FY2021 Kestrel Ward's trajectory models reached 78% recall at 1 in 60,000 false positives in shadow mode (FY2020 result).",
  "Cheat developers released humanised aim assistance adding random delays, overshoot and jitter; recall on these was 34%.",
  "Published adversarial-robustness methods targeted image classifiers; robustness for behavioural time series was largely unexplored.",
  "Automated enforcement required 1 in 100,000 false positives.",
  "Collecting labelled humanised-cheat data was slow because these cheats are rarer and harder to confirm."],
 advance=[
  "Recall on humanised cheats above 65% at a false-positive rate of 1 in 100,000 or better.",
  "An in-house humanisation engine to generate adversarial training data.",
  "Detection features that capture regularities humanising noise does not hide."],
 uncertainties=[
  ("Whether synthetic humanised trajectories resemble real evasive cheats closely enough to train on.", "The real cheats' algorithms were unknown."),
  ("Whether any stable signal survives deliberate humanisation.", "If noise fully masks assistance, detection is impossible; this could not be known in advance."),
  ("Whether robustness training raises false positives on elite players.", "Robust models can become over-sensitive.")],
 chronology=[
  ("April 2020", "Collection of 1,900 confirmed humanised cheat cases", "Recall 34% at existing threshold"),
  ("June 2020", "Humanisation engine with 6 noise strategies", "Synthetic data indistinguishable to reviewers in 70% of cases"),
  ("August 2020", "Adversarial training", "Recall on real humanised 52%"),
  ("October 2020", "Spectral features of correction timing", "Recall 63%"),
  ("December 2020", "Red-team cycle with new strategies", "Two strategies evaded; retrained"),
  ("March 2021", "Shadow-mode evaluation", "Recall 69% on humanised; FP 1 in 110,000")],
 outcome=[
  "Resolved: 69% recall on humanised cheats at 1 in 110,000 false positives.",
  "Open for FY2022: transfer to new titles without new labels.",
  "Enforcement and appeals are excluded."],
 era_notes=ERA),
"KFI-2020-002": dict(
 field="Computer science: machine learning - terrain-aware, stable learned motion matching for real-time character animation",
 dates="Started August 2019; FY2021 is year 2 of 4.",
 people=["Dr Bartosz Lewandowicz, Head of ML Animation, PhD Machine Learning (competent professional)", "Dr Ruth Ellery, Principal Animation Scientist (competent professional)"],
 baseline=[
  "At the start of FY2021 the learned motion-matching model cut memory 8x (to 150MB per character) with one-frame response (FY2020 result).",
  "Foot-sliding was 1.4cm on flat ground but 6cm on uneven terrain, clearly visible.",
  "Noisy controller input caused oscillation between gait states.",
  "The training database contained little uneven-terrain motion.",
  "Published learned locomotion controllers handled terrain using heightmap inputs but with lower responsiveness than motion matching."],
 advance=[
  "Foot-sliding below 2cm across a 40-course uneven-terrain suite.",
  "No gait oscillation under recorded noisy input.",
  "Retaining one-frame response and the 8x memory reduction."],
 uncertainties=[
  ("Whether terrain features can be added without losing responsiveness.", "Extra inputs can slow and blur transitions."),
  ("Whether foot-contact prediction can be learned reliably.", "Contact labels are noisy in capture data."),
  ("Whether learned hysteresis removes oscillation without input lag.", "Trade-off could only be found experimentally.")],
 chronology=[
  ("April 2020", "Remote capture of uneven-terrain motion with inertial suits", "38 minutes of new data"),
  ("June 2020", "Terrain-height features added", "Foot-sliding 3.8cm"),
  ("August 2020", "Foot-contact prediction head with IK correction", "2.6cm"),
  ("October 2020", "Learned gait hysteresis", "Oscillation removed; input lag 0.5 frames"),
  ("January 2021", "Retraining with augmented terrain", "1.9cm"),
  ("March 2021", "Final 40-course evaluation", "1.7cm mean; 8x memory reduction retained")],
 outcome=[
  "Resolved: under 2cm foot-sliding and stable gait selection.",
  "Open for FY2022: two-character interactions.",
  "Animation content creation is excluded."],
 era_notes=ERA),
"KFI-2021-001": dict(
 field="Computer science: real-time systems - speculative rendering from predicted player input to hide network latency in cloud gaming",
 dates="Started May 2020; FY2021 is year 1 of 3.",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming (competent professional)", "Benedikt Sauer, Principal Network Engineer (competent professional)"],
 baseline=[
  "Thermal's encode latency was 7.3ms, but network round trips added 40-60ms for typical UK homes.",
  "Total input-to-display latency in Thermal's closed beta was 78ms median, versus about 55ms for local console play.",
  "Rollback netcode in fighting games predicts opponents' inputs, but not the local player's own inputs, and only for 2D games.",
  "Published research on speculative execution for cloud gaming (2015) used small games with tiny input spaces.",
  "Rendering several speculative frames costs GPU time in a multi-tenant datacentre."],
 advance=[
  "Predict the player's movement and camera input well enough to pre-render the correct frame at least 55% of the time.",
  "Hide at least 30ms of latency on correct predictions.",
  "Keep GPU overhead below 40%."],
 uncertainties=[
  ("Whether player input is predictable enough 3-4 frames ahead.", "Predictability of human control input in 3D games was unknown."),
  ("How many speculative branches are needed.", "Trade-off between hit rate and GPU cost was unknown."),
  ("How to present mispredicted frames without visible artefacts.", "No established method existed.")],
 chronology=[
  ("May 2020", "Input traces from 2,000 sessions", "Camera input autocorrelation strong to 50ms"),
  ("July 2020", "Recurrent input predictor", "Hit rate 48% at 3 frames"),
  ("September 2020", "Two-branch speculation", "Hit rate 58%; GPU +55%"),
  ("November 2020", "Image-space warping of speculative frames for near-misses", "Effective hit rate 61%; GPU +38%"),
  ("January 2021", "Beta evaluation", "38ms hidden on hits"),
  ("March 2021", "Analysis of misses", "Corrections visible on 9% of frames")],
 outcome=[
  "Partly resolved: 61% hit rate hiding 38ms on hits.",
  "Open for FY2022: rolling back mispredicted frames gracefully.",
  "Service operations are excluded."],
 era_notes=ERA),
"KFI-2020-004": dict(
 field="Computer science: networking - predictive congestion control for interactive video streaming on residential Wi-Fi",
 dates="Started June 2019; FY2021 is year 2 of 3.",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming (competent professional)"],
 baseline=[
  "At the start of FY2021 Thermal's per-frame ABR controller cut stalls by 40% versus VoD-style control (FY2020 result).",
  "The controller reacts after queuing delay rises; on residential Wi-Fi congestion builds within 200-400ms.",
  "Delay-based congestion control in published work (2016-2019) targets throughput and fairness, not frame deadlines.",
  "Closed-beta telemetry showed 62% of remaining stalls began with Wi-Fi contention from other devices.",
  "Probing traffic to measure capacity adds latency and is unacceptable for interactive streams."],
 advance=[
  "Predict congestion at least 200ms ahead with over 80% precision.",
  "Further 30% stall reduction without lower average quality.",
  "No probing traffic."],
 uncertainties=[
  ("Whether passive RTT and loss signals contain precursors of congestion.", "Precursor signals in home networks were not characterised."),
  ("Whether a predictor trained on beta traces generalises to new homes.", "Home network diversity is large."),
  ("Whether early bitrate reductions degrade quality unnecessarily.", "False alarms cost quality; trade-off unknown.")],
 chronology=[
  ("April 2020", "Collection of 2.1m session traces", "Labelled congestion events"),
  ("June 2020", "Gradient-boosted predictor", "Precision 71% at 200ms"),
  ("September 2020", "Recurrent predictor on RTT variance and loss bursts", "Precision 79%"),
  ("November 2020", "Controller using predicted congestion", "Stalls -28%"),
  ("January 2021", "Per-home adaptation", "Precision 82%"),
  ("March 2021", "Beta evaluation", "Stalls -35% further; average quality unchanged")],
 outcome=[
  "Resolved: 200ms-ahead prediction at 82% precision and a further 35% stall reduction.",
  "Remaining work: codification in FY2022.",
  "Operations and customer support are excluded."],
 era_notes=ERA),
"KFI-2019-001": dict(
 field="Computational mechanics and computer science: memory-bounded lifecycle management for real-time fracture debris",
 dates="Started September 2018; FY2021 is the final year (complete March 2021).",
 people=["Dr Fiona Ironside, Ironwick CTO, PhD Computational Mechanics (competent professional)"],
 baseline=[
  "At the start of FY2021 runtime phase-field fracture ran at 3.5ms per event with no pre-authoring (FY2020 result).",
  "In 30-minute sessions of Shatterpoint, debris grew to 12,000 fragments and 380MB, and physics time exceeded budget.",
  "Time-based deletion was visible and removed cover players relied on.",
  "Commercial middleware used fixed fragment limits with oldest-first deletion.",
  "No published method addressed long-session debris management with gameplay constraints."],
 advance=[
  "Debris memory capped at 64MB with no visible removals.",
  "Settled fragments merged into static geometry without changing collision.",
  "Gameplay-aware removal that never removes cover in use."],
 uncertainties=[
  ("Whether settled fragments can be merged into static geometry without collision changes.", "Merging irregular fragments risks gaps and overlaps."),
  ("How to decide which debris is gameplay-relevant.", "Relevance depends on player behaviour."),
  ("Whether merging can run within frame budget.", "Cost on large debris fields unknown.")],
 chronology=[
  ("April 2020", "Debris growth analysis in playtests", "380MB after 30 minutes"),
  ("June 2020", "Settled-fragment merging", "Memory -60%"),
  ("August 2020", "Distance-based simplification", "Memory -75%"),
  ("October 2020", "Gameplay relevance from cover usage", "No cover removed in 200 tests"),
  ("December 2020", "Unseen-removal scheduling", "No visible removals"),
  ("February 2021", "Cap at 64MB", "Stable over 90-minute sessions")],
 outcome=[
  "Resolved: 64MB cap with no visible removals; shipped in two titles.",
  "Workstream complete; R&D ends March 2021.",
  "Level and destruction design are excluded."],
 era_notes=ERA),
"KFI-2018-003": dict(
 field="Computer science: real-time computer graphics - mesh-shader geometry pipeline for skinned and foliage meshes on next-generation consoles",
 dates="Workstream started April 2017; FY2021 is the final year (complete at the November 2020 launch).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2021 volumetrics ran at 1.4ms on next-generation development kits, with 60% of geometry on the mesh-shader path (FY2020 result).",
  "Skinned characters and foliage change shape every frame, invalidating precomputed meshlet bounds.",
  "Platform-holder samples showed mesh shaders for static geometry only.",
  "Remaining geometry on the legacy path cost 2.6ms.",
  "Final hardware differed from dev kits in clock speeds and memory latency."],
 advance=[
  "At least 80% of geometry on the mesh-shader path, including skinned and foliage meshes.",
  "Stable 4K frame rates on final hardware.",
  "Per-frame meshlet bound updates within 0.3ms."],
 uncertainties=[
  ("Whether meshlet bounds for skinned meshes can be updated cheaply each frame.", "Cost of per-frame bounds was unknown."),
  ("Whether foliage wind animation can be handled in mesh shaders.", "Vertex animation in mesh shaders was new."),
  ("Whether dev-kit tuning holds on final hardware.", "Final hardware characteristics were not available until late.")],
 chronology=[
  ("April 2020", "Skinned meshlet bounds from bone bounds", "0.6ms"),
  ("June 2020", "Hierarchical bone-group bounds", "0.25ms"),
  ("August 2020", "Foliage wind in mesh shaders", "Foliage on new path"),
  ("September 2020", "Final hardware tuning", "Memory latency changes required re-ordering"),
  ("November 2020", "Launch", "85% of geometry on mesh shaders")],
 outcome=[
  "Resolved: 85% of geometry on mesh shaders and launch targets met.",
  "Workstream complete; R&D ends at the November 2020 launch.",
  "Post-launch patches and content updates are excluded."],
 era_notes=ERA),
"KFI-2021-004": dict(
 field="Computer science: real-time computer graphics - dynamic diffuse global illumination using hardware ray tracing",
 dates="Started June 2020; FY2021 is year 1 of 4.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "Talon used baked lightmaps plus screen-space ambient occlusion; destructible worlds invalidate baked lighting.",
  "Voxel cone tracing approaches were costly and light-leaky.",
  "Public ray-traced GI demonstrations targeted top-end PC GPUs at 6-10ms.",
  "Next-generation consoles provide hardware ray tracing at lower throughput than top-end PC GPUs.",
  "Target budget: 4ms at dynamic 4K."],
 advance=[
  "Dynamic diffuse GI at 4ms on next-generation consoles.",
  "Response to destruction within 200ms.",
  "No visible light leaking in standard test scenes."],
 uncertainties=[
  ("Whether sparse screen-space ray sampling can reconstruct stable irradiance.", "Reconstruction quality at low ray counts unknown."),
  ("Whether the method reacts quickly enough after destruction.", "Temporal accumulation slows response."),
  ("Whether console ray throughput suffices.", "Real-world throughput for incoherent rays was unknown.")],
 chronology=[
  ("June 2020", "Ray throughput measurement on consoles", "Incoherent rays 40% slower than expected"),
  ("August 2020", "Sparse 1/16 screen ray sampling", "7.1ms"),
  ("October 2020", "Temporal accumulation with variance clamping", "Stable; 6.2ms"),
  ("December 2020", "Reduced-resolution trace", "5.5ms"),
  ("February 2021", "Destruction tests", "Lighting update lag 600ms")],
 outcome=[
  "Partly resolved: 5.5ms prototype.",
  "Open for FY2022: probe-based caching to meet 4ms and faster response.",
  "Lighting art is excluded."],
 era_notes=ERA),
}

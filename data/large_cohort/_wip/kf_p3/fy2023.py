CONTEXT = """FY2023 (April 2022 to March 2023) was a difficult year for Kestrelfall Interactive plc. Mobile spending slowed after the pandemic, turnover fell and profit dropped sharply. In September 2022 Chief Executive Priya Raghunathan announced the closure of Thermal, the group's cloud game streaming service, which shut in January 2023 with a large write-down. In January 2023 about 1,100 roles (16%) were cut, including the Thermal team; Thermal director Dr Aisling Brennan left. Natasha Oyelaran became CFO, and an activist investor built a stake and pressed for cost discipline. Headcount ended the year at about 5,800, with some 2,600 people having time apportioned to R&D. Under CTO Dr Bartosz Lewandowicz, R&D concentrated on next-generation rendering (virtualised geometry and ray-traced lighting), large-session netcode and rollback, learned animation, and player trust. Thermal's input-prediction research was transferred into native netcode before the team left, and no work after the closure announcement is claimed. In autumn 2022, after public image diffusion models appeared, a small feasibility study on generated game textures began, and Dr Hana Mirkovic was hired in February 2023 to lead a generative content group. The claim was prepared by Varden R&D Solutions LLP (Damon Kettering) with Group Tax Director Owain Pritchard and R&D Tax Manager Rhiannon Adeyemi-Ford. It covers 155 work streams, and staff costs use the unchanged CCM-agreed timesheet sampling method."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'world-class'). Long flowing paragraphs presenting each work stream as a major programme at the frontier of interactive technology. Under the Group Tax Director's review the text cites year-specific results with numbers, but the tone remains assured. Closed work (Thermal) is described as concluded at the closure. UK English, first person plural."""

ERA = "FY2023 (Apr 2022 - Mar 2023). Use: next-generation consoles, hardware ray tracing, virtualised geometry, rollback netcode, transformers and self-supervised models, latent diffusion image models (public from August 2022) only for the texture feasibility study, chat-style LLM assistants only from December 2022 and only as context, MLOps. Avoid: agentic AI, LLM-based products in Kestrelfall's own work, 'generative AI strategy' language before late 2022, any real company, engine or product names."

OVERVIEWS = {
"KFI-2022-003": "The largest project of the year: the second year of Talon's virtualised micro-polygon geometry, led by Dr Callum Strachan. FY2022 rendered a 1bn-source-triangle scene at 60fps on next-generation consoles, but only for static meshes. Kestrelfall's worlds are dominated by foliage that sways in the wind and by skinned characters, whose shape changes every frame. That invalidates the precomputed cluster hierarchy on which virtualised geometry depends, so these assets still used authored levels of detail. This year the team developed per-frame refitting of cluster bounds for animated meshes, a deformation-aware simplification that keeps detail-level transitions crack-free under animation, and a wind model that works on cluster data. By March 2023 foliage and 200 skinned characters ran on the virtualised path, with cluster rebuild at 0.9ms per frame. High-end mobile GPUs without mesh shaders are the FY2024 target. Ranked first by value.",
"KFI-2022-001": "The second year of Murmuration's large-session rollback netcode, led by Benedikt Sauer. FY2022 achieved whole-world rollback for 24 players at 60Hz; beyond that, re-simulating the whole world after each misprediction exceeded the frame budget, and most cost came from distant players. This year the team developed partial rollback by interest region: each client rolls back and re-simulates only the region its mispredicted inputs can affect, with consistency rules at region boundaries. The uncertainty was whether regional rollback could keep simulation consistent where regions interact, such as long-range projectiles crossing boundaries. By March 2023 regional rollback supported 64 players at 60Hz with boundary inconsistencies in under 0.1% of frames. Bringing mobile clients into rollback sessions, using input prediction transferred from Thermal, is the FY2024 work. Ranked second by value.",
"KFI-2022-002": "The second year of Plumage's audio-driven facial animation, led by Dr Ruth Ellery. FY2022 cut lip-sync error by 35% across 12 languages compared with an English-trained baseline, but faces stayed close to neutral: dialogue delivered angrily or tearfully looked flat. Emotion is partly audible in the voice, but separating it from phonetic content is hard, and published audio-to-face models conditioned on emotion labels tended to exaggerate or collapse to neutral. The team added a learned emotion embedding from audio with optional designer override, trained on newly captured emotional performances, and a loss that preserves lip-sync accuracy while allowing expressive upper-face motion. By March 2023 the model offered 7 controllable emotions, with raters preferring its output in 68% of comparisons against FY2022's model. Real-time inference on console is the FY2024 work. Ranked third by value.",
"KFI-2021-004": "The third year of Talon's ray-traced global illumination, led by Dr Callum Strachan. FY2022's irradiance probe cache ran at 4.3ms, with light leaking through thin destructible walls in 12% of test scenes, and it covered only small levels. Kestrelfall's next open-world title needed 16km² worlds, where a dense probe grid does not fit in memory. This year the team developed streaming probe volumes that load with world tiles, a cascaded probe layout, and wall-aware probe visibility that detects thin geometry from the destruction system's data. Post-destruction update latency had become a problem at large scale. By March 2023 GI covered 16km² worlds, update latency after large destruction fell from 400ms to 120ms, and leaks dropped to 2% of scenes. Optimisation to a production budget is the FY2024 work. Ranked fourth by value.",
"KFI-2020-002": "The final year of Cinderbox's learned motion matching, led by Dr Ruth Ellery with CTO Dr Bartosz Lewandowicz. Earlier years cut memory eightfold, achieved under 2cm foot-sliding on uneven terrain, and reduced two-character contact error to 3cm in FY2022. This year's remaining uncertainties were rare but visible failures in the interaction model: hand interpenetration during fast grapples, and drift when one character was blocked by the environment mid-interaction. The team added environment-aware conditioning and a collision-resolving projection step, and tested on 2,000 scripted interaction scenarios. By March 2023 visible failures fell below 0.5% of scenarios and the system shipped in one title. The workstream is complete. Animation content and integration into further titles are excluded. Ranked fifth by value.",
"KFI-2021-003": "The third year of Kestrel Ward's voice-chat toxicity detection, led by Gareth Lowndes. By FY2022 the system detected toxicity in English at 1.8 seconds with F1 0.71 and attributed detections to speakers with 14% diarisation error. Kestrelfall's players speak many languages, however, and labelling toxic speech in each is slow and distressing for reviewers. This year the team replaced language-specific acoustic features with self-supervised speech representations pre-trained on unlabelled audio, then fine-tuned with small labelled sets per language. The uncertainty was whether representations learned mostly from clean read speech would transfer to noisy game audio in low-resource languages. By March 2023 detection covered 9 more languages, with mean F1 of 0.66 using about 5% of the labels English had needed. The work completes in FY2024. Ranked sixth by value.",
"KFI-2021-001": "The final year of Thermal's input-prediction latency hiding. FY2022 cut perceived latency by 31ms on average with misprediction artefacts on 4% of frames. When the closure of Thermal was announced in September 2022, the team codified its prediction models and correction methods, and evaluated whether they could help native (non-streamed) cross-play games, where prediction targets a different error budget. Work between April and September 2022 improved the predictor for new genres, and the transfer study ran until the team left in January 2023. No work after the closure is claimed. The knowledge continues in KFI-2023-001. Ranked seventh by value; led by Dr Aisling Brennan with Benedikt Sauer.",
"KFI-2019-004": "The final year of Murmuration's cross-play programme under Benedikt Sauer. Earlier years delivered a unified session layer, cross-rate synchronisation, input-fairness compensation and bandwidth-adaptive interest management that let mobile players join 100-player sessions. The last uncertainty was cross-progression: players moving between platforms carry purchases and progress, and network partitions between platform services and Kestrelfall's servers could duplicate or lose entitlements during merges. The team designed a merge protocol using operation logs and idempotent entitlement grants with reconciliation after partitions, and tested it with fault injection. By March 2023 there were zero lost or duplicated entitlements across 1.2m test merges under injected partitions. The workstream is complete. Running cross-progression in live service is operations. Ranked eighth by value.",
"KFI-2023-001": "A new Murmuration project that carries Thermal's input-prediction research into native cross-play games. In cloud streaming, prediction hid network latency to the datacentre. In native multiplayer, a client must instead predict other players' inputs (and its own server reconciliation) so that remote players appear responsive without input delay. The error budget differs, because a wrong prediction of another player shows as a correction of their position rather than of the whole frame. The team adapted Thermal's recurrent input predictor to predict remote players' movement and aim, and integrated it with Murmuration's reconciliation. By March 2023 perceived latency of remote players' actions fell by 18ms in cross-play tests without increasing visible corrections. Integration into rollback sessions completes in FY2024. Ranked ninth by value.",
"KFI-2020-001": "The final year of Thermal's encode pipeline. By FY2022 Thermal streamed 4K60 HDR at 9.5ms capture-to-encode. From April to September 2022 the team worked on extending engine-assisted encoding to a new codec generation offering better compression at equal latency, and on codifying the pipeline. When the closure of the service was announced in September 2022, the work was written up and archived, and nothing after that date is claimed. The codec study found an 18% further bitrate saving in early tests. Datacentre wind-down, customer refunds and closure operations are excluded. Ranked tenth by value; led by Dr Aisling Brennan until she left in January 2023.",
"KFI-2022-005": "The second year of Kestrel Ward's transformer models for cheat detection. FY2022 showed transformers over input sequences beat recurrent models on intermittent cheats, but they needed large labelled sets per title. This year the team pre-trained a transformer on unlabelled input streams from several titles using masked-sequence prediction, then fine-tuned for detection with small labelled sets. The uncertainty was whether self-supervised pre-training on gameplay input would produce useful representations, as it does for language. Results showed label requirements fell substantially with recall maintained. Server inference cost is the FY2024 problem. Ranked eleventh by value; led by Gareth Lowndes in Manchester.",
"KFI-2023-002": "A feasibility study, begun in October 2022, into whether newly public latent diffusion image models could generate seamlessly tileable physically based material sets for games: albedo, normal and roughness maps that tile without seams and are physically consistent with each other. Public models produced attractive images that do not tile and have no consistent normal or roughness information. The team, led from February 2023 by Dr Hana Mirkovic, tested circular padding and latent rolling for tiling, and generated normal maps from albedo with a separate model. Tiling worked, but artists rejected 31% of generated sets because normals contradicted the albedo. A full programme follows in FY2024. Ranked twelfth by value.",
"KFI-2023-007": "A Plumage project on automated testing bots. Scripted bots reach only the game states that QA engineers explicitly script, and miss bugs deeper in quests. The team trained bots by imitation learning on recorded QA play traces, so that they reproduce the varied behaviour of human testers and reach deeper states. The uncertainty was whether imitation would generalise beyond the recorded traces in large open worlds. By year end the bots reached 41% of quest states in a test title against 12% for scripted bots. Coverage-seeking exploration is the FY2024 work. Ranked thirteenth by value; led by Sanjay Raval with Dr Yusuf Halloran.",
"KFI-2023-003": "A one-year Talon feasibility study on hardware ray tracing on the first phone GPUs to support it. Mobile ray throughput, memory bandwidth and thermal limits are far below consoles, and it was unclear whether any of Talon's ray-traced effects could run within mobile budgets. The team ported reflections and shadow rays to a test device and measured cost and heat over long sessions. Ray-traced shadows were feasible at reduced resolution, while reflections and GI were not within budget. The study concluded in March 2023, and the knowledge feeds later mobile work, including the virtualised geometry mobile path. Ranked fourteenth by value.",
"KFI-2022-007": "The final year of Talon's PC shader-compilation stutter work. FY2022's prediction of the pipeline states a session will need reduced hitches but missed states created by rare combinations of effects. This year the team added prediction from content dependency graphs and a fallback that renders with a cheaper approximate pipeline while the exact one compiles. Measured over long test play-throughs, hitches fell by 92% against the original behaviour. The workstream is complete, and applying it to new PC releases is routine. Testing used 40 recorded play-throughs on six PC hardware configurations, comparing hitch counts and lengths with the original behaviour. Ranked fifteenth by value; led by Dr Callum Strachan.",
"KFI-2023-004": "A Murmuration project to make game simulation bitwise identical on ARM and x86 servers, so that sessions can migrate across a mixed server fleet and replays verify on either. Differences in floating-point instructions, compilers and maths libraries cause divergence. The team audited the simulation, pinned compiler floating-point modes, and replaced platform maths functions with a shared deterministic library. The uncertainty was performance cost and whether all divergence sources could be found. By year end most test simulations matched bitwise, with a few divergences left for FY2024. The team was led by Benedikt Sauer with two server engineers. Ranked sixteenth by value.",
"KFI-2022-006": "The final year of Plumage's constraint-solved dungeon generation. FY2022's answer-set formulation guaranteed reachability and pacing rules but was slow on large layouts. This year the team decomposed large layouts into regions solved separately with interface constraints, and added symmetry breaking to the solver encoding. Large layouts now solve at interactive speed while meeting all constraints in tests. The workstream is complete, and designers' use of the tool is production. Evaluation used 500 generated layouts checked automatically for reachability and pacing and reviewed by level designers, who accepted them for production use. Ranked seventeenth by value; led by Dr Yusuf Halloran.",
"KFI-2023-008": "A Kestrel Ward project on checking that PC game clients are unmodified without a kernel-mode driver, which players and security researchers increasingly object to. The approach uses hardware-backed attestation where the PC supports it, plus server-side challenges that are hard to answer from a modified client. The uncertainty was false positives across the huge variety of PC configurations, drivers and overlays. By March 2023 a prototype ran in a test cohort with false positives low enough for review use but not enforcement. Reducing false positives continues in later Kestrel Ward work. The project was led by Gareth Lowndes. Ranked eighteenth by value.",
"KFI-2022-004": "The final part of Thermal's latency-aware edge routing. FY2022 built per-ISP path models predicting congestion over the next 30 minutes. Between April and September 2022 the model was evaluated in live routing and reduced mid-session latency degradation in test regions. After the closure announcement the work was written up and stopped, and nothing after that date is claimed. In the live evaluation the model reduced mid-session latency degradation in test regions by about a fifth compared with routing on latency measured at session start. Prediction errors were highest on paths with irregular congestion. The results are documented for possible use in future server placement for native multiplayer. Ranked nineteenth by value; part of the Thermal programme.",
"KFI-2023-005": "A one-year project on experiment design for social features. Standard A/B tests assume players in different groups do not affect each other, but in guilds, trading and co-operative events treated players change the behaviour of control players, which biases results. The team designed cluster-randomised experiments using the social graph and estimators that correct for spill-over, validated on simulated and historical data. The uncertainty was obtaining unbiased estimates without reducing statistical power too far. Results showed bias substantially reduced at acceptable power. The method was used in two live-event experiments in the second half of the year. Ranked twentieth by value.",
}

AIF = {
"KFI-2022-003": dict(
 field="Computer science: real-time computer graphics - virtualised geometry for animated foliage and skinned meshes",
 dates="Started May 2021; FY2023 is year 2 of 4.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead, PhD Real-time Rendering (competent professional)", "Dr Bartosz Lewandowicz, Chief Technology Officer, PhD Machine Learning (competent professional)"],
 baseline=[
  "At the start of FY2023 Talon rendered 1bn source triangles of static meshes at 60fps on next-generation consoles with GPU culling at 2.1ms (FY2022 result).",
  "Virtualised geometry relies on a precomputed cluster hierarchy; animated meshes invalidate cluster bounds and simplification every frame.",
  "The commercial engine that showed virtualised geometry publicly in 2021 supported only rigid meshes at that time.",
  "Foliage and skinned characters were about 45% of triangles in Kestrelfall's open-world test scenes and still used authored LODs.",
  "Naive per-frame rebuild of cluster hierarchies for 200 characters measured 7.5ms.",
  "Simplified clusters of skinned meshes cracked at detail-level boundaries under deformation."],
 advance=[
  "Foliage and skinned meshes on the virtualised path with cluster maintenance below 1ms per frame for 200 characters.",
  "Crack-free detail transitions under deformation.",
  "Wind animation for foliage applied directly to cluster data.",
  "Extending virtualised geometry from rigid to deforming meshes beyond public methods of the time."],
 uncertainties=[
  ("Whether cluster bounds can be refitted per frame cheaply enough without full rebuilds.", "Bound growth under deformation degrades culling in ways that depended on rigging and could not be predicted."),
  ("Whether simplification can be made deformation-aware so that boundaries stay crack-free.", "Published simplification assumes a static mesh."),
  ("Whether wind deformation can be computed on clusters without visible discontinuities.", "Cluster-level wind models had no precedent."),
  ("Whether culling efficiency survives conservative bounds.", "Over-conservative bounds might negate the benefits; only measurement could tell.")],
 chronology=[
  ("April 2022", "Profile of naive rebuild for 200 characters", "7.5ms"),
  ("June 2022", "Bone-driven conservative bound refit", "1.8ms; culling efficiency -22%"),
  ("August 2022", "Deformation-aware simplification using skinning weights", "Cracks in 0.4% of transitions"),
  ("October 2022", "Hierarchical refit with bone groups", "1.1ms"),
  ("December 2022", "Cluster-level wind model for foliage", "No visible discontinuities in review"),
  ("February 2023", "Combined open-world test", "200 characters and dense foliage; 0.9ms maintenance"),
  ("March 2023", "Year-end review", "Culling efficiency within 8% of static meshes")],
 outcome=[
  "Resolved: foliage and skinned meshes on the virtualised path at 0.9ms per frame for 200 characters.",
  "Open for FY2024: high-end mobile GPUs without mesh shaders.",
  "Asset conversion and art work are excluded.",
  "Results documented in Talon notes."],
 era_notes=ERA),
"KFI-2022-001": dict(
 field="Computer science: distributed systems - partial, interest-region rollback netcode for large multiplayer sessions",
 dates="Started May 2021; FY2023 is year 2 of 4.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead, MSc Distributed Systems (competent professional)"],
 baseline=[
  "At the start of FY2023 whole-world rollback ran for 24 players at 60Hz (FY2022 result); 32 players exceeded the frame budget.",
  "Profiling showed 70% of re-simulation cost came from players far from the mispredicted input.",
  "Published rollback remained limited to small sessions.",
  "Partitioning simulations is common for servers, but rollback across partitions with consistent outcomes had not been described.",
  "Long-range projectiles and vehicles cross regions within a few frames."],
 advance=[
  "Regional rollback supporting at least 64 players at 60Hz.",
  "Boundary inconsistencies in under 0.1% of frames.",
  "A path toward 100-player rollback."],
 uncertainties=[
  ("Whether regions can be re-simulated independently while keeping consistent outcomes at boundaries.", "Interactions across boundaries create dependencies whose frequency was unknown."),
  ("How to size regions dynamically as players move.", "Region sizing trades cost against consistency."),
  ("Whether long-range interactions can be handled without whole-world rollback.", "Projectiles crossing boundaries had no established treatment.")],
 chronology=[
  ("April 2022", "Cost breakdown at 32 players", "70% from distant players"),
  ("June 2022", "Static grid regions", "48 players; boundary inconsistencies 1.2%"),
  ("August 2022", "Dependency tracking across boundaries", "0.3%"),
  ("October 2022", "Dynamic region sizing", "56 players"),
  ("December 2022", "Projectile hand-off protocol", "0.08%"),
  ("March 2023", "Final evaluation", "64 players at 60Hz; 0.08% inconsistencies")],
 outcome=[
  "Resolved: 64-player regional rollback at 60Hz.",
  "Open for FY2024: mobile clients in rollback sessions using native input prediction.",
  "Mode design is excluded."],
 era_notes=ERA),
"KFI-2022-002": dict(
 field="Computer science: machine learning - emotion-controllable audio-driven facial animation",
 dates="Started April 2021; FY2023 is year 2 of 4.",
 people=["Dr Ruth Ellery, Principal Animation Scientist, PhD Character Animation and Biomechanics (competent professional)", "Dr Bartosz Lewandowicz, Chief Technology Officer (competent professional)"],
 baseline=[
  "At the start of FY2023 the multilingual audio-to-face model cut lip-sync error by 35% against an English-trained baseline across 12 languages (FY2022 result).",
  "Faces remained near-neutral; emotional delivery looked flat in reviews.",
  "Published emotion-conditioned audio-to-face models tended to exaggerate or collapse to neutral.",
  "Emotion and phonetics are entangled in audio.",
  "Only 3 hours of emotional performance capture existed in-house."],
 advance=[
  "At least 6 controllable emotions with designer override.",
  "Lip-sync accuracy maintained within 5% of FY2022.",
  "Rater preference over FY2022 output in at least 60% of comparisons."],
 uncertainties=[
  ("Whether an emotion embedding can be separated from phonetic content.", "Disentanglement in speech is unreliable."),
  ("Whether a small emotional dataset suffices.", "Data needs were unknown."),
  ("Whether expressiveness can be added without hurting lip-sync.", "Trade-off had to be measured.")],
 chronology=[
  ("April 2022", "Capture of 14 hours of emotional performances", "Dataset assembled"),
  ("June 2022", "Emotion embedding from audio", "Raters preferred 54%"),
  ("September 2022", "Lip-sync-preserving loss", "Lip-sync within 3% of FY2022"),
  ("November 2022", "Designer override control", "7 emotions"),
  ("January 2023", "Rater study (n=120)", "68% preference"),
  ("March 2023", "Year-end review", "Inference 6ms per character offline")],
 outcome=[
  "Resolved: 7 controllable emotions, 68% preference, lip-sync preserved.",
  "Open for FY2024: real-time on console.",
  "Dialogue recording and animation polish are excluded."],
 era_notes=ERA),
"KFI-2021-004": dict(
 field="Computer science: real-time computer graphics - streaming irradiance probe volumes for large-world dynamic global illumination",
 dates="Started June 2020; FY2023 is year 3 of 4.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2023 the probe-cache GI ran at 4.3ms with leaks in 12% of test scenes and 180ms destruction response in small levels (FY2022 result).",
  "A dense probe grid for 16km² would need about 6GB, impossible on console.",
  "At larger scale, destruction response had degraded to about 400ms.",
  "Leaks occurred mostly through thin destructible walls.",
  "Public cascaded probe approaches did not address destruction."],
 advance=[
  "GI over 16km² worlds within console memory.",
  "Post-destruction update latency under 150ms.",
  "Leaks in under 3% of scenes."],
 uncertainties=[
  ("Whether probe volumes can stream with world tiles without lighting seams.", "Seam behaviour unknown."),
  ("Whether destruction data can drive probe visibility.", "No method existed."),
  ("Whether cascades preserve near-field quality.", "Trade-off unknown.")],
 chronology=[
  ("April 2022", "Memory analysis at 16km²", "6GB dense"),
  ("June 2022", "Cascaded streaming probe volumes", "420MB"),
  ("August 2022", "Tile-boundary blending", "Seams invisible"),
  ("October 2022", "Destruction-driven visibility", "Leaks 4%"),
  ("December 2022", "Update prioritisation at scale", "Response 120ms"),
  ("March 2023", "Evaluation", "Leaks 2%; 4.5ms")],
 outcome=[
  "Resolved: 16km² GI, 120ms response, 2% leaks.",
  "Open for FY2024: reaching a production budget under 4ms.",
  "Lighting art is excluded."],
 era_notes=ERA),
"KFI-2020-002": dict(
 field="Computer science: machine learning - environment-aware learned interaction animation",
 dates="Started August 2019; FY2023 is the final year.",
 people=["Dr Ruth Ellery, Principal Animation Scientist (competent professional)", "Dr Bartosz Lewandowicz, Chief Technology Officer (competent professional)"],
 baseline=[
  "At the start of FY2023 two-character interaction reached 3cm contact error (FY2022 result).",
  "Fast grapples produced hand interpenetration in 4% of scenarios.",
  "When one character was blocked by the environment, the pair drifted apart.",
  "Published interaction models ignored environment collision.",
  "Visible failures above 1% were unacceptable for shipping."],
 advance=[
  "Visible failures below 0.5% across 2,000 scenarios.",
  "Environment-aware interaction.",
  "Shipping quality."],
 uncertainties=[
  ("Whether environment conditioning resolves blocking cases.", "Data on blocked interactions was scarce."),
  ("Whether a projection step fixes interpenetration without jitter.", "Unknown."),
  ("Whether fixes hold across body sizes.", "Unknown.")],
 chronology=[
  ("April 2022", "Scenario suite of 2,000 interactions", "Failures 4.1%"),
  ("June 2022", "Environment conditioning", "2.2%"),
  ("August 2022", "Collision projection", "0.9%"),
  ("October 2022", "Body-size augmentation", "0.6%"),
  ("December 2022", "Final tuning", "0.4%"),
  ("February 2023", "Shipped in one title", "Codified")],
 outcome=[
  "Resolved: failures 0.4%; shipped.",
  "Workstream complete; R&D ends February 2023.",
  "Integration into further titles is routine and excluded."],
 era_notes=ERA),
"KFI-2021-003": dict(
 field="Computer science: speech processing - self-supervised representations for multilingual voice toxicity detection in game audio",
 dates="Started May 2020; FY2023 is year 3 of 4.",
 people=["Gareth Lowndes, Head of Player Trust Technology (competent professional)"],
 baseline=[
  "At the start of FY2023 English voice toxicity detection reached F1 0.71 at 1.8s with 14% diarisation error (FY2021-FY2022 results).",
  "Labelled toxic speech existed only for English; labelling took months per language.",
  "Self-supervised speech representations had shown strong results on clean speech benchmarks.",
  "Transfer to noisy game audio in low-resource languages was not demonstrated.",
  "Direct transfer of the English model gave F1 0.38 in other languages."],
 advance=[
  "Detection in 9 additional languages with mean F1 above 0.6.",
  "Using under 10% of English's labelled data per language.",
  "Within the 2-second budget."],
 uncertainties=[
  ("Whether self-supervised representations work on noisy game audio.", "Robustness unknown."),
  ("How little labelled data suffices per language.", "Unknown."),
  ("Whether latency stays within budget with larger encoders.", "Cost unknown.")],
 chronology=[
  ("April 2022", "Baseline transfer", "F1 0.38"),
  ("June 2022", "Self-supervised encoder, continued pre-training on game audio", "F1 0.55"),
  ("September 2022", "Small labelled sets per language", "F1 0.63"),
  ("November 2022", "Distilled encoder", "Latency 1.9s"),
  ("February 2023", "Evaluation in 9 languages", "Mean F1 0.66")],
 outcome=[
  "Resolved: 9 languages at mean F1 0.66 with about 5% of English's labels.",
  "Remaining: codification in FY2024.",
  "Moderation operations are excluded."],
 era_notes=ERA),
"KFI-2021-001": dict(
 field="Computer science: real-time systems - input prediction for latency hiding, generalisation and transfer",
 dates="Started May 2020; FY2023 is the final year (work stops at the September 2022 closure announcement; transfer study to January 2023).",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming (competent professional)", "Benedikt Sauer, Principal Network Engineer (competent professional)"],
 baseline=[
  "At the start of FY2023 speculative rendering cut perceived latency by 31ms with artefacts on 4% of frames (FY2022 result).",
  "The predictor was trained on action titles; hit rate on new genres was 44%.",
  "Native cross-play games need prediction of remote players, not of the local player.",
  "No published work transferred cloud input prediction to native netcode.",
  "Thermal's closure was announced in September 2022."],
 advance=[
  "Genre-general prediction above 55% hit rate.",
  "A codified method transferable to native netcode.",
  "Evaluation of transfer benefits."],
 uncertainties=[
  ("Whether prediction generalises across genres.", "Unknown."),
  ("Whether the method transfers to remote-player prediction.", "Different error budget."),
  ("How much benefit transfer gives native games.", "Had to be measured.")],
 chronology=[
  ("April 2022", "Genre evaluation", "44% on new genres"),
  ("June 2022", "Multi-genre training", "57%"),
  ("September 2022", "Closure announced; codification", "Models archived"),
  ("November 2022", "Transfer study", "Remote-player prediction prototype"),
  ("January 2023", "Hand-over to Murmuration", "Team leaves")],
 outcome=[
  "Resolved: 57% genre-general hit rate; method codified.",
  "Workstream complete; continued as KFI-2023-001.",
  "Closure operations are excluded; nothing after closure claimed except the transfer study."],
 era_notes=ERA),
"KFI-2019-004": dict(
 field="Computer science: distributed systems - partition-tolerant cross-platform progression and entitlement merging",
 dates="Workstream started July 2018; FY2023 is the final year.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "At the start of FY2023 mobile joined 100-player cross-play within 40kbps (FY2022 result).",
  "Cross-progression merges duplicated or lost entitlements in 0.02% of merges during platform service outages.",
  "Platform services and Kestrelfall's servers can partition.",
  "Published distributed-systems patterns did not cover multiple external authorities.",
  "Zero loss was required."],
 advance=[
  "Zero lost or duplicated entitlements in 1m+ merges under injected partitions.",
  "Automatic reconciliation after partitions.",
  "No player-visible delays."],
 uncertainties=[
  ("Whether operation logs can reconcile all partition scenarios.", "Scenario space large."),
  ("Whether idempotent grants work with platform APIs.", "Platform semantics vary."),
  ("Whether reconciliation completes quickly.", "Unknown.")],
 chronology=[
  ("April 2022", "Fault analysis", "0.02% errors"),
  ("July 2022", "Operation-log merge protocol", "0.004%"),
  ("September 2022", "Idempotent grants", "0.0005%"),
  ("December 2022", "Fault-injection suite", "Edge cases fixed"),
  ("March 2023", "1.2m test merges", "Zero errors")],
 outcome=[
  "Resolved: zero errors in 1.2m merges.",
  "Workstream complete.",
  "Live operations are excluded."],
 era_notes=ERA),
"KFI-2023-001": dict(
 field="Computer science: distributed systems - learned remote-player input prediction for native multiplayer netcode",
 dates="Started October 2022; FY2023 is year 1 of 2.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "Thermal's predictor reached 57% genre-general hit rate for local input (KFI-2021-001).",
  "Murmuration clients used dead reckoning for remote players.",
  "Remote actions appeared about 100ms late in cross-play.",
  "Published netcode used kinematic extrapolation.",
  "Wrong predictions show as position corrections."],
 advance=[
  "Reduce perceived latency of remote actions by at least 15ms.",
  "No increase in visible corrections.",
  "Integration with reconciliation."],
 uncertainties=[
  ("Whether a learned predictor beats dead reckoning for remote players.", "Unknown."),
  ("Whether corrections stay acceptable.", "Unknown."),
  ("Whether client CPU cost is acceptable on mobile.", "Unknown.")],
 chronology=[
  ("October 2022", "Adaptation of predictor", "Prototype"),
  ("December 2022", "Comparison with dead reckoning", "Error -32%"),
  ("January 2023", "Integration with reconciliation", "Corrections unchanged"),
  ("February 2023", "Mobile cost optimisation", "0.3ms"),
  ("March 2023", "Cross-play tests", "-18ms perceived latency")],
 outcome=[
  "Resolved: -18ms with no extra corrections.",
  "Open for FY2024: integration into rollback sessions.",
  "Production rollout excluded."],
 era_notes=ERA),
"KFI-2020-001": dict(
 field="Computer science: video coding - engine-assisted encoding with a new codec generation for game streaming",
 dates="Started May 2019; FY2023 is the final year (work stops at the September 2022 closure announcement).",
 people=["Dr Aisling Brennan, Director Thermal Cloud Gaming (competent professional)"],
 baseline=[
  "At the start of FY2023 Thermal streamed 4K60 HDR at 9.5ms (FY2022 result).",
  "A newer codec generation offered better compression, but hardware encoder support was immature.",
  "Engine-assisted encoding had been validated only on the earlier codec.",
  "Public data on low-latency use of the new codec was limited.",
  "Bitrate at 4K was about 30Mbps."],
 advance=[
  "At least 15% further bitrate saving with the new codec at equal latency.",
  "Engine hints on the new codec.",
  "Codified pipeline."],
 uncertainties=[
  ("Whether new-codec hardware encoders meet latency.", "Immature support."),
  ("Whether engine hints transfer.", "Different block structures."),
  ("Whether savings hold on game content.", "Unknown.")],
 chronology=[
  ("April 2022", "New-codec latency tests", "11ms"),
  ("June 2022", "Slice tuning", "9.8ms"),
  ("August 2022", "Engine hints", "-18% bitrate"),
  ("September 2022", "Closure announced; write-up", "Archived"),
  ("October 2022", "Codification", "Complete")],
 outcome=[
  "Partly resolved: -18% bitrate in early tests.",
  "Workstream ends at closure; nothing after claimed.",
  "Wind-down operations excluded."],
 era_notes=ERA),
}

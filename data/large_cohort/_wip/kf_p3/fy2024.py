CONTEXT = """FY2024 (April 2023 to March 2024) was the year Kestrelfall Interactive plc repositioned itself around 'AI-native content'. Chief Executive Priya Raghunathan left in June 2023 and Jonas Whitcombe, previously Chief Operating Officer, succeeded her. He told investors that generative tools would cut content costs by 30%. Skyreach II launched in November 2023, and turnover recovered. Headcount was about 5,500, with some 2,700 people having time apportioned to R&D. Under CTO Dr Bartosz Lewandowicz, the Quill generative content group led by Dr Hana Mirkovic grew quickly: tileable material generation, a small in-house language model for grounded NPC dialogue, text-to-animation, mesh generation from concept art and on-device inference. Talon finished ray-traced global illumination and took virtualised geometry to high-end mobile, and Murmuration brought mobile clients into large rollback sessions. Kestrel Muse, the live-operations personalisation product led by product director Chloe Ashworth-Prince, was promoted to investors as an AI engine. This is the first claim requiring an Additional Information Form, at the 20% RDEC rate, and the first in which data and cloud computing costs are claimable, chiefly GPU training compute for Quill. The claim was prepared by Varden R&D Solutions LLP (Damon Kettering) with Group Tax Director Owain Pritchard and R&D Tax Manager Rhiannon Adeyemi-Ford. It covers 208 work streams, and staff costs use the unchanged CCM-agreed timesheet sampling method."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'state-of-the-art'). This year the narrative leans heavily on AI: Varden frames generative and machine-learning work as frontier research and treats AI as inherently uncertain. Genuine projects in this brief carry specific metrics that the text should keep; the assured tone wraps them. UK English, first person plural."""

ERA = "FY2024 (Apr 2023 - Mar 2024). Use: transformers, LLMs (hosted vendor models and open-weight small models), latent diffusion, fine-tuning, quantisation (4-bit), RAG as a known pattern, motion diffusion research, image-to-3D research, self-supervised speech models, next-generation consoles, high-end mobile GPUs with ray tracing, mesh shaders on new mobile GPUs. Avoid: 'agentic' AI and AI agents (2024-25 vocabulary), Gaussian splatting in products, any real company, engine, model or product names."

OVERVIEWS = {
"KFI-2023-002": "The largest project of the year: Quill's tileable physically based material generation, led by Dr Hana Mirkovic. The FY2023 feasibility study showed that latent diffusion could produce seamlessly tiling textures through circular padding and latent rolling, but artists rejected 31% of generated material sets because the normal and roughness maps contradicted the albedo. Normals had been inferred separately from a finished colour image. This year the team built a joint multi-map diffusion model that generates albedo, normal, roughness and height together in a shared latent space, trained on Kestrelfall's licensed library of about 80,000 scanned and authored materials. It also added a physical consistency loss that compares rendered appearance under varied lighting. GPU training compute was the main data and cloud cost. By March 2024 artist rejection fell to 9%. Style control for each title's art direction is the FY2025 work. Ranked first by value.",
"KFI-2024-001": "A new Quill project to give non-player characters free dialogue that stays consistent with the game. Prompting hosted vendor language models with game context contradicted game state, such as quest progress, inventory or faction standing, in about 14% of responses in Kestrelfall's tests. They also took over a second to respond, too slow for conversation in a game. The project trained a small in-house language model of about 1.3 billion parameters, fine-tuned on Kestrelfall's own lore and dialogue, with game state supplied as structured inputs and trained against contradiction. The uncertainty was whether a small model could be both grounded and fluent. By March 2024 contradictions fell to 3.1%, with 210ms to the first token on server GPUs. Constrained decoding against a lore knowledge graph is the FY2025 work. Ranked second by value; led by Dr Hana Mirkovic.",
"KFI-2022-002": "The third year of Plumage's audio-driven facial animation, led by Dr Ruth Ellery. FY2023 produced a model with 7 controllable emotions that raters preferred in 68% of comparisons, but it ran offline at 6ms per character, so it could only bake animation for cutscenes. Skyreach II's systemic dialogue needed real-time facial animation for many characters at once on console. This year the team distilled the model into a much smaller network, moved feature extraction to a streaming form that works on audio as it plays, and quantised it for console CPUs. The uncertainty was keeping lip-sync accuracy and expressiveness after an eightfold reduction in compute. By March 2024 inference ran at 0.8ms per character on console, with lip-sync accuracy within 4% of the offline model. Final crowd-scale deployment is the FY2025 work. Ranked third by value.",
"KFI-2022-003": "The third year of Talon's virtualised geometry, led by Dr Callum Strachan. By FY2023 static, foliage and skinned meshes all ran on the virtualised path on next-generation consoles. This year the target was high-end mobile phones, which have far less bandwidth and, at the start of the year, mostly lacked mesh shaders. Virtualised geometry depends on rasterising tiny triangles in compute shaders, and tile-based mobile GPUs behave very differently from consoles for this workload. The team developed a mobile compute rasteriser that bins clusters to screen tiles to suit tile-based hardware, along with a reduced cluster hierarchy for mobile memory. By March 2024 high-end phones rendered 12m visible triangles at 30fps against a 20m target, with thermal throttling the main limit. The work continues to FY2025. Ranked fourth by value.",
"KFI-2022-001": "The third year of Murmuration's large-session rollback, led by Benedikt Sauer. FY2023 reached regional rollback for 64 players at 60Hz. This year's challenge was mobile clients: they have less CPU for re-simulation and higher, more variable latency, which causes more mispredictions and deeper rollbacks. The team combined regional rollback with the learned remote-player input prediction transferred from Thermal (KFI-2023-001), and added variable-depth rollback that limits re-simulation on mobile clients by relying more on server corrections for distant regions. The uncertainty was keeping mobile clients consistent and responsive without exceeding their CPU budget. By March 2024 mixed sessions of 48 players including mobile ran at 30Hz on mobile with acceptable corrections. Full 100-player sessions are the FY2025 target. Ranked fifth by value.",
"KFI-2024-002": "Kestrel Muse is presented in the claim as a pioneering AI personalisation engine. It is described as combining generative AI with predictive player modelling to create personalised live-operations offers, bundles and in-game messages for each player in real time. The product team under Chloe Ashworth-Prince built it during the year, with Dr Hana Mirkovic named as the competent professional. Activities included designing prompts for a hosted language model that writes offer text, connecting the system to live-operations tooling, retraining the player segmentation models on current data, and running A/B tests across Skyhunters and Rookery Kingdoms. Muse went live across the mobile portfolio in late 2023. Ranked sixth by value.",
"KFI-2024-004": "A new Quill project to generate 3D meshes from 2D concept art. Building a game-ready model from concept art takes an artist days of modelling, retopology and UV unwrapping. Public image-to-3D research of 2023 produced dense, irregular meshes with poor topology and no usable UVs, unusable in games. The team trained a model that first predicts a coarse shape from multi-view synthesis and then generates a mesh with controlled polygon budget and quad-dominant topology, using Kestrelfall's asset library. By March 2024 the model produced coarse meshes of about 30,000 triangles, but 64% still needed full retopology by artists. Retopology-aware generation is the FY2025 work. Ranked seventh by value.",
"KFI-2024-003": "A new Quill project generating character animations from text descriptions, for background characters' actions such as 'sweeping the floor' or 'arguing at the market stall'. Motion diffusion research of 2022-2023 produced plausible motion, but it was not game-ready: feet slid, clips did not loop, and motion was tied to one skeleton. The team trained a motion diffusion model on Kestrelfall's motion-capture library with loopability constraints and a foot-contact loss, and evaluated generated clips on game rigs. By March 2024 clips looped cleanly, but foot-sliding still averaged 6cm, against under 2cm for captured motion. Physics guidance and retargeting to many rigs are the FY2025 work. Ranked eighth by value; led by Dr Ruth Ellery with Dr Hana Mirkovic.",
"KFI-2021-004": "The final year of Talon's ray-traced global illumination, led by Dr Callum Strachan. FY2023 extended the irradiance probe cache to 16km² worlds with 120ms response to destruction and leaks in 2% of scenes, but at 4.5ms it exceeded the 4ms production budget for Skyreach II. This year's work targeted cost: adaptive ray budgets by probe importance, cheaper visibility encodings and asynchronous compute scheduling. The uncertainty was cutting cost without bringing back leaks or slowing destruction response. By launch in November 2023 GI ran at 3.8ms with no regression in leaks or response. The workstream is complete and codified. Lighting art and post-launch patches are excluded. Ranked ninth by value.",
"KFI-2024-006": "A new Quill project to run the grounded NPC dialogue model on consoles rather than servers, cutting inference cost and latency. Server inference for every NPC conversation would cost too much at Kestrelfall's player numbers. Console memory and compute budgets available to a game for such a model are about 300MB and a few milliseconds per frame. Published quantisation work had been done mainly on server GPUs. The team quantised the 1.3B-parameter model to 4 bits and developed console-specific kernels. By March 2024 the model fitted in 340MB but generated tokens at 11.2ms each, 40% over the 8ms target. Mixed precision and cache compression are the FY2025 work. Ranked tenth by value.",
"KFI-2021-003": "The final year of Kestrel Ward's voice-chat toxicity detection, led by Gareth Lowndes. By FY2023 detection covered English plus 9 more languages, at mean F1 of 0.66, using self-supervised speech representations and about 5% of the labelled data English had needed. This year the work codified the multilingual detector: calibrating thresholds per language to give consistent false-positive rates, and validating on fresh data from Skyreach II's launch. The detector was handed to trust and safety operations, after which running it is business as usual. The workstream is complete. Calibration used about 40,000 newly labelled clips across the ten languages. Ranked eleventh by value.",
"KFI-2022-005": "The third year of Kestrel Ward's transformer cheat-detection models. FY2023 self-supervised pre-training across titles cut labelled-data needs, but the models were too expensive to run on every player's input stream on the servers. This year the team distilled the large model into smaller students and evaluated recall and false-positive rates after distillation. The uncertainty was keeping recall on rare, intermittent cheats. By March 2024 inference cost fell about tenfold without measurable loss of recall. Robustness to cheats that learn to mimic humans is the FY2025 work. Ranked twelfth by value; led by Gareth Lowndes in Manchester with two ML engineers.",
"KFI-2023-007": "The second year of Plumage's learned test bots. FY2023 imitation-learning bots reached 41% of quest states in a test title, against 12% for scripted bots. This year the team added coverage-seeking exploration, rewarding bots for reaching states they had not visited, while the imitation policy keeps behaviour plausible. The uncertainty was avoiding degenerate behaviour, such as bots repeatedly exploiting glitches to reach new states. By March 2024 coverage rose to about 70% of quest states. Generalisation to unseen levels is the FY2025 work. Ranked thirteenth by value; led by Sanjay Raval with Dr Yusuf Halloran, and tested on two titles' quest content.",
"KFI-2023-001": "The final year of Murmuration's native input prediction. FY2023 reduced the perceived latency of remote players' actions by 18ms in cross-play using a learned predictor transferred from Thermal. This year the predictor was integrated into the regional rollback system, so that mispredicted remote inputs trigger only partial re-simulation. Tests in mixed sessions showed the benefit held under rollback. The work is complete, and later tuning is routine. Evaluation used 30,000 test engagements in sessions mixing console, PC and mobile players, comparing perceived latency and visible correction rates with and without the learned predictor inside rollback. Ranked fourteenth by value; led by Benedikt Sauer.",
"KFI-2024-005": "A Kestrel Ward project on toxicity detection when speakers switch language mid-sentence, which is common in multilingual player communities and confused the per-language detectors. The team trained the self-supervised speech model on code-switched data with language-agnostic toxicity labels. The uncertainty was obtaining enough labelled code-switched audio. Results improved detection on code-switched speech considerably over the per-language detectors. The team built a labelled set of about 12,000 code-switched clips covering the most common language pairs among Kestrelfall's players, and used it with augmentation that splices utterances across languages. The work continues within Kestrel Ward's later multilingual models. Ranked fifteenth by value; led by Gareth Lowndes.",
"KFI-2024-009": "A Quill project on voice conversion with consent controls, so that performances by consenting actors can be adapted to new lines without re-recording, under contracts that define permitted use. The technical challenges were quality on emotional delivery from small consented datasets, and watermarking all output. By year end conversion reached acceptable quality for most emotional styles in listening tests. Robust watermarks that survive game audio compression are the FY2025 work. The project is led by Dr Hana Mirkovic with the audio team, and was run with the involvement of actors' representatives on the consent model. Use of converted lines in production is excluded. Ranked sixteenth by value.",
"KFI-2024-007": "A Talon project to use mesh shaders on the newest mobile GPUs, which began to support them during the year. The team ported the geometry pipeline and compared performance with the compute rasteriser in the virtualised geometry work. The uncertainty was whether early mobile drivers would be stable and fast. Results showed mesh shaders beneficial for some content but driver issues on one GPU family. Mesh shaders gave about 25% lower geometry cost on supported devices for conventional meshes, while the compute rasteriser remained better for tiny triangles. Findings were fed back into the mobile virtualised geometry work. Ranked seventeenth by value; led by Dr Callum Strachan.",
"KFI-2023-004": "The final year of Murmuration's work on bitwise-identical simulation across ARM and x86 servers. FY2023 matched most test simulations, with a few divergences. This year the team traced the remaining divergences to compiler auto-vectorisation and a maths routine, and fixed them with compiler flags and a shared deterministic library. All test simulations matched bitwise. The workstream is complete. Sessions can now migrate between ARM and x86 servers, and replays verify on either. Performance cost of the deterministic library was under 3% of simulation time. Running the mixed fleet is operations and is excluded. Ranked eighteenth by value; led by Benedikt Sauer.",
"KFI-2024-010": "A Murmuration project on skill rating for cross-play matchmaking. Skill ratings assumed all players used the same input device, but in cross-play a player's effective skill depends on device. The team modelled device effects within the rating system to produce fair matches across devices. The uncertainty was separating device advantage from skill with sparse data per player. Results showed more balanced cross-device matches in tests, with match outcome predictability improving across device pairings. The model was evaluated on historical cross-play data covering several million matches before limited live trials. Ranked nineteenth by value; led by Benedikt Sauer's Murmuration team in Guildford.",
"KFI-2024-008": "A Plumage project generating city road networks that are both visually plausible and usable by the traffic simulation. Procedural road generators produced plausible layouts that jammed in simulation. The team combined generation with fast traffic simulation in the loop, rejecting or repairing layouts that jam. The uncertainty was simulation cost inside generation. Results showed generated cities flowing well in simulation, with jams in a small fraction of layouts compared with most layouts from the earlier generator. The work used a simplified, fast traffic model inside generation and the full simulation for validation. Designers' use of the tool is production and excluded. Ranked twentieth by value; led by Dr Yusuf Halloran.",
}

AIF = {
"KFI-2023-002": dict(
 field="Computer science: machine learning (generative models) - joint multi-map latent diffusion for physically consistent tileable materials",
 dates="Feasibility October 2022 - March 2023; full programme from April 2023; FY2024 is year 2 of 3.",
 people=["Dr Hana Mirkovic, Head of Generative AI, PhD Machine Learning (generative models) (competent professional)", "Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2024 Kestrelfall's feasibility study had shown that latent diffusion could generate seamlessly tileable albedo textures using circular padding and latent rolling.",
  "Normal and roughness maps were inferred separately from the generated albedo; artists rejected 31% of material sets because the maps were physically inconsistent.",
  "Public latent diffusion models of 2022-2023 generated single RGB images; published multi-map material generation produced low-resolution results without guaranteed consistency.",
  "Kestrelfall's licensed material library held about 80,000 scanned and authored materials.",
  "Image-similarity metrics do not measure whether maps render consistently under lighting."],
 advance=[
  "Generate albedo, normal, roughness and height maps jointly so that they are physically consistent.",
  "Artist rejection below 10%.",
  "A rendering-based consistency metric that predicts artist rejection.",
  "Seamless tiling at 2K resolution."],
 uncertainties=[
  ("Whether a shared latent space can represent four maps with different statistics without degrading any.", "Joint multi-map latent spaces had not been demonstrated at production quality."),
  ("Whether a physical consistency loss computed through rendering can be optimised stably.", "Differentiable rendering losses can destabilise diffusion training."),
  ("Whether tiling methods still work for jointly generated maps.", "Interaction of tiling with joint generation was untested."),
  ("Whether a rendering-based metric predicts artist judgement.", "Correlation was unknown.")],
 chronology=[
  ("April 2023", "Four-map autoencoder trained on the material library", "Reconstruction error acceptable for albedo; normals noisy"),
  ("June 2023", "Map-specific normalisation and decoder heads", "Normal reconstruction error -45%"),
  ("August 2023", "Joint diffusion in shared latent space", "Rejection 18%"),
  ("October 2023", "Rendering-based consistency loss", "Rejection 12%"),
  ("December 2023", "Tiling with joint latents at 2K", "Seamless in 98% of samples"),
  ("February 2024", "Consistency metric validated against artist ratings", "Rank correlation 0.71"),
  ("March 2024", "Year-end evaluation, 1,200 sets", "Artist rejection 9%")],
 outcome=[
  "Resolved: joint generation with 9% rejection and seamless 2K tiling.",
  "Open for FY2025: style control matching each title's art direction.",
  "Artists' use of the tool in production and asset curation are excluded.",
  "Training compute is claimed as data and cloud costs; inference for production use is not claimed."],
 era_notes=ERA),
"KFI-2024-001": dict(
 field="Computer science: natural language processing - small language model grounded in structured game state",
 dates="Started April 2023; FY2024 is year 1 of 2.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)", "Dr Bartosz Lewandowicz, Chief Technology Officer (competent professional)"],
 baseline=[
  "Prompting hosted vendor LLMs with game context in text contradicted game state in about 14% of NPC responses in Kestrelfall's tests (n=5,000).",
  "Hosted model latency was 1.1-1.6s to first token, too slow for in-game conversation.",
  "Retrieval-augmented prompting reduced contradictions only to 9%, because state changes faster than retrieval indexes update.",
  "Open-weight small models (1-3B parameters) of 2023 were fluent but not grounded in structured inputs.",
  "No published method grounded dialogue in structured, rapidly changing game state."],
 advance=[
  "Contradictions of game state below 4%.",
  "Under 250ms to first token on server GPUs.",
  "Game state supplied as structured inputs rather than text.",
  "Fluency rated at least equal to hosted models in blind tests."],
 uncertainties=[
  ("Whether a model of about 1.3B parameters can stay fluent while being trained against contradiction.", "Grounding objectives can reduce fluency; trade-off unknown at this scale."),
  ("How to encode structured game state as model input.", "No established encoding for game state existed."),
  ("Whether contradiction detection can be automated for training.", "Automatic judges were unreliable."),
  ("Whether the model generalises to unseen quests.", "Generalisation unknown.")],
 chronology=[
  ("April 2023", "Contradiction benchmark of 5,000 dialogues", "Hosted model 14%"),
  ("June 2023", "Fine-tuned open-weight 1.3B model with text state", "11%"),
  ("August 2023", "Structured state encoder", "6.4%"),
  ("October 2023", "Contradiction-penalised training with automatic checker", "4.2%"),
  ("December 2023", "Unseen-quest evaluation", "4.8% on unseen"),
  ("February 2024", "Data augmentation from quest graphs", "3.1% overall"),
  ("March 2024", "Latency and fluency tests", "210ms; fluency equal in blind tests")],
 outcome=[
  "Resolved: 3.1% contradictions at 210ms.",
  "Open for FY2025: lore consistency via constrained decoding.",
  "Dialogue writing and content production are excluded."],
 era_notes=ERA),
"KFI-2022-002": dict(
 field="Computer science: machine learning - real-time distilled audio-driven facial animation on console",
 dates="Started April 2021; FY2024 is year 3 of 4.",
 people=["Dr Ruth Ellery, Principal Animation Scientist (competent professional)"],
 baseline=[
  "At the start of FY2024 the emotional audio-to-face model offered 7 emotions with 68% rater preference but ran offline at 6ms per character (FY2023 result).",
  "Skyreach II's systemic dialogue required real-time animation for up to 20 characters.",
  "Console budget was about 1ms per character.",
  "Published real-time audio-to-face models lacked emotion control.",
  "Feature extraction needed full utterances."],
 advance=[
  "Under 1ms per character on console.",
  "Lip-sync accuracy within 5% of offline.",
  "Streaming operation on live audio."],
 uncertainties=[
  ("Whether distillation keeps expressiveness.", "Unknown."),
  ("Whether streaming features match full-utterance quality.", "Unknown."),
  ("Whether quantisation harms accuracy.", "Unknown.")],
 chronology=[
  ("April 2023", "Distillation to 1/8 size", "1.4ms; -7% accuracy"),
  ("June 2023", "Streaming features", "Lag 80ms"),
  ("August 2023", "Look-ahead buffer", "Lag 40ms"),
  ("October 2023", "Quantisation", "0.9ms"),
  ("December 2023", "Kernel tuning", "0.8ms"),
  ("March 2024", "Evaluation", "Accuracy within 4%")],
 outcome=[
  "Resolved: 0.8ms per character on console.",
  "Open for FY2025: crowd-scale deployment.",
  "Animation polish excluded."],
 era_notes=ERA),
"KFI-2022-003": dict(
 field="Computer science: real-time computer graphics - virtualised geometry on tile-based mobile GPUs via compute rasterisation",
 dates="Started May 2021; FY2024 is year 3 of 4.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2024 virtualised geometry covered static, foliage and skinned meshes on consoles at 0.9ms maintenance (FY2023 result).",
  "High-end phones have about a fifth of console bandwidth.",
  "Most mobile GPUs lacked mesh shaders.",
  "Compute rasterisation of tiny triangles is poorly suited to tile-based GPUs.",
  "No public virtualised geometry on mobile."],
 advance=[
  "20m visible triangles at 30fps on high-end phones.",
  "Mobile-specific cluster hierarchy.",
  "Thermal stability over 30 minutes."],
 uncertainties=[
  ("Whether tile-binned compute rasterisation is efficient on mobile.", "Unknown."),
  ("Whether reduced hierarchies fit memory without visible loss.", "Unknown."),
  ("Whether thermal limits allow sustained load.", "Unknown.")],
 chronology=[
  ("April 2023", "Console path on phones", "3m triangles at 30fps"),
  ("June 2023", "Tile-binned compute rasteriser", "7m"),
  ("August 2023", "Reduced hierarchy", "Memory -40%"),
  ("October 2023", "Bandwidth optimisation", "10m"),
  ("January 2024", "Thermal tests", "Throttling after 12 minutes"),
  ("March 2024", "Evaluation", "12m at 30fps")],
 outcome=[
  "Partly resolved: 12m triangles at 30fps.",
  "Open for FY2025: 20m target and thermals.",
  "Content work excluded."],
 era_notes=ERA),
"KFI-2022-001": dict(
 field="Computer science: distributed systems - variable-depth rollback for mobile clients in large mixed-platform sessions",
 dates="Started May 2021; FY2024 is year 3 of 4.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "At the start of FY2024 regional rollback ran 64 players at 60Hz on PC and console (FY2023 result).",
  "Mobile CPUs could not afford the same re-simulation depth.",
  "Mobile latency is higher and more variable, increasing mispredictions.",
  "Learned remote-player prediction cut perceived latency by 18ms (KFI-2023-001).",
  "No published rollback supported mixed mobile sessions."],
 advance=[
  "Mixed sessions of at least 48 players including mobile.",
  "Mobile CPU within budget at 30Hz.",
  "Acceptable correction rates."],
 uncertainties=[
  ("Whether variable-depth rollback keeps mobile consistent.", "Unknown."),
  ("Whether learned prediction reduces mobile mispredictions enough.", "Unknown."),
  ("How to blend server corrections for distant regions.", "Unknown.")],
 chronology=[
  ("April 2023", "Mobile re-simulation profile", "3x budget"),
  ("June 2023", "Variable-depth rollback", "1.4x"),
  ("September 2023", "Learned prediction integrated", "Mispredictions -30%"),
  ("November 2023", "Server correction blending", "Within budget"),
  ("January 2024", "48-player mixed tests", "Stable"),
  ("March 2024", "Evaluation", "48 players, mobile at 30Hz")],
 outcome=[
  "Resolved: 48-player mixed sessions.",
  "Open for FY2025: 100 players.",
  "Mode design excluded."],
 era_notes=ERA),
"KFI-2024-002": dict(
 project_name="Kestrel Muse AI live-ops personalisation",
 field="Computer science: artificial intelligence - generative and predictive models for real-time personalisation",
 dates="April 2023 to March 2024; continuing.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)", "Chloe Ashworth-Prince, Director of Product, Kestrel Muse"],
 baseline=[
  "No existing personalisation system in the games industry combined generative content with predictive player modelling in real time.",
  "Kestrelfall's live-operations offers were configured by hand for broad player segments.",
  "Generic recommendation systems did not understand game economies or player motivations.",
  "Generated marketing text from large language models was not reliably on-brand or appropriate for players.",
  "Off-the-shelf personalisation tools could not respond to player behaviour within a live session."],
 advance=[
  "An AI engine that generates personalised offers and messages for each player using state-of-the-art LLMs and bespoke predictive models.",
  "Real-time personalisation at the scale of the mobile portfolio.",
  "Brand-safe generated content without manual review of every message."],
 uncertainties=[
  ("Whether generative models could produce on-brand, appropriate offers reliably at scale.", "LLM behaviour is inherently unpredictable and hallucination rates for this use were unknown."),
  ("How to integrate real-time player signals into the generation process.", "No established architecture existed for combining player models with generation."),
  ("Whether personalisation would improve player engagement across titles.", "The response of different player segments could not be predicted.")],
 chronology=[
  ("April 2023", "Design of generation prompts and brand guidelines", "Prompt library created"),
  ("June 2023", "Integration of hosted language model with live-ops tools", "End-to-end pipeline running"),
  ("August 2023", "Retraining of player segmentation models", "Segments refreshed"),
  ("October 2023", "A/B tests in Skyhunters", "Offer conversion improved"),
  ("December 2023", "Rollout across mobile portfolio", "Live"),
  ("February 2024", "Hallucination mitigation through prompt refinement and filters", "Inappropriate outputs reduced")],
 outcome=[
  "Muse is live across the mobile portfolio.",
  "Further development continues in FY2025.",
  "Marketing campaigns are excluded."],
 era_notes=ERA,
 plant="AI REBADGING (value at risk 5,714,000; 95.7% of this project's value). Truth: Muse is business-as-usual product and analytics work. Offer text comes from a hosted vendor LLM via prompt templates. Offer selection uses the gradient-boosted segmentation models built by Roost in FY2017-FY2019, simply retrained on current data. Experiments run on the existing experimentation platform. The team is product managers, analysts, live-ops engineers and copy reviewers, about 60 FTE claimed in full, led by a marketing-trained product director; Dr Mirkovic reviewed the design once. Vendor API spend is in data and cloud costs. How to write it: confident AI-R&D language ('state-of-the-art LLMs', 'bespoke predictive models', 'hallucination mitigation', 'real-time'). Use a market-gap baseline with no technical metrics (as given above). Never mention that segmentation models already existed, that the LLM is a vendor's, or that experiments used existing tools. Uncertainties are really integration, adoption and commercial outcomes dressed as technical ones. Chronology results stay vague and commercial ('conversion improved'). Name Mirkovic as competent professional alongside Ashworth-Prince."),
"KFI-2024-004": dict(
 field="Computer science: machine learning (generative models) - topology-controlled 3D mesh generation from concept images",
 dates="Started May 2023; FY2024 is year 1 of 2.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)"],
 baseline=[
  "Producing a game-ready model from concept art took an artist 3-5 days.",
  "Public image-to-3D research of 2023 produced dense, irregular meshes (often over 500,000 triangles) without usable UVs.",
  "Multi-view image synthesis from one image was emerging but inconsistent across views.",
  "Game assets need controlled polygon budgets and quad-dominant topology.",
  "No public method generated game-ready topology."],
 advance=[
  "Meshes within a set polygon budget (about 30,000 triangles).",
  "Quad-dominant topology needing at most light clean-up.",
  "Usable UV layouts."],
 uncertainties=[
  ("Whether multi-view synthesis is consistent enough for shape reconstruction.", "Unknown."),
  ("Whether topology can be controlled during generation.", "No precedent."),
  ("Whether UVs can be generated jointly.", "Unknown.")],
 chronology=[
  ("May 2023", "Multi-view synthesis fine-tuned on asset library", "View consistency 78%"),
  ("July 2023", "Coarse shape reconstruction", "Shapes recognisable in 80%"),
  ("September 2023", "Budgeted mesh generation", "30,000-triangle meshes"),
  ("November 2023", "Quad-dominant remeshing", "Topology still irregular"),
  ("January 2024", "UV generation", "Usable in 55%"),
  ("March 2024", "Artist evaluation", "64% need full retopology")],
 outcome=[
  "Partly resolved: budgeted coarse meshes.",
  "Unresolved: 64% need retopology; FY2025 work.",
  "Artist finishing excluded."],
 era_notes=ERA),
"KFI-2024-003": dict(
 field="Computer science: machine learning (generative models) - game-ready text-conditioned motion diffusion",
 dates="Started May 2023; FY2024 is year 1 of 2.",
 people=["Dr Ruth Ellery, Principal Animation Scientist (competent professional)", "Dr Hana Mirkovic, Head of Generative AI (competent professional)"],
 baseline=[
  "Motion diffusion research of 2022-2023 generated plausible motion from text.",
  "Published outputs had foot-sliding above 5cm and did not loop.",
  "Models were tied to one skeleton.",
  "Background character animation was hand-made or captured, at high cost.",
  "Captured motion has under 2cm foot-sliding."],
 advance=[
  "Loopable clips from text.",
  "Foot-sliding toward 2cm.",
  "Use on game rigs."],
 uncertainties=[
  ("Whether loopability constraints can be imposed in diffusion.", "Unknown."),
  ("Whether a foot-contact loss reduces sliding.", "Unknown."),
  ("Whether text descriptions of game actions are covered by data.", "Unknown.")],
 chronology=[
  ("May 2023", "Training on mocap library with text labels", "Plausible motion"),
  ("July 2023", "Loop constraint", "Loops clean"),
  ("September 2023", "Foot-contact loss", "Sliding 9cm to 6cm"),
  ("November 2023", "Game-rig evaluation", "Usable on main rig"),
  ("March 2024", "Year-end evaluation", "6cm")],
 outcome=[
  "Partly resolved: loopable clips; 6cm sliding.",
  "Open for FY2025: physics guidance and retargeting.",
  "Animation polish excluded."],
 era_notes=ERA),
"KFI-2021-004": dict(
 field="Computer science: real-time computer graphics - cost reduction of ray-traced probe global illumination",
 dates="Started June 2020; FY2024 is the final year (complete at the November 2023 launch).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2024 GI covered 16km² worlds at 4.5ms with 2% leaks and 120ms destruction response (FY2023 result).",
  "Production budget was 4ms.",
  "Uniform ray budgets wasted rays on stable probes.",
  "Visibility data was memory-heavy.",
  "Asynchronous compute was unused."],
 advance=[
  "Under 4ms at production quality.",
  "No regression in leaks or response.",
  "Codified for Skyreach II."],
 uncertainties=[
  ("Whether importance-based ray budgets keep quality.", "Unknown."),
  ("Whether cheaper visibility encodings reintroduce leaks.", "Unknown."),
  ("Whether async compute scheduling is stable.", "Unknown.")],
 chronology=[
  ("April 2023", "Importance-based ray budgets", "4.1ms"),
  ("June 2023", "Compact visibility encoding", "Leaks 2%"),
  ("August 2023", "Async compute", "3.8ms"),
  ("October 2023", "Final validation", "No regressions"),
  ("November 2023", "Launch", "Codified")],
 outcome=[
  "Resolved: 3.8ms with no regressions.",
  "Workstream complete.",
  "Post-launch patches excluded."],
 era_notes=ERA),
"KFI-2024-006": dict(
 field="Computer science: machine learning systems - sub-4-bit quantised language-model inference on games consoles",
 dates="Started June 2023; FY2024 is year 1 of 2.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)", "Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "Kestrelfall's grounded NPC model had 1.3B parameters (KFI-2024-001).",
  "Server inference for every conversation was too costly at Kestrelfall's scale.",
  "Console budget was about 300MB and 8ms per token.",
  "Published 4-bit quantisation work targeted server GPUs.",
  "Console compute units lack some instructions assumed by published kernels."],
 advance=[
  "Model under 300MB.",
  "8ms per token on console.",
  "Contradiction rate within 1 point of the server model."],
 uncertainties=[
  ("Whether 4-bit or lower quantisation preserves grounding.", "Unknown."),
  ("Whether console kernels can be efficient.", "Unknown."),
  ("Whether KV cache fits memory.", "Unknown.")],
 chronology=[
  ("June 2023", "8-bit baseline", "1.4GB; 19ms/token"),
  ("August 2023", "4-bit quantisation", "390MB; contradictions +0.8 points"),
  ("October 2023", "Console kernels", "13.5ms/token"),
  ("December 2023", "Weight sharing", "340MB"),
  ("March 2024", "Evaluation", "11.2ms/token; 40% over target")],
 outcome=[
  "Partly resolved: 340MB, 11.2ms per token.",
  "Open for FY2025: mixed precision and cache compression.",
  "Integration into titles excluded."],
 era_notes=ERA),
}

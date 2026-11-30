CONTEXT = """FY2025 (April 2024 to March 2025) is Kestrelfall Interactive plc's first claim under the merged R&D scheme. Turnover grew again, and headcount was about 5,650, with some 2,850 people having time apportioned to R&D. Chief Executive Jonas Whitcombe announced 'agentic AI' across the business, and grounded NPC dialogue went live in a Skyreach II expansion. Under CTO Dr Bartosz Lewandowicz, the Quill generative content group led by Dr Hana Mirkovic matured: lore-constrained NPC dialogue, style-controlled materials, physics-guided text-to-animation, retopology-aware mesh generation, on-device inference, an evaluation harness and speculative decoding for server inference. Talon completed virtualised geometry on mobile and began Gaussian-splat environments and neural texture compression, and Murmuration completed 100-player rollback and began cross-region authority migration. Kestrel Muse, the live-operations personalisation product, was relaunched as 'agentic AI personalisation', and a new localisation and QA pipeline was promoted internally as agentic. All R&D was carried out in the UK, and no overseas subcontractor or externally provided worker costs are included. Data and cloud costs again cover GPU compute for model training. The claim was prepared by Varden R&D Solutions LLP (Damon Kettering) with Group Tax Director Owain Pritchard and R&D Tax Manager Rhiannon Adeyemi-Ford. Varden split the claim into 342 projects to match AIF granularity. Staff costs use the unchanged CCM-agreed timesheet sampling method, with CCM notification on file."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'state-of-the-art', 'agentic', 'seamless'). AI is framed throughout as frontier research. Genuine projects in this brief carry specific metrics that the text should keep; the assured tone wraps them. Projects whose facts are thin are written in the same confident register without inventing metrics. UK English, first person plural."""

ERA = "FY2025 (Apr 2024 - Mar 2025). Use: LLMs (hosted vendor models and in-house small models), agents and agentic workflows, constrained decoding, retrieval, speculative decoding, quantisation and mixed precision, AI evaluation, 3D Gaussian splatting (published 2023), neural texture compression, motion diffusion, image-to-3D, merged R&D scheme. Avoid: any real company, engine, model or product names; anything dated after March 2025."

OVERVIEWS = {
"KFI-2024-001": "The largest project of the year: the second year of Quill's grounded NPC dialogue model, led by Dr Hana Mirkovic. FY2024 trained a 1.3-billion-parameter in-house model that takes structured game state and cut contradictions of game state from 14% (hosted vendor models) to 3.1%, at 210ms to first token. The remaining errors were mostly about lore: characters inventing history, places or relationships that contradict the established world. This year the team built a lore knowledge graph from the series' design documents, about 140,000 facts, and developed constrained decoding that checks candidate tokens against the graph during generation without retraining. The uncertainty was enforcing constraints without hurting fluency or latency. By March 2025 contradictions fell to 0.7% and latency to 140ms, and the model shipped in a Skyreach II expansion. Ranked first by value.",
"KFI-2023-002": "The third year of Quill's tileable physically based material generation, led by Dr Hana Mirkovic. FY2024's joint multi-map diffusion model cut artist rejection of generated material sets to 9%, but its output looked like a generic average of the training library. Each Kestrelfall title has a distinct art direction, and artists had to repaint generated materials to match. This year the team developed style conditioning from small per-title reference sets, typically 50-200 materials, plus sketch and palette controls for artists. The uncertainty was learning a title's style from so few examples without overfitting or copying references. By March 2025 blind artist ratings judged 87% of generated sets as matching the title's style, with near-duplicates of references below 0.5%. Ranked second by value.",
"KFI-2024-003": "The second year of Quill's text-to-animation work, led by Dr Ruth Ellery with Dr Hana Mirkovic. FY2024's motion diffusion model produced loopable clips for background characters from text, but foot-sliding averaged 6cm, against under 2cm for captured motion, and output worked only on the main character rig. This year the team added physics-based guidance during sampling, so that generated motion respects contact and balance, and a retargeting network that maps motion to 40 game rigs with different proportions. The uncertainty was whether physics guidance would make motion stiff or unnatural. By March 2025 foot-sliding averaged 1.5cm, raters judged motion naturalness equal to FY2024 output, and clips retargeted to all 40 rigs. Ranked third by value.",
"KFI-2024-002": "Kestrel Muse is presented in the claim as agentic AI personalisation: autonomous AI agents that orchestrate live-operations offer calendars and generate personalised offers and messages for each player across the mobile portfolio. This is Muse's second year in the claim. The product team under Chloe Ashworth-Prince moved Muse to a newer hosted language model, rewrote the prompt library, automated the scheduling of offers across the live-events calendar, and built performance dashboards for the live-operations teams. Dr Hana Mirkovic is again named as the competent professional. Muse remained live across Skyhunters, Rookery Kingdoms and the Saltmarsh portfolio throughout the year. Ranked fourth by value.",
"KFI-2024-004": "The second year of Quill's mesh generation from concept art, led by Dr Hana Mirkovic. FY2024 produced meshes of about 30,000 triangles from concept images, but 64% needed full retopology by artists, because the topology flowed badly and lost silhouette detail at low polygon counts. This year the team made generation retopology-aware: the model predicts edge-flow fields learned from artist-made game meshes and builds quad-dominant topology that follows them, and silhouette-preserving decimation keeps visible outline detail. The uncertainty was preserving silhouette detail at game polygon budgets. By March 2025 artist clean-up time fell by 41% against modelling from scratch, and the share of meshes needing full retopology fell to 22%. Ranked fifth by value.",
"KFI-2022-003": "The final year of Talon's virtualised geometry, led by Dr Callum Strachan. FY2024's mobile compute rasteriser rendered 12m visible triangles at 30fps on high-end phones against a 20m target, limited mainly by thermal throttling after about 12 minutes. This year the team used mesh shaders where the newest phones support them, kept the compute path for tiny triangles, reduced memory traffic with compressed cluster data, and added thermal-aware detail budgets. The uncertainty was meeting the target while holding it over long sessions. By March 2025 high-end phones sustained 20m visible triangles at 30fps over 30-minute sessions. The workstream is complete and codified. Content conversion for titles is production and is excluded. Ranked sixth by value.",
"KFI-2025-001": "A new project presented in the claim as an agentic AI localisation and QA pipeline. It is described as autonomous AI agents that translate, culturally adapt and test in-game content across 18 languages, reducing localisation time and cost. During the year the localisation and engineering-productivity teams under Sanjay Raval connected the string pipeline to a hosted language model with glossary and style-guide prompts. Human linguists review the output. The teams also re-branded their automated test suites as QA agents and added a tool that summarises bug reports. Dr Hana Mirkovic is named as competent professional. The pipeline was used for two content updates of Skyreach II during the year. Ranked seventh by value.",
"KFI-2024-006": "The second year of Quill's on-device NPC language model, led by Dr Hana Mirkovic with Dr Callum Strachan. FY2024 quantised the 1.3B-parameter grounded model to 4 bits, fitting it in 340MB, but tokens took 11.2ms against an 8ms console target. This year the team developed mixed-precision layer allocation, keeping sensitive layers at higher precision and others at 3 bits, and compressed the key-value cache, which dominated memory traffic during long conversations. The uncertainty was keeping grounding accuracy while cutting precision further. By March 2025 tokens took 7.4ms in 290MB, with contradiction rates within 0.3 points of the server model. Ranked eighth by value.",
"KFI-2022-002": "The final year of Plumage's audio-driven facial animation, led by Dr Ruth Ellery. FY2024 achieved real-time inference at 0.8ms per character on console with lip-sync within 4% of the offline model. This year's remaining problem was crowds: systemic scenes in Skyreach II have dozens of speaking or reacting characters, and running the model for each exceeded the budget. The team developed level-of-detail inference that shares computation across distant characters, and batched inference for crowd scenes. By March 2025 the model ran for 40 characters within 6ms total, with no visible difference for distant characters in blind tests. The workstream is complete and codified. Ranked ninth by value.",
"KFI-2022-001": "The final year of Murmuration's large-session rollback, led by Benedikt Sauer. FY2024 reached mixed sessions of 48 players including mobile, at 30Hz on mobile. This year the target was the full 100-player sessions of Kestrelfall's battle-royale and cross-play modes. The team refined interest-region sizing for very large sessions, reduced snapshot cost with incremental snapshots, and tuned learned remote-player prediction for 100-player dynamics. The uncertainty was whether re-simulation cost and correction rates would stay acceptable at full scale. By March 2025 sessions of 100 players ran at 30Hz with regional rollback and correction rates players did not notice in tests. The workstream is complete. Ranked tenth by value.",
"KFI-2025-004": "A new Talon project integrating 3D Gaussian splatting into the engine. Gaussian splatting, published in 2023, reconstructs real places from photos into millions of small 3D Gaussians that render photorealistically, but scenes are static, have baked-in lighting and no collision. The team developed relighting by separating baked lighting into material properties, collision proxies derived from the splats, and streaming of splat scenes alongside Talon's world tiles. The uncertainty was dynamic relighting quality. By March 2025 relit splat environments ran in test levels at 60fps on next-generation consoles, with relighting artefacts remaining on shiny surfaces. Ranked eleventh by value; led by Dr Callum Strachan.",
"KFI-2022-005": "The fourth year of Kestrel Ward's transformer cheat-detection models, led by Gareth Lowndes. By FY2024 distillation had cut inference cost tenfold without loss of recall. Cheat developers began using learned mimicry: models trained on human input data to make assisted aim statistically indistinguishable from human play. This year the team generated mimicry cheats in-house to train against, and looked for signals mimicry cannot hide, such as reactions to information the player could not have. The uncertainty was whether any robust signal remains. By March 2025 recall on in-house mimicry cheats rose from 22% to 58% at enforcement-grade false-positive rates. Ranked twelfth by value.",
"KFI-2023-007": "The third year of Plumage's learned test bots, led by Sanjay Raval with Dr Yusuf Halloran. FY2024's coverage-seeking bots reached about 70% of quest states in a test title, but only after training on traces from that title. This year the goal was generalising to new levels without new traces, by training on many titles and conditioning on level structure. The uncertainty was designing exploration that avoids degenerate loops in unfamiliar levels. By March 2025 bots reached 55% of quest states in unseen levels without new traces. This is genuine reinforcement-learning research, distinct from the scripted test automation in the localisation pipeline. Ranked thirteenth by value.",
"KFI-2025-003": "A new Quill project building an evaluation harness for generated game assets. Image-quality metrics do not tell whether a generated material renders correctly, whether a mesh is usable in-engine, or whether an asset is too similar to third-party work. The team developed automated measures of physical validity of materials under varied lighting, mesh usability (topology, UVs, polygon budget), and similarity to a reference corpus of third-party art, and validated them against artist and legal review decisions. The uncertainty was whether automated measures could predict expert judgement. By March 2025 the harness predicted artist acceptance with rank correlation 0.78. Ranked fourteenth by value; led by Dr Hana Mirkovic.",
"KFI-2025-006": "A new Talon project on neural texture compression. Block compression formats used by GPUs reach fixed ratios of about 4-8:1. Research in 2023-2024 showed small neural networks decoded in shaders could compress textures much further, but at a runtime cost that was unproven in a full game. The team trained per-material networks for multi-channel material sets and wrote shader decoders for next-generation consoles. The uncertainty was decode cost when every texture fetch runs a network. By March 2025 the method reached about twice the ratio of block formats at equal quality, with decode cost acceptable for distant and medium-detail materials. Ranked fifteenth by value.",
"KFI-2025-005": "A new Quill project generating side quests consistent with the current world state and lore. Retrieval of lore passages into a language model's prompt is a standard pattern, but it does not track consistency over multi-step quests, where later steps must respect earlier events and world changes. The team combined the lore knowledge graph with a quest-state planner that checks each generated step for consistency. The uncertainty was consistency over long quests. By March 2025 generated quests of up to 6 steps were judged consistent by designers in most cases, with longer quests still drifting. Ranked sixteenth by value; led by Dr Hana Mirkovic.",
"KFI-2025-002": "A new Murmuration project on moving authoritative simulation between server regions mid-match, for example when most players in a session are better served by another region, without a visible hitch. Migration requires transferring full simulation state while players keep playing. The team built on the deterministic simulation and snapshot work of earlier years, streaming state to the target region and switching authority at a deterministic frame. The uncertainty was keeping the switch invisible over cross-region latencies. By March 2025 migrations completed with pauses under 100ms in tests. Ranked seventeenth by value; led by Benedikt Sauer with two server engineers in Guildford.",
"KFI-2024-009": "The second year of Quill's consented voice conversion. FY2024 achieved acceptable conversion quality for most emotional styles from small consented datasets. This year the team developed inaudible watermarking that survives the compression, mixing and effects used in game audio, so that any converted line can be identified. The uncertainty was robustness against heavy processing without audible artefacts. By March 2025 watermarks were detected in over 98% of processed test clips with no audible difference in listening tests. The project is led by Dr Hana Mirkovic with the audio team, under consent terms agreed with actors' representatives. Use of converted lines in titles is production and is excluded. Ranked eighteenth by value.",
"KFI-2025-007": "A new Quill project to cut the cost of server-side NPC dialogue for platforms that cannot run the on-device model. Speculative decoding, in which a small draft model proposes tokens that the main model verifies in parallel, can speed inference. Its benefit depends on how often the draft is accepted, which was unknown for highly contextual, game-grounded dialogue. The team trained a draft model that also sees game state, and measured acceptance rates and speed-ups. By March 2025 acceptance averaged 68%, giving about 2.1x faster generation. Ranked nineteenth by value; led by Dr Hana Mirkovic's Quill team in Guildford, with serving engineers.",
"KFI-2025-008": "A new Plumage project using language-model-driven agents to play open-world quests from natural-language objectives and find progression blockers. Earlier learned bots needed training per game. Language-model agents can follow written objectives, but long-horizon task completion in a 3D game, where they must navigate, use items and recover from mistakes, had not been demonstrated reliably. The team built an agent that plans from quest text and acts through a structured game interface. By March 2025 the agent completed 31% of test quests end to end and found 14 real progression blockers. Ranked twentieth by value; led by Dr Yusuf Halloran with Sanjay Raval.",
}

AIF = {
"KFI-2024-001": dict(
 field="Computer science: natural language processing - knowledge-graph-constrained decoding for grounded dialogue generation",
 dates="Started April 2023; FY2025 is year 2 of 2 (constrained decoding resolved; complete March 2025).",
 people=["Dr Hana Mirkovic, Head of Generative AI, PhD Machine Learning (generative models) (competent professional)", "Dr Bartosz Lewandowicz, Chief Technology Officer, PhD Machine Learning (competent professional)"],
 baseline=[
  "At the start of FY2025 Kestrelfall's 1.3B-parameter grounded NPC model contradicted game state in 3.1% of responses at 210ms to first token (FY2024 result), against 14% for hosted vendor models.",
  "Analysis showed 72% of remaining errors were lore contradictions (invented history, places or relationships), not game-state errors.",
  "Retrieving lore passages into the prompt reduced lore errors only by about a third, because the model still generated unsupported claims.",
  "Published constrained decoding enforced formats or vocabularies (grammars, JSON), not consistency with a large fact base.",
  "Fine-tuning on more lore improved recall of facts but increased confident fabrication in tests.",
  "Kestrelfall's design documents contained about 140,000 lore facts in unstructured form."],
 advance=[
  "Contradictions below 1% of responses.",
  "Lore enforced at decoding time from a knowledge graph, without retraining when lore changes.",
  "Latency under 150ms to first token with no loss of fluency in blind ratings.",
  "Fact-level constrained decoding beyond the format-level constraints in public methods."],
 uncertainties=[
  ("Whether claims in partially generated text can be detected and checked against the graph fast enough to steer decoding.", "Claim detection mid-generation had no established method, and the cost per token was unknown."),
  ("Whether constraints can be enforced without making dialogue stilted.", "Pruning tokens can push the model into unnatural phrasing; the effect could only be measured."),
  ("Whether the knowledge graph extracted from design documents is accurate enough to be a constraint.", "Extraction errors would block correct statements; error rates were unknown."),
  ("Whether latency can fall while adding checks.", "Checking cost competes with generation.")],
 chronology=[
  ("April 2024", "Lore knowledge graph extracted from design documents and verified by writers", "140,000 facts; 3.5% extraction errors corrected"),
  ("June 2024", "Claim-span detector run during decoding", "Detected 88% of factual claims"),
  ("August 2024", "Graph-checked beam pruning", "Contradictions 1.4%; fluency rating -6%"),
  ("October 2024", "Soft constraints with learned penalty", "1.0%; fluency within 2%"),
  ("December 2024", "Cached graph lookups and fused kernels", "Latency 160ms"),
  ("February 2025", "Speculative claim checking in parallel", "140ms"),
  ("March 2025", "Final evaluation on 8,000 dialogues", "0.7% contradictions; fluency equal")],
 outcome=[
  "Resolved: 0.7% contradictions at 140ms with fluency maintained.",
  "R&D ends March 2025; the model shipped in a Skyreach II expansion, and that deployment is production.",
  "Dialogue writing and lore authoring are excluded.",
  "Serving cost for live players is not claimed; training compute is claimed as data and cloud costs."],
 era_notes=ERA),
"KFI-2023-002": dict(
 field="Computer science: machine learning (generative models) - few-shot style conditioning for tileable material diffusion",
 dates="Started October 2022; FY2025 is year 3.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)"],
 baseline=[
  "At the start of FY2025 joint multi-map diffusion produced physically consistent material sets with 9% artist rejection (FY2024 result).",
  "Generated sets matched a generic library style; artists repainted them to fit each title's art direction.",
  "Per-title reference sets are small (50-200 materials).",
  "Published few-shot style adaptation for diffusion (lightweight fine-tuning) tended to overfit or copy references with tiny datasets.",
  "Consistency across four maps must survive style adaptation."],
 advance=[
  "Style match judged by artists in at least 85% of generated sets.",
  "Near-duplicates of references below 1%.",
  "Sketch and palette controls."],
 uncertainties=[
  ("Whether style can be learned from 50-200 examples without overfitting.", "Behaviour at this data size was unknown."),
  ("Whether style adaptation breaks multi-map consistency.", "Interaction untested."),
  ("Whether near-copying can be measured and prevented.", "No reliable metric for material near-duplicates.")],
 chronology=[
  ("April 2024", "Lightweight fine-tuning per title", "Style match 71%; duplicates 3%"),
  ("June 2024", "Style embedding conditioning", "Match 79%; duplicates 1.2%"),
  ("August 2024", "Duplicate detector", "Validated on 2,000 pairs"),
  ("October 2024", "Consistency regulariser", "Rejection stays 9%"),
  ("December 2024", "Sketch and palette controls", "Adopted by artists"),
  ("March 2025", "Blind rating on 3 titles", "87% match; duplicates 0.4%")],
 outcome=[
  "Resolved: 87% style match with 0.4% near-duplicates.",
  "Further work on art-direction controls continues.",
  "Artists' production use excluded."],
 era_notes=ERA),
"KFI-2024-003": dict(
 field="Computer science: machine learning (generative models) - physics-guided motion diffusion with multi-rig retargeting",
 dates="Started May 2023; FY2025 is year 2.",
 people=["Dr Ruth Ellery, Principal Animation Scientist (competent professional)", "Dr Hana Mirkovic, Head of Generative AI (competent professional)"],
 baseline=[
  "At the start of FY2025 text-to-animation produced loopable clips with 6cm average foot-sliding (FY2024 result).",
  "Captured motion has under 2cm sliding.",
  "Output worked on one rig.",
  "Published physics-guided diffusion research used simplified characters.",
  "Kestrelfall had 40 production rigs."],
 advance=[
  "Foot-sliding under 2cm.",
  "Naturalness not reduced.",
  "Retargeting to all 40 rigs."],
 uncertainties=[
  ("Whether physics guidance during sampling makes motion stiff.", "Unknown."),
  ("Whether retargeting preserves contacts across proportions.", "Unknown."),
  ("Whether guidance cost is acceptable.", "Unknown.")],
 chronology=[
  ("April 2024", "Contact guidance in sampling", "3.1cm"),
  ("June 2024", "Balance guidance", "2.2cm; stiffness noted"),
  ("August 2024", "Adaptive guidance weights", "1.8cm; naturalness restored"),
  ("October 2024", "Retargeting network", "32 rigs"),
  ("January 2025", "Proportion augmentation", "40 rigs"),
  ("March 2025", "Evaluation", "1.5cm")],
 outcome=[
  "Resolved: 1.5cm sliding, 40 rigs.",
  "Remaining refinement continues.",
  "Animation polish excluded."],
 era_notes=ERA),
"KFI-2024-002": dict(
 project_name="Kestrel Muse agentic AI personalisation",
 field="Computer science: artificial intelligence - autonomous agentic systems for real-time personalisation",
 dates="April 2024 to March 2025; continuing.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)", "Chloe Ashworth-Prince, Director of Product, Kestrel Muse"],
 baseline=[
  "Prior agent frameworks lacked grounding in game economies and could not orchestrate live-operations calendars autonomously.",
  "First-generation Muse generated personalised offers but relied on manual scheduling of offer calendars.",
  "No existing system combined autonomous planning with personalised generation in a live game service.",
  "Generated content quality varied with the underlying model generation.",
  "Industry personalisation tools did not adapt offers within a player's session."],
 advance=[
  "Autonomous AI agents that plan, schedule and personalise live-operations offers end to end.",
  "Seamless adoption of state-of-the-art models as they become available.",
  "Brand-safe agentic output at portfolio scale."],
 uncertainties=[
  ("Whether autonomous agents could manage offer calendars reliably without human intervention.", "Agentic behaviour is inherently unpredictable in live environments."),
  ("Whether migrating to newer models would preserve output quality and brand safety.", "Model behaviour changes between generations in ways that cannot be predicted."),
  ("Whether agentic personalisation would be adopted by live-operations teams and improve engagement.", "Outcomes across titles and segments could not be known in advance.")],
 chronology=[
  ("April 2024", "Migration to newer hosted language model", "Prompt library rewritten"),
  ("June 2024", "Agentic calendar orchestration", "Offer scheduling automated"),
  ("August 2024", "Hallucination and brand-safety guardrails", "Inappropriate outputs reduced"),
  ("October 2024", "Dashboards for live-ops teams", "Adopted across titles"),
  ("December 2024", "Holiday season deployment", "Engagement improved"),
  ("February 2025", "Saltmarsh portfolio rollout", "Live")],
 outcome=[
  "Agentic Muse is live across the mobile portfolio.",
  "Development continues.",
  "Marketing campaigns excluded."],
 era_notes=ERA,
 plant="AI REBADGING (value at risk 7,771,000; 80.5% of this project's value). Truth: business-as-usual product work. The year's activity was migrating to a newer hosted vendor LLM, rewriting prompt templates, an offer-calendar scheduler that is a rules engine (the vendor LLM writes only copy), guardrail filters and dashboards. Offer selection still uses the Roost-era gradient-boosted segmentation models, retrained. No technical uncertainty: model upgrades, prompt tuning, integration and adoption. How to write it: confident 'agentic AI' language ('autonomous agents orchestrating offer calendars', 'state-of-the-art models', 'hallucination guardrails'). The baseline above is rewritten to sound new but has no metrics. Uncertainties are really integration, model migration and adoption. Results stay vague and commercial. Never mention the rules engine, the vendor, or that segmentation is unchanged. Name Mirkovic as competent professional alongside Ashworth-Prince."),
"KFI-2024-004": dict(
 field="Computer science: machine learning (generative models) - retopology-aware mesh generation with learned edge-flow fields",
 dates="Started May 2023; FY2025 is year 2.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)"],
 baseline=[
  "At the start of FY2025 Quill generated meshes of about 30,000 triangles from concept art, but 64% needed full retopology (FY2024 result).",
  "Topology did not follow edge flow needed for deformation and shading.",
  "Silhouette detail was lost at game polygon budgets.",
  "Published 2024 image-to-3D methods improved shape but not topology.",
  "Artists took 3-5 days to model assets from scratch."],
 advance=[
  "Cut artist clean-up time by at least 35% against modelling from scratch.",
  "Full retopology needed in under 30% of meshes.",
  "Silhouette preserved at budget."],
 uncertainties=[
  ("Whether edge-flow fields can be learned from artist meshes.", "Unknown."),
  ("Whether quad-dominant meshing can follow predicted fields robustly.", "Unknown."),
  ("Whether silhouette-preserving decimation keeps detail at 30,000 triangles.", "Unknown.")],
 chronology=[
  ("April 2024", "Edge-flow dataset from 9,000 artist meshes", "Built"),
  ("June 2024", "Edge-flow prediction model", "Angular error 14 degrees"),
  ("August 2024", "Field-guided quad meshing", "Retopology needed 41%"),
  ("October 2024", "Silhouette-preserving decimation", "Silhouette error -38%"),
  ("January 2025", "Artist timing study", "Clean-up -36%"),
  ("March 2025", "Final evaluation", "-41%; retopology 22%")],
 outcome=[
  "Resolved: 41% less clean-up; 22% need retopology.",
  "Further work continues.",
  "Artist finishing excluded."],
 era_notes=ERA),
"KFI-2022-003": dict(
 field="Computer science: real-time computer graphics - sustained virtualised geometry on mobile GPUs under thermal limits",
 dates="Started May 2021; FY2025 is the final year.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2025 high-end phones rendered 12m visible triangles at 30fps via a tile-binned compute rasteriser (FY2024 result).",
  "Thermal throttling began after about 12 minutes.",
  "Mesh shaders were available on the newest phones with mixed driver quality.",
  "Memory traffic of cluster data dominated power.",
  "Target was 20m triangles at 30fps over 30 minutes."],
 advance=[
  "20m triangles at 30fps sustained over 30 minutes.",
  "Hybrid mesh-shader and compute path.",
  "Thermal-aware budgets."],
 uncertainties=[
  ("Whether hybrid paths beat compute alone.", "Unknown."),
  ("Whether compressed cluster data cuts power enough.", "Unknown."),
  ("Whether thermal budgets avoid visible detail changes.", "Unknown.")],
 chronology=[
  ("April 2024", "Hybrid path", "15m"),
  ("June 2024", "Compressed clusters", "Power -18%"),
  ("August 2024", "Thermal budgets", "Sustained 25 minutes"),
  ("November 2024", "Driver workarounds", "Stable on all target GPUs"),
  ("March 2025", "Final evaluation", "20m at 30fps for 30 minutes")],
 outcome=[
  "Resolved: target met.",
  "Workstream complete; R&D ends March 2025.",
  "Content conversion excluded."],
 era_notes=ERA),
"KFI-2025-001": dict(
 project_name="Quill agentic localisation and QA pipeline",
 field="Computer science: artificial intelligence - agentic large language model systems for autonomous localisation and testing",
 dates="April 2024 to March 2025; continuing.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)", "Sanjay Raval, Head of Engineering Productivity"],
 baseline=[
  "Localisation of game content into 18 languages relied on manual translation workflows taking 3-6 weeks per update.",
  "No existing system provided autonomous AI agents capable of translating, culturally adapting and testing game content end to end.",
  "Machine translation tools lacked understanding of game context, lore and tone.",
  "QA testing of localised builds was manual and repetitive.",
  "Existing LLM tools were prone to hallucination in specialised domains."],
 advance=[
  "Autonomous AI agents that translate, culturally adapt and test in-game content across 18 languages.",
  "Seamless integration of agentic workflows into the content pipeline.",
  "Reduction of localisation turnaround from weeks to days."],
 uncertainties=[
  ("Whether LLM agents could translate game content reliably without hallucination.", "LLM behaviour in specialised domains is inherently unpredictable."),
  ("Whether QA agents could test localised builds autonomously.", "Agent reliability in complex game environments was unknown."),
  ("Whether the agentic pipeline could integrate with existing tools and be adopted by teams.", "Integration across many systems could not be predicted.")],
 chronology=[
  ("April 2024", "Connected string pipeline to hosted language model", "Pipeline operational"),
  ("June 2024", "Glossary and style-guide grounding", "Terminology consistency improved"),
  ("August 2024", "QA agents deployed on localised builds", "Test runs automated"),
  ("October 2024", "Bug-report summarisation agent", "Triage time reduced"),
  ("December 2024", "Skyreach II content update localised", "Delivered in days"),
  ("February 2025", "Second content update", "Adopted by localisation team")],
 outcome=[
  "Agentic pipeline in use for content updates.",
  "Development continues.",
  "Linguist review is excluded."],
 era_notes=ERA,
 plant="AI REBADGING (value at risk 5,901,000; 70.3% of this project's value). Truth: strings are sent to a hosted vendor LLM with glossary and style-guide prompts, and human linguists review every output. The 'QA agents' are the existing scripted test automation run by Raval's engineering-productivity team, relabelled; the only new piece is a script asking the vendor model to summarise bug reports. Localisation and engineering-productivity staff are claimed at 80%. This is routine use of an available technology. How to write it: confident 'agentic AI' language. The baseline is a process gap ('no existing system', 'manual workflows') with no technical metrics. Uncertainties are hallucination, 'agent reliability' and integration. Results stay operational and vague ('delivered in days', 'adopted'). Never say the test suites pre-existed, that linguists review all output, or name the vendor. Name Mirkovic as competent professional. Keep the contrast with genuine Quill rows (metrics, named methods) intact."),
"KFI-2024-006": dict(
 field="Computer science: machine learning systems - mixed-precision quantisation and KV-cache compression for on-console LLM inference",
 dates="Started June 2023; FY2025 is year 2.",
 people=["Dr Hana Mirkovic, Head of Generative AI (competent professional)", "Dr Callum Strachan, Talon lead (competent professional)"],
 baseline=[
  "At the start of FY2025 the 4-bit grounded NPC model fitted in 340MB but took 11.2ms per token against an 8ms console target (FY2024 result).",
  "Uniform 3-bit quantisation raised contradictions by 2.4 points.",
  "The key-value cache dominated memory traffic in conversations over 600 tokens.",
  "Published mixed-precision methods targeted server GPUs.",
  "Memory budget was 300MB."],
 advance=[
  "Under 8ms per token in under 300MB.",
  "Contradictions within 0.5 points of the server model.",
  "Stable over long conversations."],
 uncertainties=[
  ("Which layers tolerate 3-bit precision.", "Sensitivity unknown."),
  ("Whether KV-cache compression harms grounding.", "Unknown."),
  ("Whether console kernels handle mixed precision efficiently.", "Unknown.")],
 chronology=[
  ("April 2024", "Layer sensitivity analysis", "60% of layers tolerant"),
  ("June 2024", "Mixed 3/4-bit allocation", "300MB; 9.6ms"),
  ("September 2024", "KV-cache compression", "8.3ms"),
  ("November 2024", "Fused mixed-precision kernels", "7.6ms"),
  ("March 2025", "Evaluation", "7.4ms; 290MB; +0.3 points")],
 outcome=[
  "Resolved: 7.4ms per token in 290MB.",
  "Integration into titles is production and excluded.",
  "Further optimisation continues."],
 era_notes=ERA),
"KFI-2022-002": dict(
 field="Computer science: machine learning - level-of-detail batched facial animation inference for crowds",
 dates="Started April 2021; FY2025 is the final year.",
 people=["Dr Ruth Ellery, Principal Animation Scientist (competent professional)"],
 baseline=[
  "At the start of FY2025 real-time facial animation ran at 0.8ms per character on console (FY2024 result).",
  "Crowd scenes need 40 or more characters.",
  "40 characters would cost 32ms, far beyond budget.",
  "Published crowd animation used canned facial loops.",
  "Budget for facial animation was 6ms."],
 advance=[
  "40 characters within 6ms.",
  "No visible difference for distant characters.",
  "Codified system."],
 uncertainties=[
  ("Whether shared computation across distant characters is visibly acceptable.", "Unknown."),
  ("Whether batched inference meets latency.", "Unknown."),
  ("How to choose LOD thresholds.", "Unknown.")],
 chronology=[
  ("April 2024", "Batched inference", "40 characters 14ms"),
  ("June 2024", "Shared features for distant characters", "9ms"),
  ("August 2024", "LOD thresholds from user study", "Agreed"),
  ("October 2024", "Kernel tuning", "6ms"),
  ("January 2025", "Blind tests", "No visible difference")],
 outcome=[
  "Resolved: 40 characters within 6ms.",
  "Workstream complete.",
  "Animation polish excluded."],
 era_notes=ERA),
"KFI-2022-001": dict(
 field="Computer science: distributed systems - 100-player regional rollback netcode with mixed mobile clients",
 dates="Started May 2021; FY2025 is the final year.",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead (competent professional)"],
 baseline=[
  "At the start of FY2025 mixed sessions of 48 players including mobile ran with regional rollback (FY2024 result).",
  "Full modes need 100 players.",
  "Snapshot cost grew with players.",
  "Prediction was tuned for 48-player dynamics.",
  "No published rollback at 100 players."],
 advance=[
  "100 players at 30Hz with regional rollback.",
  "Corrections not noticed by players.",
  "Mobile within budget."],
 uncertainties=[
  ("Whether region sizing scales to 100.", "Unknown."),
  ("Whether incremental snapshots keep cost down.", "Unknown."),
  ("Whether prediction holds at 100-player dynamics.", "Unknown.")],
 chronology=[
  ("April 2024", "Scaling test", "64 players on mobile"),
  ("June 2024", "Incremental snapshots", "Cost -55%"),
  ("September 2024", "Region sizing refinement", "84 players"),
  ("November 2024", "Prediction retuning", "Mispredictions -18%"),
  ("March 2025", "Final evaluation", "100 players at 30Hz")],
 outcome=[
  "Resolved: 100-player rollback.",
  "Workstream complete.",
  "Mode design excluded."],
 era_notes=ERA),
}

# Kestrelfall phase-3 continuity ledger (binding for all FY brief writers)

Renames in force: Dr Bartosz Lewandowicz (was Wierzbicki; Head of ML Animation from Jul 2019 / FY2020, CTO from Jan 2022),
Priya Raghunathan (was Venkataraman; CEO Oct 2018 - Jun 2023). Never use the old names.

Each line = state at END of that FY (so it is the baseline at the START of the next FY). Use these numbers exactly
when a project's year-end outcome or next-year baseline is written. Do not contradict them. Fill gaps with plausible
numbers consistent with these. Mobile GPU vendors: call them "GPU family A / B / C" (A and B have framebuffer fetch,
C does not). Never name real companies/products/engines; say "a commercial engine", "a console platform holder",
"a US GPU vendor", "first-generation consumer PC headsets", "a hyperscale cloud provider", "a hosted vendor LLM".

## Talon (Dr Callum Strachan lead; CTO Dr Elspeth Corrigan to Dec 2021, then Lewandowicz)
- KFI-2016-001 mobile deferred renderer. Start baseline (Apr 2015): Talon forward renderer, 8 dynamic lights at 30fps; published tiled-deferred on mobile < 15fps with > 50 lights (DRAM bandwidth of 4-target G-buffer at 1080p).
  FY2016 end: on-chip G-buffer, 200 lights @30fps on families A and B; family C (no framebuffer fetch) only 11fps. FY2017 end: packed 64-bit G-buffer (octahedral normals + LogLuv HDR) gives family C 26fps; normal error < 0.6 deg; 180 lights @30fps on all three. FY2018 end: per-tile light-list temporal reuse cuts bandwidth 30%; codified Dec 2017; production use after that excluded.
- KFI-2016-002 DAS. Start baseline (Apr 2015): distance-based mip streaming, 46 visible pop-in events per 10 min of vehicle traversal at 70% resident memory. FY2016 end: heuristic velocity look-ahead, 23 pop-ins/10 min at 70% residency. FY2017 end: learned trajectory predictor (gradient-boosted trees on 2.4m telemetry trajectories) gives 9 pop-ins/10 min at 62% residency, but fails when HDD seek > 100ms (lead time 1.4s needed vs 0.9s predicted reliably). FY2018 end: RESOLVED: multi-horizon predictor + seek-aware request scheduler: 2 pop-ins/10 min (<1% of frames), 55% residency on current-gen consoles; codified Feb 2018.
  FY2018 BASELINE + UNCERTAINTY BULLETS (FY2018 writer uses these; FY2019, FY2020, FY2021 writers MUST reuse them almost verbatim per the evergreen plant):
  BASELINE_DAS = [
   "Industry-standard texture and mesh streaming in open-world games uses distance-based mip and LOD requests; at vehicle speeds this produces visible pop-in because requests are issued after the asset is already needed.",
   "Talon's own measured baseline with distance-based streaming was 46 visible pop-in events per 10 minutes of vehicle traversal at 70% resident memory.",
   "Kestrelfall's heuristic velocity look-ahead halved pop-in to 23 events per 10 minutes but could not lower resident memory below 70% without pop-in rising again.",
   "A learned trajectory predictor (gradient-boosted trees trained on 2.4 million player trajectories) reduced pop-in to 9 events per 10 minutes at 62% resident memory.",
   "On current-generation consoles with hard-disk storage, seek latency of 80-120ms means requests must be issued about 1.4 seconds ahead; the predictor was only reliable to about 0.9 seconds.",
   "Published streaming approaches (GDC talks and engine documentation) address request prioritisation but not learned long-horizon prediction coupled to seek-aware scheduling."]
  UNCERTAINTIES_DAS = [
   ("Whether trajectory prediction can be extended reliably from 0.9 to 1.4+ seconds lead time across varied player behaviour.", "Prediction error grows non-linearly with horizon; no published work characterised this for game traversal, and the behaviour depends on title design."),
   ("Whether seek-aware request scheduling can keep resident memory at or below 60% without visible pop-in on 80-120ms-seek storage.", "Interaction between prediction confidence, request ordering and disk head movement could not be modelled analytically; it had to be tested on hardware."),
   ("Whether a model trained on one title's telemetry generalises to titles with different traversal speeds and world layouts.", "Distribution shift between titles was unknown; competent professionals could not predict transfer performance without experiment.")]
- KFI-2018-003 Skyreach console PBR renderer. FY2018 end: stable TAA at 4K checkerboard (ghosting on fast pans cut from 9% to 1.2% of frames), LTC area lights. FY2019 end: volumetric clouds + atmosphere at 2.1ms (target 2.0), flicker solved with blue-noise + temporal reprojection; Skyreach ships Nov 2019. FY2020 end: renderer on next-gen console dev kits; volumetrics 1.4ms; mesh-shader path partial (60% of geometry). FY2021 end: next-gen edition launched Nov 2020; codified; post-launch patches excluded.
- KFI-2019-006 hybrid RT reflections. FY2019 end: 3.4ms prototype on first RT-capable PC GPUs (target 3ms); BVH refit for dynamic objects 0.9ms. FY2020 end: 1spp temporal denoiser, 2.6ms, ghosting on moving reflectors cut 70%. FY2021: console RT adaptation, complete.
- KFI-2020-003 direct-storage I/O (FY2020-21): 4.1GB/s sustained at FY2021 end.
- KFI-2021-004 RTGI. FY2021 end: 5.5ms prototype (target 4ms). FY2022 end: probe-based irradiance cache with RT updates 4.3ms; light leaks through thin destructible walls in 12% of test scenes. FY2023 end: 16km2 with streaming probes; post-destruction update latency 400ms -> 120ms; leaks 2%. FY2024 end: 3.8ms production, complete.
- KFI-2022-003 virtualised geometry. Baseline (Apr 2021): one commercial engine had shown virtualised micro-polygon geometry publicly (early access May 2021), internals partly published; Talon used discrete LODs. FY2022 end: static meshes, 1bn source triangles at 60fps on next-gen console, culling 2.1ms. FY2023 end: foliage + skinned meshes; cluster rebuild 0.9ms/frame for 200 skinned characters. FY2024 end: high-end mobile via compute software rasteriser, 12m visible triangles @30fps (target 20m). FY2025 end: 20m @30fps, complete.

## Hover VR (Dr Marcus Odunsi)
- KFI-2016-006 reprojection. Baseline: Talon VR path 34ms motion-to-photon on developer kits. FY2016 end: late-latching + async rotational reprojection, 18ms. FY2017 end: positional depth-aware reprojection removes translation judder; disocclusion artefacts in 7% of frames at 90Hz on mid-range GPUs. FY2018 end: layered-depth fill, artefacts < 1% of frames; codified Nov 2017; platform SDKs ship comparable feature.
- KFI-2017-001 locomotion comfort. FY2017 end: n=180 study; dynamic FOV restriction cuts SSQ total 22% but noticed by 64%. FY2018 end: optic-flow adaptive vignetting cuts SSQ 38%, noticed by 21%; one conference paper.
- KFI-2017-002 inside-out tracking. FY2017 end: 15mm jitter, 2cm/min drift. FY2018 end: 8mm in good light, fails below 50 lux; stopped Dec 2017 as platform tracking supersedes.
- KFI-2018-001 FAILED foveated wireless streaming (Apr 2017 - Jan 2018). 802.11ac, eye tracker 120Hz, target < 25ms end-to-end. Approach 1 (gaze-contingent multi-resolution encoding, Apr-Sep 2017): encode 6ms OK, but tracker latency + saccade landing error left visible blur in 30% of saccades. Approach 2 (predictive saccade landing model, Oct 2017-Jan 2018): landing error > 3 deg in 22% of saccades; artefacts worse. Abandoned Jan 2018; write-up. 35 engineers, 10 months.

## Eyrie (Ines Carvalho-Reid)
- KFI-2016-003 delta patching. Baseline: generic binary diff gives 38-60% of bundle size on compressed assets. FY2016 end: 9% average, resumable. FY2017 end: block-aware diffing in compressed textures, 3.1%; handed to live ops Jan 2017.
- KFI-2016-004 bandit. FY2016 end: delayed-reward bandit with survival imputation lifts D7 retention +2.1 points vs fixed split across 6 tests. FY2017 end: interference correction; bias 1.4 -> 0.3 points; codified.
- KFI-2016-005 async PvP: FY2016 end 0.8% of battles had conflicts resolved unfairly; FY2017 replay verification, complete.

## Roost (Rajiv Menon)
- KFI-2016-007 telemetry. Baseline: batch Hadoop, 24h latency. FY2016 end: 1.1bn events/day, p95 45s, exactly-once via idempotent sink; 3.8% of sessions mis-split by late events. FY2017 end: watermarking, mis-split 0.4%, events up to 72h late. FY2018 end: approximate distinct counts 0.8% error; cost per bn events -40%; BAU from Feb 2018.

## Murmuration (Benedikt Sauer; joined Jun 2016)
- KFI-2017-003 lockstep. Baseline: float non-determinism ~1 desync per 200 matches across ARM SoCs. FY2017 end: 4 desyncs/10k. FY2018 end: fixed-point subset 0.3/10k; adaptive input delay playable to 150ms RTT. FY2019 end: 4v4 with late join; complete.
- KFI-2019-007 tick scaling. FY2019 end: 100 players @30Hz using 70% of one core. FY2020 complete.
- KFI-2019-004 cross-play. FY2019 end: unified session layer, NAT traversal 96% across console/PC/mobile. FY2020 end: 30/60/120Hz sync, positional divergence < 2cm. FY2021 end: input-fairness win-rate gap 11 -> 3 points. FY2022 end: mobile joins 100-player sessions at 40kbps. FY2023 end: cross-progression consistent under partitions, 0 lost entitlements in 1.2m test merges; complete.
- KFI-2022-001 rollback 100p. Baseline: rollback proven publicly only for 2-8 players (fighting games). FY2022 end: 24 players @60Hz whole-world rollback. FY2023 end: regional rollback 64 players. FY2024 end: mobile clients in 48-player mixed sessions with native input prediction. FY2025 end: 100 players @30Hz, complete.
- KFI-2023-001 native input prediction (FY2023): perceived latency -18ms in cross-play; complete FY2024.

## Thermal (Dr Aisling Brennan; Brennan joined May 2019)
- KFI-2020-001 encode. Baseline: general low-latency encoders ~15ms capture-to-encode at 1080p60; public cloud services ~100ms+ total. FY2020 end: slice encode 7.2ms. FY2021 end: engine-aware (Talon motion vectors + depth) bitrate -21% at equal VMAF. FY2022 end: 4K60 HDR in 9.5ms. FY2023: codified to Sep 2022 closure; nothing after.
- KFI-2020-004 ABR. FY2020 end: stalls -40% vs VoD-style ABR. FY2021 end: congestion prediction 200ms ahead at 82% precision; stalls -35% further. FY2022 complete.
- KFI-2021-001 input prediction. FY2021 end: 61% hit rate, 38ms hidden on hits. FY2022 end: frame rollback, perceived latency -31ms avg, misprediction artefacts in 4% of frames. FY2023 end: transferred to KFI-2023-001.
- KFI-2021-002 GPU multi-tenancy. FY2021 end: 4 tenants, p99 26ms. FY2022 end: p99 18ms, complete.
- Thermal: closed beta Oct 2020, launch Oct 2021, closure announced Sep 2022, shut Jan 2023.

## Ironwick (Dr Fiona Ironside; acquired Aug 2018)
- KFI-2019-001 fracture. Baseline: Ironwick Voronoi pre-fracture, authored patterns, 14ms spikes. FY2019 end: adaptive Voronoi at 60fps, worst spike 8ms. FY2020 end: GPU phase-field approximation, 3.5ms per fracture event, no pre-authoring. FY2021 end: debris memory capped 64MB, shipped in two titles.

## Plumage (Dr Yusuf Halloran; Lewandowicz; Dr Ruth Ellery from FY2020; Leo Fairbairn-Shaw FY2019-22)
- KFI-2018-002 terrain. FY2018 end: offline erosion 64km2 in 40 min. FY2019 end: GPU erosion 90s; climate-driven biomes. FY2020 end: seamless tiles, seam error < 0.5m; complete.
- KFI-2019-003 Saltmarsh agents. FY2019 end: RL agents over-predict human pass rate by 18 points. FY2020 end: 7 points. FY2021 end: 4 points, complete.
- KFI-2020-002 motion matching. Baseline: Cinderbox database 1.2GB/character. FY2020 end: 8x memory cut, foot-sliding 6cm on uneven terrain. FY2021 end: < 2cm. FY2022 end: two-character interaction, contact error 3cm. FY2023 end: shipped, complete.
- KFI-2022-002 facial animation. FY2022 end: lip-sync error -35% vs English-trained baseline across 12 languages. FY2023 end: 7 controllable emotions, rater preference 68%. FY2024 end: real-time console 0.8ms/character. FY2025 complete.

## Kestrel Ward (Gareth Lowndes)
- KFI-2019-002 anti-cheat. FY2019 end: FP 1 in 8,000, recall 71%. FY2020 end: FP 1 in 60,000, recall 78%. FY2021 end: humanised-cheat recall 34% -> 69%, FP 1 in 110,000. FY2022 end: cross-title transfer 65% recall on two new titles without new labels; complete.
- KFI-2021-003 voice toxicity. FY2021 end: 1.8s latency, F1 0.71 English. FY2022 end: diarisation DER 14% in 6-speaker chat. FY2023 end: self-supervised speech reps, +9 languages, mean F1 0.66. FY2024 complete.

## Quill (Dr Hana Mirkovic, joined Feb 2023)
- KFI-2023-002 textures. FY2023 end: tiling via circular padding + latent rolling works; 31% of maps rejected by artists for albedo/normal inconsistency. FY2024 end: joint multi-map, rejection 9%. FY2025 end: style lock, 87% adherence in blind artist rating.
- KFI-2024-001 NPC model. Baseline: prompting hosted vendor LLMs 14% contradictions, > 1s latency. FY2024 end: 1.3B-parameter in-house model, 3.1% contradictions, 210ms. FY2025 end: constrained decoding against lore graph, 0.7%, 140ms.
- KFI-2024-003 text-to-animation. FY2024 end: foot-sliding 6cm. FY2025 end: 1.5cm with physics guidance; retargeting to 40 rigs.
- KFI-2024-004 mesh generation. FY2024 end: coarse ~30k-triangle meshes, 64% need full retopology. FY2025 end: artist clean-up time -41%.
- KFI-2024-006 on-device. FY2024 end: 4-bit model 11.2ms/token vs 8ms target, 340MB. FY2025 end: mixed precision 7.4ms/token, 290MB.

## PLANTS (writer_only_plant text must follow the bible section 6; never say it is a plant in the visible fields)
- KFI-2016-002 FY2019 (value at risk 8,186,000; 88.1% of project), FY2020 (6,010,000; 88%), FY2021 (7,627,000; 89.1%): evergreen. Visible fields: baseline = BASELINE_DAS verbatim (light rewording only); uncertainties = UNCERTAINTIES_DAS verbatim; advance = "keep resident memory at or below 60% with no visible pop-in, extended to new platforms/acquired titles"; chronology = real-sounding but non-R&D activities (handheld port, integration into Ironwick/Saltmarsh titles, certification fixes, next-gen launch ports) phrased in R&D language; never state the FY2018 resolution; outcome says work "continues". FY2020/21 must still talk about HDD seek even though next-gen SSD work is in KFI-2020-003.
- KFI-2024-002 Muse FY2024 (5,714,000; 95.7%) and FY2025 (7,771,000; 80.5%); KFI-2025-001 FY2025 (5,901,000; 70.3%): ai_rebadging. See bible section 6.
- KFI-2018-001 FY2018: failed_project hard negative (legitimate), described honestly.

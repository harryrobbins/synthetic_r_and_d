CONTEXT = """FY2018 (April 2017 to March 2018) was a turning point for Kestrelfall Interactive plc, the Guildford-based, London-listed games publisher. Hover: Night Glide launched in October 2017 and sold below plan, because the installed base of VR headsets grew much more slowly than the industry had forecast. Profit fell after an impairment of VR assets. Within Hover research, the attempt at untethered foveated wireless streaming failed and was abandoned in January 2018, while the reprojection, locomotion-comfort and tracking workstreams concluded. Founder-CEO Malcolm Ashdown announced a pivot to premium console and PC with Skyreach, an open-world title developed at the Leamington Spa studio. Talon gained a physically based console renderer, and Dr Yusuf Halloran joined to found the Plumage procedural-content programme. Talon's dynamic asset streaming reached its target and was codified in February 2018. The board approved an acquisition strategy for the following year. Headcount was about 4,450, with some 1,850 engineers and technical staff apportioned to R&D. Varden R&D Solutions LLP (engagement partner Damon Kettering) prepared the claim with Head of Tax Fenella Marsh. Staff costs still use the CCM-agreed quarterly timesheet sample. Varden merged small engineering epics into parent projects, so the claim lists 344 projects. The RDEC rate rose from 11% to 12% for expenditure from 1 January 2018."""

ADVISER_STYLE = """Varden R&D Solutions house style: expansive, confident and polished, with a marketing sheen ('pioneering', 'industry-leading', 'world-class engineering team'). Long flowing paragraphs, every project framed as pushing the frontier of real-time interactive technology; the console pivot is presented as Talon 'stepping up to the highest tier of rendering'. Even concluded or failed work is described with assurance as having generated valuable knowledge. The underlying technical facts in this brief are genuine and specific; Varden wraps them in assured prose rather than hedged, methodology-led language. Continuing projects open by recalling last year's achievement. Use UK English and the first person plural."""

OVERVIEWS = {
"KFI-2018-003": "The largest project of FY2018 and the start of Talon's console-class physically based renderer for Skyreach, Kestrelfall's first premium open-world title, developed at Leamington Spa under Dr Callum Strachan. Talon's console path was a mobile-first forward renderer, well behind the physically based rendering of competitor console titles. The project targeted the mid-generation enhanced consoles, which render 4K output by checkerboard reconstruction. The central problems were temporal anti-aliasing (TAA) that stays stable and ghost-free under the fast camera pans of vehicle traversal and checkerboard reconstruction, together with physically based area lights. By March 2018 the team had cut ghosting on fast pans from 9% to 1.2% of frames and implemented area lights based on linearly transformed cosines within the frame budget. Volumetric clouds and atmosphere are the FY2019 continuation. Ranked first by value, with about 60 rendering engineers across Guildford and Leamington Spa.",
"KFI-2018-001": "A Hover VR project that attempted to stream PC-rendered VR frames wirelessly to an untethered headset, using eye tracking to concentrate image quality where the user is looking (foveation) and so fit the bitrate of an 802.11ac link. The target was under 25ms end-to-end latency with no perceptible foveation artefacts. Two approaches were tried between April 2017 and January 2018. The first was gaze-contingent multi-resolution encoding: encoding took only 6ms, but the eye tracker's latency plus saccade landing error left visible blur in 30% of saccades. The second was a predictive model of where saccades would land, which erred by more than 3 degrees in 22% of saccades and made artefacts worse. The project was abandoned in January 2018 and the findings written up. About 35 engineers worked on it for 10 months. Ranked second by value.",
"KFI-2016-002": "The third and final year of Talon's dynamic asset streaming (DAS). In FY2017 the learned trajectory predictor achieved 9 pop-in events per 10 minutes at 62% resident memory, but on hard-disk consoles requests must be issued about 1.4 seconds ahead, and the predictor was reliable only to about 0.9 seconds. In FY2018 the team developed a multi-horizon predictor that outputs probabilities of needing each world cell at several look-ahead times. They coupled it to a seek-aware request scheduler that orders disk reads by predicted need and head position. By February 2018 pop-in fell to 2 events per 10 minutes (under 1% of frames) at 55% resident memory on current-generation consoles, beating both targets. DAS was codified into Talon in February 2018. Ranked third by value.",
"KFI-2017-003": "The second year of Murmuration's deterministic lockstep for real-time mobile PvP, led by Benedikt Sauer. FY2017 reduced desyncs from about 1 per 200 matches to 4 per 10,000, with 88% of the remainder originating in physics. In FY2018 the team designed a fixed-point physics subset covering the collision and movement features the PvP modes use, which makes physics bit-identical across ARM SoCs. They also developed adaptive input delay, which adjusts the lockstep input buffer to measured round-trip time and jitter so that play stays responsive on mobile networks. By March 2018 desyncs were 0.3 per 10,000 matches and play remained acceptable at round trips up to 150ms. Extending lockstep to 4v4 with late join is the FY2019 continuation. Ranked fourth by value.",
"KFI-2018-002": "The founding workstream of the Plumage procedural-content programme, led by Dr Yusuf Halloran, who joined in April 2017. Skyreach needed open worlds of 64 square kilometres or more. Hand-building terrain at that scale was too costly, while noise-based procedural terrain looks implausible because it ignores how water erodes landscapes, and published erosion simulations were slow and ignored designer intent. This year the team built hydraulic and thermal erosion simulation that respects designer-placed constraints such as roads, settlements and mission areas, keeping those features intact while the surrounding terrain erodes. By March 2018 the system produced erosion-plausible 64km² terrain offline in 40 minutes while honouring designer constraints. Moving erosion to the GPU for interactive iteration and adding climate-driven biomes are the FY2019 goals. Ranked fifth by value.",
"KFI-2017-012": "The second and final year of Talon's Vulkan mobile backend. In FY2017 the multithreaded backend cut render-thread CPU time by 22% versus OpenGL ES but caused GPU hangs on 14 of the 300 device models in Kestrelfall's support matrix, traced to pipeline-cache reuse and two barrier patterns. In FY2018 the team built a per-driver validation of pipeline-cache data with automatic invalidation, and a barrier strategy derived from automated stress testing that probes driver behaviour on each GPU family. They also restructured command recording to suit big.LITTLE CPU scheduling. By March 2018 the backend ran correctly on all 300 device models, with a 35% render-thread CPU saving. The workstream is complete; rollout to titles is routine. Ranked sixth by value.",
"KFI-2017-001": "The second and final year of Hover's locomotion-comfort research under Dr Marcus Odunsi. FY2017's study of 180 participants showed that dynamic field-of-view restriction cut Simulator Sickness Questionnaire (SSQ) scores by 22%, but 64% of participants noticed it, and that peripheral optic-flow magnitude predicted discomfort better than speed. In FY2018 the team developed adaptive vignetting that measures optic flow in the rendered image in real time and narrows the field of view only where and when peripheral flow is high. A second controlled study found a 38% reduction in total SSQ scores, with only 21% of participants noticing the effect, meeting both targets. The work was published in a conference paper and codified in Talon. Ranked seventh by value.",
"KFI-2016-006": "The third and final year of Hover's reprojection work. FY2017's depth-aware positional reprojection eliminated translation judder, but disocclusion artefacts, holes where previously hidden surfaces become visible, appeared in 7% of frames at 90Hz on mid-range GPUs. In FY2018 the team developed a layered-depth approach: the renderer retains a second depth and colour layer of surfaces just behind the front layer, and reprojection fills disocclusions from it within the 2ms budget. By November 2017 artefacts appeared in fewer than 1% of frames, and the method was codified. Consumer VR platform SDKs had begun shipping comparable reprojection features, so the workstream concluded. Ranked eighth by value.",
"KFI-2017-002": "The second and final year of Hover's inside-out 6DoF tracking for phone-based headsets. FY2017's visual-inertial prototype reached 15mm jitter and 2cm per minute of drift, and failed in dim rooms. In FY2018 the team improved feature detection under motion blur, added loop-closure relocalisation to bound drift and investigated exposure control for low light. By December 2017 jitter was 8mm in good light, but tracking failed below about 50 lux, typical of evening living rooms, and the 5mm target was not met. Meanwhile platform vendors announced their own phone tracking and AR frameworks during 2017. Kestrelfall stopped the work in December 2017 and codified what it had learned. Ranked ninth by value.",
"KFI-2016-007": "The third and final year of the Roost telemetry platform under Rajiv Menon. By the end of FY2017 per-device watermarking had brought mis-split sessions to 0.4% and correctly merged events up to 72 hours late. Cohort queries that count distinct players across large segments remained expensive and slow at 1.4bn+ events a day. In FY2018 the team developed cost-bounded approximate distinct counting with mergeable sketches maintained in the stream, with error bounds tuned to analysts' tolerance. By February 2018 distinct counts were within 0.8% error, and processing cost per billion events fell by 40%. The pipeline was codified and has been run as business as usual since February 2018; later analytics work is excluded. Ranked tenth by value.",
"KFI-2016-001": "The third and final year of Talon's mobile tile-based deferred renderer. By the end of FY2017 a packed 64-bit G-buffer allowed 180 dynamic lights at 30fps on all three mobile GPU families. Building per-tile light lists every frame still consumed about 35% of the remaining bandwidth. In FY2018 the team developed temporal reuse of per-tile light lists: lists are updated incrementally from the previous frame when lights and camera move little, with validity checks that fall back to full rebuilds. Bandwidth fell a further 30% with no visible error, and the renderer was codified in December 2017 and handed to production titles. Later integration and maintenance are excluded. Ranked eleventh by value; not in the detailed AIF.",
"KFI-2018-005": "A new Plumage workstream on motion-capture cleanup. Skyreach required thousands of mocap clips, and optical marker occlusion and swaps meant animators spent many hours cleaning each session by hand. The team trained neural network models on Kestrelfall's archive of raw and hand-cleaned mocap pairs to reconstruct occluded markers and correct swaps automatically. The main difficulty was handling long occlusions during close character interactions, where models produced implausible limb trajectories. By March 2018 the models handled short occlusions reliably. Long occlusions remained open and move into FY2019, with the goal of cutting manual cleanup hours substantially. The work involves the Leamington Spa mocap stage and a small ML team. Ranked twelfth by value.",
"KFI-2017-006": "The second year of Roost's deep-learning lifetime-value prediction. FY2017's LSTM sequence models improved accuracy for typical players over gradient-boosted baselines, but heavy-tailed spending, where a small fraction of players produces most revenue, destabilised training and left predictions poorly calibrated for the highest spenders. In FY2018 the team reformulated training with quantile outputs and a loss robust to heavy tails, giving calibrated prediction intervals rather than single estimates. Calibration of the top-spend quantiles improved markedly on held-out cohorts. Transferring the models to new titles with little data is the FY2019 continuation. Three Roost data scientists carried out the work. Ranked thirteenth by value.",
"KFI-2018-007": "A one-year project building a real-time face-segmentation feature for an AR selfie mini-game in Rookery Kingdoms. Players place costume elements on their faces through the phone's front camera. Published convolutional neural network (CNN) segmentation models were far too heavy for mid-range phones that also have to render the game. The team designed a compact CNN, trained it on a licensed dataset augmented for varied lighting and skin tones, and optimised inference for mobile GPUs. The difficulty was reaching acceptable mask quality at 30fps within a few milliseconds per frame. The model ran in real time on target devices, with mask quality acceptable to players in tests. Ranked fourteenth by value.",
"KFI-2018-004": "A one-year project to simulate the in-game economies of Kestrelfall's live titles before changes go live. Changes to rewards and prices had previously caused inflation of in-game currency that took months to correct. The team built an agent-based simulation of player populations, driven by behaviour models fitted to Roost telemetry, to forecast currency supply, sinks and prices under proposed changes. The main uncertainty was whether simulated agents reproduce real aggregate behaviour closely enough to be predictive. Back-tests against three historical changes reproduced the direction and approximate size of inflation. The tool was handed to live-ops designers. Ranked fifteenth by value.",
"KFI-2018-011": "A new Talon workstream on audio occlusion for Skyreach's open world. Commercial audio middleware relied on hand-placed portals and occlusion volumes, which was infeasible across a 64km² procedurally generated world. The team developed geometric occlusion and diffraction estimation by casting a sparse set of rays against the physics representation of the world, within a 0.5ms CPU budget per frame. Sparse rays produced unstable, flickering occlusion values as listeners moved. By March 2018 occlusion matched reference results in static tests, and stabilising the values with temporal accumulation is the FY2019 continuation. Two Talon audio engineers did the work. Ranked sixteenth by value.",
"KFI-2018-008": "A one-year project on replay streams for a spectator mode in Kestrelfall's PvP titles. Full state recordings of matches were too large to stream to spectators over mobile networks or store at scale. The team developed a compact replay format that records inputs and sparse state keyframes, using the deterministic simulation work from Murmuration to reconstruct matches on the spectator's device. The uncertainty was keeping reconstruction exact while seeking through a replay, given residual non-determinism. Replay size fell by more than an order of magnitude compared with state recordings, and seeking stayed exact in all testing. Ranked seventeenth by value.",
"KFI-2018-013": "A one-year project building load-testing bot swarms. Synthetic load tests with scripted bots did not reproduce the behaviour that stressed servers during real live events, such as bursts of social actions and correlated reconnections, so servers failed at loads the tests had passed. The team built bots driven by behaviour models learned from Roost telemetry and scaled them to simulate one million concurrent users. The uncertainty was reproducing realistic aggregate load patterns from individual bot models. The swarm reproduced two historical incidents in testing and became part of pre-event checks. Running the swarm afterwards is routine. Ranked eighteenth by value.",
"KFI-2018-006": "A one-year Roost project ahead of the General Data Protection Regulation (GDPR), which took effect in May 2018. Telemetry had to be pseudonymised at ingestion, but analyses such as retention cohorts and lifetime value depend on linking a player's events over time and across devices. The team designed keyed pseudonymisation at the point of ingestion, with key rotation and a scheme that preserves the joins needed for cohort analyses while preventing re-identification from the analytics store. The uncertainty was maintaining analytical validity and exactly-once guarantees under rotation. The scheme was in place before May 2018, and legal compliance work itself is excluded. Ranked nineteenth by value.",
"KFI-2018-010": "A small Hover project on VR controller haptics. Haptic feedback in VR titles typically used hand-authored vibration patterns that felt generic. The team investigated synthesising haptic waveforms from physics contact data, such as impact impulse, surface material and sliding velocity, so that touching and striking objects would feel distinct without authoring. User tests compared synthesised and authored patterns for realism and discrimination between materials. The results were promising for impacts but weaker for sliding contact. The work stopped when the Hover programme wound down, and the findings were written up for possible later use. Two engineers worked on it part-time. Ranked twentieth by value.",
}

ERA = "FY2018 (Apr 2017 - Mar 2018). Use: mid-generation enhanced consoles with checkerboard 4K, current-generation consoles with hard disks, physically based rendering, temporal anti-aliasing, linearly transformed cosine area lights (published 2016), Vulkan on Android, consumer PC VR headsets, phone-based VR, 802.11ac wireless, eye tracking, platform AR frameworks (announced 2017), CNNs on mobile, stream processing, LSTMs. Avoid: hardware ray tracing, SSD consoles, battle royale, transformers, LLMs, cloud gaming, cross-play, Kubernetes, any real company or product names."

BASELINE_DAS = [
 "Industry-standard texture and mesh streaming in open-world games uses distance-based mip and LOD requests; at vehicle speeds this produces visible pop-in because requests are issued after the asset is already needed.",
 "Talon's own measured baseline with distance-based streaming was 46 visible pop-in events per 10 minutes of vehicle traversal at 70% resident memory.",
 "Kestrelfall's heuristic velocity look-ahead halved pop-in to 23 events per 10 minutes but could not lower resident memory below 70% without pop-in rising again.",
 "A learned trajectory predictor (gradient-boosted trees trained on 2.4 million player trajectories) reduced pop-in to 9 events per 10 minutes at 62% resident memory.",
 "On current-generation consoles with hard-disk storage, seek latency of 80-120ms means requests must be issued about 1.4 seconds ahead; the predictor was only reliable to about 0.9 seconds.",
 "Published streaming approaches (conference talks and engine documentation) address request prioritisation but not learned long-horizon prediction coupled to seek-aware scheduling."]
UNCERTAINTIES_DAS = [
 ("Whether trajectory prediction can be extended reliably from 0.9 to 1.4+ seconds lead time across varied player behaviour.", "Prediction error grows non-linearly with horizon; no published work characterised this for game traversal, and the behaviour depends on title design."),
 ("Whether seek-aware request scheduling can keep resident memory at or below 60% without visible pop-in on 80-120ms-seek storage.", "Interaction between prediction confidence, request ordering and disk head movement could not be modelled analytically; it had to be tested on hardware."),
 ("Whether a model trained on one title's telemetry generalises to titles with different traversal speeds and world layouts.", "Distribution shift between titles was unknown; competent professionals could not predict transfer performance without experiment.")]

AIF = {
"KFI-2018-003": dict(
 field="Computer science: real-time computer graphics - temporally stable physically based rendering with checkerboard reconstruction for console open worlds",
 dates="Started April 2017; FY2018 is year 1 of a planned four-year workstream (continues to FY2021).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead, PhD Real-time Rendering (competent professional)",
         "Dr Elspeth Corrigan, Chief Technology Officer, PhD Computer Graphics (competent professional)"],
 baseline=[
  "Talon's console path was derived from its mobile-first forward renderer, with baked lighting and simple punctual lights; it lacked physically based materials and area lights.",
  "Mid-generation enhanced consoles produced 4K output by checkerboard rendering, which reconstructs missing pixels from the previous frame; published talks (2016-2017) showed results for slow-moving cameras.",
  "Temporal anti-aliasing (TAA) in published and commercial renderers produced ghosting and blur under fast camera motion; Talon's first TAA prototype ghosted on 9% of frames during fast vehicle pans.",
  "Combining checkerboard reconstruction with TAA compounds history-rejection errors, because both depend on reprojecting the previous frame.",
  "Linearly transformed cosines (LTC, published 2016) gave real-time polygonal area lights on PC, but their cost and precision on console GPUs within an open-world frame budget had not been reported.",
  "Skyreach's frame budget was 33ms at 30fps, with 6ms available for anti-aliasing, reconstruction and lighting combined."],
 advance=[
  "A physically based console renderer for open worlds with TAA and checkerboard reconstruction that stays stable under fast camera motion.",
  "Target: ghosting on fewer than 2% of frames during fast vehicle pans, with no visible checkerboard artefacts at 4K output.",
  "Target: physically based area lights (LTC) for at least 32 visible lights within 1.5ms on console.",
  "A combined reconstruction and anti-aliasing method beyond published results, which addressed slow cameras only."],
 uncertainties=[
  ("Whether history rejection can distinguish genuinely new content from reprojection error when checkerboard reconstruction and TAA share the same history.", "The interaction of two temporal methods with fast motion had not been published; outcomes could only be found by building and measuring."),
  ("Whether motion vectors for vehicles, foliage and particles are accurate enough for stable reprojection.", "Several effect types in Talon had no motion vectors; the error contributed by each was unknown."),
  ("Whether LTC area lights fit the console budget at open-world light counts.", "Console GPU performance with LTC lookup tables at scale was not documented."),
  ("Whether reduced-precision storage of history buffers on console introduces visible drift.", "Precision effects accumulate over frames and could only be measured.")],
 chronology=[
  ("April 2017", "Built fast-pan test sequences and an automated ghosting metric", "Metric agreed with observer judgement on 93% of frames; baseline ghosting 9%"),
  ("June 2017", "Added motion vectors for vehicles, foliage and particles", "Ghosting reduced to 5.1%"),
  ("August 2017", "Combined history validation for checkerboard and TAA using depth and colour bounds", "Ghosting 2.8%; checkerboard crawl visible on thin geometry"),
  ("October 2017", "Variance-based colour clipping with thin-geometry protection", "Ghosting 1.9%; crawl removed in blind review"),
  ("December 2017", "LTC area lights on console", "32 lights at 1.7ms; 48 lights over budget"),
  ("February 2018", "Precision tuning and light clustering", "32 lights at 1.3ms; ghosting 1.2%"),
  ("March 2018", "Design study for volumetric clouds and atmosphere", "Ray-marched volumes identified as next challenge for temporal stability")],
 outcome=[
  "Resolved: ghosting on fast pans reduced from 9% to 1.2% of frames; stable checkerboard 4K output; LTC area lights at 1.3ms for 32 lights.",
  "Open for FY2019: volumetric clouds and atmospheric scattering within a 2ms budget without temporal flicker.",
  "Skyreach level art, lighting setup by artists and content production are excluded.",
  "Techniques recorded in Talon design documents."],
 era_notes=ERA),
"KFI-2018-001": dict(
 field="Computer science: real-time video coding and visual perception - gaze-contingent foveated streaming for untethered virtual reality",
 dates="April 2017 to January 2018 (abandoned January 2018).",
 people=["Dr Marcus Odunsi, Head of VR Research, PhD Visual Perception and Psychophysics (competent professional)",
         "Dr Callum Strachan, Principal Rendering Engineer (competent professional)"],
 baseline=[
  "Consumer PC VR headsets were tethered by cable; untethered phone-based headsets lacked the GPU power for Hover's content.",
  "Streaming full-resolution stereo frames at 90Hz needs far more bitrate than an 802.11ac link sustains reliably in a home (measured 250-400Mbps usable, with fluctuations).",
  "Foveated rendering, which reduces quality away from the gaze point, was demonstrated in research with high-speed eye trackers, but not for streamed video with a 25ms end-to-end latency budget.",
  "Eye trackers available for integration ran at 120Hz with about 8ms latency; saccades (rapid eye movements) move gaze up to 500 degrees per second.",
  "Kestrelfall's FY2017 reprojection work achieved 18ms motion-to-photon on tethered headsets; any wireless pipeline adds encode, transmit and decode latency.",
  "Published saccade-landing prediction research reported promising average errors in laboratory conditions, not under VR use."],
 advance=[
  "Untethered VR streamed from a PC over 802.11ac with end-to-end latency under 25ms.",
  "Gaze-contingent foveated encoding that keeps bitrate under 150Mbps with no perceptible foveation artefacts in normal viewing.",
  "Perceptual validation that users cannot detect foveation during saccades.",
  "This would have exceeded anything publicly demonstrated for consumer hardware in 2017."],
 uncertainties=[
  ("Whether eye-tracker latency plus encode and transmit latency is short enough for the high-quality region to be in place when the eye lands after a saccade.", "Saccadic suppression windows and their interaction with streaming latency had not been measured for this pipeline; the outcome could not be deduced."),
  ("Whether saccade landing positions can be predicted early enough and accurately enough to pre-position the high-quality region.", "Published prediction accuracy came from laboratory conditions and could not be assumed to hold in VR use."),
  ("Whether multi-resolution encoding at 90Hz fits within a 6ms encode budget on available hardware.", "Encoder behaviour with per-frame region changes was unknown."),
  ("Whether Wi-Fi throughput fluctuations can be absorbed without visible quality drops.", "Home wireless conditions vary and had to be tested.")],
 chronology=[
  ("April 2017", "Built wireless streaming testbed with 120Hz eye tracker and latency instrumentation", "Baseline end-to-end 31ms without foveation"),
  ("June 2017", "Approach 1: gaze-contingent multi-resolution encoding", "Encode time 6ms; bitrate 140Mbps; end-to-end 24ms"),
  ("August-September 2017", "Perceptual study (n=30) of approach 1", "Visible blur after 30% of saccades, as the high-quality region arrived late; approach 1 fails the artefact target"),
  ("October 2017", "Approach 2: predictive saccade-landing model from early saccade velocity", "Landing error above 3 degrees in 22% of saccades"),
  ("December 2017", "Perceptual study (n=24) of approach 2", "Artefacts worse than approach 1 because mispredictions placed the low-quality region where the eye landed"),
  ("January 2018", "Review of remaining options (wider foveal region, faster trackers)", "Wider region exceeded bitrate budget; faster trackers not available; project abandoned and findings written up")],
 outcome=[
  "Not achieved: neither approach met the artefact target within the latency budget; the project was abandoned in January 2018.",
  "Knowledge gained: measured limits of saccade-landing prediction and of tracker latency for streamed foveation, recorded in an internal technical report.",
  "No production or commercial work followed; costs are limited to the experimental programme of about 35 engineers over 10 months and prototype hardware.",
  "Encoding and latency-measurement tooling was reused in later research."],
 era_notes=ERA,
 hard_negative="Legitimate failed project (DSIT Guidelines paras 10 and 38: work that attempts an advance qualifies even if it fails). Describe it honestly and plainly: two hypotheses, both failed against measured targets, project abandoned in January 2018 with a written report. Do not dress up the failure as success or claim a partial advance that did not happen; the knowledge gained is the measured limits. Mention that no product shipped. Keep costs proportionate (about 35 engineers for 10 months). The text may note the wider VR downturn as context, but the decision to stop was technical."),
"KFI-2016-002": dict(
 field="Computer science: storage and I/O systems - multi-horizon trajectory prediction and seek-aware scheduling for open-world asset streaming",
 dates="Started June 2015; FY2018 is year 3; uncertainty resolved and work codified February 2018.",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)",
         "Dr Elspeth Corrigan, Chief Technology Officer (competent professional)"],
 baseline=BASELINE_DAS,
 advance=[
  "Keep resident memory at or below 60% of a full asset load with no visible pop-in (fewer than 3 events per 10 minutes) on hard-disk consoles.",
  "Reliable prediction of required world cells at lead times of 1.4 seconds or more.",
  "A request scheduler that combines prediction confidence with disk seek cost.",
  "A predictive streaming method beyond the reactive state of practice described in public talks."],
 uncertainties=UNCERTAINTIES_DAS,
 chronology=[
  ("April 2017", "Multi-horizon predictor outputting cell-need probabilities at 0.5, 1.0, 1.5 and 2.0 seconds", "Reliable to 1.5 seconds (precision 0.86 at 1.5s)"),
  ("June 2017", "Seek-aware scheduler ordering reads by predicted need and head position", "Seek time per request -31%"),
  ("August 2017", "Integrated test on hard-disk console", "4 pop-ins per 10 minutes at 58% residency"),
  ("October 2017", "Confidence-weighted prefetch with eviction protection", "3 pop-ins per 10 minutes at 55% residency"),
  ("December 2017", "Cross-title transfer test on a second world layout", "Retraining on 200,000 trajectories restored accuracy within 2 points"),
  ("February 2018", "Final validation across two titles and codification into Talon", "2 pop-ins per 10 minutes (under 1% of frames) at 55% residency")],
 outcome=[
  "Resolved: 2 pop-ins per 10 minutes at 55% resident memory on current-generation consoles, beating the 60% residency and 3-event targets.",
  "The uncertainty was resolved in February 2018 and DAS was codified into Talon; the R&D ends here.",
  "Subsequent porting to other platforms, integration into titles and maintenance are routine and excluded.",
  "Method documented in Talon design records and presented at the internal Perch conference."],
 era_notes=ERA),
"KFI-2017-003": dict(
 field="Computer science: distributed systems - fixed-point deterministic physics and adaptive input delay for lockstep mobile multiplayer",
 dates="Started June 2016; FY2018 is year 2 of three (completes FY2019).",
 people=["Benedikt Sauer, Principal Network Engineer and Murmuration lead, MSc Distributed Systems (competent professional)"],
 baseline=[
  "At the end of FY2017 Murmuration's lockstep simulation had 4 desyncs per 10,000 matches across ARM SoCs, down from about 1 per 200.",
  "88% of remaining desyncs originated in physics, which relies on floating-point operations whose results differ between devices and compilers.",
  "Published deterministic physics approaches for games used fixed-point arithmetic on single platforms, or relied on identical binaries, which Android cannot guarantee.",
  "Mobile round trips in Kestrelfall's markets ranged from 60ms to over 200ms, with jitter; a fixed lockstep input delay set for the worst case made play feel sluggish.",
  "Players rated fixed 150ms input delay as unacceptable in 62% of internal playtests.",
  "The desync bisection tool from FY2017 localised divergences automatically in 93% of cases."],
 advance=[
  "A fixed-point physics subset covering PvP collision and movement that is bit-identical across all supported SoCs.",
  "Target: fewer than 0.5 desyncs per 10,000 matches.",
  "Adaptive input delay that tracks measured round-trip time and jitter, keeping play acceptable at round trips up to 150ms.",
  "Reliable real-time lockstep on heterogeneous mobile hardware, not publicly demonstrated."],
 uncertainties=[
  ("Whether fixed-point physics can keep the precision and stability needed for gameplay within the CPU budget of low-end phones.", "Fixed-point range and precision trade-offs for these collision cases were unknown, and their effect on stability had to be tested."),
  ("Whether adaptive changes to input delay can be made without desyncing or visible stutter.", "Changing delay mid-match alters input scheduling on both clients; safe transition rules were not established."),
  ("Whether jitter prediction on mobile networks is accurate enough to set delay proactively.", "Mobile jitter patterns were not characterised for this use."),
  ("Whether the remaining non-physics desyncs can be eliminated.", "Their sources were not yet identified.")],
 chronology=[
  ("April 2017", "Selected physics features used by PvP modes", "Collision and movement subset covering 94% of PvP physics calls"),
  ("June 2017", "Fixed-point physics implementation (32.32 format)", "Bit-identical across 20 SoCs; tunnelling in 0.2% of fast collisions"),
  ("August 2017", "Continuous collision detection in fixed point", "Tunnelling eliminated; CPU cost +9%"),
  ("October 2017", "Adaptive input delay with jitter estimation", "Delay transitions caused stutter in 3% of matches"),
  ("December 2017", "Transition protocol agreed between clients at frame boundaries", "Stutter under 0.2% of matches"),
  ("February 2018", "Field test, 1.2m matches", "0.3 desyncs per 10,000 matches"),
  ("March 2018", "Playtests at 150ms round trip", "Acceptable to 81% of players versus 38% with fixed delay")],
 outcome=[
  "Resolved: 0.3 desyncs per 10,000 matches; adaptive input delay keeps play acceptable up to 150ms round trip.",
  "Open for FY2019: extending lockstep from 1v1 to 4v4 with late join.",
  "Game balance, matchmaking and live operations are excluded.",
  "Fixed-point physics and delay protocol documented in Murmuration design records."],
 era_notes=ERA),
"KFI-2018-002": dict(
 field="Computational geometry and physical simulation: constrained hydraulic and thermal erosion for procedural terrain generation",
 dates="Started April 2017; FY2018 is year 1 of three (continues to FY2020).",
 people=["Dr Yusuf Halloran, Procedural Systems Lead, PhD Computational Geometry (competent professional)",
         "Dr Elspeth Corrigan, Chief Technology Officer (competent professional)"],
 baseline=[
  "Procedural terrain in games was typically generated from fractal noise, which produces implausible landforms because it ignores water flow and sediment transport.",
  "Published hydraulic erosion simulations (graphics research) produced plausible terrain but took hours for small areas and did not accept designer constraints.",
  "Skyreach required worlds of at least 64km² at 1m resolution, about 64 million height samples.",
  "Commercial terrain tools offered erosion as a global filter that destroyed placed roads, settlements and mission areas.",
  "Kestrelfall's hand-built test region of 4km² took a team of six artists four months.",
  "No published method preserved designer-placed features while eroding surrounding terrain consistently."],
 advance=[
  "Erosion-plausible terrain generation at 64km² that respects designer-placed constraints (roads, settlements, mission areas).",
  "Target: a full 64km² world generated offline in under 60 minutes.",
  "Constraint features preserved within 0.5m of their designed height, with no visible discontinuity at boundaries.",
  "Plausibility rated comparable to hand-built terrain by environment artists in blind comparison."],
 uncertainties=[
  ("Whether erosion can be constrained around fixed features without producing unnatural boundaries.", "Constraint handling in erosion simulation was not covered in published work; behaviour at boundaries had to be found by experiment."),
  ("Whether simulation at 64 million samples can finish within an hour.", "Scaling of erosion methods to this size had not been reported."),
  ("Which erosion parameters produce plausible results across different climates and rock types.", "Parameter effects are non-linear and interact."),
  ("How to measure plausibility objectively.", "No accepted metric existed; it had to be calibrated against artists' judgement.")],
 chronology=[
  ("April 2017", "Benchmarked published erosion methods on 1km² tiles", "Plausible results; 3 hours per km²"),
  ("June 2017", "Multigrid erosion solver on CPU cluster", "64km² in 4.5 hours"),
  ("August 2017", "Constraint masks with boundary blending", "Features preserved, visible ridges at 18% of boundaries"),
  ("October 2017", "Constraint-aware flow routing around features", "Visible ridges at 3% of boundaries"),
  ("December 2017", "Parallel tiled simulation", "64km² in 52 minutes"),
  ("February 2018", "Blind artist comparison (n=12 artists, 40 vistas)", "Generated terrain preferred or rated equal in 46% of comparisons"),
  ("March 2018", "Optimised sediment transport kernel", "64km² in 40 minutes; features within 0.4m")],
 outcome=[
  "Resolved: 64km² of erosion-plausible terrain in 40 minutes offline, with constraints preserved within 0.4m.",
  "Open for FY2019: GPU erosion for interactive iteration and climate-driven biome placement.",
  "World design, dressing by artists and level content are excluded.",
  "Methods recorded in Plumage design documents."],
 era_notes=ERA),
"KFI-2017-012": dict(
 field="Computer science: graphics systems - robust Vulkan synchronisation and pipeline caching across fragmented mobile GPU drivers",
 dates="Started June 2016; FY2018 is year 2 of two (complete).",
 people=["Dr Callum Strachan, Principal Rendering Engineer and Talon lead (competent professional)"],
 baseline=[
  "At the end of FY2017 Talon's multithreaded Vulkan backend reduced render-thread CPU time by 22% against OpenGL ES.",
  "GPU hangs occurred on 14 of the 300 device models in Kestrelfall's support matrix, traced to pipeline-cache reuse and two barrier patterns.",
  "A conservative barrier strategy that avoided hangs cut the CPU saving to 12%.",
  "Android Vulkan drivers of 2017 still differed from the specification in undocumented ways, and pipeline-cache data could become invalid after driver updates.",
  "Public guidance from GPU vendors covered best practice for single vendors, not a strategy correct across all.",
  "Mobile CPUs with big.LITTLE cores scheduled recording threads unpredictably."],
 advance=[
  "A barrier and pipeline-cache strategy correct on all 300 device models without falling back to conservative synchronisation.",
  "Target: at least a 30% render-thread CPU saving against OpenGL ES.",
  "Automatic detection and invalidation of stale pipeline-cache data after driver updates.",
  "Robust Vulkan across this breadth of mobile drivers, beyond published practice."],
 uncertainties=[
  ("Whether the barrier behaviour of each driver family can be characterised well enough to apply minimal barriers safely.", "Driver behaviour was undocumented and had to be probed by stress testing."),
  ("Whether pipeline-cache validity can be detected without disabling caching.", "Cache formats were opaque and driver-specific."),
  ("Whether command recording can be structured to scale on big.LITTLE CPUs.", "Operating-system scheduling decisions were unpredictable."),
  ("Whether all hangs share identifiable causes.", "Hang causes on 14 models were only partly understood.")],
 chronology=[
  ("April 2017", "Automated barrier stress tests across GPU families", "Identified two families requiring extra barriers for transient attachments"),
  ("June 2017", "Per-family minimal barrier strategy", "Hangs on 6 of 300 models; CPU saving 27%"),
  ("August 2017", "Pipeline-cache validation with driver fingerprinting and automatic invalidation", "Cache-related hangs eliminated; hangs on 2 models"),
  ("October 2017", "Root-caused last two hangs to descriptor update timing", "Workaround applied; hangs on 0 models in lab"),
  ("December 2017", "Restructured recording into core-affinity-aware jobs", "CPU saving 35%"),
  ("February 2018", "Field validation across 300 models", "No hang reports; 35% saving confirmed")],
 outcome=[
  "Resolved: correct on all 300 device models with a 35% render-thread CPU saving.",
  "Project complete in February 2018; subsequent rollout to titles and support of new devices are routine and excluded.",
  "Strategy documented in Talon platform documentation."],
 era_notes=ERA),
"KFI-2017-001": dict(
 field="Visual perception and computer graphics: optic-flow-driven adaptive vignetting to reduce simulator sickness in VR locomotion",
 dates="Started April 2016; FY2018 is year 2 of two (complete).",
 people=["Dr Marcus Odunsi, Head of VR Research, PhD Visual Perception and Psychophysics (competent professional)"],
 baseline=[
  "Kestrelfall's FY2017 study (n=180) found that dynamic field-of-view restriction reduced total Simulator Sickness Questionnaire (SSQ) scores by 22% during continuous gliding locomotion.",
  "64% of participants noticed the restriction and rated it intrusive.",
  "Peripheral optic-flow magnitude predicted discomfort better than locomotion speed in FY2017 recordings.",
  "Published mitigations restricted the field of view based on speed or acceleration, not measured optic flow.",
  "Computing optic flow from rendered images in real time had not been demonstrated within a VR frame budget.",
  "Most VR titles still relied on teleport locomotion to avoid sickness."],
 advance=[
  "An adaptive vignetting technique driven by real-time optic-flow estimation that restricts the view only where and when peripheral flow is high.",
  "Target: at least a 30% reduction in total SSQ against unmitigated locomotion, noticed by fewer than 30% of users.",
  "Optic-flow estimation within 0.5ms per eye using the renderer's motion vectors.",
  "Evidence from a controlled study of the relation between rendered optic flow and sickness."],
 uncertainties=[
  ("Whether renderer motion vectors give a good enough estimate of perceived peripheral optic flow.", "Perceived flow depends on depth and texture; whether motion vectors are an adequate proxy was unknown."),
  ("Whether localised, flow-driven vignetting reduces sickness as much as global restriction.", "Effects of partial restriction had not been studied."),
  ("Whether lower noticeability can be achieved without losing effectiveness.", "The trade-off could only be measured with participants."),
  ("What temporal smoothing avoids distracting changes in vignette shape.", "Perception of dynamic vignette changes was uncharacterised.")],
 chronology=[
  ("April 2017", "Optic-flow estimation from motion vectors, validated against offline flow", "Correlation 0.91; 0.3ms per eye"),
  ("June 2017", "Adaptive vignette shaped by local peripheral flow", "Prototype running in Talon"),
  ("August 2017", "Temporal smoothing tuning in pilot (n=20)", "Visible pumping eliminated with 250ms smoothing"),
  ("September-November 2017", "Controlled study (n=120) versus no mitigation and FY2017 method", "Data collected; 3% dropout"),
  ("December 2017", "Analysis", "SSQ -38% versus no mitigation; noticed by 21%"),
  ("February 2018", "Paper written and submitted; codified in Talon", "Accepted at a conference")],
 outcome=[
  "Resolved: 38% SSQ reduction with only 21% noticeability, meeting both targets.",
  "Project complete; published in one conference paper and codified in Talon VR documentation.",
  "Comfort options menus and game design choices are excluded."],
 era_notes=ERA),
"KFI-2016-006": dict(
 field="Computer science: real-time computer graphics - layered-depth disocclusion filling for positional reprojection in head-mounted displays",
 dates="Started May 2015; FY2018 is year 3 of three; completed November 2017.",
 people=["Dr Marcus Odunsi, Head of VR Research (competent professional)", "Dr Callum Strachan, Principal Rendering Engineer (competent professional)"],
 baseline=[
  "At the end of FY2017 Talon's depth-aware positional reprojection eliminated translation judder at 1.9ms per frame on mid-range GPUs.",
  "Disocclusion artefacts, where previously hidden surfaces become visible and have no pixel data, appeared in 7% of frames at 90Hz.",
  "Simple background-extension filling left visible smearing during fast lateral head movement.",
  "Published layered-depth image techniques were used for offline view synthesis and were considered too costly for real-time VR.",
  "The reprojection pass had to remain within a 2ms budget alongside game rendering.",
  "Consumer VR platforms offered rotational reprojection; positional variants were beginning to appear in platform roadmaps."],
 advance=[
  "Real-time disocclusion filling from a second depth and colour layer retained by the renderer.",
  "Target: disocclusion artefacts in fewer than 1% of frames at 90Hz on mid-range GPUs.",
  "Total reprojection cost, including the layer, within 2ms per frame.",
  "Layered-depth reprojection in a shipping engine at VR frame rates, beyond published offline methods."],
 uncertainties=[
  ("Whether a second layer can be produced cheaply enough during normal rendering.", "The cost of depth peeling or equivalent on consumer GPUs within budget was unknown."),
  ("Whether a single extra layer captures enough hidden surfaces for typical head motion.", "Coverage depends on scene depth complexity and had to be measured."),
  ("Whether memory bandwidth for the extra layer fits on mid-range GPUs.", "Bandwidth pressure at 90Hz could only be tested."),
  ("Whether residual artefacts become imperceptible to users.", "Perceptibility had to be measured with participants.")],
 chronology=[
  ("April 2017", "Single-pass second-layer capture using depth-bounded rendering", "Layer cost 1.1ms"),
  ("June 2017", "Reprojection filling from second layer", "Artefacts 2.3% of frames; total 3.0ms"),
  ("August 2017", "Half-resolution second layer with edge-aware upsampling", "Total 1.95ms; artefacts 1.4%"),
  ("October 2017", "Adaptive layer placement by depth histogram", "Artefacts 0.8% of frames"),
  ("November 2017", "User study (n=30) and codification", "Artefacts not reported by participants; method codified")],
 outcome=[
  "Resolved: disocclusion artefacts below 1% of frames within the 2ms budget.",
  "Workstream complete in November 2017; consumer VR platform SDKs began shipping comparable features, so no further work was undertaken.",
  "Integration in Hover: Night Glide release builds and platform certification are excluded."],
 era_notes=ERA),
"KFI-2017-002": dict(
 field="Computer vision: robust visual-inertial odometry for 6DoF head tracking on smartphone VR headsets in low light",
 dates="Started May 2016; FY2018 is year 2; work stopped December 2017.",
 people=["Dr Marcus Odunsi, Head of VR Research (competent professional)", "Dr Callum Strachan, Principal Rendering Engineer (competent professional)"],
 baseline=[
  "At the end of FY2017 Kestrelfall's visual-inertial tracker for phone-based headsets reached 15mm positional jitter and 2cm per minute drift, within 14% of one CPU core.",
  "Tracking failed in dim rooms, which are typical home VR environments in the evening.",
  "Motion blur during fast head rotation caused feature loss in 11% of frames.",
  "Published visual-inertial odometry from robotics assumed global-shutter cameras and controlled lighting.",
  "No consumer phone platform offered 6DoF tracking to applications at the start of FY2018."],
 advance=[
  "Positional jitter below 5mm and drift below 1cm per minute on phone-based headsets.",
  "Reliable tracking down to 30 lux.",
  "Relocalisation that recovers from tracking loss within 0.5 seconds.",
  "Inside-out phone tracking at this accuracy, beyond published results for the platform."],
 uncertainties=[
  ("Whether feature detection can survive motion blur at VR head speeds.", "Blur effects on feature detectors for rolling-shutter phone cameras were uncharacterised."),
  ("Whether low-light tracking is possible with phone camera noise and exposure limits.", "Exposure versus blur trade-offs in low light could only be tested."),
  ("Whether loop-closure relocalisation fits the CPU budget.", "Cost of map maintenance on phones was unknown.")],
 chronology=[
  ("April 2017", "Blur-tolerant feature detector", "Feature loss during fast rotation 11% to 4%"),
  ("June 2017", "Loop-closure relocalisation with compact map", "Drift bounded; recovery 0.4s"),
  ("August 2017", "Joint IMU-driven exposure control", "Jitter 9mm in good light"),
  ("October 2017", "Low-light evaluation", "Tracking failed below about 50 lux"),
  ("December 2017", "Final evaluation and stop decision after platform tracking announcements", "8mm jitter in good light; work stopped and codified")],
 outcome=[
  "Partially achieved: 8mm jitter in good light and bounded drift; the 5mm and low-light targets were not met (failure below 50 lux).",
  "Work stopped in December 2017 because phone platform vendors announced their own tracking; knowledge recorded in internal reports.",
  "No further work was claimed after December 2017."],
 era_notes=ERA),
"KFI-2016-007": dict(
 field="Computer science: distributed data processing - cost-bounded approximate distinct counting in streaming telemetry",
 dates="Started April 2015; FY2018 is year 3 of three; complete February 2018.",
 people=["Rajiv Menon, Head of Data Platform, MSc Data Science (competent professional)"],
 baseline=[
  "At the end of FY2017 Roost sessionised 1.4bn events a day with exactly-once output and per-device watermarking; mis-split sessions were 0.4% and events up to 72 hours late were merged correctly.",
  "Cohort queries counting distinct players across large segments required full scans and took up to 40 minutes, too slow for live-event decisions.",
  "Exact distinct counts in the stream would need state proportional to the number of players in each of thousands of segments.",
  "Probabilistic sketches (HyperLogLog-style) were published, but their combination with late-event amendment and exactly-once semantics was not.",
  "Processing cost was growing faster than event volume."],
 advance=[
  "Streaming distinct counts across thousands of segments with error below 1%.",
  "Correct sketch updates when late events amend sessions, preserving exactly-once results.",
  "Target: at least a 30% reduction in processing cost per billion events.",
  "Query latency under 10 seconds for live-event cohort questions."],
 uncertainties=[
  ("Whether sketches can be amended consistently when late events arrive, given they do not support deletion.", "Combining non-invertible sketches with retraction semantics had no published solution."),
  ("What sketch precision gives error below 1% within the cost target.", "Error in merged sketches across segments had to be measured."),
  ("Whether the new state model holds latency at peak load.", "Performance could only be found by load testing.")],
 chronology=[
  ("April 2017", "Benchmarked sketch variants against exact counts", "Error 0.6-1.4% depending on precision"),
  ("June 2017", "Versioned sketches per session window to allow amendment", "Exactly-once preserved; state +20%"),
  ("August 2017", "Merge hierarchy across segments", "Query latency 6 seconds"),
  ("October 2017", "Precision tuning by segment size", "Error 0.8%; state back to baseline"),
  ("December 2017", "Cost optimisation of serialisation and checkpoints", "Cost per bn events -40%"),
  ("February 2018", "Final validation and handover to operations", "0.8% error; BAU from February 2018")],
 outcome=[
  "Resolved: distinct counts within 0.8% error, 6-second cohort queries, 40% lower cost per billion events.",
  "Roost R&D complete; the pipeline has run as business as usual since February 2018 and later work is excluded.",
  "Dashboards and analyst tooling are excluded."],
 era_notes=ERA),
}

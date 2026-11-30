from h import ov, aif, save

PA = "Cyber-resilient and safety-critical avionics and secure data links (ARK-P10): making avionics platforms and air-ground links certifiably safe and resilient within aircraft timing and bandwidth limits"
PB = "Autonomy assurance for uncrewed aircraft in shared airspace (ARK-P08): making uncrewed aircraft safe to fly alongside crewed traffic, with evidence a regulator can accept"
SOL = "Dr Annika Solberg, Head of Avionics and Secure Data Links; PhD Computer Science (dependable distributed systems), CEng FIET (competent professional)"
DE = "Dr Nikhil Desai, Head of Data Science and Machine Learning; PhD Machine Learning (competent professional)"
BA = "Dr Rohan Batra, Autonomy Assurance Programme Lead; PhD Robotics and Control, CEng MIET (competent professional)"
PR = "Dr Siân Pritchard, Autonomy Assurance and Safety Lead; PhD Formal Methods for Safety-Critical Systems, CEng MIET (competent professional)"
QU = "Dr Ebo Quansah, Head of Radar and RF; PhD Electronic Engineering, CEng MIET (competent professional)"
WH = "Dr Eleanor Whitcombe, Chief Technology Officer and technical reviewer; PhD Aeronautical Engineering, FREng (competent professional)"
OO = "Prof. Daniel Oosterhuis, Chief Technology Officer and technical reviewer; PhD Aerothermodynamics (competent professional)"

# ---------------- ARK-2016-008 multicore ----------------
P = "ARK-2016-008"
ov(P, 2016, "Modern processors have several cores sharing caches and memory, but certified avionics usually switch off all but one core. When cores share resources, one core's activity can slow another unpredictably, and safety-critical software must have a proven worst-case execution time. This project seeks to make multicore processors usable in safety-critical avionics by bounding that interference. In 2016 the Hallambridge avionics team characterised a quad-core processor typical of new avionics hardware. They identified 22 channels through which cores interfere and measured worst-case slowdowns of up to 5.3 times, dominated by the shared cache and memory. Partitioning the shared cache reduced the worst case to 2.4 times. Memory bandwidth remained the dominant problem, carried into 2017.")
aif(P, 2016, PA,
    "Computer science: real-time and dependable systems - bounding inter-core interference for worst-case execution time analysis on multicore avionics processors",
    "New project started January 2016; 2016 phase January-December 2016 (interference characterisation and cache partitioning).",
    [SOL, WH, "Hallambridge avionics platform team (8 engineers)"],
    ["Certified avionics in 2016 generally used single-core processors or disabled all but one core of multicore devices, because shared resources make timing unpredictable.",
     "Certification authorities had published a position paper (2014) setting out concerns about multicore interference and expected applicants to identify and mitigate interference channels; an updated version followed in late 2016.",
     "Published measurements on commercial multicore processors showed worst-case slowdowns of 3-6 times for memory-intensive tasks when other cores were active.",
     "Research methods for cache partitioning (for example page colouring) and memory-bandwidth regulation existed but had not been shown to produce certifiable bounds on commercial avionics-class processors.",
     "Static timing analysis tools could not model shared memory controllers in these processors.",
     "Arkwell's avionics computers used single-core processors with ample timing margin."],
    ["Identify all significant interference channels on the target quad-core processor.",
     "Bound the worst-case slowdown of a critical task to at most 1.25 times its isolated execution time with all four cores active.",
     "Produce timing evidence suitable for certification.",
     "Usable bounded multicore timing on commercial avionics-class hardware would go beyond what had been demonstrated publicly."],
    [("Which interference channels dominate on this processor, and whether all can be found.", "Processor documentation does not describe all shared resources; channels must be found by targeted experiments."),
     ("Whether cache partitioning can remove cache interference without unacceptable loss of performance.", "Partitioning reduces each core's cache; the net effect on critical tasks was unknown."),
     ("Whether memory interference can be bounded at all on a controller whose arbitration policy is undocumented.", "Without documentation, behaviour must be inferred from measurement, and worst cases may be missed.")],
    [("February 2016", "Wrote stressing benchmarks targeting caches, memory, interconnect and peripherals.", "Benchmark suite of 31 stressors."),
     ("April 2016", "Ran a critical task against all stressor combinations.", "22 interference channels identified; worst-case slowdown 5.3 times."),
     ("June 2016", "Ranked channels by impact.", "Shared L2 cache and DDR memory accounted for 85% of slowdown."),
     ("August 2016", "Implemented cache partitioning by page colouring.", "Worst-case slowdown fell to 2.4 times; critical task 7% slower in isolation."),
     ("October 2016", "Studied memory controller behaviour with performance counters.", "Memory interference scaled with other cores' bandwidth; arbitration not round-robin as assumed."),
     ("December 2016", "Selected per-core memory-bandwidth regulation for 2017.", "Prototype regulator designed.")],
    ["Interference channels were characterised and cache interference removed; worst case 2.4 times.",
     "Memory-bandwidth interference remains the dominant open problem for 2017.",
     "R&D boundary: research on development hardware only.",
     "Benchmark suite and measurements documented."],
    "2016: use 'multicore interference', 'worst-case execution time', 'cache partitioning', 'page colouring'. Avoid 'machine learning', 'AI' and 'cloud'.")

ov(P, 2017, "In 2017 the multicore avionics project tackled memory interference, the remaining problem after 2016's cache partitioning reduced the worst-case slowdown from 5.3 to 2.4 times. The team built a per-core memory-bandwidth regulator that uses hardware performance counters to limit how much memory traffic each non-critical core can generate in each period. The challenge was bounding interference tightly without wasting performance or introducing timing jitter. With a 1 ms regulation period, jitter was too high; reducing it to 100 µs with a lightweight interrupt handler fixed this. The final scheme bounded the critical task's worst case to 1.18 times its isolated time, meeting the 1.25 target. A certifiable demonstration platform was planned for 2018.")
aif(P, 2017, PA,
    "Computer science: real-time systems - memory-bandwidth regulation for bounded inter-core interference on multicore avionics processors",
    "Continuing project; 2017 phase January-December 2017 (memory-bandwidth regulation).",
    [SOL, WH, "Hallambridge avionics platform team"],
    ["By December 2016 Arkwell had identified 22 interference channels on its quad-core target processor.",
     "Cache partitioning by page colouring reduced the critical task's worst-case slowdown from 5.3 to 2.4 times.",
     "Memory controller arbitration was undocumented and not round-robin; memory interference scaled with other cores' bandwidth.",
     "Research had proposed software memory-bandwidth regulation using performance counters, but published results used regulation periods of 1 ms or more and did not quantify jitter on avionics workloads.",
     "Certification guidance (updated late 2016) required interference to be bounded and verified, not just reduced.",
     "No commercial avionics product offered bounded multicore timing at the time."],
    ["Critical task worst case at or below 1.25 times its isolated execution time with all cores active.",
     "Timing jitter introduced by regulation below 50 µs.",
     "Throughput for non-critical cores at least 60% of unregulated.",
     "This would show a practical, certifiable interference bound on commercial avionics-class hardware."],
    [("Whether regulation can bound interference given undocumented arbitration.", "Bounds must hold for worst-case patterns that may not be found by testing."),
     ("Whether a short regulation period can be implemented without excessive overhead.", "Interrupt overhead rises as the period shortens; the trade-off was unknown on this processor."),
     ("Whether regulation leaves enough throughput for useful work on other cores.", "Tight budgets could make other cores useless.")],
    [("January 2017", "Implemented a 1 ms regulator.", "Worst case 1.31 times; jitter 420 µs."),
     ("March 2017", "Reduced period to 100 µs with lightweight interrupt handler.", "Overhead 3%; jitter 38 µs."),
     ("May 2017", "Tuned per-core budgets.", "Worst case 1.18 times; non-critical throughput 64%."),
     ("July 2017", "Searched for worst-case patterns with randomised stressors.", "No case above 1.18 in 2.1 million runs."),
     ("September 2017", "Analytical bound derived from regulator budgets.", "Analytical bound 1.21; measured 1.18."),
     ("November 2017", "Reviewed evidence with certification specialists.", "Evidence approach agreed for 2018 demonstrator.")],
    ["Worst-case slowdown bounded at 1.18 times (analytical bound 1.21), meeting target.",
     "Open for 2018: demonstration on a representative avionics platform with certification evidence.",
     "R&D boundary: development platform only.",
     "Regulator design and evidence approach documented."],
    "2017: use 'memory-bandwidth regulation', 'performance counters', 'jitter'. Avoid 'machine learning', 'AI' and 'cloud'.")
ov(P, 2018, "2018 was the final year of the deterministic multicore avionics project. In 2016-17 the team had bounded interference between cores on a quad-core processor, combining cache partitioning with memory-bandwidth regulation so that a critical task's worst case was at most 1.18 times its isolated time. In 2018 the scheme was moved onto a representative avionics computer with the target operating environment and real flight software partitions. The overhead of regulation was measured at 3%, and timing bounds held across all test campaigns. Certification-style timing evidence was produced and reviewed. R&D ended in August 2018 when certifiable timing was demonstrated on the quad-core platform. Product development of avionics computers using the method is excluded.")

# ---------------- ARK-2017-003 bus anomaly ----------------
P = "ARK-2017-003"
ov(P, 2017, "This project investigates whether neural networks trained on normal avionics data-bus traffic can detect anomalous or injected messages, improving both fault detection and resilience to cyber attack. Avionics buses carry highly regular traffic, but existing checks look only for known faults. Generic IT intrusion detection assumes much less regular traffic and produces too many false alarms. In 2017 the avionics team trained recurrent autoencoder networks on simulated bus traffic from a transport aircraft model, flagging messages the network could not reconstruct. In the laboratory, the detector found 96% of injected anomalies with about 0.5 false alarms per simulated flight hour. Testing on recorded data from real flights was the next step for 2018.")
ov(P, 2018, "In 2018 the avionics bus anomaly detection project moved from simulated to recorded flight data. The 2017 lab detector found 96% of injected anomalies with about 0.5 false alarms per flight hour on simulated traffic. On recorded data from the transport fleet, false alarms rose roughly tenfold to about 5 per flight hour. Analysis showed most false alarms clustered around changes of flight phase, such as take-off and approach, where message patterns change sharply but legitimately. Rare but legitimate maintenance messages also triggered alarms. The team began developing models that are aware of flight phase and can handle unusual but valid messages, which became the main 2019 work.")
aif(P, 2019, PA,
    "Computer science: machine learning for dependable systems - flight-phase-aware anomaly detection with open-set handling on avionics data buses",
    "Continuing project; 2019 phase January-December 2019 (flight-phase-aware and open-set models).",
    [SOL, DE, WH],
    ["In 2017 Arkwell's recurrent autoencoder detected 96% of injected anomalies with about 0.5 false alarms per flight hour on simulated bus traffic.",
     "In 2018, on recorded fleet data, false alarms rose to about 5 per flight hour; most clustered around flight-phase changes.",
     "Rare legitimate messages (for example maintenance and built-in-test messages) were also flagged.",
     "Published anomaly detection for vehicle buses (for example in-car networks) assumed stationary traffic and did not address mode changes.",
     "Open-set recognition methods that separate unknown-but-legitimate inputs from anomalies were emerging in computer-vision research, not in avionics.",
     "A useful detector needs fewer than about 0.5 false alarms per flight hour to be acceptable to operators."],
    ["False alarms at or below 0.5 per flight hour on recorded data.",
     "Detection of injected anomalies at or above 93%.",
     "Correct handling of rare legitimate messages without manual rules for each.",
     "This would extend published bus anomaly detection to non-stationary avionics traffic."],
    [("Whether conditioning on flight phase removes false alarms at phase transitions.", "Transitions are short and variable; models might still fail at boundaries."),
     ("Whether open-set methods can distinguish rare legitimate messages from anomalies.", "Both are unusual by definition; separability was unknown."),
     ("Whether the improvements hold across aircraft of the same type with different equipment fits.", "Fleet differences change traffic patterns.")],
    [("January 2019", "Labelled flight phases for 1,800 recorded flight hours.", "Dataset covering 3 aircraft of one type."),
     ("March 2019", "Trained phase-conditioned autoencoders.", "False alarms 1.6 per flight hour; detection 95%."),
     ("May 2019", "Added transition-window modelling.", "False alarms 0.9 per flight hour."),
     ("July 2019", "Added open-set scoring for rare message types.", "False alarms 0.3 per flight hour; detection 94%."),
     ("September 2019", "Tested on a fourth aircraft with a different equipment fit.", "False alarms 0.6 per flight hour."),
     ("November 2019", "Added per-aircraft calibration step.", "False alarms 0.35 per flight hour on all four aircraft.")],
    ["False alarms reduced to 0.3-0.35 per flight hour with 94% detection.",
     "Open for 2020: running the detector on certifiable avionics hardware within fixed time and memory budgets.",
     "R&D boundary: offline development only.",
     "Models and dataset documented."],
    "2019: use 'autoencoder', 'recurrent neural network', 'open-set', 'flight phase'. Avoid 'transformer', 'large language model' and 'GenAI'.")
ov(P, 2019, "In 2019 the avionics bus anomaly detection project addressed the false alarms found on real flight data in 2018, about 5 per flight hour, mostly around flight-phase changes. The team labelled flight phases for 1,800 hours of recorded data and trained models conditioned on phase, with special treatment of transition windows. They also added open-set scoring so that rare but legitimate messages are recognised as unusual-but-valid rather than anomalous. False alarms fell to 0.3 per flight hour with 94% detection of injected anomalies. A fourth aircraft with different equipment initially gave more false alarms, which a short per-aircraft calibration fixed. Running the detector on certifiable avionics hardware was the 2020 challenge.")
aif(P, 2020, PA,
    "Computer science: embedded machine learning for safety-critical systems - fixed-point, bounded-time anomaly detection on certifiable avionics processors",
    "Continuing project; 2020 phase January-December 2020 (embedding on avionics hardware).",
    [SOL, DE, WH],
    ["By December 2019 Arkwell's flight-phase-aware detector gave 94% detection with 0.3-0.35 false alarms per flight hour on recorded data from four aircraft.",
     "The model ran offline on workstation hardware with floating-point arithmetic and a size of about 1.2 MB.",
     "Certifiable avionics processors offer limited memory (about 256 kB for this function), no GPU and require bounded execution time.",
     "Published network quantisation work targeted mobile devices and measured average speed, not worst-case timing.",
     "Avionics software standards require deterministic behaviour and verifiable code."],
    ["Model size at or below 200 kB in fixed-point arithmetic.",
     "Worst-case execution time at or below 1 ms per message window.",
     "Detection at or above 92% and false alarms at or below 0.5 per flight hour after quantisation.",
     "Bounded-time neural anomaly detection on certifiable avionics hardware had not been published."],
    [("Whether the model can be shrunk sixfold and quantised without losing detection performance.", "Open-set scores are sensitive to small numerical changes; the effect of quantisation was unknown."),
     ("Whether worst-case execution time can be bounded for recurrent models.", "Recurrent computations vary with input; bounds had to be established."),
     ("Whether fixed-point arithmetic would cause instability in recurrent state.", "Accumulated rounding in recurrent loops could drift.")],
    [("February 2020", "Pruned and distilled the model.", "Size 310 kB; detection 93%."),
     ("April 2020", "8-bit fixed-point quantisation (remote working under COVID-19).", "Size 180 kB; detection fell to 91%; false alarms 0.7 per flight hour."),
     ("June 2020", "Quantisation-aware retraining.", "Detection 93%; false alarms 0.45 per flight hour."),
     ("August 2020", "Restructured recurrence for fixed iteration count.", "Worst-case time 0.8 ms per window."),
     ("October 2020", "Long-run stability tests on hardware.", "No state drift over 500 simulated flight hours."),
     ("December 2020", "Prepared flight-trial installation.", "Software ready for 2021 trials.")],
    ["The embedded detector met size (180 kB), timing (0.8 ms) and performance (93%, 0.45 false alarms per hour) targets on avionics hardware.",
     "Open for 2021: flight trials to confirm performance in flight.",
     "R&D boundary: development hardware only.",
     "Embedding method documented."],
    "2020: use 'quantisation-aware training', 'fixed-point', 'worst-case execution time'. COVID-19 remote working may be mentioned. Avoid 'transformer', 'large language model' and 'GenAI'.")
ov(P, 2021, "2021 was the final year of the avionics bus anomaly detection project. In 2020 the detector had been shrunk to 180 kB, converted to fixed-point arithmetic and bounded to 0.8 ms per message window on certifiable avionics hardware, with 93% detection and 0.45 false alarms per flight hour. In 2021 it was installed on two trials aircraft and run alongside normal operations for about 400 flight hours, with anomalies injected in controlled test sequences. In-flight detection was 93% and false alarms 0.4 per flight hour, meeting targets. R&D ended in September 2021. Library updates for new aircraft fits and fleet roll-out are routine work and are excluded. The approach led to a follow-on project on avionics Ethernet networks.")

# ---------------- ARK-2019-005 data link ----------------
P = "ARK-2019-005"
ov(P, 2019, "This project develops authentication for an air-ground data link, so that aircraft and ground systems can verify that messages are genuine and have not been altered. Text-based air-ground data links carry operational messages with very small payloads, often under 220 characters, over low-bandwidth radio. Standard cryptographic signatures add more overhead than these messages can carry, and the link loses messages regularly. In 2019 the avionics team designed a scheme using short, truncated authentication tags computed with a shared session key, and analysed how much truncation was safe given message rates and lifetimes. A prototype added 8 characters per message. The remaining questions were key management and what happens when messages are lost, which were the focus for 2020.")
ov(P, 2020, "In 2020 the data-link authentication project worked on key management and recovery after lost messages. The 2019 scheme added only 8 characters per message using truncated authentication tags, but relied on both sides keeping their session keys and counters in step. On a link that drops messages regularly, sequence counters can fall out of step, and messages are then rejected. The team designed a counter window that tolerates gaps and a key-renewal procedure that works over the same narrow link. In simulations with 15% message loss, authentication succeeded for 99.6% of delivered messages without extra round trips. Much of the work was done remotely because of COVID-19. Flight trials were planned for early 2021.")
ov(P, 2021, "2021 was the final year of the air-ground data-link authentication project. The 2019-20 work had produced a scheme adding 8 characters per message, with a counter window and key renewal that tolerate message loss without extra round trips. In early 2021 the scheme was tested in flight trials between a trials aircraft and a ground station, including periods of induced message loss and key renewals. Authentication succeeded for 99.7% of delivered messages, and no forged or replayed test messages were accepted. R&D ended in April 2021 when the flight trials met their targets. Integration into production radios is excluded. The scheme later became the baseline for post-quantum work (ARK-2023-002).")

# ---------------- ARK-2021-003 RTA ----------------
P = "ARK-2021-003"
ov(P, 2021, "This new project, part of the Autonomy Assurance programme formed by the new CTO, seeks run-time assurance for uncrewed aircraft that use learned or adaptive flight controllers. Learned controllers can outperform conventional ones, for example in gusts, but their behaviour cannot be fully verified in advance. Run-time assurance places a verified monitor alongside the learned controller and switches to a simple certified fallback controller if the aircraft approaches the edge of a safe envelope. A published industry standard practice (2017) describes the concept, but demonstrations had been on small ground robots and simple aircraft models. In 2021 the team built a monitor for a 25 kg fixed-wing research aircraft in simulation. It kept all 10,000 runs inside the envelope, but switching caused roll transients of up to 14°.")
aif(P, 2022, PB,
    "Computer science and control engineering: run-time assurance - switching between learned and verified flight controllers in uncrewed aircraft",
    "Continuing project; 2022 phase January-December 2022 (switching transients and monitor boundaries).",
    [BA, PR, OO],
    ["In 2021 Arkwell's run-time monitor for a 25 kg fixed-wing research aircraft kept all 10,000 simulated runs inside the safe envelope.",
     "Switching from the learned controller to the certified fallback caused roll transients of up to 14° in 3% of switches.",
     "The monitor used fixed, conservative envelope boundaries and switched about 6 times per simulated flight hour without real need.",
     "Published run-time assurance work (simplex architectures and a 2017 industry standard practice) described the concept but gave little guidance on switching transients or conservatism for aircraft.",
     "Reachability analysis can compute boundaries more precisely, but is usually too slow for on-board use.",
     "No published work showed run-time assurance with learned flight controllers flight-tested on fixed-wing aircraft of this size."],
    ["Switching transients at or below 5° roll.",
     "Unnecessary switches at or below 1 per flight hour.",
     "No envelope exceedance in at least 10,000 simulated runs including gusts.",
     "Monitor computation within 5 ms on the flight computer.",
     "These together would advance published run-time assurance for learned flight control."],
    [("Whether blending the two controllers during switching can avoid transients without leaving the envelope.", "Blending passes through intermediate commands whose safety is not guaranteed by either controller."),
     ("Whether less conservative boundaries can be computed precisely enough to run on board.", "Online reachability is computationally heavy; pre-computed approximations may lose safety."),
     ("Whether the monitor remains safe in turbulence not seen in training of the learned controller.", "Out-of-distribution behaviour of the learned controller is unpredictable.")],
    [("February 2022", "Implemented blended switching over 0.5 s.", "Roll transient 6.1°; one envelope exceedance in 10,000 runs."),
     ("April 2022", "Added safety check on blended commands.", "Roll transient 4.2°; no exceedances."),
     ("June 2022", "Pre-computed reachability boundaries indexed by flight state.", "Unnecessary switches 1.4 per hour."),
     ("August 2022", "Refined boundary tables with finer state grid.", "Unnecessary switches 0.8 per hour; table size 3.2 MB."),
     ("October 2022", "Hardware-in-the-loop tests on flight computer.", "Monitor computation 3.6 ms."),
     ("December 2022", "Turbulence tests outside training conditions.", "No exceedances; fallback engaged in 4% of severe-gust runs.")],
    ["Switching transients (4.2°), unnecessary switches (0.8 per hour) and timing (3.6 ms) met targets in simulation and hardware-in-the-loop.",
     "Open for 2023: extending monitors from flight control to flight-path and airspace constraints.",
     "R&D boundary: simulation and hardware-in-the-loop only.",
     "Methods documented."],
    "2022: use 'run-time assurance', 'simplex architecture', 'reachability analysis', 'hardware-in-the-loop'. Avoid 'agentic', 'LLM' and 'GenAI'.")
ov(P, 2022, "In 2022 the run-time assurance project addressed the two weaknesses found in 2021: roll transients of up to 14° when control switched from the learned controller to the fallback, and frequent unnecessary switching caused by conservative safety boundaries. The team introduced blended switching with a safety check on intermediate commands, which cut transients to 4.2° with no envelope exceedances. They replaced fixed boundaries with pre-computed reachability tables indexed by flight state, reducing unnecessary switches to 0.8 per flight hour. Hardware-in-the-loop tests on the flight computer ran the monitor in 3.6 ms. Turbulence tests beyond the learned controller's training conditions produced no exceedances. Extending monitors to flight-path and airspace limits was planned for 2023.")

ov(P, 2023, "In 2023 the run-time assurance project extended its monitors from flight control to flight-path and airspace constraints. An uncrewed aircraft sharing airspace must stay inside geofences and keep minimum separation from other traffic, even if a learned component misbehaves. In 2022 the team had met attitude-level targets; the new challenge was computing safe flight-path boundaries in real time with wind. They developed reachable-set approximations for three-dimensional paths with wind up to 15 m/s. In 10,000 simulated flights with geofence and separation constraints, no breaches occurred, and computation took 14 ms against a 20 ms budget. Monitor conservatism in strong wind caused some early interventions. Flight trials in segregated airspace were planned for 2024.")
aif(P, 2023, PB,
    "Computer science and control engineering: run-time assurance - real-time reachability monitoring of geofence and separation constraints for uncrewed aircraft",
    "Continuing project; 2023 phase January-December 2023 (flight-path and airspace constraints).",
    [BA, PR, OO],
    ["By December 2022 Arkwell's attitude-level monitor achieved 4.2° switching transients, 0.8 unnecessary switches per hour and 3.6 ms computation in hardware-in-the-loop tests.",
     "Monitors only covered flight-control envelopes, not geofences or separation from other aircraft.",
     "Geofencing in commercial drones uses simple boundary checks that do not account for vehicle dynamics or wind.",
     "Published reachability methods for path-level safety were computed offline or for simple vehicle models.",
     "Wind changes reachable sets substantially; a gust can carry an aircraft across a boundary if intervention is late."],
    ["No geofence or separation breaches in at least 10,000 simulated flights with wind up to 15 m/s.",
     "Path-level monitor computation within 20 ms.",
     "Early (unnecessary) interventions at or below 2 per flight hour.",
     "Real-time dynamics-aware airspace monitoring would extend published run-time assurance."],
    [("Whether 3D reachable sets with wind can be approximated fast enough for on-board use.", "Exact computation is too slow; the safety of approximations was unknown."),
     ("Whether monitors at two levels (attitude and path) interact safely.", "Two monitors might demand conflicting actions."),
     ("How conservative the path monitor must be in strong wind.", "Uncertain wind estimates force larger margins.")],
    [("January 2023", "Developed zonotope-based reachable-set approximations.", "Computation 41 ms."),
     ("March 2023", "Pre-computed wind-indexed reachable tubes.", "Computation 14 ms."),
     ("May 2023", "Defined arbitration between attitude and path monitors.", "No conflicting commands in 5,000 runs."),
     ("July 2023", "Ran 10,000 flights with geofences and moving intruders.", "No breaches."),
     ("September 2023", "Measured early interventions.", "3.1 per hour in wind above 12 m/s."),
     ("November 2023", "Added wind-estimate confidence to margin sizing.", "1.7 per hour.")],
    ["Path-level monitoring met safety (no breaches), timing (14 ms) and intervention (1.7 per hour) targets in simulation.",
     "Open for 2024: flight trials to test monitors on a real aircraft, especially in turbulence.",
     "R&D boundary: simulation only.",
     "Arbitration design documented."],
    "2023: use 'reachable sets', 'geofence', 'separation minima', 'run-time assurance'. Avoid 'agentic', 'GenAI' and 'LLM'.")

ov(P, 2024, "In 2024 the run-time assurance monitors flew for the first time, on the 25 kg research aircraft in segregated airspace at Saltfleet Ness. In 2023 the attitude- and path-level monitors had met all targets in simulation. Over 120 flight hours, the monitors prevented every planned envelope and geofence test violation, with no actual exceedances. In real turbulence, however, the monitors were more conservative than expected: unnecessary interventions reached 2.1 per flight hour, mostly because the aircraft's onboard estimate of disturbances was noisy. The team added an adaptive estimate of disturbance bounds, which reduced unnecessary interventions to 0.6 per hour in later flights. Preparing certification evidence for the monitors was the main work planned for 2025.")
aif(P, 2024, PB,
    "Computer science and control engineering: run-time assurance - flight validation and adaptive disturbance bounding for monitors of learned flight control in uncrewed aircraft",
    "Continuing project; 2024 phase January-December 2024 (flight trials).",
    [BA, PR, OO, "Flight-test team at Saltfleet Ness"],
    ["By December 2023 the attitude and path monitors met all targets in 10,000 simulated flights: no breaches, 14 ms computation and 1.7 unnecessary interventions per hour.",
     "No flight data existed; simulation turbulence models may not represent real conditions.",
     "Published flight tests of run-time assurance were few and used simple controllers.",
     "Disturbance estimation on small aircraft is noisy because of low-cost sensors.",
     "Arkwell's 25 kg research aircraft had flown with the learned controller only in limited envelope tests."],
    ["No envelope or geofence exceedances across at least 100 flight hours including planned violation tests.",
     "Unnecessary interventions at or below 1 per flight hour in real turbulence.",
     "Monitor timing within budget on flight hardware throughout.",
     "Flight validation with these results would extend published run-time assurance."],
    [("Whether simulation results transfer to real flight.", "Real sensors, turbulence and delays differ from models."),
     ("Whether noisy disturbance estimates make monitors too conservative.", "The size of the effect in real air was unknown."),
     ("Whether an adaptive disturbance bound remains safe.", "Adapting bounds could under-estimate rare gusts.")],
    [("February 2024", "First flights with monitors active.", "Monitors operated correctly; 12 flight hours."),
     ("April 2024", "Planned envelope and geofence violation tests.", "All 46 test violations prevented; no exceedances."),
     ("June 2024", "Measured unnecessary interventions in turbulence.", "2.1 per hour."),
     ("August 2024", "Added adaptive disturbance-bound estimator with conservative floor.", "Simulation showed no breaches with bound floor."),
     ("October 2024", "Further flights with adaptive bounds.", "Unnecessary interventions 0.6 per hour; no exceedances."),
     ("December 2024", "Completed 120 flight hours.", "No exceedances across the campaign.")],
    ["Flight trials confirmed safety (no exceedances in 120 hours) and, with adaptive bounds, 0.6 unnecessary interventions per hour.",
     "Open for 2025: assurance case and certification evidence for the monitors.",
     "R&D boundary: research aircraft only.",
     "Flight data documented."],
    "2024: use 'flight trials', 'segregated airspace', 'disturbance bounds'. Avoid 'agentic AI', 'LLM' and 'GenAI'.")

ov(P, 2025, "In 2025 the run-time assurance project focused on producing evidence that a regulator could accept. Flight trials in 2024 had shown the monitors prevented all test violations over 120 flight hours. The team now needed to show that the monitor software itself is correct. They formally specified 46 monitor properties and proved them for the implementation with formal verification tools. One counterexample was found: a sensor-dropout case where the monitor used stale data. This was fixed and re-proved. Structural coverage testing of the monitor code was completed. The assurance case was structured around published industry standards for run-time assurance and discussed with the regulator in pre-application meetings. Feedback on residual-risk arguments continues into 2026.")
aif(P, 2025, PB,
    "Computer science: formal methods and safety assurance - verified implementation and assurance case for run-time monitors of learned flight control",
    "Continuing project; 2025 phase January-December 2025 (formal verification and assurance case).",
    [PR, BA, OO],
    ["In 2024 flight trials, monitors prevented all 46 planned test violations with no exceedances over 120 flight hours.",
     "Adaptive disturbance bounds reduced unnecessary interventions to 0.6 per flight hour.",
     "Monitor code had been tested but not formally verified.",
     "Published industry standard practices for run-time assurance describe architecture but leave open how to show the monitor itself is correct to the level regulators expect for safety-critical software.",
     "Formal verification of control software had been published for small examples; full monitors with reachability tables had not been verified."],
    ["Formal proof of all specified monitor safety properties for the implementation.",
     "Full structural coverage of monitor code.",
     "An assurance case reviewed by the regulator in pre-application engagement.",
     "A verified run-time assurance monitor with regulator-reviewed evidence would advance the published state of practice."],
    [("Whether properties involving pre-computed reachability tables can be proved with available tools.", "Tables are large; proofs may not scale."),
     ("Whether verification will find defects not seen in testing.", "Unknown until done."),
     ("What evidence the regulator will accept for learned-controller containment.", "Regulatory guidance was still in development.")],
    [("January 2025", "Specified 46 monitor properties.", "Properties reviewed by safety team."),
     ("March 2025", "Proved 41 properties; table-lookup properties timed out.", "Restructured table proofs into regions."),
     ("May 2025", "Completed proofs except one.", "Counterexample: stale data after sensor dropout."),
     ("June 2025", "Fixed stale-data handling and re-proved.", "All 46 properties proved."),
     ("August 2025", "Structural coverage testing.", "100% coverage of monitor code."),
     ("October 2025", "Pre-application meeting with regulator.", "Feedback on residual-risk arguments.")],
    ["All 46 monitor properties proved and one real defect found and fixed; full structural coverage achieved.",
     "The assurance case is under regulator review; residual-risk arguments continue into 2026.",
     "R&D boundary: research and assurance method development; no product certification activity.",
     "Self-funded; not performed under a customer contract."],
    "2025: use 'formal verification', 'assurance case', 'structural coverage'. 'Agentic' is not relevant here; avoid unsupported 'AI' claims.")

# ---------------- ARK-2021-004 DAA ----------------
P = "ARK-2021-004"
ov(P, 2021, "This new project develops detect-and-avoid for uncrewed aircraft sharing airspace with crewed traffic. Aircraft with transponders or ADS-B can be seen cooperatively, but many light aircraft, gliders and other drones carry none. Published minimum performance standards for detect-and-avoid in larger uncrewed aircraft assume a dedicated air-to-air radar too heavy for small platforms. In 2021 the autonomy team studied which lightweight sensors could detect non-cooperative aircraft early enough to keep well clear. Camera tests against a cooperating light aircraft gave detection at about 1.2 km against the sky, but much less against ground clutter. Analysis showed about 3 km is needed at typical closing speeds. Fusing cameras with a small radar was selected for 2022.")
ov(P, 2022, "In 2022 the detect-and-avoid project fused a small radar with cameras to detect aircraft that carry no transponder. In 2021 cameras alone detected a light aircraft at about 1.2 km against the sky, short of the roughly 3 km needed. Radar measures range well but has poor angular accuracy at small size; cameras give good angles but limited range. A fused tracker using a laboratory radar from the Radar and RF team and two cameras detected the light aircraft at 2.4 km in ground tests and early flights. False tracks from birds and ground clutter were the main problem. Alerting logic to decide when to warn and manoeuvre was the next step, planned for 2023.")
ov(P, 2023, "In 2023 the detect-and-avoid project developed alerting logic: rules that decide when the uncrewed aircraft should warn its remote pilot or manoeuvre to keep well clear of another aircraft. Alerts too late raise collision risk; alerts too early produce nuisance alerts that erode trust and waste flight time. Using simulated encounter sets built from national traffic data, the team tuned alerting thresholds that account for sensor uncertainty in the 2022 radar and camera tracker. Nuisance alerts fell from 18% to 6% while estimated collision risk fell to 0.06 of the unequipped value, close to the 0.05 target. The new low-cost radar from ARK-2023-005 was integrated. Flight encounters with crewed aircraft were planned for 2024.")
aif(P, 2024, PB,
    "Computer science and electronic engineering: sensor fusion and decision logic - non-cooperative detect-and-avoid for small uncrewed aircraft in shared airspace",
    "Continuing project; 2024 phase January-December 2024 (flight encounters with crewed aircraft).",
    [BA, QU, PR, OO],
    ["By December 2023 Arkwell's radar and camera tracker detected a light aircraft at 2.4 km in early tests, and alerting logic gave 6% nuisance alerts in simulation.",
     "Simulated collision risk with the system was 0.06 of the unequipped value, against a target of 0.05.",
     "The low-cost radar from ARK-2023-005 had been integrated but not flown in encounters.",
     "Published detect-and-avoid standards (2017 onward) covered larger uncrewed aircraft with dedicated air-to-air radar; small platforms had no accepted solution for non-cooperative intruders.",
     "Camera detection range depends strongly on background (sky against ground) and lighting.",
     "Overtaking encounters (intruder from behind) are hard because forward-looking sensors cannot see them."],
    ["Detection of a light aircraft at 3 km or more in head-on and crossing encounters.",
     "Well-clear maintained in at least 95% of flight encounters.",
     "Nuisance alerts at or below 8% in flight.",
     "Collision risk at or below 0.05 of unequipped in simulation updated with flight data.",
     "This would be a new capability for small uncrewed aircraft in mixed airspace."],
    [("Whether simulated detection and alerting performance holds in real encounters.", "Real backgrounds, lighting and aircraft differ from simulation."),
     ("Whether overtaking encounters can be handled with forward-looking sensors.", "Coverage limits might make some geometries unsolvable."),
     ("Whether flight data change the estimated collision risk.", "Sensor error models from flight could differ from assumed models.")],
    [("February 2024", "Integrated radar and cameras on the research aircraft.", "Ground checks complete."),
     ("April 2024", "First 20 encounters with a crewed light aircraft (head-on and crossing).", "Detection 3.1 km head-on, 2.6 km crossing."),
     ("June 2024", "24 further encounters including overtaking.", "Overtaking detection only 1.4 km; 3 losses of well-clear, all overtaking."),
     ("August 2024", "Final 20 encounters with varied lighting.", "Well-clear in 61 of 64 encounters overall; nuisance alerts 7%."),
     ("October 2024", "Updated sensor error models from flight data.", "Simulated collision risk 0.06."),
     ("December 2024", "Studied rear coverage options.", "Second radar facing aft selected for 2025.")],
    ["Head-on detection (3.1 km) and nuisance alerts (7%) met targets; well-clear was kept in 61 of 64 encounters (95.3%).",
     "Overtaking encounters and collision risk (0.06 against 0.05) remain open for 2025.",
     "R&D boundary: research aircraft only.",
     "Encounter data documented."],
    "2024: use 'detect-and-avoid', 'well clear', 'non-cooperative', 'nuisance alert', 'sensor fusion'. Avoid 'agentic AI' and 'LLM'.")
ov(P, 2024, "In 2024 the detect-and-avoid project ran 64 flight encounters between its research aircraft and a crewed light aircraft at Saltfleet Ness. The fused radar and camera system, now using the low-cost radar from ARK-2023-005, detected the intruder at 3.1 km head-on and 2.6 km in crossing encounters. Well-clear was maintained in 61 of 64 encounters, and nuisance alerts were 7%. All three losses of well-clear were overtaking encounters, where the intruder approached from behind and was detected only at 1.4 km because the sensors face forward. Updating simulation with flight-measured sensor errors gave a collision risk of 0.06 of the unequipped value against a target of 0.05. Rear coverage was planned for 2025.")
ov(P, 2025, "In 2025 the detect-and-avoid project addressed the overtaking encounters that caused all three losses of well-clear in 2024, and encounters with more than one intruder. An aft-facing low-cost radar was added, and the alerting logic was extended to resolve conflicts with two or three intruders at once without manoeuvring towards another aircraft. In 40 flight encounters with two crewed aircraft, well-clear was kept in 38. Overtaking detection improved to 2.7 km. Simulation using flight-measured sensor errors gave a collision risk of 0.04 of the unequipped value, meeting the 0.05 target. The remaining issue is multi-intruder encounters at low altitude with ground clutter. The work is self-funded and not performed for a customer.")
aif(P, 2025, PB,
    "Computer science and electronic engineering: sensor fusion and decision logic - multi-intruder and full-coverage detect-and-avoid for small uncrewed aircraft",
    "Continuing project; 2025 phase January-December 2025 (rear coverage and multi-intruder logic).",
    [BA, QU, PR, OO],
    ["In 2024 flight encounters, the system kept well-clear in 61 of 64 encounters; all 3 losses were overtaking encounters with detection at only 1.4 km.",
     "Head-on detection was 3.1 km and crossing 2.6 km; nuisance alerts 7%.",
     "Simulated collision risk with flight-derived sensor models was 0.06 of unequipped against a 0.05 target.",
     "Alerting logic handled one intruder at a time.",
     "Published detect-and-avoid logic for multiple intruders was designed for larger aircraft with better sensors and manoeuvrability."],
    ["Overtaking detection at 2.5 km or more.",
     "Well-clear in at least 95% of multi-intruder flight encounters.",
     "Collision risk at or below 0.05 of unequipped.",
     "Robust multi-intruder decision logic for small aircraft would extend published methods."],
    [("Whether an aft radar can give adequate rear coverage within mass and power limits.", "Small radars have limited range; mounting effects were unknown."),
     ("Whether manoeuvres to avoid one intruder can be chosen without creating conflict with another.", "Multi-intruder geometry creates conflicting constraints."),
     ("Whether collision risk can meet target with real sensor error models.", "Flight data could reveal new error modes.")],
    [("January 2025", "Installed aft-facing radar.", "Ground tests: 2.8 km range to light aircraft."),
     ("March 2025", "Extended logic for 2-3 intruders using joint manoeuvre evaluation.", "Simulation: well-clear 98%."),
     ("May 2025", "Overtaking flight encounters.", "Detection 2.7 km; well-clear in 12 of 12."),
     ("July 2025", "Two-intruder flight encounters.", "Well-clear in 26 of 28."),
     ("September 2025", "Updated collision-risk simulation with new sensor models.", "Risk 0.04 of unequipped."),
     ("November 2025", "Analysed two multi-intruder losses.", "Both at low altitude with ground clutter; carried to 2026.")],
    ["Rear coverage and multi-intruder logic met targets: overtaking detection 2.7 km, well-clear 38 of 40 (95%), collision risk 0.04.",
     "Low-altitude multi-intruder encounters in clutter remain open into 2026.",
     "R&D boundary: research aircraft only.",
     "Self-funded; not performed under a customer contract."],
    "2025: use 'detect-and-avoid', 'well clear', 'multi-intruder'. 'Agentic AI' is not relevant; avoid it.")

# ---------------- ARK-2022-004 intrusion detection ----------------
P = "ARK-2022-004"
ov(P, 2022, "This project follows the avionics bus anomaly detection work (ARK-2017-003) onto switched avionics Ethernet networks, which carry far more traffic than older buses. The earlier detector examined messages one at a time and could miss anomalies that unfold over several steps. In 2022 the team tested whether transformer-based sequence models, then new in network analysis, could detect multi-step anomalies better. On recorded network traffic with injected test sequences, a transformer model detected 91% of multi-step anomalies, against 64% for the per-message approach. But the model's latency was about 40 ms per window, far too slow for the target network hardware, and its memory use was high. Making the model fast and small enough was the 2023 work.")
ov(P, 2023, "In 2023 the avionics network intrusion detection project worked to make its transformer-based detector fast enough for certifiable network hardware. In 2022 the model detected 91% of multi-step anomalies but took about 40 ms per traffic window. The team compared sparse and linear attention variants that reduce computation, along with smaller models trained to copy the larger one. A linear-attention model reached 6 ms per window with 89% detection, inside the 10 ms budget, and fitted in available memory. The remaining issue was false alarms when the network configuration changed legitimately, for example after a software update to one unit. Robustness to configuration changes became the 2024 focus.")
ov(P, 2024, "In 2024 the avionics network intrusion detection project addressed false alarms caused by legitimate configuration changes. The 2023 linear-attention model met timing targets with 89% detection, but when a unit's software or network schedule changed, false alarms rose sharply until the model was retrained. The team developed a method that uses the network's own configuration tables, which describe expected traffic, as an additional input, so the model can adjust when configuration changes are declared. Across 12 planned reconfigurations, false alarms after changes fell by 85%, with detection unchanged. Undeclared changes still caused alarms, which is the intended behaviour. Final validation on a representative network rig was planned for 2025.")
ov(P, 2025, "2025 was the final year of the avionics Ethernet intrusion detection project. In 2024 the detector, a linear-attention sequence model using configuration tables as input, met timing targets and handled declared configuration changes without excess false alarms. In 2025 it was validated on a representative avionics network rig with full traffic loads, sensor dropouts and injected multi-step anomalies. Detection was 90% for multi-step anomalies, latency 6 ms per window, and false alarms 0.3 per operating hour. R&D ended in July 2025 when latency and false-alarm targets were met. Integration into products is excluded from the claim. The work was self-funded and is not performed under a customer contract.")

# ---------------- ARK-2022-006 landing perception ----------------
P = "ARK-2022-006"
ov(P, 2022, "This project develops runway perception for uncrewed aircraft landing in poor visibility, such as fog, rain and low light. Uncrewed aircraft at smaller airfields often lack instrument landing systems and rely on satellite navigation and cameras, but cameras fail in poor visibility. In 2022 the autonomy team fused visible-band cameras with long-wave infrared cameras to detect the runway and estimate the aircraft's position relative to it. On recorded approaches, fusion detected the runway at 1.6 km in clear weather and 0.9 km in moderate fog, against 0.4 km for visible cameras alone in fog. The system could not yet tell when its own estimates were unreliable, which is essential for safe landing. Uncertainty estimation was planned for 2023.")
ov(P, 2023, "In 2023 the landing perception project addressed a key safety need: knowing when perception cannot be trusted. The 2022 camera and infrared fusion detected runways at 0.9 km in moderate fog, but gave no reliable measure of its own confidence. The team compared ensemble methods, which train several networks and measure disagreement, and evidential methods, which output confidence directly. Evaluated on held-out weather conditions, ensembles gave better-calibrated confidence: when the system reported high confidence, position errors stayed within 3 m in 97% of cases. Ensembles were, however, too computationally expensive for the flight computer. Adding radar to extend range in fog, and reducing computation, were planned for 2024.")
ov(P, 2024, "In 2024 the landing perception project added radar to its camera and infrared fusion, to extend runway detection range in fog. Radar penetrates fog well but gives a coarse picture of the runway. The team trained the fusion network to use radar returns from runway edges and approach structures alongside images. In dense fog, detection range improved from 0.5 km to 1.1 km. Uncertainty estimation from 2023 was retained, with a smaller ensemble that shares most computation, cutting cost by 60%. Some false runway detections occurred at airfields with parallel taxiways. Flight trials in poor visibility were planned for 2025, together with deterministic inference work from ARK-2024-001.")
ov(P, 2025, "In 2025 the landing perception project validated its camera, infrared and radar fusion in flight in poor visibility. The 2024 system detected runways at 1.1 km in dense fog in recorded data, but had not been flown in such conditions. Flight trials on the research aircraft covered fog, rain and night approaches at two airfields. Runway detection was reliable at 1.0 km in fog, and when the system reported high confidence, position errors were within 3 m in 96% of cases. False detections at a parallel taxiway, seen in 2024, were reduced with a runway-geometry check. Running the networks with bounded timing on certifiable hardware (ARK-2024-001) remains the main open step into 2026.")

# ---------------- ARK-2023-002 PQC ----------------
P = "ARK-2023-002"
ov(P, 2023, "This new project seeks post-quantum authentication for air-ground data links. Future quantum computers could break the public-key cryptography used to set up secure sessions, and aviation equipment stays in service for decades, so links designed now must resist that threat. Draft post-quantum standards were published in August 2023. Their signatures and keys are far larger than current ones: a few hundred to a few thousand bytes, against a link message capacity of about 220 characters. In 2023 the avionics team evaluated the candidate schemes against the link built in ARK-2019-005. The most compact scheme needed signatures split over four messages, and session set-up took 3.2 seconds against a 2-second target. Reducing that was the 2024 work.")
aif(P, 2024, PA,
    "Computer science: applied cryptography - post-quantum authentication and key establishment over low-bandwidth air-ground data links",
    "Continuing project; 2024 phase January-December 2024 (aggregated and fragmented schemes).",
    [SOL, OO, "Hallambridge secure data-link team"],
    ["Arkwell's 2021 data-link authentication (ARK-2019-005) adds 8 characters per message but relies on classical key establishment.",
     "Draft post-quantum standards were published in August 2023 and finalised in August 2024 (a lattice-based key-establishment mechanism and lattice- and hash-based signature schemes).",
     "Post-quantum signatures range from about 660 bytes (the most compact lattice scheme) to several kilobytes; key-establishment ciphertexts are about 1,100 bytes.",
     "The air-ground link carries messages of about 220 characters, with regular message loss.",
     "In 2023 Arkwell's best approach split a signature over four messages; session set-up took 3.2 s against a 2 s target.",
     "Published post-quantum work focused on internet protocols with large packets, not narrowband aviation links."],
    ["Post-quantum session set-up within 2 s.",
     "Tolerance of at least 10% message loss during set-up.",
     "Per-message overhead after set-up no more than in the 2021 scheme.",
     "This would extend post-quantum protocols to a link class not covered in published work."],
    [("Whether set-up messages can be compressed or aggregated to fit 2 s.", "Fragment count and link timing interact; the minimum achievable was unknown."),
     ("Whether a hybrid of classical and post-quantum methods is needed and affordable.", "Hybrid schemes add size; the trade-off was unknown."),
     ("How to recover from lost fragments without restarting set-up.", "Restarting doubles set-up time.")],
    [("January 2024", "Evaluated key-establishment-first design using a post-quantum key mechanism.", "Ciphertext needs 5 fragments; set-up 3.6 s."),
     ("March 2024", "Moved signature verification to ground infrastructure and pre-distributed certificates.", "Set-up 2.4 s."),
     ("May 2024", "Compressed fragment headers and aggregated acknowledgements.", "Set-up 1.9 s."),
     ("August 2024", "Updated to final standards published in August.", "No change in sizes; set-up 1.9 s."),
     ("October 2024", "Added fragment-level retransmission.", "At 10% loss, set-up 2.3 s."),
     ("December 2024", "Added forward error correction on fragments.", "At 10% loss, set-up 1.95 s.")],
    ["Post-quantum session set-up achieved in 1.9 s (1.95 s at 10% loss) in lab tests.",
     "Open for 2025: flight validation with real loss patterns and key renewal.",
     "R&D boundary: lab development only.",
     "Protocol design documented."],
    "2024: use 'post-quantum cryptography', 'key encapsulation', 'lattice-based', 'fragmentation'. Avoid 'agentic', 'LLM' and 'GenAI'.")
ov(P, 2024, "In 2024 the post-quantum data-link project worked to make session set-up fit within 2 seconds. In 2023 the most compact post-quantum signature had to be split over four messages, and set-up took 3.2 seconds. The team redesigned the protocol around post-quantum key establishment, moved signature checking to ground infrastructure with pre-distributed certificates, and compressed fragment headers. Set-up time fell to 1.9 seconds. Final post-quantum standards published in August 2024 did not change message sizes. Fragment loss was the next issue: at 10% loss, retransmission pushed set-up to 2.3 seconds, and forward error correction brought it back to 1.95 seconds. Flight validation was planned for 2025.")
ov(P, 2025, "In 2025 the post-quantum data-link project validated its protocol in flight. In lab tests in 2024, post-quantum session set-up took 1.9 seconds, or 1.95 seconds with 10% message loss. In flight trials between a trials aircraft and ground stations, real message loss came in bursts, not randomly, which the 2024 error correction handled poorly. Interleaving fragments across time fixed this, bringing set-up under 2 seconds in 97% of trials. Key renewal during long flights worked without interrupting traffic. Fragment authentication was tested against deliberately altered and replayed fragments, which were all rejected. Standards-body engagement on adopting the approach continues. The work is self-funded and not performed under a customer contract.")
aif(P, 2025, PA,
    "Computer science: applied cryptography - flight validation of post-quantum authentication with burst-loss-tolerant fragmentation for air-ground data links",
    "Continuing project; 2025 phase January-December 2025 (flight validation).",
    [SOL, OO, "Hallambridge secure data-link team"],
    ["In 2024 lab tests, post-quantum session set-up took 1.9 s, and 1.95 s with 10% random message loss, using fragment-level forward error correction.",
     "Final post-quantum standards (August 2024) fixed key and signature sizes.",
     "Real link loss patterns had not been measured with the new protocol.",
     "Published post-quantum protocols assume internet-style loss and large packets.",
     "Key renewal during long flights had been designed but not tested."],
    ["Set-up within 2 s in at least 95% of flight trials.",
     "Key renewal without interrupting traffic.",
     "Rejection of all altered or replayed fragments.",
     "Flight-validated post-quantum protocols for narrowband aviation links would be new."],
    [("Whether error correction designed for random loss works with real burst loss.", "Burst patterns in flight were unknown."),
     ("Whether key renewal can run alongside traffic within bandwidth.", "Renewal messages compete with operational traffic."),
     ("Whether fragment authentication resists manipulation of individual fragments.", "Fragmenting creates new attack surfaces.")],
    [("February 2025", "First flights with the protocol.", "Set-up under 2 s in 84% of trials; losses came in bursts."),
     ("April 2025", "Added time interleaving of fragments.", "Set-up under 2 s in 97% of trials."),
     ("June 2025", "Tested key renewal during 6-hour flights.", "No traffic interruption."),
     ("August 2025", "Injected altered and replayed fragments.", "All 400 test fragments rejected."),
     ("October 2025", "Measured overhead after set-up.", "8 characters per message, unchanged from the 2021 scheme.")],
    ["Flight trials met targets: set-up under 2 s in 97% of trials, key renewal without interruption and all manipulated fragments rejected.",
     "Remaining work in 2026 concerns adapting to other link types.",
     "R&D boundary: trial equipment only; product integration excluded.",
     "Self-funded; not performed under a customer contract."],
    "2025: use 'post-quantum', 'burst loss', 'interleaving'. Avoid 'agentic' and unsupported 'AI' language.")

# ---------------- ARK-2024-001 deterministic inference ----------------
P = "ARK-2024-001"
ov(P, 2025, "This project seeks neural-network inference with bounded, repeatable timing on certifiable avionics processors, so learned perception can be used in certified systems. Inference on embedded graphics processors varies with memory contention and cannot be bounded for certification. In 2024 the team used static scheduling and quantised kernels on a multicore avionics processor, applying the interference-bounding methods from ARK-2016-008, and achieved worst-case timing within 15% of average. In 2025 they applied the method to the landing perception networks from ARK-2022-006. Meeting the timing bound required more aggressive quantisation, which reduced runway position accuracy by about 8% until quantisation-aware retraining recovered most of the loss. Validation with the full perception pipeline continues into 2026.")

ov("ARK-2017-003", 2020, "In 2020 the avionics bus anomaly detection project moved its detector from workstation to certifiable avionics hardware. The 2019 flight-phase-aware model reached 94% detection with 0.3 false alarms per flight hour, but it was 1.2 MB in size, used floating-point arithmetic and had no bounded execution time. Avionics processors for this function allow about 256 kB and require a provable worst case. The team pruned and distilled the model, converted it to 8-bit fixed-point arithmetic, and retrained it with quantisation in the loop, recovering detection to 93% at 180 kB. Restructuring the recurrent computation to a fixed number of steps bounded execution at 0.8 ms per message window. Much of the work was done remotely under COVID-19 restrictions. Flight trials followed in 2021.")

save("F")

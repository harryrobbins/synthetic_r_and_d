### 5.3 Programme TMS-P2: COLDSPINE

#### The ambition

COLDSPINE is Tarnwick's bespoke structural enclosure for a 62 kWh pack: one moulded, cutting-edge component that is at once the floor, the cooling plate and the carrier for ultra-thin propagation barriers. The programme ran from 4 November 2024 to the design freeze on 17 October 2025.

#### Where the market stood

The incumbent TM-400 enclosure is a welded 2 mm steel tray with a separate brazed aluminium cold plate and 3 mm module barriers, at a combined 55 kg and a 5.4 K spread at 2C charge in 35 °C ambient (TMS-LB-0201). Published work treats composite structure and cooling separately, and cold plate papers cover constant-width channels in metal. Supplier data on thin barriers (aerogel, mica, ceramic paper) report delays of 3 to 8 minutes at module level at 2 mm to 3 mm. We found no data on bonded composite-to-aluminium joints with a coolant path through -40 °C to 85 °C cycling.

#### The advance we sought

1. Enclosure and cooling mass of no more than 41 kg, at least 25% lighter than 55 kg.
2. Cell spread of no more than 3 K at 2C charge in 35 °C ambient, with flow no more than 8 L/min and drop no more than 40 kPa.
3. At least 20 minutes without propagation after forced runaway of a single cell, at module level, with barriers no thicker than 1.2 mm.
4. A composite-aluminium joint retaining IP67 and coolant tightness through 3,000 cycles from -40 °C to 85 °C and ISO 16750-3 random vibration.

#### The uncertainties

- **Barrier.** A barrier thin enough to fit a 1.2 mm gap and good enough to stop propagation also resists heat flow in normal charging. Whether both could be achieved, within the time and budget, was unknown.
- **Cooling channels.** Whether variable-width channels moulded into a composite floor could hold 3 K within 40 kPa was not predictable from available correlations.
- **Joint.** Whether a bonded and mechanically fixed composite-aluminium joint would keep its seal through 3,000 cycles, given creep and expansion mismatch, was uncertain.

#### Programme timeline

**Benchmark and materials screening (4 to 29 November 2024).** The incumbent was weighed and tested (TMS-LB-0201). Eleven candidate barrier materials were screened on a hot-plate rig at 800 °C at 1.0 mm to 1.5 mm; four were shortlisted (TMS-LB-0210, Harvey Lockwood and Brendan Koch).

**Cold plate CFD (2 to 20 December 2024).** Three channel topologies were simulated on cloud HPC with Calder Dynamics (TMS-SIM-21). Topology B was best, but 4.6 K and 52 kPa missed both limits.

**Cold plate C1 (6 to 31 January 2025).** A machined 24-sensor article of topology B gave a 4.1 K spread at 8 L/min (TMS-LB-0233). The CFD under-predicted edge-channel flow by 12%.

**Three-cell barrier tests (3 to 21 February 2025).** At Marlow Materials Testing, forced runaway of the centre cell of three showed barrier B1 (1.0 mm aerogel) failing at 6 minutes and B2 (1.2 mm mica-intumescent) at 11 minutes (TMS-TR-04).

**Cold plate C2 (3 to 28 March 2025).** Variable-width channels, narrower at the inlet, gave 3.4 K and 38 kPa (TMS-LB-0270), then 3.1 K with a manifold baffle.

**Joint coupons (1 to 30 April 2025).** Adhesive A1 lost its seal by creep at 900 cycles. A toughened adhesive (A2) with mechanical clinching passed 3,000 cycles with 78% peel retention, and passed random vibration (TMS-TR-09).

**Barrier B3 and module test (6 to 30 May 2025).** B3 (0.5 mm mica, 0.5 mm ceramic fibre, 0.2 mm phase-change layer) delivered 24 minutes without propagation at module level at Marlow (TMS-TR-14). It raised the cooling spread by 0.5 K to 3.6 K with C2 (TMS-LB-0301), later recovered by increasing the contact area at the plate.

**Full-pack build P1 (9 to 27 June 2025).** The first complete 62 kWh pack was assembled with the C2 floor and B3 barriers, to check fit, sealing and cooling behaviour at pack scale.

**Vent duct and floor refinement (30 June to 1 August 2025).** The vent duct was re-routed with a narrowed inlet and baffled plenum, and CFD on cloud HPC (TMS-SIM-33 to TMS-SIM-38) was used to refine gas flow at the module faces. The joint design was revised for the new floor moulding.

**Second pack P2 (18 August to 12 September 2025).** The refined pack was built and prepared for final characterisation.

**Final validation (15 September to 3 October 2025).** P2 was cycled 3,000 times between -40 °C and 85 °C in the climatic chamber and passed ISO 16750-3 vibration without loss of seal (TMS-TR-36). Spread at 2C charge was 2.8 K and enclosure and cooling mass 40.3 kg (TMS-TR-37, 2 October 2025).

**Close-out (6 to 17 October 2025).** The steering group reviewed results on 10 October 2025 (TMS-GOV-0012). Design freeze: 17 October 2025.

#### Outcome

Mass 40.3 kg (27% lighter), spread 2.8 K, pressure drop 37 kPa, 24 minutes without propagation at module level and a joint passing 3,000 cycles with IP67 retained. A patent application was filed on 3 October 2025.

#### Boundary: where the R&D ends

The programme starts on 4 November 2024 with benchmarking of the incumbent and ends at design freeze on 17 October 2025, once module-level containment, cooling, joint and mass targets had been demonstrated. R&D here is bounded by the advance sought. The following are commercial or routine activities that follow it and are not part of the programme or the claim: production tooling and mould commissioning, customer-specific homologation, pack-level abuse and certification testing carried out for customer approvals, customer demonstration packs, and marketing material.

### 5.4 Competent professionals

- **TMS-P1:** Dr Tomasz Wieczorek (PhD, power electronics and battery estimation, University of Ashworth, 2011; fourteen years in automotive battery management; eleven publications). He set test plans, reviewed every iteration and was present at the EMC measurement.
- **TMS-P2:** Dr Imran Qureshi (PhD, heat transfer, University of Calderbridge, 2013; twelve years in automotive thermal systems and composites). He wrote the test plans and signed the test reports.
- **Oversight:** Dr Rosalind Hartnell, Technical Director, at the monthly steering group.

In their judgement the uncertainties could not have been resolved by a competent professional without the work described.

### 5.5 The team

**TMS-P1:** Dr Wieczorek (S21), Ngozi Adebayo-Reid (S03), Priya Venkataraman (S05), Daniel Oyelaran (S06), Lucy Ferrier-Boyd (S12), Anil Chaudhary (S13), Hana Kowalczyk (S18), Ruth Anstey-Clarke (S30), technician Wesley Trimble (S11), and project managers Megan Ashdown (S07) and Rupert Gaunt (S22).

**TMS-P2:** Dr Qureshi (S19), Gareth Pryce-Hallam (S08), Elspeth Marchbanks (S16), Harvey Lockwood (S04), Joel Abernethy (S09), Mei-Ling Ashcroft (S23), Dominic Farrow (S24), Kwame Osei-Bonsu (S26), Nathaniel Pike (S27), technician Brendan Koch (S14), and project managers Isobel Thackeray (S25), Verity Calloway (S28) and Jasper Holloway (S29).

**Across both programmes:** Dr Hartnell (S01), project managers Callum Fairweather (S02), Sian Llewellyn-Moore (S15), Oliver Standish (S17) and Tessa Brightwell (S20), and Fatima Al-Nasser (S10) on simulation. The wider engineering team supported both programmes throughout, with the technical leads, project managers and technicians contributing to planning, supplier liaison, test preparation, data review and documentation as the programmes required.

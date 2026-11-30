### 5.3 Programme TMS-P2: COLDSPINE

#### The ambition

COLDSPINE is Tarnwick's custom structural enclosure for a 62 kWh pack. It is a single moulded, leading-edge part that works as the floor, the cooling plate and the holder for ultra-thin propagation barriers. The programme ran from 4 November 2024 until design freeze on 17 October 2025.

#### Where the market stood

The incumbent TM-400 enclosure combines a welded 2 mm steel tray, a brazed aluminium cold plate sitting apart from it and 3 mm module barriers. Together these weigh 55 kg and give a 5.4 K spread at 2C charge in 35 °C ambient (TMS-LB-0201). Published work handles composite structure and cooling as separate problems, and the cold plate papers describe channels of constant width in metal. Supplier figures for thin barriers (aerogel, mica, ceramic paper) show delays of 3 to 8 minutes at module level for 2 mm to 3 mm thicknesses. We could find nothing on bonded composite-to-aluminium joints that carry a coolant path through -40 °C to 85 °C cycling.

#### The advance we sought

1. Enclosure and cooling mass at or below 41 kg, a reduction of at least 25% from 55 kg.
2. Cell spread at or below 3 K at 2C charge in 35 °C ambient, with flow at or below 8 L/min and pressure drop at or below 40 kPa.
3. Module-level containment of at least 20 minutes after forced runaway of one cell, using barriers no more than 1.2 mm thick.
4. A composite-aluminium joint that keeps IP67 and coolant tightness through 3,000 cycles between -40 °C and 85 °C, and through ISO 16750-3 random vibration.

#### The uncertainties

- **Barrier.** A barrier thin enough for a 1.2 mm gap, yet good enough to halt propagation, also blocks heat flow during normal charging. Whether both could be met, in the time and budget, was not known.
- **Cooling channels.** No available correlation could say whether variable-width channels moulded into a composite floor would hold 3 K within 40 kPa.
- **Joint.** It was unclear whether a bonded and mechanically fixed composite-aluminium joint could stay sealed through 3,000 cycles, with creep and differing expansion to contend with.

#### Programme timeline

**Benchmark and materials screening (4 to 29 November 2024).** The incumbent was weighed and tested (TMS-LB-0201). Eleven candidate barrier materials, each 1.0 mm to 1.5 mm thick, went through hot-plate screening at 800 °C, and four made the shortlist (TMS-LB-0210, Harvey Lockwood and Brendan Koch).

**Cold plate CFD (2 to 20 December 2024).** Calder Dynamics simulated three channel layouts on cloud HPC (TMS-SIM-21). Layout B came out on top, though its 4.6 K and 52 kPa fell outside both limits.

**Cold plate C1 (6 to 31 January 2025).** A machined layout-B plate fitted with 24 sensors returned a 4.1 K spread at 8 L/min (TMS-LB-0233). The simulation had under-predicted flow in the edge channels by 12%.

**Three-cell barrier tests (3 to 21 February 2025).** At Marlow Materials Testing, forced runaway of the middle cell in a three-cell stack showed B1 (1.0 mm aerogel) failing at 6 minutes and B2 (1.2 mm mica-intumescent) failing at 11 minutes (TMS-TR-04).

**Cold plate C2 (3 to 28 March 2025).** Channels of varying width, narrowest at the inlet, produced 3.4 K and 38 kPa (TMS-LB-0270). A manifold baffle then brought the figure to 3.1 K.

**Joint coupons (1 to 30 April 2025).** Adhesive A1 leaked through creep by 900 cycles. A toughened adhesive, A2, combined with mechanical clinching survived 3,000 cycles with 78% peel retention and also passed random vibration (TMS-TR-09).

**Barrier B3 and module test (6 to 30 May 2025).** B3, built from 0.5 mm mica, 0.5 mm ceramic fibre and a 0.2 mm phase-change layer, held off propagation for 24 minutes at module level at Marlow (TMS-TR-14). Used with C2 it pushed the spread up 0.5 K to 3.6 K (TMS-LB-0301), a loss that was later won back by enlarging the contact area at the plate.

**Full-pack build P1 (9 to 27 June 2025).** The first complete 62 kWh pack, P1, went together with the C2 floor and B3 barriers. The build tested fit, sealing and cooling behaviour at full pack scale.

**Vent duct and floor refinement (30 June to 1 August 2025).** The vent duct was moved and given a narrower inlet and a baffled plenum. CFD on cloud HPC (TMS-SIM-33 to TMS-SIM-38) refined gas flow at the module faces. The joint design was also changed to suit the new floor moulding.

**Second pack P2 (18 August to 12 September 2025).** Pack P2, incorporating the refinements, was assembled and readied for final characterisation.

**Final validation (15 September to 3 October 2025).** In the climatic chamber, P2 went through 3,000 cycles between -40 °C and 85 °C and ISO 16750-3 vibration, and kept its seal (TMS-TR-36). At 2C charge the spread was 2.8 K, and enclosure plus cooling mass came to 40.3 kg (TMS-TR-37, 2 October 2025).

**Close-out (6 to 17 October 2025).** The steering group looked at the results on 10 October 2025 (TMS-GOV-0012), and design was frozen on 17 October 2025.

#### Outcome

Mass came to 40.3 kg, 27% lighter than the incumbent. Spread was 2.8 K, pressure drop 37 kPa, and the module held for 24 minutes without propagation. The joint passed 3,000 cycles with IP67 intact. A patent application followed on 3 October 2025.

#### Boundary: where the R&D ends

The programme begins on 4 November 2024 with benchmarking of the incumbent and closes at design freeze on 17 October 2025, after the module-level containment, cooling, joint and mass targets had been shown. The advance sought defines the R&D boundary. Excluded from both the programme and the claim are these commercial or routine activities that come later: production tooling and mould commissioning, customer-specific homologation, pack-level abuse and certification tests run for customer approvals, customer demonstration packs and marketing material.

### 5.4 Competent professionals

- **TMS-P1:** Dr Tomasz Wieczorek (PhD, power electronics and battery estimation, University of Ashworth, 2011; fourteen years in automotive battery management; eleven publications). He drew up the test plans, reviewed each iteration and attended the EMC measurement.
- **TMS-P2:** Dr Imran Qureshi (PhD, heat transfer, University of Calderbridge, 2013; twelve years in automotive thermal systems and composites). He drafted the test plans and signed off the test reports.
- **Oversight:** Dr Rosalind Hartnell, Technical Director, provided oversight through the monthly steering group.

In their view, a competent professional could not have resolved these uncertainties without the work described.

### 5.5 The team

**TMS-P1:** Dr Wieczorek (S21), Ngozi Adebayo-Reid (S03), Priya Venkataraman (S05), Daniel Oyelaran (S06), Lucy Ferrier-Boyd (S12), Anil Chaudhary (S13), Hana Kowalczyk (S18), Ruth Anstey-Clarke (S30), technician Wesley Trimble (S11), and project managers Megan Ashdown (S07) and Rupert Gaunt (S22).

**TMS-P2:** Dr Qureshi (S19), Gareth Pryce-Hallam (S08), Elspeth Marchbanks (S16), Harvey Lockwood (S04), Joel Abernethy (S09), Mei-Ling Ashcroft (S23), Dominic Farrow (S24), Kwame Osei-Bonsu (S26), Nathaniel Pike (S27), technician Brendan Koch (S14), and project managers Isobel Thackeray (S25), Verity Calloway (S28) and Jasper Holloway (S29).

**Across both programmes:** Dr Hartnell (S01), project managers Callum Fairweather (S02), Sian Llewellyn-Moore (S15), Oliver Standish (S17) and Tessa Brightwell (S20), and Fatima Al-Nasser (S10) on simulation. The wider engineering team gave ongoing support, and technical leads, project managers and technicians helped with planning, supplier contact, test preparation, data review and documentation wherever the programmes needed it.

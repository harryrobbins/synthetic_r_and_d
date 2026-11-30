### 5.3 Project TMS-P2 "COLDSPINE"

#### 5.3.1 Objective

1. To develop a structural enclosure for a 62 kWh pack in which the cooling plate is integral to the floor, the cell-to-cell barriers are 1.2 mm thick, and the whole is substantially lighter than the incumbent, while containing a single-cell thermal runaway for at least 20 minutes.
2. The project began on 4 November 2024 and the design was frozen on 17 October 2025.

#### 5.3.2 Baseline

1. The incumbent TM-400 enclosure comprises a welded 2 mm steel tray, a brazed aluminium cold plate bolted below the modules, and 3 mm barriers between modules. Combined mass is 55 kg. Measured cell temperature spread at 2C charge in 35 °C ambient is 5.4 K (TMS-LB-0201).
2. Published work on composite battery enclosures concerns either structure or cooling, not both in one part. Papers on cold plate channel design cover constant-width channels in metal. Supplier data on thin barriers (aerogel blanket, mica sheet, ceramic paper) report delays of 3 to 8 minutes at module level with 2 mm to 3 mm thickness.
3. We found no published data on propagation containment at pack scale for a composite-aluminium structure in which the vent path is part of the enclosure, nor on bonded joints between composite and aluminium sustained through -40 °C to 85 °C with a coolant path crossing the joint.

#### 5.3.3 Advance sought

1. Enclosure and cooling system mass of not more than 41 kg, a reduction of at least 25% from 55 kg.
2. Cell temperature spread of not more than 3 K at 2C charge, 35 °C ambient, coolant flow not above 8 L/min, pressure drop not above 40 kPa.
3. No cell-to-cell propagation for at least 20 minutes following forced runaway of one cell, at module level and at pack level, using barriers not thicker than 1.2 mm.
4. A composite-aluminium joint that maintains IP67 and coolant tightness through 3,000 cycles between -40 °C and 85 °C and ISO 16750-3 random vibration.

#### 5.3.4 Technical uncertainties

1. **U1: barrier.** A thin barrier that insulates well enough to stop propagation will also resist heat flow from the cells to the cold plate in normal charging. Whether a laminate of 1.2 mm could satisfy both, with a thermal conductivity in the through-plane direction low during a runaway but not so low in normal operation as to raise the cell temperature spread above 3 K, was not known.
2. **U2: cooling channels.** Whether channels moulded into a composite floor, of variable width to equalise cell temperatures, could meet the 3 K spread within 40 kPa was uncertain, since correlations do not cover this geometry.
3. **U3: joint.** Whether a composite-to-aluminium joint carrying both structural load and a coolant path would retain its seal over 3,000 thermal cycles, given adhesive creep and the mismatch between the expansion of composite and aluminium, was uncertain.
4. **U4: pack-scale containment.** Whether the combination of barrier, vent path and gas flow would contain propagation at pack scale could not be predicted from module-level tests, because venting gases and the pack's internal flow dominate heat transfer between modules at that scale.

#### 5.3.5 Method

1. CFD modelling (with an external consultancy, section 6.3) screened cold plate options. Physical tests then checked those predictions. Barrier materials were assessed with a hot-plate rig, then three-cell tests, then modules.
2. Pack-level containment testing requires a chamber able to absorb the energy and gases of a full 62 kWh pack and to analyse the gases released. The company does not own such a chamber. It used the facilities of Kellerhoff Test & Validation GmbH, Dortmund, Germany, an accredited testing laboratory, under a test plan written by the company's engineers and with the company's engineers directing and attending each test.

#### 5.3.6 Chronological work log

1. **4 to 29 November 2024: benchmark and materials screening.** The incumbent enclosure was weighed and thermally tested (TMS-LB-0201). Eleven candidate barrier materials were screened on a hot-plate rig at 800 °C for through-plane temperature rise at 1.0 mm to 1.5 mm thickness (TMS-LB-0210, Harvey Lockwood and Brendan Koch). Four were short-listed.
2. **2 to 20 December 2024: cold plate CFD.** Three channel topologies were simulated on cloud HPC with consultants from Calder Dynamics (TMS-SIM-21). The best, topology B, gave 4.6 K spread but 52 kPa drop, outside both limits.
3. **6 to 31 January 2025: cold plate C1.** A machined aluminium test article of topology B, instrumented with 24 sensors, was tested on the bench (TMS-LB-0233). Spread was 4.1 K at 8 L/min. Comparison with CFD showed the model under-predicted the edge-channel flow by 12%.
4. **3 to 21 February 2025: barrier tests, three-cell.** At Marlow Materials Testing (UK), a forced runaway was induced in the centre of three cells separated by barriers. Barrier B1 (1.0 mm aerogel) failed at 6 minutes; B2 (mica and intumescent laminate, 1.2 mm) at 11 minutes (TMS-TR-04).
5. **3 to 28 March 2025: cold plate C2.** Variable-width channels, narrower at the inlet, were introduced. Spread 3.4 K, drop 38 kPa: within the pressure target but not yet within 3 K (TMS-LB-0270). The spread was reduced to 3.1 K by adding a manifold baffle.
6. **1 to 30 April 2025: joint coupon tests.** Adhesive A1 failed by creep and loss of seal at 900 cycles. A hybrid of a toughened adhesive (A2) and mechanical clinching passed 3,000 cycles on coupons, with a 40 N/mm peel retention of 78% (TMS-TR-09). Random vibration on coupons passed.
7. **6 to 30 May 2025: barrier B3 and module test.** B3 combined 0.5 mm mica, 0.5 mm ceramic fibre and a 0.2 mm phase-change layer. At module level at Marlow, no propagation occurred for 24 minutes (TMS-TR-14). Its effect on normal cooling was a 0.5 K higher spread, giving 3.6 K with C2 (TMS-LB-0301); resolved later by increasing the contact area at the plate.
8. **9 to 27 June 2025: first pack-level campaign.** A complete 62 kWh pack (prototype P1) with C2 floor, B3 barriers and the first vent duct design was taken to Kellerhoff. A single cell in module 3 was driven into runaway by controlled heating. The reaction propagated to module 4 at 17 minutes through the vent path, and the vent gas flow carried heat across the barrier. Gas analysis recorded hydrogen and hydrocarbons in the vent stream and peak temperatures in the duct (TMS-TR-31 to TMS-TR-33). The total cost of the campaign, including instrumentation, sample transport and the laboratory fee, was £142,600.
9. **30 June to 1 August 2025: redesign of the vent path.** Using the gas data, the team re-routed the duct, narrowed its inlet and added a baffled plenum. CFD runs on cloud HPC (TMS-SIM-33 to TMS-SIM-38) predicted gas temperature at the module 4 face would fall by 180 K. The joint design was revised for the new floor moulding, and a second pack (P2) was built.
10. **18 August to 12 September 2025: second pack-level campaign.** At Kellerhoff, forced runaway of the same cell in P2 produced no propagation for 31 minutes. Gas analysis was repeated, and temperatures in module 4 remained below 90 °C. A second test with a runaway in module 1 behaved similarly (TMS-TR-34, TMS-TR-35). Campaign cost £131,900, with the gas-analysis and instrumentation hire of £26,600 for the two campaigns, invoiced separately.
11. **15 September to 3 October 2025: final pack and cooling.** P2 was cycled between -40 °C and 85 °C for 3,000 cycles in the climatic chamber and passed ISO 16750-3 vibration without loss of seal (TMS-TR-36). The spread at 2C charge was 2.8 K and the enclosure and cooling system mass 40.3 kg (TMS-TR-37, 2 October 2025).
12. **6 to 17 October 2025: close-out.** The technical steering group reviewed the results on 10 October 2025 (TMS-GOV-0012). Design freeze was on 17 October 2025.

#### 5.3.7 Outcome

1. Mass 40.3 kg (27% lower), spread 2.8 K, pressure drop 37 kPa, no propagation for 31 minutes at pack level, joint passing 3,000 cycles with IP67 retained.
2. The key finding was that propagation at pack level was determined by the vent path, which module testing did not predict. The design has been captured in an internal design rule and is the subject of a patent application filed on 3 October 2025.

#### 5.3.8 Boundaries

1. Start: 4 November 2024 with benchmarking of the incumbent. Preparatory supplier work before that date is excluded.
2. End: 17 October 2025, design freeze. After that the work is production tooling, customer-specific homologation and mould commissioning, which are not claimed.
3. Included in the project: the pack-level forced-runaway campaigns, because they tested the advance directly (U4) and gave the data on which the vent redesign was based.
4. Excluded: customer demonstration packs, brochure and marketing material, and the general cost of operating the test laboratory.

### 5.4 Competent professionals

1. TMS-P1 was directed by Dr Tomasz Wieczorek, who holds a PhD in power electronics and battery estimation (University of Ashworth, 2011). He has fourteen years' experience in automotive battery management systems and eleven publications. He set the test plans, reviewed each iteration and was present at the EMC measurement.
2. TMS-P2 was directed by Dr Imran Qureshi, who holds a PhD in heat transfer (University of Calderbridge, 2013) and has twelve years' experience in automotive thermal systems and composite structures. He wrote the pack-level test plans, attended both campaigns in Dortmund, and signed the test reports.
3. Dr Rosalind Hartnell, Technical Director, reviewed both projects at the monthly steering meetings.
4. Each is a competent professional in the relevant field within the meaning of the Guidelines. In their judgement, the uncertainties set out in this section could not have been resolved by a competent professional without the work described.

### 5.5 Team involvement

1. TMS-P1: Dr Wieczorek (S21), Ngozi Adebayo-Reid (S03), Priya Venkataraman (S05), Daniel Oyelaran (S06), Lucy Ferrier-Boyd (S12), Anil Chaudhary (S13), Hana Kowalczyk (S18), Ruth Anstey-Clarke (S30) and the technician Wesley Trimble (S11), with Megan Ashdown (S07) and Rupert Gaunt (S22) as project managers who also owned the HIL and demonstrator work packages.
2. TMS-P2: Dr Qureshi (S19), Gareth Pryce-Hallam (S08), Elspeth Marchbanks (S16), Harvey Lockwood (S04), Joel Abernethy (S09), Mei-Ling Ashcroft (S23), Dominic Farrow (S24), Kwame Osei-Bonsu (S26), Nathaniel Pike (S27) and the technician Brendan Koch (S14), with Isobel Thackeray (S25), Verity Calloway (S28) and Jasper Holloway (S29) as project managers owning test-campaign and supplier work packages.
3. Dr Hartnell (S01) and project managers Callum Fairweather (S02), Sian Llewellyn-Moore (S15), Oliver Standish (S17) and Tessa Brightwell (S20) gave part-time direction across both projects. Fatima Al-Nasser (S10) supported simulation on both.

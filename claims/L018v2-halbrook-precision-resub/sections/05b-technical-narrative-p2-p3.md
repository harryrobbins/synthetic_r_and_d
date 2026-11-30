## 5B. Project HPC-P2: TOOLX

### 5B.1 Problem

Under contract VP-4471, Vantor Propulsion Ltd ordered a variant of the HX-310 casing, known as HX-310V. The HX-310 has been in production since 2021. HX-310V keeps the HX-310 geometry but moves the bore datum scheme (datum B shifts from the flange face to the bore shoulder), adds 100% inspection of 14 characteristics, and calls for first articles within 14 weeks of contract award.

The company needed its own fixture, gauge set and cutting tool set for HX-310V. They had to run on the existing machining cell 2 and pallet pool and satisfy the customer's inspection regime.

### 5B.2 Baseline

| Item | State at 5 February 2024 |
|---|---|
| Fixturing | Modular fixture family used for HX-310, adapted for each variant by modifying locators |
| Changeover | 14 hours typical for a variant on cell 2 |
| Gauging | Standard HX gauge set; gauge R&R about 18% of tolerance on bore characteristics |
| Lead time | Typical 20 weeks from contract award to first articles |
| Inspection | Sample inspection on CMM; no 100% regime for HX-310 |

### 5B.3 Advance sought

| Objective | Target |
|---|---|
| Changeover | Not more than 6 hours |
| Gauge R&R | Not more than 10% of tolerance |
| First articles | Within 14 weeks of contract award |
| Inspection | 100% of 14 characteristics inside the existing cycle plan |

The project set out to create a dedicated tooling approach for customer variants of the HX-series, which would shorten both changeover and lead time.

### 5B.4 Uncertainties

- **U1.** Could a dedicated fixture hold the revised bore datum scheme repeatably on the existing pallet interface, or would a new pallet interface be needed?
- **U2.** Could the 100% inspection regime be built into the CMM routine without pushing cycle time past the planned 47 minutes per part?
- **U3.** Could the tooling be designed, manufactured and proved within the 14-week customer timescale?
- **U4.** Could operators run the dedicated fixture on their existing training and without extra setup aids?

### 5B.5 Method and team

The work followed a design-build-test cycle across three fixture revisions, measured at each revision and reviewed at HPC-DR-05 and HPC-DR-06.

| Role | Staff |
|---|---|
| Lead production engineer | Elliot Marsden (S31) |
| Quality and gauge | Pauline Greenhalgh (S32) |
| Customer requirements and specification | Craig Fenwick, Sales Engineer (S33); Zoe Hargreaves, Key Account Manager (S34) |
| Shopfloor trials and operator feedback | Barry Lowther, Manufacturing Supervisor (S35) |

### 5B.6 Work log

| Dates | Work | Result | Evidence |
|---|---|---|---|
| 5 to 23 Feb 2024 | Capture of customer specification VP-4471 and datum scheme; review of existing fixture family | Requirements document issued; 14 characteristics for 100% inspection | HPC-CT-0101 to 0108 |
| 26 Feb to 29 Mar 2024 | Fixture Rev A: dedicated locators on existing pallet plate, hardened soft stops, hydraulic clamps | Rev A built (week 8). Datum repeatability 14 µm; target 8 µm | HPC-CT-0109 to 0121 |
| 1 Apr to 31 May 2024 | Fixture Rev B: revised locator geometry, bore-shoulder datum pads, clamp sequence set by supervisor trials | Datum repeatability 6 µm. No new pallet interface needed. Reviewed at HPC-DR-05 (3 Jun 2024) | HPC-CT-0122 to 0147, HPC-DR-05 |
| 3 Jun to 5 Jul 2024 | Gauge set: dedicated bore gauge and position gauge; CMM inspection routine extended to 14 characteristics | Gauge R&R 9.2% on first study | HPC-CT-0148 to 0166 |
| 8 Jul to 9 Aug 2024 | Fixture Rev C: operator aids (poka-yoke stops, colour-coded clamps); tool set rationalised from 11 to 8 tools; 12 trial casings machined and inspected | Changeover 5.2 hours. Gauge R&R 8.7%. Inspection cycle 44 minutes | HPC-CT-0167 to 0192, HPC-DR-06 (12 Aug 2024) |
| 12 Aug to 13 Sep 2024 | First article production and first article inspection report | First articles delivered 13 weeks 4 days from release of the revised drawing. FAIR accepted by customer 13 Sep 2024 | HPC-CT-0193 to 0204, HPC-FAIR-01 |

### 5B.7 Results

| Metric | Baseline | Target | Result |
|---|---|---|---|
| Changeover | 14 hours | not more than 6 hours | 5.2 hours |
| Gauge R&R | about 18% | not more than 10% | 8.7% |
| First articles | 20 weeks | within 14 weeks | 13 weeks 4 days |
| Inspection cycle | n/a | not more than 47 minutes | 44 minutes |

U1 to U4 were resolved by 13 September 2024. The company has since adopted this tooling approach as its standard route for customer variants of the HX-310 family.

### 5B.8 Boundaries

**Start.** 5 February 2024, when specification VP-4471 was received and requirements capture began. **End.** 13 September 2024, when the customer accepted the first article inspection report. Series production of HX-310V after that date is excluded.

## 5C. Project HPC-P3: CTS-VB

### 5C.1 Problem

Dunmore Fluid Controls raised order DFC-2208 for DV-220C, a variant of the DV-220 valve body that the company has machined since 2019. DV-220C moves ports A and B by 18 mm and adds a cross-drilled gallery, 6.5 mm in diameter and 74 mm deep.

The company needed a dedicated cutting tool set, machining fixture and gauge set for DV-220C that would run on cell 6 and meet the customer's delivery date.

### 5C.2 Baseline

| Item | State at 12 March 2024 |
|---|---|
| Fixturing | Standard soft-jaw fixture, bespoke jaws per variant |
| Cycle time | 52 minutes on the DV-220 route |
| Gauging | Go/no-go gauges repurposed from the nearest variant |
| Proving | 9 to 11 weeks typical for a new variant |

### 5C.3 Advance sought

| Objective | Target |
|---|---|
| Cycle time | Not more than 38 minutes |
| Setups | Gallery machined in one setup, not more than one re-grip |
| Gauge R&R | Not more than 10% of tolerance |
| Proving | 6 weeks |

### 5C.4 Uncertainties

- **U1.** Could the cross-drilled gallery be machined in a single setup on cell 6, using a dedicated fixture?
- **U2.** Would tool selection and toolpaths proved in simulation carry over to the machine without repeated proving iterations?
- **U3.** Could the customer's delivery timescale (first articles by 18 October 2024) be met?
- **U4.** Could the tooling be integrated with the pallet pool of 8 and the existing operator routines?

### 5C.5 Method and team

| Role | Staff |
|---|---|
| Lead production engineer | Katarzyna Nowicka (S36) |
| Production engineering | Abigail Torrance (S41) |
| Quality and gauge | Dennis Aldous (S37), Colin Redfern (S42) |
| Customer requirements | Rhiannon Pugh (S38), Megan Tillotson (S43), Tariq Mahmood, Key Account Manager (S39) |
| Shopfloor trials | Ian Shackleton, Manufacturing Supervisor (S40) |

Three fixture revisions were produced, with tools and toolpaths proved at each one. Reviews took place at HPC-DR-07 and HPC-DR-08.

### 5C.6 Work log

| Dates | Work | Result | Evidence |
|---|---|---|---|
| 12 Mar to 5 Apr 2024 | Requirements capture for DFC-2208; review of DV-220 route and gauges | Requirements issued | HPC-CT-0301 to 0312 |
| 8 Apr to 14 Jun 2024 | Fixture Rev A (soft jaws with dedicated stops); tool set and toolpaths verified in CAM simulation | Rev A needs 2 re-grips; cycle estimate 44 minutes | HPC-CT-0313 to 0338 |
| 17 Jun to 26 Jul 2024 | Fixture Rev B: revised jaw profile and clamp positions; tool set rationalised; gallery drill with through-tool coolant | One re-grip. Reviewed at HPC-DR-07 (29 Jul 2024) | HPC-CT-0339 to 0366, HPC-DR-07 |
| 29 Jul to 23 Aug 2024 | Fixture Rev C: single-setup arrangement for the gallery; dedicated go/no-go and position gauges; 15 trial bodies | Cycle time 36 minutes. Gauge R&R 8.1% | HPC-CT-0367 to 0391, HPC-DR-08 (26 Aug 2024) |
| 26 Aug to 18 Oct 2024 | First article production; inspection and customer first article report | Proving took 5 weeks 3 days. Customer accepted first article 18 Oct 2024 | HPC-CT-0392 to 0414, HPC-FAIR-02 |

### 5C.7 Results

| Metric | Baseline | Target | Result |
|---|---|---|---|
| Cycle time | 52 minutes | not more than 38 minutes | 36 minutes |
| Re-grips | 2 | not more than 1 | 1 |
| Gauge R&R | n/a | not more than 10% | 8.1% |
| Proving | 9 to 11 weeks | 6 weeks | 5 weeks 3 days |

U1 to U4 were resolved by 18 October 2024.

### 5C.8 Boundaries

**Start.** 12 March 2024, with order DFC-2208 and the start of requirements capture. **End.** 18 October 2024, when the customer accepted the first article. Series production of DV-220C is excluded.

## 5D. Competent professionals

**HPC-P1:** Dr Rowan Thackeray, Dr Priya Venkataraman and Dr Marek Zielinski. **HPC-P2:** Elliot Marsden (BEng in manufacturing engineering, 15 years in aerospace tooling and fixture design). **HPC-P3:** Katarzyna Nowicka (MEng in mechanical engineering, 13 years in tooling and valve-body machining). CVs are in section 7.

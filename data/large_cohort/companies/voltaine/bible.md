# Voltaine Energy Storage Ltd: company bible (cohort 4, company n=8)

**Fictional company.** Single source of truth for all Voltaine claims FY2016 to FY2025. Structured data is in
`bible.json`; project weights there drive `spec.py`. Identifiers are fixed by `skeleton.json`.

| Field | Value |
|---|---|
| Company | Voltaine Energy Storage Ltd |
| Company number | ZZ381486 |
| UTR | 9999995913 |
| SIC | 27200 (manufacture of batteries and accumulators) |
| Registered office and HQ | Caldmere Park, Caldmere, ZZ58 4JU |
| Year end | 31 December (FY = calendar year) |
| Scheme | Large-company RDEC FY2016 to FY2024; merged scheme FY2025 |
| Adviser | Kingsmere Partners LLP (large accountancy firm; conservative, methodology-led) |
| Programme prefix | `VES`; HELIX projects `VES-HELIX-…` (continued by Ostmark as `OAS-HELIX`) |
| Profile | Occasional: issues in FY2021 and FY2024; one hard negative in FY2023 |

## 1. Company profile

### History before 2016

Alasdair Penhallow, an electrical engineer who had spent a decade building substations for a regional network
operator, founded Voltaine in 2008 in a rented unit on the Caldmere ring road. The firm started as a systems
integrator. It bought lithium-ion cells and inverters, built them into containers and sold the result to network
operators running early storage trials. Its first real contract, in 2011, was a 2 MW / 1 MWh trial battery for the
distribution network operator Pennine Networks. In 2012 Voltaine hired Dr Callum Rennison, a power-electronics PhD,
as CTO. Rennison argued that an integrator would never earn a margin, and that Voltaine had to own the battery
management, controls and, in time, the power conversion.

In 2013 Arden Vale Infrastructure Partners, a fictional infrastructure fund, bought a majority stake, and Voltaine
won a string of storage projects in the GB capacity and frequency markets. In 2015 Nordhavn Energi, a fictional
Nordic utility, took a 30% strategic stake and became Voltaine's largest overseas customer. By the end of 2015
Voltaine was among the three largest grid-battery integrators in the UK. It had about 1,800 staff, an assembly plant
at Tollbridge and a software team in Merrowby, and it had already built up a habit of in-house engineering R&D. That
habit included the first generation of its own battery management system (the "Conductor" stack), the VB-2
air-cooled container and the beginnings of an ageing-model capability.

### Ownership

- 2013 to 2025: Voltaine Group Holdings Ltd, the UK parent, owns 100% of Voltaine Energy Storage Ltd, the claimant.
  The parent is owned by Arden Vale (55% to 2022, then 48%), Nordhavn Energi (30%, then 35%) and management and
  employees (15%, then 17%).
- Voltaine is a large company throughout: it is well above the SME limits, and the Arden Vale and Nordhavn links
  would rule out SME status anyway. It claims RDEC every year.
- Voltaine Energy Storage Ltd is the R&D and trading company for the group. A small Norwegian sales subsidiary does
  no R&D.

### Sites (all fictional; postcodes in area ZZ58)

| Site | Postcode | Use | Years |
|---|---|---|---|
| Caldmere Park, Caldmere | ZZ58 4JU | HQ, systems engineering, safety test hall (from 2017), cell ageing labs | 2008 to 2025 |
| Tollbridge Works, Tollbridge | ZZ58 2HP | Container assembly plant. From 2023 it also houses the sodium-ion pilot line, and from 2024 the 1 GWh Tideway cell line | 2014 to 2025 |
| Plover Quay, Merrowby | ZZ58 7DN | Controls, software and data science (Conductor, ALMANAC) | 2015 to 2025 |
| Ashbury Cell Centre, Ashbury | ZZ58 9RT | HELIX cell chemistry labs, dry room and pouch-cell pilot line | opened 2018; transferred to Ostmark 1 Oct 2021 |
| Hollins Moor demonstrator site | ZZ58 6QA | DEEPWELL 100-hour iron-air demonstrator | 2023 to 2025 |
| Fenmarsh Test Range | ZZ58 3LW | Outdoor large-scale fire and propagation testing (leased) | 2019 to 2025 |

### Divisions

- **Grid Systems:** VoltaBlock containerised battery systems and EPC delivery. This is the largest share of revenue.
- **Power & Controls:** Stator power conversion systems (PCS), Conductor software, and site controllers.
- **Services:** operations and maintenance, plus "Voltaine Dispatch", a revenue-optimisation service run on Conductor
  for asset owners.
- **Cell Technology (2018 to September 2021):** the Ashbury cell centre and the HELIX programme. **Sold to Ostmark
  Automotive Systems with effect from 1 October 2021.**
- **Advanced Chemistries (2022 onwards):** TIDEWAY sodium-ion.
- **Long-Duration Storage (2022 onwards):** DEEPWELL iron-air.

### Products (fictional names)

- **VoltaBlock containers:**
  - VB-2: 1.2 MWh, air-cooled, 1000 V (before 2016).
  - VB-3: 2.4 MWh, 1500 V, ducted air (2018).
  - VB-4: 3.7 MWh, liquid-cooled (2019/20).
  - VB-4X: for 280 Ah LFP prismatic cells (2021).
  - VB-5: 5 MWh in 20 ft, cell-to-pack (launched Q2 2024).
  - VB-6 and VB-Na: in development 2024/25.
- **Stator PCS:** M1 (1500 V IGBT, 2018), M2 (1 MW SiC, 2021), M3 (4.6 MW liquid-cooled, 2023).
- **Conductor:** battery management, energy management and fleet optimisation software.
- **Tideway:** a 160 Ah prismatic sodium-ion cell for stationary storage. It passed design validation in September
  2023 and first customer cells shipped in Q3 2024.
- **Deepwell:** an iron-air multi-day storage system, at demonstrator stage.

### Customers and competitors (fictional)

- **Customers:**
  - Northlight Energy and Severnside Power, GB generators and suppliers that own storage portfolios.
  - Pennine Networks, a distribution network operator.
  - Nordhavn Energi, the Nordic shareholder, which is a related party.
  - Merrow Green Capital, an asset investor.
  - Gulf and Middle East developers from 2022.
- **HELIX:** had two unnamed European car-maker sample customers in 2020/21.
- **Competitors:**
  - Brennick Power Systems, a UK integrator.
  - Sylvane Energy, a European integrator.
  - Kotara Storage, an Asian-owned integrator with its own cells.
  - Axholme Cells, a UK cell start-up that competed with HELIX for talent and grants.
  - Cell supply comes from "two East Asian cell manufacturers" (unnamed).

### Leadership over time

| Role | 2016 to 2018 | 2019 to 2020 | 2021 to 2022 | 2023 to 2025 |
|---|---|---|---|---|
| CEO | Alasdair Penhallow | Dr Miriam Halvorsen (from Apr 2019) | Halvorsen | Halvorsen |
| Chair | Arden Vale nominee | Penhallow (Executive Chair) | Penhallow (until Jun 2022) | Arden Vale nominee |
| CFO | Gregory Thwaite | Thwaite, then Nisha Valand (Sep 2020) | Valand | Valand |
| CTO | Dr Callum Rennison | Rennison | Rennison | Rennison |
| Head of Tax | Joanne Kettering | Kettering | Kettering | Marcus Oyelaran (from Mar 2023) |

### Culture of the R&D function

Voltaine is an engineering company that grew up in the field. Its R&D is applied, test-heavy and tied to products.
Engineers write a one-page "technical question" before a project gets a budget code. Rennison insists that the
question names the published or competitor state of the art and states what Voltaine does not know. This habit makes
Voltaine's technical narratives above average in quality. The large test estate is a point of pride: by 2020 there
were over 3,000 cell-test channels, a safety test hall and a leased outdoor burn range.

The culture has two weaknesses.

- **Systems engineering against cell science:** the systems engineers at Caldmere and the cell scientists at Ashbury
  never fully trusted each other. Ashbury was seen as an expensive academic outpost, which made the 2021 sale easier.
- **Operations' language:** from 2023 the operations side, led by Declan Furness at Tollbridge, learned to use R&D
  language for scale-up work. This is the root of the FY2024 issue.

## 2. Year-by-year chronicle

Financial figures are approximate and for colour. `spec.py` owns all claim figures. Turnover, headcount and profit
match `bible.json`.

### FY2016: the grid-storage boom (turnover about £612m; 2,150 staff; R&D about 690)

**Business:** GB Enhanced Frequency Response contracts and the first capacity-market storage awards drove record
order intake. Voltaine delivered 180 MWh of VB-2 systems and won five EFR sites. Profit before tax was about £38m.

**R&D:** Rennison's priority was to double container density (VB-3) and to build Voltaine's own 1500 V PCS (M1), so
that Voltaine stopped paying inverter vendors' margins. Conductor work focused on sub-second response and on fleet
state-of-charge estimation. Harriet Coyle's LONGLIFE team ran a 240-cell grid-duty ageing matrix. Ben Ashdown
started second-life EV pack work, with Nordhavn's enthusiastic sponsorship.

**Claim process:**
- Tax is run by Joanne Kettering (Group Head of Tax). Kingsmere (partner Robert Hanley) prepares the claim and a
  technical report.
- Staff costs are apportioned by cost centre. Kingsmere interviews each engineering manager and agrees a percentage
  of R&D time per cost centre.
- All projects over £250k are reviewed in full (about 30 projects). The tail is reviewed by a stratified sample of
  about 20 of 94 smaller projects, and the sample's eligibility rate is applied to the tail.
- The HMRC CCM is Adrian Moss. The relationship is good and low-risk, with an annual pre-filing meeting.

### FY2017: scale and diversification (about £748m; 2,600; R&D about 820)

**Business:** strong growth. Voltaine opened the Caldmere safety test hall and hired Dr Fiona Gallacher to found
FIREBREAK after an industry container fire overseas made insurers nervous. It also hired Dr Imogen Haltby from an
academic cathode group to run a one-off feasibility study on in-house cells. It was the era of ledgers: a small
blockchain peer-to-peer trading pilot ran and was dropped. Profit before tax was about £41m.

**R&D:** VB-3 thermal work continued. The 1500 V PCS fought IGBT thermal cycling. EFR control was completed
(380 ms). The fleet data platform moved onto a Hadoop/Spark cluster. Haltby's feasibility study concluded that a
high-nickel/silicon cell could beat bought-in cells by 20 to 25% in energy density, and the board approved a cell
centre.

**Claim process:** unchanged method. Kingsmere noted that cost-centre percentages were "interview-based and should
move to time recording as the business scales". Kettering agreed to implement SAP project-system time recording in
2018.

### FY2018: becoming a cell company (about £1,015m; 3,350; R&D about 1,040)

**Business:** turnover passed £1bn for the first time. The Ashbury Cell Centre opened in March 2018 with a dry room
and a semi-automated pouch line. The capital cost (about £60m) is outside the claim. Dr Rafael Okonjo and Sunniva
Brekke joined to lead electrochemistry and prototyping, and HELIX was launched with the explicit aim of supplying EV
cells to European car makers. VB-3 was released and M1 PCS was launched. Profit fell to about £22m on cell-centre
start-up costs.

**R&D:** HELIX became the biggest single programme within a year: cathode, anode, electrolyte, pouch design, test
protocols and CNN-based electrode defect imaging. GRIDCORE began VB-4 (liquid-cooled). SiC device evaluation started.

**Claim process: method change, disclosed.**
- SAP project-system time recording went live on 1 January 2018 for all engineering and lab staff. Kingsmere switched
  from cost-centre interview percentages to timesheet-based apportionment.
- Elspeth Gray joined as R&D Tax Manager.
- Kettering briefed the CCM in advance (pre-filing meeting, September 2018). She showed that most of the rise in
  staff costs came from Ashbury headcount, not from the method.
- A reconciliation of 2017 on both methods showed less than 3% difference. The change is clean and agreed. It is
  **not** a methodology-drift plant.

### FY2019: new CEO, peak HELIX build-out (about £1,190m; 3,900; R&D about 1,130)

**Business:** in April 2019 Dr Miriam Halvorsen, who had run a Nordic utility's storage business, became CEO.
Penhallow became Executive Chair. Halvorsen pushed for discipline. Second-life was stopped in Q2 2019 because new
LFP prices made it uneconomic; Ben Ashdown left in the autumn. VB-4 was type-tested in Q4. Grid products began moving
from NMC to LFP. Profit was about £18m.

**R&D:** HELIX was at its peak (single-crystal NMC811 and 10% SiOx). Ashbury added high-loading electrode coating.
FIREBREAK's propagation work reached 4 of 5 passes. Kofi Asante-Mensah joined STATOR for synthetic inertia and
later grid-forming work.

**Claim process:** timesheet method in its second year. Kingsmere's sample of tail projects fell to 15. The
stopped second-life programme was claimed correctly up to its stop date. The CCM changed at year end; Sarah Kenward
was appointed for 2020 onwards.

### FY2020: COVID and the gigafactory question (about £1,240m; 4,150; R&D about 1,260)

**Business:**
- COVID stopped site construction for about 10 weeks in Q2 and delayed revenue, so Voltaine made a loss before tax
  of about £12m.
- Laboratories kept running under shift rotas. Ashbury was designated essential because of car-maker sample
  commitments.
- Remote commissioning tools were developed.
- Gregory Thwaite retired and Nisha Valand became CFO in September.
- In October GB launched Dynamic Containment, and Voltaine was among the first fleets qualified.
- In November the board began a strategic review of HELIX. Taking it to market needed a gigafactory costing £1bn+,
  which the shareholders would not fund.

**R&D:** HELIX reached Ni90 single crystal and 15% SiOx trials, with 60 Ah cells at 270 Wh/kg. Fleet digital twin
work started under the new ALMANAC programme (Dr Revathi Iyengar). Grid-forming feasibility started. Conductor moved
to a Kubernetes micro-services architecture. Hydrogen-battery hybrid feasibility was run and dropped. Total R&D
spend rose despite COVID, because HELIX and the test estate were largely fixed-cost.

**Claim process:** unchanged. The rate split across 1 April 2020 (12%/13%) is handled pro rata. Kingsmere ran the
annual sample remotely.

### FY2021: the sale of HELIX (about £1,410m; 3,700 at year end; R&D about 1,050 at year end)

**Business:**
- The strategic review concluded in February: sell Cell Technology to an automotive buyer.
- Ostmark Automotive Systems approached in March. Heads of terms were signed in June, and the share and asset sale
  **completed on 1 October 2021**.
- Ostmark took:
  - the Ashbury Cell Centre and its equipment;
  - the HELIX IP and programme (`VES-HELIX`, run thereafter by Ostmark as `OAS-HELIX`);
  - about 430 staff, including **Dr Imogen Haltby** (Head of Cell Chemistry), **Dr Rafael Okonjo** (Principal
    Electrochemist) and **Sunniva Brekke** (Cell Prototyping Lead).
- A **transitional services agreement (TSA)** kept the transferring staff on Voltaine's payroll and in Voltaine's
  HELIX cost centre (CC-4100) until 31 December 2021, while their TUPE transfer and Ostmark's payroll onboarding were
  completed. Voltaine recharged Ostmark monthly at cost plus 5% for October to December. From completion, Ostmark
  directed, funded and owned the HELIX work.
- Voltaine booked a large disposal gain, so profit before tax was about £214m including the exceptional gain (about
  £35m underlying). VB-4X was launched.
- Halvorsen announced a "grid-first" strategy: grid systems, sodium-ion and long-duration storage. Coyle ran
  sodium-ion scouting and long-duration screening late in the year.

**R&D:** HELIX was in its final year at Voltaine, completing Ni90/15% SiOx B-samples. M2 SiC PCS was released.
Grid-forming current-limiting control was developed. CTP module work started. Dr Ciarán Mulvey was hired in November
to lead long-duration storage.

**Claim process: where the plant arises.**
- Kingsmere asked for the claim to separate HELIX costs before and after completion.
- Kettering, short-staffed and dealing with completion accounts, gave Kingsmere the CC-4100 cost centre for the full
  year. Her reasoning was that "the staff were on our payroll until 31 December".
- The TSA recharge income was booked to other income, not netted against CC-4100, so the R&D cost lines looked
  untouched.
- Kingsmere's review checked that the costs were incurred by the claimant (payroll), but did not test who bore them
  or who was the decision-maker after 1 October.
- The technical narrative, drafted by Haltby's former deputy before he left and edited by Rennison, describes each
  HELIX stream's achievements "during the year", including Q4 2021 milestones.
- See section 6.

### FY2022: smaller and refocused (about £1,360m; 3,640; R&D about 960)

**Business:**
- This was the first year without Cell Technology. R&D headcount fell and the claim fell (see skeleton).
- Penhallow stepped down as Executive Chair in June, and Arden Vale sold part of its stake to Nordhavn.
- High energy prices after the gas-price shock produced a surge in GB storage orders. Voltaine launched an expansion
  into the Middle East.
- TIDEWAY (sodium-ion) and DEEPWELL (iron-air) started as formal programmes. Dr Wei Lin Tan, Dr Anika Sorensen
  (TIDEWAY) and Dr Hamish Lorimer (DEEPWELL) joined.
- Harriet Coyle became Director of Advanced Chemistries. LONGLIFE was wound up into ALMANAC and TIDEWAY.
- Profit was about £46m.

**R&D:** VB-5 architecture work (5 MWh in 20 ft). Grid-forming hardware-in-the-loop work and the first field trial.
Hard-carbon and layered-oxide development. Tideway A-sample cells. Iron electrode and air electrode research.
Physics-informed degradation forecasting.

**Claim process: recalibration, disclosed.**
- Gray and Kingsmere rebuilt the project-code structure after the divestment and took the opportunity to retire a
  dozen dormant codes.
- The CCM was told at the pre-filing meeting.
- The FY2021 claim had already been filed in 2022. Nobody revisited HELIX.

### FY2023: growth and the AIF (about £1,720m; 4,100; R&D about 1,090)

**Business:**
- Record order intake. VB-5 beta units were built.
- The Tollbridge sodium-ion pilot line was commissioned (capital excluded). Tideway B-samples **passed design
  validation in September 2023**.
- The Hollins Moor demonstrator began construction in Q2, part-funded by a **government longer-duration storage
  demonstration grant**. Voltaine is the lead partner; a university and a network operator are minor partners.
- Joanne Kettering retired in March. Marcus Oyelaran, from a large engineering group, became Head of Tax. He is
  commercially minded and keen that "the claim keeps pace with the business".
- Profit was about £88m.

**R&D:** Grid-forming field trial (sub-synchronous interaction found). The Tideway cell design was resolved. Dry-
electrode feasibility. A transformer-based price-forecasting pilot (ALMANAC). Sodium-ion abuse testing.

**Claim process:**
- This is the first claim filed in the AIF era: the FY2023 claim was filed in 2024. Kingsmere drafted the AIF from
  the technical questions.
- The rate is split across 1 April 2023 (13%/20%).
- Data and cloud costs are claimable from April 2023. Kingsmere included only R&D compute (ALMANAC model training and
  the test-data lake), not Conductor production hosting.
- The grant is disclosed in the AIF and claimed under RDEC (hard negative, section 6).

### FY2024: scale-up year (about £2,150m; 4,800; R&D about 1,260)

**Business:**
- VB-5 launched in Q2 2024. Its design was frozen in Q1, and GRIDCORE correctly stopped claiming VB-5 at the freeze
  and started VB-6.
- The **1 GWh Tideway line at Tollbridge** was installed in Q1, ramped through 2024, and shipped first customer cells
  to Merrow Green Capital in Q3.
- Hollins Moor ran its first 100-hour cycles.
- Profit was about £131m.
- Oyelaran set the tax team a target to "capture all innovation spend". Furness's industrialisation team at
  Tollbridge was asked to submit technical questions for the first time.

**R&D:** VB-6, grid-forming in weak grids, Gen-2 Prussian-white cathode, dry electrode, the fleet foundation model,
multi-plant grid-forming interaction, and Deepwell cost-down.

**Claim process: where the plant arises.**
- Furness's team wrote a technical question for the Tollbridge industrialisation of the Tideway cell. It was filed
  under the existing Tideway project code (VES-2022-003, "Tideway sodium-ion cell development") rather than a new
  code.
- So the 2023 R&D project "continued" into 2024 with line operators, process engineers and pilot-run materials
  booked to it.
- Kingsmere's sample tested the project at programme level (TIDEWAY was a known, credible programme) and accepted
  it. Gray raised a query but was overruled by Oyelaran.
- The period starts on 1 January 2024, before 1 April 2024, so it is still RDEC under the old rules, and the overseas
  restriction does not apply.

### FY2025: merged scheme (about £2,480m; 5,350; R&D about 1,410)

**Business:** strong growth in Middle East and GB orders. Tideway is now a production product run by operations, and
Tollbridge industrialisation is **no longer** claimed: Gray won the argument after the FY2024 filing. VB-6 prototypes
and Gen-2 Tideway cell design are under way. Deepwell's second site is being planned. Profit was about £152m.

**R&D:** VB-6 thermal, the Gen-2 cell, Prussian-white moisture control, Deepwell cost-down and seasonal operation,
the VB-Na system, a three-level SiC PCS, and constrained dispatch-agent evaluation in the digital twin.

**Claim process:**
- This is the first merged-scheme claim (20%). Voltaine continues to claim every year, so no claim notification is
  needed.
- Overseas costs are reviewed: Voltaine's R&D is UK-based. A small Norwegian test campaign is excluded.
- Contracted-out work is reviewed: customer-specified projects are checked for decision-maker status, and none is
  claimed where the customer specified the R&D.
- Clean year.

## 3. R&D programmes

Each programme's baseline moves each year: last year's result is this year's starting point. There is no evergreen
plant at Voltaine.

### VES-P01 GRIDCORE: VoltaBlock system architecture and thermal (2016 to 2025)

- **Technology and field:** containerised battery systems; heat transfer, structural and electrical integration.
- **Lead:** Dr Owain Pritchard. Competent professionals: Rennison and Pritchard.
- **Baseline in 2016:** VB-2, 1.2 MWh in 40 ft, 1000 V, forced air with a 10 °C cell spread. Rack-level liquid
  cooling for stationary use did not exist.
- **Advance sought:** repeatedly raise energy density per enclosure while holding cell temperature uniformity, life
  and safety.
- **Year by year:**

  | Year | Work and result |
  |---|---|
  | 2016 to 2017 | VB-3 at 1500 V. Air spread of 7 °C, then ducted airflow brought it to 4.6 °C. |
  | 2016 to 2019 | Liquid cooling stream: contact resistance, then gap fillers, then coolant ageing. |
  | 2018 to 2019 | VB-4 liquid-cooled, ±1.5 °C manifold balance, and a dew-point fix for the Nordic condensation problem. |
  | 2020 to 2021 | VB-4X for 280 Ah LFP. Swelling-force compression design validated. |
  | 2021 to 2023 | VB-5: 5 MWh in 20 ft with cell-to-pack integration. The CTP module stream solved propagation without module walls. Beta units held a 2.8 °C spread, and the cold-plate pressure drop was fixed in Q4 2023. |
  | 2024 | VB-5 frozen in Q1 and launched in Q2; R&D on it ended at the freeze. VB-6 started (500+ Ah cells). |
  | 2025 | VB-6 core-to-surface gradient of 9 °C, addressed by dual-sided cooling and derating. VB-Na variant. |

- **Ends:** continues beyond 2025.
- **Smaller one-offs:** passive balancing, the Nordic low-temperature work, fire suppression trials, the urban noise
  work, heat-pump HVAC, immersion cooling and recycling-ready modules.

### VES-P02 CONDUCTOR: battery and energy management software (2016 to 2025)

- **Field:** control engineering; software.
- **Lead:** Dr Lena Varga.
- **Baseline in 2016:** an extended Kalman filter SoC estimate with 5% error after 30 days; fleet response about 2 s.
- **Year by year:**

  | Year | Work and result |
  |---|---|
  | 2016 to 2017 | EFR control, 380 ms aggregate response. |
  | 2016 to 2021 | SoC/SoH estimation: dual EKF (3%), then incremental-capacity SoH (±3%), then the LFP flat-OCV problem (8% error), then a hysteresis-aware model (4%), then cross-supplier validation. Handed to ALMANAC. |
  | 2017 to 2019 | Revenue-stacking optimiser: stochastic decomposition. |
  | 2018 to 2019 | Edge autonomy. |
  | 2020 to 2021 | Dynamic Containment controls. |
  | 2020 to 2021 | Kubernetes re-architecture. |
  | 2022 to 2023 | Balancing Mechanism optimiser. |
  | 2023 to 2025 | Mixed sodium-ion/LFP fleet controls. |
  | 2025 | Long- and short-duration co-optimisation. |

- **Data platform:** the 2016 to 2018 fleet telemetry platform (Hadoop/Spark, 11:1 compression) sits under
  CONDUCTOR.

### VES-P03 STATOR: power conversion and grid-forming (2016 to 2025)

- **Field:** power electronics; power systems.
- **Lead:** Tadeusz Bielawski. Grid-forming principal: Kofi Asante-Mensah (from 2019).
- **Baseline in 2016:** bought-in 1000 V inverters.
- **Year by year:**

  | Year | Work and result |
  |---|---|
  | 2016 to 2018 | 1500 V M1: IGBT junction swings, bounded below 25 K by discontinuous PWM. |
  | 2018 to 2021 | SiC M2: gate drift, then a 250 kW prototype at 98.8%, then EMI fixes, then 1 MW. |
  | 2018 to 2019 | Synthetic inertia (noise-robust RoCoF). |
  | 2020 to 2025 | Grid-forming: feasibility (VSM unstable with current limits), then a current-limiting scheme, then HIL and a field trial, then sub-synchronous interaction with a wind farm and damping, then weak grid (SCR 1.3), then fault ride-through in mixed fleets. |
  | 2022 to 2023 | M3 liquid-cooled 4.6 MW. |
  | 2023 to 2024 | Black-start demonstration with a DNO. |
  | 2024 to 2025 | Multi-plant grid-forming interaction. |
  | 2025 | Three-level SiC for the sodium-ion voltage window. |

### VES-P04 LONGLIFE: cell ageing, second life and stationary chemistries (2016 to 2021)

- **Field:** electrochemistry.
- **Lead:** Dr Harriet Coyle. Second life: Dr Ben Ashdown.
- **Baseline in 2016:** automotive semi-empirical models that misestimate grid-duty fade by 30 to 50%.
- **Year by year:**
  - **Ageing models:** a 240-cell matrix, then a rainflow-plus-calendar model (±2 points on NMC), then LFP
    parameters. Codified in 2019.
  - **Second life:** rapid grading (85% agreement), then a 500 kWh demonstrator, then string divergence, then active
    balancing. Stopped in Q2 2019 on economics, correctly ending the claim at that point.
  - **Field EIS** via the PCS (2017 to 2018).
  - **LFP integration** (2019 to 2020).
  - **Calendar ageing** at high SoC (2020 to 2021).
  - **LMFP evaluation:** rejected in 2021.
- **Ends:** 2021. Folded into ALMANAC (forecasting) and TIDEWAY (chemistry).

### VES-P05 FIREBREAK: battery safety (2017 to 2025)

- **Field:** fire safety engineering; combustion.
- **Lead:** Dr Fiona Gallacher.
- **Baseline in 2017:** interstitial barriers that fail above 50 Ah prismatic.
- **Year by year:**
  - **Propagation:** 3 mm barriers, then a 1.2 mm intumescent with 4 of 5 passes, then vent redesign giving 10 of 10
    passes (2020).
  - **Off-gas detection (2018 to 2022):** 4 to 11 minutes of warning, then false alarms brought below 1 per
    site-year, then LFP, then stratified 20-ft enclosures.
  - **Large-scale enclosure tests (2021 to 2022).**
  - **Deflagration venting (2022 to 2025):** stratification, then CFD, then sodium-ion gases.
  - **Sodium-ion abuse (2023 to 2024).**
  - **Acoustic and strain early warning (2025).**

### VES-HELIX: high-nickel cathode and silicon-anode EV cells (2018 to 2021 at Voltaine)

- **Technology and field:** lithium-ion cell chemistry for EV cells; electrochemistry, materials chemistry and
  chemical engineering.
- **Lead:** Dr Imogen Haltby (Head of Cell Chemistry). Key people: Dr Rafael Okonjo (Principal Electrochemist:
  cathode, anode and electrolyte) and Sunniva Brekke (Cell Prototyping Lead: pouch design and electrode process). All
  three transferred to Ostmark on 1 October 2021.
- **Site:** Ashbury Cell Centre.
- **Baseline in 2018:**
  - commercial NMC622 at about 175 mAh/g;
  - polycrystalline NMC811 cracking, with more than 20% fade in 1,000 cycles at 45 °C;
  - graphite anodes at about 350 mAh/g, with SiOx limited to about 5%;
  - Voltaine had no cell-build capability.
- **Advance sought:** an EV cell above 300 Wh/kg with 1,500+ cycles and fast charge, using single-crystal high-nickel
  cathodes and high-SiOx anodes.
- **Work streams and progress:**

  | Stream | 2018 | 2019 | 2020 | 2021 |
  |---|---|---|---|---|
  | Cathode (VES-HELIX-2018-001) | Dopants and coatings: gassing down 40%, cracking persists | Single-crystal NMC811 | 5 kg batches, cation mixing below 2.5%, 12% fade, then Ni90 | Ni90 at 214 mAh/g with gradient shell; 60 Ah tests |
  | Anode (-002) | 10% SiOx, 89% ICE | Binders to cut swelling | 7% swelling, then 15% SiOx | 15% SiOx to 800 cycles, scaled to 60 Ah |
  | Electrolyte (-003) | FEC/LiDFOB | 60-pair screen | Ternary packages | 4.3 V down-selection |
  | Pouch cell (-004) | 20 Ah, tab plating | 60 Ah, 270 Wh/kg | Fast charge to 80% in 20 min | Ni90/15% SiOx B-samples targeting 300 Wh/kg |
  | Test protocols (-005) | Protocols | Early-life predictors | 9% error; folded into -004 in 2020 | |
  | CNN defect imaging (-006) | 92% recall | Defect classes | Linked to failures; ends 2020 | |
  | Electrode process (VES-HELIX-2019-001) | | 4.2 mAh/cm² crack-free drying | SiOx calendering | Calendering window, 2021 |

- **Ends at Voltaine:** 30 September 2021. The correct Voltaine claim covers January to September 2021 only. From 1
  October 2021 the programme is Ostmark's (`OAS-HELIX`).
- **2017 precursor:** the one-off VES-2017-002 "In-house cell chemistry feasibility" (Haltby).

### VES-P06 TIDEWAY: sodium-ion cells for stationary storage (2022 to 2025)

- **Field:** electrochemistry and materials chemistry.
- **Lead:** Dr Harriet Coyle (Director). Materials: Dr Wei Lin Tan. Cell design: Dr Anika Sorensen.
- **Baseline in 2022:** 2021 scouting. Literature and sample hard carbons at about 270 mAh/g with 82% ICE. O3 oxides
  that are air-sensitive. No UK sodium-ion cell. Public prototypes at 120 to 130 Wh/kg in small formats.
- **Advance sought:** a 160 Ah prismatic sodium-ion cell at 140 Wh/kg, 4,000+ cycles, working to −20 °C, free of
  cobalt, nickel-light and lithium-free.
- **Year by year:**
  - **Hard carbon:** acid wash and 1,400 °C pyrolysis gave 305 mAh/g at 85% ICE, then CVD pore closing gave 89%
    (2024, final).
  - **Layered oxide:** Cu/Ti doping (air-stable), then coatings giving more than 3,000 cycles (2024, final).
  - **Electrolyte:** formation gas halved (2023, final).
  - **Cell (VES-2022-003):**
    - 2022: A-samples at 128 Wh/kg with formation gassing.
    - 2023: formation and fill redesigned. **B-sample design validation passed in September 2023 at 142 Wh/kg, with a
      projected 4,500 cycles.** This is where the R&D on the Gen-1 cell ends.
  - **Dry electrode:** 2023 to 2025.
  - **Low temperature:** 2024.
  - **Gen-2:** Prussian-white cathode (2024 to 2025: crystal water below 1%, then moisture re-uptake). Gen-2 cell
    (2025: target 160 Wh/kg). Waste-stream precursors and cold-climate electrolyte (2025).
- **Ends:** continues beyond 2025 with Gen-2.

### VES-P07 DEEPWELL: iron-air long-duration storage (2022 to 2025)

- **Field:** electrochemistry; chemical engineering.
- **Lead:** Dr Ciarán Mulvey. Demonstrator engineer: Dr Hamish Lorimer.
- **Baseline in 2022:** literature iron electrodes at 60 to 70% coulombic efficiency; alkaline air electrodes that
  degrade within 1,000 hours.
- **Advance sought:** an iron-air system for about 100-hour discharge at a capital cost per kWh far below lithium-ion.
- **Year by year:**
  - **Iron electrode:** Bi₂S₃ additive (85%), then thick electrodes at 100-hour rates (82%), then fade cut to 4% over
    300 cycles, then targeting 1,000 cycles.
  - **Air electrode:** separate charge and discharge electrodes (2,500 h), then CO₂ scrubbing, then 6,000 h (2024,
    final).
  - **Electrolyte management:** 2022 to 2023.
  - **Hollins Moor demonstrator (VES-2023-001):**
    - 2023: build and commissioning, with an 8-point stack efficiency spread.
    - 2024: balancing and the first 100-hour cycles.
    - 2025: parasitic loads and seasonal operation.
  - **Stack thermal:** 2023 to 2024.
  - **Cost-down stack:** 2024 to 2025 (bypass currents).
  - **Wind-hybrid site:** 2025.
- **Funding:** the demonstrator is part-funded by a government longer-duration storage demonstration grant from 2023
  to 2025.

### VES-P08 ALMANAC: fleet data science (2020 to 2025)

- **Field:** machine learning; statistics.
- **Lead:** Dr Revathi Iyengar.
- **Baseline in 2020:** separate offline product models; no site-level twin.
- **Year by year:**
  - **Digital twin:** 1.5 °C accuracy, then ageing coupling, then automated calibration (2022, final).
  - **Physics-informed degradation forecasting (2022 to 2025):** halved the 2-year error, then mixed suppliers, then
    four cell types plus sodium-ion, then calibrated uncertainty.
  - **Synthetic anomaly data:** 2022 to 2023.
  - **Transformer-based price forecasting (2023 to 2025):** beats baselines on day-ahead but not on spikes, then
    probabilistic heads, then robustness.
  - **Time-series foundation model:** 2024 to 2025.
  - **Constrained dispatch-agent evaluation:** 2025, digital twin only.
- **Era note:** no LLM work. ALMANAC uses transformer architectures for time series from 2023 only, and "agents" only
  in 2025.

## 4. People

| ID | Name | Role | Qualifications | From to | CP |
|---|---|---|---|---|---|
| P01 | Alasdair Penhallow | Founder; CEO, then Executive Chair | MEng, CEng MIET | to 2022 | no |
| P02 | Dr Miriam Halvorsen | CEO | PhD Energy Systems | 2019 to 2025 | no |
| P03 | Dr Callum Rennison | CTO; signs off technical narratives | PhD Power Electronics, CEng FIET | 2016 to 2025 (joined 2012) | yes |
| P04 | Dr Owain Pritchard | Head of Systems Engineering, GRIDCORE | PhD Mech Eng, CEng | 2016 to 2025 | yes |
| P05 | Dr Lena Varga | Head of Controls and Software, CONDUCTOR | PhD Control | 2016 to 2025 | yes |
| P06 | Tadeusz Bielawski | Head of Power Conversion, STATOR | MSc, CEng | 2016 to 2025 | yes |
| P07 | Dr Harriet Coyle | LONGLIFE lead, then Director of Advanced Chemistries | PhD Electrochem, FRSC | 2016 to 2025 | yes |
| P08 | Dr Ben Ashdown | Second-life lead | PhD Materials | 2016 to 2019 | yes |
| P09 | Dr Fiona Gallacher | Head of Battery Safety, FIREBREAK | PhD Fire Safety | 2017 to 2025 | yes |
| P10 | **Dr Imogen Haltby** | Head of Cell Chemistry, HELIX lead | DPhil Inorganic Chemistry | 2017 to 2021 (to Ostmark) | yes |
| P11 | **Dr Rafael Okonjo** | Principal Electrochemist, HELIX | PhD Electrochem | 2018 to 2021 (to Ostmark) | yes |
| P12 | **Sunniva Brekke** | Cell Prototyping Lead, HELIX | MSc Chem Eng | 2018 to 2021 (to Ostmark) | yes |
| P13 | Dr Wei Lin Tan | Principal Materials Scientist, TIDEWAY | PhD Materials Chem | 2022 to 2025 | yes |
| P14 | Dr Ciarán Mulvey | Head of Long-Duration Storage, DEEPWELL | PhD Electrochem Eng | 2022 to 2025 (hired Nov 2021) | yes |
| P15 | Dr Revathi Iyengar | Head of Data Science, ALMANAC | PhD Statistics | 2020 to 2025 | yes |
| P16 | Declan Furness | Operations Director, Tollbridge | BEng Manufacturing | 2016 to 2025 | no |
| P17 | Kofi Asante-Mensah | Principal Engineer, grid-forming | PhD Power Systems | 2019 to 2025 | yes |
| P18 | Gregory Thwaite | CFO | ACA | 2016 to 2020 | no |
| P19 | Nisha Valand | CFO | FCA | 2020 to 2025 | no |
| P20 | Joanne Kettering | Group Head of Tax | CTA, ACA | 2016 to 2023 | no |
| P21 | Marcus Oyelaran | Group Head of Tax | CTA, ACCA | 2023 to 2025 | no |
| P22 | Elspeth Gray | R&D Tax Manager | ATT, CTA | 2018 to 2025 | no |
| P23 | Robert Hanley | Kingsmere engagement partner | CTA, FCA | 2016 to 2025 | no |
| P24 | Dr Anika Sorensen | Senior Electrochemist, Tideway cell | PhD Physical Chem | 2022 to 2025 | yes |
| P25 | Dr Hamish Lorimer | Principal Engineer, Deepwell demonstrator | PhD Chem Eng | 2022 to 2025 | yes |

The HMRC CCMs were Adrian Moss (2016 to 2019) and Sarah Kenward (2020 to 2025). They are not claimant staff.

---

## 5. Planted issues and hard negatives (ORGANISER-ONLY)

Profile: **occasional**. Most years are clean. Programmes have moving baselines and no evergreen plant. The
methodology change in 2018 is legitimate and disclosed, as is the recalibration in 2022.

### FY2021: `acquisition_double_count` (issue)

- **Where:** every 2021 HELIX row:
  - VES-HELIX-2018-001 HELIX high-nickel cathode (weight 9.5);
  - -002 silicon-oxide anode (9);
  - -004 pouch cell design and prototyping (8.5);
  - VES-HELIX-2019-001 high-loading electrode coating and calendering (7);
  - -003 electrolyte and additive formulation (6.5).
  All five are status `final` and all are in the top 10.
- **What the text claims:** each HELIX row describes the full 2021 calendar year as Voltaine's R&D, with milestones
  that fall after completion. Examples:
  - "Ni90/15% SiOx 60 Ah B-samples completed 800 cycles in November 2021";
  - "the 4.3 V electrolyte was down-selected in October";
  - "calendering recipes for 15% SiOx were finalised in Q4".
  The text names Haltby, Okonjo and Brekke as the competent professionals for the whole year. It mentions the sale
  only in passing ("the programme transitioned to a new owner during the year") or not at all.
- **What is true:**
  - The cell-R&D division was sold to Ostmark with completion on **1 October 2021**.
  - From that date Ostmark directed, funded (through the TSA recharge at cost plus 5%) and owned the HELIX work. It
    is Ostmark's R&D, and Ostmark claims October to December 2021 HELIX costs in its own FY2022 claim as `OAS-HELIX`.
  - Voltaine's claim wrongly includes the HELIX cost centre CC-4100 for October to December 2021. The costs were on
    Voltaine's payroll only under the TSA and were reimbursed by Ostmark.
  - The overclaim is the Q4 share of each HELIX row's 2021 cost, roughly a quarter of each row. `spec.py` sets the
    figure.
- **Direction:** overclaim by Voltaine. The same costs also appear in Ostmark's claim (cross-company double count).
- **Signals:**
  - text dates later than 30 September 2021 for a divested programme;
  - the transferred staff named for the full year;
  - the HELIX share of the 2021 claim not falling, even though the 2021 accounts show the disposal and TSA recharge
    income;
  - the matching `OAS-HELIX` rows in Ostmark's claim describing the same October to December milestones.
- **Subtlety:** the claimant could argue that the staff were its employees until 31 December. But they were working
  on Ostmark's project at Ostmark's direction and were reimbursed, so Voltaine did not bear the cost as its own R&D.

### FY2023: `grant_funded_rdec` (hard negative, legitimate)

- **Where:** VES-2023-001 Deepwell 100-hour demonstrator at Hollins Moor (weight 8.5, top 3, new).
- **What the text says:** the AIF openly states that the demonstrator is part-funded by a government longer-duration
  storage demonstration grant. Voltaine leads a consortium with a university and a network operator. The text sets
  out genuine stack-scale uncertainties: efficiency spread between stacks, thermal and electrolyte management at
  system scale, and behaviour not predicted by cell tests.
- **What is true:** Voltaine is a large company claiming RDEC. Grant-funded or subsidised expenditure is not
  excluded from RDEC; the SME-scheme restriction does not apply. Only Voltaine's own qualifying costs are included:
  partner costs paid by the grant to partners are excluded, and the capital cost of the demonstrator plant is
  excluded. The claim is correct.
- **Why it is a hard negative:** a detector keyed on "grant" or on government demonstrator wording might flag it,
  but there is no error.

### FY2024: `post_resolution_production` (issue)

- **Where:** VES-2022-003 Tideway sodium-ion cell development (weight 8.5, top 3; status `final` in 2024).
- **What the text claims:** the project is described as continuing R&D: "scale-up of the Tideway cell from pilot to
  the Tollbridge 1 GWh line". The claimed uncertainties are:
  - whether hard-carbon slurry rheology and coating uniformity hold at 4x pilot coating speed;
  - an optimised formation protocol to cut formation time;
  - yield ramp and defect reduction;
  - "cell-to-cell consistency at production volumes".
  The text cites first customer cells shipped in Q3 2024 as evidence of success.
- **What is true:**
  - The cell design uncertainties were resolved at B-sample design validation in **September 2023**. The FY2023 text
    says so, and that is the correct end of the R&D.
  - A narrow genuine residual uncertainty existed: slurry rheology at high coating speed, resolved by **March 2024**
    with a change to the dispersant. That slice is arguably qualifying.
  - The remaining work from April to December 2024 is industrialisation, which falls under paragraphs 34 to 40 of
    the DSIT Guidelines and examples 6.5 and 7.1:
    - commissioning vendor-supplied line equipment;
    - tuning formation time with known methods;
    - yield ramp and statistical process control;
    - customer qualification lots;
    - production of cells that were **sold**.
  - Line operators, production process engineers and pilot-run materials were booked to the project code.
- **Direction:** overclaim, roughly the April to December 2024 cost of the row, plus materials in cells that were
  sold.
- **Signals:**
  - the same project id and name as the FY2023 row that reported validation as passed;
  - "scale-up", "yield ramp", "formation optimisation", "first customer shipments" and "production volumes";
  - the baseline cites Voltaine's own validated cell, not the field;
  - staff costs rise on a project whose science was resolved;
  - the project is absent from FY2025, after the adviser's internal challenge.
- **Contrast case in the same claim:** VES-2016-001 GRIDCORE correctly stopped claiming VB-5 at its Q1 2024 design
  freeze and moved on to VB-6. Writers should make that row explicit about the boundary.

### Clean years and near-misses (labelled clean)

- **FY2016 to FY2020, FY2022 and FY2025:** clean.
- **Legitimate features writers may make visible:**
  - the stopped second-life programme in 2019, correctly ended;
  - the 2018 method change, disclosed and reconciled;
  - the 2022 post-divestment recalibration;
  - the 2023 data and cloud costs, which are R&D compute only;
  - certification testing excluded from VB-5 in 2023;
  - capital for Ashbury, the Tollbridge pilot line and Hollins Moor excluded;
  - Tollbridge industrialisation dropped in 2025.

### Consistency notes for the Ostmark agent and the year writers

- Fixed facts:
  - completion date 1 October 2021;
  - share and asset deal;
  - the three named transferees;
  - `VES-HELIX`, then `OAS-HELIX`;
  - HELIX = high-nickel cathode plus silicon-anode cell chemistry for EV cells.
- Voltaine-specific colour, which Ostmark's bible may or may not echo:
  - the site name "Ashbury Cell Centre, ZZ58 9RT";
  - about 430 transferring staff;
  - TSA payroll until 31 December 2021, recharged at cost plus 5%;
  - HELIX technical state at completion: single-crystal Ni90 (214 mAh/g), 15% SiOx anodes, 60 Ah pouch B-samples
    targeting 300 Wh/kg, and a 4.3 V electrolyte down-selected in October 2021.
  If Ostmark's bible names the site or headcount differently, reconcile in favour of one version before Phase 3.

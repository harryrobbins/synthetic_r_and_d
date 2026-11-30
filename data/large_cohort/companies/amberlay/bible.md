# Amberlay Insurance Group plc: company bible

**Cohort 4, company n=9, slug `amberlay`.** Fictional. Single source of truth for all Amberlay claims FY2016–FY2025.

| Field | Value |
|---|---|
| Name | Amberlay Insurance Group plc |
| Company number | ZZ416424 |
| UTR | 9999997245 |
| Registered office and HQ | Amberlay House, 1 Weir Street, Calvermoor, ZZ59 7RW |
| SIC | 65120 (non-life insurance) |
| Year end | 31 December |
| Scheme | RDEC FY2016–FY2024; merged scheme FY2025 (period beginning 1 January 2025) |
| Adviser | Varden R&D Solutions LLP ("Varden"), throughout |
| Project prefix | `AMB` |
| Profile | Systemic: an expansive adviser plus, from 2021, a target-driven tax function; issues recur 2022–2025 |

## 1. Company profile

### History before 2016

Amberlay began in 1958 as the Calvermoor & District Motor Union, a mutual that insured the cars and vans of
textile-trade members in the northern market town of Calvermoor. It demutualised in 1994, floated in 1997 as
Amberlay plc, and grew through the price-comparison era of the late 2000s on the strength of very fast pricing
changes. By 2015 it was a top-six UK personal lines insurer: about 3.4m motor policies and 1.6m home policies, sold
direct (Amberlay Direct), through price-comparison websites, and through a broker channel. A commercial lines
division (Amberlay Commercial: SME property, liability and fleet) was added by acquisition in 2011. It reorganised
as Amberlay Insurance Group plc in 2013, with the regulated insurer Amberlay Insurance Limited beneath it. The R&D
claim is filed by the group company, which employs the data, technology and claims-innovation staff.

Amberlay's identity has always been "the pricing insurer": a business that wins by out-calculating its rivals. In
2013 it launched **Amberlay Roadmark**, a young-driver telematics product, at first with fitted black boxes from a
third-party supplier, and in 2015 with a smartphone-only version. The poor quality of the data from that supplier's
system was what set off the 2016 R&D push.

### Sites

| Site | Use | Years |
|---|---|---|
| Amberlay House, Calvermoor (ZZ59 7RW) | Group HQ, pricing, data science, tax and finance | Throughout |
| Haverfield Claims Centre (ZZ59 2LP) | Motor and home claims handling; PRISMATIC field trials | Throughout |
| Wrenford Contact Centre (ZZ58 4DE) | Sales and service; speech-analytics trials | Throughout; downsized 2020 |
| Sandpiper Quay Data Science Hub, Port Elsmere (ZZ57 9QA) | Opened in 2018 for SOLSTICE, TRIPLOCK and VERITAS; CV lab added 2019 | 2018 onwards |
| Calvermoor Innovation Garage (ZZ59 7RX) | Telematics test track and device lab next to HQ | 2016–2019; turned into a GPU and computer-vision lab in 2020 |
| Amberlay Europe DAC, eurozone hub | Post-Brexit EU branch; no R&D | 2019 onwards |

All R&D is carried out in the UK. An offshore testing supplier is used for business-as-usual regression testing
and has never been included in the claim.

### Divisions and products

- **Personal Lines:** motor (Amberlay Direct, Amberlay Roadmark telematics) and home. About 75% of gross written
  premium (GWP).
- **Commercial:** SME packages, fleet, and commercial property via brokers. About 20% of GWP.
- **Claims:** a single claims organisation. From 2021 it runs the Claims Automation Programme (internally "Project
  Prismatic"), which grew out of the PRISMATIC computer-vision R&D programme.
- **Amberlay Edge** (from 2024): a B2B arm that licenses Amberlay's claims models and copilots to other insurers and
  MGAs, and builds to order for them.

### Customers and competitors

Customers are UK households, young drivers, SMEs and fleets, reached through brokers. The main competitors (all
fictional) are **Hollinsby General** (a composite insurer), **Corvane Insurance** (a direct motor specialist),
**Peregrine Direct** (an aggregator-led insurer and the most aggressive on price) and **Northwold Telematics
Insurance** (a pure-play telematics insurer, folded into Corvane in 2019). Among mutuals, **Ellsworth Mutual
Insurance Society**, a UK mutual chargeable to Corporation Tax, is a competitor in home insurance and from 2024 an
Amberlay Edge customer.

### Ownership

Amberlay is listed on the main market and widely held. No controlling shareholder. A long-standing 9% holding by an
institutional investor. No change of control in the decade, and no acquisitions or disposals that affect the R&D
claim.

### Leadership over time

| Role | 2016–2020 | 2021–2025 |
|---|---|---|
| Group CEO | Fiona Castellane (left Dec 2020) | Marcus Ilesworth (previously CEO Personal Lines) |
| Group CFO | Philippa Grange (to 2021) | Nikhil Bhattacharya (from Jan 2022) |
| CTO | Dr Tobias Rennick (to mid-2023) | Rennick, then the role merges into the Chief AI Officer |
| Chief Data & Analytics Officer | Dr Helena Vasquez-Ridley (2016–2022) | Role lapses in 2023 |
| Chief AI Officer | n/a | Dr Anjali Mercer-Doyle (from Apr 2023) |
| Group Head of Tax | Simon Haverleigh (to 2020) | Charlotte Vane (from Feb 2021) |
| R&D Tax Manager | Dominic Rees-Hartley | Dominic Rees-Hartley |

### Culture of the R&D function

Amberlay has an actuarial core and an engineering outer ring. Pricing science is rigorous: experiments are
pre-registered, results go to a model governance committee, and models are documented to the standard the
insurance regulator expects. That culture produces strong contemporaneous records, such as model cards, experiment
logs and validation packs. The best-run programmes (TRAX, SOLSTICE, TERRA, TRIPLOCK, PRISMATIC) document their
baselines and end points well. The claims and digital teams are more product-led. From 2023, under pressure to
"show AI", the business labelled many GenAI features as copilots, and a product-led layer of LLM integrations grew
alongside the genuinely difficult work. The R&D function is about 920 people in 2016 (data scientists, ML
engineers, data engineers, actuarial modellers and research software engineers), rising to about 1,330 in 2025.

## 2. Financials (organiser bands; spec.py owns claim figures)

| FY | Turnover (£bn) | Headcount | R&D headcount | PBT (£m) | Notes |
|---|---:|---:|---:|---:|---|
| 2016 | 2.71 | 6,400 | 920 | 241 | Telematics push |
| 2017 | 2.84 | 6,550 | 940 | 118 | Personal injury discount rate cut hits reserves |
| 2018 | 2.97 | 6,700 | 960 | 262 | Recovery; Sandpiper Quay hub opens |
| 2019 | 3.12 | 6,900 | 1,010 | 289 | TRAX ends; PRISMATIC starts |
| 2020 | 3.05 | 6,750 | 1,060 | 371 | COVID: motor claim frequency collapses; premium refunds |
| 2021 | 3.26 | 7,100 | 1,190 | 318 | Claims Automation Programme launched |
| 2022 | 3.41 | 7,250 | 1,160 | 96 | Claims inflation, pricing-practice rules, hiring freeze |
| 2023 | 3.88 | 7,400 | 1,190 | 207 | Rate rises; GenAI pivot |
| 2024 | 4.31 | 7,600 | 1,240 | 402 | Strong margins; Amberlay Edge launched |
| 2025 | 4.62 | 7,800 | 1,330 | 436 | Agentic claims; Edge contracts |

Claimed qualifying expenditure (from the skeleton): £83.5m (2016), £85.3m, £87.1m, £94.5m, £103.3m, £121.8m,
£119.7m, £125.0m, £130.9m, £144.9m (2025). Staff costs dominate, at about 80–85% of QE, followed by EPWs from
contractor agencies and software. Before FY2024 there is no data and cloud category. (FY2024 is the first Amberlay
period beginning on or after 1 April 2023.)

**Project counts.** The project counts (394, 162, 134, 286, 188, 307, 133, 424, 193, 543) reflect how Varden groups
engineering epics into "projects" each year. In 2016 every epic carrying an R&D code was its own project. In
2017–18 epics were consolidated into features. Fine-grained epics came back for the 2019 PRISMATIC start-up, the 2021
programme launch, the 2023 GenAI wave and 2025. This is a change in project definition, not in staff-cost
apportionment. The apportionment method is constant (see §3).

## 3. How the R&D claim is run (applies to all years unless noted)

- **Tax function.** The Group Head of Tax owns the claim and the R&D Tax Manager, Dominic Rees-Hartley, runs it.
  Varden prepares the technical narrative, the cost model and the project list.
- **Adviser.** Varden R&D Solutions LLP is a volume-minded specialist. Its style is expansive scope and a confident
  marketing tone ("pioneering", "industry-first", "cutting-edge AI"). Its engagement partner is Jonathan Askew
  (2016–2020), then Tamsin Holloway (2021–2025). Fees are fixed until 2020. From FY2021 a success element is added,
  linked to benefit above the prior year. Charlotte Vane agreed to this.
- **Customer Compliance Manager (CCM).** As a large business Amberlay has an HMRC CCM. The relationship is rated
  low-risk to 2020. Holloway presents the R&D claim at the annual CCM meeting with a sampled pack of five projects.
  The CCM asked questions about PRISMATIC's boundary in 2022 and about GenAI in 2024. No enquiry was opened before
  2025, which is what lets the systemic issues persist.
- **Staff apportionment (constant method).** Since 2015 engineers have booked time weekly in the engineering
  time-recording system against epics. Each epic carries an R&D eligibility code ("R&D", "R&D-support/QIA", "BAU")
  set by the programme lead at epic creation and reviewed by Varden. Staff cost is apportioned from booked hours on
  coded epics, with QIA hours at 100% for named support roles. Varden reviews a sample: interviews with the leads of
  about 10% of coded epics, stratified by spend, each year.
- **2021 tooling change.** In 2021 the work-tracking tool was migrated to a new portfolio platform. The coding
  scheme and method were carried over unchanged and the CCM was told in advance. This is **not** methodology drift.
  No step change in staff cost results.
- **Weak point.** Codes are set by programme leads at epic creation. From 2023 the product-led GenAI teams set
  their own codes and Varden's review accepted them. This is the mechanism behind the 2023–2024 AI rebadging. Cost
  lines for software (to FY2023) and data and cloud (FY2024 onwards) are built by Varden from supplier invoices
  tagged to programmes, with no split between R&D and production use. This is the mechanism behind the 2022 and
  2024 cloud production costs.

## 4. Year-by-year chronicle

### FY2016 (1 Jan – 31 Dec 2016): telematics year

**Business.** Turnover £2.71bn, PBT £241m, headcount 6,400 (920 in R&D). Motor rates are rising after the 2015
insurance premium tax increase. Roadmark has 140,000 policies but disappointing loss ratios, because the supplier's
box and app data are noisy. CEO Fiona Castellane promises the market a "data-first insurer". Dr Helena Vasquez-Ridley is
appointed the first Chief Data & Analytics Officer in January. The Calvermoor Innovation Garage (a device lab and
small test track) opens in May. A new Hadoop/Spark cluster goes live.

**R&D strategy.** TRAX takes in-house the sensing and risk science that had been outsourced. LEDGER explores
blockchain under the 2016 hype, partly as an industry-consortium play. TERRA starts building property-level flood
modelling after the 2015–16 winter floods. The R&D budget is about £95m of gross spend.

**Claim process.** Haverleigh and Rees-Hartley run the claim, with Varden's Jonathan Askew preparing it. This is the
first year of Varden's epic-level mapping, so there are 394 projects. Apportionment follows booked hours, as above.
Clean year.

### FY2017: Ogden shock, SOLSTICE begins

**Business.** Turnover £2.84bn, but PBT halves to £118m. The February 2017 cut to the personal injury discount rate
forces large reserve strengthening on bodily-injury claims. Headcount 6,550 (940 in R&D). A cost-reduction
programme cuts marketing but protects pricing science. Dr Rhiannon Talbot joins as Head of Pricing Science, and Dr
Mei-Lin Hartigan joins to set up counter-fraud analytics.

**R&D strategy.** The board decides that pricing accuracy is the fastest route back to margin. SOLSTICE (a real-time
big-data pricing engine) and TRIPLOCK (fraud networks) start. TRAX moves from data plumbing to modelling. LEDGER's
parametric line closes. A one-off project studies early prediction of large bodily-injury claims, prompted by the
Ogden change.

**Claim process.** Unchanged method. Varden consolidates epics into features, giving 162 projects. Clean.

### FY2018: recovery and the Sandpiper Quay hub

**Business.** Turnover £2.97bn, PBT £262m, headcount 6,700 (960 in R&D). Sandpiper Quay Data Science Hub opens in Port
Elsmere in April. GDPR comes into force in May and leads to the ATLAS privacy programme. The LEDGER consortium pilot
meets its technical targets in Q3, but the four partner insurers decline to fund production, and LEDGER closes. The
TRAX driver-identification and risk-score workstreams reach their end points. Dr Elspeth Quayle joins to lead NLP.

**R&D strategy.** SOLSTICE is the largest programme, with its core engine, feature store and interpretable boosting.
TRAX makes a last bet, CrashSense: crash detection from the phone alone, so that boxes can be dropped. VERITAS starts
with medical-report extraction for whiplash claims, before transformers.

**Claim process.** 134 projects. Clean.

### FY2019: telematics ends, computer vision begins

**Business.** Turnover £3.12bn, PBT £289m, headcount 6,900 (1,010 in R&D). Northwold Telematics Insurance is folded
into Corvane. The market moves away from pure telematics as smartphone OS vendors tighten background sensor access.
In Q3 Amberlay abandons CrashSense. Dr Owen Prendergast, head of telematics, leaves in December, and Roadmark becomes
an ordinary product without further R&D. Dr Ravi Kalsi is hired from academia in March to start PRISMATIC, and the CV
lab opens at Sandpiper Quay. The TERRA flood model is codified after validation against the autumn 2019 floods.

**R&D strategy.** SOLSTICE is in full flow. TRIPLOCK adds ghost-broking detection. VERITAS adopts newly published
contextual language models. ATLAS experiments with GANs for synthetic data. PRISMATIC starts with a feasibility study
on 30,000 labelled claim photos.

**Claim process.** Epics are split finely for PRISMATIC set-up, giving 286 projects. CrashSense is claimed in full as a
failed project, with proper documentation (the hard negative). Clean.

### FY2020: COVID

**Business.** Turnover dips to £3.05bn because of premium rebates and lower motor exposure. PBT rises to £371m as
lockdowns collapse motor claim frequency. Headcount 6,750 (1,060 in R&D): Wrenford contact centre is downsized and
handlers move to home working. R&D headcount still grows, because physical inspections are impossible and photo
claims become essential. The Innovation Garage becomes a GPU and CV lab. Castellane announces her retirement in
September. SOLSTICE's core engine reaches its target in Q2, and the R&D boundary is closed before national roll-out.

**R&D strategy.** PRISMATIC is now the priority, adding repair-cost estimation. TRIPLOCK moves to graph neural
networks. VERITAS pretrains a domain-adapted transformer. TERRA moves to climate-conditioned scenarios. One-off COVID
projects include remote video inspection and mileage-shift recalibration.

**Claim process.** Haverleigh's last claim. 188 projects. The rate band changes in April (12% to 13%). Clean.

### FY2021: Claims Automation Programme (skeleton event)

**Business.** Turnover £3.26bn, PBT £318m, headcount 7,100 (1,190 in R&D, the decade's sharpest R&D hiring). Marcus
Ilesworth becomes CEO in January. In March he launches the **Claims Automation Programme** ("Project Prismatic"), a
£180m three-year plan to settle a third of motor claims straight through from customer photos by 2023. PRISMATIC's
damage segmentation is put into production for decision support in Q4. SOLSTICE and ATLAS close. The pricing-practices
reforms take effect from January 2022, so 2021 sees heavy (non-R&D) pricing remediation work. Charlotte Vane joins
as Group Head of Tax in February from a large accountancy firm, with a mandate to "maximise reliefs". The work-tracking
tool migration happens in Q2, with the method unchanged.

**R&D strategy.** PRISMATIC expands to seven workstreams: segmentation (closing), repair cost, total loss, on-device
capture guidance, straight-through decisioning, glass, and image-fraud detection. VERITAS adds liability
extraction. TERRA supports the regulator's 2021 climate stress test.

**Claim process.** Tamsin Holloway takes over at Varden. The success fee is introduced. 307 projects. Clean.
Holloway's narrative starts to call PRISMATIC "the UK's first end-to-end AI claims engine". That is marketing tone, but
the 2021 projects are genuine.

### FY2022: inflation shock

**Business.** Turnover £3.41bn, but PBT collapses to £96m. Claims inflation (used-car values, parts and labour)
combines with the loss of renewal margin under the pricing-practices rules. The heatwave in July and August brings a
surge of subsidence claims. A hiring freeze cuts R&D headcount to 1,160. Philippa Grange retires and Nikhil
Bhattacharya becomes CFO. Vasquez-Ridley leaves in December. PRISMATIC repair-cost and total-loss estimation reach their end
points. TRIPLOCK, VERITAS and TERRA's climate line close. PRISMATIC now runs on every motor claim, hosted on a
hyperscale cloud provider's GPU instances.

**R&D strategy.** Consolidate on PRISMATIC: straight-through decisioning, home damage and 3D reconstruction. Late in the
year, after public chat-style LLMs appear, the board asks for a GenAI strategy.

**Claim process.** With profits down, the CFO wants the RDEC to hold up. Vane asks Varden to "capture all PRISMATIC
compute". Varden adds a project, AMB-2022-002, "PRISMATIC national-scale inference and drift monitoring", and enters
the hyperscaler GPU invoices for live inference in the software line as "ML platform and compute subscriptions".
**Planted: `cloud_production_costs`** (see §8). 133 projects. The CCM asks a general question about where PRISMATIC's
R&D boundary lies. Holloway replies that "research continues at national scale".

### FY2023: the GenAI pivot

**Business.** Turnover £3.88bn as rate rises restore margins, PBT £207m, headcount 7,400 (1,190 in R&D). Dr Anjali
Mercer-Doyle joins as Chief AI Officer in April from a hyperscale cloud provider's research group. Rennick leaves in
June. Ilesworth tells investors that "every handler, underwriter and broker will have an AI copilot by 2025". Dr
Hannah Okafor-Wilde joins in July to head Applied AI Research. PRISMATIC's straight-through decisioning and home damage
workstreams close. Straight-through settlement reaches 33% of eligible motor claims.

**R&D strategy.** The COPILOT programme starts: a claims handler copilot, an underwriting submission copilot,
policy-wording retrieval, an evaluation harness and Broker Assist. The first three are genuine and hard. Broker Assist
is a product-team integration of a vendor LLM API.

**Claim process.** The period straddles 1 April 2023 (13% to 20%). There is still no data and cloud category for this
period, because it began on 1 January 2023. The GenAI product squads code their epics "R&D" themselves, and Varden
accepts them. **Planted: `ai_rebadging`** on AMB-2023-004 Broker Assist. 424 projects, the result of fine-grained
GenAI epics.

### FY2024: copilots at scale; Amberlay Edge

**Business.** Turnover £4.31bn, PBT £402m, headcount 7,600 (1,240 in R&D). The claims copilot rolls out to about
3,800 handlers in Q2. Amberlay Edge launches in September under Gareth Pryderi-Price, with Kalsi as technical
lead, to sell PRISMATIC and copilot capability to other insurers. PRISMATIC's 3D and video work closes, ending the
programme. Amberlay fine-tunes its first open-weight domain model.

**R&D strategy.** Domain fine-tuning, inference cost reduction, evaluation, and Edge's multi-tenant adaptation
research. The contact-centre team ships a "Contact Centre Copilot" built on a vendor LLM.

**Claim process.** This is the first Amberlay period with a **data and cloud** cost category, and Varden fills it from
the hyperscaler invoices tagged to COPILOT. **Planted: `cloud_production_costs`** on AMB-2023-002 (live inference for
all handlers after roll-out) and **`ai_rebadging`** on AMB-2024-002 Contact Centre Copilot. 193 projects. The CCM asks
how Amberlay separates GenAI R&D from deployment. Holloway's answer cites the evaluation harness. No enquiry is
opened.

### FY2025: merged scheme, agents, Edge contracts

**Business.** Turnover £4.62bn, PBT £436m, headcount 7,800 (1,330 in R&D). Agentic claims orchestration is piloted on
low-complexity motor claims. Amberlay Edge signs a development agreement with Ellsworth Mutual in February to build a
claims triage engine for Ellsworth's home book.

**R&D strategy.** Close out the domain LLM, claims copilot and underwriting copilot workstreams. Start agentic
orchestration, calibrated abstention and multimodal assessment.

**Claim process.** This is the first merged-scheme period, and the contracting-out rules now decide who claims.
Varden includes the Ellsworth engine as Amberlay R&D. **Planted: `contracted_out_double_claim`** on AMB-2025-003. There
are 543 projects, because Varden splits COPILOT and Edge epics finely. No overseas costs are claimed. The offshore
testing supplier is excluded, as in every year.

## 5. R&D programmes

All baselines move: each year's achievement becomes the next year's baseline (no evergreen plants for Amberlay).
Project IDs are in `bible.json`.

### AMB-P01 TRAX: telematics sensing and driver-risk inference (2016–2019)

- **Field:** computer science, specifically signal processing and machine learning on inertial and GNSS sensor data.
- **Lead:** Dr Owen Prendergast. Others: Dr Lucia Fenwright (CrashSense), Callum Strachan (ingestion).
- **Baseline (Jan 2016):** the supplier's boxes give threshold alerts only. Phone apps drain 10–15% of the battery
  and miss trip starts. Published methods for detecting transport mode reach about 85% on curated data. There are
  no methods for telling the driver from a passenger, or one household driver from another, on uncurated phones.
  GNSS errors of 20–50 m in urban canyons inflate speed scores.
- **Advance sought:** reliable trip, driver and event inference from consumer phones and low-rate boxes, plus a
  claims-validated risk score that is stable across devices.

| Year | State of the art at start → achieved |
|---|---|
| 2016 | Driver/passenger 91% on Android, 78% on iOS. Impact-direction estimation 82% on the test track. Ingestion assembles trips exactly once in testing. Battery use 3% on Android. Risk score adds 6 Gini points but is unstable across devices. |
| 2017 | iOS driver identification 93%. Device-normalised risk score is stable. Delta-v validated on 1,100 crashes; event reconstruction closes. Ingestion trip loss under 0.01%; closes. GNSS correction halves urban speed error; closes. |
| 2018 | Credibility weighting for new customers validated; risk score closes Q2. Per-household driver identification characterised; closes Q3. CrashSense starts: phone sensors saturate at 8–16 g with background sampling gaps. |
| 2019 | CrashSense sensor fusion (audio and GNSS deceleration) falls short of the severity accuracy needed, and OS changes cut background access further. **Abandoned in Q3 2019.** Programme ends. |

**End:** December 2019. The product continues as business as usual without R&D. A 2025 one-off (AMB-2025-016)
revisits crash detection using new OS-level interfaces.

### AMB-P02 LEDGER: permissioned ledgers (2016–2018)

- **Field:** computer science, specifically distributed systems and applied cryptography.
- **Lead:** Kwame Adebayo-Ross.
- **Baseline (2016):** open-source permissioned ledger frameworks manage tens of transactions per second, with all
  data visible to all nodes. Smart-contract oracles cannot handle weather data that is revised after the event.
- **Advance sought:** 500 tps with selective disclosure across five insurer nodes; deterministic parametric
  settlement.
- **Year by year:**
  - 2016: 60 tps with channel confidentiality.
  - 2017: 420 tps. A multi-oracle commit-reveal scheme gives deterministic settlement, and the parametric line
    closes. Hash-commitment identity attestations work, and that line closes.
  - 2018: the four-insurer pilot reaches 500 tps with selective disclosure.
- **End:** Q3 2018, when the technical targets were met and the consortium declined to fund production. R&D closed
  correctly. This is not a planted hard negative.

### AMB-P03 SOLSTICE: real-time big-data pricing (2017–2021)

- **Field:** computer science (low-latency large-scale ML systems) and statistical learning.
- **Lead:** Dr Rhiannon Talbot. Others: Kwame Adebayo-Ross (platform, 2018–2021), Callum Strachan (feature store).
- **Baseline (2017):** the 2016 in-memory prototype scores 600-factor GLMs in 100 ms. Tree ensembles over 3,000
  factors take seconds. Single-node boosting libraries run out of memory at 200m rows. Training/serving skew costs 2–3
  Gini points. Published constrained boosting loses about 60% of the accuracy gain over GLMs on insurance data.
- **Advance sought:** 50 ms p99 at 2,000 quotes per second for 3,000-factor ensembles; reproducible distributed
  training; point-in-time-correct streaming features; interpretable constrained models; proxy-discrimination testing
  without protected attributes.

| Year | State of the art at start → achieved |
|---|---|
| 2017 | 50 ms p99 at 1,200 factors, with latency rising non-linearly in tree depth. Distributed boosting runs on 200m rows but is not reproducible. |
| 2018 | Compiled traversal reaches 3,000 factors at 50 ms, but only at 1,400 quotes/s. Batch features are skew-free. Constrained boosting keeps 70% of the gain. Reproducible on fixed clusters. |
| 2019 | Sharding and speculative pre-scoring reach 2,000 quotes/s. Streaming features are point-in-time correct. Shape functions extracted. Distributed training closes. |
| 2020 | Consistent scoring during model hot-swap solved; the core closes in Q2 (roll-out excluded). Feature store closes. Interaction tables extracted. Proxy testing begins and finds two partial proxies. |
| 2021 | Proxy method validated; constrained boosting stable across refreshes. Programme closes. |

### AMB-P04 TERRA: geospatial peril modelling (2016–2022)

- **Field:** earth sciences (computational hydrology) and remote sensing.
- **Lead:** Dr Sebastian Moorcroft.
- **Baseline (2016):** commercial flood maps at postcode or 50 m grid resolution. Full 2D hydraulic models cannot run
  at the scale of 29m properties. Subsidence rated on 1 km soil grids. Rural geocoding errors have a median of 180 m.
- **Advance sought:** property-level flood depth with uncertainty; property-level subsidence from InSAR; climate
  scenarios to 2050.
- **Year by year:**
  - 2016: fluvial surrogate depth error 0.3 m.
  - 2017: pluvial flooding added (0.4 m). Geocoding median error 25 m.
  - 2018: flood defences and per-property uncertainty added. InSAR densification under vegetation.
  - 2019: flood model validated and codified; the flood line ends Q4 2019. Subsidence surge forecasting.
  - 2020: subsidence model finalised. Climate scenarios begin.
  - 2021: climate scenarios extended to subsidence; supports the climate stress test.
  - 2022: uncertainty reporting completed and the programme closes. Heatwave soil-moisture triage is a one-off.
- **End:** 2022. Later one-offs (pluvial nowcasting 2023–24, national InSAR 2024, neural surrogate 2025) are
  separate projects.

### AMB-P05 TRIPLOCK: fraud network analytics (2017–2022)

- **Field:** computer science, specifically graph algorithms, entity resolution and graph ML.
- **Lead:** Dr Mei-Lin Hartigan. Others: Dr Ingrid Solvang (from 2019).
- **Baseline (2017):** a rules-based fraud scorecard. Pairwise entity matching does not scale beyond a few million
  records. Static community detection floods investigators with legitimate clusters.
- **Advance sought:** entity resolution over 45–60m records robust to deliberate variation; detection of rings as
  they form; GNN scoring at full graph scale.
- **Year by year:**
  - 2017: learned blocking (1,000× fewer comparisons, but weak on transliterated names). Temporal motifs (40% fewer
    false alerts).
  - 2018: character-level models restore recall. Incremental graph updates catch slow rings, but compute grows
    super-linearly.
  - 2019: entity resolution closes at 60m records. Ring refresh runs in 2 hours. Ghost-broking detection catches 60%
    at quote.
  - 2020: ring detection closes. GNN scales to 20m nodes by sampling. Ghost-broking detection holds through lockdown.
  - 2021: temporal GNN runs on the full 60m-node graph. Ghost-broking closes.
  - 2022: cold-start handling added; the programme closes.

### AMB-P06 VERITAS: document intelligence (2018–2022)

- **Field:** computer science, specifically NLP and document layout analysis.
- **Lead:** Dr Elspeth Quayle.
- **Baseline (2018):** clinical NLP models are trained on US hospital notes. Open-source OCR handles print but not
  boxed handwriting. Medico-legal reports are not processed by machine at all.
- **Advance sought:** reliable extraction from UK medico-legal and engineer reports, from handwritten forms, and
  from long documents; a domain language model.
- **Year by year:**
  - 2018: BiLSTM-CRF reaches F1 0.78.
  - 2019: contextual language models with domain adaptation reach 0.86. Layout analysis works on printed forms.
  - 2020: medical extraction closes. Domain transformer pretraining adds 6 F1 points. Handwriting reaches 86%.
  - 2021: handwriting reaches 91% and closes. Hierarchical encoders handle 30-page reports. Liability extraction
    begins.
  - 2022: hedged and negated statements handled. The long-document model is evaluated and becomes **the COPILOT
    baseline**. The programme closes.

### AMB-P07 ATLAS: privacy-preserving data engineering (2018–2021)

- **Field:** computer science, specifically privacy engineering, differential privacy and generative models.
- **Lead:** Joaquim Ferreira-Lund.
- **Baseline (2018):** k-anonymity destroys the fine geography that pricing needs. There is no method for proving
  erasure across training snapshots. Early GANs lose rare-event correlations.
- **Year by year:**
  - 2018: utility-preserving pseudonymisation.
  - 2019: verifiable erasure logs (that work closes). DP budgets for reinsurer sharing. GAN marginals reproduced.
  - 2020: DP sharing closes. Conditional and privacy-constrained GANs.
  - 2021: synthetic data closes, and the programme ends.

### AMB-P08 PRISMATIC: computer-vision claims automation (2019–2024)

- **Field:** computer science, specifically computer vision and deep learning.
- **Lead:** Dr Ravi Kalsi. Others: Dr Lucia Fenwright (modelling lead 2019–2024), Dr Adaeze Nwosu (ML platform from
  2021).
- **Baseline (2019):** published instance segmentation trained on general imagery misses subtle damage on
  reflective paint. No published method maps image damage to repair operations and cost. Calibration methods assume
  independent model errors. Multi-view reconstruction needs calibrated cameras and matte surfaces.
- **Advance sought:** segmentation by panel, repair-cost and total-loss prediction from customer photos,
  straight-through decisions with calibrated confidence, and later 3D and video measurement.

| Year | State of the art at start → achieved |
|---|---|
| 2019 | Feasibility: 0.61 mean IoU by panel. |
| 2020 | Multi-task 0.74 IoU (0.55 in poor light). Repair/replace agreement 81%, cost MAPE 38%. |
| 2021 | Segmentation robust to lighting; closes Q3. Hidden-damage priors bring cost MAPE to 22%. Total-loss accuracy 88% (false-total rate 4%). Capture guidance 210 ms per frame. Straight-through settlement 18%. Image-fraud detectors work on reuse. |
| 2022 | Cost MAPE 15%; closes Q3. False-total rate 2.6%; closes. Guidance under 150 ms; closes. Image fraud closes. Copula calibration brings straight-through to 33%. Home damage 0.63 IoU. 3D reconstruction within 4 mm on matte panels. |
| 2023 | Straight-through decisioning closes. Home damage closes. 3D within 7 mm on reflective paint. Video matches stills. |
| 2024 | 3D within 5 mm; closes. Video beats stills by 20%; closes. **Programme ends.** |

**Boundary note:** the 2021 production decision-support roll-out, and all live inference from then on, are outside R&D.
The 2022 claim nonetheless includes live inference (see §8).

### AMB-P09 COPILOT: LLM underwriting and claims copilots (2023–2025)

- **Field:** computer science, specifically NLP, large language models and ML evaluation.
- **Lead:** Dr Elspeth Quayle (technical). Others: Dr Hannah Okafor-Wilde (fine-tuning and evaluation), Dr Anjali
  Mercer-Doyle (executive sponsor), Dr Adaeze Nwosu (inference platform).
- **Baseline (early 2023):** VERITAS's long-document encoder (2022) for extraction. Hosted vendor LLMs hallucinate
  policy terms and lose facts in long claim files. Layout-aware extraction reaches 72% on submissions. Fixed-size
  retrieval chunking splits definitions from the clauses that use them. No validated automatic evaluation for
  regulated outputs.
- **Advance sought:** 95% citation-faithful answers over claim files; over 95% field accuracy on complex submissions;
  automated judging that agrees with experts (kappa above 0.75); a domain model close to frontier quality at a
  fraction of the cost; calibrated abstention; safe agentic orchestration.

| Year | State of the art at start → achieved |
|---|---|
| 2023 | Claims copilot with verification reaches 91% faithfulness. Submission extraction 88%. Clause-aware retrieval improves accuracy from 71% to 86%. LLM-as-judge kappa 0.58. Broker Assist: vendor integration only (plant). |
| 2024 | Timelines and contradiction detection reach 94%. Table recovery 94%. Retrieval closes. Judge ensembles reach kappa 0.77. Fine-tuned 7–8B model matches the frontier model on 6 of 9 tasks at 22% of the cost. Speculative decoding and quantisation added. Contact Centre Copilot: vendor integration (plant). Claims copilot rolled out in Q2; live inference included in the claim (plant). |
| 2025 | Domain model closes Q3. Claims copilot reaches 96% and closes. Underwriting copilot closes. Evaluation harness closes. Agentic orchestration, conformal abstention, multimodal assessment and KV-cache sharing start. |

**End:** the programme continues beyond 2025. The core workstreams of 2023–24 all reach their end points in 2025.

### AMB-P10 EDGE: Amberlay Edge partner solutions (2024–2025)

- **Field:** computer science, specifically transfer learning and multi-tenant ML.
- **Lead:** Dr Ravi Kalsi (technical). Gareth Pryderi-Price is the commercial owner.
- **Baseline (2024):** PRISMATIC and COPILOT models need about 20× more labels to reach in-house performance on another
  insurer's data. There is no proven tenant-isolation scheme for shared foundation models.
- **Year by year:**
  - 2024 (AMB-2024-003, Amberlay-directed): 90% of in-house performance with 5% of labels.
  - 2025: tenant-isolation guarantees; closes. AMB-2025-003 Ellsworth engine (plant).

## 6. People

| ID | Name | Role | Qualifications | From–to | CP |
|---|---|---|---|---|---|
| P01 | Fiona Castellane | Group CEO | BA Economics, FCII | 2016–2020 | No |
| P02 | Marcus Ilesworth | CEO Personal Lines; Group CEO from 2021 | MA Mathematics, FIA | 2016–2025 | No |
| P03 | Dr Helena Vasquez-Ridley | Chief Data & Analytics Officer | PhD Statistics | 2016–2022 | Yes |
| P04 | Dr Tobias Rennick | CTO | PhD Distributed Systems, CEng | 2016–2023 | Yes |
| P05 | Dr Anjali Mercer-Doyle | Chief AI Officer | PhD ML; ex-hyperscaler research | 2023–2025 | Yes |
| P06 | Dr Owen Prendergast | Head of Telematics Science (TRAX) | PhD Signal Processing | 2016–2019 | Yes |
| P07 | Dr Lucia Fenwright | Principal Data Scientist (CrashSense); PRISMATIC modelling lead | PhD inertial sensing | 2016–2024 | Yes |
| P08 | Kwame Adebayo-Ross | Distributed Systems Lead (LEDGER, SOLSTICE platform) | MSc Distributed Computing | 2016–2021 | Yes |
| P09 | Dr Rhiannon Talbot | Head of Pricing Science (SOLSTICE) | PhD Statistical Learning, FIA | 2017–2022 | Yes |
| P10 | Dr Sebastian Moorcroft | Head of Catastrophe & Geospatial (TERRA) | PhD Hydrology | 2016–2022 | Yes |
| P11 | Dr Mei-Lin Hartigan | Head of Counter-Fraud Analytics (TRIPLOCK) | PhD Graph Algorithms | 2017–2022 | Yes |
| P12 | Dr Ravi Kalsi | Head of Computer Vision (PRISMATIC); Edge technical lead | PhD Computer Vision | 2019–2025 | Yes |
| P13 | Dr Elspeth Quayle | NLP Lead (VERITAS); COPILOT technical lead | PhD Computational Linguistics | 2018–2025 | Yes |
| P14 | Joaquim Ferreira-Lund | Privacy Engineering Lead (ATLAS) | MSc Applied Cryptography | 2018–2021 | Yes |
| P15 | Dr Hannah Okafor-Wilde | Head of Applied AI Research | PhD NLP | 2023–2025 | Yes |
| P16 | Gareth Pryderi-Price | MD, Amberlay Edge | MBA, ACII | 2024–2025 | No |
| P17 | Simon Haverleigh | Group Head of Tax | CTA, ACA | 2016–2020 | No |
| P18 | Charlotte Vane | Group Head of Tax | CTA, ACA | 2021–2025 | No |
| P19 | Dominic Rees-Hartley | R&D Tax Manager | ACA, CTA | 2016–2025 | No |
| P20 | Philippa Grange | Group CFO | ACA | 2016–2021 | No |
| P21 | Nikhil Bhattacharya | Group CFO | ACA | 2022–2025 | No |
| P22 | Dr Adaeze Nwosu | Head of MLOps & ML Platform | PhD HPC | 2021–2025 | Yes |
| P23 | Callum Strachan | Senior Data Engineer (streaming) | MSc Computer Science | 2016–2023 | Yes |
| P24 | Dr Ingrid Solvang | Principal Research Scientist, graph and fraud ML | PhD ML | 2019–2025 | Yes |
| P25 | Jonathan Askew | Varden engagement partner (external) | ACA | 2016–2020 | No |
| P26 | Tamsin Holloway | Varden engagement partner (external) | CTA | 2021–2025 | No |

The product owners of the GenAI squads (Broker Assist, Contact Centre Copilot) are deliberately **not** named as
competent professionals. In the text they appear only as "the digital product team". This is a quiet signal.

## 7. Notes for AIF writers (all years)

- Before 2019, no transformers or LLMs. BERT-style contextual models may appear from 2019 in VERITAS only. No
  "generative AI" or "copilot" before 2023, and no "agentic" before 2024 (the subrogation feasibility study,
  AMB-2024-004, is the first use).
- Blockchain appears only in 2016–2018 (LEDGER).
- Every project ends its R&D at a stated technical end point, and roll-out is excluded. Clean texts say so
  explicitly.
- Varden's house style is confident and slightly salesy: "pioneering", "industry-leading", "first in the UK
  insurance market". Clean projects still have strong, specific baselines underneath this style. Planted projects
  have the style without the substance.

## 8. ORGANISER ONLY: planted issues and hard negatives

The profile is systemic. One adviser (Varden, on a success fee from FY2021) and a target-driven Head of Tax (Vane,
from 2021) together give recurring issues in FY2022–FY2025. FY2016–FY2021 are clean, apart from the legitimate
failed project in FY2019.

### FY2019: hard negative `failed_project`, AMB-2018-001 TRAX CrashSense smartphone crash-severity estimation (weight 7.0, rank 5)

- **What the text says:** the baseline is phone accelerometers saturating at 8–16 g, irregular background sampling,
  and no published method for estimating severity from phones alone. The hypothesis was that fusing audio
  transients with GNSS deceleration would let delta-v be reconstructed through the saturation. In sled tests and
  140 real crash traces, severity class accuracy reached 64% against a target of 85%. An OS update in 2019 cut
  background sampling further. The project was abandoned in Q3 2019 and the findings were written up.
- **The truth:** genuinely R&D and correctly claimed. Failure counts (paras 10 and 38). Costs are modest and
  time-bounded (Jan–Sep 2019), and staff moved to PRISMATIC afterwards. It must not be flagged.

### FY2022: `cloud_production_costs`, AMB-2022-002 PRISMATIC national-scale inference and drift monitoring (weight 7.5, rank 2)

- **What the text says:** "research into running deep vision models at national claims scale". It claims novel drift
  detection for image models in shifting photo populations, and "large-scale experimental inference across the full
  claims population to characterise model behaviour".
- **The truth:** PRISMATIC damage segmentation went into production in Q4 2021 and repair-cost and total-loss
  estimation in 2022. About 85% of the project's cost is hyperscaler GPU instances, storage and hosting serving
  every live motor claim, plus the ML platform team's on-call operations. The genuine element is a two-person
  drift-detection study (Nwosu), about 15% of cost. In addition, FY2022 began before 1 April 2023, so cloud
  computing was not a qualifying category at all. Varden entered the invoices in the **software** line as "ML
  platform and compute subscriptions". **Note for spec.py:** model this as a software-line overclaim. The issue key
  is still `cloud_production_costs`.
- **Signals:** the baseline talks about "scale" and "national roll-out". The uncertainty is about cost and
  throughput. The R&D period equals the accounting period. A large software line compared with staff. It appears in
  the year after go-live.

### FY2023: `ai_rebadging`, AMB-2023-004 COPILOT Broker Assist (weight 7.0, rank 3)

- **What the text says:** "pioneering generative AI research to give brokers instant, accurate answers on appetite
  and products". It claims an uncertainty over "hallucination mitigation" and "complex integration with legacy
  broker systems", and "novel prompt architectures".
- **The truth:** the digital product team called a hosted vendor LLM API from the existing broker portal, with prompt
  templates and off-the-shelf vector retrieval over about 200 product guides. There were no baseline metrics and
  no experiments beyond user acceptance testing. All squad members were coded at 100% R&D. It is routine (grey
  areas 2, 5 and 9). No competent professional is named.
- **Signals:** vendor names fictionalised as "a leading foundation model provider". Buzzwords. Uncertainty framed as
  integration and user adoption. No end point other than "launch". Contrast with the genuine AMB-2023-002 and
  AMB-2023-006 in the same programme.

### FY2024: `ai_rebadging`, AMB-2024-002 COPILOT Contact Centre Copilot (weight 7.0, rank 4)

- **What the text says:** "a novel generative AI assistant that understands customer intent in real time and
  recommends next-best actions", with claimed uncertainties about latency and "orchestration of multiple AI
  services".
- **The truth:** call summaries and suggestions from a vendor LLM inside the existing CRM, with vendor guardrails
  and prompt engineering. The latency was met by the vendor's streaming API as configured. It is business as usual.
  The whole contact-centre digital squad (including product managers and the UX designer) is claimed.
- **Signals:** product features, CRM integration, "seamless", adoption metrics as outcomes. It reuses phrasing from
  the 2023 Broker Assist text, which is a cross-year boilerplate signal.

### FY2024: `cloud_production_costs`, AMB-2023-002 COPILOT claims handler copilot (weight 8.5, rank 1)

- **What the text says:** a genuine and strong technical narrative (contradiction detection, timeline construction,
  91% → 94% faithfulness). The data and cloud line is described as "GPU inference for large-scale evaluation of
  faithfulness across live claim files".
- **The truth:** the R&D content is real. But the copilot rolled out to about 3,800 handlers in Q2 2024, and the data
  and cloud line includes all of the hyperscaler inference and hosting for production use from then on, about 70%
  of the project's cloud spend. Only the offline evaluation runs and the pre-roll-out experiments qualify. This is a
  cost-line plant inside a project whose qualification is otherwise sound. It is the hardest Amberlay case.
- **Signals:** the data and cloud cost is large relative to staff for an evaluation activity. "Live claim files"
  appears in the description of evaluation. The roll-out is mentioned in passing.

### FY2025: `contracted_out_double_claim`, AMB-2025-003 EDGE Ellsworth Mutual claims triage engine (weight 7.0, rank 5)

- **What the text says:** "Amberlay extended its PRISMATIC and COPILOT foundations to a new multi-peril home-claims
  triage capability", with real technical uncertainties (diffuse damage, multimodal triage). Ellsworth is described
  only as a "deployment partner".
- **The truth:** this is a development agreement dated February 2025. Ellsworth's data science team (its own
  competent professionals) wrote the technical specification, the acceptance metrics and the experimental plan.
  Ellsworth owns the foreground IP, pays time and materials (so Amberlay bears no financial risk), and approves each
  milestone. Ellsworth is a UK mutual chargeable to Corporation Tax and carrying on a trade, so it is the
  decision-maker under the merged scheme (CTA09 s1133). The contractor exception does not apply. Ellsworth claims the
  R&D. Amberlay's claim for the same work is a double claim.
- **Signals:** revenue-generating work for a named partner. Edge's commercial lead appears in the text. "Partner
  requirements" and "acceptance criteria" are mentioned. Amberlay's own 2024 Edge workstream (AMB-2024-003),
  Amberlay-directed and legitimate, is the contrast.

### Hard-negative-like legitimate items (not in the skeleton; for reviewers)

- **LEDGER (2018):** R&D closed when the targets were met and the consortium declined. This is correct.
- **SOLSTICE core (2020) and PRISMATIC workstreams (2021–2024):** each closes at a stated end point before roll-out.
  These are clean contrasts to the 2022 and 2024 plants.
- **The 2021 tooling migration** is not methodology drift.

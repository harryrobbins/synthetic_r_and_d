# Cindral Bank Group plc: company bible (cohort 4, company n=1)

Fictional. Single source of truth for every Cindral claim, overview and AIF row, FY2016 to FY2025. Figures in the
claims come from `spec.json` only; the financials below are context for narrative and must not be quoted as claim
figures.

| Item | Value |
|---|---|
| Company | Cindral Bank Group plc (claimant: the group's UK R&D employing company files the claim; all R&D staff are employed by it) |
| Company number / UTR | ZZ950858 / 9999985988 |
| SIC | 64191 (banks) |
| Registered office and HQ | Cindral House, 1 Mercer Row, Hallowgate, ZZ51 9YA |
| Year-end | 31 December (accounting periods are calendar years) |
| Scheme | Large-company RDEC FY2016 to FY2024; merged scheme FY2025 |
| Adviser | Kingsmere Partners LLP (large accountancy firm; conservative, methodology-led). Lead partner Fiona Kerr throughout |
| HMRC relationship | Large Business; a Customer Compliance Manager (CCM). CCM 2016 to 2020: "R. Thackeray"; 2021 to 2025: "J. Bhatt" (fictional HMRC staff; mention only as "the CCM") |
| Project-ID prefix | `CIN-` (programmes `CIN-P01` to `CIN-P11`) |

## 1. Company profile

### History before 2016

Cindral traces its roots to the Cinder Vale Permanent Building Society, founded in Hallowgate in 1861 to finance
millworkers' terraces. In 1998 it merged with Aldral Bank, a regional commercial bank with a strong small-business
book. The merged group demutualised in 2000 as Cindral Bank, and the name joins the two ("Cinder" + "Aldral"). It
listed on the main market in 2001. Through the 2000s it grew by buying regional mortgage books, and in 2006 it
bought a card-acquiring business that became **Paycast**, its merchant payments arm. Cindral came through 2008 without
state capital, but it took heavy impairments on commercial property. From 2010 to 2015 it was a cautious,
cost-focused bank: it cut its branch network from 740 to 560 and ran its technology mostly through outsourcing.

In 2014 the board appointed Dr Ewan Strachan as Group CTO, after a long career in exchange and payment-network
engineering, and set a "re-engineer the bank" agenda. Strachan brought engineering back in-house and in 2015 founded
**Cindral Labs**, a small applied-research unit, at the Calder Point technology campus. FY2015 was the first year
Cindral claimed RDEC at scale. Before that it had made modest claims under the old large-company scheme.

### Shape of the group (2016)

- **Retail Banking:** about 11m personal customers, current accounts, savings, the Cindral Go mobile app (launched in
  2013) and a 560-branch network.
- **Mortgages:** the UK's ninth-largest mortgage book, mostly prime owner-occupied, plus a buy-to-let brand.
- **Business & Commercial Banking:** the Aldral heritage; SMEs and the mid-market.
- **Paycast:** merchant acquiring, payment gateway and card processing for about 240,000 merchants.
- **Group Technology & Operations**, which includes Cindral Labs. All R&D sits here, plus engineering squads embedded
  in the business lines from 2019.

### Sites (all fictional)

| Site | Postcode | Use |
|---|---|---|
| Cindral House, Hallowgate | ZZ51 9YA | Group HQ, executive, tax and finance |
| Calder Point technology campus, Ashbridge | ZZ52 4LT | Group Technology, Cindral Labs (from 2015), the main R&D site |
| Ellismoor Operations Centre | ZZ54 2HD | Operations, fraud operations, contact centre; mainframe data centre |
| Kestle Wharf, London | ZZ58 1QW | Paycast engineering, treasury quant team, a Labs outpost (opened 2017) |
| Pelbrook House, Kirkhaven | ZZ56 7RB | Pelbrook Finance (acquired 2023); engineering folded into Calder Point by 2024; site kept for lending ops |
| Second data centre, Ferrisby | ZZ55 8NN | Active-active region (from 2021) |

An offshore IT services provider (fictional; "a large Indian IT services firm") supplied externally provided workers
for testing and mainframe work until 2024. Kingsmere kept its costs out of R&D lines where the work was not R&D, and
from FY2025 excluded all overseas EPW costs (see FY2025).

### Competitors (fictional)

Thrushmere Bank and Northcrest & Lyle (larger high-street peers), Fernmouth Building Society (a mutual), and the
app-only challengers Quillo and Brightling, whose rapid growth in 2016 to 2019 drove Cindral's mobile and open-banking
investment. Paycast competes with "a US payments platform" and "a Dutch acquirer".

### Ownership and governance

Listed plc with a widely held register. Board chair: Sir Lionel Ashworth-Gale (2012 to 2021), then Catriona Mayhew
(2021 to 2025). Neither features in the claims.

### Leadership over time

| Role | 2016–2019 | 2020–2021 | 2022–2025 |
|---|---|---|---|
| Group CEO | Alasdair Fenwick | Harriet Okafor-Lindqvist | Harriet Okafor-Lindqvist |
| Group CFO | Harriet Okafor-Lindqvist | Malcolm Pryde | Malcolm Pryde |
| Group CTO | Dr Ewan Strachan | Dr Ewan Strachan (retires end 2021) | Nadia Verhoeven (CTDO) |
| Group Head of Tax | Moira Duncan (to 2018); Stephen Brandsma (2019) | Stephen Brandsma (leaves mid-2021); Philippa Rowntree | Philippa Rowntree |

### Culture of the R&D function

Strachan's Labs culture was academic and documentation-heavy. Every Labs project has a "technical question
register", a living list of the open technical questions, each with a hypothesis, the experiments run and the
outcome. Projects close formally with a "codification note". This is the evidence base Kingsmere relies on, and
it makes Cindral's claims unusually good at stating start and end points. Labs staff publish at workshops (under
pseudonymised affiliations in this dataset) and keep a reading log of the state of the art, so baselines cite
published methods and their limits.

There are two cultural shifts. In 2019 the bank moved to an agile "tribes and squads" model. R&D work then moved out
of Labs into product squads, and timesheet discipline weakened (this is the root of the FY2019 issue). From 2023
the AI boom brought a strong business pull: colleague-productivity sponsors wanted their tools badged as AI
innovation, which is the root of the FY2024 issue. Throughout, the bank's risk culture makes it conservative about
claiming deployment work, and most programmes have clean, documented R&D boundaries.

## 2. Year-by-year chronicle

Turnover means total operating income. Headcount is group FTE at the year-end. R&D headcount is the FTE spending
any material time on claimed projects. These are bible context, not claim figures.

| FY | Turnover | Headcount | R&D headcount | PBT |
|---|---:|---:|---:|---:|
| 2016 | £4.62bn | 31,400 | 1,850 | £1.04bn |
| 2017 | £4.78bn | 30,900 | 1,960 | £1.12bn |
| 2018 | £4.95bn | 29,800 | 2,050 | £1.21bn |
| 2019 | £5.06bn | 29,100 | 2,240 | £1.09bn |
| 2020 | £4.41bn | 26,700 | 2,010 | £0.31bn |
| 2021 | £4.69bn | 25,900 | 2,180 | £1.38bn |
| 2022 | £5.52bn | 25,600 | 2,310 | £1.86bn |
| 2023 | £6.31bn | 26,800 | 2,720 | £2.41bn |
| 2024 | £6.18bn | 26,200 | 2,690 | £2.17bn |
| 2025 | £6.24bn | 25,800 | 2,880 | £2.26bn |

### Claim process baseline (applies unless a year says otherwise)

- **Ownership:** the Group Head of Tax owns the claim. Daniel Osei (R&D Tax Manager, from 2017) runs it day to day.
  Kingsmere Partners prepares the technical narratives with the programme leads, checks eligibility and computes
  the claim. The claim is filed with the CT600 in the December after the year-end, and the CCM is briefed at the
  annual Business Risk Review.
- **Apportionment method (agreed with the CCM in 2016 and confirmed in writing in 2017):**
  - Labs staff log time against project codes weekly.
  - Engineers outside Labs are sampled. Each quarter a stratified random sample of 12% of named engineers on
    R&D-coded projects completes a two-week detailed time diary. Role-level R&D percentages are derived from the
    diaries and applied to the rest of that role cohort on the project.
  - Product owners, delivery managers, testers doing confirmatory or UAT work, and release staff are excluded by role.
  - Project starts and ends follow the technical question register.
- **EPW and subcontractors:** EPW at 65% where connected rules do not apply. University collaborations are rare and
  small.
- **Software:** licences dedicated to R&D environments only.
- **Data and cloud (from FY2023):** only training and experimentation compute in segregated R&D tenancies. Production
  hosting and inference are excluded.

### FY2016: mobile, ledgers and Labs at full speed

Low rates and the ring-fencing preparations (the ring-fenced bank goes live in 2019) squeezed margins, but
profits were healthy. Fenwick's strategy was "mobile first, branch light": Cindral Go passed 4m active users. The
challengers' apps raised customer expectations, and Strachan expanded Labs to about 180 people. Distributed ledgers
were at peak hype, and Cindral joined a six-bank consortium to test ledger-based interbank netting (LODESTONE),
with Labs supplying the core engineering. The R&D budget grew strongly.
- **Programmes active:** OPALINE (mobile authentication and offline payments) and LODESTONE. Plus big-data one-offs
  on the new distributed compute cluster: streaming events, AML scenarios, a deep-learning card-fraud model.
- **Claim process:** the baseline method's first full year. Kingsmere ran a methodology workshop with the CCM in
  June 2016; the CCM accepted the sampling design. Moira Duncan is Head of Tax.
- **Colour:** Paycast won a regional transit contract, which became the fare-aggregation project. The Kestle Wharf
  lease was signed for 2017.

### FY2017: ledgers peak and a dead end

Good year. The Brexit referendum aftermath brought planning for an EU-passporting entity, which is not R&D.
LODESTONE reached its throughput targets, but the consortium's ambition to hide amounts on the ledger led to the
zero-knowledge confidential-transfer project. It failed: proof generation was more than 20 times too slow, and Labs
abandoned it in September 2017. Kingsmere claimed it in full as a legitimate failed project. OPALINE biometrics
went into field trial. PSD2's regulatory technical standards on strong customer authentication were finalised in
November, and LINCHPIN began. Voice biometrics (ECHO) started at the Ellismoor contact centre.
- **Claim process:** unchanged. Daniel Osei joined in March 2017 to own the R&D-tax evidence pack, including the
  technical question registers. The CCM confirmed the sampling method in writing in July 2017 after a desk review of
  FY2015–16.
- **Colour:** Kestle Wharf opened. Branch count fell to 520.

### FY2018: open banking, the move to real-time

Open banking went live in January 2018 and GDPR applied from May. OPALINE biometrics and LODESTONE closed with
codification notes: the consortium chose not to go to production, and Cindral's team moved to other work. Strachan
reorganised Labs around real-time data. WATCHTOWER (real-time payment fraud scoring) and SLIPSTREAM (the posting
consistency engine at the heart of core-banking modernisation) started. GDPR prompted VEILMIST (synthetic data,
privacy). Fewer, larger projects: Kingsmere pushed to consolidate small codes, so the project count falls in this
year.
- **Claim process:** Moira Duncan retired at year-end. Kingsmere flagged that SLIPSTREAM sat inside a much larger
  migration programme and agreed a narrow scope: only the consistency engine and later the mainframe-coexistence
  reconciliation, with migration, re-platforming and account moves excluded. The CCM was briefed.
- **Colour:** a two-day app outage in October during a mainframe change, which was not an R&D event, sharpened the
  board's appetite for SLIPSTREAM.

### FY2019: squads, a new tax head and methodology drift

Profit dipped on final PPI provisions before the August 2019 deadline. Ring-fencing went live on 1 January. In April,
Strachan's agile transformation moved most engineers into about 140 cross-functional squads in 18 "tribes". Labs
shrank to a 60-person research core, and programme work streams were run by squads (WATCHTOWER in the Financial Crime
tribe, LINCHPIN in the Open Banking tribe). Stephen Brandsma joined as Group Head of Tax in January with a brief
from the CFO to "make the tax function self-sufficient". He took the staff-cost apportionment in-house and narrowed
Kingsmere's FY2019 engagement to narrative drafting and arithmetic review. LINCHPIN's risk engine, OPALINE's
malware work and ECHO's voice biometrics all closed with clean end points. WATCHTOWER's graph mule-detection stream
began.
- **Claim process (changed; this is the planted issue):** the diary-sampling method no longer fitted squads, because
  people moved between squads and timesheets lapsed. Brandsma replaced it with a "squad allocation" method:
  - each squad's Jira epics were tagged R&D or non-R&D;
  - a squad whose quarter's epics were majority R&D-tagged counted at 100% of squad cost for that quarter, including
    product owners, agile coaches, testers and release engineers.

  It was presented internally as "simpler and better evidenced (Jira is contemporaneous)". It was not discussed with
  the CCM before filing, and the September 2020 filing pack described it in one line as "apportionment based on
  contemporaneous delivery-tool data". Kingsmere's review letter notes that "apportionment was outside the scope of
  our review". See section 6.
- **Colour:** Cindral Go was rebuilt as a native app. Confirmation of Payee build completed ahead of the 2020
  launch. Marek Wieczny moved to lead the Payments tribe and left the bank in 2020.

### FY2020: the pandemic cost programme

COVID-19 caused a sharp profit fall from expected-credit-loss provisions. Payment holidays and government-backed
emergency lending stretched operations; staff moved to home working within three weeks. In June,
Okafor-Lindqvist (CEO from January 2020; Fenwick retired) announced the **Resilience Programme**:
- £400m of cost savings;
- 120 branches closed (to about 380);
- 2,000 roles removed;
- a group R&D budget cut of about 15%.

New squad starts were frozen for six months. WATCHTOWER and SLIPSTREAM were protected because fraud and resilience
were the board's priorities. LINCHPIN closed. VEILMIST's federated-learning idea was cut back to a feasibility
study. ASSAY began because the bureau data had become unreliable. ECHO turned to synthetic-voice spoofing after
fraud attempts using voice conversion. Emergency loan origination platforms were built at speed. This was routine
engineering, and Kingsmere excluded it except for the synthetic-document detection one-off.
- **Claim process:** for FY2020, Brandsma (preparing for the CCM's 2021 Business Risk Review, and with squads
  shrinking) reinstated a diary-sampling basis adapted to squads. Twelve per cent of squad members were sampled on
  rotating two-week diaries, with role exclusions restored. He described this as "refinement". FY2019 was not
  revisited or amended. Kingsmere's full scope returned for FY2020 at Pryde's insistence (Pryde became CFO in 2020).
  Claimed staff costs fall back accordingly, which is part of the visible FY2020 dip.
- **Colour:** fraud operations lost 30% of capacity to redeployment for months, so the fraud-alert ranking one-off
  followed. The quantum annealing pilot found no advantage; it is claimed as small R&D.

### FY2021: recovery

Profits rebounded as impairment provisions were released. WATCHTOWER real-time scoring and SLIPSTREAM's consistency engine
and reconciliation closed cleanly; the active-active ledger stream continued with the new Ferrisby data centre.
WATCHTOWER graph detection was the year's largest project. PORTCULLIS began with cryptographic inventory discovery,
driven by Dr Lucia Ferrante after NIST's post-quantum process reached its third round. VEILMIST federated learning went
ahead with three partner banks. Strachan retired at year-end. NFT and tokenisation hype gave rise to only one small
tokenised-deposit pilot.
- **Claim process:** Brandsma left in June 2021. Philippa Rowntree (ex-Kingsmere, CTA) became Group Head of Tax in
  July and restored a formal annual methodology note to the CCM (the new CCM, J. Bhatt, from 2021). The FY2020
  method was documented and accepted. FY2019 was not raised by either side.

### FY2022: rate rises and closures

Rising Bank Rate widened margins sharply. Nadia Verhoeven became Group Chief Technology and Data Officer. WATCHTOWER,
SLIPSTREAM, VEILMIST and ECHO all closed with codification notes; production operations were excluded from 2023.
TRIPWIRE started in response to rising authorised-push-payment (APP) scams and the regulator's signals on mandatory
reimbursement. PORTCULLIS moved to hybrid post-quantum TLS after NIST announced its selections in July. The project
count falls (consolidation under Verhoeven's portfolio office, which merged small codes into programme work
streams).
- **Claim process:** stable. Rowntree introduced a project-level "R&D boundary sign-off" by the competent
  professional at each programme close.

### FY2023: Pelbrook and the first LLM assistants

Record profits. On **1 June 2023** Cindral acquired **Pelbrook Finance Ltd**, a small UK digital lender (about 420
staff, 140 in engineering) based at Pelbrook House, Kirkhaven, whose cash-flow underwriting engine complemented ASSAY.
Pelbrook's engineering was folded into Group Technology from September, and its CTO Callum Rennie became Director of
Lending Engineering. Pelbrook's pre-acquisition R&D stays in Pelbrook's own claim for its period; Cindral claims Pelbrook
engineers only from 1 September 2023, when they became employees of the claimant company. Integration of
Pelbrook's platform onto group systems is excluded as routine.

LAMPLIGHTER launched in March after the late-2022 arrival of ChatGPT-style assistants. Dr Ines Albuquerque was
recruited as Head of AI Engineering. ASSAY's cash-flow underwriting closed in Q3 with a clean boundary: productionisation
and monitoring were excluded. That is good practice, though not a scheduled hard negative.
- **Claim process:** the rate changes on 1 April 2023 (13% to 20%). Data and cloud costs became qualifying from April.
  Kingsmere included only R&D-tenancy GPU training and experimentation, excluding production inference. The
  acquisition is explained in the CCM note.

### FY2024: AI everywhere

A slight profit dip on deposit-margin compression. The PSR mandatory APP-scam reimbursement regime began on
7 October 2024, so TRIPWIRE was the most strategic programme. LAMPLIGHTER expanded: a domain-adapted model, an agentic
dispute workflow, and the **colleague knowledge assistant** sponsored by Jonah Whitlock's Colleague Productivity
function, the planted issue. A board "AI ambition" target required "AI R&D" to reach a set share of the
technology portfolio, which put pressure on the classification of AI work.
- **Claim process:** same method. Kingsmere's team was stretched across many AI claims that season. Their
  challenge on the knowledge assistant was answered by a sponsor-written technical summary and a sign-off from
  a senior engineer in the Colleague Productivity tribe, not by Albuquerque, who was on leave in the review window
  (see section 6). This was the last full RDEC year.

### FY2025: merged scheme

Steady year. The merged scheme applied (period beginning 1 January 2025). Cindral performs its own R&D as
decision-maker; it does no contract R&D for customers. Kingsmere ran a contracted-out review and found nothing to
claim as contractor. Overseas EPW (the offshore testing provider) was excluded in full, with no qualifying exception
claimed. The colleague knowledge assistant was not claimed in FY2025: Albuquerque, back in post, classified its
2025 work as product enhancement. FY2024 was not amended. TRIPWIRE coaching detection and PORTCULLIS hybrid TLS
closed with codification notes. LAMPLIGHTER's customer assistant moved to the voice channel.
- **Claim process:** unchanged method; the first merged-scheme computation. Rowntree's CCM note covers the scheme
  change and the overseas exclusion.

## 3. R&D programmes

Statuses and IDs are as in `bible.json`. **Baselines move every year**: there is no evergreen project at Cindral.
Each year's AIF baseline for a continuing work stream must start from the previous year's achieved result given
here.

### CIN-P01 OPALINE: mobile authentication and device security (2016–2019)

- **Field:** computer science: mobile security, pattern recognition.
- **Lead:** Marek Wieczny; science lead Dr Saoirse Callaghan; Dr Lucia Ferrante (crypto).
- **Starting baseline (2016):** academic touch-dynamics studies reported 5–10% equal error rate (EER) in controlled
  lab sessions, with features computed server-side. Commercial behavioural biometrics were web-only. Host card
  emulation (HCE) existed with cloud-based limited-use keys but assumed frequent connectivity.
- **Advance sought:** passive continuous authentication computed on the handset that generalises across the Android
  and iOS device fleet and resists imitation; offline-capable HCE credentials with bounded replay risk; malware
  detection from inside the app sandbox.
- **Year by year:**
  - **2016:** behavioural biometrics reached 4.1% EER on a 1,200-user lab cohort with on-device features under
    15 ms (CIN-2016-001). The HCE key-ladder scheme was prototyped (CIN-2016-002). Feasibility on fingerprint key
    binding across fragmented keystores (CIN-2016-013). Location-risk one-off (CIN-2016-023).
  - **2017:** in field data, EER rose to 9% on unseen handsets. Device normalisation and per-model calibration
    brought it to 3.8% across 140 handset models. HCE was validated in a 4,000-user staff pilot and ended in Q3
    2017. Malware detection started (CIN-2017-004) from a signature baseline that missed repackaged variants.
  - **2018:** adversarial training cut imitation-attack success from 12% to 2.5%. Biometrics ended Q3 2018. Malware
    detection moved to behavioural detection, catching 83% of repackaged variants (from 41%).
  - **2019:** malware false positives cut to 0.02% of sessions. Ended mid-2019; programme closed.
- **End:** closed in 2019 with codification notes. National roll-outs are excluded.

### CIN-P02 LODESTONE: distributed-ledger settlement (2016–2018)

- **Field:** computer science: distributed systems and applied cryptography.
- **Lead:** Dr Lucia Ferrante; architecture Dr Ewan Strachan.
- **Starting baseline (2016):** PBFT-family permissioned ledgers were demonstrated at a few hundred tps on four LAN
  nodes. Netting on a ledger relied on a central operator to break gridlock. Zero-knowledge proof systems were
  practical only for simple statements, with proofs taking minutes.
- **Advance sought:** 1,000+ tps with deterministic finality across six WAN nodes; operator-free gridlock resolution;
  confidential transfers with regulator view keys.
- **Year by year:**
  - **2016:** 420 tps on six WAN nodes (CIN-2016-003). Escrow with late oracle inputs (CIN-2016-004). Corridor
    simulation (CIN-2016-017).
  - **2017:** 1,350 tps via batching, with a deterministic gridlock-resolution algorithm. Escrow closed mid-2017. KYC
    utility one-off (CIN-2017-011). **CIN-2017-001 zero-knowledge confidential transfers:** hypothesis that zk-SNARK
    circuits for transfer validity could prove in under 2 s. Measured 40–90 s per transfer. Three optimisations
    (circuit flattening, a precomputed fixed-base table, batching proofs) reduced this only to about 22 s.
    Abandoned September 2017. A legitimate failure.
  - **2018:** privacy-segregated channels and node recovery at 1,350 tps. Targets met; the consortium declined
    production; codification note June 2018.
- **End:** closed June 2018. No later Cindral DLT work except small one-offs (2021 and 2025 tokenised-deposit pilots,
  outside the programme).

### CIN-P03 LINCHPIN: PSD2 and open banking R&D cores (2017–2020)

- **Field:** computer science: security engineering, distributed systems, machine learning.
- **Lead:** Gareth Llewellyn-Hughes; Elspeth Monro (payments); Dr Kofi Mensah-Barlow (risk models).
- **Starting baseline (2017):** fraud models scored one channel at a time, with offline calibration. The draft
  financial-grade API profile gave no proven way to propagate consent revocation across resource servers at scale.
  Transaction categorisation was keyword-based, about 70% accurate on own-bank data, and worse on third-party
  descriptors.
- **Advance sought:** a cross-channel calibrated risk engine whose measured fraud rates support the
  transaction-risk-analysis exemption within 100 ms; revocation propagation under 2 s at 3,000 requests/s with
  introspection under 50 ms; robust categorisation of heterogeneous third-party data; decoupled SCA with dynamic
  linking on wearables.
- **Year by year:**
  - **2017:** single-channel engine plus calibration design (CIN-2017-002). Consent feasibility (CIN-2017-005).
  - **2018:** cross-channel calibration in progress. Consent core built. Categorisation started with character-level
    CNNs (CIN-2018-004).
  - **2019:** risk engine met per-channel thresholds in a six-month back-test and ended Q3 2019. Consent core ended
    Q1 2019. Categorisation reached 81% with character-level CNNs, and pre-trained language representations were
    trialled late in the year. Decoupled SCA started (CIN-2019-004).
  - **2020:** categorisation reached 92% and ended Q2. Decoupled SCA was verified and ended. Programme closed.
- **End:** 2020. Standard API build, developer portal and regulatory reporting are excluded throughout.

### CIN-P04 WATCHTOWER: real-time fraud ML (2018–2022)

- **Field:** computer science: machine learning, streaming systems.
- **Lead:** Dr Kofi Mensah-Barlow; Dr Anjali Deshpande (models); Dr Henrik Saltmarsh (graph, from 2019).
- **Starting baseline (2018):** hourly batch fraud scoring on payments. The 2017 shadow neural model suffered
  batch/live feature skew. Graph neural network methods (inductive neighbourhood sampling, published 2017) were
  shown on static graphs of under 1m nodes.
- **Advance sought:** score every Faster Payment before release in under 50 ms with fresh behavioural aggregates;
  point-in-time-correct features; mule-network detection on a 40m-node, rapidly changing graph; adaptation to
  abrupt drift with 30–90-day label delay.
- **Year by year:**
  - **2018:** 50 ms single-model scorer (CIN-2018-001). Feature store started (CIN-2018-005).
  - **2019:** all-rail ensembles at p99 38 ms. Feature store verified and ended. Graph stream started (CIN-2019-001)
    on static snapshots. **FY2019 methodology-drift year: see section 6.**
  - **2020:** online recalibration through the pandemic. Incremental graph embeddings: mule recall from 34% to 52%.
    Drift stream started (CIN-2020-002).
  - **2021:** real-time scoring ended Q3. Temporal message passing: recall 67%. Proxy labels from disputes.
  - **2022:** streaming temporal graph at 2m edges/hour: recall 74%. Drift stream ended Q2. Graph stream ended
    December. Programme closed.
- **End:** December 2022. Production model operations and retraining are excluded from 2023. Successor work is
  TRIPWIRE, which addresses a different, new problem.

### CIN-P05 SLIPSTREAM: real-time ledger core (2018–2022)

- **Field:** computer science: distributed data systems.
- **Lead:** Rory McAllister; Dr Ewan Strachan.
- **Starting baseline (2018):** event-sourcing practice assumed single-writer aggregates. The bank's mainframe
  ledger posted in overnight batches. Published change-data-capture tools did not preserve the semantic order of
  batch reversals.
- **Advance sought:** exactly-once posting with multi-writer pooled and joint balances and real-time reads; live
  partition rebalancing; sub-second two-way reconciliation with the mainframe; active-active across two regions
  with bounded exposure on partition.
- **Year by year:**
  - **2018:** single-region prototype (CIN-2018-002).
  - **2019:** live rebalancing; multi-writer correctness by model checking. CDC reconciliation started (CIN-2019-002).
  - **2020:** bulk-event behaviour under payment holidays. CDC reached sub-second for single postings; reversal
    ordering still open. Active-active started (CIN-2020-006).
  - **2021:** consistency engine ended Q2. CDC solved reversal ordering and ended Q1. Active-active
    partition-tolerant posting tested by fault injection.
  - **2022:** active-active proven in failover drills; ended Q3. Programme closed.
- **End:** 2022. Migration of 11m accounts (2021–2024) is excluded throughout.

### CIN-P06 VEILMIST: privacy engineering (2018–2022)

- **Field:** computer science / mathematics: privacy-preserving data analysis.
- **Lead:** Dr Fen Zhou.
- **Starting baseline (2018):** generative adversarial networks for tabular data lost rare categories and temporal
  order. Differential privacy was used in a handful of public deployments, but not for interactive analyst
  workloads in banking. Federated learning had been demonstrated on mobile keyboards with near-identical clients.
- **Advance sought:** synthetic transaction histories that preserve fraud motifs, with formal privacy; an
  interactive DP query service with budget tracking; federated mule detection across banks with heterogeneous
  data.
- **Year by year:**
  - **2018:** first GAN generator (CIN-2018-003). Record-linkage one-off.
  - **2019:** conditional tabular plus sequence generators preserve motifs. DP service started (CIN-2019-003).
  - **2020:** DP training of generators; utility loss measured. Adaptive budget work. Federated feasibility study.
  - **2021:** generator ended Q2; DP service ended Q3. Federated learning with three partner banks started
    (CIN-2021-002).
  - **2022:** personalised federated layers recovered 90% of centralised performance. Ended Q4; programme closed.
- **End:** 2022. Dr Zhou left in 2023.

### CIN-P07 ECHO: voice and language (2017–2022)

- **Field:** computer science: speech and language processing.
- **Lead:** Dr Oluwaseun Adeyemi.
- **Starting baseline (2017):** i-vector speaker verification degraded heavily on 8 kHz compressed telephony.
  Recurrent intent models needed many examples per intent.
- **Advance sought:** text-independent verification under 2% EER on telephony; intent recognition with few-shot rare
  intents; detection of synthetic and converted speech.
- **Year by year:**
  - **2017:** 6.5% EER (CIN-2017-003). Intent recognition started at 79% (CIN-2017-008).
  - **2018:** neural speaker embeddings gave 3.1% EER. Intent reached 88%.
  - **2019:** 1.9% EER plus replay detection; voice biometrics ended Q2. Intent reached 91%. Accent adaptation
    one-off.
  - **2020:** intent reached 93% with transformer fine-tuning and ended. Spoof detection started (CIN-2020-003)
    after voice-conversion attacks.
  - **2021:** spoof miss rate cut from 18% to 7%. Complaint speech analytics one-off.
  - **2022:** miss rate under 3% on the bank's attack corpus; ended Q4. Programme closed.
- **End:** 2022. The 2023 and 2024 voice-clone one-offs are outside the programme.

### CIN-P08 ASSAY: credit decision science (2020–2025)

- **Field:** computer science: machine learning (interpretable and sequence models).
- **Lead:** Dr Beatrix Hale; Callum Rennie from 2023.
- **Starting baseline (2020):** bureau-led scorecards. Gradient-boosted models gave reason codes that flipped between
  near-identical applicants. Cash-flow features were untested under payment holidays.
- **Advance sought:** stable, regulator-acceptable explanations from cash-flow models; fairness for thin-file
  applicants; then transformer models on raw transaction sequences with explanations fit for adverse-action
  notices.
- **Year by year:**
  - **2020:** attribution-stability measurement (CIN-2020-001).
  - **2021:** monotonic boosted models with stable reason codes. Thin-file fairness started (CIN-2021-003).
  - **2022:** robustness under inflation shift. Thin-file error disparity halved; ended Q2.
  - **2023:** cash-flow underwriting ended Q3; productionisation excluded. Sequence model started (CIN-2023-003);
    pre-trained on 6bn transactions. Real-time affordability from the Pelbrook engine (CIN-2023-004).
  - **2024:** affordability ended Q1. Calibration across Cindral and Pelbrook populations.
  - **2025:** explanations for sequence models. Counterfactuals one-off (CIN-2025-004). Continues beyond FY2025.

### CIN-P09 PORTCULLIS: post-quantum cryptography (2021–2025)

- **Field:** computer science: applied cryptography and security engineering.
- **Lead:** Dr Lucia Ferrante; Elspeth Monro.
- **Starting baseline (2021):** no tool could find cryptographic calls in vendor binaries and mainframe code. NIST
  had post-quantum finalists, but there was no HSM support. Hybrid key exchange had been shown only in browser
  experiments.
- **Advance sought:** complete cryptographic inventory; hybrid post-quantum TLS and signatures in the payment estate
  within HSM throughput and authorisation latency; post-quantum key exchange on older handsets.
- **Year by year:**
  - **2021:** inventory discovery started (CIN-2021-001).
  - **2022:** 96% of calls found; ended Q3. Hybrid TLS started after NIST's July 2022 selections (CIN-2022-001).
  - **2023:** HSM-resident hybrid exchange; overhead cut from 11 ms to 3 ms. Card-authorisation signatures
    (CIN-2023-009).
  - **2024:** moved to the final FIPS 203 parameters (August 2024); key rotation under HSM session limits.
    Signatures ended Q4. Mobile ML-KEM started (CIN-2024-005).
  - **2025:** hybrid TLS proven at peak volume; ended Q3 2025. Mobile ended Q2. Programme closed.
- **End:** Q3 2025. Estate rollout is excluded.

### CIN-P10 LAMPLIGHTER: LLM assistants (2023–2025)

- **Field:** computer science: natural language processing and machine learning.
- **Lead:** Dr Ines Albuquerque; Dr Kofi Mensah-Barlow.
- **Starting baseline (2023):** hosted foundation models with standard retrieval-augmented generation gave
  unsupported financial statements in 6–9% of answers on the bank's 4,000-question test set. Summarisation metrics
  did not detect omitted regulatory facts.
- **Advance sought:** under 0.5% unsupported statements; omission-free complaint summaries; a domain-adapted model
  that beats larger general models on regulated accuracy; verifiably safe agent tool use.
- **Year by year:**
  - **2023:** attribution verifier cut unsupported statements to 1.4% (CIN-2023-001). Omission detector
    (CIN-2023-002). Advice-boundary harness (CIN-2023-005). Distillation and narrative one-offs.
  - **2024:** multi-turn conversations reached 0.6%. Long-file summarisation. Domain model by continued
    pre-training (CIN-2024-004). Agentic disputes (CIN-2024-003). **Colleague knowledge assistant
    (CIN-2024-001): the planted ai_rebadging, see section 6.**
  - **2025:** voice channel (speech-recognition errors propagating into grounding). Preference tuning of the
    domain model. Multi-step agents with pre-conditions. Tool-call verification (CIN-2025-001). Quantisation
    (CIN-2025-003). Complaints ended Q2.
- **End:** continues beyond FY2025.

### CIN-P11 TRIPWIRE: APP scam prevention (2022–2025)

- **Field:** computer science: machine learning, behavioural signal processing.
- **Lead:** Dr Anjali Deshpande; Dr Henrik Saltmarsh.
- **Starting baseline (2022):** fraud models targeted unauthorised fraud. No published method detected a genuine
  customer being coached. Remote-access tool detection relied on app lists that the OS no longer exposed.
- **Advance sought:** detect coaching in real time before payment confirmation; detect remote-access control from
  telemetry; trace cash-out through mules in minutes; detect machine-generated scam content.
- **Year by year:**
  - **2022:** offline classifier, AUC 0.81 (CIN-2022-002). Remote-access detection (CIN-2022-003).
  - **2023:** real-time in-journey detection. Remote-access detection ended Q3. Temporal graph cash-out
    (CIN-2023-006).
  - **2024:** adversarial retraining as scripts adapt after the reimbursement rules. Cash-out within 4 minutes;
    ended Q3. Generated scam text (CIN-2024-002).
  - **2025:** coaching detection ended Q3. Multimodal scam content. Live-call scam detection (CIN-2025-002).
- **End:** coaching stream Q3 2025; other streams continue.

### Status convention in `bible.json`

Multi-year work streams use `new`, `continuing` and `final`. One-off single-year projects are marked `new` and their
summary says they completed in-year.

## 4. People

| ID | Name | Role | Qualifications | FY | CP |
|---|---|---|---|---|---|
| P01 | Alasdair Fenwick | Group Chief Executive | MA Economics; ACIB | 2016–2019 | No |
| P02 | Harriet Okafor-Lindqvist | Group CFO (to 2019), Group CEO (from 2020) | BSc Mathematics; FCA | 2016–2025 | No |
| P03 | Malcolm Pryde | Group CFO | BCom; CA | 2020–2025 | No |
| P04 | Dr Ewan Strachan | Group CTO; founder of Cindral Labs | PhD Distributed Systems | 2016–2021 | Yes |
| P05 | Nadia Verhoeven | Group Chief Technology and Data Officer | MSc Computer Science | 2022–2025 | Yes |
| P06 | Dr Kofi Mensah-Barlow | Head of Applied Research (Labs); WATCHTOWER lead | PhD Machine Learning | 2016–2025 | Yes |
| P07 | Dr Lucia Ferrante | Principal Cryptographer; LODESTONE and PORTCULLIS lead | PhD Cryptography | 2016–2025 | Yes |
| P08 | Marek Wieczny | Head of Mobile Engineering; OPALINE lead | MSc Software Engineering | 2016–2020 | Yes |
| P09 | Dr Saoirse Callaghan | Behavioural Biometrics Lead | PhD Pattern Recognition | 2016–2019 | Yes |
| P10 | Gareth Llewellyn-Hughes | Head of Open Banking Engineering; LINCHPIN lead | BSc Computer Science; CISSP | 2017–2021 | Yes |
| P11 | Dr Anjali Deshpande | Principal Data Scientist, then Head of Scam Prevention Science; TRIPWIRE lead | PhD Computer Science | 2018–2025 | Yes |
| P12 | Rory McAllister | Chief Architect, Core Banking; SLIPSTREAM lead | BSc Computing | 2016–2023 | Yes |
| P13 | Dr Fen Zhou | Privacy Engineering Lead; VEILMIST lead | PhD Statistics | 2018–2023 | Yes |
| P14 | Dr Oluwaseun Adeyemi | Speech Technology Lead; ECHO lead | PhD Speech Signal Processing | 2017–2022 | Yes |
| P15 | Dr Beatrix Hale | Head of Credit Decision Science; ASSAY lead | PhD Statistics | 2019–2025 | Yes |
| P16 | Callum Rennie | Director of Lending Engineering (ex-CTO Pelbrook) | MEng Computer Science | 2023–2025 | Yes |
| P17 | Dr Ines Albuquerque | Head of AI Engineering; LAMPLIGHTER lead | PhD NLP | 2023–2025 | Yes |
| P18 | Jonah Whitlock | Director of Colleague Productivity; sponsor of the knowledge assistant | MBA; PRINCE2 | 2022–2025 | No |
| P19 | Dr Henrik Saltmarsh | Principal ML Engineer, graph and streaming | PhD Computer Science | 2019–2025 | Yes |
| P20 | Elspeth Monro | Payments Technology Director (Paycast) | BEng; MSc Information Security | 2016–2025 | Yes |
| P21 | Moira Duncan | Group Head of Tax | ACA; CTA | 2016–2018 | No |
| P22 | Stephen Brandsma | Group Head of Tax; introduced squad allocation | CTA; LLB | 2019–2021 | No |
| P23 | Philippa Rowntree | Group Head of Tax (ex-Kingsmere) | ACA; CTA | 2021–2025 | No |
| P24 | Daniel Osei | R&D Tax Manager | CTA; BSc Physics | 2017–2025 | No |
| P25 | Fiona Kerr | Lead Partner, Kingsmere Partners LLP (external) | CTA; MEng | 2016–2025 | No |

Writers should name competent professionals in AIF text where natural, for example "the uncertainty was confirmed
by Dr Ferrante, Principal Cryptographer", and only within their active years.

## 5. Writing guidance for later phases

- **Tone:** conservative, technical, well evidenced. Strong baselines with named published method families,
  dated, and with measured limits. Clear end points ("R&D ended Q3 2021 on codification; roll-out excluded").
  Cindral's clean rows should read as strong AIF text.
- **Era:**
  - No LLM language before 2023 (pre-trained language representations appear from late 2019).
  - No "agentic" before 2024.
  - Ledger work only 2016–2018 (plus small one-offs).
  - Post-quantum standards: NIST selections July 2022; FIPS 203 August 2024.
- **Fictionalise vendors:** "a hyperscale cloud provider", "a US foundation-model provider", "an open-weight model
  family", "a payment HSM vendor".

---

## 6. ORGANISER ONLY: planted issues and hard negatives

Profile: **occasional**. Two planted issues and one hard negative. All other years are clean and should read as
strong, well-bounded claims. Kingsmere's conservatism is a deliberate hard case against "big claim = risky".

### FY2017: hard negative `failed_project` on CIN-2017-001 (LODESTONE zero-knowledge confidential transfers), weight 6.8

- **What the text says:** a genuine attempt to make zk-SNARK confidential transfers practical on a permissioned
  ledger. The baseline is 2017 proof systems with minute-scale proving. The hypothesis is that sub-2-second proofs
  are achievable through circuit specialisation. The text describes the three experiments and their measured results
  (40–90 s, then about 22 s at best), and the September 2017 decision to abandon. The costs are time-bounded (about
  nine months). Dr Ferrante is the competent professional.
- **What is true:** legitimate R&D (Guidelines paras 10 and 38). It should not be flagged. Detection risk: the
  project disappears from the FY2018 claim, and the text admits failure. Both are features of a correct claim.

### FY2019: planted `methodology_drift`, attached to CIN-2018-001 (WATCHTOWER real-time payment scoring), weight 9.4; claim-level

- **Mechanism:** the in-house Head of Tax (Brandsma) replaced the CCM-agreed diary-sampling method with
  "squad allocation". Any squad whose quarterly Jira epics were majority R&D-tagged counted at 100% of cost,
  including product owners, agile coaches, testers doing UAT and release engineers. This was not agreed with the CCM.
  Kingsmere's scope excluded apportionment that year. `spec.py` sets the size (staff costs lifted about 8–15% at
  claim level).
- **Where it shows in text (FY2019 AIF, WATCHTOWER real-time scoring row and the claim summary):**
  - phrases like "the full Financial Crime squads were dedicated to resolving the latency uncertainty throughout the
    year";
  - "product owners directed the technical prioritisation of experiments";
  - "iterative release cycles fed results back into model design";
  - a methodology line that says apportionment was "based on contemporaneous delivery-tool data" rather than the
    previous years' "stratified time-diary sampling agreed with HMRC";
  - releases, UAT and production monitoring folded into "the experimental cycle".

  The technical narrative itself stays strong: the 50 ms uncertainty is real, and the baseline moves properly from
  2018.
- **Figure signals:** staff costs jump in FY2019 out of proportion to R&D headcount (+9%). The staff share of QE
  rises. FY2020 falls back when the diary method returns, beyond what the 15% budget cut alone explains.
  Other large FY2019 projects (LINCHPIN risk engine, SLIPSTREAM) are also inflated in value at claim level, but the
  issue record attaches to CIN-2018-001.
- **What is true:** the R&D is genuine. About a third of the squad cost in the sampled squads was non-qualifying
  (UAT, release, product ownership, BAU change). The FY2019 claim was never amended.

### FY2024: planted `ai_rebadging` on CIN-2024-001 (LAMPLIGHTER colleague knowledge assistant), weight 7.2

- **What the text claims:** "a novel domain-adapted retrieval architecture with hallucination mitigation"
  serving 18,000 colleagues. It describes:
  - "bespoke embeddings tuned on Cindral's proprietary policy corpus";
  - "a multi-stage retrieval pipeline";
  - "guardrails to prevent hallucination";
  - "an evaluation framework".

  It borrows LAMPLIGHTER vocabulary (grounding, attribution) and implies continuity with the customer assistant's
  verifier.
  - **Baseline:** "no existing solution could answer colleague policy questions accurately across 9,000 documents".
    This is a market or capability gap with no published-method limits.
  - **Uncertainties:** whether accuracy would be "acceptable to colleagues", whether it could integrate with the
    document-management system and identity platform "at scale", and whether "hallucinations could be reduced to
    acceptable levels". There are no baseline metrics and no target.
- **What is actually true:**
  - It uses a foundation model hosted by a US provider, called through the provider's enterprise API.
  - Embeddings come from the vendor's standard embedding model, and the "tuning" is chunk-size and prompt-template
    iteration.
  - It uses an off-the-shelf managed vector database and a standard document-management connector.
  - The guardrails are the vendor's content filters plus a system prompt.
  - The evaluation framework is a dashboard of thumbs-up rates and a 300-question spreadsheet.
  - The team is the Colleague Productivity tribe: product, UX, integration engineers and change managers.

  No competent professional in NLP directed it. The sign-off came from the tribe's senior engineer while
  Albuquerque was on leave, and the technical summary was written by the sponsor, Whitlock. This is routine
  application of known methods (grey-areas rows 2, 4 and 5; GfC3 Ex 4.5). The project should be wholly or almost
  wholly excluded (`spec.py` puts 70–100% at risk).
- **Contrast signals for detection:** its text is vaguer and more product-like than the neighbouring LAMPLIGHTER rows
  (CIN-2023-001 with 1.4% to 0.6% unsupported-statement metrics, CIN-2024-004 with a named training method). It
  appears only in FY2024 and is dropped in FY2025 without explanation. There is no prior-year baseline to move
  from.

### Programmes kept deliberately clean

- No evergreen project: every continuing row's baseline is the prior year's result in section 3.
- No post-resolution production: all closures exclude roll-out.
- No acquisition double count: Pelbrook's engineers are claimed only from September 2023; Pelbrook's own pre-acquisition
  claim covers its earlier work.
- No contracted-out issue in FY2025: Cindral is always the decision-maker.
- No overseas costs in FY2025: offshore EPW excluded.
- No cloud production costs: production inference is excluded from FY2023.

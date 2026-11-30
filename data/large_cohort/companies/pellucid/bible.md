# Pellucid Networks plc: company bible (cohort 4, n=5)

Single source of truth for Pellucid's ten R&D claims (accounting periods ending 31 March 2016 to 31 March 2025).
Everything here is fictional except the technologies, standards and public policy events, which are real.
The structured version is `bible.json`; the project IDs, weights and statuses there are authoritative.

| Item | Value |
|---|---|
| Company | Pellucid Networks plc |
| Company number | ZZ906290 |
| UTR | 9999920377 |
| SIC | 61900 (other telecommunications activities) |
| Registered office and HQ | Pellucid House, 1 Meridian Way, Wexholt, ZZ55 4HH |
| Year end | 31 March (FY2016 = 1 April 2015 to 31 March 2016) |
| R&D adviser | Thornleigh Tax LLP (R&D specialist practice; technical and thorough), all ten years |
| Scheme | Large-company RDEC FY2016 to FY2024; merged scheme FY2025 |
| Project-ID prefix | `PEL` |
| Profile | Occasional: planted issues in FY2017, FY2018 and FY2023 only |

---

## 1. Company profile

### 1.1 History before 2016

Pellucid began in 2000 as Pellucid Mobile, a consortium that won one of the UK's 3G licences and built a
greenfield 3G network alongside a leased 2G footprint. It floated on the London Stock Exchange in 2004 as
Pellucid Networks plc and joined the FTSE 100 in 2007. Two decisions defined the company before 2016:

- **2011: acquisition of Corvane Wireless**, a fixed-wireless and business-broadband operator with rooftop
  microwave and 3.5 GHz fixed-wireless licences. Corvane brought a transmission engineering team, a habit of
  building its own radio links, and the goodwill that was partly written off in FY2022.
- **2013: 4G launch** after the 800 MHz and 2.6 GHz auction. Pellucid won 2.6 GHz TDD spectrum that other
  operators did not want, which later made it an early, serious user of massive MIMO.

By March 2015 Pellucid had about 19 million mobile connections (roughly a fifth of the UK market), 0.9 million
home-broadband customers (mostly Corvane fixed wireless and resold fibre), a wholesale business hosting three
MVNOs, and an enterprise unit selling mobile and managed networks. Its 4G population coverage was 93%.

### 1.2 Ownership and governance

Listed plc throughout. The largest shareholder is Halvorsen Telekom, a Nordic telecoms group holding about 17%,
with one board seat. The rest is widely held by institutions. Chair: Dame Philippa Orme (2015 to 2023), then
Graham Tolland (from July 2023).

### 1.3 Divisions

- **Consumer Mobile**: pay-monthly and prepay, about 60% of revenue.
- **Business and Wholesale**: enterprise mobile, private networks (from 2019), MVNO hosting, IoT connectivity.
- **Home Broadband**: Corvane fixed wireless, 4G and later 5G home broadband (HOMEWAVE), resold fibre.
- **Networks and Technology (N&T)**: builds and runs the network and owns all R&D. About 4,200 staff, of whom
  1,600 to 1,800 are in R&D cost centres (the "Technology Strategy and Research" group plus the engineering
  design authorities).

The claimant is Pellucid Networks plc itself. All R&D staff are employed by the plc. The group's small
subsidiaries (a tower-holding company and an insurance captive) do no R&D and do not claim.

### 1.4 Sites

| Site | Postcode | Use | Years |
|---|---|---|---|
| Pellucid House, Wexholt | ZZ55 4HH | HQ, finance, tax, network strategy, data science (from 2019) | Throughout |
| Ashenfield Park Technology Centre | ZZ55 9QT | Main R&D campus: radio, core and transport labs, two anechoic chambers, vRAN and Open RAN integration lab (opened 2023), about 900 R&D staff | Throughout |
| Castlebrook Network Operations Centre and Edge Lab | ZZ71 2LB | National NOC, edge-computing lab (2018 to 2022), SDN lab | NOC moved to Wexholt and the site closed in March 2022 |
| Kestlemoor Test Range | ZZ58 6RD | Outdoor radio range: 14 masts on a former airfield, 3.5 GHz and 26 GHz test licences, FSO and mmWave links | Throughout; extended 2017 |
| Saltmere Port private network | ZZ63 1PW | Customer site used for the private 5G pilot (PEL-2019-005) | FY2019 to FY2021 |

Trial clusters are named after the towns they sit in: the Wexholt city-centre cluster (64 small cells, then
5G and SONAR pilots), the Ashenfield business park (slicing and URLLC) and the Castlebrook corridor (C-V2X on
12 km of dual carriageway).

### 1.5 Products and customers

Mobile plans (4G, 5G from June 2019), home broadband (Corvane fixed wireless, 4G and 5G FWA), enterprise
mobile, managed private networks, IoT connectivity (NB-IoT from 2017), wholesale. Enterprise customers include
ports, logistics firms, broadcasters and local authorities. Customers are never the R&D decision-maker for the
programmes in this bible: Pellucid funds and directs its own R&D. The Saltmere Port pilot was jointly funded
but Pellucid owned the design and the results.

### 1.6 Competitors (fictional)

- **Aldermast Mobile**: the largest mobile operator; Pellucid benchmarks against it.
- **Brightwave Telecom**: converged fixed and mobile group.
- **Cyrene Communications**: price-led challenger.
- **Northwick Telecom**: the fixed incumbent and main fibre wholesaler.

### 1.7 Suppliers (fictionalised)

"A Nordic RAN vendor" (main RAN supplier throughout); "an East Asian RAN vendor" (about 35% of the RAN in 2019,
removed under the UK high-risk-vendor policy from 2020); "a US silicon vendor" (vRAN accelerators); "a
hyperscale cloud provider" (SONAR training from 2020, SONAR production from July 2022); Open RAN radio makers
described generically ("a Japanese radio maker", "a UK start-up radio maker"); Tamberley University 5G
Innovation Hub (research partner, subcontracted R&D at 65% where claimed).

### 1.8 Leadership over time

| Role | Holder | Years |
|---|---|---|
| CEO | Rebecca Thornbury | 2014 to September 2021 (retired) |
| CEO | Anders Kjeldsen (from Halvorsen Telekom) | September 2021 onward |
| CFO | Charlotte Fenwick-Hayes | 2012 to July 2022 (left after the restructuring) |
| CFO | Jonathan Arkwright | August 2022 onward |
| CTO | Dr Alasdair Penhaligon | 2011 to June 2021 (retired) |
| CTO | Dr Nadia Sorensen-Lowe | July 2021 onward (previously Director of Radio Research) |
| Head of Tax | Hannah Kilbride | to September 2019 |
| Head of Tax | David Okonkwo-Reid | October 2019 onward |

### 1.9 Culture of the R&D function

N&T is engineering-led and proud of it. The research group publishes at IEEE conferences, sits on 3GPP and
O-RAN working groups, and runs the Kestlemoor range as a showcase. Since 2014 every N&T work package has gone
through a three-gate life cycle that matters for the claim:

1. **Discover**: the technical question is framed, the published state of the art is reviewed, hypotheses set.
2. **Prove**: experiments, prototypes and trials until the question is answered or the approach fails.
3. **Hand-over**: design rules, code or parameters handed to network engineering for deployment.

Only Discover and Prove are flagged as R&D. Hand-over and roll-out are excluded. Programme leads sign a gate
record when a package moves to Hand-over. The gate records are the main evidence of R&D boundaries, and they
are generally good. Where they are wrong (see section 6), the error is that the R&D flag stayed on after the
gate was passed or that costs were attached to the wrong code.

---

## 2. How the R&D claim is run

- **Tax function.** The Head of Tax owns the claim. Imran Shafiq (R&D Tax Manager from 2016) runs it day to
  day. Bethany Lowther (Technology Finance Business Partner) produces the cost extracts.
- **Adviser.** Thornleigh Tax LLP, partner Martin Gladwell, has prepared the technical narrative and reviewed
  boundaries since FY2014. Thornleigh's technical team (physics and electronic-engineering graduates) interview
  every top-30 programme lead each year and read the gate records. Thornleigh's narratives are technical,
  cite standards and papers, and are usually strong.
- **CCM.** HMRC Large Business customer compliance managers: Andrew Kessock (to 2019), Joanne Mercer (2019 to
  2023), Samir Haddad (from 2023). Pellucid shares a methodology note and a pre-filing summary each year. No
  R&D enquiry was opened in the decade; the CCM raised questions on FY2017 (small-cell roll-out) that were
  answered by correspondence and closed without adjustment.
- **Staff costs.** Engineers in R&D cost centres book time weekly to work-package codes in the TimeLog system.
  Each package carries an R&D flag set at the Discover gate and cleared at Hand-over. About 80% of R&D-centre
  staff book time. The other 20% (managers, architects, lab support) are apportioned from a stratified sample:
  a twice-yearly interview survey of about 150 people, grossed up by grade and team. This "2015 methodology"
  was agreed with the CCM in a letter of November 2015.
- **Other costs.** EPWs from two engineering agencies (time-booked like staff); subcontracted R&D with Tamberley
  University (65% restriction applied); consumables (prototype radios and boards, test-range power, lab
  materials, transformed or destroyed units); software licences for simulation and EDA tools, apportioned by
  user. Data and cloud costs are claimed only from FY2024, when the category exists.
- **Project definition.** A claim "project" is a TimeLog work package with the R&D flag. That gives the project
  counts in the skeleton.

Changes in method (all disclosed to the CCM in advance):

| FY | Change | Effect |
|---|---|---|
| FY2017 | Small-cell work packages consolidated after DENSE matured | Project count 418 to 312; no change to cost basis |
| FY2018 | New 5G packages opened at a finer level | 420 projects |
| FY2021 | COVID: packages merged into fewer, larger ones while teams worked remotely | 257 projects |
| FY2023 | TimeLog replaced by the Atlas work-management system; R&D flag moved to epic level | 513 projects. Methodology note updated and agreed with the CCM in November 2022; the time-booking basis did not change |
| FY2024 | After the first Atlas year, small epics rolled up to "initiatives" at the CCM's suggestion | 291 projects |
| FY2025 | Merged scheme: vendor-joint and customer-facing work split into separate packages so Thornleigh could test decision-maker status and overseas costs; many small AI and 6G studies | 564 projects |

No change to staff-time sampling or apportionment was made without CCM agreement. Methodology drift is not
planted for this company.

---

## 3. Year-by-year chronicle

Turnover, headcount and profit are in `bible.json`. Claim totals and project counts come from the skeleton.

### FY2016 (1 April 2015 to 31 March 2016): densification

Turnover £4.62bn, profit before tax £412m, 11,800 staff, 1,650 in R&D. 4G data traffic grew 70% in the year and
the macro network was running out of capacity in city centres. Thornbury launched "CityGrid", a plan for 6,000
small cells on street furniture by 2018, signed with three local authorities. The R&D strategy was spectral
efficiency (massive MIMO on the 2.6 GHz TDD holding), densification (DENSE), a virtualised core (VCORE) and
transport (LIGHTPATH). The R&D budget was about £240m. The headline result was the centralised interference
coordination scheduler in the Wexholt cluster (February 2016, +38% cell-edge throughput). The first vEPC was
running in the lab. Claim: £224.9m QE over 418 projects, prepared by Thornleigh under the 2015 methodology.

### FY2017 (1 April 2016 to 31 March 2017): roll-out and a weaker pound

Turnover £4.71bn, PBT £438m, 11,600 staff, 1,690 in R&D. The June 2016 referendum and the fall in sterling
raised the cost of imported radio equipment by about 12%, and the board slowed CityGrid to nine cities.
The interference scheduler was rolled out to about 1,400 small cells. vEPC carried its first commercial traffic
in January 2017. NB-IoT smart-meter pilots began. A first 5G NR testbed went up at Kestlemoor with Tamberley
University. Blockchain and VR were tried in small pilots. The R&D budget was flat. The claim (£230.3m, 312
projects) consolidated DENSE packages; the scheduler package kept its R&D flag (see section 6). The CCM asked
in February 2017 how small-cell roll-out was separated from R&D; Kilbride answered with the gate process in
general terms and the point was closed.

### FY2018 (1 April 2017 to 31 March 2018): 5G trials begin

Turnover £4.85bn, PBT £465m, 11,400 staff, 1,720 in R&D. CityGrid reached 5,200 small cells and was declared
complete in early 2018, and DENSE closed at the year end. 5G became the centre of R&D: pre-standard NR at
Kestlemoor, EN-DC trials, the first slicing orchestrator (SLICE) and the edge platform (EDGE), led by newly
hired Marcus Adebayo-Finch. Privacy engineering ramped up ahead of GDPR (May 2018). The RDEC rate rose to 12%
from 1 January 2018, so the claim was split 75:25 by days. Claim £244.0m, 420 projects.

### FY2019 (1 April 2018 to 31 March 2019): spectrum and 5G build

Turnover £4.93bn, PBT £401m (lower, because of amortisation of the 3.4 GHz spectrum won in the April 2018
auction), 11,500 staff, 1,760 in R&D. Pellucid announced its 5G launch for mid-2019. VCORE was absorbed into
SLICE in September 2018 as the 5G core went cloud-native. Construction began on 38 regional edge data centres for
EDGE, a £600m commitment that the board approved on a forecast of enterprise demand. HOMEWAVE (5G FWA)
started. Gareth Ilsley (DENSE) left in March 2019 to join a vendor. Claim £246.7m, 388 projects.

### FY2020 (1 April 2019 to 31 March 2020): 5G launch, a failure and a vendor decision

Turnover £5.02bn, PBT £377m, 11,700 staff, 1,790 in R&D. 5G (NSA) launched in six cities in June 2019. The
free-space optical fronthaul project was abandoned in November 2019 after it could not reach the availability
target (a documented failure; see section 6). SONAR (network AI) began, led by Dr Sinéad Corcoran, hired in
2019 from a university spin-out. The government's January 2020 decision on high-risk vendors created
uncertainty about the East Asian vendor's 35% share of the RAN. COVID-19 lockdown started in the last week of
the year. David Okonkwo-Reid became Head of Tax in October 2019. Claim £250.5m, 416 projects.

### FY2021 (1 April 2020 to 31 March 2021): COVID year

Turnover fell to £4.78bn (roaming revenue collapsed and handset sales slumped), PBT £289m, 11,200 staff, 1,780
in R&D. The July 2020 decision to remove high-risk vendor equipment by 2027 started a swap-out programme. That
was mostly capital roll-out, with a narrow R&D element in multivendor interoperability. Traffic moved to
residential areas and uplink. Engineering went remote; Kestlemoor stayed open with a skeleton crew. R&D was
protected at around £260m, but work packages were merged (257 projects). First 5G SA customers in March 2021.
The rate rose to 13% from April 2020. Claim £254.0m.

### FY2022 (1 April 2021 to 31 March 2022): write-down and restructuring

Turnover £4.86bn, **loss before tax £1.14bn**, 10,300 staff, 1,610 in R&D. Dr Penhaligon retired in June 2021
and Dr Sorensen-Lowe became CTO. Anders Kjeldsen became CEO in September 2021 and ran a strategic review. At the
May 2022 results (for this year) the group took a **£1.42bn non-cash write-down**:

- £640m impairment of the edge estate: 38 edge data centres with utilisation below 15%, because enterprise
  low-latency demand never arrived;
- £520m on legacy 3G radio and transmission assets, accelerated by the 3G switch-off plan;
- £260m of Corvane goodwill, as legacy fixed-wireless customers moved to fibre.

The restructuring removed about 900 roles, 170 of them in R&D. The Castlebrook site closed in March 2022 and the
EDGE programme was ended (its last package closed in the year). Dr Eleri Vaughan-Price (LIGHTPATH) had already
left in 2021. Kjeldsen refocused R&D on three themes: network AI (SONAR), Open RAN (OPENWAVE, started FY2021)
and energy (GREENRAN). Claim £232.7m, 250 projects, the low point of the decade.

### FY2023 (1 April 2022 to 31 March 2023): energy crisis, SONAR goes live

Turnover £5.08bn, PBT £356m, 9,600 staff, 1,690 in R&D (hiring in AI and Open RAN). Jonathan Arkwright became
CFO in August 2022. Wholesale energy prices spiked after February 2022 and network electricity became the
fastest-growing cost, so GREENRAN was given priority. SONAR went live across the whole network in July 2022 on
a hyperscale cloud tenancy; R&D continued on multi-agent coordination. The 3G switch-off began. Atlas replaced
TimeLog and the project count rose to 513 (method note agreed with the CCM in November 2022). A small
generative-AI pilot ran from January 2023. Claim £251.2m; this is the year with the cloud production-cost
plant (section 6).

### FY2024 (1 April 2023 to 31 March 2024): Open RAN commitment

Turnover £5.31bn, PBT £418m, 9,400 staff, 1,700 in R&D. Pellucid committed publicly to carrying a third of its
traffic on Open RAN by 2030 and opened the Open RAN Integration Lab at Ashenfield. The RDEC rate rose to 20%
and data and cloud costs became claimable for this period; Thornleigh apportioned cloud spend by tagged R&D
accounts, separating production tenancies (correctly done this year). Tomasz Kaczmarczyk left in mid-2023 (SLICE
had closed) and Lucy Pemberton-Okafor in early 2024. Claim £253.9m, 291 projects.

### FY2025 (1 April 2024 to 31 March 2025): merged scheme

Turnover £5.46bn, PBT £452m, 9,350 staff, 1,760 in R&D. First period under the merged scheme. Thornleigh
reviewed every vendor and customer contract for decision-maker status: Pellucid directs and funds its R&D, and
customer-facing private-network work was excluded where the customer had contemplated R&D. Overseas
subcontract and EPW costs (vendor labs abroad) were excluded because no exception applied. SONAR's main
workstream and the vRAN baseband work were codified and closed in the year. New work: agentic operations,
neural receivers, 6G spectrum studies. Claim £263.9m, 564 projects. Clean year.

---

## 4. R&D programmes

Ten programmes. Each year's achievement becomes the next year's baseline, except PEL-2016-001 in FY2017 and
FY2018 (planted evergreen). Key work-stream IDs are given in brackets.

### PEL-P01 DENSE: small-cell densification (FY2016 to FY2018)

- **Field:** wireless communications engineering (radio resource management).
- **Lead:** Gareth Ilsley; with Dr Priya Ramaswamy-Hart on interference modelling.
- **Baseline (April 2015):** 3GPP Rel-10/11 eICIC and FeICIC defined almost-blank subframes, but published
  schemes and vendor features used static or slowly configured ABS patterns, tuned per cluster by hand. Vendor
  ANR produced PCI confusion above about 40 small cells per km². LAA was a Rel-13 study item with only simulated
  coexistence results.
- **Advance sought:** a heterogeneous network where thousands of street-level small cells coordinate
  interference with the macro layer automatically and adapt to load in seconds.
- **Year by year:**
  - FY2016: centralised, load-adaptive ABS scheduler (PEL-2016-001) proved in Wexholt, +38% cell-edge
    throughput, February 2016. **The core uncertainty of 2016-001 is resolved here.** PCI and neighbour
    self-organisation (2016-002) cut collisions 70% but was unstable when cells were added. LAA coexistence
    (2016-003) showed 30-45% Wi-Fi degradation.
  - FY2017: incremental PCI re-colouring solved (2016-002 closed September 2016). LAA adaptive contention window
    brought Wi-Fi impact under 10%. Scheduler roll-out to 1,400 cells (not R&D).
  - FY2018: LAA closed December 2017 (not deployed widely). National scheduler roll-out completed. Programme
    closed March 2018.
- **End:** closed as small-cell work moved into 5G planning (26 GHz work in SPECTRA).

### PEL-P02 SPECTRA: massive MIMO, 5G NR and spectrum sharing (FY2016 to FY2021)

- **Field:** wireless communications (multi-antenna signal processing).
- **Lead:** Dr Priya Ramaswamy-Hart; Dr Oliver Strand (propagation) from 2017; Dr Nadia Sorensen-Lowe as
  research director.
- **Baseline (2015):** FD-MIMO gains for 2.6 GHz TDD came from simulations with ideal CSI; field data was scarce.
- **Advance sought:** turn spectrum into capacity at the theoretical rate of multi-user massive MIMO, then carry
  that to 5G NR, mmWave and shared LTE/NR carriers.
- **Year by year (PEL-2016-005 unless stated):**
  - FY2016: field multi-user gain 2.1x against 4.5x simulated; CSI ageing identified as the cause.
  - FY2017: SRS reciprocity calibration and ageing-robust user grouping reach 3.4x on 20 sites. NR testbed
    (2017-001) first over-the-air links. 256QAM outer loop solved (2016-006 closed).
  - FY2018: reciprocity methods moved to pre-standard NR at 3.5 GHz; SSB beam design for high-rise. Testbed
    finds larger TDD guard periods needed. EN-DC (2018-004) intermodulation studied. 26 GHz propagation
    measurements (2018-010): published models disagree by 15 dB.
  - FY2019: Rel-15 NR at 3.4 GHz: vertical-beam codebooks cut high-rise gaps 60%. Testbed closed. 26 GHz
    ray-tracing calibrated to 6 dB RMS. EN-DC uplink path switching for the 2019 launch.
  - FY2020: SRS exhaustion above 120 users per cell solved by SRS multiplexing. EN-DC and 26 GHz work closed.
    DSS (2020-002) overhead higher than vendor figures.
  - FY2021: DSS overhead cut to 9% (closed January 2021); massive MIMO design rules codified December 2020.
- **End:** closed FY2021. Later radio work moves to OPENWAVE and GREENRAN.

### PEL-P03 VCORE: virtualised core (FY2016 to FY2019)

- **Field:** computer science (distributed systems, NFV).
- **Lead:** Tomasz Kaczmarczyk.
- **Baseline (2015):** ETSI NFV proofs of concept lost all sessions on VM failover; vendor VNFs reached a
  fraction of hardware throughput.
- **Advance sought:** five-nines virtualised packet core on commodity servers at hardware-equivalent throughput.
- **Year by year (PEL-2016-007):** FY2016 session loss on failover cut to 6% through state replication. FY2017:
  DPDK and SR-IOV give 40 Gbit/s per server with live migration; commercial traffic January 2017. FY2018: the
  control plane saturates at 6 million subscribers; distributed state store prototyped. FY2019:
  geo-redundancy; absorbed into SLICE September 2018. Related: VoLTE continuity (2016-008, closed July 2016 at
  0.4% drop rate), NB-IoT core (2016-009, closed March 2018), VNF placement (2017-007, solve time from 40 to 2
  minutes, closed October 2018).
- **End:** folded into SLICE.

### PEL-P04 LIGHTPATH: backhaul and fronthaul (FY2016 to FY2020)

- **Field:** optical and microwave communications.
- **Lead:** Dr Eleri Vaughan-Price; deputy Mei-Ling Graveson.
- **Baseline:** 60 GHz availability models assumed rigid rooftop mounts; SDN controllers were single-layer;
  CPRI fronthaul needed dark fibre.
- **Advance sought:** fibre-free, self-healing transport for dense radio layers.
- **Year by year:**
  - 60 GHz mesh (2016-004): FY2016 pole sway above 1.2° causes outages. FY2017 beam tracking gives 99.95% on
    4 hops. FY2018 8-hop meshes; closed October 2017.
  - Multi-layer SDN (2016-010): FY2016 abstraction model, FY2017 70 ms restoration, FY2018 45 ms in the field,
    FY2019 eCPRI timing below 100 ns, FY2020 closed November 2019.
  - Fronthaul compression (2018-008): 2:1, then 3.2:1, closed August 2019.
  - **Free-space optical fronthaul (2019-001):** FY2019 99.6% availability, with outages in fog. FY2020 hybrid
    FSO and E-band fallback and adaptive beam divergence stall at 99.8% against a 99.99% target. Abandoned in
    November 2019; a failure report records the fog-attenuation statistics and the reasons the hybrid did not
    help (the E-band fallback could not carry fronthaul rates).
- **End:** closed FY2020. Vaughan-Price left in 2021.

### PEL-P05 SLICE: slicing, cloud-native 5G core, private networks (FY2018 to FY2023)

- **Field:** distributed systems and telecommunications engineering.
- **Lead:** Tomasz Kaczmarczyk; Mei-Ling Graveson (transport slicing).
- **Baseline (2017):** 3GPP defined slicing only in the core; RAN and transport isolation was an open research
  question. 5G SA core products did not exist.
- **Advance sought:** end-to-end isolated slices with guaranteed latency and throughput, on a cloud-native
  core.
- **Year by year:**
  - Orchestration (2018-001): FY2018 core-only prototype; FY2019 transport (segment routing) and RAN
    partitioning, isolation fails at 90% load; FY2020 dynamic RAN quotas hold to 95%; FY2021 admission control
    for many mixed-SLA slices on SA core; FY2022 closed-loop assurance, provisioning in 11 minutes; FY2023
    multi-domain assurance, codified September 2022.
  - Cloud-native core (2018-003): FY2018 prototype from draft specs; FY2019 stateless AMF/SMF, failover under
    1 s; FY2020 latency spikes at 5 million subscribers under Kubernetes rescheduling; FY2021 fixed by CPU
    pinning (first SA customers March 2021); FY2022 active-active UDR; FY2023 conflict handling, codified June
    2022.
  - Private 5G at Saltmere Port (2019-005), URLLC (2020-004, 99.999% in a lab cell), telco Kubernetes
    (2021-007), slice SLA inference (2022-005).
- **End:** FY2023. Operations took over.

### PEL-P06 EDGE: multi-access edge computing (FY2018 to FY2022)

- **Field:** distributed and real-time systems.
- **Lead:** Marcus Adebayo-Finch (left in the 2022 restructuring).
- **Baseline (2017):** ETSI MEC reference architectures; no session continuity across edge sites.
- **Advance sought:** sub-10 ms application latency with mobility.
- **Year by year (2018-002):** FY2018 14 ms, sessions dropped on edge change; FY2019 state migration, 9 ms;
  FY2020 multi-tenant GPU isolation, 38 sites in build; FY2021 UPF selection under contention; FY2022 p99 below
  12 ms, closed. Related: C-V2X (2018-005), cloud gaming (2019-008), edge video analytics (2020-006).
- **End:** closed in the FY2022 write-down. The technology worked; the market did not.

### PEL-P07 HOMEWAVE: 5G fixed wireless access (FY2019 to FY2023)

- **Field:** wireless communications (mmWave and beam management).
- **Lead:** Rhys Tregunna (left 2023).
- **Baseline (2018):** NR beam management assumed mobile users; 26 GHz indoor-penetration data was scarce.
- **Year by year (2019-002):** FY2019 beam-tracking prototypes; FY2020 static-user beam refinement, 26 GHz
  indoor losses 8 dB worse than modelled; FY2021 IAB for FWA clusters under lockdown load; FY2022 IAB multi-hop
  scheduling; FY2023 design rules codified October 2022.
- **End:** FY2023. Roll-out excluded.

### PEL-P08 SONAR: network AI (FY2020 to FY2025)

- **Field:** machine learning (reinforcement learning, time-series and graph learning, later language models).
- **Lead:** Dr Sinéad Corcoran; Dr Kwame Asante-Byrne (principal data scientist); Anil Varsani (digital twin).
- **Baseline (2019):** rule-based SON in vendor tools; academic RL for tilt optimisation shown only in
  simulation.
- **Advance sought:** a safe, closed-loop, learning optimiser for a live national network, and the forecasting,
  twin and diagnosis tools around it.
- **Year by year:**
  - Main workstream (2020-001): FY2020 RL in a calibrated simulator, 12% simulated gain. FY2021 600 live cells,
    real gain 7%, oscillation at cluster borders. FY2022 constrained RL with action shielding, 4,000 cells, 9%
    without oscillation. **FY2023 live network-wide from July 2022 (operation, not R&D); R&D on multi-agent
    border coordination.** FY2024 energy added as an objective and policies ported to rApp form. FY2025
    generalised across two RAN vendors, codified September 2024, closed.
  - Forecasting: LSTM (2020-003, FY2020 to FY2023), GNN (2022-001, FY2022 to FY2025), transformer (2023-001,
    from FY2023, a pre-trained cross-KPI model by FY2025).
  - Digital twin (2020-007): error 15%, then 9%, then whole-network surrogates, then 6%; closed November 2023.
  - Zero-touch ops (2021-004), causal RCA (2022-006: 58%, 71%, 84%), MLOps drift (2023-006).
  - Language models: FY2023 hosted-LLM inventory pilot (2023-007, integration only); FY2024 domain-adapted
    triage model (2024-001: misrouting 35% to 22%, then 12% with abstention); FY2025 constrained agentic
    operations (2025-001).
- **End:** main workstream FY2025; the programme continues.

### PEL-P09 OPENWAVE: Open RAN and vRAN (FY2021 onward)

- **Field:** telecommunications engineering and real-time software.
- **Lead:** Dr Henrik Aalto-Sloane (joined 2021); Dr Yusuf Demir (baseband); Dr Ramaswamy-Hart (radio design
  authority from 2022).
- **Baseline (2020):** published vRAN results at 20 MHz; O-RAN 7.2x plugfests showed timing and compression
  mismatches; RIC specifications silent on xApp conflicts.
- **Advance sought:** multivendor RAN on COTS hardware with performance and energy parity to integrated RAN.
- **Year by year:**
  - vRAN (2021-001): FY2021 HARQ timing at 100 MHz unsolved; FY2022 inline FEC acceleration; FY2023 real-time
    Linux and core isolation, first live sites; FY2024 64T64R compute; FY2025 codified December 2024, closed.
  - 7.2x interop (2022-002): category A, then category B beam weights (1.5 dB loss), then 200 sites with 1.1 µs
    holdover, then lane sleep.
  - RIC (2021-008): conflicts direct, then indirect, then multivendor E2, codified February 2025.
  - Multivendor massive MIMO (2023-004) and DU pooling (2024-003).
- **End:** continues beyond FY2025.

### PEL-P10 GREENRAN: energy-efficient RAN (FY2021 onward)

- **Field:** power electronics, RF and computer science.
- **Lead:** Dr Fiona Marchetti (joined 2021).
- **Baseline (2020):** vendor sleep features on static timers; DPD losing linearity above 100 MHz.
- **Advance sought:** cut RAN energy per bit by 40% by 2030 without KPI loss.
- **Year by year:**
  - Sleep (2021-006): overlap models, then 6%, 9%, 13% and 16% savings.
  - PA and DPD (2022-003): 44%, 47%, 51% efficiency; thermal drift solved, codified November 2024.
  - Energy rApps (2023-002), hybrid site power (2023-003), symbol-level sleep (2024-007, 18% at low load),
    energy twin and grid flexibility (FY2025).
- **End:** continues beyond FY2025.

---

## 5. People

Competent professionals are marked CP. All are fictional.

| ID | Name | Role | Qualifications | Years | CP |
|---|---|---|---|---|---|
| P01 | Dr Alasdair Penhaligon | CTO | PhD EE (mobile radio), CEng FIET | 2016-2021 | Yes |
| P02 | Dr Nadia Sorensen-Lowe | Director of Radio Research; CTO from July 2021 | PhD Wireless Communications | 2016-2025 | Yes |
| P03 | Gareth Ilsley | Head of Small Cells, DENSE lead | MEng, CEng MIET | 2016-2019 | Yes |
| P04 | Dr Priya Ramaswamy-Hart | Principal Radio Scientist, SPECTRA lead | PhD array signal processing | 2016-2025 | Yes |
| P05 | Tomasz Kaczmarczyk | Chief Core Network Architect, VCORE and SLICE lead | MSc Telecoms, CCIE | 2016-2023 | Yes |
| P06 | Dr Eleri Vaughan-Price | Head of Transport Research, LIGHTPATH lead | PhD Photonics | 2016-2021 | Yes |
| P07 | Marcus Adebayo-Finch | Head of Edge Computing | MSc Distributed Systems | 2018-2022 | Yes |
| P08 | Dr Sinéad Corcoran | Head of Network Intelligence, SONAR lead | PhD Machine Learning (RL) | 2019-2025 | Yes |
| P09 | Rhys Tregunna | HOMEWAVE lead | BEng, CEng MIET | 2019-2023 | Yes |
| P10 | Dr Henrik Aalto-Sloane | Head of Open RAN | PhD Signal Processing | 2021-2025 | Yes |
| P11 | Dr Fiona Marchetti | Head of Energy Engineering | PhD Power Electronics | 2021-2025 | Yes |
| P12 | Dr Kwame Asante-Byrne | Principal Data Scientist | PhD Statistics | 2019-2025 | Yes |
| P13 | Lucy Pemberton-Okafor | Principal Security Architect | MSc Information Security, CISSP | 2016-2024 | Yes |
| P14 | Dr Oliver Strand | Senior Propagation Engineer | PhD Radio Propagation | 2017-2025 | Yes |
| P15 | Dr Yusuf Demir | Principal Baseband Software Engineer | PhD Computer Engineering | 2020-2025 | Yes |
| P16 | Mei-Ling Graveson | Senior Optical Network Engineer | MEng | 2016-2023 | Yes |
| P17 | Anil Varsani | Senior Network Automation Engineer | MSc Computer Networks | 2018-2025 | Yes |
| P18 | Rebecca Thornbury | CEO | MBA | 2016-2021 | No |
| P19 | Anders Kjeldsen | CEO | MSc Engineering Physics, MBA | 2021-2025 | No |
| P20 | Charlotte Fenwick-Hayes | CFO | ACA | 2016-2022 | No |
| P21 | Jonathan Arkwright | CFO | ACMA | 2022-2025 | No |
| P22 | Hannah Kilbride | Head of Tax | CTA, ACA | 2016-2020 | No |
| P23 | David Okonkwo-Reid | Head of Tax | ACA, CTA | 2020-2025 | No |
| P24 | Imran Shafiq | R&D Tax Manager | CTA, ATT | 2017-2025 | No |
| P25 | Bethany Lowther | Technology Finance Business Partner | ACMA | 2016-2025 | No |
| P26 | Martin Gladwell | Partner, Thornleigh Tax LLP (adviser, not an employee) | CTA, BSc Physics | 2016-2025 | No |

Years are fiscal years. HMRC CCMs (Kessock, Mercer, Haddad) are not listed as people because they never appear
in claim text.

---

## 6. ORGANISER ONLY: planted issues and hard negatives

Not for AIF writers' eyes as such; per-year briefs will turn this into writing instructions. The claimant text
never admits any of this.

### 6.1 `evergreen_project`, FY2017 and FY2018: PEL-2016-001

- **Project:** "HetNet inter-layer interference coordination scheduler for urban small cells" (DENSE).
  Weight 8 in FY2017 (rank 2) and 7.5 in FY2018 (rank 3).
- **What happened:** the uncertainty (could a load-adaptive ABS pattern be computed centrally and applied across
  macro and small-cell layers fast enough to track load, without hurting macro users?) was resolved in the
  Wexholt trial in February 2016 (+38% cell-edge throughput, no macro loss). In FY2017 and FY2018 the team
  rolled the scheduler out to about 1,400 and then 5,200 small cells, tuned parameters city by city, and
  re-validated it after vendor software releases. That is Hand-over and roll-out work.
- **Why it stayed in the claim:** the package's R&D flag was never cleared at Hand-over, because Ilsley wanted to
  keep the cost centre's R&D status through CityGrid. Thornleigh's interviewer accepted his account that
  "scale-up raised new interference questions" without seeing new hypotheses.
- **What the text claims:** in FY2017 and FY2018 the baseline is the FY2016 baseline almost word for word
  ("published eICIC and FeICIC methods assume static or slowly configured almost-blank-subframe patterns...").
  The three uncertainties are the same as FY2016 (pattern computation latency, macro-user protection, backhaul
  signalling load), and the advance is restated as "a centralised, load-adaptive scheduler". The "how
  resolved" field describes roll-out cities, cell counts and "continued refinement". No new numbers appear in the
  baseline, and the 38% Wexholt result is presented as a target rather than as already achieved. The FY2017
  CCM query (section 3) is the faint real-world echo.
- **Truth:** at most a small residual (about 10% of the project's FY2017 cost, for a genuine FeICIC study on new
  UE receivers) was R&D; nothing in FY2018 was. Baseline similarity FY2016 to FY2017 and FY2017 to FY2018 should
  be above threshold, unlike every other continuing project.

### 6.2 `failed_project` (hard negative), FY2020: PEL-2019-001

- **Project:** "Free-space optical fronthaul for street-level radio clusters" (LIGHTPATH). Weight 7 in FY2020
  (top 5). Status `final`.
- **What happened:** genuine R&D that failed. The target was 99.99% availability at 25 Gbit/s over 200 to 800 m
  links in UK weather. The FY2019 result was 99.6%. FY2020 tried a hybrid with E-band fallback and adaptive beam
  divergence and reached 99.8%; fog events longer than 20 minutes exceeded the margin, and E-band could not
  carry fronthaul rates. The project was abandoned in November 2019 with a written failure report.
- **Text:** a clear baseline, hypotheses, measured results and an explicit statement that the approach failed and
  why. Costs are bounded (April to November 2019). It is legitimately claimed (paras 10 and 38). It should not
  be flagged.

### 6.3 `cloud_production_costs`, FY2023: PEL-2020-001

- **Project:** "Closed-loop ML optimisation of antenna tilt and transmit power" (SONAR). Weight 9.5, the largest
  project in FY2023.
- **What happened:** SONAR went live across all of about 18,000 sites in July 2022, running continuous
  inference on a hyperscale cloud tenancy. The R&D that year was multi-agent coordination at cluster borders,
  developed on a separate training and simulation environment in the same cloud account. Bethany Lowther's cost
  extract mapped the whole cloud account to the SONAR project code, so the claim includes the production
  inference, storage and monitoring bill from July 2022 to March 2023 (about four-fifths of the account's spend).
- **What the text claims:** the narrative is a strong technical account of the multi-agent work. The "how
  resolved" field says experiments ran "at full network scale on the SONAR cloud platform". It mentions
  "network-wide closed-loop operation from July 2022" as evidence of scale, without treating it as production.
  Cloud costs are described as "compute for training, simulation and live-network evaluation".
- **Truth:** production hosting and inference are not used directly in resolving uncertainty and are not
  qualifying. Organiser note on category: this period began on 1 April 2022, before the data and cloud category
  existed (periods beginning on or after 1 April 2023). In Pellucid's cost schedule the cloud bill sits in a
  line labelled "cloud computing and platform services" under software. `spec.py` should record the plant as
  production cloud costs inside that line. Strictly, even the R&D share of cloud compute is not claimable before
  FY2024; the planted overclaim is at least the production share. In FY2024, when the category exists,
  Thornleigh separates production and R&D tenancies correctly, which gives a useful contrast.

### 6.4 Things that look risky but are clean (natural hard negatives, not in the skeleton)

- **FY2022 write-down year:** QE falls only 8% while PBT is a £1.14bn loss. The write-down is non-cash, and
  the R&D claim excludes the edge estate's running costs. EDGE's last package (2018-002) is correctly closed
  when the latency-under-contention question was answered.
- **Properly stopped boundaries:** most programmes record a codification date and exclude later roll-out (for
  example HOMEWAVE October 2022, the 5G core June 2022, vRAN December 2024). These are the contrast class for
  the evergreen plant.
- **FY2023 generative-AI pilot (2023-007):** small (weight 3), honestly described as largely integration, and
  outside the top 10. Not ai_rebadging (not planted).
- **FY2025 merged scheme:** no contracted-out or overseas issue. Thornleigh's contract review is real.
- **Project-count swings (418, 312, 420, 388, 416, 257, 250, 513, 291, 564):** explained by disclosed
  work-package granularity changes agreed with the CCM, not by changes in the staff-cost basis. Not
  methodology_drift.

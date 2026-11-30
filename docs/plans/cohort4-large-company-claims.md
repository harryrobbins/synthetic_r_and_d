# Plan: cohort 4, ten large companies × ten years of R&D claims

**Organiser-only.** Status: draft, awaiting go-ahead (see "Decisions needed").

## Goal

A high-quality dataset of large-company R&D claims. Each company submits one claim per year covering hundreds of
projects worth a combined £100m–£800m+ of qualifying expenditure. The AIF details only the **10 largest projects
by value**: per the AIF rules (`costs-and-process.md`), with more than 10 projects the claimant describes at least
3 covering ≥50% of spend, and the 10 largest if that needs more than 10.

| | Count |
|---|---:|
| Companies | 10 |
| Years per company | 10 (accounting periods ending 2016 to 2025) |
| Claims (company-years) | 100 |
| Project overviews (top 20 per claim) | 2,000 |
| Detailed AIF project rows (top 10 per claim) | 1,000 |
| Words per detailed row | ~1,600–2,000 (four long fields of 300–500 words each, plus a short field) |
| Total detailed AIF text | ~1.7–2.0m words |

## Design principles (same as cohorts 2 and 3)

1. **Figures first.** Python (`scripts/large_cohort/spec.py`, seeded) owns every number: QE per year, project
   counts, the value distribution across projects, cost categories, scheme, rate, credit and planted issues. Agents
   write narrative to fit the numbers and never invent figures.
2. **One company bible per company** is the single source of truth for that company's history, people, sites,
   products and R&D programmes. Every later step reads it, so ten years of claims stay consistent.
3. **Complete ground truth.** Every engineered issue is recorded per project row and per claim, with direction and
   value. Clean companies and clean years are the majority (large-business error is low: HMRC's illustrative
   figure is 1.3% of value).
4. **Fictional and unmatchable.** Fictional names, `ZZ` company numbers, `99999…` UTRs, `ZZ` postcodes. Companies
   must not be recognisable as real firms. Sectors and technology trends are real; companies, products and people
   are not.

## The ten companies

The sector mix spans the big-R&D sectors. Each company gets a deliberately different arc. Corporate events are fixed
in the skeleton so cross-company links are consistent. Two of them link companies within the cohort.

| # | Archetype | Arc (fixed in skeleton) |
|---|---|---|
| 1 | Retail bank / payments group | Mobile banking and blockchain pilots → open banking → fraud ML → LLM assistants; cost-cutting dip 2020 |
| 2 | Pharma / biotech | Small molecules → biologics → COVID vaccine surge 2020–22 → post-COVID contraction → AI drug discovery |
| 3 | Automotive OEM supplier | ICE efficiency → EV powertrain and batteries → ADAS; 2020 collapse; **acquires company 8 in 2021** |
| 4 | Aerospace & defence | Composites, additive → digital twins → hypersonics, sustainable aviation fuel; demerges a civil division in 2019 |
| 5 | Telecoms operator | 4G densification → 5G and edge → network AI → Open RAN; big write-down 2022 |
| 6 | Semiconductor / chip design | IoT microcontrollers → AI accelerators → chiplets; rapid growth; taken private in 2023 |
| 7 | Games & interactive media | Mobile F2P → VR (2016–18 hype) → cloud gaming → generative AI content; acquisition spree 2018–21 |
| 8 | Battery & energy storage scale-up (large from 2018) | Grid storage → EV cells; **acquired by company 3 in 2021**, stops filing its own claims |
| 9 | Insurance / insurtech | Telematics → big-data pricing → claims automation (computer vision) → LLM underwriting copilots |
| 10 | Consumer goods / food | Packaging, reformulation (sugar tax 2018) → plant-based → sustainable packaging → AI demand forecasting |

## Era map (tech relevant to the time)

Agents must anchor each year's R&D to what was plausible then, and must not use later concepts in earlier years.

| Years | Typical themes |
|---|---|
| 2016–2017 | Blockchain/distributed ledgers and crypto, big data (Hadoop/Spark), mobile apps, IoT, early deep learning, VR/AR hype, additive manufacturing, Li-ion cost-down |
| 2018–2019 | CNNs and computer vision in production, NLP before transformers (BERT arrives late 2018), 5G trials, edge computing, GDPR-driven privacy engineering, autonomous-driving perception, open banking |
| 2020–2021 | COVID (vaccines, diagnostics, remote operations), cloud-native and Kubernetes at scale, digital twins, NFTs/metaverse hype, quantum pilots, hydrogen |
| 2022–2023 | Transformers and foundation models, MLOps, chiplets, EV scale-up, net zero and battery chemistries (LFP, sodium-ion), first GenAI pilots |
| 2024–2025 | Training and fine-tuning own LLMs, agents, retrieval systems, AI accelerators and inference cost, AI safety and evaluation, grid-scale storage |

## Numbers (deterministic, `spec.py`)

- **Claim size:** QE per company-year follows the company's arc. A base level (£80m–£600m) is scaled by
  event multipliers: COVID dip or surge, acquisitions adding a stream, divestments removing one, write-downs. There
  are 150–600 projects per claim.
- **Project values:** heavy-tailed (Pareto/lognormal). The largest project is 3–12% of the claim. The top 10
  together cover 25–55%, so in some years the AIF top 10 fall short of 50%. That is realistic and itself a signal.
- **Multi-year programmes:** each company has 6–12 long-running programmes with persistent project IDs and names,
  plus short-lived projects. The top 10 each year are mostly programme work streams, plus a few one-off projects.
  Programmes start, peak and end over the decade. **Year-on-year baselines must move:** last year's achievement
  becomes this year's baseline.
- **Cost categories:** sector-appropriate splits (staff-heavy for software and banks; consumables and clinical work
  for pharma; prototypes for automotive and aerospace). Data and cloud costs only from April 2023. The overseas
  restriction applies from periods beginning on or after 1 April 2024.
- **Scheme and rate** for large companies (`schemes-and-rates.md`):

  | Expenditure incurred | RDEC rate |
  |---|---|
  | 1 Apr 2015 – 31 Dec 2017 | 11% |
  | 1 Jan 2018 – 31 Mar 2020 | 12% |
  | 1 Apr 2020 – 31 Mar 2023 | 13% |
  | 1 Apr 2023 – 31 Mar 2024 | 20% |
  | Periods beginning on/after 1 Apr 2024 | Merged scheme, 20% |

  Periods that straddle a rate change are split pro rata. Credit is computed at the 25% (or 19%) notional-tax step.
  The PAYE cap is not modelled; this is stated in the data card.
- **AIF era:** the AIF only exists for claims made from 8 August 2023. Earlier years are produced in the same AIF
  field format for comparability and flagged `aif_era = "retro"` (they stand in for the technical report a large
  company would have provided). This is stated in the data card.

## Planted issues (subtle, large-company style)

The rates follow HMRC's picture of low large-business error. Issues are concentrated rather than spread thinly.

| Company profile | Count | Pattern |
|---|---:|---|
| Clean | 3 | No engineered issues. These are hard negatives for "big claim = risky". |
| Occasional | 5 | Issues in 1–3 of their 10 years, typically 1–8% of claim value |
| Systemic | 2 | An aggressive tax function or adviser; a recurring issue across 4–6 years |

Issue catalogue, each recorded per project row with value:

- **Evergreen project:** the same project claimed year after year with an unchanged baseline and uncertainties.
  The text signal is near-identical baseline text across years.
- **Production or scale-up after resolution:** the project continues into deployment or industrialisation years.
- **Acquisition double count:** in the year company 3 acquires company 8, company 8's project appears in company 3's
  claim and in company 8's final claim.
- **Contracted-out double claim (merged scheme, 2024+):** a project performed for a customer that is also the
  decision-maker.
- **Overseas costs after April 2024** without a qualifying exception.
- **Cloud production costs** inside data and cloud lines.
- **AI rebadging:** business-as-usual software, analytics or vendor-model integration presented as AI R&D
  (2023–2025).
- **Methodology drift:** a change in the sampling or apportionment method gives a step-change in claimed staff
  costs without agreement with the CCM.
- **Hard negatives (legitimate, recorded as such):** grant-funded work claimed correctly under RDEC; failed projects;
  a project correctly stopped when uncertainty was resolved.

## Pipeline

All output goes under `data/large_cohort/`, with organiser-only ground truth.

**Phase 0: skeleton (Python, no LLM).**
- `scripts/large_cohort/skeleton.py` fixes each company's archetype, identifiers, year-ends, corporate events
  (including the 3↔8 acquisition and the company 4 demerger), base QE trajectory and planted-issue schedule.
- Output: `skeleton.json`.

**Phase 1: company bible, one Opus agent per company (10 agents, in parallel).**
- Inputs: the skeleton entry, the era map, the `rd-claim-synthesis` skill.
- Writes `companies/<slug>/bible.md` with:
  - the company rubric: a ten-year history with ups and downs, M&A, leadership changes, sites, products, financials
    at the level of turnover and headcount bands;
  - the R&D strategy, year by year;
  - the 6–12 long-running R&D programmes, with technology, start, peak, end and key people;
  - the competent professionals.
- Also writes `companies/<slug>/bible.json` (structured: programmes, people, year themes) for `spec.py` to read.
- I review the 10 bibles before Phase 2.

**Phase 2: numbers (Python).**
- `spec.py` reads the bibles' structured programmes and allocates values: project lists per year (top 20 named,
  long tail as counts and totals), cost categories, scheme, credit and planted issues mapped to specific projects.
- Output: `spec.json`. Every figure is final here.

**Phase 3: year overviews, the same Opus agent per company (resumed via SendMessage, so its context holds the
bible).**
- For each year, a 100–200-word overview of each of the top 20 projects (programme link, aim, stage, value
  rank), plus a short claim summary.
- Output: `companies/<slug>/<year>/overview.md` and `overviews.jsonl`.

**Phase 4: detailed AIF, Opus writers, one per company-year (100 agents, run in waves of about 10–20).**
- Each writer reads the bible, its year's overview, the spec rows and the **previous year's AIF for the same
  programmes**, so baselines move forward. It writes the 10 AIF rows:
  - field of science or technology: short;
  - baseline, advance sought, uncertainties, and how/when resolved: 300–500 words each.
- Output: `companies/<slug>/<year>/aif.md` (fixed machine-parseable format, as in cohort 3) and `aif.jsonl`.
- One agent per company-year keeps each writer's context comfortably small (~20k words of output). A single agent
  per company writing all 100 rows (~180k words) would exceed a sensible context and degrade quality.

**Phase 5: assemble and verify (Python).**
- Checks:
  - parse every AIF;
  - check word bands per field;
  - check figures against the spec (no invented £ amounts);
  - check era consistency (a banned-anachronism list per year, e.g. "LLM" before 2020, "ChatGPT" before 2023);
  - check year-on-year baseline movement (similarity of the same programme's baseline across years);
  - check identifier safety.
- Failures are sent back to the same writer for a fix.
- Build the dataset:
  - `claims_by_year.csv`: 100 rows (company-year: QE, project count, categories, scheme, rate, credit, top-10
    coverage %);
  - `aif_projects.csv`: 1,000 rows;
  - `project_overviews.csv`: 2,000 rows;
  - `ground_truth.csv`;
  - `README.md`.

**Phase 6: features.** These extend `features.py` with cross-year features:
- baseline drift per programme;
- year-on-year text similarity;
- QE and project-count trajectories against corporate events;
- top-10 coverage;
- era-novelty of vocabulary.

## Cost and time

- **Output volume:** about 2m words of detailed AIF text, plus 300k words of overviews and 100k words of bibles,
  which is roughly 3–3.5m output tokens.
- **Input:** about 2–3m tokens, since each Phase-4 writer reads its bible and the previous year's AIF.
- **Cost:** on Opus throughout, as requested, this is a large spend; expect a three-figure sum. Using Sonnet for
  Phase 4 only (Opus for bibles, overviews and review) would cut the bulk of the cost with little quality loss on
  structured AIF prose.
- **Time:** Phase 1 takes about 15–30 minutes in parallel. Phase 4 runs in waves; about 1–2 hours wall-clock.

## Validation targets

- Every figure in every text traces to `spec.json`.
- Field word counts fall in the 300–500 band; the short field is under 40 words.
- No anachronisms. Era vocabulary is checked automatically and spot-read.
- For clean programmes, year-on-year baseline similarity is below the threshold; evergreen plants are above it.
- The 3↔8 acquisition is consistent across both companies' texts and figures.
- A manual read of 10 random rows per company before release.

## Decisions needed

1. **Phase-4 model:** Opus for all 1,000 detailed rows as requested, or Sonnet for Phase 4 to cut cost (Opus still
   designs the companies and overviews)?
2. **Year range:** accounting periods ending 2016–2025 (recommended), or 2017–2026?
3. **Agent count:** 10 company agents plus 100 year-writers as above (recommended), or exactly one agent per
   company (cheaper to coordinate, but lower quality in later years as context fills)?

# Phase 1 brief: design one large company's ten-year R&D history

You are designing one **fictional large UK company** for a synthetic HMRC R&D dataset. It files one R&D
expenditure credit (RDEC/merged-scheme) claim per year for ten years, each covering hundreds of projects worth
£100m+. Cheaper models will later write each year's AIF text from briefs you write, so your design must be rich,
specific and internally consistent: you are the single source of truth for this company.

Read first:
- `data/large_cohort/skeleton.json`: your company's entry (identity, identifiers, year-end, adviser, arc, corporate
  events, claim totals, and the planted-issue / hard-negative schedule). **Do not change anything in it.**
- `docs/plans/cohort4-large-company-claims.md`: the plan, including the era map.
- `.claude/skills/rd-claim-synthesis/SKILL.md` and its `references/what-counts-as-rd.md`: what counts as R&D,
  strong versus weak AIF text, and grey areas. `references/compliance-mrep-rdec.md` covers large-business specifics.

## Rules

- Everything is **fictional**: company, people, products, sites, suppliers and customers. Real technologies,
  standards and public research trends are fine (e.g. "transformer models", "5G NR Release 16", "LFP chemistry",
  "mRNA-LNP"). Do not name real companies, real products or real people. Fictionalise vendors ("a hyperscale cloud
  provider", "a US GPU vendor").
- **Era-true:** each year's R&D uses only what was plausible then. Follow the plan's era map. No LLMs before 2019,
  no "ChatGPT-style" before late 2022, no "agentic AI" before 2024. Crypto, blockchain and VR peak in 2016–18.
- **Corporate arc:** follow the skeleton arc and events exactly, adding colour (leadership changes, restructurings,
  product launches, sites opened or closed, ups and downs). Keep events within the skeleton's years.
- UK English. Identifiers exactly as in the skeleton. Postcodes use the skeleton's `ZZ` postcode area.

## Shared fact (Ostmark n=3 and Voltaine n=8 only)

On 1 October 2021 Ostmark Automotive Systems acquired Voltaine Energy Storage's **cell-R&D division** in a share
and asset deal. The division runs the **HELIX programme** (high-nickel cathode and silicon-anode cell chemistry for
EV cells). Voltaine's programme id is `VES-HELIX`; after completion Ostmark runs it as `OAS-HELIX`. Three people
transfer: **Dr Imogen Haltby** (Head of Cell Chemistry), **Dr Rafael Okonjo** (Principal Electrochemist) and
**Sunniva Brekke** (Cell Prototyping Lead). Voltaine keeps grid storage and moves on to sodium-ion and
long-duration storage. Use exactly these names and ids. Voltaine's FY2021 claim and Ostmark's FY2022 claim both
include HELIX work for October–December 2021: this is the planted `acquisition_double_count`.

## Deliverables (write under `data/large_cohort/companies/<slug>/`)

### 1. `bible.md`: the company rubric (4,000–7,000 words)

- **Company profile:** history before 2016, headquarters and sites, divisions, products, customers, competitors
  (fictional), ownership, the leadership team over time, and the culture of the R&D function.
- **Year-by-year chronicle, one subsection per FY:** business performance, turnover and headcount, major events
  (the skeleton events plus your colour), the R&D strategy and budget story that year, and how the R&D claim
  process is run (tax function, adviser, CCM relationship, apportionment and sampling method; note any change in
  method).
- **R&D programmes:** 6–12 long-running programmes. For each give:
  - the technology and field of science;
  - the scientific or technological baseline when it started;
  - the overall advance sought;
  - a year-by-year state of the art and what was achieved;
  - when and how it ends;
  - the key people.

  The **baselines must move**: each year's achievement becomes the next year's baseline, except where the skeleton
  plants `evergreen_project`.
- **People:** 15–30 named people (R&D leaders, competent professionals, programme leads, finance and tax), with
  roles, qualifications, joining and leaving years.
- **Planted issues and hard negatives:** for each skeleton entry, say exactly where and how it shows up: which
  project, what the text would claim, and what is actually true. Keep it plausible and subtle. This is organiser-only
  material, written in a clearly marked final section.

### 2. `bible.json`: the structured version (`spec.py` reads it)

```json
{
  "slug": "...",
  "hq": "town, ZZnn nXX",
  "financials": {"2016": {"turnover_gbp": 0, "headcount": 0, "rd_headcount": 0, "profit_before_tax_gbp": 0}, "...": {}},
  "people": [{"id": "P01", "name": "...", "role": "...", "qualifications": "...", "from_fy": 2016, "to_fy": 2025,
              "competent_professional": true}],
  "programmes": [{"id": "XXX-P01", "name": "...", "technology": "...", "field": "...", "start_fy": 2016,
                  "end_fy": 2021, "lead_person": "P03", "summary": "..."}],
  "projects_by_year": {
    "2016": [
      {"project_id": "XXX-2016-001", "name": "...", "programme_id": "XXX-P01 or null",
       "weight": 7.5, "status": "new|continuing|final", "summary": "2-3 sentences",
       "plant": "<issue key from skeleton or null>", "hard_negative": "<key or null>"}
    ]
  }
}
```

- **`projects_by_year`:** for every FY, list **22–25 significant projects**, the candidates for that year's top 20.
  `weight` (1–10, decimals allowed) sets relative size; `spec.py` turns weights into £ values, so the largest
  workstreams of the biggest programmes should carry the highest weights.
  - **Project IDs:** a programme work stream that continues across years keeps the same `project_id` and name
    (`XXX-2016-001` keeps its id in 2017 and later). One-off projects get a new id in their year.
- **`plant`:** every skeleton issue for a year must be attached to at least one project that year with
  `plant` = the issue key. The project carrying the plant must have a weight that puts it in the top 10 (≥ 6),
  so it reaches the detailed AIF.
- **`hard_negative`:** every skeleton hard negative must likewise be attached to a top-10-weight project.
- Use 2–4 uppercase letters from your company name as the `XXX` prefix (e.g. `CIN`, `VEL`). Ostmark and Voltaine
  use `OAS` and `VES`; HELIX projects use ids `VES-HELIX-…` and `OAS-HELIX-…`.

Validate the JSON before finishing:
- it parses;
- every FY 2016–2025 has 22–25 projects;
- every skeleton issue and hard negative is attached as required.

Then reply with:
- a 10-line summary of the company and its arc;
- the programme list;
- where each plant and hard negative sits.

You will be contacted again later (same conversation) to write per-year briefs for the AIF writers, so keep your
design in mind.

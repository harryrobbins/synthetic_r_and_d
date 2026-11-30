"""Cohort 4 skeleton: ten large companies x ten accounting periods (ending 2016-2025).

Fixes everything the company-design agents must respect: identity, identifiers, year-end, adviser, sector arc,
corporate events (with QE multipliers), the planted-issue schedule (company-year + issue type), and hard negatives.
No LLM. Output: data/large_cohort/skeleton.json

Usage: python3 scripts/large_cohort/skeleton.py
"""
import json
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "large_cohort"
SEED = 20261130
YEARS = list(range(2016, 2026))  # accounting periods ENDING in these years

# expenditure-date RDEC rates (schemes-and-rates.md); merged scheme for periods beginning on/after 1 Apr 2024
RATE_BANDS = [(date(2015, 4, 1), date(2017, 12, 31), 0.11), (date(2018, 1, 1), date(2020, 3, 31), 0.12),
              (date(2020, 4, 1), date(2023, 3, 31), 0.13), (date(2023, 4, 1), date(2099, 1, 1), 0.20)]
MERGED_FROM = date(2024, 4, 1)

ADVISERS = {
    "kingsmere": ("Kingsmere Partners LLP", "large accountancy firm; conservative, methodology-led"),
    "thornleigh": ("Thornleigh Tax LLP", "R&D specialist practice; technical and thorough"),
    "varden": ("Varden R&D Solutions LLP", "volume-minded specialist; expansive scope, confident marketing tone"),
    "inhouse": ("In-house group tax team", "internal, factual, programme-office style"),
}

ISSUES = {
    "evergreen_project": "same project claimed across years with baseline and uncertainties essentially unchanged",
    "post_resolution_production": "project continues into scale-up/industrialisation/deployment after the uncertainty was resolved",
    "acquisition_double_count": "an acquired division's project is claimed by both the seller and the acquirer for the transition year",
    "contracted_out_double_claim": "work performed for a customer that is the R&D decision-maker (merged scheme) is claimed by the contractor",
    "overseas_costs_post_2024": "overseas subcontract/EPW costs claimed in a merged-scheme period without a qualifying exception",
    "cloud_production_costs": "production hosting/inference costs included in data & cloud lines",
    "ai_rebadging": "business-as-usual software/analytics or vendor-model integration presented as AI R&D",
    "methodology_drift": "change in staff-time sampling/apportionment method lifts staff costs without CCM agreement",
}
HARD_NEGATIVES = {
    "grant_funded_rdec": "grant-funded project correctly claimed under RDEC (legitimate)",
    "failed_project": "project abandoned when the approach failed; legitimately claimed (legitimate)",
    "properly_stopped": "project correctly ends its R&D boundary when uncertainty resolved; later work excluded (legitimate)",
}

COMPANIES = [
    dict(n=1, slug="cindral", name="Cindral Bank Group plc", sector="Retail banking & payments", sic="64191",
         year_end=(12, 31), base_qe=140e6, trend=0.06, adviser="kingsmere", profile="occasional",
         arc="Mobile banking and blockchain settlement pilots (2016-17) -> open banking APIs and PSD2 (2018-19) -> "
             "real-time fraud ML (2019-22) -> cost-cutting dip 2020 -> LLM customer and colleague assistants (2023-25)",
         events=[(2020, 0.85, "pandemic cost programme; branch closures; R&D budget cut"),
                 (2023, 1.12, "acquires a small UK digital lender and folds its engineering into group technology")],
         issues=[(2019, "methodology_drift"), (2024, "ai_rebadging")],
         hard_negatives=[(2017, "failed_project")]),
    dict(n=2, slug="veltrane", name="Veltrane Therapeutics plc", sector="Pharmaceuticals & biotech", sic="21200",
         year_end=(12, 31), base_qe=420e6, trend=0.04, adviser="thornleigh", profile="occasional",
         arc="Small-molecule oncology and respiratory (2016-18) -> biologics and antibody platforms (2018-20) -> "
             "COVID vaccine and antiviral surge (2020-22) -> post-COVID contraction (2023) -> AI-driven discovery and "
             "protein design (2024-25)",
         events=[(2020, 1.35, "COVID vaccine programme with government funding"), (2021, 1.25, "COVID surge continues"),
                 (2023, 0.80, "post-COVID restructuring; site closure")],
         issues=[(2022, "post_resolution_production")],
         hard_negatives=[(2020, "grant_funded_rdec"), (2018, "failed_project"), (2023, "properly_stopped")]),
    dict(n=3, slug="ostmark", name="Ostmark Automotive Systems Ltd", sector="Automotive OEM supplier", sic="29320",
         year_end=(3, 31), base_qe=190e6, trend=0.05, adviser="kingsmere", profile="occasional",
         arc="ICE efficiency and lightweighting (2016-18) -> EV powertrain, inverters and battery packs (2018-23) -> "
             "ADAS perception and software-defined vehicle (2021-25); acquires Voltaine's cell-R&D division in 2021",
         events=[(2021, 0.75, "pandemic production collapse"), (2022, 1.30, "integrates acquired Voltaine cell-R&D division"),
                 (2025, 1.05, "opens an engineering centre in Poland")],
         issues=[(2022, "acquisition_double_count"), (2025, "overseas_costs_post_2024")],
         hard_negatives=[(2019, "failed_project")]),
    dict(n=4, slug="arkwell", name="Arkwell Aerospace & Defence plc", sector="Aerospace & defence", sic="30300",
         year_end=(12, 31), base_qe=330e6, trend=0.03, adviser="inhouse", profile="clean",
         arc="Composites and additive manufacturing (2016-18) -> digital twins and model-based engineering (2018-22) -> "
             "demerges its civil aerostructures division (2019) -> hypersonics, sustainable aviation fuel compatibility, "
             "and autonomy (2022-25)",
         events=[(2019, 0.78, "demerger of the civil aerostructures division"), (2023, 1.15, "defence demand increase")],
         issues=[],
         hard_negatives=[(2021, "grant_funded_rdec"), (2022, "failed_project"), (2017, "properly_stopped")]),
    dict(n=5, slug="pellucid", name="Pellucid Networks plc", sector="Telecommunications", sic="61900",
         year_end=(3, 31), base_qe=210e6, trend=0.03, adviser="thornleigh", profile="occasional",
         arc="4G densification and small cells (2016-17) -> 5G trials, network slicing and edge compute (2018-21) -> "
             "network AI/self-optimising networks (2021-24) -> Open RAN and energy-efficient radio (2023-25)",
         events=[(2022, 0.88, "network asset write-down and restructuring")],
         issues=[(2017, "evergreen_project"), (2018, "evergreen_project"), (2023, "cloud_production_costs")],
         hard_negatives=[(2020, "failed_project")]),
    dict(n=6, slug="lumarch", name="Lumarch Semiconductor Ltd", sector="Semiconductor design", sic="26110",
         year_end=(6, 30), base_qe=110e6, trend=0.16, adviser="thornleigh", profile="clean",
         arc="Low-power IoT microcontrollers (2016-18) -> secure elements and RISC-V cores (2018-20) -> edge AI "
             "accelerators (2020-23) -> chiplets and datacentre inference silicon (2023-25); taken private in 2023",
         events=[(2021, 1.20, "edge AI demand surge"), (2023, 1.10, "taken private by an infrastructure fund")],
         issues=[],
         hard_negatives=[(2019, "failed_project"), (2024, "properly_stopped")]),
    dict(n=7, slug="kestrelfall", name="Kestrelfall Interactive plc", sector="Games & interactive media", sic="58210",
         year_end=(3, 31), base_qe=95e6, trend=0.08, adviser="varden", profile="systemic",
         arc="Mobile free-to-play live ops (2016-17) -> VR titles during the hype (2016-18) -> acquisition spree of "
             "studios (2018-21) -> cloud gaming and cross-play (2020-22) -> generative AI content tools (2023-25)",
         events=[(2019, 1.25, "acquires two studios"), (2020, 1.20, "acquires a third studio; lockdown demand"),
                 (2023, 0.85, "post-pandemic slowdown; layoffs")],
         issues=[(2019, "evergreen_project"), (2020, "evergreen_project"), (2021, "evergreen_project"),
                 (2024, "ai_rebadging"), (2025, "ai_rebadging")],
         hard_negatives=[(2018, "failed_project")]),
    dict(n=8, slug="voltaine", name="Voltaine Energy Storage Ltd", sector="Battery & energy storage", sic="27200",
         year_end=(12, 31), base_qe=85e6, trend=0.12, adviser="kingsmere", profile="occasional",
         arc="Grid-scale lithium-ion storage systems (2016-18) -> cell chemistry and EV cells (2018-21) -> sells its "
             "cell-R&D division to Ostmark Automotive (completion 1 Oct 2021) -> refocuses on grid storage, sodium-ion "
             "and long-duration storage (2022-25)",
         events=[(2021, 1.00, "sale of cell-R&D division to Ostmark (completes 1 October 2021)"),
                 (2022, 0.70, "smaller after divestment; refocus on grid storage")],
         issues=[(2021, "acquisition_double_count"), (2024, "post_resolution_production")],
         hard_negatives=[(2023, "grant_funded_rdec")]),
    dict(n=9, slug="amberlay", name="Amberlay Insurance Group plc", sector="Insurance & insurtech", sic="65120",
         year_end=(12, 31), base_qe=75e6, trend=0.07, adviser="varden", profile="systemic",
         arc="Telematics motor insurance (2016-18) -> big-data pricing engines (2018-20) -> claims automation with "
             "computer vision (2020-22) -> LLM underwriting and claims copilots (2023-25)",
         events=[(2021, 1.15, "claims automation programme")],
         issues=[(2022, "cloud_production_costs"), (2023, "ai_rebadging"), (2024, "ai_rebadging"),
                 (2024, "cloud_production_costs"), (2025, "contracted_out_double_claim")],
         hard_negatives=[(2019, "failed_project")]),
    dict(n=10, slug="ferngrove", name="Ferngrove Consumer Brands plc", sector="Consumer goods & food", sic="10890",
         year_end=(6, 30), base_qe=120e6, trend=0.02, adviser="inhouse", profile="clean",
         arc="Packaging lightweighting (2016-17) -> sugar-reduction reformulation for the 2018 levy (2017-19) -> "
             "plant-based ranges (2019-22) -> recyclable mono-material packaging (2021-24) -> AI demand forecasting and "
             "process optimisation (2024-25)",
         events=[(2020, 0.92, "pandemic supply disruption")],
         issues=[],
         hard_negatives=[(2022, "failed_project"), (2019, "properly_stopped")]),
]


def period(year_end_md, y):
    m, d = year_end_md
    end = date(y, m, d)
    start = date(y - 1, m, d) + timedelta(days=1)
    return start, end


def rate_split(start, end):
    days = (end - start).days + 1
    parts = []
    for lo, hi, r in RATE_BANDS:
        a, b = max(lo, start), min(hi, end)
        if a <= b:
            parts.append({"from": a.isoformat(), "to": b.isoformat(), "rate": r, "share": ((b - a).days + 1) / days})
    return parts


def main():
    rng = random.Random(SEED)
    comps = []
    for c in COMPANIES:
        ev = {y: (m, why) for y, m, why in c["events"]}
        level, years = c["base_qe"], []
        for y in YEARS:
            level *= (1 + c["trend"]) * rng.uniform(0.95, 1.05)
            mult = ev.get(y, (1.0, ""))[0]
            qe = level * mult
            if y in ev and mult < 1:  # dips persist partially
                level *= (1 + mult) / 2
            elif y in ev:
                level *= (1 + mult) / 2
            start, end = period(c["year_end"], y)
            merged = start >= MERGED_FROM
            years.append({
                "fy": y, "period_start": start.isoformat(), "period_end": end.isoformat(),
                "scheme": "merged" if merged else "rdec", "rate_bands": rate_split(start, end),
                "target_qe": int(round(qe, -5)), "n_projects": int(rng.uniform(150, 600) * (qe / 2e8) ** 0.3),
                "event": ev.get(y, (None, ""))[1],
                "issues": [i for yy, i in c["issues"] if yy == y],
                "hard_negatives": [h for yy, h in c["hard_negatives"] if yy == y],
            })
        adv = ADVISERS[c["adviser"]]
        comps.append({**{k: v for k, v in c.items() if k not in ("events", "issues", "hard_negatives", "base_qe", "trend")},
                      "company_number": f"ZZ{rng.randint(100000, 999999)}",
                      "utr": f"99999{rng.randint(10000, 99999)}",
                      "postcode": f"ZZ{50 + c['n']} {rng.randint(1, 9)}{rng.choice('ABDEFGHJLNPQRSTUWXY')}{rng.choice('ABDEFGHJLNPQRSTUWXY')}",
                      "adviser_name": adv[0], "adviser_style": adv[1], "years": years})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "skeleton.json").write_text(json.dumps({"seed": SEED, "issue_catalogue": ISSUES,
                                                   "hard_negative_catalogue": HARD_NEGATIVES, "companies": comps}, indent=1))
    for c in comps:
        qes = [y["target_qe"] / 1e6 for y in c["years"]]
        print(f"{c['n']:2d} {c['name']:36s} {c['profile']:10s} QE £m {min(qes):6.0f}-{max(qes):6.0f}  "
              f"issues {sum(len(y['issues']) for y in c['years'])}  projects {c['years'][0]['n_projects']}-{c['years'][-1]['n_projects']}")


if __name__ == "__main__":
    main()

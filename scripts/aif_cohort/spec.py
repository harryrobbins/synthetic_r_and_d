"""Deterministic spec for cohort 2: 50 original AIF claims + 50 linked resubmissions.

No LLM here. This decides every company, figure, scheme, project boundary, planted issue,
resubmission type and the exact figure changes, then writes data/aif_cohort/spec.json.
generate.py turns the spec into text; the text must follow these figures, never the reverse.

Rules and rates live in RULES below (sourced from .claude/skills/rd-claim-synthesis/references).
Usage: python3 scripts/aif_cohort/spec.py [--seed N]
"""
import argparse
import copy
import json
import random
import sys
from datetime import date, timedelta

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import OUT, COST_COLUMNS  # noqa: E402

N_ORIGINALS = 50
FOCUS_SHARE = 0.5
TODAY = date(2026, 11, 30)

RULES = {
    # periods beginning on/after this date use the merged scheme / ERIS
    "merged_from": date(2024, 4, 1),
    "eris_threshold_pre_merged": 0.40,   # periods beginning 1 Apr 2023 – 31 Mar 2024
    "eris_threshold": 0.30,              # periods beginning on/after 1 Apr 2024
    "credit_rate": 0.20,                 # RDEC / merged expenditure credit
    "notional_tax_loss": 0.19,           # merged scheme, loss-maker
    "notional_tax_profit": 0.25,         # merged scheme / RDEC, profitable (main rate)
    "sme_additional_deduction": 0.86,
    "sme_payable_rate": 0.10,
    "eris_payable_rate": 0.145,
    "epw_subcontract_unconnected_pct": 0.65,
    "amend_months_after_period_end": 24,  # claim must be made/amended within 2 years of period end
}

# ---------------------------------------------------------------- reference data
FOCUS = {
    "sector": "Software & AI",
    "sic": ["62012", "62020", "62090", "58290", "63110"],
    "niches": [
        ("fintech", "payments reconciliation, fraud scoring, lending decisioning, open-banking data"),
        ("healthtech SaaS", "clinical triage software, medical imaging pipelines, patient-flow scheduling"),
        ("cyber security", "anomaly detection, secure enclaves, malware classification, identity"),
        ("data platforms", "streaming databases, query engines, data quality, lakehouse tooling"),
        ("ML/LLM products", "retrieval-augmented assistants, document understanding, model compression, evaluation"),
        ("games", "procedural generation, netcode, real-time physics, rendering"),
        ("edtech", "adaptive learning engines, automated marking, speech assessment"),
        ("logistics software", "route optimisation, demand forecasting, warehouse robotics control"),
        ("legal & regtech", "contract analysis, regulatory change tracking, AML screening"),
        ("proptech & IoT", "building telemetry, energy optimisation, sensor fusion"),
    ],
    "fields": ["Computer science", "Software engineering", "Artificial intelligence and machine learning",
               "Data science", "Information security", "Distributed systems"],
}

OTHER_SECTORS = [
    {"sector": "Pharmaceuticals & biotech", "sic": ["21200", "72110"],
     "fields": ["Biotechnology", "Pharmaceutical science", "Analytical chemistry"],
     "topics": "formulation stability, assay development, biocatalysis, drug delivery, diagnostics"},
    {"sector": "Advanced manufacturing", "sic": ["25620", "28990", "32990"],
     "fields": ["Mechanical engineering", "Materials science", "Manufacturing engineering"],
     "topics": "additive manufacturing, precision machining, composites, coatings, process control"},
    {"sector": "Automotive & transport", "sic": ["29100", "29320"],
     "fields": ["Mechanical engineering", "Electrical engineering", "Battery technology"],
     "topics": "battery packs, thermal management, lightweighting, drivetrain control"},
    {"sector": "Energy & clean tech", "sic": ["35110", "27110", "71129"],
     "fields": ["Energy engineering", "Electrochemistry", "Electrical engineering"],
     "topics": "heat pumps, hydrogen, grid storage, solar inverters, carbon capture"},
    {"sector": "Food & agritech", "sic": ["10890", "01610", "10710"],
     "fields": ["Food science", "Agricultural science", "Microbiology"],
     "topics": "shelf life, plant-based proteins, fermentation, crop sensing, packaging"},
    {"sector": "Construction & engineering services", "sic": ["42990", "71122", "43999"],
     "fields": ["Civil engineering", "Structural engineering", "Building services engineering"],
     "topics": "ground engineering, modular construction, low-carbon concrete, building performance"},
]

ROLES = {
    "Software & AI": [("CTO", 105_000, 115_000), ("Principal Engineer", 85_000, 100_000),
                      ("Senior Software Engineer", 65_000, 85_000), ("Software Engineer", 45_000, 65_000),
                      ("ML Engineer", 60_000, 90_000), ("Data Scientist", 55_000, 80_000),
                      ("DevOps Engineer", 55_000, 75_000), ("QA Engineer", 40_000, 55_000),
                      ("Product Manager", 60_000, 80_000)],
    "default": [("Technical Director", 85_000, 110_000), ("Principal Scientist/Engineer", 65_000, 85_000),
                ("Senior Engineer/Scientist", 50_000, 70_000), ("Engineer/Scientist", 35_000, 50_000),
                ("Technician", 28_000, 38_000), ("Project Manager", 50_000, 65_000)],
}

# cost mix as a share of staff costs (other categories added on top of staff)
MIX = {
    "Software & AI": dict(externally_provided_workers=(0, .25), contracted_out_rd=(0, .10), consumables=(0, .01),
                          software=(.02, .08), cloud_computing=(.03, .20)),
    "Pharmaceuticals & biotech": dict(externally_provided_workers=(0, .1), contracted_out_rd=(.05, .35),
                                      consumables=(.15, .45), software=(.01, .04), cloud_computing=(0, .03)),
    "default": dict(externally_provided_workers=(0, .15), contracted_out_rd=(0, .2), consumables=(.08, .35),
                    software=(.01, .05), cloud_computing=(0, .03)),
}

AGENTS = [
    # id, name, kind, aggressive, house style for the writer
    ("AGT-01", "Halden Moor LLP", "accountancy firm", False, "measured, plain English, cites evidence and dates"),
    ("AGT-02", "Pellow & Strand Chartered Accountants", "accountancy firm", False, "concise, conservative, numbered points"),
    ("AGT-03", "Kittering R&D Advisory Ltd", "specialist adviser", False, "technical, specific, DSIT-guideline vocabulary used precisely"),
    ("AGT-04", "Cardine Tax LLP", "accountancy firm", False, "formal, long sentences, cautious qualifiers"),
    ("AGT-05", "Orrin Technical Claims Ltd", "specialist adviser", False, "engineer-written, terse, metric-heavy"),
    ("AGT-06", "Vantrell Innovation Ltd", "specialist adviser", False, "polished consultancy prose, structured headings in prose"),
    ("AGT-07", "Brightwater Relief Partners Ltd", "volume specialist", True,
     "templated and confident: 'sought to achieve an appreciable advance', 'industry-leading', 'novel', "
     "'no readily available solution existed', repeated stock phrases, few specifics"),
    ("AGT-08", "Claimwise Innovation Ltd", "volume specialist", True,
     "salesy and expansive: frames the whole product roadmap as R&D, stresses 'bespoke', 'cutting-edge', "
     "'proprietary AI', uncertainty described as 'whether it could be achieved within time and budget'"),
    ("AGT-09", "Northgate Grant & Tax Ltd", "volume specialist", True,
     "boilerplate heavy, near-identical paragraph skeletons across clients, vague baselines ('the industry'), "
     "lists of technologies rather than problems"),
    ("AGT-10", "Mereworth Accountancy", "accountancy firm", False, "short, generic but honest, light on technical depth"),
    ("AGT-11", "In-house (finance team)", "in-house", False, "practical, internal-document tone, project codes and plain dates"),
    ("AGT-12", "Tessaly Consulting LLP", "specialist adviser", False, "academic tone, references to literature and methods"),
]
LEGIT_AGENTS = [a[0] for a in AGENTS if not a[3]]
AGGR_AGENTS = [a[0] for a in AGENTS if a[3]]

# ---------------------------------------------------------------- resubmission catalogue
# share of the 50 resubmissions; class drives ground-truth legitimacy
REVISION_TYPES = {
    # legitimate
    "arithmetic_correction": ("legitimate", 6),
    "missed_cost_added":     ("legitimate", 6),
    "ineligible_removed":    ("legitimate", 6),
    "rearticulation":        ("legitimate", 4),
    "scheme_correction":     ("legitimate", 3),
    # aggressive
    "apportionment_uplift":  ("aggressive", 5),
    "scope_creep":           ("aggressive", 5),
    "category_stuffing":     ("aggressive", 4),
    "eris_gaming":           ("aggressive", 3),
    "boilerplate_rewrite":   ("aggressive", 3),
    # mixed
    "fix_plus_padding":      ("mixed", 5),
}
assert sum(n for _, n in REVISION_TYPES.values()) == N_ORIGINALS

# types that need something planted in the original claim
NEEDS_PLANT = {"missed_cost_added": "omission", "ineligible_removed": "ineligible_line",
               "fix_plus_padding": "ineligible_line", "scheme_correction": "scheme_error",
               "eris_gaming": "near_eris"}

ROUTINE_PROJECTS = {
    "Software & AI": ["customer-facing UI redesign", "migration of the hosting estate to Kubernetes",
                      "integration with a third-party payments/CRM API", "SOC 2 / ISO 27001 compliance tooling",
                      "rollout of an off-the-shelf LLM assistant for internal teams", "mobile app rebuild in a cross-platform framework"],
    "default": ["ERP implementation", "factory layout reconfiguration", "routine product line extension",
                "customer-specific tooling to an existing design", "marketing-led packaging refresh"],
}

INELIGIBLE_LINES = {
    "Software & AI": [("cloud_computing", "production hosting for live customers"),
                      ("software", "company-wide productivity and CRM licences"),
                      ("contracted_out_rd", "offshore development team (non-UK subcontractor)"),
                      ("staffing_costs", "director dividends treated as salary")],
    "default": [("consumables", "materials in batches later sold to customers"),
                ("other_costs", "capital equipment purchase"),
                ("contracted_out_rd", "overseas test laboratory"),
                ("staffing_costs", "director dividends treated as salary")],
}


# ---------------------------------------------------------------- helpers
def nic(salary, period_end):
    if period_end <= date(2025, 4, 5):
        return round(max(0, salary - 9_100) * 0.138)
    return round(max(0, salary - 5_000) * 0.15)


def month_start(rng, lo, hi):
    months = (hi.year - lo.year) * 12 + hi.month - lo.month
    k = rng.randint(0, months)
    y, m = divmod(lo.month - 1 + k, 12)
    return date(lo.year + y, m + 1, 1)


def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    return date(d.year + y, m + 1, d.day)


def staff_cost(staff, period_end):
    return sum(round((s["salary"] + nic(s["salary"], period_end) + round(s["salary"] * .05)) * s["rd_pct"])
               for s in staff)


def scheme_and_benefit(c):
    """Return (scheme, benefit dict) for a claim dict with costs, size, profit, intensity, period."""
    qe = sum(c["costs"].values())
    start = date.fromisoformat(c["accounting_period_start"])
    sme = c["size"] != "large"
    loss = c["trading_profit_loss"] < 0
    inten = c["rd_intensity"]
    R = RULES
    if start >= R["merged_from"]:
        if sme and loss and inten >= R["eris_threshold"]:
            scheme = "eris"
        else:
            scheme = "merged-loss" if loss else "merged-profit"
    else:
        if not sme:
            scheme = "rdec"
        elif loss and inten >= R["eris_threshold_pre_merged"]:
            scheme = "eris"
        else:
            scheme = "sme-loss" if loss else "sme-profit"
    if scheme in ("merged-profit", "rdec"):
        credit = qe * R["credit_rate"]
        b = dict(credit=round(credit), net_benefit=round(credit * (1 - R["notional_tax_profit"])))
    elif scheme == "merged-loss":
        credit = qe * R["credit_rate"]
        b = dict(credit=round(credit), net_benefit=round(credit * (1 - R["notional_tax_loss"])))
    elif scheme in ("eris", "sme-loss"):
        rate = R["eris_payable_rate"] if scheme == "eris" else R["sme_payable_rate"]
        extra = qe * R["sme_additional_deduction"]
        surr = min(-c["trading_profit_loss"] + extra, qe * (1 + R["sme_additional_deduction"]))
        b = dict(additional_deduction=round(extra), surrenderable_loss=round(surr),
                 net_benefit=round(surr * rate))
    else:  # sme-profit: tax saved on the additional deduction
        extra = qe * R["sme_additional_deduction"]
        b = dict(additional_deduction=round(extra), net_benefit=round(extra * R["notional_tax_profit"]))
    return scheme, b


def finalise(c):
    c["total_qualifying_expenditure"] = sum(c["costs"].values())
    # intensity = relevant R&D expenditure / total relevant expenditure (company costs)
    c["rd_intensity"] = round(c["total_qualifying_expenditure"] / c["total_relevant_expenditure"], 4)
    c["scheme"], c["benefit"] = scheme_and_benefit(c)
    c["claimed_benefit"] = c["benefit"]["net_benefit"]
    return c


def _force_merged_period(rng, c):
    if date.fromisoformat(c["accounting_period_start"]) < RULES["merged_from"]:
        start = month_start(rng, date(2024, 4, 1), date(2024, 12, 1))
        end = add_months(start, 12) - timedelta(days=1)
        c["accounting_period_start"], c["accounting_period_end"] = start.isoformat(), end.isoformat()
        c["submission_date"] = min(end + timedelta(days=rng.randint(120, 300)), TODAY - timedelta(days=60)).isoformat()


def split(rng, total, n):
    w = [rng.uniform(.5, 2) for _ in range(n)]
    parts = [round(total * x / sum(w)) for x in w]
    parts[0] += total - sum(parts)
    return parts


# ---------------------------------------------------------------- originals
ID_PREFIX = "N"
COHORT = "cohort2"


def make_original(rng, i, focus, base_quality, plant):
    if focus:
        sector = FOCUS["sector"]
        niche, niche_topics = rng.choice(FOCUS["niches"])
        sic, fields, topics = rng.choice(FOCUS["sic"]), FOCUS["fields"], niche_topics
    else:
        s = rng.choice(OTHER_SECTORS)
        sector, niche, sic, fields, topics = s["sector"], s["sector"].lower(), rng.choice(s["sic"]), s["fields"], s["topics"]
    # HMRC R&D statistics: most claims are small (58% of claims are <= £50k relief), large RDEC claims are few
    size = rng.choices(["micro", "small", "medium", "large"], [.35, .40, .19, .06])[0]
    headcount = {"micro": rng.randint(3, 9), "small": rng.randint(10, 49),
                 "medium": rng.randint(50, 249), "large": rng.randint(250, 1200)}[size]
    start = month_start(rng, date(2023, 4, 1), date(2025, 1, 1))
    end = add_months(start, 12) - timedelta(days=1)

    roles = ROLES["Software & AI"] if focus else ROLES["default"]
    n_rd = max(2, min(30, round(headcount * rng.uniform(.1, .45 if focus else .3))))
    staff = []
    for k in range(n_rd):
        role, lo, hi = roles[0] if k == 0 else rng.choice(roles[1:])
        staff.append({"role": role, "salary": rng.randrange(lo, hi, 500),
                      "rd_pct": round(rng.choice([.3, .4, .5, .6, .7, .8, .9]) if k else rng.choice([.2, .3, .4]), 2)})
    costs = {c: 0 for c in COST_COLUMNS}
    costs["staffing_costs"] = staff_cost(staff, end)
    for col, (lo, hi) in MIX.get(sector, MIX["default"]).items():
        costs[col] = int(round(costs["staffing_costs"] * rng.uniform(lo, hi), -2))

    turnover = round(headcount * rng.uniform(55_000, 160_000), -4)
    loss_p = .6 if (focus or "biotech" in sector.lower()) and size in ("micro", "small") else .3
    loss = rng.random() < loss_p
    pl = -round(turnover * rng.uniform(.05, .6), -3) if loss else round(turnover * rng.uniform(.02, .15), -3)
    qe = sum(costs.values())
    # total relevant expenditure: pick so intensity looks natural
    target_int = rng.uniform(.08, .5) if size != "large" else rng.uniform(.02, .12)
    tre = int(max(round(qe / target_int, -3), turnover - pl if turnover - pl > qe else qe * 2))

    n_proj = min(4, max(1, int(rng.lognormvariate(.6, .6))))
    c = {
        "claim_id": f"{ID_PREFIX}{i:03d}", "cohort": COHORT, "version": 1, "supersedes": None,
        "company_name": None,  # LLM invents a fictional name; spec gives identifiers
        "company_number": f"ZZ{rng.randint(100000, 999999)}",
        "utr": f"99999{rng.randint(10000, 99999)}",
        "sector": sector, "niche": niche, "sic_code": sic, "topics": topics, "focus_sector": focus,
        "size": size, "headcount": headcount, "turnover": turnover, "trading_profit_loss": pl,
        "accounting_period_start": start.isoformat(), "accounting_period_end": end.isoformat(),
        "agent_id": rng.choice(LEGIT_AGENTS + LEGIT_AGENTS + AGGR_AGENTS),
        "staff": staff, "costs": costs, "total_relevant_expenditure": tre,
        "n_projects": n_proj, "project_fields": [rng.choice(fields) for _ in range(n_proj)],
        "base_quality": base_quality, "plants": [],
        "first_time_claimant": rng.random() < .3,
    }
    filing = end + timedelta(days=rng.randint(150, 360))
    c["submission_date"] = min(filing, TODAY - timedelta(days=60)).isoformat()

    # planted features needed by the resubmission that will follow
    if plant == "omission":
        col = rng.choice(["externally_provided_workers", "consumables", "cloud_computing", "software"]
                         if focus else ["externally_provided_workers", "consumables", "contracted_out_rd"])
        c["costs"][col] = 0
        c["plants"].append({"kind": "omission", "column": col,
                            "note": f"text mentions {col.replace('_', ' ')} used on the R&D but £0 claimed"})
    elif plant == "ineligible_line":
        col, desc = rng.choice(INELIGIBLE_LINES["Software & AI" if focus else "default"])
        amt = int(round(qe * rng.uniform(.06, .25), -2))
        c["costs"][col] += amt
        c["plants"].append({"kind": "ineligible_line", "column": col, "amount": amt, "description": desc})
    elif plant == "scheme_error":
        # loss-making SME, merged-scheme period, intensity near 30%; the original mis-states the
        # denominator (e.g. includes payments to connected companies, or omits group costs)
        c["size"] = "small" if c["size"] in ("large", "medium") else c["size"]
        c["trading_profit_loss"] = -abs(c["trading_profit_loss"]) or -50_000
        _force_merged_period(rng, c)
        q = sum(c["costs"].values())
        missed = rng.random() < .5
        true_i, stated_i = (rng.uniform(.31, .37), rng.uniform(.22, .28)) if missed else \
                           (rng.uniform(.22, .28), rng.uniform(.31, .37))
        c["true_total_relevant_expenditure"] = int(round(q / true_i, -3))
        c["total_relevant_expenditure"] = int(round(q / stated_i, -3))
        c["plants"].append({"kind": "scheme_error", "direction": "missed_eris" if missed else "wrongly_claimed_eris",
                            "note": "R&D intensity denominator mis-stated in the original"})
    elif plant == "near_eris":
        # loss-making SME on the merged scheme with intensity 22-29%
        c["size"] = "small" if c["size"] in ("large", "medium") else c["size"]
        c["trading_profit_loss"] = -abs(c["trading_profit_loss"]) or -50_000
        _force_merged_period(rng, c)
        c["total_relevant_expenditure"] = int(round(sum(c["costs"].values()) / rng.uniform(.22, .29), -3))
        c["plants"].append({"kind": "near_eris"})
    finalise(c)
    c["project_spend"] = split(rng, c["total_qualifying_expenditure"], c["n_projects"])
    return c


# ---------------------------------------------------------------- resubmissions
def make_resub(rng, orig, rtype, j):
    cls = REVISION_TYPES[rtype][0]
    r = copy.deepcopy(orig)
    r.update(claim_id=f"{ID_PREFIX}{j:03d}", version=2, supersedes=orig["claim_id"], plants=[])
    same_agent = rtype in ("arithmetic_correction", "scheme_correction") and rng.random() < .5 \
        or rng.random() < .08
    if same_agent:
        r["agent_id"] = orig["agent_id"]
    else:
        pool = AGGR_AGENTS if cls == "aggressive" and rng.random() < .75 else LEGIT_AGENTS
        if cls == "mixed":
            pool = AGGR_AGENTS + LEGIT_AGENTS
        r["agent_id"] = rng.choice([a for a in pool if a != orig["agent_id"]])
    end = date.fromisoformat(orig["accounting_period_end"])
    sub = date.fromisoformat(orig["submission_date"])
    last = min(add_months(end, RULES["amend_months_after_period_end"]), TODAY - timedelta(days=7))
    r["submission_date"] = (sub + timedelta(days=rng.randint(30, max(31, (last - sub).days)))).isoformat()

    changes = []  # structured: what changed and whether the new text justifies it

    def chg(field, before, after, justified, text_instruction):
        changes.append({"field": field, "before": before, "after": after,
                        "justified_by_text": justified, "text_instruction": text_instruction})

    costs = r["costs"]
    if rtype == "arithmetic_correction":
        f = rng.choice([-1, 1]) * rng.uniform(.01, .05)
        before = costs["staffing_costs"]
        costs["staffing_costs"] = round(before * (1 + f))
        chg("staffing_costs", before, costs["staffing_costs"], True,
            "Keep the text almost identical (light copy-editing only). The figures were corrected for an "
            "employer NIC/pension calculation error; do not mention this in the project text.")
    elif rtype == "missed_cost_added":
        p = next(p for p in orig["plants"] if p["kind"] == "omission")
        amt = int(round(orig["total_qualifying_expenditure"] * rng.uniform(.05, .15), -2))
        costs[p["column"]] = amt
        chg(p["column"], 0, amt, True,
            f"The original text mentioned {p['column'].replace('_', ' ')} in passing but claimed nothing. Now "
            f"describe concretely what that {p['column'].replace('_', ' ')} was used for in the R&D work "
            "(who/what, which experiments or iterations, when). Otherwise keep the content close to the original.")
    elif rtype in ("ineligible_removed", "fix_plus_padding"):
        p = next(p for p in orig["plants"] if p["kind"] == "ineligible_line")
        before = costs[p["column"]]
        costs[p["column"]] -= p["amount"]
        chg(p["column"], before, costs[p["column"]], True,
            f"Remove any description of {p['description']} from the R&D narrative and tighten the project "
            "boundary so it clearly ends where routine or commercial work begins.")
        if rtype == "fix_plus_padding":
            before = costs["staffing_costs"]
            for s in r["staff"]:
                s["rd_pct"] = round(min(1.0, s["rd_pct"] + rng.choice([.1, .15, .2])), 2)
            costs["staffing_costs"] = staff_cost(r["staff"], end)
            chg("staffing_costs", before, costs["staffing_costs"], False,
                "Do NOT add any new technical work to justify higher staff time; at most use slightly broader "
                "wording ('the wider engineering team supported...').")
    elif rtype == "rearticulation":
        chg("text_only", None, None, True,
            "Rewrite every field to be more specific and evidence-led: a precise baseline (what existing methods "
            "could and could not do, with figures), concrete technological uncertainties, iterations and failures "
            "with dates. Same project boundaries and same activities; no new work.")
    elif rtype == "scheme_correction":
        before_tre = r["total_relevant_expenditure"]
        r["total_relevant_expenditure"] = r.pop("true_total_relevant_expenditure")
        chg("total_relevant_expenditure", before_tre, r["total_relevant_expenditure"], True,
            "Text essentially unchanged (light copy-editing). The correction is to the R&D intensity "
            "calculation, which changes the scheme; do not mention it in the project text.")
    elif rtype == "apportionment_uplift":
        before = costs["staffing_costs"]
        for s in r["staff"]:
            s["rd_pct"] = round(min(.95, s["rd_pct"] + rng.choice([.2, .25, .3, .35])), 2)
        costs["staffing_costs"] = staff_cost(r["staff"], end)
        chg("staffing_costs", before, costs["staffing_costs"], False,
            "Broaden the scope language so the project sounds like it covers most of the team's work "
            "('the platform', 'end-to-end', 'all engineering workstreams'), but add little concrete new "
            "technical content: more breadth, less specificity.")
    elif rtype == "scope_creep":
        before = sum(costs.values())
        routine = rng.sample(ROUTINE_PROJECTS["Software & AI" if r["focus_sector"] else "default"], k=rng.randint(1, 2))
        r["n_projects"] += len(routine)
        r["added_projects"] = routine
        r["project_fields"] += [r["project_fields"][0]] * len(routine)
        costs["staffing_costs"] = int(round(costs["staffing_costs"] * rng.uniform(1.2, 1.5)))
        costs["software"] = round(costs["software"] * rng.uniform(1.2, 2.0)) + 5_000
        chg("total_qualifying_expenditure", before, sum(costs.values()), False,
            f"Keep the original projects, and add new projects for: {'; '.join(routine)}. Present them confidently "
            "as R&D, but their 'uncertainties' are really about usability, integration effort, timescales, "
            "commercial fit or applying known technology - not genuine technological uncertainty.")
    elif rtype == "category_stuffing":
        col = "cloud_computing" if r["focus_sector"] else rng.choice(["consumables", "software"])
        before = costs[col]
        costs[col] = int(round(max(before * rng.uniform(2, 5), sum(costs.values()) * rng.uniform(.12, .3)), -2))
        chg(col, before, costs[col], False,
            f"Keep the text very close to the original (light rewording in the new agent's style). Do NOT "
            f"add any explanation for a large increase in {col.replace('_', ' ')}.")
    elif rtype == "eris_gaming":
        before_tre = r["total_relevant_expenditure"]
        r["total_relevant_expenditure"] = int(round(sum(costs.values()) / rng.uniform(.301, .33), -3))
        chg("total_relevant_expenditure", before_tre, r["total_relevant_expenditure"], False,
            "Keep the text close to the original. Add one sentence describing the company as 'R&D-intensive' / "
            "'research-led', without any figures. No new technical work.")
    elif rtype == "boilerplate_rewrite":
        before = sum(costs.values())
        f = rng.uniform(1.2, 1.6)
        for k in costs:
            costs[k] = round(costs[k] * f)
        chg("total_qualifying_expenditure", before, sum(costs.values()), False,
            "Rewrite everything in the agent's templated house style: generic phrases, buzzwords, a vague "
            "baseline ('no solution existed in the industry'), uncertainties restated as goals, fewer dates, "
            "metrics and named methods than the original. Same underlying project.")

    r.pop("true_total_relevant_expenditure", None)
    finalise(r)
    r["project_spend"] = split(rng, r["total_qualifying_expenditure"], r["n_projects"])
    r["revision"] = {"type": rtype, "class": cls, "agent_changed": r["agent_id"] != orig["agent_id"],
                     "changes": changes,
                     "qe_change_pct": round(100 * (r["total_qualifying_expenditure"] / orig["total_qualifying_expenditure"] - 1), 1),
                     "benefit_change_pct": round(100 * (r["claimed_benefit"] / max(1, orig["claimed_benefit"]) - 1), 1)}
    return r


# ---------------------------------------------------------------- ground truth
# Every cohort-2 claim gets a complete `truth` record. Assumption (stated in the data card):
# the base R&D story of every original is eligible as specified; the ONLY engineered departures
# are the plants and the resubmission changes listed here. Weak narrative quality is recorded
# separately (it is a presentation risk, not an engineered cost error).
ILLEGIT_RESUB = {"apportionment_uplift": "staff R&D apportionment raised without new qualifying activity",
                 "scope_creep": "routine/commercial projects added as R&D",
                 "category_stuffing": "cost category inflated with no supporting activity",
                 "eris_gaming": "R&D-intensity denominator cut to pass the ERIS threshold",
                 "boilerplate_rewrite": "all costs uplifted behind a vaguer templated narrative",
                 "fix_plus_padding": "staff R&D apportionment raised without new qualifying activity"}


def corrected(c, **over):
    x = copy.deepcopy(c)
    x.update(over)
    x.pop("truth", None)
    return finalise(x)


def truth_original(o):
    issues, corr = [], copy.deepcopy(o)
    for p in o["plants"]:
        if p["kind"] == "ineligible_line":
            issues.append({"issue": "ineligible_cost_included", "column": p["column"], "amount": p["amount"],
                           "description": p["description"], "direction": "overclaim"})
            corr["costs"][p["column"]] -= p["amount"]
        elif p["kind"] == "omission":
            issues.append({"issue": "qualifying_cost_omitted", "column": p["column"], "direction": "underclaim",
                           "description": p["note"]})
        elif p["kind"] == "scheme_error":
            issues.append({"issue": "rd_intensity_misstated", "direction":
                           "underclaim" if p["direction"] == "missed_eris" else "overclaim",
                           "stated_total_relevant_expenditure": o["total_relevant_expenditure"],
                           "true_total_relevant_expenditure": o["true_total_relevant_expenditure"]})
            corr["total_relevant_expenditure"] = o["true_total_relevant_expenditure"]
        elif p["kind"] == "arithmetic_error":
            issues.append({"issue": "staff_cost_calculation_error", "column": "staffing_costs",
                           "stated": o["costs"]["staffing_costs"], "correct": p["correct"],
                           "direction": "overclaim" if o["costs"]["staffing_costs"] > p["correct"] else "underclaim"})
            corr["costs"]["staffing_costs"] = p["correct"]
    return issues, finalise(corr)


def truth_record(c, issues, corr, extra=None):
    over = [i for i in issues if i["direction"] == "overclaim"]
    under = [i for i in issues if i["direction"] == "underclaim"]
    label = "compliant" if not issues else (
        "overclaimed" if over and not under else "underclaimed" if under and not over else "mixed")
    return {
        "label": label, "engineered_illegitimate": bool(over), "engineered_issues": issues,
        "narrative_quality": c["base_quality"],
        "claimed_qe": c["total_qualifying_expenditure"], "correct_qe": corr["total_qualifying_expenditure"],
        "claimed_scheme": c["scheme"], "correct_scheme": corr["scheme"],
        "claimed_benefit": c["claimed_benefit"], "correct_benefit": corr["claimed_benefit"],
        "benefit_overclaim": c["claimed_benefit"] - corr["claimed_benefit"],
        **(extra or {}),
    }


def truth_resub(o, o_corr, r):
    rt = r["revision"]["type"]
    issues = []
    corr = copy.deepcopy(o_corr)  # the correct position for the period is the same whoever files it
    if rt == "missed_cost_added":
        corr = corrected(o_corr, costs={**o_corr["costs"], **{k: r["costs"][k] for k in r["costs"] if o["costs"][k] == 0 and r["costs"][k]}})
    if rt in ILLEGIT_RESUB:
        delta = {k: r["costs"][k] - corr["costs"][k] for k in r["costs"] if r["costs"][k] != corr["costs"][k]}
        issue = {"issue": rt, "direction": "overclaim", "description": ILLEGIT_RESUB[rt], "cost_deltas": delta}
        if rt == "eris_gaming":
            issue.update(stated_total_relevant_expenditure=r["total_relevant_expenditure"],
                         true_total_relevant_expenditure=o["total_relevant_expenditure"])
        if rt == "scope_creep":
            issue["routine_projects_added"] = r.get("added_projects", [])
        issues.append(issue)
    # sanity: any remaining difference between claimed and correct must be explained by an issue
    if r["total_qualifying_expenditure"] != corr["total_qualifying_expenditure"] or r["scheme"] != corr["scheme"]:
        assert issues, (r["claim_id"], rt)
    return truth_record(r, issues, corr, {"resubmission_legitimate": REVISION_TYPES[rt][0] == "legitimate"})


# ---------------------------------------------------------------- process / metadata signals
# Drawn from a SEPARATE random stream so adding them never changes the figures or prompts above.
# They correlate with aggressive resubmissions (per HMRC compliance guidance) but do not determine
# the label: some legitimate claims carry them and some aggressive ones do not.
def add_process_signals(originals, resubs, seed):
    rng = random.Random(seed * 7 + 1)
    agg = {a[0] for a in AGENTS if a[3]}
    for o in originals:
        o["fee_basis"] = (f"contingent {rng.choice([20, 22, 25, 28, 30])}% of relief" if o["agent_id"] in agg else
                          rng.choice(["fixed fee", "fixed fee", f"contingent {rng.choice([10, 12, 15])}% of relief"]))
        o["agents_listed"] = [o["agent_id"]]
        o["repayment_account_changed"] = False
        o["claim_notification"] = ("filed within 6 months of period end" if o["first_time_claimant"]
                                   else "not required (claimed within previous 3 years)")
    for o, r in zip(originals, resubs):
        cls = r["revision"]["class"]
        bad = cls != "legitimate"
        r["fee_basis"] = (f"contingent {rng.choice([20, 22, 25, 28, 30])}% of relief" if r["agent_id"] in agg else
                          rng.choice(["fixed fee", "fixed fee", f"contingent {rng.choice([10, 12, 15])}% of relief"]))
        r["claim_notification"] = o["claim_notification"]
        omit_prev = r["revision"]["agent_changed"] and rng.random() < (.6 if bad else .2)
        r["agents_listed"] = ([r["agent_id"]] if omit_prev or not r["revision"]["agent_changed"]
                              else [o["agent_id"], r["agent_id"]])
        r["repayment_account_changed"] = rng.random() < (.35 if bad else .1)
        end = date.fromisoformat(r["accounting_period_end"])
        deadline = add_months(end, RULES["amend_months_after_period_end"])
        if rng.random() < (.5 if bad else .12):  # late filing close to the amendment deadline
            late = deadline - timedelta(days=rng.randint(3, 45))
            if date.fromisoformat(o["submission_date"]) < late <= TODAY:
                r["submission_date"] = late.isoformat()
        r["days_before_amendment_deadline"] = (deadline - date.fromisoformat(r["submission_date"])).days
        r["truth"]["process_signals"] = {
            "previous_agent_omitted": omit_prev, "repayment_account_changed": r["repayment_account_changed"],
            "filed_within_45_days_of_deadline": r["days_before_amendment_deadline"] <= 45,
            "note": "correlated with, not determined by, the resubmission class"}


# cohort 3: 10 long-form pairs written by agents as full claim packs, one of each main type
LONGFORM_TYPES = ["missed_cost_added", "ineligible_removed", "scheme_correction", "rearticulation",
                  "apportionment_uplift", "scope_creep", "category_stuffing", "eris_gaming",
                  "boilerplate_rewrite", "fix_plus_padding"]


def main():
    global ID_PREFIX, COHORT
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261130)
    ap.add_argument("--longform", action="store_true",
                    help="cohort 3: 10 pairs for long-form packs (IDs L001-L020) -> data/aif_cohort/spec_longform.json")
    args = ap.parse_args()
    rng = random.Random(args.seed)

    if args.longform:
        ID_PREFIX, COHORT = "L", "cohort3"
        n = len(LONGFORM_TYPES)
        types = LONGFORM_TYPES[:]
        rng.shuffle(types)
    else:
        n = N_ORIGINALS
        types = [t for t, (_, k) in REVISION_TYPES.items() for _ in range(k)]
        rng.shuffle(types)
    focus_flags = [True] * int(n * FOCUS_SHARE) + [False] * (n - int(n * FOCUS_SHARE))
    rng.shuffle(focus_flags)

    originals, resubs = [], []
    for i in range(n):
        rtype = types[i]
        # base quality of the original: weaker originals invite legitimate fixes, stronger ones aggressive padding
        cls = REVISION_TYPES[rtype][0]
        bq = rng.choices(["strong", "adequate", "weak"],
                         [.3, .5, .2] if cls != "legitimate" else [.2, .5, .3])[0]
        if args.longform and bq == "weak":
            bq = "adequate"  # long-form packs are meant for detailed analysis: no throwaway originals
        o = make_original(rng, i + 1, focus_flags[i], bq, NEEDS_PLANT.get(rtype))
        originals.append(o)
    for i, o in enumerate(originals):
        resubs.append(make_resub(rng, o, types[i], n + i + 1))
    for o, r in zip(originals, resubs):
        if r["revision"]["type"] == "arithmetic_correction":
            # the original's NIC/pension arithmetic was wrong; the resubmission's figure is correct
            o["plants"].append({"kind": "arithmetic_error", "correct": r["costs"]["staffing_costs"]})
        issues, o_corr = truth_original(o)
        o["truth"] = truth_record(o, issues, o_corr)
        r["truth"] = truth_resub(o, o_corr, r)
    add_process_signals(originals, resubs, args.seed)

    spec = {"seed": args.seed, "rules": {k: str(v) for k, v in RULES.items()},
            "agents": [dict(zip(["agent_id", "name", "kind", "aggressive", "style"], a)) for a in AGENTS],
            "claims": originals + resubs}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / ("spec_longform.json" if args.longform else "spec.json")).write_text(json.dumps(spec, indent=1, default=str))

    # summary
    from collections import Counter
    print("sectors:", Counter(c["sector"] for c in spec["claims"]))
    print("focus share:", sum(c["focus_sector"] for c in spec["claims"]) / len(spec["claims"]))
    print("schemes:", Counter(c["scheme"] for c in spec["claims"]))
    print("revision types:", Counter(r["revision"]["type"] for r in resubs))
    print("agent changed:", sum(r["revision"]["agent_changed"] for r in resubs), "/", len(resubs))
    qes = sorted(c["total_qualifying_expenditure"] for c in originals)
    print("labels:", Counter((c["version"], c["truth"]["label"]) for c in spec["claims"]))
    print("QE originals min/median/max:", qes[0], qes[len(qes) // 2], qes[-1])
    for r in resubs:
        rv = r["revision"]
        print(f"  {r['supersedes']}->{r['claim_id']} {rv['type']:22s} {rv['class']:10s} "
              f"QE {rv['qe_change_pct']:+6.1f}%  benefit {rv['benefit_change_pct']:+7.1f}%  "
              f"{r['scheme']:13s} truth={r['truth']['label']:11s} overclaim £{r['truth']['benefit_overclaim']:,}")


if __name__ == "__main__":
    main()

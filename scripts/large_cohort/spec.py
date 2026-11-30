"""Cohort 4 Phase 2: allocate every figure from the skeleton and the Opus-designed bibles.

Reads data/large_cohort/skeleton.json and companies/<slug>/bible.json; writes data/large_cohort/spec.json with,
for each company-year:
- the claim: QE, number of projects, cost categories, scheme, rate bands, credit, net benefit
- the top 20 projects with £ values (rank 1-10 get a detailed AIF row), the long tail as count + total
- planted issues and hard negatives mapped to projects, with value at risk -> correct QE and credit
- the writer model for that year's AIF (haiku or deepseek; balanced 5/5 per company, seeded)

Usage: python3 scripts/large_cohort/spec.py
"""
import json
import random
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "large_cohort"
ALPHA = 1.6  # weight -> value convexity (heavy tail)

# claim-level cost mix by sector (shares of QE); data & cloud only for expenditure from 1 April 2023
MIX = {
    "Retail banking & payments": dict(staff=.70, epw=.12, subcontract=.06, consumables=.00, software=.07, cloud=.05),
    "Pharmaceuticals & biotech": dict(staff=.45, epw=.04, subcontract=.22, consumables=.20, software=.03, cloud=.02, other=.04),
    "Automotive OEM supplier": dict(staff=.60, epw=.08, subcontract=.10, consumables=.15, software=.05, cloud=.02),
    "Aerospace & defence": dict(staff=.62, epw=.06, subcontract=.12, consumables=.14, software=.05, cloud=.01),
    "Telecommunications": dict(staff=.58, epw=.12, subcontract=.10, consumables=.08, software=.08, cloud=.04),
    "Semiconductor design": dict(staff=.66, epw=.05, subcontract=.08, consumables=.08, software=.10, cloud=.03),
    "Games & interactive media": dict(staff=.74, epw=.10, subcontract=.04, consumables=.00, software=.07, cloud=.05),
    "Battery & energy storage": dict(staff=.50, epw=.05, subcontract=.10, consumables=.30, software=.03, cloud=.02),
    "Insurance & insurtech": dict(staff=.68, epw=.12, subcontract=.05, consumables=.00, software=.08, cloud=.07),
    "Consumer goods & food": dict(staff=.55, epw=.05, subcontract=.10, consumables=.25, software=.03, cloud=.02),
}
CAT_LABEL = dict(staff="Staff costs", epw="Externally provided workers", subcontract="Contracted-out R&D",
                 consumables="Consumables", software="Software", cloud="Data licences and cloud computing",
                 other="Payments to clinical trial volunteers")

# value at risk for each planted issue, as a share of the project's value (or of claim staff costs)
AT_RISK = {
    "evergreen_project": (.6, .9), "post_resolution_production": (.4, .7), "contracted_out_double_claim": (1.0, 1.0),
    "overseas_costs_post_2024": (.15, .35), "cloud_production_costs": (.10, .25), "ai_rebadging": (.7, 1.0),
    "acquisition_double_count": None,  # fixed shares, see below
    "methodology_drift": None,  # claim-level staff uplift
}


def ct_rate(d):
    return 0.25 if d >= date(2023, 4, 1) else 0.19


def credit_for(qe, year):
    credit = net = 0.0
    for b in year["rate_bands"]:
        part = qe * b["share"]
        c = part * b["rate"]
        credit += c
        net += c * (1 - ct_rate(date.fromisoformat(b["from"])))
    return round(credit), round(net)


def main():
    skel = json.loads((OUT / "skeleton.json").read_text())
    rng = random.Random(skel["seed"] + 4)
    spec = {"seed": skel["seed"], "companies": []}
    problems = []
    for comp in skel["companies"]:
        bpath = OUT / "companies" / comp["slug"] / "bible.json"
        if not bpath.exists():
            problems.append(f"{comp['slug']}: no bible.json")
            continue
        bible = json.loads(bpath.read_text())
        writers = ["haiku"] * 5 + ["deepseek"] * 5
        rng.shuffle(writers)
        years_out = []
        for yi, y in enumerate(comp["years"]):
            fy = str(y["fy"])
            cands = bible["projects_by_year"].get(fy) or bible["projects_by_year"].get(int(fy), [])
            if len(cands) < 20:
                problems.append(f"{comp['slug']} {fy}: only {len(cands)} candidate projects")
            qe = y["target_qe"]
            top = sorted(cands, key=lambda p: -float(p["weight"]))[:20]
            raw = [float(p["weight"]) ** ALPHA * rng.uniform(.85, 1.15) for p in top]
            s10 = rng.uniform(.25, .55)
            # scale so the top 10 hit s10 of QE; ranks 11-20 follow the same curve
            scale = s10 * qe / sum(sorted(raw, reverse=True)[:10])
            vals = [r * scale for r in raw]
            order = sorted(range(len(top)), key=lambda i: -vals[i])
            projects = []
            for rank, i in enumerate(order, 1):
                p = top[i]
                projects.append({"rank": rank, "project_id": p["project_id"], "name": p["name"],
                                 "programme_id": p.get("programme_id"), "status": p.get("status"),
                                 "summary": p.get("summary"), "value": int(round(vals[i], -3)),
                                 "detailed_aif": rank <= 10, "plant": p.get("plant"),
                                 "hard_negative": p.get("hard_negative")})
            top_sum = sum(p["value"] for p in projects)
            tail_n = max(0, y["n_projects"] - len(projects))
            tail_value = qe - top_sum
            if tail_value <= 0:
                problems.append(f"{comp['slug']} {fy}: top 20 exceed QE")
            # cost categories (claim level)
            start = date.fromisoformat(y["period_start"])
            end = date.fromisoformat(y["period_end"])
            mix = dict(MIX[comp["sector"]])
            cloud_ok_share = max(0.0, min(1.0, ((end - max(start, date(2023, 4, 1))).days + 1) / ((end - start).days + 1)))
            moved = mix.get("cloud", 0) * (1 - cloud_ok_share)
            mix["cloud"] = mix.get("cloud", 0) * cloud_ok_share
            mix["staff"] += moved
            for k in mix:
                mix[k] *= rng.uniform(.9, 1.1)
            tot = sum(mix.values())
            cats = {k: int(round(qe * v / tot, -3)) for k, v in mix.items()}
            cats["staff"] += qe - sum(cats.values())
            # planted issues -> value at risk
            issues = []
            for p in projects:
                if not p["plant"]:
                    continue
                kind = p["plant"]
                if kind == "acquisition_double_count":
                    if comp["slug"] == "voltaine":
                        share, note = 0.25, ("Oct-Dec 2021 HELIX work claimed by Voltaine after the division was sold to "
                                             "Ostmark on 1 Oct 2021 (Ostmark bore those costs)")
                    else:
                        share, note = 0.20, ("Oct-Dec 2021 transitional-services recharges from Voltaine (cost + 5%) "
                                             "claimed by Ostmark as its own staff and consumables: R&D done by another "
                                             "company, and the same work Voltaine also claimed")
                elif kind == "methodology_drift":
                    uplift = rng.uniform(.08, .15)
                    amt = int(round(cats["staff"] * uplift / (1 + uplift), -3))
                    issues.append({"issue": kind, "project_id": p["project_id"], "level": "claim", "value_at_risk": amt,
                                   "note": f"staff costs lifted ~{uplift:.0%} by a new sampling basis not agreed with the CCM"})
                    p["value_at_risk"] = 0
                    continue
                else:
                    lo, hi = AT_RISK[kind]
                    share, note = rng.uniform(lo, hi), ""
                amt = int(round(p["value"] * share, -3))
                p["value_at_risk"] = amt
                issues.append({"issue": kind, "project_id": p["project_id"], "level": "project",
                               "share_of_project": round(share, 3), "value_at_risk": amt, "note": note})
            for kind in y["issues"]:
                if not any(i["issue"] == kind for i in issues):
                    problems.append(f"{comp['slug']} {fy}: skeleton issue {kind} not attached to a top-20 project")
            for kind in y["hard_negatives"]:
                if not any(p["hard_negative"] == kind for p in projects[:10]):
                    problems.append(f"{comp['slug']} {fy}: hard negative {kind} not in top 10")
            for i in issues:
                rk = next(p["rank"] for p in projects if p["project_id"] == i["project_id"])
                if rk > 10:
                    problems.append(f"{comp['slug']} {fy}: planted {i['issue']} on rank {rk} (not in detailed AIF)")
            at_risk = sum(i["value_at_risk"] for i in issues)
            credit, net = credit_for(qe, y)
            ccredit, cnet = credit_for(qe - at_risk, y)
            fin = (bible.get("financials") or {}).get(fy, {})
            years_out.append({
                **{k: y[k] for k in ("fy", "period_start", "period_end", "scheme", "rate_bands", "event")},
                "claim_id": f"{comp['slug'].upper()[:3]}-{fy}", "writer": writers[yi],
                "qe": qe, "n_projects": y["n_projects"], "cost_categories": cats,
                "top10_value": sum(p["value"] for p in projects[:10]),
                "top10_share": round(sum(p["value"] for p in projects[:10]) / qe, 3),
                "top20_projects": projects, "tail_projects": tail_n, "tail_value": tail_value,
                "credit": credit, "net_benefit": net,
                "financials": fin,
                "truth": {"label": "overclaimed" if issues else "compliant", "issues": issues,
                          "hard_negatives": [{"project_id": p["project_id"], "kind": p["hard_negative"]}
                                             for p in projects if p["hard_negative"]],
                          "value_at_risk": at_risk, "correct_qe": qe - at_risk,
                          "correct_credit": ccredit, "credit_overclaim": credit - ccredit},
            })
        spec["companies"].append({**{k: comp[k] for k in comp if k != "years"}, "years": years_out})
    (OUT / "spec.json").write_text(json.dumps(spec, indent=1))
    for c in spec["companies"]:
        ys = c["years"]
        print(f"{c['name']:36s} QE £m {min(y['qe'] for y in ys)/1e6:5.0f}-{max(y['qe'] for y in ys)/1e6:5.0f} "
              f"top10 {min(y['top10_share'] for y in ys):.2f}-{max(y['top10_share'] for y in ys):.2f} "
              f"overclaimed years {sum(y['truth']['label'] == 'overclaimed' for y in ys)} "
              f"writers {''.join(y['writer'][0] for y in ys)}")
    for p in problems:
        print("WARN", p)


if __name__ == "__main__":
    main()

"""Cohort 4 Phase 5: assemble the large-company dataset from spec.json, briefs and AIF outputs.

Outputs (data/large_cohort/):
  claims_by_year.csv     100 rows: company-year claim (QE, project count, categories, scheme, rate, credit, top-10 cover)
  aif_projects.csv       1,000 rows: the detailed AIF for the top 10 projects of each claim (+ value, rank, writer)
  project_overviews.csv  2,000 rows: top-20 overviews from the Opus briefs
  ground_truth.csv       organiser-only: per project row (issue, value at risk, hard negative) and per claim
  baseline_drift.csv     per continuing project: TF-IDF-free shingle similarity of knowledge_at_start vs previous year

Usage: python3 scripts/large_cohort/build_dataset.py
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data" / "large_cohort"
LONG = ["knowledge_at_start", "advance_sought", "uncertainties", "work_to_overcome_uncertainties"]


def shingles(t, k=3):
    w = re.findall(r"\w+", (t or "").lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def jac(a, b):
    a, b = shingles(a), shingles(b)
    return len(a & b) / max(1, len(a | b))


def write(name, rows):
    if not rows:
        return
    with open(BASE / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    spec = json.loads((BASE / "spec.json").read_text())
    claims, aif, overviews, truth, drift, missing = [], [], [], [], [], []
    for c in spec["companies"]:
        prev = {}
        for y in c["years"]:
            d = BASE / "companies" / c["slug"] / str(y["fy"])
            ident = {"company": c["name"], "slug": c["slug"], "company_number": c["company_number"], "utr": c["utr"],
                     "sector": c["sector"], "sic_code": c["sic"], "fy": y["fy"], "claim_id": y["claim_id"]}
            cats = {f"cost_{k}": v for k, v in y["cost_categories"].items()}
            claims.append({**ident, "period_start": y["period_start"], "period_end": y["period_end"],
                           "scheme": y["scheme"], "rate_bands": json.dumps(y["rate_bands"]),
                           "adviser": c["adviser_name"], "qe": y["qe"], "n_projects": y["n_projects"], **cats,
                           "credit": y["credit"], "net_benefit": y["net_benefit"],
                           "top10_value": y["top10_value"], "top10_share": y["top10_share"],
                           "turnover": y["financials"].get("turnover_gbp", ""), "headcount": y["financials"].get("headcount", ""),
                           "rd_headcount": y["financials"].get("rd_headcount", ""),
                           "aif_era": "aif" if y["period_end"] >= "2023-08-08" else "retro", "writer": y["writer"]})
            truth.append({"level": "claim", **ident, "label": y["truth"]["label"], "value_at_risk": y["truth"]["value_at_risk"],
                          "correct_qe": y["truth"]["correct_qe"], "credit_overclaim": y["truth"]["credit_overclaim"],
                          "project_id": "", "issue": "|".join(i["issue"] for i in y["truth"]["issues"]),
                          "hard_negative": "|".join(h["kind"] for h in y["truth"]["hard_negatives"]), "note": ""})
            proj = {p["project_id"]: p for p in y["top20_projects"]}
            bp, ap = d / "brief.json", d / "aif.json"
            if bp.exists():
                for o in json.loads(bp.read_text())["overviews"]:
                    overviews.append({**ident, "rank": o["rank"], "project_id": o["project_id"], "name": o["name"],
                                      "value": proj.get(o["project_id"], {}).get("value", o.get("value")),
                                      "programme_id": o.get("programme_id"), "overview": o["overview"]})
            else:
                missing.append(f"{c['slug']} {y['fy']}: no brief.json")
            if not ap.exists():
                missing.append(f"{c['slug']} {y['fy']}: no aif.json")
                continue
            rows = json.loads(ap.read_text())
            if isinstance(rows, dict):
                rows = rows.get("projects", [])
            for r in rows:
                p = proj.get(r["project_id"], {})
                aif.append({**ident, "rank": p.get("rank"), "project_id": r["project_id"], "project_name": r["project_name"],
                            "programme_id": p.get("programme_id"), "project_value": p.get("value"), "writer": y["writer"],
                            "field_science_technology": r["field_science_technology"],
                            **{k: r[k] for k in LONG}, **{f"words_{k}": len(r[k].split()) for k in LONG}})
                iss = next((i for i in y["truth"]["issues"] if i["project_id"] == r["project_id"]), None)
                truth.append({"level": "project", **ident, "label": "issue" if iss else ("hard_negative" if p.get("hard_negative") else "clean"),
                              "value_at_risk": iss["value_at_risk"] if iss else 0, "correct_qe": "", "credit_overclaim": "",
                              "project_id": r["project_id"], "issue": iss["issue"] if iss else "",
                              "hard_negative": p.get("hard_negative") or "", "note": iss.get("note", "") if iss else ""})
                if r["project_id"] in prev:
                    drift.append({**ident, "project_id": r["project_id"], "prev_fy": y["fy"] - 1,
                                  "baseline_jaccard_vs_prev": round(jac(prev[r["project_id"]]["knowledge_at_start"], r["knowledge_at_start"]), 3),
                                  "uncertainty_jaccard_vs_prev": round(jac(prev[r["project_id"]]["uncertainties"], r["uncertainties"]), 3),
                                  "planted_evergreen": bool(iss and iss["issue"] == "evergreen_project")})
            prev = {r["project_id"]: r for r in rows}
    write("claims_by_year.csv", claims)
    write("aif_projects.csv", aif)
    write("project_overviews.csv", overviews)
    write("ground_truth.csv", truth)
    write("baseline_drift.csv", drift)
    print(f"claims {len(claims)}, aif rows {len(aif)}, overviews {len(overviews)}, truth rows {len(truth)}, drift pairs {len(drift)}")
    if drift:
        ev = [r["baseline_jaccard_vs_prev"] for r in drift if r["planted_evergreen"]]
        ok = [r["baseline_jaccard_vs_prev"] for r in drift if not r["planted_evergreen"]]
        print(f"baseline jaccard vs previous year: evergreen mean {sum(ev)/max(1,len(ev)):.2f} (n={len(ev)}), "
              f"others mean {sum(ok)/max(1,len(ok)):.2f} (n={len(ok)})")
    for m in missing[:20]:
        print("MISSING", m)
    if len(missing) > 20:
        print(f"... {len(missing)} missing in total")


if __name__ == "__main__":
    main()

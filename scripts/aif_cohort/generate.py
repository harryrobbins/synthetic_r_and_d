"""Generate the AIF text for cohort 2 from data/aif_cohort/spec.json, then export the dataset.

Originals are written first (each invents its company name); resubmissions are then
written from their original's text plus the structured figure changes in the spec.
Every response is cached (data/aif_cohort/raw/), so reruns only pay for what is missing.

Usage:
    python3 scripts/aif_cohort/generate.py --limit 4 --model deepseek/deepseek-v4-flash   # test run
    python3 scripts/aif_cohort/generate.py                                                 # full run (AIF_MODEL, default deepseek/deepseek-v4-flash)
"""
import argparse
import csv
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import OUT, TEXT_COLUMNS, COST_COLUMNS, llm_json, check_projects, default_model, words  # noqa: E402

SYSTEM = """You write the per-project free-text fields of a UK R&D tax relief Additional Information Form (AIF)
for a fictional company. The output is used as realistic test data for HMRC risk-assessment tools.

Rules:
- Everything is fictional: invent company, product and project names; never use real companies, products or people.
  Generic technologies (Python, Kubernetes, PEM electrolysis, HPLC, transformers) are fine; fictionalise vendor names.
- UK English and conventions (£, "programme", "organisation", dates like 14 March 2024).
- Write as the claimant and its adviser would: confident and persuasive. NEVER state, hint or admit that anything is
  weak, overclaimed, routine, ineligible or questionable, and never comment on the claim. Weaknesses must show up only
  in what is written (vague baselines, commercial uncertainties, broad scope), for a reviewer to find.
- Never quote £ figures or percentages from the cost data in the text. Technical metrics are fine.
- AIF field lengths: project_name 3-12 words; field_science_technology 5-25 words; knowledge_at_start,
  advance_sought, uncertainties and work_to_overcome_uncertainties 80-220 words each.
- Dates must fall within or just before the accounting period.

Quality levels for the narrative (the spec tells you which to write):
- strong: specific dated baseline naming published methods and their measured limits; advance stated as a measurable
  capability gap; uncertainties a competent professional could not readily resolve, with the reason; hypotheses,
  iterations and failures with dates; a clear end point where R&D stopped and routine work began.
- adequate: sound but less specific; some metrics and dates; baseline partly generic; plausible uncertainties.
- weak: describes the product and its benefits; buzzwords (innovative, cutting-edge, seamless, bespoke, AI-powered);
  baseline is "no solution on the market"; uncertainties partly commercial (time, budget, user adoption) or about the
  company's own inexperience; few dates or metrics; R&D appears to run for the whole period.

Return ONLY a JSON object."""

ORIGINAL = """Write the AIF for this claim.

Company profile (figures for your context only; do not quote amounts):
{profile}

Narrative quality: {quality}
Agent writing the claim: {agent_name} ({agent_kind}). House style: {agent_style}

{plant_instructions}
Return JSON:
{{
  "company_name": "fictional UK company name ending Ltd/Limited",
  "product_or_platform": "the company's main product, one phrase",
  "projects": [  // exactly {n} projects, in order; project i accounts for the i-th spend figure
    {{"project_name": "...", "field_science_technology": "...", "knowledge_at_start": "...",
      "advance_sought": "...", "uncertainties": "...", "work_to_overcome_uncertainties": "..."}}
  ]
}}"""

RESUB = """This company is re-submitting (amending) its R&D claim for the same accounting period. You write the new AIF
project text. It must stay recognisably the same claim as the earlier one (same company, same core projects; project
names may be kept or lightly retitled), with the variation described below.

Company: {company_name}; product: {product}; sector: {sector} ({niche}); period {start} to {end}.
Agent preparing the amended claim: {agent_name} ({agent_kind}). House style: {agent_style}
{agent_note}

How the figures changed (context only; never quote amounts or mention that anything changed):
{changes}

Text instructions (follow exactly):
{instructions}

Earlier AIF projects (JSON):
{earlier}

Return JSON:
{{"projects": [  // exactly {n} projects, in order: the earlier projects first{added_note}
  {{"project_name": "...", "field_science_technology": "...", "knowledge_at_start": "...",
    "advance_sought": "...", "uncertainties": "...", "work_to_overcome_uncertainties": "..."}}
]}}"""

PLANT_TEXT = {
    "omission": "Planted detail: in one project's work_to_overcome_uncertainties, mention in passing (one clause) that "
                "{what} were used in the R&D work. Nothing for them is being claimed; do not draw attention to it.",
    "ineligible_line": "Planted detail: describe {what} confidently as part of the R&D work in one project, as if it "
                       "naturally belongs to the project.",
}
OMISSION_WHAT = {
    "externally_provided_workers": "contract developers/technicians supplied through an agency",
    "consumables": "materials and consumables used up in trials",
    "cloud_computing": "rented cloud GPU compute for experiments and training runs",
    "software": "specialist simulation/analysis software licences",
    "contracted_out_rd": "a UK university lab carrying out specified test work",
}


def agent(spec, aid):
    return next(a for a in spec["agents"] if a["agent_id"] == aid)


def profile(c):
    staff = {}
    for s in c["staff"]:
        staff.setdefault(s["role"], []).append(s["rd_pct"])
    return json.dumps({
        "sector": c["sector"], "niche": c["niche"], "typical topics": c["topics"], "SIC": c["sic_code"],
        "size": c["size"], "headcount": c["headcount"], "turnover": c["turnover"],
        "accounting_period": [c["accounting_period_start"], c["accounting_period_end"]],
        "rd_staff_by_role": {r: f"{len(v)} people, R&D time {min(v):.0%}-{max(v):.0%}" for r, v in staff.items()},
        "cost_categories_claimed": {k: v for k, v in c["costs"].items() if v},
        "projects": [{"field": f, "spend": s} for f, s in zip(c["project_fields"], c["project_spend"])],
    }, indent=1)


def gen_original(spec, c, model):
    a = agent(spec, c["agent_id"])
    plants = []
    for p in c["plants"]:
        if p["kind"] == "omission":
            plants.append(PLANT_TEXT["omission"].format(what=OMISSION_WHAT[p["column"]]))
        elif p["kind"] == "ineligible_line":
            plants.append(PLANT_TEXT["ineligible_line"].format(what=p["description"]))
    user = ORIGINAL.format(profile=profile(c), quality=c["base_quality"], agent_name=a["name"],
                           agent_kind=a["kind"], agent_style=a["style"],
                           plant_instructions="\n".join(plants) + ("\n" if plants else ""), n=c["n_projects"])
    return llm_json(c["claim_id"], SYSTEM, user, model=model, check=check_projects(c["n_projects"]),
                    meta={"template": "ORIGINAL", "claim_id": c["claim_id"], "plants": c["plants"],
                          "base_quality": c["base_quality"], "agent_id": c["agent_id"]})


def gen_resub(spec, r, orig_text, model):
    a = agent(spec, r["agent_id"])
    rv = r["revision"]
    changes = "\n".join(f"- {ch['field']}: {ch['before']} -> {ch['after']}" for ch in rv["changes"] if ch["field"] != "text_only") or "- none"
    instructions = "\n".join(f"- {ch['text_instruction']}" for ch in rv["changes"])
    full_rewrite = rv["type"] in ("rearticulation", "boilerplate_rewrite")
    if full_rewrite:
        instructions += "\n- This is a full rewrite of every field; reuse little of the earlier wording."
    elif rv["agent_changed"]:
        instructions += "\n- The new agent restyles the text: keep most of the earlier technical content, facts, names " \
                        "and dates, and reuse much of the earlier wording, but rephrase roughly a third to half of the " \
                        "sentences in the new house style. It must read as a revision of the same document."
    else:
        instructions += "\n- Same agent: keep the earlier wording almost entirely; change only what the instructions require."
    added = r.get("added_projects") or []
    user = RESUB.format(
        company_name=orig_text["company_name"], product=orig_text.get("product_or_platform", ""),
        sector=r["sector"], niche=r["niche"], start=r["accounting_period_start"], end=r["accounting_period_end"],
        agent_name=a["name"], agent_kind=a["kind"], agent_style=a["style"],
        agent_note="(Same agent as the earlier claim.)" if not rv["agent_changed"] else "(A different agent from the earlier claim.)",
        changes=changes, instructions=instructions,
        earlier=json.dumps(orig_text["projects"], indent=1, ensure_ascii=False),
        n=r["n_projects"], added_note=f", then {len(added)} new project(s) for: {'; '.join(added)}" if added else "",
    )
    return llm_json(r["claim_id"], SYSTEM, user, model=model, check=check_projects(r["n_projects"]),
                    meta={"template": "RESUB", "claim_id": r["claim_id"], "supersedes": r["supersedes"],
                          "revision": rv, "agent_id": r["agent_id"]})


def shingles(text, k=3):
    w = re.findall(r"\w+", text.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def text_of(projects):
    return " ".join(p[c] for p in projects for c in TEXT_COLUMNS)


def jaccard(a, b):
    a, b = shingles(a), shingles(b)
    return len(a & b) / max(1, len(a | b))


# ------------------------------------------------------------------ export
SUBMISSION_REF = lambda cid: f"SYN-AIF-{cid}"  # noqa: E731


def rows_for(c, text, agents, cohort):
    out = []
    for i, p in enumerate(text["projects"], start=1):
        out.append({
            "claim_id": c["claim_id"], "cohort": cohort,
            "submission_reference": SUBMISSION_REF(c["claim_id"]),
            "supersedes_submission_reference": SUBMISSION_REF(c["supersedes"]) if c.get("supersedes") else "",
            "version_number": c.get("version", 1),
            "submission_date": c.get("submission_date", ""),
            "utr": c["utr"], "company_number": c["company_number"], "company_name": text["company_name"],
            "accounting_period_start": c["accounting_period_start"], "accounting_period_end": c["accounting_period_end"],
            "agent_id": c.get("agent_id", ""), "agent_name": agents.get(c.get("agent_id"), c.get("agent_firm", "")),
            "sector": c.get("sector", ""), "sic_code": c.get("sic_code", ""),
            "size": c.get("size", ""), "headcount": c.get("headcount", ""), "turnover": c.get("turnover", ""),
            "trading_profit_loss": c.get("trading_profit_loss", ""),
            "total_relevant_expenditure": c.get("total_relevant_expenditure", ""),
            "rd_intensity": c.get("rd_intensity", ""),
            "scheme": c["scheme"], "claimed_benefit": c["claimed_benefit"],
            "number_of_projects": len(text["projects"]),
            "total_qualifying_expenditure": c["total_qualifying_expenditure"],
            **{k: c["costs"].get(k, 0) for k in COST_COLUMNS},
            "project_number_within_submission": i,
            "project_qualifying_expenditure": (c.get("project_spend") or [])[i - 1] if i <= len(c.get("project_spend") or []) and len(c.get("project_spend") or []) == len(text["projects"]) else "",
            **{k: p[k] for k in TEXT_COLUMNS},
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="only the first N originals and their resubmissions")
    ap.add_argument("--model", default=None)
    ap.add_argument("--workers", type=int, default=50, help="parallel LLM calls per phase")
    args = ap.parse_args()
    model = args.model or default_model()

    spec = json.loads((OUT / "spec.json").read_text())
    claims = spec["claims"]
    originals = [c for c in claims if c["version"] == 1]
    if args.limit:
        originals = originals[:args.limit]
    keep = {c["claim_id"] for c in originals}
    resubs = [c for c in claims if c["version"] == 2 and c["supersedes"] in keep]

    failed = []

    def safe(fn, item):
        try:
            return fn(item)
        except Exception as e:  # one bad claim must not sink the batch; it is retried on the next run
            failed.append(f"{item['claim_id']}: {e}")
            return None

    with ThreadPoolExecutor(args.workers) as ex:
        otext = dict(zip([c["claim_id"] for c in originals],
                         ex.map(lambda c: safe(lambda x: gen_original(spec, x, model), c), originals)))
        ok_resubs = [r for r in resubs if otext.get(r["supersedes"])]
        rtext = dict(zip([r["claim_id"] for r in ok_resubs],
                         ex.map(lambda r: safe(lambda x: gen_resub(spec, x, otext[x["supersedes"]], model), r), ok_resubs)))
    if failed:
        print("FAILED (rerun to retry):", *failed, sep="\n  ")
        sys.exit(1)
    for r in resubs:
        rtext[r["claim_id"]]["company_name"] = otext[r["supersedes"]]["company_name"]

    agents = {a["agent_id"]: a["name"] for a in spec["agents"]}
    rows, records, truth = [], [], []
    existing = json.loads((OUT / "existing.json").read_text()) if (OUT / "existing.json").exists() else []
    for e in existing:
        e = {**e, "agent_id": "", "version": 1}
        rows += rows_for(e, e, {}, "cohort1")
        records.append(e)
        et = e["truth"]
        truth.append({"claim_id": e["claim_id"], "cohort": "cohort1", "version": 1, "supersedes": "",
                      "label": "compliant" if et["correct_benefit"] == e["claimed_benefit"] else "overclaimed",
                      "engineered_illegitimate": et["correct_benefit"] != e["claimed_benefit"],
                      "engineered_issues": json.dumps(et["issues"]), "cohort1_grade": et["grade"],
                      "cohort1_valid": et["valid"],
                      "claimed_qe": e["total_qualifying_expenditure"], "correct_qe": et["correct_qe"],
                      "claimed_scheme": e["scheme"], "correct_scheme": et["correct_scheme"],
                      "claimed_benefit": e["claimed_benefit"], "correct_benefit": et["correct_benefit"],
                      "benefit_overclaim": e["claimed_benefit"] - et["correct_benefit"],
                      "variant_of": e["claim_id"], "variant": 1})
    # cohort 3: long-form packs written by agents (scripts/aif_cohort/extract_longform.py)
    longform = json.loads((OUT / "longform.json").read_text()) if (OUT / "longform.json").exists() and not args.limit else []
    lf_text = {c["claim_id"]: c for c in longform}
    items = [(c, otext.get(c["claim_id"]) or rtext[c["claim_id"]], "cohort2", otext) for c in originals + resubs]
    items += [(c, c, "cohort3", lf_text) for c in longform]
    for c, t, cohort, texts in items:
        rows += rows_for(c, t, agents, cohort)
        extra = {"product_or_platform": (otext.get(c["claim_id"]) or otext[c["supersedes"]]).get("product_or_platform")} \
            if cohort == "cohort2" else {}
        records.append({**c, "company_name": t["company_name"], **extra, "projects": t["projects"]})
        rv = c.get("revision") or {}
        tr = c["truth"]
        sim = ""
        if c["version"] == 2 and c["supersedes"] in texts:
            sim = round(jaccard(text_of(texts[c["supersedes"]]["projects"]), text_of(t["projects"])), 3)
        truth.append({
            "claim_id": c["claim_id"], "cohort": cohort, "version": c["version"], "supersedes": c.get("supersedes") or "",
            "label": tr["label"], "engineered_illegitimate": tr["engineered_illegitimate"],
            "engineered_issues": json.dumps(tr["engineered_issues"]),
            "issue_types": "|".join(i["issue"] for i in tr["engineered_issues"]),
            "narrative_quality": tr["narrative_quality"],
            "claimed_qe": tr["claimed_qe"], "correct_qe": tr["correct_qe"],
            "claimed_scheme": tr["claimed_scheme"], "correct_scheme": tr["correct_scheme"],
            "claimed_benefit": tr["claimed_benefit"], "correct_benefit": tr["correct_benefit"],
            "benefit_overclaim": tr["benefit_overclaim"],
            "focus_sector": c["focus_sector"], "first_time_claimant": c.get("first_time_claimant", ""),
            "plants": json.dumps(c["plants"]),
            "revision_type": rv.get("type", ""), "revision_class": rv.get("class", ""),
            "resubmission_legitimate": tr.get("resubmission_legitimate", ""),
            "agent_changed": rv.get("agent_changed", ""),
            "agent_aggressive": next(a["aggressive"] for a in spec["agents"] if a["agent_id"] == c["agent_id"]),
            "qe_change_pct": rv.get("qe_change_pct", ""), "benefit_change_pct": rv.get("benefit_change_pct", ""),
            "changes": json.dumps(rv.get("changes", [])),
            "unjustified_change": any(not ch["justified_by_text"] for ch in rv.get("changes", [])) if rv else "",
            "text_shingle_jaccard_vs_original": sim,
            "source_pack": c.get("source_pack", ""),
            "variant_of": c.get("variant_of", c["claim_id"]), "variant": c.get("variant", 1),
        })

    suffix = f"_sample{args.limit}" if args.limit else ""
    with open(OUT / f"claims{suffix}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    # claims.jsonl is what a tool under test may see: strip every ground-truth / generation-control key.
    # The full records (with truth) go to claims_full.jsonl, organiser-only.
    hidden = {"truth", "plants", "revision", "base_quality", "true_total_relevant_expenditure",
              "added_projects", "cost_lines"}
    with open(OUT / f"claims{suffix}.jsonl", "w", encoding="utf-8") as f, \
            open(OUT / f"claims_full{suffix}.jsonl", "w", encoding="utf-8") as g:
        for r in records:
            f.write(json.dumps({k: v for k, v in r.items() if k not in hidden}, ensure_ascii=False, default=str) + "\n")
            g.write(json.dumps(r, ensure_ascii=False, default=str) + "\n")
    with open(OUT / f"ground_truth{suffix}.csv", "w", newline="", encoding="utf-8") as f:
        fields = list(truth[-1]) + [k for k in ("cohort1_grade", "cohort1_valid") if k not in truth[-1]]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(truth)

    n_claims = len({r["claim_id"] for r in rows})
    print(f"model={model} claims={n_claims} project rows={len(rows)}")
    for t in truth:
        if t["version"] == 2:
            print(f"  {t['supersedes']}->{t['claim_id']} {t['revision_type']:22s} {t['revision_class']:10s} "
                  f"jaccard={t['text_shingle_jaccard_vs_original']}")
    lens = [words(r[c]) for r in rows if r["cohort"] == "cohort2" for c in TEXT_COLUMNS[2:]]
    if lens:
        print(f"  long-field words: min {min(lens)} median {sorted(lens)[len(lens)//2]} max {max(lens)}")


if __name__ == "__main__":
    main()

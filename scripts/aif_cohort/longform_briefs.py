"""Render one writing brief per cohort-3 pair (original + resubmission) for the long-form pack writers.

Reads data/aif_cohort/spec_longform.json and writes plans/longform/<orig>-<resub>.md, each with:
- company facts, identifiers, period, agents (house styles)
- AS-CLAIMED cost schedules for both versions with exact staff rows (names left for the writer) and
  category totals that sum exactly to the spec's qualifying expenditure
- scheme, intensity and relief computation
- the planted issues and the resubmission's text instructions (writer-only; never to appear in the pack)

Staff rows: the spec holds per-person salary and R&D %. Where a resubmission scales staff costs without
a per-person change (scope_creep, boilerplate_rewrite), the difference is made up by ADDITIONAL people
claimed (commercial/support roles), which is how such inflation shows up in a real pack.
"""
import json
import random
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import OUT, ROOT  # noqa: E402
from spec import nic  # noqa: E402

EXTRA_ROLES = {
    "scope_creep": [("Product Manager", 62_000), ("UX Designer", 52_000), ("Customer Success Lead", 48_000),
                    ("Implementation Consultant", 50_000), ("Sales Engineer", 58_000)],
    "boilerplate_rewrite": [("Operations Manager", 55_000), ("Finance Manager", 60_000), ("Product Owner", 58_000),
                            ("Support Engineer", 42_000), ("Marketing Technologist", 46_000)],
}
EXTRA_ROLES_OTHER = [("Production Engineer", 44_000), ("Quality Inspector", 34_000), ("Sales Engineer", 52_000),
                     ("Key Account Manager", 47_000), ("Manufacturing Supervisor", 40_000)]
LABEL = {"staffing_costs": "Staff costs", "externally_provided_workers": "Externally provided workers",
         "contracted_out_rd": "Contracted-out R&D (subcontractors)", "consumables": "Consumables",
         "software": "Software", "cloud_computing": "Data licences and cloud computing", "other_costs": "Other"}


def gbp(x):
    return f"£{x:,.0f}"


def staff_rows(c, rtype, rng):
    end = date.fromisoformat(c["accounting_period_end"])
    rows = []
    for k, s in enumerate(c["staff"], 1):
        n, p = nic(s["salary"], end), round(s["salary"] * .05)
        total = s["salary"] + n + p
        rows.append(dict(ref=f"S{k:02d}", role=s["role"], salary=s["salary"], nic=n, pension=p, total=total,
                         pct=s["rd_pct"], claimed=round(total * s["rd_pct"]), added=False))
    diff = c["costs"]["staffing_costs"] - sum(r["claimed"] for r in rows)
    pool = EXTRA_ROLES.get(rtype, EXTRA_ROLES["boilerplate_rewrite"]) if c["focus_sector"] else EXTRA_ROLES_OTHER
    k = len(rows)
    while diff > 0:
        role, sal = pool[(k - len(c["staff"])) % len(pool)]
        k += 1
        n, p = nic(sal, end), round(sal * .05)
        total = sal + n + p
        pct = rng.choice([.5, .6, .7, .8])
        claimed = min(diff, round(total * pct))
        rows.append(dict(ref=f"S{k:02d}", role=role, salary=sal, nic=n, pension=p, total=total,
                         pct=claimed / total, claimed=claimed, added=True))
        diff -= claimed
    if diff < 0:  # small downward correction: take it off the largest row
        big = max(rows, key=lambda r: r["claimed"])
        big["claimed"] += diff
        big["pct"] = big["claimed"] / big["total"]
    assert sum(r["claimed"] for r in rows) == c["costs"]["staffing_costs"]
    return rows


def schedule(c, rtype, rng, title):
    rows = staff_rows(c, rtype, rng)
    out = [f"### {title}: {c['claim_id']}", "",
           "| Ref | Name (writer invents) | Role | Salary | Er NIC | Er pension | Total | R&D % | Claimed |",
           "|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        pct = f"{100 * r['pct']:.0f}%" if abs(r["pct"] * 100 - round(r["pct"] * 100)) < 1e-9 else f"{100 * r['pct']:.1f}%"
        out.append(f"| {r['ref']} | | {r['role']}{' *(added in this version)*' if r['added'] else ''} | {gbp(r['salary'])} | "
                   f"{gbp(r['nic'])} | {gbp(r['pension'])} | {gbp(r['total'])} | {pct} | {gbp(r['claimed'])} |")
    out += [f"| **Total staff** | | | | | | | | **{gbp(c['costs']['staffing_costs'])}** |", "",
            "| Category | Claimed |", "|---|---:|"]
    for k, v in c["costs"].items():
        out.append(f"| {LABEL[k]} | {gbp(v)} |")
    out += [f"| **Total qualifying expenditure** | **{gbp(c['total_qualifying_expenditure'])}** |", ""]
    b = c["benefit"]
    out += [f"- Scheme claimed: **{c['scheme']}**",
            f"- R&D intensity as stated: {100 * c['rd_intensity']:.1f}% "
            f"(QE {gbp(c['total_qualifying_expenditure'])} / total relevant expenditure {gbp(c['total_relevant_expenditure'])})",
            f"- Turnover {gbp(c['turnover'])}; trading {'loss' if c['trading_profit_loss'] < 0 else 'profit'} "
            f"before R&D {gbp(abs(c['trading_profit_loss']))}",
            "- Relief computation: " + "; ".join(f"{k.replace('_', ' ')} {gbp(v)}" for k, v in b.items()),
            f"- Claimed benefit: **{gbp(c['claimed_benefit'])}**", ""]
    return "\n".join(out)


def main():
    spec = json.loads((OUT / "spec_longform.json").read_text())
    agents = {a["agent_id"]: a for a in spec["agents"]}
    claims = {c["claim_id"]: c for c in spec["claims"]}
    outdir = ROOT / "plans" / "longform"
    outdir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(spec["seed"] + 99)
    for r in [c for c in spec["claims"] if c["version"] == 2]:
        o = claims[r["supersedes"]]
        rv = r["revision"]
        ao, ar = agents[o["agent_id"]], agents[r["agent_id"]]
        plants = []
        for p in o["plants"]:
            if p["kind"] == "ineligible_line":
                plants.append(f"- ORIGINAL includes **{p['description']}** ({gbp(p['amount'])}) inside "
                              f"'{LABEL[p['column']]}'. Describe it confidently as part of the R&D in the narrative, "
                              "the cost methodology and the invoice/staff appendix, as a normal part of the project.")
            elif p["kind"] == "omission":
                plants.append(f"- ORIGINAL claims £0 for '{LABEL[p['column']]}' but the narrative should mention, in "
                              "passing and more than once, that such resources were used in the R&D work "
                              "(e.g. contractors, trial materials, cloud GPU time, specialist licences). Do not "
                              "comment on the absence of a claim.")
            elif p["kind"] == "scheme_error":
                plants.append(f"- ORIGINAL mis-states the R&D-intensity denominator ({p['direction']}): it uses "
                              f"{gbp(o['total_relevant_expenditure'])}; the true figure is "
                              f"{gbp(o['true_total_relevant_expenditure'])}. Show the stated figure in the ORIGINAL's "
                              "intensity computation with a plausible (wrong) basis, e.g. including payments to a "
                              "connected company or omitting a group cost.")
            elif p["kind"] == "near_eris":
                plants.append("- ORIGINAL is a loss-making SME just below the 30% ERIS threshold, so it claims the "
                              "merged scheme. Show the intensity computation honestly.")
        changes = "\n".join(f"- `{ch['field']}`: {ch['before']} → {ch['after']} "
                            f"({'justified by the new text' if ch['justified_by_text'] else 'NOT justified by any new technical work'}). "
                            f"Writer instruction: {ch['text_instruction']}" for ch in rv["changes"])
        added = r.get("added_projects") or []
        md = f"""# Long-form pair brief: {o['claim_id']} (original) → {r['claim_id']} (resubmission)

**Organiser-only.** Generated by `scripts/aif_cohort/longform_briefs.py` from `data/aif_cohort/spec_longform.json`.
Ground truth: `{r['revision']['class']}` resubmission of type `{rv['type']}`; original label `{o['truth']['label']}`,
resubmission label `{r['truth']['label']}` (benefit overclaim {gbp(r['truth']['benefit_overclaim'])}).

## Company (both versions)

- Sector: {o['sector']} — niche: {o['niche']} (typical topics: {o['topics']}); SIC {o['sic_code']}
- Size: {o['size']}, headcount {o['headcount']}; first-time claimant: {o['first_time_claimant']}
- Company number {o['company_number']}; UTR {o['utr']}; invent a `ZZ` postcode address, VAT `GB 999 …`, PAYE `999/ZZ…`
- Accounting period: {o['accounting_period_start']} to {o['accounting_period_end']}
- Projects in the original: {o['n_projects']} (fields: {', '.join(o['project_fields'])}); spend split {', '.join(gbp(x) for x in o['project_spend'])}
- Claim notification: {o.get('claim_notification', '')}
- Original narrative quality: **{o['base_quality']}** (see the skill's strong/adequate definitions)

## Agents

- ORIGINAL filed {o['submission_date']} by **{ao['name']}** ({ao['kind']}); fee: {o.get('fee_basis', '')}.
  House style: {ao['style']}
- RESUBMISSION filed {r['submission_date']} by **{ar['name']}** ({ar['kind']}); fee: {r.get('fee_basis', '')}.
  House style: {ar['style']}
  Agents listed on the resubmission's AIF: {', '.join(agents[a]['name'] for a in r.get('agents_listed', []))}.
  Repayment bank account changed vs original: {r.get('repayment_account_changed')}.
  {'Same agent as the original.' if not rv['agent_changed'] else 'A different agent: noticeably different voice and structure.'}

## Cost schedules (reproduce EXACTLY; invent names for the staff refs, the same person keeps the same name in both versions)

{schedule(o, None, rng, 'ORIGINAL')}
{schedule(r, rv['type'], rng, 'RESUBMISSION')}

## Planted in the ORIGINAL (writer-only; never state or hint these in the pack)

{chr(10).join(plants) or '- Nothing beyond the narrative quality above.'}

## What the RESUBMISSION changes (writer-only)

{changes}
{('- Added projects in the resubmission (routine work dressed as R&D): ' + '; '.join(added)) if added else ''}

The resubmission must read as an amended version of the same claim: same company, people, period and core
projects, with text changes exactly matching the figure changes above. Where a change is "NOT justified", the
text must NOT add technical work that would justify it; it should instead broaden, generalise or simply restate.
The resubmission's cover sheet states it supersedes the earlier claim (filed {o['submission_date']}) and gives a
short, plausible, adviser-written reason (e.g. "following a detailed review of the R&D activities and costs");
for a legitimate correction the reason may be specific; for an aggressive one it should sound reasonable but vague.
"""
        (outdir / f"{o['claim_id']}-{r['claim_id']}.md").write_text(md)
        print("wrote", (outdir / f"{o['claim_id']}-{r['claim_id']}.md").relative_to(ROOT))


if __name__ == "__main__":
    main()

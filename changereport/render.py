"""Markdown rendering of one change report and of the index."""
from figures import FIELD_LABEL
from linkrank import gbp, sgbp, pct

TYPE_LABEL = {"cost_up_none": "Cost increase, no supporting text", "cost_up_weak": "Cost increase, only general wording",
              "cost_up_supported": "Cost increase with new text", "cost_down": "Cost reduction", "staff_recalc": "Staff cost recalculated",
              "threshold": "Intensity / scheme change", "project_added": "New project", "project_dropped": "Project dropped",
              "contradiction": "Versions contradict", "possible_contradiction": "Figure in text changed",
              "guideline_wording": "Guideline wording without new facts", "uncertainty_reframed": "Uncertainty reframed",
              "removal": "Convenient removal", "specificity_reduced": "Detail made vaguer", "text_without_cost": "Text change, no cost effect",
              "process": "Filing circumstances"}
LABEL_WORD = {"strengthened": "Strengthened", "weakened": "Weakened", "added": "Added", "removed": "Removed",
              "contradicted": "Contradicted", "changed": "Edited", "reworded": "Reworded (figures differ)"}


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def quote_table(evidence, max_rows=2):
    rows = [e for e in evidence if e.get("old_quote") or e.get("new_quote")][:max_rows]
    if not rows:
        return ""
    out = ["| Where | Original | Amended |", "|---|---|---|"]
    for e in rows:
        where = f"{esc(e.get('project') or '')} — {e.get('field_label') or FIELD_LABEL.get(e.get('field'), '')}"
        o = f"“{esc(e['old_quote'])}”" if e.get("old_quote") else "*(not present)*"
        n = f"“{esc(e['new_quote'])}”" if e.get("new_quote") else "*(removed)*"
        out.append(f"| {where} | {o} | {n} |")
    return "\n".join(out)


def report_md(rep):
    h = rep["header"]
    L = [f"# Amended R&D claim: {h['company']}", "",
         "| | Original | Amended |", "|---|---|---|",
         f"| Claim | {h['original_id']} (version {h['version_before']}, filed {h['filed_before']}) | {h['amended_id']} (version {h['version_after']}, filed {h['filed_after']}) |",
         f"| Accounting period | {h['period']} | same |",
         f"| Agent | {esc(h['agent_before'])} | {esc(h['agent_after'])} |",
         f"| Scheme | {h['scheme_before']} | {h['scheme_after']} |",
         f"| Qualifying expenditure | {gbp(h['qe_before'])} | {gbp(h['qe_after'])} |",
         f"| R&D intensity | {pct(h['intensity_before'])} | {pct(h['intensity_after'])} |",
         f"| **Benefit claimed** | **{gbp(h['benefit_before'])}** | **{gbp(h['benefit_after'])}** ({sgbp(h['benefit_change'])}) |",
         ""]
    if h.get("filing_notes"):
        L += [f"Filing circumstances: {h['filing_notes']}.", ""]
    L += ["## Items to decide", ""]
    if not rep["items_to_decide"]:
        L += ["No changes need a decision.", ""]
    for i, it in enumerate(rep["items_to_decide"], 1):
        imp = f"benefit effect {sgbp(it['impact'])}" if it.get("impact") else "no direct £ effect"
        L += [f"### {i}. {TYPE_LABEL.get(it['type'], it['type'])} — {imp}", "", f"**Question:** {it['question']}", ""]
        qt = quote_table(it.get("evidence") or [])
        if qt:
            L += [qt, ""]
    b = rep["cost_bridge"]
    L += ["## Cost bridge", "", "| | Original | Amended | Change | Benefit effect |", "|---|---:|---:|---:|---:|",
          ]
    for r in b["rows"]:
        if r["before"] or r["after"]:
            ch = sgbp(r["delta"]) if r["delta"] else "—"
            be = sgbp(r["benefit_impact"]) if r["delta"] else ""
            L.append(f"| {r['label']} | {r['before']:,} | {r['after']:,} | {ch} | {be} |")
    dq = (b["qe_after"] or 0) - (b["qe_before"] or 0)
    L.append(f"| **Total qualifying expenditure** | **{b['qe_before']:,}** | **{b['qe_after']:,}** | **{sgbp(dq) if dq else '—'}** | |")
    for t in rep["figures"]["thresholds"]:
        if t["kind"] == "denominator_changed":
            L.append(f"| Total relevant expenditure (intensity denominator) | {t['before']:,} | {t['after']:,} | {sgbp(t['after'] - t['before'])} | |")
    L.append(f"| **Benefit claimed** | **{gbp(b['benefit_before'])}** | **{gbp(b['benefit_after'])}** | **{sgbp((b['benefit_after'] or 0) - (b['benefit_before'] or 0))}** | |")
    L += ["", f"Benefit effect of a cost line is its change × the amended claim's benefit rate ({100 * b['benefit_rate']:.1f}p per £1 of qualifying expenditure).", ""]
    th = [t for t in rep["figures"]["thresholds"] if t["kind"] in ("threshold_crossed_up", "threshold_crossed_down", "lands_just_above_threshold", "scheme_changed")]
    for t in th:
        if t["kind"] == "scheme_changed":
            L.append(f"- Scheme changed: {t['before']} → {t['after']}.")
        else:
            L.append(f"- R&D intensity {pct(t['before'])} → {pct(t['after'])}: "
                     + {"threshold_crossed_up": "now above", "threshold_crossed_down": "now below",
                        "lands_just_above_threshold": "within 3 points above"}[t["kind"]] + f" the {t['name']}.")
    if th:
        L.append("")
    # full diff
    L += ["<details><summary>Full list of changes</summary>", ""]
    L += ["### Other flagged items", ""]
    rest = rep["other_flags"]
    if rest:
        for it in rest:
            L.append(f"- **{TYPE_LABEL.get(it['type'], it['type'])}** ({sgbp(it['impact']) if it.get('impact') else 'no £ effect'}): {esc(it['question'])}")
    else:
        L.append("- None.")
    L += ["", "### Every changed figure", "", "| Field | Original | Amended |", "|---|---|---|"]
    for f in rep["figures"]["fields"]:
        L.append(f"| {f['field']} | {esc(str(f['before']))} | {esc(str(f['after']))} |")
    for s in rep["figures"]["staff"]:
        L.append(f"| staff: {esc(s['role'])} | {esc(str(s['before']))} | {esc(str(s['after']))} |")
    L += ["", "### Projects", "", "| Status | Original | Amended | Similarity | Spend before | Spend after |", "|---|---|---|---:|---:|---:|"]
    for r in rep["projects"]:
        L.append(f"| {r['status']} | {esc(r['old_name'])} | {esc(r['new_name'])} | {r['similarity']:.2f} | "
                 f"{gbp(r['spend_before']) if r['spend_before'] is not None else ''} | {gbp(r['spend_after']) if r['spend_after'] is not None else ''} |")
    hc = rep["hidden_counts"]
    L += ["", "### Statement-by-statement changes", "",
          f"{hc['unchanged']} sentences are word-for-word the same and {hc['reworded']} were reworded without a change of meaning; "
          f"they are not listed.", ""]
    for blk in rep["statement_diff"]:
        if not blk["items"]:
            continue
        L += [f"**{esc(blk['project'])} — {FIELD_LABEL.get(blk['field'], blk['field'])}**", "",
              "| Change | Original | Amended | Note |", "|---|---|---|---|"]
        for it in blk["items"]:
            o = f"“{esc(it['old_quote'])}”" if it.get("old_quote") else ""
            n = f"“{esc(it['new_quote'])}”" if it.get("new_quote") else ""
            note = esc(it.get("note", ""))
            if it.get("numbers_changed"):
                note += f" (figures: {', '.join(it['numbers_changed']['before'])} → {', '.join(it['numbers_changed']['after'])})"
            L.append(f"| {LABEL_WORD.get(it['label'], it['label'])} | {o} | {n} | {note} |")
        L.append("")
    L += ["</details>", ""]
    return "\n".join(L)


def index_md(rows, note=""):
    L = ["# Amended claims: change reports", "",
         "Sorted by triage score (higher = more for a specialist to look at). The score ranks changes by money and by "
         "the kind of change; it is not a judgement on whether any change is justified.", ""]
    if note:
        L += [note, ""]
    L += ["| # | Amended claim | Original | Company | Benefit before → after | Change | Triage | Top item |",
          "|---:|---|---|---|---|---:|---:|---|"]
    for i, r in enumerate(rows, 1):
        L.append(f"| {i} | [{r['amended_id']}](reports/{r['amended_id']}.md) | {r['original_id']} | {esc(r['company'])} | "
                 f"{gbp(r['benefit_before'])} → {gbp(r['benefit_after'])} | {sgbp(r['benefit_change'])} | {r['triage']:.1f} | {esc(r['top'])} |")
    return "\n".join(L) + "\n"

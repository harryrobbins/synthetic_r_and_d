"""Layer 4: tie figure changes to narrative changes, detect patterns, rank, and phrase questions.

The output never says whether a change is justified. Each item states what moved, what the text now says
(verbatim), and the question a specialist would ask.
"""
import math
import re

from figures import COST_LABEL, FIELD_LABEL

HIDDEN = {"reworded", "unchanged"}
WEAK_TAGS = {"eligibility_vocabulary", "specificity_reduced", "routine_work", "scope_broadened"}
UP_LABELS = {"added", "strengthened", "changed", "contradicted"}
DOWN_LABELS = {"removed", "weakened", "changed", "contradicted", "strengthened"}
REMOVAL_RE = re.compile(r"\b(client|customer|funded|funding|grant|sold|sale|sales|revenue|commercial(?:ly)?|routine|standard practice|"
                        r"off[- ]the[- ]shelf|established|production|warrant\w*|paid for|invoice\w*)\b", re.I)
RD_INTENSIVE_RE = re.compile(r"r&d[- ]intensive|research[- ]intensive|intensity", re.I)
THING = {"staffing_costs": "staff time on R&D", "externally_provided_workers": "use of agency or contract staff",
         "contracted_out_rd": "subcontracted R&D work", "consumables": "materials or consumables use",
         "software": "software use or licences", "cloud_computing": "computing, hosting or data activity",
         "other_costs": "activity", "unexplained": "activity"}
WEIGHTS = {"cost_up_none": 3.0, "cost_up_weak": 2.0, "cost_up_supported": 0.7, "cost_down": 0.3,
           "staff_recalc": 0.5, "denominator": 2.0, "threshold_crossed": 1.5, "nudge": 1.0,
           "contradiction": 2.5, "possible_contradiction": 1.5, "guideline_wording": 1.5, "uncertainty_reframed": 2.0,
           "removal": 2.0, "specificity_reduced": 1.0, "text_without_cost": 0.5, "project_added": 1.5,
           "project_added_routine": 1.0, "project_dropped": 0.5, "process": 0.75}


def gbp(x):
    if x is None:
        return "n/a"
    s = f"£{abs(round(x)):,}"
    return "-" + s if x < 0 else s


def sgbp(x):
    return ("+" if x >= 0 else "-") + f"£{abs(round(x)):,}"


def pct(x):
    return f"{100 * x:.1f}%" if isinstance(x, (int, float)) else "n/a"


def factor(impact):
    return 1 + math.log10(1 + max(impact or 0, 0) / 1000)


def visible(items):
    return [it for it in items if it["label"] not in HIDDEN or it.get("numbers_changed")]


def is_strong(it):
    tags = set(it.get("tags") or [])
    if it.get("field") == "field_science_technology":
        return False  # the field-of-science line classifies the work; it does not describe any activity
    if "new_fact" in tags and not (tags & {"routine_work", "specificity_reduced"}):
        return True
    if it.get("source") == "rule" and it["label"] in ("added", "changed"):
        return True  # unclassified: cannot call it weak
    return not (tags & WEAK_TAGS) and it["label"] in ("added", "strengthened", "contradicted") and bool(tags - WEAK_TAGS)


def item_cats(it):
    return set(it.get("cost_categories") or []) | set(it.get("keyword_categories") or [])


def ev(it):
    """Compact evidence record for an item (quotes are verified verbatim text)."""
    return {"project": it.get("project"), "field": it["field"], "field_label": FIELD_LABEL.get(it["field"], it["field"]),
            "label": it["label"], "old_quote": it.get("old_quote", ""), "new_quote": it.get("new_quote", ""),
            "note": it.get("note", ""), "tags": it.get("tags", [])}


def support_for(cat, direction, items, added_projects):
    if direction > 0:
        cands = [it for it in items if it["label"] in UP_LABELS and cat in item_cats(it)]
        if cat == "staffing_costs":
            cands += [it for it in items if it["label"] in UP_LABELS and "scope_broadened" in (it.get("tags") or [])
                      and it not in cands]
        strong = [it for it in cands if is_strong(it)]
        for p in added_projects:
            if (p.get("spend_after") or 0) > 0:
                (strong if not p.get("routine") else cands).append(
                    {"project": p["new_name"], "field": "project_name", "label": "added", "old_quote": "",
                     "new_quote": p["new_name"], "note": "New project in the amended claim", "tags": ["routine_work"] if p.get("routine") else []})
        if strong:
            return "supported", strong
        if cands:
            return "weak", cands
        return "none", []
    cands = [it for it in items if (it["label"] in DOWN_LABELS and cat in item_cats(it))
             or "boundary_tightened" in (it.get("tags") or [])]
    return ("supported" if cands else "none"), cands


def staff_note(staff_rows):
    ups, downs, other = [], [], []
    for r in staff_rows:
        if "rd_pct" in r:
            a, b = r["rd_pct"]
            (ups if (b or 0) > (a or 0) else downs).append(f"{r['role']} {round(100 * (a or 0))}% → {round(100 * (b or 0))}%")
        elif r["before"] is None:
            other.append(f"{r['role']} added")
        elif r["after"] is None:
            other.append(f"{r['role']} removed")
        elif "salary" in r:
            other.append(f"{r['role']} salary {gbp(r['salary'][0])} → {gbp(r['salary'][1])}")
    return ups, downs, other


def quote_phrase(e, n=160):
    q = (e["new_quote"] or e["old_quote"]).rstrip(" .")
    return q if len(q) <= n else q[:n].rsplit(" ", 1)[0] + "…"


def build(old, new, fig, align_rows, items):
    """Return candidate decision items (ranked), links, and the triage score."""
    vis = visible(items)
    bridge = fig["bridge"]
    rate = bridge["benefit_rate"]
    added_projects = [r for r in align_rows if r["status"] in ("added", "split")]
    for r in added_projects:
        p_items = [it for it in vis if it.get("project") == r["new_name"] and it.get("align_status") in ("added", "split")]
        r["routine"] = any("routine_work" in (it.get("tags") or []) for it in p_items)
    cands, links = [], []
    deltas = {r["line"]: r["delta"] for r in bridge["rows"]}

    # ---- cost lines
    ups, downs, other = staff_note(fig["staff"])
    for row in bridge["rows"]:
        d = row["delta"]
        if not d:
            continue
        cat, label = row["line"], row["label"]
        status, sup = support_for(cat, d, vis, added_projects if d > 0 else [])
        sup_ev = [ev(s) if "label" in s and "field" in s and s.get("field") != "project_name" else s for s in sup][:3]
        links.append({"figure": cat, "label": label, "delta": d, "before": row["before"], "after": row["after"],
                      "status": status, "evidence": sup_ev})
        impact = row["benefit_impact"]
        move = f"{label} {'up' if d > 0 else 'down'} {gbp(abs(d))} ({row['before']:,} → {row['after']:,})"
        staff_bit = ""
        if cat == "staffing_costs":
            if ups:
                staff_bit = "; R&D share raised for " + ", ".join(ups[:4])
            elif not fig["staff"]:
                staff_bit = "; staff list and R&D percentages unchanged"
            if downs:
                staff_bit += "; R&D share lowered for " + ", ".join(downs[:3])
            if other:
                staff_bit += "; " + ", ".join(other[:3])
        if d > 0:
            if cat == "staffing_costs" and not fig["staff"] and status != "supported":
                kind, q = "staff_recalc", (f"{move} with the same staff and R&D percentages (benefit {sgbp(impact)}). "
                                           f"Is this a recalculation (e.g. employer NIC or pension)? Ask for the workings.")
            elif status == "none":
                kind = "cost_up_none"
                q = f"{move}{staff_bit}; the amended text describes nothing new about {THING.get(cat, 'activity')}. What does this cover?"
            elif status == "weak":
                kind = "cost_up_weak"
                if sup_ev[0].get("field") == "project_name":
                    q = (f"{move}{staff_bit}. The only related text change is the new project “{sup_ev[0]['new_quote']}”, whose text "
                         f"describes work that may be routine. What specific R&D work does the increase pay for?")
                else:
                    q = (f"{move}{staff_bit}. The only related text change is general wording, e.g. “{quote_phrase(sup_ev[0])}”. "
                         f"What specific work does the increase pay for?")
            else:
                kind = "cost_up_supported"
                q = (f"{move}{staff_bit}. The amended text now says: “{quote_phrase(sup_ev[0])}”. "
                     f"Do the records support this amount?")
        elif cat == "staffing_costs" and not fig["staff"] and status != "supported":
            kind, q = "staff_recalc", (f"{move} with the same staff and R&D percentages (benefit {sgbp(impact)}). "
                                       f"Is this a recalculation (e.g. employer NIC or pension)? Ask for the workings.")
        else:
            kind = "cost_down"
            q = (f"{move}{staff_bit}. " + (f"The amended text now says: “{quote_phrase(sup_ev[0])}”. " if sup_ev else
                                           "No related text change. ") + "Does this reflect an exclusion, and is it complete?")
        cands.append({"type": kind, "figure": cat, "impact": impact, "headline": move, "question": q,
                      "evidence": sup_ev, "support": status})

    # ---- denominator / thresholds / scheme
    th = {f["kind"]: f for f in fig["thresholds"]}
    if "denominator_changed" in th or "scheme_changed" in th or "threshold_crossed_up" in th:
        den = th.get("denominator_changed")
        qe_part = sum(r["benefit_impact"] for r in bridge["rows"])
        bo, bn = bridge.get("benefit_before") or 0, bridge.get("benefit_after") or 0
        impact = (bn - bo) - qe_part if den or "scheme_changed" in th else 0
        bits, w = [], 0.0
        if den:
            w += WEIGHTS["denominator"]
            chg = (den["after"] - den["before"]) / den["before"] * 100 if den["before"] else 0
            bits.append(f"Total relevant expenditure (the R&D-intensity denominator) {'cut' if chg < 0 else 'raised'} "
                        f"from {gbp(den['before'])} to {gbp(den['after'])} ({chg:+.1f}%)"
                        + ("; turnover unchanged" if not den["turnover_changed"] else ""))
        ic = th.get("intensity_changed")
        if ic:
            bits.append(f"R&D intensity {pct(ic['before'])} → {pct(ic['after'])}")
        for k in ("threshold_crossed_up", "threshold_crossed_down"):
            if k in th:
                w += WEIGHTS["threshold_crossed"] if k.endswith("up") else 0.3
                bits.append(f"crosses the {th[k]['name']}")
        if "lands_just_above_threshold" in th:
            w += WEIGHTS["nudge"]
            bits.append(f"lands just above it ({pct(th['lands_just_above_threshold']['after'])})")
        if "scheme_changed" in th:
            bits.append(f"scheme {th['scheme_changed']['before']} → {th['scheme_changed']['after']}")
            w = max(w, 1.0)
        rd_txt = [it for it in vis if it["label"] in UP_LABELS and RD_INTENSIVE_RE.search(it.get("new_quote", ""))]
        evid = [ev(it) for it in rd_txt[:2]]
        q = "; ".join(bits) + f" (benefit {sgbp(impact)} beyond the cost-line changes). "
        if den:
            q += "What in the accounts supports the new total relevant expenditure?"
        else:
            q += ("What changed to move the scheme?" if "scheme_changed" in th else
                  "Does the scheme or rate claimed depend on this threshold?")
        if evid:
            q += f" The text now adds: “{quote_phrase(evid[0])}”."
        cands.append({"type": "threshold", "figure": "total_relevant_expenditure", "impact": impact, "weight": w,
                      "headline": "; ".join(bits[:2]), "question": q, "evidence": evid})

    # ---- projects
    for r in align_rows:
        if r["status"] in ("added", "split"):
            sp = r.get("spend_after") or 0
            w = WEIGHTS["project_added"] + (WEIGHTS["project_added_routine"] if r.get("routine") else 0)
            p_items = [it for it in vis if it.get("project") == r["new_name"] and it.get("align_status") in ("added", "split")]
            rt = [it for it in p_items if "routine_work" in (it.get("tags") or [])]
            evid = [ev(it) for it in (rt or p_items)[:2]]
            extra = f" (split from “{r['split_from']}”)" if r["status"] == "split" else ""
            q = f"New project “{r['new_name']}”{extra} with spend {gbp(sp)}."
            if rt:
                q += f" Its text describes work that may be routine: “{quote_phrase(evid[0])}”."
            q += " What was the technological uncertainty, and was this work in the original claim's scope?"
            cands.append({"type": "project_added", "figure": None, "impact": round(sp * rate), "weight": w,
                          "headline": f"Project added: {r['new_name']}", "question": q, "evidence": evid})
        elif r["status"] in ("dropped", "merged"):
            sp = r.get("spend_before") or 0
            extra = f" (appears merged into “{r['merged_into']}”)" if r["status"] == "merged" else ""
            cands.append({"type": "project_dropped", "figure": None, "impact": -round(sp * rate), "weight": WEIGHTS["project_dropped"],
                          "headline": f"Project dropped: {r['old_name']}",
                          "question": f"Project “{r['old_name']}”{extra} (spend {gbp(sp)}) is no longer claimed. Why?", "evidence": []})

    # ---- narrative patterns
    def agg(kind, sel, headline, qfun, w=None):
        if not sel:
            return
        evid = [ev(it) for it in sel[:3]]
        cands.append({"type": kind, "figure": None, "impact": 0, "weight": w or WEIGHTS[kind], "count": len(sel),
                      "headline": headline.format(n=len(sel)), "question": qfun(sel, evid), "evidence": evid})

    contra = [it for it in vis if it["label"] == "contradicted" or any(t.startswith("contradiction") for t in it.get("tags") or [])]
    for it in contra[:3]:
        e = ev(it)
        cands.append({"type": "contradiction", "figure": None, "impact": 0, "weight": WEIGHTS["contradiction"],
                      "headline": f"Versions disagree ({e['field_label'].lower()})",
                      "question": f"The original says “{quote_phrase({'new_quote': e['old_quote'], 'old_quote': ''})}” but the amended claim says "
                                  f"“{quote_phrase(e)}”. Both cannot be true: which is right, and why did it change?",
                      "evidence": [e]})
    numchg = [it for it in vis if it.get("numbers_changed") and it not in contra]
    for it in numchg[:2]:
        e = ev(it)
        nc = it["numbers_changed"]
        cands.append({"type": "possible_contradiction", "figure": None, "impact": 0, "weight": WEIGHTS["possible_contradiction"],
                      "headline": f"Figure in the text changed ({', '.join(nc['before'][:3])} → {', '.join(nc['after'][:3])})",
                      "question": f"A number or date in the {e['field_label'].lower()} changed ({', '.join(nc['before'][:3])} → "
                                  f"{', '.join(nc['after'][:3])}). Which is correct?", "evidence": [e]})
    elig = [it for it in vis if it["label"] in UP_LABELS | {"reworded"}
            and ("eligibility_vocabulary" in (it.get("tags") or []) or it.get("guideline_terms_added"))
            and "new_fact" not in (it.get("tags") or [])]
    agg("guideline_wording", elig, "R&D-guideline wording added in {n} place(s) without new facts",
        lambda s, e: f"R&D-guideline wording was added in {len(s)} place(s) without a new concrete fact, e.g. “{quote_phrase(e[0])}”. "
                     f"What evidence sits behind it?")
    refr = [it for it in vis if "uncertainty_reframed" in (it.get("tags") or [])]
    agg("uncertainty_reframed", refr, "Uncertainty reframed as technological ({n})",
        lambda s, e: f"An uncertainty is now framed as technological: originally “{quote_phrase({'new_quote': e[0]['old_quote'], 'old_quote': ''})}”, "
                     f"now “{quote_phrase(e[0])}”. Was it a technological uncertainty or a commercial / routine one?"
        if e[0]["old_quote"] else f"An uncertainty is now framed as technological: “{quote_phrase(e[0])}”. Was it previously treated as commercial or routine?")
    rem = [it for it in vis if it not in refr and ("removed_commercial_or_routine" in (it.get("tags") or [])
           or (it["label"] in ("removed", "weakened") and REMOVAL_RE.search(it.get("old_quote", ""))
               and not REMOVAL_RE.search(it.get("new_quote", ""))))]
    cost_down = any(d < 0 for d in deltas.values())
    agg("removal", rem, "Mention of funding, sale or routine practice removed ({n})",
        lambda s, e: f"The original said “{quote_phrase({'new_quote': e[0]['old_quote'], 'old_quote': ''})}”; this is "
                     f"{'gone' if not e[0]['new_quote'] else 'now: “' + quote_phrase(e[0]) + '”'}."
                     + (" Costs did not fall." if not cost_down else "") + " Is the underlying fact still true?",
        w=WEIGHTS["removal"] * (0.6 if cost_down else 1.0))
    spec = [it for it in vis if "specificity_reduced" in (it.get("tags") or [])]
    agg("specificity_reduced", spec, "Specific detail replaced with general wording ({n})",
        lambda s, e: f"In {len(s)} place(s) concrete detail gave way to general wording, e.g. “{quote_phrase(e[0])}”. Why was the detail removed?")
    nocost = [it for it in vis if it["label"] in ("added", "strengthened") and "new_fact" in (it.get("tags") or [])
              and any(c != "staffing_costs" and deltas.get(c, 0) == 0 for c in (it.get("cost_categories") or []))
              and it.get("align_status") not in ("added", "split")]
    agg("text_without_cost", nocost, "New activity described with no cost change ({n})",
        lambda s, e: f"The amended text adds activity with no matching cost change, e.g. “{quote_phrase(e[0])}”. "
                     f"Was this cost already in the original claim?")

    # ---- process signals (filing circumstances, not text)
    ps = [p for p in fig["process"] if p["kind"] != "agent_changed"]
    if ps:
        names = {"previous_agent_not_listed": "previous agent not listed", "repayment_account_changed": "repayment account changed",
                 "close_to_amendment_deadline": "filed close to the amendment deadline", "contingent_fee_introduced": "contingent fee introduced"}
        txt = ", ".join(names.get(p["kind"], p["kind"]) + (f" ({p['days']} days)" if p.get("days") is not None else "") for p in ps)
        cands.append({"type": "process", "figure": None, "impact": 0, "weight": WEIGHTS["process"] * len(ps), "count": len(ps),
                      "headline": f"Filing circumstances: {txt}",
                      "question": f"Filing circumstances: {txt}. Worth confirming with the company directly.", "evidence": []})

    for c in cands:
        w = c.get("weight", WEIGHTS.get(c["type"], 1.0))
        c["weight"] = w
        c["score"] = round(w * factor(c["impact"]), 3)
    cands.sort(key=lambda c: -c["score"])
    triage = round(sum(c["score"] for c in cands[:5]), 2)
    triage_no_process = round(sum(c["score"] for c in [c for c in cands if c["type"] != "process"][:5]), 2)
    return cands, links, triage, triage_no_process

"""Layer 0-1: load the tool-visible export, pair claims, and diff every figure (no LLM).

Pairing uses only company number + UTR + accounting period, ordered by submission date then version.
`supersedes` and every organiser-only field are never read.
"""
import json
from collections import defaultdict
from datetime import date

COST_LINES = ["staffing_costs", "externally_provided_workers", "contracted_out_rd", "consumables",
              "software", "cloud_computing", "other_costs"]
COST_LABEL = {"staffing_costs": "Staff costs", "externally_provided_workers": "Externally provided workers",
              "contracted_out_rd": "Subcontracted R&D", "consumables": "Consumables", "software": "Software",
              "cloud_computing": "Data and cloud computing", "other_costs": "Other costs"}
TEXT_FIELDS = ["field_science_technology", "knowledge_at_start", "advance_sought", "uncertainties",
               "work_to_overcome_uncertainties"]
FIELD_LABEL = {"project_name": "Project name", "field_science_technology": "Field of science or technology",
               "knowledge_at_start": "Knowledge at the start", "advance_sought": "Advance sought",
               "uncertainties": "Uncertainties", "work_to_overcome_uncertainties": "Work to overcome the uncertainties"}
# never compared: identifiers, provenance, and the one link field the brief forbids us to use
IGNORE = {"claim_id", "supersedes", "variant", "variant_of", "source_pack", "projects", "cohort",
          "truth", "plants", "revision", "added_projects", "base_quality"}
ERIS_THRESHOLD = 0.30       # periods beginning on or after 1 April 2024
LEGACY_SME_THRESHOLD = 0.40  # legacy SME 14.5% rate, periods beginning before 1 April 2024
NUDGE_BAND = 0.03            # an intensity landing within 3 points above a threshold


def load(path):
    out = []
    for line in open(path):
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


def _canonical(group):
    """Several records may share version and submission date (wording variants of one filing).
    Keep one per (version, date): the record that names itself as its own canonical form, else the lowest id."""
    by = defaultdict(list)
    for r in group:
        by[(str(r.get("submission_date") or ""), r.get("version") or 0)].append(r)
    keep = []
    for k, rs in by.items():
        own = [r for r in rs if r.get("variant_of") in (None, "", r["claim_id"])]
        keep.append(sorted(own or rs, key=lambda r: r["claim_id"])[0])
    return sorted(keep, key=lambda r: (str(r.get("submission_date") or ""), r.get("version") or 0, r["claim_id"]))


def pair_claims(records):
    groups = defaultdict(list)
    for r in records:
        key = (r.get("company_number"), r.get("utr"), r.get("accounting_period_start"), r.get("accounting_period_end"))
        groups[key].append(r)
    pairs = []
    for key, g in groups.items():
        seq = _canonical(g)
        for a, b in zip(seq, seq[1:]):
            pairs.append((a, b))
    return sorted(pairs, key=lambda p: p[1]["claim_id"])


def variant_pairs(records):
    """Control pairs: an original and a wording variant of it filed as the same version on the same date.
    Same facts and figures, different words, so every reported narrative change is noise."""
    groups = defaultdict(list)
    for r in records:
        key = (r.get("company_number"), r.get("utr"), r.get("accounting_period_start"), r.get("accounting_period_end"),
               r.get("version"), str(r.get("submission_date")))
        groups[key].append(r)
    out = []
    for g in groups.values():
        if len(g) < 2:
            continue
        g = sorted(g, key=lambda r: r["claim_id"])
        base = next((r for r in g if r.get("variant_of") in (None, "", r["claim_id"])), g[0])
        for r in g:
            if r is not base and (r.get("version") or 1) == 1:
                out.append((base, r))
    return out


# ------------------------------------------------------------------ diff
def _flatten(prefix, v, out):
    if isinstance(v, dict):
        for k, x in v.items():
            _flatten(f"{prefix}.{k}" if prefix else k, x, out)
    else:
        out[prefix] = v


def staff_rows(r):
    """Staff table keyed by role (with an occurrence counter so two 'Engineer' rows stay distinct)."""
    seen = defaultdict(int)
    rows = {}
    for s in r.get("staff") or []:
        role = str(s.get("role") or "?")
        seen[role] += 1
        rows[role if seen[role] == 1 else f"{role} #{seen[role]}"] = s
    return rows


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def diff_fields(old, new):
    """Every changed top-level / nested field, except the project text and staff table (handled separately)."""
    fo, fn = {}, {}
    for k, v in old.items():
        if k not in IGNORE and k != "staff":
            _flatten(k, v, fo)
    for k, v in new.items():
        if k not in IGNORE and k != "staff":
            _flatten(k, v, fn)
    changes = []
    for k in sorted(set(fo) | set(fn)):
        a, b = fo.get(k), fn.get(k)
        if a == b:
            continue
        ch = {"field": k, "before": a, "after": b}
        if _num(a) and _num(b):
            ch["delta"] = b - a
            ch["pct"] = round(100 * (b - a) / a, 1) if a else None
        elif _num(b) and a is None:
            ch["delta"] = b
        changes.append(ch)
    return changes


def diff_staff(old, new):
    so, sn = staff_rows(old), staff_rows(new)
    rows = []
    for role in list(so) + [r for r in sn if r not in so]:
        a, b = so.get(role), sn.get(role)
        if a == b:
            continue
        row = {"role": role, "before": a, "after": b}
        if a and b:
            for k in ("salary", "rd_pct"):
                if a.get(k) != b.get(k):
                    row[k] = [a.get(k), b.get(k)]
        rows.append(row)
    return rows


def implied_staff(r):
    return sum((s.get("salary") or 0) * (s.get("rd_pct") or 0) for s in r.get("staff") or [])


def benefit_rate(r):
    q = r.get("total_qualifying_expenditure") or 0
    b = r.get("claimed_benefit")
    if b is None:
        b = (r.get("benefit") or {}).get("net_benefit")
    return (b or 0) / q if q else 0.0


def _date(s):
    try:
        return date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def thresholds(old, new):
    """Threshold crossings and nudges visible from the figures alone."""
    flags = []
    start = _date(new.get("accounting_period_start"))
    merged = start is None or start >= date(2024, 4, 1)
    thr = ERIS_THRESHOLD if merged else LEGACY_SME_THRESHOLD
    name = "ERIS 30% R&D-intensity threshold" if merged else "legacy SME 40% R&D-intensity threshold"
    io, inn = old.get("rd_intensity"), new.get("rd_intensity")
    tre_o, tre_n = old.get("total_relevant_expenditure"), new.get("total_relevant_expenditure")
    qo, qn = old.get("total_qualifying_expenditure"), new.get("total_qualifying_expenditure")
    if _num(io) and _num(inn):
        if io < thr <= inn:
            flags.append({"kind": "threshold_crossed_up", "threshold": thr, "name": name, "before": io, "after": inn})
        elif inn < thr <= io:
            flags.append({"kind": "threshold_crossed_down", "threshold": thr, "name": name, "before": io, "after": inn})
        if thr <= inn < thr + NUDGE_BAND and not (thr <= io < thr + NUDGE_BAND):
            flags.append({"kind": "lands_just_above_threshold", "threshold": thr, "name": name, "before": io, "after": inn})
        if io != inn:
            # which side moved the intensity?
            drivers = []
            if _num(tre_o) and _num(tre_n) and tre_o != tre_n:
                drivers.append("denominator")
            if _num(qo) and _num(qn) and qo != qn:
                drivers.append("numerator")
            flags.append({"kind": "intensity_changed", "before": io, "after": inn, "drivers": drivers})
    if old.get("scheme") != new.get("scheme"):
        flags.append({"kind": "scheme_changed", "before": old.get("scheme"), "after": new.get("scheme")})
    if _num(tre_o) and _num(tre_n) and tre_o != tre_n:
        flags.append({"kind": "denominator_changed", "before": tre_o, "after": tre_n,
                      "turnover_changed": old.get("turnover") != new.get("turnover")})
    return flags


def process_signals(old, new):
    out = []
    if old.get("agent_id") != new.get("agent_id"):
        out.append({"kind": "agent_changed", "before": agent_label(old), "after": agent_label(new)})
    prev = old.get("agent_id")
    listed = new.get("agents_listed")
    if prev and isinstance(listed, list) and prev != new.get("agent_id") and prev not in listed:
        out.append({"kind": "previous_agent_not_listed", "before": prev, "after": listed})
    if new.get("repayment_account_changed") is True:
        out.append({"kind": "repayment_account_changed"})
    d = new.get("days_before_amendment_deadline")
    if _num(d) and d <= 45:
        out.append({"kind": "close_to_amendment_deadline", "days": d})
    fo, fn = str(old.get("fee_basis") or ""), str(new.get("fee_basis") or "")
    if fo != fn and "contingent" in fn.lower() and "contingent" not in fo.lower():
        out.append({"kind": "contingent_fee_introduced", "before": fo, "after": fn})
    return out


def agent_label(r):
    name = r.get("agent_name") or r.get("agent_firm")
    aid = r.get("agent_id")
    return f"{name} ({aid})" if name and aid else (name or aid or "none")


def cost_bridge(old, new):
    co, cn = old.get("costs") or {}, new.get("costs") or {}
    lines = [k for k in COST_LINES if k in co or k in cn] + [k for k in sorted(set(co) | set(cn)) if k not in COST_LINES]
    qo, qn = old.get("total_qualifying_expenditure"), new.get("total_qualifying_expenditure")
    rows = []
    for k in lines:
        a, b = co.get(k) or 0, cn.get(k) or 0
        rows.append({"line": k, "label": COST_LABEL.get(k, k.replace("_", " ").capitalize()),
                     "before": a, "after": b, "delta": b - a})
    sa, sb = sum(r["before"] for r in rows), sum(r["after"] for r in rows)
    residual_o = (qo - sa) if _num(qo) else 0
    residual_n = (qn - sb) if _num(qn) else 0
    if residual_o or residual_n:
        rows.append({"line": "unexplained", "label": "Difference between stated total and cost lines",
                     "before": residual_o, "after": residual_n, "delta": residual_n - residual_o})
    rate = benefit_rate(new) or benefit_rate(old)
    for r in rows:
        r["benefit_impact"] = round(r["delta"] * rate)
    return {"qe_before": qo if _num(qo) else sa, "qe_after": qn if _num(qn) else sb, "rows": rows,
            "benefit_rate": round(rate, 4),
            "benefit_before": old.get("claimed_benefit"), "benefit_after": new.get("claimed_benefit")}


def figures_layer(old, new):
    so, sn = implied_staff(old), implied_staff(new)
    return {
        "fields": diff_fields(old, new),
        "staff": diff_staff(old, new),
        "implied_staff_cost": {"before": round(so), "after": round(sn),
                               "pct": round(100 * (sn - so) / so, 1) if so else None},
        "bridge": cost_bridge(old, new),
        "thresholds": thresholds(old, new),
        "process": process_signals(old, new),
    }

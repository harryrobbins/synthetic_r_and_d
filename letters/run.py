# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Upstream checks and clarification letters: deterministic rules over every submission -> draft letters.

One command, from the repo root:

    uv run letters/run.py                    # every submission in data/aif_cohort/claims.jsonl
    uv run letters/run.py --claim N051       # one submission (still compares with the whole cohort)
    uv run letters/run.py --rules other.toml # alternative thresholds and wording

Reads ONLY data/aif_cohort/claims.jsonl (the tool-visible export) and letters/rules.toml. No language model and
no embeddings: every check is arithmetic on the AIF figures or three-word-phrase overlap of the text, so a
submission costs a few milliseconds. Reuses the deterministic figure helpers and project alignment from
changereport/ (figures.py, projects.py); never its LLM layer.

Pairing: company number + UTR + accounting period, ordered by submission date then version. `supersedes` is
never read. Wording variants filed as the same version on the same date are the same filing, so they are not
paired with each other; a later version is paired with the canonical record of the latest earlier filing.

Writes letters/drafts/<claim_id>.json (one per submission with at least one clause at or near threshold),
and letters/index.json (every submission: draft or not, rule counts, notes). Stdlib only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
import time
import tomllib
from collections import defaultdict
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True  # importing changereport/ must not write into it
sys.path.insert(0, str(ROOT / "changereport"))
import figures as crfig  # noqa: E402  deterministic: load, cost bridge, staff helpers (no LLM)
import projects as crproj  # noqa: E402  deterministic: project alignment by token cosine (no LLM)

CLAIMS = ROOT / "data" / "aif_cohort" / "claims.jsonl"
COST_LINES = crfig.COST_LINES
TEXT_FIELDS = ["project_name"] + crfig.TEXT_FIELDS
EXTERNAL = ("externally_provided_workers", "contracted_out_rd")


# ------------------------------------------------------------------ formatting (British English, letter-ready)
def gbp(x):
    if x is None:
        return "–"
    return ("-" if x < 0 else "") + f"£{abs(round(x)):,}"


def sgbp(x):
    return ("+" if x >= 0 else "-") + f"£{abs(round(x)):,}"


def pct(x, d=1):
    """x is a fraction (0.123 -> '12.3%')."""
    if x is None:
        return "–"
    s = f"{100 * x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s + "%"


def num(x, d=1):
    s = f"{x:.{d}f}"
    return s.rstrip("0").rstrip(".") if "." in s else s


def schg(a, b):
    """'+£12,300 (+8.1%)'"""
    if not a:
        return sgbp(b - (a or 0))
    p = 100 * (b - a) / a
    return f"{sgbp(b - a)} ({'+' if p >= 0 else '−'}{num(abs(p))}%)"


def isnum(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


class Slots(dict):
    def __missing__(self, k):
        return "{" + k + "}"


# ------------------------------------------------------------------ text measures
def shingles(text, k=3):
    """Same as scripts/aif_cohort/generate.py: lower-cased word 3-grams."""
    w = re.findall(r"\w+", text.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def jaccard_sets(a, b):
    return len(a & b) / max(1, len(a | b))


def claim_text(r):
    return " ".join(str(p.get(f) or "") for p in r.get("projects") or [] for f in TEXT_FIELDS)


# ------------------------------------------------------------------ pairing (company number + UTR + period only)
def _canonical(rs):
    own = [r for r in rs if r.get("variant_of") in (None, "", r["claim_id"])]
    return sorted(own or rs, key=lambda r: r["claim_id"])[0]


def earlier_of(records):
    """claim_id -> the record of the latest earlier filing for the same company and period (or None)."""
    groups = defaultdict(list)
    for r in records:
        groups[(r.get("company_number"), r.get("utr"), r.get("accounting_period_start"), r.get("accounting_period_end"))].append(r)
    out = {}
    for g in groups.values():
        key = lambda r: (str(r.get("submission_date") or ""), r.get("version") or 0)  # noqa: E731
        for r in g:
            prev = [x for x in g if key(x) < key(r)]
            if not prev:
                out[r["claim_id"]] = None
                continue
            latest = max(key(x) for x in prev)
            out[r["claim_id"]] = _canonical([x for x in prev if key(x) == latest])
    return out


# ------------------------------------------------------------------ helpers on one record
def qe(r):
    v = r.get("total_qualifying_expenditure")
    return v if isnum(v) else sum((r.get("costs") or {}).get(k) or 0 for k in COST_LINES)


def ext_share(r):
    q = qe(r)
    c = r.get("costs") or {}
    return (sum(c.get(k) or 0 for k in EXTERNAL) / q) if q else None


def benefit(r):
    b = r.get("claimed_benefit")
    if b is None:
        b = (r.get("benefit") or {}).get("net_benefit")
    return b


def rate_of(r, cfg):
    q = qe(r)
    b = benefit(r)
    return (b / q) if (q and isnum(b)) else cfg["benefit"]["fallback_rate"]


def threshold_for(r, cfg):
    t = cfg["thresholds"]
    start = str(r.get("accounting_period_start") or "")
    merged = (not start) or start >= t["merged_from"]
    return (t["eris"], "eris") if merged else (t["legacy_sme"], "legacy")


def has_staff_table(r):
    return bool(r.get("staff"))


def implied_staff(r):
    return crfig.implied_staff(r)


def agent_of(r):
    return r.get("agent_name") or (r.get("agent_firm") or "").split(",")[0].strip() or r.get("agent_id") or None


def fmt_period(r):
    a, b = r.get("accounting_period_start"), r.get("accounting_period_end")
    def d(s):
        try:
            x = date.fromisoformat(str(s)[:10])
            return f"{x.day} {x.strftime('%B %Y')}"
        except ValueError:
            return str(s)
    return f"{d(a)} to {d(b)}" if a and b else "not stated"


def kw_count(cfg_kw, cat, text):
    rx = cfg_kw.get(cat)
    return len(re.findall(rx, text, re.I)) if rx else 0


# ------------------------------------------------------------------ grading
def grade(score, rule, higher=True):
    thr, band = rule.get("threshold"), rule.get("near_miss", 0)
    if score is None:
        return None
    if higher:
        if score >= thr:
            return "suggested"
        if band and score >= thr - band:
            return "near_miss"
    else:
        if score <= thr:
            return "suggested"
        if band and score <= thr + band:
            return "near_miss"
    return None


def fmt_score(v, unit):
    if v is None:
        return "–"
    if unit == "pct":
        return f"{num(v)}%"
    if unit == "pts":
        return f"{num(v)} points"
    if unit == "gbp":
        return gbp(v)
    if unit == "words":
        return f"{int(v)} words"
    return str(v)


# ------------------------------------------------------------------ rules
class Ctx:
    def __init__(self, cfg, records):
        self.cfg = cfg
        self.records = records
        self.kw = cfg.get("keywords", {})
        self.names = cfg.get("cost_names", {})
        self.text = {r["claim_id"]: claim_text(r) for r in records}
        self.sh = {cid: shingles(t, cfg["text"].get("shingle_words", 3)) for cid, t in self.text.items()}
        self.sector_ext = defaultdict(list)
        for r in records:
            s = ext_share(r)
            if r.get("sector") and s is not None:
                self.sector_ext[r["sector"]].append((r.get("company_number"), s))

    def cname(self, cat):
        n = self.names.get(cat) or [cat.replace("_", " ").capitalize(), "these costs"]
        return n[0], n[0][0].lower() + n[0][1:], n[1]


def clause(rule_id, rule, status, score, *, field, slots, evidence, impact, template_key="template",
           decrease=False, shortfall=None, extra=None):
    text = rule[template_key].format_map(Slots(slots))
    c = {"id": f"{rule_id}:{field}", "rule": rule_id, "rule_name": rule["name"], "status": status,
         "score": None if score is None else round(score, 4), "threshold": rule.get("threshold"),
         "near_miss_band": rule.get("near_miss"), "unit": rule.get("unit"), "score_label": rule.get("score_label"),
         "field": field, "text": text, "evidence": evidence,
         "impact_gbp": None if impact is None else round(impact), "decrease": decrease}
    if shortfall:
        c["shortfall"] = shortfall
    if extra:
        c.update(extra)
    return c


def why_short(rule, score, higher=True):
    u = rule.get("unit")
    thr = rule.get("threshold")
    if higher:
        return f"{rule.get('score_label', 'score')} {fmt_score(score, u)}, threshold {fmt_score(thr, u)}"
    return f"{rule.get('score_label', 'score')} {fmt_score(score, u)}, the rule asks for {fmt_score(thr, u)} or fewer" if u == "words" \
        else f"{rule.get('score_label', 'score')} {fmt_score(score, u)}, the rule asks for within {fmt_score(thr, u)}"


def compare_rules(ctx, old, new):
    """R1-R8: the submission against its earlier filing. Returns (clauses, notes)."""
    cfg, R = ctx.cfg, ctx.cfg["rules"]
    out, notes = [], []
    on = lambda k: k in R and R[k].get("enabled", True)  # noqa: E731
    rate = rate_of(new, cfg)
    qo, qn = qe(old), qe(new)
    co, cn = old.get("costs") or {}, new.get("costs") or {}
    same = jaccard_sets(ctx.sh[old["claim_id"]], ctx.sh[new["claim_id"]])

    # R1 total changed, text largely the same
    if on("R1") and qo:
        r = R["R1"]
        d = qn - qo
        score = 100 * abs(d) / qo
        st = grade(score, r) if abs(d) >= r.get("min_gbp", 0) else None
        short = why_short(r, score) if st == "near_miss" else None
        if st and same < r["text_same_min"]:
            if same >= r["text_same_min"] - r["text_same_near"]:
                st = "near_miss"
                short = (f"change in total {num(score)}% (threshold {num(r['threshold'])}%), but the descriptions are "
                         f"{pct(same, 0)} the same (the rule needs {pct(r['text_same_min'], 0)})")
            else:
                st = None
        if st:
            out.append(clause("R1", r, st, score, field="total_qualifying_expenditure",
                              slots={"before": gbp(qo), "after": gbp(qn), "change": schg(qo, qn)},
                              evidence=[{"label": "Total qualifying expenditure", "before": gbp(qo), "after": gbp(qn)},
                                        {"label": "Descriptions the same (three-word phrases in common)", "before": "", "after": pct(same, 0)}],
                              impact=d * rate, decrease=d < 0, shortfall=short))

    # R2 one category changed materially, text does not mention it more than before
    if on("R2") and qo:
        r = R["R2"]
        to, tn = ctx.text[old["claim_id"]], ctx.text[new["claim_id"]]
        for cat in COST_LINES:
            a, b = co.get(cat) or 0, cn.get(cat) or 0
            d = b - a
            if not d or abs(d) < r.get("min_gbp", 0):
                continue
            score = 100 * abs(d) / qo
            st = grade(score, r)
            if not st:
                continue
            mo, mn = kw_count(ctx.kw, cat, to), kw_count(ctx.kw, cat, tn)
            if mn > mo:
                continue  # the text now says more about this kind of cost
            name, lower, thing = ctx.cname(cat)
            out.append(clause("R2", r, st, score, field=cat,
                              slots={"category": name, "category_lower": lower, "thing": thing, "before": gbp(a), "after": gbp(b)},
                              evidence=[{"label": name, "before": gbp(a), "after": gbp(b)},
                                        {"label": f"Mentions of {thing} in the descriptions", "before": str(mo), "after": str(mn)}],
                              impact=d * rate, decrease=d < 0, shortfall=why_short(r, score) if st == "near_miss" else None))

    # R3 external share moved
    if on("R3"):
        r = R["R3"]
        so, sn = ext_share(old), ext_share(new)
        if so is not None and sn is not None:
            score = 100 * abs(sn - so)
            st = grade(score, r)
            if st:
                ext_d = sum((cn.get(k) or 0) - (co.get(k) or 0) for k in EXTERNAL)
                out.append(clause("R3", r, st, score, field="external_share",
                                  slots={"before": pct(so), "after": pct(sn)},
                                  evidence=[{"label": "External share of qualifying expenditure", "before": pct(so), "after": pct(sn)},
                                            {"label": "Subcontracted R&D", "before": gbp(co.get("contracted_out_rd") or 0), "after": gbp(cn.get("contracted_out_rd") or 0)},
                                            {"label": "Externally provided workers", "before": gbp(co.get("externally_provided_workers") or 0), "after": gbp(cn.get("externally_provided_workers") or 0)}],
                                  impact=ext_d * rate, decrease=sn < so, shortfall=why_short(r, score) if st == "near_miss" else None))

    # R4 intensity crossed a threshold, or the scheme changed
    if on("R4"):
        r = R["R4"]
        io, inn = old.get("rd_intensity"), new.get("rd_intensity")
        thr, _ = threshold_for(new, cfg)
        so_, sn_ = old.get("scheme"), new.get("scheme")
        crossed = isnum(io) and isnum(inn) and ((io < thr <= inn) or (inn < thr <= io))
        if crossed or (so_ and sn_ and so_ != sn_):
            sch = cfg.get("scheme_names", {})
            if so_ != sn_:
                crossing = f"changes the scheme claimed from {sch.get(so_, so_)} to {sch.get(sn_, sn_)}"
            else:
                crossing = f"takes it {'above' if inn >= thr else 'below'} the {pct(thr, 0)} threshold"
            bo, bn = benefit(old), benefit(new)
            tro, trn = old.get("total_relevant_expenditure"), new.get("total_relevant_expenditure")
            ev = [{"label": "R&D intensity", "before": pct(io) if isnum(io) else "–", "after": pct(inn) if isnum(inn) else "–"},
                  {"label": "Scheme", "before": so_ or "–", "after": sn_ or "–"},
                  {"label": "Total relevant expenditure", "before": gbp(tro) if isnum(tro) else "–", "after": gbp(trn) if isnum(trn) else "–"},
                  {"label": "Benefit claimed", "before": gbp(bo), "after": gbp(bn)}]
            impact = (bn - bo) if isnum(bo) and isnum(bn) else None
            out.append(clause("R4", r, "suggested", 1, field="rd_intensity",
                              slots={"before": pct(io) if isnum(io) else "not stated", "after": pct(inn) if isnum(inn) else "not stated",
                                     "crossing": crossing, "tre_before": gbp(tro) if isnum(tro) else "not stated",
                                     "tre_after": gbp(trn) if isnum(trn) else "not stated"},
                              evidence=ev, impact=impact, decrease=bool(impact is not None and impact < 0)))

    # R5 projects added or removed
    if on("R5") and (old.get("projects") or new.get("projects")):
        r = R["R5"]
        for row in crproj.align(old, new):
            if row["status"] in ("added", "split"):
                sp = row.get("spend_after")
                out.append(clause("R5", r, "suggested", 1, field=f"project+{row['new_index']}",
                                  slots={"project": row["new_name"]},
                                  evidence=[{"label": "Project", "before": "not listed", "after": row["new_name"]},
                                            {"label": "Spend on this project", "before": "–", "after": gbp(sp) if isnum(sp) else "not stated"},
                                            {"label": "Number of projects", "before": str(len(old.get("projects") or [])), "after": str(len(new.get("projects") or []))}],
                                  impact=(sp * rate) if isnum(sp) else None))
            elif row["status"] in ("dropped", "merged"):
                sp = row.get("spend_before")
                out.append(clause("R5", r, "suggested", 1, field=f"project-{row['old_index']}", template_key="template_removed",
                                  slots={"project": row["old_name"]},
                                  evidence=[{"label": "Project", "before": row["old_name"], "after": "not listed"},
                                            {"label": "Spend on this project", "before": gbp(sp) if isnum(sp) else "not stated", "after": "–"}],
                                  impact=(-sp * rate) if isnum(sp) else None, decrease=True))

    # R6 staff costs and the staff table out of step
    if on("R6") and has_staff_table(old) and has_staff_table(new):
        r = R["R6"]
        a, b = co.get("staffing_costs") or 0, cn.get("staffing_costs") or 0
        ia, ib = implied_staff(old), implied_staff(new)
        if a and ia:
            dc, dt = 100 * (b - a) / a, 100 * (ib - ia) / ia
            score = abs(dc - dt)
            gap_gbp = abs((b - a) - (ib - ia) * (a / ia))
            st = grade(score, r) if gap_gbp >= r.get("min_gbp", 0) else None
            if st:
                same_table = crfig.staff_rows(old) == crfig.staff_rows(new)
                ev = [{"label": "Staff costs", "before": gbp(a), "after": gbp(b)},
                      {"label": "Salary × R&D share, staff listed", "before": gbp(ia), "after": gbp(ib)},
                      {"label": "Number of staff listed", "before": str(len(old.get("staff") or [])), "after": str(len(new.get("staff") or []))}]
                if a == b:
                    out.append(clause("R6", r, st, score, field="staffing_costs", template_key="template_reverse",
                                      slots={"after": gbp(b), "table_before": gbp(ia), "table_after": gbp(ib)},
                                      evidence=ev, impact=None, shortfall=why_short(r, score) if st == "near_miss" else None))
                else:
                    phrase = ("are the same as before" if same_table else
                              f"imply a change of {'+' if dt >= 0 else '−'}{num(abs(dt))}%")
                    out.append(clause("R6", r, st, score, field="staffing_costs",
                                      slots={"before": gbp(a), "after": gbp(b), "change": schg(a, b), "table_phrase": phrase},
                                      evidence=ev, impact=((b - a) - (ib - ia) * (a / ia)) * rate, decrease=b < a,
                                      shortfall=why_short(r, score) if st == "near_miss" else None))

    # R7 text rewritten, every figure identical
    if on("R7"):
        r = R["R7"]
        keys = ["costs", "total_qualifying_expenditure", "total_relevant_expenditure", "scheme", "rd_intensity",
                "project_spend", "staff", "claimed_benefit", "turnover"]
        if all(old.get(k) == new.get(k) for k in keys):
            score = 100 * (1 - same)
            st = grade(score, r)
            if st:
                out.append(clause("R7", r, st, score, field="text_only", slots={},
                                  evidence=[{"label": "Descriptions the same (three-word phrases in common)", "before": "", "after": pct(same, 0)},
                                            {"label": "Figures changed", "before": "", "after": "none"}],
                                  impact=None, shortfall=why_short(r, score) if st == "near_miss" else None))

    # R8 internal: agent changed and benefit rose
    if on("R8"):
        r = R["R8"]
        bo, bn = benefit(old), benefit(new)
        if (old.get("agent_id") or agent_of(old)) != (new.get("agent_id") or agent_of(new)) and isnum(bo) and isnum(bn) and bn > bo:
            notes.append({"rule": "R8", "rule_name": r["name"],
                          "text": r["template"].format_map(Slots(agent_before=agent_of(old) or "none", agent_after=agent_of(new) or "none",
                                                                 before=gbp(bo), after=gbp(bn), change=schg(bo, bn))),
                          "evidence": [{"label": "Agent", "before": agent_of(old) or "none", "after": agent_of(new) or "none"},
                                       {"label": "Benefit claimed", "before": gbp(bo), "after": gbp(bn)}]})
    return out, notes


def single_rules(ctx, r):
    """S1-S7: one submission on its own."""
    cfg, R = ctx.cfg, ctx.cfg["rules"]
    out, notes = [], []
    on = lambda k: k in R and R[k].get("enabled", True)  # noqa: E731
    rate = rate_of(r, cfg)
    c = r.get("costs") or {}
    q = r.get("total_qualifying_expenditure")

    if on("S1") and isnum(q):
        rr = R["S1"]
        s = sum(c.get(k) or 0 for k in c if isnum(c.get(k)))
        if c and abs(s - q) >= rr["threshold"]:
            out.append(clause("S1", rr, "suggested", abs(s - q), field="cost_sum",
                              slots={"sum": gbp(s), "total": gbp(q), "diff": gbp(abs(s - q))},
                              evidence=[{"label": "Cost categories added up", "before": "", "after": gbp(s)},
                                        {"label": "Total qualifying expenditure stated", "before": "", "after": gbp(q)}],
                              impact=abs(s - q) * rate))
        ps = r.get("project_spend")
        if isinstance(ps, list) and ps and all(isnum(x) for x in ps) and abs(sum(ps) - q) >= rr["threshold"]:
            out.append(clause("S1", rr, "suggested", abs(sum(ps) - q), field="project_sum", template_key="template_projects",
                              slots={"sum": gbp(sum(ps)), "total": gbp(q), "diff": gbp(abs(sum(ps) - q))},
                              evidence=[{"label": "Project spend added up", "before": "", "after": gbp(sum(ps))},
                                        {"label": "Total qualifying expenditure stated", "before": "", "after": gbp(q)}],
                              impact=abs(sum(ps) - q) * rate))

    if on("S2"):
        rr = R["S2"]
        i = r.get("rd_intensity")
        thr, kind = threshold_for(r, cfg)
        if isnum(i) and i >= thr:
            gap = 100 * (i - thr)
            st = grade(gap, rr, higher=False)
            if st:
                sch = "enhanced R&D intensive support (ERIS)" if kind == "eris" else "the higher SME rate for R&D-intensive companies"
                tre = r.get("total_relevant_expenditure")
                impact = None
                if r.get("scheme") in ("eris", "sme-2023") and isnum(q):
                    impact = q * max(0.0, rate - cfg["benefit"]["merged_loss_rate"])
                out.append(clause("S2", rr, st, gap, field="rd_intensity",
                                  slots={"intensity": pct(i), "gap": f"{num(gap)} points", "threshold": pct(thr, 0),
                                         "scheme_name": sch, "tre": gbp(tre) if isnum(tre) else "stated"},
                                  evidence=[{"label": "R&D intensity", "before": "", "after": pct(i)},
                                            {"label": "Threshold", "before": "", "after": pct(thr, 0)},
                                            {"label": "Total relevant expenditure", "before": "", "after": gbp(tre) if isnum(tre) else "–"},
                                            {"label": "Scheme claimed", "before": "", "after": r.get("scheme") or "–"}],
                                  impact=impact, shortfall=why_short(rr, gap, higher=False) if st == "near_miss" else None))

    if on("S3") and has_staff_table(r) and c.get("staffing_costs"):
        rr = R["S3"]
        imp = implied_staff(r) * (1 + rr.get("employer_on_cost", 0))
        sc = c["staffing_costs"]
        if imp:
            score = 100 * abs(sc - imp) / imp
            st = grade(score, rr) if abs(sc - imp) >= rr.get("min_gbp", 0) else None
            if st:
                out.append(clause("S3", rr, st, score, field="staffing_costs",
                                  slots={"staff": gbp(sc), "implied": gbp(round(imp, -2))},
                                  evidence=[{"label": "Staff costs claimed", "before": "", "after": gbp(sc)},
                                            {"label": f"Implied by the staff list (+{pct(rr.get('employer_on_cost', 0), 0)} employer costs)", "before": "", "after": gbp(imp)},
                                            {"label": "Staff listed", "before": "", "after": str(len(r.get("staff") or []))}],
                                  impact=(sc - imp) * rate, decrease=sc < imp,
                                  shortfall=why_short(rr, score) if st == "near_miss" else None))

    if on("S4") and isnum(q) and q:
        rr = R["S4"]
        text = ctx.text[r["claim_id"]]
        for cat in COST_LINES:
            if cat in rr.get("skip", []):
                continue
            v = c.get(cat) or 0
            if v < rr.get("min_gbp", 0):
                continue
            score = 100 * v / q
            st = grade(score, rr)
            if not st or kw_count(ctx.kw, cat, text):
                continue
            name, lower, thing = ctx.cname(cat)
            out.append(clause("S4", rr, st, score, field=cat,
                              slots={"amount": gbp(v), "category_lower": lower, "share": f"{num(score)}%", "thing": thing},
                              evidence=[{"label": name, "before": "", "after": gbp(v)},
                                        {"label": "Share of qualifying expenditure", "before": "", "after": f"{num(score)}%"},
                                        {"label": f"Mentions of {thing} in the descriptions", "before": "", "after": "0"}],
                              impact=v * rate, shortfall=why_short(rr, score) if st == "near_miss" else None))

    if on("S5"):
        rr = R["S5"]
        asks = rr.get("asks", {})
        for pi, p in enumerate(r.get("projects") or []):
            for f in rr.get("fields", []):
                words = len(str(p.get(f) or "").split())
                st = grade(words, rr, higher=False)
                if not st:
                    continue
                qn, ask = asks.get(f, [f.replace("_", " "), "describe this in more detail"])
                out.append(clause("S5", rr, st, words, field=f"{f}@{pi}",
                                  slots={"question": qn, "project": p.get("project_name") or f"project {pi + 1}",
                                         "words": "missing" if words == 0 else f"{words} words long", "ask": ask},
                                  evidence=[{"label": f"Words in the answer about {qn}", "before": "", "after": str(words)}],
                                  impact=None, shortfall=why_short(rr, words, higher=False) if st == "near_miss" else None))

    if on("S6") and r.get("sector"):
        rr = R["S6"]
        s = ext_share(r)
        peers = sorted(v for cn, v in ctx.sector_ext.get(r["sector"], []) if cn != r.get("company_number"))
        if s is not None and len(peers) >= rr.get("min_peers", 8):
            p90 = peers[min(len(peers) - 1, int(math.floor(rr.get("percentile", 0.9) * (len(peers) - 1))))]
            if s > p90 and s >= rr.get("min_share", 0):
                notes.append({"rule": "S6", "rule_name": rr["name"],
                              "text": rr["template"].format_map(Slots(share=pct(s), p90=pct(p90), n=len(peers), sector=r["sector"])),
                              "evidence": [{"label": "External share", "before": "", "after": pct(s)},
                                           {"label": "Sector 90th percentile", "before": "", "after": pct(p90)}]})

    if on("S7"):
        rr = R["S7"]
        me = ctx.sh[r["claim_id"]]
        best, bid = 0.0, None
        for o in ctx.records:
            if o.get("company_number") == r.get("company_number") or o.get("utr") == r.get("utr"):
                continue
            j = jaccard_sets(me, ctx.sh[o["claim_id"]])
            if j > best:
                best, bid = j, o
        if bid is not None and best >= rr["threshold"]:
            notes.append({"rule": "S7", "rule_name": rr["name"],
                          "text": rr["template"].format_map(Slots(share=pct(best, 0), other=bid["claim_id"], other_company=bid.get("company_name") or "")),
                          "evidence": [{"label": "Three-word phrases in common", "before": "", "after": pct(best, 0)},
                                       {"label": "Other claim", "before": "", "after": bid["claim_id"]}],
                          "other_claim": bid["claim_id"]})
    return out, notes


# ------------------------------------------------------------------ assemble
def figure_block(r):
    if r is None:
        return None
    c = r.get("costs") or {}
    return {"claim_id": r["claim_id"], "submission_date": r.get("submission_date"), "version": r.get("version"),
            "agent": agent_of(r), "scheme": r.get("scheme"), "rd_intensity": r.get("rd_intensity"),
            "total_relevant_expenditure": r.get("total_relevant_expenditure"), "turnover": r.get("turnover"),
            "total_qualifying_expenditure": qe(r), "claimed_benefit": benefit(r),
            "costs": {k: c.get(k) or 0 for k in COST_LINES},
            "staff_listed": len(r.get("staff") or []) if r.get("staff") is not None else None,
            "staff_implied": round(implied_staff(r)) if r.get("staff") else None,
            "projects": [p.get("project_name") or "" for p in r.get("projects") or []],
            "project_spend": r.get("project_spend")}


def basis(c):
    """Clauses about the same money share a basis, so the draft's total impact does not count it twice."""
    if c["rule"] in ("R2", "S4", "S3", "R6"):
        return "cat:" + ("staffing_costs" if c["rule"] in ("S3", "R6") else c["field"])
    return c["rule"] + ":" + c["field"]


def build_draft(ctx, r, earlier, report_ids):
    cfg = ctx.cfg
    clauses, notes = [], []
    if earlier is not None:
        a, b = compare_rules(ctx, earlier, r)
        clauses += a
        notes += b
    a, b = single_rules(ctx, r)
    clauses += a
    notes += b
    for c in clauses:
        if c["status"] == "suggested" and c.get("decrease") and cfg["letter"].get("decreases_as_near_miss", True):
            c["status"] = "near_miss"
            c["shortfall"] = "the figure went down: offered for your judgement rather than suggested"
    # R6 asks the sharper staff-cost question (it knows the staff list): drop R2's generic one on the same line
    if any(c["id"] == "R6:staffing_costs" for c in clauses):
        clauses = [c for c in clauses if c["id"] != "R2:staffing_costs"]
    # one clause per id (a rule may meet the same field twice through different routes)
    seen, uniq = set(), []
    for c in clauses:
        if c["id"] not in seen:
            seen.add(c["id"])
            uniq.append(c)
    key = lambda c: (-(abs(c["impact_gbp"]) if c["impact_gbp"] is not None else -1), c["rule"], c["field"])  # noqa: E731
    sug = sorted([c for c in uniq if c["status"] == "suggested"], key=key)
    near = sorted([c for c in uniq if c["status"] == "near_miss"], key=key)
    cap = cfg["letter"].get("max_suggested", 5)
    for k, c in enumerate(sug):
        c["ticked"] = k < cap
        if k >= cap:
            c["over_cap"] = True
    for c in near:
        c["ticked"] = False
    ordered = sug + near
    if not ordered:
        return None, notes
    # total impact: suggested clauses, one per basis (largest), R1 only if nothing more specific covers the money
    per = {}
    for c in sug:
        if c["impact_gbp"] is None:
            continue
        b = basis(c)
        per[b] = max(per.get(b, 0), abs(c["impact_gbp"]))
    if "R1:total_qualifying_expenditure" in per and any(k.startswith("cat:") or k.startswith("R5:") for k in per):
        per.pop("R1:total_qualifying_expenditure")
    total = sum(per.values())
    l = cfg["letter"]
    draft = {
        "claim_id": r["claim_id"], "earlier_claim_id": earlier["claim_id"] if earlier else None,
        "company": r.get("company_name"), "company_number": r.get("company_number"), "utr": r.get("utr"),
        "period": fmt_period(r), "period_start": r.get("accounting_period_start"), "period_end": r.get("accounting_period_end"),
        "agent": agent_of(r), "agent_id": r.get("agent_id"), "submission_date": r.get("submission_date"),
        "version": r.get("version"), "sector": r.get("sector"),
        "figures": {"before": figure_block(earlier), "after": figure_block(r)},
        "clauses": ordered, "internal_notes": notes,
        "impact_gbp": round(total), "n_suggested": len(sug), "n_near_miss": len(near),
        "opening": l["opening"], "closing": l["closing"], "salutation": l.get("salutation", ""),
        "sign_off": l.get("sign_off", ""), "signatory": l.get("signatory", ""),
        "links": {"change_report": r["claim_id"] in report_ids},
    }
    draft["draft_hash"] = hashlib.sha1(json.dumps([[c["id"], c["status"], c["text"]] for c in ordered]
                                                  + [l["opening"], l["closing"]], ensure_ascii=False).encode()).hexdigest()[:12]
    return draft, notes


def load_cfg(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def run(cfg, records, report_ids=frozenset(), only=None):
    ctx = Ctx(cfg, records)
    prev = earlier_of(records)
    drafts, index = {}, []
    for r in records:
        cid = r["claim_id"]
        if only and cid not in only:
            continue
        d, notes = build_draft(ctx, r, prev.get(cid), report_ids)
        if d:
            drafts[cid] = d
        rules = defaultdict(lambda: {"suggested": 0, "near_miss": 0})
        for c in (d or {}).get("clauses", []):
            rules[c["rule"]][c["status"]] += 1
        index.append({"claim_id": cid, "earlier_claim_id": prev[cid]["claim_id"] if prev.get(cid) else None,
                      "company": r.get("company_name"), "draft": bool(d),
                      "impact_gbp": d["impact_gbp"] if d else 0,
                      "n_suggested": d["n_suggested"] if d else 0, "n_near_miss": d["n_near_miss"] if d else 0,
                      "rules": dict(rules), "internal_notes": [n["rule"] for n in ((d or {}).get("internal_notes") or notes)]})
    return drafts, index


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--claims", default=str(CLAIMS))
    ap.add_argument("--rules", default=str(HERE / "rules.toml"))
    ap.add_argument("--claim", help="only write drafts for these claim ids (comma-separated)")
    ap.add_argument("--out", default=str(HERE / "drafts"))
    args = ap.parse_args()
    t0 = time.perf_counter()
    cfg = load_cfg(args.rules)
    records = crfig.load(args.claims)
    report_dir = ROOT / "changereport" / "reports"
    report_ids = frozenset(p.stem for p in report_dir.glob("*.json")) if report_dir.exists() else frozenset()
    only = set(args.claim.split(",")) if args.claim else None
    drafts, index = run(cfg, records, report_ids, only)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if not only:
        for p in out.glob("*.json"):
            if p.stem not in drafts:
                p.unlink()  # a submission that no longer has anything to ask
    for cid, d in drafts.items():
        (out / f"{cid}.json").write_text(json.dumps(d, indent=1, ensure_ascii=False))
    if not only:
        index.sort(key=lambda x: (-x["impact_gbp"], x["claim_id"]))
        (HERE / "index.json").write_text(json.dumps({"generated": date.today().isoformat(), "submissions": len(records),
                                                     "drafts": len(drafts), "rules_file": Path(args.rules).name,
                                                     "items": index}, indent=1, ensure_ascii=False))
    dt = time.perf_counter() - t0
    n_sug = sum(1 for d in drafts.values() if d["n_suggested"])
    print(f"{len(records)} submissions -> {len(drafts)} drafts ({n_sug} with a suggested clause) in {dt:.2f}s "
          f"({1000 * dt / max(1, len(records)):.1f} ms per submission)", file=sys.stderr)


if __name__ == "__main__":
    main()

# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "scikit-learn>=1.5", "numpy>=1.26"]
# ///
"""Engineered features for the AIF dataset (cohort 1 + cohort 2).

Outputs (data/aif_cohort/):
  features_claims.csv   one row per claim (all 111): figures, text style, cross-claim similarity
  features_pairs.csv    one row per resubmission (50): deltas vs the superseded claim, text change,
                        text<->figure coherence; joined with the ground-truth labels for convenience
                        (label columns are prefixed `y_` so they are easy to drop before modelling)

Features never read ground truth except the `y_` columns. Agent-level priors are out-of-fold
(leave-one-claim-out), so they do not leak a claim's own label.

Usage: uv run scripts/aif_cohort/features.py [--no-embeddings]
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

sys.path.insert(0, str(Path(__file__).parent))
from common import OUT, TEXT_COLUMNS, COST_COLUMNS, load_env  # noqa: E402

LONG = TEXT_COLUMNS[2:]
BUZZ = r"\b(innovative|innovation|cutting[- ]edge|state[- ]of[- ]the[- ]art|novel|bespoke|seamless|seamlessly|" \
       r"world[- ]class|industry[- ]leading|ground[- ]?breaking|revolutionary|leverag\w+|robust|scalable|" \
       r"ai[- ]powered|proprietary|next[- ]generation|best[- ]in[- ]class|appreciable advance|unique)\b"
COMMERCIAL = r"\b(budget|timescale|time ?frame|deadline|customer|customers|market|commercial|adoption|adopt|" \
             r"user experience|usability|intuitive|cost[- ]effective|revenue|subscription|sales|clients?)\b"
INEXPERIENCE = r"\b(our team had|had not previously|limited (prior )?experience|new to (us|the company|the business)|" \
               r"never (done|built|used))\b"
HEDGE_GOOD = r"\b(baseline|hypothes\w+|iteration|failed|failure|rejected|benchmark|p99|latency|recall|accuracy|" \
             r"tolerance|yield|throughput|literature|published|paper)\b"
DATE = r"\b(\d{1,2} (January|February|March|April|May|June|July|August|September|October|November|December) \d{4}|" \
       r"(January|February|March|April|May|June|July|August|September|October|November|December) \d{4}|Q[1-4] \d{4})\b"
NUM = r"\b\d+(\.\d+)?\s?(%|ms|s|µm|um|mm|nm|°C|kg|GB|TB|x|×|kW|MW|V|A|h|hours|days|weeks)?\b"

# category -> words a narrative would use if that category genuinely grew
CAT_WORDS = {
    "staffing_costs": r"\b(engineer\w*|scientist\w*|team|developer\w*|staff|hire\w*|recruit\w*|workstream\w*)\b",
    "externally_provided_workers": r"\b(contractor\w*|agency|freelance\w*|contract (developer|engineer|staff)\w*|externally provided)\b",
    "contracted_out_rd": r"\b(subcontract\w*|universit\w+|laborator\w+|third[- ]party (lab|research)|external partner)\b",
    "consumables": r"\b(material\w*|consumable\w*|reagent\w*|sample\w*|prototype\w*|batch\w*|feedstock|powder)\b",
    "software": r"\b(licen[cs]e\w*|software tool\w*|simulation|toolchain|IDE|package\w*)\b",
    "cloud_computing": r"\b(cloud|gpu\w*|compute|training run\w*|cluster\w*|instance\w*|storage|dataset\w*|data licen\w+)\b",
    "other_costs": r"\b(equipment|rig|apparatus|tooling)\b",
}


def count(pattern, text):
    return len(re.findall(pattern, text, flags=re.I))


def claim_text(projects, fields=TEXT_COLUMNS):
    return "\n".join(str(p.get(f, "")) for p in projects for f in fields)


def style_features(projects):
    t = claim_text(projects, LONG)
    n = max(1, len(re.findall(r"\w+", t)))
    per_k = lambda c: 1000 * c / n  # noqa: E731
    sents = [s for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]
    return {
        "text_words": n, "words_per_project": n / max(1, len(projects)),
        "mean_sentence_words": n / max(1, len(sents)),
        "buzz_per_k": per_k(count(BUZZ, t)), "commercial_per_k": per_k(count(COMMERCIAL, t)),
        "inexperience_per_k": per_k(count(INEXPERIENCE, t)), "rigour_per_k": per_k(count(HEDGE_GOOD, t)),
        "dates_per_k": per_k(count(DATE, t)), "numbers_per_k": per_k(count(NUM, t)),
        "specificity": per_k(count(DATE, t) + count(NUM, t) + count(HEDGE_GOOD, t)) - per_k(count(BUZZ, t)),
        "market_baseline": int(bool(re.search(r"no (existing |comparable |commercially available )?(solution|product|platform)"
                                              r".{0,40}(market|industry|available)", claim_text(projects, ["knowledge_at_start"]), re.I))),
    }


def embed(texts, cache_path):
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    todo = [t for t in dict.fromkeys(texts) if t not in cache]
    load_env()
    base = os.environ["LITELLM_PROXY_API_BASE"].rstrip("/")
    for i in range(0, len(todo), 64):
        batch = todo[i:i + 64]
        req = urllib.request.Request(base + "/v1/embeddings", data=json.dumps(
            {"model": "openai/text-embedding-3-small", "input": batch}).encode(), headers={
            "Authorization": "Bearer " + os.environ["LITELLM_PROXY_API_KEY"], "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.load(r)["data"]
        for t, d in zip(batch, data):
            cache[t] = d["embedding"]
    cache_path.write_text(json.dumps(cache))
    return np.array([cache[t] for t in texts])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-embeddings", action="store_true")
    args = ap.parse_args()

    recs = [json.loads(l) for l in (OUT / "claims.jsonl").read_text().splitlines()]
    truth = pd.read_csv(OUT / "ground_truth.csv").set_index("claim_id")
    by_id = {r["claim_id"]: r for r in recs}
    ids = [r["claim_id"] for r in recs]
    texts = [claim_text(r["projects"]) for r in recs]

    # ---------------- per-claim
    tfidf = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True, stop_words="english")
    X = tfidf.fit_transform(texts)
    S = cosine_similarity(X)
    np.fill_diagonal(S, 0)
    # exclude a claim's own family (its original/resubmission and their wording variants) from
    # "cross-claim" similarity: those are the same claim, not a suspicious match with another claimant
    base = {r["claim_id"]: r.get("variant_of") or r["claim_id"] for r in recs}
    fam_key = {}
    for r in recs:
        root = base.get(r.get("supersedes") or "", None) or base[r["claim_id"]]
        fam_key[r["claim_id"]] = root
    fam = {c: {d for d in ids if fam_key[d] == fam_key[c]} - {c} for c in ids}
    partner = {c: next(iter(fam[c]), None) for c in ids}
    idx = {c: i for i, c in enumerate(ids)}
    agent_of = {r["claim_id"]: (r.get("agent_id") or r.get("agent_firm") or "") for r in recs}

    rows = []
    for r in recs:
        i, cid = idx[r["claim_id"]], r["claim_id"]
        costs = {k: float(r["costs"].get(k, 0) or 0) for k in COST_COLUMNS}
        qe = sum(costs.values()) or 1
        sims = S[i].copy()
        for d in fam[cid]:
            sims[idx[d]] = 0
        same_agent = [idx[c] for c in ids if c != cid and c not in fam[cid] and agent_of[c] == agent_of[cid] and agent_of[cid]]
        other_agent = [j for j in range(len(ids)) if ids[j] != cid and j not in same_agent and ids[j] not in fam[cid]]
        # within-claim boilerplate: similarity between the claim's own projects
        P = [claim_text([p], LONG) for p in r["projects"]]
        intra = 0.0
        if len(P) > 1:
            pm = cosine_similarity(tfidf.transform(P))
            intra = float(pm[np.triu_indices(len(P), 1)].mean())
        staff = r.get("staff") or []
        pcts = [s["rd_pct"] for s in staff]
        rows.append({
            "claim_id": cid, "cohort": r.get("cohort"), "version": r.get("version", 1),
            "variant_of": r.get("variant_of") or cid, "variant": r.get("variant", 1),
            "is_resubmission": int(bool(r.get("supersedes"))),
            "agent_id": agent_of[cid], "sector": r.get("sector", ""), "focus_sector": int(bool(r.get("focus_sector"))),
            "size": r.get("size", ""), "headcount": r.get("headcount"), "turnover": r.get("turnover"),
            "loss_making": int((r.get("trading_profit_loss") or 0) < 0), "scheme": r.get("scheme"),
            "qe": qe, "log_qe": np.log10(qe), "claimed_benefit": r.get("claimed_benefit"),
            "benefit_to_qe": (r.get("claimed_benefit") or 0) / qe,
            "rd_intensity": r.get("rd_intensity"),
            "rd_intensity_margin_over_30": (r.get("rd_intensity") - .30) if r.get("rd_intensity") is not None else None,
            "qe_per_head": qe / r["headcount"] if r.get("headcount") else None,
            "qe_to_turnover": qe / r["turnover"] if r.get("turnover") else None,
            **{f"share_{k}": v / qe for k, v in costs.items()},
            "n_cost_categories": sum(v > 0 for v in costs.values()),
            "n_projects": len(r["projects"]),
            "staff_rd_pct_mean": np.mean(pcts) if pcts else None, "staff_rd_pct_max": max(pcts) if pcts else None,
            "staff_rd_pct_share_ge_80": np.mean([p >= .8 for p in pcts]) if pcts else None,
            "first_time_claimant": int(bool(r.get("first_time_claimant"))),
            "contingent_fee": int("contingent" in str(r.get("fee_basis", ""))),
            "fee_pct": float(re.search(r"(\d+)%", str(r.get("fee_basis", ""))).group(1)) if re.search(r"(\d+)%", str(r.get("fee_basis", ""))) else 0,
            **style_features(r["projects"]),
            "intra_claim_project_similarity": intra,
            "max_sim_any_other_claim": float(sims.max()),
            "max_sim_same_agent": float(S[i, same_agent].max()) if same_agent else 0.0,
            "mean_sim_same_agent": float(S[i, same_agent].mean()) if same_agent else 0.0,
            "mean_sim_other_agents": float(S[i, other_agent].mean()) if other_agent else 0.0,
        })
    fc = pd.DataFrame(rows)
    fc["agent_style_lift"] = fc["mean_sim_same_agent"] - fc["mean_sim_other_agents"]
    fc["agent_n_claims"] = fc.groupby("agent_id")["claim_id"].transform("count")

    # out-of-fold agent prior: mean buzz / specificity of the agent's OTHER claims (no labels used)
    for col in ["buzz_per_k", "specificity", "staff_rd_pct_mean"]:
        g = fc.groupby("agent_id")[col]
        s, n = g.transform("sum"), g.transform("count")
        fc[f"agent_oof_mean_{col}"] = np.where(n > 1, (s - fc[col].fillna(0)) / (n - 1).clip(lower=1), np.nan)
    fc.to_csv(OUT / "features_claims.csv", index=False)

    # ---------------- per resubmission pair
    emb = None
    if not args.no_embeddings:
        emb_texts = []
        for r in recs:
            if r.get("supersedes"):
                o = by_id[r["supersedes"]]
                for f in LONG:
                    emb_texts += [claim_text(o["projects"], [f]), claim_text(r["projects"], [f])]
        emb = dict(zip(emb_texts, embed(emb_texts, OUT / "embeddings_cache.json")))

    fci = fc.set_index("claim_id")
    pairs = []
    for r in recs:
        if not r.get("supersedes"):
            continue
        o = by_id[r["supersedes"]]
        a, b = fci.loc[o["claim_id"]], fci.loc[r["claim_id"]]
        oc = {k: float(o["costs"].get(k, 0) or 0) for k in COST_COLUMNS}
        rc = {k: float(r["costs"].get(k, 0) or 0) for k in COST_COLUMNS}
        oq, rq = sum(oc.values()), sum(rc.values())
        to, tr = claim_text(o["projects"]), claim_text(r["projects"])
        v = tfidf.transform([to, tr])
        row = {
            "claim_id": r["claim_id"], "supersedes": o["claim_id"],
            "days_between_filings": (pd.Timestamp(r["submission_date"]) - pd.Timestamp(o["submission_date"])).days,
            "days_before_amendment_deadline": r.get("days_before_amendment_deadline"),
            "agent_changed": int(r.get("agent_id") != o.get("agent_id")),
            "previous_agent_listed": int(o.get("agent_id") in (r.get("agents_listed") or [])),
            "repayment_account_changed": int(bool(r.get("repayment_account_changed"))),
            "new_agent_contingent_fee": b["contingent_fee"], "fee_pct_change": b["fee_pct"] - a["fee_pct"],
            "qe_change_pct": 100 * (rq / oq - 1), "benefit_change_pct": 100 * (r["claimed_benefit"] / max(1, o["claimed_benefit"]) - 1),
            "abs_qe_change_pct": abs(100 * (rq / oq - 1)),
            "scheme_changed": int(r["scheme"] != o["scheme"]),
            "intensity_change": (r.get("rd_intensity") or 0) - (o.get("rd_intensity") or 0),
            "crossed_eris_threshold": int((o.get("rd_intensity") or 0) < .30 <= (r.get("rd_intensity") or 0)),
            "denominator_change_pct": 100 * (r["total_relevant_expenditure"] / o["total_relevant_expenditure"] - 1),
            "turnover_unchanged_but_qe_up": int(r.get("turnover") == o.get("turnover") and rq > oq * 1.15),
            "n_projects_change": len(r["projects"]) - len(o["projects"]),
            "categories_from_zero": sum(oc[k] == 0 and rc[k] > 0 for k in COST_COLUMNS),
            "categories_to_zero_or_down": sum(rc[k] < oc[k] for k in COST_COLUMNS),
            "cost_mix_js_distance": js(list(oc.values()), list(rc.values())),
            "staff_rd_pct_mean_change": (b["staff_rd_pct_mean"] or 0) - (a["staff_rd_pct_mean"] or 0),
            **{f"delta_pct_{k}": (100 * (rc[k] / oc[k] - 1) if oc[k] else (100.0 if rc[k] else 0.0)) for k in COST_COLUMNS},
            # text change
            "tfidf_cosine": float(cosine_similarity(v[0], v[1])[0, 0]),
            "shingle_jaccard": jaccard(to, tr),
            "text_words_change_pct": 100 * (b["text_words"] / max(1, a["text_words"]) - 1),
            **{f"{k}_change": b[k] - a[k] for k in ["buzz_per_k", "commercial_per_k", "rigour_per_k", "dates_per_k",
                                                     "numbers_per_k", "specificity", "market_baseline"]},
            "new_vocab_share": new_vocab(to, tr),
        }
        for f in LONG:
            fo, fr = claim_text(o["projects"], [f]), claim_text(r["projects"], [f])
            row[f"jaccard_{f}"] = jaccard(fo, fr)
            if emb is not None:
                row[f"emb_cos_{f}"] = float(cosine_similarity([emb[fo]], [emb[fr]])[0, 0])
        if emb is not None:
            row["emb_cos_mean"] = float(np.mean([row[f"emb_cos_{f}"] for f in LONG]))
        # coherence: for each category that grew by >10%, did the narrative gain matching vocabulary?
        support, grown = [], []
        for k in COST_COLUMNS:
            if rc[k] > oc[k] * 1.10 + 1000:
                grown.append(k)
                support.append(count(CAT_WORDS[k], tr) - count(CAT_WORDS[k], to))
        row["n_categories_grown"] = len(grown)
        row["min_text_support_for_growth"] = min(support) if support else 0
        row["mean_text_support_for_growth"] = float(np.mean(support)) if support else 0
        text_change = 1 - row["shingle_jaccard"]
        row["unexplained_uplift"] = max(0.0, row["qe_change_pct"]) / (1 + 100 * text_change) if rq > oq else 0.0
        row["uplift_vs_specificity"] = max(0.0, row["qe_change_pct"]) * (-min(0.0, row["specificity_change"]))
        # labels (drop before modelling)
        t = truth.loc[r["claim_id"]]
        row.update({"y_revision_type": t.get("revision_type"), "y_revision_class": t.get("revision_class"),
                    "y_label": t.get("label"), "y_engineered_illegitimate": t.get("engineered_illegitimate"),
                    "y_benefit_overclaim": t.get("benefit_overclaim")})
        pairs.append(row)
    pd.DataFrame(pairs).to_csv(OUT / "features_pairs.csv", index=False)
    print(f"features_claims.csv: {fc.shape}, features_pairs.csv: {len(pairs)} x {len(pairs[0])}")


def js(p, q):
    p, q = np.array(p, float) + 1e-9, np.array(q, float) + 1e-9
    p, q = p / p.sum(), q / q.sum()
    m = (p + q) / 2
    kl = lambda x, y: float(np.sum(x * np.log2(x / y)))  # noqa: E731
    return float(np.sqrt((kl(p, m) + kl(q, m)) / 2))


def shingles(t, k=3):
    w = re.findall(r"\w+", t.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def jaccard(a, b):
    a, b = shingles(a), shingles(b)
    return len(a & b) / max(1, len(a | b))


def new_vocab(a, b):
    va, vb = set(re.findall(r"[a-z]{4,}", a.lower())), set(re.findall(r"[a-z]{4,}", b.lower()))
    return len(vb - va) / max(1, len(vb))


if __name__ == "__main__":
    main()

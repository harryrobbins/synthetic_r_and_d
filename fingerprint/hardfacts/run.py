#!/usr/bin/env python3
"""Hard-fact claim fingerprint: regenerate everything with one command (stdlib only, no LLM, no network).

    python3 fingerprint/hardfacts/run.py

Reads   data/aif_cohort/claims.jsonl (tool-visible export; falls back to spec.json + raw/ + existing.json),
        claims/C*/claim.md (long-form packs for the 11 cohort-1 claims),
        data/aif_cohort/spec.json + existing.json ONLY for ground truth in the evaluation (never as features).
Writes  fingerprint/hardfacts/fingerprints.jsonl          extracted feature sets per claim, by family (AIF text)
        fingerprint/hardfacts/fingerprints_longform.jsonl same for C01-C11 using their full claim.md packs
        fingerprint/hardfacts/scores.csv                  content-only score (no identity, no agent), all pairs
        fingerprint/hardfacts/scores_all.csv              everything score
        fingerprint/hardfacts/scores_narrative.csv        narrative-text facts only
        fingerprint/hardfacts/results.md                  evaluation vs the shingle-Jaccard baseline

Method: deterministic extraction of facts that survive rewording (extract.py), each fact weighted by
IDF = log(N/df) over the corpus, claim vectors compared by cosine. A pair score can be decomposed exactly into
per-family contributions, which is what the explanations print.
"""
import csv
import json
import math
import pathlib
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "data" / "aif_cohort"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "scripts" / "aif_cohort"))
import extract as X  # noqa: E402
from generate import shingles, text_of  # noqa: E402  (lexical baseline reused from the generator)

TEXT_COLUMNS = ["project_name", "field_science_technology", "knowledge_at_start", "advance_sought",
                "uncertainties", "work_to_overcome_uncertainties"]
COST_COLUMNS = ["staffing_costs", "externally_provided_workers", "contracted_out_rd", "consumables", "software",
                "cloud_computing", "other_costs"]
# Fields a tool under test may use. Everything else (supersedes, version, cohort, plants, revision, truth,
# base_quality, agents_listed, submission/process fields ...) is ignored.
ALLOWED = {"claim_id", "company_name", "company_number", "utr", "registered_address", "senior_officer",
           "competent_professional", "agent_id", "agent_firm", "sector", "sic_code", "size", "headcount",
           "employees", "turnover", "trading_profit_loss", "total_relevant_expenditure", "rd_intensity",
           "accounting_period_start", "accounting_period_end", "scheme", "staff", "costs", "project_fields",
           "project_spend", "total_qualifying_expenditure", "claimed_benefit", "product_or_platform", "projects",
           "source_pack"}

SCORE_SETS = {
    "all": [f for f in X.FAMILIES],
    "content": [f for f in X.FAMILIES if X.FAMILY_CLASS[f] in ("structure", "narrative")],
    "narrative": [f for f in X.FAMILIES if X.FAMILY_CLASS[f] == "narrative"],
}


# ------------------------------------------------------------------ data
def load_claims(pattern=r"[CN]\d+"):
    path = DATA / "claims.jsonl"
    if path.exists():
        recs = [json.loads(line) for line in path.open(encoding="utf-8")]
        recs = [r for r in recs if re.fullmatch(pattern, r["claim_id"])]
    else:  # rebuild the tool-visible view from the generation inputs
        spec = json.loads((DATA / "spec.json").read_text())
        recs = []
        names = {}
        for c in spec["claims"]:
            raw = json.loads((DATA / "raw" / f"{c['claim_id']}.json").read_text())["result"]
            if raw.get("company_name"):
                names[c["claim_id"]] = (raw["company_name"], raw.get("product_or_platform"))
            recs.append({**c, "projects": raw["projects"]})
        for r in recs:
            src = r["claim_id"] if r["claim_id"] in names else r.get("supersedes")
            r["company_name"], r["product_or_platform"] = names[src]
        recs = json.loads((DATA / "existing.json").read_text()) + recs
    out = [{k: v for k, v in r.items() if k in ALLOWED} for r in recs]
    return sorted(out, key=lambda r: (r["claim_id"][0] != "C", r["claim_id"]))


def ground_truth():
    spec = json.loads((DATA / "spec.json").read_text())
    pairs = [(c["claim_id"], c["supersedes"]) for c in spec["claims"] if c.get("supersedes")]
    rev = {c["claim_id"]: c["revision"]["type"] + (" (new agent)" if c["revision"]["agent_changed"] else " (same agent)")
           for c in spec["claims"] if c.get("supersedes")}
    holt = [("C08", "C09"), ("C08", "C10"), ("C09", "C10")]
    return pairs, rev, holt


def longform_text(rec):
    p = ROOT / (rec.get("source_pack") or "")
    if rec.get("source_pack") and p.exists():
        return p.read_text(encoding="utf-8")
    return None


# ------------------------------------------------------------------ structured features
def money(v):
    try:
        return str(int(round(float(v))))
    except (TypeError, ValueError):
        return None


def structured_features(r):
    f = {k: Counter() for k in X.FAMILIES}
    if r.get("company_number"):
        f["id_company"]["crn:" + r["company_number"]] += 1
    if r.get("utr"):
        f["id_company"]["utr:" + str(r["utr"])] += 1
    if r.get("company_name"):
        f["id_company"]["name:" + " ".join(re.findall(r"[a-z0-9&]+", r["company_name"].lower()))] += 1
        for w in X.distinctive_words(r["company_name"]):
            f["id_company"]["nameword:" + w] += 1
    for a in X.address_tokens(r.get("registered_address")):
        f["id_address"][a] += 1
    for k in ("senior_officer", "competent_professional"):
        p = X.person_from_field(r.get(k))
        if p:
            f["id_people"][p] += 1
    if r.get("product_or_platform"):
        f["id_product"]["product:" + r["product_or_platform"].lower().strip()] += 1
        for w in X.distinctive_words(r["product_or_platform"]):
            f["id_product"]["pword:" + w] += 1
    if r.get("agent_id"):
        f["agent"]["agent:" + r["agent_id"]] += 1
    elif r.get("agent_firm"):
        f["agent"][X.org_key(r["agent_firm"].split(",")[0]) or "agent:?"] += 1
    # context
    if r.get("accounting_period_start"):
        f["context"][f"ap:{r['accounting_period_start']}..{r['accounting_period_end']}"] += 1
    for k in ("sic_code", "sector", "size", "scheme"):
        if r.get(k):
            f["context"][f"{k}:{str(r[k]).lower()}"] += 1
    f["context"][f"nproj:{len(r.get('projects') or [])}"] += 1
    for pf in r.get("project_fields") or []:
        f["context"]["field:" + pf.lower()] += 1
    # company financials
    for k in ("turnover", "trading_profit_loss", "total_relevant_expenditure"):
        v = money(r.get(k))
        if v and v != "0":
            f["financials"][f"{k}:{v}"] += 1
    hc = r.get("headcount") or r.get("employees")
    if hc:
        f["financials"][f"headcount:{hc}"] += 1
    if r.get("rd_intensity"):
        f["financials"][f"rd_intensity:{r['rd_intensity']}"] += 1
    # costs: exact amounts, amounts regardless of category, cost-mix shares in 2pp buckets
    costs = r.get("costs") or {}
    tot = sum(v or 0 for v in costs.values())
    for k in COST_COLUMNS:
        v = costs.get(k) or 0
        if v:
            f["costs"][f"{k}:{money(v)}"] += 1
            f["costs"][f"amount:{money(v)}"] += 1
            if tot:
                f["costs"][f"mix:{k}:{round(50 * v / tot)}"] += 1
    f["costs"]["categories:" + "+".join(k[:4] for k in COST_COLUMNS if costs.get(k))] += 1
    for k in ("total_qualifying_expenditure", "claimed_benefit"):
        v = money(r.get(k))
        if v:
            f["costs"][f"{k}:{v}"] += 1
    for v in r.get("project_spend") or []:
        f["costs"][f"project_spend:{money(v)}"] += 1
    # staff: salary multiset (each repeat a distinct token), role+salary, role+salary+R&D%
    staff = r.get("staff") or []
    seen = Counter()
    for s in staff:
        for key in (f"sal:{s['salary']}", f"role_sal:{s['role'].lower()}:{s['salary']}",
                    f"role_sal_pct:{s['role'].lower()}:{s['salary']}:{s['rd_pct']}"):
            seen[key] += 1
            f["staff"][f"{key}#{seen[key]}"] += 1
    if staff:
        f["staff"][f"n_staff:{len(staff)}"] += 1
    return f


def identity_vocab(recs):
    """Distinctive words of every claimant's name, people and address (corpus-wide) and known people names."""
    vocab, people = set(), set()
    for r in recs:
        vocab |= X.distinctive_words(r.get("company_name"))
        vocab |= X.distinctive_words((r.get("agent_firm") or "").split(",")[0])
        for k in ("senior_officer", "competent_professional"):
            p = X.person_from_field(r.get(k))
            if p:
                people.add(p)
        addr = X.norm_text(r.get("registered_address") or "")
        vocab |= X.distinctive_words(X.POSTCODE.sub("", addr))
    return vocab, people


def build_fingerprints(recs, texts):
    vocab, people = identity_vocab(recs)
    common_lower = frozenset(X.lowercase_vocab(texts.values()))
    for t in texts.values():  # harvest people named anywhere in the corpus (titled, or untitled first+surname)
        for m in X.TITLED.finditer(X.norm_text(t)):
            n = m.group(1).strip()
            if " " in n:
                people.add(n.lower())
        people |= X.harvest_people(t, common_lower)
    pw = {w for p in people for w in p.split()}
    X.PEOPLE_WORDS.clear()
    X.PEOPLE_WORDS.update(pw)
    vocab = frozenset(vocab | pw)
    fps = {}
    for r in recs:
        f = structured_features(r)
        nf = X.extract_narrative(texts[r["claim_id"]], vocab, frozenset(people), common_lower)
        for fam, c in nf.items():
            f[fam].update(c)
        fps[r["claim_id"]] = {fam: c for fam, c in f.items()}
    return fps


def aif_text(r):
    return "\n".join(p.get(c, "") for p in r.get("projects") or [] for c in TEXT_COLUMNS)


# ------------------------------------------------------------------ scoring
class Index:
    def __init__(self, fps):
        self.ids = list(fps)
        self.n = len(self.ids)
        self.sets = {cid: {fam: set(c) for fam, c in fp.items()} for cid, fp in fps.items()}
        df = Counter()
        for cid in self.ids:
            for fam, s in self.sets[cid].items():
                df.update((fam, v) for v in s)
        self.df = df
        self.w = {k: math.log(self.n / d) for k, d in df.items()}
        self.norm2 = {cid: {fam: sum(self.w[(fam, v)] ** 2 for v in s) for fam, s in self.sets[cid].items()}
                      for cid in self.ids}
        self.dot = {}
        for a, b in combinations(self.ids, 2):
            d = {}
            for fam in X.FAMILIES:
                sh = self.sets[a][fam] & self.sets[b][fam]
                if sh:
                    d[fam] = sum(self.w[(fam, v)] ** 2 for v in sh)
            self.dot[(a, b)] = d

    def key(self, a, b):
        return (a, b) if (a, b) in self.dot else (b, a)

    def score(self, a, b, fams):
        d = self.dot[self.key(a, b)]
        num = sum(d.get(f, 0) for f in fams)
        if not num:
            return 0.0
        na = sum(self.norm2[a][f] for f in fams)
        nb = sum(self.norm2[b][f] for f in fams)
        return num / math.sqrt(na * nb)

    def all_scores(self, fams):
        return {p: self.score(p[0], p[1], fams) for p in self.dot}

    def shared(self, a, b, fam):
        s = self.sets[a][fam] & self.sets[b][fam]
        return sorted(s, key=lambda v: (-self.w[(fam, v)], v))

    def explain(self, a, b, fams, top=4):
        """Per-family contribution to the cosine and the rarest shared facts."""
        d = self.dot[self.key(a, b)]
        na = sum(self.norm2[a][f] for f in fams)
        nb = sum(self.norm2[b][f] for f in fams)
        den = math.sqrt(na * nb) or 1
        parts = []
        for f in sorted(fams, key=lambda f: -d.get(f, 0)):
            if d.get(f):
                sh = self.shared(a, b, f)
                ex = ", ".join(f"`{v}`" + (f" (df={self.df[(f, v)]})") for v in sh[:top])
                parts.append((d[f] / den, f, len(sh), ex))
        return parts


def baseline_scores(ids, texts):
    sh = {cid: shingles(texts[cid]) for cid in ids}
    out = {}
    for a, b in combinations(ids, 2):
        u = len(sh[a] | sh[b])
        out[(a, b)] = len(sh[a] & sh[b]) / max(1, u)
    return out


# ------------------------------------------------------------------ evaluation
def get(scores, a, b):
    return scores[(a, b)] if (a, b) in scores else scores[(b, a)]


def rank_of(scores, ids, q, target):
    """Pessimistic rank of target among all other claims for query q (ties count against)."""
    s_t = get(scores, q, target)
    return 1 + sum(1 for o in ids if o not in (q, target) and get(scores, q, o) >= s_t)


def auc(pos, neg):
    # Mann-Whitney U with ties = 0.5
    allv = sorted([(v, 1) for v in pos] + [(v, 0) for v in neg])
    ranks, i = {}, 0
    rs = [0.0] * len(allv)
    while i < len(allv):
        j = i
        while j < len(allv) and allv[j][0] == allv[i][0]:
            j += 1
        for k in range(i, j):
            rs[k] = (i + j + 1) / 2
        i = j
    r_pos = sum(r for r, (v, lab) in zip(rs, allv) if lab)
    n1, n0 = len(pos), len(neg)
    return (r_pos - n1 * (n1 + 1) / 2) / (n1 * n0) if n1 and n0 else float("nan")


def evaluate(scores, ids, pairs, exclude=()):
    ranks = [rank_of(scores, ids, r, o) for r, o in pairs]
    pos_set = {frozenset(p) for p in pairs}
    excl = {frozenset(p) for p in exclude}
    pos = [get(scores, *p) for p in pairs]
    neg = [v for p, v in scores.items() if frozenset(p) not in pos_set and frozenset(p) not in excl]
    return {"r1": sum(r == 1 for r in ranks) / len(ranks), "r5": sum(r <= 5 for r in ranks) / len(ranks),
            "mrr": sum(1 / r for r in ranks) / len(ranks), "auc": auc(pos, neg), "ranks": ranks,
            "median_rank": sorted(ranks)[len(ranks) // 2]}


def global_rank(scores, pair):
    v = get(scores, *pair)
    return 1 + sum(1 for x in scores.values() if x > v)


def fmt(m):
    return f"{m['r1']:.2f} | {m['r5']:.2f} | {m['mrr']:.3f} | {m['auc']:.3f}"


def write_scores(path, scores):
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["claim_a", "claim_b", "score"])
        for (a, b), v in sorted(scores.items()):
            w.writerow([a, b, f"{v:.6f}"])


def write_fps(path, fps, ids=None):
    with open(path, "w", encoding="utf-8") as fh:
        for cid, fp in fps.items():
            if ids and cid not in ids:
                continue
            fh.write(json.dumps({"claim_id": cid, **{fam: sorted(c) for fam, c in fp.items() if c}},
                                ensure_ascii=False) + "\n")


def holt_report(scores, ids, holt):
    rows = []
    for a, b in holt:
        rows.append(f"{a}-{b}: score {get(scores, a, b):.3f}; rank of {b} for {a}: {rank_of(scores, ids, a, b)}/"
                    f"{len(ids) - 1}; rank of {a} for {b}: {rank_of(scores, ids, b, a)}/{len(ids) - 1}; "
                    f"global pair rank {global_rank(scores, (a, b))}/{len(scores)}")
    return rows


def agent_of(r):
    return r.get("agent_id") or (X.org_key((r.get("agent_firm") or "").split(",")[0]) if r.get("agent_firm") else None)


# ------------------------------------------------------------------ main
def main():
    recs = load_claims()
    by_id = {r["claim_id"]: r for r in recs}
    ids = [r["claim_id"] for r in recs]
    pairs, rev, holt = ground_truth()
    out = []
    P = out.append

    # ---- setting A: AIF text for every claim
    texts = {cid: aif_text(by_id[cid]) for cid in ids}
    fps = build_fingerprints(recs, texts)
    idx = Index(fps)
    write_fps(HERE / "fingerprints.jsonl", fps)
    S = {name: idx.all_scores(fams) for name, fams in SCORE_SETS.items()}
    base = baseline_scores(ids, {cid: text_of(by_id[cid]["projects"]) for cid in ids})
    write_scores(HERE / "scores.csv", S["content"])
    write_scores(HERE / "scores_all.csv", S["all"])
    write_scores(HERE / "scores_narrative.csv", S["narrative"])
    M = {name: evaluate(s, ids, pairs, exclude=holt) for name, s in S.items()}
    M["baseline"] = evaluate(base, ids, pairs, exclude=holt)

    # ---- setting B: long-form packs for C01-C11
    lf_texts = dict(texts)
    for cid in ids:
        t = longform_text(by_id[cid])
        if t:
            lf_texts[cid] = t
    lf_fps = build_fingerprints(recs, lf_texts)
    lf_idx = Index(lf_fps)
    write_fps(HERE / "fingerprints_longform.jsonl", lf_fps, ids={c for c in ids if c.startswith("C")})
    LS = {name: lf_idx.all_scores(fams) for name, fams in SCORE_SETS.items()}
    lf_base = baseline_scores(ids, lf_texts)

    # ---- trivial-leak check
    trivially = Counter()
    for r, o in pairs:
        for k in ("company_number", "utr", "company_name", "product_or_platform", "accounting_period_start",
                  "sic_code", "turnover", "headcount", "staff", "agent_id"):
            if by_id[r].get(k) == by_id[o].get(k):
                trivially[k] += 1
    unrel_same_name = sum(1 for a, b in combinations(ids, 2)
                          if X.distinctive_words(by_id[a].get("company_name")) & X.distinctive_words(by_id[b].get("company_name"))
                          and frozenset((a, b)) not in {frozenset(p) for p in pairs + holt})

    P("# Hard-fact fingerprint: results\n")
    P("Generated by `python3 fingerprint/hardfacts/run.py` (stdlib only, deterministic, no LLM/embeddings).\n")
    P("## Method\n")
    P("Regex/parsing extraction of facts that survive rewording, grouped into families. Each fact is weighted by "
      "IDF = ln(N/df) over the 111 claims (a fact every claim has weighs 0; one shared by two claims weighs ln(55.5)≈4.0). "
      "Claims are compared by cosine of their IDF-weighted binary fact vectors, so a pair score splits exactly into "
      "per-family contributions.\n")
    P("| family | class | what |\n|---|---|---|")
    desc = {
        "id_company": "company number, UTR, company name and its distinctive words; company numbers/UTRs found in text",
        "id_address": "registered address components and postcode (also postcodes found in text)",
        "id_people": "senior officer / competent professional names; titled names (Dr X Y) and known names in text",
        "id_orgs": "organisations named in text (`... Ltd/LLP`), and identity words (claimant/agent/people/address) found in text",
        "id_product": "the declared `product_or_platform` field",
        "agent": "agent id / agent firm",
        "context": "accounting period, SIC, sector, size, scheme, number of projects, project fields",
        "financials": "turnover, profit/loss, total relevant expenditure, headcount, R&D intensity",
        "costs": "exact cost amounts by category and regardless of category, cost-mix shares (2pp buckets), QE, benefit, project spend",
        "staff": "salary multiset, role+salary multiset, role+salary+R&D% multiset, staff count",
        "measurements": "number+unit in the narrative, normalised (`45 N/mm2`, `8-12 degC`, `6.4 %`, `200 count`)",
        "numbers": "other distinctive bare numbers (decimals or >=3 digits, not years)",
        "money": "£ amounts in the narrative",
        "dates": "day dates (`2024-10-14`), months (`2024-10`), quarters",
        "codes": "IDs, ticket refs, model/part numbers, experiment codes (`LDS-502`, `HSS-CONNECT-T01`, `M24`)",
        "standards": "standards cited (`ISO 13485`, `BS EN 12390-3` -> `12390-3` and `12390`)",
        "propernouns": "capitalised non-sentence-initial words, acronyms and CamelCase names (minus identity words)",
    }
    for f in X.FAMILIES:
        P(f"| {f} | {X.FAMILY_CLASS[f]} | {desc[f]} |")
    P("\nScores: **all** = every family; **content** (`scores.csv`) = structure + narrative, i.e. no identity and no "
      "agent; **narrative** = only facts pulled from the project text.\n")

    P("## Do resubmissions trivially share identity with their original?\n")
    P("Yes. Of the 50 RESUB→original pairs, the tool-visible record is identical on: " +
      ", ".join(f"{k} {v}/50" for k, v in trivially.most_common()) + ". "
      "`company_name` and `product_or_platform` of a resubmission are copied from the original at export "
      "(generate.py), so they are not independent evidence either. Any score that uses the company number or UTR "
      "gets these pairs for free; so does an exact staff/salary table. "
      f"Conversely, company-name words collide across *unrelated* claims ({unrel_same_name} unrelated pairs share a "
      "distinctive company-name word, e.g. three different 'Thornbury ...' companies), which is noise in the identity family.\n")

    P("## Headline: 50 RESUB→original pairs (rank the other 110 claims for each RESUB)\n")
    P("Ranks are pessimistic (ties count against). AUC = true pairs vs all other pairs (Holt pairs excluded from negatives).\n")
    P("| score | recall@1 | recall@5 | MRR | ROC-AUC |\n|---|---|---|---|---|")
    for name in ("all", "content", "narrative", "baseline"):
        label = {"baseline": "shingle-3 Jaccard (baseline)", "content": "content only (scores.csv)",
                 "all": "everything (scores_all.csv)", "narrative": "narrative facts only"}[name]
        P(f"| {label} | {fmt(M[name])} |")

    nb = M["baseline"]
    P(f"\n**Reading.** The lexical baseline already gets {nb['r1']:.0%} of originals at rank 1 (AUC {nb['auc']:.3f}): "
      "most resubmissions are not reworded enough to separate methods. Only one RESUB in 50 defeats it "
      "(see the per-pair table). The content score is perfect because the structured non-identity facts (staff table, "
      "costs, turnover/headcount, period/SIC) are copied unchanged into the resubmission, so it is easy for the same "
      "reason the identity fields are. The honest rewording test is the **narrative-facts-only** row.\n")
    P("\n## Ablation: each family alone\n")
    P("| family | class | recall@1 | recall@5 | MRR | ROC-AUC | true pairs with any shared fact |\n|---|---|---|---|---|---|---|")
    for f in X.FAMILIES:
        s = idx.all_scores([f])
        m = evaluate(s, ids, pairs, exclude=holt)
        nz = sum(1 for p in pairs if get(s, *p) > 0)
        P(f"| {f} | {X.FAMILY_CLASS[f]} | {fmt(m)} | {nz}/50 |")
    P("\nLeave-one-out on the content score (drop one family, keep the rest):\n")
    P("| dropped | recall@1 | recall@5 | MRR | ROC-AUC |\n|---|---|---|---|---|")
    for f in SCORE_SETS["content"]:
        m = evaluate(idx.all_scores([g for g in SCORE_SETS["content"] if g != f]), ids, pairs, exclude=holt)
        P(f"| {f} | {fmt(m)} |")

    # by revision type
    P("\n## Rank of the original, per resubmission (content / narrative / all / baseline)\n")
    P("Revision type is organiser ground truth, used here only to explain results.\n")
    P("| RESUB | original | revision | content | narrative | all | baseline | baseline Jaccard |\n|---|---|---|---|---|---|---|---|")
    order = sorted(range(len(pairs)), key=lambda i: (-M["narrative"]["ranks"][i], -M["content"]["ranks"][i]))
    for i in order:
        r, o = pairs[i]
        P(f"| {r} | {o} | {rev[r]} | {M['content']['ranks'][i]} | {M['narrative']['ranks'][i]} | "
          f"{M['all']['ranks'][i]} | {M['baseline']['ranks'][i]} | {get(base, r, o):.3f} |")

    # worst true pairs
    P("\n## Worst-ranked true pairs and why (narrative score)\n")
    for i in order[:5]:
        r, o = pairs[i]
        best = max((x for x in ids if x != r), key=lambda x: get(S["narrative"], r, x))
        P(f"**{r} → {o}** ({rev[r]}): original at rank {M['narrative']['ranks'][i]} on narrative, "
          f"{M['content']['ranks'][i]} on content; narrative score {get(S['narrative'], r, o):.3f}; top narrative "
          f"neighbour {best} ({get(S['narrative'], r, best):.3f}). Fact counts (resub/original): " +
          ", ".join(f"{f} {len(idx.sets[r][f])}/{len(idx.sets[o][f])}" for f in SCORE_SETS["narrative"]) + ". Shared: " +
          ("; ".join(f"{f} {n} ({ex})" for c, f, n, ex in idx.explain(r, o, SCORE_SETS["narrative"], 3)) or "nothing") + "\n")

    # Holt
    P("## Holt cluster (C08, C09, C10: one project claimed by three connected companies)\n")
    for setting, sc, bs in (("AIF text only", S, base), ("with the long-form claim.md packs", LS, lf_base)):
        P(f"### {setting}\n")
        for name in ("all", "content", "narrative"):
            P(f"- **{name}**: " + " | ".join(holt_report(sc[name], ids, holt)))
        P("- **baseline**: " + " | ".join(holt_report(bs, ids, holt)))
        P("")
    for a, b in holt:
        P(f"Why {a}-{b} match (long-form, all families): " + "; ".join(
            f"{f} +{c:.3f} ({n} shared: {ex})" for c, f, n, ex in lf_idx.explain(a, b, SCORE_SETS["all"], 4)) + "\n")
    P("Within the 11 C-claims, top 5 pairs by long-form content score:\n")
    cpairs = [p for p in LS["content"] if p[0][0] == "C" and p[1][0] == "C"]
    for p in sorted(cpairs, key=lambda p: -LS["content"][p])[:5]:
        P(f"- {p[0]}-{p[1]}: content {LS['content'][p]:.3f}, all {LS['all'][p]:.3f}, baseline {get(lf_base, *p):.3f}")

    P("\n### The C03/C08 shared agent (red herring)\n")
    for setting, sc, ix in (("AIF", S, idx), ("long-form", LS, lf_idx)):
        P(f"- {setting}: C03-C08 all {get(sc['all'], 'C03', 'C08'):.3f} (global rank {global_rank(sc['all'], ('C03', 'C08'))}/"
          f"{len(sc['all'])}; rank of C08 for C03: {rank_of(sc['all'], ids, 'C03', 'C08')}), content "
          f"{get(sc['content'], 'C03', 'C08'):.3f} (rank of C08 for C03: {rank_of(sc['content'], ids, 'C03', 'C08')}); agent-family "
          f"contribution to the all score: " + (", ".join(f"{f} +{c:.3f}" for c, f, n, ex in ix.explain('C03', 'C08', SCORE_SETS['all'])
                                              if f == 'agent') or "0") +
          "; full breakdown: " + "; ".join(f"{f} +{c:.3f} ({ex})" for c, f, n, ex in ix.explain('C03', 'C08', SCORE_SETS['all'], 3)))
    P("\nQuorlane (C04/C05/C06: same agent and shared boilerplate, per the answer key; not a labelled cluster here):\n")
    for p in (("C04", "C05"), ("C04", "C06"), ("C05", "C06")):
        P(f"- {p[0]}-{p[1]}: long-form all {get(LS['all'], *p):.3f} (global rank {global_rank(LS['all'], p)}), content "
          f"{get(LS['content'], *p):.3f} (global rank {global_rank(LS['content'], p)}), baseline {get(lf_base, *p):.3f}")

    # agents
    P("\n## Same agent vs different agent, unrelated pairs\n")
    truepairs = {frozenset(p) for p in pairs + holt}
    P("| score | same-agent unrelated: n, mean | different-agent unrelated: n, mean |\n|---|---|---|")
    for name, sc in (("all", S["all"]), ("content", S["content"]), ("narrative", S["narrative"]), ("baseline", base)):
        same, diff = [], []
        for (a, b), v in sc.items():
            if frozenset((a, b)) in truepairs:
                continue
            aa, ab = agent_of(by_id[a]), agent_of(by_id[b])
            if aa and ab:
                (same if aa == ab else diff).append(v)
        P(f"| {name} | {len(same)}, {sum(same) / len(same):.4f} | {len(diff)}, {sum(diff) / len(diff):.4f} |")

    # top unrelated
    for name in ("content", "all"):
        P(f"\n## 10 highest-scoring unrelated pairs ({name} score)\n")
        P("(Unrelated = not a RESUB/original pair and not a Holt pair.)\n")
        unrel = sorted(((v, p) for p, v in S[name].items() if frozenset(p) not in truepairs), reverse=True)[:10]
        for v, (a, b) in unrel:
            P(f"- **{a}-{b}** {v:.3f}: " + "; ".join(f"{f} +{c:.3f} ({n}: {ex})" for c, f, n, ex in
                                                    idx.explain(a, b, SCORE_SETS[name], 3)))
        thr = min(get(S[name], *p) for p in pairs)
        P(f"\nLowest true-pair {name} score: {thr:.3f}; unrelated pairs at or above it: "
          f"{sum(1 for p, v in S[name].items() if frozenset(p) not in truepairs and v >= thr)}")

    # examples
    P("\n## Three 'why these match' explanations (content score)\n")
    ex_ids = []
    for want in ("rearticulation", "boilerplate_rewrite", "scope_creep"):
        cand = [i for i in range(len(pairs)) if rev[pairs[i][0]].startswith(want)]
        if cand:
            ex_ids.append(min(cand, key=lambda i: get(base, *pairs[i])))
    for i in ex_ids:
        r, o = pairs[i]
        P(f"**{r} vs {o}** ({rev[r]}; baseline Jaccard {get(base, r, o):.3f}; content score "
          f"{get(S['content'], r, o):.3f}, rank {M['content']['ranks'][i]}; narrative rank {M['narrative']['ranks'][i]}):\n")
        for c, f, n, ex in idx.explain(r, o, SCORE_SETS["content"], 5):
            P(f"- {f}: +{c:.3f} from {n} shared facts, rarest: {ex}")
        P("")

    # ---- supplementary: cohort 3 (10 long-form original/resubmission pairs written by separate agents)
    lf_spec = DATA / "spec_longform.json"
    if lf_spec.exists() and (DATA / "claims.jsonl").exists():
        lspec = json.loads(lf_spec.read_text())["claims"]
        lpairs = [(c["claim_id"], c["supersedes"]) for c in lspec if c.get("supersedes")]
        lrev = {c["claim_id"]: c["revision"]["type"] for c in lspec if c.get("supersedes")}
        recs3 = load_claims(r"[CNL]\d+")
        by3 = {r["claim_id"]: r for r in recs3}
        ids3 = [r["claim_id"] for r in recs3]
        P("\n## Supplementary: cohort 3 long-form pairs (L011-L020 → L001-L010)\n")
        P("Not part of the 111-claim contract. 131 claims; each L resubmission ranks the other 130. These pairs were "
          "written as separate full packs by different agents, so they are the most genuinely reworded pairs in the repo.\n")
        P("| text used | score | recall@1 | recall@5 | MRR | ROC-AUC | ranks |\n|---|---|---|---|---|---|---|")
        for label, use_pack in (("AIF section only", False), ("full claim.md packs (L and C)", True)):
            t3 = {cid: aif_text(by3[cid]) for cid in ids3}
            if use_pack:
                for cid in ids3:
                    t = longform_text(by3[cid])
                    if t:
                        t3[cid] = t
            ix3 = Index(build_fingerprints(recs3, t3))
            b3 = baseline_scores(ids3, t3 if use_pack else {c: text_of(by3[c]["projects"]) for c in ids3})
            for name in ("all", "content", "narrative", "baseline"):
                sc = b3 if name == "baseline" else ix3.all_scores(SCORE_SETS[name])
                m = evaluate(sc, ids3, lpairs, exclude=holt + pairs)
                P(f"| {label} | {name} | {fmt(m)} | {' '.join(map(str, m['ranks']))} |")
            if use_pack:
                P("")
                for fam in X.FAMILIES:
                    m = evaluate(ix3.all_scores([fam]), ids3, lpairs, exclude=holt + pairs)
                    P(f"- {fam} alone (full packs): R@1 {m['r1']:.2f}, MRR {m['mrr']:.3f}, AUC {m['auc']:.3f}")
                hardest = min(lpairs, key=lambda p: get(b3, *p))
                r, o = hardest
                P(f"\nLowest-Jaccard L pair {r}→{o} ({lrev[r]}, full-pack Jaccard {get(b3, r, o):.3f}), narrative facts "
                  f"shared: " + "; ".join(f"{f} +{c:.3f} ({n}: {ex})" for c, f, n, ex in
                                          ix3.explain(r, o, SCORE_SETS['narrative'], 4)))
        P("\nRanks listed in pair order " + ", ".join(f"{r}({lrev[r]})" for r, o in lpairs) + ".")

    (HERE / "results.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(l for l in out if l.startswith("| ") and ("baseline" in l or "only" in l or "everything" in l)))
    print("wrote", HERE / "results.md")


if __name__ == "__main__":
    main()

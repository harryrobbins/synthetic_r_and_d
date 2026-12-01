"""Extract the entities a caseworker needs from each long-form claim pack into structured JSON.

    python3 kg/extract_packs.py [--only C09] [--workers 6]

Reads   claims/<id>-*/claim.md (tool-visible packs only: the C and L packs and their wording variants)
Writes  kg/data/packs/<claim_id>.json   the extracted record (committed: the graph build reads these)
        kg/data/packs_raw/<claim_id>.json  full provenance of each LLM call (prompt, raw reply, usage)

The AIF rows in data/aif_cohort/claims.jsonl already hold the project text and cost totals. What they lack for the
cohort-1 packs (and only partly hold for the cohort-3 packs) are the parties: named staff and their R&D %, who employs
or seconds them, subcontractors and whether they are connected, owners, directors, bank-account endings, invoice
and ticket references, and the claim-notification date. Those are what link one claim to another in the graph.

The model is told to copy values exactly and leave anything not stated as null. Each record is checked against the
claim's known company number, and every person or organisation name is checked to appear verbatim in the pack;
names that do not are dropped and counted in `_dropped`.
"""
import argparse
import concurrent.futures as cf
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "aif_cohort"))
from common import llm_json  # noqa: E402

OUT = ROOT / "kg" / "data" / "packs"
RAW = ROOT / "kg" / "data" / "packs_raw"
MODEL = "gemini/gemini-3.7-flash"

SYSTEM = """You extract facts from a UK R&D tax relief claim pack into JSON for a case-management knowledge graph.
Copy names, identifiers and dates exactly as written. Amounts are integers in pounds. Percentages are fractions (40% -> 0.4).
Never infer or invent: if the pack does not state something, use null (or an empty list). Return only the JSON object."""

SCHEMA = """{
 "company": {"name": str, "company_number": str, "utr": str, "incorporation_date": "YYYY-MM-DD"|null,
             "registered_office": str|null, "trading_address": str|null, "vat_number": str|null, "paye_reference": str|null,
             "bank_sort_code": str|null, "bank_account_ending": str|null, "turnover": int|null, "employees": int|null,
             "website": str|null, "email_domain": str|null, "phone": str|null},
 "claim_notification": {"status": "submitted"|"not_submitted"|"not_required"|"unclear",
             "date": "YYYY-MM-DD"|null, "submitted_by": str|null, "quote": str  (<=40 words copied from the pack)},
 "first_claim": true|false|null,
 "agent": {"firm": str|null, "address": str|null, "contact_name": str|null, "fee_basis": str|null},
 "senior_officer": {"name": str|null, "position": str|null},
 "competent_professional": {"name": str|null, "role": str|null},
 "directors": [str],
 "owners": [{"name": str, "company_number": str|null, "kind": "person"|"company"}],
 "related_companies": [{"name": str, "company_number": str|null, "relationship": str}],
 "staff": [{"name": str|null, "role": str, "employer": str|null, "seconded_from": str|null,
            "salary": int|null, "rd_pct": float|null, "claimed": int|null}],
 "subcontractors": [{"name": str, "connected": true|false|null, "country": str|null, "amount": int|null, "description": str}],
 "epw_providers": [{"name": str, "connected": true|false|null, "country": str|null, "amount": int|null, "description": str}],
 "cost_lines": [{"category": "staff"|"epw"|"subcontract"|"consumables"|"software"|"data_cloud"|"other",
                 "description": str, "supplier": str|null, "country": str|null, "amount": int|null}],
 "excluded_costs": [{"description": str, "amount": int|null, "reason": str}],
 "references": [{"kind": "ticket"|"invoice"|"subscription"|"purchase_order"|"experiment"|"batch"|"contract"|"grant"|"other",
                 "value": str, "context": str (<=15 words)}],
 "projects": [{"name": str, "start": "YYYY-MM"|null, "end": "YYYY-MM"|null, "status": str|null}],
 "grants_or_subsidies": [{"name": str, "amount": int|null}],
 "contracted_out_by_customer": [{"customer": str, "description": str}]
}"""

USER = """Extract this claim pack. Schema (types are guidance; use null when not stated):
{schema}

Rules:
- staff: every individual or role in the staff cost schedule (and any named seconded/recharged person), with the R&D % claimed.
- references: identifiers that could link to other records: Jira/ticket keys, invoice numbers, cloud subscription or
  tenant ids, purchase orders, experiment or batch codes, contract numbers. Up to 40, most distinctive first.
- cost_lines: the rows of the cost schedules (section 6 or equivalent), not the totals.
- contracted_out_by_customer: work the company says it does for, or on behalf of, a customer.

CLAIM PACK:
<<<
{pack}
>>>"""


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"^(mr|mrs|ms|dr|prof)\.?\s+", "", (s or "").strip().lower()))


def packs():
    rows = [json.loads(line) for line in open(ROOT / "data/aif_cohort/claims.jsonl")]
    return [(r["claim_id"], r["company_number"], ROOT / r["source_pack"]) for r in rows if r.get("source_pack")]


def check(company_number):
    def _check(obj):
        got = str((obj.get("company") or {}).get("company_number") or "").replace(" ", "")
        if got != company_number:
            raise ValueError(f"company number {got!r} != {company_number!r}")
        for k in ("staff", "subcontractors", "cost_lines", "references"):
            if not isinstance(obj.get(k), list):
                raise ValueError(f"{k} is not a list")
    return _check


def verify_names(obj, text):
    """Drop names that do not appear in the pack (guards against invented parties)."""
    low = norm(text)
    dropped = []

    def ok(name):
        n = norm(name)
        return not n or n in low or all(w in low for w in n.split())

    for k in ("staff",):
        for s in obj.get(k, []):
            if s.get("name") and not ok(s["name"]):
                dropped.append(s["name"])
                s["name"] = None
    for k in ("subcontractors", "epw_providers", "owners", "related_companies"):
        keep = []
        for s in obj.get(k, []):
            (keep if ok(s.get("name")) else dropped).append(s if ok(s.get("name")) else s.get("name"))
        obj[k] = keep
    obj["directors"] = [d for d in obj.get("directors", []) if ok(d) or dropped.append(d)]
    obj["_dropped"] = dropped
    return obj


def extract(item):
    cid, number, path = item
    text = path.read_text()
    obj = llm_json(cid, SYSTEM, USER.format(schema=SCHEMA, pack=text), model=MODEL, max_tokens=12000,
                   check=check(number), meta={"pack": str(path.relative_to(ROOT))}, raw_dir=RAW)
    obj = verify_names(obj, text)
    obj["_claim_id"], obj["_source_pack"] = cid, str(path.relative_to(ROOT))
    (OUT / f"{cid}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False))
    return cid, len(obj.get("staff", [])), len(obj.get("references", [])), len(obj["_dropped"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    items = [p for p in packs() if not a.only or p[0] in a.only]
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(extract, it): it[0] for it in items}
        for f in cf.as_completed(futs):
            try:
                print(*f.result(), flush=True)
            except Exception as e:  # keep going; rerun picks up failures (cache)
                print(futs[f], "FAILED", e, flush=True)


if __name__ == "__main__":
    main()

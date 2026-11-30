"""Convert the cohort-3 long-form packs (claims/L0NN-*) into AIF records: data/aif_cohort/longform.json.

The packs' sections/03-aif.md use a fixed per-project format (see plans/longform briefs):
  #### Project N: <name>
  **Main field of science or technology.** ...  **Baseline.** ...  **Advance sought.** ...
  **Uncertainties.** ...  **How and when the uncertainties were resolved.** ...
Figures and ground truth come from data/aif_cohort/spec_longform.json, never from the prose; the script
also checks that the pack's cost totals agree with the spec.

Usage: python3 scripts/aif_cohort/extract_longform.py
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import OUT, ROOT, TEXT_COLUMNS  # noqa: E402

LABELS = {
    "field_science_technology": r"Main field of science or technology",
    "knowledge_at_start": r"Baseline[^*]*",
    "advance_sought": r"Advance sought",
    "uncertainties": r"(?:Scientific or technological |Technical |Technological )?[Uu]ncertainties",
    "work_to_overcome_uncertainties": r"How and when the uncertaint(?:y was|ies were) (?:resolved|addressed)[^*]*",
}


def parse_aif(text):
    company = re.search(r"^\|\s*Company name\s*\|\s*(.+?)\s*\|", text, re.M)
    projects = []
    blocks = re.split(r"^#{3,4} Project \d+[:.]\s*", text, flags=re.M)[1:]
    for b in blocks:
        name, body = b.split("\n", 1)
        body = re.split(r"^#{2,4} ", body, flags=re.M)[0]
        p = {"project_name": name.strip()}
        positions = []
        for col, lab in LABELS.items():
            m = re.search(r"\*\*" + lab + r"\.?\*\*", body)
            if m:
                positions.append((m.start(), m.end(), col))
        positions.sort()
        for k, (s, e, col) in enumerate(positions):
            end = positions[k + 1][0] if k + 1 < len(positions) else len(body)
            p[col] = re.sub(r"\s+", " ", body[e:end]).strip()
        for col in TEXT_COLUMNS:
            p.setdefault(col, "")
        projects.append(p)
    return (company.group(1).strip() if company else None), projects


def main():
    spec = json.loads((OUT / "spec_longform.json").read_text())
    agents = {a["agent_id"]: a["name"] for a in spec["agents"]}
    recs, problems = [], []
    for c in spec["claims"]:
        dirs = sorted((ROOT / "claims").glob(f"{c['claim_id']}-*"))
        if not dirs:
            problems.append(f"{c['claim_id']}: no pack folder yet")
            continue
        aif = dirs[0] / "sections" / "03-aif.md"
        if not aif.exists() or not (dirs[0] / "claim.md").exists():
            problems.append(f"{c['claim_id']}: pack not finished (no 03-aif.md or claim.md yet)")
            continue
        name, projects = parse_aif(aif.read_text())
        empty = [f"{p['project_name'][:30]}:{k}" for p in projects for k in TEXT_COLUMNS if not p[k]]
        if not projects or empty:
            problems.append(f"{c['claim_id']}: {len(projects)} projects parsed; empty fields {empty}")
        pack = (dirs[0] / "claim.md").read_text() if (dirs[0] / "claim.md").exists() else ""
        qe = f"£{c['total_qualifying_expenditure']:,}"
        if qe not in pack:
            problems.append(f"{c['claim_id']}: total QE {qe} not found in claim.md")
        rec = {k: v for k, v in c.items()}
        rec.update(company_name=name, projects=projects, agent_name=agents[c["agent_id"]],
                   source_pack=str((dirs[0] / "claim.md").relative_to(ROOT)),
                   pack_words=len(pack.split()), variant=1, variant_of=c["claim_id"])
        recs.append(rec)
        # wording variants written by rewrite agents (plans/longform/_rewrite-brief.md): same claim, same truth
        for n in (2, 3):
            vd = sorted((ROOT / "claims").glob(f"{c['claim_id']}v{n}-*"))
            if not vd or not (vd[0] / "claim.md").exists():
                continue
            vname, vprojects = parse_aif((vd[0] / "sections" / "03-aif.md").read_text())
            vpack = (vd[0] / "claim.md").read_text()
            if qe not in vpack:
                problems.append(f"{c['claim_id']}v{n}: total QE {qe} not found in claim.md")
            if [p["project_name"] for p in vprojects] != [p["project_name"] for p in projects]:
                problems.append(f"{c['claim_id']}v{n}: project names differ from the source")
            vrec = dict(rec)
            vrec.update(claim_id=f"{c['claim_id']}v{n}", company_name=vname, projects=vprojects,
                        source_pack=str((vd[0] / "claim.md").relative_to(ROOT)), pack_words=len(vpack.split()),
                        variant=n, variant_of=c["claim_id"])
            recs.append(vrec)
    (OUT / "longform.json").write_text(json.dumps(recs, indent=1, ensure_ascii=False, default=str))
    print(f"wrote {len(recs)} long-form records ({sum(r['variant'] > 1 for r in recs)} wording variants), {sum(len(r['projects']) for r in recs)} projects")
    for p in problems:
        print("WARN", p)


if __name__ == "__main__":
    main()

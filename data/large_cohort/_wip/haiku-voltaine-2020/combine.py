import json
from pathlib import Path
d = Path(".")
out = []
for i in range(1, 11):
    p = json.loads((d / f"{i:02d}.json").read_text())
    w = json.loads((d / f"w{i:02d}.json").read_text())
    p.update(w)
    order = ["project_id", "project_name", "field_science_technology", "knowledge_at_start",
             "advance_sought", "uncertainties", "work_to_overcome_uncertainties"]
    out.append({k: p[k] for k in order})
    # uncertainties field is prose in the writer brief; keep a prose field only
Path("/var/web/r_and_d/data/large_cohort/companies/voltaine/2020/aif.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
print(len(out), "projects written")

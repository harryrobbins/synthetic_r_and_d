"""Check wording variants (claims/L0NNv2-*, L0NNv3-*) against their source pack.

A variant must keep every figure, identifier, heading and AIF label of its source and differ only in prose.
For each variant this reports:
- money/pct/date tokens missing from or added to the variant (as multisets)
- identifiers (evidence refs, invoice numbers, company number, UTR, postcodes) missing or added
- whether the heading sequence and the AIF bold labels are identical
- word-count ratio and 3-word-shingle Jaccard vs the source (v2 should be closer than v3)

Usage: python3 scripts/aif_cohort/verify_variants.py [--strict]   (--strict exits 1 on any mismatch)
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MONEY = r"£\s?\d{1,3}(?:,\d{3})*(?:\.\d+)?"
PCT = r"\b\d+(?:\.\d+)?\s?%"
DATE = (r"\b\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}\b")
IDENT = r"\b(?:[A-Z]{2,}[A-Z0-9]*-[A-Z0-9][A-Z0-9-]*\d[A-Z0-9-]*|ZZ\d{6}|99999\s?\d{5}|ZZ\d{1,2} \d[A-Z]{2})\b"
LABEL = r"\*\*[^*\n]{3,80}?\.\*\*"


def tokens(pattern, text):
    return Counter(re.sub(r"\s", "", m) for m in re.findall(pattern, text))


def headings(text):
    return [h.strip() for h in re.findall(r"^#{2,4} .+$", text, flags=re.M)]


def shingles(t, k=3):
    w = re.findall(r"\w+", t.lower())
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def main():
    strict = "--strict" in sys.argv
    bad = 0
    variants = sorted(p for p in (ROOT / "claims").glob("L0[0-9][0-9]v[23]-*") if p.is_dir())
    print(f"{'variant':34s} {'words':>6s} {'ratio':>5s} {'jacc':>5s}  checks")
    for v in variants:
        cid = v.name.split("-")[0]
        base_id, n = cid.split("v")
        src = next((ROOT / "claims").glob(f"{base_id}-*"))
        a = (src / "claim.md").read_text()
        if not (v / "claim.md").exists():
            print(f"{v.name:34s} NOT ASSEMBLED")
            bad += 1
            continue
        b = (v / "claim.md").read_text()
        issues = []
        for name, pat in [("money", MONEY), ("pct", PCT), ("date", DATE), ("id", IDENT)]:
            ta, tb = tokens(pat, a), tokens(pat, b)
            miss, extra = ta - tb, tb - ta
            if miss or extra:
                issues.append(f"{name}: -{sum(miss.values())}/+{sum(extra.values())} "
                              f"(e.g. missing {list(miss)[:3]}, added {list(extra)[:3]})")
        if headings(a) != headings(b):
            issues.append(f"headings differ ({len(headings(a))} vs {len(headings(b))})")
        aif_a = (src / "sections" / "03-aif.md").read_text()
        aif_b = (v / "sections" / "03-aif.md").read_text() if (v / "sections" / "03-aif.md").exists() else ""
        if Counter(re.findall(LABEL, aif_a)) != Counter(re.findall(LABEL, aif_b)):
            issues.append("AIF labels differ")
        wa, wb = len(a.split()), len(b.split())
        sa, sb = shingles(a), shingles(b)
        jac = len(sa & sb) / max(1, len(sa | sb))
        bad += bool(issues)
        print(f"{v.name:34s} {wb:6d} {wb / wa:5.2f} {jac:5.2f}  {'OK' if not issues else '; '.join(issues)}")
    print(f"\n{len(variants)} variants, {bad} with mismatches")
    if strict and bad:
        sys.exit(1)


if __name__ == "__main__":
    main()

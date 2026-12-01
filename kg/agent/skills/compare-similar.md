# Compare a return with similar submissions

Use for: "how does this claim compare to other similar submissions", "is this text used elsewhere", "who else claims this".

1. `case_overview(claim)`.
2. `similar_returns(claim, by="text")` and, if the text matches are all the same company, again with
   `other_companies=true`. Then `similar_returns(claim, by="concepts")` for returns on the same subject in other words.
3. For each close match say the relation: same company (another year or version: expected), connected company
   (a group: possible double claim of the same work, CTA 2009 s.1042 and the connected-party rules), or unrelated
   (shared template or copied text: ask who wrote it). Text similarity 0.85+ is almost the same wording; above
   0.70 is rare between different companies.
4. If a match is unrelated and very close, call `findings(claim)` and look for R07, R08, R32 or R37 (shared text,
   agent patterns).
5. Chart: points, x = text_similarity, y = concept_similarity, one point per similar return, tooltip return and
   company; or a bar of text_similarity by return, colour = relation (from the similar_returns dataset).
6. Close with what to check: the passages shared (the case page's "Same work claimed twice" section), and whether
   the companies are connected.

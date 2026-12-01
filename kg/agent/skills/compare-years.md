# Compare a return with the company's other years and versions

Use for: "how does this return compare to previous years", "what changed since last year", "is this an amended return".

1. `case_overview(claim)`: the return's facts and findings.
2. `company_history(claim)`: every return by the same company. Large companies have one return per financial year;
   SME returns may have amended versions ("amends"). Note which applies.
3. Describe the trend in a few lines: qualifying expenditure and relief year on year (or version on version), the
   cost mix, headcount, triage score and high findings. Name the biggest changes with figures.
4. Projects continued from earlier years: list those whose baseline or uncertainty wording repeats heavily (0.5 or
   more is heavy, above 0.12 is notable). A project re-claimed year after year with the same baseline may no longer
   be seeking an advance (DSIT Guidelines paras 33-34: R&D ends when the uncertainty is resolved).
5. For an amended return: the cost changes against the version it amends and the rules that fired on the
   amendment (R26-R30).
6. Charts (load `charting` if unsure):
   - qualifying expenditure by return: bar, x = return (sorted by period_end), y = qualifying_expenditure,
     colour = is_this_return;
   - cost mix by return: stacked bar from costs_dataset, x = return, y = amount, colour = category.
7. Close with what to ask: an explanation of the largest change, and evidence that continued projects still have
   an unresolved uncertainty.

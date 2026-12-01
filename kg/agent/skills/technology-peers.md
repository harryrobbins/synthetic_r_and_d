# Compare a return with returns on related technology

Use for: "show me graphs comparing this submission with submissions for related technologies", "is this claim
large for its field", "how does the cost mix compare with peers".

1. `technology_profile(claim)`: the areas and concepts the work is about.
2. Two complementary peer sets:
   - `related_technology_returns(claim, k=10)`: the returns closest in subject (shared concepts);
   - `peers(claim, by="technology_area")`: every return whose main area is the same (a wider group).
   Use `peers(claim, by="sic_section")` instead when the question is about the industry.
3. Say where this return sits: for each metric in the peers summary, its value against the peer median and the
   share of peers below it. Highlight metrics where it is in the top or bottom tenth.
4. Charts (two at most), always with this return marked by is_this_return:
   - strip plot of one metric across peers: mark tick or point, x = the metric (e.g. qe_per_head), y nothing or
     a constant, colour = is_this_return, tooltip return and company;
   - cost mix of this return against related returns: from the related_technology_returns dataset, bar,
     x = share_staffing_costs or share_contracted_out_rd by return; or the areas_dataset as a stacked bar
     (x = share, y = return, colour = area) to show how alike their subjects are.
   For the long peers dataset, facet by metric with `"facet": {"row": {"field": "metric"}}` and independent x scales.
5. Close with the one comparison that most needs explaining, and what to ask for.

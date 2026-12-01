# Charting rules

- Pick the form from the question: change over time or versions -> bar or line by period; one return against many
  -> strip plot (tick or point) with the return marked; composition -> stacked bar; two measures -> scatter.
- One axis per chart. Two measures of different scale -> two charts or a faceted chart, never a dual axis.
- Mark the current return with `"color": {"field": "is_this_return", "type": "nominal"}` when the dataset has it.
  The theme draws it in ink and the others in grey. Do not set colours or schemes.
- Sort bars by value or by period, never alphabetically by default. Use `"sort": "-y"` or `"sort": {"field": "period_end"}`.
- Titles state the finding ("Qualifying expenditure doubled in 2022"), not the chart type. Check every claim in a
  title against the dataset rows first; if unsure, use a plain descriptive title ("Qualifying expenditure by year").
  If a chart turns out wrong, redraw it with make_chart(replace_chart="chart1", ...). Captions name the source
  and peer group.
- Axis titles with units: "Qualifying expenditure (£)", "Share of qualifying expenditure". Format shares with
  `"axis": {"format": ".0%"}` and money with `"axis": {"format": ",.0f"}`.
- Add a tooltip with the return id and company: `"tooltip": [{"field": "return"}, {"field": "company"}, ...]`.
- At most two charts per answer. Keep facets to 9 panels or fewer.

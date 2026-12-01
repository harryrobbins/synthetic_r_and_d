# Presentation: R&D relief casework on a knowledge graph

A slide-style website. It shows how the knowledge-graph caseworker UI (`caseworker/site/`) helps a
caseworker investigate each key R&D tax relief risk. Prototype on synthetic data; every company and person is invented.

## Open it

Open `presentation/index.html` in a browser. No server or network is needed.

- Next and back: arrow keys, Page Up/Down, Space, or click the slide (click the left fifth to go back).
- `S` (or the button at the bottom right) switches between slide view and scroll view. Scroll view also works
  without JavaScript. `index.html?scroll` opens in scroll view.
- `#s7` in the URL opens slide 7. Click a screenshot to open it full size.

## Regenerate the screenshots

The screenshots in `img/` come from the live caseworker UI.

```bash
cd /home/harry/containers/r_and_d
uv run kg/build.py && uv run kg/export.py   # only if the data or rules changed
uv run kg/serve.py &                         # UI + SPARQL endpoint on http://127.0.0.1:8768/
uv run --with playwright python presentation/make_screenshots.py
```

`make_screenshots.py` lists each shot (page, CSS selector, crop height). The query console shot runs the example
"People claimed above 100% across companies" first.

## Where the numbers come from

- Graph counts: `kg/out/build_meta.json`; worklist figures: `caseworker/site/data/worklist.json`.
- HMRC error and fraud figures: `docs/kg/legal-basis.md` section 6, with the original sources.
- Evaluation: `docs/findings/kg-evaluation.md` (organiser-only ground truth; the UI never reads it).

If the graph is rebuilt, check the numbers quoted on the slides (case figures and counts) against these files.

# Charts, dashboards and data projects

Charts, dashboards, data analysis, reports with numbers, infographics.

## Usual directions

- Data loading and cleaning
- Analysis (the numbers that answer the question)
- Chart choice (which chart fits the question)
- Chart design (color, labels, legends, accessibility)
- Dashboard layout and interaction
- Output (static image, interactive HTML, report)

## Search words

GitHub: `claude skill data visualization`, `agent skill charts`, `<language> charting library`, `dashboard framework`, `mcp server database`, `topic:data-visualization`.
X: `site:x.com "<library>" chart`, `site:x.com data viz skill claude`.

## Headless fit for software

- Libraries that render charts from code to files (PNG, SVG, HTML) score 3.
- Declarative chart specs (JSON) are easy for an agent to write and check.
- BI tools that need a GUI and an account score 0 to 1 unless they have an API.

## Standard apps to check

Python with Jupyter, DuckDB or SQLite for data, LibreOffice Calc (headless for spreadsheets). Check these with `scripts/find_software.py` and score them even if no search returned them.

## Where proven references come from

- Data journalism teams with published style guides and award-winning work (for example the Financial Times visual vocabulary chart, and charts from major newsrooms).
- Classic books and their rules: Tufte (data-ink), Cleveland (perception order), "Fundamentals of Data Visualization" by Claus Wilke (free online).
- Official example galleries of the chosen library.

## Quality targets to take from references

- The chart answers one question, stated in its title
- Direct labels instead of a far-away legend where possible
- Color is never the only way to tell series apart; colorblind-safe palette
- Axes start where they should (bars at zero), honest scales
- Numbers checked against the source data with code

## Check in step 6

Recompute every number shown from the raw data with a script, render the chart, check contrast and colorblind safety, and read it at the size it will be shown.

## Example finds (scouted 2026-12-13; examples only, re-scout every time)

- Software: `vega/vega-lite` (JSON chart specs, BSD-3), `plotly/plotly.py` (interactive charts, MIT), `matplotlib/matplotlib` (static charts), `apache/echarts` (web dashboards, Apache-2.0), `observablehq/plot` (concise web charts, ISC).

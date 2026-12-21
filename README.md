# Zippto Night Owl

[Open the live dashboard](https://zippto-night-owl-analytics.streamlit.app/)
 
**End the blanket waiver and test paid night service in Bengaluru.** From 28 September through 22 November 2026, 29,343 night deliveries lost ₹631,513 in contribution. The nearest market to break-even was Bengaluru at −₹1.77 per delivery. Hyderabad lost ₹52.14 per delivery. Gurugram had the largest total loss.

[Executive report](reports/Zippto_Night_Owl_Executive_Report.pdf) · [CFO memo](reports/CFO_Memo.pdf) · [12 answers and SQL](reports/answer_table.md) · [Experiment](reports/experiment.md) · [Audit](reports/data_quality_report.md) · [Dictionary](reports/data_dictionary.md) · [AI decisions](reports/ai_judgment.md) · [Forecast](reports/bonus.md)

[Hourly economics](reports/hourly.csv) · [Interview guide](docs/interview_preparation.md)

![Dashboard with launch-period performance](reports/dashboard.png)

The randomized waiver increased night orders per assigned user by 14.85% (absolute change 0.0966, customer bootstrap 95% CI 0.0673 to 0.1273). Conversion evidence is inconclusive. Variable contribution fell ₹12.48 per assigned user at existing capacity. The first-half frequency gain shrank substantially in the second half. Paid retention after the experiment is unknown.

## Evidence for the decision

[City economics](reports/city_costs.csv) · [Paid scenario](reports/paid_scenario.csv) · [Adjusted experiment](reports/adjusted_itt.csv) · [Forecast backtests](reports/backtest.csv) · [Regional forecast](reports/forecast_city.csv)

A paid-service scenario scales control contribution to the assigned population and charges the store bill once. Bengaluru alone has a positive lower bound. Mumbai spans break-even. These estimates assume stable capacity and behavior. The [customer analysis](sql/06_user_outcomes.sql) finds an adjusted all-hours variable contribution change of −₹7.13 per assignment (95% CI −₹12.31 to −₹1.95). Self-selection limits the separate comparison of night buyers and nonbuyers.

The [independent audit](tests/test_independent.py) reconstructs the 12 answers with pandas from the source files. [Forecasting and inference](src/evidence.py) include baseline-adjusted estimates, robust uncertainty, Holm corrections and chronological backtests. Demand outlook uses the original pricing mix. The [query translator](src/questions.py) supports one measure at a time and restricts output to aggregates.

## Reproduce with Python 3.13 and curl

```sh
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/pipeline.py
python -m pytest -q
ruff check .
streamlit run app.py
```

Open the [local dashboard](http://localhost:8501). Use the sidebar to isolate night, city, week, dates, assignment or hours. Expand the bottom table for a CSV. Ask the data accepts short natural-language questions and shows the generated SQL. It uses predefined metrics, dimensions and filters on the current selection. Try “Which city has the lowest night margin?” or “Compare treatment and control conversion”. No user-entered SQL is executed. Check the displayed metric and scope before relying on an interpretation. Restart Streamlit after rebuilding to clear cached data.

```mermaid
flowchart LR
A[Archive] --> B[Ingest] --> C[Quality checks] --> D[Clean] --> E[DuckDB]
E --> F[SQL] --> G[Customer inference] --> H[Streamlit]
G --> I[Executive report]
```

## Files and definitions

- [src](src) downloads the [assessment v1.1](https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797833337810-zippto_night_owl_v1.1.zip), checks SHA-256 and rebuilds ignored data/raw and data/processed. For offline ingestion put the original ZIP at data/raw/source.zip. Never publish the database, customer records or extracts.
- [SQL](sql) resolves alternate event representations, maps stores to cities, converts legacy UTC to IST, links negative refunds to original sales and charges all enabled store-nights. The [question queries](sql/05_business_questions.sql) run against data/processed/owl.db. Launch weeks run Monday to Sunday. Night is [00:00,04:00) IST. Revenue follows the supplied goods margin formula. The report also models a refund reversal.
- [analysis.py](analysis.py) uses NumPy, pandas and SciPy for customer inference. [report.py](report.py) writes Markdown, ReportLab PDFs, aggregate exports and the [notebook](notebooks/analysis.ipynb). Run notebook cells from notebooks/ after rebuilding. [Tests](tests) cover DuckDB reconciliations and dashboard interactions.
- [app.py](app.py) renders Plotly views. Experiment filters retain assigned nonbuyers. Confidence intervals in interactive slices use asymptotic estimates. The fixed report uses bootstrap intervals. Subgroups are exploratory. No post-waiver outcomes, capacity curves or shutdown savings are available.

## Hosting

In Streamlit Community Cloud connect this repository, select main and app.py, choose Python 3.13 and deploy. Allow network access to the source archive during cold start. The app builds DuckDB on first load and serves aggregate outputs. Verify the app in a signed-out window before sharing. Alternatively build with `docker build -t nightowl .` and run `docker run --rm -p 8501:8501 nightowl`. The public source repository includes the reports.

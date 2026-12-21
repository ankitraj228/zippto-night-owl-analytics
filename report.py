from pathlib import Path

import duckdb
import nbformat as nb
import numpy as np
import pandas as pd
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas
from scipy.stats import chi2_contingency, chisquare, ttest_ind

from analysis import compare
from src.evidence import contrasts, demand, paid_scenario
from src.publication import publish

R = Path("reports")
db = duckdb.connect("data/processed/owl.db", read_only=True)


def sql(q):
    return db.sql(q).df()


def table(t):
    return t.to_markdown(index=False, floatfmt=".4f")


def save(name, s):
    (R / (name + ".md")).write_text(s)


u = sql("from cohort order by customer_id")
f = sql("select *,1 n from fact where wk>0 and band='Night' order by order_id")
stats = compare(u, f, 2000)
stats.to_csv(R / "experiment.csv")
print(stats.to_string(), flush=True)
w = sql("from weekly order by wk,arm")
w.to_csv(R / "weekly.csv", index=False)
p = w.pivot(index="wk", columns="arm", values="frequency")
lift = 100 * (p.free_delivery / p.control - 1)
early = compare(u, f[f.wk <= 4]).loc["Orders/user"]
late = compare(u, f[f.wk > 4]).loc["Orders/user"]
f["change"] = np.where(f.wk > 4, 1, -1)
change = u.merge(
    f.groupby("customer_id").change.sum(), how="left", on="customer_id"
).fillna({"change": 0})


def welch(t, k):
    return ttest_ind(*(g[k] for _, g in t.groupby("arm")), equal_var=False).pvalue


sizes = u.arm.value_counts()
balance = f"Control {sizes.control:,}, waiver {sizes.free_delivery:,}. Equal split chi-square p={chisquare(sizes).pvalue:.3g}, city independence p={chi2_contingency(pd.crosstab(u.city, u.arm)).pvalue:.3g}. Pre-launch Welch p={welch(u, 'pre_orders'):.3g} for orders and {welch(u, 'pre_gmv'):.3g} for GMV. Balance checks cannot prove randomization."
qs = Path("sql/05_business_questions.sql").read_text().strip(";\n").split(";")
labels = Path("data/raw/questions.md").read_text().splitlines()[-12:]
answers = [sql(q) for q in qs]
notes = [
    "One delivered event per ID across all weeks.",
    "Refunds follow the original sale. Bengaluru leads.",
    "Night remains a minority of volume.",
    "Night baskets are smaller.",
    "Night has better promise compliance.",
    "Day makes money. Night loses money under both refund policies.",
    "Hyderabad loses most per order. Gurugram loses most in total.",
    "Conditional repeat cannot establish durable habits.",
    "Night refunds absorb more GMV.",
    "Includes repeated refund and cancelled events.",
    "Raw legacy rows before exclusions.",
    "ITT includes nonbuyers. Higher volume alone does not pay for the waiver.",
]
sections = []
for label, q, t, note in zip(labels, qs, answers, notes):
    sections.append(
        "## "
        + label
        + "\n\n"
        + t.to_markdown(index=False, floatfmt=".4f")
        + "\n\n"
        + note
        + "\n\n```sql\n"
        + q.strip()
        + ";\n```"
    )
appendix = "\n\n".join(sections)
save("answer_table", "# Business answers | IST, INR\n\n" + appendix)
audit = sql("from audit")
mapping = sql(
    "select raw_city,city,count(*) deliveries from fact group by all order by 2,1"
)
source_check = sql("""select source_system, count(*) raw_rows,countif(ends_with(created_at,'Z')) utc_rows,
countif(hour(created_at::timestamp)<4) naive_nights,
countif(hour(created_at::timestamp+if(ends_with(created_at,'Z'),interval '330 minutes', interval '0 minutes'))<4) local_nights
from orders group by 1 order by 1""")
refund_check = sql("""select status,count(*) raw_events,count(distinct order_id) distinct_ids,
count(*)-count(distinct order_id) duplicates,count(distinct order_id) filter(is_test) test_ids
from orders group by 1 order by 1""")
quality = f"""## Reconciliation
{table(audit)}

Remove {answers[9].iloc[0, 0]:,} repeated event IDs first. Prefer app then alphabetical city after checking business fields and normalized time. Exclude test events and cancellations. Strip the final -R and aggregate negative refunds before joining to the sale. Refund value on delivered facts is INR {sql("select sum(refunded) from fact").iloc[0, 0]:,.2f}. No missing links. Blank promo codes mean no recorded code. Missing delivery times outside deliveries are left alone.

## Source clocks and duplicate audit
Raw counts below include tests, cancellations and refunds. Naive nights use the recorded clock before conversion. Local nights use the IST clock. These diagnostics precede the delivery filter.

{source_check.to_markdown(index=False, floatfmt=".0f")}

{refund_check.to_markdown(index=False, floatfmt=".0f")}

## City mapping on delivered events
{mapping.to_markdown(index=False)}

Legacy Z times advance 330 minutes. App clocks are local. Store city agrees with customer city. Launch weeks start Monday 28 September 2026. Night runs from midnight until just before 04:00 IST."""
save("data_quality_report", quality)
dictionary = ""
for t, key in zip(
    [
        "orders",
        "customers",
        "stores",
        "riders",
        "experiment_assignment",
        "cost_rider_by_hour",
        "costs",
    ],
    [
        "order_id after deduplication",
        "customer_id",
        "store_id",
        "rider_id",
        "customer_id",
        "hour",
        "single JSON object",
    ],
):
    info = sql(f"summarize {t}")[
        ["column_name", "column_type", "count", "null_percentage", "avg", "std"]
    ]
    for col in info.column_name:
        info.loc[info.column_name == col, "distinct"] = sql(
            f'select count(distinct "{col}") from {t}'
        ).iloc[0, 0]
    dictionary += f"\n\n## {t} · {key}\n\n" + table(info)
save(
    "data_dictionary",
    """# Source inventory
CSV unless noted. Orders reference customer, store and rider by like-named IDs. Customers link one-to-one to allocation. City labels are local markets. Signup and allocation are calendar dates. Night enabled determines store liability. Created time uses source clocks. Status distinguishes sale, cancellation and reversal. Test flags identify simulations. GMV is gross basket INR, discount is basket reduction, promo is campaign code and delivery fee is collected INR. Promised and delivered minutes measure SLA and elapsed time. Hour links IST placement to INR rider payout. JSON specifies goods margin fraction, INR packaging and nightly rent per enabled store. See the audit for clock conversion and exclusions."""
    + dictionary,
)
night = answers[5].set_index("band").loc["Night"]
cities = answers[6].set_index("city").night_cm_per_order
freq = stats.loc["Orders/user"]
var = stats.loc["Variable CM/user"]
conv = stats.loc["Conversion"]
memo = f"""# Keep a paid pilot in Bengaluru
End the broad fee waiver. Keep paid service in Bengaluru, test a minimum basket for free delivery in Mumbai and review consolidation in Hyderabad and Gurugram before expanding.

## Night economics | 28 Sep to 22 Nov 2026
{night.n:,.0f} deliveries lost INR {-night.cm:,.0f} in eight weeks, or INR {-night.cpu:.2f} each. Day earned INR {answers[5].set_index("band").loc["Day", "cpu"]:.2f} per order.

## The gap varies by market
Bengaluru needs INR {-cities.Bengaluru:.2f} more per order to break even. Mumbai needs {-cities.Mumbai:.2f}, Gurugram {-cities.Gurugram:.2f} and Hyderabad {-cities.Hyderabad:.2f}.

## More orders did not cover lost fees
Waiving delivery raised orders per assigned user by {freq.lift_pct:.1f}% but reduced contribution before fixed costs by INR {-var.delta:.2f} per user (95% interval for the change {var.low:.2f} to {var.high:.2f}). Conversion changed by {100 * conv.delta:.2f} percentage points (p={conv.p:.3f}).

## Risk and next decision
Frequency lift fell from {lift.iloc[0]:.1f}% to {lift.iloc[-1]:.3f}% across the pilot. Repeat during a subsidy cannot establish retention after withdrawal. Track paid repeat, service times and avoidable staffing expense. Expand only where fully loaded contribution stays positive and service holds."""
outcomes = sql(Path("sql/06_user_outcomes.sql").read_text())
citycost = sql(Path("sql/07_city_costs.sql").read_text())
scenario = paid_scenario(outcomes, citycost)
scenario.to_csv(R / "paid_scenario.csv", index=False)
ben = scenario.set_index("city").loc["Bengaluru"]
memo = memo.replace(
    "## More orders",
    f"If all assigned Bengaluru users behaved like paid controls at the same capacity, eight-week contribution would be INR {ben.paid_cm:,.0f} (95% sampling interval {ben.low:,.0f} to {ben.high:,.0f}). Validate this in a paid pilot.\n\n## More orders",
)
citycost.to_csv(R / "city_costs.csv", index=False)
day = (
    outcomes.groupby("buyer")
    .agg(
        users=("city", "size"),
        tenure_days=("tenure", "mean"),
        pre_orders=("pre_orders", "mean"),
        orders=("day_orders", "mean"),
        gmv=("day_gmv", "mean"),
        cm=("day_cm", "mean"),
    )
    .reset_index()
)
day["aov"] = day.gmv / day.orders
obs = contrasts(outcomes, "buyer", ["day_orders", "day_gmv", "day_cm"])
adj = contrasts(
    outcomes,
    "waiver",
    [
        "nights",
        "repeat_user",
        "both_halves",
        "final_orders",
        "change_orders",
        "day_orders",
        "day_cm",
        "night_variable",
        "total_variable",
    ],
)
adj.to_csv(R / "adjusted_itt.csv", index=False)
obs.to_csv(R / "daytime_adjusted.csv", index=False)
full = adj.set_index("outcome").loc["total_variable"]
habit = adj.set_index("outcome").loc["both_halves"]
last = adj.set_index("outcome").loc["final_orders"]
best, scores, folds, regional, future = demand(f)
for name, t in [
    ("forecast", future),
    ("forecast_city", regional),
    ("backtest", folds),
    ("scores", scores),
]:
    t.to_csv(R / (name + ".csv"), index=False)


def compact(t):
    return t.to_markdown(index=False, floatfmt=".4g")


def money(t):
    return t.to_markdown(index=False, floatfmt=",.2f")


robust = f"""## Does daytime demand offset the loss?
The unadjusted all-hours difference is INR {full.raw_gap:.2f} per assigned user. With baseline controls the difference is INR {full.adjusted:.2f} (95% CI {full.low:.2f} to {full.high:.2f}, Holm p={full.holm_p:.3g}). Daytime gains do not cover lost night contribution over this window. Fixed staffing is held constant.

## Customer-level robustness checks
Base is control and exposed is waiver. Ordinary least squares controls for launch tenure, prior orders, GMV, prior activity and city. HC3 standard errors allow unequal variance. Intervals are pointwise. Holm p-values control family-wise error within this exploratory table. The unadjusted primary ITT remains the headline estimate.

{compact(adj)}

Both halves means at least one night delivery in each four-week half among all assignments. Its adjusted probability rose {habit.adjusted * 100:.2f} percentage points. Week eight added {last.adjusted:.4f} orders per user (95% CI {last.low:.4f} to {last.high:.4f}). More people participated across the pilot, but the final week is consistent with little remaining effect. Change orders measures the second half minus the first. Repeat user means two or more night deliveries among all assignments."""
bonus = f"""## Do night buyers order more in the day?
Buyer 1 placed a night order and buyer 0 did not. Orders, GMV and CM are daytime totals per customer over eight weeks including nonbuyers. AOV divides total gross GMV by deliveries.

{money(day)}

{compact(obs)}

Base is nonbuyer and exposed is buyer. Adjusting for city, tenure, baseline activity, GMV, orders and assignment leaves a gap of {obs.adjusted.iloc[0]:.3f} daytime deliveries per user. Its 95% interval crosses zero. Night buying is self-selected. Unmeasured preferences may affect both outcomes. Only assignment supports the randomized interpretation above.

## Four weeks of night demand
Reforecast every available horizon from one to four weeks after training on weeks 1-4, then 1-5 through 1-7. Each origin uses only its past. Compare copying the last week, averaging three weeks and a weekday model with a fading launch effect. Decay fits separate levels by weekday and one exponential slope per city and arm with a fixed two-week time constant.

{money(scores)}

Use {best} for the network because it minimizes weekly network MAE. For individual cities {scores.sort_values("city_week_mae").model.iloc[0]} has the lowest weekly MAE. The regional components below sum to the network prediction before rounding. MAE and RMSE are in orders. Overlapping validation windows and one four-week holdout limit confidence in this ranking.

{money(future)}

Expected orders by city, with full regional intervals in forecast_city.csv.

{money(regional.pivot(index="week", columns="city", values="orders").reset_index())}

The 95% model prediction bands simulate 2,000 refits using Poisson counts and shared lognormal weekly shocks calibrated to excess historical variation. They assume the observed fee mix, coverage and variation persist. Validation is too short to establish coverage. Do not use these as paid-only forecasts. City bounds are marginal and should not be summed."""
save("bonus", bonus)
memo = (
    memo.replace(
        "## Risk and next decision",
        f"""## Does daytime activity recover the loss?
Across all hours, adjusted contribution before fixed costs fell INR {-full.adjusted:.2f} per assigned user (95% CI for the difference {full.low:.2f} to {full.high:.2f}).

## Risk and next decision""",
    )
    .replace("narrow Mumbai hours", "test a minimum basket for free delivery in Mumbai")
    .replace(
        "Track paid repeat, service times and avoidable staffing expense.",
        "Growth should track paid repeat for four weeks. Operations should compare avoided shifts against lost variable margin and delivery delays.",
    )
)
save("cfo_memo", memo)
ai = """## AI judgment and decision log
An independent pandas test reads the original CSVs, keeps the last duplicate, infers UTC from the Z suffix and maps city from customers. It checks all twelve SQL outputs, including city ranks and assigned-user lift. This cross-check shares the assessment definitions and cannot verify a private answer key.\n\nAI wrote the pipeline, SQL, tests and narrative. No independent human sign-off has been obtained. Finance should verify refund policy and which costs can actually be avoided. Growth should choose a paid follow-up window before interpreting repeat as habit.

The first SQL draft used full-row DISTINCT. It left 319,394 deliveries versus 316,981 unique delivered IDs. Inspection showed alternate spellings and equivalent local and UTC clocks. Refunds attached more than once. Replacing DISTINCT with one canonical row per event ID restored the refund tie-out. Tests check normalized key consistency, fact uniqueness, event counts, time boundaries, joins and cost conservation. Dashboard tests exercise filter changes. The source formula governs primary CM. A sensitivity reverses the goods margin on refunded GMV."""
ai += f"""

## Review trail
1. The exact-row approach overstated deliveries by {319394 - answers[0].iloc[0, 0]:,}. The duplicate check compares normalized timestamps and commercial attributes. If they conflict, stop the release and reconcile upstream.
2. I checked how proportional store expenses affect the pricing comparison. A larger arm order share attracts more fixed cost even though staffing is unchanged. Allocated CM changes by INR {stats.loc["CM/user", "delta"]:.2f} per user versus INR {var.delta:.2f} before fixed costs. The latter answers the pricing question. Finance still needs to confirm capacity constraints.
3. The first forecast repeated a network total and used four one-step errors. The revision tests all available horizons, reports city errors separately and labels interval assumptions. The longest horizon has only one validation origin.
4. Human review remains necessary for refunds, avoidable store costs and paid retention. Automated assertions and independent calculations check implementation, without substituting for finance approval."""
save("ai_judgment", ai)
exp = f"""## Randomization and inference
{balance}

{table(sql("select arm,count(*) assigned,countif(nights>0) buyers,avg(pre_orders) pre_orders,avg(pre_gmv) pre_gmv from cohort group by arm"))}

Conversion means any delivered night order. Orders per assigned user is primary. Free minus control uses all assigned customers, including zeros. Ratio denominators use orders, buyers or gross GMV where labelled. Intervals use 2,000 within-arm customer bootstrap draws. Two-sided p-values use customer-level ratio influence standard errors and a normal reference. Secondary metrics are exploratory at 5%, without multiplicity correction. Buyer-only outcomes condition on treatment response. Relative lift is omitted when the control value is negative.

{stats.rename_axis("metric").reset_index().astype(object).fillna("n/a").to_markdown(index=False, floatfmt=".5g")}

## Does demand persist?
The first four weeks added {early.delta:.4f} orders per assigned user versus {late.delta:.4f} in the last four. A Welch test on each user's second-half minus first-half count gives p={welch(change, "change"):.3g}. The final week alone cannot predict paid retention. Repeat among night buyers was {answers[7].iloc[0, 0]:.2f}%.

{table(w[["wk", "arm", "users", "orders", "frequency", "conversion", "aov", "margin", "fee"]])}

Margin is allocated CM per assigned user. Allocating a shared bill by order loads more overhead onto higher-frequency customers. Use variable CM for incremental pricing decisions at unchanged capacity."""
exp += "\n\n" + robust
save("experiment", exp)
matrix = """## Decision matrix
|Action|Evidence|Expected impact|Risk|Priority|
|---|---|---|---|---|
|End blanket waiver|Variable CM falls|Recover fees|Volume loss|First|
|Paid Bengaluru pilot|Smallest gap|Test break-even|Demand elasticity|First|
|Consolidate weakest zones|High cost per order|Reduce staffed shifts|Slower service|First|
|Test Mumbai basket floor|Intermediate gap|Increase basket margin|Lower conversion|Next|"""
econ = f"""## From basket to contribution
The assessment asks whether midnight delivery covers its direct costs. Use original placement time and post-launch deliveries. Net GMV deducts refunds. Per cost_sheet.json revenue is 22% of GMV less discounts inside the margin base, plus fees. Subtract hourly rider, packaging and enabled store cost. A second view reverses 22% of refunds, taking night CM to INR {night.refund_adjusted:.2f} per order. Other overhead, retention value and cannibalization are outside this model.

{table(sql("select band,sum(gmv) gross,sum(discount) discounts,sum(refunded) refunds,sum(fee) fees,sum(revenue) revenue,sum(rider) riders,sum(pack) packaging,sum(overhead) stores,sum(cm) cm from ledger group by band"))}

{sql("select count(*) from calendar").iloc[0, 0]} enabled store-nights incur INR {night.fixed:,.0f}. Divide each bill across that store-night's orders. Empty nights post directly to city and week. Idle cost was INR {night.idle:.0f}. Before store charges night contributes INR {night.cm + night.fixed:,.0f}. At the observed mix, covering fixed expense requires {np.ceil(night.fixed * night.n / (night.cm + night.fixed)):,.0f} orders assuming unchanged capacity. Rider expense is already embedded in variable margin."""
econ += (
    "\n\n## Store coverage by market\n"
    + money(
        citycost[
            [
                "city",
                "orders",
                "variable_margin",
                "fixed",
                "fixed_coverage_pct",
                "break_even_orders",
                "cm_per_order",
                "refund_adjusted",
            ]
        ]
    )
    + "\n\nCoverage is contribution before store cost divided by the store bill. Break-even volume assumes constant mix, fees and staffing. Shorter hours alone save nothing if the shift still costs the same."
)
econ += f"""

## What if all customers paid the control fee?
{money(scenario)}

For each city, multiply control night contribution before store charges per assigned user by the full assigned population. Subtract the same eight-week store bill once. Low and high give approximate 95% sampling intervals from the control user standard error scaled by population. These are exploratory scenarios. They assume stable paid demand, service capacity and no spillovers. They exclude behavior after a waiver is withdrawn.

Bengaluru alone clears zero across its interval. Mumbai spans break-even. Hyderabad and Gurugram remain below zero even at their upper bounds. Test Bengaluru before adding shifts. In Mumbai, randomize a basket threshold against paid service and measure all-hours contribution per user. For the other markets, compare actual shift savings with lost variable contribution before closing a store."""
hours = sql(Path("sql/08_hourly.sql").read_text())
hours.to_csv(R / "hourly.csv", index=False)
worst = hours.loc[hours.cm_per_order.idxmin()]
hourly = f"""## Hourly unit economics
Each row covers a one-hour IST placement window across all cities since launch. AOV, revenue, rider, packaging, store cost and contribution per order are INR per delivered order. Total CM is INR for the whole window. Store cost follows each order's share of the store-night bill.

{money(hours)}

The weakest hour starts at {int(worst.hour_ist):02d}:00 IST, at INR {worst.cm_per_order:.2f} per order. A negative fully allocated margin does not establish that dropping the hour saves money. Compare lost variable contribution with the shift cost that can actually be avoided. Unallocated idle cost outside the hourly table was INR {night.idle:,.2f}."""
report = "\n\n".join(
    [
        "## Executive summary | CFO memo",
        memo,
        matrix,
        econ,
        hourly,
        exp,
        bonus,
        quality,
        ai,
        "# Appendix | SQL and results",
        appendix,
    ]
)
save("executive_report", report)


def pdf(name, s):
    c = Canvas(str(R / (name + ".pdf")), pagesize=(680, 880))
    c.setTitle("Zippto | Night Owl")

    def page():
        c.setFillColorRGB(0.05, 0.16, 0.26)
        c.rect(0, 820, 680, 60, fill=1, stroke=0)
        c.setFillColorRGB(1, 1, 1)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(40, 844, "ZIPPTO    /    NIGHT OWL     +     FINANCE & GROWTH")
        c.drawRightString(640, 844, str(c.getPageNumber()))
        return 776

    y = page()
    code = False
    for line in s.splitlines():
        if line.startswith("```"):
            code = not code
            continue
        heading = line.startswith("#")
        row = line.startswith("|")
        if not line:
            y -= 12 if name == "CFO_Memo" else 6
            continue
        if line.startswith("# Appendix"):
            c.showPage()
            y = page()
        font = (
            "Helvetica-Bold" if heading else "Courier" if row or code else "Helvetica"
        )
        size = 17 if heading else min(9, 995 / len(line)) if row else 9 if code else 12
        lines = (
            [line]
            if row
            else simpleSplit(line.strip("# ").replace("**", ""), font, size, 600)
        )
        if y < 45 + len(lines) * (size + 4) + (72 if heading else 0):
            c.showPage()
            y = page()
        c.setFont(font, size)
        c.setFillColorRGB(*((0.0, 0.42, 0.4) if heading else (0.08, 0.18, 0.28)))
        for part in lines:
            c.drawString(40, y, part)
            y -= size + (6 if name == "CFO_Memo" else 4)
    c.save()


pdf("CFO_Memo", memo)
publish(R / "executive_report.pdf", report, w, future)
for old, new in [
    ("executive_report", "Zippto_Night_Owl_Executive_Report"),
]:
    (R / (new + ".pdf")).write_bytes((R / (old + ".pdf")).read_bytes())
book = nb.v4.new_notebook()
book.cells = [
    nb.v4.new_markdown_cell(memo),
    nb.v4.new_code_cell(
        "import duckdb\n\ndb=duckdb.connect('../data/processed/owl.db',read_only=True)"
    ),
]
for label, q in zip(labels, qs):
    book.cells.extend(
        [
            nb.v4.new_markdown_cell(label),
            nb.v4.new_code_cell(f"db.sql({q.strip()!r}).df()"),
        ]
    )
book.cells.append(nb.v4.new_markdown_cell(exp + "\n" + bonus))
nb.write(book, "notebooks/analysis.ipynb")

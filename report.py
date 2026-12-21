from pathlib import Path

import duckdb
import nbformat as nb
import numpy as np
import pandas as pd
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas
from scipy.stats import chi2_contingency, chisquare, ttest_ind

from analysis import compare

R = Path("reports")
db = duckdb.connect("data/processed/owl.db", read_only=True)


def sql(q):
    return db.sql(q).df()


def table(t):
    return t.to_markdown(index=False, floatfmt=".5f")


def save(name, s):
    (R / (name + ".md")).write_text(s)


u = sql("from cohort")
f = sql("select *,1 n from fact where wk>0 and band='Night'")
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
quality = f"""## Reconciliation
{table(audit)}

Remove {answers[9].iloc[0, 0]:,} repeated event IDs first. Prefer app then alphabetical city after checking business fields and normalized time. Exclude test events and cancellations. Strip the final -R and aggregate negative refunds before joining to the sale. Refund value on delivered facts is INR {sql("select sum(refunded) from fact").iloc[0, 0]:,.2f}. No missing links. Blank promo codes mean no recorded code. Missing delivery times outside deliveries are left alone.

{table(mapping)}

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
End the broad fee waiver. Test paid service in Bengaluru, narrow Mumbai hours and review consolidation in Hyderabad and Gurugram before another expansion.

## The network loses money overnight
{night.n:,.0f} deliveries lost INR {-night.cm:,.0f} in eight weeks, or INR {-night.cpu:.2f} each. Day earned INR {answers[5].set_index("band").loc["Day", "cpu"]:.2f} per order.

## The gap varies by market
Bengaluru needs INR {-cities.Bengaluru:.2f} more per order to break even. Mumbai needs {-cities.Mumbai:.2f}, Gurugram {-cities.Gurugram:.2f} and Hyderabad {-cities.Hyderabad:.2f}.

## More orders did not cover lost fees
Waiving delivery raised orders per assigned user by {freq.lift_pct:.1f}% but reduced contribution before fixed costs by INR {-var.delta:.2f} per user (95% interval for the change {var.low:.2f} to {var.high:.2f}). Conversion changed by {100 * conv.delta:.2f} percentage points (p={conv.p:.3f}).

## Risk and next decision
Frequency lift fell from {lift.iloc[0]:.1f}% to {lift.iloc[-1]:.3f}% across the pilot. Repeat during a subsidy cannot establish retention after withdrawal. Track paid repeat, service times and avoidable staffing expense. Expand only where fully loaded contribution stays positive and service holds."""
save("cfo_memo", memo)
day = (
    u.assign(night_buyer=u.nights > 0, day_buyer=u.day_orders > 0)
    .groupby("night_buyer")
    .agg(
        users=("city", "size"),
        pre=("pre_orders", "mean"),
        post=("day_orders", "mean"),
        conversion=("day_buyer", "mean"),
        cm=("day_cm", "mean"),
    )
    .reset_index()
)
series = f.groupby("dt").size().to_numpy()


def forecast(y):
    return [y[-7:], y[-21:].reshape(3, 7).mean(0)]


errors = np.array([forecast(series[:i]) - series[i : i + 7] for i in range(28, 56, 7)])
mae = np.abs(errors).mean((0, 2))
rmse = np.sqrt((errors**2).mean((0, 2)))
best = mae.argmin()
pred = forecast(series)[best].sum()
radius = np.abs(errors[:, best].sum(1)).max()
future = pd.DataFrame(
    dict(week=range(9, 13), orders=pred, low=max(0, pred - radius), high=pred + radius)
)
future.to_csv(R / "forecast.csv", index=False)
bonus = f"""## Daytime association
{table(day)}

Compare all assigned users by eventual night purchase. Pre and post are daytime orders per user in equal windows. Post-launch means are similar. Self-selection and different prior activity limit causal interpretation.

## Four weeks of night demand
Rolling one-week forecasts for weeks 5 through 8 use only earlier weeks. Last-week weekday copy scored MAE {mae[0]:.2f}, RMSE {rmse[0]:.2f} daily orders. A three-week same-weekday mean scored {mae[1]:.2f} and {rmse[1]:.2f}. Repeat the lower MAE profile with unchanged pricing and coverage. The empirical prediction band uses the largest absolute weekly validation error. Four errors cannot establish reliable coverage or capture policy changes.

{table(future)}"""
save("bonus", bonus)
ai = """## AI judgment and decision log
AI wrote the pipeline, SQL, tests and narrative. No independent human sign-off has been obtained. Finance should verify refund policy and which costs can actually be avoided. Growth should choose a paid follow-up window before interpreting repeat as habit.

The first SQL draft used full-row DISTINCT. It left 319,394 deliveries versus 316,981 unique delivered IDs. Inspection showed alternate spellings and equivalent local and UTC clocks. Refunds attached more than once. Replacing DISTINCT with one canonical row per event ID restored the refund tie-out. Tests check normalized key consistency, fact uniqueness, event counts, time boundaries, joins and cost conservation. Dashboard tests exercise filter changes. The source formula governs primary CM. A sensitivity reverses the goods margin on refunded GMV."""
save("ai_judgment", ai)
exp = f"""## Randomization and inference
{balance}

{table(sql("select arm,count(*) assigned,countif(nights>0) buyers,avg(pre_orders) pre_orders,avg(pre_gmv) pre_gmv from cohort group by arm"))}

Conversion means any delivered night order. Orders per assigned user is primary. Free minus control uses all assigned customers, including zeros. Ratio denominators use orders, buyers or gross GMV where labelled. Intervals use 2,000 within-arm customer bootstrap draws. Two-sided p-values use customer-level ratio influence standard errors and a normal reference. Secondary metrics are exploratory at 5%, without multiplicity correction. Buyer-only outcomes condition on treatment response. Negative control CM makes its relative lift misleading.

{stats.rename_axis("metric").reset_index().to_markdown(index=False, floatfmt=".5g")}

## Does demand persist?
The first four weeks added {early.delta:.4f} orders per assigned user versus {late.delta:.4f} in the last four. A Welch test on each user's second-half minus first-half count gives p={welch(change, "change"):.3g}. The final week alone cannot predict paid retention. Repeat among night buyers was {answers[7].iloc[0, 0]:.2f}%.

{table(w[["wk", "arm", "users", "orders", "frequency", "conversion", "aov", "margin", "fee"]])}

Margin is allocated CM per assigned user. Allocating a shared bill by order loads more overhead onto higher-frequency customers. Use variable CM for incremental pricing decisions at unchanged capacity."""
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
report = "\n\n".join(
    [
        memo,
        matrix,
        econ,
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
            y -= 16 if name == "cfo_memo" else 6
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
            y -= size + (7 if name == "cfo_memo" else 4)
    c.save()


pdf("cfo_memo", memo)
pdf("executive_report", report)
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

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from analysis import compare
from src.design import (
    STYLE,
    brand,
    heading,
    overview_charts,
    plot,
    spotlight,
    summary_cards,
)
from src.pipeline import build
from src.questions import EXAMPLES, answer

st.set_page_config(page_title="Night Owl | Zippto", layout="wide", page_icon="🌙")
st.html(STYLE)


@st.cache_resource
def load():
    from pathlib import Path

    import duckdb

    d = (
        duckdb.connect("data/processed/owl.db", read_only=True)
        if Path("data/processed/owl.db").exists()
        else build()
    )
    frames = [
        d.sql(q).df()
        for q in [
            "from ledger",
            "from cohort",
            "select customer_id,city,dt,wk,h,band,arm,1 n,gmv,revenue,cm,variable_cm,refunded,timely from fact where wk>0",
            "from audit",
        ]
    ]
    d.close()
    return frames


try:
    ledger, u, f, a = load()
except Exception:
    st.error("Data unavailable. Run python src/pipeline.py and restart.")
    st.stop()
with st.sidebar:
    brand()
    page = st.radio(
        "NIGHT OWL",
        [
            "Executive overview",
            "City performance",
            "Unit economics",
            "Experiment",
            "Customer behavior",
            "Data quality",
            "Demand outlook",
            "Ask the data",
        ],
        label_visibility="collapsed",
    )
    st.html('<div class="owl-cap owl-filters">Filters</div>')
    cities = st.multiselect("City", sorted(u.city.unique()), placeholder="All cities")
    band = st.selectbox("Hour band", ["All", "Night", "Day"])
    week = st.multiselect("Launch week", list(range(1, 9)), placeholder="All weeks")
    arm = st.selectbox("Assignment", ["All", "control", "free_delivery"])
    dates = st.date_input("Dates · IST", (ledger.dt.min(), ledger.dt.max()))
    hours = st.multiselect("Hour starting", list(range(24)), placeholder="All hours")
if len(dates) != 2:
    st.stop()


def cut(t):
    if cities:
        t = t[t.city.isin(cities)]
    if arm != "All":
        t = t[t.arm == arm]
    if "dt" in t:
        t = t[t.dt.between(*map(pd.Timestamp, dates))]
        if week:
            t = t[t.wk.isin(week)]
        if hours:
            t = t[t.h.isin(hours)]
        if band != "All":
            t = t[t.band == band]
    return t


x, y, z = map(cut, [ledger, u, f])
heading(page, dates)
if not x.n.sum():
    st.info("No deliveries in this selection.")
    st.stop()


def display_table(data, **options):
    names = {
        "wk": "Week",
        "h": "Hour",
        "arm": "Assignment",
        "n": "Deliveries",
        "gmv": "GMV",
        "net": "Net GMV",
        "cm": "Contribution",
        "per_order": "CM / order",
        "pack": "Packaging",
        "aov": "AOV",
        "timely": "On time",
        "on_time_pct": "On time %",
        "margin_pct": "Margin %",
        "refund_pct": "Refund %",
        "pre_gmv": "Prior GMV",
        "pre_orders": "Prior orders",
        "paid_cm": "Paid CM",
        "cm_per_order": "CM / order",
        "p": "p-value",
        "lift_pct": "Lift %",
        "low": "Lower 95%",
        "high": "Upper 95%",
        "break_even_volume": "Break-even orders",
        "overhead": "Store cost",
    }
    st.dataframe(
        data.rename(
            columns={
                c: names.get(c, str(c).replace("_", " ").capitalize())
                for c in data.columns
            }
        ),
        width="stretch",
        **options,
    )


def roll(keys):
    b = (
        x.groupby(keys)[
            [
                "n",
                "gmv",
                "refunded",
                "fee",
                "discount",
                "revenue",
                "rider",
                "pack",
                "overhead",
                "idle",
                "cm",
                "timely",
            ]
        ]
        .sum()
        .reset_index()
    )
    return b.assign(
        net=b.gmv - b.refunded,
        per_order=b.cm / b.n,
        aov=b.gmv / b.n,
        refund_pct=100 * b.refunded / b.gmv,
        on_time_pct=100 * b.timely / b.n,
        margin_pct=100 * b.cm / b.revenue,
    )


def chart(t, k, v, color=None, line=False):
    labels = {
        "n": "Deliveries",
        "cm": "Contribution (INR)",
        "per_order": "Contribution per delivery (INR)",
        "wk": "Launch week",
        "city": "City",
        "band": "Time band",
        "arm": "Assignment",
        "h": "Hour IST",
        "margin": "CM per assigned user (INR)",
        "frequency": "Orders per assigned user",
        "conversion": "Buyer share",
        "aov": "AOV (INR)",
        "rider_per_order": "Rider cost per order (INR)",
    }
    fig = (px.line if line else px.bar)(
        t,
        x=k,
        y=v,
        color=color,
        color_discrete_sequence=["#227f79", "#6375ad", "#335789", "#99558A"],
        labels=labels,
        title="<b>" + labels.get(v, v.title()) + "</b>",
    )
    fig.update_yaxes(title=None)
    if v == "conversion":
        fig.update_yaxes(tickformat=".1%")
    if line:
        fig.update_traces(mode="lines+markers", line_width=2.5, marker_size=7)
    else:
        fig.update_layout(barmode="group")
    fig.update_layout(
        legend=dict(orientation="h", y=-0.25),
        height=350,
        margin=dict(t=65, b=18, l=22, r=24),
    )
    plot(fig)


night = z[z.band == "Night"]


def waterfall():
    b = x.sum(numeric_only=True)
    plot(
        go.Figure(
            go.Waterfall(
                increasing_marker_color="#227f79",
                decreasing_marker_color="#bb6552",
                totals_marker_color="#304a69",
                x=[
                    "GMV",
                    "Discount",
                    "Goods cost",
                    "Fee",
                    "Revenue",
                    "Riders",
                    "Packaging",
                    "Stores",
                    "CM",
                ],
                measure=[
                    "absolute",
                    "relative",
                    "relative",
                    "relative",
                    "total",
                    "relative",
                    "relative",
                    "relative",
                    "total",
                ],
                y=[
                    b.gmv,
                    -b.discount,
                    b.revenue - b.fee - b.gmv + b.discount,
                    b.fee,
                    0,
                    -b.rider,
                    -b.pack,
                    -b.overhead,
                    0,
                ],
            )
        )
    )


if page == "Executive overview":
    b = x.sum(numeric_only=True)
    summary = roll("band").set_index("band")
    spotlight(summary)
    scope = "Day and night" if len(summary) == 2 else summary.index[0] + " only"
    st.html(
        f'<div class="owl-cap" style="color:#576a80;margin-top:6px">{scope} &nbsp; / &nbsp; Selected totals</div>'
    )
    summary_cards(b, len(night))
    overview_charts(roll)
    st.subheader("Performance comparison")
    left, right = st.columns(2)
    with left:
        chart(roll(["wk", "band"]), "wk", "n", "band", True)
    with right:
        chart(roll(["wk", "band"]), "wk", "cm", "band", True)
    chart(roll(["city", "band"]), "city", "per_order", "band")
    with st.expander("View detailed figures"):
        display_table(roll("band").round(2), hide_index=True)
    st.subheader("From GMV to contribution")
    waterfall()
elif page == "City performance":
    chart(roll(["city", "band"]), "city", "per_order", "band")
    gap = roll(["city", "band"]).query("band == 'Night'").copy()
    if len(gap):
        gap["variable"] = gap.cm + gap.overhead
        gap["break_even_volume"] = np.ceil(
            gap.overhead * gap.n / gap.variable.where(gap.variable > 0)
        )
        gap["extra_orders"] = (gap.break_even_volume - gap.n).clip(lower=0)
        st.subheader("Night break-even at selected mix")
        st.caption(
            "Current variable contribution per delivery and allocated store costs held constant. A filtered slice may cover only part of a shift."
        )
        display_table(
            gap[
                [
                    "city",
                    "n",
                    "per_order",
                    "cm",
                    "overhead",
                    "break_even_volume",
                    "extra_orders",
                ]
            ].sort_values("per_order", ascending=False),
            hide_index=True,
        )
    with st.expander("Paid service scenario · full launch period"):
        paid = pd.read_csv("reports/paid_scenario.csv")
        if cities:
            paid = paid[paid.city.isin(cities)]
        st.caption(
            "Only the city filter applies. Scale control variable margin per assigned user to all assignments, then deduct the full store bill. Bars show 95% sampling intervals at unchanged capacity. Actual waiver withdrawal may change behavior."
        )
        fig = px.scatter(
            paid,
            x="paid_cm",
            y="city",
            error_x=paid.high - paid.paid_cm,
            labels={"paid_cm": "Estimated contribution (INR)", "city": "City"},
        )
        fig.add_vline(x=0, line_dash="dot")
        plot(fig)
        display_table(paid.round(2), hide_index=True)
    st.subheader("City totals")
    display_table(roll("city").sort_values("net", ascending=False))
    st.subheader("Store detail")
    display_table(roll(["city", "store_id", "band"]), hide_index=True)
elif page == "Unit economics":
    st.subheader("From basket value to contribution")
    waterfall()
    b = x.sum(numeric_only=True)
    st.write(
        f"Idle store cost INR {b.idle:,.0f} · Orders to cover fixed cost at current mix {b.overhead * b.n / (b.cm + b.overhead):,.1f}"
        if b.cm + b.overhead > 0
        else "No break-even at this mix"
    )
    t = roll("h")
    t["rider_per_order"] = t.rider / t.n
    chart(t, "h", "rider_per_order")
    plot(
        px.imshow(
            roll(["city", "h"]).pivot(index="city", columns="h", values="per_order"),
            color_continuous_scale="RdBu",
            color_continuous_midpoint=0,
            title="CM per delivery by local hour",
        )
    )
    display_table(t)
elif page == "Experiment":
    st.caption(
        "Night only · ITT includes zero orders. Balance uses pre-launch data. CI for free minus control, normal approximation. Filtered comparisons are exploratory."
    )
    display_table(
        y.groupby("arm").agg(
            assigned=("city", "size"),
            pre_orders=("pre_orders", "mean"),
            pre_gmv=("pre_gmv", "mean"),
        )
    )
    if night.empty:
        st.info("Include night hours to see experiment outcomes.")
    else:
        if arm == "All":
            contrasts = compare(y, night)
            if not contrasts.empty:
                primary = contrasts.loc["Orders/user"]
                inc = contrasts.loc["Variable CM/user"]
                st.info(
                    f"Waiver effect · {primary.delta:+.4f} orders per assigned user · ₹{inc.delta:+.2f} contribution per user before fixed costs"
                )
                display_table(contrasts)
                st.caption(
                    "Delta = free minus control. Low and high bound the 95% interval for delta. Conversion and repeat are fractions. Buyer metrics condition on a purchase."
                )

        else:
            st.write("Select both groups for inference.")
        t = (
            night.groupby(["arm", "wk"])
            .agg(
                orders=("n", "sum"),
                buyers=("customer_id", "nunique"),
                margin=("cm", "sum"),
                aov=("gmv", "mean"),
            )
            .reset_index()
        )
        t["frequency"] = t.orders / t.arm.map(y.arm.value_counts())
        t["conversion"] = t.buyers / t.arm.map(y.arm.value_counts())
        t["margin"] = t.margin / t.arm.map(y.arm.value_counts())
        st.subheader("Weekly trends")
        for pair in [("frequency", "conversion"), ("margin", "aov")]:
            for column, v in zip(st.columns(2), pair):
                with column:
                    chart(t, "wk", v, "arm", True)
elif page == "Customer behavior":
    counts = night.customer_id.value_counts()
    if len(counts):
        st.metric("Repeat among night buyers", f"{(counts >= 2).mean():.1%}")
    chart(
        counts.value_counts().rename_axis("orders").reset_index(name="buyers"),
        "orders",
        "buyers",
    )
    g = y.assign(
        month=y.signup_date.dt.strftime("%Y-%m"),
        nights=y.customer_id.map(counts).fillna(0),
        days=y.customer_id.map(z[z.band == "Day"].customer_id.value_counts()).fillna(0),
    )
    display_table(
        g.groupby(["month", g.nights.gt(0).rename("night buyer")]).agg(
            users=("days", "size"),
            day_frequency=("days", "mean"),
            night_frequency=("nights", "mean"),
        )
    )
elif page == "Data quality":
    st.write("Source reconciliation · all 16 weeks, independent of filters")
    display_table(a.T.rename(columns={0: "Events or INR"}))
    st.write(
        f"Removed {a.raw_rows.iloc[0] - a.unique_events.iloc[0]:,} duplicate event IDs. Converted legacy UTC timestamps before assigning hours. Matched refunds to the original delivery and normalized city using the store."
    )

    st.write("Filtered deliveries and refunds")
    display_table(roll("band"))
elif page == "Demand outlook":
    st.caption(
        "Fixed forecast from all eight launch weeks · Both arms · All night hours. Only the sidebar city filter applies to projections."
    )
    import pathlib

    root = pathlib.Path("reports")
    fc = pd.read_csv(root / "forecast_city.csv")
    if cities:
        fc = fc[fc.city.isin(cities)]
    pred = fc.groupby("week").orders.sum()
    actual = ledger[ledger.band == "Night"]
    if cities:
        actual = actual[actual.city.isin(cities)]
    history = actual.groupby("wk").n.sum()
    fig = go.Figure()
    fig.add_scatter(
        x=history.index,
        y=history.values,
        mode="lines+markers",
        name="Actual",
        line_color="#007E79",
    )
    fig.add_scatter(
        x=[8, *pred.index],
        y=[history.iloc[-1], *pred.values],
        mode="lines+markers",
        name="Forecast",
        line=dict(color="#C25729", dash="dash"),
    )
    if len(cities) in [0, 1, 4]:
        bounds = fc if len(cities) == 1 else pd.read_csv(root / "forecast.csv")
        fig.add_scatter(
            x=[*bounds.week, *bounds.week[::-1]],
            y=[*bounds.high, *bounds.low[::-1]],
            fill="toself",
            mode="none",
            fillcolor="rgba(194,87,41,.16)",
            name="95% prediction band",
        )
    fig.update_layout(
        title="Weekly night deliveries · unchanged fee mix", xaxis_title="Launch week"
    )
    plot(fig)
    display_table(fc.round(1), hide_index=True)
    st.caption(
        "Separate city limits cannot be added. The Decay model minimizes network weekly error. Last week performs better at city level. Only one four-week backtest was possible."
    )
    display_table(pd.read_csv(root / "scores.csv").round(2), hide_index=True)
    st.download_button("Export projections", fc.to_csv(index=False), "outlook.csv")
else:
    st.caption(
        "Ask one question about the current selection. Customer metrics default to night. Last week means the latest selected launch week."
    )
    example = st.selectbox("Example questions", EXAMPLES)
    q = st.text_input(
        "Ask in your own words",
        placeholder="Which city has the highest night AOV?",
        max_chars=180,
    )
    try:
        metric, query, result = answer(q.strip() or example, x, y, z)
        st.subheader(metric.title())
        if result.empty or result.value.isna().all():
            st.info("No matching observations. Check the sidebar filters.")
        else:
            display_table(result.round(5), hide_index=True)
            st.download_button(
                "Export answer", result.to_csv(index=False), "answer.csv"
            )
        st.caption(
            "SQL runs on the sidebar selection. Named cities and assignment restrictions also narrow the eligible customer table."
        )
        st.code(query, language="sql")
    except ValueError as error:
        st.warning(str(error))
st.caption(
    "Night = 00:00–03:59. CM follows the cost sheet before refund reversal. Net GMV deducts refunds. Hour and assignment slices exclude unallocated idle costs."
)
with st.expander("Inspect city × week × hour"):
    out = roll(["city", "wk", "h", "arm"])
    display_table(out)
    st.download_button("Export CSV", out.to_csv(index=False), "selection.csv")

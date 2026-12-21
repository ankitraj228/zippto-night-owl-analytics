import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from analysis import compare
from src.pipeline import build

st.set_page_config(page_title="Night Owl | Zippto", layout="wide")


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
    st.title("◒  Zippto")
    page = st.radio(
        "NIGHT OWL",
        [
            "Executive overview",
            "City performance",
            "Unit economics",
            "Experiment",
            "Customer behavior",
            "Data quality",
            "Ask the data",
        ],
    )
    cities = st.multiselect("City", sorted(u.city.unique()))
    band = st.selectbox("Hour band", ["All", "Night", "Day"])
    week = st.multiselect("Launch week", list(range(1, 9)))
    arm = st.selectbox("Assignment", ["All", "control", "free_delivery"])
    dates = st.date_input("Dates · IST", (ledger.dt.min(), ledger.dt.max()))
    hours = st.multiselect("Hour starting", list(range(24)))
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
st.caption(
    "OPERATIONS   /   NIGHT OWL     •     INR     /     IST     •     SINCE 28 SEP 2026"
)
st.title(page)
if not x.n.sum():
    st.info("No deliveries in this selection.")
    st.stop()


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
    fig = (px.line if line else px.bar)(
        t,
        x=k,
        y=v,
        color=color,
        color_discrete_sequence=["#008881", "#E17D44", "#335789", "#99558A"],
        title=v.replace("_", " ").title() + " by " + k,
    )
    fig.update_layout(height=310, margin=dict(t=45, b=10, l=10, r=10))
    st.plotly_chart(fig, width="stretch")


night = z[z.band == "Night"]


def waterfall():
    b = x.sum(numeric_only=True)
    st.plotly_chart(
        go.Figure(
            go.Waterfall(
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
    vals = {
        "Deliveries": b.n,
        "Net GMV": b.gmv - b.refunded,
        "AOV": b.gmv / b.n,
        "Contribution": b.cm,
        "CM / order": b.cm / b.n,
        "Night %": 100 * len(night) / b.n,
        "On time %": 100 * b.timely / b.n,
        "Refund %": 100 * b.refunded / b.gmv,
    }
    for i, (k, v) in enumerate(vals.items()):
        if i % 4 == 0:
            cols = st.columns(4)
        cols[i % 4].metric(
            k, f"{v:,.0f}" if i in [0, 1, 3] else f"{v:,.2f}", border=True
        )
    left, right = st.columns(2)
    with left:
        chart(roll(["wk", "band"]), "wk", "n", "band", True)
    with right:
        chart(roll(["wk", "band"]), "wk", "cm", "band", True)
    chart(roll(["city", "band"]), "city", "per_order", "band")
    st.dataframe(roll("band"))
    waterfall()
elif page == "City performance":
    chart(roll(["city", "band"]), "city", "per_order", "band")
    st.dataframe(roll("city").sort_values("net", ascending=False))
    st.dataframe(roll(["city", "store_id", "band"]))
elif page == "Unit economics":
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
    st.plotly_chart(
        px.imshow(
            roll(["city", "h"]).pivot(index="city", columns="h", values="per_order"),
            color_continuous_scale="RdBu",
            color_continuous_midpoint=0,
            title="CM per delivery by local hour",
        )
    )
    st.dataframe(t)
elif page == "Experiment":
    st.caption(
        "Night only · ITT includes zero orders. Balance uses pre-launch data. CI for free minus control, normal approximation. Filtered comparisons are exploratory."
    )
    st.dataframe(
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
            st.dataframe(compare(y, night))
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
        for v in ["frequency", "conversion", "margin", "aov"]:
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
    st.dataframe(
        g.groupby(["month", g.nights.gt(0).rename("night buyer")]).agg(
            users=("days", "size"),
            day_frequency=("days", "mean"),
            night_frequency=("nights", "mean"),
        )
    )
elif page == "Data quality":
    st.write("Source reconciliation · all 16 weeks, independent of filters")
    st.dataframe(a.T)
    st.write("Filtered deliveries and refunds")
    st.dataframe(roll("band"))
else:
    q = st.selectbox(
        "Choose a question",
        [
            "Lowest night margin per order?",
            "Night AOV in last selected week?",
            "Most expensive rider hour?",
            "Night refund rates by city?",
            "Compare night conversion?",
        ],
    )
    t = roll(["city", "band"])
    t = t[t.band == "Night"]
    if q.startswith("Lowest"):
        st.dataframe(t.nsmallest(1, "per_order"))
    elif q.startswith("Night AOV"):
        st.write(night[night.wk == x.wk.max()].gmv.mean())
    elif q.startswith("Most"):
        r = roll("h")
        st.dataframe(r.assign(cost=r.rider / r.n).nlargest(1, "cost"))
    elif q.startswith("Compare"):
        st.write(
            y.assign(converted=y.customer_id.isin(night.customer_id))
            .groupby("arm")
            .converted.mean()
        )
    else:
        st.dataframe(t[["city", "refund_pct"]])
st.caption(
    "Night = 00:00–03:59. CM follows the cost sheet before refund reversal. Net GMV deducts refunds. Hour and assignment slices exclude unallocated idle costs."
)
with st.expander("Inspect city × week × hour"):
    out = roll(["city", "wk", "h", "arm"])
    st.dataframe(out)
    st.download_button("Export CSV", out.to_csv(index=False), "selection.csv")

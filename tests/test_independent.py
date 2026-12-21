"""Reconstruct the answer key from CSVs without using the SQL cleaning model."""

import json
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
import pytest


@pytest.fixture(scope="module")
def answers():
    raw = Path("data/raw")

    def read(name):
        return pd.read_csv(raw / f"{name}.csv")

    o = read("orders")
    stores = read("stores")
    rate = read("cost_rider_by_hour").set_index("hour").rider_cost_per_order
    cost = json.loads((raw / "cost_sheet.json").read_text())
    assignment = read("experiment_assignment").set_index("customer_id").experiment_group
    # ISO Z suffix, not source system, decides which rows to localize here.
    utc = o.created_at.str.endswith("Z")
    local = pd.to_datetime(
        o.created_at.str.removesuffix("Z"), format="mixed"
    ) + pd.to_timedelta(utc.astype(int) * 330, unit="m")
    events = o.assign(local=local).drop_duplicates("order_id", keep="last")
    valid = events[~events.is_test]
    sales = valid[valid.status == "DELIVERED"].copy()
    refund = valid[valid.status == "REFUNDED"].copy()
    refund.index = refund.order_id.str.removesuffix("-R")
    sales["refunded"] = -sales.order_id.map(refund.gmv).fillna(0)
    sales["net"] = sales.gmv - sales.refunded
    sales["city"] = sales.customer_id.map(
        read("customers").set_index("customer_id").city
    )
    post = sales[sales.local >= "2026-09-28"].copy()
    post["band"] = np.where(post.local.dt.hour < 4, "Night", "Day")
    post["timely"] = post.delivered_minutes <= post.promised_minutes
    post["margin"] = (
        (post.gmv - post.discount) * cost["gross_margin_on_goods"]
        + post.delivery_fee
        - post.local.dt.hour.map(rate)
        - cost["packaging_cost_per_order"]
    )
    nights = post[post.band == "Night"]
    counts = nights.customer_id.value_counts()
    bycity = nights.groupby("city").margin
    daily = (
        stores[stores.night_enabled].groupby("city").size()
        * cost["night_store_cost_per_store_per_night_inr"]
    )
    fixed = daily * len(pd.date_range("2026-09-28", "2026-11-22"))
    bands = post.groupby("band")
    cm = bands.margin.sum()
    cm.loc["Night"] -= fixed.sum()
    freq = assignment.index.to_series().map(counts).fillna(0).groupby(assignment).mean()
    expected = [
        len(sales),
        post.groupby("city").net.sum(),
        100 * len(nights) / len(post),
        bands.gmv.mean(),
        100 * bands.timely.mean(),
        cm / bands.size(),
        (bycity.sum() - fixed) / bycity.size(),
        100 * (counts >= 2).mean(),
        100 * bands.refunded.sum() / bands.gmv.sum(),
        len(o) - len(events),
        utc.sum(),
        freq,
    ]
    with duckdb.connect("data/processed/owl.db", read_only=True) as db:
        computed = [
            db.sql(q).df()
            for q in Path("sql/05_business_questions.sql")
            .read_text()
            .strip(";\n")
            .split(";")
        ]
    return expected, computed


@pytest.mark.parametrize("number", range(1, 13))
def test_business_answer(answers, number):
    expected, computed = answers
    a, b = expected[number - 1], computed[number - 1]
    if isinstance(a, pd.Series):
        actual = b.set_index(b.columns[0])["cpu" if number == 6 else b.columns[1]]
        assert set(actual.index) == set(a.index)
        np.testing.assert_allclose(actual.loc[a.index], a, rtol=1e-10, atol=1e-6)
        if number == 12:
            assert b.lift_pct.max() == pytest.approx(
                (a.free_delivery / a.control - 1) * 100
            )
        if number == 7:
            assert b.iloc[0].city == a.idxmin()
        if number == 2:
            assert list(b.city) == list(a.sort_values(ascending=False).index)
    else:
        assert b.iloc[0, 0] == pytest.approx(a)


def test_assignment_integrity():
    with duckdb.connect("data/processed/owl.db", read_only=True) as db:
        assert (
            db.sql("""select count(*) from experiment_assignment a join customers using(customer_id)
   where assigned_at<>date '2026-09-28' or signup_date>assigned_at or experiment_group not in ('control','free_delivery')""").fetchall()
            == [(0,)]
        )
        assert (
            db.sql("""select count(*) from fact where band='Night' and
     (wk<1 or not night_enabled or (arm='free_delivery' and delivery_fee<>0) or (arm='control' and delivery_fee<=0))""").fetchall()
            == [(0,)]
        )


def test_forecast_reconciliation():
    regional = pd.read_csv("reports/forecast_city.csv")
    network = pd.read_csv("reports/forecast.csv")
    assert len(regional) == 16 and len(network) == 4
    np.testing.assert_allclose(regional.groupby("week").orders.sum(), network.orders)
    for t in [regional, network]:
        assert ((t.low >= 0) & (t.low < t.orders) & (t.orders < t.high)).all()
    folds = pd.read_csv("reports/backtest.csv")
    assert (folds.horizon + folds.train_weeks <= 8).all()
    assert folds.groupby("model").size().eq(10).all()


def test_paid_scenario():
    t = pd.read_csv("reports/paid_scenario.csv").set_index("city")
    with duckdb.connect("data/processed/owl.db", read_only=True) as d:
        controls = (
            d.sql(
                "select city,sum(variable_cm) variable from fact where band='Night' and arm='control' and wk>0 group by city"
            )
            .df()
            .set_index("city")
        )
    expected = controls.variable * t.assigned / t.controls - t.fixed
    np.testing.assert_allclose(t.paid_cm, expected.loc[t.index])
    assert ((t.low < t.paid_cm) & (t.high > t.paid_cm)).all()

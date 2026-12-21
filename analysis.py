import numpy as np
import pandas as pd
from scipy.stats import norm


def compare(users, f, boot=0):
    x = (
        users[["customer_id", "arm"]]
        .merge(
            f.groupby("customer_id")[
                ["n", "gmv", "revenue", "cm", "variable_cm", "refunded", "timely"]
            ].sum(),
            on="customer_id",
            how="left",
        )
        .fillna(0)
    )
    x["users"] = 1
    x["buyers"] = (x.n > 0).astype(int)
    x["repeat"] = (x.n >= 2).astype(int)
    metrics = {
        "Conversion": "buyers/users",
        "Orders/user": "n/users",
        "GMV/user": "gmv/users",
        "Revenue/user": "revenue/users",
        "CM/user": "cm/users",
        "Variable CM/user": "variable_cm/users",
        "Orders/buyer": "n/buyers",
        "AOV": "gmv/n",
        "CM/order": "cm/n",
        "Repeat among buyers": "repeat/buyers",
        "Refund share": "refunded/gmv",
        "On time": "timely/n",
    }
    arms = []
    for arm in ["control", "free_delivery"]:
        g = x[x.arm == arm]
        if len(g) < 2:
            return pd.DataFrame()
        a = g.drop(columns=["customer_id", "arm"]).to_numpy(float)
        cols = list(g.drop(columns=["customer_id", "arm"]))

        def ratios(t):
            return np.array(
                [
                    t[..., cols.index(m)] / t[..., cols.index(d)]
                    for m, d in map(lambda s: s.split("/"), metrics.values())
                ]
            )

        with np.errstate(invalid="ignore", divide="ignore"):
            r = ratios(a.sum(0))
            se = np.array(
                [
                    (g[m] - v * g[d]).std() / np.sqrt(len(g)) / g[d].mean()
                    for v, (m, d) in zip(r, [s.split("/") for s in metrics.values()])
                ]
            )
            rng = np.random.default_rng(81 + len(arms))
            samples = np.array(
                [
                    ratios(a[rng.integers(len(g), size=len(g))].sum(0))
                    for _ in range(boot)
                ]
            )
            arms.append((r, se, samples))
    (c, s, b), (t, u, h) = arms
    diff = t - c
    with np.errstate(invalid="ignore", divide="ignore"):
        err = np.hypot(s, u)
        lo, hi = (
            np.percentile(h - b, [2.5, 97.5], axis=0)
            if boot
            else (diff - 1.96 * err, diff + 1.96 * err)
        )
        return pd.DataFrame(
            dict(
                control=c,
                free=t,
                delta=diff,
                lift_pct=np.where(c > 0, 100 * diff / c, np.nan),
                low=lo,
                high=hi,
                p=2 * norm.sf(abs(diff / err)),
            ),
            index=list(metrics),
        )

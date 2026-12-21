"""Customer-level contrasts and rolling-origin night demand forecasts."""

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests


def contrasts(users, exposure, outcomes):
    # Control for pre-treatment variables only in randomized comparisons.
    base = users[["tenure", "pre_orders", "pre_gmv"]].astype(float)
    base = (base - base.mean()) / base.std()
    base["pre_active"] = (users.pre_orders > 0).astype(int)
    base = base.join(pd.get_dummies(users.city, drop_first=True, dtype=float))
    if exposure == "buyer":
        base["waiver"] = users.waiver
    base[exposure] = users[exposure]
    design = sm.add_constant(base.astype(float))
    rows = []
    for key in outcomes:
        m = sm.OLS(users[key].astype(float), design).fit(cov_type="HC3")
        a, b = users.groupby(exposure)[key].mean()
        lo, hi = m.conf_int().loc[exposure]
        rows.append([key, a, b, b - a, m.params[exposure], lo, hi, m.pvalues[exposure]])
    result = pd.DataFrame(
        rows,
        columns=[
            "outcome",
            "base",
            "exposed",
            "raw_gap",
            "adjusted",
            "low",
            "high",
            "p",
        ],
    )
    result["holm_p"] = multipletests(result.p, method="holm")[1]
    return result


def demand(f):
    # Calendar grid preserves zeros. Each column is a city x assignment cell.
    counts = (
        f.groupby(["dt", "city", "arm"]).size().unstack(["city", "arm"], fill_value=0)
    )
    counts = counts.reindex(
        pd.date_range(counts.index.min(), counts.index.max()), fill_value=0
    )
    obs = counts.to_numpy().reshape(-1, 7, counts.shape[1])
    cities = counts.columns.get_level_values("city").unique()
    city_mat = (
        counts.columns.get_level_values("city").to_numpy()[:, None] == cities.to_numpy()
    ).astype(int)

    def project(history, horizon):
        # Weekday-specific levels, with a pooled across-weekdays transient component per cell.
        weeks = len(history)
        age = np.arange(weeks)
        decay = np.exp(-age / 2)
        future = np.exp(-(weeks + np.arange(horizon)) / 2)
        slope = (
            (decay - decay.mean())
            @ history.mean(axis=1)
            / np.sum((decay - decay.mean()) ** 2)
        )
        profile = history.mean(axis=0) + (future - decay.mean())[:, None, None] * slope
        return {
            "Last week": np.repeat(history[-1:], horizon, axis=0),
            "Three-week mean": np.repeat(
                history[-3:].mean(axis=0, keepdims=True), horizon, axis=0
            ),
            "Decay": np.maximum(profile, 0),
        }

    trials = []
    for origin in range(4, len(obs)):
        horizon = min(4, len(obs) - origin)
        for model, paths in project(obs[:origin], horizon).items():
            misses = (paths - obs[origin : origin + horizon]) @ city_mat
            for i, err in enumerate(misses):
                trials.append(
                    [
                        origin,
                        i + 1,
                        model,
                        np.abs(err).mean(),
                        (err**2).mean(),
                        err.sum(),
                        np.abs(err.sum(axis=0)).mean(),
                    ]
                )
    trials = pd.DataFrame(
        trials,
        columns=[
            "train_weeks",
            "horizon",
            "model",
            "city_day_mae",
            "city_day_mse",
            "network_error",
            "city_week_mae",
        ],
    )
    scores = (
        trials.groupby("model")
        .agg(
            city_week_mae=("city_week_mae", "mean"),
            city_day_mae=("city_day_mae", "mean"),
            city_day_rmse=("city_day_mse", lambda x: np.sqrt(x.mean())),
            network_mae=("network_error", lambda x: x.abs().mean()),
            network_rmse=("network_error", lambda x: np.sqrt((x * x).mean())),
        )
        .sort_values("network_mae")
    )
    best = scores.index[0]
    future = project(obs, 4)[best] @ city_mat
    weekly = future.sum(axis=1)
    # Refit the selected model to simulated histories. A common week shock
    # captures overdispersion beyond conditional Poisson variation.
    totals = obs.sum(axis=(1, 2))
    shock = np.sqrt(max(0, totals.var(ddof=1) - totals.mean())) / totals.mean()
    rng = np.random.default_rng(272)
    draws = []
    for _ in range(2000):
        resampled = rng.poisson(
            obs * rng.lognormal(-(shock**2) / 2, shock, (len(obs), 1, 1))
        )
        expected = project(resampled, 4)[best].sum(axis=1) @ city_mat
        draws.append(
            rng.poisson(expected * rng.lognormal(-(shock**2) / 2, shock, (4, 1)))
        )
    draws = np.stack(draws)
    lo, hi = np.quantile(draws, [0.025, 0.975], axis=0)
    rows = []
    for i, values in enumerate(weekly):
        for j, city in enumerate(cities):
            rows.append([len(obs) + i + 1, city, values[j], lo[i, j], hi[i, j]])
    net = pd.DataFrame(
        {"week": np.arange(len(obs) + 1, len(obs) + 5), "orders": weekly.sum(axis=1)}
    )
    net[["low", "high"]] = np.quantile(draws.sum(axis=2), [0.025, 0.975], axis=0).T
    return (
        best,
        scores.reset_index(),
        trials,
        pd.DataFrame(rows, columns=["week", "city", "orders", "low", "high"]),
        net,
    )


def paid_scenario(users, citycost):
    """Extrapolate control outcomes to all assigned users within each city."""
    cost = citycost.set_index("city")
    rows = []
    for city, g in users.groupby("city"):
        control = g.loc[g.waiver == 0, "night_variable"]
        n = len(g)
        # Population-mean sampling uncertainty, conditional on the observed footprint.
        fixed = cost.loc[city, "fixed"]
        estimate = n * control.mean() - fixed
        radius = 1.96 * n * control.std() / np.sqrt(len(control))
        rows.append(
            [
                city,
                n,
                len(control),
                fixed,
                estimate,
                estimate - radius,
                estimate + radius,
            ]
        )
    return pd.DataFrame(
        rows,
        columns=["city", "assigned", "controls", "fixed", "paid_cm", "low", "high"],
    ).sort_values("paid_cm", ascending=False)

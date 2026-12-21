## Do night buyers order more in the day?
Buyer 1 placed a night order and buyer 0 did not. Orders, GMV and CM are daytime totals per customer over eight weeks including nonbuyers. AOV divides total gross GMV by deliveries.

|   buyer |     users |   tenure_days |   pre_orders |   orders |      gmv |     cm |    aov |
|--------:|----------:|--------------:|-------------:|---------:|---------:|-------:|-------:|
|    0.00 | 33,032.00 |        254.74 |         3.40 |     3.44 | 1,978.02 | 334.10 | 575.46 |
|    1.00 |  8,968.00 |        256.34 |         3.45 |     3.44 | 1,976.54 | 333.88 | 574.72 |

| outcome    |     base |   exposed |   raw_gap |   adjusted |       low |     high |      p |   holm_p |
|:-----------|---------:|----------:|----------:|-----------:|----------:|---------:|-------:|---------:|
| day_orders |    3.437 |     3.439 |  0.001814 |   -0.03342 |  -0.08868 |  0.02185 | 0.236  |    0.633 |
| day_gmv    | 1978     |  1977     | -1.477    |  -21.64    | -55.56    | 12.27    | 0.211  |    0.633 |
| day_cm     |  334.1   |   333.9   | -0.2202   |   -3.622   |  -9.588   |  2.345   | 0.2342 |    0.633 |

Base is nonbuyer and exposed is buyer. Adjusting for city, tenure, baseline activity, GMV, orders and assignment leaves a gap of -0.033 daytime deliveries per user. Its 95% interval crosses zero. Night buying is self-selected. Unmeasured preferences may affect both outcomes. Only assignment supports the randomized interpretation above.

## Four weeks of night demand
Reforecast every available horizon from one to four weeks after training on weeks 1-4, then 1-5 through 1-7. Each origin uses only its past. Compare copying the last week, averaging three weeks and a weekday model with a fading launch effect. Decay fits separate levels by weekday and one exponential slope per city and arm with a fixed two-week time constant.

| model           |   city_week_mae |   city_day_mae |   city_day_rmse |   network_mae |   network_rmse |
|:----------------|----------------:|---------------:|----------------:|--------------:|---------------:|
| Decay           |           28.84 |          10.27 |           13.16 |         32.47 |          42.61 |
| Last week       |           25.95 |          11.92 |           15.12 |         45.40 |          57.56 |
| Three-week mean |           29.67 |          10.32 |           13.45 |         79.87 |          98.04 |

Use Decay for the network because it minimizes weekly network MAE. For individual cities Last week has the lowest weekly MAE. The regional components below sum to the network prediction before rounding. MAE and RMSE are in orders. Overlapping validation windows and one four-week holdout limit confidence in this ranking.

|   week |   orders |      low |     high |
|-------:|---------:|---------:|---------:|
|   9.00 | 3,547.36 | 3,243.00 | 3,883.00 |
|  10.00 | 3,544.40 | 3,216.95 | 3,857.02 |
|  11.00 | 3,542.61 | 3,229.97 | 3,861.05 |
|  12.00 | 3,541.52 | 3,210.95 | 3,883.02 |

Expected orders by city, with full regional intervals in forecast_city.csv.

|   week |   Bengaluru |   Gurugram |   Hyderabad |   Mumbai |
|-------:|------------:|-----------:|------------:|---------:|
|   9.00 |    1,202.29 |     649.53 |      606.07 | 1,089.47 |
|  10.00 |    1,200.91 |     649.39 |      605.42 | 1,088.68 |
|  11.00 |    1,200.07 |     649.32 |      605.02 | 1,088.20 |
|  12.00 |    1,199.56 |     649.27 |      604.78 | 1,087.91 |

The 95% model prediction bands simulate 2,000 refits using Poisson counts and shared lognormal weekly shocks calibrated to excess historical variation. They assume the observed fee mix, coverage and variation persist. Validation is too short to establish coverage. Do not use these as paid-only forecasts. City bounds are marginal and should not be summed.
## Executive summary | CFO memo

# Keep a paid pilot in Bengaluru
End the broad fee waiver. Keep paid service in Bengaluru, test a minimum basket for free delivery in Mumbai and review consolidation in Hyderabad and Gurugram before expanding.

## Night economics | 28 Sep to 22 Nov 2026
29,343 deliveries lost INR 631,513 in eight weeks, or INR 21.52 each. Day earned INR 97.17 per order.

## The gap varies by market
Bengaluru needs INR 1.77 more per order to break even. Mumbai needs 9.41, Gurugram 50.65 and Hyderabad 52.14.

If all assigned Bengaluru users behaved like paid controls at the same capacity, eight-week contribution would be INR 75,430 (95% sampling interval 42,433 to 108,427). Validate this in a paid pilot.

## More orders did not cover lost fees
Waiving delivery raised orders per assigned user by 14.9% but reduced contribution before fixed costs by INR 12.48 per user (95% interval for the change -14.10 to -10.78). Conversion changed by 0.35 percentage points (p=0.377).

## Does daytime activity recover the loss?
Across all hours, adjusted contribution before fixed costs fell INR 7.13 per assigned user (95% CI for the difference -12.31 to -1.95).

## Risk and next decision
Frequency lift fell from 36.6% to -0.029% across the pilot. Repeat during a subsidy cannot establish retention after withdrawal. Growth should track paid repeat for four weeks. Operations should compare avoided shifts against lost variable margin and delivery delays. Expand only where fully loaded contribution stays positive and service holds.

## Decision matrix
|Action|Evidence|Expected impact|Risk|Priority|
|---|---|---|---|---|
|End blanket waiver|Variable CM falls|Recover fees|Volume loss|First|
|Paid Bengaluru pilot|Smallest gap|Test break-even|Demand elasticity|First|
|Consolidate weakest zones|High cost per order|Reduce staffed shifts|Slower service|First|
|Test Mumbai basket floor|Intermediate gap|Increase basket margin|Lower conversion|Next|

## From basket to contribution
The assessment asks whether midnight delivery covers its direct costs. Use original placement time and post-launch deliveries. Net GMV deducts refunds. Per cost_sheet.json revenue is 22% of GMV less discounts inside the margin base, plus fees. Subtract hourly rider, packaging and enabled store cost. A second view reverses 22% of refunds, taking night CM to INR -24.36 per order. Other overhead, retention value and cannibalization are outside this model.

| band   |         gross |    discounts |      refunds |         fees |       revenue |       riders |    packaging |       stores |            cm |
|:-------|--------------:|-------------:|-------------:|-------------:|--------------:|-------------:|-------------:|-------------:|--------------:|
| Night  | 13940154.2600 |  318078.9400 |  378998.2800 |  339725.0000 |  3336581.5704 | 1701894.0000 |  205401.0000 | 2060800.0000 |  -631513.4296 |
| Day    | 83063651.1800 | 1693106.8200 | 1503782.7500 | 2165745.0000 | 20067264.7592 | 5026270.0000 | 1010681.0000 |       0.0000 | 14030313.7592 |

896 enabled store-nights incur INR 2,060,800. Divide each bill across that store-night's orders. Empty nights post directly to city and week. Idle cost was INR 0. Before store charges night contributes INR 1,429,287. At the observed mix, covering fixed expense requires 42,308 orders assuming unchanged capacity. Rider expense is already embedded in variable margin.

## Store coverage by market
| city      |    orders |   variable_margin |      fixed |   fixed_coverage_pct |   break_even_orders |   cm_per_order |   refund_adjusted |
|:----------|----------:|------------------:|-----------:|---------------------:|--------------------:|---------------:|------------------:|
| Bengaluru | 10,070.00 |        497,384.28 | 515,200.00 |                96.54 |           10,431.00 |          -1.77 |             -4.69 |
| Mumbai    |  8,973.00 |        430,778.42 | 515,200.00 |                83.61 |           10,732.00 |          -9.41 |            -12.34 |
| Gurugram  |  5,239.00 |        249,820.05 | 515,200.00 |                48.49 |           10,805.00 |         -50.65 |            -53.49 |
| Hyderabad |  5,061.00 |        251,303.83 | 515,200.00 |                48.78 |           10,376.00 |         -52.14 |            -54.67 |

Coverage is contribution before store cost divided by the store bill. Break-even volume assumes constant mix, fees and staffing. Shorter hours alone save nothing if the shift still costs the same.

## What if all customers paid the control fee?
| city      |   assigned |   controls |      fixed |     paid_cm |         low |        high |
|:----------|-----------:|-----------:|-----------:|------------:|------------:|------------:|
| Bengaluru |      14374 |       7119 | 515,200.00 |   75,430.20 |   42,433.05 |  108,427.36 |
| Mumbai    |      12641 |       6254 | 515,200.00 |   -6,085.75 |  -36,899.40 |   24,727.91 |
| Hyderabad |       7458 |       3731 | 515,200.00 | -210,871.10 | -234,934.22 | -186,807.98 |
| Gurugram  |       7527 |       3798 | 515,200.00 | -226,502.28 | -249,830.08 | -203,174.47 |

For each city, multiply control night contribution before store charges per assigned user by the full assigned population. Subtract the same eight-week store bill once. Low and high give approximate 95% sampling intervals from the control user standard error scaled by population. These are exploratory scenarios. They assume stable paid demand, service capacity and no spillovers. They exclude behavior after a waiver is withdrawn.

Bengaluru alone clears zero across its interval. Mumbai spans break-even. Hyderabad and Gurugram remain below zero even at their upper bounds. Test Bengaluru before adding shifts. In Mumbai, randomize a basket threshold against paid service and measure all-hours contribution per user. For the other markets, compare actual shift savings with lost variable contribution before closing a store.

## Hourly unit economics
Each row covers a one-hour IST placement window across all cities since launch. AOV, revenue, rider, packaging, store cost and contribution per order are INR per delivered order. Total CM is INR for the whole window. Store cost follows each order's share of the store-night bill.

|   hour_ist | band   |    orders |    aov |   revenue |   rider |   packaging |   store_cost |   cm_per_order |     total_cm |
|-----------:|:-------|----------:|-------:|----------:|--------:|------------:|-------------:|---------------:|-------------:|
|          0 | Night  | 12,281.00 | 475.64 |    113.85 |   58.00 |        7.00 |        70.09 |         -21.24 |  -260,846.40 |
|          1 | Night  |  8,796.00 | 473.46 |    113.20 |   58.00 |        7.00 |        70.04 |         -21.84 |  -192,128.45 |
|          2 | Night  |  5,303.00 | 475.11 |    113.93 |   58.00 |        7.00 |        70.49 |         -21.55 |  -114,295.30 |
|          3 | Night  |  2,963.00 | 477.45 |    114.24 |   58.00 |        7.00 |        70.92 |         -21.68 |   -64,243.27 |
|          6 | Day    |  1,407.00 | 579.61 |    139.63 |   34.00 |        7.00 |         0.00 |          98.63 |   138,767.08 |
|          7 | Day    |  2,922.00 | 576.16 |    139.36 |   34.00 |        7.00 |         0.00 |          98.36 |   287,399.49 |
|          8 | Day    |  4,297.00 | 571.28 |    138.03 |   34.00 |        7.00 |         0.00 |          97.03 |   416,931.30 |
|          9 | Day    |  5,903.00 | 572.88 |    138.52 |   34.00 |        7.00 |         0.00 |          97.52 |   575,664.42 |
|         10 | Day    |  7,253.00 | 573.93 |    138.69 |   34.00 |        7.00 |         0.00 |          97.69 |   708,561.77 |
|         11 | Day    |  8,763.00 | 572.83 |    138.49 |   34.00 |        7.00 |         0.00 |          97.49 |   854,289.25 |
|         12 | Day    |  8,742.00 | 581.49 |    140.32 |   34.00 |        7.00 |         0.00 |          99.32 |   868,298.67 |
|         13 | Day    |  7,191.00 | 579.69 |    139.96 |   34.00 |        7.00 |         0.00 |          98.96 |   711,591.02 |
|         14 | Day    |  7,345.00 | 579.19 |    139.88 |   34.00 |        7.00 |         0.00 |          98.88 |   726,309.85 |
|         15 | Day    |  7,226.00 | 577.15 |    139.26 |   34.00 |        7.00 |         0.00 |          98.26 |   709,994.69 |
|         16 | Day    |  8,931.00 | 578.99 |    139.89 |   34.00 |        7.00 |         0.00 |          98.89 |   883,190.33 |
|         17 | Day    | 10,199.00 | 569.06 |    137.62 |   34.00 |        7.00 |         0.00 |          96.62 |   985,411.84 |
|         18 | Day    | 11,572.00 | 570.13 |    137.79 |   34.00 |        7.00 |         0.00 |          96.79 | 1,120,008.97 |
|         19 | Day    | 13,255.00 | 574.23 |    138.79 |   34.00 |        7.00 |         0.00 |          97.79 | 1,296,203.32 |
|         20 | Day    | 13,008.00 | 575.69 |    139.04 |   34.00 |        7.00 |         0.00 |          98.04 | 1,275,319.39 |
|         21 | Day    | 11,713.00 | 577.37 |    139.44 |   34.00 |        7.00 |         0.00 |          98.44 | 1,152,999.84 |
|         22 | Day    |  8,833.00 | 573.43 |    138.63 |   42.00 |        7.00 |         0.00 |          89.63 |   791,704.81 |
|         23 | Day    |  5,823.00 | 578.59 |    139.62 |   42.00 |        7.00 |         0.00 |          90.62 |   527,667.70 |

The weakest hour starts at 01:00 IST, at INR -21.84 per order. A negative fully allocated margin does not establish that dropping the hour saves money. Compare lost variable contribution with the shift cost that can actually be avoided. Unallocated idle cost outside the hourly table was INR 0.00.

## Randomization and inference
Control 20,902, waiver 21,098. Equal split chi-square p=0.339, city independence p=0.492. Pre-launch Welch p=0.826 for orders and 0.534 for GMV. Balance checks cannot prove randomization.

| arm           |   assigned |    buyers |   pre_orders |   pre_gmv |
|:--------------|-----------:|----------:|-------------:|----------:|
| free_delivery |      21098 | 4542.0000 |       3.4076 | 1961.7794 |
| control       |      20902 | 4426.0000 |       3.4141 | 1972.9106 |

Conversion means any delivered night order. Orders per assigned user is primary. Free minus control uses all assigned customers, including zeros. Ratio denominators use orders, buyers or gross GMV where labelled. Intervals use 2,000 within-arm customer bootstrap draws. Two-sided p-values use customer-level ratio influence standard errors and a normal reference. Secondary metrics are exploratory at 5%, without multiplicity correction. Buyer-only outcomes condition on treatment response. Relative lift is omitted when the control value is negative.

| metric              |    control |       free |        delta | lift_pct            |         low |        high |           p |
|:--------------------|-----------:|-----------:|-------------:|:--------------------|------------:|------------:|------------:|
| Conversion          |   0.21175  |   0.21528  |   0.003531   | 1.667530736964513   |  -0.0043214 |   0.01135   | 0.37727     |
| Orders/user         |   0.65013  |   0.74671  |   0.096577   | 14.854997818945158  |   0.067326  |   0.1273    | 1.6436e-10  |
| GMV/user            | 308.51     | 355.09     |  46.571      | 15.095389508873426  |  32.479     |  61.782     | 3.4394e-10  |
| Revenue/user        |  82.557    |  76.357    |  -6.1999     | -7.50986001276724   |  -9.5889    |  -2.5612    | 0.00046082  |
| CM/user             |  -5.4058   | -24.577    | -19.171      | n/a                 | -20.441     | -17.829     | 6.9213e-176 |
| Variable CM/user    |  40.298    |  27.821    | -12.477      | -30.962455920393044 | -14.105     | -10.775     | 4.1139e-48  |
| Orders/buyer        |   3.0703   |   3.4685   |   0.39825    | 12.971168854390113  |   0.32651   |   0.4674    | 1.3587e-29  |
| AOV                 | 474.54     | 475.54     |   0.99322    | 0.20930015627810994 |  -4.0213    |   6.1993    | 0.70812     |
| CM/order            |  -8.3149   | -32.914    | -24.599      | n/a                 | -26.123     | -23.069     | 6.3418e-207 |
| Repeat among buyers |   0.83258  |   0.88111  |   0.048529   | 5.828800037282066   |   0.033864  |   0.062644  | 5.0299e-11  |
| Refund share        |   0.027349 |   0.027048 |  -0.00030064 | -1.0992525769769699 |  -0.0038057 |   0.0033729 | 0.86781     |
| On time             |   0.80256  |   0.80361  |   0.0010445  | 0.13015070955812297 |  -0.0081787 |   0.0098458 | 0.82273     |

## Does demand persist?
The first four weeks added 0.0721 orders per assigned user versus 0.0244 in the last four. A Welch test on each user's second-half minus first-half count gives p=5.47e-09. The final week alone cannot predict paid retention. Repeat among night buyers was 85.72%.

|   wk | arm           |   users |   orders |   frequency |   conversion |      aov |   margin |     fee |
|-----:|:--------------|--------:|---------:|------------:|-------------:|---------:|---------:|--------:|
|    1 | control       |   20902 |     1659 |      0.0794 |       0.0661 | 463.4880 |  -0.3911 | 25.0000 |
|    1 | free_delivery |   21098 |     2287 |      0.1084 |       0.0857 | 472.9004 |  -3.1582 |  0.0000 |
|    2 | control       |   20902 |     1649 |      0.0789 |       0.0675 | 481.8872 |  -0.3909 | 25.0000 |
|    2 | free_delivery |   21098 |     2117 |      0.1003 |       0.0814 | 479.8776 |  -3.0210 |  0.0000 |
|    3 | control       |   20902 |     1779 |      0.0851 |       0.0709 | 475.0515 |  -0.5087 | 25.0000 |
|    3 | free_delivery |   21098 |     2012 |      0.0954 |       0.0767 | 472.8083 |  -2.9855 |  0.0000 |
|    4 | control       |   20902 |     1652 |      0.0790 |       0.0675 | 472.0831 |  -0.9125 | 25.0000 |
|    4 | free_delivery |   21098 |     1908 |      0.0904 |       0.0748 | 475.2647 |  -3.1157 |  0.0000 |
|    5 | control       |   20902 |     1675 |      0.0801 |       0.0678 | 474.5938 |  -0.8325 | 25.0000 |
|    5 | free_delivery |   21098 |     1863 |      0.0883 |       0.0731 | 476.5931 |  -3.1533 |  0.0000 |
|    6 | control       |   20902 |     1703 |      0.0815 |       0.0689 | 476.8607 |  -0.6982 | 25.0000 |
|    6 | free_delivery |   21098 |     1934 |      0.0917 |       0.0754 | 478.6379 |  -2.9979 |  0.0000 |
|    7 | control       |   20902 |     1711 |      0.0819 |       0.0677 | 473.5932 |  -0.8578 | 25.0000 |
|    7 | free_delivery |   21098 |     1856 |      0.0880 |       0.0719 | 472.2025 |  -3.1401 |  0.0000 |
|    8 | control       |   20902 |     1761 |      0.0843 |       0.0717 | 478.5057 |  -0.8141 | 25.0000 |
|    8 | free_delivery |   21098 |     1777 |      0.0842 |       0.0692 | 476.1325 |  -3.0052 |  0.0000 |

Margin is allocated CM per assigned user. Allocating a shared bill by order loads more overhead onto higher-frequency customers. Use variable CM for incremental pricing decisions at unchanged capacity.

## Does daytime demand offset the loss?
The unadjusted all-hours difference is INR -7.47 per assigned user. With baseline controls the difference is INR -7.13 (95% CI -12.31 to -1.95, Holm p=0.0278). Daytime gains do not cover lost night contribution over this window. Fixed staffing is held constant.

## Customer-level robustness checks
Base is control and exposed is waiver. Ordinary least squares controls for launch tenure, prior orders, GMV, prior activity and city. HC3 standard errors allow unequal variance. Intervals are pointwise. Holm p-values control family-wise error within this exploratory table. The unadjusted primary ITT remains the headline estimate.

| outcome        |      base |   exposed |     raw_gap |    adjusted |        low |       high |         p |    holm_p |
|:---------------|----------:|----------:|------------:|------------:|-----------:|-----------:|----------:|----------:|
| nights         |   0.6501  |   0.7467  |   0.09658   |   0.09689   |   0.06725  |   0.1265   | 1.499e-10 | 1.199e-09 |
| repeat_user    |   0.1763  |   0.1897  |   0.01339   |   0.01345   |   0.006052 |   0.02085  | 0.0003671 | 0.001835  |
| both_halves    |   0.1324  |   0.1468  |   0.01436   |   0.01444   |   0.007807 |   0.02108  | 1.987e-05 | 0.0001192 |
| final_orders   |   0.08425 |   0.08423 |  -2.432e-05 |   8.627e-05 |  -0.006211 |   0.006384 | 0.9786    | 0.9786    |
| change_orders  |   0.00531 |  -0.04237 |  -0.04768   |  -0.04774   |  -0.06377  |  -0.03172  | 5.263e-09 | 3.684e-08 |
| day_orders     |   3.421   |   3.454   |   0.03263   |   0.03626   |  -0.009152 |   0.08167  | 0.1176    | 0.2352    |
| day_cm         | 331.5     | 336.5     |   5.012     |   5.363     |   0.4563   |  10.27     | 0.03217   | 0.09652   |
| night_variable |  40.3     |  27.82    | -12.48      | -12.49      | -14.17     | -10.81     | 3.72e-48  | 3.348e-47 |
| total_variable | 371.8     | 364.4     |  -7.465     |  -7.13      | -12.31     |  -1.953    | 0.006942  | 0.02777   |

Both halves means at least one night delivery in each four-week half among all assignments. Its adjusted probability rose 1.44 percentage points. Week eight added 0.0001 orders per user (95% CI -0.0062 to 0.0064). More people participated across the pilot, but the final week is consistent with little remaining effect. Change orders measures the second half minus the first. Repeat user means two or more night deliveries among all assignments.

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

## Reconciliation
|    raw_rows |   unique_events |   test_events |   production |   cancelled |   refund_rows |   refunds_inr |   delivered |
|------------:|----------------:|--------------:|-------------:|------------:|--------------:|--------------:|------------:|
| 340249.0000 |     336547.0000 |      900.0000 |  335647.0000 |   8661.0000 |    10005.0000 |  3374553.4500 | 316981.0000 |

Remove 3,702 repeated event IDs first. Prefer app then alphabetical city after checking business fields and normalized time. Exclude test events and cancellations. Strip the final -R and aggregate negative refunds before joining to the sale. Refund value on delivered facts is INR 3,374,553.45. No missing links. Blank promo codes mean no recorded code. Missing delivery times outside deliveries are left alone.

## Source clocks and duplicate audit
Raw counts below include tests, cancellations and refunds. Naive nights use the recorded clock before conversion. Local nights use the IST clock. These diagnostics precede the delivery filter.

| source_system   |   raw_rows |   utc_rows |   naive_nights |   local_nights |
|:----------------|-----------:|-----------:|---------------:|---------------:|
| app             |     238025 |          0 |          23794 |          23794 |
| legacy_pos      |     102224 |     102224 |           7504 |          10206 |

| status    |   raw_events |   distinct_ids |   duplicates |   test_ids |
|:----------|-------------:|---------------:|-------------:|-----------:|
| CANCELLED |         8793 |           8691 |          102 |         30 |
| DELIVERED |       321328 |         317851 |         3477 |        870 |
| REFUNDED  |        10128 |          10005 |          123 |          0 |

## City mapping on delivered events
| raw_city   | city      |   deliveries |
|:-----------|:----------|-------------:|
| BLR        | Bengaluru |        10797 |
| Bangalore  | Bengaluru |        10818 |
| Bengaluru  | Bengaluru |        74747 |
| bengaluru  | Bengaluru |        10773 |
| Gurgaon    | Gurugram  |         8633 |
| Gurugram   | Gurugram  |        39731 |
| gurugram   | Gurugram  |         8408 |
| Hyd        | Hyderabad |         8394 |
| Hyderabad  | Hyderabad |        39280 |
| hyderabad  | Hyderabad |         8370 |
| Bombay     | Mumbai    |        14654 |
| Mumbai     | Mumbai    |        67963 |
| mumbai     | Mumbai    |        14413 |

Legacy Z times advance 330 minutes. App clocks are local. Store city agrees with customer city. Launch weeks start Monday 28 September 2026. Night runs from midnight until just before 04:00 IST.

## AI judgment and decision log
An independent pandas test reads the original CSVs, keeps the last duplicate, infers UTC from the Z suffix and maps city from customers. It checks all twelve SQL outputs, including city ranks and assigned-user lift. This cross-check shares the assessment definitions and cannot verify a private answer key.

AI wrote the pipeline, SQL, tests and narrative. No independent human sign-off has been obtained. Finance should verify refund policy and which costs can actually be avoided. Growth should choose a paid follow-up window before interpreting repeat as habit.

The first SQL draft used full-row DISTINCT. It left 319,394 deliveries versus 316,981 unique delivered IDs. Inspection showed alternate spellings and equivalent local and UTC clocks. Refunds attached more than once. Replacing DISTINCT with one canonical row per event ID restored the refund tie-out. Tests check normalized key consistency, fact uniqueness, event counts, time boundaries, joins and cost conservation. Dashboard tests exercise filter changes. The source formula governs primary CM. A sensitivity reverses the goods margin on refunded GMV.

## Review trail
1. The exact-row approach overstated deliveries by 2,413. The duplicate check compares normalized timestamps and commercial attributes. If they conflict, stop the release and reconcile upstream.
2. I checked how proportional store expenses affect the pricing comparison. A larger arm order share attracts more fixed cost even though staffing is unchanged. Allocated CM changes by INR -19.17 per user versus INR -12.48 before fixed costs. The latter answers the pricing question. Finance still needs to confirm capacity constraints.
3. The first forecast repeated a network total and used four one-step errors. The revision tests all available horizons, reports city errors separately and labels interval assumptions. The longest horizon has only one validation origin.
4. Human review remains necessary for refunds, avoidable store costs and paid retention. Automated assertions and independent calculations check implementation, without substituting for finance approval.

# Appendix | SQL and results

## 1. How many **delivered orders** are there after cleaning (all 16 weeks)?

|   delivered |
|------------:|
|      316981 |

One delivered event per ID across all weeks.

```sql
select count(*) delivered from fact;
```

## 2. What is the **net GMV** (GMV minus refunds) by city since launch? Rank the cities.

| city      |       net_gmv |   position |
|:----------|--------------:|-----------:|
| Bengaluru | 32123771.7400 |          1 |
| Mumbai    | 29164027.4900 |          2 |
| Gurugram  | 17017372.6600 |          3 |
| Hyderabad | 16815852.5200 |          4 |

Refunds follow the original sale. Bengaluru leads.

```sql
select city,sum(gmv-refunded) net_gmv,rank() over(order by sum(gmv-refunded) desc) position from ledger group by city order by 3;
```

## 3. What **share of orders** since launch are night orders (%)?

|   night_pct |
|------------:|
|     16.8904 |

Night remains a minority of volume.

```sql
select 100*avg((band='Night')::int) night_pct from fact where wk>0;
```

## 4. What is the **average order value** (GMV) of night orders and of day orders since launch?

| band   |      aov |
|:-------|---------:|
| Day    | 575.3008 |
| Night  | 475.0760 |

Night baskets are smaller.

```sql
select band,avg(gmv) aov from fact where wk>0 group by band;
```

## 5. What is the **on-time %** (delivered within the promised minutes) for night and for day orders since launch?

| band   |   on_time_pct |
|:-------|--------------:|
| Night  |       80.3122 |
| Day    |       66.5840 |

Night has better promise compliance.

```sql
select band,100*avg(timely) on_time_pct from fact where wk>0 group by band;
```

## 6. What is the **contribution margin per order** for night and for day orders since launch (net revenue after discounts, minus rider cost, packaging and night store cost, including store-nights with no orders)?

| band   |           n |      cpu |            cm |        fixed |        rider |   idle |   refund_adjusted |      pct |
|:-------|------------:|---------:|--------------:|-------------:|-------------:|-------:|------------------:|---------:|
| Day    | 144383.0000 |  97.1743 | 14030313.7592 |       0.0000 | 5026270.0000 | 0.0000 |           94.8829 |  69.9164 |
| Night  |  29343.0000 | -21.5218 |  -631513.4296 | 2060800.0000 | 1701894.0000 | 0.0000 |          -24.3633 | -18.9270 |

Day makes money. Night loses money under both refund policies.

```sql
select * from economics;
```

## 7. Which **city** has the most negative contribution margin per night order?

| city      |   night_cm_per_order |     total_cm |     orders |   idle_cost |
|:----------|---------------------:|-------------:|-----------:|------------:|
| Hyderabad |             -52.1431 | -263896.1744 |  5061.0000 |      0.0000 |
| Gurugram  |             -50.6547 | -265379.9518 |  5239.0000 |      0.0000 |
| Mumbai    |              -9.4084 |  -84421.5806 |  8973.0000 |      0.0000 |
| Bengaluru |              -1.7692 |  -17815.7228 | 10070.0000 |      0.0000 |

Hyderabad loses most per order. Gurugram loses most in total.

```sql
select city,sum(cm)/sum(n) night_cm_per_order,sum(cm) total_cm,sum(n) orders,sum(idle) idle_cost from ledger where band='Night' group by city order by 2;
```

## 8. What is the **night repeat rate**: of customers with at least one night order since launch, what % placed 2 or more?

|   repeat_pct |
|-------------:|
|      85.7159 |

Conditional repeat cannot establish durable habits.

```sql
with buyers as (select customer_id,count(*) n from fact where band='Night' and wk>0 group by customer_id) select 100*avg((n>=2)::int) repeat_pct from buyers;
```

## 9. What is the **refund rate** (refunded GMV as % of GMV) for night and for day orders since launch?

| band   |   refund_pct |
|:-------|-------------:|
| Day    |       1.8104 |
| Night  |       2.7188 |

Night refunds absorb more GMV.

```sql
select band,100*sum(refunded)/sum(gmv) refund_pct from ledger group by band;
```

## 10. How many **duplicate order rows** did you remove?

|   duplicates |
|-------------:|
|         3702 |

Includes repeated refund and cancelled events.

```sql
select (select count(*) from orders)-count(*) duplicates from events;
```

## 11. How many **raw rows** have timestamps stamped in UTC?

|   utc_rows |
|-----------:|
|     102224 |

Raw legacy rows before exclusions.

```sql
select count(*) utc_rows from orders where source_system='legacy_pos';
```

## 12. Experiment: how many **night orders per assigned user** did the free-delivery group and the control group place since launch, and what is the % lift?

| experiment_group   |   freq |   lift_pct |
|:-------------------|-------:|-----------:|
| free_delivery      | 0.7467 |    14.8550 |
| control            | 0.6501 |     0.0000 |

ITT includes nonbuyers. Higher volume alone does not pay for the waiver.

```sql
with rates as (select experiment_group,count(order_id)/count(distinct a.customer_id) freq from experiment_assignment a left join fact f on a.customer_id=f.customer_id and wk>0 and band='Night' group by 1) select *,100*(freq/max(freq) filter(experiment_group='control') over()-1) lift_pct from rates;
```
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
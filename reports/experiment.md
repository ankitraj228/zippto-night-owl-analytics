## Randomization and inference
Control 20,902, waiver 21,098. Equal split chi-square p=0.339, city independence p=0.492. Pre-launch Welch p=0.826 for orders and 0.534 for GMV. Balance checks cannot prove randomization.

| arm           |   assigned |     buyers |   pre_orders |    pre_gmv |
|:--------------|-----------:|-----------:|-------------:|-----------:|
| control       |      20902 | 4426.00000 |      3.41412 | 1972.91063 |
| free_delivery |      21098 | 4542.00000 |      3.40757 | 1961.77944 |

Conversion means any delivered night order. Orders per assigned user is primary. Free minus control uses all assigned customers, including zeros. Ratio denominators use orders, buyers or gross GMV where labelled. Intervals use 2,000 within-arm customer bootstrap draws. Two-sided p-values use customer-level ratio influence standard errors and a normal reference. Secondary metrics are exploratory at 5%, without multiplicity correction. Buyer-only outcomes condition on treatment response. Negative control CM makes its relative lift misleading.

| metric              |    control |       free |        delta |   lift_pct |         low |        high |           p |
|:--------------------|-----------:|-----------:|-------------:|-----------:|------------:|------------:|------------:|
| Conversion          |   0.21175  |   0.21528  |   0.003531   |    1.6675  |  -0.0042639 |   0.011341  | 0.37727     |
| Orders/user         |   0.65013  |   0.74671  |   0.096577   |   14.855   |   0.066367  |   0.1259    | 1.6436e-10  |
| GMV/user            | 308.51     | 355.09     |  46.571      |   15.095   |  31.524     |  60.908     | 3.4394e-10  |
| Revenue/user        |  82.557    |  76.357    |  -6.1999     |   -7.5099  |  -9.7841    |  -2.7595    | 0.00046082  |
| CM/user             |  -5.4058   | -24.577    | -19.171      |  354.64    | -20.459     | -17.864     | 6.9213e-176 |
| Variable CM/user    |  40.298    |  27.821    | -12.477      |  -30.962   | -14.196     | -10.805     | 4.1139e-48  |
| Orders/buyer        |   3.0703   |   3.4685   |   0.39825    |   12.971   |   0.32911   |   0.46711   | 1.3587e-29  |
| AOV                 | 474.54     | 475.54     |   0.99322    |    0.2093  |  -4.2197    |   6.0763    | 0.70812     |
| CM/order            |  -8.3149   | -32.914    | -24.599      |  295.84    | -26.12      | -23.004     | 6.3418e-207 |
| Repeat among buyers |   0.83258  |   0.88111  |   0.048529   |    5.8288  |   0.034652  |   0.062354  | 5.0299e-11  |
| Refund share        |   0.027349 |   0.027048 |  -0.00030064 |   -1.0993  |  -0.0037951 |   0.0033927 | 0.86781     |
| On time             |   0.80256  |   0.80361  |   0.0010445  |    0.13015 |  -0.0077713 |   0.010366  | 0.82273     |

## Does demand persist?
The first four weeks added 0.0721 orders per assigned user versus 0.0244 in the last four. A Welch test on each user's second-half minus first-half count gives p=5.47e-09. The final week alone cannot predict paid retention. Repeat among night buyers was 85.72%.

|   wk | arm           |   users |   orders |   frequency |   conversion |       aov |   margin |      fee |
|-----:|:--------------|--------:|---------:|------------:|-------------:|----------:|---------:|---------:|
|    1 | control       |   20902 |     1659 |     0.07937 |      0.06612 | 463.48798 | -0.39112 | 25.00000 |
|    1 | free_delivery |   21098 |     2287 |     0.10840 |      0.08574 | 472.90044 | -3.15822 |  0.00000 |
|    2 | control       |   20902 |     1649 |     0.07889 |      0.06746 | 481.88716 | -0.39088 | 25.00000 |
|    2 | free_delivery |   21098 |     2117 |     0.10034 |      0.08143 | 479.87755 | -3.02100 |  0.00000 |
|    3 | control       |   20902 |     1779 |     0.08511 |      0.07085 | 475.05146 | -0.50866 | 25.00000 |
|    3 | free_delivery |   21098 |     2012 |     0.09536 |      0.07669 | 472.80828 | -2.98546 |  0.00000 |
|    4 | control       |   20902 |     1652 |     0.07904 |      0.06746 | 472.08309 | -0.91249 | 25.00000 |
|    4 | free_delivery |   21098 |     1908 |     0.09044 |      0.07484 | 475.26468 | -3.11569 |  0.00000 |
|    5 | control       |   20902 |     1675 |     0.08014 |      0.06784 | 474.59379 | -0.83248 | 25.00000 |
|    5 | free_delivery |   21098 |     1863 |     0.08830 |      0.07313 | 476.59306 | -3.15332 |  0.00000 |
|    6 | control       |   20902 |     1703 |     0.08148 |      0.06889 | 476.86070 | -0.69824 | 25.00000 |
|    6 | free_delivery |   21098 |     1934 |     0.09167 |      0.07541 | 478.63794 | -2.99785 |  0.00000 |
|    7 | control       |   20902 |     1711 |     0.08186 |      0.06770 | 473.59319 | -0.85783 | 25.00000 |
|    7 | free_delivery |   21098 |     1856 |     0.08797 |      0.07190 | 472.20246 | -3.14007 |  0.00000 |
|    8 | control       |   20902 |     1761 |     0.08425 |      0.07167 | 478.50566 | -0.81408 | 25.00000 |
|    8 | free_delivery |   21098 |     1777 |     0.08423 |      0.06925 | 476.13252 | -3.00521 |  0.00000 |

Margin is allocated CM per assigned user. Allocating a shared bill by order loads more overhead onto higher-frequency customers. Use variable CM for incremental pricing decisions at unchanged capacity.
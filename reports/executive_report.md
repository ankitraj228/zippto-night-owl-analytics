# Keep a paid pilot in Bengaluru
End the broad fee waiver. Test paid service in Bengaluru, narrow Mumbai hours and review consolidation in Hyderabad and Gurugram before another expansion.

## The network loses money overnight
29,343 deliveries lost INR 631,513 in eight weeks, or INR 21.52 each. Day earned INR 97.17 per order.

## The gap varies by market
Bengaluru needs INR 1.77 more per order to break even. Mumbai needs 9.41, Gurugram 50.65 and Hyderabad 52.14.

## More orders did not cover lost fees
Waiving delivery raised orders per assigned user by 14.9% but reduced contribution before fixed costs by INR 12.48 per user (95% interval for the change -14.20 to -10.80). Conversion changed by 0.35 percentage points (p=0.377).

## Risk and next decision
Frequency lift fell from 36.6% to -0.029% across the pilot. Repeat during a subsidy cannot establish retention after withdrawal. Track paid repeat, service times and avoidable staffing expense. Expand only where fully loaded contribution stays positive and service holds.

## Decision matrix
|Action|Evidence|Expected impact|Risk|Priority|
|---|---|---|---|---|
|End blanket waiver|Variable CM falls|Recover fees|Volume loss|First|
|Paid Bengaluru pilot|Smallest gap|Test break-even|Demand elasticity|First|
|Consolidate weakest zones|High cost per order|Reduce staffed shifts|Slower service|First|
|Test Mumbai basket floor|Intermediate gap|Increase basket margin|Lower conversion|Next|

## From basket to contribution
The assessment asks whether midnight delivery covers its direct costs. Use original placement time and post-launch deliveries. Net GMV deducts refunds. Per cost_sheet.json revenue is 22% of GMV less discounts inside the margin base, plus fees. Subtract hourly rider, packaging and enabled store cost. A second view reverses 22% of refunds, taking night CM to INR -24.36 per order. Other overhead, retention value and cannibalization are outside this model.

| band   |          gross |     discounts |       refunds |          fees |        revenue |        riders |     packaging |        stores |             cm |
|:-------|---------------:|--------------:|--------------:|--------------:|---------------:|--------------:|--------------:|--------------:|---------------:|
| Day    | 83063651.18000 | 1693106.82000 | 1503782.75000 | 2165745.00000 | 20067264.75920 | 5026270.00000 | 1010681.00000 |       0.00000 | 14030313.75920 |
| Night  | 13940154.26000 |  318078.94000 |  378998.28000 |  339725.00000 |  3336581.57040 | 1701894.00000 |  205401.00000 | 2060800.00000 |  -631513.42960 |

896 enabled store-nights incur INR 2,060,800. Divide each bill across that store-night's orders. Empty nights post directly to city and week. Idle cost was INR 0. Before store charges night contributes INR 1,429,287. At the observed mix, covering fixed expense requires 42,308 orders assuming unchanged capacity. Rider expense is already embedded in variable margin.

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

## Daytime association
| night_buyer   |   users |     pre |    post |   conversion |        cm |
|:--------------|--------:|--------:|--------:|-------------:|----------:|
| False         |   33032 | 3.39913 | 3.43730 |      0.86619 | 334.10210 |
| True          |    8968 | 3.45395 | 3.43912 |      0.86307 | 333.88194 |

Compare all assigned users by eventual night purchase. Pre and post are daytime orders per user in equal windows. Post-launch means are similar. Self-selection and different prior activity limit causal interpretation.

## Four weeks of night demand
Rolling one-week forecasts for weeks 5 through 8 use only earlier weeks. Last-week weekday copy scored MAE 18.64, RMSE 24.96 daily orders. A three-week same-weekday mean scored 20.18 and 24.43. Repeat the lower MAE profile with unchanged pricing and coverage. The empirical prediction band uses the largest absolute weekly validation error. Four errors cannot establish reliable coverage or capture policy changes.

|     week |     orders |        low |       high |
|---------:|-----------:|-----------:|-----------:|
|  9.00000 | 3538.00000 | 3439.00000 | 3637.00000 |
| 10.00000 | 3538.00000 | 3439.00000 | 3637.00000 |
| 11.00000 | 3538.00000 | 3439.00000 | 3637.00000 |
| 12.00000 | 3538.00000 | 3439.00000 | 3637.00000 |

## Reconciliation
|     raw_rows |   unique_events |   test_events |   production |   cancelled |   refund_rows |   refunds_inr |    delivered |
|-------------:|----------------:|--------------:|-------------:|------------:|--------------:|--------------:|-------------:|
| 340249.00000 |    336547.00000 |     900.00000 | 335647.00000 |  8661.00000 |   10005.00000 | 3374553.45000 | 316981.00000 |

Remove 3,702 repeated event IDs first. Prefer app then alphabetical city after checking business fields and normalized time. Exclude test events and cancellations. Strip the final -R and aggregate negative refunds before joining to the sale. Refund value on delivered facts is INR 3,374,553.45. No missing links. Blank promo codes mean no recorded code. Missing delivery times outside deliveries are left alone.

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
AI wrote the pipeline, SQL, tests and narrative. No independent human sign-off has been obtained. Finance should verify refund policy and which costs can actually be avoided. Growth should choose a paid follow-up window before interpreting repeat as habit.

The first SQL draft used full-row DISTINCT. It left 319,394 deliveries versus 316,981 unique delivered IDs. Inspection showed alternate spellings and equivalent local and UTC clocks. Refunds attached more than once. Replacing DISTINCT with one canonical row per event ID restored the refund tie-out. Tests check normalized key consistency, fact uniqueness, event counts, time boundaries, joins and cost conservation. Dashboard tests exercise filter changes. The source formula governs primary CM. A sensitivity reverses the goods margin on refunded GMV.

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
| Night  | 475.0760 |
| Day    | 575.3008 |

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
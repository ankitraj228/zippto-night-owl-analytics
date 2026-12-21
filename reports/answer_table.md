# Business answers | IST, INR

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
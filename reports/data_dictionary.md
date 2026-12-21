# Source inventory
CSV unless noted. Orders reference customer, store and rider by like-named IDs. Customers link one-to-one to allocation. City labels are local markets. Signup and allocation are calendar dates. Night enabled determines store liability. Created time uses source clocks. Status distinguishes sale, cancellation and reversal. Test flags identify simulations. GMV is gross basket INR, discount is basket reduction, promo is campaign code and delivery fee is collected INR. Promised and delivered minutes measure SLA and elapsed time. Hour links IST placement to INR rider payout. JSON specifies goods margin fraction, INR packaging and nightly rent per enabled store. See the audit for clock conversion and exclusions.

## orders · order_id after deduplication

| column_name       | column_type   |   count |   null_percentage |       avg |       std |     distinct |
|:------------------|:--------------|--------:|------------------:|----------:|----------:|-------------:|
| order_id          | VARCHAR       |  340249 |           0.00000 | nan       | nan       | 336547.00000 |
| customer_id       | VARCHAR       |  340249 |           0.00000 | nan       | nan       |  40403.00000 |
| store_id          | VARCHAR       |  340249 |           0.00000 | nan       | nan       |     28.00000 |
| rider_id          | VARCHAR       |  340249 |           0.00000 | nan       | nan       |    240.00000 |
| city              | VARCHAR       |  340249 |           0.00000 | nan       | nan       |     13.00000 |
| created_at        | VARCHAR       |  340249 |           0.00000 | nan       | nan       | 333070.00000 |
| source_system     | VARCHAR       |  340249 |           0.00000 | nan       | nan       |      2.00000 |
| status            | VARCHAR       |  340249 |           0.00000 | nan       | nan       |      3.00000 |
| gmv               | DOUBLE        |  340249 |           0.00000 | 538.10312 | 311.45569 | 105242.00000 |
| discount          | DOUBLE        |  340249 |           0.00000 |  11.34706 |  25.33755 |   5120.00000 |
| delivery_fee      | DOUBLE        |  340249 |           0.00000 |  14.23973 |   4.62203 |      3.00000 |
| promo_code        | VARCHAR       |  340249 |          82.56000 | nan       | nan       |      2.00000 |
| promised_minutes  | BIGINT        |  340249 |           0.00000 |  10.47605 |   1.46752 |      2.00000 |
| delivered_minutes | DOUBLE        |  340249 |           5.56000 |   9.43603 |   3.44691 |     24.00000 |
| is_test           | BOOLEAN       |  340249 |           0.00000 | nan       | nan       |      2.00000 |

## customers · customer_id

| column_name   | column_type   |   count |   null_percentage | avg                           | std   |    distinct |
|:--------------|:--------------|--------:|------------------:|:------------------------------|:------|------------:|
| customer_id   | VARCHAR       |   42000 |           0.00000 | nan                           |       | 42000.00000 |
| city          | VARCHAR       |   42000 |           0.00000 | nan                           |       |     4.00000 |
| signup_date   | DATE          |   42000 |           0.00000 | 2026-01-15 21:56:01.371428571 |       |   400.00000 |

## stores · store_id

| column_name   | column_type   |   count |   null_percentage | avg   | std   |   distinct |
|:--------------|:--------------|--------:|------------------:|:------|:------|-----------:|
| store_id      | VARCHAR       |      28 |           0.00000 |       |       |   28.00000 |
| city          | VARCHAR       |      28 |           0.00000 |       |       |    4.00000 |
| night_enabled | BOOLEAN       |      28 |           0.00000 |       |       |    2.00000 |

## riders · rider_id

| column_name   | column_type   |   count |   null_percentage | avg   | std   |   distinct |
|:--------------|:--------------|--------:|------------------:|:------|:------|-----------:|
| rider_id      | VARCHAR       |     240 |           0.00000 |       |       |  240.00000 |
| city          | VARCHAR       |     240 |           0.00000 |       |       |    4.00000 |

## experiment_assignment · customer_id

| column_name      | column_type   |   count |   null_percentage | avg                 | std   |    distinct |
|:-----------------|:--------------|--------:|------------------:|:--------------------|:------|------------:|
| customer_id      | VARCHAR       |   42000 |           0.00000 | nan                 |       | 42000.00000 |
| experiment_group | VARCHAR       |   42000 |           0.00000 | nan                 |       |     2.00000 |
| assigned_at      | DATE          |   42000 |           0.00000 | 2026-09-28 00:00:00 |       |     1.00000 |

## cost_rider_by_hour · hour

| column_name          | column_type   |   count |   null_percentage |      avg |     std |   distinct |
|:---------------------|:--------------|--------:|------------------:|---------:|--------:|-----------:|
| hour                 | BIGINT        |      24 |           0.00000 | 11.50000 | 7.07107 |   24.00000 |
| rider_cost_per_order | DOUBLE        |      24 |           0.00000 | 39.33333 | 9.03456 |    3.00000 |

## costs · single JSON object

| column_name                              | column_type   |   count |   null_percentage |        avg | std   |   distinct |
|:-----------------------------------------|:--------------|--------:|------------------:|-----------:|:------|-----------:|
| gross_margin_on_goods                    | DOUBLE        |       1 |           0.00000 |    0.22000 |       |    1.00000 |
| packaging_cost_per_order                 | DOUBLE        |       1 |           0.00000 |    7.00000 |       |    1.00000 |
| night_store_cost_per_store_per_night_inr | DOUBLE        |       1 |           0.00000 | 2300.00000 |       |    1.00000 |
| notes                                    | VARCHAR       |       1 |           0.00000 |  nan       |       |    1.00000 |
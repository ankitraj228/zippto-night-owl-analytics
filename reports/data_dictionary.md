# Source inventory
CSV unless noted. Orders reference customer, store and rider by like-named IDs. Customers link one-to-one to allocation. City labels are local markets. Signup and allocation are calendar dates. Night enabled determines store liability. Created time uses source clocks. Status distinguishes sale, cancellation and reversal. Test flags identify simulations. GMV is gross basket INR, discount is basket reduction, promo is campaign code and delivery fee is collected INR. Promised and delivered minutes measure SLA and elapsed time. Hour links IST placement to INR rider payout. JSON specifies goods margin fraction, INR packaging and nightly rent per enabled store. See the audit for clock conversion and exclusions.

## orders · order_id after deduplication

| column_name       | column_type   |   count |   null_percentage |      avg |      std |    distinct |
|:------------------|:--------------|--------:|------------------:|---------:|---------:|------------:|
| order_id          | VARCHAR       |  340249 |            0.0000 | nan      | nan      | 336547.0000 |
| customer_id       | VARCHAR       |  340249 |            0.0000 | nan      | nan      |  40403.0000 |
| store_id          | VARCHAR       |  340249 |            0.0000 | nan      | nan      |     28.0000 |
| rider_id          | VARCHAR       |  340249 |            0.0000 | nan      | nan      |    240.0000 |
| city              | VARCHAR       |  340249 |            0.0000 | nan      | nan      |     13.0000 |
| created_at        | VARCHAR       |  340249 |            0.0000 | nan      | nan      | 333070.0000 |
| source_system     | VARCHAR       |  340249 |            0.0000 | nan      | nan      |      2.0000 |
| status            | VARCHAR       |  340249 |            0.0000 | nan      | nan      |      3.0000 |
| gmv               | DOUBLE        |  340249 |            0.0000 | 538.1031 | 311.4557 | 105242.0000 |
| discount          | DOUBLE        |  340249 |            0.0000 |  11.3471 |  25.3376 |   5120.0000 |
| delivery_fee      | DOUBLE        |  340249 |            0.0000 |  14.2397 |   4.6220 |      3.0000 |
| promo_code        | VARCHAR       |  340249 |           82.5600 | nan      | nan      |      2.0000 |
| promised_minutes  | BIGINT        |  340249 |            0.0000 |  10.4760 |   1.4675 |      2.0000 |
| delivered_minutes | DOUBLE        |  340249 |            5.5600 |   9.4360 |   3.4469 |     24.0000 |
| is_test           | BOOLEAN       |  340249 |            0.0000 | nan      | nan      |      2.0000 |

## customers · customer_id

| column_name   | column_type   |   count |   null_percentage | avg                           | std   |   distinct |
|:--------------|:--------------|--------:|------------------:|:------------------------------|:------|-----------:|
| customer_id   | VARCHAR       |   42000 |            0.0000 | nan                           |       | 42000.0000 |
| city          | VARCHAR       |   42000 |            0.0000 | nan                           |       |     4.0000 |
| signup_date   | DATE          |   42000 |            0.0000 | 2026-01-15 21:56:01.371428571 |       |   400.0000 |

## stores · store_id

| column_name   | column_type   |   count |   null_percentage | avg   | std   |   distinct |
|:--------------|:--------------|--------:|------------------:|:------|:------|-----------:|
| store_id      | VARCHAR       |      28 |            0.0000 |       |       |    28.0000 |
| city          | VARCHAR       |      28 |            0.0000 |       |       |     4.0000 |
| night_enabled | BOOLEAN       |      28 |            0.0000 |       |       |     2.0000 |

## riders · rider_id

| column_name   | column_type   |   count |   null_percentage | avg   | std   |   distinct |
|:--------------|:--------------|--------:|------------------:|:------|:------|-----------:|
| rider_id      | VARCHAR       |     240 |            0.0000 |       |       |   240.0000 |
| city          | VARCHAR       |     240 |            0.0000 |       |       |     4.0000 |

## experiment_assignment · customer_id

| column_name      | column_type   |   count |   null_percentage | avg                 | std   |   distinct |
|:-----------------|:--------------|--------:|------------------:|:--------------------|:------|-----------:|
| customer_id      | VARCHAR       |   42000 |            0.0000 | nan                 |       | 42000.0000 |
| experiment_group | VARCHAR       |   42000 |            0.0000 | nan                 |       |     2.0000 |
| assigned_at      | DATE          |   42000 |            0.0000 | 2026-09-28 00:00:00 |       |     1.0000 |

## cost_rider_by_hour · hour

| column_name          | column_type   |   count |   null_percentage |     avg |    std |   distinct |
|:---------------------|:--------------|--------:|------------------:|--------:|-------:|-----------:|
| hour                 | BIGINT        |      24 |            0.0000 | 11.5000 | 7.0711 |    24.0000 |
| rider_cost_per_order | DOUBLE        |      24 |            0.0000 | 39.3333 | 9.0346 |     3.0000 |

## costs · single JSON object

| column_name                              | column_type   |   count |   null_percentage |       avg | std   |   distinct |
|:-----------------------------------------|:--------------|--------:|------------------:|----------:|:------|-----------:|
| gross_margin_on_goods                    | DOUBLE        |       1 |            0.0000 |    0.2200 |       |     1.0000 |
| packaging_cost_per_order                 | DOUBLE        |       1 |            0.0000 |    7.0000 |       |     1.0000 |
| night_store_cost_per_store_per_night_inr | DOUBLE        |       1 |            0.0000 | 2300.0000 |       |     1.0000 |
| notes                                    | VARCHAR       |       1 |            0.0000 |  nan      |       |     1.0000 |
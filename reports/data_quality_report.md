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
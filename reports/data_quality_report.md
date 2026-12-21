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
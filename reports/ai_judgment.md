## AI judgment and decision log
An independent pandas test reads the original CSVs, keeps the last duplicate, infers UTC from the Z suffix and maps city from customers. It checks all twelve SQL outputs, including city ranks and assigned-user lift. This cross-check shares the assessment definitions and cannot verify a private answer key.

AI wrote the pipeline, SQL, tests and narrative. No independent human sign-off has been obtained. Finance should verify refund policy and which costs can actually be avoided. Growth should choose a paid follow-up window before interpreting repeat as habit.

The first SQL draft used full-row DISTINCT. It left 319,394 deliveries versus 316,981 unique delivered IDs. Inspection showed alternate spellings and equivalent local and UTC clocks. Refunds attached more than once. Replacing DISTINCT with one canonical row per event ID restored the refund tie-out. Tests check normalized key consistency, fact uniqueness, event counts, time boundaries, joins and cost conservation. Dashboard tests exercise filter changes. The source formula governs primary CM. A sensitivity reverses the goods margin on refunded GMV.

## Review trail
1. The exact-row approach overstated deliveries by 2,413. The duplicate check compares normalized timestamps and commercial attributes. If they conflict, stop the release and reconcile upstream.
2. I checked how proportional store expenses affect the pricing comparison. A larger arm order share attracts more fixed cost even though staffing is unchanged. Allocated CM changes by INR -19.17 per user versus INR -12.48 before fixed costs. The latter answers the pricing question. Finance still needs to confirm capacity constraints.
3. The first forecast repeated a network total and used four one-step errors. The revision tests all available horizons, reports city errors separately and labels interval assumptions. The longest horizon has only one validation origin.
4. Human review remains necessary for refunds, avoidable store costs and paid retention. Automated assertions and independent calculations check implementation, without substituting for finance approval.
# Zippto Night Owl interview guide

Use these as practice answers. Describe what you personally reviewed and what AI implemented. Read the [decision log](../reports/ai_judgment.md), run the dashboard and trace an example before interviewing. All amounts are INR. Results cover 28 September through 22 November 2026 unless stated otherwise.

## Project understanding

### 1. Explain the project in 30 seconds
Zippto tested free delivery from midnight to 4 AM. The analysis connects order-level costs with randomized customer assignments. Night delivery lost ₹21.52 per order. The waiver raised orders per assigned user by 14.85% but reduced contribution before fixed costs. The recommendation is to end the broad waiver and test paid service in Bengaluru.

### 2. What business problem were you solving?
Finance wanted to know if nights covered their costs. Growth wanted evidence of lasting habits. Those are separate questions. One needs the full store bill, the other needs a randomized comparison and follow-up after the offer ends.

### 3. What was the workflow?
The pipeline checks the ZIP hash, imports source tables, normalizes events, matches refunds and builds a delivery ledger. SQL answers the 12 questions. Python estimates uncertainty and creates reports. Streamlit displays the results and GitHub Actions rebuilds the project.

### 4. Why SQL, Python, DuckDB and Streamlit?
DuckDB runs the joins and windows locally on 340,249 raw rows. SQL makes denominators visible. Python handles resampling, statistical models and independent checks. Streamlit lets someone narrow the market and export aggregates.

### 5. What was hardest?
The same event could appear in two time formats with different city spellings. Counting distinct rows understated duplication and inflated refunds when matching events back to sales.

## Data cleaning

### 6. How were duplicates identified?
The pipeline compares event IDs and checks that normalized times and commercial attributes agree. A row-number window keeps one record per event ID, preferring app records. That removed 3,702 rows, including 123 repeated refund events.

### 7. How were UTC and IST handled?
The 102,224 raw legacy rows had a Z suffix. Their timestamps advance five hours and thirty minutes. App timestamps are already local. For example, 18:30 UTC on 27 September becomes midnight on launch day. Exactly 04:00 counts as daytime.

### 8. How were negative refunds handled?
Refund event IDs end in -R. The pipeline removes that suffix, sums the negative amounts as positive refunds and joins once to the original sale. All 10,005 refunds reconcile to ₹3,374,553.45 over 16 weeks. Refunds reduce net GMV and never add deliveries.

### 9. How were test orders identified?
The source has an is_test flag. After deduplication, 900 test events were excluded, including 870 delivered orders and 30 cancellations.

### 10. How was the cleaned data validated?
340,249 minus 3,702 duplicates, 900 tests, 8,661 production cancellations and 10,005 refund events leaves 316,981 deliveries. Automated checks also cover missing joins, cost allocation and all 12 SQL results against a pandas reconstruction.

## SQL

### 11. Explain the most complex query
The [store calendar](../sql/01_model.sql) crosses every night-enabled store with each launch date and left joins night orders. Counting order IDs preserves zero volume on empty nights. Each active store-night bill is divided by its volume. Empty bills flow into the ledger separately.

### 12. How did you avoid duplication after joins?
Refunds are grouped to one row per original order before joining. Store-night volume uses store and date together. The tests check that fact row count equals distinct order IDs and the delivery count from the audit.

### 13. How did you calculate city profitability?
Group the night ledger by city, sum contribution and divide by actual delivery count. This weights busy stores correctly. Averaging store margins equally would give a small store too much influence.

### 14. How did you calculate repeat rate?
Count night deliveries per customer. Of 8,968 buyers, 85.72% ordered at least twice. The denominator excludes nonbuyers here because this question asks about repeat among buyers.

### 15. How did you calculate experiment lift?
Left join all assignments to eligible orders. Calculate deliveries per assigned customer in each group. Divide 0.7467 by 0.6501 using unrounded values, subtract one and multiply by 100. The lift was 14.85%.

## Unit economics

### 16. How was contribution calculated?
The supplied cost sheet gives 22% of gross basket value after discount, plus delivery fees. Deduct the hourly rider payout, ₹7 packaging and allocated overnight staffing. The primary formula follows the sheet. Reversing 22% of refunded GMV as a sensitivity changes night margin from −₹21.52 to −₹24.36 per order.

### 17. Why include zero-order nights?
An enabled store costs ₹2,300 for the night even if nobody orders. Sixteen stores over 56 nights cost ₹2,060,800. All 896 store-nights had deliveries here. A synthetic empty-night test protects the rule.

### 18. Which city was least profitable?
Hyderabad lost the most per order at ₹52.14. Gurugram lost the most in total at about ₹265,380. Bengaluru was closest to break-even at a ₹1.77 loss per order.

### 19. Were night orders profitable?
Across 29,343 deliveries, nights lost about ₹631,513 after store costs. Before those costs, they contributed about ₹1.43 million. Closing a shift only helps if savings exceed lost variable contribution.

### 20. What should the CFO do?
Stop the broad waiver. Test paid Bengaluru service first. Scaling the control group to the whole city suggests an eight-week contribution of ₹75,430 at unchanged capacity. That is a scenario. Mumbai needs a pricing test and the other two cities need staffing reviews.

## Experiment analysis

### 21. How was randomization validated?
There were 20,902 controls and 21,098 waiver assignments. The equal-split test gave p=0.339 and the city balance test p=0.492. Prior orders and GMV also looked balanced. These checks can detect obvious problems but cannot prove randomization.

### 22. Why include users with no orders?
Assignment occurred before ordering. Dropping nonbuyers would select on a possible treatment outcome. Intention-to-treat keeps all 42,000 users and gives nonbuyers zero orders.

### 23. What is a confidence interval?
A 95% interval procedure aims to cover the true effect in 95% of comparable repeated samples. Here the estimated increase was 0.0966 orders per assigned user with a customer-bootstrap interval of about 0.067 to 0.127.

### 24. How was significance tested?
The primary result uses a two-sided normal test with customer-level standard errors, p below 0.001. The report resamples customers within each arm 2,000 times for intervals. Adjusted regressions use HC3 errors and Holm correction across the robustness outcomes. Interactive slices use approximate intervals.

### 25. Did free delivery create incremental demand?
Night frequency rose 14.85%. Conversion rose only 0.35 percentage points with p=0.377. The evidence for higher order frequency is much stronger than the evidence for additional buyers.

### 26. Was the extra demand profitable?
At existing capacity, night contribution before fixed costs fell ₹12.48 per assigned user. Including daytime outcomes and adjusting for baseline activity, city and tenure still gives a ₹7.13 decline, with a 95% interval from −₹12.31 to −₹1.95.

### 27. How was novelty assessed?
The first half added 0.0721 orders per user versus 0.0244 in the second. A Welch test compared each user's second-half minus first-half change across groups. Lift was close to zero in week eight. A paid follow-up is needed to measure lasting habits.

## Dashboard

### 28. How was the dashboard designed?
The first view separates night economics from totals across selected hours. The city view compares break-even volumes. Experiment and demand pages explain uncertainty. Ask the data translates supported questions into visible aggregate SQL.

### 29. How do filters work?
City and assignment narrow the eligible cohort. Date, week, time band and hour narrow deliveries. That keeps eligible nonbuyers in experiment denominators. The fixed forecast and paid-service scenario use only the city selector, as labeled.

### 30. How were dashboard metrics validated?
The full launch view should show 173,726 deliveries and ₹95,121,024 net GMV rounded. Night alone shows 29,343 deliveries. App tests cover page changes, filtered calculations against SQL and an empty selection. The forecast is checked against its city components.

## AI judgment

### 31. Where was AI used?
Codex assisted with the SQL, Python pipeline, modeling, dashboard, testing, documentation and deployment. The repository records the checks. Describe any additional personal review only after actually performing it.

### 32. How was AI-generated SQL verified?
An independent pandas implementation starts from CSVs. It keeps the last duplicate, identifies UTC by suffix and takes city from customers. It reproduces all 12 SQL answers. Both implementations share the assessment definitions, so agreement cannot establish a match with an unseen official key.

### 33. What mistake did AI make?
The first query used full-row DISTINCT. Differences in location labels and timestamp representation left 319,394 delivery rows, even though there were only 316,981 unique valid delivered IDs.

### 34. How was it detected and fixed?
Comparing the row count with the unique-ID count revealed 2,413 surplus deliveries. Inspecting repeated IDs explained the discrepancy. Canonical event selection, refund grouping and automated uniqueness checks corrected it.

### 35. Which decisions require human judgment?
Decide whether refunds reverse goods margin, which staffing costs are avoidable, and how long to observe paid repeat. The project follows the supplied formula and shows a sensitivity. A reviewer should challenge those assumptions before committing to expansion.

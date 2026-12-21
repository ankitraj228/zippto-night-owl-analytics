-- Allocation follows each order's store-night share. Unallocated idle nights
-- stay in ledger at h = -1, outside the 24 hourly buckets.
select h as hour_ist, band, sum(n) orders,
       sum(gmv)/sum(n) aov, sum(revenue)/sum(n) revenue,
       sum(rider)/sum(n) rider, sum(pack)/sum(n) packaging,
       sum(overhead)/sum(n) store_cost, sum(cm)/sum(n) cm_per_order,
       sum(cm) total_cm
from ledger where h between 0 and 23
group by h, band order by h;

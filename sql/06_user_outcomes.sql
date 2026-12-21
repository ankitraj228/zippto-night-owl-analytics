-- One row per assignment. All outcomes use the same eight-week exposure.
with activity as (
 select customer_id,
 sum(gmv) filter(where band='Day') day_gmv,
 sum(variable_cm) total_variable,
 sum(variable_cm) filter(where band='Night') night_variable,
 count(distinct wk) filter(where band='Night') active_weeks,
 countif(band='Night' and wk<=4) early_orders,
 countif(band='Night' and wk>4) late_orders,
 countif(band='Night' and wk=8) final_orders
 from fact where wk>0 group by customer_id
)
select c.*, date '2026-09-28'-signup_date tenure,
 (arm='free_delivery')::int waiver,(nights>0)::int buyer,
 (nights>=2)::int repeat_user,
 coalesce(day_gmv,0) day_gmv,coalesce(total_variable,0) total_variable,
 coalesce(night_variable,0) night_variable,
 coalesce(active_weeks,0) active_weeks,
 coalesce(final_orders,0) final_orders,
 (coalesce(early_orders,0)>0 and coalesce(late_orders,0)>0)::int both_halves,
 coalesce(late_orders,0)-coalesce(early_orders,0) change_orders
from cohort c left join activity using(customer_id)
order by customer_id;

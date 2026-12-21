create or replace view cohort as
select a.customer_id,experiment_group arm,c.city,signup_date,
count(*) filter(wk<=0) pre_orders,coalesce(sum(gmv) filter(wk<=0),0) pre_gmv,
count(*) filter(wk>0 and band='Day') day_orders,
coalesce(sum(cm) filter(wk>0 and band='Day'),0) day_cm,
count(*) filter(wk>0 and band='Night') nights
from experiment_assignment a join customers c using(customer_id)
left join fact f using(customer_id) group by all;
create or replace view audit as
select (select count(*) from orders) raw_rows,count(*) unique_events,
countif(is_test) test_events,countif(not is_test) production,
countif(status='CANCELLED' and not is_test) cancelled,
countif(status='REFUNDED' and not is_test) refund_rows,
-sum(gmv) filter(status='REFUNDED' and not is_test) refunds_inr,
countif(status='DELIVERED' and not is_test) delivered from events;
create or replace view weekly as
with counts as (select arm,count(*) users from cohort group by arm)
select wk,arm,users,count(*) orders,count(*)/users frequency,count(distinct customer_id)/users conversion,
avg(gmv) aov,sum(cm)/users margin,sum(variable_cm)/users incremental_base,avg(delivery_fee) fee
from fact join counts using(arm) where wk>0 and band='Night' group by wk,arm,users;

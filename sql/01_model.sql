set timezone='UTC';
create or replace table events as
select * from orders qualify row_number() over(partition by order_id order by source_system,city)=1;
create or replace table refunds as
select regexp_replace(order_id,'-R$','') order_id,-sum(gmv) refund
from events where status='REFUNDED' and not is_test group by 1;
create or replace table clean as
with placed as (
select e.* exclude(city),e.city raw_city,s.city,s.night_enabled,
created_at::timestamp+if(source_system='legacy_pos', interval '330 minutes',interval '0 minutes') ist,
coalesce(refund,0) refunded, experiment_group arm
from events e join stores s using(store_id)
left join refunds using(order_id) join experiment_assignment using(customer_id)
where not is_test and status='DELIVERED')
select *,ist::date dt,hour(ist) h,if(hour(ist)<4,'Night','Day') band,
1+floor((ist::date-date '2026-09-28')/7)::int wk,
(delivered_minutes<=promised_minutes)::int timely
from placed;
create or replace table calendar as
select store_id,city,dt::date dt,count(order_id) volume,night_store_cost_per_store_per_night_inr fixed
from stores cross join generate_series(date '2026-09-28', (select max(dt) from clean),interval '1 day') t(dt)
cross join costs left join (select order_id,store_id,dt from clean where band='Night') using(store_id,dt)
where night_enabled group by all;
create or replace table fact as
select c.*,gross_margin_on_goods*(gmv-discount)+delivery_fee revenue,
rider_cost_per_order rider,packaging_cost_per_order pack,
if(band='Night',fixed/volume,0) overhead,
revenue-rider-pack variable_cm, variable_cm-overhead cm
from clean c join cost_rider_by_hour r on c.h=r.hour
cross join costs left join calendar k on c.store_id=k.store_id and c.dt=k.dt;
create or replace view ledger as
select city,dt,wk,band,h,arm,store_id,1 n,gmv,refunded,discount,delivery_fee fee,revenue,rider,pack,overhead,cm,timely,0 idle
from fact where wk>0
union all
select city,dt,1+floor((dt-date '2026-09-28')/7)::int,'Night',-1,'Unassigned',store_id,0,0,0,0,0,0,0,0,fixed,-fixed,0,fixed
from calendar where volume=0;
create or replace view economics as
select band,sum(n) n,sum(cm)/sum(n) cpu,sum(cm) cm,sum(overhead) fixed,sum(rider) rider,
sum(idle) idle,sum(cm-refunded*(select gross_margin_on_goods from costs))/sum(n) refund_adjusted,sum(cm)*100/sum(revenue) pct
from ledger group by 1;

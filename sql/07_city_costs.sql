with totals as (
 select city, sum(n) orders, sum(gmv) gross, sum(refunded) refunds,
 sum(discount) discounts,sum(fee) fees,sum(revenue) revenue,
 sum(rider) riders,sum(pack) packaging,sum(overhead) fixed,sum(idle) idle,
 sum(cm) contribution, sum(cm+overhead) variable_margin
 from ledger where band='Night' group by city
)
select *, contribution/orders cm_per_order,
 variable_margin/orders variable_per_order,
 ceil(fixed*orders/nullif(variable_margin,0)) break_even_orders,
 100*variable_margin/fixed fixed_coverage_pct,
 (contribution-refunds*gross_margin_on_goods)/orders refund_adjusted
from totals cross join (select gross_margin_on_goods from costs)
order by cm_per_order desc;

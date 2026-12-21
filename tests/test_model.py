import duckdb
import pytest

d = duckdb.connect("data/processed/owl.db", read_only=True)


@pytest.mark.parametrize(
    "query",
    [
        "select count(*)=count(distinct order_id) and count(*)=(select delivered from audit) and bool_and(status='DELIVERED' and not is_test and cm is not null and timely is not null) from fact",
        "select count(distinct order_id)=count(distinct(order_id,status,is_test,gmv,customer_id,store_id,discount,delivery_fee,created_at::timestamp+if(source_system='legacy_pos',interval '330 minutes',interval '0 minutes'))) from orders",
        "select count(*)=0 from fact anti join riders using(rider_id)",
        "select count(*)=0 from fact join customers using(customer_id) where fact.city<>customers.city",
        "select count(*)=count(distinct customer_id) and count(*)=(select count(*) from customers) and count(*)=(select count(*) from experiment_assignment) from cohort",
        "select count(*)=(select refund_rows from audit) and abs(sum(refunded)-(select refunds_inr from audit))<.01 from fact where refunded>0",
        "select count(*)=56*(select count(*) from stores where night_enabled) and abs(sum(fixed)-(select sum(overhead) from ledger))<.01 from calendar",
        "select abs(sum(cm)-sum(revenue-rider-pack-overhead))<.01 and sum(n)=(select count(*) from fact where wk>0) and sum(n)=(select sum(n) from economics) from ledger",
        "select sum(orders)=(select sum(n) from ledger where band='Night') and count(*)=16 from weekly",
        "select sum(n)=(select count(*) from fact where wk>0) from (select city,wk,sum(n) n from ledger group by all)",
        "select bool_and((source_system='legacy_pos')=ends_with(created_at,'Z')) from orders",
        "select bool_and(gmv>0 and discount between 0 and gmv and delivery_fee>=0 and refunded between 0 and gmv) from fact",
    ],
)
def test_integrity(query):
    assert d.sql(query).fetchall()[0][0], query


def test_boundary_and_empty_store():
    con = duckdb.connect()
    con.execute(
        "create table orders as select * from (values ('2026-09-27T18:30:00Z','legacy_pos','a'),('2026-09-28 04:00:00','app','b')) t(created_at,source_system,order_id)"
    )
    assert con.sql(
        "select hour(created_at::timestamp+if(source_system='legacy_pos',interval '330 minutes',interval '0 minutes'))<4 from orders order by order_id"
    ).fetchall() == [(True,), (False,)]
    con.execute(
        "create table calendar as select 'x' store_id,'Test' city,date '2026-09-28' dt,0 volume,2300 fixed"
    )
    con.execute(
        "create table fact as select 'x' city,today() dt,1 wk,'Night' band,0 h,'control' arm,'x' store_id,0 gmv,0 refunded,0 discount,0 delivery_fee,0 revenue,0 rider,0 pack,0 overhead,0 cm,0 timely where false"
    )
    from pathlib import Path

    con.execute(
        "create or replace view ledger as"
        + Path("sql/01_model.sql")
        .read_text()
        .split("create or replace view ledger as")[1]
        .split(";")[0]
    )
    assert con.sql("select n,cm from ledger").fetchall()[0] == (0, -2300)

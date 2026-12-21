from streamlit.testing.v1 import AppTest


def test_dashboard():
    a = AppTest.from_file("../app.py", default_timeout=45).run()
    assert not a.exception
    before = a.metric[0].value
    a.selectbox[0].select("Night").run()
    assert a.metric[0].value != before
    a.multiselect[0].select("Mumbai").run()
    a.multiselect[1].select(2).run()
    a.multiselect[2].select(1).run()
    assert not a.exception
    for page in a.radio[0].options:
        a.radio[0].set_value(page).run()
        assert not a.exception, page
    a.sidebar.selectbox[1].select("control").run()
    assert not a.exception


def test_filter_totals():
    import duckdb

    a = AppTest.from_file("../app.py", default_timeout=45).run()
    a.sidebar.selectbox[0].select("Night")
    a.sidebar.multiselect[0].select("Mumbai")
    a.sidebar.multiselect[1].select(2)
    a.sidebar.selectbox[1].select("control")
    a.sidebar.multiselect[2].select(1).run()
    with duckdb.connect("data/processed/owl.db", read_only=True) as db:
        n, net, avg, cm = db.sql(
            "select count(*),sum(gmv-refunded),avg(gmv),sum(cm) from fact where city='Mumbai' and wk=2 and arm='control' and band='Night' and h=1"
        ).fetchall()[0]
    assert [m.value for m in a.metric] == [
        f"{n:,}",
        f"₹{net:,.0f}",
        f"₹{avg:,.2f}",
        ("−" if cm < 0 else "") + f"₹{abs(cm):,.0f}",
    ]
    a.sidebar.selectbox[0].select("Day").run()
    assert not a.exception and "No deliveries" in a.info[0].value

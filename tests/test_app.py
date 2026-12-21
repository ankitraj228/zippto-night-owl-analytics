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

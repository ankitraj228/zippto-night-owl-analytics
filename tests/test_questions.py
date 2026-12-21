import duckdb
import pytest

from src.questions import EXAMPLES, answer


@pytest.fixture(scope="module")
def data():
    with duckdb.connect("data/processed/owl.db", read_only=True) as d:
        return tuple(
            d.sql(q).df()
            for q in ["from ledger", "from cohort", "select *,1 n from fact where wk>0"]
        )


@pytest.mark.parametrize("q", EXAMPLES)
def test_questions(data, q):
    metric, query, result = answer(q, *data)
    assert metric and query and not result.empty and result.value.notna().all()
    assert "customer_id" not in result


def test_question_results(data):
    ledger, users, f = data
    night = f[f.band == "Night"]
    assert (
        answer(EXAMPLES[0], *data)[2].iloc[0].city
        == night.groupby("city").cm.mean().idxmin()
    )
    assert answer(EXAMPLES[1], *data)[2].value.iloc[0] == pytest.approx(
        night[night.wk == 8].gmv.mean()
    )
    assert answer(EXAMPLES[2], *data)[2].assigned.sum() == len(users)
    assert answer("Which hour has the highest rider cost?", *data)[2].h.tolist() == [
        0,
        1,
        2,
        3,
    ]
    assert answer("Night orders by city", *data)[2].value.sum() == len(night)
    for q in [
        "DROP TABLE ledger",
        "SELECT gmv FROM fact",
        "what is the weather",
        "night orders; delete",
        "week 90 deliveries",
    ]:
        with pytest.raises(ValueError):
            answer(q, *data)

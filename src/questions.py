"""Translate a short business question into a read-only aggregate query."""

import re

import duckdb

EXAMPLES = [
    "Which city has the lowest night margin per order?",
    "What was night AOV last week?",
    "Compare treatment and control conversion",
    "Which hour has the highest rider cost?",
    "Show night refund rates by city",
    "Compare night orders per user by group",
    "Night contribution by week in Mumbai",
    "Night repeat rate by city",
]
METRICS = {
    "margin per order": "sum(cm)/nullif(sum(n),0)",
    "total contribution": "sum(cm)",
    "average order value": "sum(gmv)/nullif(sum(n),0)",
    "refund rate (%)": "100*sum(refunded)/nullif(sum(gmv),0)",
    "on time (%)": "100*sum(timely)/nullif(sum(n),0)",
    "rider cost per order": "sum(rider)/nullif(sum(n),0)",
    "net GMV": "sum(gmv-refunded)",
    "GMV": "sum(gmv)",
    "deliveries": "sum(n)",
}
USER_METRICS = {
    "conversion (%)": "100*avg((orders>0)::int)",
    "repeat among buyers (%)": "100*countif(orders>=2)/nullif(countif(orders>0),0)",
    "orders per assigned user": "avg(orders)",
}


def answer(question, ledger, users, deliveries):
    q = " ".join(question.lower().split())
    if len(q) > 180 or re.search(
        r"[;']|--|/\*|\b(delete|update|drop|insert|select|create|attach|copy|alter|pragma|install|load|read_csv)\b",
        q,
    ):
        raise ValueError("Use a business question without SQL.")
    if "conversion" in q:
        metric = "conversion (%)"
    elif "repeat" in q:
        metric = "repeat among buyers (%)"
    elif "frequency" in q or "per user" in q or "per assigned" in q:
        metric = "orders per assigned user"
    elif "refund" in q:
        metric = "refund rate (%)"
    elif "rider" in q:
        metric = "rider cost per order"
    elif "on time" in q or "on-time" in q:
        metric = "on time (%)"
    elif "aov" in q or "average order" in q or "basket" in q:
        metric = "average order value"
    elif re.search(r"\b(margin|profit|cm|contribution)\b", q):
        metric = (
            "margin per order"
            if "per order" in q or ("margin" in q and "total" not in q)
            else "total contribution"
        )
    elif "gmv" in q:
        metric = "net GMV" if "net" in q else "GMV"
    elif "orders" in q or "deliveries" in q:
        metric = "deliveries"
    else:
        raise ValueError("Try one metric from the examples below.")
    people = metric in USER_METRICS
    dims = []
    if re.search(r"\bcit(y|ies)\b", q):
        dims.append("city")
    if re.search(r"\bhours?\b|hourly", q):
        dims.append("h")
    if re.search(r"by week|weekly|each week|which week", q):
        dims.append("wk")
    if re.search(
        r"group|assignment|arm\b|compare treatment|treatment and control|control and treatment",
        q,
    ) or (people and not dims and "control" not in q and "treatment" not in q):
        dims.append("arm")
    if people and ("h" in dims or "wk" in dims):
        raise ValueError(
            "For customer metrics choose a week or hour in the sidebar, then group by city or arm."
        )
    clauses = []
    population = []
    for city in ["Bengaluru", "Mumbai", "Hyderabad", "Gurugram"]:
        if city.lower() in q:
            population.append(city)
    if population:
        names = ",".join("'" + v + "'" for v in population)
        users = users[users.city.isin(population)]
        clauses.append("city in (" + names + ")")
    if "arm" not in dims and ("control" in q or "treatment" in q):
        arm = "control" if "control" in q else "free_delivery"
        users = users[users.arm == arm]
        clauses.append(f"arm='{arm}'")
    day = bool(re.search(r"\bday(time)?\b", q))
    if day and "night" in q:
        if people:
            raise ValueError("Choose one time band for user metrics.")
        dims.append("band")
    elif day:
        clauses.append("band='Day'")
    elif "night" in q or people:
        clauses.append("band='Night'")
    if "last week" in q:
        clauses.append("wk=(select max(wk) from filtered_ledger)")
    elif m := re.search(r"week (\d+)", q):
        if not 1 <= int(m[1]) <= 8:
            raise ValueError("Choose a launch week from 1 to 8.")
        clauses.append(f"wk={int(m[1])}")
    where = " WHERE " + " AND ".join(clauses) if clauses else ""
    group = ", ".join(dims)
    prefix = group + ", " if group else ""
    suffix = " GROUP BY " + group if group else ""
    if people:
        source = f"""WITH purchases AS (
 SELECT customer_id, sum(n) AS orders FROM filtered_deliveries{where}
 GROUP BY customer_id
), outcomes AS (
 SELECT city,arm,coalesce(orders,0) AS orders FROM filtered_users
 LEFT JOIN purchases USING (customer_id)
)
"""
        query = (
            source
            + f"SELECT {prefix}count(*) AS assigned, {USER_METRICS[metric]} AS value FROM outcomes"
            + suffix
        )
    else:
        query = (
            f"SELECT {prefix}{METRICS[metric]} AS value FROM filtered_ledger"
            + where
            + suffix
        )
    if dims:
        if re.search(r"lowest|worst|least|most negative|minimum", q):
            query += " QUALIFY dense_rank() OVER (ORDER BY value ASC NULLS LAST)=1"
        elif re.search(r"highest|best|most|maximum", q):
            query += " QUALIFY dense_rank() OVER (ORDER BY value DESC NULLS LAST)=1"
        query += " ORDER BY " + group
    with duckdb.connect(config={"enable_external_access": False}) as d:
        for name, t in [
            ("filtered_ledger", ledger),
            ("filtered_users", users),
            ("filtered_deliveries", deliveries),
        ]:
            d.register(name, t)
        result = d.sql(query).df()
    return metric, query, result

import hashlib
import subprocess
import zipfile
from pathlib import Path as P

import duckdb

raw = P("data/raw")


def build():
    raw.mkdir(parents=True, exist_ok=True)
    z = raw / "source.zip"
    if not z.exists():
        subprocess.run(
            [
                "curl",
                "-fsSL",
                "https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797833337810-zippto_night_owl_v1.1.zip",
                "-o",
                str(z),
            ],
            check=True,
        )
    if (
        hashlib.sha256(z.read_bytes()).hexdigest()
        != "51695f151f550dbf3268389acac242c2fae7973002977125c353b34df342946e"
    ):
        raise ValueError("Unexpected archive")
    zipfile.ZipFile(z).extractall(raw)
    P("data/processed").mkdir(exist_ok=True)
    db = duckdb.connect("data/processed/owl.db")
    for p in sorted(raw.glob("*.csv")):
        db.execute(
            f"create or replace table {p.stem} as from read_csv_auto('{p}', sample_size=-1"
            + (",types={'created_at':'VARCHAR'}" if p.stem == "orders" else "")
            + ")"
        )
    db.execute(
        "create or replace table costs as from read_json_auto('data/raw/cost_sheet.json')"
    )
    for p in sorted(P("sql").glob("0[1-4]*")):
        db.execute(p.read_text())
    return db


if __name__ == "__main__":
    db = build()
    for q in P("sql/05_business_questions.sql").read_text().strip(";\n").split(";"):
        print(db.sql(q).fetchall())
    db.execute(
        """copy (select customer_id,city,dt,wk,h,band,arm,store_id,1 n,gmv,discount,refunded,delivery_fee fee,revenue,rider,pack,overhead,variable_cm,cm,timely from fact where wk>0) to 'data/processed/orders.parquet' (format parquet)"""
    )
    db.execute("copy cohort to 'data/processed/users.parquet' (format parquet)")
    db.close()
    import sys

    subprocess.run([sys.executable, "report.py"], check=True)

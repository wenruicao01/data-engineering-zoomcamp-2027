import duckdb, requests, pathlib
url = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet"
path = pathlib.Path("data/yellow_tripdata_2025-01.parquet")
path.parent.mkdir(exist_ok=True)
if not path.exists():
    print("downloading...")
    path.write_bytes(requests.get(url).content)
con = duckdb.connect("taxi.duckdb")
con.execute("CREATE OR REPLACE TABLE yellow_taxi AS SELECT * FROM read_parquet(?)", [str(path)])
print(con.execute("SELECT count(*) FROM yellow_taxi").fetchone())
print(con.execute("SELECT PULocationID, count(*) trips FROM yellow_taxi GROUP BY 1 ORDER BY 2 DESC LIMIT 5").fetchall())

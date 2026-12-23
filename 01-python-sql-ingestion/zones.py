import duckdb, requests, pathlib
url = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"
path = pathlib.Path("data/taxi_zone_lookup.csv")
if not path.exists():
    path.write_bytes(requests.get(url).content)
con = duckdb.connect("taxi.duckdb")
con.execute("CREATE OR REPLACE TABLE zones AS SELECT * FROM read_csv_auto(?)", [str(path)])
rows = con.execute("""
  SELECT z.Zone, z.Borough, count(*) trips
  FROM yellow_taxi t JOIN zones z ON t.PULocationID = z.LocationID
  GROUP BY 1, 2 ORDER BY 3 DESC LIMIT 5
""").fetchall()
for r in rows: print(r)

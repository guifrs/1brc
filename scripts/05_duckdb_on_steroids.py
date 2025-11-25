import duckdb
import os
import time

sql = """
WITH src AS (
  SELECT * FROM READ_CSV(
    'data/measurements.txt',
    header=false,
    columns={'station_name':'VARCHAR','measurement':'DOUBLE'},
    delim=';',
    quote='',
    escape='',
    nullstr='',
    ignore_errors=true,
    parallel=true
  )
),
agg AS (
  SELECT
    station_name,
    MIN(measurement) AS mn,
    ROUND(AVG(measurement), 1) AS mu,
    MAX(measurement) AS mx
  FROM src
  GROUP BY station_name
  ORDER BY station_name
),
pairs AS (
  SELECT format('{}={}/{}/{}', station_name, mn, mu, mx) AS kv FROM agg
)
SELECT '{' || string_agg(kv, ', ') || '}' AS result FROM pairs;
"""

start = time.perf_counter()
with duckdb.connect() as conn:
    conn.execute(f"PRAGMA threads={os.cpu_count()}")
    # opcional: spill e memória
    # conn.execute("PRAGMA temp_directory='tmp_duckdb'")
    # conn.execute("PRAGMA memory_limit='80%'")

    res = conn.sql(sql).fetchone()[0]
    print(res)

end = time.perf_counter()
print(f"\nElapsed time: {end - start:.3f} s")

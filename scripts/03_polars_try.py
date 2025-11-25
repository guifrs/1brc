"""
Solution for the 1 Billion Rows Challenge using Polars (lazy mode).

Reads the measurements file, calculates min, mean, and max temperature per station,
and prints the results sorted alphabetically in the required format.
"""

import polars as pl
import os
import time


def main(filename):
    start = time.perf_counter()

    df = pl.scan_csv(
        filename,
        separator=";",
        has_header=False,
        schema={"station": pl.Utf8, "temperature": pl.Float32},
        new_columns=["station", "temperature"],
        ignore_errors=True,
        quote_char=None,
    ).with_columns(pl.col("station").cast(pl.Categorical))

    agg = (
        df.group_by("station")
        .agg(
            [
                pl.col("temperature").min().alias("min"),
                pl.col("temperature").mean().alias("mean"),
                pl.col("temperature").max().alias("max"),
            ]
        )
        .sort("station")
        .collect(engine=True)  # << ESSENCIAL
    )

    output = ", ".join(
        f"{row['station']}={row['min']}/{row['mean']}/{row['max']}"
        for row in agg.iter_rows(named=True)
    )
    print(f"{{{output}}}")

    end = time.perf_counter()
    print(f"\nElapsed time: {end - start:.3f} s")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(script_dir, "..", "data", "measurements.txt")
    main(filename)

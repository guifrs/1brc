"""
Simple solution for the 1 Billion Rows Challenge using only Python's standard library.

This script reads a text file with temperature measurements per weather station,
calculates the min, mean, and max temperature for each station, and prints the results
sorted alphabetically in the required format.
"""

import os
import time
from collections import defaultdict


def main(filename):
    start = time.perf_counter()  # inicia cronômetro

    stats = defaultdict(list)

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                station, temp = line.split(";")
                temp = float(temp)
                stats[station].append(temp)
            except ValueError:
                continue  # skip malformed lines

    results = {}
    for station, temps in stats.items():
        min_temp = round(min(temps), 1)
        mean_temp = round(sum(temps) / len(temps), 1)
        max_temp = round(max(temps), 1)
        results[station] = f"{min_temp}/{mean_temp}/{max_temp}"

    output = ", ".join(f"{station}={results[station]}" for station in sorted(results))
    print(f"{{{output}}}")

    end = time.perf_counter()
    elapsed = end - start
    print(f"\nElapsed time: {elapsed:.3f} seconds")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(script_dir, "..", "data", "measurements.txt")
    main(filename)

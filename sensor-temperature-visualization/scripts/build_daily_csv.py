#!/usr/bin/env python3

import csv
import gzip
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW_ROOT = ROOT / "assets" / "raw"
OUTPUT = ROOT / "data" / "daily_temperature_means.csv"

SOURCE_BY_FOLDER = {
    "s467t5grh3ge3yxqt6wfxjtzny_termocosa_20250919-20261103": "termocosa_2025",
    "xwwd1ssztifruk5oawucizos6w_termostatica_tc_2025-09-19-2026-11-03": "termostatica_tc",
    "zzcmcm789iygbqe946y9k5rsbr_termocosa_20241202-20261103": "termocosa_2024",
}


def parse_timestamp(value):
    return datetime.fromisoformat(value)


def parse_temperature(value):
    try:
        temperature = float(value)
    except (TypeError, ValueError):
        return None
    return temperature if math.isfinite(temperature) else None


def read_file(path):
    with gzip.open(path, "rt", encoding="utf-8-sig", errors="replace", newline="") as stream:
        sample = stream.readline().rstrip("\r\n")
        has_header = sample.startswith("datetime,")
        stream.seek(0)
        reader = csv.reader(stream)
        if has_header:
            header = next(reader)
        else:
            header = None

        for values in reader:
            if not values or len(values) < 2:
                continue
            try:
                timestamp = parse_timestamp(values[0])
            except ValueError:
                continue
            if header is None:
                header = ["datetime", *(f"channel_{index}" for index in range(1, len(values)))]
            temperatures = {
                index: parse_temperature(value)
                for index, value in enumerate(values[1:])
            }
            yield timestamp, temperatures


def main():
    grouped = defaultdict(list)
    processed_files = 0
    empty_files = 0

    for source_dir in sorted(RAW_ROOT.iterdir()):
        if not source_dir.is_dir():
            continue
        source = SOURCE_BY_FOLDER[source_dir.name]
        for path in source_dir.glob("*.csv.gz"):
            records = 0
            for timestamp, temperatures in read_file(path):
                date = timestamp.date().isoformat()
                for sensor_index, temperature in temperatures.items():
                    if temperature is not None:
                        grouped[(source, date, sensor_index)].append(temperature)
                        records += 1
            if records:
                processed_files += 1
            else:
                empty_files += 1

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(
            [
                "date",
                "source",
                "sensor_column",
                "reading_count",
                "temp_mean_c",
                "temp_min_c",
                "temp_max_c",
            ]
        )
        for (source, date, sensor_index), values in sorted(grouped.items()):
            writer.writerow(
                [
                    date,
                    source,
                    f"t{sensor_index}",
                    len(values),
                    f"{sum(values) / len(values):.4f}",
                    f"{min(values):.4f}",
                    f"{max(values):.4f}",
                ]
            )

    print(f"files_with_data={processed_files}")
    print(f"empty_or_invalid_files={empty_files}")
    print(f"output_rows={len(grouped)}")


if __name__ == "__main__":
    main()

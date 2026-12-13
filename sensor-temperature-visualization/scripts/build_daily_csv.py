#!/usr/bin/env python3

# Author: Лада Косова

import csv
import gzip
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_ROOT = ROOT / "assets" / "raw"
OUTPUT = ROOT / "data" / "daily_temperature_means.csv"
TERMOSTATICA_FOLDER = "xwwd1ssztifruk5oawucizos6w_termostatica_tc_2025-09-19-2026-11-03"
PHYSICAL_TEMPERATURE_RANGE_C = (-60.0, 45.0)
CORRUPTED_LOGGER_ROWS = {
    ("termocosa_2024", "2025-02-09T04:51:00"),
}

SOURCE_BY_FOLDER = {
    "s467t5grh3ge3yxqt6wfxjtzny_termocosa_20250919-20261103": "termocosa_2025",
    TERMOSTATICA_FOLDER: "termostatica_tc",
    "zzcmcm789iygbqe946y9k5rsbr_termocosa_20241202-20261103": "termocosa_2024",
}

LOCATION_BY_SOURCE = {
    "termocosa_2024": "Тункинская долина",
    "termocosa_2025": "Боргойская степь (termocosa)",
    "termostatica_tc": "Боргойская степь (termostatica)",
}

DEPTHS_BY_SOURCE = {
    "termocosa_2024": {index: depth for index, depth in enumerate(range(0, 301, 30))},
    "termocosa_2025": dict(
        zip(
            range(1, 13),
            (3, 28, 53, 78, 103, 128, 153, 178, 203, 228, 253, 278),
            strict=True,
        )
    ),
    "termostatica_tc": dict(
        zip(
            range(1, 16),
            (1, 19, 39, 59, 79, 99, 119, 139, 159, 179, 199, 219, 239, 259, 279),
            strict=True,
        )
    ),
}


def parse_timestamp(value):
    return datetime.fromisoformat(value)


def parse_temperature(value):
    try:
        temperature = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(temperature):
        return None
    minimum_temperature, maximum_temperature = PHYSICAL_TEMPERATURE_RANGE_C
    return (
        temperature
        if minimum_temperature <= temperature <= maximum_temperature
        else None
    )


def read_file(path):
    with gzip.open(
        path, "rt", encoding="utf-8-sig", errors="replace", newline=""
    ) as stream:
        reader = csv.reader(stream)
        header = None

        for row_number, values in enumerate(reader):
            if not values or len(values) < 2:
                continue
            if row_number == 0 and values[0] == "datetime":
                header = values
                continue
            try:
                timestamp = parse_timestamp(values[0])
            except ValueError:
                continue
            if header is None:
                header = [
                    "datetime",
                    *(f"channel_{index}" for index in range(1, len(values))),
                ]
            temperatures = {
                index: parse_temperature(value)
                for index, value in enumerate(values[1:])
            }
            yield timestamp, temperatures


def main():
    grouped = defaultdict(list)
    processed_files = 0
    empty_files = 0
    rejected_rows = 0

    for source_dir in sorted(RAW_ROOT.iterdir()):
        if not source_dir.is_dir():
            continue
        source = SOURCE_BY_FOLDER[source_dir.name]
        for path in source_dir.glob("*.csv.gz"):
            records = 0
            for timestamp, temperatures in read_file(path):
                if (source, timestamp.isoformat()) in CORRUPTED_LOGGER_ROWS:
                    rejected_rows += 1
                    continue
                date = timestamp.date().isoformat()
                valid_readings = False
                for sensor_index, temperature in temperatures.items():
                    if (
                        sensor_index in DEPTHS_BY_SOURCE[source]
                        and temperature is not None
                    ):
                        grouped[(source, date, sensor_index)].append(temperature)
                        valid_readings = True
                if valid_readings:
                    records += 1
            if records:
                processed_files += 1
            else:
                empty_files += 1

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(
            [
                "date",
                "location",
                "source",
                "sensor_column",
                "depth_cm",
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
                    LOCATION_BY_SOURCE[source],
                    source,
                    f"t{sensor_index}",
                    DEPTHS_BY_SOURCE[source][sensor_index],
                    len(values),
                    f"{sum(values) / len(values):.4f}",
                    f"{min(values):.4f}",
                    f"{max(values):.4f}",
                ]
            )

    print(f"files_with_data={processed_files}")
    print(f"empty_or_invalid_files={empty_files}")
    print(f"output_rows={len(grouped)}")
    print(f"rejected_logger_rows={rejected_rows}")


if __name__ == "__main__":
    main()

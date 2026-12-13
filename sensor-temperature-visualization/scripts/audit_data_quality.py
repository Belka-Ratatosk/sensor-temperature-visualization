#!/usr/bin/env python3

# Author: Лада Косова

import csv
import gzip
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "data" / "daily_temperature_means.csv"
RAW_ROOT = ROOT / "assets" / "raw"
REPORT = ROOT / "assets" / "reports" / "data-quality-audit.json"
PHYSICAL_TEMPERATURE_RANGE_C = (-60.0, 45.0)

EXPECTED = {
    "termocosa_2024": {
        "location": "Тункинская долина",
        "start": date(2024, 12, 2),
        "end": date(2026, 11, 3),
        "depths": list(range(0, 301, 30)),
    },
    "termocosa_2025": {
        "location": "Боргойская степь (termocosa)",
        "start": date(2025, 9, 19),
        "end": date(2026, 11, 3),
        "depths": list(range(3, 279, 25)),
    },
    "termostatica_tc": {
        "location": "Боргойская степь (termostatica)",
        "start": date(2025, 9, 19),
        "end": date(2026, 11, 3),
        "depths": [1, 19, 39, 59, 79, 99, 119, 139, 159, 179, 199, 219, 239, 259, 279],
    },
}

RAW_BY_SOURCE = {
    "termocosa_2024": "zzcmcm789iygbqe946y9k5rsbr_termocosa_20241202-20261103",
    "termocosa_2025": "s467t5grh3ge3yxqt6wfxjtzny_termocosa_20250919-20261103",
    "termostatica_tc": (
        "xwwd1ssztifruk5oawucizos6w_termostatica_tc_2025-09-19-2026-11-03"
    ),
}


def date_range(start, end):
    return [start + timedelta(days=offset) for offset in range((end - start).days + 1)]


def contiguous_dates(dates):
    if not dates:
        return []
    ordered = sorted(dates)
    runs = [[ordered[0]]]
    for current in ordered[1:]:
        if current == runs[-1][-1] + timedelta(days=1):
            runs[-1].append(current)
        else:
            runs.append([current])
    return runs


def audit_daily_data():
    records = defaultdict(dict)
    duplicates = []
    order_violations = []
    physical_range_violations = []
    with DATASET.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        for row in reader:
            source = row["source"]
            day = date.fromisoformat(row["date"])
            depth = int(row["depth_cm"])
            key = (source, day, depth)
            if key in records[source]:
                duplicates.append(
                    {
                        "source": source,
                        "date": day.isoformat(),
                        "depth_cm": depth,
                    }
                )
                continue
            mean_temperature = float(row["temp_mean_c"])
            minimum_temperature = float(row["temp_min_c"])
            maximum_temperature = float(row["temp_max_c"])
            if not (minimum_temperature <= mean_temperature <= maximum_temperature):
                order_violations.append(key)
            if not (
                PHYSICAL_TEMPERATURE_RANGE_C[0]
                <= minimum_temperature
                <= PHYSICAL_TEMPERATURE_RANGE_C[1]
                and PHYSICAL_TEMPERATURE_RANGE_C[0]
                <= maximum_temperature
                <= PHYSICAL_TEMPERATURE_RANGE_C[1]
            ):
                physical_range_violations.append(key)
            records[source][key] = {
                "date": day,
                "location": row["location"],
                "sensor_column": row["sensor_column"],
                "reading_count": int(row["reading_count"]),
                "temp_mean_c": mean_temperature,
                "temp_min_c": minimum_temperature,
                "temp_max_c": maximum_temperature,
            }

    sources = {}
    for source, definition in EXPECTED.items():
        days = date_range(definition["start"], definition["end"])
        depths = definition["depths"]
        source_records = records[source]
        observed_days = {day for _, day, _ in source_records}
        missing_days = sorted(set(days) - observed_days)
        missing_depth_days = [
            (day, depth)
            for day in days
            for depth in depths
            if (source, day, depth) not in source_records
        ]
        missing_by_depth = Counter(depth for _, depth in missing_depth_days)
        longest_by_depth = {}
        for depth in depths:
            missing = [
                day for day in days if (source, day, depth) not in source_records
            ]
            runs = contiguous_dates(missing)
            longest_by_depth[str(depth)] = max(
                (
                    {
                        "start": run[0].isoformat(),
                        "end": run[-1].isoformat(),
                        "days": len(run),
                    }
                    for run in runs
                ),
                key=lambda item: item["days"],
                default=None,
            )
        counts = [item["reading_count"] for item in source_records.values()]
        low_coverage_threshold = math.ceil(statistics.median(counts) / 2)
        low_coverage = sorted(
            (
                {
                    "date": item["date"].isoformat(),
                    "depth_cm": depth,
                    "reading_count": item["reading_count"],
                }
                for (source_key, _, depth), item in source_records.items()
                if source_key == source
                and item["reading_count"] < low_coverage_threshold
            ),
            key=lambda item: (item["reading_count"], item["date"], item["depth_cm"]),
        )
        locations = {item["location"] for item in source_records.values()}
        observed_depths = {depth for _, _, depth in source_records}
        source_report = {
            "location": definition["location"],
            "locations_match_expected": locations == {definition["location"]},
            "depths_match_expected": sorted(observed_depths) == depths,
            "rows": len(source_records),
            "expected_days": len(days),
            "days_with_any_data": len(observed_days),
            "days_without_any_data": len(missing_days),
            "actual_date_min": min(observed_days).isoformat(),
            "actual_date_max": max(observed_days).isoformat(),
            "expected_date_min": definition["start"].isoformat(),
            "expected_date_max": definition["end"].isoformat(),
            "expected_depth_day_cells": len(days) * len(depths),
            "present_depth_day_cells": len(source_records),
            "missing_depth_day_cells": len(missing_depth_days),
            "missing_depth_days_when_day_exists": len(
                [
                    (day, depth)
                    for day, depth in missing_depth_days
                    if day in observed_days
                ]
            ),
            "missing_by_depth_cm": {
                str(depth): missing_by_depth[depth] for depth in depths
            },
            "longest_gap_by_depth_cm": longest_by_depth,
            "fully_missing_date_runs": [
                {
                    "start": run[0].isoformat(),
                    "end": run[-1].isoformat(),
                    "days": len(run),
                }
                for run in contiguous_dates(missing_days)
            ],
            "reading_count_min": min(counts),
            "reading_count_median": statistics.median(counts),
            "reading_count_max": max(counts),
            "low_coverage_threshold_strict": low_coverage_threshold,
            "low_coverage_rows": low_coverage[:30],
            "temperature_order_violations": sum(
                1 for key in order_violations if key[0] == source
            ),
            "temperature_range_violations": sum(
                1 for key in physical_range_violations if key[0] == source
            ),
        }
        sources[source] = source_report
    return {
        "duplicate_date_source_depth_rows": duplicates,
        "temperature_order_violation_rows": len(order_violations),
        "physical_temperature_range_c": PHYSICAL_TEMPERATURE_RANGE_C,
        "temperature_range_violation_rows": len(physical_range_violations),
        "sources": sources,
    }


def audit_raw_files():
    sources = {}
    for source, folder in RAW_BY_SOURCE.items():
        raw_dir = RAW_ROOT / folder
        expected_days = set(
            date_range(EXPECTED[source]["start"], EXPECTED[source]["end"])
        )
        file_dates = set()
        headerless_files = []
        wrong_date_files = []
        files_without_selected_values = []
        valid_values_by_day = defaultdict(int)
        for path in raw_dir.glob("*.csv.gz"):
            match = re.search(r"_(\d{4}-\d{2}-\d{2})\.csv\.gz$", path.name)
            if match:
                filename_day = date.fromisoformat(match.group(1))
                file_dates.add(filename_day)
            header_seen = False
            first_data_row = None
            valid_selected_values = 0
            last_timestamp = None
            with gzip.open(
                path, "rt", encoding="utf-8-sig", errors="replace", newline=""
            ) as stream:
                reader = csv.reader(stream)
                for row_number, values in enumerate(reader):
                    if not values:
                        continue
                    if (
                        not header_seen
                        and row_number == 0
                        and values[0].strip().lower() == "datetime"
                    ):
                        header_seen = True
                        continue
                    if first_data_row is None:
                        first_data_row = values
                    try:
                        timestamp = date.fromisoformat(values[0].split("T", 1)[0])
                    except (IndexError, ValueError):
                        continue
                    last_timestamp = timestamp
                    valid_selected_values += sum(
                        1 for value in values[1:] if try_parse_temperature(value)
                    )
            if match and last_timestamp is not None and last_timestamp != filename_day:
                wrong_date_files.append(path.name)
            if not header_seen and first_data_row is not None:
                headerless_files.append(path.name)
            if valid_selected_values == 0:
                files_without_selected_values.append(path.name)
            elif match:
                valid_values_by_day[filename_day] += valid_selected_values
        no_file_days = sorted(expected_days - file_dates)
        no_valid_value_days = sorted(
            day for day in file_dates if valid_values_by_day[day] == 0
        )
        missing_day_reasons = {
            "no_raw_file": [day.isoformat() for day in no_file_days],
            "raw_file_without_selected_values": [
                day.isoformat() for day in no_valid_value_days
            ],
        }
        sources[source] = {
            "raw_files": len(list(raw_dir.glob("*.csv.gz"))),
            "raw_file_dates": len(file_dates),
            "files_with_timestamp_but_no_selected_values": len(
                files_without_selected_values
            ),
            "headerless_files": len(headerless_files),
            "headerless_file_names": headerless_files,
            "wrong_date_files": wrong_date_files,
            "files_without_selected_values": len(files_without_selected_values),
            "files_without_selected_values_dates": sorted(
                path.name[path.name.rfind("_") + 1 : -7]
                for path in raw_dir.glob("*.csv.gz")
                if path.name in files_without_selected_values
            ),
            "missing_day_reasons": missing_day_reasons,
        }
    return sources


def try_parse_temperature(value):
    try:
        return math.isfinite(float(value))
    except (TypeError, ValueError):
        return False


def main():
    audit = audit_daily_data()
    audit["raw_inventory"] = audit_raw_files()
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"report={REPORT.relative_to(ROOT)}")
    for source, item in audit["sources"].items():
        print(
            f"{source}: rows={item['rows']} "
            f"missing_depth_days={item['missing_depth_day_cells']} "
            f"missing_calendar_days={item['days_without_any_data']}"
        )


if __name__ == "__main__":
    main()

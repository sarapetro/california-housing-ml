"""Validate the cached California Housing CSV before reproducing the notebook."""

import csv
import math
from pathlib import Path

COLUMNS = (
    "MedInc", "HouseAge", "AveRooms", "AveBedrms", "Population", "AveOccup",
    "Latitude", "Longitude", "MedHouseVal",
)
TARGET_CAP = 5.00001  # Target is recorded in units of $100,000.
DEFAULT_DATA = Path(__file__).resolve().parents[1] / "data/raw/california_housing.csv"


def validate(path, *, expected_rows=20_640, expected_capped=965):
    """Check the cached dataset's schema, numeric fields, size and target cap."""
    total = capped = 0
    with Path(path).open(encoding="utf-8", newline="") as source:
        reader = csv.reader(source)
        if next(reader, None) != list(COLUMNS):
            raise ValueError("Unexpected California Housing CSV header.")
        for row in reader:
            line = reader.line_num
            if len(row) != len(COLUMNS):
                raise ValueError(f"Line {line}: expected {len(COLUMNS)} fields.")
            try:
                values = [float(value) for value in row]
            except ValueError as exc:
                raise ValueError(f"Line {line}: missing or nonnumeric value.") from exc
            if not all(math.isfinite(value) for value in values):
                raise ValueError(f"Line {line}: nonfinite value.")
            target = values[-1]
            if not 0 < target <= TARGET_CAP:
                raise ValueError(f"Line {line}: target outside the recorded range.")
            total += 1
            capped += target == TARGET_CAP
    if total != expected_rows:
        raise ValueError(f"Expected {expected_rows} rows, found {total}.")
    if capped != expected_capped:
        raise ValueError(f"Expected {expected_capped} capped targets, found {capped}.")
    return total, capped


if __name__ == "__main__":
    try:
        rows, capped = validate(DEFAULT_DATA)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Dataset validation failed: {exc}") from exc
    print(f"Dataset valid: {rows:,} rows, {capped:,} capped targets.")

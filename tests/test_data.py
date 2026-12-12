"""Schema tests for the geo_data_*.csv files committed in this repository."""

import csv
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COLUMNS = ["id", "f0", "f1", "f2", "product"]


@pytest.mark.parametrize("filename", ["geo_data_0.csv", "geo_data_1.csv", "geo_data_2.csv"])
def test_geo_data_schema_and_values(filename):
    path = ROOT / filename
    assert path.is_file()
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        assert reader.fieldnames == EXPECTED_COLUMNS
        rows = list(reader)
    assert len(rows) > 0
    for row in rows:
        assert row["id"]
        for column in ("f0", "f1", "f2", "product"):
            float(row[column])
        assert float(row["product"]) >= 0  # zero-volume wells exist in the data


@pytest.mark.parametrize("filename", ["geo_data_0.csv", "geo_data_1.csv", "geo_data_2.csv"])
def test_geo_data_has_positive_product_values(filename):
    with (ROOT / filename).open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert any(float(row["product"]) > 0 for row in rows)

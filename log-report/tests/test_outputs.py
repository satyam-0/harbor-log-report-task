import json
from pathlib import Path

import pytest


REPORT = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    assert REPORT.is_file(), "missing /app/report.json"
    try:
        return json.loads(REPORT.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        pytest.fail(f"/app/report.json is not valid JSON: {exc}")


def test_report_is_the_required_json_object(report):
    """Verifies success criterion 1: required report path, JSON object, and exact keys."""
    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests(report):
    """Verifies success criterion 2: count every non-empty access-log line."""
    assert report["total_requests"] == 6


def test_unique_ips(report):
    """Verifies success criterion 3: count distinct first-field client IPs."""
    assert report["unique_ips"] == 3


def test_top_path(report):
    """Verifies success criterion 4: report the most frequent request path."""
    assert report["top_path"] == "/index.html"

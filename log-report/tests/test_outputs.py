import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def _load_report() -> dict:
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"
    return data


def test_total_requests():
    """Success criterion 1: total_requests equals the number of non-empty log lines."""
    assert _load_report()["total_requests"] == EXPECTED["total_requests"]


def test_unique_ips():
    """Success criterion 2: unique_ips equals the number of distinct client IPs."""
    assert _load_report()["unique_ips"] == EXPECTED["unique_ips"]


def test_top_path():
    """Success criterion 3: top_path is the most frequent request path."""
    assert _load_report()["top_path"] == EXPECTED["top_path"]

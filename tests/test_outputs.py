import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    return json.loads(REPORT_PATH.read_text())


def test_report_exists():
    """The agent produced a report file at /app/report.json."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_report_has_required_keys():
    """report.json contains exactly the required keys."""
    data = _load_report()
    assert {"total_requests", "unique_ips", "top_path"} <= data.keys(), (
        "report.json is missing one or more required keys: "
        "total_requests, unique_ips, top_path"
    )


def test_total_requests_correct():
    """total_requests matches the number of log lines (6)."""
    data = _load_report()
    assert data["total_requests"] == 6, (
        f"expected total_requests=6, got {data.get('total_requests')}"
    )


def test_unique_ips_correct():
    """unique_ips matches the count of distinct client IPs (3)."""
    data = _load_report()
    assert data["unique_ips"] == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')}"
    )


def test_top_path_correct():
    """top_path matches the most frequently requested path (/index.html)."""
    data = _load_report()
    assert data["top_path"] == "/index.html", (
        f"expected top_path=/index.html, got {data.get('top_path')}"
    )
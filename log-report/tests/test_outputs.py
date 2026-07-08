import json
from pathlib import Path

def test_report_exists():
    """Verifies criterion 1: /app/report.json exists and contains valid JSON."""
    assert Path("/app/report.json").exists(), "no report.json found"
    json.loads(Path("/app/report.json").read_text())  # must parse as valid JSON

def test_total_requests():
    """Verifies criterion 2: total_requests matches the number of log lines."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6, f"expected 6 total_requests, got {data.get('total_requests')}"

def test_unique_ips():
    """Verifies criterion 3: unique_ips matches the count of distinct client IPs."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3, f"expected 3 unique_ips, got {data.get('unique_ips')}"

def test_top_path():
    """Verifies criterion 4: top_path matches the most frequently requested path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html", f"expected top_path '/index.html', got {data.get('top_path')}"

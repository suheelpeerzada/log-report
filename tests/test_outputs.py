import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_DIR = Path("/logs/verifier")

def test_report_validation():
    """Evaluate structure and outcome metrics against deterministic ground truth data."""
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    
    with open(REPORT_PATH, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            assert False, "report.json is not valid JSON"
            
    assert data.get("total_requests") == 6, f"Expected 6, got {data.get('total_requests')}"
    assert data.get("unique_ips") == 3, f"Expected 3, got {data.get('unique_ips')}"
    assert data.get("top_path") == "/index.html", f"Expected '/index.html', got '{data.get('top_path')}'"
    
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(LOG_DIR / "reward.txt", "w") as rf:
        rf.write("1.0\n")
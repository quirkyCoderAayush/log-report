from pathlib import Path
import json
import re
from collections import Counter


def parse_log(path):
    total = 0
    ips = set()
    paths = Counter()
    rx = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            parts = line.split()
            ips.add(parts[0])
            m = rx.search(line)
            if m:
                paths[m.group(1)] += 1
    top_path = paths.most_common(1)[0][0] if paths else ""
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def test_report_contents_and_accuracy():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"

    data = json.loads(report_path.read_text())
    assert isinstance(data.get("total_requests"), int), "total_requests missing or not int"
    assert isinstance(data.get("unique_ips"), int), "unique_ips missing or not int"
    assert isinstance(data.get("top_path"), str), "top_path missing or not str"

    # Re-parse the access log and compare values
    expected = parse_log("/app/access.log")
    assert data["total_requests"] == expected["total_requests"], "total_requests mismatch"
    assert data["unique_ips"] == expected["unique_ips"], "unique_ips mismatch"
    assert data["top_path"] == expected["top_path"], "top_path mismatch"

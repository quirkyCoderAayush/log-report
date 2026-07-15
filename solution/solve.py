import json
import re
from collections import Counter
from pathlib import Path


def parse_log(path: Path) -> dict[str, object]:
    total_requests = 0
    ips = set()
    paths = Counter()
    pattern = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')

    with path.open(encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue

            total_requests += 1
            parts = line.split()
            if parts:
                ips.add(parts[0])

            match = pattern.search(line)
            if match:
                paths[match.group(1)] += 1

    top_path = paths.most_common(1)[0][0] if paths else ""
    return {
        "total_requests": total_requests,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def main() -> None:
    input_path = Path("/app/access.log")
    if not input_path.exists():
        input_path = Path(__file__).resolve().parent.parent / "access.log"

    output_path = Path("/app/report.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = parse_log(input_path)
    with output_path.open("w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2)
        handle.write("\n")

    print(f"wrote {output_path}")


if __name__ == "__main__":
    main()

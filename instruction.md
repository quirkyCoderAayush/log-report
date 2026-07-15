You are given an Apache-style access log at /app/access.log. Analyze the traffic and write a JSON report to /app/report.json.

Success criteria:
1. Create /app/report.json.
2. Ensure the file is valid JSON.
3. The JSON contains an integer field named total_requests equal to the number of non-empty log lines.
4. The JSON contains an integer field named unique_ips equal to the number of unique client IP addresses seen in the log.
5. The JSON contains a string field named top_path equal to the most-requested URL path.

The verifier will re-parse /app/access.log and validate these values directly.

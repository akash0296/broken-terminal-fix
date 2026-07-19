There is an Apache-style access log at `/app/access.log`. Analyze the traffic and write a JSON summary to `/app/report.json` (a single JSON object).

1. `total_requests` must be an integer equal to the number of non-empty lines in the log.
2. `unique_ips` must be an integer equal to the number of distinct client IP addresses (the first whitespace-separated field on each line).
3. `top_path` must be a string naming the request path that appears most often in the quoted request line (e.g. from `GET /index.html HTTP/1.1` the path is `/index.html`).

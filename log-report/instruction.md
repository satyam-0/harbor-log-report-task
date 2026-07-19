# Access-log report

Read the Apache-style access log at `/app/access.log` and create
`/app/report.json`.

Your report must meet all of these success criteria:

1. `/app/report.json` exists and is a valid JSON object with exactly these
   keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is the number of non-empty lines in `/app/access.log`.
3. `unique_ips` is the number of distinct client IP addresses, where an IP
   address is the first whitespace-delimited token on each non-empty line.
4. `top_path` is the path occurring most often in the HTTP request field. Use
   the path exactly as written in the log. If paths are tied, use the one whose
   first request appears earliest in the log.

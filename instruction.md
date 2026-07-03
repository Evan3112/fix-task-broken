An Apache-style access log is at /app/access.log.

Parse it and write a summary report to /app/report.json as a JSON object with
exactly these three keys:

1. total_requests — integer, the total number of log lines.
2. unique_ips — integer, the number of distinct client IP addresses.
3. top_path — string, the request path (e.g. "/index.html") that appears
   most often across all requests.

You have 120 seconds.
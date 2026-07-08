There is an Apache-style access log at /app/access.log. Parse it and write a summary
report to /app/report.json as a single JSON object.

Your report must satisfy the following:

1. The file /app/report.json exists and contains valid JSON.
2. The JSON object has a key "total_requests" whose value is the total number of log
   lines in /app/access.log.
3. The JSON object has a key "unique_ips" whose value is the count of distinct client
   IP addresses that appear in the log.
4. The JSON object has a key "top_path" whose value is the request path (e.g.
   "/index.html") that appears most frequently among the logged requests.

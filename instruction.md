# Task: Parse Access Log

Your objective is to analyze the Apache-style web server access log located at `/app/access.log` and generate a structured JSON summary report saved exactly at `/app/report.json`.

## Requirements

1. **Output File**: The final summary file must be saved precisely at `/app/report.json`.
2. **Total Requests**: Include a top-level key `"total_requests"` (integer) representing the absolute number of requests processed in the log.
3. **Unique Clients**: Include a top-level key `"unique_ips"` (integer) tracking the total number of distinct client IP addresses.
4. **Top Path**: Include a top-level key `"top_path"` (string) containing the literal request URI path that occurred most frequently in the log file (e.g., `"/index.html"`).

## Output Format Example
```json
{
  "total_requests": 4200,
  "unique_ips": 184,
  "top_path": "/api/v1/status"
}
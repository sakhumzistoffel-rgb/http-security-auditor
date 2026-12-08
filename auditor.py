import urllib.request

url = input("Enter website URL: ").strip()
if not url.startswith("http"):
    url = "https://" + url

req = urllib.request.Request(url, headers={"User-Agent": "EMS-Security-Auditor/1.0"})
with urllib.request.urlopen(req) as response:
    headers = dict(response.headers)

security_headers = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]

print(f"\n--- Security Audit for {url} ---")
score = 0
for h in security_headers:
    if h in headers:
        print(f"[PASS] {h}: {headers[h]}")
        score += 1
    else:
        print(f"[FAIL] {h} is MISSING")

print(f"\nFinal Score: {score}/{len(security_headers)} headers active")

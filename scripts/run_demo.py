"""One explicit, authenticated synthetic demo run. No OpenAI key required."""
import json
import os
import sys
import urllib.error
import urllib.request

URL = ("https://api.apify.com/v2/acts/agent-services-factory~ai-brand-intelligence/"
       "run-sync-get-dataset-items?maxTotalChargeUsd=0.02&timeout=300")

def check_rows(rows):
    if not isinstance(rows, list) or len(rows) != 3:
        raise ValueError("Expected three synthetic observations")
    if any(row.get("mode") != "demo" or row.get("status") != "ok" for row in rows):
        raise ValueError("Expected successful demo observations")
    if sum(bool(row.get("brand_mentioned")) for row in rows) != 2:
        raise ValueError("Unexpected demo visibility")
    if any(row.get("estimated_openai_usd") != 0 for row in rows):
        raise ValueError("Unexpected estimated OpenAI cost")

def main():
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN through a secure environment before running.")
    req = urllib.request.Request(URL, data=b'{"mode":"demo"}', method="POST",
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as res:
            rows = json.load(res)
        check_rows(rows)
    except urllib.error.HTTPError as exc:
        sys.exit(f"Apify HTTP {exc.code}; inspect the run before retrying.")
    except (OSError, ValueError) as exc:
        sys.exit(f"Demo failed ({type(exc).__name__}); inspect the run before retrying.")
    print(json.dumps({"mode": "demo", "successful_observations": 3,
                      "brand_visibility_pct": 66.67, "rows": rows}, indent=2))

if __name__ == "__main__":
    main()

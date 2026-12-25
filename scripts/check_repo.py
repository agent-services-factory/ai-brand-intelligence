"""Offline sanity checks for the public integration bundle (no network calls)."""
import json
import re
from pathlib import Path
from run_demo import check_rows

ROOT = Path(__file__).resolve().parents[1]

def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def main():
    server = read_json("server.json")
    assert server["name"] == "io.github.agent-services-factory/ai-brand-intelligence"
    assert 1 <= len(server["description"]) <= 100
    assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", server["version"])
    assert server["remotes"] == [{"type": "streamable-http", "url": "https://mcp.apify.com/?tools=agent-services-factory/ai-brand-intelligence"}]
    assert read_json("examples/input-demo.json") == {"mode": "demo"}
    assert "openaiApiKey" not in read_json("examples/input-live.json")
    check_rows(read_json("examples/demo-results.json"))
    summary = read_json("examples/demo-summary.json")
    assert summary["mode"] == "demo" and summary["brand_visibility_pct"] == 66.67
    workflow = read_json("integrations/n8n/AI-Brand-Visibility-GEO-Audit-n8n-v2.json")
    assert not workflow.get("active") and not workflow.get("pinData")
    assert all(not node.get("credentials") for node in workflow["nodes"])
    assert sum(not node["type"].endswith("stickyNote") for node in workflow["nodes"]) == 8
    for path in ROOT.rglob("*"):
        if path.is_file() and not any(p in (".git", "__pycache__") for p in path.parts):
            if path.suffix not in (".md", ".json", ".yml", ".py", ".txt") and path.name != ".gitignore":
                continue
            text = path.read_text(encoding="utf-8")
            assert not re.search(r"(?:sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}|apify_api_[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{25,})", text), path
    print("Public bundle checks passed; no network calls made.")

if __name__ == "__main__":
    main()

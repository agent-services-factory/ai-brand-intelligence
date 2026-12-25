# REST API integration

The Actor identifier is `agent-services-factory/ai-brand-intelligence` (use a tilde between owner and name in the REST URL).

## Demo

```bash
# APIFY_TOKEN should already be supplied through your secret manager.
# Avoid shell tracing (set -x) and never paste real tokens into a repository.
curl --fail --silent --show-error --max-time 300 \
  -X POST 'https://api.apify.com/v2/acts/agent-services-factory~ai-brand-intelligence/run-sync-get-dataset-items?maxTotalChargeUsd=0.02&timeout=300' \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  --data '{"mode":"demo"}'
```

The synchronous endpoint has its own server-side waiting limit. For longer live runs, use the asynchronous start/poll/fetch pattern: POST `/v2/acts/{actorId}/runs`, poll `/v2/actor-runs/{runId}` until terminal, then GET `/v2/datasets/{defaultDatasetId}/items` and `/v2/key-value-stores/{defaultKeyValueStoreId}/records/SUMMARY` or `/records/REPORT`. Use the same authorized Apify account. If a timeout occurs, inspect Runs before retrying to avoid duplicate charges.

## Live inputs

| Field | Type | Description |
| --- | --- | --- |
| mode | string | `demo` or `live` |
| brand | string | Target brand in live mode |
| brandAliases | array | Specific alternative names |
| brandDomain | string | Optional domain for citations |
| competitors | array | Optional tracked brands (up to 30) |
| category | string | Generic product category |
| market | string | Geographic market prompt context |
| language | string | `en` or `es` |
| queries | array | Neutral queries; omit/empty for default set |
| repeats | integer | 1–3; total observations <= 20 |
| webSearch | boolean | Hosted search in live mode |
| deepAnalysis | boolean | Additional bounded analysis call |
| maxEstimatedOpenAIUsd | number | Soft estimated budget (0.04–2 USD) |
| openaiApiKey | secret string | Required for live; inject securely at runtime |

See [example without the secret](../examples/input-live.json). The Apify `maxTotalChargeUsd` and `timeout` are run options/query parameters, not Actor input fields. Neither the Apify cap nor the Actor's estimated OpenAI budget is a hard cap on the separate OpenAI bill. Account for failed calls and optional analysis. Do not include target brand names in neutral discovery queries unless specifically testing branded intent.

## Output

Each observation includes status, query index, repeat, mode, answer, detected brands, target mention flag and order, citations and estimated cost. Check successful, failed and missing observations before interpreting coverage. Null citation or position values mean unavailable/not applicable, not zero. See the [synthetic example](../examples/demo-results.json).

[Actor API documentation](https://docs.apify.com/api/v2) · [Apify token settings](https://console.apify.com/settings/integrations)

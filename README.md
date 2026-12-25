# AI Brand Intelligence — AI Visibility & GEO Audit

**Agent Services Factory · ASF-001**

Measure how often sampled AI-generated answers mention a brand, discover competing brands, compare share of voice, and investigate missed recommendation opportunities. Built for AI agents, marketing teams, SEO/GEO agencies and automated competitive intelligence workflows.

[Open Actor](https://apify.com/agent-services-factory/ai-brand-intelligence) · [Try synthetic demo](https://apify.com/agent-services-factory/ai-brand-intelligence/examples/ai-brand-visibility-audit-demo) · [MCP configuration](docs/mcp.md) · [n8n integration](integrations/n8n/README.md)

## Connect an AI agent

Use this remote **Streamable HTTP** MCP endpoint hosted by Apify:

```text
https://mcp.apify.com/?tools=agent-services-factory/ai-brand-intelligence
```

In a compatible MCP client, add a remote connector using the URL, then authenticate with your own Apify account (OAuth where supported). For clients without OAuth support, use your own Apify token as a protected Authorization header. Do not send tokens in the URL or commit them to GitHub. See [connection examples](docs/mcp.md).

Expected tool name: `agent-services-factory--ai-brand-intelligence`. Inspect the actual tool list and schema after connecting. This endpoint scopes the available Actor tools to this service; it is not a new self-hosted MCP server.

### Try without an OpenAI API key

Run the Actor with `{"mode":"demo"}`. The result is a fixed synthetic example with three observations and fictional brands, not a real audit. No billable AI-query events are generated; platform usage is included in current Actor pricing. You still need an authorized Apify connection.

Suggested agent instruction:

> Use AI Brand Intelligence in demo mode only. Run one audit, show the three sample observations and summarize the visibility and competitor metrics. Do not switch to live mode or request any OpenAI credentials.

## What the service returns

| Output | Meaning |
| --- | --- |
| Visibility | Share of successful sampled answers mentioning the target |
| First mention | Share of successful sampled answers where the target is first among detected/tracked brands |
| Mention position | Order among detected/tracked brand mentions, not a search ranking |
| Competitor share of voice | Relative mention share among tracked/detected brands |
| Citations | Sources referenced by the model, when available |
| GEO opportunities | Evidence-linked suggestions for further investigation |
| Executive report | Aggregate summary and Markdown report |

The default dataset contains one row per delivered observation. For direct API integrations, retrieve aggregate `SUMMARY` and `REPORT` from the run's default key-value store. MCP clients may return a subset or storage references; inspect the actual response and use the authenticated API if necessary. The n8n template derives its own report from dataset rows.

[Sample rows](examples/demo-results.json) · [Sample summary](examples/demo-summary.json) · [Sample report](examples/demo-report.md)

## Live audits

Provide your brand, product category, market and optionally domain, competitors and neutral queries. English and Spanish are supported. The current Actor supports up to 20 observations per run, including repeats (1–3). Omit queries for ten default neutral questions; for a small pilot, supply three explicit queries. Web search is optional. Deep analysis can add a separate OpenAI call. The `maxEstimatedOpenAIUsd` field is a soft estimate, not a guaranteed spending cap.

Live mode requires the customer's own authorized OpenAI API key (`openaiApiKey`, a secret input). Use a trusted integration with secure credential injection, or the Actor's secret field in Apify Console. **Never paste the key into an agent conversation or commit it to a repository.** If the MCP client cannot securely supply that field without exposing it to the model or logs, use the direct API from a trusted backend or use demo mode instead. Agent-side secure secret injection varies by client.

See [live configuration example without credentials](examples/input-live.json) and [input and output guide](docs/api.md).

## Pricing

Current listed prices as of 25 December 2026, in USD per successful billable AI observation:

| Apify plan | Per 1,000 observations | Per observation |
| --- | ---: | ---: |
| Free | $20 | $0.020 |
| Starter | $18 | $0.018 |
| Scale | $16 | $0.016 |
| Business | $14 | $0.014 |

Platform usage is included in the Actor pricing. OpenAI usage is billed separately to your OpenAI account; the demo uses no OpenAI API credits. Verify current prices on the [Actor page](https://apify.com/agent-services-factory/ai-brand-intelligence/pricing) before authorizing a live run. A three-observation live audit has a base event charge of $0.06 before eligible discounts and separate OpenAI costs. There are no additional start or dataset-result events in the current pricing configuration.

## Automation

- **n8n:** [Import the tested demo workflow](integrations/n8n/AI-Brand-Visibility-GEO-Audit-n8n-v2.json). It validates input and coverage, summarizes competitor metrics, prioritizes investigations and generates a Markdown report. Live integration V1 was tested; the expanded V2 was tested in demo mode.
- **Direct API:** [API guide](docs/api.md) and a [Python demo](scripts/run_demo.py) using only the standard library.
- **MCP:** [client configuration and smoke test](docs/mcp.md).

For recurring audits, use consistent neutral queries and model/search settings, compare only compatible runs, check completeness, store results securely, and obtain authorization for recurring costs. No scheduler is enabled by these examples.

## Limitations

This measures sampled OpenAI API-generated answers, optionally with hosted web search. It does not measure all consumer ChatGPT results, other LLM providers, actual market share or a full technical website audit. Answers, citations and discovered competitors can vary. GEO suggestions are hypotheses, not guaranteed ranking improvements. Demo data is entirely synthetic. Estimated OpenAI costs are not a substitute for provider billing.

## Support and releases

Report integration problems through [GitHub Issues](https://github.com/agent-services-factory/ai-brand-intelligence/issues) or the Actor's support channel. Include non-sensitive error messages, mode and build; redact credentials and private queries. See [CHANGELOG](CHANGELOG.md) and [security guidance](SECURITY.md).

This repository provides integration examples and metadata; the hosted Actor implementation is not included. MCP registration is separate from authentication and authorization to run the service. Listing in a registry does not guarantee recommendation or automatic installation by any AI platform.

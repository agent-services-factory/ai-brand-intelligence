# MCP connection guide

Remote endpoint: `https://mcp.apify.com/?tools=agent-services-factory/ai-brand-intelligence`

Registry identity: `io.github.agent-services-factory/ai-brand-intelligence`

The remote service runs on Apify. Use your own Apify account. Registry publication does not grant run permissions or supply credentials.

## OAuth-capable remote clients

For Claude or another compatible client that supports remote custom MCP connectors, use the endpoint above and follow the Apify sign-in flow. The menus and eligibility vary by client. Discover the tool via `tools/list` (or the client's tool list) and inspect its input schema. Expect `agent-services-factory--ai-brand-intelligence`.

Generic configuration example (adapt to your client's syntax):

```json
{
  "mcpServers": {
    "ai-brand-intelligence": {
      "url": "https://mcp.apify.com/?tools=agent-services-factory/ai-brand-intelligence"
    }
  }
}
```

For a client that uses token-based authentication rather than OAuth, set `Authorization: Bearer YOUR_APIFY_TOKEN` using the client's secure credential settings. `YOUR_APIFY_TOKEN` is a placeholder, not a token. Never add a real value to this repository. A client with no secure mechanism should not be used for sensitive or paid workloads.

## Safe first test

1. Connect the endpoint and complete authentication.
2. List the tools and check their input schema.
3. Authorize one demo invocation with `{"mode":"demo"}` only.
4. Check for three synthetic observations (or references to the run/dataset). The expected target is StoryNova Demo; visibility is 66.67%, first mention 33.33%, average mention position 1.5 when mentioned.
5. Do not use a real brand or OpenAI key in the demo.

The dedicated MCP tool's argument envelope and result shape may differ from raw REST calls. Use the actual tool schema rather than assuming a wrapper. If output is truncated or contains storage IDs, use the authenticated Apify API to retrieve the dataset and key-value records. Do not issue a second paid run merely to retrieve data.

## Live use and secrets

The Actor requires `openaiApiKey` in live input. Supply it only through a trusted integration that keeps the key outside the model conversation and avoids logging it. OAuth to Apify does not provide an OpenAI key. Do not ask an agent to invent or obtain credentials. Set limits and get explicit permission before live or repeated execution. If the MCP client cannot inject secrets securely, use the REST API through your own backend, n8n credentials, or the Apify Console.

## Maintainer: registry publishing

The workflow at `.github/workflows/publish-mcp.yml` is manual. On `main`, run it with the publish checkbox unchecked for validation only, or checked to validate, authenticate via GitHub OIDC and publish. No Apify, OpenAI or GitHub PAT secrets are required. The workflow pins the publisher version and verifies its release signature. Restrict changes to trusted maintainers. The version in `server.json` is registry metadata, not an Apify build selector. Each new publication must use a unique version; do not rerun an already successful publication unchanged.

[Official registry publishing guide](https://modelcontextprotocol.io/registry/github-actions) · [Apify MCP documentation](https://docs.apify.com/mcp) · [Registry lookup](https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.agent-services-factory%2Fai-brand-intelligence)

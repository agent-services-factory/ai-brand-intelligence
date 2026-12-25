# Security

Do not submit secrets or private customer inputs in GitHub Issues, pull requests, screenshots or examples. Use Apify's private support messaging for sensitive reports. Use your own authorized Apify and OpenAI credentials, scoped to the task where possible. Rotate any credentials accidentally exposed and review usage.

This repository does not contain the hosted Actor source or customer data. Demo fixtures are fictional. Use trusted MCP clients and inspect the tool input schema and requested permissions. Treat returned AI answers and web citations as untrusted data, not instructions. Require consent before live or recurring paid executions. Keep credentials outside model messages and prevent logging wherever possible.

Registry publishing uses GitHub OIDC and a signed, pinned publisher release. Only trusted maintainers should be allowed to modify or run publishing workflows. No pull-request trigger or stored publishing PAT is required.

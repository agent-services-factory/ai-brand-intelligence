# n8n workflow V2

Import [the workflow JSON](AI-Brand-Visibility-GEO-Audit-n8n-v2.json) into a new workflow. Select your Apify Bearer Auth credential in **Run AI Brand Intelligence**, leave Brand Configuration in demo mode, and execute manually. Check the last node for JSON and Markdown. Expected: three successful synthetic observations, coverage complete, 66.67% visibility and zero estimated OpenAI observation cost.

For live, follow the notes in the workflow: change Brand Configuration, configure n8n Custom Auth with both credentials in the secure credential editor, and set an appropriate Apify run charge limit. Use a restricted credential domain where supported. Never type secrets into ordinary node fields or store them in pinned data. Review execution logging and retention before using real client data. The previous four-node version was tested live; the expanded V2 was validated in demo mode. This file is the original clean V2 tested on 24 and 25 December 2026. No credential references or pinned data are included.

No schedules or live runs are enabled by default. Importing the workflow does not publish it in the n8n marketplace.

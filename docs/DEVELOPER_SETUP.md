# OpenAI Developer Setup — GitHub + Codex

This repository is intentionally an **existing public legacy quickstart**, not a secret store or production deployment.

## Working model
- GitHub: version-controlled source of truth, feature branches, and pull requests.
- Codex: implementation and testing on an authorized development environment.
- ChatGPT GitHub connector: read files, create review branches, push changes, and open PRs.
- No Codespaces required. No automatic cloud provisioning.

## Credentials
Create project-specific OpenAI API keys in the OpenAI Platform. Store each key in the deployment's encrypted secret store (or locally as environment variable). Never commit .env or paste keys into chat, GitHub issues, or CI logs. Completion of the setup wizard does not inject a key into the connector or Codex automatically.

## Codex setup
1. Open this GitHub repository from Codex; select a review branch.
2. Read AGENTS.md and this document first.
3. Set OPENAI_API_KEY only in the approved secret/environment management UI when an API test is authorized.
4. Configure the read-only official documentation MCP endpoint: https://developers.openai.com/mcp. Do not add keys to MCP config.
5. For offline checks, use `python3 scripts/check_setup.py` (standard library only).
6. Run any package installations only in your chosen Codex environment; they have not been run by this PR.
7. Run an OpenAI API request only after explicit authorization for spend and model choice.

## Existing legacy app
The original app.py uses `openai.Completion.create`, `text-davinci-003`, and openai==0.19.0. These are historical/deprecated interfaces; this PR does not silently rewrite the app. Make migration a separately tested change with an updated dependency lock and user-approved endpoint behavior.

## Suggested future work
- Dedicated private infrastructure repository.
- Modernize Flask example via a separate PR.
- Add offline CI once workflow minutes/costs are verified.
- Audit dependencies and configure supply-chain scanning.
- Integrate Vercel, Supabase, Cloudflare one project at a time, after scoped authorization.

References: https://developers.openai.com/api/docs/quickstart

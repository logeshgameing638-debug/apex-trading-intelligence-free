# APEX Trading Intelligence

A portable, model-provider-agnostic trading analysis skill. It is designed to be used by compatible AI coding/agent tools and stored in GitHub.

## What's included

- `SKILL.md` — the skill instructions and specialist workflow.
- `BUILD_PROMPT.md` — a master prompt for an AI coding agent to extend the skill into a tested trading-research application.
- `references/strategy-catalog.md` — strategy families and selection rules.
- `references/risk-framework.md` — sizing, stop, target and portfolio risk rules.
- `references/output-contract.md` — consistent analysis and trade-plan output format.
- `references/live-future-vision.md` — live feed integrity, future-scenario charting, forecast validation and integration requirements.
- `scripts/validate_skill.py` — a lightweight metadata and folder-name validator.
- `.github/workflows/validate-skill.yml` — GitHub Actions validation on pushes and pull requests.

## Important compatibility note

The `SKILL.md` folder format is portable, but each AI application must support Agent Skills or provide an equivalent way to load the file. GitHub access, AI provider access, market-data access and broker integrations are separate capabilities and must be configured and authorized. The Future Vision Engine can only show LIVE status when an authorized provider supplies genuinely real-time data for the selected instrument. Some exchange feeds require paid entitlements; unsupported instruments must show DELAYED, OFFLINE or SIMULATED rather than fake live values. Forecasts are scenarios, not guaranteed future prices. This package does not include paid services, API credentials, live market data or broker connectivity.

## Install locally

1. Extract this folder.
2. Add the `apex-trading-intelligence` directory to the skill directory supported by your AI tool.
3. Ask the AI tool to load `SKILL.md` and follow it for market scanning or trade analysis.
4. Configure markets, timeframes, authorized data sources, feed-freshness thresholds and risk limits before using it.
5. Review `references/live-future-vision.md` before building live chart forecasting.
6. Keep execution in paper mode until the data, forecasts, calculations and safeguards have been independently tested.

## GitHub setup

1. Create a new repository named `apex-trading-intelligence`.
2. Upload the contents of this folder, keeping the directory structure.
3. Review the workflow result under the repository's Actions tab.
4. Keep API credentials out of source files. Use repository or environment secrets only when an integration truly requires them.
5. Use branches and pull requests for changes; review code and tests before merging.

## Validate locally

```bash
python scripts/validate_skill.py
```

This validator checks the required frontmatter fields, allowed skill-name characters and directory-name match. It is not a full Agent Skills specification validator.

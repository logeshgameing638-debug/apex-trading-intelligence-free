# APEX Trading Intelligence

A portable, model-provider-agnostic trading analysis skill. It is designed to be used by compatible AI coding/agent tools and stored in GitHub.

## What's included

- Existing APEX Trading Intelligence skill and build prompt.
- `skills/apex-future-vision-engine/` — the modular Future Vision Engine skill.
- Future Vision references for multi-timeframe analysis, SMC/ICT, Fibonacci, liquidity, chart patterns, risk, scenarios and data integrity.
- Example bullish, bearish and no-trade reports.
- JSON schemas for scenarios, signals and agent outputs.
- Acceptance checks for scenario quality and non-repainting behavior.

## Future Vision Engine

The new skill lives at `skills/apex-future-vision-engine/SKILL.md`. It evaluates conditional bullish, bearish and neutral paths, with 4H primary context and 1H setup confirmation. It is analysis and alerts only; it does not execute broker orders.

See the skill's `README.md`, `docs/installation.md` and `docs/limitations.md` before integrating it. Load the skill directory in an Agent Skills-compatible host; host support and market-data connections are separate requirements.

## Data and safety

Only provider-verified real-time feeds may be labelled LIVE. Screenshots or historical files do not establish live data. Confluence scores are evidence scores, not win probabilities. Do not fabricate prices, contract specifications or signals. Keep API credentials out of source control and use paper analysis until data and calculations are independently tested.

## Existing project

See `BUILD_PROMPT.md` for the broader APEX Trading Intelligence development brief and existing project conventions.
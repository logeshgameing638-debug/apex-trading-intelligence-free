# APEX Future Vision Engine

Portable Agent Skill component for the APEX Trading Intelligence repository.

## Scope
- Multi-timeframe market context (4H primary, 1H confirmation).
- Conditional bullish, bearish and neutral scenarios.
- SMC/ICT, liquidity, FVG/IFVG, structure, Fibonacci and chart-pattern analysis.
- Transparent confluence scoring and hypothetical risk planning.
- Analysis and alerts only; no trade execution.

## Install
Load `skills/apex-future-vision-engine/SKILL.md` in an Agent Skills-compatible host. Hosts differ: check their own skill discovery and metadata conventions. The skill itself does not connect market feeds or AI providers.

## Data
Use an authorized source for OHLCV and metadata. Record provider, exchange, symbol, timeframe, retrieval time and freshness. A screenshot supports visual analysis only; it does not establish live feed access.

## Limitations
This skill is an analytical framework, not a predictive guarantee. Its score is evidence quality, not a probability of profit. Test calculations and data adapters before relying on outputs.

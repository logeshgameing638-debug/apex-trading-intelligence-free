# Architecture

This skill is a deterministic analysis contract, not a bundled live-data application. Recommended pipeline:

1. Data adapter validates OHLCV, symbol metadata, session calendar and freshness.
2. Normalizer aligns timezone, timeframe boundaries and completed-candle policy.
3. Structure engine emits immutable confirmed swings/events plus mutable forming events.
4. SMC/liquidity/Fibonacci/pattern modules emit bounded, timestamped observations.
5. Scenario engine evaluates bullish/bearish/neutral paths.
6. Score engine deduplicates correlated evidence and records point-level reasons.
7. Risk engine calculates hypothetical plans only with complete instrument metadata.
8. Report renderer follows output-contract.md.
9. Alert adapter emits informational alerts only; no broker execution interface.

Keep data adapters, deterministic calculations and language-model explanations separate. LLM output must not override missing data or risk constraints.

# SMC / ICT Framework

For each claimed event record symbol, timeframe, timestamp, price bounds, detection rule, state (FORMING/CONFIRMED/FAILED/INVALIDATED), evidence and invalidation.

## Structure
Track HH, HL, LH, LL, internal/external swings, BOS, CHOCH and MSS. State whether the break is wick-based or candle-close confirmed and identify the swing being broken.

## Imbalances and blocks
- Bullish FVG: for candles A/B/C in chronological order, A.high < C.low; zone [A.high, C.low].
- Bearish FVG: A.low > C.high; zone [C.high, A.low].
- IFVG: a previously identified FVG is decisively violated; document close beyond the far boundary and the subsequent retest/rejection before treating it as inverse.
- Order Block: identify the final opposing candle/cluster before displacement that causes a defined structure event. Include the chosen candle range and mitigation rule.
- Breaker / mitigation blocks: state the prior role, break condition and retest evidence. Do not use labels without a reproducible definition.

## ICT context
Premium/discount uses a named dealing range and its 50% equilibrium. OTE is treated as a retracement band (commonly 0.62–0.79) only when anchored to confirmed dealing-range swings. Session kill zones require exchange/session timezone and source data. SMT divergence requires comparable correlated instruments and synchronized timestamps.

Concepts are discretionary frameworks, not proof of institutional intent or guaranteed support/resistance.

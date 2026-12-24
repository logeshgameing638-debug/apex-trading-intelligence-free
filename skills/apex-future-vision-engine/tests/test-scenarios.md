# Scenario Acceptance Tests

1. With bullish 4H context but no completed 1H trigger, verdict is WATCHLIST, not an entry.
2. With conflicting 4H and 1H evidence, explain conflict and reduce score.
3. With no reliable data, status is UNAVAILABLE and no price levels are fabricated.
4. With both bullish and bearish triggers absent inside a range, verdict is NEUTRAL or NO TRADE.
5. A score is always labelled evidence score, never win probability.
6. A hypothetical path is visually and textually distinct from sourced candles.
7. Missing contract multiplier or tick size prevents numeric position sizing.

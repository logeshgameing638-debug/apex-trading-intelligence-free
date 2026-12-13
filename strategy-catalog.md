# Strategy Catalog

Use only strategies compatible with the market, timeframe, regime and available data. Treat each as a testable hypothesis, not a guaranteed edge.

| Strategy family | Best-fit context | Required evidence | Common failure mode |
|---|---|---|---|
| Trend following | Persistent directional market | Higher-high/higher-low or lower-high/lower-low structure; trend strength; pullback/continuation trigger | Choppy range and late entry |
| MA alignment / pullback | Established trend | Slope/alignment plus structural retest and close confirmation | Sideways whipsaw |
| Momentum | Expansion with participation | Relative strength, range expansion, volume and clean invalidation | Exhaustion or news spike reversal |
| Breakout and retest | Compression near a defined boundary | Close outside level, participation and successful retest/hold | False breakout / liquidity grab |
| Opening-range breakout | Liquid instruments with stable session data | Correct session range, volume and rule-based trigger | Opening volatility and slippage |
| Range / mean reversion | Balanced market | Defined range extremes, rejection and mean/VWAP context | Attempting reversal during regime transition |
| VWAP reversion/continuation | Intraday liquid markets | Session VWAP, deviation, trend state and volume | VWAP behaves differently across sessions |
| Support/resistance / supply-demand | Clear repeated reaction zones | Multiple reactions, structure and trigger | Drawing zones after the fact |
| SMC/ICT | Markets with usable swing/liquidity data | Sweep/reclaim, displacement, BOS/MSS, OB/FVG context and defined invalidation | Subjective zone selection and hindsight bias |
| Fibonacci / OTE | Structured swing and retracement | Confirmed swing anchors plus independent price/structure trigger | Arbitrary anchor selection |
| RSI/MACD divergence | Momentum weakening near meaningful levels | Confirmed pivots, trend/level context and price trigger | Persistent divergence in strong trends |
| Volatility breakout | Compression followed by expansion | ATR/range contraction, breakout and participation | Volatility expansion in both directions |
| Volume profile / market profile | Markets with reliable volume-by-price | POC/value area/low-volume nodes and auction response | Incomplete or venue-specific volume |
| Wyckoff | Longer accumulation/distribution hypotheses | Range context, effort/result, volume and subsequent confirmation | Retrospective labelling |
| Elliott Wave | Scenario mapping only | Clear invalidation and alternate counts | Subjective counts and false precision |
| Institutional flow | Markets with authentic published flow data | Timestamped bulk/block, delivery, COT, FII/DII or verified on-chain data | Misreading transfers, reporting lag or identity labels |

## Strategy selection procedure
1. Classify regime: trend, range, transition, compression, expansion or disorderly.
2. Select at most two primary candidate strategies and one independent confirmation framework.
3. Specify measurable inputs, trigger, invalidation, stop method, target method and cancellation rules.
4. Reject strategies whose required data is unavailable or unreliable.
5. Test across market regimes and out-of-sample periods before relying on them.
6. Record the strategy version and exact parameters in every trade log.

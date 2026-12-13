# Live Future Vision Engine — Technical Specification

## 1. Purpose and non-goals

Build a live-data-driven chart forecasting module for supported equities, indices, FX, metals, commodities and digital assets. It produces conditional future-price scenarios to support research and trade planning. It does **not** know the future, guarantee direction, guarantee an entry, or guarantee 100% accuracy. “Live” refers to the freshness of the source data, not certainty of the forecast.

Non-goals for the initial release:
- No unverified or fabricated live market feed.
- No generated future OHLC candles presented as real candles.
- No automatic live orders.
- No claims of universal exchange coverage or fixed forecast accuracy.

## 2. Required architecture

Use separable interfaces so providers and forecasting models can be replaced without rewriting the chart:

1. `MarketDataAdapter`: subscribe to quotes/trades/order-book updates and fetch documented historical OHLCV.
2. `CandleAggregator`: build timeframe candles from timestamped events; support exchange session calendars, missing-bar detection and corrections.
3. `DataQualityMonitor`: validate freshness, sequence, duplicates, timestamp drift, gaps, market status and provider health.
4. `FeaturePipeline`: calculate causally available features only, with versioned definitions.
5. `RegimeDetector`: classify trend, range, volatility expansion/contraction and disorderly conditions.
6. `ForecastEnsemble`: run baseline and optional regime-aware models; produce scenario distributions/ranges.
7. `ScenarioValidator`: ensure forecast horizons, timestamps, ranges and invalidation conditions are coherent.
8. `ForecastJournal`: append-only forecast records and later outcome evaluation.
9. `ChartOverlayAdapter`: render forecast data in a distinct chart layer.
10. `TradePlanHandoff`: pass scenario context to Entry Planner and Risk Manager; never execute orders.

## 3. Market data contract

Each update should carry at least:

```json
{
  "provider": "configured-provider-id",
  "venue": "exchange-or-broker-venue",
  "symbol": "instrument-symbol",
  "asset_class": "equity|index|fx|metal|commodity|crypto",
  "timeframe": "5m",
  "event_time": "ISO-8601 exchange timestamp",
  "received_at": "ISO-8601 local receive timestamp",
  "timezone": "IANA timezone",
  "data_status": "LIVE|DELAYED|STALE|OFFLINE|SIMULATED",
  "sequence": "optional provider sequence id",
  "open": 0,
  "high": 0,
  "low": 0,
  "close": 0,
  "volume": 0
}
```

The numeric values above are schema placeholders, not sample prices. Validate `high >= max(open, close)`, `low <= min(open, close)`, `high >= low`, valid volume semantics and monotonic timestamps. Some FX feeds report tick volume rather than centralized traded volume; label it correctly. Do not compare volume units across venues without normalization.

### Feed states

- `LIVE`: source confirms streaming/real-time status and data is within the configured freshness threshold.
- `DELAYED`: provider explicitly identifies a delay or the feed's known delay exceeds the user threshold.
- `STALE`: no valid update within the threshold or candles fail reconciliation.
- `OFFLINE`: no active connection/provider data.
- `SIMULATED`: mock, replay, test or generated input.

Never infer LIVE merely because a WebSocket is connected. Validate updates and provider entitlement. Display provider and last-update time in the chart UI.

## 4. Scenario schema

Every forecast should be immutable and include:

```json
{
  "forecast_id": "unique-id",
  "instrument": "symbol-and-venue",
  "timeframe": "5m",
  "created_at": "ISO-8601 timestamp",
  "data_as_of": "ISO-8601 timestamp",
  "data_status": "LIVE|DELAYED|STALE|OFFLINE|SIMULATED",
  "model_version": "model-id-and-version",
  "feature_version": "feature-set-version",
  "horizon_candles": 20,
  "scenarios": {
    "bullish": {"conditions": [], "projected_range": null, "invalidation": null},
    "bearish": {"conditions": [], "projected_range": null, "invalidation": null},
    "sideways": {"conditions": [], "projected_range": null, "invalidation": null}
  },
  "uncertainty": {"method": "documented-method", "range_or_interval": null},
  "limitations": []
}
```

Treat this as a conceptual contract; implement strict typed models and validation in the chosen language. Avoid nulls in a production payload where a field is required; use explicit `UNAVAILABLE` states instead.

## 5. Forecast horizons

Support configurable horizons of 5, 10, 20, 50 and 100 future candles when the model has been validated for that horizon. Do not assume performance at 5 bars generalizes to 100 bars. Publish separate metrics for every horizon/timeframe/asset class.

The chart must:
- Show actual historical/live candles up to a clearly marked `NOW` boundary.
- Draw forecasts only to the right of `NOW` using dashed paths, forecast bands or range zones.
- Keep forecast overlays separate from observed OHLCV.
- Label the forecast creation time, horizon, model version and data status.
- Use uncertainty bands or ranges when supported; do not show false precision.
- Mark expired, superseded and evaluated forecasts without deleting their original values.

## 6. Features and strategy context

Use only features valid for the market and actually available at forecast time:
- Price returns, candle ranges, realized volatility and ATR.
- Trend, momentum and mean-reversion features.
- Volume and relative volume with correct feed semantics.
- Market structure, prior highs/lows, session ranges and VWAP where applicable.
- SMC/ICT candidate zones (BOS, MSS/CHoCH, liquidity sweeps, FVG, order blocks, premium/discount) as rules-based features with explicit definitions.
- Order-book imbalance, trade delta, open interest, funding and liquidation metrics only where supported by reliable venue data.
- News and macro event context with source and timestamps.
- On-chain/large-wallet flows only where authentic, asset-relevant and timestamped.

Do not treat correlated indicators as independent confirmation. Include a simple baseline (for example, no-change/random-walk or regime-appropriate statistical baseline) to test whether complex models add value.

## 7. Forecast models and evaluation

Start with transparent baselines before advanced ML. Candidate models may include:
- Last-value/no-change and random-walk baselines.
- Linear/regularized models and volatility models.
- Trend/range regime-conditioned statistical models.
- Tree-based feature models.
- Sequence models only after enough clean data exists and walk-forward evaluation supports their use.

Evaluation requirements:
- Chronological train/validation/test splits and walk-forward testing.
- Strict feature timestamp alignment; no future information in features.
- Purge overlapping labels/windows where needed.
- Track MAE, RMSE, directional accuracy, interval coverage/width, calibration and scenario hit rate as appropriate.
- Record sample size, period, symbol, venue, timeframe, horizon and regime.
- Compare to baseline and retain out-of-sample results separately from training results.
- Refit only on a controlled schedule; version every model and feature pipeline.

A scenario score is not a probability. Only display calibrated probability when reliability diagrams/calibration metrics and out-of-sample evidence support it. Include sample sizes and uncertainty intervals. Never promise a fixed win rate or accuracy.

## 8. Forecast refresh policy

Recompute forecasts after a new completed candle or on an explicitly configured event-driven schedule. Intrabar refreshes may update provisional scenarios but must be labelled provisional and must not rewrite prior closed-candle forecasts. Use rate limits and backpressure. If data is stale or incomplete, freeze the forecast and surface the reason.

## 9. Trade-plan handoff

Return context to the Entry Planner:
- Scenario direction and conditional triggers.
- Forecast horizon and price range/zone.
- Invalidation condition.
- Relevant structure/liquidity levels.
- Conflicting scenarios and uncertainty.
- Feed status and data timestamp.

Entry, stop-loss, take-profit, sizing and execution remain owned by the Entry Planner, Risk Manager and execution layer. A forecast cannot approve a trade, waive a confirmation, or override risk rules. Default to paper execution.

## 10. Acceptance tests

At minimum, test:
- Stale, delayed, offline and simulated feeds never render as LIVE.
- Duplicate/out-of-order events are handled safely.
- Candle aggregation respects exchange calendars and timezones.
- Missing candles and provider reconnects trigger reconciliation.
- Forecast overlays never overlap the observed-data region or masquerade as candles.
- All future timestamps are later than forecast creation time.
- Forecast history is append-only and replays deterministically from saved inputs.
- No-look-ahead tests fail if a future feature timestamp enters a past forecast.
- Every reported accuracy metric contains sample size, period and horizon.
- Invalid or low-quality data returns `FORECAST_UNAVAILABLE` / `INSUFFICIENT_DATA`.
- Risk Manager can reject a trade even when the forecast scenario is strongly directional.

## 11. Provider and licensing constraints

Market-data support is provider- and venue-specific. Before implementation, verify official documentation, entitlements, rate limits, market coverage, timestamp semantics, licensing and permitted display/storage. Some live exchange feeds require paid subscriptions or broker permissions. If no authorized live feed exists, provide an explicitly labelled historical/replay/mock mode, not fake real-time data.

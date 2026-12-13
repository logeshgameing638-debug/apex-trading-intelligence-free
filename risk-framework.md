# Risk Framework

## Position sizing
For a simple linear instrument:

`risk_budget = account_equity × risk_fraction`

`risk_per_unit = abs(entry_price - stop_price) × contract_multiplier + estimated_cost_per_unit`

`quantity = floor_to_lot_size(risk_budget / risk_per_unit)`

For instruments with tick values, inverse contracts, options, FX conversion or nonlinear payoffs, use the venue/product-specific payoff formula. Do not use the simple formula unless its assumptions are valid. Show the calculation, units, currency and rounding.

## Pre-trade checks
- Account equity and available cash/margin are current and verified.
- Entry and stop are valid tick increments; quantity respects lot size and minimum notional.
- Risk after fees and slippage is within the configured budget.
- Net reward/risk uses realistic target fills and estimated costs.
- Aggregate open risk, correlated exposure, sector/asset concentration and event exposure are within limits.
- Liquidity and expected slippage are acceptable for the intended size.
- No stale price, halted instrument, unresolved order or duplicate order exists.

## Stop-loss rules
- Place the stop beyond the level that invalidates the trade thesis, with a volatility buffer appropriate to the instrument.
- Do not choose a stop solely to make position size larger.
- Never widen the stop to avoid realizing a loss.
- If the valid stop makes the size too small or reward/risk inadequate, skip the trade.
- Account for gaps and the fact that stop orders do not guarantee the exact stop price.

## Target rules
- Derive targets from structure, range projection, measured move, volatility or another declared method.
- Report TP1/TP2/runner and partial percentages, if used.
- Calculate net reward/risk after fees and slippage.
- Do not force a distant target simply to display an attractive ratio.
- Define a time stop and thesis invalidation condition.

## Portfolio controls
Support configurable per-trade, daily, weekly and overall drawdown limits; maximum open positions; maximum aggregate risk; correlated-position limits; sector/asset concentration; event-risk limits; and cooldowns after limit breaches. When a limit is reached, block new paper entries until the reset condition is met.

## Default example configuration
These are example software defaults, not universal trading advice. Require user confirmation and allow stricter limits:

```yaml
execution_mode: paper
risk_per_trade_pct: 0.25
max_daily_loss_pct: 1.0
max_aggregate_open_risk_pct: 1.0
minimum_net_reward_risk: 2.0
max_correlated_positions: 3
allow_averaging_down: false
allow_martingale: false
live_trading_enabled: false
```

## Mandatory rejection cases
Reject or pause when equity, contract multiplier, tick value, currency conversion, stop distance, current position state or necessary cost assumptions are missing. Reject when an order would breach a risk limit. Do not make up the missing value.

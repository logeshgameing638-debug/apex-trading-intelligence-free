# Entry and Risk Engine

Only produce a preferred entry when the trigger is confirmed on a completed candle and instrument specifications are known. Otherwise return WATCHLIST; if no defensible scenario exists, return NO TRADE.

Report entry zone/type, trigger, stop/invalidation, targets 1–3, gross and net reward:risk, fees/spread/slippage assumptions, position size and risk amount when contract multiplier, tick size, lot size and account currency conversion are available. Never invent specifications.

For a linear instrument, a basic size estimate is risk_budget / (absolute(entry-stop) × value_per_price_unit_per_unit), adjusted for fees and currency conversion. For equities, include lot/share constraints. If required metadata is missing, provide formula only, not a numeric size. Stops belong beyond structural invalidation with a volatility buffer only if the method is stated. Do not widen stops to preserve a trade. Cancel the setup if trigger expires, price gaps through entry, invalidation occurs first, or reward:risk falls below the user's stated minimum.

This is an analytical plan, not an order instruction. No broker actions.

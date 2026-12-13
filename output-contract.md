# Analysis Output Contract

Use this human-readable report and emit equivalent structured JSON when requested or supported.

## Trade research report

### Decision
`A-SETUP | QUALIFIED | WATCHLIST | REJECT | NO_TRADE | INSUFFICIENT_DATA | RISK_CHECK_FAILED`

### Market data
- Instrument / venue:
- Asset class / session:
- Timezone:
- Data timestamp and delay status:
- Source(s):

### Context
- Regime:
- Higher timeframe:
- Setup timeframe:
- Execution timeframe:
- Key levels:
- Contradictory evidence:

### Strategy and confirmations
- Primary strategy:
- Independent confirmations:
- Confirmation score: `/100` (not a probability)
- Missing or stale inputs:

### Trade plan
- Direction:
- Entry type and trigger:
- Entry zone (if justified):
- Invalidation:
- Stop-loss and rationale:
- TP1 / partial exit:
- TP2 / partial exit:
- Runner / trailing rule:
- Time stop:
- Cancellation conditions:

### Risk calculation
- Account equity and currency:
- Risk percentage and risk budget:
- Stop distance:
- Contract multiplier / tick value:
- Estimated fees, spread and slippage:
- Quantity and lot rounding:
- Estimated net reward/risk:
- Portfolio exposure after entry:
- Risk gate: `PASS | FAIL | UNKNOWN`

### Research and flow
- News items: source, publication time, event time, classification and interpretation.
- Whale/institutional evidence: source, timestamp, measure, baseline and limitations.
- If unavailable, explicitly state `NO_VERIFIED_DATA`.

### Management and audit
- Execution mode:
- Order state:
- Audit/trade ID:
- What changes the decision:
- Key failure modes:

## Compact JSON example

```json
{
  "decision": "WATCHLIST",
  "instrument": "EXAMPLE",
  "venue": "EXCHANGE",
  "timezone": "Asia/Kolkata",
  "data_timestamp": "ISO-8601 timestamp",
  "regime": "range",
  "strategy": "range-rejection",
  "confirmation_score": 72,
  "score_is_probability": false,
  "entry": null,
  "stop_loss": null,
  "take_profits": [],
  "risk_gate": "UNKNOWN",
  "execution_mode": "paper",
  "reasons": ["Awaiting a confirmed close and verified volume data"]
}
```

The example is a schema illustration, not a current trade signal.

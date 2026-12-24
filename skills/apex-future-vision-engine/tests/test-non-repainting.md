# Non-Repainting Acceptance Tests

1. A pivot is not CONFIRMED until the configured right-side confirmation bars close.
2. Adding future candles does not alter the stored values or IDs of previously confirmed events.
3. Developing pivots and zones are labelled FORMING and may update.
4. A signal record stores pivot time, confirmation time, source candle IDs and calculation version.
5. No algorithm reads candles later than the analysis cutoff.
6. Re-running the same data snapshot and version produces identical confirmed events.

# Data Integrity and Non-Repainting

Every data set needs provider, instrument identifier, venue, timeframe, timezone, retrieval timestamp, last completed candle timestamp, status and known delay. Status values: LIVE, DELAYED, HISTORICAL, SIMULATED, UNAVAILABLE. Only provider-confirmed streaming/real-time data may be LIVE.

Use completed candles for confirmed events. No future-candle access, look-ahead bias or retrospective pivot relocation. A swing requiring right-side bars is not confirmed until those bars close; record the confirmation timestamp, not the earlier pivot timestamp alone. Store confirmed events as immutable records with event ID, source candle IDs and calculation version. Developing structures may change and must be visibly labelled FORMING.

For screenshots, status is HISTORICAL/UNVERIFIED unless the screenshot itself includes verifiable source and timestamp; do not infer exact feed freshness. Missing volume, incomplete candle, unknown timezone or cropped price scale must be disclosed.

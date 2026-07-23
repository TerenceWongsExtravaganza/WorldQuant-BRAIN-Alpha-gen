---
dataset_id: "short_interest_pred"
dataset_name: "Short Interest Forecast Signals"
category: "Short Interest"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 10
generated_at: "2026-07-24T01:30:25+08:00"
---

# Short Interest Forecast Signals (`short_interest_pred`) data fields

**Category:** Short Interest

This dataset provides predictive signals for short interest levels in equities, aiming to forecast tomorrow’s short interest using a formulaic approach. The predictions are derived from historical short interest data combined with price and volume information, allowing for timely insights into potential changes in market sentiment and short-selling activity. By anticipating shifts in short interest, users can identify stocks that may be subject to increased short selling pressure or short covering, which are often precursors to significant price movements. This information is valuable for traders and risk managers seeking to enhance their strategies around short squeezes, volatility spikes, and liquidity events, as well as for those interested in monitoring market sentiment and positioning.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 10
- Users: 64
- Alphas generated: 127
- Coverage: 0.9987 (99.87%)
- Value score: 4

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `prior_short_interest_predicted_change`

The predicted change in short interest from the previous period.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 19
- Alphas generated: 24
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `prior_short_interest_predicted_value`

The predicted value of short interest for the previous period based on historical data.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 7
- Alphas generated: 7
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `prior_short_interest_surprise_amount`

The magnitude of deviation between actual and predicted short interest for the previous period.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `prior_short_interest_surprise_ratio`

The ratio of actual to predicted short interest for the previous period, indicating deviation.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `prior_short_interest_surprise_value`

The difference between actual and predicted short interest for the previous period.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `short_interest_predicted_change`

The predicted change in short interest for the current period.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 28
- Alphas generated: 67
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `short_interest_predicted_value`

Model’s next-day forecast of short interest in market value (dollars)

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 9
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `short_interest_surprise_amount`

The difference between actual and predicted short interest for the current period.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `short_interest_surprise_ratio`

The ratio of actual to predicted short interest for the current period.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

### `short_interest_surprise_value`

The difference between actual and predicted short interest for the current period.

- Field type: `MATRIX`
- Dataset: `short_interest_pred` (Short Interest Forecast Signals)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9987 (99.87%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "ai_factor_transfer"
dataset_name: "AI Enhanced Equity Factor Transfer"
category: "Model"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 20
generated_at: "2026-07-24T10:33:37+08:00"
---

# AI Enhanced Equity Factor Transfer (`ai_factor_transfer`) data fields

**Category:** Model

This dataset leverages advanced AI techniques to extract and transfer high-level equity factor features from a sophisticated quantitative research framework to other datasets. It includes a rich set of features such as price momentum, money flow strength, volume anomalies, liquidity alignment, and technical indicators like Bollinger Bands and Williams %R. Each feature is semantically defined and generated through AI-driven processes, ensuring clarity and consistency. By capturing nuanced interactions between price, volume, and liquidity, the dataset provides actionable signals for predicting price movements and constructing robust quantitative models. Its transfer learning approach enables the application of proven factor knowledge across diverse datasets, enhancing the predictive power and adaptability of investment strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 20
- Users: 11
- Alphas generated: 46
- Coverage: 1 (100.00%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `balanced_price_oscillator`

Price-Volume Ratio

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `balanced_price_oscillator_2`

Compares short-term and long-term price trends to measure their balance.

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `cumulative_money_flow_volume_adjusted`

Relative Strength (RSI)

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `cumulative_money_flow_volume_adjusted_2`

Logarithmic Price Transform

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `liquidity_money_flow_alignment`

Relative Turnover (RTN63D)

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `liquidity_money_flow_alignment_2`

Indicates whether liquidity and money flow are moving together.

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `liquidity_weighted_returns_ma`

13-week price change

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `liquidity_weighted_returns_ma_2`

Commodity Channel Index (CCI)

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `momentum_williams_r_adjusted`

Return momentum

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 7
- Alphas generated: 20
- Coverage: 1 (100.00%)
- Value score: Not reported

### `momentum_williams_r_adjusted_2`

Price momentum (from ABN_VOLM)

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `money_flow_strength_typical_price`

Assesses the relative strength of money flow adjusted for typical price levels.

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `money_flow_strength_typical_price_2`

ADL trend component

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `short_term_price_change`

Williams %R

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `short_term_price_change_2`

Chaikin Money Flow (CMF)

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `typical_price_bollinger_band_position`

Shows the position of the typical price within Bollinger Bands.

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `typical_price_bollinger_band_position_2`

Price Volume Oscillator (PVO)

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_anomaly_price_positioning`

Examines the relationship between unusual trading volume events and the current price level.

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_anomaly_price_positioning_2`

Detrended Price Oscillator (DPO)

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_trend_money_flow_interaction`

Analyzes how volume trends interact with money flow dynamics.

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_trend_money_flow_interaction_2`

Bollinger Band (BB) indicator

- Field type: `MATRIX`
- Dataset: `ai_factor_transfer` (AI Enhanced Equity Factor Transfer)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

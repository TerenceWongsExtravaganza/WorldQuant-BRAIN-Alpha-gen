---
dataset_id: "pv_tech_indicators"
dataset_name: "Price Volume Technical Indicators"
category: "Model"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 56
generated_at: "2026-07-24T10:45:53+08:00"
---

# Price Volume Technical Indicators (`pv_tech_indicators`) data fields

**Category:** Model

This dataset comprises a range of features derived from technical indicators calculated using price and volume data. By applying mathematical formulas to historical price and trading volume, it generates quantitative signals that can help identify market trends, momentum, and potential reversal points. These features are valuable for analysts and modelers seeking to enhance predictive accuracy for price movements, as they encapsulate key market dynamics and have demonstrated improved performance metrics such as higher Sharpe ratios and returns compared to alternative datasets.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 56
- Users: 12
- Alphas generated: 15
- Coverage: 1 (100.00%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `momentum_shift_indicator`

An indicator for shifts in price momentum.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `momentum_strength_index`

An index measuring the strength of recent price momentum.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_acceleration_factor`

A factor quantifying the acceleration of price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_acceleration_index`

An index measuring the acceleration of price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_acceleration_score`

A score measuring the acceleration of price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_change_index`

An index measuring the magnitude of price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_change_indicator`

An indicator for significant changes in price.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_change_intensity`

An intensity score for recent price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_change_score`

A score measuring the magnitude of price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_fluctuation_index`

An index quantifying the degree of price fluctuations.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_fluctuation_score`

A score quantifying the degree of price fluctuations.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_momentum_factor`

A factor measuring the momentum of price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_momentum_index`

An index measuring the momentum of price changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_movement_factor`

A factor quantifying the movement in price over a period.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_movement_index`

An index quantifying the movement in price.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_movement_score`

A score quantifying the movement in price.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_reversal_factor`

A factor indicating the likelihood of price reversals.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_reversal_index`

An index indicating the likelihood of price reversals.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_reversal_signal`

A signal suggesting a potential reversal in price direction.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_spike_factor`

A factor indicating sudden spikes in price.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_spike_indicator`

An indicator for sudden spikes in price.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_trend_factor`

A factor indicating the direction and strength of price trends.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_trend_index`

An index representing the direction and strength of price trends.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_trend_indicator`

An indicator for the direction and strength of price trends.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_trend_score`

A score quantifying the current price trend.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_variation_factor`

A factor representing the variation in price over time.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_variation_index`

An index representing the variation in price over time.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_variation_score`

A score representing the variation in price over time.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `price_volatility_score`

A score representing the volatility of price movements.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `relative_strength_measure`

A measure of the relative strength of price changes over time.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `short_term_trend_score`

A score indicating the short-term trend in price data.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `trend_direction_factor`

A factor indicating the direction of the current price trend.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `trend_reversal_score`

A score indicating the likelihood of a trend reversal.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `trend_strength_score`

A score representing the strength of the current price trend.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_acceleration_index`

An index measuring the acceleration of trading volume changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_acceleration_score`

A score measuring the acceleration of trading volume changes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_activity_ratio`

A ratio reflecting the level of trading activity based on volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_change_indicator`

An indicator for significant changes in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_change_intensity`

An intensity score for changes in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_fluctuation_index`

An index quantifying fluctuations in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_fluctuation_score`

A score quantifying the degree of volume fluctuations.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_momentum_factor`

A factor measuring the momentum in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_momentum_score`

A score representing the momentum in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_movement_factor`

A factor quantifying the movement in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_movement_index`

An index quantifying the movement in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_reversal_index`

An index indicating the likelihood of volume reversals.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_reversal_signal`

A signal suggesting a potential reversal in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_spike_factor`

A factor indicating sudden spikes in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_spike_index`

An index quantifying the magnitude of volume spikes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_spike_indicator`

An indicator for sudden increases in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_spike_score`

A score representing the magnitude of volume spikes.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_trend_factor`

A factor indicating the trend in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_trend_index`

An index representing the trend in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_trend_score`

A score representing the trend in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_variation_factor`

A factor representing the variation in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_variation_index`

An index representing the variation in trading volume.

- Field type: `MATRIX`
- Dataset: `pv_tech_indicators` (Price Volume Technical Indicators)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

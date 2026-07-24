---
dataset_id: "continuation_score"
dataset_name: "Price Chart Continuation Pattern Similarity"
category: "Price Volume"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 560
generated_at: "2026-07-24T10:34:07+08:00"
---

# Price Chart Continuation Pattern Similarity (`continuation_score`) data fields

**Category:** Price Volume

This dataset provides daily, per-stock similarity scores that measure how closely a stock’s price chart matches well-known continuation-style technical patterns, such as flags, pennants, rectangles, channels, scallops, staircases, cup-and-handle, and gap formations. The scores are derived by comparing chart-image embeddings to a curated library of canonical continuation patterns using advanced machine learning techniques. Multiple summary statistics (mean, median, max, dynamic, etc.) are available across different time horizons and regions, enabling flexible analysis. These similarity scores can be used to identify stocks likely to resume their current trend after consolidation, support trend-following strategies, and enhance alpha generation by confirming or filtering trading signals. The dataset is particularly valuable for quantitative researchers seeking to incorporate pattern-based insights into predictive models for price movement forecasting.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 560
- Users: 11
- Alphas generated: 41
- Coverage: 0.9939 (99.39%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `ascending_channel_similarity_dispersion`

Standard deviation of similarity scores for ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_channel_similarity_maximum_h40w`

Highest similarity score to the ascending channel pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_channel_similarity_middle`

Median similarity score for ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 4
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_channel_similarity_percentile_95`

95th percentile similarity score for ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_channel_similarity_recent`

Similarity score for ascending channel pattern focusing on recent data.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_channel_similarity_stdev_h40w`

Standard deviation of similarity scores to the ascending channel pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_scallop_similarity_95th_percentile_h40w`

95th percentile similarity score to the ascending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_scallop_similarity_average`

Average similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_scallop_similarity_average_h40w`

Average similarity score to the ascending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_scallop_similarity_maximum`

Maximum similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_scallop_similarity_middle`

Median similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_scallop_similarity_minimum`

Minimum similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_scallop_similarity_minimum_h40w`

Lowest similarity score to the ascending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_scallop_similarity_percentile_95`

95th percentile similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_staircase_similarity_95th_percentile_h40w`

95th percentile similarity score to the ascending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_staircase_similarity_average`

Average similarity score for ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_staircase_similarity_dispersion`

Standard deviation of similarity scores for ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_staircase_similarity_maximum`

Maximum similarity score for ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_staircase_similarity_median_h40w`

Median similarity score to the ascending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_staircase_similarity_median_h60`

Median similarity score to the ascending staircase pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `ascending_staircase_similarity_middle`

Median similarity score for ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `ascending_staircase_similarity_minimum_h40w`

Lowest similarity score to the ascending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `ascending_staircase_similarity_minimum_h60`

Lowest similarity score to the ascending staircase pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `ascending_staircase_similarity_percentile_95`

95th percentile similarity score for ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `avg_similarity_ascending_channel`

Average similarity score to the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_ascending_staircase`

Average similarity score to the ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_bearish_flag`

Average similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_bearish_pennant`

Average similarity score to the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_bearish_rectangle`

Average similarity score to the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_bullish_flag`

Average similarity score to the bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `avg_similarity_bullish_rectangle`

Average similarity score to the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_continuation_gap_down`

Average similarity score to the continuation gap down pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_continuation_gap_up`

Average similarity score to the continuation gap up pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `avg_similarity_descending_channel`

Average similarity score to the descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_inverse_cup_handle`

Average similarity score to the inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_inverse_dead_cat_recovery`

Average similarity score to the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_inverted_ascending_scallop`

Average similarity score to the inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `avg_similarity_inverted_ascending_scallop_2`

Average similarity score to the inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bear_cup_handle_95th_similarity`

95th percentile similarity score for the inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bear_cup_handle_recent_similarity`

Similarity score for the most recent inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bear_flag_min_similarity`

Minimum similarity score for the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bear_flag_recent_similarity`

Similarity score for the most recent bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bear_pennant_95th_similarity_h40`

95th percentile similarity score for the bearish pennant pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bear_pennant_avg_similarity`

Average similarity score for the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bear_pennant_recent_similarity_h40`

Similarity score for the most recent bearish pennant pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bear_rectangle_95th_similarity`

95th percentile similarity score for the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bear_rectangle_mid_similarity`

Median similarity score for the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bear_rectangle_peak_similarity`

Maximum similarity score for the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bear_rectangle_similarity_dispersion`

Standard deviation of similarity scores for the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bearish_flag_pattern_similarity_dynamic`

Dynamic similarity score for bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_flag_similarity_95th_percentile_h40w`

95th percentile similarity score to the bearish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_flag_similarity_average`

Average similarity score for bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_flag_similarity_average_h40w`

Average similarity score to the bearish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_flag_similarity_dispersion`

Standard deviation of similarity scores for bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_flag_similarity_maximum`

Maximum similarity score for bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_flag_similarity_maximum_h40w`

Highest similarity score to the bearish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_flag_similarity_median_h40w`

Median similarity score to the bearish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_flag_similarity_middle`

Median similarity score for bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_flag_similarity_minimum_h40w`

Lowest similarity score to the bearish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_flag_similarity_percentile_95`

95th percentile similarity score for bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_flag_similarity_stdev_h40w`

Standard deviation of similarity scores to the bearish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_pennant_similarity_95th_percentile`

95th percentile of similarity scores for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_pennant_similarity_95th_percentile_h60`

95th percentile similarity score to the bearish pennant pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bearish_pennant_similarity_average_h40w`

Average similarity score to the bearish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_pennant_similarity_dispersion`

Standard deviation of similarity scores for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_pennant_similarity_dynamic_h40w`

Recent similarity score to the bearish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_pennant_similarity_maximum`

Maximum similarity score for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_pennant_similarity_maximum_2`

Maximum similarity score for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_pennant_similarity_maximum_h60`

Highest similarity score to the bearish pennant pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bearish_pennant_similarity_median`

Median similarity score for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_pennant_similarity_middle`

Median similarity score for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_pennant_similarity_minimum`

Minimum similarity score for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_pennant_similarity_minimum_h40w`

Lowest similarity score to the bearish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_pennant_similarity_percentile_95`

95th percentile similarity score for bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_pennant_similarity_recent`

Similarity score for bearish pennant pattern emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_pennant_similarity_stdev_h40w`

Standard deviation of similarity scores to the bearish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_rectangle_pattern_similarity_dynamic`

Dynamic similarity score for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_rectangle_similarity_95th_percentile`

95th percentile of similarity scores for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_rectangle_similarity_average`

Average similarity score for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_rectangle_similarity_average_h40w`

Average similarity score to the bearish rectangle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_rectangle_similarity_average_h60`

Average similarity score to the bearish rectangle pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bearish_rectangle_similarity_dispersion`

Standard deviation of similarity scores for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_rectangle_similarity_maximum`

Maximum similarity score for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_rectangle_similarity_median_h40w`

Median similarity score to the bearish rectangle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_rectangle_similarity_middle`

Median similarity score for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_rectangle_similarity_minimum`

Minimum similarity score for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_rectangle_similarity_minimum_h40w`

Lowest similarity score to the bearish rectangle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bearish_rectangle_similarity_percentile_95`

95th percentile similarity score for bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_rectangle_similarity_recent`

Similarity score for bearish rectangle pattern focusing on recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bearish_rectangle_similarity_stdev_h40w`

Standard deviation of similarity scores to the bearish rectangle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bull_flag_avg_similarity_h40`

Average similarity score for the bullish flag pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_flag_mid_similarity`

Median similarity score for the bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bull_flag_mid_similarity_h40`

Median similarity score for the bullish flag pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_flag_min_similarity`

Minimum similarity score for the bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bull_flag_min_similarity_h40`

Minimum similarity score for the bullish flag pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_flag_peak_similarity`

Maximum similarity score for the bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bull_flag_peak_similarity_h40`

Maximum similarity score for the bullish flag pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_flag_recent_similarity`

Similarity score for the most recent bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bull_flag_recent_similarity_h40`

Similarity score for the most recent bullish flag pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_flag_similarity_dispersion_h40`

Standard deviation of similarity scores for the bullish flag pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_pennant_95th_similarity`

95th percentile similarity score for the bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bull_pennant_95th_similarity_h40`

95th percentile similarity score for the bullish pennant pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_pennant_avg_similarity_h40`

Average similarity score for the bullish pennant pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_pennant_min_similarity_h40`

Minimum similarity score for the bullish pennant pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_pennant_similarity_dispersion_h40`

Standard deviation of similarity scores for the bullish pennant pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_rectangle_95th_similarity`

95th percentile similarity score for the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `bull_rectangle_avg_similarity`

Average similarity score for the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_flag_pattern_similarity_average`

Average similarity score for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_flag_pattern_similarity_dynamic`

Dynamic similarity score for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_flag_pattern_similarity_maximum`

Maximum similarity score for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_flag_pattern_similarity_median`

Median similarity score for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_flag_pattern_similarity_minimum`

Minimum similarity score for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_flag_similarity_95th_percentile_h40w`

95th percentile similarity score to the bullish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_flag_similarity_average`

Average similarity score for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_flag_similarity_dispersion`

Standard deviation of similarity scores for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_flag_similarity_maximum_h60`

Highest similarity score to the bullish flag pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bullish_flag_similarity_median_h60`

Median similarity score to the bullish flag pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bullish_flag_similarity_percentile_95`

95th percentile similarity score for bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_flag_similarity_stdev_h40w`

Standard deviation of similarity scores to the bullish flag pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_pennant_similarity_95th_percentile_h40w`

95th percentile similarity score to the bullish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_pennant_similarity_average`

Average similarity score for bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_pennant_similarity_average_2`

Average similarity score for bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_pennant_similarity_dispersion`

Standard deviation of similarity scores for bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_pennant_similarity_dynamic_h40w`

Recent similarity score to the bullish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_pennant_similarity_maximum`

Maximum similarity score for bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_pennant_similarity_maximum_h40w`

Highest similarity score to the bullish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_pennant_similarity_median_h40w`

Median similarity score to the bullish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_pennant_similarity_middle`

Median similarity score for bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_pennant_similarity_minimum`

Minimum similarity score for bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_pennant_similarity_minimum_h40w`

Lowest similarity score to the bullish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_pennant_similarity_recent`

Similarity score for bullish pennant pattern emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_pennant_similarity_stdev_h40w`

Standard deviation of similarity scores to the bullish pennant pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_rectangle_similarity_95th_percentile`

95th percentile of similarity scores for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_rectangle_similarity_average`

Average similarity score for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_rectangle_similarity_dispersion`

Standard deviation of similarity scores for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_rectangle_similarity_dynamic`

Dynamic similarity score for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_rectangle_similarity_dynamic_h60`

Recent similarity score to the bullish rectangle pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bullish_rectangle_similarity_maximum`

Maximum similarity score for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_rectangle_similarity_maximum_2`

Maximum similarity score for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_rectangle_similarity_maximum_h60`

Highest similarity score to the bullish rectangle pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `bullish_rectangle_similarity_median_h40w`

Median similarity score to the bullish rectangle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_rectangle_similarity_middle`

Median similarity score for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_rectangle_similarity_minimum`

Minimum similarity score for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_rectangle_similarity_minimum_h40w`

Lowest similarity score to the bullish rectangle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `bullish_rectangle_similarity_percentile_95`

95th percentile similarity score for bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_rectangle_similarity_recent`

Similarity score for bullish rectangle pattern focusing on recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `bullish_rectangle_similarity_stdev_h40w`

Standard deviation of similarity scores to the bullish rectangle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_and_handle_similarity_95th_percentile_h40w`

95th percentile similarity score to the cup and handle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_and_handle_similarity_dynamic_h40w`

Recent similarity score to the cup and handle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_and_handle_similarity_maximum_h60`

Highest similarity score to the cup and handle pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `cup_and_handle_similarity_median_h40w`

Median similarity score to the cup and handle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_and_handle_similarity_minimum_h40w`

Lowest similarity score to the cup and handle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_handle_95th_similarity`

95th percentile similarity score for the cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `cup_handle_avg_similarity_h40`

Average similarity score for the cup and handle pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `cup_handle_mid_similarity`

Median similarity score for the cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `cup_handle_pattern_similarity_average`

Average similarity score for cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_handle_pattern_similarity_maximum`

Maximum similarity score for cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_handle_pattern_similarity_standard_deviation`

Standard deviation of similarity scores for cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `cup_handle_peak_similarity_h40`

Maximum similarity score for the cup and handle pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `cup_handle_recent_similarity_h40`

Similarity score for the most recent cup and handle pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `cup_handle_similarity_average`

Average similarity score for cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `cup_handle_similarity_dispersion`

Standard deviation of similarity scores for the cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `cup_handle_similarity_dispersion_h40`

Standard deviation of similarity scores for the cup and handle pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `cup_handle_similarity_maximum`

Maximum similarity score for cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `cup_handle_similarity_minimum`

Minimum similarity score for cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `cup_handle_similarity_recent`

Similarity score for cup and handle pattern emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `dead_cat_bounce_similarity_95th_percentile_h40w`

95th percentile similarity score to the dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `dead_cat_bounce_similarity_average`

Average similarity score for dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `dead_cat_bounce_similarity_average_h40w`

Average similarity score to the dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `dead_cat_bounce_similarity_dynamic_h40w`

Recent similarity score to the dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `dead_cat_bounce_similarity_maximum`

Maximum similarity score for dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `dead_cat_bounce_similarity_maximum_h40w`

Highest similarity score to the dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `dead_cat_bounce_similarity_median`

Median similarity score for dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `dead_cat_bounce_similarity_middle`

Median similarity score for dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `dead_cat_bounce_similarity_minimum`

Minimum similarity score for dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `dead_cat_bounce_similarity_minimum_h40w`

Lowest similarity score to the dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `dead_cat_bounce_similarity_percentile_95`

95th percentile similarity score for dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `dead_cat_bounce_similarity_recent`

Similarity score for dead cat bounce pattern emphasizing recent data.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `dead_cat_bounce_similarity_stdev_h40w`

Standard deviation of similarity scores to the dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_channel_similarity_average`

Average similarity score for descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_channel_similarity_dispersion`

Standard deviation of similarity scores for descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_channel_similarity_dynamic_h40w`

Recent similarity score to the descending channel pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_channel_similarity_maximum_h40w`

Highest similarity score to the descending channel pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_channel_similarity_median_h40w`

Median similarity score to the descending channel pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_channel_similarity_middle`

Median similarity score for descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_channel_similarity_minimum_h40w`

Lowest similarity score to the descending channel pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_channel_similarity_percentile_95`

95th percentile similarity score for descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_channel_similarity_recent`

Similarity score for descending channel pattern focusing on recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_channel_similarity_stdev_h40w`

Standard deviation of similarity scores to the descending channel pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_scallop_similarity_95th_percentile_h40w`

95th percentile similarity score to the descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_scallop_similarity_95th_percentile_h60`

95th percentile similarity score to the descending scallop pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `descending_scallop_similarity_dynamic_h40w`

Recent similarity score to the descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_scallop_similarity_dynamic_h60`

Recent similarity score to the descending scallop pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `descending_scallop_similarity_maximum_h60`

Highest similarity score to the descending scallop pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `descending_scallop_similarity_median_h40w`

Median similarity score to the descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_scallop_similarity_middle`

Median similarity score for descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_scallop_similarity_minimum_h40w`

Lowest similarity score to the descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_scallop_similarity_percentile_95`

95th percentile similarity score for descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_staircase_similarity_95th_percentile_h40w`

95th percentile similarity score to the descending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_staircase_similarity_95th_percentile_h60`

95th percentile similarity score to the descending staircase pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `descending_staircase_similarity_average`

Average similarity score for descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_staircase_similarity_average_h40w`

Average similarity score to the descending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_staircase_similarity_maximum`

Maximum similarity score for descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_staircase_similarity_maximum_h40w`

Highest similarity score to the descending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_staircase_similarity_median_h40w`

Median similarity score to the descending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_staircase_similarity_middle`

Median similarity score for descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_staircase_similarity_minimum`

Minimum similarity score for descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `descending_staircase_similarity_minimum_h40w`

Lowest similarity score to the descending staircase pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `descending_staircase_similarity_minimum_h60`

Lowest similarity score to the descending staircase pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `downward_channel_95th_similarity_h40`

95th percentile similarity score for the descending channel pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_channel_min_similarity`

Minimum similarity score for the descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_channel_min_similarity_h40`

Minimum similarity score for the descending channel pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_channel_peak_similarity`

Maximum similarity score for the descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_channel_peak_similarity_h40`

Maximum similarity score for the descending channel pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_channel_similarity_95th_percentile`

95th percentile of similarity scores for downward channel patterns.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `downward_channel_similarity_average`

Average similarity score for downward channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `downward_channel_similarity_dispersion_h40`

Standard deviation of similarity scores for the descending channel pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_gap_mid_similarity`

Median similarity score for the downward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_gap_mid_similarity_h40`

Median similarity score for the downward gap pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_gap_min_similarity`

Minimum similarity score for the downward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_gap_peak_similarity`

Maximum similarity score for the downward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_gap_peak_similarity_h40`

Maximum similarity score for the downward gap pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_gap_recent_similarity`

Similarity score for the most recent downward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_gap_similarity_dispersion`

Standard deviation of similarity scores for the downward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_gap_similarity_dispersion_h40`

Standard deviation of similarity scores for the downward gap pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_scallop_95th_similarity_h40`

95th percentile similarity score for the downward scallop pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_scallop_avg_similarity`

Average similarity score for the downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_scallop_avg_similarity_h40`

Average similarity score for the downward scallop pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_scallop_min_similarity`

Minimum similarity score for the downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_scallop_min_similarity_h40`

Minimum similarity score for the downward scallop pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_scallop_peak_similarity`

Maximum similarity score for the downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_scallop_recent_similarity`

Similarity score for the most recent downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_scallop_recent_similarity_h40`

Similarity score for the most recent downward scallop pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_scallop_similarity_average`

Average similarity score for descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `downward_scallop_similarity_dispersion`

Standard deviation of similarity scores for the downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_scallop_similarity_maximum`

Maximum similarity score for descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `downward_scallop_similarity_standard_deviation`

Standard deviation of similarity scores for descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `downward_staircase_95th_similarity`

95th percentile similarity score for the downward staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_staircase_avg_similarity_h40`

Average similarity score for the downward staircase pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_staircase_mid_similarity_h40`

Median similarity score for the downward staircase pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_staircase_peak_similarity_h40`

Maximum similarity score for the downward staircase pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_staircase_recent_similarity`

Similarity score for the most recent downward staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_staircase_recent_similarity_h40`

Similarity score for the most recent downward staircase pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `downward_staircase_similarity_dispersion`

Standard deviation of similarity scores for the downward staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `downward_staircase_similarity_dynamic`

Dynamic similarity score for descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `downward_staircase_similarity_standard_deviation`

Standard deviation of similarity scores for descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `drop_after_rise_95th_similarity`

95th percentile similarity score for the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `drop_after_rise_avg_similarity`

Average similarity score for the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `drop_after_rise_recent_similarity`

Similarity score for the most recent inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `drop_after_rise_similarity_dispersion`

Standard deviation of similarity scores for the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `dynamic_ascending_channel_similarity`

Recent-bar weighted similarity score to ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_ascending_staircase_similarity`

Recent-bar weighted similarity score to ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_bear_flag_similarity_score`

Recent-bar weighted similarity score to bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_bear_rectangle_similarity_score`

Recent-bar weighted similarity score to bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_bull_flag_similarity_score`

Recent-bar weighted similarity score to bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_bull_pennant_similarity_score`

Recent-bar weighted similarity score to bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_cup_handle_similarity_score`

Recent-bar weighted similarity score to cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_dead_cat_bounce_similarity`

Recent-bar weighted similarity score to dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_descending_channel_similarity`

Recent-bar weighted similarity score to descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_descending_staircase_similarity`

Recent-bar weighted similarity score to descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_downward_gap_continuation_score`

Recent-bar weighted similarity score to downward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_inverse_cup_handle_similarity`

Recent-bar weighted similarity score to inverse cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_inverse_dead_cat_bounce_similarity`

Recent-bar weighted similarity score to inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_inverted_ascending_scallop_similarity`

Recent-bar weighted similarity score to inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `dynamic_upward_gap_continuation_score`

Recent-bar weighted similarity score to upward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `flipped_downward_scallop_avg_similarity`

Average similarity score for the inverted downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `flipped_downward_scallop_mid_similarity`

Median similarity score for the inverted downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `flipped_downward_scallop_mid_similarity_2`

Median similarity score for the inverted downward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `flipped_upward_scallop_min_similarity`

Minimum similarity score for the inverted upward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `flipped_upward_scallop_peak_similarity`

Maximum similarity score for the inverted upward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `flipped_upward_scallop_recent_similarity`

Similarity score for the most recent inverted upward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `flipped_upward_scallop_similarity_dispersion`

Standard deviation of similarity scores for the inverted upward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `gap_down_continuation_similarity_average`

Average similarity score for downward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_down_continuation_similarity_average_h40w`

Average similarity score to the downward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_down_continuation_similarity_dynamic_h40w`

Recent similarity score to the downward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_down_continuation_similarity_maximum_h40w`

Highest similarity score to the downward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_down_continuation_similarity_maximum_h60`

Highest similarity score to the downward gap continuation pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `gap_down_continuation_similarity_median_h40w`

Median similarity score to the downward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_down_continuation_similarity_minimum`

Minimum similarity score for downward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_down_continuation_similarity_percentile_95`

95th percentile similarity score for downward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_down_continuation_similarity_recent`

Similarity score for downward gap continuation pattern focusing on recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_up_continuation_similarity_95th_percentile_h40w`

95th percentile similarity score to the upward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_up_continuation_similarity_average`

Average similarity score for upward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_up_continuation_similarity_average_h40w`

Average similarity score to the upward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_up_continuation_similarity_dispersion`

Standard deviation of similarity scores for upward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_up_continuation_similarity_dynamic_h40w`

Recent similarity score to the upward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_up_continuation_similarity_maximum`

Maximum similarity score for upward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_up_continuation_similarity_maximum_h40w`

Highest similarity score to the upward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_up_continuation_similarity_median_h40w`

Median similarity score to the upward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `gap_up_continuation_similarity_minimum`

Minimum similarity score for upward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_up_continuation_similarity_percentile_95`

95th percentile similarity score for upward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_up_continuation_similarity_recent`

Similarity score for upward gap continuation pattern focusing on recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `gap_up_continuation_similarity_stdev_h40w`

Standard deviation of similarity scores to the upward gap continuation pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverse_cup_and_handle_similarity_average_h60`

Average similarity score to the inverse cup and handle pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `inverse_cup_and_handle_similarity_median_h40w`

Median similarity score to the inverse cup and handle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverse_cup_and_handle_similarity_minimum_h40w`

Lowest similarity score to the inverse cup and handle pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverse_cup_handle_similarity_average`

Average similarity score for inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_cup_handle_similarity_dispersion`

Standard deviation of similarity scores for inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_cup_handle_similarity_maximum`

Maximum similarity score for inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_cup_handle_similarity_middle`

Median similarity score for inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_cup_handle_similarity_minimum`

Minimum similarity score for inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_cup_handle_similarity_percentile_95`

95th percentile similarity score for inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_dispersion`

Standard deviation of similarity scores for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_dynamic_h40w`

Recent similarity score to the inverse dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_maximum`

Maximum similarity score for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_middle`

Median similarity score for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_minimum`

Minimum similarity score for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_minimum_h40w`

Lowest similarity score to the inverse dead cat bounce pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_minimum_h60`

Lowest similarity score to the inverse dead cat bounce pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_percentile_95`

95th percentile similarity score for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverse_dead_cat_bounce_similarity_recent`

Similarity score for inverse dead cat bounce pattern focusing on recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_95th_percentile_h40w`

95th percentile similarity score to the inverted ascending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_average`

Average similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_dispersion`

Standard deviation of similarity scores for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_maximum_h40w`

Highest similarity score to the inverted ascending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_middle`

Median similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_minimum`

Minimum similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_percentile_95`

95th percentile similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_ascending_scallop_similarity_stdev_h40w`

Standard deviation of similarity scores to the inverted ascending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_95th_percentile_h40w`

95th percentile similarity score to the inverted descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_95th_percentile_h60`

95th percentile similarity score to the inverted descending scallop pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_average`

Average similarity score for inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_average_h40w`

Average similarity score to the inverted descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_dispersion`

Standard deviation of similarity scores for inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_dynamic_h40w`

Recent similarity score to the inverted descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_maximum`

Maximum similarity score for inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_maximum_h40w`

Highest similarity score to the inverted descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_median_h40w`

Median similarity score to the inverted descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_minimum`

Minimum similarity score for inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_minimum_h60`

Lowest similarity score to the inverted descending scallop pattern over a 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_percentile_95`

95th percentile similarity score for inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_recent`

Similarity score for inverted descending scallop pattern focusing on recent bars.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `inverted_descending_scallop_similarity_stdev_h40w`

Standard deviation of similarity scores to the inverted descending scallop pattern over a 40-week horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_downward_scallop_similarity_minimum`

Minimum similarity score for inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_upward_scallop_similarity_average`

Average similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_upward_scallop_similarity_dynamic`

Dynamic similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_upward_scallop_similarity_median`

Median similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `inverted_upward_scallop_similarity_minimum`

Minimum similarity score for inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `max_ascending_scallop_similarity`

Maximum similarity score to ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_ascending_staircase_similarity`

Maximum similarity score to ascending staircase pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_bear_rectangle_similarity_score`

Maximum similarity score to bearish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_bull_pennant_similarity_score`

Maximum similarity score to bullish pennant pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_dead_cat_bounce_similarity`

Maximum similarity score to dead cat bounce pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_descending_channel_similarity`

Maximum similarity score to descending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_inverse_cup_handle_similarity`

Maximum similarity score to inverse cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_inverse_dead_cat_bounce_similarity`

Maximum similarity score to inverse dead cat bounce pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_inverted_ascending_scallop_similarity`

Maximum similarity score to inverted ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_inverted_descending_scallop_similarity`

Maximum similarity score to inverted descending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `max_upward_gap_continuation_score`

Maximum similarity score to upward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_ascending_channel_similarity_score`

Average similarity score to ascending channel pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_ascending_scallop_similarity_score`

Average similarity score to ascending scallop pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_ascending_staircase_similarity_score`

Average similarity score to ascending staircase pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_bear_flag_similarity_score`

Average similarity score to bearish flag pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_bear_pennant_similarity_score`

Average similarity score to bearish pennant pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_bull_pennant_similarity_score`

Average similarity score to bullish pennant pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_bull_rectangle_similarity_score`

Average similarity score to bullish rectangle pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_cup_handle_similarity_score`

Average similarity score to cup-and-handle pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_dead_cat_bounce_similarity_score`

Average similarity score to dead cat bounce pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_descending_channel_similarity_score`

Average similarity score to descending channel pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_descending_scallop_similarity_score`

Average similarity score to descending scallop pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_descending_staircase_similarity_score`

Average similarity score to descending staircase pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_downward_gap_continuation_score`

Average similarity score to downward gap continuation pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_inverse_dead_cat_bounce_similarity_score`

Average similarity score to inverse dead cat bounce pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `mean_inverted_descending_scallop_similarity`

Average similarity score to inverted descending scallop pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_ascending_channel_similarity`

Median similarity score to ascending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_ascending_scallop_similarity`

Median similarity score to ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_bear_flag_similarity_score`

Median similarity score to bearish flag pattern over the 60-day horizon.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_bear_rectangle_similarity_score`

Median similarity score to bearish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_bull_rectangle_similarity_score`

Median similarity score to bullish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_dead_cat_bounce_similarity`

Median similarity score to dead cat bounce pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_descending_channel_similarity`

Median similarity score to descending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_descending_scallop_similarity`

Median similarity score to descending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_descending_staircase_similarity`

Median similarity score to descending staircase pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_downward_gap_continuation_score`

Median similarity score to downward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_inverse_cup_handle_similarity`

Median similarity score to inverse cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_inverted_ascending_scallop_similarity`

Median similarity score to inverted ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_inverted_descending_scallop_similarity`

Median similarity score to inverted descending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_similarity_ascending_channel`

Median similarity score to the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_ascending_staircase`

Median similarity score to the ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_bearish_flag`

Median similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_bearish_pennant`

Median similarity score to the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_bearish_pennant_2`

Median similarity score to the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_similarity_bullish_pennant`

Median similarity score to the bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_bullish_pennant_2`

Median similarity score to the bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_similarity_bullish_rectangle`

Median similarity score to the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_continuation_gap_up`

Median similarity score to the continuation gap up pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_cup_handle`

Median similarity score to the cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_cup_handle_2`

Median similarity score to the cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_similarity_dead_cat_bounce`

Median similarity score to the dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_descending_channel`

Median similarity score to the descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_descending_scallop`

Median similarity score to the descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_inverse_cup_handle`

Median similarity score to the inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_inverse_dead_cat_recovery`

Median similarity score to the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_similarity_inverse_dead_cat_recovery_2`

Median similarity score to the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `median_similarity_inverted_ascending_scallop`

Median similarity score to the inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `median_upward_gap_continuation_score`

Median similarity score to upward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_ascending_channel_similarity`

Minimum similarity score to ascending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_ascending_scallop_similarity`

Minimum similarity score to ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_bear_pennant_similarity_score`

Minimum similarity score to bearish pennant pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_bear_rectangle_similarity_score`

Minimum similarity score to bearish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_bull_flag_similarity_score`

Minimum similarity score to bullish flag pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_bull_pennant_similarity_score`

Minimum similarity score to bullish pennant pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_bull_rectangle_similarity_score`

Minimum similarity score to bullish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_cup_handle_similarity_score`

Minimum similarity score to cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_dead_cat_bounce_similarity`

Minimum similarity score to dead cat bounce pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_descending_channel_similarity`

Minimum similarity score to descending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_descending_scallop_similarity`

Minimum similarity score to descending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_downward_gap_continuation_score`

Minimum similarity score to downward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_inverse_cup_handle_similarity`

Minimum similarity score to inverse cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_inverted_ascending_scallop_similarity`

Minimum similarity score to inverted ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_similarity_ascending_scallop`

Minimum similarity score to the ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_bearish_flag`

Minimum similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_bearish_flag_2`

Minimum similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `min_similarity_bearish_pennant`

Minimum similarity score to the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_bearish_rectangle`

Minimum similarity score to the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_bullish_rectangle`

Minimum similarity score to the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_continuation_gap_up`

Minimum similarity score to the continuation gap up pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_cup_handle`

Minimum similarity score to the cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_descending_staircase`

Minimum similarity score to the descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_inverse_cup_handle`

Minimum similarity score to the inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_inverse_dead_cat_recovery`

Minimum similarity score to the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_similarity_inverted_descending_scallop`

Minimum similarity score to the inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `min_upward_gap_continuation_score`

Minimum similarity score to upward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `peak_similarity_ascending_channel`

Maximum similarity score to the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_ascending_channel_2`

Maximum similarity score to the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `peak_similarity_bearish_flag`

Maximum similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_bearish_flag_2`

Maximum similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `peak_similarity_bearish_pennant`

Maximum similarity score to the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_bearish_rectangle`

Maximum similarity score to the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_bullish_pennant`

Maximum similarity score to the bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_bullish_rectangle`

Maximum similarity score to the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_dead_cat_bounce`

Maximum similarity score to the dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_descending_scallop`

Maximum similarity score to the descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_descending_staircase`

Maximum similarity score to the descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `peak_similarity_inverse_cup_handle`

Maximum similarity score to the inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_inverse_dead_cat_recovery`

Maximum similarity score to the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_inverted_ascending_scallop`

Maximum similarity score to the inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `peak_similarity_inverted_descending_scallop`

Maximum similarity score to the inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_ascending_scallop_similarity`

95th percentile similarity score to ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_ascending_staircase_similarity`

95th percentile similarity score to ascending staircase pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_bear_rectangle_similarity_score`

95th percentile similarity score to bearish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_bull_flag_similarity_score`

95th percentile similarity score to bullish flag pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_bull_rectangle_similarity_score`

95th percentile similarity score to bullish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_cup_handle_similarity_score`

95th percentile similarity score to cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_dead_cat_bounce_similarity`

95th percentile similarity score to dead cat bounce pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_descending_channel_similarity`

95th percentile similarity score to descending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_downward_gap_continuation_score`

95th percentile similarity score to downward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_inverse_cup_handle_similarity`

95th percentile similarity score to inverse cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_inverted_ascending_scallop_similarity`

95th percentile similarity score to inverted ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_similarity_ascending_channel`

95th percentile similarity score to the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_similarity_ascending_scallop`

95th percentile similarity score to the ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_ascending_staircase`

95th percentile similarity score to the ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_bearish_flag`

95th percentile similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_bearish_flag_2`

95th percentile similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_similarity_bullish_flag`

95th percentile similarity score to the bullish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_bullish_pennant`

95th percentile similarity score to the bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_similarity_continuation_gap_down`

95th percentile similarity score to the continuation gap down pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_cup_handle`

95th percentile similarity score to the cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_dead_cat_bounce`

95th percentile similarity score to the dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_descending_staircase`

95th percentile similarity score to the descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_inverse_dead_cat_recovery`

95th percentile similarity score to the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `quantile95_similarity_inverted_ascending_scallop`

95th percentile similarity score to the inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_similarity_inverted_descending_scallop`

95th percentile similarity score to the inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `quantile95_upward_gap_continuation_score`

95th percentile similarity score to upward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `rebound_after_drop_avg_similarity_h40`

Average similarity score for the dead cat bounce pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `rebound_after_drop_min_similarity`

Minimum similarity score for the dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `rebound_after_drop_similarity_dispersion`

Standard deviation of similarity scores for the dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `recent_similarity_ascending_scallop`

Most recent similarity score to the ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_ascending_scallop_2`

Most recent similarity score to the ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `recent_similarity_ascending_staircase`

Most recent similarity score to the ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_bearish_flag_pattern`

Most recent similarity score to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_bearish_pennant`

Most recent similarity score to the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `recent_similarity_bearish_rectangle`

Most recent similarity score to the bearish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_bullish_pennant`

Most recent similarity score to the bullish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_bullish_rectangle`

Most recent similarity score to the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_dead_cat_bounce`

Most recent similarity score to the dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_descending_channel`

Most recent similarity score to the descending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_inverse_cup_handle`

Most recent similarity score to the inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_inverted_ascending_scallop`

Most recent similarity score to the inverted ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_inverted_descending_scallop`

Most recent similarity score to the inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `recent_similarity_inverted_descending_scallop_2`

Most recent similarity score to the inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `reverse_cup_handle_similarity_95th_percentile`

95th percentile of similarity scores for inverse cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_cup_handle_similarity_average`

Average similarity score for inverse cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_cup_handle_similarity_dynamic`

Dynamic similarity score for inverse cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_cup_handle_similarity_maximum`

Maximum similarity score for inverse cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_cup_handle_similarity_standard_deviation`

Standard deviation of similarity scores for inverse cup-and-handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_dead_cat_bounce_similarity_95th_percentile`

95th percentile of similarity scores for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_dead_cat_bounce_similarity_average`

Average similarity score for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_dead_cat_bounce_similarity_maximum`

Maximum similarity score for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_dead_cat_bounce_similarity_median`

Median similarity score for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `reverse_dead_cat_bounce_similarity_standard_deviation`

Standard deviation of similarity scores for inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `stddev_ascending_channel_similarity`

Standard deviation of similarity scores to ascending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_ascending_scallop_similarity`

Standard deviation of similarity scores to ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_ascending_staircase_similarity`

Standard deviation of similarity scores to ascending staircase pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_bear_flag_similarity_score`

Standard deviation of similarity scores to bearish flag pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_bear_pennant_similarity_score`

Standard deviation of similarity scores to bearish pennant pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_bear_rectangle_similarity_score`

Standard deviation of similarity scores to bearish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_bull_flag_similarity_score`

Standard deviation of similarity scores to bullish flag pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_bull_pennant_similarity_score`

Standard deviation of similarity scores to bullish pennant pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_bull_rectangle_similarity_score`

Standard deviation of similarity scores to bullish rectangle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_cup_handle_similarity_score`

Standard deviation of similarity scores to cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_dead_cat_bounce_similarity`

Standard deviation of similarity scores to dead cat bounce pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_descending_channel_similarity`

Standard deviation of similarity scores to descending channel pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_descending_staircase_similarity`

Standard deviation of similarity scores to descending staircase pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_downward_gap_continuation_score`

Standard deviation of similarity scores to downward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_inverse_cup_handle_similarity`

Standard deviation of similarity scores to inverse cup-and-handle pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_inverted_ascending_scallop_similarity`

Standard deviation of similarity scores to inverted ascending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_inverted_descending_scallop_similarity`

Standard deviation of similarity scores to inverted descending scallop pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_similarity_ascending_channel`

Standard deviation of similarity scores to the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_ascending_scallop`

Standard deviation of similarity scores to the ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_bearish_flag`

Standard deviation of similarity scores to the bearish flag pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_bearish_pennant`

Standard deviation of similarity scores to the bearish pennant pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_bullish_rectangle`

Standard deviation of similarity scores to the bullish rectangle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_continuation_gap_up`

Standard deviation of similarity scores to the continuation gap up pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_dead_cat_bounce`

Standard deviation of similarity scores to the dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_descending_scallop`

Standard deviation of similarity scores to the descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_descending_scallop_2`

Standard deviation of similarity scores to the descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_similarity_descending_staircase`

Standard deviation of similarity scores to the descending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_inverse_cup_handle`

Standard deviation of similarity scores to the inverse cup and handle pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_similarity_inverse_dead_cat_recovery`

Standard deviation of similarity scores to the inverse dead cat bounce pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `stddev_similarity_inverted_descending_scallop`

Standard deviation of similarity scores to the inverted descending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `stddev_upward_gap_continuation_score`

Standard deviation of similarity scores to upward gap continuation pattern over 60 days.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9992 (99.92%)
- Value score: Not reported

### `trend_gap_down_similarity_95th_percentile`

95th percentile of similarity scores for downward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `trend_gap_down_similarity_minimum`

Minimum similarity score for downward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `trend_gap_down_similarity_standard_deviation`

Standard deviation of similarity scores for downward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `trend_gap_up_similarity_minimum`

Minimum similarity score for upward gap continuation pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_channel_95th_similarity`

95th percentile similarity score for the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_channel_avg_similarity`

Average similarity score for the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_channel_min_similarity`

Minimum similarity score for the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_channel_min_similarity_h40`

Minimum similarity score for the ascending channel pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_channel_peak_similarity`

Maximum similarity score for the ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_channel_recent_similarity`

Similarity score for the most recent ascending channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_channel_similarity_95th_percentile`

95th percentile of similarity scores for upward channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_channel_similarity_average`

Average similarity score for upward channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_channel_similarity_dynamic`

Dynamic similarity score for upward channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_channel_similarity_median`

Median similarity score for upward channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_channel_similarity_minimum`

Minimum similarity score for upward channel pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_gap_95th_similarity`

95th percentile similarity score for the upward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_gap_avg_similarity_h40`

Average similarity score for the upward gap pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_gap_mid_similarity`

Median similarity score for the upward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_gap_peak_similarity`

Maximum similarity score for the upward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_gap_recent_similarity`

Similarity score for the most recent upward gap pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_scallop_avg_similarity_h40`

Average similarity score for the upward scallop pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_scallop_mid_similarity_h40`

Median similarity score for the upward scallop pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_scallop_peak_similarity_h40`

Maximum similarity score for the upward scallop pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_scallop_recent_similarity`

Similarity score for the most recent upward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_scallop_similarity_dispersion`

Standard deviation of similarity scores for the upward scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_scallop_similarity_dynamic`

Dynamic similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_scallop_similarity_maximum`

Maximum similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_scallop_similarity_median`

Median similarity score for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_scallop_similarity_standard_deviation`

Standard deviation of similarity scores for ascending scallop pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_staircase_min_similarity`

Minimum similarity score for the ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_staircase_min_similarity_h40`

Minimum similarity score for the ascending staircase pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_staircase_pattern_similarity_average`

Average similarity score for upward staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_staircase_pattern_similarity_dynamic`

Dynamic similarity score for upward staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_staircase_pattern_similarity_maximum`

Maximum similarity score for upward staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_staircase_pattern_similarity_standard_deviation`

Standard deviation of similarity scores for upward staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9815 (98.15%)
- Value score: Not reported

### `upward_staircase_peak_similarity_h40`

Maximum similarity score for the ascending staircase pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

### `upward_staircase_recent_similarity`

Similarity score for the most recent ascending staircase pattern.

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9958 (99.58%)
- Value score: Not reported

### `upward_staircase_similarity_dispersion_h40`

Standard deviation of similarity scores for the ascending staircase pattern (40-day horizon).

- Field type: `MATRIX`
- Dataset: `continuation_score` (Price Chart Continuation Pattern Similarity)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9993 (99.93%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "pattern_scores"
dataset_name: "Chart Pattern Similarity Scores"
category: "Price Volume"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 504
generated_at: "2026-12-25T12:24:41+08:00"
---

# Chart Pattern Similarity Scores (`pattern_scores`) data fields

**Category:** Price Volume

This dataset provides daily similarity scores that quantify how closely a stock’s recent price chart matches a range of canonical bilateral technical patterns, such as triangles, wedges, V-formations, and gap structures. By leveraging advanced image-based embeddings of OHLC (Open, High, Low, Close) data, the dataset compares current price action to a curated library of reference patterns, producing scores for each pattern and aggregation method (mean, max, quantile, etc.) across multiple time horizons and global regions. These similarity scores help researchers and traders identify when a stock is exhibiting chart formations that historically precede significant price moves, either as continuations or reversals. The dataset is particularly valuable for developing and validating quantitative trading signals (alphas), as it enables systematic pattern recognition, supports cross-sectional and multi-horizon analysis, and can be integrated into machine learning models to enhance predictive power for future price movements.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 504
- Users: 151
- Alphas generated: 236
- Coverage: 0.9905 (99.05%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `adaptive_similarity_upward_breakaway_gap_120`

Dynamic similarity score for the upward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 11
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `adaptive_similarity_upward_gap_pattern`

Dynamic similarity score emphasizing recent bars for the upward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_down_mean_simscore_lookback120`

Mean similarity score to downward breakout ascending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_down_min_simscore_lookback60`

Minimum similarity score to downward breakout ascending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 18
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_down_std_simscore_lookback120`

Standard deviation of similarity scores to downward breakout ascending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_dynamic_simscore_lookback120`

Dynamic similarity score to ascending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_max_simscore_lookback120`

Maximum similarity score to ascending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_mean_simscore_lookback120`

Mean similarity score to ascending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 11
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_mean_simscore_lookback60`

Mean similarity score to ascending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_median_simscore_lookback60`

Median similarity score to ascending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_min_simscore_lookback120`

Minimum similarity score to ascending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `asc_triangle_std_simscore_lookback60`

Standard deviation of similarity scores to ascending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_continuation_falling_wedge`

Average similarity score for the continuation-flavored falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_continuation_rising_wedge_120`

Average similarity score for the continuation-flavored rising wedge pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 13
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_downward_breakaway_gap_120`

Average similarity score for the downward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 8
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_downward_price_gap_pattern`

Average similarity score for the downward breakaway gap chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_downward_symmetrical_triangle`

Average similarity score for the symmetrical triangle pattern with downward breakout bias.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_falling_support_flat_resistance_120`

Average similarity score for the falling support and flat resistance triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_falling_wedge_pattern`

Average similarity score for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_falling_wedge_pattern_120`

Average similarity score for the falling wedge chart pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 33
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_rising_support_flat_resistance`

Average similarity score for the rising support and flat resistance triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_rising_wedge_pattern`

Average similarity score for the rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_rising_wedge_pattern_120`

Average similarity score for the rising wedge chart pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 26
- Alphas generated: 41
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_upward_breakaway_gap`

Average similarity score for the upward breakaway gap chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_upward_breakaway_gap_120`

Average similarity score for the upward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_upward_symmetrical_triangle`

Average similarity score for the symmetrical triangle pattern with upward breakout bias.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_v_continuation_top`

Average similarity score for the V-shaped continuation pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 8
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_v_reversal_bottom`

Average similarity score for the V-shaped reversal pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `avg_similarity_v_reversal_bottom_120`

Average similarity score for the V-shaped reversal pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_down_dynamic_simscore_lookback120`

Dynamic similarity score to downward breakaway gap pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_down_mean_simscore_lookback60`

Mean similarity score to downward breakaway gap pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_down_q95_simscore_lookback60`

95th percentile similarity score to downward breakaway gap pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_down_std_simscore_lookback120`

Standard deviation of similarity scores to downward breakaway gap pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_down_std_simscore_lookback60`

Standard deviation of similarity scores to downward breakaway gap pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_up_dynamic_simscore_lookback60`

Dynamic similarity score to upward breakaway gap pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_up_max_simscore_lookback120`

Maximum similarity score to upward breakaway gap pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_up_mean_simscore_lookback60`

Mean similarity score to upward breakaway gap pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_up_median_simscore_lookback120`

Median similarity score to upward breakaway gap pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_up_q95_simscore_lookback60`

95th percentile similarity score to upward breakaway gap pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `breakaway_gap_up_std_simscore_lookback60`

Standard deviation of similarity scores to upward breakaway gap pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 24
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_down_max_simscore_lookback120`

Maximum similarity score to common gap down pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_down_mean_simscore_lookback120`

Mean similarity score to common gap down pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_down_median_simscore_lookback120`

Median similarity score to common gap down pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_down_min_simscore_lookback120`

Minimum similarity score to common gap down pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_down_min_simscore_lookback60`

Minimum similarity score to common gap down pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_down_q95_simscore_lookback120`

95th percentile similarity score to common gap down pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_down_std_simscore_lookback60`

Standard deviation of similarity scores to common gap down pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_up_max_simscore_lookback60`

Maximum similarity score to common gap up pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_up_mean_simscore_lookback120`

Mean similarity score to common gap up pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_up_median_simscore_lookback60`

Median similarity score to common gap up pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_up_min_simscore_lookback60`

Minimum similarity score to common gap up pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `common_gap_up_q95_simscore_lookback60`

95th percentile similarity score to common gap up pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_falling_wedge_dynamic_simscore_lookback120`

Dynamic similarity score to continuation falling wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_falling_wedge_mean_simscore_lookback120`

Mean similarity score to continuation falling wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_falling_wedge_median_simscore_lookback120`

Median similarity score to continuation falling wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_falling_wedge_min_simscore_lookback60`

Minimum similarity score to continuation falling wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_falling_wedge_std_simscore_lookback120`

Standard deviation of similarity scores to continuation falling wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_falling_wedge_std_simscore_lookback60`

Standard deviation of similarity scores to continuation falling wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_rising_wedge_dynamic_simscore_lookback60`

Dynamic similarity score to continuation rising wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_rising_wedge_median_simscore_lookback120`

Median similarity score to continuation rising wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_rising_wedge_median_simscore_lookback60`

Median similarity score to continuation rising wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_rising_wedge_q95_simscore_lookback60`

95th percentile similarity score to continuation rising wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_rising_wedge_std_simscore_lookback120`

Standard deviation of similarity scores to continuation rising wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_rising_wedge_std_simscore_lookback60`

Standard deviation of similarity scores to continuation rising wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_v_bottom_mean_simscore_lookback120`

Mean similarity score to continuation V-bottom pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_v_bottom_mean_simscore_lookback60`

Mean similarity score to continuation V-bottom pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_v_bottom_median_simscore_lookback60`

Median similarity score to continuation V-bottom pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_v_bottom_q95_simscore_lookback60`

95th percentile similarity score to continuation V-bottom pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `cont_v_top_max_simscore_lookback120`

Maximum similarity score to continuation V-top pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_v_top_q95_simscore_lookback120`

95th percentile similarity score to continuation V-top pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `cont_v_top_q95_simscore_lookback60`

95th percentile similarity score to continuation V-top pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_dynamic_similarity`

Adaptive similarity score for price chart matching a continuation-style falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_max_similarity`

Maximum similarity score for price chart matching a continuation-style falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_max_similarity_40d`

Maximum similarity score for price chart matching a continuation-style falling wedge pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 8
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_mean_similarity`

Average similarity score for price chart matching a continuation-style falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_median_similarity`

Median similarity score for price chart matching a continuation-style falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_median_similarity_40d`

Median similarity score for price chart matching a continuation-style falling wedge pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_quantile95_similarity`

95th percentile similarity score for price chart matching a continuation-style falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_downward_wedge_quantile95_similarity_40d`

95th percentile similarity score for price chart matching a continuation-style falling wedge pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 7
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_upward_wedge_max_similarity`

Maximum similarity score for price chart matching a continuation-style rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_upward_wedge_max_similarity_40d`

Maximum similarity score for price chart matching a continuation-style rising wedge pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_upward_wedge_mean_similarity`

Average similarity score for price chart matching a continuation-style rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 38
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_upward_wedge_min_similarity`

Minimum similarity score for price chart matching a continuation-style rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 42
- Alphas generated: 56
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `continuation_upward_wedge_quantile95_similarity_40d`

95th percentile similarity score for price chart matching a continuation-style rising wedge pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 13
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_mean_simscore_lookback60`

Mean similarity score to descending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_min_simscore_lookback120`

Minimum similarity score to descending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_q95_simscore_lookback120`

95th percentile similarity score to descending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_q95_simscore_lookback60`

95th percentile similarity score to descending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_std_simscore_lookback60`

Standard deviation of similarity scores to descending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_dynamic_simscore_lookback120`

Dynamic similarity score to upward breakout descending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_dynamic_simscore_lookback60`

Dynamic similarity score to upward breakout descending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_mean_simscore_lookback120`

Mean similarity score to upward breakout descending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 5
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_median_simscore_lookback120`

Median similarity score to upward breakout descending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_min_simscore_lookback120`

Minimum similarity score to upward breakout descending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_min_simscore_lookback60`

Minimum similarity score to upward breakout descending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_q95_simscore_lookback120`

95th percentile similarity score to upward breakout descending triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 10
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `desc_triangle_up_q95_simscore_lookback60`

95th percentile similarity score to upward breakout descending triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_gap_break_dynamic_similarity`

Adaptive similarity score for price chart matching a strong downward price gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_gap_break_max_similarity`

Maximum similarity score for price chart matching a strong downward price gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_gap_break_max_similarity_40d`

Maximum similarity score for price chart matching a strong downward price gap pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_gap_break_mean_similarity_40d`

Average similarity score for price chart matching a strong downward price gap pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_gap_break_median_similarity`

Median similarity score for price chart matching a strong downward price gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_gap_break_min_similarity`

Minimum similarity score for price chart matching a strong downward price gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_gap_break_quantile95_similarity_40d`

95th percentile similarity score for price chart matching a strong downward price gap pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_wedge_max_similarity`

Maximum similarity score for price chart matching a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_wedge_median_similarity`

Median similarity score for price chart matching a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_wedge_min_similarity`

Minimum similarity score for price chart matching a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_wedge_quantile95_similarity`

95th percentile similarity score for price chart matching a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_wedge_quantile95_similarity_40d`

95th percentile similarity score for price chart matching a falling wedge pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `downward_wedge_std_similarity`

Standard deviation of similarity scores for price chart matching a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_asc_triangle`

Dynamic similarity score for ascending triangle pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_asc_triangle_downward`

Dynamic similarity score for a downward-oriented ascending triangle pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_ascending_triangle_down`

Dynamically weighted similarity score for the ascending triangle down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_ascending_triangle_pattern`

Dynamically weighted similarity score for the ascending triangle chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_breakaway_gap_down_pattern`

Dynamically weighted similarity score for the breakaway gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_breakaway_gap_downward`

Dynamic similarity score for a downward breakaway gap pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_common_gap_down_pattern`

Dynamically weighted similarity score for the common gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_common_gap_downward`

Dynamic similarity score for a common downward gap pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_common_gap_upward`

Dynamic similarity score for a common upward gap pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_falling_wedge`

Dynamically weighted similarity score for the continuation falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_falling_wedge_2`

Dynamic similarity score for continuation falling wedge pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_rising_wedge`

Dynamically weighted similarity score for the continuation rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_rising_wedge_120`

Dynamic similarity score for the continuation-flavored rising wedge pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_rising_wedge_2`

Dynamic similarity score for continuation rising wedge pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_v_bottom`

Dynamically weighted similarity score for the continuation V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_v_bottom_2`

Dynamic similarity score for continuation V-bottom pattern, emphasizing recent data.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_continuation_v_top`

Dynamic similarity score for continuation V-top pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_desc_triangle`

Dynamic similarity score for descending triangle pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_desc_triangle_upward`

Dynamic similarity score for upward-oriented descending triangle pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_descending_triangle_pattern`

Dynamically weighted similarity score for the descending triangle chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_downward_ascending_triangle_120`

Dynamic similarity score for the downward breakout variant of the ascending triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_downward_common_gap_120`

Dynamic similarity score for the typical downward gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_falling_support_flat_resistance`

Dynamic similarity score for the falling support and flat resistance triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_falling_wedge`

Dynamic similarity score for falling wedge pattern, emphasizing recent bars.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_falling_wedge_pattern`

Dynamically weighted similarity score for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_reversal_v_bottom`

Dynamic similarity score for a V-shaped reversal pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_reversal_v_bottom_pattern`

Dynamically weighted similarity score for the reversal V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_reversal_v_top`

Dynamic similarity score for a V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_reversal_v_top_pattern`

Dynamically weighted similarity score for the reversal V-top chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_rising_wedge`

Dynamic similarity score emphasizing recent bars for rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_rising_wedge_pattern`

Dynamically weighted similarity score for the rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_sym_triangle_downward`

Dynamic similarity score for a downward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_sym_triangle_upward`

Dynamic similarity score for an upward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_symmetrical_triangle_down`

Dynamically weighted similarity score for the symmetrical triangle down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_symmetrical_triangle_up`

Dynamically weighted similarity score for the symmetrical triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_upward_common_gap`

Dynamic similarity score for the typical upward gap pattern in price charts.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_upward_common_gap_120`

Dynamic similarity score for the typical upward gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_upward_symmetrical_triangle`

Dynamic similarity score for the symmetrical triangle pattern with upward breakout bias.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_v_continuation_bottom_120`

Dynamic similarity score for the V-shaped continuation pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_v_continuation_top_120`

Dynamic similarity score for the V-shaped continuation pattern at the top over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `dynamic_similarity_v_reversal_bottom_120`

Dynamic similarity score for the V-shaped reversal pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `falling_wedge_dynamic_simscore_lookback120`

Dynamic similarity score to falling wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `falling_wedge_dynamic_simscore_lookback60`

Dynamic similarity score to falling wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `falling_wedge_mean_simscore_lookback60`

Mean similarity score to falling wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `falling_wedge_median_simscore_lookback120`

Median similarity score to falling wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `falling_wedge_min_simscore_lookback120`

Minimum similarity score to falling wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_reversal_v_bottom_similarity_score`

Highest similarity score to a bottom reversal V-shaped pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_asc_triangle_downward`

Maximum similarity score to a downward-oriented ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_ascending_triangle_down_pattern`

Maximum similarity score for the ascending triangle down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_breakaway_gap_up_pattern`

Maximum similarity score for the breakaway gap up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_breakaway_gap_upward`

Maximum similarity score to an upward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_common_gap_down_pattern`

Maximum similarity score for the common gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_common_gap_downward`

Maximum similarity score to a common downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_common_gap_up_pattern`

Maximum similarity score for the common gap up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_common_gap_upward`

Maximum similarity score to a common upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_continuation_falling_wedge`

Maximum similarity score for the continuation falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_continuation_falling_wedge_120`

Maximum similarity score for the continuation-flavored falling wedge pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_continuation_rising_wedge`

Maximum similarity score for the continuation rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_continuation_rising_wedge_120`

Maximum similarity score for the continuation-flavored rising wedge pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_continuation_v_bottom`

Maximum similarity score to a continuation V-bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_continuation_v_bottom_pattern`

Maximum similarity score for the continuation V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_continuation_v_top`

Maximum similarity score to a continuation V-top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_desc_triangle`

Maximum similarity score to a descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_desc_triangle_upward`

Maximum similarity score to an upward-oriented descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_downward_ascending_triangle_120`

Maximum similarity score for the downward breakout variant of the ascending triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_downward_breakaway_gap_120`

Maximum similarity score for the downward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_downward_symmetrical_triangle`

Maximum similarity score for the symmetrical triangle pattern with downward breakout bias.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_downward_symmetrical_triangle_120`

Maximum similarity score for the symmetrical triangle pattern with downward breakout bias over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_falling_support_flat_resistance_120`

Maximum similarity score for the falling support and flat resistance triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_falling_wedge`

Maximum similarity score to a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_falling_wedge_pattern`

Maximum similarity score for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_reversal_v_bottom_pattern`

Maximum similarity score for the reversal V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_reversal_v_top`

Maximum similarity score to a V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_rising_wedge`

Maximum similarity score to a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_rising_wedge_pattern`

Maximum similarity score for the rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_rising_wedge_pattern_120`

Maximum similarity score for the rising wedge chart pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_sym_triangle_downward`

Maximum similarity score to a downward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_sym_triangle_upward`

Maximum similarity score to an upward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_symmetrical_triangle_up`

Maximum similarity score for the symmetrical triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_upward_common_gap_120`

Maximum similarity score for the typical upward gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_upward_descending_triangle_120`

Maximum similarity score for the upward breakout variant of the descending triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_upward_symmetrical_triangle_120`

Maximum similarity score for the symmetrical triangle pattern with upward breakout bias over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_v_continuation_bottom`

Maximum similarity score for the V-shaped continuation pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_v_continuation_top`

Maximum similarity score for the V-shaped continuation pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_v_reversal_bottom_120`

Maximum similarity score for the V-shaped reversal pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `max_similarity_v_reversal_top`

Maximum similarity score for the V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_asc_triangle`

Average similarity score to an ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_asc_triangle_downward`

Average similarity score to a downward-oriented ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_ascending_triangle_down_pattern`

Mean similarity score for the ascending triangle down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_breakaway_gap_upward`

Average similarity score to an upward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_common_gap_down_pattern`

Mean similarity score for the common gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_common_gap_downward`

Average similarity score to a common downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_common_gap_upward`

Average similarity score to a common upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_continuation_falling_wedge`

Average similarity score to a continuation falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_continuation_rising_wedge`

Mean similarity score for the continuation rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_continuation_rising_wedge_2`

Average similarity score to a continuation rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 32
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_continuation_v_bottom`

Average similarity score to a continuation V-bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_continuation_v_bottom_pattern`

Mean similarity score for the continuation V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_continuation_v_top`

Average similarity score to a continuation V-top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_desc_triangle_upward`

Average similarity score to an upward-oriented descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_descending_triangle_up_pattern`

Mean similarity score for the descending triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_falling_wedge`

Average similarity score to a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_reversal_v_top`

Average similarity score to a V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_reversal_v_top_pattern`

Mean similarity score for the reversal V-top chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_rising_wedge`

Average similarity score to a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_sym_triangle_upward`

Average similarity score to an upward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_similarity_symmetrical_triangle_up`

Mean similarity score for the symmetrical triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_asc_triangle_downward_similarity`

Median similarity score for a downward breakout variant of ascending triangle.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_asc_triangle`

Median similarity score to an ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_ascending_triangle_pattern`

Median similarity score for the ascending triangle chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_breakaway_gap_down_pattern`

Median similarity score for the breakaway gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_breakaway_gap_downward`

Median similarity score to a downward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_breakaway_gap_up_pattern`

Median similarity score for the breakaway gap up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_breakaway_gap_upward`

Median similarity score to an upward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_common_gap_downward`

Median similarity score to a common downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_common_gap_upward`

Median similarity score to a common upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_continuation_falling_wedge`

Median similarity score for the continuation falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_continuation_rising_wedge`

Median similarity score for the continuation rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_continuation_rising_wedge_2`

Median similarity score to a continuation rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 10
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_continuation_v_bottom_pattern`

Median similarity score for the continuation V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_continuation_v_top`

Median similarity score to a continuation V-top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_continuation_v_top_pattern`

Median similarity score for the continuation V-top chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_desc_triangle`

Median similarity score to a descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_desc_triangle_upward`

Median similarity score to an upward-oriented descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_descending_triangle_pattern`

Median similarity score for the descending triangle chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_descending_triangle_up_pattern`

Median similarity score for the descending triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_downward_ascending_triangle_120`

Median similarity score for the downward breakout variant of the ascending triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_downward_breakaway_gap_120`

Median similarity score for the downward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_downward_symmetrical_triangle`

Median similarity score for the symmetrical triangle pattern with downward breakout bias.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_falling_support_flat_resistance_120`

Median similarity score for the falling support and flat resistance triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_falling_wedge`

Median similarity score to a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_falling_wedge_pattern`

Median similarity score for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_reversal_v_bottom`

Median similarity score to a V-shaped reversal pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_reversal_v_bottom_pattern`

Median similarity score for the reversal V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_reversal_v_top`

Median similarity score to a V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_rising_support_flat_resistance_120`

Median similarity score for the rising support and flat resistance triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_rising_wedge`

Median similarity score to a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_rising_wedge_pattern`

Median similarity score for the rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_sym_triangle_downward`

Median similarity score to a downward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_upward_common_gap_120`

Median similarity score for the typical upward gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_upward_symmetrical_triangle`

Median similarity score for the symmetrical triangle pattern with upward breakout bias.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_v_continuation_bottom_120`

Median similarity score for the V-shaped continuation pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_v_continuation_top_120`

Median similarity score for the V-shaped continuation pattern at the top over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `median_similarity_v_reversal_top`

Median similarity score for the V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_ascending_triangle_similarity_metric`

Lowest similarity score for an ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_asc_triangle_downward`

Minimum similarity score to a downward-oriented ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_ascending_triangle_down_pattern`

Minimum similarity score for the ascending triangle down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_ascending_triangle_pattern`

Minimum similarity score for the ascending triangle chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_breakaway_gap_down_pattern`

Minimum similarity score for the breakaway gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_breakaway_gap_downward`

Minimum similarity score to a downward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_breakaway_gap_up_pattern`

Minimum similarity score for the breakaway gap up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_common_gap_downward`

Minimum similarity score to a common downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_common_gap_upward`

Minimum similarity score to a common upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_falling_wedge`

Minimum similarity score for the continuation-flavored falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_falling_wedge_120`

Minimum similarity score for the continuation-flavored falling wedge pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_falling_wedge_2`

Minimum similarity score to a continuation falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_rising_wedge`

Minimum similarity score for the continuation rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_rising_wedge_120`

Minimum similarity score for the continuation-flavored rising wedge pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_rising_wedge_2`

Minimum similarity score to a continuation rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 39
- Alphas generated: 56
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_v_bottom`

Minimum similarity score to a continuation V-bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_v_bottom_pattern`

Minimum similarity score for the continuation V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_continuation_v_top`

Minimum similarity score to a continuation V-top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_desc_triangle`

Minimum similarity score to a descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_descending_triangle_pattern`

Minimum similarity score for the descending triangle chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_descending_triangle_up_pattern`

Minimum similarity score for the descending triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_downward_ascending_triangle_120`

Minimum similarity score for the downward breakout variant of the ascending triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_downward_breakaway_gap_120`

Minimum similarity score for the downward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_downward_symmetrical_triangle`

Minimum similarity score for the symmetrical triangle pattern with downward breakout bias.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_falling_wedge`

Minimum similarity score to a falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_falling_wedge_pattern`

Minimum similarity score for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_reversal_v_bottom`

Minimum similarity score to a V-shaped reversal pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_reversal_v_top`

Minimum similarity score to a V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_reversal_v_top_pattern`

Minimum similarity score for the reversal V-top chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_rising_wedge`

Minimum similarity score to a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_rising_wedge_pattern`

Minimum similarity score for the rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_sym_triangle_downward`

Minimum similarity score to a downward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_sym_triangle_upward`

Minimum similarity score to an upward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_symmetrical_triangle_up_pattern`

Minimum similarity score for the symmetrical triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_upward_breakaway_gap_120`

Minimum similarity score for the upward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_upward_common_gap_120`

Minimum similarity score for the typical upward gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_upward_symmetrical_triangle_120`

Minimum similarity score for the symmetrical triangle pattern with upward breakout bias over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_v_continuation_bottom_120`

Minimum similarity score for the V-shaped continuation pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_v_continuation_top`

Minimum similarity score for the V-shaped continuation pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `min_similarity_v_reversal_bottom`

Minimum similarity score for the V-shaped reversal pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_rising_wedge_similarity_value`

95th percentile similarity score for a rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_asc_triangle`

95th percentile similarity score to an ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_asc_triangle_downward`

95th percentile similarity score to a downward-oriented ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_ascending_triangle_down`

95th percentile similarity score for the ascending triangle down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_breakaway_gap_down_pattern`

95th percentile similarity score for the breakaway gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_breakaway_gap_upward`

95th percentile similarity score to an upward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_common_gap_down_pattern`

95th percentile similarity score for the common gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_common_gap_up_pattern`

95th percentile similarity score for the common gap up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_common_gap_upward`

95th percentile similarity score to a common upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_continuation_falling_wedge`

95th percentile similarity score for the continuation-flavored falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_continuation_falling_wedge_120`

95th percentile similarity score for the continuation-flavored falling wedge pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_continuation_rising_wedge`

95th percentile similarity score for the continuation-flavored rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_continuation_v_bottom`

95th percentile similarity score to a continuation V-bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_continuation_v_top`

95th percentile similarity score to a continuation V-top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_continuation_v_top_pattern`

95th percentile similarity score for the continuation V-top chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_desc_triangle`

95th percentile similarity score to a descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_desc_triangle_upward`

95th percentile similarity score to an upward-oriented descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_descending_triangle_up`

95th percentile similarity score for the descending triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_downward_ascending_triangle_120`

95th percentile similarity score for the downward breakout variant of the ascending triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_downward_breakaway_gap_120`

95th percentile similarity score for the downward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_falling_support_flat_resistance`

95th percentile similarity score for the falling support and flat resistance triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_falling_wedge_pattern`

95th percentile similarity score for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_reversal_v_bottom`

95th percentile similarity score to a V-shaped reversal pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_reversal_v_bottom_pattern`

95th percentile similarity score for the reversal V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_reversal_v_top`

95th percentile similarity score to a V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_reversal_v_top_pattern`

95th percentile similarity score for the reversal V-top chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_rising_support_flat_resistance`

95th percentile similarity score for the rising support and flat resistance triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_rising_support_flat_resistance_120`

95th percentile similarity score for the rising support and flat resistance triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_rising_wedge_pattern`

95th percentile similarity score for the rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_rising_wedge_pattern_120`

95th percentile similarity score for the rising wedge chart pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_sym_triangle_downward`

95th percentile similarity score to a downward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_sym_triangle_upward`

95th percentile similarity score to an upward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_symmetrical_triangle_down`

95th percentile similarity score for the symmetrical triangle down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_symmetrical_triangle_up`

95th percentile similarity score for the symmetrical triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_upward_breakaway_gap_120`

95th percentile similarity score for the upward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_upward_common_gap_120`

95th percentile similarity score for the typical upward gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_upward_symmetrical_triangle_120`

95th percentile similarity score for the symmetrical triangle pattern with upward breakout bias over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_v_continuation_bottom`

95th percentile similarity score for the V-shaped continuation pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_v_continuation_bottom_120`

95th percentile similarity score for the V-shaped continuation pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_v_reversal_bottom_120`

95th percentile similarity score for the V-shaped reversal pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `quantile95_similarity_v_reversal_top_120`

95th percentile similarity score for the V-shaped reversal pattern at the top over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `regular_downward_gap_dynamic_similarity`

Adaptive similarity score for price chart matching a typical downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_downward_gap_max_similarity`

Maximum similarity score for price chart matching a typical downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_downward_gap_mean_similarity`

Average similarity score for price chart matching a typical downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_downward_gap_median_similarity`

Median similarity score for price chart matching a typical downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_downward_gap_quantile95_similarity`

95th percentile similarity score for price chart matching a typical downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_downward_gap_quantile95_similarity_40d`

95th percentile similarity score for price chart matching a typical downward gap pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_upward_gap_dynamic_similarity`

Adaptive similarity score for price chart matching a typical upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_upward_gap_mean_similarity`

Average similarity score for price chart matching a typical upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `regular_upward_gap_std_similarity`

Standard deviation of similarity scores for price chart matching a typical upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_bottom_median_simscore_lookback120`

Median similarity score to V-bottom reversal pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_bottom_median_simscore_lookback60`

Median similarity score to V-bottom reversal pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_bottom_min_simscore_lookback120`

Minimum similarity score to V-bottom reversal pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_dynamic_simscore_lookback120`

Dynamic similarity score to V-top reversal pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_max_simscore_lookback120`

Maximum similarity score to V-top reversal pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_max_simscore_lookback60`

Maximum similarity score to V-top reversal pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_mean_simscore_lookback120`

Mean similarity score to V-top reversal pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_median_simscore_lookback120`

Median similarity score to V-top reversal pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_median_simscore_lookback60`

Median similarity score to V-top reversal pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_min_simscore_lookback120`

Minimum similarity score to V-top reversal pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `reversal_v_top_min_simscore_lookback60`

Minimum similarity score to V-top reversal pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `rising_wedge_dynamic_simscore_lookback120`

Dynamic similarity score to rising wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `rising_wedge_median_simscore_lookback120`

Median similarity score to rising wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 22
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `rising_wedge_median_simscore_lookback60`

Median similarity score to rising wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `rising_wedge_min_simscore_lookback120`

Minimum similarity score to rising wedge pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `rising_wedge_q95_simscore_lookback60`

95th percentile similarity score to rising wedge pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `simscore_asc_triangle_down_median_40w`

Median similarity score to a down-breakout ascending triangle pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_asc_triangle_max_40w`

Maximum similarity score to an ascending triangle pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_break_gap_down_max_40w`

Maximum similarity score to a breakaway gap down pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_break_gap_up_q95_40w`

95th percentile similarity score to a breakaway gap up pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_common_gap_down_median_40w`

Median similarity score to a common gap down pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_common_gap_down_min_40w`

Minimum similarity score to a common gap down pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_common_gap_up_avg_40w`

Average similarity score to a common gap up pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_common_gap_up_median_40w`

Median similarity score to a common gap up pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_common_gap_up_min_40w`

Minimum similarity score to a common gap up pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_cont_rising_wedge_q95_40w`

95th percentile similarity score to a continuation rising wedge pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_cont_vtop_avg_40w`

Average similarity score to a continuation V-top pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_cont_vtop_dyn_40w`

Dynamic similarity score to a continuation V-top pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_cont_vtop_min_40w`

Minimum similarity score to a continuation V-top pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_desc_triangle_avg_40w`

Average similarity score to a descending triangle pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_desc_triangle_max_40w`

Maximum similarity score to a descending triangle pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_desc_triangle_up_dyn_40w`

Dynamic similarity score to an up-breakout descending triangle pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_desc_triangle_up_max_40w`

Maximum similarity score to an up-breakout descending triangle pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_falling_wedge_max_40w`

Maximum similarity score to a falling wedge pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_falling_wedge_q95_40w`

95th percentile similarity score to a falling wedge pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `simscore_symm_triangle_down_stddev_40w`

Standard deviation of similarity scores to a down-breakout symmetrical triangle pattern over a 40-week window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_asc_triangle`

Standard deviation of similarity scores for ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_asc_triangle_downward`

Standard deviation of similarity scores for downward-oriented ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_breakaway_gap_downward`

Standard deviation of similarity scores for downward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_breakaway_gap_upward`

Standard deviation of similarity scores for upward breakaway gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_common_gap_downward`

Standard deviation of similarity scores for common downward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_common_gap_upward`

Standard deviation of similarity scores for common upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_continuation_falling_wedge`

Standard deviation of similarity scores for continuation falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_continuation_rising_wedge`

Standard deviation of similarity scores for continuation rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_continuation_v_bottom`

Standard deviation of similarity scores for continuation V-bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_continuation_v_top`

Standard deviation of similarity scores for continuation V-top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_desc_triangle`

Standard deviation of similarity scores for descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_desc_triangle_upward`

Standard deviation of similarity scores for upward-oriented descending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_falling_wedge`

Standard deviation of similarity scores for falling wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_rising_wedge`

Standard deviation of similarity scores for rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `std_similarity_sym_triangle_upward`

Standard deviation of similarity scores for upward-biased symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_breakaway_gap_down_pattern`

Standard deviation of similarity scores for the breakaway gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_breakaway_gap_up_pattern`

Standard deviation of similarity scores for the breakaway gap up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_common_gap_down_pattern`

Standard deviation of similarity scores for the common gap down chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_common_gap_up_pattern`

Standard deviation of similarity scores for the common gap up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_continuation_falling_wedge`

Standard deviation of similarity scores for the continuation falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_continuation_rising_wedge`

Standard deviation of similarity scores for the continuation rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_continuation_v_bottom_pattern`

Standard deviation of similarity scores for the continuation V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_continuation_v_top_pattern`

Standard deviation of similarity scores for the continuation V-top chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_descending_triangle_pattern`

Standard deviation of similarity scores for the descending triangle chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_descending_triangle_up_pattern`

Standard deviation of similarity scores for the descending triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_downward_ascending_triangle`

Standard deviation of similarity scores for the downward breakout variant of the ascending triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_downward_common_gap_120`

Standard deviation of similarity scores for the typical downward gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_falling_support_flat_resistance_120`

Standard deviation of similarity scores for the falling support and flat resistance triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_falling_wedge_pattern`

Standard deviation of similarity scores for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_falling_wedge_pattern_2`

Standard deviation of similarity scores for the falling wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_reversal_v_bottom_pattern`

Standard deviation of similarity scores for the reversal V-bottom chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_rising_support_flat_resistance`

Standard deviation of similarity scores for the rising support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_rising_support_flat_resistance_120`

Standard deviation of similarity scores for the rising support and flat resistance triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_rising_wedge_pattern`

Standard deviation of similarity scores for the rising wedge chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_rising_wedge_pattern_120`

Standard deviation of similarity scores for the rising wedge chart pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_symmetrical_triangle_up`

Standard deviation of similarity scores for the symmetrical triangle up chart pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_upward_breakaway_gap_120`

Standard deviation of similarity scores for the upward breakaway gap pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_upward_common_gap`

Standard deviation of similarity scores for the typical upward gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_upward_descending_triangle_120`

Standard deviation of similarity scores for the upward breakout variant of the descending triangle pattern over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_upward_symmetrical_triangle_120`

Standard deviation of similarity scores for the symmetrical triangle pattern with upward breakout bias over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_v_continuation_bottom`

Standard deviation of similarity scores for the V-shaped continuation pattern at the bottom.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_v_continuation_top`

Standard deviation of similarity scores for the V-shaped continuation pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_v_reversal_bottom_120`

Standard deviation of similarity scores for the V-shaped reversal pattern at the bottom over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_v_reversal_top`

Standard deviation of similarity scores for the V-shaped reversal pattern at the top.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9683 (96.83%)
- Value score: Not reported
- Underutilized: yes

### `stddev_similarity_v_reversal_top_120`

Standard deviation of similarity scores for the V-shaped reversal pattern at the top over a 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_dynamic_simscore_lookback120`

Dynamic similarity score to downward symmetrical triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_dynamic_simscore_lookback60`

Dynamic similarity score to downward symmetrical triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_max_simscore_lookback60`

Maximum similarity score to downward symmetrical triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_mean_simscore_lookback120`

Mean similarity score to downward symmetrical triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_mean_simscore_lookback60`

Mean similarity score to downward symmetrical triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_median_simscore_lookback120`

Median similarity score to downward symmetrical triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_median_simscore_lookback60`

Median similarity score to downward symmetrical triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_min_simscore_lookback120`

Minimum similarity score to downward symmetrical triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_q95_simscore_lookback120`

95th percentile similarity score to downward symmetrical triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_q95_simscore_lookback60`

95th percentile similarity score to downward symmetrical triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_down_std_simscore_lookback120`

Standard deviation of similarity scores to downward symmetrical triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_up_dynamic_simscore_lookback60`

Dynamic similarity score to upward symmetrical triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_up_median_simscore_lookback120`

Median similarity score to upward symmetrical triangle pattern over 120-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9938 (99.38%)
- Value score: Not reported
- Underutilized: yes

### `symm_triangle_up_q95_simscore_lookback60`

95th percentile similarity score to upward symmetrical triangle pattern over 60-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_downward_mean_similarity_40d`

Average similarity score for price chart matching a downward breakout symmetrical triangle pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_downward_min_similarity`

Minimum similarity score for price chart matching a downward breakout symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_downward_std_similarity`

Standard deviation of similarity scores for price chart matching a downward breakout symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_downward_std_similarity_40d`

Standard deviation of similarity scores for price chart matching a downward breakout symmetrical triangle pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_upward_max_similarity`

Maximum similarity score for price chart matching an upward breakout symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_upward_mean_similarity`

Average similarity score for price chart matching an upward breakout symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_upward_median_similarity`

Median similarity score for price chart matching an upward breakout symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_upward_median_similarity_40d`

Median similarity score for price chart matching an upward breakout symmetrical triangle pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_upward_min_similarity`

Minimum similarity score for price chart matching an upward breakout symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `symmetry_triangle_upward_std_similarity`

Standard deviation of similarity scores for price chart matching an upward breakout symmetrical triangle pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_downward_dynamic_similarity`

Adaptive similarity score for price chart matching a downward breakout variant of rising support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_downward_max_similarity`

Maximum similarity score for price chart matching a downward breakout variant of rising support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_downward_mean_similarity`

Average similarity score for price chart matching a downward breakout variant of rising support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_downward_median_similarity`

Median similarity score for price chart matching a downward breakout variant of rising support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_downward_quantile95_similarity`

95th percentile similarity score for price chart matching a downward breakout variant of rising support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_downward_std_similarity`

Standard deviation of similarity scores for price chart matching a downward breakout variant of rising support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_dynamic_similarity`

Adaptive similarity score for price chart matching a rising support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_max_similarity`

Maximum similarity score for price chart matching a rising support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_max_similarity_40d`

Maximum similarity score for price chart matching a rising support and flat resistance pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_min_similarity`

Minimum similarity score for price chart matching a rising support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_convergence_quantile95_similarity`

95th percentile similarity score for price chart matching a rising support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_dynamic_similarity`

Adaptive similarity score for price chart matching a falling support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_max_similarity`

Maximum similarity score for price chart matching a falling support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_mean_similarity_40d`

Average similarity score for price chart matching a falling support and flat resistance pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_median_similarity`

Median similarity score for price chart matching a falling support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_min_similarity`

Minimum similarity score for price chart matching a falling support and flat resistance pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_upward_max_similarity`

Maximum similarity score for price chart matching an upward breakout variant of falling support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_upward_mean_similarity`

Average similarity score for price chart matching an upward breakout variant of falling support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_upward_median_similarity`

Median similarity score for price chart matching an upward breakout variant of falling support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_upward_min_similarity`

Minimum similarity score for price chart matching an upward breakout variant of falling support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trendline_divergence_upward_std_similarity`

Standard deviation of similarity scores for price chart matching an upward breakout variant of falling support and flat resistance.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_gap_break_dynamic_similarity_40d`

Adaptive similarity score for price chart matching a strong upward price gap pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_gap_break_max_similarity`

Maximum similarity score for price chart matching a strong upward price gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_gap_break_median_similarity`

Median similarity score for price chart matching a strong upward price gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_gap_break_min_similarity`

Minimum similarity score for price chart matching a strong upward price gap pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_gap_break_min_similarity_40d`

Minimum similarity score for price chart matching a strong upward price gap pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_wedge_dynamic_similarity`

Adaptive similarity score for price chart matching a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_wedge_max_similarity`

Maximum similarity score for price chart matching a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_wedge_mean_similarity`

Average similarity score for price chart matching a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_wedge_min_similarity`

Minimum similarity score for price chart matching a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `upward_wedge_std_similarity`

Standard deviation of similarity scores for price chart matching a rising wedge pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_bottom_dynamic_similarity`

Adaptive similarity score for price chart matching a V-shaped continuation at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_bottom_max_similarity`

Maximum similarity score for price chart matching a V-shaped continuation at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_bottom_median_similarity_40d`

Median similarity score for price chart matching a V-shaped continuation at the bottom pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_bottom_min_similarity`

Minimum similarity score for price chart matching a V-shaped continuation at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_bottom_std_similarity`

Standard deviation of similarity scores for price chart matching a V-shaped continuation at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_top_dynamic_similarity`

Adaptive similarity score for price chart matching a V-shaped continuation at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_top_max_similarity`

Maximum similarity score for price chart matching a V-shaped continuation at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_top_mean_similarity`

Average similarity score for price chart matching a V-shaped continuation at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_top_median_similarity`

Median similarity score for price chart matching a V-shaped continuation at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_top_min_similarity`

Minimum similarity score for price chart matching a V-shaped continuation at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_continuation_top_std_similarity`

Standard deviation of similarity scores for price chart matching a V-shaped continuation at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_dynamic_similarity`

Adaptive similarity score for price chart matching a V-shaped reversal at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_max_similarity`

Maximum similarity score for price chart matching a V-shaped reversal at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_mean_similarity`

Average similarity score for price chart matching a V-shaped reversal at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_mean_similarity_40d`

Average similarity score for price chart matching a V-shaped reversal at the bottom pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_min_similarity`

Minimum similarity score for price chart matching a V-shaped reversal at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_quantile95_similarity`

95th percentile similarity score for price chart matching a V-shaped reversal at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_std_similarity`

Standard deviation of similarity scores for price chart matching a V-shaped reversal at the bottom pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_bottom_std_similarity_40d`

Standard deviation of similarity scores for price chart matching a V-shaped reversal at the bottom pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_top_dynamic_similarity`

Adaptive similarity score for price chart matching a V-shaped reversal at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_top_mean_similarity`

Average similarity score for price chart matching a V-shaped reversal at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_top_quantile95_similarity`

95th percentile similarity score for price chart matching a V-shaped reversal at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_top_std_similarity`

Standard deviation of similarity scores for price chart matching a V-shaped reversal at the top pattern.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `v_shape_reversal_top_std_similarity_40d`

Standard deviation of similarity scores for price chart matching a V-shaped reversal at the top pattern over a 40-day window.

- Field type: `MATRIX`
- Dataset: `pattern_scores` (Chart Pattern Similarity Scores)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

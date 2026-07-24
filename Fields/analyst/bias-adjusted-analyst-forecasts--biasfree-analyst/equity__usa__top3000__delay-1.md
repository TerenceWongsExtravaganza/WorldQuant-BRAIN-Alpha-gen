---
dataset_id: "biasfree_analyst"
dataset_name: "Bias Adjusted Analyst Forecasts"
category: "Analyst"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 54
generated_at: "2026-07-24T13:15:11+08:00"
---

# Bias Adjusted Analyst Forecasts (`biasfree_analyst`) data fields

**Category:** Analyst

This dataset provides refined analyst estimates for stock price targets and fundamental metrics, with systematic analyst biases removed. By leveraging both detailed and consensus-level forecasts, it offers bias-controlled measures for key indicators such as price targets and earnings per share. The dataset includes various statistical summaries (mean, median, standard deviation, high/low values) and tracks the frequency of estimate revisions. By eliminating common sources of analyst optimism or pessimism, these bias-free estimates offer a more accurate and reliable view of market expectations. This can enhance quantitative models and investment strategies by improving the predictive power of analyst forecasts for future price movements, reducing noise, and helping to identify genuine signals of market sentiment and company performance.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 54
- Users: 91
- Alphas generated: 195
- Coverage: 0.8761 (87.61%)
- Value score: 3

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `avg_first_biasfree_fundamental_estimate`

The average value of the first bias-free fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `avg_first_biasfree_price_target_estimate`

The average value of the first bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 38
- Alphas generated: 61
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `avg_first_biasfree_quarterly_fundamental`

The average value of the first bias-free quarterly fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `avg_second_biasfree_fundamental_estimate`

The average value of the second bias-free fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `avg_second_biasfree_price_target_estimate`

The average value of the second bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 12
- Alphas generated: 17
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `avg_second_biasfree_quarterly_fundamental`

The average value of the second bias-free quarterly fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `avg_third_biasfree_price_target_estimate`

The average value of the third bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 21
- Alphas generated: 29
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `biasfree_analyst_fundamental_estimate`

A single analyst's bias-adjusted fundamental estimate for a security.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8526 (85.26%)
- Value score: Not reported

### `biasfree_analyst_price_target`

A single analyst's bias-adjusted price target estimate for a security.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8851 (88.51%)
- Value score: Not reported

### `count_bias_adjusted_fundamental_estimates`

The number of available bias-adjusted fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `count_bias_adjusted_price_target_estimates`

The number of available bias-adjusted price target estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `count_biasfree_quarterly_fundamental_estimates`

The number of available bias-adjusted quarterly fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `estimate_currency_code_9`

The currency in which the current fundamental estimate is recorded.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8526 (85.26%)
- Value score: Not reported

### `first_biasfree_fundamental_analogue`

The first bias-free analogue value for a fundamental forecast from an analyst.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8526 (85.26%)
- Value score: Not reported

### `first_biasfree_price_target_analogue`

The first bias-free analogue value for a price target forecast from an analyst.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 8
- Alphas generated: 10
- Coverage: 0.8851 (88.51%)
- Value score: Not reported

### `forecast_horizon_months`

The time horizon in months for which the price target estimate is made.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8851 (88.51%)
- Value score: Not reported

### `max_bias_adjusted_fundamental_estimate`

The highest value among bias-adjusted fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `max_bias_adjusted_price_target`

The highest value among bias-adjusted price target estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `max_biasfree_quarterly_fundamental_estimate`

The highest value among bias-adjusted quarterly fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `mean_bias_adjusted_fundamental_estimate`

The mean of bias-adjusted fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `mean_bias_adjusted_price_target`

The mean of bias-adjusted price target estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `mean_biasfree_quarterly_fundamental_estimate`

The mean of bias-adjusted quarterly fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `median_bias_adjusted_fundamental_estimate`

The median of bias-adjusted fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `median_bias_adjusted_price_target`

The median of bias-adjusted price target estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `median_biasfree_quarterly_fundamental_estimate`

The median of bias-adjusted quarterly fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `median_first_biasfree_fundamental_estimate`

The median value of the first bias-free fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `median_first_biasfree_price_target_estimate`

The median value of the first bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 30
- Alphas generated: 37
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `median_first_biasfree_quarterly_fundamental`

The median value of the first bias-free quarterly fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `median_second_biasfree_fundamental_estimate`

The median value of the second bias-free fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `median_second_biasfree_price_target_estimate`

The median value of the second bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `median_second_biasfree_quarterly_fundamental`

The median value of the second bias-free quarterly fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `median_third_biasfree_price_target_estimate`

The median value of the third bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `min_bias_adjusted_fundamental_estimate`

The lowest value among bias-adjusted fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `min_bias_adjusted_price_target`

The lowest value among bias-adjusted price target estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `min_biasfree_quarterly_fundamental_estimate`

The lowest value among bias-adjusted quarterly fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `num_downward_biasfree_fundamental_revisions`

The number of times analysts have lowered their bias-adjusted fundamental estimates.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `num_downward_biasfree_price_target_revisions`

The number of times analysts have lowered their bias-adjusted price target estimates.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `num_downward_biasfree_quarterly_fundamental_revisions`

The number of times analysts have lowered their bias-adjusted quarterly fundamental estimates.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `num_upward_biasfree_fundamental_revisions`

The number of times analysts have raised their bias-adjusted fundamental estimates.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `num_upward_biasfree_price_target_revisions`

The number of times analysts have raised their bias-adjusted price target estimates.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `num_upward_biasfree_quarterly_fundamental_revisions`

The number of times analysts have raised their bias-adjusted quarterly fundamental estimates.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `second_biasfree_fundamental_analogue`

The second bias-free analogue value for a fundamental forecast from an analyst.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.8526 (85.26%)
- Value score: Not reported

### `second_biasfree_price_target_analogue`

The second bias-free analogue value for a price target forecast from an analyst.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8851 (88.51%)
- Value score: Not reported

### `stddev_bias_adjusted_fundamental_estimate`

The standard deviation of bias-adjusted fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `stddev_bias_adjusted_price_target`

The standard deviation of bias-adjusted price target estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `stddev_biasfree_quarterly_fundamental_estimate`

The standard deviation of bias-adjusted quarterly fundamental estimates for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `stddev_first_biasfree_fundamental_estimate`

The standard deviation of the first bias-free fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `stddev_first_biasfree_price_target_estimate`

The standard deviation of the first bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `stddev_first_biasfree_quarterly_fundamental`

The standard deviation of the first bias-free quarterly fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `stddev_second_biasfree_fundamental_estimate`

The standard deviation of the second bias-free fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8401 (84.01%)
- Value score: Not reported

### `stddev_second_biasfree_price_target_estimate`

The standard deviation of the second bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `stddev_second_biasfree_quarterly_fundamental`

The standard deviation of the second bias-free quarterly fundamental estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8368 (83.68%)
- Value score: Not reported

### `stddev_third_biasfree_price_target_estimate`

The standard deviation of the third bias-free price target estimate for the period.

- Field type: `MATRIX`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9411 (94.11%)
- Value score: Not reported

### `third_biasfree_price_target_analogue`

The third bias-free analogue value for a price target forecast from an analyst.

- Field type: `VECTOR`
- Dataset: `biasfree_analyst` (Bias Adjusted Analyst Forecasts)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.8851 (88.51%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

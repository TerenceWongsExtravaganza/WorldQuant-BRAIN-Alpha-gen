---
dataset_id: "ai_equity_alpha"
dataset_name: "AI Equity Alpha Forecasts"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 582
generated_at: "2026-12-25T12:18:23+08:00"
---

# AI Equity Alpha Forecasts (`ai_equity_alpha`) data fields

**Category:** Model

This dataset provides machine learning-driven forecasts of total return alpha for a broad universe of listed equities, with prediction horizons ranging from 1 to 12 months. It includes a comprehensive set of 291 explainability factors per stock, spanning areas such as accounting forensics, sentiment analysis, business model clarity, technical indicators, credit risk, valuation models, and more. The dataset delivers both daily and weekly updates, offering granular insights into the drivers of predicted returns. By combining forward-looking alpha scores with detailed factor breakdowns, this resource enables researchers and quantitative analysts to identify potential outperformers, understand the underlying reasons for forecasts, and enhance equity selection and risk management strategies. Its breadth and depth make it a valuable tool for predicting price movements and constructing robust investment models.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 582
- Users: 161
- Alphas generated: 267
- Coverage: 0.9792 (97.92%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `accounting_forensics_factor`

Analysis of accounts for signs of financial trouble or strength.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `accounting_forensics_factor_2`

Alternative analysis of accounts for signs of financial trouble or strength.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `accounting_forensics_factor_3`

Analysis of accounts for signs of financial trouble or strength.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 13
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `accounting_forensics_factor_4`

Analysis of accounts for signs of trouble and strength.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accounting_forensics_factor_41`

Subtle analysis of accounts for signs of trouble and strength.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accounting_forensics_factor_5`

Subtle analysis of accounts for signs of trouble and strength.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 10
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accounting_forensics_factor_51`

Analysis of accounts for signs of trouble and strength.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accruals_analysis_factor`

Accounting-based measure reflecting accruals contribution to financial analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 20
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `accruals_contribution_score`

Score indicating the contribution of accruals to financial analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 31
- Alphas generated: 39
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `accruals_contribution_score_2`

Score measuring the contribution of accruals to financial analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accruals_contribution_score_3`

Score quantifying the impact of accruals in financial analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accruals_contribution_score_4`

Score quantifying the contribution of accruals in financial analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accruals_contribution_score_5`

Accounting measure indicating the contribution of accruals.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `accruals_contribution_score_51`

Accounting measure indicating the contribution of accruals to financial analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `alpha_excess_return_forecast`

Forecast of excess return relative to a benchmark.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 37
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `alpha_score`

Numeric score indicating relative forecasted return for a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 96
- Alphas generated: 170
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_coverage_breadth_metric`

Breadth of analyst coverage for the security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_coverage_density_metric`

Extent of analyst coverage for the security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_earnings_revision_frequency`

Frequency of analyst earnings forecast revisions.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_earnings_revision_intensity`

Intensity of recent analyst earnings forecast revisions.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_earnings_revision_score_3`

Score capturing changes in analyst earnings forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_earnings_revision_score_4`

Score capturing changes in analyst earnings forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_forecast_change_metric_2`

Measure of changes in analyst forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_forecast_change_metric_21`

Models capturing changes in analyst forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_forecast_change_score`

Score reflecting the magnitude of recent changes in analyst forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_forecast_revision_factor`

Model capturing changes in analyst forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_forecast_revision_factor_2`

Metric capturing changes in analyst forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_forecast_revision_factor_3`

Models capturing changes in analyst forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_forecast_revision_factor_4`

Models capturing changes in analyst forecasts or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_opinion_metric`

Factor reflecting analyst opinions or perspectives.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_opinion_metric_2`

Factor reflecting analyst opinions or perspectives.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_opinion_metric_4`

Metric summarizing analyst opinions or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_opinion_metric_5`

Metric summarizing analyst recommendations or outlook.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_opinion_metric_6`

Metric summarizing analyst recommendations or outlook.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_opinion_metric_7`

Factor reflecting analyst opinions or perspectives.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_opinion_metric_8`

Factor reflecting analyst opinions or perspectives.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_recommendation_consensus`

Consensus level among analyst recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 13
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_recommendation_consensus_2`

Alternative measure of analyst recommendation consensus.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 17
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_consistency_score`

Consistency of analyst sentiment over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_consistency_score_2`

Alternative measure of analyst sentiment consistency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_score_10`

Score reflecting analyst sentiment for a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_score_7`

Score reflecting analyst opinions or perspectives on a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_score_8`

Score summarizing analyst sentiment towards a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_score_9`

Score reflecting the sentiment of analysts regarding a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_shift_score`

Recent changes in analyst sentiment or recommendations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 24
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_sentiment_shift_score_2`

Alternative measure of analyst sentiment shift.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_target_price_deviation`

Deviation of analyst target price from current price.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `analyst_view_score_2`

Factor reflecting analyst opinions or perspectives.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_frequency_metric`

Frequency of asset write-downs or impairments.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_frequency_metric_2`

Alternative measure of asset impairment frequency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_probability`

Likelihood that a company's assets will be written down due to impairment risk.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_probability_2`

Probability of asset value reduction due to impairment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_probability_3`

Probability score estimating the risk of asset value reduction due to impairment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_risk`

Risk of asset value reduction due to impairment or write-downs.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_risk_score_4`

Probability of asset value reduction due to impairment events.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_risk_score_41`

Probability of asset value reduction due to impairment events.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `asset_impairment_risk_score_5`

Probability that a company's assets will be written down due to impairment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `asset_liquidity_score`

Score indicating how easily assets can be converted to cash.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_liquidity_score_2`

Alternative measure of asset liquidity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_replacement_cost_factor`

Estimated cost to replace the company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_replacement_cost_factor_2`

Alternative estimate of the cost to replace company assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_replacement_cost_factor_3`

Third estimate of the cost to replace company assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_turnover_ratio_metric`

Ratio indicating efficiency in using assets to generate revenue.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_efficiency_score`

Efficiency in utilizing assets to generate returns.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_efficiency_score_2`

Alternative measure of asset utilization efficiency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_efficiency_score_3`

Third measure of asset utilization efficiency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `balance_sheet_trend_metric`

Model analyzing trends and changes in balance sheet items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `balance_sheet_trend_metric_2`

Model analyzing trends and changes in balance sheet items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `balance_sheet_trend_metric_3`

Model analyzing trends and changes in balance sheet items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `balance_sheet_trend_metric_31`

Model analyzing trends and changes in balance sheet items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `balance_sheet_trend_metric_4`

Model analyzing trends and changes in balance sheet items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `balance_sheet_trend_metric_41`

Model analyzing trends and changes in balance sheet items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `balance_sheet_trend_metric_5`

Model analyzing trends and changes in balance sheet items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `business_model_clarity_score`

Certainty or uncertainty surrounding a company's business model.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `business_model_clarity_score_2`

Alternative certainty or uncertainty score for business model.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `business_model_clarity_score_3`

Score indicating the certainty or uncertainty of a company's business model.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `business_model_clarity_score_4`

Certainty or uncertainty surrounding a company's business model.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `business_model_clarity_score_41`

Certainty or uncertainty surrounding a company's business model.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `business_model_clarity_score_5`

Certainty or uncertainty surrounding a company's business model.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `business_model_transparency_factor`

Degree of transparency in the company's business model.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `business_model_volatility_score`

Volatility in the company's business model or operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score`

Measure of the level of market or media attention for a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score_2`

Measure of the level of market or media attention for a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score_3`

Score measuring the level of market or media attention to a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score_4`

Score indicating the level of attention a security receives in the market.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score_5`

Score indicating the intensity of market or media attention.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score_6`

Measure of market or media attention to a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score_61`

Measure of market or media attention to a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_intensity_score_7`

Measure of market or media attention to a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_trend_metric`

Measure of changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `buzz_trend_metric_2`

Metric indicating changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_trend_metric_3`

Measure of changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_trend_metric_31`

Measure of changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `buzz_trend_metric_4`

Measure of changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cash_conversion_efficiency_score`

Efficiency of converting earnings into cash flow.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `cash_conversion_efficiency_score_2`

Alternative measure of cash conversion efficiency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis`

Model analyzing trends and changes in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_10`

Model analyzing trends and changes in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_101`

Model analyzing trends and changes in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_11`

Model analyzing trends and changes in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_111`

Model analyzing trends and changes in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_12`

Model analyzing trends and changes in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_2`

Model analyzing trends and changes in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_3`

Analysis of trends and changes in cash flow statements over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_4`

Analysis of cash flow statement trends and their implications.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_5`

Analysis of changes and trends in cash flow statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_6`

Analysis of cash flow statement trends and variations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_7`

Analysis of trends in cash flow statements over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_8`

Analysis of cash flow statement trends and their significance.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_trend_analysis_9`

Analysis of cash flow statement trends and their impact.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_variation_score_2`

Score indicating the variability in a company's cash flows.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_variation_score_3`

Degree of fluctuation in a company's cash flow over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `combined_technical_indicators`

Aggregated technical indicators for momentum and mean reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `combined_technical_indicators_2`

Alternative aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `combined_technical_indicators_3`

Third aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `combined_technical_indicators_4`

Aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `combined_technical_indicators_41`

Aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `combined_technical_indicators_5`

Aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `company_physics_model_2`

Mathematical model of shareholder returns using financial and technical properties.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `company_physics_model_3`

Mathematical models of shareholder returns compounding financial and technical properties.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `company_physics_model_31`

Mathematical model of shareholder returns compounding.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `company_physics_model_4`

Mathematical model of shareholder returns compounding.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `company_physics_model_41`

Mathematical models of shareholder returns compounding financial and technical properties.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `company_size_factor`

Factor representing the scale or market capitalization of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `company_size_factor_2`

Alternative factor representing company scale or market capitalization.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `company_size_factor_3`

Third factor representing company scale or market capitalization.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `company_size_factor_4`

Factor representing the scale or market capitalization of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `company_size_factor_5`

Factor representing the scale or market capitalization of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `company_size_factor_6`

Factor representing the scale or market capitalization of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `company_size_factor_7`

Factor representing the scale or market capitalization of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `competitive_advantage_indicator`

Indicator of a company's ability to maintain profits due to competitive advantage.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `competitive_advantage_indicator_2`

Indicator of a company's ability to maintain profits over competitors.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `competitive_advantage_model`

Model analyzing the sustainability of a company's competitive advantage.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `competitive_advantage_model_2`

Model analyzing the sustainability of competitive advantage.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `competitive_advantage_score`

Indicator of a company's ability to maintain profits over competitors.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor`

Model assessing the risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_2`

Alternative model assessing risk from correlated asset movements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_3`

Third model assessing risk from correlated asset movements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_4`

Factor assessing risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_5`

Factor assessing risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_6`

Assessment of risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_61`

Model assessing the risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_7`

Assessment of risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_71`

Model assessing the risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `correlation_risk_factor_8`

Model assessing the risk from correlated movements in assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `credit_default_risk_assessment_3`

Assessment of the likelihood that a company will default on its obligations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `credit_default_risk_assessment_4`

Assessment of the probability of a company defaulting on obligations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `credit_default_risk_assessment_5`

Model assessing the risk of default or creditworthiness of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `credit_default_risk_assessment_51`

Assessment of the risk of default or creditworthiness.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `credit_default_risk_assessment_6`

Model assessing the risk of default or creditworthiness of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `credit_risk_model_score_2`

Score from models assessing the risk of default or creditworthiness.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `credit_risk_model_score_3`

Score from models assessing the risk of default or creditworthiness.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_assessment_factor`

Model output assessing the risk of default or creditworthiness.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_assessment_factor_2`

Model assessing the risk of default or creditworthiness.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_assessment_factor_3`

Factor assessing the risk of default or creditworthiness of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_assessment_factor_4`

Factor assessing a company's credit risk and default probability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_assessment_factor_5`

Factor assessing the credit risk and default probability of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_assessment_factor_6`

Factor assessing a company's credit risk and default probability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `creditworthiness_assessment_factor_7`

Model assessing the risk of default or creditworthiness of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_coverage_ratio_metric`

Ratio indicating the ability to cover debt obligations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `debt_coverage_ratio_metric_10`

Ratio measuring a company's ability to cover its debt obligations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_maturity_profile_score_11`

Assessment of the timing and structure of a company's debt maturities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_servicing_capacity_score`

Score reflecting the company's ability to service its debt.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 14
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_assets_ratio_metric_12`

Ratio of total debt to total assets for solvency risk assessment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_assets_ratio_metric_3`

Ratio comparing a company's total debt to its total assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_capital_ratio_metric_11`

Proportion of debt in a company's capital structure for financial analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_enterprise_value_ratio_metric_11`

Ratio of total debt to enterprise value for capital structure evaluation.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_factor`

Ratio of total debt to shareholders' equity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_14`

Ratio measuring a company's financial leverage by comparing total debt to equity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_15`

Ratio measuring a company's financial leverage using debt and equity values.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_151`

Financial leverage ratio comparing total debt to equity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_16`

Ratio comparing a company's total debt to its equity base.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_17`

Financial leverage ratio of total debt to equity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_18`

Ratio of total debt to equity, indicating financial leverage.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_19`

Ratio of total debt to equity for financial leverage assessment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_20`

Financial leverage ratio of total debt to equity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_21`

Ratio of total debt to equity for leverage analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_22`

Ratio of total debt to equity for leverage evaluation.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_23`

Ratio of total debt to equity for leverage measurement.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_24`

Ratio of total debt to equity for financial leverage analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_25`

Ratio of total debt to equity for leverage assessment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_26`

Ratio of total debt to equity for leverage calculation.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_27`

Ratio of total debt to equity for leverage purposes.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_28`

Ratio of total debt to equity for financial leverage.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_29`

Ratio of total debt to equity for leverage analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_30`

Ratio of total debt to equity for leverage measurement.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_31`

Ratio of total debt to equity for leverage analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_equity_ratio_metric_32`

Ratio of total debt to equity for leverage calculation.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_market_cap_ratio_metric_11`

Ratio of total debt to market capitalization for financial risk analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `debt_to_market_cap_ratio_metric_2`

Ratio of a company's total debt to its market capitalization.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `dividend_analysis_score_2`

Analysis of dividend payments and policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `dividend_consistency_factor`

Consistency of dividend payments over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_consistency_factor_2`

Alternative measure of dividend consistency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_growth_rate_factor`

Rate of growth in dividend payments.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_payout_ratio_metric`

Proportion of earnings paid out as dividends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis`

Analysis of dividend payments and company dividend policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 16
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis_2`

Alternative analysis of dividend payments and company policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis_3`

Third analysis of dividend payments and company policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis_4`

Analysis of dividend payments and company dividend policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis_5`

Analysis of dividend payments and company dividend policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis_6`

Analysis of a company's dividend payment policies and their sustainability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis_7`

Analysis of dividend payments and policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_analysis_8`

Analysis of dividend payments and policies.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `dividend_policy_stability_score`

Stability and predictability of the company's dividend policy.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 18
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_yield_stability_metric`

Stability of dividend yield over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `dividend_yield_stability_metric_2`

Alternative measure of dividend yield stability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_growth_analysis_2`

Analysis of earnings growth rates and sustainability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_growth_rate_analysis`

Analysis of earnings growth rates and their sustainability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_growth_rate_analysis_2`

Alternative analysis of earnings growth rates and sustainability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 13
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_growth_rate_analysis_3`

Analysis of earnings growth rates and their sustainability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_growth_rate_analysis_4`

Analysis of earnings growth rates and sustainability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_growth_rate_analysis_5`

Analysis of earnings growth rates and sustainability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_per_share_growth_metric`

Growth rate of earnings per share.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_per_share_growth_metric_2`

Alternative measure of earnings per share growth.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_per_share_growth_metric_3`

Third measure of earnings per share growth.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_score_10`

Assessment of the reliability and sustainability of reported earnings.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_score_3`

Score assessing the reliability and sustainability of reported earnings.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_score_4`

Score evaluating the quality and sustainability of earnings.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_score_5`

Score assessing the quality and sustainability of earnings.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_score_6`

Assessment of the reliability and sustainability of reported earnings.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_score_61`

Assessment of the reliability and sustainability of reported earnings.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_score_9`

Assessment of the reliability and sustainability of reported earnings.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_surprise_frequency_score`

Frequency of earnings results differing from expectations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_surprise_frequency_score_2`

Alternative measure of earnings surprise frequency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `earnings_surprise_magnitude_score`

Magnitude of earnings surprises relative to expectations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `efficiency_model_score_2`

Score reflecting operational efficiency of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `efficiency_model_score_3`

Score reflecting operational efficiency of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `efficiency_model_score_4`

Score reflecting operational efficiency of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `efficiency_model_score_5`

Score reflecting operational efficiency of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `efficiency_model_score_6`

Score reflecting operational efficiency of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `feature_agreement_indicator`

Indicator if the field relates to a data agreement.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_cao_indicator`

Indicator if the field relates to a chief administrative officer.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_category_label`

Label indicating the grouping of features by analytical purpose.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_claim_indicator`

Indicator if the field relates to a legal claim.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_column_indicator`

Indicator if the field is a column in the data table.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_column_name`

Name of the column in the data table for the feature.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_coo_indicator`

Indicator if the field relates to a chief operating officer.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_data_type`

Data type of the feature, such as float or text.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_description_text`

Textual description explaining the feature or factor.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_dispute_indicator`

Indicator if the field relates to a legal dispute.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_example_indicator`

Indicator if the field is a sample value for the feature.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_example_value`

Sample value for the feature or factor.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_float_indicator`

Indicator if the feature is a float data type.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_general_counsel_indicator`

Indicator if the field relates to a general counsel.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_london_england_indicator`

Indicator if the field relates to London, England.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_losses_indicator`

Indicator if the field relates to legal losses.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_name_label`

Name or label of the feature or factor.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_nan_indicator`

Indicator for missing or undefined data in the feature.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_plus_x_innovation_hub_indicator`

Indicator if the field relates to Plus X Innovation Hub.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_string_indicator`

Indicator if the feature is a string data type.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_subcategory_label`

Label indicating the sub-grouping of features for detailed analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_subscriber_parties_indicator`

Indicator if the field relates to subscriber parties.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_text_indicator`

Indicator if the feature is a text data type.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `feature_worldquant_llc_indicator`

Indicator if the field relates to WorldQuant, LLC.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financial_change_trend_analysis`

Analysis of trends across all financial statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financial_change_trend_analysis_2`

Analysis of trends across all financial statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financial_change_trend_analysis_21`

Analysis of trends across all financial statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financial_change_trend_analysis_3`

Analysis of trends across all financial statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financial_change_trend_analysis_31`

Analysis of trends across all financial statements.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 34
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financial_statement_volatility_factor`

Measure of variability in key financial statement items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financial_statement_volatility_factor_2`

Alternative measure of financial statement volatility.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financial_yield_analysis`

Analysis of financial yields such as dividend or earnings yield.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financial_yield_analysis_2`

Alternative analysis of financial yields such as dividend or earnings yield.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financial_yield_analysis_3`

Analysis of financial yields such as dividend or earnings yield.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financial_yield_analysis_4`

Analysis of financial yields such as dividend or earnings yield.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financial_yield_analysis_41`

Analysis of financial yields such as dividend or earnings yield.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financial_yield_analysis_5`

Analysis of financial yields such as dividend or earnings yield.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financing_analysis_score_2`

Analysis of a company's financing activities and structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis`

Analysis of a company's financing activities and capital structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis_2`

Alternative analysis of company financing activities and structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis_3`

Third analysis of company financing activities and structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis_4`

Analysis of a company's financing activities and capital structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis_5`

Analysis of a company's financing activities and capital structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis_6`

Assessment of a company's financing activities and capital structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis_7`

Analysis of a company's financing activities and structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `financing_structure_analysis_8`

Analysis of a company's financing activities and structure.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_accuracy_variance_score`

Variance in the accuracy of analyst or model forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_dispersion_metric`

Dispersion among analyst or model forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_dispersion_metric_2`

Alternative measure of forecast dispersion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_error_magnitude_metric`

Magnitude of errors in earnings or revenue forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_error_magnitude_metric_2`

Alternative measure of forecast error magnitude.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_error_magnitude_metric_3`

Third measure of forecast error magnitude.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_sentiment_nlp_alpha_factor_2`

Analysis of perception of stock and its performance using NLP.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_value_accuracy_metric`

Metric evaluating the value and accuracy of forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_value_accuracy_metric_2`

Metric evaluating the accuracy and value of forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_value_accuracy_metric_3`

Metric evaluating the value and accuracy of forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_value_accuracy_metric_4`

Metric evaluating the value and accuracy of forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_value_accuracy_metric_5`

Metric evaluating the value and accuracy of forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric`

Analysis of expected future yields for a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_2`

Alternative analysis of expected future yields for a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_3`

Analysis of expected future yields for a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_4`

Metric evaluating the expected future yield of a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_5`

Metric assessing the expected yield based on forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_6`

Metric evaluating the expected yield from forecasts.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_7`

Metric assessing the expected yield based on forecast models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_8`

Analysis of expected future yields.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_81`

Analysis of expected future yields.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecast_yield_metric_9`

Analysis of expected future yields.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `forecasted_alpha_ranking`

Ranking of securities based on their predicted excess returns.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 43
- Alphas generated: 93
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `free_cashflow_margin_factor`

Free cash flow as a percentage of revenue.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `free_cashflow_yield_metric`

Free cash flow as a percentage of market capitalization.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric`

Model predicting the movement of funds into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_2`

Alternative model predicting fund movements into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_3`

Third model predicting fund movements into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_4`

Model predicting the movement of funds into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_5`

Model predicting the movement of funds into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_6`

Model predicting the movement of funds into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_61`

Prediction of fund movements into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_7`

Prediction of fund movements into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_71`

Model predicting the movement of funds into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `fund_flow_prediction_metric_8`

Model predicting the movement of funds into or out of securities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `historic_earnings_surprise_score`

Measure of past earnings results versus expectations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `historic_earnings_surprise_score_2`

Score measuring past earnings results versus expectations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `historic_earnings_surprise_score_3`

Score measuring past earnings results versus expectations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `historic_earnings_surprise_score_4`

Measure of past earnings results versus expectations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `income_statement_trend_metric`

Model analyzing trends and changes in income statement items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `income_statement_trend_metric_2`

Model analyzing trends and changes in income statement items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `income_statement_trend_metric_21`

Model analyzing trends and changes in income statement items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `income_statement_trend_metric_3`

Model analyzing trends and changes in income statement items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `income_statement_trend_metric_31`

Model analyzing trends and changes in income statement items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `income_statement_trend_metric_4`

Model analyzing trends and changes in income statement items.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score`

Measure of the lack of transparency or clarity in information.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score_2`

Alternative measure of information transparency or clarity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score_3`

Third measure of information transparency or clarity.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score_4`

Score measuring the lack of transparency or clarity in information.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score_5`

Score measuring the lack of transparency or clarity in information.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score_6`

Measure of the lack of transparency or clarity in information.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score_61`

Measure of the lack of transparency or clarity in information.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `information_opacity_score_7`

Measure of the lack of transparency or clarity in information.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate`

Model estimating the fundamental value of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_2`

Alternative model estimating the fundamental value of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_3`

Model estimating the fundamental value of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_4`

Estimate of a company's fundamental value based on intrinsic valuation models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_5`

Estimate of a company's value using intrinsic valuation models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_6`

Estimate of fundamental company value using intrinsic models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_7`

Estimate of company value using intrinsic valuation techniques.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_8`

Estimate of the fundamental value of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_81`

Model estimating the fundamental value of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `intrinsic_valuation_estimate_9`

Model estimating the fundamental value of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `liquidity_buffer_indicator`

Indicator of the company's short-term liquidity position.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_business_uncertainty`

Measure of uncertainty in a company's business model over a long horizon.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_business_uncertainty_2`

Measure of uncertainty in a company's business model over a long horizon.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_indicators_score_2`

Technical indicators measuring long-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_physics_model`

Factor modeling shareholder returns over a long period using mathematical models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_physics_model_2`

Factor modeling shareholder returns over a long period using mathematical models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_physics_model_3`

Factor modeling shareholder returns over a long period using mathematical models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_physics_model_31`

Factor modeling shareholder returns over a long period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_physics_model_4`

Factor modeling shareholder returns over a long period using mathematical models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_physics_model_41`

Factor modeling shareholder returns over a long period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_trend_indicator`

Technical indicator measuring long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_trend_indicator_2`

Alternative technical indicator measuring long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_trend_indicator_3`

Third technical indicator measuring long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_trend_indicator_4`

Technical indicator measuring long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_trend_indicator_5`

Technical indicator measuring long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_trend_indicator_51`

Technical indicators measuring long-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_trend_indicator_6`

Technical indicators measuring long-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_valuation_model`

Technical valuation model focused on long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_valuation_model_2`

Alternative technical valuation model focused on long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_valuation_model_3`

Technical valuation model focused on long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_valuation_model_4`

Technical valuation model focused on long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_valuation_model_41`

Technical valuation models focused on long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_technical_valuation_model_5`

Technical valuation models focused on long-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `long_term_uncertainty_score_2`

Measure of uncertainty in a company's business model over a long horizon.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `market_attention_score`

Measure of market or media attention to a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `media_attention_trend_score`

Metric indicating the trend in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_business_uncertainty`

Measure of uncertainty in a company's business model over a medium horizon.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_business_uncertainty_2`

Measure of uncertainty in a company's business model over a medium horizon.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_business_uncertainty_3`

Measure of uncertainty in a company's business model over a medium horizon.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_indicators_score_2`

Technical indicators measuring medium-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_physics_model`

Factor modeling shareholder returns over a medium period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_physics_model_2`

Factor modeling shareholder returns over a medium period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_physics_model_3`

Factor modeling shareholder returns over a medium period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_physics_model_31`

Factor modeling shareholder returns over a medium period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_physics_model_4`

Factor modeling shareholder returns over a medium period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_physics_model_41`

Factor modeling shareholder returns over a medium period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_trend_indicator`

Technical indicator measuring medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_trend_indicator_2`

Alternative technical indicator measuring medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_trend_indicator_3`

Third technical indicator measuring medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_trend_indicator_4`

Technical indicator measuring medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_trend_indicator_5`

Technical indicator measuring medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_trend_indicator_51`

Technical indicators measuring medium-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_trend_indicator_6`

Technical indicators measuring medium-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_valuation_model`

Technical valuation model focused on medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_valuation_model_2`

Alternative technical valuation model focused on medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_valuation_model_3`

Technical valuation model focused on medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_valuation_model_4`

Technical valuation model focused on medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_valuation_model_41`

Technical valuation models focused on medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_technical_valuation_model_5`

Technical valuation models focused on medium-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `medium_term_uncertainty_score_2`

Measure of uncertainty in a company's business model over a medium horizon.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `moat_strength_score_2`

Indicator of a company's competitive advantage and ability to maintain profits.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `moat_strength_score_3`

Indicator of a company's competitive advantage and ability to maintain profits.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `moat_strength_score_4`

Indicator of a company's competitive advantage and ability to maintain profits.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `momentum_reversal_indicator`

Indicator of potential reversal in price momentum.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `momentum_reversal_indicator_2`

Alternative indicator of momentum reversal.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `momentum_score`

Score representing the tendency of an asset's price to continue moving in its current direction.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `nlp_sentiment_alpha_factor`

Analysis of stock perception and performance using natural language processing.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `nlp_sentiment_alpha_factor_2`

Alternative analysis of stock perception and performance using NLP.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `nlp_sentiment_alpha_factor_3`

Analysis of perception and sentiment using natural language processing.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `nlp_sentiment_alpha_factor_4`

Analysis of perception of stock and its performance using natural language processing.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `nlp_sentiment_alpha_factor_5`

Analysis of perception of stock and its performance using natural language processing.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operating_cashflow_growth_metric`

Growth rate of operating cash flow.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_cashflow_growth_metric_2`

Alternative measure of operating cash flow growth.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_cashflow_stability_factor`

Stability of operating cash flows over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_cashflow_stability_factor_2`

Alternative measure of operating cash flow stability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_cashflow_stability_factor_3`

Third measure of operating cash flow stability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_cashflow_stability_factor_4`

Fourth measure of operating cash flow stability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_expense_ratio_factor`

Ratio of operating expenses to total revenue.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_income_score_3`

Assessment of a company's operating income relative to its peers.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operating_income_variability_score`

Variability in operating income over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_income_variability_score_2`

Alternative measure of operating income variability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_leverage_factor`

Degree to which operating income is affected by changes in sales.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_leverage_factor_2`

Alternative measure of operating leverage.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_leverage_factor_3`

Third measure of operating leverage.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_margin_trend_score`

Trend in operating margin over recent periods.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_factor`

Operating profit as a percentage of revenue.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_factor_2`

Alternative measure of operating profit margin.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_factor_3`

Third measure of operating profit margin.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_metric`

Measure of how effectively a company utilizes its resources.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_metric_2`

Model analyzing operational efficiency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_metric_4`

Metric evaluating the effectiveness of a company's operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_metric_5`

Metric assessing the operational effectiveness of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_metric_6`

Metric evaluating operational efficiency in resource utilization.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_metric_7`

Metric evaluating the effectiveness of company operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_metric_8`

Measure of how effectively a company utilizes its resources.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_model`

Model analyzing operational efficiency of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score`

Score measuring how effectively a company uses its resources.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_2`

Score measuring how effectively a company uses its resources.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_3`

Score evaluating the efficiency of a company's operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_4`

Score measuring the efficiency of company operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_5`

Score measuring operational efficiency in company processes.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_6`

Score measuring the efficiency of company operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_7`

Score evaluating the efficiency of company operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 42
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_8`

Score measuring the efficiency of company operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_9`

Score evaluating the efficiency of company operations.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `perception_trend_metric`

Measure of changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `predicted_earnings_surprise`

Model output predicting future earnings surprises.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `predicted_earnings_surprise_2`

Model output predicting future earnings surprises.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `predicted_earnings_surprise_3`

Model output predicting future earnings surprises.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `predicted_earnings_surprise_4`

Model output predicting future earnings surprises.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `present_physics_model`

Factor modeling current shareholder returns using mathematical models.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `present_physics_model_2`

Factor modeling current shareholder returns.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `present_physics_model_3`

Factor modeling current shareholder returns.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `present_physics_model_31`

Factor modeling current shareholder returns.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `present_physics_model_4`

Factor modeling current shareholder returns.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `price_momentum_reversal_indicator`

Indicator of reversal in recent price momentum.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_momentum_strength_metric`

Strength of recent price momentum for the security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_book_ratio_metric`

Ratio of market price to book value per share.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_book_ratio_metric_2`

Alternative measure of price to book value ratio.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_cashflow_ratio_metric`

Ratio of share price to cash flow per share.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_cashflow_ratio_metric_2`

Alternative measure of price to cash flow ratio.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_cashflow_ratio_metric_3`

Third measure of price to cash flow ratio.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_earnings_ratio_factor`

Ratio of share price to earnings per share.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_free_cashflow_ratio`

Ratio of share price to free cash flow per share.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_free_cashflow_ratio_2`

Alternative measure of price to free cash flow ratio.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_operating_cashflow_ratio`

Ratio of share price to operating cash flow per share.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_operating_cashflow_ratio_2`

Alternative measure of price to operating cash flow ratio.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_sales_ratio_metric`

Ratio of share price to sales per share.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_sales_ratio_metric_2`

Alternative measure of price to sales ratio.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `price_to_sales_ratio_metric_3`

Third measure of price to sales ratio.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `profit_margin_stability_score`

Stability of profit margins over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `profit_margin_stability_score_2`

Alternative measure of profit margin stability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `profitability_consistency_factor`

Consistency of profitability across periods.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `profitability_consistency_factor_2`

Alternative measure of profitability consistency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `profitability_consistency_factor_3`

Third measure of profitability consistency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `projected_excess_return`

Model output for the expected excess return of a security.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 52
- Alphas generated: 137
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `pure_alpha_generation_metric`

Model designed to generate returns independent of market direction.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `pure_alpha_generation_metric_2`

Alternative model for generating returns independent of market direction.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `pure_alpha_generation_metric_3`

Third model for generating returns independent of market direction.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `pure_alpha_generation_metric_4`

Metric designed to generate returns independent of market direction.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `pure_alpha_generation_metric_5`

Metric designed to generate returns independent of market direction.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 13
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `pure_alpha_generation_metric_6`

Model designed to generate returns independent of market direction.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `recent_business_uncertainty`

Measure of uncertainty in a company's business model in the recent period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `recent_business_uncertainty_2`

Measure of uncertainty in a company's business model in the recent period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `recent_uncertainty_score_2`

Measure of uncertainty in a company's business model in the recent period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `relative_valuation_comparison`

Valuation based on comparison to peers or benchmarks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `relative_valuation_comparison_2`

Alternative valuation based on comparison to peers or benchmarks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `relative_valuation_comparison_3`

Valuation based on comparison to peers or benchmarks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `relative_valuation_comparison_4`

Valuation based on comparison to peers or benchmarks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `relative_valuation_comparison_41`

Valuation based on comparison to peers or benchmarks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `relative_valuation_comparison_5`

Valuation based on comparison to peers or benchmarks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model`

Model estimating the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_2`

Alternative model estimating the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_3`

Model estimating the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_4`

Model estimating the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_5`

Model estimating the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_6`

Model estimating the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_61`

Estimate of the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_7`

Estimate of the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `replacement_asset_value_model_71`

Model estimating the cost to replace a company's assets.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `return_on_assets_consistency_score`

Consistency of return on assets over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `return_on_equity_trend_score`

Trend in return on equity over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `return_on_equity_trend_score_2`

Alternative measure of return on equity trend.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `revenue_growth_consistency_score`

Consistency of revenue growth over multiple periods.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 10
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `revenue_growth_consistency_score_2`

Alternative measure of revenue growth consistency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `revenue_growth_consistency_score_3`

Third measure of revenue growth consistency.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `reversion_score`

Score representing the tendency of an asset's price to revert to its mean.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis`

Analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_2`

Alternative analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_3`

Third analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_4`

Analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_5`

Analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_6`

Analysis of company share repurchase activities and their impact.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_7`

Analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_71`

Analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `share_buyback_activity_analysis_8`

Analysis of company share repurchase activities.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_growth_rate_2`

Rate at which shareholder equity is increasing or decreasing over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_growth_rate_3`

Annualized growth rate of shareholder equity over a specified period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_growth_rate_31`

Growth rate of shareholder equity over a specified period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_growth_rate_4`

Rate of change in shareholder equity over a period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_growth_rate_5`

Growth rate of shareholder equity over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_growth_rate_6`

Rate at which shareholder equity changes over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_growth_rate_7`

Growth rate of shareholder equity over a given period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_to_assets_ratio_metric_2`

Ratio of shareholder equity to total assets, indicating financial stability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_to_assets_ratio_metric_3`

Ratio of shareholder equity to total assets for financial stability.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_to_assets_ratio_metric_4`

Ratio of shareholder equity to total assets for stability assessment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_to_assets_ratio_metric_5`

Ratio of shareholder equity to total assets for stability analysis.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_equity_to_assets_ratio_metric_6`

Ratio of shareholder equity to total assets for stability evaluation.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_return_compounding_factor_3`

Mathematical model of shareholder returns compounding over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric`

Analysis of financing cashflow items and related metrics affecting shareholders.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_2`

Alternative analysis of financing cashflow items affecting shareholders.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_3`

Analysis of financing cashflow items and related shareholder metrics.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_4`

Metric evaluating how a company treats its shareholders through financial actions.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_5`

Metric evaluating shareholder treatment through financial actions.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_6`

Analysis of financing cashflow items and related metrics affecting shareholders.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_61`

Analysis of financing cashflow items and related metrics affecting shareholders.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_7`

Analysis of financing cashflow items and related metrics affecting shareholders.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_71`

Analysis of financing cashflow items and related metrics affecting shareholders.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_treatment_metric_8`

Analysis of financing cashflow items and related metrics affecting shareholders.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric`

Analysis of total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 28
- Alphas generated: 42
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_10`

Total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_101`

Analysis of total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_11`

Total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_111`

Analysis of total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_2`

Alternative analysis of total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_3`

Third analysis of total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_4`

Analysis of total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_5`

Metric evaluating total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_6`

Metric assessing total returns to shareholders from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_7`

Metric assessing total returns to shareholders from distributions.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_8`

Metric evaluating shareholder returns from dividends and buybacks.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `shareholder_yield_metric_9`

Metric evaluating total returns to shareholders from distributions.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_interest_ratio_metric_2`

Ratio of shares sold short to total shares outstanding.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_indicators_score_2`

Technical indicators measuring short-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_physics_model`

Factor modeling shareholder returns over a short period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_physics_model_2`

Factor modeling shareholder returns over a short period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_physics_model_3`

Factor modeling shareholder returns over a short period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_physics_model_31`

Factor modeling shareholder returns over a short period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_physics_model_4`

Factor modeling shareholder returns over a short period.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_trend_indicator`

Technical indicator measuring short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_trend_indicator_2`

Alternative technical indicator measuring short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_trend_indicator_3`

Technical indicator measuring short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_trend_indicator_4`

Technical indicators measuring short-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_trend_indicator_5`

Technical indicators measuring short-term trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_valuation_model`

Technical valuation model focused on short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_valuation_model_2`

Alternative technical valuation model focused on short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_valuation_model_3`

Technical valuation model focused on short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_valuation_model_4`

Technical valuation models focused on short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_valuation_model_41`

Technical valuation model focused on short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `short_term_technical_valuation_model_5`

Technical valuation models focused on short-term price trends.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `size_factor_2`

Factor representing the scale or market capitalization of a company.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 8
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `technical_indicator_composite`

Quantitative model of momentum, reversion, and other price properties.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `technical_indicator_composite_2`

Alternative quantitative model of momentum, reversion, and price properties.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `technical_indicator_composite_3`

Aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `technical_indicator_composite_4`

Aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `technical_indicator_composite_5`

Aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `technical_indicator_composite_6`

Aggregated technical indicators for momentum and reversion.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_buzz_score`

Metric indicating changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_buzz_score_2`

Metric indicating changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_buzz_score_3`

Measure of changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_buzz_score_31`

Measure of changes in market or media attention over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_perception_score`

Metric indicating changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_perception_score_2`

Metric indicating changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_perception_score_3`

Measure of changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_perception_score_31`

Measure of changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_perception_score_4`

Measure of changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_perception_score_41`

Measure of changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `trend_in_perception_score_5`

Measure of changes in market or analyst perception over time.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `valuation_model_suite`

Suite of models estimating company value and forecasting changes in valuation.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `valuation_model_suite_2`

Alternative suite of models estimating company value and changes.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `valuation_model_suite_3`

Suite of models estimating company value from intrinsic to replacement and forecasting changes in valuation.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

### `volatility_of_returns_factor`

Volatility of recent stock returns.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9824 (98.24%)
- Value score: Not reported
- Underutilized: yes

### `write_down_risk_score_2`

Risk of asset value reduction due to impairment.

- Field type: `VECTOR`
- Dataset: `ai_equity_alpha` (AI Equity Alpha Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.976 (97.60%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

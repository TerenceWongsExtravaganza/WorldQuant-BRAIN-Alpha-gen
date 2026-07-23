---
dataset_id: "analyst_factor_signals"
dataset_name: "Global Analyst Factor Signals"
category: "Analyst"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 922
generated_at: "2026-07-23T17:01:56+08:00"
---

# Global Analyst Factor Signals (`analyst_factor_signals`) data fields

**Category:** Analyst

This dataset provides a comprehensive suite of analyst-derived quantitative factors and indicators for global equities, constructed using standardized methodologies. It leverages consensus estimates, actuals, and revision data from multiple sources to generate a wide range of predictive signals, such as estimate momentum, earnings surprise, and analyst recommendation trends. The dataset is designed to be comparable across regions and time, with rigorous data cleaning and normalization. By offering both raw and composite factors—similar to those used in established quantitative models—this resource enables users to systematically test and implement alpha strategies, enhance risk models, and improve the forecasting of price movements based on analyst behavior and expectations.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 922
- Users: 44
- Alphas generated: 101
- Coverage: 0.66 (66.00%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `act_q1_yoy_growth_cogs`

Year-over-year growth rate in actual reported cost of goods sold for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5125 (51.25%)
- Value score: Not reported

### `actual_q1_qoq_book_value_ps`

Quarter-over-quarter change in actual Q1 book value per share.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5081 (50.81%)
- Value score: Not reported

### `actual_q1_qoq_cash_invest`

Quarter-over-quarter change in actual Q1 cash flow from investing activities.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4669 (46.69%)
- Value score: Not reported

### `actual_q1_qoq_change_ebit`

Quarter-over-quarter change in actual EBIT for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8725 (87.25%)
- Value score: Not reported

### `actual_q1_qoq_change_mktblsec`

Quarter-over-quarter change in actual marketable securities for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6225 (62.25%)
- Value score: Not reported

### `actual_q1_qoq_depr_amort`

Quarter-over-quarter change in actual Q1 depreciation and amortization.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.733 (73.30%)
- Value score: Not reported

### `actual_q1_qoq_eps_growth`

Quarter-over-quarter growth rate for actual EPS in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8887 (88.87%)
- Value score: Not reported

### `actual_q1_qoq_gross_income_growth`

Quarter-over-quarter growth rate for actual gross income in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5864 (58.64%)
- Value score: Not reported

### `actual_q1_qoq_profit_growth`

Quarter-over-quarter growth rate for actual profit in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8352 (83.52%)
- Value score: Not reported

### `actual_q1_quarterly_change_cashflow_per_share`

Quarter-over-quarter change in actual cash flow per share for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5265 (52.65%)
- Value score: Not reported

### `actual_q1_quarterly_change_free_cash_flow`

Quarter-over-quarter change in actual free cash flow for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.465 (46.50%)
- Value score: Not reported

### `actual_q1_yearly_growth_cashflow_per_share`

Year-over-year growth in actual cash flow per share for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4536 (45.36%)
- Value score: Not reported

### `actual_q1_yearly_growth_free_cash_flow`

Year-over-year growth in actual free cash flow for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.369 (36.90%)
- Value score: Not reported

### `actual_q1_yearly_growth_operating_cashflow`

Year-over-year growth in actual operating cash flow for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.4338 (43.38%)
- Value score: Not reported

### `actual_q1_yoy_book_value_ps`

Year-over-year change in actual Q1 book value per share.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4327 (43.27%)
- Value score: Not reported

### `actual_q1_yoy_cash_invest`

Year-over-year change in actual Q1 cash flow from investing activities.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.3456 (34.56%)
- Value score: Not reported

### `actual_q1_yoy_change_ebit`

Year-over-year change in actual EBIT for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8091 (80.91%)
- Value score: Not reported

### `actual_q1_yoy_change_mktblsec`

Year-over-year change in actual marketable securities for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5155 (51.55%)
- Value score: Not reported

### `actual_q1_yoy_depr_amort`

Year-over-year change in actual Q1 depreciation and amortization.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6356 (63.56%)
- Value score: Not reported

### `actual_q1_yoy_eps_growth`

Year-over-year growth rate for actual EPS in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8263 (82.63%)
- Value score: Not reported

### `actual_q1_yoy_gross_income_growth`

Year-over-year growth rate for actual gross income in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5193 (51.93%)
- Value score: Not reported

### `actual_q1_yoy_profit_growth`

Year-over-year growth rate for actual profit in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7576 (75.76%)
- Value score: Not reported

### `actual_quarter1_qoq_growth_gpm`

Quarter-over-quarter growth in actual reported gross profit margin for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5909 (59.09%)
- Value score: Not reported

### `actual_quarter1_qoq_growth_nprofit`

Quarter-over-quarter growth in actual reported net profit for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8679 (86.79%)
- Value score: Not reported

### `actual_quarter1_qoq_growth_pprofit`

Quarter-over-quarter growth in actual reported pretax profit for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8603 (86.03%)
- Value score: Not reported

### `actual_quarter1_year_on_year_growth`

Year-over-year growth in actual reported value for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7971 (79.71%)
- Value score: Not reported

### `actual_quarter1_year_on_year_growth_gpm`

Year-over-year growth in actual reported gross profit margin for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5339 (53.39%)
- Value score: Not reported

### `actual_quarter1_year_on_year_growth_pprofit`

Year-over-year growth in actual reported pretax profit for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7965 (79.65%)
- Value score: Not reported

### `capex_actual_q1_qoq_growth`

Quarter-over-quarter growth rate in actual capital expenditure for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5616 (56.16%)
- Value score: Not reported

### `capex_actual_q1_yoy_growth`

Year-over-year growth rate in actual capital expenditure for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.454 (45.40%)
- Value score: Not reported

### `capex_estimate_q1_asymmetry`

Asymmetry (skewness) of the distribution of current quarter capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3868 (38.68%)
- Value score: Not reported

### `capex_estimate_q1_coeff_var`

Coefficient of variation for current quarter capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.3868 (38.68%)
- Value score: Not reported

### `capex_estimate_q1_qoq_growth`

Quarter-over-quarter growth rate in current quarter capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5957 (59.57%)
- Value score: Not reported

### `capex_estimate_q1_sequential`

Sequential value or change in current quarter capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4525 (45.25%)
- Value score: Not reported

### `capex_estimate_q1_skewness`

Skewness of the distribution of current quarter capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6134 (61.34%)
- Value score: Not reported

### `capex_estimate_q1_yoy_growth`

Year-over-year growth rate in current quarter capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4812 (48.12%)
- Value score: Not reported

### `capex_estimate_q2_asymmetry`

Asymmetry (skewness) of the distribution of second quarter capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.3749 (37.49%)
- Value score: Not reported

### `capex_estimate_q2_skewness`

Skewness of the distribution of second quarter capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.613 (61.30%)
- Value score: Not reported

### `capex_estimate_revision_magnitude`

Magnitude of recent revisions in capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7984 (79.84%)
- Value score: Not reported

### `capex_estimate_surprise_stdev`

Standard deviation of the difference between actual and forecasted capital expenditure.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5491 (54.91%)
- Value score: Not reported

### `capex_estimate_trailing_12mo`

Trailing twelve month capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5983 (59.83%)
- Value score: Not reported

### `capex_estimate_volatility_2yr_adj`

Two-year volatility of capital expenditure estimates, adjusted for outliers or structural breaks.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3883 (38.83%)
- Value score: Not reported

### `capex_estimate_volatility_3yr_adj`

Three-year volatility of capital expenditure estimates, adjusted for outliers or structural breaks.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.325 (32.50%)
- Value score: Not reported

### `capex_estimate_y1_asymmetry`

Asymmetry (skewness) of the distribution of next fiscal year capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6369 (63.69%)
- Value score: Not reported

### `capex_estimate_y1_cagr_2yr`

Two-year compound annual growth rate for next fiscal year capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7147 (71.47%)
- Value score: Not reported

### `capex_estimate_y1_cagr_3yr`

Three-year compound annual growth rate for next fiscal year capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6543 (65.43%)
- Value score: Not reported

### `capex_estimate_y1_cagr_4yr`

Four-year compound annual growth rate for next fiscal year capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5983 (59.83%)
- Value score: Not reported

### `capex_estimate_y1_cagr_5yr`

Five-year compound annual growth rate for next fiscal year capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5452 (54.52%)
- Value score: Not reported

### `capex_estimate_y1_change_3mo`

Change in next fiscal year capital expenditure estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.798 (79.80%)
- Value score: Not reported

### `capex_estimate_y1_coeff_var`

Coefficient of variation for next fiscal year capital expenditure estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6369 (63.69%)
- Value score: Not reported

### `capex_estimate_y1_skewness`

Skewness of the distribution of next fiscal year capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8057 (80.57%)
- Value score: Not reported

### `capex_estimate_zscore`

Z-score of the current capital expenditure estimate relative to its historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3759 (37.59%)
- Value score: Not reported

### `capex_q1_estimate_change_1m`

Change in consensus capital expenditure estimate for the first quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6053 (60.53%)
- Value score: Not reported

### `capex_q2_estimate_coeff_var`

Coefficient of variation for consensus capital expenditure estimate in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3749 (37.49%)
- Value score: Not reported

### `capex_q2_estimate_qoq_growth`

Quarter-over-quarter growth in consensus capital expenditure estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6134 (61.34%)
- Value score: Not reported

### `capex_surprise_difference`

Difference between actual and estimated capital expenditure for a given period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5339 (53.39%)
- Value score: Not reported

### `capex_y2_estimate_change_3m`

Change in consensus capital expenditure estimate for year two over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7969 (79.69%)
- Value score: Not reported

### `capex_y2_estimate_coeff_var`

Coefficient of variation for consensus capital expenditure estimate in year two.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6305 (63.05%)
- Value score: Not reported

### `cf_operating_actual_q1_qoq_growth`

Quarter-over-quarter growth in actual reported operating cash flow for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5452 (54.52%)
- Value score: Not reported

### `cf_operating_estimate_cagr3y_year1`

Compound annual growth rate of operating cash flow estimates over the last 3 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5749 (57.49%)
- Value score: Not reported

### `cf_operating_estimate_cagr5y_year1`

Compound annual growth rate of operating cash flow estimates over the last 5 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4258 (42.58%)
- Value score: Not reported

### `cf_operating_estimate_q1_asymmetry`

Asymmetry (skewness) of analyst operating cash flow estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.3422 (34.22%)
- Value score: Not reported

### `cf_operating_estimate_q1_coeff_var`

Coefficient of variation for analyst operating cash flow estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3422 (34.22%)
- Value score: Not reported

### `cf_operating_estimate_q1_yoy_growth`

Year-over-year growth rate in operating cash flow estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4622 (46.22%)
- Value score: Not reported

### `cf_operating_estimate_q2_asymmetry`

Asymmetry (skewness) of analyst operating cash flow estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3298 (32.98%)
- Value score: Not reported

### `cf_operating_estimate_q2_qoq_growth`

Quarter-over-quarter growth rate in operating cash flow estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5987 (59.87%)
- Value score: Not reported

### `cf_operating_estimate_q2_skewness`

Skewness of analyst operating cash flow estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5986 (59.86%)
- Value score: Not reported

### `cf_operating_estimate_trailing_4q_sum`

Sum of the most recent four quarters of operating cash flow estimates (trailing twelve months).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5797 (57.97%)
- Value score: Not reported

### `cf_operating_estimate_trend_slope_2yr`

Slope of analyst consensus operating cash flow estimates over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4622 (46.22%)
- Value score: Not reported

### `cf_operating_estimate_trend_slope_3yr`

Slope of analyst consensus operating cash flow estimates over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4622 (46.22%)
- Value score: Not reported

### `cf_operating_estimate_trend_slope_4yr`

Slope of analyst consensus operating cash flow estimates over the last 4 years, indicating long-term trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3511 (35.11%)
- Value score: Not reported

### `cf_operating_estimate_volatility_adj_2yr`

Volatility of operating cash flow estimates over the past 2 years, adjusted for scale or outliers.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3511 (35.11%)
- Value score: Not reported

### `cf_operating_estimate_volatility_adj_3yr`

Volatility of operating cash flow estimates over the past 3 years, adjusted for outliers or scale.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2947 (29.47%)
- Value score: Not reported

### `cf_operating_estimate_year1_asymmetry`

Asymmetry (skewness) of analyst operating cash flow estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.585 (58.50%)
- Value score: Not reported

### `cf_operating_estimate_year1_change_3mo`

Change in the next fiscal year's operating cash flow estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7864 (78.64%)
- Value score: Not reported

### `cf_operating_estimate_year1_coeff_var`

Coefficient of variation for analyst operating cash flow estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.585 (58.50%)
- Value score: Not reported

### `cf_operating_estimate_year1_consensus`

Consensus analyst estimate for operating cash flow in the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7625 (76.25%)
- Value score: Not reported

### `cf_operating_estimate_year2_change_3mo`

Change in the second forecast year's operating cash flow estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7864 (78.64%)
- Value score: Not reported

### `cf_operating_estimate_year2_coeff_var`

Coefficient of variation for analyst operating cash flow estimates for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5787 (57.87%)
- Value score: Not reported

### `cf_operating_estimate_year2_consensus`

Consensus analyst estimate for operating cash flow in the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7954 (79.54%)
- Value score: Not reported

### `cogs_actual_q1_qoq_growth`

Quarter-over-quarter growth in reported cost of goods sold for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5934 (59.34%)
- Value score: Not reported

### `cogs_estimate_revision_magnitude`

Magnitude of recent revisions in consensus cost of goods sold estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7 (70.00%)
- Value score: Not reported

### `cogs_estimate_surprise_diff`

Difference between actual and consensus cost of goods sold estimate for a given period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6213 (62.13%)
- Value score: Not reported

### `cogs_estimate_surprise_stdev`

Standard deviation of the difference between actual and forecasted cost of goods sold.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6277 (62.77%)
- Value score: Not reported

### `cogs_estimate_trailing_twelve_months`

Consensus cost of goods sold estimate for the trailing twelve months period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6214 (62.14%)
- Value score: Not reported

### `cogs_estimate_trend_slope1`

Slope of the trend line for consensus cost of goods sold estimates over the last period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6288 (62.88%)
- Value score: Not reported

### `cogs_estimate_trend_slope3`

Slope of the trend line for consensus cost of goods sold estimates over the last three periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5443 (54.43%)
- Value score: Not reported

### `cogs_estimate_trend_slope4`

Slope of the trend line for consensus cost of goods sold estimates over the last four periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4659 (46.59%)
- Value score: Not reported

### `cogs_estimate_volatility_adj_3yr`

Volatility-adjusted measure of consensus cost of goods sold estimates over the past three years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4171 (41.71%)
- Value score: Not reported

### `cogs_estimate_year1`

Consensus cost of goods sold estimate for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6705 (67.05%)
- Value score: Not reported

### `cogs_estimate_year2`

Consensus cost of goods sold estimate for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7062 (70.62%)
- Value score: Not reported

### `cogs_q1_estimate_asymmetry`

Asymmetry measure of consensus cost of goods sold estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5252 (52.52%)
- Value score: Not reported

### `cogs_q1_estimate_change_1m`

Change in consensus cost of goods sold estimate for the first quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6213 (62.13%)
- Value score: Not reported

### `cogs_q1_estimate_qoq_growth`

Quarter-over-quarter growth in consensus cost of goods sold estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6111 (61.11%)
- Value score: Not reported

### `cogs_q2_estimate_qoq_growth`

Quarter-over-quarter growth in consensus cost of goods sold estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.6242 (62.42%)
- Value score: Not reported

### `cogs_q2_estimate_skewness`

Skewness of the distribution of consensus cost of goods sold estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6257 (62.57%)
- Value score: Not reported

### `cogs_y1_estimate_asymmetry`

Asymmetry measure of consensus cost of goods sold estimates for year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5851 (58.51%)
- Value score: Not reported

### `cogs_y1_estimate_cagr2`

Two-year compound annual growth rate for consensus cost of goods sold estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5915 (59.15%)
- Value score: Not reported

### `cogs_y1_estimate_cagr4`

Four-year compound annual growth rate for consensus cost of goods sold estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4381 (43.81%)
- Value score: Not reported

### `cogs_y1_estimate_change_3m`

Change in consensus cost of goods sold estimate for year one over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7021 (70.21%)
- Value score: Not reported

### `cogs_y2_estimate_change_3m`

Change in consensus cost of goods sold estimate for year two over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7134 (71.34%)
- Value score: Not reported

### `cogs_y2_estimate_coeff_var`

Coefficient of variation for consensus cost of goods sold estimate in year two.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5943 (59.43%)
- Value score: Not reported

### `consensus_current_fiscal_year_interest_expense`

Consensus mean estimate for interest expense in the current fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8425 (84.25%)
- Value score: Not reported

### `consensus_next_fiscal_year_interest_expense`

Consensus mean estimate for interest expense in the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.885 (88.50%)
- Value score: Not reported

### `current_assets_actual_q1_qoq_growth`

Quarter-over-quarter growth in actual reported current assets for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4606 (46.06%)
- Value score: Not reported

### `current_assets_actual_q1_yoy_growth`

Year-over-year growth in actual reported current assets for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3651 (36.51%)
- Value score: Not reported

### `current_assets_estimate_cagr4y_year1`

Compound annual growth rate of current assets estimates over the last 4 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.411 (41.10%)
- Value score: Not reported

### `current_assets_estimate_q1_change_1mo`

Change in the first quarter's current assets estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5114 (51.14%)
- Value score: Not reported

### `current_assets_estimate_revision_magnitude`

Magnitude of recent analyst revisions to current assets estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.714 (71.40%)
- Value score: Not reported

### `current_assets_estimate_surprise_difference`

Difference between actual and consensus current assets estimate (surprise).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.4506 (45.06%)
- Value score: Not reported

### `current_assets_estimate_year1_asymmetry`

Asymmetry (skewness) of analyst current assets estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4984 (49.84%)
- Value score: Not reported

### `current_assets_estimate_year1_change_3mo`

Change in the next fiscal year's current assets estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.714 (71.40%)
- Value score: Not reported

### `current_assets_estimate_year1_skewness`

Skewness of analyst current assets estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7212 (72.12%)
- Value score: Not reported

### `dividend_actual_q1_qoq_growth`

Quarter-over-quarter growth in actual reported dividend per share for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3799 (37.99%)
- Value score: Not reported

### `dividend_actual_q1_yoy_growth`

Year-over-year growth in actual reported dividend per share for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3314 (33.14%)
- Value score: Not reported

### `dividend_estimate_cagr2y_year1`

Compound annual growth rate of dividend per share estimates over the last 2 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4464 (44.64%)
- Value score: Not reported

### `dividend_estimate_cagr3y_year1`

Compound annual growth rate of dividend per share estimates over the last 3 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4224 (42.24%)
- Value score: Not reported

### `dividend_estimate_cagr4y_year1`

Compound annual growth rate of dividend per share estimates over the last 4 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.399 (39.90%)
- Value score: Not reported

### `dividend_estimate_cagr5y_year1`

Compound annual growth rate of dividend per share estimates over the last 5 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3763 (37.63%)
- Value score: Not reported

### `dividend_estimate_q1_change_1mo`

Change in the first quarter's dividend per share estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4094 (40.94%)
- Value score: Not reported

### `dividend_estimate_q1_qoq_growth`

Quarter-over-quarter growth in dividend per share estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3945 (39.45%)
- Value score: Not reported

### `dividend_estimate_q1_sequential_growth`

Sequential quarter-over-quarter growth in dividend per share estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3243 (32.43%)
- Value score: Not reported

### `dividend_estimate_q1_skewness`

Skewness of analyst dividend per share estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4124 (41.24%)
- Value score: Not reported

### `dividend_estimate_q1_yoy_growth`

Year-over-year growth rate in dividend per share estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3448 (34.48%)
- Value score: Not reported

### `dividend_estimate_q2_asymmetry`

Asymmetry (skewness) of analyst dividend per share estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.256 (25.60%)
- Value score: Not reported

### `dividend_estimate_q2_coeff_var`

Coefficient of variation for analyst dividend per share estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.256 (25.60%)
- Value score: Not reported

### `dividend_estimate_q2_qoq_growth`

Quarter-over-quarter growth in dividend per share estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4124 (41.24%)
- Value score: Not reported

### `dividend_estimate_q2_skewness`

Skewness of analyst dividend per share estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4129 (41.29%)
- Value score: Not reported

### `dividend_estimate_revision_magnitude`

Magnitude of recent analyst revisions to dividend per share estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4912 (49.12%)
- Value score: Not reported

### `dividend_estimate_surprise_difference`

Difference between actual and consensus dividend per share estimate (surprise).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4743 (47.43%)
- Value score: Not reported

### `dividend_estimate_surprise_stddev`

Standard deviation of the difference between actual and consensus dividend per share estimates (surprise).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4955 (49.55%)
- Value score: Not reported

### `dividend_estimate_trailing_4q_sum`

Sum of the most recent four quarters of dividend per share estimates (trailing twelve months).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4144 (41.44%)
- Value score: Not reported

### `dividend_estimate_trend_slope_1yr`

Slope of analyst consensus dividend per share estimates over the last year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.419 (41.90%)
- Value score: Not reported

### `dividend_estimate_trend_slope_2yr`

Slope of analyst consensus dividend per share estimates over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3604 (36.04%)
- Value score: Not reported

### `dividend_estimate_trend_slope_3yr`

Slope of analyst consensus dividend per share estimates over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3554 (35.54%)
- Value score: Not reported

### `dividend_estimate_trend_slope_4yr`

Slope of analyst consensus dividend per share estimates over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3105 (31.05%)
- Value score: Not reported

### `dividend_estimate_volatility_adj_2yr`

Volatility of dividend per share estimates over the past 2 years, adjusted for scale or outliers.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2785 (27.85%)
- Value score: Not reported

### `dividend_estimate_volatility_adj_3yr`

Volatility of dividend per share estimates over the past 3 years, adjusted for outliers.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2599 (25.99%)
- Value score: Not reported

### `dividend_estimate_year1_asymmetry`

Asymmetry (skewness) of analyst dividend per share estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3858 (38.58%)
- Value score: Not reported

### `dividend_estimate_year1_change_3mo`

Change in the next fiscal year's dividend per share estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4913 (49.13%)
- Value score: Not reported

### `dividend_estimate_year1_coeff_var`

Coefficient of variation for analyst dividend per share estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3858 (38.58%)
- Value score: Not reported

### `dividend_estimate_year1_consensus`

Consensus analyst estimate for dividend per share in the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.469 (46.90%)
- Value score: Not reported

### `dividend_estimate_year1_skewness`

Skewness of analyst dividend per share estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4939 (49.39%)
- Value score: Not reported

### `dividend_estimate_year2_change_3mo`

Change in the second forecast year's dividend per share estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4938 (49.38%)
- Value score: Not reported

### `dividend_estimate_year2_coeff_var`

Coefficient of variation for analyst dividend per share estimates for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4072 (40.72%)
- Value score: Not reported

### `dividend_estimate_year2_consensus`

Consensus analyst estimate for dividend per share in the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4939 (49.39%)
- Value score: Not reported

### `ebitda_actual_q1_qoq_growth`

Quarter-over-quarter growth in reported EBITDA for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7596 (75.96%)
- Value score: Not reported

### `ebitda_actual_q1_yoy_growth`

Year-over-year growth in reported EBITDA for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6973 (69.73%)
- Value score: Not reported

### `ebitda_estimate_revision_magnitude`

Magnitude of recent revisions in consensus EBITDA estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8572 (85.72%)
- Value score: Not reported

### `ebitda_estimate_surprise_diff`

Difference between actual and consensus EBITDA estimate for a given period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7286 (72.86%)
- Value score: Not reported

### `ebitda_estimate_surprise_stdev`

Standard deviation of the difference between actual and forecasted EBITDA.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7455 (74.55%)
- Value score: Not reported

### `ebitda_estimate_trailing_twelve_months`

Consensus EBITDA estimate for the trailing twelve months period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7765 (77.65%)
- Value score: Not reported

### `ebitda_estimate_trend_slope1`

Slope of the trend line for consensus EBITDA estimates over the last period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7904 (79.04%)
- Value score: Not reported

### `ebitda_estimate_trend_slope2`

Slope of the trend line for consensus EBITDA estimates over the last two periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7153 (71.53%)
- Value score: Not reported

### `ebitda_estimate_trend_slope3`

Slope of the trend line for consensus EBITDA estimates over the last three periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7153 (71.53%)
- Value score: Not reported

### `ebitda_estimate_trend_slope4`

Slope of the trend line for consensus EBITDA estimates over the last four periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6443 (64.43%)
- Value score: Not reported

### `ebitda_estimate_volatility_adj_2yr`

Volatility-adjusted measure of consensus EBITDA estimates over the past two years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6443 (64.43%)
- Value score: Not reported

### `ebitda_estimate_volatility_adj_3yr`

Volatility-adjusted measure of consensus EBITDA estimates over the past three years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5833 (58.33%)
- Value score: Not reported

### `ebitda_estimate_year1`

Consensus EBITDA estimate for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8354 (83.54%)
- Value score: Not reported

### `ebitda_estimate_year2`

Consensus EBITDA estimate for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8633 (86.33%)
- Value score: Not reported

### `ebitda_estimate_zscore`

Z-score of the consensus EBITDA estimate relative to its historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6671 (66.71%)
- Value score: Not reported

### `ebitda_q1_estimate_asymmetry`

Asymmetry measure of consensus EBITDA estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.677 (67.70%)
- Value score: Not reported

### `ebitda_q1_estimate_change_1m`

Change in consensus EBITDA estimate for the first quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7867 (78.67%)
- Value score: Not reported

### `ebitda_q1_estimate_coeff_var`

Coefficient of variation for consensus EBITDA estimate in the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.677 (67.70%)
- Value score: Not reported

### `ebitda_q1_estimate_qoq_growth`

Quarter-over-quarter growth in consensus EBITDA estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7764 (77.64%)
- Value score: Not reported

### `ebitda_q1_estimate_sequential_growth`

Sequential growth in consensus EBITDA estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6972 (69.72%)
- Value score: Not reported

### `ebitda_q1_estimate_skewness`

Skewness of the distribution of consensus EBITDA estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7903 (79.03%)
- Value score: Not reported

### `ebitda_q1_estimate_yoy_growth`

Year-over-year growth in consensus EBITDA estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7152 (71.52%)
- Value score: Not reported

### `ebitda_q2_estimate_asymmetry`

Asymmetry measure of consensus EBITDA estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6704 (67.04%)
- Value score: Not reported

### `ebitda_q2_estimate_coeff_var`

Coefficient of variation for consensus EBITDA estimate in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6704 (67.04%)
- Value score: Not reported

### `ebitda_q2_estimate_qoq_growth`

Quarter-over-quarter growth in consensus EBITDA estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.7903 (79.03%)
- Value score: Not reported

### `ebitda_q2_estimate_skewness`

Skewness of the distribution of consensus EBITDA estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7903 (79.03%)
- Value score: Not reported

### `ebitda_y1_estimate_asymmetry`

Asymmetry measure of consensus EBITDA estimates for year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7503 (75.03%)
- Value score: Not reported

### `ebitda_y1_estimate_cagr2`

Two-year compound annual growth rate for consensus EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7759 (77.59%)
- Value score: Not reported

### `ebitda_y1_estimate_cagr3`

Three-year compound annual growth rate for consensus EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7172 (71.72%)
- Value score: Not reported

### `ebitda_y1_estimate_cagr4`

Four-year compound annual growth rate for consensus EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6616 (66.16%)
- Value score: Not reported

### `ebitda_y1_estimate_cagr5`

Five-year compound annual growth rate for consensus EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6088 (60.88%)
- Value score: Not reported

### `ebitda_y1_estimate_change_3m`

Change in consensus EBITDA estimate for year one over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8572 (85.72%)
- Value score: Not reported

### `ebitda_y1_estimate_coeff_var`

Coefficient of variation for consensus EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7503 (75.03%)
- Value score: Not reported

### `ebitda_y1_estimate_skewness`

Skewness of the distribution of consensus EBITDA estimates for year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8633 (86.33%)
- Value score: Not reported

### `ebitda_y2_estimate_change_3m`

Change in consensus EBITDA estimate for year two over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8572 (85.72%)
- Value score: Not reported

### `ebitda_y2_estimate_coeff_var`

Coefficient of variation for consensus EBITDA estimate in year two.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7535 (75.35%)
- Value score: Not reported

### `ebitdarep_actual_q1_qoq_growth`

Quarter-over-quarter growth in reported EBITDA for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.479 (47.90%)
- Value score: Not reported

### `ebitdarep_actual_q1_yoy_growth`

Year-over-year growth in reported EBITDA for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3843 (38.43%)
- Value score: Not reported

### `ebitdarep_estimate_revision_magnitude`

Magnitude of recent revisions in consensus reported EBITDA estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6639 (66.39%)
- Value score: Not reported

### `ebitdarep_estimate_surprise_diff`

Difference between actual and consensus reported EBITDA estimate for a given period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4595 (45.95%)
- Value score: Not reported

### `ebitdarep_estimate_surprise_stdev`

Standard deviation of the difference between actual and forecasted reported EBITDA.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4687 (46.87%)
- Value score: Not reported

### `ebitdarep_estimate_trailing_twelve_months`

Consensus reported EBITDA estimate for the trailing twelve months period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5074 (50.74%)
- Value score: Not reported

### `ebitdarep_estimate_trend_slope1`

Slope of the trend line for consensus reported EBITDA estimates over the last period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5282 (52.82%)
- Value score: Not reported

### `ebitdarep_estimate_trend_slope2`

Slope of the trend line for consensus reported EBITDA estimates over the last two periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4118 (41.18%)
- Value score: Not reported

### `ebitdarep_estimate_trend_slope3`

Slope of the trend line for consensus reported EBITDA estimates over the last three periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4118 (41.18%)
- Value score: Not reported

### `ebitdarep_estimate_trend_slope4`

Slope of the trend line for consensus reported EBITDA estimates over the last four periods.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3172 (31.72%)
- Value score: Not reported

### `ebitdarep_estimate_volatility_adj_2yr`

Volatility-adjusted measure of consensus reported EBITDA estimates over the past two years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3171 (31.71%)
- Value score: Not reported

### `ebitdarep_estimate_volatility_adj_3yr`

Volatility-adjusted measure of consensus reported EBITDA estimates over the past three years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2567 (25.67%)
- Value score: Not reported

### `ebitdarep_estimate_year1`

Consensus reported EBITDA estimate for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6378 (63.78%)
- Value score: Not reported

### `ebitdarep_estimate_year2`

Consensus reported EBITDA estimate for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6752 (67.52%)
- Value score: Not reported

### `ebitdarep_estimate_zscore`

Z-score of the consensus reported EBITDA estimate relative to its historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2641 (26.41%)
- Value score: Not reported

### `ebitdarep_q1_estimate_asymmetry`

Asymmetry measure of consensus reported EBITDA estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.278 (27.80%)
- Value score: Not reported

### `ebitdarep_q1_estimate_change_1m`

Change in consensus reported EBITDA estimate for the first quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5187 (51.87%)
- Value score: Not reported

### `ebitdarep_q1_estimate_coeff_var`

Coefficient of variation for consensus reported EBITDA estimate in the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.278 (27.80%)
- Value score: Not reported

### `ebitdarep_q1_estimate_qoq_growth`

Quarter-over-quarter growth in consensus reported EBITDA estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5073 (50.73%)
- Value score: Not reported

### `ebitdarep_q1_estimate_sequential_growth`

Sequential growth in consensus reported EBITDA estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3843 (38.43%)
- Value score: Not reported

### `ebitdarep_q1_estimate_skewness`

Skewness of the distribution of consensus reported EBITDA estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5282 (52.82%)
- Value score: Not reported

### `ebitdarep_q1_estimate_yoy_growth`

Year-over-year growth in consensus reported EBITDA estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4118 (41.18%)
- Value score: Not reported

### `ebitdarep_q2_estimate_asymmetry`

Asymmetry measure of consensus reported EBITDA estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2677 (26.77%)
- Value score: Not reported

### `ebitdarep_q2_estimate_coeff_var`

Coefficient of variation for consensus reported EBITDA estimate in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2677 (26.77%)
- Value score: Not reported

### `ebitdarep_q2_estimate_qoq_growth`

Quarter-over-quarter growth in consensus reported EBITDA estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5282 (52.82%)
- Value score: Not reported

### `ebitdarep_q2_estimate_skewness`

Skewness of the distribution of consensus reported EBITDA estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5282 (52.82%)
- Value score: Not reported

### `ebitdarep_y1_estimate_asymmetry`

Asymmetry measure of consensus reported EBITDA estimates for year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4111 (41.11%)
- Value score: Not reported

### `ebitdarep_y1_estimate_cagr2`

Two-year compound annual growth rate for consensus reported EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5523 (55.23%)
- Value score: Not reported

### `ebitdarep_y1_estimate_cagr3`

Three-year compound annual growth rate for consensus reported EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4683 (46.83%)
- Value score: Not reported

### `ebitdarep_y1_estimate_cagr4`

Four-year compound annual growth rate for consensus reported EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4062 (40.62%)
- Value score: Not reported

### `ebitdarep_y1_estimate_cagr5`

Five-year compound annual growth rate for consensus reported EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3409 (34.09%)
- Value score: Not reported

### `ebitdarep_y1_estimate_change_3m`

Change in consensus reported EBITDA estimate for year one over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6639 (66.39%)
- Value score: Not reported

### `ebitdarep_y1_estimate_coeff_var`

Coefficient of variation for consensus reported EBITDA estimate in year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4111 (41.11%)
- Value score: Not reported

### `ebitdarep_y1_estimate_skewness`

Skewness of the distribution of consensus reported EBITDA estimates for year one.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6752 (67.52%)
- Value score: Not reported

### `ebitdarep_y2_estimate_change_3m`

Change in consensus reported EBITDA estimate for year two over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6638 (66.38%)
- Value score: Not reported

### `ebitdarep_y2_estimate_coeff_var`

Coefficient of variation for consensus reported EBITDA estimate in year two.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4113 (41.13%)
- Value score: Not reported

### `eps_actual_q1_qoq_growth`

Actual reported Q1 EPS growth quarter over quarter

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9131 (91.31%)
- Value score: Not reported

### `eps_actual_q1_yoy_growth`

Actual EPS growth for fiscal Q1, year-over-year

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8605 (86.05%)
- Value score: Not reported

### `eps_estimate_trend_slope_1yr`

Slope of the 1-year consensus EPS forecast time series (quarterly)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9302 (93.02%)
- Value score: Not reported

### `eps_estimate_trend_slope_2yr`

Slope of the combined consensus forecast and actual EPS series (quarterly)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.878 (87.80%)
- Value score: Not reported

### `eps_estimate_trend_slope_3yr`

Slope of the current actual EPS series over the past year (quarterly)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.878 (87.80%)
- Value score: Not reported

### `eps_estimate_trend_slope_4yr`

Slope of the current actual 2-year EPS series (quarterly)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8122 (81.22%)
- Value score: Not reported

### `eps_estimate_volatility_adj_2yr`

Volatility-adjusted 2-year projected EPS growth

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8121 (81.21%)
- Value score: Not reported

### `eps_estimate_volatility_adj_3yr`

Volatility of consensus EPS estimates over the past 3 years, adjusted for scale.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7508 (75.08%)
- Value score: Not reported

### `eps_estimate_zscore`

Standardized EPS surprise z-score for Q1

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8775 (87.75%)
- Value score: Not reported

### `eps_q1_estimate_asymmetry`

Asymmetry of the distribution of consensus Q1 EPS estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `eps_q1_estimate_change_1mo`

Change in consensus EPS forecast for fiscal Q1 over the past 1 month

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9283 (92.83%)
- Value score: Not reported

### `eps_q1_estimate_coeff_var`

Coefficient of variation of Q1 EPS consensus estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `eps_q1_estimate_qoq_growth`

Forecast Q1 EPS growth quarter over quarter

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9243 (92.43%)
- Value score: Not reported

### `eps_q1_estimate_sequential`

Difference between sequentially forecast and actual EPS growth for Q1

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8564 (85.64%)
- Value score: Not reported

### `eps_q1_estimate_skewness`

Pearson skewness of the Q1 EPS forecast distribution

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9301 (93.01%)
- Value score: Not reported

### `eps_q1_estimate_yoy_growth`

Forecast Q1 EPS growth year over year

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8772 (87.72%)
- Value score: Not reported

### `eps_q2_estimate_asymmetry`

Asymmetry measure of the distribution of Q2 EPS forecasts

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8779 (87.79%)
- Value score: Not reported

### `eps_q2_estimate_coeff_var`

Coefficient of variation (std/mean) of Q2 EPS estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8779 (87.79%)
- Value score: Not reported

### `eps_q2_estimate_qoq_growth`

Forecast Q2 EPS growth quarter over quarter

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.93 (93.00%)
- Value score: Not reported

### `eps_q2_estimate_skewness`

Pearson's skewness of the forecast Q2 EPS estimate distribution

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.93 (93.00%)
- Value score: Not reported

### `eps_revision_magnitude`

Scaled magnitude of revisions to FY1 EPS (Street revision magnitude)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9477 (94.77%)
- Value score: Not reported

### `eps_surprise_mean_diff`

Difference in EPS surprise between Q1 and Q2 (Q1 minus Q2)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9058 (90.58%)
- Value score: Not reported

### `eps_surprise_stddev`

Standard deviation of EPS surprises

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `eps_trailing_4q_estimate`

Forecast trailing-twelve-month EPS growth

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.925 (92.50%)
- Value score: Not reported

### `eps_y1_cagr_2yr`

Forecast FY1 EPS growth CAGR over 2 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8735 (87.35%)
- Value score: Not reported

### `eps_y1_cagr_3yr`

Forecast FY1 EPS growth CAGR over 3 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.815 (81.50%)
- Value score: Not reported

### `eps_y1_cagr_4yr`

Forecast FY1 EPS growth CAGR over 4 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7582 (75.82%)
- Value score: Not reported

### `eps_y1_cagr_5yr`

Forecast FY1 EPS growth CAGR over 5 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7036 (70.36%)
- Value score: Not reported

### `eps_y1_consensus_value`

Forecast FY1 EPS growth rate

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9307 (93.07%)
- Value score: Not reported

### `eps_y1_estimate_asymmetry`

Asymmetry measure of the distribution of FY1 EPS forecasts

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9087 (90.87%)
- Value score: Not reported

### `eps_y1_estimate_change_3mo`

Change in consensus FY1 EPS forecast over the past 3 months

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9477 (94.77%)
- Value score: Not reported

### `eps_y1_estimate_coeff_var`

Coefficient of variation (std/mean) of consensus FY1 EPS estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9087 (90.87%)
- Value score: Not reported

### `eps_y1_estimate_skewness`

Pearson skewness of the FY1 EPS forecast distribution

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9521 (95.21%)
- Value score: Not reported

### `eps_y2_consensus_value`

Forecast FY2 EPS growth rate

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9521 (95.21%)
- Value score: Not reported

### `eps_y2_estimate_change_3mo`

Change in consensus FY2 EPS forecast over the past 3 months

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9477 (94.77%)
- Value score: Not reported

### `eps_y2_estimate_coeff_var`

Coefficient of variation (std/mean) of FY2 EPS estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `est_q1_asymmetry_eps`

Asymmetry measure of EPS estimates for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8301 (83.01%)
- Value score: Not reported

### `est_q1_asymmetry_gross_income`

Asymmetry measure of gross income estimates for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5074 (50.74%)
- Value score: Not reported

### `est_q1_asymmetry_profit`

Asymmetry measure of profit estimates for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7334 (73.34%)
- Value score: Not reported

### `est_q1_change_1mo_gross_income`

Change in gross income estimate for the most recent quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6102 (61.02%)
- Value score: Not reported

### `est_q1_change_1mo_profit`

Change in profit estimate for the most recent quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8621 (86.21%)
- Value score: Not reported

### `est_q1_coeff_var_cogs`

Coefficient of variation for first quarter cost of goods sold estimates, measuring forecast dispersion.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5252 (52.52%)
- Value score: Not reported

### `est_q1_coeff_var_gross_income`

Coefficient of variation for gross income estimates in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5074 (50.74%)
- Value score: Not reported

### `est_q1_coeff_var_profit`

Coefficient of variation for profit estimates in the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7334 (73.34%)
- Value score: Not reported

### `est_q1_qoq_eps`

Quarter-over-quarter change in EPS estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9033 (90.33%)
- Value score: Not reported

### `est_q1_qoq_gross_income`

Quarter-over-quarter change in gross income estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6033 (60.33%)
- Value score: Not reported

### `est_q1_qoq_profit`

Quarter-over-quarter change in profit estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `est_q1_sequential_cogs`

Sequential quarter-over-quarter change in cost of goods sold estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5113 (51.13%)
- Value score: Not reported

### `est_q1_sequential_eps`

Sequential change in EPS estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8217 (82.17%)
- Value score: Not reported

### `est_q1_sequential_gross_income`

Sequential change in gross income estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5181 (51.81%)
- Value score: Not reported

### `est_q1_sequential_profit`

Sequential change in profit estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7575 (75.75%)
- Value score: Not reported

### `est_q1_skewness_cogs`

Skewness of first quarter cost of goods sold estimates, reflecting asymmetry in analyst forecasts.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6242 (62.42%)
- Value score: Not reported

### `est_q1_skewness_eps`

Skewness of EPS estimates for the most recent quarter, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9099 (90.99%)
- Value score: Not reported

### `est_q1_skewness_gross_income`

Skewness of gross income estimates for the most recent quarter, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6134 (61.34%)
- Value score: Not reported

### `est_q1_skewness_profit`

Skewness of profit estimates for the most recent quarter, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8661 (86.61%)
- Value score: Not reported

### `est_q1_yoy_eps_growth`

Year-over-year growth rate in EPS estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8446 (84.46%)
- Value score: Not reported

### `est_q1_yoy_gross_income_growth`

Year-over-year growth rate in gross income estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.538 (53.80%)
- Value score: Not reported

### `est_q1_yoy_growth_cogs`

Year-over-year growth rate in first quarter cost of goods sold estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5402 (54.02%)
- Value score: Not reported

### `est_q1_yoy_profit_growth`

Year-over-year growth rate in profit estimate for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7788 (77.88%)
- Value score: Not reported

### `est_q2_asymmetry_cogs`

Asymmetry measure for second quarter cost of goods sold estimates, indicating distribution skew.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.52 (52.00%)
- Value score: Not reported

### `est_q2_asymmetry_eps`

Asymmetry measure of EPS estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.821 (82.10%)
- Value score: Not reported

### `est_q2_asymmetry_gross_income`

Asymmetry measure of gross income estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5019 (50.19%)
- Value score: Not reported

### `est_q2_asymmetry_profit`

Asymmetry measure of profit estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7229 (72.29%)
- Value score: Not reported

### `est_q2_coeff_var_cogs`

Coefficient of variation for second quarter cost of goods sold estimates, indicating forecast uncertainty.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.52 (52.00%)
- Value score: Not reported

### `est_q2_coeff_var_eps`

Coefficient of variation for EPS estimates in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.821 (82.10%)
- Value score: Not reported

### `est_q2_coeff_var_gross_income`

Coefficient of variation for gross income estimates in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5019 (50.19%)
- Value score: Not reported

### `est_q2_coeff_var_profit`

Coefficient of variation for profit estimates in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7229 (72.29%)
- Value score: Not reported

### `est_q2_qoq_eps`

Quarter-over-quarter change in EPS estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `est_q2_qoq_gross_income`

Quarter-over-quarter change in gross income estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.6134 (61.34%)
- Value score: Not reported

### `est_q2_qoq_profit`

Quarter-over-quarter change in profit estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8661 (86.61%)
- Value score: Not reported

### `est_q2_skewness_gross_income`

Skewness of gross income estimates for the second quarter, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.614 (61.40%)
- Value score: Not reported

### `est_q2_skewness_profit`

Skewness of profit estimates for the second quarter, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8661 (86.61%)
- Value score: Not reported

### `est_qttm_eps`

Trailing twelve month EPS estimate based on quarterly data.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9041 (90.41%)
- Value score: Not reported

### `est_qttm_gross_income`

Trailing twelve month gross income estimate based on quarterly data.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6085 (60.85%)
- Value score: Not reported

### `est_qttm_profit`

Trailing twelve month profit estimate based on quarterly data.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `est_revision_magnitude_eps`

Magnitude of recent revisions in EPS estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9378 (93.78%)
- Value score: Not reported

### `est_revision_magnitude_gross_income`

Magnitude of recent revisions in gross income estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7144 (71.44%)
- Value score: Not reported

### `est_revision_magnitude_profit`

Magnitude of recent revisions in profit estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9158 (91.58%)
- Value score: Not reported

### `est_slope_1yr_gross_income`

Slope of gross income estimates over the last year, indicating short-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6159 (61.59%)
- Value score: Not reported

### `est_slope_1yr_profit`

Slope of profit estimates over the last year, indicating short-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8661 (86.61%)
- Value score: Not reported

### `est_slope_2yr_gross_income`

Slope of gross income estimates over the last 2 years, indicating recent trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.543 (54.30%)
- Value score: Not reported

### `est_slope_2yr_profit`

Slope of profit estimates over the last 2 years, indicating recent trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7788 (77.88%)
- Value score: Not reported

### `est_slope_3yr_eps`

Slope of EPS estimates over the last 3 years, showing medium-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8453 (84.53%)
- Value score: Not reported

### `est_slope_3yr_gross_income`

Slope of gross income estimates over the last 3 years, showing medium-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5409 (54.09%)
- Value score: Not reported

### `est_slope_3yr_profit`

Slope of profit estimates over the last 3 years, showing medium-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7788 (77.88%)
- Value score: Not reported

### `est_slope_4yr_eps`

Slope of EPS estimates over the last 4 years, showing long-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7723 (77.23%)
- Value score: Not reported

### `est_slope_4yr_gross_income`

Slope of gross income estimates over the last 4 years, showing long-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4547 (45.47%)
- Value score: Not reported

### `est_slope_4yr_profit`

Slope of profit estimates over the last 4 years, showing long-term trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6962 (69.62%)
- Value score: Not reported

### `est_surprise_diff_eps`

Difference between actual and estimated EPS, representing the forecast error.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8812 (88.12%)
- Value score: Not reported

### `est_surprise_diff_gross_income`

Difference between actual and estimated gross income, representing the forecast error.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5884 (58.84%)
- Value score: Not reported

### `est_surprise_diff_profit`

Difference between actual and estimated profit, representing the forecast error.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8224 (82.24%)
- Value score: Not reported

### `est_surprise_stddev_eps`

Standard deviation of EPS estimate surprises, indicating variability in forecast errors.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8852 (88.52%)
- Value score: Not reported

### `est_surprise_stddev_gross_income`

Standard deviation of gross income estimate surprises, indicating variability in forecast errors.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.594 (59.40%)
- Value score: Not reported

### `est_surprise_stddev_profit`

Standard deviation of profit estimate surprises, indicating variability in forecast errors.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8294 (82.94%)
- Value score: Not reported

### `est_trend_slope2_cogs`

Slope of the linear trend over two periods for cost of goods sold estimates, indicating direction of change.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5515 (55.15%)
- Value score: Not reported

### `est_volatility_adj2yr_cogs`

Two-year volatility-adjusted measure for cost of goods sold estimates, reflecting normalized forecast variability.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4659 (46.59%)
- Value score: Not reported

### `est_volatility_adj_2yr_eps`

Volatility of EPS estimates adjusted over a 2-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7723 (77.23%)
- Value score: Not reported

### `est_volatility_adj_2yr_gross_income`

Volatility of gross income estimates adjusted over a 2-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4547 (45.47%)
- Value score: Not reported

### `est_volatility_adj_2yr_profit`

Volatility of profit estimates adjusted over a 2-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6962 (69.62%)
- Value score: Not reported

### `est_volatility_adj_3yr_eps`

Volatility of EPS estimates adjusted over a 3-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7068 (70.68%)
- Value score: Not reported

### `est_volatility_adj_3yr_gross_income`

Volatility of gross income estimates adjusted over a 3-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.409 (40.90%)
- Value score: Not reported

### `est_volatility_adj_3yr_profit`

Volatility of profit estimates adjusted over a 3-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6246 (62.46%)
- Value score: Not reported

### `est_y1_asymmetry_eps`

Asymmetry measure of year 1 EPS estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8676 (86.76%)
- Value score: Not reported

### `est_y1_asymmetry_gross_income`

Asymmetry measure of year 1 gross income estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5678 (56.78%)
- Value score: Not reported

### `est_y1_asymmetry_profit`

Asymmetry measure of year 1 profit estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7903 (79.03%)
- Value score: Not reported

### `est_y1_cagr3yr_cogs`

Three-year compound annual growth rate for next fiscal year cost of goods sold estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5237 (52.37%)
- Value score: Not reported

### `est_y1_cagr5yr_cogs`

Five-year compound annual growth rate for next fiscal year cost of goods sold estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3932 (39.32%)
- Value score: Not reported

### `est_y1_cagr_2yr_eps`

Compound annual growth rate of year 1 EPS estimate over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8595 (85.95%)
- Value score: Not reported

### `est_y1_cagr_2yr_gross_income`

Compound annual growth rate of year 1 gross income estimate over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6194 (61.94%)
- Value score: Not reported

### `est_y1_cagr_2yr_profit`

Compound annual growth rate of year 1 profit estimate over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8314 (83.14%)
- Value score: Not reported

### `est_y1_cagr_3yr_eps`

Compound annual growth rate of year 1 EPS estimate over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7991 (79.91%)
- Value score: Not reported

### `est_y1_cagr_3yr_gross_income`

Compound annual growth rate of year 1 gross income estimate over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5369 (53.69%)
- Value score: Not reported

### `est_y1_cagr_3yr_profit`

Compound annual growth rate of year 1 profit estimate over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7667 (76.67%)
- Value score: Not reported

### `est_y1_cagr_4yr_eps`

Compound annual growth rate of year 1 EPS estimate over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7411 (74.11%)
- Value score: Not reported

### `est_y1_cagr_4yr_gross_income`

Compound annual growth rate of year 1 gross income estimate over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.449 (44.90%)
- Value score: Not reported

### `est_y1_cagr_4yr_profit`

Compound annual growth rate of year 1 profit estimate over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7045 (70.45%)
- Value score: Not reported

### `est_y1_cagr_5yr_eps`

Compound annual growth rate of year 1 EPS estimate over the last 5 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6855 (68.55%)
- Value score: Not reported

### `est_y1_cagr_5yr_gross_income`

Compound annual growth rate of year 1 gross income estimate over the last 5 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4048 (40.48%)
- Value score: Not reported

### `est_y1_cagr_5yr_profit`

Compound annual growth rate of year 1 profit estimate over the last 5 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6439 (64.39%)
- Value score: Not reported

### `est_y1_change_3mo_eps`

Change in year 1 EPS estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9378 (93.78%)
- Value score: Not reported

### `est_y1_change_3mo_gross_income`

Change in year 1 gross income estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.715 (71.50%)
- Value score: Not reported

### `est_y1_change_3mo_profit`

Change in year 1 profit estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9158 (91.58%)
- Value score: Not reported

### `est_y1_coeff_var_cogs`

Coefficient of variation for next fiscal year cost of goods sold estimates, measuring relative dispersion.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5851 (58.51%)
- Value score: Not reported

### `est_y1_coeff_var_gross_income`

Coefficient of variation for year 1 gross income estimates, measuring relative dispersion.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5678 (56.78%)
- Value score: Not reported

### `est_y1_coeff_var_profit`

Coefficient of variation for year 1 profit estimates, measuring relative dispersion.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7903 (79.03%)
- Value score: Not reported

### `est_y1_eps`

Consensus EPS estimate for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9191 (91.91%)
- Value score: Not reported

### `est_y1_gross_income`

Consensus gross income estimate for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6919 (69.19%)
- Value score: Not reported

### `est_y1_profit`

Consensus profit estimate for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8954 (89.54%)
- Value score: Not reported

### `est_y1_skewness_cogs`

Skewness of next fiscal year cost of goods sold estimates, reflecting asymmetry in analyst forecasts.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7062 (70.62%)
- Value score: Not reported

### `est_y1_skewness_eps`

Skewness of year 1 EPS estimates, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9432 (94.32%)
- Value score: Not reported

### `est_y1_skewness_gross_income`

Skewness of year 1 gross income estimates, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.721 (72.10%)
- Value score: Not reported

### `est_y1_skewness_profit`

Skewness of year 1 profit estimates, indicating asymmetry in forecast distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9226 (92.26%)
- Value score: Not reported

### `est_y2_change_3mo_eps`

Change in year 2 EPS estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9378 (93.78%)
- Value score: Not reported

### `est_y2_change_3mo_gross_income`

Change in year 2 gross income estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7188 (71.88%)
- Value score: Not reported

### `est_y2_change_3mo_profit`

Change in year 2 profit estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9158 (91.58%)
- Value score: Not reported

### `est_y2_coeff_var_gross_income`

Coefficient of variation for year 2 gross income estimates, measuring relative dispersion.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5694 (56.94%)
- Value score: Not reported

### `est_y2_coeff_var_profit`

Coefficient of variation for year 2 profit estimates, measuring relative dispersion.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7936 (79.36%)
- Value score: Not reported

### `est_y2_eps`

Consensus EPS estimate for the second fiscal year ahead.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9432 (94.32%)
- Value score: Not reported

### `est_y2_gross_income`

Consensus gross income estimate for the second fiscal year ahead.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.721 (72.10%)
- Value score: Not reported

### `est_y2_profit`

Consensus profit estimate for the second fiscal year ahead.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9226 (92.26%)
- Value score: Not reported

### `est_zscore_cogs`

Z-score of cost of goods sold estimate, indicating how far the value is from the mean in standard deviations.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5191 (51.91%)
- Value score: Not reported

### `est_zscore_gross_income`

Z-score of gross income estimate, showing how far the estimate is from the mean in standard deviations.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5024 (50.24%)
- Value score: Not reported

### `est_zscore_profit`

Z-score of profit estimate, showing how far the estimate is from the mean in standard deviations.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7245 (72.45%)
- Value score: Not reported

### `estimate_q1_asymmetry_cash_invest`

Asymmetry measure for Q1 cash flow from investing activities estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2558 (25.58%)
- Value score: Not reported

### `estimate_q1_asymmetry_cashflow_per_share`

Asymmetry (skewness) of cash flow per share estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2931 (29.31%)
- Value score: Not reported

### `estimate_q1_asymmetry_currassets`

Asymmetry measure of analyst estimates for current assets in the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2681 (26.81%)
- Value score: Not reported

### `estimate_q1_asymmetry_depr_amort`

Asymmetry measure for Q1 depreciation and amortization estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5975 (59.75%)
- Value score: Not reported

### `estimate_q1_asymmetry_ebit`

Asymmetry measure of analyst estimates for EBIT in the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7868 (78.68%)
- Value score: Not reported

### `estimate_q1_asymmetry_free_cash_flow`

Asymmetry (skewness) of free cash flow estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2937 (29.37%)
- Value score: Not reported

### `estimate_q1_asymmetry_mktblsec`

Asymmetry measure of analyst estimates for marketable securities in the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4089 (40.89%)
- Value score: Not reported

### `estimate_q1_change_1mo_cash_invest`

Change in Q1 cash flow from investing activities estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5152 (51.52%)
- Value score: Not reported

### `estimate_q1_change_1mo_cashflow_per_share`

Change in first quarter cash flow per share estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.546 (54.60%)
- Value score: Not reported

### `estimate_q1_change_1mo_depr_amort`

Change in Q1 depreciation and amortization estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7603 (76.03%)
- Value score: Not reported

### `estimate_q1_change_1mo_ebit`

One-month change in first quarter EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8934 (89.34%)
- Value score: Not reported

### `estimate_q1_change_1mo_eps_reported`

Change in Q1 reported EPS estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9073 (90.73%)
- Value score: Not reported

### `estimate_q1_change_1mo_free_cash_flow`

Change in first quarter free cash flow estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.506 (50.60%)
- Value score: Not reported

### `estimate_q1_change_1mo_mktblsec`

One-month change in first quarter marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6771 (67.71%)
- Value score: Not reported

### `estimate_q1_change_1mo_operating_cashflow`

Change in first quarter operating cash flow estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5907 (59.07%)
- Value score: Not reported

### `estimate_q1_coeff_var_cashflow_per_share`

Coefficient of variation for cash flow per share estimates in the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2931 (29.31%)
- Value score: Not reported

### `estimate_q1_coeff_var_free_cash_flow`

Coefficient of variation for free cash flow estimates in the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2937 (29.37%)
- Value score: Not reported

### `estimate_q1_coeffvar_cash_invest`

Coefficient of variation for Q1 cash flow from investing activities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2558 (25.58%)
- Value score: Not reported

### `estimate_q1_coeffvar_currassets`

Coefficient of variation for first quarter current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2681 (26.81%)
- Value score: Not reported

### `estimate_q1_coeffvar_depr_amort`

Coefficient of variation for Q1 depreciation and amortization estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5975 (59.75%)
- Value score: Not reported

### `estimate_q1_coeffvar_ebit`

Coefficient of variation for first quarter EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7868 (78.68%)
- Value score: Not reported

### `estimate_q1_coeffvar_eps_reported`

Coefficient of variation for Q1 reported EPS estimates, measuring relative dispersion.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8301 (83.01%)
- Value score: Not reported

### `estimate_q1_coeffvar_mktblsec`

Coefficient of variation for first quarter marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4089 (40.89%)
- Value score: Not reported

### `estimate_q1_qoq_book_value_ps`

Quarter-over-quarter change in Q1 book value per share estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5357 (53.57%)
- Value score: Not reported

### `estimate_q1_qoq_cash_invest`

Quarter-over-quarter change in Q1 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5054 (50.54%)
- Value score: Not reported

### `estimate_q1_qoq_change_currassets`

Quarter-over-quarter change in current assets estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4965 (49.65%)
- Value score: Not reported

### `estimate_q1_qoq_change_ebit`

Quarter-over-quarter change in EBIT estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8876 (88.76%)
- Value score: Not reported

### `estimate_q1_qoq_change_mktblsec`

Quarter-over-quarter change in marketable securities estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6637 (66.37%)
- Value score: Not reported

### `estimate_q1_qoq_depr_amort`

Quarter-over-quarter change in Q1 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7607 (76.07%)
- Value score: Not reported

### `estimate_q1_quarterly_change_cashflow_per_share`

Quarter-over-quarter change in cash flow per share estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5498 (54.98%)
- Value score: Not reported

### `estimate_q1_quarterly_change_free_cash_flow`

Quarter-over-quarter change in free cash flow estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4946 (49.46%)
- Value score: Not reported

### `estimate_q1_quarterly_change_operating_cashflow`

Quarter-over-quarter change in operating cash flow estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5796 (57.96%)
- Value score: Not reported

### `estimate_q1_sequential_book_value_ps`

Sequential change in Q1 book value per share estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4327 (43.27%)
- Value score: Not reported

### `estimate_q1_sequential_cash_invest`

Sequential change in Q1 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3452 (34.52%)
- Value score: Not reported

### `estimate_q1_sequential_change_cashflow_per_share`

Sequential change in cash flow per share estimate for the first quarter compared to the previous quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.452 (45.20%)
- Value score: Not reported

### `estimate_q1_sequential_change_free_cash_flow`

Sequential change in free cash flow estimate for the first quarter compared to the previous quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3689 (36.89%)
- Value score: Not reported

### `estimate_q1_sequential_change_gross_margin`

Sequential change in gross margin estimate for the first quarter compared to the previous quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5336 (53.36%)
- Value score: Not reported

### `estimate_q1_sequential_change_operating_cashflow`

Sequential change in operating cash flow estimate for the first quarter compared to the previous quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4337 (43.37%)
- Value score: Not reported

### `estimate_q1_sequential_currassets`

Sequential change in current assets estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3651 (36.51%)
- Value score: Not reported

### `estimate_q1_sequential_depr_amort`

Sequential change in Q1 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.635 (63.50%)
- Value score: Not reported

### `estimate_q1_sequential_ebit`

Sequential change in EBIT estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.809 (80.90%)
- Value score: Not reported

### `estimate_q1_sequential_interestexp`

Sequential change in interest expense estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6859 (68.59%)
- Value score: Not reported

### `estimate_q1_sequential_mktblsec`

Sequential change in marketable securities estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5152 (51.52%)
- Value score: Not reported

### `estimate_q1_skewness_cash_invest`

Skewness of the Q1 cash flow from investing activities estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5238 (52.38%)
- Value score: Not reported

### `estimate_q1_skewness_cashflow_per_share`

Skewness of cash flow per share estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5503 (55.03%)
- Value score: Not reported

### `estimate_q1_skewness_currassets`

Skewness of analyst estimates for current assets in the first quarter forecast.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5179 (51.79%)
- Value score: Not reported

### `estimate_q1_skewness_depr_amort`

Skewness of the Q1 depreciation and amortization estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7658 (76.58%)
- Value score: Not reported

### `estimate_q1_skewness_ebit`

Skewness of analyst estimates for EBIT in the first quarter forecast.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8964 (89.64%)
- Value score: Not reported

### `estimate_q1_skewness_free_cash_flow`

Skewness of free cash flow estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5141 (51.41%)
- Value score: Not reported

### `estimate_q1_skewness_mktblsec`

Skewness of analyst estimates for marketable securities in the first quarter forecast.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6847 (68.47%)
- Value score: Not reported

### `estimate_q1_skewness_operating_cashflow`

Skewness of operating cash flow estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5987 (59.87%)
- Value score: Not reported

### `estimate_q1_yearly_growth_cashflow_per_share`

Year-over-year growth in cash flow per share estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4736 (47.36%)
- Value score: Not reported

### `estimate_q1_yearly_growth_free_cash_flow`

Year-over-year growth in free cash flow estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3938 (39.38%)
- Value score: Not reported

### `estimate_q1_yearly_growth_gross_margin`

Year-over-year growth in gross margin estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5499 (54.99%)
- Value score: Not reported

### `estimate_q1_yoy_book_value_ps`

Year-over-year change in Q1 book value per share estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4521 (45.21%)
- Value score: Not reported

### `estimate_q1_yoy_cash_invest`

Year-over-year change in Q1 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3755 (37.55%)
- Value score: Not reported

### `estimate_q1_yoy_change_currassets`

Year-over-year change in current assets estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3891 (38.91%)
- Value score: Not reported

### `estimate_q1_yoy_change_ebit`

Year-over-year change in EBIT estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.828 (82.80%)
- Value score: Not reported

### `estimate_q1_yoy_change_mktblsec`

Year-over-year change in marketable securities estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5422 (54.22%)
- Value score: Not reported

### `estimate_q1_yoy_depr_amort`

Year-over-year change in Q1 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6625 (66.25%)
- Value score: Not reported

### `estimate_q2_asymmetry_cashflow_per_share`

Asymmetry (skewness) of cash flow per share estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2864 (28.64%)
- Value score: Not reported

### `estimate_q2_asymmetry_currassets`

Asymmetry measure of analyst estimates for current assets in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2582 (25.82%)
- Value score: Not reported

### `estimate_q2_asymmetry_depr_amort`

Asymmetry measure for Q2 depreciation and amortization estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5873 (58.73%)
- Value score: Not reported

### `estimate_q2_asymmetry_ebit`

Asymmetry measure of analyst estimates for EBIT in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7796 (77.96%)
- Value score: Not reported

### `estimate_q2_asymmetry_free_cash_flow`

Asymmetry (skewness) of free cash flow estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2819 (28.19%)
- Value score: Not reported

### `estimate_q2_asymmetry_mktblsec`

Asymmetry measure of analyst estimates for marketable securities in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3955 (39.55%)
- Value score: Not reported

### `estimate_q2_coeff_var_cashflow_per_share`

Coefficient of variation for cash flow per share estimates in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2864 (28.64%)
- Value score: Not reported

### `estimate_q2_coeff_var_free_cash_flow`

Coefficient of variation for free cash flow estimates in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2819 (28.19%)
- Value score: Not reported

### `estimate_q2_coeff_var_gross_margin`

Coefficient of variation for gross margin estimates in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4864 (48.64%)
- Value score: Not reported

### `estimate_q2_coeff_var_operating_cashflow`

Coefficient of variation for operating cash flow estimates in the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3298 (32.98%)
- Value score: Not reported

### `estimate_q2_coeffvar_currassets`

Coefficient of variation for second quarter current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2582 (25.82%)
- Value score: Not reported

### `estimate_q2_coeffvar_depr_amort`

Coefficient of variation for Q2 depreciation and amortization estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5873 (58.73%)
- Value score: Not reported

### `estimate_q2_coeffvar_ebit`

Coefficient of variation for second quarter EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7796 (77.96%)
- Value score: Not reported

### `estimate_q2_coeffvar_mktblsec`

Coefficient of variation for second quarter marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3955 (39.55%)
- Value score: Not reported

### `estimate_q2_qoq_book_value_ps`

Quarter-over-quarter change in Q2 book value per share estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5542 (55.42%)
- Value score: Not reported

### `estimate_q2_qoq_cash_invest`

Quarter-over-quarter change in Q2 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5238 (52.38%)
- Value score: Not reported

### `estimate_q2_qoq_change_currassets`

Quarter-over-quarter change in current assets estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5179 (51.79%)
- Value score: Not reported

### `estimate_q2_qoq_change_ebit`

Quarter-over-quarter change in EBIT estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8964 (89.64%)
- Value score: Not reported

### `estimate_q2_qoq_change_interestexp`

Quarter-over-quarter change in interest expense estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8186 (81.86%)
- Value score: Not reported

### `estimate_q2_qoq_change_mktblsec`

Quarter-over-quarter change in marketable securities estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6847 (68.47%)
- Value score: Not reported

### `estimate_q2_qoq_depr_amort`

Quarter-over-quarter change in Q2 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7658 (76.58%)
- Value score: Not reported

### `estimate_q2_quarterly_change_cashflow_per_share`

Quarter-over-quarter change in cash flow per share estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5503 (55.03%)
- Value score: Not reported

### `estimate_q2_quarterly_change_free_cash_flow`

Quarter-over-quarter change in free cash flow estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5141 (51.41%)
- Value score: Not reported

### `estimate_q2_quarterly_change_gross_margin`

Quarter-over-quarter change in gross margin estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.6285 (62.85%)
- Value score: Not reported

### `estimate_q2_skewness_book_value_ps`

Skewness of the Q2 book value per share estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5543 (55.43%)
- Value score: Not reported

### `estimate_q2_skewness_cash_invest`

Skewness of the Q2 cash flow from investing activities estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5235 (52.35%)
- Value score: Not reported

### `estimate_q2_skewness_cashflow_per_share`

Skewness of cash flow per share estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5491 (54.91%)
- Value score: Not reported

### `estimate_q2_skewness_currassets`

Skewness of analyst estimates for current assets in the second quarter forecast.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5179 (51.79%)
- Value score: Not reported

### `estimate_q2_skewness_depr_amort`

Skewness of the Q2 depreciation and amortization estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7653 (76.53%)
- Value score: Not reported

### `estimate_q2_skewness_ebit`

Skewness of analyst estimates for EBIT in the second quarter forecast.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8964 (89.64%)
- Value score: Not reported

### `estimate_q2_skewness_eps_reported`

Skewness of the Q2 reported EPS estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9098 (90.98%)
- Value score: Not reported

### `estimate_q2_skewness_free_cash_flow`

Skewness of free cash flow estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.514 (51.40%)
- Value score: Not reported

### `estimate_q2_skewness_mktblsec`

Skewness of analyst estimates for marketable securities in the second quarter forecast.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6846 (68.46%)
- Value score: Not reported

### `estimate_qtr_trail12mo_book_value_ps`

Trailing twelve-month quarterly book value per share estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5358 (53.58%)
- Value score: Not reported

### `estimate_qtr_trail12mo_cash_invest`

Trailing twelve-month quarterly cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5063 (50.63%)
- Value score: Not reported

### `estimate_qtr_trail12mo_depr_amort`

Trailing twelve-month quarterly depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7615 (76.15%)
- Value score: Not reported

### `estimate_revision_magnitude_book_value_ps`

Magnitude of recent revisions in book value per share estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8022 (80.22%)
- Value score: Not reported

### `estimate_revision_magnitude_cash_invest`

Magnitude of recent revisions in cash flow from investing activities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7363 (73.63%)
- Value score: Not reported

### `estimate_revision_magnitude_cashflow_per_share`

Magnitude of recent revisions in cash flow per share estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7168 (71.68%)
- Value score: Not reported

### `estimate_revision_magnitude_depr_amort`

Magnitude of recent revisions in depreciation and amortization estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8576 (85.76%)
- Value score: Not reported

### `estimate_revision_magnitude_ebit`

Magnitude of recent revisions in EBIT estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9346 (93.46%)
- Value score: Not reported

### `estimate_revision_magnitude_free_cash_flow`

Magnitude of recent revisions in free cash flow estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7802 (78.02%)
- Value score: Not reported

### `estimate_revision_magnitude_gpm`

Magnitude of recent revisions in the consensus gross profit margin estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.7308 (73.08%)
- Value score: Not reported

### `estimate_revision_magnitude_mktblsec`

Magnitude of recent revisions in marketable securities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.856 (85.60%)
- Value score: Not reported

### `estimate_revision_magnitude_nprofit`

Magnitude of recent revisions in the consensus net profit estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 6
- Coverage: 0.9311 (93.11%)
- Value score: Not reported

### `estimate_revision_magnitude_operating_cashflow`

Magnitude of recent revisions in operating cash flow estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.7863 (78.63%)
- Value score: Not reported

### `estimate_revision_magnitude_pprofit`

Magnitude of recent revisions in the consensus pretax profit estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 6
- Coverage: 0.9381 (93.81%)
- Value score: Not reported

### `estimate_surprise_diff_cash_invest`

Difference between actual and estimated cash flow from investing activities (surprise).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4455 (44.55%)
- Value score: Not reported

### `estimate_surprise_diff_depr_amort`

Difference between actual and estimated depreciation and amortization values (surprise).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7112 (71.12%)
- Value score: Not reported

### `estimate_surprise_diff_ebit`

Difference between actual and forecasted EBIT values.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8472 (84.72%)
- Value score: Not reported

### `estimate_surprise_diff_mktblsec`

Difference between actual and forecasted marketable securities values.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6104 (61.04%)
- Value score: Not reported

### `estimate_surprise_difference`

Difference between actual reported value and consensus estimate for the period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4812 (48.12%)
- Value score: Not reported

### `estimate_surprise_difference_cashflow_per_share`

Difference between actual and estimated cash flow per share, representing earnings surprise.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4832 (48.32%)
- Value score: Not reported

### `estimate_surprise_difference_free_cash_flow`

Difference between actual and estimated free cash flow, representing earnings surprise.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4492 (44.92%)
- Value score: Not reported

### `estimate_surprise_difference_gpm`

Difference between actual gross profit margin and consensus estimate for the period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5511 (55.11%)
- Value score: Not reported

### `estimate_surprise_difference_nprofit`

Difference between actual net profit and consensus estimate for the period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8596 (85.96%)
- Value score: Not reported

### `estimate_surprise_difference_operating_cashflow`

Difference between actual and estimated operating cash flow, representing earnings surprise.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5275 (52.75%)
- Value score: Not reported

### `estimate_surprise_difference_pprofit`

Difference between actual pretax profit and consensus estimate for the period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8265 (82.65%)
- Value score: Not reported

### `estimate_surprise_standard_deviation`

Standard deviation of the difference between actuals and consensus estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8638 (86.38%)
- Value score: Not reported

### `estimate_surprise_standard_deviation_gpm`

Standard deviation of the difference between actuals and consensus gross profit margin estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5743 (57.43%)
- Value score: Not reported

### `estimate_surprise_standard_deviation_pprofit`

Standard deviation of the difference between actuals and consensus pretax profit estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8517 (85.17%)
- Value score: Not reported

### `estimate_surprise_stddev_book_value_ps`

Standard deviation of the surprise (actual minus estimate) for book value per share.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4941 (49.41%)
- Value score: Not reported

### `estimate_surprise_stddev_cash_invest`

Standard deviation of the surprise (actual minus estimate) for cash flow from investing activities.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.456 (45.60%)
- Value score: Not reported

### `estimate_surprise_stddev_cashflow_per_share`

Standard deviation of cash flow per share surprises (actual minus estimate).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5124 (51.24%)
- Value score: Not reported

### `estimate_surprise_stddev_currassets`

Standard deviation of the difference between actual and forecasted current assets.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4576 (45.76%)
- Value score: Not reported

### `estimate_surprise_stddev_depr_amort`

Standard deviation of the surprise (actual minus estimate) for depreciation and amortization.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7215 (72.15%)
- Value score: Not reported

### `estimate_surprise_stddev_ebit`

Standard deviation of the difference between actual and forecasted EBIT.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8644 (86.44%)
- Value score: Not reported

### `estimate_surprise_stddev_free_cash_flow`

Standard deviation of free cash flow surprises (actual minus estimate).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4569 (45.69%)
- Value score: Not reported

### `estimate_surprise_stddev_mktblsec`

Standard deviation of the difference between actual and forecasted marketable securities.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6191 (61.91%)
- Value score: Not reported

### `estimate_surprise_stddev_operating_cashflow`

Standard deviation of operating cash flow surprises (actual minus estimate).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.536 (53.60%)
- Value score: Not reported

### `estimate_trailing_12mo_currassets`

Trailing twelve-month estimate for current assets.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4965 (49.65%)
- Value score: Not reported

### `estimate_trailing_12mo_ebit`

Trailing twelve-month EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8877 (88.77%)
- Value score: Not reported

### `estimate_trailing_12mo_mktblsec`

Trailing twelve-month estimate for marketable securities.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.664 (66.40%)
- Value score: Not reported

### `estimate_trailing_twelve_months`

Consensus estimate for the trailing twelve month period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8859 (88.59%)
- Value score: Not reported

### `estimate_trailing_twelve_months_cashflow_per_share`

Trailing twelve months cash flow per share estimate based on analyst consensus.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5516 (55.16%)
- Value score: Not reported

### `estimate_trailing_twelve_months_free_cash_flow`

Trailing twelve months free cash flow estimate based on analyst consensus.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4946 (49.46%)
- Value score: Not reported

### `estimate_trailing_twelve_months_gpm`

Consensus gross profit margin estimate for the trailing twelve month period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6098 (60.98%)
- Value score: Not reported

### `estimate_trailing_twelve_months_pprofit`

Consensus pretax profit estimate for the trailing twelve month period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8774 (87.74%)
- Value score: Not reported

### `estimate_trend_slope1_book_value_ps`

First-order slope of the book value per share estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5543 (55.43%)
- Value score: Not reported

### `estimate_trend_slope1_cash_invest`

First-order slope of the cash flow from investing activities estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5243 (52.43%)
- Value score: Not reported

### `estimate_trend_slope1_currassets`

First slope coefficient from trend analysis of current assets estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5179 (51.79%)
- Value score: Not reported

### `estimate_trend_slope1_depr_amort`

First-order slope of the depreciation and amortization estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7663 (76.63%)
- Value score: Not reported

### `estimate_trend_slope1_ebit`

First slope coefficient from trend analysis of EBIT estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8965 (89.65%)
- Value score: Not reported

### `estimate_trend_slope1_eps_reported`

First-order slope of the reported EPS estimate trend, indicating direction of change.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.91 (91.00%)
- Value score: Not reported

### `estimate_trend_slope1_mktblsec`

First slope coefficient from trend analysis of marketable securities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6847 (68.47%)
- Value score: Not reported

### `estimate_trend_slope2_cash_invest`

Second-order slope of the cash flow from investing activities estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3759 (37.59%)
- Value score: Not reported

### `estimate_trend_slope2_currassets`

Second slope coefficient from trend analysis of current assets estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3891 (38.91%)
- Value score: Not reported

### `estimate_trend_slope2_depr_amort`

Second-order slope of the depreciation and amortization estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6631 (66.31%)
- Value score: Not reported

### `estimate_trend_slope2_ebit`

Second slope coefficient from trend analysis of EBIT estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8281 (82.81%)
- Value score: Not reported

### `estimate_trend_slope2_eps_reported`

Second-order slope of the reported EPS estimate trend, indicating acceleration or deceleration.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8453 (84.53%)
- Value score: Not reported

### `estimate_trend_slope2_mktblsec`

Second slope coefficient from trend analysis of marketable securities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5425 (54.25%)
- Value score: Not reported

### `estimate_trend_slope3_book_value_ps`

Third-order slope of the book value per share estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4521 (45.21%)
- Value score: Not reported

### `estimate_trend_slope3_cash_invest`

Third-order slope of the cash flow from investing activities estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3759 (37.59%)
- Value score: Not reported

### `estimate_trend_slope3_currassets`

Third slope coefficient from trend analysis of current assets estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3891 (38.91%)
- Value score: Not reported

### `estimate_trend_slope3_depr_amort`

Third-order slope of the depreciation and amortization estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.663 (66.30%)
- Value score: Not reported

### `estimate_trend_slope3_ebit`

Third slope coefficient from trend analysis of EBIT estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8281 (82.81%)
- Value score: Not reported

### `estimate_trend_slope3_mktblsec`

Third slope coefficient from trend analysis of marketable securities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5424 (54.24%)
- Value score: Not reported

### `estimate_trend_slope4_book_value_ps`

Fourth-order slope of the book value per share estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3825 (38.25%)
- Value score: Not reported

### `estimate_trend_slope4_cash_invest`

Fourth-order slope of the cash flow from investing activities estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2661 (26.61%)
- Value score: Not reported

### `estimate_trend_slope4_currassets`

Fourth slope coefficient from trend analysis of current assets estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.306 (30.60%)
- Value score: Not reported

### `estimate_trend_slope4_depr_amort`

Fourth-order slope of the depreciation and amortization estimate trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5434 (54.34%)
- Value score: Not reported

### `estimate_trend_slope4_ebit`

Fourth slope coefficient from trend analysis of EBIT estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7533 (75.33%)
- Value score: Not reported

### `estimate_trend_slope4_mktblsec`

Fourth slope coefficient from trend analysis of marketable securities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4454 (44.54%)
- Value score: Not reported

### `estimate_trend_slope_1yr_nprofit`

Slope of the net profit estimate trend over the past year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8945 (89.45%)
- Value score: Not reported

### `estimate_trend_slope_1yr_pprofit`

Slope of the pretax profit estimate trend over the past year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8875 (88.75%)
- Value score: Not reported

### `estimate_trend_slope_2yr`

Slope of the consensus estimate trend over the past 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4521 (45.21%)
- Value score: Not reported

### `estimate_trend_slope_2yr_nprofit`

Slope of the net profit estimate trend over the past 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8164 (81.64%)
- Value score: Not reported

### `estimate_trend_slope_2yr_pprofit`

Slope of the pretax profit estimate trend over the past 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8155 (81.55%)
- Value score: Not reported

### `estimate_trend_slope_3yr_gpm`

Slope of the gross profit margin estimate trend over the past 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5507 (55.07%)
- Value score: Not reported

### `estimate_trend_slope_3yr_nprofit`

Slope of the net profit estimate trend over the past 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8164 (81.64%)
- Value score: Not reported

### `estimate_trend_slope_3yr_pprofit`

Slope of the pretax profit estimate trend over the past 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8155 (81.55%)
- Value score: Not reported

### `estimate_trend_slope_4yr_nprofit`

Slope of the net profit estimate trend over the past 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7396 (73.96%)
- Value score: Not reported

### `estimate_trend_slope_4yr_pprofit`

Slope of the pretax profit estimate trend over the past 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7398 (73.98%)
- Value score: Not reported

### `estimate_trend_slope_intermediate_capex`

Slope of the intermediate-term trend line for capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4825 (48.25%)
- Value score: Not reported

### `estimate_trend_slope_intermediate_op_expense`

Slope of the intermediate-term trend line for operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6605 (66.05%)
- Value score: Not reported

### `estimate_trend_slope_long_capex`

Slope of the long-term trend line for capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3883 (38.83%)
- Value score: Not reported

### `estimate_trend_slope_long_op_expense`

Slope of the long-term trend line for operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.544 (54.40%)
- Value score: Not reported

### `estimate_trend_slope_mid_capex`

Slope of the mid-term trend line for capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4827 (48.27%)
- Value score: Not reported

### `estimate_trend_slope_mid_op_expense`

Slope of the mid-term trend line for operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6605 (66.05%)
- Value score: Not reported

### `estimate_trend_slope_primary_cashflow_per_share`

First-order slope of analyst cash flow per share estimates over time, indicating trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5521 (55.21%)
- Value score: Not reported

### `estimate_trend_slope_primary_free_cash_flow`

First-order slope of analyst free cash flow estimates over time, indicating trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5142 (51.42%)
- Value score: Not reported

### `estimate_trend_slope_primary_gross_margin`

First-order slope of analyst gross margin estimates over time, indicating trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.629 (62.90%)
- Value score: Not reported

### `estimate_trend_slope_primary_operating_cashflow`

First-order slope of analyst operating cash flow estimates over time, indicating trend direction.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5987 (59.87%)
- Value score: Not reported

### `estimate_trend_slope_quaternary_cashflow_per_share`

Fourth-order slope of cash flow per share estimates, reflecting higher-order trend changes.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3993 (39.93%)
- Value score: Not reported

### `estimate_trend_slope_quaternary_free_cash_flow`

Fourth-order slope of free cash flow estimates, reflecting higher-order trend changes.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.296 (29.60%)
- Value score: Not reported

### `estimate_trend_slope_quaternary_gross_margin`

Fourth-order slope of gross margin estimates, reflecting higher-order trend changes.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4904 (49.04%)
- Value score: Not reported

### `estimate_trend_slope_recent_capex`

Slope of the most recent trend line for capital expenditure estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6141 (61.41%)
- Value score: Not reported

### `estimate_trend_slope_recent_op_expense`

Slope of the most recent trend line for operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7588 (75.88%)
- Value score: Not reported

### `estimate_trend_slope_secondary_cashflow_per_share`

Second-order slope of cash flow per share estimates, capturing acceleration or deceleration in trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.475 (47.50%)
- Value score: Not reported

### `estimate_trend_slope_secondary_free_cash_flow`

Second-order slope of free cash flow estimates, capturing acceleration or deceleration in trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3938 (39.38%)
- Value score: Not reported

### `estimate_trend_slope_secondary_gross_margin`

Second-order slope of gross margin estimates, capturing acceleration or deceleration in trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5509 (55.09%)
- Value score: Not reported

### `estimate_trend_slope_tertiary_cashflow_per_share`

Third-order slope of cash flow per share estimates, indicating curvature in the trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.475 (47.50%)
- Value score: Not reported

### `estimate_trend_slope_tertiary_free_cash_flow`

Third-order slope of free cash flow estimates, indicating curvature in the trend.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3938 (39.38%)
- Value score: Not reported

### `estimate_volatility_adj2yr_book_value_ps`

Two-year volatility-adjusted value for book value per share estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3825 (38.25%)
- Value score: Not reported

### `estimate_volatility_adj2yr_cash_invest`

Two-year volatility-adjusted value for cash flow from investing activities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.266 (26.60%)
- Value score: Not reported

### `estimate_volatility_adj2yr_currassets`

Volatility of current assets estimates adjusted over a two-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.306 (30.60%)
- Value score: Not reported

### `estimate_volatility_adj2yr_depr_amort`

Two-year volatility-adjusted value for depreciation and amortization estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5434 (54.34%)
- Value score: Not reported

### `estimate_volatility_adj2yr_ebit`

Volatility of EBIT estimates adjusted over a two-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7533 (75.33%)
- Value score: Not reported

### `estimate_volatility_adj2yr_mktblsec`

Volatility of marketable securities estimates adjusted over a two-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4453 (44.53%)
- Value score: Not reported

### `estimate_volatility_adj3yr_book_value_ps`

Three-year volatility-adjusted value for book value per share estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3302 (33.02%)
- Value score: Not reported

### `estimate_volatility_adj3yr_depr_amort`

Three-year volatility-adjusted value for depreciation and amortization estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4818 (48.18%)
- Value score: Not reported

### `estimate_volatility_adj3yr_ebit`

Volatility of EBIT estimates adjusted over a three-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6826 (68.26%)
- Value score: Not reported

### `estimate_volatility_adj3yr_mktblsec`

Volatility of marketable securities estimates adjusted over a three-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3692 (36.92%)
- Value score: Not reported

### `estimate_volatility_adjusted_2yr`

Two-year volatility-adjusted measure of consensus estimate changes.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7396 (73.96%)
- Value score: Not reported

### `estimate_volatility_adjusted_2yr_cashflow_per_share`

Cash flow per share estimate adjusted for volatility over a two-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3992 (39.92%)
- Value score: Not reported

### `estimate_volatility_adjusted_2yr_free_cash_flow`

Free cash flow estimate adjusted for volatility over a two-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2959 (29.59%)
- Value score: Not reported

### `estimate_volatility_adjusted_2yr_gross_margin`

Gross margin estimate adjusted for volatility over a two-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4895 (48.95%)
- Value score: Not reported

### `estimate_volatility_adjusted_2yr_pprofit`

Two-year volatility-adjusted measure of consensus pretax profit estimate changes.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7398 (73.98%)
- Value score: Not reported

### `estimate_volatility_adjusted_3yr`

Three-year volatility-adjusted measure of consensus estimate changes.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6721 (67.21%)
- Value score: Not reported

### `estimate_volatility_adjusted_3yr_cashflow_per_share`

Cash flow per share estimate adjusted for volatility over a three-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3411 (34.11%)
- Value score: Not reported

### `estimate_volatility_adjusted_3yr_gross_margin`

Gross margin estimate adjusted for volatility over a three-year period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4396 (43.96%)
- Value score: Not reported

### `estimate_volatility_adjusted_3yr_pprofit`

Three-year volatility-adjusted measure of consensus pretax profit estimate changes.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6727 (67.27%)
- Value score: Not reported

### `estimate_y1_asymmetry_book_value_ps`

Asymmetry measure for year 1 book value per share estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5599 (55.99%)
- Value score: Not reported

### `estimate_y1_asymmetry_cash_invest`

Asymmetry measure for year 1 cash flow from investing activities estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4934 (49.34%)
- Value score: Not reported

### `estimate_y1_asymmetry_depr_amort`

Asymmetry measure for year 1 depreciation and amortization estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7092 (70.92%)
- Value score: Not reported

### `estimate_y1_asymmetry_ebit`

Asymmetry measure of year 1 EBIT analyst estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8472 (84.72%)
- Value score: Not reported

### `estimate_y1_asymmetry_mktblsec`

Asymmetry measure of year 1 marketable securities analyst estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6569 (65.69%)
- Value score: Not reported

### `estimate_y1_book_value_ps`

Consensus estimate for year 1 book value per share.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7763 (77.63%)
- Value score: Not reported

### `estimate_y1_cagr2_book_value_ps`

Two-year compound annual growth rate for year 1 book value per share estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7095 (70.95%)
- Value score: Not reported

### `estimate_y1_cagr2_cash_invest`

Two-year compound annual growth rate for year 1 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6216 (62.16%)
- Value score: Not reported

### `estimate_y1_cagr2_currassets`

Two-year compound annual growth rate for year 1 current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5804 (58.04%)
- Value score: Not reported

### `estimate_y1_cagr2_depr_amort`

Two-year compound annual growth rate for year 1 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.759 (75.90%)
- Value score: Not reported

### `estimate_y1_cagr2_ebit`

Two-year compound annual growth rate for year 1 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.856 (85.60%)
- Value score: Not reported

### `estimate_y1_cagr2_mktblsec`

Two-year compound annual growth rate for year 1 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7079 (70.79%)
- Value score: Not reported

### `estimate_y1_cagr3_book_value_ps`

Three-year compound annual growth rate for year 1 book value per share estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6464 (64.64%)
- Value score: Not reported

### `estimate_y1_cagr3_cash_invest`

Three-year compound annual growth rate for year 1 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5285 (52.85%)
- Value score: Not reported

### `estimate_y1_cagr3_currassets`

Three-year compound annual growth rate for year 1 current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5221 (52.21%)
- Value score: Not reported

### `estimate_y1_cagr3_depr_amort`

Three-year compound annual growth rate for year 1 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6611 (66.11%)
- Value score: Not reported

### `estimate_y1_cagr3_ebit`

Three-year compound annual growth rate for year 1 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7938 (79.38%)
- Value score: Not reported

### `estimate_y1_cagr3_mktblsec`

Three-year compound annual growth rate for year 1 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6449 (64.49%)
- Value score: Not reported

### `estimate_y1_cagr4_cash_invest`

Four-year compound annual growth rate for year 1 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4595 (45.95%)
- Value score: Not reported

### `estimate_y1_cagr4_depr_amort`

Four-year compound annual growth rate for year 1 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5548 (55.48%)
- Value score: Not reported

### `estimate_y1_cagr4_ebit`

Four-year compound annual growth rate for year 1 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7296 (72.96%)
- Value score: Not reported

### `estimate_y1_cagr4_mktblsec`

Four-year compound annual growth rate for year 1 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5136 (51.36%)
- Value score: Not reported

### `estimate_y1_cagr5_cash_invest`

Five-year compound annual growth rate for year 1 cash flow from investing activities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3868 (38.68%)
- Value score: Not reported

### `estimate_y1_cagr5_currassets`

Five-year compound annual growth rate for year 1 current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.355 (35.50%)
- Value score: Not reported

### `estimate_y1_cagr5_depr_amort`

Five-year compound annual growth rate for year 1 depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5013 (50.13%)
- Value score: Not reported

### `estimate_y1_cagr5_ebit`

Five-year compound annual growth rate for year 1 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.664 (66.40%)
- Value score: Not reported

### `estimate_y1_cagr5_mktblsec`

Five-year compound annual growth rate for year 1 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4471 (44.71%)
- Value score: Not reported

### `estimate_y1_cash_invest`

Consensus estimate for year 1 cash flow from investing activities.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7134 (71.34%)
- Value score: Not reported

### `estimate_y1_change_3mo_cash_invest`

Change in year 1 cash flow from investing activities estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7359 (73.59%)
- Value score: Not reported

### `estimate_y1_change_3mo_depr_amort`

Change in year 1 depreciation and amortization estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8572 (85.72%)
- Value score: Not reported

### `estimate_y1_change_3mo_ebit`

Three-month change in year 1 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9346 (93.46%)
- Value score: Not reported

### `estimate_y1_change_3mo_mktblsec`

Three-month change in year 1 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.856 (85.60%)
- Value score: Not reported

### `estimate_y1_coeffvar_book_value_ps`

Coefficient of variation for year 1 book value per share estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5599 (55.99%)
- Value score: Not reported

### `estimate_y1_coeffvar_cash_invest`

Coefficient of variation for year 1 cash flow from investing activities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4934 (49.34%)
- Value score: Not reported

### `estimate_y1_coeffvar_currassets`

Coefficient of variation for year 1 current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4984 (49.84%)
- Value score: Not reported

### `estimate_y1_coeffvar_depr_amort`

Coefficient of variation for year 1 depreciation and amortization estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7092 (70.92%)
- Value score: Not reported

### `estimate_y1_coeffvar_ebit`

Coefficient of variation for year 1 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8472 (84.72%)
- Value score: Not reported

### `estimate_y1_coeffvar_eps_reported`

Coefficient of variation for year 1 reported EPS estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8676 (86.76%)
- Value score: Not reported

### `estimate_y1_coeffvar_mktblsec`

Coefficient of variation for year 1 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6569 (65.69%)
- Value score: Not reported

### `estimate_y1_depr_amort`

Consensus estimate for year 1 depreciation and amortization.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8465 (84.65%)
- Value score: Not reported

### `estimate_y1_skewness_book_value_ps`

Skewness of the year 1 book value per share estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8121 (81.21%)
- Value score: Not reported

### `estimate_y1_skewness_cash_invest`

Skewness of the year 1 cash flow from investing activities estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7463 (74.63%)
- Value score: Not reported

### `estimate_y1_skewness_depr_amort`

Skewness of the year 1 depreciation and amortization estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8651 (86.51%)
- Value score: Not reported

### `estimate_y1_skewness_ebit`

Skewness of year 1 EBIT analyst estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9396 (93.96%)
- Value score: Not reported

### `estimate_y1_skewness_mktblsec`

Skewness of year 1 marketable securities analyst estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8629 (86.29%)
- Value score: Not reported

### `estimate_y1_value_currassets`

Analyst consensus estimate for current assets in year 1.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6696 (66.96%)
- Value score: Not reported

### `estimate_y1_value_ebit`

Analyst consensus estimate for EBIT in year 1.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9163 (91.63%)
- Value score: Not reported

### `estimate_y1_value_mktblsec`

Analyst consensus estimate for marketable securities in year 1.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8066 (80.66%)
- Value score: Not reported

### `estimate_y2_book_value_ps`

Consensus estimate for year 2 book value per share.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8121 (81.21%)
- Value score: Not reported

### `estimate_y2_cash_invest`

Consensus estimate for year 2 cash flow from investing activities.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7463 (74.63%)
- Value score: Not reported

### `estimate_y2_change_3mo_book_value_ps`

Change in year 2 book value per share estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8019 (80.19%)
- Value score: Not reported

### `estimate_y2_change_3mo_cash_invest`

Change in year 2 cash flow from investing activities estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7341 (73.41%)
- Value score: Not reported

### `estimate_y2_change_3mo_currassets`

Three-month change in year 2 current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7139 (71.39%)
- Value score: Not reported

### `estimate_y2_change_3mo_depr_amort`

Change in year 2 depreciation and amortization estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8568 (85.68%)
- Value score: Not reported

### `estimate_y2_change_3mo_ebit`

Three-month change in year 2 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9346 (93.46%)
- Value score: Not reported

### `estimate_y2_change_3mo_mktblsec`

Three-month change in year 2 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8559 (85.59%)
- Value score: Not reported

### `estimate_y2_coeffvar_book_value_ps`

Coefficient of variation for year 2 book value per share estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.553 (55.30%)
- Value score: Not reported

### `estimate_y2_coeffvar_cash_invest`

Coefficient of variation for year 2 cash flow from investing activities estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4835 (48.35%)
- Value score: Not reported

### `estimate_y2_coeffvar_currassets`

Coefficient of variation for year 2 current assets estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4878 (48.78%)
- Value score: Not reported

### `estimate_y2_coeffvar_depr_amort`

Coefficient of variation for year 2 depreciation and amortization estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.705 (70.50%)
- Value score: Not reported

### `estimate_y2_coeffvar_ebit`

Coefficient of variation for year 2 EBIT estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8528 (85.28%)
- Value score: Not reported

### `estimate_y2_coeffvar_eps_reported`

Coefficient of variation for year 2 reported EPS estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8714 (87.14%)
- Value score: Not reported

### `estimate_y2_coeffvar_mktblsec`

Coefficient of variation for year 2 marketable securities estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6461 (64.61%)
- Value score: Not reported

### `estimate_y2_depr_amort`

Consensus estimate for year 2 depreciation and amortization.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8651 (86.51%)
- Value score: Not reported

### `estimate_y2_value_currassets`

Analyst consensus estimate for current assets in year 2.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7212 (72.12%)
- Value score: Not reported

### `estimate_y2_value_ebit`

Analyst consensus estimate for EBIT in year 2.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9396 (93.96%)
- Value score: Not reported

### `estimate_y2_value_mktblsec`

Analyst consensus estimate for marketable securities in year 2.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8629 (86.29%)
- Value score: Not reported

### `estimate_year1_asymmetry_cashflow_per_share`

Asymmetry (skewness) of cash flow per share estimates for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4673 (46.73%)
- Value score: Not reported

### `estimate_year1_asymmetry_free_cash_flow`

Asymmetry (skewness) of free cash flow estimates for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5703 (57.03%)
- Value score: Not reported

### `estimate_year1_cagr2_cashflow_per_share`

Two-year compound annual growth rate for cash flow per share estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6256 (62.56%)
- Value score: Not reported

### `estimate_year1_cagr2_free_cash_flow`

Two-year compound annual growth rate for free cash flow estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6675 (66.75%)
- Value score: Not reported

### `estimate_year1_cagr2_operating_cashflow`

Two-year compound annual growth rate for operating cash flow estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6709 (67.09%)
- Value score: Not reported

### `estimate_year1_cagr3_cashflow_per_share`

Three-year compound annual growth rate for cash flow per share estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5637 (56.37%)
- Value score: Not reported

### `estimate_year1_cagr3_free_cash_flow`

Three-year compound annual growth rate for free cash flow estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5736 (57.36%)
- Value score: Not reported

### `estimate_year1_cagr4_cashflow_per_share`

Four-year compound annual growth rate for cash flow per share estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5075 (50.75%)
- Value score: Not reported

### `estimate_year1_cagr4_free_cash_flow`

Four-year compound annual growth rate for free cash flow estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4864 (48.64%)
- Value score: Not reported

### `estimate_year1_cagr4_gross_margin`

Four-year compound annual growth rate for gross margin estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5333 (53.33%)
- Value score: Not reported

### `estimate_year1_cagr4_operating_cashflow`

Four-year compound annual growth rate for operating cash flow estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4762 (47.62%)
- Value score: Not reported

### `estimate_year1_cagr5_cashflow_per_share`

Five-year compound annual growth rate for cash flow per share estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4564 (45.64%)
- Value score: Not reported

### `estimate_year1_cagr5_free_cash_flow`

Five-year compound annual growth rate for free cash flow estimates starting from the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4251 (42.51%)
- Value score: Not reported

### `estimate_year1_cashflow_per_share`

Consensus cash flow per share estimate for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6922 (69.22%)
- Value score: Not reported

### `estimate_year1_change_3mo_cashflow_per_share`

Change in first forecast year cash flow per share estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7168 (71.68%)
- Value score: Not reported

### `estimate_year1_change_3mo_free_cash_flow`

Change in first forecast year free cash flow estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7802 (78.02%)
- Value score: Not reported

### `estimate_year1_coeff_var_cashflow_per_share`

Coefficient of variation for cash flow per share estimates in the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4673 (46.73%)
- Value score: Not reported

### `estimate_year1_coeff_var_free_cash_flow`

Coefficient of variation for free cash flow estimates in the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5703 (57.03%)
- Value score: Not reported

### `estimate_year1_coeff_var_gross_margin`

Coefficient of variation for gross margin estimates in the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5588 (55.88%)
- Value score: Not reported

### `estimate_year1_free_cash_flow`

Consensus free cash flow estimate for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7557 (75.57%)
- Value score: Not reported

### `estimate_year1_skewness_cashflow_per_share`

Skewness of cash flow per share estimates for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.726 (72.60%)
- Value score: Not reported

### `estimate_year1_skewness_free_cash_flow`

Skewness of free cash flow estimates for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7897 (78.97%)
- Value score: Not reported

### `estimate_year1_skewness_gross_margin`

Skewness of analyst gross margin estimates for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7383 (73.83%)
- Value score: Not reported

### `estimate_year1_skewness_operating_cashflow`

Skewness of operating cash flow estimates for the first forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7954 (79.54%)
- Value score: Not reported

### `estimate_year2_cashflow_per_share`

Consensus cash flow per share estimate for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.726 (72.60%)
- Value score: Not reported

### `estimate_year2_change_3mo_cashflow_per_share`

Change in second forecast year cash flow per share estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7167 (71.67%)
- Value score: Not reported

### `estimate_year2_change_3mo_free_cash_flow`

Change in second forecast year free cash flow estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7799 (77.99%)
- Value score: Not reported

### `estimate_year2_change_3mo_gross_margin`

Change in the second-year gross margin estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7336 (73.36%)
- Value score: Not reported

### `estimate_year2_coeff_var_cashflow_per_share`

Coefficient of variation for cash flow per share estimates in the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4657 (46.57%)
- Value score: Not reported

### `estimate_year2_coeff_var_free_cash_flow`

Coefficient of variation for free cash flow estimates in the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5679 (56.79%)
- Value score: Not reported

### `estimate_year2_free_cash_flow`

Consensus free cash flow estimate for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7897 (78.97%)
- Value score: Not reported

### `estimate_year2_gross_margin`

Consensus gross margin estimate for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7383 (73.83%)
- Value score: Not reported

### `estimate_zscore_cashflow_per_share`

Z-score of the cash flow per share estimate relative to its historical distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.287 (28.70%)
- Value score: Not reported

### `estimate_zscore_currassets`

Z-score of current assets estimate relative to historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2589 (25.89%)
- Value score: Not reported

### `estimate_zscore_depr_amort`

Z-score of the consensus depreciation and amortization estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.586 (58.60%)
- Value score: Not reported

### `estimate_zscore_ebit`

Z-score of EBIT estimate relative to historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7797 (77.97%)
- Value score: Not reported

### `estimate_zscore_eps_reported`

Z-score of the consensus reported EPS estimate, measuring deviation from the mean.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8221 (82.21%)
- Value score: Not reported

### `estimate_zscore_free_cash_flow`

Z-score of the free cash flow estimate relative to its historical distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2862 (28.62%)
- Value score: Not reported

### `estimate_zscore_gross_margin`

Z-score of the gross margin estimate relative to its historical distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4792 (47.92%)
- Value score: Not reported

### `estimate_zscore_mktblsec`

Z-score of marketable securities estimate relative to historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3949 (39.49%)
- Value score: Not reported

### `estimate_zscore_nprofit`

Z-score of the current net profit estimate relative to its historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7988 (79.88%)
- Value score: Not reported

### `estimate_zscore_operating_cashflow`

Z-score of the operating cash flow estimate relative to its historical distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.335 (33.50%)
- Value score: Not reported

### `estimate_zscore_pprofit`

Z-score of the current pretax profit estimate relative to its historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7628 (76.28%)
- Value score: Not reported

### `forward_year1_estimate_gpm`

Consensus gross profit margin estimate for the first forward year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.696 (69.60%)
- Value score: Not reported

### `forward_year1_estimate_nprofit`

Consensus net profit estimate for the first forward year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9129 (91.29%)
- Value score: Not reported

### `forward_year1_estimate_pprofit`

Consensus pretax profit estimate for the first forward year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9177 (91.77%)
- Value score: Not reported

### `forward_year2_estimate_nprofit`

Consensus net profit estimate for the second forward year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9369 (93.69%)
- Value score: Not reported

### `forward_year2_estimate_pprofit`

Consensus pretax profit estimate for the second forward year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9431 (94.31%)
- Value score: Not reported

### `fwd_year1_estimate_asymmetry_gpm`

Asymmetry (third moment) of the forward year 1 gross profit margin estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5588 (55.88%)
- Value score: Not reported

### `fwd_year1_estimate_asymmetry_nprofit`

Asymmetry (third moment) of the forward year 1 net profit estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8504 (85.04%)
- Value score: Not reported

### `fwd_year1_estimate_asymmetry_pprofit`

Asymmetry (third moment) of the forward year 1 pretax profit estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8561 (85.61%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_2yr`

Compound annual growth rate of the forward year 1 estimate over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8525 (85.25%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_2yr_gpm`

Compound annual growth rate of the forward year 1 gross profit margin estimate over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.638 (63.80%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_2yr_pprofit`

Compound annual growth rate of the forward year 1 pretax profit estimate over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8581 (85.81%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_3yr_gpm`

Compound annual growth rate of the forward year 1 gross profit margin estimate over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5835 (58.35%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_3yr_nprofit`

Compound annual growth rate of the forward year 1 net profit estimate over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7911 (79.11%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_3yr_pprofit`

Compound annual growth rate of the forward year 1 pretax profit estimate over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7979 (79.79%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_4yr`

Compound annual growth rate of the forward year 1 estimate over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5888 (58.88%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_4yr_nprofit`

Compound annual growth rate of the forward year 1 net profit estimate over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7319 (73.19%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_4yr_pprofit`

Compound annual growth rate of the forward year 1 pretax profit estimate over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7398 (73.98%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_5yr`

Compound annual growth rate of the forward year 1 estimate over the last 5 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5357 (53.57%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_5yr_gpm`

Compound annual growth rate of the forward year 1 gross profit margin estimate over the last 5 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4867 (48.67%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_5yr_nprofit`

Compound annual growth rate of the forward year 1 net profit estimate over the last 5 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.674 (67.40%)
- Value score: Not reported

### `fwd_year1_estimate_cagr_5yr_pprofit`

Compound annual growth rate of the forward year 1 pretax profit estimate over the last 5 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6841 (68.41%)
- Value score: Not reported

### `fwd_year1_estimate_change_3mo`

Change in the forward year 1 consensus estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8022 (80.22%)
- Value score: Not reported

### `fwd_year1_estimate_change_3mo_gpm`

Change in the forward year 1 gross profit margin estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7312 (73.12%)
- Value score: Not reported

### `fwd_year1_estimate_change_3mo_nprofit`

Change in the forward year 1 net profit estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9311 (93.11%)
- Value score: Not reported

### `fwd_year1_estimate_change_3mo_pprofit`

Change in the forward year 1 pretax profit estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9381 (93.81%)
- Value score: Not reported

### `fwd_year1_estimate_coeff_var_nprofit`

Coefficient of variation for the forward year 1 net profit estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8504 (85.04%)
- Value score: Not reported

### `fwd_year1_estimate_coeff_var_pprofit`

Coefficient of variation for the forward year 1 pretax profit estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8561 (85.61%)
- Value score: Not reported

### `fwd_year1_estimate_skewness_nprofit`

Skewness of the forward year 1 net profit estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9369 (93.69%)
- Value score: Not reported

### `fwd_year1_estimate_skewness_pprofit`

Skewness of the forward year 1 pretax profit estimate distribution.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9431 (94.31%)
- Value score: Not reported

### `fwd_year2_estimate_change_3mo_nprofit`

Change in the forward year 2 net profit estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9311 (93.11%)
- Value score: Not reported

### `fwd_year2_estimate_change_3mo_pprofit`

Change in the forward year 2 pretax profit estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9381 (93.81%)
- Value score: Not reported

### `fwd_year2_estimate_coeff_var_gpm`

Coefficient of variation for the forward year 2 gross profit margin estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5647 (56.47%)
- Value score: Not reported

### `fwd_year2_estimate_coeff_var_nprofit`

Coefficient of variation for the forward year 2 net profit estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8517 (85.17%)
- Value score: Not reported

### `fwd_year2_estimate_coeff_var_pprofit`

Coefficient of variation for the forward year 2 pretax profit estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8638 (86.38%)
- Value score: Not reported

### `interest_expense_2yr_cagr_estimate`

Compound annual growth rate of interest expense over the past two years based on estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7604 (76.04%)
- Value score: Not reported

### `interest_expense_3yr_cagr_estimate`

Compound annual growth rate of interest expense over the past three years based on estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6479 (64.79%)
- Value score: Not reported

### `interest_expense_4yr_cagr_estimate`

Compound annual growth rate of interest expense over the past four years based on estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5566 (55.66%)
- Value score: Not reported

### `interest_expense_5yr_cagr_estimate`

Compound annual growth rate of interest expense over the past five years based on estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4598 (45.98%)
- Value score: Not reported

### `interest_expense_actual_q1_qoq_growth`

Quarter-over-quarter growth in actual reported interest expense for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7761 (77.61%)
- Value score: Not reported

### `interest_expense_actual_q1_yoy_growth`

Year-over-year growth in actual reported interest expense for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6943 (69.43%)
- Value score: Not reported

### `interest_expense_q1_asymmetry`

Asymmetry (difference between mean and median) of interest expense estimates for the current quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6892 (68.92%)
- Value score: Not reported

### `interest_expense_q1_change_1mo`

Change in current quarter interest expense estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8142 (81.42%)
- Value score: Not reported

### `interest_expense_q1_coeff_variation`

Coefficient of variation for interest expense estimates in the current quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6892 (68.92%)
- Value score: Not reported

### `interest_expense_q1_qoq_growth_est`

Quarter-over-quarter growth estimate for interest expense in the current quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7967 (79.67%)
- Value score: Not reported

### `interest_expense_q1_skewness`

Skewness of analyst estimates for interest expense in the current quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8186 (81.86%)
- Value score: Not reported

### `interest_expense_q1_yoy_growth_est`

Year-over-year growth estimate for interest expense in the current quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7188 (71.88%)
- Value score: Not reported

### `interest_expense_q2_asymmetry`

Asymmetry (difference between mean and median) of interest expense estimates for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6818 (68.18%)
- Value score: Not reported

### `interest_expense_q2_coeff_variation`

Coefficient of variation for interest expense estimates in the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6818 (68.18%)
- Value score: Not reported

### `interest_expense_q2_skewness`

Skewness of analyst estimates for interest expense in the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8179 (81.79%)
- Value score: Not reported

### `interest_expense_revision_magnitude`

Magnitude of recent analyst estimate revisions for interest expense.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.878 (87.80%)
- Value score: Not reported

### `interest_expense_surprise_difference`

Difference between actual and consensus interest expense for the most recent period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7331 (73.31%)
- Value score: Not reported

### `interest_expense_surprise_stddev`

Standard deviation of historical surprises for interest expense versus consensus.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7689 (76.89%)
- Value score: Not reported

### `interest_expense_trailing_twelve_months_est`

Estimate of interest expense for the trailing twelve months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8149 (81.49%)
- Value score: Not reported

### `interest_expense_trend_slope_1yr`

Slope of the linear trend in interest expense estimates over the past year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8207 (82.07%)
- Value score: Not reported

### `interest_expense_trend_slope_2yr`

Slope of the linear trend in interest expense estimates over the past two years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7338 (73.38%)
- Value score: Not reported

### `interest_expense_trend_slope_3yr`

Slope of the linear trend in interest expense estimates over the past three years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7293 (72.93%)
- Value score: Not reported

### `interest_expense_trend_slope_4yr`

Slope of the linear trend in interest expense estimates over the past four years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6126 (61.26%)
- Value score: Not reported

### `interest_expense_volatility_adjusted_2yr`

Two-year volatility-adjusted measure of interest expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6125 (61.25%)
- Value score: Not reported

### `interest_expense_volatility_adjusted_3yr`

Three-year volatility-adjusted measure of interest expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5248 (52.48%)
- Value score: Not reported

### `interest_expense_y1_asymmetry`

Asymmetry (difference between mean and median) of interest expense estimates for the current fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7548 (75.48%)
- Value score: Not reported

### `interest_expense_y1_change_3mo`

Change in current fiscal year interest expense estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.877 (87.70%)
- Value score: Not reported

### `interest_expense_y1_coeff_variation`

Coefficient of variation for interest expense estimates in the current fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7548 (75.48%)
- Value score: Not reported

### `interest_expense_y1_skewness`

Skewness of analyst estimates for interest expense in the current fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.885 (88.50%)
- Value score: Not reported

### `interest_expense_y2_change_3mo`

Change in next fiscal year interest expense estimate over the past three months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8732 (87.32%)
- Value score: Not reported

### `interest_expense_y2_coeff_variation`

Coefficient of variation for interest expense estimates in the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7499 (74.99%)
- Value score: Not reported

### `interest_expense_zscore_estimate`

Z-score of the current interest expense estimate relative to historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6528 (65.28%)
- Value score: Not reported

### `nav_actual_q1_qoq_growth`

Quarter-over-quarter growth in actual reported net asset value for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6476 (64.76%)
- Value score: Not reported

### `nav_actual_q1_yoy_growth`

Year-over-year growth in actual reported net asset value for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.535 (53.50%)
- Value score: Not reported

### `nav_estimate_cagr2y_year1`

Compound annual growth rate of net asset value estimates over the last 2 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7973 (79.73%)
- Value score: Not reported

### `nav_estimate_cagr3y_year1`

Compound annual growth rate of net asset value estimates over the last 3 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7316 (73.16%)
- Value score: Not reported

### `nav_estimate_cagr4y_year1`

Compound annual growth rate of net asset value estimates over the last 4 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6695 (66.95%)
- Value score: Not reported

### `nav_estimate_cagr5y_year1`

Compound annual growth rate of net asset value estimates over the last 5 years to the next year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6029 (60.29%)
- Value score: Not reported

### `nav_estimate_q1_asymmetry`

Asymmetry (skewness) of analyst net asset value estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4193 (41.93%)
- Value score: Not reported

### `nav_estimate_q1_change_1mo`

Change in the first quarter's net asset value estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.702 (70.20%)
- Value score: Not reported

### `nav_estimate_q1_coeff_var`

Coefficient of variation for analyst net asset value estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4193 (41.93%)
- Value score: Not reported

### `nav_estimate_q1_qoq_growth`

Quarter-over-quarter growth in net asset value estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6873 (68.73%)
- Value score: Not reported

### `nav_estimate_q1_sequential_growth`

Sequential quarter-over-quarter growth in net asset value estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.535 (53.50%)
- Value score: Not reported

### `nav_estimate_q1_skewness`

Skewness of analyst net asset value estimates for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7109 (71.09%)
- Value score: Not reported

### `nav_estimate_q1_yoy_growth`

Year-over-year growth rate in net asset value estimate for the first quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5612 (56.12%)
- Value score: Not reported

### `nav_estimate_q2_asymmetry`

Asymmetry (skewness) of analyst net asset value estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4053 (40.53%)
- Value score: Not reported

### `nav_estimate_q2_coeff_var`

Coefficient of variation for analyst net asset value estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4053 (40.53%)
- Value score: Not reported

### `nav_estimate_q2_qoq_growth`

Quarter-over-quarter growth in net asset value estimate for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7109 (71.09%)
- Value score: Not reported

### `nav_estimate_q2_skewness`

Skewness of analyst net asset value estimates for the second quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7109 (71.09%)
- Value score: Not reported

### `nav_estimate_revision_magnitude`

Magnitude of recent analyst revisions to net asset value estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8901 (89.01%)
- Value score: Not reported

### `nav_estimate_surprise_difference`

Difference between actual and consensus net asset value estimate (surprise).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6213 (62.13%)
- Value score: Not reported

### `nav_estimate_surprise_stddev`

Standard deviation of the difference between actual and consensus net asset value estimates (surprise).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6325 (63.25%)
- Value score: Not reported

### `nav_estimate_trailing_4q_sum`

Sum of the most recent four quarters of net asset value estimates (trailing twelve months).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6873 (68.73%)
- Value score: Not reported

### `nav_estimate_trend_slope_1yr`

Slope of analyst consensus net asset value estimates over the last year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7109 (71.09%)
- Value score: Not reported

### `nav_estimate_trend_slope_2yr`

Slope of analyst consensus net asset value estimates over the last 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5612 (56.12%)
- Value score: Not reported

### `nav_estimate_trend_slope_3yr`

Slope of analyst consensus net asset value estimates over the last 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5612 (56.12%)
- Value score: Not reported

### `nav_estimate_trend_slope_4yr`

Slope of analyst consensus net asset value estimates over the last 4 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4671 (46.71%)
- Value score: Not reported

### `nav_estimate_volatility_adj_2yr`

Volatility of net asset value estimates over the past 2 years, adjusted for scale or outliers.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.467 (46.70%)
- Value score: Not reported

### `nav_estimate_volatility_adj_3yr`

Volatility of net asset value estimates over the past 3 years, adjusted for outliers.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4017 (40.17%)
- Value score: Not reported

### `nav_estimate_year1_asymmetry`

Asymmetry (skewness) of analyst net asset value estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6758 (67.58%)
- Value score: Not reported

### `nav_estimate_year1_change_3mo`

Change in the next fiscal year's net asset value estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8901 (89.01%)
- Value score: Not reported

### `nav_estimate_year1_coeff_var`

Coefficient of variation for analyst net asset value estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6758 (67.58%)
- Value score: Not reported

### `nav_estimate_year1_consensus`

Consensus analyst estimate for net asset value in the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8661 (86.61%)
- Value score: Not reported

### `nav_estimate_year1_skewness`

Skewness of analyst net asset value estimates for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8992 (89.92%)
- Value score: Not reported

### `nav_estimate_year1_zscore`

Z-score of the next fiscal year's net asset value estimate relative to historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4084 (40.84%)
- Value score: Not reported

### `nav_estimate_year2_change_3mo`

Change in the second forecast year's net asset value estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8901 (89.01%)
- Value score: Not reported

### `nav_estimate_year2_coeff_var`

Coefficient of variation for analyst net asset value estimates for the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6637 (66.37%)
- Value score: Not reported

### `nav_estimate_year2_consensus`

Consensus analyst estimate for net asset value in the second forecast year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8992 (89.92%)
- Value score: Not reported

### `netprofit_actual_q1_qoq_growth`

Actual quarter-over-quarter growth for Q1 net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8967 (89.67%)
- Value score: Not reported

### `netprofit_actual_q1_yoy_growth`

Actual year-over-year growth for Q1 net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.835 (83.50%)
- Value score: Not reported

### `netprofit_estimate_trend_slope_1yr`

Slope of the 1-year consensus net profit forecast series (quarterly)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9178 (91.78%)
- Value score: Not reported

### `netprofit_estimate_trend_slope_2yr`

Slope of the combined series of consensus net profit forecasts and actuals (quarterly)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8532 (85.32%)
- Value score: Not reported

### `netprofit_estimate_trend_slope_3yr`

Slope of the current actual 1-year quarterly net profit series

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8532 (85.32%)
- Value score: Not reported

### `netprofit_estimate_trend_slope_4yr_alt`

Slope of the current actual 2-year quarterly net profit series

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7812 (78.12%)
- Value score: Not reported

### `netprofit_estimate_volatility_adj_2yr`

Volatility-adjusted projected 2-year growth in net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7812 (78.12%)
- Value score: Not reported

### `netprofit_estimate_volatility_adj_3yr`

Volatility-adjusted projected 3-year growth in net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7162 (71.62%)
- Value score: Not reported

### `netprofit_estimate_zscore`

Standardized surprise (z-score) for Q1 net profit versus consensus

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8444 (84.44%)
- Value score: Not reported

### `netprofit_q1_estimate_asymmetry`

Asymmetry of forecast Q1 net profit estimate distribution

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8492 (84.92%)
- Value score: Not reported

### `netprofit_q1_estimate_change_1mo`

1-month change in the Q1 consensus net profit forecast

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9149 (91.49%)
- Value score: Not reported

### `netprofit_q1_estimate_coeff_var`

Coefficient of variation (std/mean) of Q1 consensus net profit estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8492 (84.92%)
- Value score: Not reported

### `netprofit_q1_estimate_qoq_growth_alt`

Forecast quarter-over-quarter growth for Q1 net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9107 (91.07%)
- Value score: Not reported

### `netprofit_q1_estimate_sequential`

Sequential value of first quarter net profit consensus estimate (for time series analysis).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8349 (83.49%)
- Value score: Not reported

### `netprofit_q1_estimate_skewness`

Pearson’s skewness of forecast Q1 net profit estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9177 (91.77%)
- Value score: Not reported

### `netprofit_q1_estimate_yoy_growth`

Forecast year-over-year growth for Q1 net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8531 (85.31%)
- Value score: Not reported

### `netprofit_q2_estimate_asymmetry`

Asymmetry (difference between mean and median) of second quarter net profit consensus estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8397 (83.97%)
- Value score: Not reported

### `netprofit_q2_estimate_coeff_var`

Coefficient of variation of Q2 net profit estimates from analysts

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8397 (83.97%)
- Value score: Not reported

### `netprofit_q2_estimate_qoq_growth`

Forecast quarter-over-quarter growth for Q2 net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9177 (91.77%)
- Value score: Not reported

### `netprofit_q2_estimate_skewness`

Pearson’s skewness of forecast Q2 net profit estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9178 (91.78%)
- Value score: Not reported

### `netprofit_revision_magnitude`

Revision magnitude of median FY1 net profit estimates (Street revision magnitude)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9452 (94.52%)
- Value score: Not reported

### `netprofit_surprise_mean_diff`

Difference in net profit surprise between Q1 and Q2 (Q1 minus Q2)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.887 (88.70%)
- Value score: Not reported

### `netprofit_surprise_stddev`

Standard deviation of historical net profit surprises (actual minus consensus).

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8923 (89.23%)
- Value score: Not reported

### `netprofit_trailing_4q_estimate_alt`

Forecast trailing-twelve-month growth in net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9108 (91.08%)
- Value score: Not reported

### `netprofit_y1_cagr_2yr_alt`

Forecast FY1 net profit growth CAGR measured over 2 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8695 (86.95%)
- Value score: Not reported

### `netprofit_y1_cagr_3yr`

Forecast FY1 net profit growth CAGR measured over 3 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8099 (80.99%)
- Value score: Not reported

### `netprofit_y1_cagr_4yr`

Forecast FY1 net profit growth CAGR measured over 4 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.752 (75.20%)
- Value score: Not reported

### `netprofit_y1_cagr_5yr`

Forecast FY1 net profit growth CAGR measured over 5 years

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6959 (69.59%)
- Value score: Not reported

### `netprofit_y1_consensus_value`

Forecast FY1 net profit growth

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9282 (92.82%)
- Value score: Not reported

### `netprofit_y1_estimate_asymmetry`

Asymmetry of forecast FY1 net profit estimate distribution

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8954 (89.54%)
- Value score: Not reported

### `netprofit_y1_estimate_change_3mo`

3-month change in the FY1 consensus net profit forecast

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9452 (94.52%)
- Value score: Not reported

### `netprofit_y1_estimate_skewness_alt`

Pearson’s skewness of forecast FY1 net profit estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9498 (94.98%)
- Value score: Not reported

### `netprofit_y1_estimate_volatility_adj_1yr`

Coefficient of variation (standard deviation divided by mean) of analyst FY1 net profit estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8954 (89.54%)
- Value score: Not reported

### `netprofit_y2_consensus_value`

Forecast FY2 net profit growth

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9498 (94.98%)
- Value score: Not reported

### `netprofit_y2_estimate_change_3mo`

Three-month change in the consensus forecast for FY2 net profit

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9452 (94.52%)
- Value score: Not reported

### `netprofit_y2_estimate_coeff_var`

Coefficient of variation of FY2 net profit estimates from analysts

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8981 (89.81%)
- Value score: Not reported

### `next_fiscal_year_capex_consensus`

Consensus capital expenditure estimate for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7779 (77.79%)
- Value score: Not reported

### `next_fiscal_year_op_expense_consensus`

Consensus operating expense estimate for the next fiscal year.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8088 (80.88%)
- Value score: Not reported

### `op_expense_actual_q1_qoq_growth`

Quarter-over-quarter growth rate in actual operating expense for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7217 (72.17%)
- Value score: Not reported

### `op_expense_actual_q1_yoy_growth`

Year-over-year growth rate in actual operating expense for the most recent quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6346 (63.46%)
- Value score: Not reported

### `op_expense_estimate_q1_asymmetry`

Asymmetry (skewness) of the distribution of current quarter operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5628 (56.28%)
- Value score: Not reported

### `op_expense_estimate_q1_change_1mo`

Change in current quarter operating expense estimate over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7527 (75.27%)
- Value score: Not reported

### `op_expense_estimate_q1_coeff_var`

Coefficient of variation for current quarter operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5628 (56.28%)
- Value score: Not reported

### `op_expense_estimate_q1_qoq_growth`

Quarter-over-quarter growth rate in current quarter operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7445 (74.45%)
- Value score: Not reported

### `op_expense_estimate_q1_sequential`

Sequential value or change in current quarter operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6346 (63.46%)
- Value score: Not reported

### `op_expense_estimate_q1_skewness`

Skewness of the distribution of current quarter operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7587 (75.87%)
- Value score: Not reported

### `op_expense_estimate_q1_yoy_growth`

Year-over-year growth rate in current quarter operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6604 (66.04%)
- Value score: Not reported

### `op_expense_estimate_q2_asymmetry`

Asymmetry (skewness) of the distribution of second quarter operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5535 (55.35%)
- Value score: Not reported

### `op_expense_estimate_q2_coeff_var`

Coefficient of variation for the second quarter operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5535 (55.35%)
- Value score: Not reported

### `op_expense_estimate_q2_qoq_growth`

Quarter-over-quarter growth rate in second quarter operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7587 (75.87%)
- Value score: Not reported

### `op_expense_estimate_q2_skewness`

Skewness of the distribution of second quarter operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7587 (75.87%)
- Value score: Not reported

### `op_expense_estimate_revision_magnitude`

Magnitude of recent revisions in operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8306 (83.06%)
- Value score: Not reported

### `op_expense_estimate_trailing_12mo`

Trailing twelve month operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7446 (74.46%)
- Value score: Not reported

### `op_expense_estimate_volatility_2yr_adj`

Two-year volatility of operating expense estimates, adjusted for outliers or structural breaks.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5439 (54.39%)
- Value score: Not reported

### `op_expense_estimate_volatility_3yr_adj`

Three-year volatility of operating expense estimates, adjusted for outliers or structural breaks.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4506 (45.06%)
- Value score: Not reported

### `op_expense_estimate_y1_asymmetry`

Asymmetry (skewness) of the distribution of next fiscal year operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.615 (61.50%)
- Value score: Not reported

### `op_expense_estimate_y1_cagr_2yr`

Two-year compound annual growth rate for next fiscal year operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7198 (71.98%)
- Value score: Not reported

### `op_expense_estimate_y1_cagr_3yr`

Three-year compound annual growth rate for next fiscal year operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6042 (60.42%)
- Value score: Not reported

### `op_expense_estimate_y1_cagr_4yr`

Four-year compound annual growth rate for next fiscal year operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5115 (51.15%)
- Value score: Not reported

### `op_expense_estimate_y1_cagr_5yr`

Five-year compound annual growth rate for next fiscal year operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.417 (41.70%)
- Value score: Not reported

### `op_expense_estimate_y1_change_3mo`

Change in next fiscal year operating expense estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8306 (83.06%)
- Value score: Not reported

### `op_expense_estimate_y1_coeff_var`

Coefficient of variation for next fiscal year operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.615 (61.50%)
- Value score: Not reported

### `op_expense_estimate_y1_skewness`

Skewness of the distribution of next fiscal year operating expense estimates.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8397 (83.97%)
- Value score: Not reported

### `op_expense_estimate_y2_change_3mo`

Change in second fiscal year operating expense estimate over the past 3 months.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8304 (83.04%)
- Value score: Not reported

### `op_expense_estimate_y2_coeff_var`

Coefficient of variation for the second fiscal year operating expense estimate.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.6119 (61.19%)
- Value score: Not reported

### `op_expense_estimate_zscore`

Z-score of the current operating expense estimate relative to its historical mean and standard deviation.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5573 (55.73%)
- Value score: Not reported

### `op_expense_surprise_difference`

Difference between actual and estimated operating expense for a given period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7051 (70.51%)
- Value score: Not reported

### `op_expense_surprise_stddev`

Standard deviation of operating expense surprises over a defined period.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7142 (71.42%)
- Value score: Not reported

### `quarter1_estimate_asymmetry_gpm`

Asymmetry (third moment) of the consensus gross profit margin estimate distribution for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4886 (48.86%)
- Value score: Not reported

### `quarter1_estimate_asymmetry_nprofit`

Asymmetry (third moment) of the consensus net profit estimate distribution for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.805 (80.50%)
- Value score: Not reported

### `quarter1_estimate_asymmetry_pprofit`

Asymmetry (third moment) of the consensus pretax profit estimate distribution for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7729 (77.29%)
- Value score: Not reported

### `quarter1_estimate_change_1mo`

Change in the consensus estimate for the next quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5472 (54.72%)
- Value score: Not reported

### `quarter1_estimate_change_1mo_gpm`

Change in the consensus gross profit margin estimate for the next quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6244 (62.44%)
- Value score: Not reported

### `quarter1_estimate_change_1mo_nprofit`

Change in the consensus net profit estimate for the next quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8908 (89.08%)
- Value score: Not reported

### `quarter1_estimate_change_1mo_pprofit`

Change in the consensus pretax profit estimate for the next quarter over the past month.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8847 (88.47%)
- Value score: Not reported

### `quarter1_estimate_coeff_var_gpm`

Coefficient of variation for the consensus gross profit margin estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4886 (48.86%)
- Value score: Not reported

### `quarter1_estimate_coeff_var_nprofit`

Coefficient of variation for the consensus net profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.805 (80.50%)
- Value score: Not reported

### `quarter1_estimate_coeff_var_pprofit`

Coefficient of variation for the consensus pretax profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7729 (77.29%)
- Value score: Not reported

### `quarter1_estimate_qoq_change_gpm`

Quarter-over-quarter change in the consensus gross profit margin estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6085 (60.85%)
- Value score: Not reported

### `quarter1_estimate_qoq_change_nprofit`

Quarter-over-quarter change in the consensus net profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8859 (88.59%)
- Value score: Not reported

### `quarter1_estimate_qoq_change_pprofit`

Quarter-over-quarter change in the consensus pretax profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8773 (87.73%)
- Value score: Not reported

### `quarter1_estimate_sequential_change_nprofit`

Sequential change in the consensus net profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7969 (79.69%)
- Value score: Not reported

### `quarter1_estimate_sequential_change_pprofit`

Sequential change in the consensus pretax profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7965 (79.65%)
- Value score: Not reported

### `quarter1_estimate_skewness`

Skewness of the distribution of consensus estimates for the upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5542 (55.42%)
- Value score: Not reported

### `quarter1_estimate_skewness_gpm`

Skewness of the consensus gross profit margin estimate distribution for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6285 (62.85%)
- Value score: Not reported

### `quarter1_estimate_skewness_nprofit`

Skewness of the consensus estimate distribution for next quarter's net profit.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8945 (89.45%)
- Value score: Not reported

### `quarter1_estimate_skewness_pprofit`

Skewness of the consensus pretax profit estimate distribution for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8875 (88.75%)
- Value score: Not reported

### `quarter1_estimate_yoy_change_nprofit`

Year-over-year change in the consensus net profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8164 (81.64%)
- Value score: Not reported

### `quarter1_estimate_yoy_change_pprofit`

Year-over-year change in the consensus pretax profit estimate for the next quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8155 (81.55%)
- Value score: Not reported

### `quarter2_estimate_asymmetry_gpm`

Asymmetry (third moment) of the consensus gross profit margin estimate distribution for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4864 (48.64%)
- Value score: Not reported

### `quarter2_estimate_asymmetry_nprofit`

Asymmetry (third moment) of the consensus net profit estimate distribution for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7939 (79.39%)
- Value score: Not reported

### `quarter2_estimate_asymmetry_pprofit`

Asymmetry (third moment) of the consensus pretax profit estimate distribution for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7684 (76.84%)
- Value score: Not reported

### `quarter2_estimate_coeff_var_nprofit`

Coefficient of variation for the consensus net profit estimate for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7939 (79.39%)
- Value score: Not reported

### `quarter2_estimate_coeff_var_pprofit`

Coefficient of variation for the consensus pretax profit estimate for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7684 (76.84%)
- Value score: Not reported

### `quarter2_estimate_qoq_change_nprofit`

Quarter-over-quarter change in the consensus net profit estimate for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.8945 (89.45%)
- Value score: Not reported

### `quarter2_estimate_qoq_change_pprofit`

Quarter-over-quarter change in the consensus pretax profit estimate for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8875 (88.75%)
- Value score: Not reported

### `quarter2_estimate_skewness_gpm`

Skewness of the consensus gross profit margin estimate distribution for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6286 (62.86%)
- Value score: Not reported

### `quarter2_estimate_skewness_nprofit`

Skewness of the consensus estimate distribution for the second upcoming quarter's net profit.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8944 (89.44%)
- Value score: Not reported

### `quarter2_estimate_skewness_pprofit`

Skewness of the consensus pretax profit estimate distribution for the second upcoming quarter.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8875 (88.75%)
- Value score: Not reported

### `revenue_actual_q1_qoq_growth`

Actual Q1 revenue growth quarter over quarter

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8847 (88.47%)
- Value score: Not reported

### `revenue_actual_q1_yoy_growth`

Actual Q1 revenue growth year over year

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8333 (83.33%)
- Value score: Not reported

### `revenue_estimate_trend_slope_1yr`

Slope of the 1-year consensus revenue forecast (quarterly), indicating trend

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.909 (90.90%)
- Value score: Not reported

### `revenue_estimate_trend_slope_2yr`

Slope of the linear trend in consensus revenue estimates over the past 2 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8588 (85.88%)
- Value score: Not reported

### `revenue_estimate_trend_slope_3yr`

Slope of the linear trend in consensus revenue estimates over the past 3 years.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8537 (85.37%)
- Value score: Not reported

### `revenue_estimate_trend_slope_4yr`

Slope of the current actual 2-year revenue series (quarterly), indicating longer-term trend

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7918 (79.18%)
- Value score: Not reported

### `revenue_estimate_volatility_adj_2yr`

Volatility-adjusted 2-year projected revenue growth

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7916 (79.16%)
- Value score: Not reported

### `revenue_estimate_volatility_adj_3yr`

Volatility-adjusted 3-year projected revenue growth

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7322 (73.22%)
- Value score: Not reported

### `revenue_estimate_zscore`

Standardized z-score of the fiscal Q1 revenue surprise

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8506 (85.06%)
- Value score: Not reported

### `revenue_q1_estimate_asymmetry`

Asymmetry measure of the analyst forecast distribution for fiscal Q1 revenue

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.856 (85.60%)
- Value score: Not reported

### `revenue_q1_estimate_change_1mo`

Change in consensus forecast for fiscal Q1 revenue over the past 1 month

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9032 (90.32%)
- Value score: Not reported

### `revenue_q1_estimate_coeff_var`

Coefficient of variation (std/mean) of Q1 revenue estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.856 (85.60%)
- Value score: Not reported

### `revenue_q1_estimate_qoq_growth`

Forecast Q1 revenue growth quarter-over-quarter

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8961 (89.61%)
- Value score: Not reported

### `revenue_q1_estimate_sequential`

Difference between sequential forecast and actual revenue growth for Q1

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8313 (83.13%)
- Value score: Not reported

### `revenue_q1_estimate_skewness`

Pearson's skewness of the analyst forecast distribution for fiscal Q1 revenue

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9052 (90.52%)
- Value score: Not reported

### `revenue_q1_estimate_yoy_growth`

Forecast year-over-year growth for fiscal Q1 revenue

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8493 (84.93%)
- Value score: Not reported

### `revenue_q2_estimate_asymmetry`

Asymmetry measure of the forecast Q2 revenue estimate distribution from analysts

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8499 (84.99%)
- Value score: Not reported

### `revenue_q2_estimate_coeff_var`

Coefficient of variation (std/mean) of Q2 revenue estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8499 (84.99%)
- Value score: Not reported

### `revenue_q2_estimate_qoq_growth`

Forecast Q2 revenue growth quarter-over-quarter

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 13
- Alphas generated: 31
- Coverage: 0.9052 (90.52%)
- Value score: Not reported

### `revenue_q2_estimate_skewness`

Pearson's skewness of the analyst forecast distribution for fiscal Q2 revenue

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.906 (90.60%)
- Value score: Not reported

### `revenue_revision_magnitude`

Scaled revision magnitude of the median FY1 revenue estimate (Street Revision Magnitude)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9292 (92.92%)
- Value score: Not reported

### `revenue_surprise_mean_diff`

Difference between Q1 and Q2 revenue surprise metrics (Q1 minus Q2)

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8996 (89.96%)
- Value score: Not reported

### `revenue_surprise_stddev`

Standard deviation of revenue surprise

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9031 (90.31%)
- Value score: Not reported

### `revenue_trailing_4q_estimate`

Trailing-twelve-month forecast revenue growth

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9049 (90.49%)
- Value score: Not reported

### `revenue_y1_cagr_2yr`

Forecast compound annual growth rate to FY1 revenue measured over a 2-year horizon

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8533 (85.33%)
- Value score: Not reported

### `revenue_y1_cagr_3yr`

Forecast compound annual growth rate to FY1 revenue measured over a 3-year horizon

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7967 (79.67%)
- Value score: Not reported

### `revenue_y1_cagr_4yr`

Forecast compound annual growth rate to FY1 revenue measured over a 4-year horizon

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7417 (74.17%)
- Value score: Not reported

### `revenue_y1_cagr_5yr`

Forecast compound annual growth rate to FY1 revenue measured over a 5-year horizon

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6888 (68.88%)
- Value score: Not reported

### `revenue_y1_consensus_value`

Forecast growth for FY1 revenue

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9082 (90.82%)
- Value score: Not reported

### `revenue_y1_estimate_asymmetry`

Asymmetry measure of the forecast FY1 revenue estimate distribution from analysts

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8923 (89.23%)
- Value score: Not reported

### `revenue_y1_estimate_change_3mo`

Change in FY1 revenue consensus forecast over the past 3 months

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9301 (93.01%)
- Value score: Not reported

### `revenue_y1_estimate_coeff_var`

Coefficient of variation (std/mean) of FY1 revenue estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8923 (89.23%)
- Value score: Not reported

### `revenue_y1_estimate_skewness`

Pearson's skewness of the FY1 revenue forecast distribution

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9335 (93.35%)
- Value score: Not reported

### `revenue_y2_consensus_value`

Forecast growth for FY2 revenue

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9335 (93.35%)
- Value score: Not reported

### `revenue_y2_estimate_change_3mo`

Change in consensus forecast for FY2 revenue over the past 3 months

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9354 (93.54%)
- Value score: Not reported

### `revenue_y2_estimate_coeff_var`

Coefficient of variation (std/mean) of FY2 revenue estimates

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8974 (89.74%)
- Value score: Not reported

### `second_fiscal_year_capex_consensus`

Consensus capital expenditure estimate for the second fiscal year ahead.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8057 (80.57%)
- Value score: Not reported

### `second_fiscal_year_op_expense_consensus`

Consensus operating expense estimate for the second fiscal year ahead.

- Field type: `MATRIX`
- Dataset: `analyst_factor_signals` (Global Analyst Factor Signals)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8397 (83.97%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

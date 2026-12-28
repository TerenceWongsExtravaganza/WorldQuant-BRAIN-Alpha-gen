---
dataset_id: "analyst45"
dataset_name: "Analyst Trade Ideas"
category: "Analyst"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 60
generated_at: "2026-12-25T12:23:48+08:00"
---

# Analyst Trade Ideas (`analyst45`) data fields

**Category:** Analyst

This dataset provides a comprehensive mapping between Bloomberg IDs (BBIDs) and Refinitiv Instrument Codes (RICs), facilitating cross-platform identification of securities. It is sourced from both Bloomberg and Refinitiv, ensuring high coverage and accuracy. While not intended for general research or direct price prediction, this mapping is essential for data integration, enabling analysts and portfolio managers to link and synchronize datasets from different vendors. By ensuring consistent instrument identification, it supports robust multi-source analytics, backtesting, and the construction of unified trading universes, which are foundational for any quantitative or fundamental price movement analysis.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 60
- Users: 14
- Alphas generated: 23
- Coverage: 1 (100.00%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `absolute_price_change_today_2`

Change in the stock price since the previous day’s close

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `adjusted_bias_return`

Non-functional field; not in use

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `aggregate_realized_unrealized_return`

Sum of realised and unrealised returns for the idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `aggregate_return_excluding_fx`

Total return excluding FX effects, as a percentage of average investment

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `aggregate_return_percentage`

Total return over the idea’s lifetime expressed as a percentage of average investment

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `average_idea_age_period`

Average age of the idea limited to the period selected

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `average_trade_investment`

Time-weighted average investment

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `avg_daily_index_relative_return_pct`

Average daily return percentage had all investments been in the relative index

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `benchmark_index_return_pct`

Return had all investments been in the relative index rather than specific stocks

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `benchmark_period_final_price`

Benchmark or index price at the end of the selected performance period

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `benchmark_period_initial_price`

Benchmark or index price at the start of the selected performance period

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `closed_position_value`

Value of the realised (closed) portions of the idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `currency_rate_return`

Return generated from variations in FX

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `currency_return_percentage`

Return from variations in FX expressed as a percentage of the investment

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `event_associated_price_2`

Price applied to the investment change

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `expected_exit_price_4`

Likely exit price for the idea as set by the author

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 8
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `grouped_idea_quantity`

Number of ideas in a group, useful for grouping views

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `initial_price_including_fees`

Average initial price adjusted to include applicable fees

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `investment_currency_code_2`

Currency of the idea investment

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `investment_fx_rate`

Exchange rate between the stock and investment currencies (FX rate on the period end date)

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `investment_performance_fx_rate_2`

Exchange rate between investment and performance currencies

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `last_available_closing_price`

Last available close price for the stock

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_daily_relative_index_return_pct`

Average daily index relative return percentage

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `mean_daily_return_pct`

Average daily percent return over the lifetime of the idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `most_recent_security_price_2`

The current price of the stock in the idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `net_exposure_value`

Difference in fractional total value between long and short ideas

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `net_total_return_since_close_pct`

Daily return of the stock in percent

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `open_position_value_2`

Unrealised value of an open idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `period_final_price`

Close price on the day at the end of the selected period

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `period_initial_price`

Close price on the day before the start of the selected period

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `position_exit_price`

The price at which the idea was closed

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `present_investment_amount`

Current investment amount of the idea including all increases and partial closures

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `previous_field_value_3`

Previous value of a stop-loss percent, target price, or capital change

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `price_change_percentage_today`

Percent change in stock price since previous close of day price

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `realized_return_today`

Increase in realized return since the last market close

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `realized_return_value`

Realised return on the idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reference_index_currency_2`

Currency of the benchmark

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reference_index_fx_rate`

Exchange rate by which the benchmark will be measured

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reference_index_fx_return`

Foreign exchange return of the benchmark (movement due to FX)

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reference_index_return_2`

Return of the benchmark over the relevant period

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `reference_index_return_ex_fx_2`

Return of the author-assigned benchmark excluding foreign exchange effects

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `relative_index_return_percentage_2`

Return had all investments been in the relative index rather than specific stocks

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `relative_index_return_value_2`

Difference in return percentage between the idea and its comparative benchmark index

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `relative_return_percentage_today`

Increase in realised return since last market close

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `relative_return_today_value_2`

Increase in realised return since last market close

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `risk_adjusted_performance_alpha`

A risk-adjusted performance measure that represents the average return on a portfolio over and above the average market return

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `risk_adjusted_return_treynor`

Risk-adjusted performance ratio measuring returns earned in excess of the risk-free rate per unit of systematic risk

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `riskless_investment_rate_2`

The unrealised return on an open idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `security_trading_currency_4`

Currency in which the security is traded

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `starting_investment_amount_2`

Initial investment amount allocated to the idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `success_likelihood_score_3`

Quantitative measure of conviction assigned to the idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `systematic_risk_beta_2`

A measure of the volatility or systematic risk relative to the market updated monthly based on last 20 months

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `total_return_today`

Increase in realised return since last market close

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trade_return_percent_today`

Percentage return since last market close

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trade_transaction_fee_2`

Transaction fee charged for the idea in the calculation currency

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trading_days_since_start`

Number of trading days since the idea was submitted

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `unrealized_return_today_value_2`

Increase in unrealised return since last market close

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `unrealized_return_value`

The unrealised return on an open idea

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `updated_field_value_3`

New value set for a stop-loss percent, target price, or capital change

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `volume_weighted_initial_price`

Average share price weighted by the volume of each share purchase

- Field type: `VECTOR`
- Dataset: `analyst45` (Analyst Trade Ideas)
- Category: Analyst
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

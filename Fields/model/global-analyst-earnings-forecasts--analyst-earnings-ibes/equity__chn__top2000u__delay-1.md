---
dataset_id: "analyst_earnings_ibes"
dataset_name: "Global Analyst Earnings Forecasts"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 28
generated_at: "2026-12-25T12:21:45+08:00"
---

# Global Analyst Earnings Forecasts (`analyst_earnings_ibes`) data fields

**Category:** Model

This dataset provides comprehensive global analyst earnings forecasts, consensus estimates, and actuals for over 60,000 companies, sourced from broker and sell-side analyst submissions. It includes detailed and summary-level data on key financial metrics such as earnings per share (EPS), revenue, cash flow, and segment-level results, as well as analyst recommendations and price targets. The dataset tracks both current and historical estimates, revisions, and company-issued guidance, with extensive metadata on contributors, accounting standards, and industry classifications. By aggregating and updating analyst expectations in near real-time, this dataset enables users to monitor market sentiment, identify earnings momentum, and anticipate potential surprises—making it a valuable tool for predicting price movements and constructing quantitative investment strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 28
- Users: 82
- Alphas generated: 127
- Coverage: 0.9947 (99.47%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `closing_price_dlr1`

Daily closing price for the security, D1-delayed, point-in-time, event-masked, split- and FX-adjusted

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 65
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `closing_price_dlr2`

Closing price for the trading day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `five_day_total_return_dlr1`

Stock return over the last 5 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 25
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `five_day_total_return_dlr2`

Stock return over the last 5 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 13
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `highest_price_dlr1`

Daily highest traded price (session high) for the security, D1-delayed, point-in-time, event-masked, split- and FX-adjusted

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 13
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `highest_price_dlr2`

Highest traded price of the day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 7
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `lowest_price_dlr1`

Daily lowest traded price (session low) for the security, D1-delayed, point-in-time, event-masked, split- and FX-adjusted

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 14
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `lowest_price_dlr2`

Lowest traded price of the day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `market_capitalization_dlr1`

Market capitalization as of the as-of-date close (price × shares outstanding), D1-delayed, point-in-time, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 26
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `market_capitalization_dlr2`

Europe region market capitalization as of close (price times shares outstanding), D1-delayed, point-in-time, currency- and split-adjusted, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `one_day_total_return_dlr1`

Daily (1-day) stock return for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 10
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `one_day_total_return_dlr2`

Daily stock return (1 trading day) for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `one_twenty_day_total_return_dlr1`

Stock return over the last 120 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.982 (98.20%)
- Value score: Not reported
- Underutilized: yes

### `one_twenty_day_total_return_dlr2`

Stock return over the last 120 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.982 (98.20%)
- Value score: Not reported
- Underutilized: yes

### `opening_price_dlr1`

Daily opening price for the stock in the Europe region (D1-delayed, point-in-time, split- and FX-adjusted, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 19
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `opening_price_dlr2`

Opening price for the trading day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `shares_outstanding_dlr1`

Shares outstanding for the stock as of the as-of-date in the Europe region (D1-delayed, point-in-time, masked if unavailable)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `shares_outstanding_dlr2`

Shares outstanding as of the as-of-date, point-in-time and D1-delayed, masked when unavailable or invalid

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `sixty_day_total_return_dlr1`

Stock return over the last 60 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.9999 (99.99%)
- Value score: Not reported
- Underutilized: yes

### `sixty_day_total_return_dlr2`

Stock return over the last 60 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 16
- Coverage: 0.9999 (99.99%)
- Value score: Not reported
- Underutilized: yes

### `trading_volume_dlr1`

Total traded volume for the day, D1-delayed, point-in-time, event-masked per calendar and events

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 32
- Alphas generated: 44
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `trading_volume_dlr2`

Europe region daily traded volume, D1-delayed, point-in-time, with event and calendar masking

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `twenty_day_total_return_dlr1`

Stock return over the last 20 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 18
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `twenty_day_total_return_dlr2`

Stock return over the last 20 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 14
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `two_fifty_day_total_return_dlr1`

Stock return over the last 250 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9467 (94.67%)
- Value score: Not reported
- Underutilized: yes

### `two_fifty_day_total_return_dlr2`

Stock return over the last 250 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9467 (94.67%)
- Value score: Not reported
- Underutilized: yes

### `volume_weighted_avg_price_dlr1`

Daily volume-weighted average price, D1-delayed, point-in-time, event-masked, split- and FX-adjusted

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 16
- Coverage: 0.9974 (99.74%)
- Value score: Not reported
- Underutilized: yes

### `volume_weighted_avg_price_dlr2`

Europe region daily volume-weighted average price, D1-delayed, point-in-time, split- and currency-adjusted, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9974 (99.74%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

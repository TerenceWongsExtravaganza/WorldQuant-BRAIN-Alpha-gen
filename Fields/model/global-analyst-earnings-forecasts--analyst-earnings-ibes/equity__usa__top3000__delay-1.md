---
dataset_id: "analyst_earnings_ibes"
dataset_name: "Global Analyst Earnings Forecasts"
category: "Model"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 42
generated_at: "2026-07-24T01:19:53+08:00"
---

# Global Analyst Earnings Forecasts (`analyst_earnings_ibes`) data fields

**Category:** Model

This dataset provides comprehensive global analyst earnings forecasts, consensus estimates, and actuals for over 60,000 companies, sourced from broker and sell-side analyst submissions. It includes detailed and summary-level data on key financial metrics such as earnings per share (EPS), revenue, cash flow, and segment-level results, as well as analyst recommendations and price targets. The dataset tracks both current and historical estimates, revisions, and company-issued guidance, with extensive metadata on contributors, accounting standards, and industry classifications. By aggregating and updating analyst expectations in near real-time, this dataset enables users to monitor market sentiment, identify earnings momentum, and anticipate potential surprises—making it a valuable tool for predicting price movements and constructing quantitative investment strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 42
- Users: 12
- Alphas generated: 24
- Coverage: 0.9991 (99.91%)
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
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `closing_price_dlr2`

Closing price for the trading day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `closing_price_dlr3`

Closing price for the day (split/FX-adjusted, PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `five_day_total_return_dlr1`

Stock return over the last 5 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `five_day_total_return_dlr2`

Stock return over the last 5 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

### `five_day_total_return_dlra1`

Rolling stock return over the last 5 trading days for Europe; D1-delayed, point-in-time, split/FX-adjusted, masked if any day in the window is masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `highest_price_dlr1`

Daily highest traded price (session high) for the security, D1-delayed, point-in-time, event-masked, split- and FX-adjusted

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `highest_price_dlr2`

Highest traded price of the day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `highest_price_dlr3`

Highest trade price of the day (split/FX-adjusted, PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lowest_price_dlr1`

Daily lowest traded price (session low) for the security, D1-delayed, point-in-time, event-masked, split- and FX-adjusted

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lowest_price_dlr2`

Lowest traded price of the day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lowest_price_dlr3`

Lowest trade price of the day (split/FX-adjusted, PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `market_capitalization_dlr1`

Market capitalization as of the as-of-date close (price × shares outstanding), D1-delayed, point-in-time, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `market_capitalization_dlr2`

Europe region market capitalization as of close (price times shares outstanding), D1-delayed, point-in-time, currency- and split-adjusted, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `market_capitalization_dlr3`

Market capitalization as of the as-of-date close, computed as price × shares outstanding (PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `one_day_total_return_dlr1`

Daily (1-day) stock return for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported

### `one_day_total_return_dlr2`

Daily stock return (1 trading day) for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `one_day_total_return_dlra1`

Total return for the most recent trading day.

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `one_twenty_day_total_return_dlr1`

Stock return over the last 120 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9952 (99.52%)
- Value score: Not reported

### `one_twenty_day_total_return_dlr2`

Stock return over the last 120 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9956 (99.56%)
- Value score: Not reported

### `one_twenty_day_total_return_dlra1`

Rolling stock return over the last 120 trading days for Europe; D1-delayed, point-in-time, split/FX-adjusted, masked if any day in the window is masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `opening_price_dlr1`

Daily opening price for the stock in the Europe region (D1-delayed, point-in-time, split- and FX-adjusted, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `opening_price_dlr2`

Opening price for the trading day, split- and FX-adjusted, point-in-time and D1-delayed, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `opening_price_dlr3`

Opening price for the day (split/FX-adjusted, PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `shares_outstanding_dlr1`

Shares outstanding for the stock as of the as-of-date in the Europe region (D1-delayed, point-in-time, masked if unavailable)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `shares_outstanding_dlr2`

Shares outstanding as of the as-of-date, point-in-time and D1-delayed, masked when unavailable or invalid

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `shares_outstanding_dlr3`

Shares outstanding as of the as-of-date (PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `sixty_day_total_return_dlr1`

Stock return over the last 60 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9999 (99.99%)
- Value score: Not reported

### `sixty_day_total_return_dlr2`

Stock return over the last 60 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9999 (99.99%)
- Value score: Not reported

### `sixty_day_total_return_dlra1`

Rolling stock return over the last 60 trading days for Europe; D1-delayed, point-in-time, split/FX-adjusted, masked if any day in the window is masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `trading_volume_dlr1`

Total traded volume for the day, D1-delayed, point-in-time, event-masked per calendar and events

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `trading_volume_dlr2`

Europe region daily traded volume, D1-delayed, point-in-time, with event and calendar masking

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `trading_volume_dlr3`

Daily traded share volume for the security (PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `twenty_day_total_return_dlr1`

Stock return over the last 20 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `twenty_day_total_return_dlr2`

Stock return over the last 20 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `twenty_day_total_return_dlra1`

Rolling stock return over the last 20 trading days for Europe; D1-delayed, point-in-time, split/FX-adjusted, masked if any day in the window is masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `two_fifty_day_total_return_dlr1`

Stock return over the last 250 trading days for Americas-region equities, D1-delayed, point-in-time, split/FX-adjusted and event-masked (rolling window masked if any day is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9852 (98.52%)
- Value score: Not reported

### `two_fifty_day_total_return_dlr2`

Stock return over the last 250 trading days for Europe, D1-delayed and point-in-time, split/FX-adjusted and event-masked (masked if any day in the window is masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.987 (98.70%)
- Value score: Not reported

### `two_fifty_day_total_return_dlra1`

Rolling stock return over the last 250 trading days for Europe; D1-delayed, point-in-time, split/FX-adjusted, masked if any day in the window is masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_weighted_avg_price_dlr1`

Daily volume-weighted average price, D1-delayed, point-in-time, event-masked, split- and FX-adjusted

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9996 (99.96%)
- Value score: Not reported

### `volume_weighted_avg_price_dlr2`

Europe region daily volume-weighted average price, D1-delayed, point-in-time, split- and currency-adjusted, event-masked

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9996 (99.96%)
- Value score: Not reported

### `volume_weighted_avg_price_dlr3`

Volume-weighted average price for the day (split/FX-adjusted, PIT, D1-delayed, event-masked)

- Field type: `MATRIX`
- Dataset: `analyst_earnings_ibes` (Global Analyst Earnings Forecasts)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

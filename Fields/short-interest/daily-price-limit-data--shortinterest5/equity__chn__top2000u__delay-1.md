---
dataset_id: "shortinterest5"
dataset_name: "Daily Price Limit Data"
category: "Short Interest"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 3
generated_at: "2026-12-25T12:21:13+08:00"
---

# Daily Price Limit Data (`shortinterest5`) data fields

**Category:** Short Interest

This dataset provides daily information on stock trading halts and price limits for equities listed on the Shanghai, Shenzhen, and Hong Kong exchanges, including constituents of the CSI 300 index. It contains fields such as security identifiers, exchange codes, trade dates, and the maximum and minimum allowable prices for each stock on a given day. By tracking when stocks hit their limit up or limit down prices, as well as when trading is halted, the dataset helps identify periods of abnormal market activity, liquidity constraints, and potential price reversals. Such insights are valuable for predicting short-term price movements, managing trading risk, and developing quantitative strategies sensitive to market imbalances.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 3
- Users: 84
- Alphas generated: 173
- Coverage: 0.9997 (99.97%)
- Value score: 4

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `limit_activation_flag`

An integer code indicating the trading regime/status of a stock on a given date—typically: 0 for fully tradable/normal, 1 for limit up (trading locked at upper bound), -1 for limit down (trading locked at lower bound), 2 for halt/suspended (untradable), with all codes decoded via point-in-time codebooks

- Field type: `MATRIX`
- Dataset: `shortinterest5` (Daily Price Limit Data)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 103
- Alphas generated: 208
- Coverage: 1 (100.00%)
- Value score: Not reported
- Underutilized: yes

### `maximum_daily_price`

The exchange-determined upper price limit for a stock on a given analytic date, representing the highest price at which the stock can be traded; sentinel values (e.g., 99999.999) indicate no effective limit or non-tradable condition and should be treated as NA

- Field type: `MATRIX`
- Dataset: `shortinterest5` (Daily Price Limit Data)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 116
- Alphas generated: 255
- Coverage: 0.9995 (99.95%)
- Value score: Not reported
- Underutilized: yes

### `minimum_daily_price`

The exchange-determined lower price limit for a stock on a given analytic date, representing the lowest price at which the stock can be traded; sentinel values (e.g., 0 or 0.01) indicate no effective limit or non-tradable condition and should be treated as NA

- Field type: `MATRIX`
- Dataset: `shortinterest5` (Daily Price Limit Data)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 57
- Alphas generated: 115
- Coverage: 0.9995 (99.95%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

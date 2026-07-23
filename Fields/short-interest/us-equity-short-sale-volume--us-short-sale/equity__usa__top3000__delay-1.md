---
dataset_id: "us_short_sale"
dataset_name: "US Equity Short Sale Volume"
category: "Short Interest"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 4
generated_at: "2026-07-24T01:31:11+08:00"
---

# US Equity Short Sale Volume (`us_short_sale`) data fields

**Category:** Short Interest

This dataset provides comprehensive daily and monthly records of short sale activity across major US equity markets, including aggregate short sale volumes and total trading volumes for all exchange-listed securities. It includes detailed trade-by-trade data such as transaction time, price, and share count for each short sale, enabling granular analysis of market sentiment and trading behavior. By examining the ratio of short sale volume to total volume, analysts can identify potential mean reversion or momentum signals, assess market pressure from short sellers, and detect possible short squeezes. This information is valuable for predicting price movements, understanding market dynamics, and developing quantitative trading strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 4
- Users: 15
- Alphas generated: 22
- Coverage: 1 (100.00%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `aggregate_executed_trade_share_count`

Total number of shares traded during regular trading hours.

- Field type: `MATRIX`
- Dataset: `us_short_sale` (US Equity Short Sale Volume)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 9
- Alphas generated: 12
- Coverage: 1 (100.00%)
- Value score: Not reported

### `executed_short_trade_share_count`

Total number of shares sold short during regular trading hours.

- Field type: `MATRIX`
- Dataset: `us_short_sale` (US Equity Short Sale Volume)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 9
- Alphas generated: 12
- Coverage: 1 (100.00%)
- Value score: Not reported

### `reported_short_sale_share_quantity`

Aggregate quantity of shares sold short across all included markets.

- Field type: `MATRIX`
- Dataset: `us_short_sale` (US Equity Short Sale Volume)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 11
- Coverage: 1 (100.00%)
- Value score: Not reported

### `reported_total_trade_share_quantity`

Aggregate quantity of shares traded across all included markets.

- Field type: `MATRIX`
- Dataset: `us_short_sale` (US Equity Short Sale Volume)
- Category: Short Interest
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 8
- Alphas generated: 13
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

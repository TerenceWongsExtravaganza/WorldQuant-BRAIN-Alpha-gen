---
dataset_id: "insider_agg_matrix"
dataset_name: "Smart Insider Transaction Aggregates"
category: "Insiders"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 17
generated_at: "2026-07-24T01:30:45+08:00"
---

# Smart Insider Transaction Aggregates (`insider_agg_matrix`) data fields

**Category:** Insiders

This dataset provides a structured, matrix-format view of insider trading activity, where individual transactions by company insiders are aggregated and filtered using advanced methodologies. By summarizing key metrics such as average shares bought or sold, and applying smart filters to highlight the most relevant transactions, the dataset enables researchers and investors to efficiently identify patterns of insider behavior across companies and regions. Such aggregated insider activity is a valuable signal for predicting future price movements, as it can reveal informed trading ahead of significant corporate events or shifts in company fundamentals. The matrix structure makes it easier to incorporate these insights into quantitative models and backtesting frameworks, supporting the development of alpha-generating investment strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 17
- Users: 6
- Alphas generated: 8
- Coverage: 0.7716 (77.16%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `directional_indicator_2`

A metric indicating the overall direction or bias of enhanced insider activity.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `directional_significant_value_1`

Highest value among directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `directional_significant_value_2`

Second highest value among directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `directional_significant_value_3`

Third highest value among directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `directional_significant_value_4`

Fourth highest value among directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `significant_value_1`

Value of the most significant insider transaction.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `significant_value_2`

Value of the second most significant insider transaction.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `significant_value_3`

Value of the third most significant insider transaction.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `significant_value_4`

Value of the fourth most significant insider transaction.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_directional_significant_value_1`

Highest value among top directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_directional_significant_value_2`

Second highest value among top directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_directional_significant_value_3`

Third highest value among top directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_directional_significant_value_4`

Fourth highest value among top directional significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_significant_value_1`

Highest value among top significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_significant_value_2`

Second highest value among top significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_significant_value_3`

Third highest value among top significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

### `top_significant_value_4`

Fourth highest value among top significant insider transactions.

- Field type: `MATRIX`
- Dataset: `insider_agg_matrix` (Smart Insider Transaction Aggregates)
- Category: Insiders
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7716 (77.16%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

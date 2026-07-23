---
dataset_id: "event_stock_model"
dataset_name: "Corporate Event Driven Stock Model"
category: "Model"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 6
generated_at: "2026-07-24T01:31:00+08:00"
---

# Corporate Event Driven Stock Model (`event_stock_model`) data fields

**Category:** Model

This dataset provides a systematic stock-selection model that leverages corporate event data and machine learning techniques to predict future stock returns. It incorporates a wide range of event types, such as earnings announcements, executive changes, product launches, and structural corporate actions, and processes them using advanced feature engineering and algorithms like elastic net and xgBoost. The model outputs normalized scores and ranks for stocks based on the predictive impact of these events, enabling users to identify potential alpha opportunities and construct long/short portfolios. By capturing both fundamental and behavioral signals from event-driven market reactions, the dataset is valuable for forecasting price movements, managing risk, and enhancing quantitative investment strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 6
- Users: 5
- Alphas generated: 9
- Coverage: 0.8485 (84.85%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `company_total_market_value_3`

The total market value of a company's outstanding shares.

- Field type: `VECTOR`
- Dataset: `event_stock_model` (Corporate Event Driven Stock Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8683 (86.83%)
- Value score: Not reported

### `corporate_structure_event_score`

Model score reflecting impact of corporate structure and executive events.

- Field type: `VECTOR`
- Dataset: `event_stock_model` (Corporate Event Driven Stock Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8288 (82.88%)
- Value score: Not reported

### `corporate_structure_event_score_2`

Model score for corporate structure and executive events in the global dataset.

- Field type: `VECTOR`
- Dataset: `event_stock_model` (Corporate Event Driven Stock Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8682 (86.82%)
- Value score: Not reported

### `earnings_financial_event_score`

Model score reflecting impact of earnings, financial, and product-related events.

- Field type: `VECTOR`
- Dataset: `event_stock_model` (Corporate Event Driven Stock Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.8288 (82.88%)
- Value score: Not reported

### `earnings_financial_event_score_2`

Model score for earnings, financial, and product-related events in the global dataset.

- Field type: `VECTOR`
- Dataset: `event_stock_model` (Corporate Event Driven Stock Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.8683 (86.83%)
- Value score: Not reported

### `total_equity_market_value`

The total market value of a company’s outstanding shares.

- Field type: `VECTOR`
- Dataset: `event_stock_model` (Corporate Event Driven Stock Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8288 (82.88%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

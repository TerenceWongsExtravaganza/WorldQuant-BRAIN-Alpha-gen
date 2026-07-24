---
dataset_id: "insider_feats"
dataset_name: "Global Insider Transaction Features"
category: "Other"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 118
generated_at: "2026-07-24T09:47:40+08:00"
---

# Global Insider Transaction Features (`insider_feats`) data fields

**Category:** Other

This dataset provides comprehensive, structured features derived from global insider transactions, including purchases, sales, awards, and option exercises by company executives, directors, and major shareholders. It covers multiple regions and asset classes, with detailed metadata such as transaction type, insider role, ownership connection, trade significance, and post-transaction holdings. By aggregating and analyzing these transactions, the dataset enables the identification of potentially informative trades, such as opportunistic buying or selling, which can signal future price movements due to information asymmetry. Quantitative models and event studies built on this data can help forecast abnormal returns, enhance alpha generation, and improve risk-adjusted portfolio performance by leveraging the predictive power of insider activity.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 118
- Users: 5
- Alphas generated: 5
- Coverage: 0.5865 (58.65%)
- Value score: 7

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `buy_sell_ratio_all_10d_filled`

Ratio of purchases to sales for all insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_all_20d_filled`

Ratio of purchases to sales for all insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_all_250d_filled`

Ratio of purchases to sales for all insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_all_5d_filled`

Ratio of purchases to sales for all insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_all_60d_filled`

Ratio of purchases to sales for all insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_top20_20d_filled_2`

Ratio of purchases to sales for the top 20 insiders over 20 days, with missing data filled (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_top20_250d_filled`

Ratio of purchases to sales for the top 20 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_top20_5d_filled`

Ratio of purchases to sales for the top 20 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_top20_60d_filled`

Ratio of purchases to sales for the top 20 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_top5_20d_filled`

Ratio of purchases to sales for the top 5 insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_top5_250d_filled`

Ratio of purchases to sales for the top 5 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_ratio_top5_60d_filled`

Ratio of purchases to sales for the top 5 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_all_10d`

Ratio of purchase to sale transaction counts for all insiders over 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7086 (70.86%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_all_20d`

Ratio of purchase to sale transaction counts for all insiders over 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.735 (73.50%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_all_20d_filled`

Ratio of purchase to sale transaction counts for all insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_all_250d`

Ratio of purchase to sale transaction counts for all insiders over 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_all_250d_filled`

Ratio of purchase to sale transaction counts for all insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_all_5d_filled`

Ratio of purchase to sale transaction counts for all insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_all_60d_filled`

Ratio of purchase to sale transaction counts for all insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_10d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6331 (63.31%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_10d_filled`

Ratio of purchase to sale transaction counts for the top 20 insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_20d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6602 (66.02%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_250d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8311 (83.11%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_250d_filled`

Ratio of purchase to sale transaction counts for the top 20 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_5d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6165 (61.65%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_5d_filled`

Ratio of purchase to sale transaction counts for the top 20 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top20_60d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7339 (73.39%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_10d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5002 (50.02%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_20d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5301 (53.01%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_250d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7644 (76.44%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_250d_filled`

Ratio of purchase to sale transaction counts for the top 5 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_5d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4826 (48.26%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_5d_filled`

Ratio of purchase to sale transaction counts for the top 5 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_60d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6202 (62.02%)
- Value score: Not reported

### `buy_sell_tx_count_ratio_top5_60d_filled`

Ratio of purchase to sale transaction counts for the top 5 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_to_sell_ratio_10d`

Ratio of insider purchases to sales for all insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7086 (70.86%)
- Value score: Not reported

### `buy_to_sell_ratio_all_20d`

Ratio of insider purchases to sales for all insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.735 (73.50%)
- Value score: Not reported

### `buy_to_sell_ratio_all_250d`

Ratio of insider purchases to sales for all insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_to_sell_ratio_all_60d`

Ratio of insider purchases to sales for all insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8031 (80.31%)
- Value score: Not reported

### `buy_to_sell_ratio_top20_10d`

Ratio of purchases to sales for the top 20 insiders over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6331 (63.31%)
- Value score: Not reported

### `buy_to_sell_ratio_top20_20d`

Ratio of purchases to sales for the top 20 insiders over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6602 (66.02%)
- Value score: Not reported

### `buy_to_sell_ratio_top20_5d`

Ratio of purchases to sales for the top 20 insiders over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6165 (61.65%)
- Value score: Not reported

### `buy_to_sell_ratio_top20_60d`

Ratio of purchases to sales for the top 20 insiders over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7339 (73.39%)
- Value score: Not reported

### `buy_to_sell_ratio_top5_10d`

Ratio of purchases to sales for the top 5 insiders over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5002 (50.02%)
- Value score: Not reported

### `buy_to_sell_ratio_top5_20d`

Ratio of purchases to sales for the top 5 insiders over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5301 (53.01%)
- Value score: Not reported

### `buy_to_sell_ratio_top5_250d`

Ratio of purchases to sales for the top 5 insiders over the past 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7644 (76.44%)
- Value score: Not reported

### `buy_to_sell_ratio_top5_5d`

Ratio of purchases to sales for the top 5 insiders over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4826 (48.26%)
- Value score: Not reported

### `buy_to_sell_ratio_top5_60d`

Ratio of purchases to sales for the top 5 insiders over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.6202 (62.02%)
- Value score: Not reported

### `buy_to_sell_txn_ratio_lookback_10_filled`

Ratio of purchase to sale transactions by all insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `buy_to_sell_volume_ratio_lookback_5`

Ratio of shares purchased to sold by all insiders over a 5-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6904 (69.04%)
- Value score: Not reported

### `insider_buy_to_sell_transaction_ratio_lookback_60`

Ratio of insider purchase to sale transactions over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8031 (80.31%)
- Value score: Not reported

### `top20_buy_to_sell_txn_ratio_lookback_20_filled`

Ratio of purchase to sale transactions by top 20 insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `top20_buy_to_sell_txn_ratio_lookback_60_filled`

Ratio of purchase to sale transactions by top 20 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `top20_buy_to_sell_volume_ratio_lookback_10_filled`

Ratio of shares purchased to sold by top 20 insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `top20_buy_to_sell_volume_ratio_lookback_250`

Ratio of shares purchased to sold by top 20 insiders over a 250-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8311 (83.11%)
- Value score: Not reported

### `top20_buy_tx_count_10d`

Number of purchase transactions by the top 20 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0932 (9.32%)
- Value score: Not reported

### `top20_buy_tx_count_10d_2`

Number of purchase transactions by the top 20 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0932 (9.32%)
- Value score: Not reported

### `top20_buy_tx_count_20d`

Number of purchase transactions by the top 20 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1037 (10.37%)
- Value score: Not reported

### `top20_buy_tx_count_20d_2`

Number of purchase transactions by the top 20 insiders over the last 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1037 (10.37%)
- Value score: Not reported

### `top20_buy_tx_count_250d`

Number of purchase transactions by the top 20 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2515 (25.15%)
- Value score: Not reported

### `top20_buy_tx_count_250d_2`

Number of purchase transactions by the top 20 insiders over the last 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2515 (25.15%)
- Value score: Not reported

### `top20_buy_tx_count_5d`

Number of purchase transactions by the top 20 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0865 (8.65%)
- Value score: Not reported

### `top20_buy_tx_count_5d_2`

Number of purchase transactions by the top 20 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0865 (8.65%)
- Value score: Not reported

### `top20_buy_tx_count_60d`

Number of purchase transactions by the top 20 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1388 (13.88%)
- Value score: Not reported

### `top20_buy_tx_count_60d_2`

Number of purchase transactions by the top 20 insiders over the last 60 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1388 (13.88%)
- Value score: Not reported

### `top20_insider_sale_count_60d`

Number of sale transactions by the top 20 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6904 (69.04%)
- Value score: Not reported

### `top20_sale_tx_count_10d`

Number of sale transactions by the top 20 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5943 (59.43%)
- Value score: Not reported

### `top20_sale_tx_count_10d_2`

Number of sale transactions by the top 20 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5943 (59.43%)
- Value score: Not reported

### `top20_sale_tx_count_20d`

Number of sale transactions by the top 20 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6194 (61.94%)
- Value score: Not reported

### `top20_sale_tx_count_20d_2`

Number of sale transactions by the top 20 insiders over the last 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6194 (61.94%)
- Value score: Not reported

### `top20_sale_tx_count_250d`

Number of sale transactions by the top 20 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7882 (78.82%)
- Value score: Not reported

### `top20_sale_tx_count_250d_2`

Number of sale transactions by the top 20 insiders over the last 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7882 (78.82%)
- Value score: Not reported

### `top20_sale_tx_count_5d`

Number of sale transactions by the top 20 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5799 (57.99%)
- Value score: Not reported

### `top20_sale_tx_count_5d_2`

Number of sale transactions by the top 20 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5799 (57.99%)
- Value score: Not reported

### `top20_sale_tx_count_60d`

Number of sale transactions by the top 20 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6904 (69.04%)
- Value score: Not reported

### `top5_buy_to_sell_txn_ratio_lookback_10_filled`

Ratio of purchase to sale transactions by top 5 insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `top5_buy_to_sell_txn_ratio_lookback_20_filled`

Ratio of purchase to sale transactions by top 5 insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `top5_buy_to_sell_volume_ratio_lookback_5_filled`

Ratio of shares purchased to sold by top 5 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8833 (88.33%)
- Value score: Not reported

### `top5_buy_tx_count_10d`

Number of purchase transactions by the top 5 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0734 (7.34%)
- Value score: Not reported

### `top5_buy_tx_count_10d_2`

Number of purchase transactions by the top 5 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0734 (7.34%)
- Value score: Not reported

### `top5_buy_tx_count_20d`

Number of purchase transactions by the top 5 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0821 (8.21%)
- Value score: Not reported

### `top5_buy_tx_count_20d_2`

Number of purchase transactions by the top 5 insiders over the last 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0821 (8.21%)
- Value score: Not reported

### `top5_buy_tx_count_250d`

Number of purchase transactions by the top 5 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2054 (20.54%)
- Value score: Not reported

### `top5_buy_tx_count_5d`

Number of purchase transactions by the top 5 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0679 (6.79%)
- Value score: Not reported

### `top5_buy_tx_count_5d_2`

Number of purchase transactions by the top 5 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.0679 (6.79%)
- Value score: Not reported

### `top5_buy_tx_count_60d`

Number of purchase transactions by the top 5 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1108 (11.08%)
- Value score: Not reported

### `top5_buy_tx_count_60d_2`

Number of purchase transactions by the top 5 insiders over the last 60 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1108 (11.08%)
- Value score: Not reported

### `top5_insider_buy_count_250d`

Number of purchase transactions by the top 5 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2054 (20.54%)
- Value score: Not reported

### `top5_insider_sale_transaction_count_lookback_20`

Number of sale transactions by top 5 insiders over a 20-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4859 (48.59%)
- Value score: Not reported

### `top5_insider_sale_transaction_count_lookback_250`

Number of sale transactions by top 5 insiders over a 250-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7142 (71.42%)
- Value score: Not reported

### `top5_insider_sale_transaction_count_lookback_60`

Number of sale transactions by top 5 insiders over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5707 (57.07%)
- Value score: Not reported

### `top5_insider_sale_volume_lookback_250`

Total shares sold by top 5 insiders over a 250-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7142 (71.42%)
- Value score: Not reported

### `top5_sale_tx_count_10d`

Number of sale transactions by the top 5 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4588 (45.88%)
- Value score: Not reported

### `top5_sale_tx_count_10d_2`

Number of sale transactions by the top 5 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4588 (45.88%)
- Value score: Not reported

### `top5_sale_tx_count_20d`

Number of sale transactions by the top 5 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4859 (48.59%)
- Value score: Not reported

### `top5_sale_tx_count_5d`

Number of sale transactions by the top 5 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4438 (44.38%)
- Value score: Not reported

### `top5_sale_tx_count_5d_2`

Number of sale transactions by the top 5 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4438 (44.38%)
- Value score: Not reported

### `top5_sale_tx_count_60d`

Number of sale transactions by the top 5 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5707 (57.07%)
- Value score: Not reported

### `total_buy_tx_count_10d`

Total number of insider purchase transactions over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1856 (18.56%)
- Value score: Not reported

### `total_buy_tx_count_20d_2`

Total number of insider purchase transactions over the past 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2043 (20.43%)
- Value score: Not reported

### `total_buy_tx_count_250d`

Total number of insider purchase transactions over the past 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4448 (44.48%)
- Value score: Not reported

### `total_buy_tx_count_250d_2`

Total number of insider purchase transactions over the past 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.4448 (44.48%)
- Value score: Not reported

### `total_buy_tx_count_5d`

Total number of insider purchase transactions over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1728 (17.28%)
- Value score: Not reported

### `total_buy_tx_count_5d_2`

Total number of insider purchase transactions over the past 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1728 (17.28%)
- Value score: Not reported

### `total_buy_tx_count_60d`

Total number of insider purchase transactions over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2662 (26.62%)
- Value score: Not reported

### `total_insider_buy_count_20d`

Total number of insider purchase transactions over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2043 (20.43%)
- Value score: Not reported

### `total_insider_purchase_count_lookback_10`

Total number of insider purchase transactions over a 10-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.1856 (18.56%)
- Value score: Not reported

### `total_insider_purchase_count_lookback_60`

Total number of insider purchase transactions over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.2662 (26.62%)
- Value score: Not reported

### `total_insider_sale_count_20d`

Total number of insider sale transactions over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6716 (67.16%)
- Value score: Not reported

### `total_insider_sale_transaction_count_lookback_5`

Total number of insider sale transactions over a 5-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6318 (63.18%)
- Value score: Not reported

### `total_insider_sale_transaction_count_lookback_60`

Total number of insider sale transactions over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.739 (73.90%)
- Value score: Not reported

### `total_insider_sale_volume_lookback_10`

Total shares sold by all insiders over a 10-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6469 (64.69%)
- Value score: Not reported

### `total_insider_sale_volume_lookback_20`

Total shares sold by all insiders over a 20-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6716 (67.16%)
- Value score: Not reported

### `total_sale_tx_count_10d`

Total number of insider sale transactions over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6469 (64.69%)
- Value score: Not reported

### `total_sale_tx_count_250d`

Total number of insider sale transactions over the past 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.828 (82.80%)
- Value score: Not reported

### `total_sale_tx_count_250d_2`

Total number of insider sale transactions over the past 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.828 (82.80%)
- Value score: Not reported

### `total_sale_tx_count_5d`

Total number of insider sale transactions over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.6318 (63.18%)
- Value score: Not reported

### `total_sale_tx_count_60d`

Total number of insider sale transactions over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.739 (73.90%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

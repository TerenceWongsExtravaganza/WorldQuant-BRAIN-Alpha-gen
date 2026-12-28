---
dataset_id: "insider_feats"
dataset_name: "Global Insider Transaction Features"
category: "Other"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 118
generated_at: "2026-12-25T12:21:25+08:00"
---

# Global Insider Transaction Features (`insider_feats`) data fields

**Category:** Other

This dataset provides comprehensive, structured features derived from global insider transactions, including purchases, sales, awards, and option exercises by company executives, directors, and major shareholders. It covers multiple regions and asset classes, with detailed metadata such as transaction type, insider role, ownership connection, trade significance, and post-transaction holdings. By aggregating and analyzing these transactions, the dataset enables the identification of potentially informative trades, such as opportunistic buying or selling, which can signal future price movements due to information asymmetry. Quantitative models and event studies built on this data can help forecast abnormal returns, enhance alpha generation, and improve risk-adjusted portfolio performance by leveraging the predictive power of insider activity.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 118
- Users: 16
- Alphas generated: 23
- Coverage: 0.5808 (58.08%)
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
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_all_20d_filled`

Ratio of purchases to sales for all insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_all_250d_filled`

Ratio of purchases to sales for all insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 33
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_all_5d_filled`

Ratio of purchases to sales for all insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_all_60d_filled`

Ratio of purchases to sales for all insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 25
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_top20_20d_filled_2`

Ratio of purchases to sales for the top 20 insiders over 20 days, with missing data filled (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_top20_250d_filled`

Ratio of purchases to sales for the top 20 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_top20_5d_filled`

Ratio of purchases to sales for the top 20 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_top20_60d_filled`

Ratio of purchases to sales for the top 20 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_top5_20d_filled`

Ratio of purchases to sales for the top 5 insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_top5_250d_filled`

Ratio of purchases to sales for the top 5 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_ratio_top5_60d_filled`

Ratio of purchases to sales for the top 5 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_all_10d`

Ratio of purchase to sale transaction counts for all insiders over 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_all_20d`

Ratio of purchase to sale transaction counts for all insiders over 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_all_20d_filled`

Ratio of purchase to sale transaction counts for all insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_all_250d`

Ratio of purchase to sale transaction counts for all insiders over 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_all_250d_filled`

Ratio of purchase to sale transaction counts for all insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_all_5d_filled`

Ratio of purchase to sale transaction counts for all insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_all_60d_filled`

Ratio of purchase to sale transaction counts for all insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_10d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_10d_filled`

Ratio of purchase to sale transaction counts for the top 20 insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_20d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_250d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 7
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_250d_filled`

Ratio of purchase to sale transaction counts for the top 20 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_5d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_5d_filled`

Ratio of purchase to sale transaction counts for the top 20 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top20_60d`

Ratio of purchase to sale transaction counts for the top 20 insiders over 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_10d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_20d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_250d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_250d_filled`

Ratio of purchase to sale transaction counts for the top 5 insiders over 250 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_5d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_5d_filled`

Ratio of purchase to sale transaction counts for the top 5 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_60d`

Ratio of purchase to sale transaction counts for the top 5 insiders over 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_sell_tx_count_ratio_top5_60d_filled`

Ratio of purchase to sale transaction counts for the top 5 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_10d`

Ratio of insider purchases to sales for all insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_all_20d`

Ratio of insider purchases to sales for all insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_all_250d`

Ratio of insider purchases to sales for all insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_all_60d`

Ratio of insider purchases to sales for all insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top20_10d`

Ratio of purchases to sales for the top 20 insiders over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top20_20d`

Ratio of purchases to sales for the top 20 insiders over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top20_5d`

Ratio of purchases to sales for the top 20 insiders over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top20_60d`

Ratio of purchases to sales for the top 20 insiders over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top5_10d`

Ratio of purchases to sales for the top 5 insiders over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top5_20d`

Ratio of purchases to sales for the top 5 insiders over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top5_250d`

Ratio of purchases to sales for the top 5 insiders over the past 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 8
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top5_5d`

Ratio of purchases to sales for the top 5 insiders over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_ratio_top5_60d`

Ratio of purchases to sales for the top 5 insiders over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_txn_ratio_lookback_10_filled`

Ratio of purchase to sale transactions by all insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `buy_to_sell_volume_ratio_lookback_5`

Ratio of shares purchased to sold by all insiders over a 5-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `insider_buy_to_sell_transaction_ratio_lookback_60`

Ratio of insider purchase to sale transactions over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_to_sell_txn_ratio_lookback_20_filled`

Ratio of purchase to sale transactions by top 20 insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_to_sell_txn_ratio_lookback_60_filled`

Ratio of purchase to sale transactions by top 20 insiders over 60 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_to_sell_volume_ratio_lookback_10_filled`

Ratio of shares purchased to sold by top 20 insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_to_sell_volume_ratio_lookback_250`

Ratio of shares purchased to sold by top 20 insiders over a 250-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_10d`

Number of purchase transactions by the top 20 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_10d_2`

Number of purchase transactions by the top 20 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_20d`

Number of purchase transactions by the top 20 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_20d_2`

Number of purchase transactions by the top 20 insiders over the last 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_250d`

Number of purchase transactions by the top 20 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_250d_2`

Number of purchase transactions by the top 20 insiders over the last 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_5d`

Number of purchase transactions by the top 20 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_5d_2`

Number of purchase transactions by the top 20 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_60d`

Number of purchase transactions by the top 20 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_buy_tx_count_60d_2`

Number of purchase transactions by the top 20 insiders over the last 60 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_insider_sale_count_60d`

Number of sale transactions by the top 20 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_10d`

Number of sale transactions by the top 20 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_10d_2`

Number of sale transactions by the top 20 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_20d`

Number of sale transactions by the top 20 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_20d_2`

Number of sale transactions by the top 20 insiders over the last 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_250d`

Number of sale transactions by the top 20 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_250d_2`

Number of sale transactions by the top 20 insiders over the last 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_5d`

Number of sale transactions by the top 20 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_5d_2`

Number of sale transactions by the top 20 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top20_sale_tx_count_60d`

Number of sale transactions by the top 20 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_to_sell_txn_ratio_lookback_10_filled`

Ratio of purchase to sale transactions by top 5 insiders over 10 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_to_sell_txn_ratio_lookback_20_filled`

Ratio of purchase to sale transactions by top 5 insiders over 20 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_to_sell_volume_ratio_lookback_5_filled`

Ratio of shares purchased to sold by top 5 insiders over 5 days, with missing data filled.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_10d`

Number of purchase transactions by the top 5 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_10d_2`

Number of purchase transactions by the top 5 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_20d`

Number of purchase transactions by the top 5 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_20d_2`

Number of purchase transactions by the top 5 insiders over the last 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_250d`

Number of purchase transactions by the top 5 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_5d`

Number of purchase transactions by the top 5 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_5d_2`

Number of purchase transactions by the top 5 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_60d`

Number of purchase transactions by the top 5 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_buy_tx_count_60d_2`

Number of purchase transactions by the top 5 insiders over the last 60 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_insider_buy_count_250d`

Number of purchase transactions by the top 5 insiders over the last 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_insider_sale_transaction_count_lookback_20`

Number of sale transactions by top 5 insiders over a 20-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_insider_sale_transaction_count_lookback_250`

Number of sale transactions by top 5 insiders over a 250-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_insider_sale_transaction_count_lookback_60`

Number of sale transactions by top 5 insiders over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_insider_sale_volume_lookback_250`

Total shares sold by top 5 insiders over a 250-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_sale_tx_count_10d`

Number of sale transactions by the top 5 insiders over the last 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_sale_tx_count_10d_2`

Number of sale transactions by the top 5 insiders over the last 10 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_sale_tx_count_20d`

Number of sale transactions by the top 5 insiders over the last 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_sale_tx_count_5d`

Number of sale transactions by the top 5 insiders over the last 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_sale_tx_count_5d_2`

Number of sale transactions by the top 5 insiders over the last 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `top5_sale_tx_count_60d`

Number of sale transactions by the top 5 insiders over the last 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_buy_tx_count_10d`

Total number of insider purchase transactions over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_buy_tx_count_20d_2`

Total number of insider purchase transactions over the past 20 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_buy_tx_count_250d`

Total number of insider purchase transactions over the past 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_buy_tx_count_250d_2`

Total number of insider purchase transactions over the past 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_buy_tx_count_5d`

Total number of insider purchase transactions over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_buy_tx_count_5d_2`

Total number of insider purchase transactions over the past 5 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_buy_tx_count_60d`

Total number of insider purchase transactions over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_buy_count_20d`

Total number of insider purchase transactions over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_purchase_count_lookback_10`

Total number of insider purchase transactions over a 10-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_purchase_count_lookback_60`

Total number of insider purchase transactions over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_sale_count_20d`

Total number of insider sale transactions over the past 20 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_sale_transaction_count_lookback_5`

Total number of insider sale transactions over a 5-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_sale_transaction_count_lookback_60`

Total number of insider sale transactions over a 60-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_sale_volume_lookback_10`

Total shares sold by all insiders over a 10-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_insider_sale_volume_lookback_20`

Total shares sold by all insiders over a 20-day period.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_sale_tx_count_10d`

Total number of insider sale transactions over the past 10 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_sale_tx_count_250d`

Total number of insider sale transactions over the past 250 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_sale_tx_count_250d_2`

Total number of insider sale transactions over the past 250 days (alternate calculation).

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_sale_tx_count_5d`

Total number of insider sale transactions over the past 5 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

### `total_sale_tx_count_60d`

Total number of insider sale transactions over the past 60 days.

- Field type: `VECTOR`
- Dataset: `insider_feats` (Global Insider Transaction Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5808 (58.08%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

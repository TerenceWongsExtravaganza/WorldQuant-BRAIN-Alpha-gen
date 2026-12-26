---
dataset_id: "other561"
dataset_name: "Retail trading activities from Virtual Portfolios"
category: "Other"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 141
generated_at: "2026-12-25T12:23:13+08:00"
---

# Retail trading activities from Virtual Portfolios (`other561`) data fields

**Category:** Other

This dataset aggregates daily rebalancing actions from over 1.6 million Chinese retail investors using virtual portfolios since 2013, covering more than 100 million buy and sell transactions. It provides detailed metrics such as the number of users and portfolios buying or selling each stock, portfolio weights, traded shares, transaction prices, and user experience levels. By tracking sentiment-like indicators (e.g., net buy/sell users, first-time buyers) and confidence metrics, the dataset offers a unique lens into retail investor behavior and conviction. These insights can be used to gauge market sentiment, identify momentum shifts, and anticipate price movements in A-share stocks, making it a valuable resource for quantitative models and trading strategies focused on retail-driven market dynamics in China.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 141
- Users: 606
- Alphas generated: 1,355
- Coverage: 0.9961 (99.61%)
- Value score: 4

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `oth561_basic_stat_buy_portfolio_num`

Number of portfolios that buy the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 98
- Alphas generated: 146
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_buy_rebalancing_num`

Number of rebalancing actions that buy the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 54
- Alphas generated: 68
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_buy_rebalancing_price_avg`

Average execution price of rebalancing trades that buy the stock on that day (CNY)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 26
- Alphas generated: 42
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_buy_rebalancing_price_median`

Median execution price of rebalancing trades that buy the stock on that day (CNY)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 22
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_buy_rebalancing_share`

Total shares bought via rebalancing actions for the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 17
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_buy_rebalancing_value`

Total market value of rebalancing actions that buy the stock on that day (CNY)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 42
- Alphas generated: 63
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_buy_rebalancing_weight`

Total portfolio weight flow from buy rebalancing actions for the stock (percent terms)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 105
- Alphas generated: 175
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_buy_user_num`

Number of distinct users who buy the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 151
- Alphas generated: 305
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_first_buy_user_num`

Number of users who buy the stock for the first time on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 178
- Alphas generated: 308
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_net_buy_portfolio_num`

Number of portfolios whose net activity is buying the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 114
- Alphas generated: 239
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_net_buy_user_num`

Number of distinct users whose net activity is buying the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 333
- Alphas generated: 813
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_net_sell_portfolio_num`

Number of portfolios whose net activity is selling the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 45
- Alphas generated: 94
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_net_sell_user_num`

Number of distinct users whose net activity is selling the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 124
- Alphas generated: 323
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_portfolio_num`

Number of portfolios that sell the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 36
- Alphas generated: 49
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_rebalancing_num`

Number of rebalancing actions that sell the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 38
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_rebalancing_price_avg`

Average execution price of rebalancing trades that sell the stock on that day (CNY)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 30
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_rebalancing_price_median`

Median execution price of rebalancing trades that sell the stock on that day (CNY)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 18
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_rebalancing_share`

Total shares sold via rebalancing actions for the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 14
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_rebalancing_value`

Total market value of rebalancing actions that sell the stock on that day (CNY)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 38
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_rebalancing_weight`

Total weight of of rebalancing actions that sell the stock

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 51
- Alphas generated: 86
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_sell_user_num`

Number of unique users who sold the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 61
- Alphas generated: 148
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_total_active_portfolio_num`

Total number of portfolios that are active in trading (buy or sell) the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 61
- Alphas generated: 133
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_total_active_user_num`

Total number of distinct users active in trading (buy or sell) the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 209
- Alphas generated: 497
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_total_rebalancing_num`

Total number of rebalancing actions (buy or sell) for the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 33
- Alphas generated: 57
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_total_rebalancing_share`

Total shares traded via rebalancing actions (buy and sell) for the stock on that day

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_basic_stat_total_rebalancing_value`

Total market value of all rebalancing trades (buy and sell) for the stock on that day (CNY)

- Field type: `MATRIX`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 33
- Alphas generated: 54
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_portfolio_num`

Number of portfolios in this cohort that executed buy actions for the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 39
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_rebalancing_num`

Count of buy rebalancing events for the stock within this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 15
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_rebalancing_price_avg`

Average execution price of buy rebalancing trades within this cohort

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_rebalancing_price_median`

Median execution price of buy rebalancing trades within this cohort

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_rebalancing_share`

Total shares bought via rebalancing within this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_rebalancing_value`

Total monetary value (CNY) of buy rebalancing trades within this cohort

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_rebalancing_weight`

Sum of portfolio weight percentages from buy rebalancing within this cohort (collected separately from shares)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 12
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_buy_user_num`

Number of distinct users in this cohort who bought the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 18
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_first_buy_user_num`

Number of users in this cohort buying the stock for the first time

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 19
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_net_buy_portfolio_num`

Number of portfolios in this cohort that were net buyers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 20
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_net_buy_user_num`

Number of users in this cohort who were net buyers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 55
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_net_sell_portfolio_num`

Number of portfolios in this cohort that were net sellers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_net_sell_user_num`

Number of users in this cohort who were net sellers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 28
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_portfolio_num`

Number of portfolios in this cohort that executed sell actions for the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_rebalancing_num`

Count of sell rebalancing events for the stock within this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_rebalancing_price_avg`

Average execution price of sell rebalancing trades within this cohort

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_rebalancing_price_median`

Median execution price of sell rebalancing trades within this cohort

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_rebalancing_share`

Total shares sold via rebalancing within this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_rebalancing_value`

Total monetary value (CNY) of sell rebalancing trades within this cohort

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_rebalancing_weight`

Sum of portfolio weight percentages from sell rebalancing within this cohort

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_sell_user_num`

Number of distinct users in this cohort who sold the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_total_active_portfolio_num`

Total portfolios in this cohort that traded (buy or sell) the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 17
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_total_active_user_num`

Total users in this cohort that traded (buy or sell) the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 25
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_total_rebalancing_num`

Total number of rebalancing events (buy or sell) for the stock within this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_total_rebalancing_share`

Total shares traded via rebalancing (buy or sell) within this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_division_total_rebalancing_value`

Total market value of rebalancing actions trade(buy or sell) the stock

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_experience_level`

User experience bucket by days since first rebalancing (e.g., 1=Novice <20 days; 2=Intermediate; 3=Advanced; 5=Expert)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 25
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_portfolio_num`

Number of portfolios that bought the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 17
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_rebalancing_num`

Number of rebalancing actions that bought the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 14
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_rebalancing_price_avg`

Average execution price of buy rebalancing trades for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_rebalancing_price_median`

Median execution price of buy rebalancing trades for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_rebalancing_share`

Total shares of rebalancing actions that buy the stock

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_rebalancing_value`

Total market value of buy rebalancing actions for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_rebalancing_weight`

Total portfolio weight flow associated with buy rebalancing actions (percent); weight data collected separately from shares

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_buy_user_num`

Number of unique users who bought the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_first_buy_user_num`

Number of users who bought the stock for the first time on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 12
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_net_buy_portfolio_num`

Number of portfolios that were net buyers of the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_net_buy_user_num`

Number of users who were net buyers of the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 18
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_net_sell_portfolio_num`

Number of portfolios that were net sellers of the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_net_sell_user_num`

Number of unique users in the industry cohort who net sold the stock on that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_portfolio_num`

Number of portfolios that sold the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_rebalancing_num`

Number of rebalancing actions that sold the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_rebalancing_price_avg`

Average execution price of sell rebalancing trades for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_rebalancing_price_median`

Median execution price of sell rebalancing trades for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_rebalancing_share`

Total shares sold via rebalancing actions for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_rebalancing_value`

Total market value of sell rebalancing actions for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_rebalancing_weight`

Total portfolio weight flow associated with sell rebalancing actions (percent), collected separately from shares

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_sell_user_num`

Number of unique users who sold the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_total_active_portfolio_num`

Total number of active portfolios that traded (bought or sold) the stock on the day (within this user-industry cohort)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_total_active_user_num`

Total number of unique active users who traded (bought or sold) the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 16
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_total_rebalancing_num`

Total number of rebalancing actions (buys and sells) for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_total_rebalancing_share`

Total shares traded via all rebalancing actions (buys and sells) for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_division_total_rebalancing_value`

Total market value of all rebalancing trades (buys and sells) for the stock on the day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_industry_level`

Cohort label indicating the user’s level of unique industries traded (bought/sold) over a 20-trading-day rolling window (e.g., 1=Low, 2=Medium, 3=High, etc.)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 18
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_portfolio_num`

Number of portfolios that bought the stock that day within the user rebalancing cohort segment

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_rebalancing_num`

Number of rebalancing actions that buy the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_rebalancing_price_avg`

Average execution price in CNY of rebalancing actions that buy the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_rebalancing_price_median`

Median execution price of rebalancing buy trades for the stock that day within the user rebalancing cohort segment

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_rebalancing_share`

Total number of shares bought via rebalancing actions that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_rebalancing_value`

Total market value in CNY of rebalancing actions that buy the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_rebalancing_weight`

Total additive portfolio weight from buy rebalancing actions that day (percentage), collected separately from share data (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_buy_user_num`

Number of users who buy the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_first_buy_user_num`

Number of users who buy the stock for the first time that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_net_buy_portfolio_num`

Number of portfolios that are net buyers of the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_net_buy_user_num`

Number of users who are net buyers of the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 23
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_net_sell_portfolio_num`

Number of portfolios that are net sellers of the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_net_sell_user_num`

Number of users who are net sellers of the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_portfolio_num`

Number of portfolios that sell the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_rebalancing_num`

Number of rebalancing actions that sell the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_rebalancing_price_avg`

Average execution price in CNY of rebalancing actions that sell the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_rebalancing_price_median`

Median execution price in CNY of rebalancing actions that sell the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_rebalancing_share`

Total number of shares sold via rebalancing actions that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_rebalancing_value`

Total market value in CNY of rebalancing actions that sell the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_rebalancing_weight`

Total portfolio weight of rebalancing sell actions for the stock that day within the user rebalancing cohort segment

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_sell_user_num`

Number of users who sell the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_total_active_portfolio_num`

Total number of distinct portfolios that traded (bought or sold) the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_total_active_user_num`

Total number of distinct users who traded (bought or sold) the stock that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_total_rebalancing_num`

Total number of rebalancing actions (buy and sell) that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_total_rebalancing_share`

Total number of shares traded in rebalancing actions (buy and sell) that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_division_total_rebalancing_value`

Total market value in CNY of all rebalancing actions (buy and sell) that day (within this cohort segment)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_rebalancing_level`

Cohort level indicating users’ rebalancing activity frequency over a 20-trading-day rolling window

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 37
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_portfolio_num`

Number of distinct portfolios in this user_stock_level cohort that bought the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 15
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_rebalancing_num`

Number of buy rebalancing events for this stock by this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 21
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_rebalancing_price_avg`

Average execution price of buy rebalancing trades by this cohort (CNY)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_rebalancing_price_median`

Median execution price of buy rebalancing trades by this cohort (CNY)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_rebalancing_share`

Total shares bought via rebalancing by this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_rebalancing_value`

Total traded value of buy rebalancing by this cohort (CNY)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_rebalancing_weight`

Total portfolio-weight flow from buy rebalancing actions by this cohort (percent; collected separately from shares)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_buy_user_num`

Number of distinct users in this user_stock_level cohort that bought the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 20
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_first_buy_user_num`

Number of users in this cohort who bought the stock for the first time that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_net_buy_portfolio_num`

Number of portfolios in this cohort that were net buyers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_net_buy_user_num`

Number of users in this cohort that were net buyers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 43
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_net_sell_portfolio_num`

Number of portfolios in this cohort that were net sellers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_net_sell_user_num`

Number of users in this cohort that were net sellers of the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_portfolio_num`

Number of distinct portfolios in this user_stock_level cohort that sold the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_rebalancing_num`

Number of sell rebalancing events for this stock by this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_rebalancing_price_avg`

Average execution price of sell rebalancing trades by this cohort (CNY)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_rebalancing_price_median`

Median execution price of sell rebalancing trades by this cohort (CNY)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_rebalancing_share`

Total shares sold via rebalancing by this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_rebalancing_value`

Total traded value of sell rebalancing by this cohort (CNY)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_rebalancing_weight`

Total portfolio-weight flow from sell rebalancing actions by this cohort (percent)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_sell_user_num`

Number of distinct users in this user_stock_level cohort that sold the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_total_active_portfolio_num`

Total number of distinct portfolios in this cohort that bought or sold the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_total_active_user_num`

Total number of distinct users in this cohort that bought or sold the stock that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 8
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_total_rebalancing_num`

Total number of rebalancing actions (buy or sell) on the stock by this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_total_rebalancing_share`

Total shares traded (buy plus sell) via rebalancing by this cohort that day

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_division_total_rebalancing_value`

Total market value of rebalancing actions trade(buy or sell) the stock

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `oth561_user_stock_level`

The level of user bought/selled unique stocks number (20 trading days rolling window

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 20
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `post_rebalance_holding_percent`

Percentage of the portfolio’s value held in this stock after the rebalancing (scaled 0–100)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 24
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `pre_rebalance_holding_percent`

Percentage of the portfolio’s value held in this stock before the rebalancing (scaled 0–100)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `rebalance_execution_price`

Execution price of the rebalancing trade in CNY per share

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `rebalance_record_validity_flag`

Record validity flag: 1=valid, 0=invalid (e.g., non-A-share, missing IDs, invalid values, logical errors)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `record_validity_flag`

Record validity flag (1=valid, 0=invalid/filtered)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `transaction_execution_price`

Execution price per share of this rebalancing trade in CNY

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

### `transaction_share_quantity`

Number of shares traded in this rebalancing (may be fractional)

- Field type: `VECTOR`
- Dataset: `other561` (Retail trading activities from Virtual Portfolios)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9961 (99.61%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "model31"
dataset_name: "Earnings Quality Model"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 148
generated_at: "2026-12-25T12:19:50+08:00"
---

# Earnings Quality Model (`model31`) data fields

**Category:** Model

This dataset offers a global, quantitative model that evaluates the sustainability and quality of company earnings by decomposing past earnings into sustainable and non-sustainable components. It includes a wide range of financial metrics such as accruals, cash flow, asset turnover, debt-to-equity, and various profitability ratios, along with percentile ranks and region-based comparisons. The model is designed to identify companies likely to experience high or low earnings sustainability over the next twelve months, making it a valuable tool for predicting future price movements. By highlighting firms with strong or weak earnings quality, the dataset supports the development of alpha-generating strategies and risk management frameworks.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 148
- Users: 194
- Alphas generated: 402
- Coverage: 0.9382 (93.82%)
- Value score: 3

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `accrual_factor_score_change_1d`

Change in Accruals component percentile rank over 1 day

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.988 (98.80%)
- Value score: Not reported
- Underutilized: yes

### `accrual_factor_score_change_1fy`

Change in Accruals component percentile rank over 1 fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5934 (59.34%)
- Value score: Not reported
- Underutilized: yes

### `accrual_factor_score_change_1q`

Change in Accruals component percentile rank over 1 quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 15
- Coverage: 0.9301 (93.01%)
- Value score: Not reported
- Underutilized: yes

### `accrual_factor_score_current`

Current percentile rank (1–100) for the Accruals component of the Earnings Quality model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 114
- Alphas generated: 235
- Coverage: 0.988 (98.80%)
- Value score: Not reported
- Underutilized: yes

### `accrual_factor_score_prev_year`

Percentile rank for Accruals component in the prior year, reflecting earnings quality related to accruals (higher score is better)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7395 (73.95%)
- Value score: Not reported
- Underutilized: yes

### `accrual_factor_score_previous_quarter`

Prior quarter percentile rank (1–100) for the Accruals component

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9415 (94.15%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_ratio_last_quarter`

Amount of revenue generated per unit of assets during the last quarter; Net Revenue divided by Total Assets

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 34
- Coverage: 0.9881 (98.81%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_ratio_last_year`

Amount of revenue generated per unit of assets during the last fiscal year; calculated as Net Revenue divided by Total Assets

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 18
- Coverage: 0.9967 (99.67%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_ratio_prev_quarter`

Amount of revenue generated per unit of assets during the prior fiscal quarter; Net Revenue divided by Total Assets

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.9744 (97.44%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_ratio_prev_year`

Asset turnover ratio for the prior fiscal year, calculated as Net Revenue divided by Total Assets

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 6
- Coverage: 0.9964 (99.64%)
- Value score: Not reported
- Underutilized: yes

### `asset_utilization_ratio_trailing_4q`

Amount of revenue generated per unit of assets over the trailing four quarters; Net Revenue divided by Total Assets

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 17
- Coverage: 0.9329 (93.29%)
- Value score: Not reported
- Underutilized: yes

### `auditor_switch_indicator_prev_year`

Whether the company changed its external auditor during the last fiscal year (1 = yes, 0 = no)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 5
- Coverage: 0.9965 (99.65%)
- Value score: Not reported
- Underutilized: yes

### `auditor_switch_indicator_prev_year_backfill`

Indicator (1/0) whether the company changed its auditing firm in the preceding year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.9969 (99.69%)
- Value score: Not reported
- Underutilized: yes

### `average_net_operating_assets_last_quarter`

Average net operating assets in millions for the last completed fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9962 (99.62%)
- Value score: Not reported
- Underutilized: yes

### `book_value_per_share_last_quarter`

Book value per share at the end of the last completed quarter: total book value divided by shares outstanding

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 12
- Coverage: 0.9954 (99.54%)
- Value score: Not reported
- Underutilized: yes

### `book_value_per_share_last_year`

Book value per share at the end of the last completed fiscal year: total book value divided by shares outstanding

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 12
- Coverage: 0.9968 (99.68%)
- Value score: Not reported
- Underutilized: yes

### `book_value_per_share_prev_quarter`

Book value per share at the end of the prior quarter: total book value divided by shares outstanding

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9818 (98.18%)
- Value score: Not reported
- Underutilized: yes

### `book_value_per_share_prev_year`

Book value per share at the end of the prior fiscal year: total book value divided by shares outstanding

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 9
- Coverage: 0.9968 (99.68%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_factor_score_change_1d`

Change in Cash Flow component percentile rank over 1 day

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9875 (98.75%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_factor_score_change_1fy`

Change in Cash Flow component percentile rank over 1 fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5889 (58.89%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_factor_score_change_1q`

Change in percentile rank for Cash Flow factors over one quarter (higher scores indicate stronger cash flow quality)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 28
- Coverage: 0.9292 (92.92%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_factor_score_current`

Current percentile rank (1–100) for the Cash Flow component of the Earnings Quality model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 58
- Coverage: 0.9875 (98.75%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_factor_score_prev_quarter`

Prior quarter percentile rank (1–100) for the Cash Flow component

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9408 (94.08%)
- Value score: Not reported
- Underutilized: yes

### `cashflow_factor_score_prev_year`

Percentile rank for Cash Flow component in the prior year, assessing quality of reported cash flows (higher is better)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7374 (73.74%)
- Value score: Not reported
- Underutilized: yes

### `dividend_yield_percent_current`

Current dividend yield: dividends per share as a percentage of market price per share, representing annualized yield at the most recent period

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 75
- Alphas generated: 124
- Coverage: 0.9846 (98.46%)
- Value score: Not reported
- Underutilized: yes

### `dividends_per_share_last_quarter`

Total cash dividends declared per share for both common and preferred stock during the last completed quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9778 (97.78%)
- Value score: Not reported
- Underutilized: yes

### `dividends_per_share_last_year`

Total cash dividends declared per share for both common and preferred stock during the last completed fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9853 (98.53%)
- Value score: Not reported
- Underutilized: yes

### `dividends_per_share_trailing_4q`

Total cash dividends declared per share for both common and preferred stock over the trailing four quarters

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 6
- Coverage: 0.876 (87.60%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_rank_change_1d`

Change in Earnings Quality region percentile rank over 1 day

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.988 (98.80%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_rank_change_1fy`

Change in Earnings Quality region percentile rank over 1 fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5938 (59.38%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_rank_change_1q`

Change in Earnings Quality region percentile rank over 1 quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 35
- Coverage: 0.9303 (93.03%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_raw_score_current`

Current raw Earnings Quality Region Rank before beta neutralization; higher scores mean better earnings quality compared to other stocks in the country

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 30
- Coverage: 0.988 (98.80%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_raw_score_prev_quarter`

Unadjusted (raw) Earnings Quality Region Rank for the prior quarter, before statistical normalization

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 18
- Coverage: 0.9416 (94.16%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_region_rank_current`

Current Earnings Quality percentile rank (1–100) within the region; higher is better

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 44
- Alphas generated: 82
- Coverage: 0.988 (98.80%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_region_rank_prev_quarter`

Prior quarter Earnings Quality percentile rank (1–100) within the region

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9416 (94.16%)
- Value score: Not reported
- Underutilized: yes

### `earnings_quality_region_rank_prev_year`

Percentile rank of Earnings Quality in the region for the prior year, where 100 is highest quality and 1 is lowest

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.7401 (74.01%)
- Value score: Not reported
- Underutilized: yes

### `free_cash_flow_last_quarter`

Free Cash Flow generated in the last quarter (CFO minus Capital Expenditures), reported in millions of local currency

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9932 (99.32%)
- Value score: Not reported
- Underutilized: yes

### `free_cash_flow_last_year`

Free cash flow (in millions of local currency) for the last completed fiscal year: operating cash flow minus capital expenditures

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.9968 (99.68%)
- Value score: Not reported
- Underutilized: yes

### `free_cash_flow_trailing_4q`

Free Cash Flow generated over the trailing four quarters (CFO minus Capital Expenditures), reported in millions of local currency

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 15
- Coverage: 0.9749 (97.49%)
- Value score: Not reported
- Underutilized: yes

### `free_cash_flow_year_to_date`

Year-to-date free cash flow (in millions of local currency): operating cash flow minus capital expenditures for the current fiscal year to date

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9962 (99.62%)
- Value score: Not reported
- Underutilized: yes

### `gross_profit_margin_last_quarter`

Gross margin percentage for the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 24
- Coverage: 0.9768 (97.68%)
- Value score: Not reported
- Underutilized: yes

### `gross_profit_margin_last_year`

Gross margin percentage for the most recent fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.9934 (99.34%)
- Value score: Not reported
- Underutilized: yes

### `gross_profit_margin_prev_quarter`

Gross margin percentage for the prior fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 14
- Coverage: 0.9634 (96.34%)
- Value score: Not reported
- Underutilized: yes

### `gross_profit_margin_prev_year`

Gross margin percentage for the previous fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 0.9933 (99.33%)
- Value score: Not reported
- Underutilized: yes

### `gross_profit_margin_trailing_4q`

Gross margin percentage over the trailing four quarters

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9143 (91.43%)
- Value score: Not reported
- Underutilized: yes

### `leverage_ratio_last_quarter`

Long-term Debt to Total Equity ratio for the last quarter; higher means more financial leverage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 15
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `leverage_ratio_last_year`

Long-term Debt to Total Equity ratio for the last year; higher ratio indicates greater leverage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9969 (99.69%)
- Value score: Not reported
- Underutilized: yes

### `leverage_ratio_prev_quarter`

Ratio of long-term debt to total equity for the prior fiscal quarter, indicating financial leverage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9907 (99.07%)
- Value score: Not reported
- Underutilized: yes

### `leverage_ratio_prev_year`

Ratio of long-term debt to total equity for the prior fiscal year, indicating financial leverage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported
- Underutilized: yes

### `market_to_book_ratio_current`

Current price-to-book ratio: market price per share divided by book value per share for the most recent period

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 56
- Alphas generated: 86
- Coverage: 0.994 (99.40%)
- Value score: Not reported
- Underutilized: yes

### `market_to_book_ratio_last_quarter`

Price-to-book ratio at the end of the last completed quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9879 (98.79%)
- Value score: Not reported
- Underutilized: yes

### `market_to_book_ratio_last_year`

Price-to-book ratio at the end of the last completed fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9441 (94.41%)
- Value score: Not reported
- Underutilized: yes

### `market_to_book_ratio_prev_quarter`

Price-to-book ratio as of the prior quarter: market price per share divided by book value per share at prior quarter end

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9638 (96.38%)
- Value score: Not reported
- Underutilized: yes

### `market_to_book_ratio_prev_year`

Price-to-book ratio as of the prior fiscal year end

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8892 (88.92%)
- Value score: Not reported
- Underutilized: yes

### `market_to_sales_ratio_current`

Current price-to-sales ratio: market price per share divided by sales per share for the most recent period

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 31
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `market_to_sales_ratio_last_quarter`

Price-to-sales ratio at the end of the last completed quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9892 (98.92%)
- Value score: Not reported
- Underutilized: yes

### `market_to_sales_ratio_last_year`

Price-to-sales ratio at the end of the last completed fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.945 (94.50%)
- Value score: Not reported
- Underutilized: yes

### `market_to_sales_ratio_prev_quarter`

Price-to-sales ratio as of the prior quarter: market price per share divided by sales per share at prior quarter end

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9619 (96.19%)
- Value score: Not reported
- Underutilized: yes

### `market_to_sales_ratio_prev_year`

Price-to-sales ratio as of the prior fiscal year end

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.8903 (89.03%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_acc_chg_1_day`

Change in accruals component percentile rank for the company compared to the prior day; 100 is largest positive change, 1 is largest negative change

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9875 (98.75%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_acc_chg_1_fy`

1-year change in the Accruals component percentile rank (1–100; higher is better)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.5932 (59.32%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_acc_chg_1_qtr`

Change in Accruals Component percentile rank over the past quarter (region-relative, 1=worst, 100=best)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9297 (92.97%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_acc_prior_qtr`

Percentile score (1-100) for Accruals Component relative to region for prior quarter; higher is better earning quality

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9411 (94.11%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_acc_prior_y`

Percentile rank reflecting only the Accruals factors of the Earnings Quality Model for the prior fiscal year, where 100 is best

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7393 (73.93%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_ass_tvr_last_qtr`

Asset turnover ratio for the last quarter; net revenue divided by total assets

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.9877 (98.77%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_ass_tvr_last_y`

Revenue generated per unit of total assets (Asset Turnover = Net Revenue/Total Assets) for the last year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9963 (99.63%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_ass_tvr_prior_qtr`

Revenue generated per unit of total assets (Asset Turnover = Net Revenue/Total Assets) for the prior quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.974 (97.40%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_ass_tvr_prior_y`

Asset turnover ratio for the prior fiscal year; net revenue divided by total assets

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.996 (99.60%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_ass_tvr_t4q`

Revenue generated per unit of total assets (Asset Turnover = Net Revenue/Total Assets) over the trailing 4 quarters

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9325 (93.25%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_bv_share_last_qtr`

Book value per share for the last completed fiscal quarter, calculated as total shareholder equity divided by shares outstanding

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9949 (99.49%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_bv_share_last_y`

Book value per share as of last completed fiscal year (book value divided by shares outstanding)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9964 (99.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_bv_share_prior_qtr`

Book value per share in the prior quarter, i.e., book value divided by total shares outstanding

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9813 (98.13%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_bv_share_prior_y`

Book value per share as reported for the previous fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9963 (99.63%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_cf_chg_1_day`

1-day change in percentile rank for Cash Flow component of the Earnings Quality Model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9871 (98.71%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_cf_chg_1_fy`

Change in percentile rank over prior fiscal year for cash flow factors in Earnings Quality Model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.5887 (58.87%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_cf_chg_1_qtr`

Change in percentile rank over the last quarter for the cash flow factors of Earnings Quality Model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9288 (92.88%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_cf_prior_qtr`

Prior quarter percentile rank reflecting cash flow factors of the Earnings Quality Model for the company; 100 is best, 1 is worst

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9404 (94.04%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_cf_prior_y`

Prior year percentile rank reflecting cash flow factors of the Earnings Quality Model for the company; 100 is best, 1 is worst

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7372 (73.72%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dps_last_qtr`

All cash dividends declared per share (common and preferred stock) by the company in the last quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9774 (97.74%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dps_last_y`

Total cash dividends per share declared in the last fiscal year, including both common and preferred shares

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9849 (98.49%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dps_t4q`

Total cash dividends declared over the trailing four quarters, on both common and preferred stock, per share

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.8758 (87.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dse_last_qtr`

Ratio of long-term debt to total equity for the last quarter; higher values indicate greater leverage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9954 (99.54%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dse_last_y`

Ratio of long-term debt to total equity for the last fiscal year, measuring company leverage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9964 (99.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dse_prior_qtr`

Ratio of long-term debt to total equity for the prior quarter, measuring company leverage for that period

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9903 (99.03%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dse_prior_y`

Ratio of long-term debt to total equity for the prior year; higher values indicate greater leverage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9964 (99.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dty_mm_fcf`

Year-to-date free cash flow (operations minus capex), in millions

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_dy_pct_current`

Current dividend yield percentage, calculated as dividends per share divided by current share price

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 49
- Coverage: 0.9842 (98.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_erq_raw_prior_qtr`

Prior quarter Earnings Quality region rank before beta neutralization (1–100, higher = better)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9412 (94.12%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_erq_re_rk_chg_1_day`

1-day change in the regional percentile rank based on the Earnings Quality Model, comparing the security to all other securities in the same region

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9876 (98.76%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_erq_re_rk_chg_1_fy`

Change in Earnings Quality Region Rank over the past fiscal year (1=worst, 100=best improvement)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.5936 (59.36%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_erq_re_rk_chg_1_qtr`

Change in Earnings Quality Region Rank over the past quarter (1=worst, 100=best improvement)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 13
- Coverage: 0.9298 (92.98%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_erq_re_rk_prior_qtr`

Percentile rank of earnings quality for the prior quarter compared to peers in the same region, with higher scores signaling better earnings quality

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9412 (94.12%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_erq_re_rk_prior_y`

Percentile rank of earnings quality from the prior year, comparing to others in the same region, higher scores indicate higher earnings quality

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7398 (73.98%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_fcf_mm_last_qtr`

Free Cash Flow in millions for the last completed fiscal quarter, calculated as cash from operations minus capital expenditures

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9927 (99.27%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_fcf_mm_last_y`

Free Cash Flow in millions for the most recently completed fiscal year, calculated as cash from operations minus capital expenditures

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.9964 (99.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_gm_pct_last_qtr`

Gross margin percentage for the last completed fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9763 (97.63%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_gm_pct_last_y`

Gross margin percentage for the last fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9929 (99.29%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_gm_pct_prior_qtr`

Gross margin percentage for the prior (most recent previous) fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.963 (96.30%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_gm_pct_prior_y`

Gross margin percentage for the prior year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9929 (99.29%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_gm_pct_t4q`

Gross margin percentage for the trailing four quarters

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9138 (91.38%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_gva`

Average net operating assets in millions for the last quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_oe_chg_1_day`

1-day change in the Operating Efficiency component percentile rank of the Earnings Quality model (1–100; higher is better)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9875 (98.75%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_oe_chg_1_fy`

1-year change in the Operating Efficiency component percentile rank of the Earnings Quality model (1–100; higher is better)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.5894 (58.94%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_oe_chg_1_qtr`

Change in the Operating Efficiency Component percentile rank compared to the prior quarter; indicates improvement or deterioration in operating efficiency

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 18
- Coverage: 0.9295 (92.95%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_oe_prior_qtr`

Prior quarter percentile rank reflecting operating efficiency factors of the Earnings Quality Model for the company; 100 is best, 1 is worst

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9409 (94.09%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_oe_prior_y`

Prior year percentile rank reflecting operating efficiency factors of the Earnings Quality Model for the company; 100 is best, 1 is worst

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7365 (73.65%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_om_pct_last_qtr`

Operating margin percentage for the last quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 13
- Coverage: 0.9953 (99.53%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_om_pct_last_y`

Operating profit margin for the last completed fiscal year; operating income divided by revenue, as a percentage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9964 (99.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_om_pct_prior_qtr`

Operating margin percentage for the prior quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9817 (98.17%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_om_pct_prior_y`

Operating margin percentage for the prior year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9963 (99.63%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_om_pct_t4q`

Operating margin percentage measured over the trailing four quarters

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9323 (93.23%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pb_current`

Current price to book ratio

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 14
- Coverage: 0.9936 (99.36%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pb_last_qtr`

Price-to-book ratio for the last fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 3
- Coverage: 0.9875 (98.75%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pb_last_y`

Price-to-book ratio for the last fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9436 (94.36%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pb_prior_qtr`

Price-to-book ratio for the prior quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9634 (96.34%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pb_prior_y`

Prior year price-to-book ratio

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.8888 (88.88%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pricesales_current`

Current price-to-sales ratio

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9954 (99.54%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pricesales_last_qtr`

Price-to-sales ratio for the last quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 18
- Coverage: 0.9887 (98.87%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pricesales_last_y`

Price-to-sales ratio for the last fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9446 (94.46%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pricesales_prior_qtr`

Prior quarter price-to-sales ratio

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9614 (96.14%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_pricesales_prior_y`

Price-to-sales ratio for the prior year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.8898 (88.98%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_q4t_mm_fcf`

Free cash flow from operations (CF from Ops minus capex) summed over the trailing four quarters, in millions of local currency

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9745 (97.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_roe_pct_last_qtr`

Return on equity percentage for the last fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9849 (98.49%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_roe_pct_last_y`

Return on equity percentage for the last completed fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.9963 (99.63%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_roe_pct_prior_qtr`

Return on equity percentage for the prior quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9731 (97.31%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_roe_pct_prior_y`

Return on equity percentage for the prior year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.996 (99.60%)
- Value score: Not reported
- Underutilized: yes

### `mdl31_roe_pct_t4q`

Return on equity over the trailing four quarters, as a percentage

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.931 (93.10%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_last_quarter`

Operating margin percentage for the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 17
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_last_year`

Operating margin percentage for the most recent fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9968 (99.68%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_prev_quarter`

Operating margin percentage for the prior fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9821 (98.21%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_prev_year`

Operating margin percentage for the previous fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9967 (99.67%)
- Value score: Not reported
- Underutilized: yes

### `operating_profit_margin_trailing_4q`

Operating margin percentage over the trailing four quarters

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9328 (93.28%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_change_1d`

1 day change in percentile rank for Operating Efficiency factors in the Earnings Quality Model (higher is more operationally efficient vs. peers)

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.988 (98.80%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_change_1fy`

1 year change in percentile rank for Operating Efficiency factors in the Earnings Quality Model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.5896 (58.96%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_change_1q`

1 quarter change in percentile rank for Operating Efficiency factors in the Earnings Quality Model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 44
- Alphas generated: 94
- Coverage: 0.9299 (92.99%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_current`

Current percentile rank (1–100) for the Operating Efficiency component of the Earnings Quality model

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 19
- Coverage: 0.988 (98.80%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_prev_quarter`

Prior quarter percentile rank (1–100) for the Operating Efficiency component

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9414 (94.14%)
- Value score: Not reported
- Underutilized: yes

### `operational_efficiency_score_prev_year`

Prior year percentile rank (1–100) for the Operating Efficiency component

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.7368 (73.68%)
- Value score: Not reported
- Underutilized: yes

### `return_on_equity_percent_last_quarter`

Return on equity percentage for the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9853 (98.53%)
- Value score: Not reported
- Underutilized: yes

### `return_on_equity_percent_last_year`

Return on equity percentage for the most recent fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9967 (99.67%)
- Value score: Not reported
- Underutilized: yes

### `return_on_equity_percent_prev_quarter`

Return on equity percentage for the prior fiscal quarter

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.9736 (97.36%)
- Value score: Not reported
- Underutilized: yes

### `return_on_equity_percent_prev_year`

Return on equity percentage for the previous fiscal year

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9964 (99.64%)
- Value score: Not reported
- Underutilized: yes

### `return_on_equity_percent_trailing_4q`

Return on equity percentage over the trailing four quarters

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9315 (93.15%)
- Value score: Not reported
- Underutilized: yes

### `star_eq_accruals_rank`

Current percentile rank for Accruals Component of Earnings Quality Model; higher scores indicate healthier accruals structure

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 33
- Alphas generated: 65
- Coverage: 0.9875 (98.75%)
- Value score: Not reported
- Underutilized: yes

### `star_eq_cashflow_rank`

Current percentile score (1-100) for Cash Flow factors, region-relative; higher is better earnings quality

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 39
- Coverage: 0.9871 (98.71%)
- Value score: Not reported
- Underutilized: yes

### `star_eq_ope_rank`

Current value of percentile rank reflecting Operating Efficiency factors in Earnings Quality; 100=highest rated stock

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 80
- Coverage: 0.9875 (98.75%)
- Value score: Not reported
- Underutilized: no

### `star_eq_rank`

Earnings Quality region rank before beta neutralization (1–100, higher = better) for the current period

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 28
- Alphas generated: 45
- Coverage: 0.9876 (98.76%)
- Value score: Not reported
- Underutilized: no

### `star_eq_region_rank`

Current percentile rank for earnings quality, comparing the security to all others in the same region, higher scores mean better earnings quality

- Field type: `MATRIX`
- Dataset: `model31` (Earnings Quality Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 36
- Coverage: 0.9876 (98.76%)
- Value score: Not reported
- Underutilized: no

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "model170"
dataset_name: "Asia Technical and Fundamental ranking model"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 11
generated_at: "2026-12-25T12:22:07+08:00"
---

# Asia Technical and Fundamental ranking model (`model170`) data fields

**Category:** Model

This dataset provides comprehensive daily fundamental analysis and equity ratings for over 40,000 companies across Asian markets. It includes a wide range of metrics such as implied valuation, price ranges, relative valuation to peers, share price performance classifications, and detailed breakdowns of operating models, earnings leverage, margin drivers, and growth expectations. The dataset also covers corporate actions like dividend changes, share buybacks, and M&A activity, as well as assessments of accounting quality, dividend quality, and sustainability of returns. By offering both quantitative scores and qualitative classifications, this dataset enables investors and analysts to identify undervalued or overvalued stocks, spot companies with strong or deteriorating fundamentals, and anticipate potential price movements based on changes in financial health, corporate actions, and peer-relative performance.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 11
- Users: 70
- Alphas generated: 114
- Coverage: 0.9653 (96.53%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `annual_price_peak`

The highest share price of the stock in the past 52 weeks as of the given date

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `annual_price_trough`

The lowest share price of the stock in the past 52 weeks as of the given date

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `composite_fundamental_score`

Composite score evaluating company’s fundamental quality relative to peers, across valuation, operations, and diagnostics; updated daily

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 0
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `dividend_quality_composite_score`

Overall numerical score (not relative) evaluating the company’s current dividend quality, historical trend, and dividend coverage (scored 0-100 where higher is better)

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 42
- Alphas generated: 0
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `implied_price_range_maximum`

Implied maximum share price threshold estimated by CapitalCube analytical models

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 0
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `implied_price_range_minimum`

CapitalCube model's implied minimum price range for the company's stock

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `latest_implied_valuation_price`

CapitalCube's model-derived implied price for the company's stock as of the most recent date

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 75
- Alphas generated: 168
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `price_position_within_annual_range`

Current share price’s position relative to the 52-week price range (e.g., high, median, low)

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 0
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `prior_close_price`

The most recent closing price of the company's stock prior to the current date

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 36
- Alphas generated: 69
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `recent_dividend_yield_pct`

Most recent dividend yield percentage for the company’s stock

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 56
- Alphas generated: 118
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

### `recent_earnings_momentum_score`

Recent average score of earnings quality or momentum, scaled 0-100

- Field type: `VECTOR`
- Dataset: `model170` (Asia Technical and Fundamental ranking model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 95
- Alphas generated: 203
- Coverage: 0.9653 (96.53%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

---
dataset_id: "model175"
dataset_name: "China Fundamentals and Technicals Model"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 424
generated_at: "2026-12-25T12:18:50+08:00"
---

# China Fundamentals and Technicals Model (`model175`) data fields

**Category:** Model

This dataset provides over 200 quantitative factors for Chinese equities, spanning fundamental, technical, analyst, and price-volume metrics. It includes daily updated measures such as profitability ratios, growth rates, valuation multiples, analyst ratings and forecasts, momentum indicators, liquidity metrics, and risk statistics. The breadth of coverage across financial statement data, market-derived signals, and analyst sentiment enables robust multi-factor modeling for stock selection, risk management, and alpha generation. Researchers and investors can use these factors to build predictive models, identify outperforming stocks, and enhance portfolio construction in the China A-share market.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 424
- Users: 1,589
- Alphas generated: 6,475
- Coverage: 0.9734 (97.34%)
- Value score: 1

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `bond_liability_to_asset_ratio`

Ratio of bonds payable to total assets, measuring leverage from bond financing

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 40
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `illiquidity_turnover_ratio`

Ratio of daily return to turnover value over the last 20 days, indicating stock illiquidity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 294
- Alphas generated: 770
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_01am`

10-day simple moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 54
- Alphas generated: 112
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_01ame`

10-day exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 35
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_01amev`

10-day exponential moving average of trading volume, providing a smoothed representation of average volume with greater weight on recent days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 48
- Alphas generated: 84
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_01dtsv`

Standard deviation of trading volume over the past 10 days, quantifies volatility or variability of volume within that period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 83
- Alphas generated: 173
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_01icc`

10-day Commodity Channel Index, a momentum indicator showing deviation from statistical mean over 10 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 27
- Alphas generated: 124
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_021am`

120-day simple moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 22
- Alphas generated: 89
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_021ame`

120-day exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 26
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02am`

20-day simple moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 60
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02ame`

20-day exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 23
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02amvt`

20-day moving average of turnover value (total traded value), providing a smoothed measure of daily trading activity over 20 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 239
- Alphas generated: 534
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02da`

20-day Accumulation/Distribution Line, i.e., the value of the Accumulation/Distribution Line calculated over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 26
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02dca`

Accumulation/Distribution indicator calculated over the past 20 trading days, reflecting price-volume trends

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 78
- Alphas generated: 118
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02dtsv`

Standard deviation of trading volume over the past 20 days, indicates medium-term volume volatility

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 85
- Alphas generated: 198
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02dtsvt`

Standard deviation of turnover value over the last 20 days, representing volatility of trading activity value over that period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 291
- Alphas generated: 645
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02icc`

20-day Commodity Channel Index, a momentum indicator showing deviation from statistical mean over 20 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 30
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02rc`

A 20-day price movement indicator comparing aggregate buying and selling forces relative to the mid-price over the past 20 days, often used for trend or momentum analysis

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 13
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02sqdj`

20-day relative strength to the market, calculating how a stock's performance over the last 20 days compares to that of the broader market, useful for short-term strength evaluation

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 36
- Coverage: 0.9962 (99.62%)
- Value score: Not reported
- Underutilized: no

### `mdl175_02vbo`

On-balance volume calculated over the past 20 trading days, indicating medium-term cumulative volume flow based on price changes

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 44
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_06am`

60-day simple moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 17
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_06ame`

60-day exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 30
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_21ame`

12-day exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 10
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_21amev`

12-day exponential moving average of trading volume, used as a technical indicator for volume trends

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 24
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_21cr`

The 12-day rate of change, a momentum indicator showing the percentage change in price over the past 12 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 24
- Coverage: 0.9945 (99.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_21crlp`

12-day price linear regression coefficient, indicating the slope of the best-fit line over the last 12 days, measuring medium-term price trend

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 16
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_21rtsr`

Relative strength measured over the last 12 months, usually versus the market or a benchmark, to assess one-year performance momentum

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 19
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_21tvp`

12-day average Price-Volume Trend, which smooths or averages the PVT over a 12-day window

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 15
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_405rtsr`

Relative strength over the last 504 trading days (about two years), indicating the medium-term historical outperformance or underperformance versus a benchmark

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 14
- Coverage: 0.9984 (99.84%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_41rta`

14-day average true range, a volatility indicator based on price movement over 14 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 22
- Alphas generated: 45
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_41vme`

14-day Ease of Movement Value, a technical indicator combining price and volume to gauge how easily a security's price moves over the past 14 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 27
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_42cr`

The 24-day rate of change, a momentum indicator showing the percentage change in price over the past 24 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 46
- Coverage: 0.9932 (99.32%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_42rtsr`

Relative strength measured over the last 24 months, typically compared to a benchmark, indicating long-term performance momentum

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 75
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_5am`

5-day simple moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 21
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_5ame`

5-day exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 31
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_5amev`

5-day exponential moving average of trading volume for short-term trend detection in volume

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 82
- Alphas generated: 92
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_5aor`

Average return on assets over five years, i.e., mean ROA for the past 5 fiscal years

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 18
- Coverage: 0.9768 (97.68%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_5icc`

5-day Commodity Channel Index, a momentum indicator showing deviation from statistical mean over 5 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 21
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_5ptc`

5-year average dividend yield

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 29
- Coverage: 0.8091 (80.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_5pte`

Five-year average earnings to price ratio, i.e., mean E/P over past five years

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 27
- Coverage: 0.8556 (85.56%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_62ame`

26-day exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 16
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_62amev`

26-day exponential moving average of trading volume, used to identify longer term volume trends in technical analysis

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 29
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6amvt`

6-day moving average of turnover value, summarizing recent trading activity in terms of traded value over the last 6 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 39
- Alphas generated: 66
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6crlp`

6-day price linear regression coefficient, indicating the slope of the best-fit line over the last 6 days, measuring short-term price trend

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 31
- Alphas generated: 91
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6da`

6-day Accumulation/Distribution Line, i.e., the value of the Accumulation/Distribution Line calculated over the most recent 6 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 12
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6dca`

Accumulation/Distribution indicator calculated over the past 6 trading days, reflecting price-volume trends

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 82
- Alphas generated: 223
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6dtsvt`

Standard deviation of turnover value over the last 6 days, measuring short-term volatility in trading value

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 72
- Alphas generated: 115
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6rta`

6-day average true range, a volatility indicator based on price movement over 6 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 31
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6tvp`

6-day average Price-Volume Trend, which smooths or averages the PVT over a 6-day window

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 27
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6vbo`

On-balance volume calculated over the past 6 trading days, reflecting short-term cumulative buying/selling pressure

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 37
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_6vme`

6-day Ease of Movement Value, similar to EMV14 but uses a 6-day period for calculation

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 23
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_88icc`

88-day Commodity Channel Index, a momentum indicator showing deviation from statistical mean over 88 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 21
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_acca`

Cash flow assets ratio minus return on assets

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 56
- Alphas generated: 141
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_accountspayablestdays`

Accounts payable turnover days, indicating the average number of days a company takes to pay its suppliers, often calculated as 365 divided by accounts payable turnover rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 36
- Coverage: 0.9659 (96.59%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_accountspayablestrate`

Accounts payable turnover rate, showing how many times a company pays off its average accounts payable during a period, typically calculated as total supplier purchases divided by average accounts payable

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.9661 (96.61%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ad`

Depreciation and amortization expense during the period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.9654 (96.54%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_adminexpensettm`

Administrative expenses (e.g., general and administrative) incurred over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 39
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: no

### `mdl175_adminiexpenserate`

Administrative expenses divided by total revenue, showing the share of administration costs

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 22
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: no

### `mdl175_aed`

Signal line of MACD indicator, i.e., the Exponential Moving Average of the MACD line used as a MACD signal trigger

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_aedv`

Volume difference exponential average, an EMA of volume difference used in evaluating momentum or divergence in volume flow

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 29
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_alpha120`

Jensen's alpha (excess risk-adjusted return) over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 10
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_alpha20`

Jensen's alpha (excess risk-adjusted return) over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_alpha60`

Jensen's alpha (excess risk-adjusted return) over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ambpa`

Absolute price bias from moving average, measuring deviation of current price from its moving average

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ammtm`

10-day average Momentum Index, i.e., a moving average of the MTM to smooth out short-term fluctuations

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 7
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_aor`

Return on Assets: net income divided by total assets, measuring how efficiently assets generate profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 39
- Alphas generated: 77
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_arc`

Average rate of change of the stock price over a specified period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 6
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_armc`

Range of monthly cumulative returns over the last 24 months, used to measure long-term momentum and drawdown risk

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 13
- Coverage: 0.9572 (95.72%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_aroon`

Aroon Oscillator, which measures the strength and direction of a trend using the position of recent highs and lows over a specified period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_aroondown`

Mediator in calculating Aroon

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 15
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_aroonup`

Mediator in calculating Aroon

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_artdays`

Accounts receivable turnover days, showing the average number of days it takes to collect payment from customers, typically 365 divided by accounts receivable turnover ratio

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 72
- Coverage: 0.966 (96.60%)
- Value score: Not reported
- Underutilized: no

### `mdl175_artrate`

Accounts receivable turnover ratio, which indicates how many times a company collects its average accounts receivable during a period, calculated as net credit sales divided by average accounts receivable

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 28
- Coverage: 0.9661 (96.61%)
- Value score: Not reported
- Underutilized: no

### `mdl175_assetimpairlossttm`

Total asset impairment losses recognized over the trailing twelve months (TTM), reflecting write-downs on assets due to reduced value

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 6
- Coverage: 0.6472 (64.72%)
- Value score: Not reported
- Underutilized: no

### `mdl175_assi`

Natural logarithm of total assets, used as a measure of asset scale

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 78
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_backwardadj`

Price of the stock adjusted backward for dividends to ensure total return consistency

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 24
- Coverage: 0.9775 (97.75%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_bearpower`

The Bear Power indicator, used in the Elder-ray system, measuring the distance between the lowest price and an exponential moving average to indicate bearish strength

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 12
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_beta120`

Market Beta (systematic risk measure) over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 212
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_beta20`

Market Beta (systematic risk measure) over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 246
- Alphas generated: 613
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_beta252`

The beta coefficient of an individual stock, measuring its sensitivity to market movements, calculated over the most recent 252 trading days (about one year)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 47
- Alphas generated: 173
- Coverage: 0.9989 (99.89%)
- Value score: Not reported
- Underutilized: no

### `mdl175_beta60`

Market Beta (systematic risk measure) over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 58
- Alphas generated: 159
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_bias10`

10-day Bias Ratio, measures deviation of price from its 10-day moving average

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 25
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_bias20`

20-day Bias Ratio, measures deviation of price from its 20-day moving average

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 15
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_bias5`

5-day Bias Ratio, measures deviation of price from its 5-day moving average

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 30
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_bias60`

60-day Bias Ratio, measures deviation of price from its 60-day moving average

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 30
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_blev`

Book value based leverage ratio, typically total book debt divided by book equity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9748 (97.48%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_bolldown`

Lower Bollinger Band value, the lower boundary of Bollinger Bands using recent price and volatility

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_bollup`

Upper Bollinger Band value, the upper boundary of Bollinger Bands using recent price and volatility

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_bp`

Price-to-book ratio; stock price divided by book value per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 50
- Alphas generated: 89
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_bullpower`

The Bull Power indicator, used in the Elder-ray system, measuring the distance between the highest price and an exponential moving average to indicate bullish strength

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 27
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_capitalsurplusfundps`

Capital surplus fund amount per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 20
- Coverage: 0.9965 (99.65%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_cashconversioncycle`

Cash conversion cycle, measuring the time in days it takes for a company to convert its investments in inventory and other resources into cash flows from sales; usually calculated as inventory days plus accounts receivable days minus accounts payable days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 65
- Coverage: 0.9585 (95.85%)
- Value score: Not reported
- Underutilized: no

### `mdl175_cashdividendcover`

Ratio of net profit to cash dividends paid, indicating how well dividends are covered by profits in cash terms

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 25
- Coverage: 0.8228 (82.28%)
- Value score: Not reported
- Underutilized: no

### `mdl175_cashequivalentps`

Value of cash and cash equivalents per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 20
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_cashflowps`

Net total cash flow per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 19
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_cashrateofsales`

Ratio of cash flow from operations to total revenue

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 34
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_cashrateofsaleslatest`

Most recent ratio of net operating cash flow to revenue

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 14
- Coverage: 0.9989 (99.89%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_cashtocurrentliability`

Ratio of total cash or cash equivalents to current liabilities

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 20
- Coverage: 0.9665 (96.65%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_cer`

Analyst rating score assigned to the security

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 21
- Coverage: 0.795 (79.50%)
- Value score: Not reported
- Underutilized: no

### `mdl175_cerg`

Tendency or trend of change in analyst rating score for the security

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.743 (74.30%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_cetop`

Cash earnings-to-price ratio, analogous to earnings yield based on cash metrics

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 81
- Alphas generated: 180
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_chaikinoscillator`

Chaikin Oscillator, which measures the momentum of the Accumulation/Distribution Line using the difference between short- and long-term EMAs of that line

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 38
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_chaikinvolatility`

Chaikin Volatility, an indicator that measures the rate of change of the difference between a security's high and low prices, reflecting volatility

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9956 (99.56%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_chandesd`

mediator in calculating CMO

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_chandesu`

mediator in calculating CMO

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_cibb`

Ratio of bull and bear index (BBI) to closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 36
- Alphas generated: 180
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_cmracne5`

Monthly cumulative return range over the past 12 months

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_coppockcurve`

Coppock Curve, a momentum indicator designed as a long-term buying indicator for stock markets, based on smoothed rate of change calculations

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_costttm`

Operating costs associated with revenue generation over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 35
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ctop`

Cash flow to price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 49
- Alphas generated: 77
- Coverage: 0.9576 (95.76%)
- Value score: Not reported
- Underutilized: no

### `mdl175_currentassetsratio`

Ratio of current assets to total assets, indicating asset liquidity composition

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.9667 (96.67%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_currentassetstrate`

Current assets turnover ratio, which measures how efficiently a company uses its current assets to generate sales, calculated as net sales divided by average current assets

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 36
- Coverage: 0.9665 (96.65%)
- Value score: Not reported
- Underutilized: no

### `mdl175_currentratio`

Ratio of current assets to current liabilities, measuring short-term liquidity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 12
- Coverage: 0.9665 (96.65%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_d_jdk`

D line of KDJ stochastic oscillator, indicating short-term price trend stability

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_da`

Accumulation/Distribution Line, a volume-based indicator designed to measure the cumulative flow of money into and out of a security

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_darec`

Change in the analyst's recommended rating score for the security

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 6
- Coverage: 0.6802 (68.02%)
- Value score: Not reported
- Underutilized: no

### `mdl175_darev`

Change in analyst-forecasted earnings for the security

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 166
- Alphas generated: 281
- Coverage: 0.7285 (72.85%)
- Value score: Not reported
- Underutilized: no

### `mdl175_dasrev`

Change in analyst-forecasted sales compared to 60 days ago

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 27
- Coverage: 0.7123 (71.23%)
- Value score: Not reported
- Underutilized: no

### `mdl175_dastd`

The standard deviation of excess returns for an individual stock calculated over the past 252 trading days, indicating the stock’s volatility relative to a benchmark

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 25
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_davol10`

Difference between the 10-day average turnover rate and the 120-day average turnover rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 76
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_davol20`

Difference between the 20-day average turnover rate and the 120-day average turnover rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 9
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_davol5`

The difference between the 5-day average turnover rate and the 120-day average turnover rate, used to identify short-term spikes or drops in share liquidity compared to longer-term average

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 9
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_davw`

William’s variable accumulation/distribution value, measuring whether a stock is being accumulated or distributed based on price and volume

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 60
- Coverage: 0.9955 (99.55%)
- Value score: Not reported
- Underutilized: no

### `mdl175_dcbd`

Bias convergence divergence

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_debtequityratio`

Ratio of total debt to shareholders' equity, indicating financial leverage

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 17
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_debtsassetratio`

Ratio of total debt (liabilities) to total assets, a solvency metric

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 36
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_debttangibleequityratio`

Ratio of total liabilities to net tangible assets, representing leverage against tangible equity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 9
- Coverage: 0.9849 (98.49%)
- Value score: Not reported
- Underutilized: no

### `mdl175_degm`

Growth rate of gross income margin ratio over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9748 (97.48%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_dilutedeps`

Earnings per share calculated using diluted shares (including convertible securities, options, etc.)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 19
- Coverage: 0.9882 (98.82%)
- Value score: Not reported
- Underutilized: no

### `mdl175_dividendcover`

Ratio of net profit to total dividends paid, measuring how many times profits cover dividends

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 16
- Coverage: 0.8228 (82.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_dividendpaidratio`

Proportion of earnings paid out as dividends; dividend payout ratio

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 30
- Coverage: 0.8045 (80.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_dividendps`

Cash dividend distributed per share (before tax)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.821 (82.10%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_downrvi`

Downward Relative Volatility Index, measures volatility during downward price moves

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_dvrat`

Ratio of the variance of daily returns to the expected variance, measuring serial dependence in daily returns

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 28
- Coverage: 0.9332 (93.32%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_earnmom`

Growth tendency of net profit calculated across the past eight quarters

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9662 (96.62%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ebit`

Earnings before interest and tax; a measure of profitability from operations before financing and taxes

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 21
- Coverage: 0.9646 (96.46%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ebitda`

Earnings before interest, tax, depreciation, and amortization; shows operational profitability excluding non-cash expenses

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.9637 (96.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ebittotor`

Earnings Before Interest and Taxes (EBIT) divided by total revenue, reflecting operating efficiency

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 14
- Coverage: 0.9753 (97.53%)
- Value score: Not reported
- Underutilized: no

### `mdl175_efcf`

Free cash flow available to equity shareholders after debt repayments and capital expenditures; cash that could be paid as dividends

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 10
- Coverage: 0.9519 (95.19%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_egibslong`

Analyst-predicted long-term earnings growth rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 53
- Alphas generated: 100
- Coverage: 0.8212 (82.12%)
- Value score: Not reported
- Underutilized: no

### `mdl175_elder`

The Elder-ray index, a composite indicator that incorporates both Bull Power and Bear Power, helping to identify dominant buying or selling pressure in the market

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 29
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_enterprisefcfps`

Free cash flow to the firm per share (FCFF divided by shares outstanding)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.963 (96.30%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ep`

Price-to-earnings ratio; current stock price divided by earnings per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 25
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_epsttm`

Earnings per share calculated over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 50
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_equityfixedassetratio`

Ratio of shareholders' equity to fixed assets, indicating the extent fixed assets are financed by equity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_equitytoasset`

Ratio of equity to total assets, reflecting capital structure and leverage

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 12
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_equitytrate`

Equity turnover ratio, a measure of how efficiently a company uses its equity to generate sales, calculated as net sales divided by average shareholders' equity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 40
- Alphas generated: 65
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_etop`

Earnings to price ratio (E/P): inverse of P/E, showing earnings yield

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 42
- Alphas generated: 77
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_fcp`

Price-to-cash-flow ratio; current stock price divided by cash flow per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_fearng`

Growth rate of earnings as forecasted by analysts

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 68
- Coverage: 0.758 (75.80%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ffcf`

Free cash flow available to all capital providers (debt and equity holders) after operating expenses, taxes, and investments

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9369 (93.69%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ffid`

Difference value (often MACD DIF), i.e., the difference between the short-term and long-term EMAs in MACD calculation

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 44
- Alphas generated: 50
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ffidv`

Volume difference

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 24
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_fid`

Mediator in calculating DDI

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 4
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_fiftytwoweekhigh`

The highest price level reached by the stock during the past 52 weeks

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_financialexpenserate`

Ratio of financial expenses (such as interest) to a base metric, likely total revenue or assets

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 10
- Coverage: 0.966 (96.60%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_financingcashgrowrate`

The growth rate of cash flow from financing activities for the period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.8719 (87.19%)
- Value score: Not reported
- Underutilized: no

### `mdl175_finanexpensettm`

Total financial expenses incurred over the trailing twelve months (TTM), including interest and related finance costs

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 21
- Coverage: 0.9651 (96.51%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_fixassetratio`

Ratio of fixed assets to total assets, assessing asset allocation

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 11
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_fixedassetstrate`

Fixed assets turnover ratio, indicating how efficiently a company utilizes its fixed assets to generate revenue, calculated as net sales divided by average fixed assets

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_forwardpe`

Forward-looking price-to-earnings ratio, using forecasted future earnings

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 52
- Alphas generated: 125
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_fsalesg`

Growth rate of sales as forecasted by analysts

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 24
- Coverage: 0.7422 (74.22%)
- Value score: Not reported
- Underutilized: no

### `mdl175_gainlossvarianceratio120`

The ratio of the variance of gains to the variance of losses for an individual stock calculated over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 59
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_gainlossvarianceratio20`

Ratio of gain variance to loss variance over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 27
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_gainlossvarianceratio60`

Ratio of gain variance to loss variance over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 30
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_gainvariance120`

Variance of positive (gain) returns over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 15
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_gainvariance20`

Variance of positive (gain) returns over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 13
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_gainvariance60`

Variance of positive (gain) returns over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 17
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_grev`

Tendency or trend in analyst-forecasted earnings changes

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 35
- Alphas generated: 63
- Coverage: 0.919 (91.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_grossincomeratio`

Ratio of gross income (revenue minus cost of goods sold) to total revenue, showing gross profitability

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 29
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_grossprofit`

Gross profit for the period, representing sales revenue minus cost of goods sold

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 21
- Coverage: 0.9654 (96.54%)
- Value score: Not reported
- Underutilized: no

### `mdl175_grossprofitttm`

Total gross profit (revenue minus cost of goods sold) over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 50
- Coverage: 0.965 (96.50%)
- Value score: Not reported
- Underutilized: no

### `mdl175_gsrev`

Tendency or cumulative sum (over 60 days) of changes in analyst-forecasted sales

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 37
- Coverage: 0.7621 (76.21%)
- Value score: Not reported
- Underutilized: no

### `mdl175_hbeta`

Historical beta of the stock calculated on a daily basis, measuring its sensitivity to market movements

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 10
- Coverage: 0.9939 (99.39%)
- Value score: Not reported
- Underutilized: no

### `mdl175_hsigma`

Historical standard deviation (volatility) of daily price returns for the stock

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 27
- Coverage: 0.9939 (99.39%)
- Value score: Not reported
- Underutilized: no

### `mdl175_hsigmacne5`

The residual volatility of an individual stock over the past 252 trading days, representing the standard deviation of returns not explained by benchmark factors

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 30
- Coverage: 0.9986 (99.86%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_hurst`

Hurst exponent, a measure of long-term memory or trend persistence in time series data, used to identify random walk, trending, or mean-reverting behavior

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 24
- Coverage: 0.9955 (99.55%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ibb`

Bull and bear index combining multiple moving averages to indicate market sentiment

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 13
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_idd`

Directional Divergence Index

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ifm`

Money Flow Index, a technical indicator combining price and volume to measure buying and selling pressure

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 15
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_imrs`

Modified Momentum Index, a variation of traditional momentum indices for price movement

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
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

### `mdl175_informationratio120`

Information Ratio (active return divided by tracking error) over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 28
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_informationratio20`

Information Ratio (active return divided by tracking error) over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_informationratio60`

Information Ratio (active return divided by tracking error) over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 14
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_intangibleassetratio`

Ratio of intangible assets to total assets, showing reliance on intangible asset base

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 13
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_intdebt`

Total liabilities (short and long-term) that require interest payments by the company

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9632 (96.32%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_intebeardebttototalcapital`

Ratio of interest-bearing debt to total capital, reflecting capital structure risk

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9632 (96.32%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_interestcover`

Interest coverage ratio, measures ability to pay interest with operating earnings

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9519 (95.19%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_intfreecl`

Total current liabilities for which the company does not pay interest

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 10
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_intfreencl`

Total non-current (long-term) liabilities for which the company does not pay interest

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9632 (96.32%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_inventorytdays`

The average number of days it takes for inventory to be sold or used, usually calculated as 365 divided by the inventory turnover ratio

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9587 (95.87%)
- Value score: Not reported
- Underutilized: no

### `mdl175_inventorytrate`

The ratio that measures how many times a company's inventory is sold and replaced over a period, typically calculated as cost of goods sold divided by average inventory

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9588 (95.88%)
- Value score: Not reported
- Underutilized: no

### `mdl175_investcashgrowrate`

The growth rate of cash flow from investing activities for the period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 1
- Coverage: 0.7249 (72.49%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_investrassociatestotp`

Investment income from associates and joint ventures divided by total profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.735 (73.50%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_investrassociatestotplatest`

Latest investment income from associates and joint ventures divided by the latest total profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.7549 (75.49%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ious`

Standardized unexpected gross income

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 10
- Coverage: 0.9987 (99.87%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_isa`

Accumulation swing index

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_isr`

Relative Strength Index, measures price momentum, indicates overbought/oversold status

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 14
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ivn`

Negative Volume Index, a cumulative indicator that tracks price changes on days with lower trading volume, often used to identify "smart money" flow

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 26
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ivp`

Positive Volume Index, a cumulative indicator that tracks price changes on days with higher trading volume, highlighting the effect of increased participation on price trends

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 26
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ivr`

Relative Volatility Index, quantifies volatility of price changes over a certain period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ivrpu`

Upward Relative Volatility Index, measures volatility during upward price moves

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_j_jdk`

J line of KDJ stochastic oscillator, an amplified measure of trend (J = 3K - 2D)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_k_jdk`

K line of KDJ stochastic oscillator, indicating short-term price trend strength

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_klingeroscillator`

Klinger Oscillator, a volume-based indicator combining price and volume trends to signal long-term money flow turning points

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_kurtosis120`

Kurtosis (tailedness) of stock returns over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_kurtosis20`

Kurtosis (tailedness) of stock returns over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 7
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_kurtosis60`

Kurtosis (tailedness) of stock returns over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_lcap`

Natural logarithm of total market capitalization (all shares outstanding times share price)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 39
- Alphas generated: 124
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_lctni`

Total current liabilities on which the company has to pay interest

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 13
- Coverage: 0.9626 (96.26%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_lflo`

Natural logarithm of negotiable (freely traded) market value

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 17
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_longdebttoasset`

Ratio of long-term debt to total assets, measuring proportion of assets financed by long-term debt

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_longdebttoworkingcapital`

Ratio of long-term debt to working capital, assessing ability to cover long-term debt with working capital

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.9134 (91.34%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_longtermdebttoasset`

Ratio of long-term debt to total assets, similar to LongDebtToAsset

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9748 (97.48%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_lossvariance120`

Variance of negative (loss) returns over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_lossvariance20`

Variance of negative (loss) returns over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 14
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_lossvariance60`

Variance of negative (loss) returns over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 14
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ma10close`

Ratio of the 10-day moving average to the current closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 25
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ma10regresscoeff12`

The regression coefficient quantifying the relationship between the 10-day moving average and the 12-day moving average, reflecting trend persistence or predictive strength over this period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ma10regresscoeff6`

The regression coefficient quantifying the relationship between the 10-day moving average and the 6-day moving average, used to assess trend consistency or prediction over a short term

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 9
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_macd`

Moving Average Convergence Divergence, a trend-following momentum indicator for the relationship between two moving averages of a security’s price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_massindex`

The Mass Index, a technical indicator designed to predict potential trend reversals by measuring the range between high and low prices over a set period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 19
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_mawvad`

Moving average value of William’s variable accumulation/distribution indicator

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 12
- Coverage: 0.9955 (99.55%)
- Value score: Not reported
- Underutilized: no

### `mdl175_mbs`

Smoothed Bollinger Metric, a mediator indicator used in the calculation of ADTM signal

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_minusdi`

Minus Directional Indicator, the negative directional movement indicator in the ADX/DMI system, showing the strength of downward price movement

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 18
- Coverage: 0.9437 (94.37%)
- Value score: Not reported
- Underutilized: no

### `mdl175_mktvalue`

Total market value/capitalization; total value of all a company’s shares at current price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 56
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_mlev`

Market value based leverage ratio, typically total debt divided by market value of equity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 13
- Coverage: 0.9725 (97.25%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_moneyflow20`

20-day money flow index, measures combined price and volume trends to assess buying/selling pressure over 20 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 195
- Alphas generated: 410
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_mtda`

Moving dynamic indicator

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_mtm`

Momentum Index, an indicator that measures the rate of change of a security’s price over a specified period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_mts`

Short-term Momentum, intermediary indicator used in calculation of ADTM

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 17
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_negmktvalue`

Negotiable (freely traded) market value, i.e., value of all freely tradable shares at current price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 39
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netassetgrowrate`

Growth rate of net assets over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.998 (99.80%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netassetps`

Net asset value per share; total net assets divided by shares outstanding

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 15
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_netcashflowgrowrate`

Growth rate of net cash flow over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.8877 (88.77%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netdebt`

Company's total debt minus its cash and cash equivalents (net obligation position)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 6
- Coverage: 0.9059 (90.59%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netfinancecfttm`

Net cash flow resulting from financing activities over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9513 (95.13%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netintexpense`

Net interest paid by the company (interest expense minus interest income)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9655 (96.55%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netinvestcfttm`

Net cash flow resulting from investing activities over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 12
- Coverage: 0.8901 (89.01%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netnonoitotp`

Net non-operating income (trailing twelve months) divided by total profit (TTM), indicating the significance of non-operating items

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9792 (97.92%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netnonoitotplatest`

Net non-operating income for the latest period divided by latest total profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netoperatecfttm`

Net cash flow generated from operating activities over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 21
- Coverage: 0.9833 (98.33%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netprofitapttm`

Net profit over the trailing twelve months (TTM) attributable specifically to the parent company’s shareholders (excluding minority interests)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 13
- Coverage: 0.9912 (99.12%)
- Value score: Not reported
- Underutilized: no

### `mdl175_netprofitcashcover`

Net Profit Cash Cover

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 18
- Coverage: 0.9699 (96.99%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netprofitgrowrate`

Growth rate of net profit over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.9699 (96.99%)
- Value score: Not reported
- Underutilized: no

### `mdl175_netprofitgrowrate3y`

3-year compound annual growth rate of net profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 8
- Coverage: 0.9321 (93.21%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netprofitgrowrate5y`

5-year compound annual growth rate of net profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 7
- Coverage: 0.8226 (82.26%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netprofitratio`

The ratio of net profit to a relevant base metric, likely total revenue or sales, showing profitability

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 8
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_netprofitttm`

Net profit attributable to shareholders over the trailing twelve months (TTM), after all expenses, taxes, and deductions

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 28
- Coverage: 0.9908 (99.08%)
- Value score: Not reported
- Underutilized: no

### `mdl175_nettangibleassets`

Company's total assets minus total liabilities and minus intangible assets; it's the net value of tangible assets

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9769 (97.69%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_networkingcapital`

Current assets minus current liabilities, possibly excluding certain items to reflect liquid working capital

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.937 (93.70%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_niapcut`

Net profit after deducting non-recurring (extraordinary or atypical) gains and losses

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 24
- Coverage: 0.9953 (99.53%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_nlsize`

Cube of the logarithmic market value, used as a nonlinear size proxy in factor models

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 26
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_nocftointerestbeardebt`

Net operating cash flow divided by interest-bearing debt, measuring debt servicing ability

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.9403 (94.03%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_nocftonetdebt`

Net operating cash flow divided by net debt, indicating leverage and cash flow coverage

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_nocftooperatingni`

Ratio of net operating cash flow to net income (profit) for the period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 16
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_nocftooperatingnilatest`

Most recent ratio of net operating cash flow to operating profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 9
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_nocftotliability`

Net operating cash flow divided by total liabilities, assessing solvency from a cash flow perspective

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 25
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_noncurrentassetsratio`

Ratio of non-current assets (long-term) to total assets, showing asset structure

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9667 (96.67%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_nonoperatingnpttm`

Net income derived from non-operating activities over the trailing twelve months (TTM), possibly expressed as a portion of total profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9972 (99.72%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_npcuttonp`

Net Profit cut to net Profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 17
- Coverage: 0.9974 (99.74%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_npfromoperatingttm`

Net profit generated from operating activities over the trailing twelve months (TTM), excluding non-operating income/expenses

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 11
- Coverage: 0.9894 (98.94%)
- Value score: Not reported
- Underutilized: no

### `mdl175_npfromvaluechgttm`

Net profit arising from changes in value (e.g., fair value adjustments, revaluation gains/losses) over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9949 (99.49%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_npparentcompanycutyoy`

Year-on-year growth rate of net profit after non-recurring gains and losses, attributable to shareholders of the parent company

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 22
- Alphas generated: 37
- Coverage: 0.945 (94.50%)
- Value score: Not reported
- Underutilized: no

### `mdl175_npparentcompanygrowrate`

Growth rate of net income attributable to shareholders of the parent company over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 25
- Coverage: 0.9709 (97.09%)
- Value score: Not reported
- Underutilized: no

### `mdl175_nptotor`

Net profit divided by total revenue, expressing profit margin as a percentage of revenues

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 13
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_nrprofitloss`

Non-recurring (one-off or unusual) gains and losses not expected to persist over time

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9945 (99.45%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_olihd`

Median of volatility

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_omc`

Chande Momentum Oscillator, technical indicator measuring price momentum considering both ups and downs

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatenetincome`

Net profit generated from the company's core operating activities, excluding non-operating items

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.9951 (99.51%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_operateprofitttm`

Operating profit for the trailing twelve months (TTM), i.e., profit from core business operations before interest and taxes

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.9908 (99.08%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingcycle`

Operating cycle, representing the total time it takes for a company to purchase inventory, sell products, and collect cash from customers; typically, inventory days plus accounts receivable days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 39
- Alphas generated: 50
- Coverage: 0.9585 (95.85%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_operatingexpenserate`

Operating expenses divided by total revenue, indicating operating cost burden

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.955 (95.50%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_operatingnitotp`

Profit from operating activities divided by total profit, indicating core operational profit proportion

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.971 (97.10%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_operatingnitotplatest`

Profit from operating activities for the latest period divided by the latest total profit

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 19
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_operatingprofitgrowrate`

Growth rate of operating profit over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 33
- Coverage: 0.9581 (95.81%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingprofitps`

Operating profit per share; operating profit divided by number of shares

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 14
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingprofitpslatest`

Operating profit per share from the latest available report

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 16
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingprofitratio`

Ratio of operating profit to a relevant base metric, such as total revenue, measuring operating profitability

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 63
- Alphas generated: 92
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingprofittotor`

Operating profit divided by total revenue, giving operating margin as a percentage of revenues

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingrevenuegrowrate`

Growth rate of operating revenue over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 24
- Alphas generated: 45
- Coverage: 0.9989 (99.89%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingrevenuegrowrate3y`

3-year compound annual growth rate of operating revenue

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 20
- Coverage: 0.9783 (97.83%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_operatingrevenuegrowrate5y`

5-year compound annual growth rate of operating revenue

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 8
- Coverage: 0.8673 (86.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_operatingrevenueps`

Operating revenue generated per share; operating income divided by shares

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 43
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_operatingrevenuepslatest`

Operating revenue per share based on latest reporting period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_opercashflowps`

Net cash flow from operating activities per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 13
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_opercashgrowrate`

The growth rate of cash flow from operating activities for the period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 12
- Coverage: 0.9354 (93.54%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_opercashintoasset`

Ratio of operating cash inflow to total assets

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 23
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_opercashintocurrentliability`

Ratio of operating cash inflow to current liabilities

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9665 (96.65%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_orge`

Compound annual earnings growth rate over the past five years

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 11
- Coverage: 0.9989 (99.89%)
- Value score: Not reported
- Underutilized: no

### `mdl175_orgs`

Five-year sales growth

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9987 (99.87%)
- Value score: Not reported
- Underutilized: no

### `mdl175_p21yf`

Forecast earnings per share (TTM) by analyst, expressed relative to market value

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 74
- Alphas generated: 121
- Coverage: 0.758 (75.80%)
- Value score: Not reported
- Underutilized: no

### `mdl175_p21yfs`

Forecasted sales by analyst relative to market value

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 31
- Alphas generated: 37
- Coverage: 0.7423 (74.23%)
- Value score: Not reported
- Underutilized: no

### `mdl175_pain`

Net profit attributable to parent company owners; company-level net income assigned to controlling shareholders

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.9973 (99.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_pbindu`

Z-score of a stock's PB relative to its industry: (PB minus industry average PB) divided by industry standard deviation of PB

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 49
- Alphas generated: 75
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_pcfindu`

Z-score of a stock's PCF relative to its industry: (PCF minus industry average PCF) divided by industry standard deviation of PCF

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 51
- Coverage: 0.8405 (84.05%)
- Value score: Not reported
- Underutilized: no

### `mdl175_peg3y`

Price-to-earnings ratio divided by 3-year compound annual growth rate of net profit attributable to parent company owners

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9299 (92.99%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_peg5y`

Price-to-earnings ratio divided by 5-year compound annual growth rate of net profit attributable to parent company owners

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.8247 (82.47%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_pehist120`

The ratio of current PE to average PE over the past 120 trading days (approximately 6 months)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 71
- Alphas generated: 126
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_pehist20`

The ratio of current PE to average PE over the past 20 trading days (approximately 1 month)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 19
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_pehist250`

The ratio of current PE to average PE over the past 250 trading days (approximately 1 year)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 85
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_pehist60`

The ratio of current PE to average PE over the past 60 trading days (approximately 3 months)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 39
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_peindu`

Z-score of a stock's PE relative to its industry: (PE minus industry average PE) divided by industry standard deviation of PE

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 56
- Alphas generated: 86
- Coverage: 0.8817 (88.17%)
- Value score: Not reported
- Underutilized: no

### `mdl175_periodcostsrate`

Ratio of period costs (sales, administrative, and financial expenses) to a base, typically total revenue

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 8
- Coverage: 0.951 (95.10%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_plusdi`

Plus Directional Indicator, the positive directional movement indicator in the ADX/DMI system, showing the strength of upward price movement

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.961 (96.10%)
- Value score: Not reported
- Underutilized: no

### `mdl175_price1m`

Current share price divided by the average price over the past month, indicating relative price level

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 17
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_price1y`

Current share price divided by the average stock price over the past year, minus 1 (i.e., percentage difference from the 1-year average)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_price3m`

Current share price divided by the average stock price over the past three months, minus 1 (i.e., it shows the percentage difference from the 3-month average)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 33
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_psindu`

Z-score of a stock's PS relative to its industry: (PS minus industry average PS) divided by industry standard deviation of PS

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 36
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_qots`

Logarithm of the monthly turnover rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 18
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_quickratio`

Ratio of liquid assets (excluding inventories) to current liabilities, measuring immediate liquidity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.96 (96.00%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ra`

A price movement indicator comparing the buying power versus selling power based on the day's opening price, often used to assess intraday market sentiment

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 10
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_rank1m`

The rank of the stock’s one-month return as a ratio of the total number of stocks (i.e., percentile ranking of 1-month return)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 9
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_rb`

A price movement indicator comparing the buying power versus selling power using the previous day’s closing price, indicating strength or weakness relative to the last close

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 10
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_rbra`

The difference between the AR and BR indicators, used to highlight divergences or confirmation between two buying/selling power measures based on different price anchors

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 53
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_rcndd`

Correlation of the stock's returns with market returns focusing only on downside deviations

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 36
- Alphas generated: 53
- Coverage: 0.9989 (99.89%)
- Value score: Not reported
- Underutilized: no

### `mdl175_realizedvolatility`

The observed volatility of an individual stock's returns based on actual price movements over a specified period (commonly recent 20 or similar trading days)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 33
- Alphas generated: 81
- Coverage: 0.9988 (99.88%)
- Value score: Not reported
- Underutilized: no

### `mdl175_retainedearningratio`

Portion of net income retained by the company rather than distributed as dividends, indicating retention ratio

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.8045 (80.45%)
- Value score: Not reported
- Underutilized: no

### `mdl175_retainedearnings`

Total cumulative profits kept in the company after dividends are paid to shareholders

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 10
- Coverage: 0.9805 (98.05%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_retainedearningsps`

Retained earnings per share; accumulated profits retained by the company divided by shares

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 15
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_revenuettm`

Operating revenue (sales) over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 172
- Alphas generated: 329
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_revs10`

Total return of the stock over the last 10 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_revs120`

Price momentum of the stock measured over the past 120 trading days (about six months)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.9782 (97.82%)
- Value score: Not reported
- Underutilized: no

### `mdl175_revs20`

Total return of the stock over the last 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 24
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_revs20indu1`

1-month return of the stock minus the average 1-month return of its industry peers

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 25
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_revs250`

Price momentum of the stock measured over the last 250 trading days (about one year)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9364 (93.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_revs5`

Total return of the stock over the last 5 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 14
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_revs5indu1`

5-day return of the stock minus the average 5-day return of its industry peers

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 16
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_revs5m20`

Difference between the 5-day price momentum and the 1-month price momentum

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_revs5m60`

Difference between the 5-day price momentum and the 3-month price momentum

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_revs60`

Price momentum of the stock measured over the past 60 trading days (about three months)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_revs750`

Price momentum of the stock measured over the last 750 trading days (about three years)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 16
- Coverage: 0.8397 (83.97%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_roaebit`

Return on assets calculated using earnings before interest and tax (EBIT)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.966 (96.60%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_roaebitttm`

Return on assets calculated using EBIT over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 38
- Coverage: 0.966 (96.60%)
- Value score: Not reported
- Underutilized: no

### `mdl175_roc20`

20-day Rate of Change, percentage change in price over the past 20 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 11
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_roc6`

6-day Rate of Change, percentage change in price over the past 6 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_roe`

Return on Equity: net income divided by shareholders' equity, indicating profitability for equity holders

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 40
- Alphas generated: 67
- Coverage: 0.9959 (99.59%)
- Value score: Not reported
- Underutilized: no

### `mdl175_roe5`

Average return on equity over the past five years

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.975 (97.50%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_roeavg`

Average return on equity over a specified period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 29
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_roecut`

ROE cut

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 26
- Coverage: 0.9974 (99.74%)
- Value score: Not reported
- Underutilized: no

### `mdl175_roecutweighted`

ROE cut weighed

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9968 (99.68%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_roediluted`

Return on equity calculated using diluted earnings (accounts for convertible securities)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 83
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_roeweighted`

Return on equity weighted by a factor such as market capitalization

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 9
- Coverage: 0.9973 (99.73%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_roic`

Average return on invested capital

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 23
- Coverage: 0.9903 (99.03%)
- Value score: Not reported
- Underutilized: no

### `mdl175_rsndd`

Ratio comparing the downside standard deviation to the total standard deviation, quantifying asymmetrical risk

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 15
- Coverage: 0.9989 (99.89%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_rv`

Volume ratio, compares trading volume over two different periods to highlight changes in market activity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_rxda`

Relative Average Directional Index, a smoothed or averaged version of ADX, designed to reduce volatility in the trend strength indication

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.9426 (94.26%)
- Value score: Not reported
- Underutilized: no

### `mdl175_salescostratio`

Ratio of sales costs (cost of goods sold or similar) to total revenue or sales

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 12
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_saleservicecashtoor`

Ratio of cash received from sale of goods/services to operating revenue

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 18
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_saleservicerendercashttm`

Total cash received from sales of goods and services over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 14
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_salesexpensettm`

Selling (and possibly marketing) expenses incurred over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 13
- Coverage: 0.955 (95.50%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_salesservicecashtoorlatest`

Most recent ratio of cash from sales/services to revenue

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9989 (99.89%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_sbipe`

Forecast earnings per share by analyst relative to market value

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 56
- Alphas generated: 74
- Coverage: 0.758 (75.80%)
- Value score: Not reported
- Underutilized: no

### `mdl175_shareholderfcfps`

Free cash flow to equity per share (FCFE divided by shares outstanding)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9642 (96.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_sharperatio120`

Sharpe Ratio (risk-adjusted return) over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 7
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_sharperatio20`

Sharpe Ratio (risk-adjusted return) over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_sharperatio60`

Sharpe Ratio (risk-adjusted return) over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_skewness`

Degree of asymmetry of the price distribution over the last 20 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 63
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_sou`

Ultimate Oscillator, a technical indicator combining short, medium, and long-term price action to measure momentum and identify potential buy or sell signals

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_sp`

Price-to-sales ratio; current stock price divided by sales per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 18
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_spe`

Earnings per share; net profit attributable to shareholders divided by total shares outstanding

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 25
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_staticpe`

Trailing price-to-earnings ratio, using historical earnings data

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_stoa`

Logarithmic mean of the 12-month turnover rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_stom`

Logarithm of the monthly turnover rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 48
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_sue`

Standardized Unexpected Earnings: the degree to which actual earnings deviate from expected, standardized by volatility

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 15
- Coverage: 0.9988 (99.88%)
- Value score: Not reported
- Underutilized: no

### `mdl175_superquickratio`

Ratio of most liquid assets (cash, equivalents, marketable securities) to current liabilities, even stricter than quick ratio

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9665 (96.65%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_surplusreservefundps`

Surplus reserve fund value per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9899 (98.99%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_swingindex`

Swing Index, a technical indicator designed to show the true direction and magnitude of price swings for technical trading

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 30
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_taibe`

Earnings before interest after taxes; net operating profit after deducting tax but before interest expenses

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 7
- Coverage: 0.9641 (96.41%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tangibleatointebeardebt`

Net tangible assets to interest-bearing debt ratio, indicating asset coverage of debt

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9403 (94.03%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tangibleatonetdebt`

Net tangible assets to net debt ratio, measuring how much tangible asset coverage exists for net debt

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_taxratio`

Tax expense divided by pre-tax income, expressing the effective tax rate

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.9986 (99.86%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tbndd`

Beta of the stock calculated only using periods when returns are negative or below a threshold, representing downside risk beta

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.9589 (95.89%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tbot`

Liquidity-turnover beta, quantifying the sensitivity of a security’s trading turnover (liquidity) relative to changes in overall market turnover; a measure of liquidity risk or exposure

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 31
- Coverage: 0.9561 (95.61%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tcostttm`

Total costs incurred over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 11
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_teap`

Total equity attributable to parent company owners; accounting net assets assigned to controlling shareholders

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.9987 (99.87%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tema10`

10-day triple exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_tema5`

5-day triple exponential moving average of the closing price

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_torps`

Total revenue per share; company total revenue divided by number of shares

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 118
- Alphas generated: 373
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_torpslatest`

Total revenue per share based on the most recent reporting period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 130
- Alphas generated: 608
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_totalassetgrowrate`

Growth rate of total assets over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 11
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_totalassets`

Total reported assets of the company as per the balance sheet

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 17
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_totalassetstrate`

Total assets turnover ratio, which indicates how efficiently a company uses all its assets to generate sales, calculated as net sales divided by average total assets

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 36
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_totalfixedassets`

The total value of fixed (long-term, tangible) assets held by the company

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 8
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_totalpaidincapital`

Total amount of capital that shareholders have paid into the company in exchange for shares; also known as invested capital

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 4
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_totalprofitcostratio`

Total profit cost ratio

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 11
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_totalprofitgrowrate`

Growth rate of total profit over the reported period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 17
- Coverage: 0.9724 (97.24%)
- Value score: Not reported
- Underutilized: no

### `mdl175_tprofitttm`

Total profit over the trailing twelve months (TTM), usually before taxes and extraordinary items

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 26
- Coverage: 0.9909 (99.09%)
- Value score: Not reported
- Underutilized: no

### `mdl175_trevenuettm`

Total revenue generated over the trailing twelve months (TTM)

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 38
- Alphas generated: 112
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_treynorratio120`

Treynor Ratio (risk-adjusted return using beta) over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_treynorratio20`

Treynor Ratio (risk-adjusted return using beta) over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_treynorratio60`

Treynor Ratio (risk-adjusted return using beta) over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_trix10`

10-day percent rate of change of triple exponentially smoothed moving average, indicating medium-term momentum shifts

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 4
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_trix5`

5-day percent rate of change of triple exponentially smoothed moving average, indicating short-term momentum shifts

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tseptointerestbeardebt`

Total equity attributable to parent shareholders divided by interest bearing debt, evaluating equity cover for debt

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9403 (94.03%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tseptototalcapital`

Total equity attributable to parent shareholders divided by total invested capital, measuring equity proportion in capital structure

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 5
- Coverage: 0.9664 (96.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_tvp`

Price-Volume Trend, a cumulative indicator using price and volume changes to assess buying/selling pressure

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 37
- Coverage: 0.9955 (99.55%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ulcer10`

10-day Ulcer Index, a technical indicator that measures downside risk or drawdown over a rolling 10-day period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ulcer5`

5-day Ulcer Index, a technical indicator that measures downside risk or drawdown over a rolling 5-day period

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 13
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_undividedprofitps`

Undivided profits (retained earnings not allocated) per share

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_valuechgprofit`

Profit (or loss) resulting from the change in value of assets, such as investment or fair value remeasurement

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9953 (99.53%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_variance120`

Variance of stock returns over the most recent 120 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_variance20`

Variance of stock returns over the most recent 20 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_variance60`

Variance of stock returns over the most recent 60 trading days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 9
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_vbo`

On-balance volume, a cumulative volume indicator that adds/subtracts volume based on price change direction, used to gauge buying/selling pressure

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 6
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ve2at`

Ratio of total assets to enterprise value; measures asset scale relative to firm valuation

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 35
- Alphas generated: 48
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_ve2ofc`

Ratio of operating cash flow to enterprise value

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 55
- Alphas generated: 93
- Coverage: 0.9991 (99.91%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vmacd`

Moving Average Convergence/Divergence indicator calculated using trading volumes, helps identify shifts in volume-based momentum

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vol10`

Average daily turnover rate over the last 10 trading days, indicating how frequently shares change hands relative to total shares outstanding

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 31
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vol120`

Average daily turnover rate over the past 120 trading days, useful for long-term liquidity analysis

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 21
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vol20`

Average daily turnover rate over the last 20 trading days, measuring medium-term liquidity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 28
- Alphas generated: 31
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vol240`

Average daily turnover rate over the past 240 trading days, giving an annual measure of share turnover

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 20
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vol5`

Average daily turnover rate over the last 5 trading days, shows short-term changes in share liquidity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 20
- Alphas generated: 26
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vol60`

Average daily turnover rate over the last 60 trading days, indicating quarterly turnover activity

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 20
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_volatility`

Volatility (standard deviation) of daily turnover for the stock over the last 20 days

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 290
- Alphas generated: 601
- Coverage: 0.999 (99.90%)
- Value score: Not reported
- Underutilized: no

### `mdl175_volumn1m`

Current daily trading volume divided by the monthly average daily volume, multiplied by the monthly yield

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 46
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_volumn3m`

Volume over the last 5 days divided by the 5-day average volume over the past 3 months, multiplied by the yield over the last 3 months

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9957 (99.57%)
- Value score: Not reported
- Underutilized: no

### `mdl175_vosc`

Volume oscillator, a technical indicator measuring difference between short- and long-term EMAs of volume, used for identifying surges or drops in volume

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_vroc12`

Volume Rate of Change over 12 days, expresses how volume has changed as a percentage compared to its value 12 days prior

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_vroc6`

Volume Rate of Change over 6 days, providing short-term momentum or reversal signals based on volume change

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_workingcapital`

Difference between current assets and current liabilities, representing liquidity available for day-to-day operations

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 15
- Coverage: 0.9174 (91.74%)
- Value score: Not reported
- Underutilized: no

### `mdl175_xda`

Average Directional Index, a measure of trend strength derived from the positive and negative directional indicators

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9438 (94.38%)
- Value score: Not reported
- Underutilized: yes

### `mdl175_ysp`

The Psychological Line Index, a technical sentiment indicator based on the ratio of rising to total price periods within a window, used to gauge market bullishness or bearishness

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 19
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

### `mdl175_zid`

Mediator in calculating DDI

- Field type: `MATRIX`
- Dataset: `model175` (China Fundamentals and Technicals Model)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.9958 (99.58%)
- Value score: Not reported
- Underutilized: no

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.

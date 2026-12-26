---
dataset_id: "behavioral_signals"
dataset_name: "Behavioral Finance Signal Factors"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 7
generated_at: "2026-12-25T12:22:54+08:00"
---

# Behavioral Finance Signal Factors (`behavioral_signals`) data fields

**Category:** Model

This dataset provides a suite of behavioral finance-based signals designed to capture investor extrapolation bias in equity markets. It includes six key factors: three that analyze the shape and curvature of price paths, and three that identify salient patterns such as streaks in returns, extreme daily movements, and visually prominent trends. By quantifying how investors may irrationally project recent performance into the future, these signals serve as contrarian indicators and can help forecast short-term reversals and momentum effects. The dataset is valuable for predictive modeling, risk assessment, and portfolio construction, offering insights into market inefficiencies driven by psychological biases and aiding in the identification of potential mispricings and alpha opportunities.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 7
- Users: 11
- Alphas generated: 15
- Coverage: 0.3133 (31.33%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `chronological_return_sequence_correlation`

Chronological Return Ordering; correlation of daily return magnitude with their sequence, capturing recency bias in return patterns

- Field type: `VECTOR`
- Dataset: `behavioral_signals` (Behavioral Finance Signal Factors)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.3133 (31.33%)
- Value score: Not reported
- Underutilized: yes

### `consecutive_return_streak_length`

Streak in Returns; length and direction (+/-) of most recent consecutive up or down daily returns, reflecting momentum/reversal tendency

- Field type: `VECTOR`
- Dataset: `behavioral_signals` (Behavioral Finance Signal Factors)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.3133 (31.33%)
- Value score: Not reported
- Underutilized: yes

### `extreme_daily_return_indicator`

Degree of Return Extremeness; measures how extreme the most extreme daily positive and negative returns are, normalized by recent volatility

- Field type: `VECTOR`
- Dataset: `behavioral_signals` (Behavioral Finance Signal Factors)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.3133 (31.33%)
- Value score: Not reported
- Underutilized: yes

### `price_path_curvature_measure`

Price-Path Convexity; measures the curvature (convexity/concavity) of recent price path, indicating price path shapes that may predict reversal due to investor extrapolation bias

- Field type: `VECTOR`
- Dataset: `behavioral_signals` (Behavioral Finance Signal Factors)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.3133 (31.33%)
- Value score: Not reported
- Underutilized: yes

### `salience_weighted_return_score`

Salience Theory Value; measures the impact of standout past daily returns by comparing salience-weighted returns to equal-weighted returns, quantifying how outstanding returns influence investor expectations

- Field type: `VECTOR`
- Dataset: `behavioral_signals` (Behavioral Finance Signal Factors)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 24
- Coverage: 0.3133 (31.33%)
- Value score: Not reported
- Underutilized: yes

### `total_equity_market_value_usd`

Market capitalization of the company in US dollars on the factor computation date

- Field type: `VECTOR`
- Dataset: `behavioral_signals` (Behavioral Finance Signal Factors)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.3133 (31.33%)
- Value score: Not reported
- Underutilized: yes

### `visual_price_path_shape_score`

Visual Shape Score; measures the fraction of the price path above or below the straight line between start and end prices, capturing path convexity for extrapolation bias analysis

- Field type: `VECTOR`
- Dataset: `behavioral_signals` (Behavioral Finance Signal Factors)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.3133 (31.33%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
